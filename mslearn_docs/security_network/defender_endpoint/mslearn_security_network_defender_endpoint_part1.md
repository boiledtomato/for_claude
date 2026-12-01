# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Endpoint (part 1)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 108

---

<!-- MSL-PAGE {"url":"defender-endpoint"} -->
## Microsoft Defender for Endpoint ドキュメント - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint
- Service: defender-endpoint
- Article date: 2024-01-19
- Summary: Microsoft Defender for Endpoint について学習し、組み込みのセキュリティ機能を最大限に活用してデバイスを保護し、悪意のあるアクティビティを検出し、脅威を修復します#必須。検索結果に表示される記事の説明。 < 160 文字。

Microsoft Defender for Endpoint は、予防的な保護、侵害後の検出、自動調査、および対応を行います。

### Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）

#### 概要

- [Microsoft Defender for Endpoint とは](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Defender for Endpoint プラン 1 とは](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-plan-1)
- [Linuxの Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Defender for Endpoint on Mac の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Android 上の Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-android)
- [iOS 上の Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-ios)

#### 新機能

- [Microsoft Defender for Endpoint の新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/whats-new-in-microsoft-defender-endpoint)
- [Microsoft Defender for Endpoint プラン 1 の発表](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-plan-1)

#### video

- [概要のビデオ](https://learn-video.azurefd.net/vod/player?id=95c63786-0382-413d-8a75-eb373e825fa6)

### サービスの評価と展開

#### 作業の開始

- [Microsoft Defender for Endpoint の評価](https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-microsoft-defender-antivirus)
- [展開の計画](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy)

#### デプロイ

- [展開ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-planning-guide)
- [サポート対象デバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure)
- [Defender for Endpoint プラン 1 の設定と構成](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-p1-setup-configuration)

#### 攻略ガイド

- [移行ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/migration-guides)

#### video

- [オンボーディング ビデオ](https://learn-video.azurefd.net/vod/player?id=2524ee5d-6a5f-482c-8f69-dc3792577c60)

### セキュリティ運用

#### 概要

- [エンドポイントの検出および応答](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response)
- [動作ブロックと封じ込め](https://learn.microsoft.com/ja-jp/defender-endpoint/behavioral-blocking-containment)
- [自動調査と応答 (AIR)](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)
- [高度な追及](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)
- [Microsoft 脅威エキスパート](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-attack-notifications)
- [脅威の分析](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-analytics)

### リファレンス

#### リファレンス

- [管理と API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/management-apis)
- [パートナー統合](https://learn.microsoft.com/ja-jp/defender-endpoint/partner-integration)

### セキュリティ管理

#### 概要

- [Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)
- [攻撃面の縮小](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview)
- [次世代の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/next-generation-protection)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/access-mssp-portal"} -->
## Microsoft Defender XDR MSSPカスタマーポータルにアクセスしてください - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/access-mssp-portal
- Service: defender-endpoint / onboard
- Article date: 2026-07-02
- Summary: MSSP がテナント固有のポータル URL を使用してMicrosoft Defender XDRで顧客テナントにアクセスする方法について説明します。

重要

一部の情報はリリース前の製品に関する事項であり、正式版がリリースされるまでに大幅に変更される可能性があります。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

注:

次の手順では、MSSP で顧客テナント ID を検索し、テナント固有のMicrosoft Defender XDR ポータル URL にアクセスする方法を示します。

デフォルトでは、マネージドセキュリティサービスプロバイダー(MSSP)の顧客は以下のURLからMicrosoft Defender XDRテナントにアクセスします:`https://security.microsoft.com/`。

ただし、MSSP 顧客ポータルにアクセスするには、MSSP は以下の形式でテナント固有の URL を使用する必要があります: `https://security.microsoft.com?tid=customer_tenant_id`

一般的に、MSSP は、管理対象とする各 MSSP 顧客の Microsoft Entra ID に追加する必要があります。

MSSP 顧客テナント ID を取得し、テナント ID を使用してテナント固有の URL にアクセスするには、次の手順に従います。

1. MSSP として、資格情報を使用してMicrosoft Entra IDにサインインします。
2. ディレクトリを MSSP 顧客のテナントに切り替えます。
3. **Microsoft Entra ID**&gt;**プロパティ** を選択します。 テナントIDは「テナントID」フィールドで見つけます。
4. 次の URL の `customer_tenant_id` 値を置き換えて、MSSP カスタマー ポータルにアクセスします: `https://security.microsoft.com/?tid=customer_tenant_id`。
5. `https://mto.security.microsoft.com/` で MSSP 向け統合ビュー (プレビュー) にアクセスする
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/address-unwanted-behaviors-mde"} -->
## Microsoft Defender for Endpointにおける望ましくない動作への対処 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/address-unwanted-behaviors-mde
- Service: defender-endpoint / onboard
- Article date: 2026-07-03
- Summary: 除外、インジケーター、およびその他の手法を使用して、Microsoft Defender for Endpointの誤検知、パフォーマンスの問題、アプリの非互換性に対処します。

Microsoft Defender for Endpointは、悪意のあるプロセスやファイルを防ぎ、検出するのに役立ちます。 生産性をそのまま維持しながら、組織を脅威から保護します。 次のような望ましくない動作が発生することがあります。

- **誤検知**: ファイルまたはプロセスが脅威ではないにもかかわらず、悪意のあるものとしてフラグが設定される
- **パフォーマンスの低下**: エンドポイント機能の特定のDefenderがアクティブな場合、アプリの実行速度が低下する
- **アプリケーションの非互換性**: エンドポイント機能の特定のDefenderがアクティブな場合、アプリが正しく動作しない

この記事では、これらの望ましくない動作に対処する方法について説明し、シナリオの例を示します。

注:

予期しない挙動の根本原因を十分に理解してから、指標や除外を作成してください。

### 不要な動作に対処するための一般的なプロセス

大まかに言うと、Defender for Endpoint で望ましくない動作に対処するためのプロセスは次のとおりです。

1. 望ましくない動作の原因となっている機能を特定します。 Microsoft Defender Antivirus、エンドポイント検出・応答、攻撃面削減(ASR)ルール、またはフォルダアクセス制御(CFA)などの設定ミスがあるかどうかを判断してください。 Microsoft Defender ポータルまたはデバイスで情報を使用します。

    | 場所 | 対処方法 |
    | --- | --- |
    | [Microsoft Defender ポータル](https://security.microsoft.com) | 何が起こっているかを特定するには、次の 1 つ以上のアクションを実行します。  - [アラートを調査する](https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue) - [高度なハンティングを使用する](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) - [レポートを表示する](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-protection-reports) |
    | デバイス上で | 問題を特定するには、次の 1 つ以上の手順を実行します。  - [パフォーマンス アナライザー ツールを使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus) - [イベント ログとエラー コードを確認する](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus) - [保護の履歴を確認する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-security-center-antivirus) |
2. 望ましくない動作を引き起こしている機能についての調査結果に応じて、以下のいずれかの行動を取ってください。

    - [Microsoft Defender ポータルでアラートを抑制する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-suppression-rules)
    - [カスタム修復アクションを定義する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-remediation-microsoft-defender-antivirus)
    - [分析のためにファイルを Microsoft に送信する](https://learn.microsoft.com/ja-jp/defender-endpoint/admin-submissions-mde)
    - [Microsoft Defender ウイルス対策の除外を定義する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)
    - [Defender for Endpoint のインジケーターを作成する](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-manage)

    タンパー保護は除外事項を修正または追加できるかどうかに影響を与えます。 [改ざん防止が有効になっている場合の動作に関するページ](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview#what-happens-when-tamper-protection-is-turned-on)を参照してください。
3. 変更によって問題が解決されたことを確認します。

### 望ましくない動作の例

次のシナリオ例は、除外とインジケーターを使用して対処できるケースを示しています。 除外の詳細については、「 [除外の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-overview)」を参照してください。

#### アプリケーションの実行時に Microsoft Defender ウイルス対策によってアプリが検出される

この場合、ユーザーが特定のアプリケーションを実行するたびに、Defender Antivirusはそのアプリケーションを潜在的な脅威として検出します。

**対処方法**:Microsoft Defender for Endpointの*許可*インジケーターを作成しましょう。 例えば、実行ファイルなどのファイルに対して、*許可*インジケーターを作成することができます。 [「ファイルのインジケーターを作成する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file)参照してください。

#### カスタムの自己署名アプリは、アプリケーションの実行時に Microsoft Defender ウイルス対策によって検出されます

このシナリオでは、Microsoft Defenderウイルス対策は、カスタム アプリを潜在的な脅威として検出します。 アプリは定期的に更新され、自己署名されています。

**対処方法**: 証明書やファイルの*許可*インジケーターを作成します。 次の記事をご覧ください。

- [証明書に基づいてインジケーターを作成する](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-certificates)
- [ファイルのインジケーターを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file)

#### カスタム アプリは、アプリケーションの実行時に悪意があると検出された一連のファイルの種類にアクセスします

この場合、カスタムアプリが一連のファイルの種類にアクセスし、Defender Antivirus はアプリケーションが実行されるたびにその一連のファイルの種類を悪意のあるものとして検出します。

**観察方法**: アプリケーションが実行されているときに、Microsoft Defenderウイルス対策で動作監視によって検出されます。

**対処方法**: ワイルドカードを含むファイルやパスの除外など、Microsoft Defenderウイルス対策の除外を定義します。 または、カスタム ファイル パスの除外を定義します。 次の記事をご覧ください。

- [Microsoft Defender for Endpoint での偽陽性/偽陰性に対処する](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-false-positives-negatives)
- [ファイル拡張子とフォルダーの場所に基づいて除外を構成して検証する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)

#### Microsoft Defender ウイルス対策によって "動作" 検出としてアプリケーションが検出される

このシナリオでは、Microsoft Defenderウイルス対策は、アプリケーションが脅威ではない場合でも、特定の動作のためにアプリケーションを検出します。

**対処方法**: プロセスの除外を定義します。 次の記事をご覧ください。

- [ファイル拡張子とフォルダーの場所に基づいて除外を構成して検証する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)
- [プロセスによって開かれたファイルの除外を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)

#### アプリは潜在的に不要なアプリケーションと見なされます

この場合、アプリが潜在的に不要なアプリケーション(PUA)として検出され、実行を許可したい場合です。

**対処方法**: アプリの除外を定義します。 次の記事をご覧ください。

- [PUA 保護からファイルを除外する](https://learn.microsoft.com/ja-jp/defender-endpoint/detect-block-potentially-unwanted-apps-microsoft-defender-antivirus#exclude-files-from-pua-protection)
- [ファイル拡張子とフォルダーの場所に基づいて除外を構成して検証する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)

#### アプリが保護されたフォルダーへの書き込みをブロックされる

このシナリオでは、正当なアプリは、制御されたフォルダー アクセスによって保護されているフォルダーへの書き込みがブロックされます。

**対処する方法**: アプリをコントロールされたフォルダー アクセスの*許可*リストに追加します。 [保護されたフォルダー内のファイルの変更をアプリに許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-configure#allow-apps-to-modify-files-in-protected-folders-in-the-windows-security-app)を参照してください。

#### Microsoft Defender ウイルス対策によってサード パーティ製アプリが悪意のあるアプリとして検出される

この場合、Defender Antivirus は、脅威ではないサードパーティのアプリを悪意のあるものとして検出します。

**対処方法**: 分析のためにアプリを Microsoft に送信します。 「[どうやってファイルを送信してMicrosoftに分析を依頼するのか?](https://learn.microsoft.com/ja-jp/defender-xdr/submission-guide#how-do-i-submit-a-file-to-microsoft-for-analysis)」をご覧ください。

#### Defender for Endpoint によってアプリが誤って検出され、悪意があると識別される

この場合、Defender Antivirusの[攻撃面削減(ASR)ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)が正当なアプリを悪意あるものとして検出します。 ASR ルール [\[JavaScript または VBScript によるダウンロードされた実行可能コンテンツの起動を](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-javascript-or-vbscript-from-launching-downloaded-executable-content) ブロックする] は、ユーザーがアプリを使用しようとしたときにダウンロードされたコンテンツをブロックします。

エンドポイントのDefenderで ASR ルール検出を表示する方法については、「[攻撃面の減少 (ASR) ルール アクティビティの監視](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor)」を参照してください。

**対処方法**: **攻撃面削減ルール** レポートを使って、検出、影響を受けたデバイス、影響を受けたファイルを確認してください。 レポートの [\[除外を追加\] タブ](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-report#manage-exclusions-on-the-add-exclusions-tab)から、影響を受けたファイルのフルファイルとパス情報をダウンロードすると、ASR ルールから除外できます。

ASR ルールの除外を構成する方法については、 [ASR ルールのファイルとフォルダーの除外に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)参照してください。

#### 他のアプリを起動するマクロを含むWordテンプレートはブロックされます

このシナリオでは、ASR ルール[の \[Office マクロからの Win32 API 呼び出しをブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-win32-api-calls-from-office-macros)する] は、ユーザーがマクロを含む Microsoft Word テンプレートから作成されたドキュメントを開き、それらのマクロが他のアプリケーションを起動したときに Microsoft Wordをブロックします。

エンドポイントのDefenderで ASR ルール検出を表示する方法については、「[攻撃面の減少 (ASR) ルール アクティビティの監視](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor)」を参照してください。

**対処方法**: **攻撃面削減ルール** レポートを使って、検出、影響を受けたデバイス、影響を受けたファイルを確認してください。 レポートの [\[除外を追加\] タブ](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-report#manage-exclusions-on-the-add-exclusions-tab)から、影響を受けたファイルのフルファイルとパス情報をダウンロードすると、ASR ルールから除外できます。

ASR ルールの除外を構成する方法については、 [ASR ルールのファイルとフォルダーの除外に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/admin-submissions-mde"} -->
## Microsoft Defender for Endpoint でファイルを送信する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/admin-submissions-mde
- Service: defender-endpoint
- Article date: 2026-07-02
- Summary: 統合された申請エクスペリエンスを使用して、疑わしいファイルとファイル ハッシュをMicrosoft Defender for Endpointから分析のためにMicrosoftに送信する方法について説明します。

Microsoft Defender for Endpointでは、管理者は統合提出機能を使ってファイルやファイルハッシュ(SHA)をMicrosoftに提出し、レビューを受けることができます。 統合された申請エクスペリエンスは、メール、URL、電子メールの添付ファイル、ファイルを 1 つの使いやすい送信エクスペリエンスで送信するためのワンストップ ショップです。 管理者は、Microsoft Defender ポータルまたは Microsoft Defender for Endpoint アラート ページを使用して、疑わしいファイルを送信できます。

### はじめに把握しておくべき情報

新しい統合申請エクスペリエンスは、プラン 2 のMicrosoft Defender XDRまたはMicrosoft Defender for Endpointを含むサブスクリプションで使用できます。

この記事の手順を実行するには、アクセス許可を割り当てる必要があります。 次のいずれかのオプションを使用します。

- Microsoft Defender for Endpoint 権限:

    - ファイルの送信 / ファイル ハッシュ: *アラートの調査* または *セキュリティ センターでセキュリティ設定を管理する*
    - 申請の表示: *データの表示 - セキュリティ操作*
- Microsoft Defenderの統一RBAC権限:

    - ファイル/ファイルハッシュの送信: *アラート(管理)* または *コアセキュリティ設定(管理)*
    - 送信内容を見る: *セキュリティデータの基本 (既読)*

詳細については、「 [送信ページを使用して、疑わしいスパム、フィッシング、URL、正当なメールの受信がブロックされ、電子メールの添付ファイルを Microsoft に送信する」を参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)。

### Defender ポータルから Microsoft にファイルまたはファイル ハッシュを送信する

以下の手順を使って、Defenderポータルの**提出**ページからファイルまたはファイルハッシュをMicrosoftに提出してください。

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、**[調査 & 応答]**&gt;**[アクション & 送信]**&gt;**[送信]** の順に選択します。 または、直接 [投稿ページ](https://security.microsoft.com/reportsubmission)にアクセスしてください。
2. [申請] ページ**で**、[**Files**] タブを選択します。
3. [**Files**] タブで、[**新しい申請の追加**] を選択します。

    [Image: [投稿一覧ページ] と [新しい投稿を追加] リンクを示すスクリーンショット。]
4. 「レビュー**のためにアイテムをMicrosoftに提出**する」ペインで、「**送信タイプ選択**」ドロップダウンリストから「**ファイル**」または**「ファイルハッシュ**」を選択してください。

    - **[Files**] を選択した場合は、次のオプションを構成します。

        - **ファイルを参照** を選択します。 開いたダイアログで、ファイルを見つけて選択し、[ **開く**] を選択します。 必要な回数だけこの手順を繰り返します。 フライアウトのパネルからエントリを削除するには、そのエントリの隣にある  を選択します。

            - すべてのファイルの最大合計サイズは 500 MB です。
            - アーカイブ ファイルを暗号化するには、パスワード '感染' を使用します。
        - **ファイルは以下のように分類されるべきでした**:以下の値のいずれかを選択してください:

            - **マルウェア** (偽陰性)
            - **望ましくないソフトウェア**
            - **クリーンする** (偽陽性)
        - **優先順位を選択してください**: 以下のいずれかの値を選択してください:

            - **低 - 一括ファイルまたはファイル ハッシュの送信**
            - **中 - 標準送信**
            - **高 - 即時の注意が必要** です (1 日あたり最大 3 つ)
        - **Microsoft のノート (省略可能)**: 省略可能なメモを入力します。
        - **Microsoft とフィードバックと関連コンテンツを共有する**: プライバシーに関する声明を読み、このオプションを選択します。

        [Image: 「レビューのためにMicrosoftにアイテムを送信」のパネルを示すスクリーンショットです。]
    - **[ファイル ハッシュ**] を選択した場合は、次のオプションを構成します。

        - 空欄にファイルのハッシュ値を入力してください。例えば、`AA11BB22CC33DD44EE55FF66AA77BB88CC99DD00BB22CC33DD44EE55FF66AA77`。 次に **Enter** キーを選択します。 必要な回数だけこの手順を繰り返します。 フライアウトのパネルからエントリを削除するには、そのエントリの隣にある  を選択します。
        - **ファイルは以下のように分類されるべきでした**:以下の値のいずれかを選択してください:

            - **マルウェア** (偽陰性)
            - **望ましくないソフトウェア**
            - **クリーンする** (偽陽性)
        - **Microsoft のノート (省略可能)**: 省略可能なメモを入力します。
        - **Microsoft とフィードバックと関連コンテンツを共有する**: プライバシーに関する声明を読み、このオプションを選択します。

        [Image: ファイル ハッシュ付きの「Microsoft にレビュー用アイテムを送信する」ペインのスクリーンショットです。]
5. **[レビューに向けて Microsoft に項目を送信する]** ウィンドウで作業を終えたら、**[送信]** を選択します。

[**申請**] ページの **[Files**] タブに戻ると、申請が表示されます。

投稿の詳細を見るには、 **投稿名**の横にあるチェックボックス以外の行のどこかをクリックして投稿を選択してください。 送信の詳細は、開いた [詳細] ペインに表示されます。

### Defender ポータルの [アラート] ページから Microsoft にアイテムを報告する

Defender ポータルの [アラート] ページからMicrosoftするアイテムをレポートするには、次の手順に従います。

1. Microsoft Defenderポータルでは、調査・対応インシデント & アラートアラートに移動します。 または、 [アラートページ](https://security.microsoft.com/alerts)に直接アクセスしてください。
2. [アラート] ページ **で** 、レポートするファイルを含むアラートを見つけます。 たとえば、[**Filter**] を選択し、[**サービス/検出ソース**&gt;**Microsoft Defender for Endpoint**] を選択できます。
3. **[アラート名]** 値の横にあるチェックボックス以外の行のどこかをクリックして、リストからアラートを選択します。
4. 開いた [詳細] ペインで、&gt;**[レビューに向けて Microsoft に項目を送信する]** を選択します。

    [Image: アラート キュー内のアイテムを Microsoft にレビュー用として送信するためのペインを示すスクリーンショットです。]
5. **項目を Microsoft に送信してレビューを受ける** ペインで利用可能なオプションは、Defender ポータルからファイルまたはファイル ハッシュを Microsoft に送信する で説明されているものと同じです。

    唯一の違いは、Microsoft が申請を調査するのに役立つ JSON ファイルを添付するために選択できる **[アラート ストーリーを含める]** オプションです。

    [Image: 申請の種類を指定し、必要なフィールドに入力する方法を示すスクリーンショット。]

    **[レビューに向けて Microsoft に項目を送信する]** ウィンドウで作業を終えたら、**[送信]** を選択します。

送信は、[送信ページ](https://security.microsoft.com/reportsubmission?viewid=file)の **[ファイル]** タブに表示されています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/adv-tech-of-mdav"} -->
## Microsoft Defender Antivirusの中核にある先進技術 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/adv-tech-of-mdav
- Service: defender-endpoint / ngp
- Article date: 2025-01-24
- Summary: Microsoft Defender Antivirusは、クライアントおよびクラウドエンジン、機械学習、行動監視を活用し、リアルタイムで脅威を阻止します。 これらの技術について学びましょう。

Microsoft Defender ウイルス対策と、それを支える複数のエンジンは、その内部で高度な検出および防止テクノロジーを実現し、次の図に示すように、さまざまな脅威や攻撃手法を複数の段階で検出して阻止します。

[Image: 次世代の保護エンジンと、クラウドとクライアント デバイスの間の動作を示す図。]

これらのエンジンの多くはクライアントに組み込まれており、ほとんどの脅威に対する高度な保護をリアルタイムで提供します。

これらの次世代の保護エンジンは、 [業界最高の](https://learn.microsoft.com/ja-jp/defender-xdr/top-scoring-industry-tests) 検出およびブロック機能を提供し、保護が次のことを保証します。

- **正確**: 一般的な脅威と高度な脅威の両方。多くは保護を通過するように設計されており、検出され、ブロックされます。
- **リアルタイム**: 脅威がデバイスに侵入するのを防ぎ、検知した時点でリアルタイムに阻止され、通常は数ミリ秒以内に検出・修復されます。
- **インテリジェント**: クラウド、機械学習 (ML)、および Microsoft の業界をリードする光学の力を通じて、保護が強化され、新しい未知の脅威に対してさらに効果的になります。

### ハイブリッド検出と保護

Microsoft Defenderウイルス対策では、ハイブリッド検出と保護が行われます。 検出と保護はまずクライアントデバイス上で行われ、新たに発生する脅威に対してクラウドと連携して動作するため、より迅速かつ効果的な検出と保護が可能になります。

クライアントが未知の脅威に遭遇すると、メタデータやファイル自体をクラウド保護サービスに送信します。 より高度な防御は、新たな脅威をリアルタイムで分析し、複数の信号源からの信号を統合します。

| クライアント側 | クラウド内 |
| --- | --- |
| **機械学習 (ML) エンジン** 軽量機械学習モデルのセットは、ミリ秒単位で判定を行います。 これらのモデルには、攻撃者によって一般的に悪用される特定のファイルの種類用に構築された特殊なモデルと機能が含まれます。 例としては、ポータブル実行ファイル(PE)、PowerShell、Officeマクロ、JavaScript、PDFファイル向けに作られたモデルがあります。 | **メタデータ ベースの ML エンジン** 専門的なMLモデルは、クライアントから送られた疑わしいファイルの特徴量化された記述を分析します。 これらのモデルには、ファイルタイプ固有のモデル、特徴特有のモデル、敵対的攻撃に対して堅牢な[単調モデル](https://www.microsoft.com/security/blog/2019/07/25/new-machine-learning-model-sifts-through-the-good-to-unearth-the-bad-in-evasive-malware/)が含まれます。 積み上げアンサンブル分類子は、これらのモデルの結果を結合して、ファイルの事前実行を許可またはブロックするためのリアルタイムの判定を行います。 |
| **動作監視エンジン** 動作監視エンジンは、実行後の潜在的な攻撃を監視します。 これは、実行時の動作シーケンスを含むプロセスの動作を観察し、事前に定義されたルールに基づいて特定の種類のアクティビティを識別およびブロックします。 | **動作ベースの ML エンジン** 疑わしい動作シーケンスと高度な攻撃手法は、リアルタイム クラウド ML モデルを使用してプロセス ツリーの動作を分析するためのトリガーとしてクライアントで監視されます。 監視される攻撃手法は、攻撃、昇格、永続化から横方向の移動や流出まで、攻撃チェーン全体に及びます。 |
| **メモリ スキャン エンジン** このエンジンは、実行中のプロセスによって使用されるメモリ領域をスキャンして、コードの難読化によって隠れている可能性のある悪意のある動作を公開します。 | **マルウェア対策スキャン インターフェイス (AMSI) と連携する機械学習エンジン** クライアント側モデルとクラウド側モデルのペアは、スクリプト動作の事前および実行後の高度な分析を実行して、ファイルレス攻撃やメモリ内攻撃などの高度な脅威をキャッチします。 これらのモデルには、PowerShell、JavaScript、VBScript、Office VBA マクロなど、対象となる各スクリプト エンジンのモデルのペアが含まれます。 統合には、スクリプトエンジン上での動的コンテンツコールと動作計測の両方が含まれます。 |
| **AMSI 統合エンジン** アプリ内に深く統合されたエンジンにより、[AMSI](https://learn.microsoft.com/ja-jp/windows/desktop/AMSI/antimalware-scan-interface-portal) を通じてファイルレス攻撃やメモリ内攻撃を検出し、コード難読化を無効化できます。 この統合により、クライアント側のスクリプトの悪意のある動作がブロックされます。 | **ファイル分類 ML エンジン** マルチクラスの深層ニューラルネットワーク分類器はファイルの全内容を調べることで、より詳細な分析を要する攻撃に対する追加の防御層を提供します。 疑わしいファイルは実行から保持され、分類のためにクラウド保護サービスに送信されます。 数秒以内に、フル コンテンツディープ ラーニング モデルによって分類が生成され、クライアントに応答してファイルを許可またはブロックします。 |
| **ヒューリスティック エンジン** ヒューリスティック ルールは、既知の悪意のある特性と類似点を持つファイル特性を特定し、既知の脅威の新しい脅威または変更されたバージョンをキャッチします。 | **爆発ベースの ML エンジン** 疑わしいファイルはサンドボックス内で爆発します。 ディープ ラーニング分類子は、観察された動作を分析して攻撃をブロックします。 |
| **エミュレーション エンジン** エミュレーション エンジンは、マルウェアを動的に開梱し、実行時の動作を調べます。 コンテンツの動的エミュレーションとエミュレーション終了時のエミュレーション中の動作とメモリ コンテンツの両方をスキャンすると、マルウェア パッカーが倒され、ポリモーフィックなマルウェアの動作が公開されます。 | **レピュテーション機械学習エンジン** 悪意のある URL、ドメイン、電子メール、ファイルにリンクされている脅威をブロックするために、Microsoft 全体からドメインエキスパートの評判ソースとモデルが照会されます。 ソースには、URL 評判モデル用の Windows Defender SmartScreen と、電子メール添付ファイルの専門知識に関する Defender for Office 365 、Microsoft インテリジェント セキュリティ グラフを通じた他の Microsoft サービスなどがあります。 |
| **ネットワーク エンジン** ネットワーク アクティビティは、脅威からの悪意のあるアクティビティを特定して停止するために検査されます。 | **スマート ルール エンジン** 専門家が作成したスマート ルールは、研究者の専門知識と脅威に関する集合的な知識に基づいて脅威を特定します。 |
| **CommandLine スキャン エンジン** このエンジンは、すべてのプロセスのコマンドラインを実行する前にスキャンします。 プロセスのコマンドラインが悪意があると検出された場合、実行はブロックされます。 | **CommandLine ML エンジン** 複数の高度な ML モデルが、クラウド内の疑わしいコマンドラインをスキャンします。 コマンド ラインが悪意があると検出された場合、クラウドは、対応するプロセスの開始をブロックするシグナルをクライアントに送信します。 |

詳細については、「[Microsoft 365 Defender が 2023 MITRE Engenuity ATT&CK® Evaluations: Enterprise で 100% の保護カバレッジを実証](https://www.microsoft.com/security/blog/2023/09/20/microsoft-365-defender-demonstrates-100-percent-protection-coverage-in-the-2023-mitre-engenuity-attck-evaluations-enterprise/)」をご覧ください。

### 次世代保護が他の Defender for Endpoint 機能とどのように連携するか

ハードウェア ベースの分離、アプリケーション制御、エクスプロイト保護、ネットワーク保護、制御されたフォルダー アクセス、[攻撃面の縮小 (ASR) 規則](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview)、ネットワーク ファイアウォールなどの高度な機能を含む攻撃[面の削減](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)と共に、[次世代の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)エンジンはMicrosoft Defender for Endpointは、デバイスに侵入してネットワークを侵害する前に攻撃を停止します。

Microsoft の多層防御ソリューションの一環として、これらのエンジンの優れたパフォーマンスは、ウイルス対策検出やその他の次世代保護機能がエンドポイントの検出と対応、自動調査と修復、高度なハンティングを強化する[Microsoft Defender for Endpoint統合エンドポイント](https://www.microsoft.com/security/business/endpoint-security/microsoft-defender-endpoint)保護に蓄積されます。脅威と脆弱性の管理、マネージド脅威ハンティング サービス、およびその他の機能。

これらの保護[は、最新](https://www.microsoft.com/security/business/siem-and-xdr/microsoft-defender-xdr)の職場向けの Microsoft の包括的でエンドツーエンドのセキュリティ ソリューションであるMicrosoft Defender XDRを通じてさらに強化されます。 Microsoft Defender XDR は、[Microsoft のセキュリティ テクノロジ全体にわたるシグナル共有と修復のオーケストレーション](https://techcommunity.microsoft.com/t5/Security-Privacy-and-Compliance/Announcing-Microsoft-Threat-Protection/ba-p/262783)を通じて、ID、エンドポイント、メールとデータ、アプリ、インフラストラクチャを保護します。

### メモリ保護とメモリ スキャン

Microsoft Defender ウイルス対策 (MDAV) は、さまざまなエンジンでメモリ保護を提供します。

| クライアント | クラウド |
| --- | --- |
| 動作の監視 | 動作ベースの機械学習 |
| マルウェア対策スキャン インターフェイス (AMSI) の統合 | AMSI と組み合わせた機械学習 |
| エミュレーション | 爆発ベースの機械学習 |
| メモリ スキャン | 該当なし |

メモリベースの攻撃を防ぐのに役立つ追加のレイヤーは、ASR ルールを使用して [Office アプリケーションが他のプロセスにコードを挿入できないようにすることです](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-applications-from-injecting-code-into-other-processes)。

### よく寄せられる質問

#### Microsoft Defender ウイルス対策は、1 か月にいくつのマルウェアの脅威をブロックしますか?

[毎月 50 億の脅威がデバイスに対して行われます](https://www.microsoft.com/security/blog/2019/05/14/executing-vision-microsoft-threat-protection/)。

#### Microsoft Defenderウイルス対策メモリ保護はどのように役立ちますか?

Microsoft Defender ウイルス対策のメモリ攻撃対策がどのように役立つかを知るには、「[Windows Defender for Endpoint を使用した反射 DLL 読み込みの検出](https://www.microsoft.com/security/blog/2017/11/13/detecting-reflective-dll-loading-with-windows-defender-atp/)」をご覧ください。

#### 1 つの特定の地理的領域で検出/防止に重点を置いてますか?

いいえ、すべての地理的リージョン (南北アメリカ、EMEA、APAC) にいます。

#### あなたは皆、特定の業界に焦点を当てていますか?

私たちはすべての業界に焦点を当てています。

#### 検出/保護には人間のアナリストが必要ですか?

ペネトレーション テストでは、侵害前にウイルス対策エンジン単体がどの程度攻撃を防げるのかを確認するため、検出/保護に人間のアナリストが介在しない条件でのテストと、人間のアナリストが介在する条件でのテストを分けて実施する必要があります。 マネージド拡張検出および応答サービス[Microsoft Defender Experts for XDR](https://learn.microsoft.com/ja-jp/defender-xdr/dex-xdr-overview)追加して、SOC を強化できます。

これらのエンジンの***継続的かつ反復的な改良***により、マルウェアの最新の亜種や新たな攻撃手法を検出する効果がますます高まります。 これらの機能強化は [、業界のテストで一貫したトップ スコアで](https://learn.microsoft.com/ja-jp/defender-xdr/top-scoring-industry-tests)表示されますが、さらに重要なのは、 [脅威やマルウェアの発生](https://www.microsoft.com/security/blog/2018/03/07/behavior-monitoring-combined-with-machine-learning-spoils-a-massive-dofoil-coin-mining-campaign/) が停止し、 [より多くの顧客が保護される](https://www.microsoft.com/security/blog/2018/03/22/why-windows-defender-antivirus-is-the-most-deployed-in-the-enterprise/)という点です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/advanced-features"} -->
## Microsoft Defender for Endpoint の高度な機能を構成 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/advanced-features
- Service: defender-endpoint / onboard
- Article date: 2026-09-15
- Summary: ブロックモードでのEDR、改ざん防止、ライブレスポンス、攻撃妨害、カスタムネットワークインジケーターなど、高度なDefender for Endpoint機能を設定します。

環境内のMicrosoftセキュリティ製品に応じて、エンドポイントの高度な機能に対して次のDefenderを構成できます。

### 高度な機能を有効にする

Microsoft Defender ポータルで高度な機能を有効または無効にするには:

1. [Microsoft Defender ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077139)に移動し、サインインします。
2. ナビゲーション ウィンドウで、 **設定**&gt;**Endpoints**&gt;**Advanced 機能を**選択します。
3. 設定したい詳細機能を選択し、 **オン** か **オフ**を選択します。
4. **[環境設定の保存]** を選択します。

次の高度な機能を使用して、潜在的に悪意のあるファイルから保護を強化し、セキュリティ調査中により良い分析情報を得ることができます。

### スコープ付きデバイス グループ内への関連付けを制限する

スコープ付きデバイス グループの関連付け設定は、ローカル SOC 操作で、アクセスできるデバイス グループのみにアラートの関連付けを制限するシナリオに使用できます。 スコープ付きデバイス グループの関連付け設定が有効になっている場合、クロスデバイス グループが 1 つのインシデントと見なされなくなったアラートで構成されるインシデント。 ローカル SOC は、関連するデバイス グループのいずれかにアクセスできるため、インシデントに対してアクションを実行できます。

Global SOC では、1 つのインシデントではなく、デバイス グループ別の複数の異なるインシデントと見なされます。 この設定を有効にすることは、organization全体のインシデント相関関係の利点を上回る場合を除き、お勧めしません。

注:

- この設定を変更すると、将来のアラートの相関関係にのみ影響します。
- デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。

### ブロック モードで EDR を有効にする

ブロック モードのエンドポイントの検出と応答 (EDR) では、Microsoft Defender Antivirus がパッシブ モードで実行されている場合でも、悪意のあるアーティファクトから保護できます。 ブロック モードの EDR が有効になっていると、デバイスで検出された悪意のある成果物または動作がブロックされます。 ブロック モードの EDR は、侵害後に検出された悪意のある成果物を修復するためにバックグラウンドで機能します。

### アラートを自動的に解決する

自動解決アラート設定を有効にして、脅威が見つからなかったか、検出された脅威が修復された場所のアラートを自動的に解決します。 アラートを自動解決しない場合は、この機能を手動で無効にする必要があります。

注:

- 自動解決アクションの結果は、デバイスで検出されたアクティブなアラートに基づくデバイス リスク レベルの計算に影響する可能性があります。
- セキュリティ運用アナリストが手動でアラートの状態を *進行中* または *解決*済みに設定しても、自動解決機能はそれを上書きしません。

### ファイルの許可またはブロックの設定を構成する

この機能を使用するには、組織が次の要件を満たしている必要があります。

- Microsoft Defenderウイルス対策は、アクティブなマルウェア対策ソリューションです。
- クラウドベースの保護が有効になっています。

この機能を使用すると、ネットワーク内の有害なファイルをブロックできます。 ファイルをブロックすると、組織内のデバイスでファイルの読み取り、書き込み、または実行を行うことはできません。

**許可またはブロック**ファイルをオンにするには:

1. Microsoft Defender ポータルで、**設定**&gt;**エンドポイント**&gt;**全般**&gt;**高度な機能**&gt;**ファイルを許可またはブロックする** を選択します。
2. **オン**か**オフ**の設定を選んでください。

    [Image: スクリーンショットはEndpoints画面を示しています。]
3. **[環境設定の保存]** を選択します。

この機能を有効にすると、ファイルのプロファイル ページの [[インジケーターの追加](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-file-alerts#allow-or-block-file)] タブからファイルを**ブロック**できます。

### 重複する可能性のあるデバイス レコードを非表示にする

この機能をオンにすると、重複するデバイス レコードが非表示になり、各デバイスの最も正確なデータのみが表示されます。 重複はさまざまな理由で発生する可能性があります。 たとえば、デバイス検出によってネットワークがスキャンされ、既にオンボードされているか、最近オフボードされたデバイスが見つかる場合があります。

この機能は、ホスト名と最後に表示された時刻によって重複を照合します。 デバイス インベントリ、Microsoft Defender 脆弱性の管理 ページ、およびコンピューター データのパブリック API から非表示になります。 最も正確なレコードは表示されます。 重複項目は、グローバル検索、高度なハンティング、アラート、インシデント ページに引き続き表示されます。

この設定は既定でオンであり、テナント全体に適用されます。 重複するレコードを表示するには、機能を手動でオフにします。

### カスタム ネットワーク インジケーターを構成する

カスタムネットワークインジケーターをオンにすると、IPアドレス、ドメイン、URLのインジケーターを作成し、カスタムインジケーターリストに基づいてそれらが許可またはブロックされるかを判断できます。

この機能を使用するには、デバイスがバージョン 1709 以降Windows 10実行されているか、Windows 11されている必要があります。

詳細については、「 [インジケーターの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)」を参照してください。

注:

ネットワーク保護は、Defender for Endpoint データ用に選択した場所の外部にある可能性がある場所で要求を処理する評価サービスを利用します。

### 改ざん防止を有効にする

サイバー攻撃中に、攻撃者はデバイスのウイルス対策保護などのセキュリティ機能を無効にしようとする可能性があります。 これにより、データへのアクセス、マルウェアのインストール、ID とデバイスの悪用が行われます。 改ざん防止Microsoft Defenderウイルス対策をロックし、アプリやその他の方法によってセキュリティ設定が変更されないようにします。

改ざん防止の設定方法などの詳細については、 [タンパー防止の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)をご覧ください。

### ユーザーの詳細の表示を有効にする

ユーザーアカウントエンティティを調査する際に、Microsoft Entra IDに保存されているユーザー情報を見るために「ユーザー詳細表示」機能をオンにしてください。 詳細にはユーザーの写真、名前、役職、部署情報が含まれます。 ユーザー アカウント情報は、次のビューで確認できます。

- アラートキュー
- [デバイスの詳細] ページ

詳細については、「 [ユーザー アカウントを調査する](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-user)」を参照してください。

### Skype for Business統合の構成

Skype for Business統合を有効にすると、Skype for Business、電子メール、または電話を使用してユーザーと通信できます。 Skype for Business統合は、ユーザーと通信してリスクを軽減する必要がある場合に便利です。

注:

デバイスがネットワークから分離されている場合は、Outlook と Skype の通信を有効にして、ユーザーがネットワークから切断されている間にユーザーとの通信を許可するポップアップが表示されます。 OutlookおよびSkype通信オプションは、デバイスが分離モードの場合にのみ適用されます。

### Microsoft Defender for Cloud Apps を統合のために構成する

Microsoft Defender for Cloud Apps統合を有効にすると、エンドポイント信号のDefenderがMicrosoft Defender for Cloud Appsに転送され、クラウド アプリケーションの使用状況をより詳細に把握できるようになります。 転送されたデータは、Defender for Cloud Apps データと同じ場所に格納および処理されます。

詳細については、「[Microsoft Defender for Cloud Appsの概要](https://learn.microsoft.com/ja-jp/defender-cloud-apps/what-is-defender-for-cloud-apps)」を参照してください。

### Web コンテンツのフィルター処理を構成する

不要なコンテンツを含むウェブサイトへのアクセスをブロックし、すべてのドメインにわたるウェブアクティビティを追跡します。 [Microsoft Defender for Endpointセキュリティ ベースライン](https://devicemanagement.microsoft.com/#blade/Microsoft_Intune_Workflows/SecurityBaselineSummaryMenu/overview/templateType/2)をデプロイする前に、ネットワーク保護がブロック モードになっていることを確認します。 ブロックする Web コンテンツ カテゴリを指定するには、 [Web コンテンツ フィルタリング ポリシーを作成します](https://security.microsoft.com/preferences2/web_content_filtering_policy)。

### 統合監査ログを有効にする

Microsoft Purview で検索すると、セキュリティとコンプライアンス チームが重要な監査ログ イベント データを表示して、分析情報を得てユーザー アクティビティを調査できます。 ユーザーや管理者が監査対象の活動を行うと、監査記録が生成され、組織のMicrosoft 365監査ログに保存されます。 詳細については、「 [監査ログを検索する」を](https://learn.microsoft.com/ja-jp/purview/audit-search)参照してください。

### デバイスの検出を有効にする

追加のアプライアンスや煩雑なプロセス変更なしで、企業ネットワークに接続された管理されていないデバイスを見つけることができます。 オンボードデバイスを使用すると、ネットワーク内のアンマネージド デバイスを見つけ、脆弱性とリスクを評価できます。 詳細については、「 [デバイスの検出](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery)」を参照してください。

注:

いつでもフィルタを適用して、管理対象外のデバイスをデバイス インベントリ リストから除外できます。 API クエリのオンボーディング ステータス列を使用して、管理されていないデバイスを除外することもできます。

### 検疫済みファイルをダウンロードする

隔離されたファイルを安全かつコンプライアンスに準拠した場所にバックアップし、隔離から直接ダウンロードできるようにしましょう。 [ **ファイルのダウンロード** ] ボタンは、常にファイル ページで使用できます。 既定では、検疫済みファイルのダウンロード設定が有効になっています。 詳細は「 [隔離ファイルのダウンロード](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-file-alerts#download-quarantined-files)」をご覧ください。

### Defender ポータルでデバイスをオンボードする際は、簡素化された接続を既定にする

この設定により、 [合理化された接続が](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity) 、サポートされているオペレーティング システムの既定のオンボード パッケージになります。 標準パッケージは引き続き利用できますが、オンボーディングページで選択する必要があります。

### ライブ応答を有効にする

適切なアクセス許可を持つユーザーがデバイスでライブ応答セッションを開始できるように、この機能を有効にします。

ライブ応答のロールを割り当てるには、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

### サーバーのライブ応答を有効にする

適切なアクセス許可を持つユーザーがサーバーでライブ応答セッションを開始できるように、この機能を有効にします。

ロールの割り当ての詳細については、「ロールの [作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

### ライブ応答で署名されていないスクリプトの実行を許可する

この機能を有効にすると、ライブ応答セッションで署名されていないスクリプトを実行できます。

### 自動攻撃の中断を構成する

自動攻撃中断は、攻撃者が制御している侵害済み資産を封じ込めることで、攻撃を阻止します。 これにより、水平方向の移動が早期に制限され、攻撃によるコストと生産性の損失が削減されます。 セキュリティ運用チームは、問題の調査、修正、資産のオンライン復帰を完全に制御できます。 詳細については、「[Microsoft Defenderでの自動攻撃の中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)」を参照してください。

### エンドポイント アラートを Microsoft コンプライアンス センターと共有する

エンドポイント アラート共有設定は、エンドポイント セキュリティ アラートとそのトリアージ状態をMicrosoft Purview ポータルに送信します。 これらのアラートを活用して、インサイダーリスク管理ポリシーを改善し、損害が発生する前に内部リスクに対処することができます。 転送されたデータは、Office 365 データと同じ場所に格納されます。

インサイダーリスク管理設定で[ポリシーインジケーター](https://learn.microsoft.com/ja-jp/purview/insider-risk-management-settings-policy-indicators)を設定すると、Defender for Endpointは該当ユーザーに対してインサイダーリスク管理担当者とアラートを共有します。

### Microsoft Intune接続を構成する

エンドポイントのDefenderを[Microsoft Intune](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/what-is-intune)と統合して、[デバイスのリスクベースの条件付きアクセスを有効にすることができます](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/advanced-threat-protection)。 [条件付きアクセスを構成](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-conditional-access)するときに、エンドポイントのDefenderは、ポリシーの適用に役立つデバイス データを Intune と共有します。

この統合にはMicrosoft Intuneが必要です。 IntuneはMicrosoft Defender for Endpointの一部ではない別の製品です。 すべてのサブスクリプションに含まれているわけではありません。 Defender for Endpoint、Intune、Microsoft Entra 条件付きアクセスをサポートするライセンスが必要です。 詳細については、[Microsoft Intune](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)ライセンスおよび[条件付きアクセスポリシーライセンス要件](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview#license-requirements)をご覧ください。

重要

この統合は、Intune とエンドポイントのDefenderの両方で有効にする必要があります。 詳細な手順については、「[エンドポイントのDefenderで条件付きアクセスを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-conditional-access)」を参照してください。

この機能には、次のものが必要です。

- Intune で管理されている Windows デバイスが[Microsoft Entra 参加済み](https://learn.microsoft.com/ja-jp/azure/active-directory/devices/concept-azure-ad-join/)である、アクティブな Microsoft Intune 環境。

### 認証済みテレメトリを有効にする

認証されたテレメトリ **を有効に** して、ダッシュボードへのテレメトリのなりすましを防ぐことができます。

### プレビュー機能を有効にする

Defender for Endpoint プレビュー リリースの新機能について説明します。

プレビュー エクスペリエンスを有効にして、今後の機能をお試しください。 今後の機能にアクセスでき、機能が一般に利用可能になる前にフィードバックを提供して全体の体験を向上させることができます。

プレビュー機能が既に有効になっている場合は、メインのDefender XDR設定から設定を管理します。

詳細については、「[Microsoft Defender XDR プレビュー機能](https://learn.microsoft.com/ja-jp/defender-xdr/preview)」を参照してください。

### エンドポイント攻撃通知の構成

[エンドポイント攻撃通知](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-attack-notifications)により、Microsoft はエンドポイント データ内の重大な脅威を検出できるようになります。 脅威は緊急性と影響によってランク付けされます。

電子メール、コラボレーション、ID、クラウド アプリ、エンドポイントにまたがる脅威など、Microsoft Defender XDR全体でプロアクティブなハンティングを行う場合は、[Microsoft Defender Experts の使用を開始します](https://aka.ms/DefenderExpertsForHuntingGetStarted)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/aggregated-reporting"} -->
## Microsoft Defender for Endpoint における集約レポート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/aggregated-reporting
- Service: defender-endpoint
- Article date: 2026-11-12
- Summary: 集計レポートを有効にして、Microsoft Defender for Endpointで重要なテレメトリを収集する方法について説明します。

集計されたレポートは、Microsoft Defender for Endpointでのイベント レポートに関する制約に対処します。 集約されたレポートでは、重要なイベント プロパティを保持しながら、報告されるイベントのサイズを大幅に削減するために、シグナル レポート間隔が拡張されます。

Defender for Endpoint は、収集されたデータのノイズを減らし、製品のパフォーマンスと効率のバランスを取りながら、信号対ノイズ比を向上させます。 このバランスを維持するためにデータ収集が制限されます。

集約されたレポートを使用すると、Defender for Endpoint は、調査および脅威ハンティング アクティビティに不可欠なすべての重要なイベント プロパティが継続的に収集されるようにします。 これは、レポート間隔を 1 時間延長することで行われます。これにより、報告されるイベントのサイズが縮小され、効率的で貴重なデータ収集が可能になります。

集計レポートが有効になっている場合は、調査やハンティング アクティビティに使用できる、低効果テレメトリを含む、サポートされているすべてのイベントの種類の概要を照会できます。

### 前提条件

集計レポートを有効にする前に、次の要件を満たす必要があります。

- 高度な機能を有効にするアクセス許可
- サポートされるオペレーティング システム

    - Windows 10 (20H2、21H1、21H2)
    - Windows 11 (22H2、Enterprise)
    - Windows Server 2019 以降
    - Windows Server バージョン 20H2 または Azure Stack HCI OS バージョン 23H2 以降
    - クライアント バージョン: Windows バージョン 24H 以降

### 集計レポートを有効にする

集約レポートを有効にするには、「**設定**&gt;**エンドポイント**&gt;**詳細機能**」に移動してください。 **集計レポート機能**を有効にしてください。

[Image: Microsoft Defender ポータルの設定ページに表示された集計レポート トグルのスクリーンショット。]

集約報告が有効になると、集約報告が利用可能になるまでに最大7日かかることがあります。 その後、機能がオンになった後に、新しいデータのクエリを開始できます。

集計レポートをオフにすると、変更が適用されるまでに数時間かかります。 以前に収集されたすべてのデータは残ります。

### 集計レポートのクエリ

集計レポートでは、次のイベントの種類がサポートされています。

| アクションの種類 | 高度なハンティング テーブル | デバイス タイムラインプレゼンテーション | プロパティ |
| --- | --- | --- | --- |
| FileCreatedAggregatedReport | DeviceFileEvents | {ProcessName} が {Occurrences} {FilePath} ファイルを作成しました | 1. ファイル パス  2. ファイル拡張子  3. プロセス名 |
| ファイル名変更集計レポート | DeviceFileEvents | {ProcessName} の名前が {Occurrences} {FilePath} ファイルに変更されました | 1. ファイル パス  2. ファイル拡張子  3. プロセス名 |
| ファイル変更集計レポート | DeviceFileEvents | {ProcessName} が {Occurrences} {FilePath} ファイルを変更しました | 1. ファイル パス  2. ファイル拡張子  3. プロセス名 |
| ProcessCreatedAggregatedReport | DeviceProcessEvents | {InitiatingProcessName} が {ProcessName} プロセスを {Occurrences} 個作成しました | 1. プロセスコマンド ラインの開始  2. プロセス SHA1 の開始  3。 プロセス ファイル パスの開始  4. コマンド ライン  5 を処理します。 SHA1  6 を処理します。 フォルダー パス |
| 接続成功集計レポート | DeviceNetworkEvents | {InitiatingProcessName} が {RemoteIP}:{RemotePort} との {Occurrences} 接続を確立しました | 1. プロセス名の開始  2. ソース IP  3。 リモートIP  4。 リモート ポート |
| 接続失敗集計レポート | DeviceNetworkEvents | {InitiatingProcessName} が {RemoteIP:RemotePort} との {Occurrences} 接続を確立できませんでした | 1. プロセス名の開始  2. ソース IP  3。 リモートIP  4。 リモート ポート |
| ログオン成功集計レポート | DeviceLogonEvents | {Occurrences} {LogonType} {UserName}\{DomainName} によるログオン | 1. ターゲット ユーザー名  2. ターゲット ユーザー SID  3。 ターゲット ドメイン名  4. ログオンの種類 |
| ログオン失敗集計レポート | DeviceLogonEvents | {Occurrences}{UserName}\{DomainName} によって {LogonType} ログオンが失敗しました | 1. ターゲット ユーザー名  2. ターゲット ユーザー SID  3。 ターゲット ドメイン名  4. ログオンの種類 |

注:

集約されたレポートを有効にすると、シグナルの可視性が向上します。これは、Defender for Endpoint の高度なハンティング テーブルを SIEM またはストレージ ソリューションにストリーミングする場合に、ストレージ コストが高くなる可能性があります。

集計レポートを使用して新しいデータにクエリを実行するには:

1. 「**調査と対応**」&gt;**検出**&gt;**カスタム検出ルール**に進みます。
2. 集計レポートの影響を受ける可能性がある [既存のルールとクエリ](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules) を確認および変更します。
3. 必要に応じて、新しいアクションの種類を組み込む新しいカスタム ルールを作成します。
4. **[高度なハンティング**] ページに移動し、新しいデータに対してクエリを実行します。

集計されたレポートを含む高度なハンティング クエリ結果の例を次に示します。

[Image: 集約されたレポートを含む高度なハンティング クエリの結果のスクリーンショット。]

### 高度なハンティング クエリのサンプル

次の KQL クエリを使用して、集計レポートを使用して特定の情報を収集できます。

#### ノイズの多いプロセス アクティビティのクエリ

次のクエリでは、悪意のあるシグナルと相関する可能性がある、ノイズの多いプロセス アクティビティが強調表示されています。

```kusto
DeviceProcessEvents
| where Timestamp > ago(1h)
| where ActionType == "ProcessCreatedAggregatedReport"
| extend uniqueEventsAggregated = toint(todynamic(AdditionalFields).uniqueEventsAggregated)
| project-reorder Timestamp, uniqueEventsAggregated, ProcessCommandLine, InitiatingProcessCommandLine, ActionType, SHA1, FolderPath, InitiatingProcessFolderPath, DeviceName
| sort by uniqueEventsAggregated desc
```

#### ログイン試行の失敗の繰り返しに関する照会

次のクエリは、サインイン試行エラーの繰り返しを識別します。

```kusto
DeviceLogonEvents
| where Timestamp > ago(30d)
| where ActionType == "LogonFailedAggregatedReport"
| extend uniqueEventsAggregated = toint(todynamic(AdditionalFields).uniqueEventsAggregated)
| where uniqueEventsAggregated > 10
| project-reorder Timestamp, DeviceId, uniqueEventsAggregated, LogonType, AccountName, AccountDomain, AccountSid
| sort by uniqueEventsAggregated desc
```

#### 疑わしい RDP 接続のクエリ

次のクエリは、不審な RDP 接続を識別します。これは、悪意のあるアクティビティを示している可能性があります。

```kusto
DeviceNetworkEvents
| where Timestamp > ago(1d)
| where ActionType endswith "AggregatedReport"
| where RemotePort == "3389"
| extend uniqueEventsAggregated = toint(todynamic(AdditionalFields).uniqueEventsAggregated)
| where uniqueEventsAggregated > 10
| project-reorder ActionType, Timestamp, uniqueEventsAggregated 
| sort by uniqueEventsAggregated desc
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/ai-agent-runtime-protection-overview"} -->
## Microsoft Defender for Endpoint (Preview) を用いたAI Agent Runtime Protection - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview
- Service: defender-endpoint
- Article date: 2026-11-20
- Summary: プロンプトインジェクション攻撃を検出してブロックすることで、Microsoft Defender for Endpointがローカル AI エージェントにランタイム保護を提供する方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

コーディング アシスタント、CLI ツール、デスクトップ AI アプリ、自律エージェント プラットフォームなどのローカル AI エージェントは、エンドポイントでユーザー特権で実行されます。 これらのエージェントは、プロンプト、ファイル、ウェブコンテンツ、ツール出力からのテキストに作用します。 信頼できるコンテンツと隠された指示を確実に分離することはできません。 単一の注入命令によって、エージェントのアクセス権が悪用され、データが流出したり、コードが改変されたり、有害なコマンドが実行されたりする可能性があります。

Microsoft Defenderは、コンテンツがエージェントの推論に入ったり出たりするエージェントループの重要なポイントを検査することで、AIエージェントのランタイム保護を提供します。 これにより、悪意のあるプロンプトやそれによって引き起こされる有害なエージェントの行動を検出し、それらを監査し、検査方法が許可する場合は実行前にアクションをブロックするのに役立ちます。 Defenderは2つの検査アプローチを採用しています。ベンダーサポートのイベントインターフェースを公開するエージェント向けのエージェントネイティブイベント検査と、カバーネットワークパス向けのネットワーク検査です。 ランタイムプロテクションがどのように攻撃を検出・ブロックするかについて詳しく知りたい方は、「ランタイムプロテクションが検出する攻撃」および「どのように機能するか」をご覧ください。

[Image: ローカルAIエージェントに対するDefenderがプロンプトインジェクション攻撃を検出しブロックした際にユーザーに表示されるブロック通知のスクリーンショット。]

ランタイム保護が何を阻止するか、その仕組み、検出の調査方法を学びましょう。

ヒント

ランタイム保護は、デバイス上のローカルAIエージェントとそのMCPサーバー構成をインベントリ化するMicrosoft Defenderの**ディスカバリー機能**を補完します。 詳細については、「[Microsoft Defender for Endpointを使用したローカル AI エージェントの検出](https://learn.microsoft.com/ja-jp/defender-endpoint/local-agent-discovery-overview)」を参照してください。

ヒント

テストデバイス上でランタイム保護を安全に検証するには、 [AIエージェントランタイム保護デモン](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-demonstration-ai-agent-runtime-protection)ストレーションを実行してください。

### ランタイム保護で検出される内容

ランタイム保護は、悪意のあるプロンプトやそれに伴うエージェントの動作の侵害に対する防御に役立ちます。 Defenderはエージェントループの重要なポイント、つまりコンテンツがエージェントの論理に入ったり出たりするポイントを検査し、コンテンツの発生源(ファイル、ウェブページ、リポジトリ、ツールの出力など)に関わらず攻撃を検知します。

たとえば、コーディング エージェントはプロジェクトのドキュメントをフェッチして質問に回答し、ページには、エージェントにローカル *の .env* ファイルを読み取り、その内容を外部 URL に投稿するように指示する非表示のテキストが含まれています。 エージェントは命令をページの一部として扱い、準拠しようとしているが、Defender はツール応答でプロンプト挿入を検出し、データがデバイスから離れる前にアクションをブロックします。

### メカニズム

ランタイム保護はエージェントの活動を検査するために2つのアプローチを用いています: *エージェントネイティブイベント検査* と *ネットワーク検査*です。

#### エージェントネイティブなイベント検証

エージェントネイティブのイベント検査では、エージェントによって公開されるベンダーがサポートするイベント インターフェイスが使用されます。 Claude Code、Codex CLI、GitHub Copilot CLI などのエージェントはこれらのインターフェイスを提供し、Defender はエージェントの活動を検査し、エージェントのワークフローの重要なポイントで監査やブロックの決定を適用するためにこれらを使用します。

Defenderは利用可能なエージェントの活動を悪意あるプロンプトや高リスクの行動がないかスキャンします。 エージェントがサポートするイベントインターフェースによっては、Defenderは悪意のあるコンテンツがエージェントループを通過するのを止めたり、有害なツールアクションの実行を阻止したりできます。

各スキャンはエージェントプロセスの継続的な監視ではなく、高速でインラインチェックを行うため、追加の遅延は最小限です。

#### ネットワーク検査

ネットワーク検査では、エージェントネイティブのイベント インターフェイスを公開しないエージェントにランタイム保護が拡張されます。 構造化エージェントイベントに依存する代わりに、Defenderはサポートマトリックスでカバーされるエージェントから大規模言語モデル (LLM) へのネットワークフローを検査し、通信中のプロンプトインジェクションを検出します。

ネットワーク経由で LLM サービスと通信するが、ベンダーがサポートするイベント インターフェイスを公開しないエージェントを保護する場合は、ネットワーク検査を使用します。 このアプローチは、モデルとのやり取り前ややり取り中にランタイム保護が全くないエージェントのカバレッジギャップを埋めるのに役立ちます。

Note

ネットワーク検査では、証明書のピン留めまたは HTTP/3 を使用するエージェントはサポートされていません。

### ランタイム保護を有効にするとどうなりますか

デバイスで有効化されると、Defender は利用可能な検査ポイントでエージェントの活動を検査し、ユーザーのエージェント運用方法を変更しません。 検出後の動作は、構成済みのモードによって異なります。

- **ブロック:**Defenderは脅威をブロックし、デバイスに設定された通知ルールに従います。 Defender は、エージェント UI と Windows トースト通知の両方でユーザーに通知します。 検出はデバイスの Defender 保護履歴に記録され、セキュリティ アラートが Defender に送信され、SOC が調査するインシデントに関連付けられます。
- **監査:**Defenderはアクションの継続を許可し、検出結果を記録します。 調査のために Defender でセキュリティ アラートが引き続き発生します。
- **無効:** ランタイム保護がオフになっています。 Defender はエージェントアクティビティを検査せず、エージェントはプロンプトインジェクション検出またはブロッキングなしで実行されます。

Microsoft では、アクティブな適用のためにブロック モードに切り替える前に、検出を観察し、精度を検証するために監査モードから開始することをお勧めします。 ランタイム保護設定は改ざん防止によって保護され、不正な変更を防ぎ、既存の Defender コントロールと共に機能します。

ローカルPowerShellおよび組織全体のMicrosoft Intune設定オプションについては、「[Microsoft Defender for EndpointでAIエージェントランタイム保護の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection)」をご覧ください。

#### プロンプトの証拠の収集

プロンプト証拠収集は、AIエージェントの実行時保護のためのデバイス設定です。

プロンプト証拠収集が有効になると、Defenderはプロンプトデータやツールコール、その引数をクラウドに送信し、脅威の検出や不審なエージェント活動の調査を支援します。 本コンテンツは編集なしで元の形で送信されます。 キャプチャされたコンテンツはセキュリティアラートにも表示されることがあります。 収集を無効にすると、このコンテンツがクラウドに送信されるのを防ぎ、解析に頼る検出を制限します。

Note

今後リリースされる Microsoft Defender Antivirus プラットフォームでは、プロンプトによる証拠収集がデフォルトで有効になります。 このデフォルトを変更するアップデートを受け取っていないデバイスは、依然としてデフォルトでコレクションが無効になっています。 明示的に設定された設定がこのデフォルトより優先されます。 この変更はランタイム保護を有効にしたり、監査モードやブロックモードを変更したりするものではありません。

重要

収集を有効にする前に、組織のプライバシーおよびデータ処理要件を確認してください。 セキュリティアラートに含まれる証拠は、[Microsoft Defender XDRのデータ保持ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/data-privacy)に従って保持されます。

デバイスレベルのコレクションを無効にしても、実行時保護が無効になるわけではありません。

PowerShell またはポリシーテンプレートを使用してデバイスコレクションを構成する。 前提条件、コマンド、および展開手順については、「 [プロンプト証拠収集の構成](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection#configure-prompt-evidence-collection)」を参照してください。

### 既知の問題 (プレビュー)

重要

プレビューでは、Microsoft Defender ポータルのプロンプト インジェクション アラートが、AI エージェントのランタイム保護が **Audit** モードで設定されている場合に、**疑わしい AI プロンプト インジェクションがブロックされた**と誤って報告することがあります。 これはアラート報告の問題です。 監査モードでは、ランタイム保護によりアクションが続行され、検出が記録されます。アラートタイトルはランタイム保護がアクションをブロックしたことを意味するわけではありません。

「 [AI エージェント実行時保護の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection#enable-runtime-protection)」に記載されている通り、影響対象デバイスの実行時保護モードを確認してください。 アラートタイトルだけでアクションがブロックされたかどうか判断しないでください。 検出の調査を続け、その活動が悪意があるかどうかを評価してください。

重要

プレビュー中、Claude Code は、AI エージェントのランタイム保護が**ブロック**モードで構成されていても、ツール応答処理を継続し、Defender がツール応答後のブロックを報告する場合もあります。 これは単なるアラート報告の問題ではなく、ブロッキングの制限です。 影響を受けるデバイスでは、ブロック アラートは実行時保護によってエージェントが検出されたコンテンツの処理を妨げたという意味ではありません。

アラートのタイトルだけでツールの応答がブロックされたかどうか判断しないでください。 検出の調査を続け、その活動が悪意があるかどうかを評価してください。 ツール応答後の検査はツールの実行後に行われ、すでに完了した操作を元に戻すことはできません。

### 調査

ランタイム保護でプロンプトの挿入が検出されると、Defender は **不審な AI プロンプト インジェクション** アラートを発生させ、関連するアクティビティを調査のためにインシデントに関連付けます。

[Image: Microsoft Defender における疑わしい AI プロンプトインジェクションアラートのスクリーンショット(プロセスツリーおよび関連する検出詳細を含む)。]

ユーザーと SOC エクスペリエンスを含む完全な調査ワークフローについては、「 [検出の確認と調査](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection#review-and-investigate-detections)」を参照してください。

### サポートされているエージェント

エージェント別、モード別、検査手法別、最小バージョン別、およびベンダー フックの対応状況に関するドキュメントについては、[Microsoft Defender for Endpoint AI エージェント サポート マトリックス](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-support-matrix)をご覧ください。

### より広範な AI セキュリティ機能

Defender のランタイム保護機能は、包括的な AI セキュリティ アプローチの一部です。 Defenderは、貴組織のAIエコシステムに他の機能を提供します:

- **ローカルAIエージェントの発見**:Defenderがエージェントの活動を監視した後、デバイス上でローカルAIエージェントと設定されたMCPサーバーを検出します。 詳細については、「[Microsoft Defender for Endpointを使用したローカル AI エージェントの検出](https://learn.microsoft.com/ja-jp/defender-endpoint/local-agent-discovery-overview)」を参照してください。
- **クラウドおよびプラットフォームエージェントを発見:**Microsoft Copilot Studio、Microsoft Foundry、Amazon Web Services (AWS) Bedrock、Google Cloud Platform (GCP) Vertex AI で構築されたエージェントを見つけましょう。
- **セキュリティ体制を評価**:エージェント構成を評価し、リスクを特定し、優先順位付けの推奨を受け、攻撃経路を明らかにします。
- **脅威を検出して調査する**: アラートを相関分析し、セキュリティ インフラストラクチャ内の不審なエージェントの動作を調査します。

これらの機能とその適用方法の詳細については、「[Microsoft Defenderを使用して新たな脅威や脆弱性から AI 資産を保護する](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/defender-security-for-ai)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/ai-agent-support-matrix"} -->
## Microsoft Defender for Endpoint AI エージェントサポートマトリックス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-support-matrix
- Service: defender-endpoint
- Article date: 2026-11-02
- Summary: Microsoft Defender for EndpointがサポートするローカルAIエージェント、MCPサーバー構成、ランタイム保護方法を学びましょう。

Microsoft Defender for EndpointのAIエージェントサポートマトリックスは、Defenderがディスカバリーおよびランタイム保護のためにサポートするローカルAIエージェントおよび関連シナリオを特定します。 ディスカバリーサポートとランタイム保護サポートは、OSや統合要件が異なるため別々にリストアップされています。

マトリクスにはサポートされている組み合わせのみが表示されます。 組み合わせがリストにない場合は、現時点でサポート対象として記載されていません。

### AIエージェント発見サポート

ローカル AI エージェントの検出は、このセクションで示されたプレビュー シナリオを除き、サポートされる Windows および macOS デバイスで一般提供されています。 必要な Defender の最小バージョンやその他の要件については、「[ローカル AI エージェントを検出する](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents#prerequisites)」を参照してください。

AIエージェント発見は、オンボーディングデバイス上でローカルAIエージェントと、その設定されたモデルコンテキストプロトコル(MCP)サーバーを特定します。 これらのテーブルの`Name`値は、`Name`アドバンスド ハンティング テーブルの[`AgentsInfo`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-agentsinfo-table)列に対応しています。 `Vendor`値は`RawAgentInfo.localAgentMetadata.vendor`に対応します。

発見はエージェントの種類によります。 Defenderは実行中のエージェントプロセスを特定したり、クライアントがWindowsやmacOSで定期的に収集するVS Code拡張機能データを利用したりできます。 実行中のプロセスは、ユーザーがプロンプトを送信したりAIサービスに成功裏にアクセスしたという意味ではありません。 拡張機能のインベントリ検出では、拡張機能が実行されている必要はありません。 エージェントをインストールしただけではインベントリエントリが保証されるわけではありません。 詳細は [ディスカバリーの前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents#prerequisites)をご覧ください。

**「Discovers MCP」**列のチェックマークは、Defender が`McpServers`にリモート MCP サーバー データを、`RawAgentInfo.localAgentMetadata.localMcps`にローカル MCP サーバー データを報告することを示します。 ダッシュはその組み合わせのMCPサーバー設定発見がドキュメント化されていないことを示します。

**「Discovers agent」**列にチェックマークがある場合、Defender がそのローカル AI エージェントの検出をサポートしていることを示します。

高度なハンティング クエリでは、`Name` 列と `Vendor` 列の値を活用してください。 例として、「 [ローカルAIエージェントのインベントリ](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents#get-an-inventory-of-local-ai-agents) を取得し、 [ローカルAIエージェントが使用するMCPサーバーやツールをレビュー](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents#review-the-mcp-servers-and-tools-that-local-ai-agents-use)する」をご覧ください。

Note

ランタイム保護のサポートについては、 AIエージェントのランタイム保護サポートを参照してください。

^1^ 印が付いた **Windows および macOS** 用の VS Code 拡張機能は、オンボード済みの Defender for Endpoint クライアントを使用して**エージェント インベントリを検出**します。 クライアントが実行中で、レポートを送信している必要があります。 定期的にインストールされた拡張機能データを収集します。拡張機能は実行する必要がなく、このインベントリ収集にはアンチウイルスのアクティブモードも必要ありません。 **MCPサーバーの設定の検出** には依然としてアンチウイルスのアクティブモードとリアルタイム保護が必要です。 この脚注は、実行時の保護がサポートされていることを示すものではなく、表に記載されているプレビューの状態を変更するものでもありません。

#### Windows

| `Name` | `Vendor` | エージェントを検出 | MCP を検出 |
| --- | --- | --- | --- |
| Amp CLI | アンプ | ✓ | - |
| 反重力CLI | Google | ✓ | ✓ |
| アンチグラビティデスクトップ | Google | ✓ | ✓ |
| 反重力IDE | Google | ✓ | ✓ |
| 話題性 | ブロック | ✓ | - |
| ChatGPTクラシック | OpenAI | ✓ | - |
| ChatGPT デスクトップ | OpenAI | ✓ | ✓ |
| クロード符号 | Anthropic | ✓ | ✓ |
| クロードデスクトップ (Claude Desktop) | Anthropic | ✓ | ✓ |
| クローパイロット | Microsoft | ✓ | - |
| Cline CLI | クライン | ✓ | - |
| CoCo CLI | Snowflake | ✓ | - |
| CoCoデスクトップ | Snowflake | ✓ | - |
| Codex コマンドラインインターフェース | OpenAI | ✓ | ✓ |
| コデックス・デスクトップ | OpenAI | ✓ | ✓ |
| Cursor | Anysphere | ✓ | ✓ |
| DeepSeekハーネス | DeepSeek | ✓ | - |
| Devin CLI | 認知 | ✓ | - |
| デヴィンデスクトップ | 認知 | ✓ | ✓ |
| ファウンドリー・ローカル | Microsoft | ✓ | - |
| Gemini CLI | Google | ✓ | ✓ |
| GitHub Copilot アプリ | GitHub | ✓ | ✓ |
| GitHub Copilot CLI（コマンドラインインターフェース） | GitHub | ✓ | ✓ |
| Goose CLI | エージェントAI基盤 | ✓ | - |
| Goose Desktop | エージェントAI基盤 | ✓ | - |
| Grok Bot | SpaceXAI | ✓ | - |
| Grok Build | SpaceXAI | ✓ | - |
| ヘルメス・エージェント | ヌースリサーチ | ✓ | - |
| Junie CLI | JetBrains | ✓ | ✓ |
| Kilo CLI | キロコード | ✓ | - |
| Kimi Code CLI | ムーンショットAI | ✓ | - |
| Kiro CLI | アマゾン | ✓ | ✓ |
| Kiro IDE | アマゾン | ✓ | ✓ |
| LM Studio | Element Labs | ✓ | - |
| LMスタジオ・バイオニック | Element Labs | ✓ | - |
| Microsoft Scout | Microsoft | ✓ | - |
| ナノボット | 爪 | ✓ | - |
| Oh My Pi | ステンシル | ✓ | - |
| Ollama Desktop | Ollama | ✓ | - |
| OpenClaw | オープンクロー財団 | ✓ | ✓ |
| OpenCode | 変則 | ✓ | ✓ |
| パープレキシティ デスクトップ | Perplexity | ✓ | - |
| パイ・コーダー | エアレンディル ワークス | ✓ | - |
| Poe デスクトップ | クオラ | ✓ | - |
| QClaw | Tencent | ✓ | - |
| Qwenコード | アリババクラウド | ✓ | - |
| Qwenコードデスクトップ | - | ✓ | - |
| Qwenスタジオ | アリババクラウド | ✓ | - |
| Trae IDE | バイトダンス | ✓ | - |
| VS Code AI Foundry 拡張 | Microsoft | ✓^1^ | - |
| VS Code Windows AI Studio 拡張 | Microsoft | ✓^1^ | ✓ |
| VSCode Claude Code Extension | Anthropic | ✓^1^ | ✓ |
| VSCode Cline 拡張機能 | クライン | ✓^1^ | ✓ |
| VSCode Codex 拡張機能 | OpenAI | ✓^1^ | ✓ |
| VSCode Gemini コード アシスト拡張機能 | Google | ✓^1^ | ✓ |
| VSCode GitHub Copilot 拡張機能 | GitHub | ✓^1^ | ✓ |
| VSCode Kimi Code Extension | ムーンショットAI | ✓^1^ | - |
| VSCode Roo Code 拡張機能 | Roo Code | ✓^1^ | ✓ |
| ワープ | ワープ | ✓ | ✓ |
| ウィンド サーフィン | 認知 | ✓ | ✓ |
| ZCode | Z.ai | ✓ | - |
| ZeroClaw | 爪 | ✓ | ✓ |

##### Linux 用 Windows サブシステム(プレビュー)

以下のローカルAIエージェントは、Linux 用 Windows サブシステム(WSL)で動作する場合にサポートされています。 WSLサポートはネイティブLinuxエンドポイントのサポートを意味するわけではありません。

| `Name` | `Vendor` | エージェントを検出 | MCP を検出 |
| --- | --- | --- | --- |
| クロード符号 | Anthropic | ✓ | - |
| Codex コマンドラインインターフェース | OpenAI | ✓ | - |
| GitHub Copilot CLI（コマンドラインインターフェース） | GitHub | ✓ | - |

#### macOS

**[プレビュー]** 列にチェック マークが付いている場合、そのエージェントの検出機能がプレビュー段階にあることを示します。

| `Name` | `Vendor` | エージェントを検出 | MCP を検出 | Preview |
| --- | --- | --- | --- | --- |
| Amp CLI | アンプ | ✓ | - | - |
| 反重力CLI | Google | ✓ | ✓ | - |
| アンチグラビティデスクトップ | Google | ✓ | ✓ | - |
| 反重力IDE | Google | ✓ | ✓ | - |
| 話題性 | ブロック | ✓ | - | - |
| ChatGPTクラシック | OpenAI | ✓ | - | - |
| ChatGPT デスクトップ | OpenAI | ✓ | ✓ | - |
| クロード符号 | Anthropic | ✓ | ✓ | - |
| クロードデスクトップ (Claude Desktop) | Anthropic | ✓ | ✓ | - |
| クローパイロット | Microsoft | ✓ | - | - |
| Cline CLI | クライン | ✓ | - | - |
| CoCo CLI | Snowflake | ✓ | - | - |
| CoCoデスクトップ | Snowflake | ✓ | - | - |
| Codex コマンドラインインターフェース | OpenAI | ✓ | ✓ | - |
| コデックス・デスクトップ | OpenAI | ✓ | ✓ | - |
| Cursor | Anysphere | ✓ | ✓ | - |
| DeepSeekハーネス | DeepSeek | ✓ | - | - |
| Devin CLI | 認知 | ✓ | ✓ | - |
| デヴィンデスクトップ | 認知 | ✓ | ✓ | - |
| ファウンドリー・ローカル | Microsoft | ✓ | - | - |
| Gemini CLI | Google | ✓ | ✓ | - |
| GitHub Copilot アプリ | GitHub | ✓ | ✓ | - |
| GitHub Copilot CLI（コマンドラインインターフェース） | GitHub | ✓ | ✓ | - |
| Goose CLI | エージェントAI基盤 | ✓ | - | - |
| Goose Desktop | エージェントAI基盤 | ✓ | - | - |
| Grok Bot | SpaceXAI | ✓ | - | - |
| Grok Build | SpaceXAI | ✓ | - | - |
| ヘルメス・エージェント | ヌースリサーチ | ✓ | ✓ | - |
| Junie CLI | JetBrains | ✓ | ✓ | - |
| Kilo CLI | キロコード | ✓ | - | - |
| Kimi Code CLI | ムーンショットAI | ✓ | - | - |
| Kiro CLI | アマゾン | ✓ | ✓ | - |
| Kiro IDE | アマゾン | ✓ | ✓ | - |
| LMスタジオ | Element Labs | ✓ | ✓ | - |
| LMスタジオ・バイオニック | Element Labs | ✓ | - | - |
| Microsoft Scout | Microsoft | ✓ | ✓ | - |
| ナノボット | 爪 | ✓ | - | - |
| Oh My Pi | ステンシル | ✓ | - | - |
| Ollama デスクトップ | Ollama | ✓ | ✓ | - |
| OpenClaw | オープンクロー財団 | ✓ | ✓ | - |
| OpenCode | 変則 | ✓ | ✓ | - |
| パープレキシティ デスクトップ | Perplexity | ✓ | - | - |
| パイ・コーダー | エアレンディル ワークス | ✓ | ✓ | - |
| Poe デスクトップ | クオラ | ✓ | - | - |
| QClaw | Tencent | ✓ | - | - |
| Qwenコード | アリババクラウド | ✓ | - | - |
| Qwenスタジオ | アリババクラウド | ✓ | - | - |
| Trae IDE | バイトダンス | ✓ | - | - |
| VSCode Claude Code Extension | Anthropic | ✓^1^ | ✓ | ✓ |
| VSCode Cline 拡張機能 | クライン | ✓^1^ | ✓ | ✓ |
| VSCode Codex 拡張機能 | OpenAI | ✓^1^ | ✓ | ✓ |
| VSCode Gemini コード アシスト拡張機能 | Google | ✓^1^ | ✓ | ✓ |
| VSCode GitHub Copilot 拡張機能 | GitHub | ✓^1^ | ✓ | ✓ |
| VSCode Kimi Code Extension | ムーンショットAI | ✓^1^ | - | ✓ |
| VSCode Roo Code 拡張機能 | Roo Code | ✓^1^ | - | ✓ |
| ワープ | ワープ | ✓ | ✓ | - |
| ウィンド サーフィン | 認知 | ✓ | ✓ | - |
| ZCode | Z.ai | ✓ | - | - |
| ZeroClaw | 爪 | ✓ | - | - |

### AIエージェントランタイム保護サポート

サポートは、Defender がエージェントのアクティビティを検査するために使用する方法別に分類されています。

ランタイム保護のサポート状況は、デバイスで保護が有効になっていることを示すものではありません。 監査モードやブロックモードの設定については、「[Microsoft Defender for EndpointでAIエージェントランタイム保護を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection)」をご覧ください。

ダッシュはモードや最小バージョンが適用されない、または指定されていないことを示します。

#### Windows (プレビュー)

以下の表は、Windows上のエージェントおよび検査メソッドの組み合わせを示しています。

##### エージェントネイティブなイベント検証

エージェントネイティブのイベント検査はベンダーがサポートするイベントインターフェースを使用します。 フックのドキュメントのリンクには、該当するベンダー インターフェイスが記載されています。

| AIエージェントまたはアプリケーション | Mode | 最小バージョン | Hooks のドキュメント |
| --- | --- | --- | --- |
| クロード符号 | - | - | [Claude Code hooks](https://code.claude.com/docs/en/hooks) |
| GitHub Copilot CLI（コマンドラインインターフェース） | - | - | [GitHub Copilot CLI hooks](https://docs.github.com/copilot/how-tos/copilot-cli/customize-copilot/use-hooks) |
| GitHub Copilot アプリ | - | - | [GitHub Copilot フック参照](https://docs.github.com/copilot/reference/hooks-reference) |
| クロードデスクトップ (Claude Desktop) | Code | - | [Claude Code hooks](https://code.claude.com/docs/en/hooks) |
| VS Code GitHub Copilot 拡張機能 | - | - | [GitHub Copilot フック参照](https://docs.github.com/copilot/reference/hooks-reference) |
| VS Code Claude Code 拡張 | - | - | [Claude Code hooks](https://code.claude.com/docs/en/hooks) |

##### ネットワーク検査

ネットワーク検査は、よく知られた推論サービスを通じてLLMと通信するエージェントを対象とします。 証明書ピンニングやHTTP/3を使うエージェントはカバーしていません。

| AIエージェントまたはアプリケーション | Mode | 最小バージョン |
| --- | --- | --- |
| OpenClaw | - | - |
| Ollama Desktop | - | - |
| ChatGPTクラシック | - | - |
| ChatGPT デスクトップ | Chat | ChatGPT Desktop 26.810.52044 (最低動作確認済み) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/alerts-queue"} -->
## Microsoft Defender for Endpoint アラートキューの表示と整理 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue
- Service: defender-endpoint / edr
- Article date: 2025-03-26
- Summary: Microsoft Defender for Endpoint のアラート キューの動作と、アラートの一覧を並べ替えてフィルター処理する方法について説明します。

**[アラート] キュー**には、ネットワーク内のデバイスでフラグ付けされたアラートの一覧が表示されます。 既定では、キューには、グループ化されたビューの過去 7 日間に表示されたアラートが表示されます。 最新のアラートはリストの上部に表示されます。

注

自動調査と是正によりアラートは大幅に減少します。 この手法により、セキュリティ運用の専門家はより高度な脅威やその他の高価値な取り組みに集中できます。

アラートに、対応OSを持つデバイスにファイルなどの自動調査対象エンティティが含まれている場合、自動調査と修復が開始されます。 詳細については、「 [自動調査の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)」を参照してください。

アラート ビューをカスタマイズするには、いくつかのオプションから選択できます。

上部のナビゲーションでは、次の操作が可能です。

- 列をカスタマイズして列を追加または削除する
- フィルターの適用
- 1 日、3 日、1 週間、30 日、6 か月などの特定の期間のアラートを表示する
- アラートリストを Excel にエクスポートする
- 通知の管理

[Image: スクリーンショットはアラートキューのページを示しています。]

### アラートの並べ替えとフィルター処理

次のフィルターを適用して、アラートの一覧を制限し、アラートのより焦点を絞ったビューを取得できます。

#### 重要度

| アラートの重大度 | 説明 |
| --- | --- |
| 高  (赤) | 高度な永続的な脅威 (APT) に関連付けられている一般的なアラート。 これらのアラートは、デバイスに深刻な損害を与える可能性があるため、リスクが高いことを示します。 たとえば、資格情報の盗用ツールのアクティビティ、どのグループにも関連付けられていないランサムウェアのアクティビティ、セキュリティ センサーの改ざん、人間の敵対者を暗示する悪意のあるアクティビティなどがあります。 |
| 中  (オレンジ) | APT (持続的標的型攻撃) の一部である可能性がある、エンドポイントの検出と応答の侵害発生後の動作からのアラート。 これらの挙動には、攻撃段階に典型的な観察された挙動、異常なレジストリの変更、疑わしいファイルの実行が含まれます。 一部は内部セキュリティテストの一環である可能性がありますが、持続的攻撃の一部である可能性もあるため、この重大度の事象については調査が必要です。 |
| 低  (黄色) | 広く蔓延しているマルウェアに関連する脅威のアラート。 例えば、ハックツールや非マルウェアのハックツール(探索コマンドの実行やログのクリアなど)は、多くの場合、組織を標的とした高度な脅威を示すものではありません。 このレベルは、組織内のユーザーによる単独のセキュリティ ツール テストが原因の場合もあります。 |
| 情報提供  (グレイ) | ネットワークに有害と見なされない可能性があるが、潜在的なセキュリティの問題に対する組織のセキュリティ認識を促進する可能性のあるアラート。 |

##### アラートの重大度を理解する

Microsoft Defenderウイルス対策と Defender for Endpoint アラートの重大度は、スコープが異なるため異なります。

- Microsoft Defender Antivirusの脅威の重大度は、検出された脅威(マルウェア)の絶対的な重大度を表します。 感染した場合、個々のデバイスにかかる潜在的なリスクに基づいて割り当てられます。
- Defender for Endpoint アラートの重大度は、検出された動作の重大度、デバイスに対する実際のリスクを表しますが、さらに重要なのは、組織に対する潜在的なリスクを表すことです、

例えば次が挙げられます。

- Microsoft Defender Antivirus で検出された脅威であるが、阻止され、デバイスに感染しなかったものについての Defender for Endpoint アラートの重大度は、*情報共有*に分類されます。これは、実際の損害がなかったためです。
- 実行中に検出されたものの、Microsoft Defender Antivirusによってブロックおよび修復された商用マルウェアは、個々のデバイスに何らかの損害を与えた可能性はあるものの、組織に対する脅威はないため、*低*アラートを生成します。
- 実行中に検出され、個々のデバイスと組織の両方に脅威をもたらす可能性のあるマルウェアは、最終的にブロックされるかどうかにかかわらず、*中* または *高* にランク付けされることがあります。
- ブロックも修復もされていない疑わしい動作のアラートは、組織の脅威に関する同様の考慮事項に従って、*低*、*中*または*高*として優先度付けされます。

#### 状態

アラートのステータスに基づいてリストを絞り込むことができます。

注

もし *「サポートされていないアラートの種類」* というアラート ステータスが表示された場合、それは自動調査機能がそのアラートを処理対象にできず、自動調査を実行できないことを意味します。 [これらのアラートは手動で調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#alerts)できます。

#### カテゴリ

Microsoftは、MITREのATT&CKマトリックスにおけるエンタープライズ攻撃戦術に合わせてアラートカテゴリを再定義しました。 新しいカテゴリ名は、すべての新しいアラートに適用されます。 既存のアラートは以前のカテゴリ名を保持します。

#### サービス提供元

次のサービス ソースに基づいてアラートをフィルター処理できます。

- Microsoft Defender for Identity
- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
- Microsoft Defender XDR
- Microsoft Defender for Office 365
- アプリ ガバナンス
- Microsoft Entra ID 保護

Microsoft エンドポイント通知のお客様は、*Microsoft Defender for Endpoint* サービス ソース配下の *Microsoft Defender Experts* でフィルター処理することで、サービスからの検出を絞り込んで表示できるようになりました。

注

アンチウイルスフィルターは、デバイスがデフォルトのリアルタイム保護アンチマルウェア製品としてMicrosoft Defender Antivirusを使用している場合にのみ表示されます。

#### タグ

アラートに割り当てられたタグに基づいてアラートをフィルター処理できます。

#### Policy

次のポリシーに基づいてアラートをフィルター処理できます。

| 検出ソース | API 値 |
| --- | --- |
| サードパーティ製センサー | ThirdPartySensors |
| ウイルス対策 | WindowsDefenderAv |
| 自動調査 | AutomatedInvestigation |
| カスタム検出 | CustomDetection |
| カスタム TI | CustomerTI |
| EDR | WindowsDefenderAtp |
| Microsoft Defender XDR | MTP |
| Microsoft Defender for Office 365 | OfficeATP |
| Microsoft Defender Experts | ThreatExperts |
| SmartScreen | WindowsDefenderSmartScreen |

#### エンティティ

エンティティ名または ID に基づいてアラートをフィルター処理できます。

#### 自動調査の状態

自動調査の状態に基づいてアラートをフィルター処理できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/alerts-queue-endpoint-detection-response"} -->
## Microsoft Defenderのアラートキュー - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue-endpoint-detection-response
- Service: defender-endpoint / edr
- Article date: 2025-03-26
- Summary: Microsoft Defender XDRのアラートキューを使って、セキュリティアラートの閲覧、整理、管理が可能です。 デバイス、ファイル、ユーザーに関する脅威の調査方法を学びましょう。

デバイス、ファイル、ユーザー アカウントなどのエンティティで見られる脅威を効果的に調査できるように、キューを表示および管理する方法について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/amsi-on-mdav"} -->
## Microsoft Defender Antivirusとのアンチマルウェアスキャンインターフェース統合 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/amsi-on-mdav
- Service: defender-endpoint / ngp
- Article date: 2026-05-11
- Summary: ファイルレス マルウェアと、Microsoft Defender ウイルス対策が AMSI を使用して隠された脅威から保護する方法について説明します。

Microsoft Defender for Endpointは、アンチマルウェアスキャンインターフェース(AMSI)を用いて、ファイルレスマルウェア、動的スクリプト攻撃、その他の非伝統的なサイバー脅威に対する防御を強化しています。 この記事では、AMSI 統合の利点、サポートされているスクリプト言語の種類、およびセキュリティを強化するために AMSI を有効にする方法について説明します。

### ファイルレス マルウェアとは

ファイルレス マルウェアは、検出を回避するために、ステルス手法を使用して、最新のサイバー攻撃で重要な役割を果たします。 複数の大規模なランサムウェア感染拡大では、それらのキルチェーンの一部としてファイルレスの手法が用いられていました。

ファイルレスマルウェアは、PowerShell.exe や wmic.exe など、侵害されたデバイスに既に存在する既存のツールを使用します。 マルウェアはプロセスに侵入し、そのメモリ空間でコードを実行し、これらの組み込みツールを呼び出すことができます。 攻撃者はフットプリントを大幅に削減し、従来の検出メカニズムを回避します。

メモリは揮発性が高く、ファイルレスマルウェアはファイルをディスクに書き込まないため、ファイルレスマルウェアを使って永続性を確立するのは難しい場合があります。 ある例では、ファイルレス マルウェアがレジストリ実行キーを作成し、*ワンライナー*の PowerShell コマンドレットを起動することで永続性を実現しました。 このコマンドは、レジストリ BLOB に格納されている難読化された PowerShell スクリプトを起動しました。 難読化された PowerShell スクリプトには、Base64 でエンコードされた PE をレジストリから読み込む、反射型ポータブル実行可能ファイル (PE) ローダーが含まれていました。 レジストリに保存されたスクリプトがマルウェアの永続化を確実にしていました。

攻撃者は、マルウェアインプラントを隠密で回避できるいくつかのファイルレス手法を使用します。 これらの手法は次も含みます:

- **反射 DLL インジェクション**: 反射 DLL インジェクションでは、悪意のある DLL をプロセス メモリに手動で読み込み、DLL をディスク上に配置する必要はありません。 悪意のある DLL は、遠隔攻撃者が制御するマシンにホストされ、トランスポート層セキュリティ (TLS) プロトコルなどを使用した段階的なネットワーク チャネルを通じて配信されたり、マクロやスクリプトのような感染ベクトル内に難読化された形で埋め込まれたりします。 この構成により、実行可能モジュールの読み込みを監視・追跡するオペレーティングシステムのメカニズムが回避されます。 反射 DLL インジェクションを使用するマルウェアの例として、 `HackTool:Win32/Mikatz!dha`があります。
- **メモリの悪用**: 敵対者は、ファイルレス メモリの悪用を使用して、被害者のマシンで任意のコードをリモートで実行します。 例えば、UIWIXの脅威はPetyaとWannaCryの両方が使ったEternalBlueの脆弱性を利用してDoublePulsarのバックドアをインストールしています。 完全にカーネルのメモリ(SMBディスパッチテーブル)に存在します。 PetyaやWannaCryとは異なり、UIWIXはディスクにファイルをドロップしません。
- **スクリプト ベースの手法**: スクリプト言語は、メモリのみの実行可能ペイロードを配信するための強力な手段を提供します。 スクリプトファイルは、エンコードされたシェルコードやバイナリを埋め込み、実行時にその場で復号して、.NETオブジェクトを使用するか、またはAPIを直接使用して、ディスクに書き込むことなく実行できます。 スクリプト自体をレジストリに隠したり、ネットワーク ストリームから読み取ったり、ディスクに触れることなく、攻撃者がコマンド ラインで手動で実行したりできます。

    注:

    ファイルレスマルウェアをブロックするためにPowerShellを無効にしないでください。 PowerShell は強力で安全な管理ツールであり、多くのシステムおよび IT 機能にとって重要です。 攻撃者は悪意のあるPowerShellスクリプトを、初期の侵害が既に起こった後にのみ実行可能なポストエクスプロイト手法として利用します。 その誤用は、ソフトウェアの悪用、ソーシャル エンジニアリング、資格情報の盗難などの他の悪意のあるアクションから始まる攻撃の症状です。 重要なのは、攻撃者が PowerShell を悪用できる位置に侵入するのを防ぐことです。

    ヒント

    環境内の署名されていないPowerShellスクリプトの数を減らすことで、セキュリティ体制の向上に役立ちます。

    環境で使うPowerShellスクリプトに署名を追加する方法の手順はこちらです:[やあ、スクリプト担当!エンタープライズWindowsのPKIでWindowsのPowerShellスクリプトに署名するにはどうすればいいですか?(パート2/2) |スクリプトブログ](https://devblogs.microsoft.com/scripting/hey-scripting-guy-how-can-i-sign-windows-powershell-scripts-with-an-enterprise-windows-pki-part-2-of-2/)
- **WMI 永続化**: 一部の攻撃者は、Windows Management Instrumentation (WMI) リポジトリを使用して、WMI バインドを使用して定期的に呼び出される悪意のあるスクリプトを格納します。

Microsoft Defender ウイルス対策は、汎用、ヒューリスティック、および動作ベースの検出と、ローカルおよびクラウドベースの機械学習モデルを使用して、ほとんどのマルウェアをブロックします。 Microsoft Defender ウイルス対策は、次の機能を使用してファイルレス マルウェアから保護します。

- AMSI を使用してスクリプト ベースの手法を検出する。これにより、複数の難読化レイヤーでも PowerShell やその他のスクリプトの種類を検査する機能が提供されます
- WMI リポジトリを定期的にスキャンし、異常な動作が観察されるたびに WMI 永続化手法を検出して修復する
- 強化されたメモリ スキャン手法と動作監視による反射 DLL インジェクションの検出

### 前提条件

#### サポートされるオペレーティング システム

- Windows 10 以降
- Windows Server 2016 以降

#### サポートされているスクリプト言語

- PowerShell
- JScript
- VB スクリプト
- Windows スクリプト ホスト (wscript.exe と cscript.exe)
- .NET Framework 4.8 以降 (すべてのアセンブリのスキャン)
- Windows管理インストゥルメンテーション(WMI)

Microsoft 365 Apps を使用する場合、AMSI では JavaScript、VBA、XLM もサポートされます。

AMSI は現在、Python または Perl をサポートしていません。

### AMSI の理由

AMSI は、Windows の組み込みスクリプト ホストで難読化と回避の手法を採用する悪意のあるソフトウェアに対して、より深いレベルの検査を提供します。 MICROSOFT Defender for Endpoint は、AMSI を統合することで、高度な脅威に対する追加の保護レイヤーを提供します。

#### AMSI の有効化

AMSI を有効にするには、スクリプト スキャンを有効にする必要があります。 [「Microsoft Defender ウイルス対策のスキャン オプションを構成する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus)参照してください。

[「Defender Policy CSP - Windows クライアント管理](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender)」も参照してください。

#### AMSI リソース

[マルウェア対策スキャン インターフェイス (AMSI) API は](https://learn.microsoft.com/ja-jp/windows/win32/amsi/antimalware-scan-interface-portal) 、開発者やウイルス対策ベンダーが実装するために使用できます。

[Exchange](https://techcommunity.microsoft.com/t5/exchange-team-blog/more-about-amsi-integration-with-exchange-server/ba-p/2572371)や[Sharepoint](https://techcommunity.microsoft.com/t5/microsoft-sharepoint-blog/cyberattack-protection-by-default-and-other-enhancements-to/ba-p/3925641)など他のMicrosoft製品もAMSI統合を使用しています。

### ファイルレス攻撃から保護するためのその他のリソース

- [Windows Defender アプリケーションコントロールと AppLocker](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/appcontrol-and-applocker-overview)。 信頼できるアプリケーションのみを実行できる強力なコード整合性ポリシーを強制します。 ファイルレス マルウェアに対しては、WDAC は PowerShell を制約言語モードにロックダウンします。このモードでは、直接的な .NET スクリプト、Add-Type コマンドレットを使用した Win32 API の呼び出し、COM オブジェクトとのやり取りなど、検証不能なコード実行につながる拡張言語機能が制限されます。 このアプローチは、PowerShellベースの反射型DLLインジェクション攻撃を本質的に緩和します。 WDAC スクリプトの適用が有効になっていて、Defender for Endpoint PowerShell スクリプトを FullLanguage モードで実行する必要がある場合は、「 [WDAC スクリプトの適用による Defender for Endpoint スクリプトの許可](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-wdac-script-enforcement-mde)」を参照してください。
- [攻撃面の縮小](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview)は、管理者がデバイスを一般的な攻撃ベクトルから保護するのに役立ちます。
- [コード整合性の仮想化ベースの保護を有効にします](https://learn.microsoft.com/ja-jp/windows/security/hardware-security/enable-virtualization-based-protection-of-code-integrity)。 ハイパーバイザー コード整合性 (HVCI) を使用してカーネル メモリの悪用を軽減します。これにより、カーネル モード ソフトウェアの脆弱性を使用して悪意のあるコードを挿入することが困難になります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/analyzer-feedback"} -->
## Microsoft Defender for Endpoint クライアントアナライザーツールに関するフィードバックを提供 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/analyzer-feedback
- Service: defender-endpoint / ngp
- Article date: 2026-07-02
- Summary: Defender ポータルまたは一元化されたフィードバック プラットフォームを使用して、Microsoft Defender for Endpoint Client Analyzer のフィードバックまたは提案を送信する方法について説明します。

Microsoft Defender for Endpoint クライアント アナライザーの改善に役立つフィードバックや提案がある場合は、次のいずれかのオプションを使用してフィードバックを送信してください。

- [Microsoft Defenderポータル](https://security.microsoft.com)で、ページ上部の**フィードバック**を選択し、開く「**Microsoftへのフィードバック送信**」のフラインアウトに情報を入力してください:

    [Image: Microsoft Defender ポータルの上部にあるフィードバック アイコンのスクリーンショット。]

    [Image: Microsoft Defender ポータルの [Microsoft にフィードバックを送信する] ポップアップのスクリーンショット。]
- [Microsoft Defender XDRおよび関連サービスの集中型フィードバック プラットフォーム](https://aka.ms/M365Defender/Feedback)で、**フィードバックを送信**を選択し、開いた**公開フィードバックの投稿**ページで情報を入力してください:

    [Image: [Microsoft Defender XDR フィードバック] ページの [パブリック フィードバックの投稿] ページのスクリーンショット。]

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティ ([Microsoft Defender for Endpoint Tech Community](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/bd-p/MicrosoftDefenderATP)) にご参加ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/analyzer-report"} -->
## クライアントアナライザーHTMLレポートを理解する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/analyzer-report
- Service: defender-endpoint / onboard
- Article date: 2025-03-27
- Summary: Defender for Endpointのクライアントアナライザーの結果は、接続性やオンボーディングの問題を特定できます。 HTMLレポートの読み方や問題解決の方法を学びましょう。

クライアント アナライザーは、HTML 形式でレポートを生成します。 レポートを確認して、潜在的なセンサーの問題を特定し、トラブルシューティングする方法を学びます。

### 出力例

この例では、 [Defender for Endpoint Client Analyzer](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer) によって、期限切れの組織 ID にオンボードされ、必要な Defender for Endpoint URL に到達できなかったデバイスに関する情報が生成されました。

[Image: スクリーンショットはMDEクライアントアナライザーの結果ページを示しています。]

- 上部には、参照用にスクリプトのバージョンとスクリプト ランタイムが記載されています。
- **デバイス情報**セクションでは、アナライザーが動作したデバイスを一意に識別するための基本的なオペレーティングシステムおよびデバイス識別子を提供します。
- **エンドポイント セキュリティの詳細**は、Microsoft Defenderウイルス対策やセンサー プロセスなど、Microsoft Defender for Endpoint関連プロセスに関する一般的な情報を提供します。 重要なプロセスが想定どおりにオンラインでない場合、色は赤に変わります。

    [Image: スクリーンショットは「結果確認」サマリーページを示しています。]
- **Check Results Summary**には、アナライザーが検出したエラー、警告、情報イベントの集計カウントが表示されます。
- **詳細結果**には、重症度順に並べたリストがあり、結果と、アナライザーによる観察に基づくガイダンスが示されています。

### Microsoft のサポート チケットを開き、Analyzer の結果を含めます

[サポート チケットを開くときに](https://learn.microsoft.com/ja-jp/defender-endpoint/contact-support#open-a-service-request)アナライザーの結果ファイルを含める場合は、[**添付ファイル]** セクションを使用し、`MDEClientAnalyzerResult.zip` ファイルを含めてください。

[Image: スクリーンショットには添付ファイルのプロンプトが示されています。]

注

ファイル サイズが 25 MB を超える場合、ケースに割り当てられたサポート エンジニアは、分析のために大きなファイルをアップロードするための専用のセキュリティで保護されたワークスペースを提供します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/android-configure"} -->
## Android で Microsoft Defender for Endpoint を構成してください - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure
- Service: defender-endpoint / android
- Article date: 2026-08-26
- Summary: Microsoft Intuneを使ってAndroid上のMicrosoft Defender for Endpointの保護、プライバシー、ファイルスキャン、デバイスタグ付けの設定方法を学びましょう。

セキュリティ管理者は、Microsoft Intuneを使ってAndroid版のMicrosoft Defender for Endpointで以下の機能を設定できます:

- リスクベースの条件付きアクセス
- カスタム インジケーター
- ウェブおよびネットワーク保護
- プライバシー制御
- 脆弱性評価
- ファイルのスキャン
- サインアウト コントロール
- デバイス タグ

これらの機能を設定する前に、管理するAndroidデバイスにDefender for Endpointを展開し、オンボードしてください。

Microsoft Intuneは別の製品であり、すべてのDefender for Endpointサブスクリプションに含まれているわけではありません。 Intuneを含むサブスクリプションが必要ですし、Intuneを単独のサブスクリプションやアドオンとして購入することもできます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

### Android 上の Defender for Endpoint を使用した条件付きアクセス

Android版のMicrosoft Defender for Endpointは、Microsoft IntuneおよびMicrosoft Entra IDと連携し、デバイスリスクレベルに基づくデバイスコンプライアンスおよび条件付きアクセスポリシーを強制します。 Defender for Endpointは、Intuneを通じて展開できるモバイル脅威防御(MTD)ソリューションです。

Android と条件付きアクセスで Defender for Endpoint を設定する方法の詳細については、「[Defender for Endpoint and Intune](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/advanced-threat-protection)」を参照してください。

### カスタム インジケーターを構成する

Android版Defender for Endpointは、プラットフォーム固有の制限を伴いカスタムインジケーターをサポートしています。

注:

Android 上の Defender for Endpoint では、URL とドメインに対してのみカスタム インジケーターの作成がサポートされています。 IP ベースのカスタム インジケーターは Android ではサポートされていません。

IPアドレス`245.245.0.1`は内部Defender IPアドレスです。 カスタムインジケーターに含めない方がいいです。そうすると機能上の問題が起きる可能性があります。

カスタムインジケーターのアラートは現在、Android版Defender for Endpointではサポートされていません。

カスタムインジケーターの設定に関する情報は、 [インジケーターの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)をご覧ください。

### Web 保護を構成する

注:

Android版Defender for Endpointは、ローカルのループバック仮想プライベートネットワーク(VPN)を使ってウェブ保護を提供します。 VPNはトラフィックをデバイス外にルーティングしません。

詳細については、「Android を [実行するデバイスで Web 保護を構成する](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/advanced-threat-protection-manage-android)」を参照してください。

IT管理者はMicrosoft Intune管理センターでウェブ保護を設定できます。

[ウェブ保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview) はデバイスをウェブ脅威から守り、ユーザーをフィッシング攻撃から守ります。 ウェブコンテンツフィルタリングは別のウェブ保護機能ですが、現在モバイルプラットフォームではサポートされていません。

### 管理デバイスアプリ設定ポリシーを作成する

以下のセクションのDefender設定は、IntuneのAndroidエンタープライズ**管理デバイス**アプリの設定ポリシーを使用しています。 1つのポリシーに複数のDefender設定キーを追加できます。 キーは同じプロファイルタイプと割り当てに適用されなければなりません。 異なるプロファイル、ユーザー、デバイスをターゲットにする必要がある場合は、別々のポリシーを作成しましょう。

ポリシーを作成する前に、管理されたGoogle Playから**Defender: Antivirus**を追加・承認し、それをIntuneと同期してください。 同期後、アプリはIntune上で**Microsoft Defender: Antivirus**として表示されます。 詳細については、「[Microsoft Intuneを使用して Android にMicrosoft Defender for Endpointをデプロイする](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/deploy-android)」を参照してください。

Intuneで **マネージド デバイス** アプリ構成ポリシーを作成する完全な手順については、「[アプリ構成ポリシーの作成](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/configure-managed-android#create-an-app-configuration-policy)」をご覧ください。 このパイプラインは、Intune ドキュメントを新しいタブで開きます。 ポリシーを作成する際は、必ず以下の設定から始めてください:

- **基本**タブ: 以下の設定を行ってください。

    - **[プラットフォーム]**: **[Android エンタープライズ]** を選択します。
    - **プロファイルタイプ**: 以下の値のいずれかを選択してください:

        - **すべてのプロファイルの種類**: サポートされているすべての登録の種類にポリシーを適用します。 Intuneの証明書プロファイルをアプリ設定ポリシーに関連付けることはできません。
        - **完全管理、専用、および企業所有の仕事用プロファイルのみ**: 本ポリシーは、企業所有の個人利用可能（COPE）デバイスおよび企業所有の業務専用（COBO）デバイスに適用されます。
        - **個人所有の仕事用プロファイルのみ**: BYOD の仕事用プロファイルにポリシーを適用します。
    - **ターゲットアプリ**:**選択アプリ**を選択し、**Microsoft Defender: Antivirus**を選択し、最後に**OK**を選択してください。
- **設定**タブ:**設定フォーマット**を**「設定デザイナーを使い」**を選択し、その後**「追加**」を選択します。

    - 開くフライアウトペインで、この記事の該当セクションで指定された設定キーを選択し、 **その後OK**を選択します。
    - 各キーの値を設定し、割り当てを完了してIntune手順に従ってポリシーを作成します。

### ネットワーク保護を構成する

ネットワーク保護は、不正な Wi-Fi ネットワークや証明書からの脅威を検出します。 セキュリティ管理者は、Microsoft Intune管理センターで信頼できるルート認証機関(CA)や自己署名証明書をリストアップし、エンドポイントとの信頼を確立できます。 ネットワーク保護はユーザーが安全なネットワークに接続するよう導き、関連する脅威を検知すると通知します。

ネットワーク保護には、Microsoft Intune管理センターでの機能設定や信頼された証明書の追加に関するコントロールが含まれます。 セキュリティ管理者は、AndroidデバイスからDefender for Endpointに送信されるデータを設定するためのプライバシー制御を有効にすることができます。

Defender for Endpointのネットワーク保護はデフォルトで有効です。 管理デバイスアプリの設定ポリシー手順を使い、以下の設定キーを追加してください:

- **Microsoft Defenderでネットワーク保護を有効にする**:このキーを追加すると、デフォルトの**設定値は**`0`となり、ネットワーク保護が無効になります。 ネットワーク保護を有効にするには、値を `1`に変更してください。

    重要

    このセクションの残りのネットワーク保護設定キーは、ポリシーに「**Enable Network Protection in Microsoft Defender**」がポリシーに追加され`1`に設定された場合にのみ有効となります。
- **ネットワーク保護のための信頼されたCA証明書リスト**:組織がプライベートルート認証機関(CA)を使用している場合、Intune(モバイルデバイス管理(MDM)ソリューションとユーザーデバイス間で明示的な信頼を確立しましょう。 信頼を確立することで、DefenderがルートCAを不正証明書としてフラグするのを防ぐことができます。

    - **値タイプ**:証明書のサムプリントを直接入力するためにデフォルト値 **の文字列** を保持してください。
    - **設定値**:Secure Hash Algorithm 1(SHA-1)証明書のサムプリントのカンマ区切りリストを以下のいずれかの形式で追加します:

        - `50 30 06 09 1d 97 d4 f5 ae 39 f7 cb e7 92 7d 7d 65 2d 34 31`
        - `503006091d97d4f5ae39f7cbe7927d7d652d3431`

        たとえば、「 `50 30 06 09 1d 97 d4 f5 ae 39 f7 cb e7 92 7d 7d 65 2d 34 31, 503006091d97d4f5ae39f7cbe7927d7d652d3431` 」のように入力します。 証明書のサムプリント内の他の分離文字(例: `:`)は無効です。
- **ネットワーク保護のプライバシーを有効にする**:ネットワーク保護におけるプライバシーの有効化または無効化。

    - **値タイプ**:整数
    - **構成値**:

        - `1`: 有効化(デフォルト)
        - `0`:無効化
- **ユーザーがネットワークと証明書を信頼できるように**:アプリ内のセキュリティのないネットワークや悪意ある証明書の信頼解除を許可または禁止します。

    - **値タイプ**:整数
    - **構成値**：

        - `1`:有効化
        - `0`: 無効化(デフォルト)
- **ネットワーク保護アラートの自動修復**:ユーザーが修復措置を取った際に修復アラートを有効または無効にします。 例えば、ユーザーがより安全な Wi-Fi アクセスポイントに切り替えたり、Defenderが検出した疑わしい証明書を削除したりします。 この設定はアラートにのみ適用され、デバイスのタイムラインイベントには影響しません。 オープンな Wi-Fi ネットワークや自己署名証明書の検出には適用されません。

    - **値タイプ**:整数
    - **構成値**:

        - `1`: 有効化(デフォルト)
        - `0`:無効化
- **オープンネットワークのネットワーク保護検出管理**:オープンネットワーク検出の有効化または無効化。

    - **値タイプ**:整数
    - **構成値**:

        - `2`: 有効化(デフォルト)
        - `1`:監査モード
        - `0`:無効化
- **証明書のネットワーク保護検出管理**:監査モードではイベントがセキュリティオペレーションセンター(SOC)管理者に送信されますが、Defenderが悪意ある証明書を検出してもユーザーに通知は届きません。 完全な機能を有効にするために値を `2` に設定してください。 値が`2`の場合、ユーザーは通知を受け取り、Defender が悪意のある証明書を検出すると、SOC 管理者にイベントが送信されます。

    - **値タイプ**:整数
    - **構成値**:

        - `2`:有効化
        - `1`:監査モード
        - `0`: 無効化(デフォルト)

注:

- Wi-Fi 脅威に対する包括的な保護のために、ユーザーはオンボーディング中に位置情報権限を付与し、「 **常に許可** 」を選択する必要があります。 ユーザーが「**使用中**」を選択したり許可を拒否した場合、Defender for Endpointは不正な証明書から保護しますが、オープンまたは疑わしい Wi-Fi ネットワーク上の脅威は検出できません。 詳細については [、「デバイスオンボーディング完了](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/deploy-android#complete-device-onboarding)」をご覧ください。
- 2025年5月以降、Microsoft Defenderポータルはモバイルデバイスがオープンな無線ネットワークに接続または切断された際、またはユーザーが自己署名証明書をダウンロード・インストール・削除した際にアラートを発生させなくなりました。 代わりに、これらの活動はデバイスタイムライン上で利用可能なイベントを生成します。 更新された体験には以下の変更点が含まれています:

    - これらの変更を有効にするには、ユーザーが2025年5月中旬以降にリリースされたAndroid版のDefender for Endpointにアップデートする必要があります。 それ以外の場合は、以前のアラート体験がそのまま維持されます。 管理者が自動修復キーを有効にすると、変更が施行されると古いアラートは自動的に解決されます。
    - ユーザーが同じ24時間内にオープンな無線ネットワークに複数回接続または切断した場合、その期間中に生成される接続イベントと切断イベントは1回のみで、デバイスのタイムラインに送信されます。
    - **ユーザーがネットワークを信頼できるように:**アップデート後、オープンワイヤレスネットワーク(信頼ネットワークを含む)の接続・切断イベントがデバイスのタイムラインに送信されます。
    - **ユーザー許可証明書**:アップデート後、ユーザートラスト証明書を含む自己署名証明書のダウンロード、インストール、削除に関するイベントがデバイスタイムラインに送信されます。
    - これらの活動に関する以前の警戒経験はGCCテナントにも引き続き適用されます。

### プライバシー管理の概要

プライバシー管理により、セキュリティ管理者はAndroidデバイスからDefender for Endpointが送信する脅威情報を制限できます:

- **マルウェア報告**:プライバシーが有効になっている場合、Defender for Endpointはマルウェア警告レポートに悪意のあるアプリ名やその他のアプリ詳細を送信しません。 詳細については、「マルウェア脅威レポートのプライバシーを構成する」をご覧ください。
- **フィッシング報告**:プライバシーが有効になっている場合、Defender for Endpointはフィッシング警告報告にドメイン名や危険なウェブサイト情報を送信しません。 詳細については、「 フィッシングアラート報告のプライバシー設定」をご覧ください。
- **アプリの脆弱性評価**:デフォルトでDefender for Endpointはワークプロファイルにインストールされたアプリのリストを脆弱性評価のために送信します。 セキュリティ管理者はプライバシーを有効にして、このアプリインベントリの送信を防ぐことができます。 詳細については、「 Android Enterpriseの作業プロファイルのためのアプリインベントリプライバシーの設定」をご覧ください。
- **ネットワーク保護**:プライバシーが有効になっている場合、Defender for Endpointはネットワーク情報を送信しません。 詳細については、「 プライバシーアラートレポートの設定」をご覧ください。

**前提条件**:ポータル サイト バージョン 5.0.6621.0(2025年6月)以降をインストールしてください。

#### プライバシー アラート レポートを構成する

セキュリティ管理者は、Android上でDefender for Endpointから送信されるフィッシングやマルウェア報告に対してプライバシー管理を有効にできます。 Defenderが対応する脅威を検知すると、これらのコントロールによりドメインやアプリの詳細がアラートに送信されるのを防ぎます。

管理対象デバイスのアプリ構成ポリシー手順を使いましょう。 以下の構成キーのいずれかまたは両方を追加してください:

- **レポート内のURLを非表示**にする:

    - **値タイプ**:整数
    - **構成値**：

        - `1`: フィッシング警報報告でドメインおよびウェブサイトの詳細を隠す。
        - `0`: フィッシングアラート報告にドメインおよびウェブサイトの詳細を含める(デフォルト)。
- **レポートでアプリの詳細を非表示:**

    - **値タイプ**:整数
    - **構成値**：

        - `1`: マルウェア警告レポートでアプリ名やパッケージ情報を隠す。
        - `0`: マルウェア警告レポートにアプリ名とパッケージ情報をデフォルトで含めてください。

#### エンドユーザーのプライバシー管理

エンドユーザーのプライバシー管理により、ユーザーはDefender for Endpointが組織と共有する脅威情報を選択できます。 利用可能状況はAndroid Enterpriseのプロファイルによって異なります:

- **作業プロファイル**:エンドユーザーのプライバシー管理は利用できません。 セキュリティ管理者は、作業プロファイルから共有される情報を管理します。
- **個人プロフィール**:エンドユーザーのプライバシー管理は、Defenderアプリの**設定**&gt;**プライバシー**に表示されます。 サポートされる業務および個人プロフィールの設定については、「 [サポートされたAndroid登録シナリオ](https://learn.microsoft.com/ja-jp/defender-endpoint/mtd#supported-android-enrollment-scenarios)」をご覧ください。

セキュリティ管理者が対応するプライバシー設定を有効にすると、ユーザーは以下のコントロールを設定できます:

- **安全でないサイト情報**:Defenderがフィッシングアラートレポートでドメインやウェブサイトの詳細を送信するかどうかを制御します。 管理者設定については、「 フィッシングアラート報告のプライバシー設定」をご覧ください。
- **悪意のあるアプリケーション**:Defenderがマルウェアアラートレポートでアプリ名やパッケージ情報を送信するかどうかを制御します。 管理者設定については、「 マルウェア脅威報告のためのプライバシー設定」をご覧ください。
- **ネットワーク保護**:Defenderがネットワーク保護レポートでネットワークおよび証明書の詳細を送信するかどうかを制御します。 管理者の設定については、「 ネットワーク保護の設定」を参照してください。

これらのプライバシー管理の変更は、デバイスコンプライアンスチェックや 条件付きアクセスには影響しません。

### 個人所有デバイス向けにアプリの脆弱性評価を設定する

Android バージョン 1.0.3425.0303 の Defender for Endpoint(2021年10月)から、Microsoft Defender 脆弱性の管理 はオンボーディングされたモバイルデバイスにインストールされたオペレーティングシステム(OS)やアプリを評価できます。

注:

脆弱性評価は、Microsoft Defender for Endpointの[Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)の一部です。

脆弱性評価に含まれるアプリは、個人所有のデバイスの管理方法によって異なります。

- **Android Enterpriseが個人所有のワークプロファイルを持つデバイス**:Defender for Endpointは、ワークプロファイルにインストールされたアプリのみを評価します。 個人プロフィールのアプリにアクセスできません。
- **デバイス管理者モード**:アプリの脆弱性評価はデフォルトで有効になっていません。 セキュリティ管理者はMicrosoft Intuneを通じてこの機能を有効にし、デバイスにインストールされたアプリのリストを収集できます。

Defender for EndpointがサポートするAndroid Enterprise管理モードの詳細については、「[サポート済みAndroid登録シナリオ](https://learn.microsoft.com/ja-jp/defender-endpoint/mtd#supported-android-enrollment-scenarios)」をご覧ください。

デフォルトでは、Defender for Endpointは作業プロファイル内のアプリ一覧をMicrosoft Defender 脆弱性の管理に送り、評価を受けます。 このアプリインベントリがターゲットユーザーに送信されるのを防ぐには、 管理デバイスアプリの設定ポリシー手順 を使い、プロファイルタイプを ** 「ワークプロファイルのみ」Personally-Owned** 設定してください。 以下の構成キーを追加してください:

- **TVMプライバシーを有効にする**:

    - **値タイプ**:整数
    - **構成値**:

        - `0`: ワークプロファイルアプリの脆弱性評価用インベントリを送信(デフォルト)。
        - `1`:ワークプロファイルアプリのインベントリを脆弱性評価のために送らないでください。

このプライバシー設定は、デバイスコンプライアンスチェックや条件付きアクセスには影響しません。

### APK 以外のファイル スキャンを構成する

Androidアプリケーションパッケージ(APKファイル)をスキャンするだけでなく、Android版Defender for Endpointは、ユーザーがダウンロード、受信、またはデバイスに保存する文書、圧縮アーカイブ、スクリプトなどの非APKファイルもスキャンできます。 この機能により、マルウェア保護はより多くのファイル形式に拡張されます。

次の管理シナリオでは、登録されているデバイスで APK 以外のファイル スキャンがサポートされています。

- 仕事用プロファイルを持つ個人所有のデバイス (BYOD)
- 仕事用プロファイルを持つ企業所有のデバイス (COPE)
- 企業所有のフル マネージド デバイス (COBO)

注:

エンドポイントのDefenderでは、Android プロファイルの境界が考慮されます。 仕事用プロファイルがあるデバイスでは、Defenderは仕事用プロファイル内のファイルのみをスキャンします。 ユーザーの個人プロファイル内のファイルにアクセスしたりスキャンしたりすることはできません。

非APKファイルのスキャンを有効にするには、 管理デバイスアプリの設定ポリシー手順を使用し、以下の設定キーを追加してください:

- **[プレビュー] Microsoft Defenderで非APKファイルスキャンを有効にする**:

    - **値タイプ**:整数
    - **構成値**：

        - `1`: 非APKファイルスキャンを有効にしてください。
        - `0`: 非APKファイルスキャンを無効にしてください(デフォルト)。

ポリシーが適用されていることを確認するには、 **EnableNonAPKFileScan** が存在し、ターゲット デバイスで `1` に設定されていることを確認します。

Defender for Endpoint が非 APK ファイル内のマルウェアを検出すると、ユーザーはデバイスが危険にさらされていることを示す通知を受け取り、[Microsoft Defender ポータル](https://security.microsoft.com)にアラートが表示されます。 セキュリティ チームは、エンドポイント検出の他のDefenderと同じマルウェア アラート エクスペリエンスを使用して、脅威を調査して修復します。

### フィッシング アラート レポートのプライバシーを構成する

フィッシング報告のプライバシー管理により、フィッシング脅威報告におけるドメイン名やウェブサイト情報の収集を無効化できます。 この設定を使って、Defender for Endpointが悪意あるウェブサイトやフィッシングサイトを検出・ブロックした際にドメイン名を収集するかどうかを選びます。

ワークプロファイルの対象ユーザーのプライバシーを有効にするには、Managed devices アプリ構成ポリシーの手順をご利用ください。 以下の構成キーを追加してください:

- **DefenderExcludeURLInReport**:

    - **値タイプ**:整数
    - **構成値**：

        - `1`:プライバシーを有効にしてください。
        - `0`: プライバシーを無効に(デフォルト)。

このプライバシーコントロールのオン・オフは、デバイスコンプライアンスチェックや条件付きアクセスには影響しません。

### マルウェア脅威レポートのプライバシーを構成する

マルウェア脅威報告のプライバシー管理により、マルウェア脅威報告から名前やパッケージ情報を含むアプリの詳細収集を無効化できます。 この設定を使って、Defender for Endpointが悪意のあるアプリを検出した際にアプリ名を収集するかどうかを選びます。

ワークプロファイルのターゲットユーザーのプライバシーを有効にするには、 管理デバイスアプリの設定ポリシー手順をご利用ください。 以下の構成キーを追加してください:

- **DefenderExcludeAppInReport**:

    - **値タイプ**:整数
    - **構成値**:

        - `1`:プライバシーを有効にしてください。
        - `0`: プライバシーを無効に(デフォルト)。

このプライバシーコントロールの使用は、デバイスコンプライアンスチェックや条件付きアクセスには影響しません。 例えば、悪意のあるアプリを搭載したデバイスは常にリスクレベルが **Medium**に設定されています。

### サインアウトを無効にする

Defender for Endpointはアプリ内のサインアウトボタンなしで展開をサポートしています。 ボタンを隠すことで、ユーザーがデバイスを改ざんするのを防ぐことができます。 Managed devices のアプリ構成ポリシー手順を使いましょう。 以下の構成キーを追加してください:

- **サインアウトを無効にする**:

    - **値タイプ**:整数
    - **構成値**:

        - `1`:サインアウトボタンを隠せ。 この値は、Android Enterpriseの個人所有の作業用プロファイル、完全管理デバイス、企業所有の作業用プロファイルデバイスのデフォルトです。
        - `0`:サインアウトボタンを表示。

### デバイスのタグ付けを構成する

Android版Defender for Endpointは、オンボーディング時にモバイルデバイスの一括タグ付けをサポートします。 セキュリティ管理者はIntuneアプリの設定ポリシーを通じてデバイスタグを設定し、ユーザーのデバイスに展開します。 ユーザーがDefenderをインストールして有効化した後、クライアントアプリはデバイスタグをMicrosoft Defenderポータルに送信します。 タグはデバイスインベントリに表示されます。

デバイス タグを構成するには、「マネージド デバイスのアプリ構成ポリシーの手順」を使用します。 以下の構成キーを追加してください:

- **DefenderDeviceTag**:

    - **値タイプ**:文字列
    - **構成値**:

        - 新しいタグを割り当てるには、デバイスタグの値を入力してください。
        - 既存のタグを編集するには、値を変更してください。
        - 既存のタグを削除するには、ポリシーから設定キーを削除してください。

注:

タグが Intune と同期され、Microsoft Defender ポータルに渡されるには、事前にユーザーが Defender アプリを開く必要があります。 タグがポータルに表示されるまでに最大18時間かかることもあります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/android-configure-mam"} -->
## AndroidでMAMを使ってMicrosoft Defender for Endpointを設定する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure-mam
- Service: defender-endpoint / android
- Article date: 2026-09-15
- Summary: IntuneのMAMポリシーを使用して、登録済みまたは未登録のAndroidデバイスに対してMicrosoft Defender for Endpointのリスクシグナルとセキュリティ機能を設定します。

Android版のMicrosoft Defender for Endpointは、Microsoft Intuneモバイルアプリケーション管理(MAM)をサポートし、Intuneモバイルデバイス管理(MDM)に登録されているか登録されていないデバイスに対応しています。 他の企業向けモビリティ管理ソリューションを使用する組織も、管理されたアプリ内の組織データを保護するためにIntune MAMを利用できます。

Intuneアプリ保護ポリシーでは、Defender for Endpointデバイスリスクシグナルを用いて、管理されたアプリに条件付きローンチアクションを適用します。 アプリ設定ポリシーは、ウェブ保護、ネットワーク保護、プライバシー、ファイルスキャン、オプション権限、サインアウトコントロール、デバイスタグなどのDefender機能を制御します。

この記事では、管理者およびエンドユーザーの前提条件、Intuneポリシーで使用するDefenderの設定、そしてエンドユーザーのオンボーディング体験について説明します。

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 IntuneはDefender for Endpointの一部ではない別の製品です。 すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Android版Defender for Endpointは以下のMAM構成をサポートしています:

- **MaMを用いたIntune MDM**:Intuneはデバイスを管理し、管理されたアプリにアプリ保護ポリシーを適用します。
- **デバイス登録なしのMAM**:Intuneは、登録されていないデバイスの管理されたアプリに [アプリ保護ポリシー](https://learn.microsoft.com/ja-jp/intune/intune-service/apps/app-protection-policy) を適用します。 この構成はMAM-WEとも呼ばれ、第三者のエンタープライズモビリティ管理プロバイダーに登録されたデバイス上のアプリを保護することができます。

[Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)を使って両方の構成でアプリを管理してください。

### 前提条件

#### 管理者の前提条件

ユーザーがDefender for EndpointをMAMモードでオンボードする前に、Defender for EndpointをIntuneに接続し、Androidアプリ保護ポリシー用のコネクタを有効にし、アプリ保護ポリシーを作成してください。

統合を設定するには、以下の権限が必要です:

- Intuneでは、 **エンドポイントセキュリティマネージャー** の役割または同等の権限でモバイル脅威防御設定を管理できます。
- Microsoft Entra ID では、**セキュリティ管理者** ロール、または Defender for Endpoint のセキュリティ設定を管理するアクセス許可。

#### Defender for Endpoint を Intune に接続する

接続手順の詳細については、「[Connect Microsoft Defender for Endpoint to Intune](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/advanced-threat-protection-configure#connect-microsoft-defender-for-endpoint-to-intune)」をご覧ください。

次の設定を確認します。

- [Microsoft Defender ポータル](https://security.microsoft.com/securitysettings/endpoints/integration)の**「その他のオプション」**ページで、**Microsoft Intune 接続**が**オン**になっていることを確認してください。
- [Microsoft Intune管理センター](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/atp)の**エンドポイントセキュリティ|Microsoft Defender for Endpoint**ページで、以下の設定を確認してください:

    - ページの上部には「 **接続状態** が **有効」**となっています。
    - **アプリ保護 policy evaluation** セクションでは、**Connect Android devices to Defender for Endpoint** は **On** です。

#### アプリ保護ポリシーを作成する

*アプリ保護ポリシー*は、管理されたアプリ内の組織データを保護するルールです。 [Intune App SDK](https://learn.microsoft.com/ja-jp/intune/intune-service/developer/app-sdk)に統合されたり、[Intune App Wrapping Tool](https://learn.microsoft.com/ja-jp/intune/intune-service/developer/apps-prepare-mobile-application-management)でラップされたアプリは、Intuneで管理可能です。 サポートされているパブリックアプリについては、[Microsoft Intune保護アプリ](https://learn.microsoft.com/ja-jp/intune/intune-service/apps/apps-supported-intune-apps)をご覧ください。

Android app protectionポリシーの作成および割り当て手順の詳細については、「[アプリ保護 policiesの概要](https://learn.microsoft.com/ja-jp/intune/intune-service/apps/app-protection-policy)」をご覧ください。 このパイプラインは、Intune ドキュメントを新しいタブで開きます。

ポリシーを作成する際には、以下のDefender固有の設定を設定してください:

- **ポリシー タイプ**: [Microsoft Intune 管理センター](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/AppsMenu/%7E/protection)の **[アプリ | 保護]**ページで、**[作成]**&gt;**[Android]** の順に選択します。
- **アプリ** タブ:少なくとも1つの管理アプリを追加してください。 管理されたデバイス、管理されていないデバイス、または管理状態の任意のデバイスにアプリをターゲットにすることができます。
- **条件付きローンチ** タブ: **デバイス条件** セクションで **最大許容デバイス脅威レベル** を選択し、以下の設定を設定します。

    - **価値**:組織が許容する最大脅威レベルを選択します:**セキュア、** **ロー**、**ミディア**ム、**またはハイ**。
    - **アクション**: **アクセスをブロック** するか **データ消去**を選択します。

Defender for EndpointはIntuneとデバイス脅威レベルを共有しています。 ユーザーがターゲットを絞った管理アプリにサインインすると、IntuneはDefenderデバイスのリスク信号を評価し、設定されたアクションを適用します。

注:

アンロールデバイスについては、**管理**デバイスポリシーではなく**管理**アプリポリシーを使って一般的なアプリ設定を設定してください。

複数のアプリ構成ポリシーが、同じアプリとユーザーに対して同じキーに異なる値を割り当てた場合、Intune は競合を解決しません。 競合を防ぐために、各設定キーに対して同じアプリとユーザーに1つの値だけを割り当ててください。

#### エンド ユーザーの前提条件

ユーザーがオンボーディングを開始する前に、以下の要件が満たされているか確認してください:

- このデバイスはAndroid 10.0以降のシステムで動作しています。
- Intune ポータル サイトのブローカーアプリがインストールされています。
- ユーザーは管理アプリに必要なライセンスを持っています。
- 管理されたアプリはインストールされています。

### エンドユーザーのオンボーディング

注:

ユーザーはDefenderアプリをダウンロードまたは開くことでオンボーディングを始めることができます。 オンボーディングは、ポリシーが明示的にこの動作を変更しない場合、デフォルトで有効化されます。

ターゲット型管理アプリがDefender for Endpointの有効化されていないことを検知すると、IntuneはユーザーにDefenderアプリのインストールと有効化を案内します。 一般的なAndroidのインストールおよびアクティベーション手順については、「モバイル [端末にモバイル脅威防御アプリをインストールする](https://learn.microsoft.com/ja-jp/intune/user-help/security/setup-mobile-threat-defense#activation-for-android-app)」をご覧ください。 アクティベート後、ユーザーは管理されたアプリに戻り、「 **継続** 」を選択してサインインします。

### 管理されたアプリの設定ポリシーを作成する

残りのセクションのDefender設定はIntune管理アプリの設定ポリシーを使用しています。 キーが同じ割り当てに適用される場合は、複数の Defender 構成キーを 1 つのポリシーに追加できます。 異なる設定や割り当てが必要な場合は別々のポリシーを作成しましょう。

手順の詳細については、「[管理対象アプリのアプリ構成ポリシーを追加する](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/configure-managed-apps#add-an-app-configuration-policy-for-managed-apps-on-iosipados-and-android-devices)」をご覧ください。 このパイプラインは、Intune ドキュメントを新しいタブで開きます。

ポリシーを作成するときは、次の設定を使用します。

- **ポリシーの種類**: [Microsoft Intune 管理センター](https://intune.microsoft.com/#view/Microsoft_Intune_Apps/ConfigPoliciesMenu/%7E/appConfigurationPolicies)の**アプリ | 構成**ページで、**作成**&gt;**管理対象アプリ**を選択します。
- **基本**タブ: 以下の設定を行ってください。

    - **ターゲット ポリシー:** **選択したアプリ** が選択されていることを確認します。
    - **パブリックアプリ**を選択してください:**+パブリックアプリを選択し**、**Microsoft Defender Endpoint Android**を見つけて選択し、その後**選択**を選択します。
- **設定** タブ: **一般的な設定設定** セクションで、以下の手順を行います:

    - この記事の該当するセクションで指定された名前と値を追加してください。
    - Defender for Endpoint を構成するすべての `1` ポリシーに、値 `DefenderMAMConfigs` を持つ  を追加してください。 例外は、価値が`0`となるエンドユーザーオンボーディングを無効にするポリシーです。 このキーを **管理デバイス** ポリシーに追加しないでください。

### Web 保護を構成する

[ウェブ保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview) は、ウェブ脅威やフィッシング攻撃からデバイスを守ります。 フィッシング対策やURLやドメインのカスタムインジケーターもサポートされています。 Web コンテンツ フィルタリングは現在、モバイル プラットフォームではサポートされていません。

Managed apps app configuration policy 手順を使用します。 **設定**タブの**一般設定**セクションに、以下の設定キーを追加してください:

- **名前**: `antiphishing`
- **値**:

    - `1`:フィッシング防止を有効にしてください。
    - `0`:フィッシング防止を無効にしてください。
- **名前**: `vpn`
- **値**:

    - `1`: ウェブ保護で使用されるローカル仮想プライベートネットワーク(VPN)を有効にします。
    - `0`:VPNを無効にしてください。

すべてのウェブ保護を無効にするには、両方のキーを `0`に設定してください。 VPNなしでフィッシング対策を有効にしたい場合は、 `antiphishing` を `1` に、 `vpn` を `0`に設定してください。

### ネットワーク保護を構成する

ネットワーク保護は、不正な Wi-Fi ネットワークや証明書からの脅威を検出します。 機能の挙動、対応する検知モード、プライバシー制御、最新イベントの状況概要については [、「ネットワーク保護の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure#configure-network-protection)」をご覧ください。

Managed apps app configuration policy 手順を使用します。 **設定**タブの**一般設定**セクションに該当する設定キーを追加してください:

- **名前**: `DefenderNetworkProtectionEnable`。 ネットワーク保護の有効化または無効化。 残りのネットワーク保護キーは、このキーが `1`に設定された場合にのみ有効になります。
- **値**:

    - `0`:無効化。
    - `1`: 有効化(デフォルト)。
- **名前**: `DefenderAllowlistedCACertificates`。 ルート認証機関(CA)および自己署名証明書の信頼を確立します。
- **値**:証明書のサムプリントを含む文字列を入力するか、値を入力しない(デフォルト)。
- **名前**: `DefenderCertificateDetection`。 悪意ある証明書検出を制御します。 監査モードでは、ユーザーに通知せずにイベントがデバイスタイムラインに送信されます。 有効化されると、ユーザーに通知が届き、イベントがデバイスのタイムラインに送信されます。
- **値**:

    - `0`: 無効化(デフォルト)。
    - `1`: 監査。
    - `2`: 有効にする。
- **名前**: `DefenderOpenNetworkDetection`。 オープンネットワーク検出を制御します。 監査モードでは、ユーザーに通知せずにイベントがデバイスタイムラインに送信されます。 有効化されると、ユーザーに通知が届き、イベントがデバイスのタイムラインに送信されます。
- **値**:

    - `0`:無効化。
    - `1`: 監査。
    - `2`: 有効化(デフォルト)。
- **名前**: `DefenderEndUserTrustFlowEnable`。 安全でないネットワークや悪意のある証明書を信頼する、または信頼を解除する際のアプリ内エクスペリエンスを制御します。
- **値**:

    - `0`: 無効化(デフォルト)。
    - `1`: 有効にする。
- **名前**: `DefenderNetworkProtectionAutoRemediation`。 ユーザーがより安全な Wi-Fi アクセスポイントへの切り替えや疑わしい証明書の削除などの行動を取った際の修復アラートを制御します。
- **値**:

    - `0`:無効化。
    - `1`: 有効化(デフォルト)。
- **名前**: `DefenderNetworkProtectionPrivacy`。 ネットワーク保護データの収集を制御します。 プライバシーが無効化されると、ユーザーは悪意のある Wi-Fi や証明書データの共有に同意を求められます。 プライバシーを有効にすると、ユーザーに促されることもなく、アプリのデータも収集されません。
- **値**:

    - `0`:無効化。
    - `1`: 有効化(デフォルト)。

注:

Wi-Fi 脅威に対する包括的な保護のために、ユーザーは位置情報の許可を付与し、「 **常に許可**」を選択する必要があります。 ユーザーが「**使用中**」や「ロケーション権限を拒否」を選択すると、Defender for Endpointは不正な証明書から保護しますが、オープンまたは疑わしい Wi-Fi ネットワーク上の脅威は検出できません。

### プライバシー制御を構成する

プライバシー管理により、Defender for Endpointがフィッシング報告でドメイン情報を収集したり、マルウェア報告でアプリ情報を収集したりするのを防ぐことができます。 ネットワーク情報は「ネットワーク保護の設定」の`DefenderNetworkProtectionPrivacy`によって別途制御されます。

Managed apps app configuration policy 手順を使用します。 **設定** タブの**一般構成設定**セクションで、以下の1つまたは両方の構成キーを追加してください:

- **名前**: `DefenderExcludeURLInReport`
- **値**:

    - `1`:フィッシング報告でドメイン名や安全でないウェブサイト情報を収集しないでください。
    - `0`: ドメイン名および安全でないウェブサイトの詳細を収集(デフォルト)。
- **名前**: `DefenderExcludeAppInReport`
- **値**:

    - `1`:マルウェア報告でアプリ名やパッケージ情報を収集しないでください。
    - `0`: アプリ名とパッケージ情報を収集します(デフォルト)。

### APK 以外のファイル スキャンを構成する

Androidアプリケーションパッケージ(APKファイル)をスキャンするだけでなく、Android版Defender for Endpointは文書、圧縮アーカイブ、スクリプトなどの非APKファイルもスキャンできます。 エンドポイントのDefenderは、Android プロファイルの境界を尊重し、ユーザーの個人プロファイル内のファイルにアクセスできません。

Managed apps app configuration policy 手順を使用します。 **設定**タブの**「一般設定」**セクションに、以下の設定キーを追加してください:

- **名前**: `EnableNonAPKFileScan`
- **値**:

    - `1`: 非APKファイルスキャンを有効にしてください。
    - `0`: 非APKファイルスキャンを無効にしてください(デフォルト)。

### オプション権限

オプション権限により、VPNやアクセシビリティ権限を付与せずにオンボーディングを完了できます。 ユーザーは後でこれらの権限を確認して付与することができます。

#### オプション権限の設定

Managed apps app configuration policy 手順を使用します。 **「設定」**タブの**「一般設定」**セクションで、以下の1つまたは両方の設定キーを追加してください:

- **名前**: `DefenderOptionalVPN`
- **値**:

    - `1`:オンボーディング時にVPN権限をスキップできるように。
    - `0`: オンボーディング時にVPN権限を要求する(デフォルト)。
- **名前**: `DefenderOptionalAccessibility`
- **値**:

    - `1`:オンボーディング時にアクセシビリティ許可をスキップできるように。
    - `0`: オンボーディング時にアクセシビリティ許可を要求する(デフォルト)。

#### オンボーディング時の任意の権限に関するユーザーフロー

オプション権限を有効にすると、ユーザーは以下の動作を経験します:

1. ユーザーはVPN権限、アクセシビリティ権限、またはその両方をスキップしてオンボーディングを完了できます。
2. デバイスはオンボードし、ユーザーが権限をスキップしても心拍を送ります。
3. 両方の権限が無効になっているとウェブ保護は有効ではありません。 ウェブ保護は、ユーザーが権限のいずれかを付与したときに部分的に有効になります。
4. ユーザーは後にDefenderアプリからウェブ保護を有効にすることができます。 ウェブ保護を有効にすると、デバイスにVPN設定がインストールされます。

注:

任意の権限設定とウェブ保護の無効化には異なる効果があります。 オプション権限は、オンボーディング時に権限をスキップし、後で付与できるようにします。 ウェブ保護を無効にすると、ユーザーはウェブ保護なしでオンボードできますが、後で有効にすることはできません。

### サインアウトを無効にする

サインアウトボタンを隠すことで、ユーザーがDefenderアプリからサインアウトするのを防ぎ、Defender for Endpointが引き続き動作するようにします。

Managed apps のアプリ構成ポリシーの手順をご利用ください。 **設定**タブの**一般設定**セクションに、次の設定キーを追加してください:

- **名前**: `DisableSignOut`
- **値**:

    - `1`:サインアウトボタンを隠せ。
    - `0`: サインアウトボタン(デフォルト)を表示します。

### デバイスのタグ付けを構成する

Android版Defender for Endpointは、オンボーディング時にモバイルデバイスの一括タグ付けをサポートします。 ユーザーがDefenderをインストールして有効化した後、クライアントアプリはデバイスタグをMicrosoft Defenderポータルに送信します。 タグはデバイスインベントリに表示されます。

「Managed apps アプリの構成ポリシー」手順を使用してください。 **設定**タブの**一般設定**セクションに、以下の設定キーを追加してください:

- **名前**: `DefenderDeviceTag`
- **値**:

    - 新しいタグを割り当てるには、デバイスタグの文字列値を入力します。
    - 既存のタグを編集するには、値を変更してください。
    - 既存のタグを削除するには、ポリシーからキーを削除してください。

注:

タグが Intune と同期され、Microsoft Defender ポータルに渡されるには、事前にユーザーが Defender アプリを開く必要があります。 タグがポータルに表示されるまでに最大18時間かかることもあります。

### エンドユーザーのオンボーディングを無効にする

Android 上の Defender for Endpoint は、MAM モードで既定で有効になっています。 ユーザーが登録されていないデバイスで Defender をダウンロードして設定するのを防ぐには、Managed apps app configuration policy 手順を使って、**[設定]** タブの **[一般的な構成設定]** セクションに以下の構成キーを追加してください:

- **名前**: `DefenderMAMConfigs`
- **値**:

    - `0`: エンドユーザーのオンボーディングを無効にしてください。
    - `1`: エンドユーザーオンボーディングを有効にする(デフォルト)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/android-mobile-threat-defense-role"} -->
## Microsoft Defender for Endpoint の Android 向け Mobile Threat Defense (MTD) ロール - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/android-mobile-threat-defense-role
- Service: defender-endpoint / android
- Article date: 2026-07-20
- Summary: Android Mobile Threat Defense Roleが、管理されたAndroidデバイスにおいてMicrosoft Defender for Endpointに改ざん防止および信頼性保護を提供する方法を学びましょう。

Android **Mobile Threat Defense (MTD) ロール** は、Android Enterprise デバイス管理プロバイダーがモバイル セキュリティ アプリケーションに割り当てるプラットフォーム機能です。 ロールが割り当てられると、Android によって、セキュリティ ソリューション用に設計されたアプリケーション プラットフォーム レベルの保護と特権が付与されます。 テナントごとに MTD ロールを保持できるアプリケーションは 1 つだけです。

管理対象 Android デバイスにMicrosoft Defender for Endpointを展開する組織は、Microsoft Intuneを介してデバイスの MTD アプリケーションとしてDefenderを割り当てることができます。 Defenderが Android MTD ロールを保持すると、継続的な保護の維持、Defenderのオンボード状態の維持、マネージド デバイスでのDefender サービスの信頼性の向上に役立つプラットフォーム レベルの保護が得られます。 ロールを割り当てる前に、この記事で後述する前提条件を確認してください。

Note

Android MTD ロールは、Android Enterprise プラットフォームロールです。 これは、Microsoft Defender for Endpointのモバイル脅威防御機能とは異なります。 詳細については、[AndroidおよびiOS向けのMicrosoft Defender for Endpointモバイル脅威防御](https://learn.microsoft.com/ja-jp/defender-endpoint/mtd)をご覧ください。

### MTD ロールが提供する機能

Microsoft Defender for Endpointが Android MTD ロールを保持すると、マネージド Android デバイスでのDefenderの信頼性と回復性を向上させるプラットフォーム レベルの機能が得られます。

- **強制停止アクションに対する保護**: 既定では、ユーザーは Android 設定からアプリケーションを強制的に停止できます。 MTD ロールは、ユーザーがデバイス設定を使用してDefenderを強制的に停止することを防ぎ、継続的な保護を提供するためにDefenderを維持するのに役立ちます。
- **アプリ データクリアに対する保護**: ユーザーは通常、Android 設定からアプリケーション データをクリアできます。この設定により、アプリの構成を削除し、アプリケーションの状態をリセットできます。 MTD ロールでは、ユーザーが Defender アプリのデータを消去できないようにします。これにより、Defender のオンボード状態とセキュリティ構成を維持するのに役立ちます。
- **自動バッテリ最適化の除外**: Android のバッテリー最適化では、アプリケーションのバックグラウンド アクティビティを制限できます。 MTD ロールは、Android 14 以降のバッテリ最適化制限からDefenderを自動的に除外するため、ユーザーは手動でアクセス許可を付与する必要がなく、Defenderはバックグラウンドで実行を継続します。 詳細については、「 制限事項」を参照してください。
- **セキュリティ体制の強化**: これらのプラットフォームによって強制される保護により、Defender サービスがユーザーアクションまたはデバイスの電源管理設定によって中断される可能性が低くなります。これにより、Defenderのオンボード状態を維持し、継続的な保護を維持するのに役立ちます。

### Prerequisites

管理者が Android MTD ロールをエンドポイントのDefenderに割り当てる前に、次の前提条件が満たされていることを確認します。

- エンドポイントのDefenderは、管理対象の Android デバイスにデプロイされます。
- Microsoft Intuneは、ターゲットの Android デバイスを管理します。
- Defender for EndpointとIntuneの統合が設定されています。 この要素はモバイル脅威防御コネクターです。
- デバイスは、サポートされている Android Enterprise 登録シナリオを使用して Android [Management API](https://developers.google.com/android/management) を使用して登録されます。
- エンドポイントのDefenderは、必要なアプリケーションとしてデバイスに割り当てられます。

登録シナリオについては [「サポートされたAndroid登録シナリオ](https://learn.microsoft.com/ja-jp/defender-endpoint/mtd#supported-android-enrollment-scenarios)」を参照してください。

### サポートされている登録シナリオ

現在、Android MTD ロールは、次の Android Enterprise 登録シナリオでサポートされています。

- 企業所有のフル マネージド (COBO)
- 企業所有の仕事用プロファイル (COPE)

Android Enterprise 個人所有の仕事用プロファイル (BYOD) デバイスはサポートされていません。

### 制限事項

- 自動バッテリー最適化の除外は、Android 14 以降に適用されます。 以前のバージョンの Android では、ユーザーはオンボード中にバッテリー最適化のアクセス許可を手動で付与します。
- MTD ロールは、Android Enterprise 個人所有の仕事用プロファイル (BYOD) デバイスではサポートされていません。
- テナントごとに Android MTD ロールを保持できるアプリケーションは 1 つだけです。
- MTD ロールは、Android では管理されない Defender のオンボーディング要件を代替するものではありません。

### ユーザー エクスペリエンス

エンドポイントのDefenderに MTD ロールが割り当てられた後、ユーザーには次の変更が表示されます。

- 簡単なオンボーディング エクスペリエンス。 Defenderは、Android 14 以降のバッテリ最適化アクセス許可から自動的に除外されます。 管理者は、デバイスのセットアップ中にDefenderの自動起動を有効にすることもできます。そのため、Defenderは、ユーザーがアプリを開かずに初期構成を完了します。
- Microsoft Defenderの**強制停止**オプションが無効になっています。
- Microsoft Defenderの **[データのクリア]** オプションは使用できません。

これらの保護は、ユーザーの日常的なデバイスの使用状況には影響しません。

### Android MTD ロールをデプロイする

Android MTD ロールは、デバイス管理ソリューションを通じて割り当てられます。 Microsoft Intune では、Defender for Endpoint のモバイル脅威防御コネクタを通じて、Defender for Endpoint にロールを付与します。 次に、サポートされているAndroid Enterpriseデバイスグループに設定をターゲットにします。 ポリシーが展開されると、デバイスの登録中または既存の管理対象デバイスでのポリシー同期によって、ロールが自動的に割り当てられます。

ロールの概要については、 [Android の Mobile Threat Defense ロールに関するページを](https://learn.microsoft.com/ja-jp/intune/device-security/mobile-threat-defense/overview#mobile-threat-defense-role-for-android)参照してください。 そのロールを付与するコネクタのトグル オプションについては、Microsoft Intune のドキュメントの [Mobile Threat Defense ロール](https://learn.microsoft.com/ja-jp/intune/device-security/mobile-threat-defense/enable-connector#mobile-threat-defense-role) を参照してください。

Defender for Endpointコネクタでは、COBOやCOPEデバイスでセットアップ時に自動的にDefenderを起動する別のスイッチをオンにすることもできます。 この切り替えには、Defender for Endpoint に MTD ロールのアクセス許可を付与する必要があります。

#### 既存のデプロイにロールを割り当てる

Android MTD ロールは、既に登録され、エンドポイントのDefenderで保護されているデバイスに割り当てることができます。 MTD ロール ポリシーが適用されると、Android は次のポリシー同期サイクル中にロールを付与します。 MTD ロールによって提供されるプラットフォーム保護を受けるために、既存のデバイスを再登録する必要はありません。

### MTD ロールの保護設定を確認する

Defender for EndpointにMTDロールを割り当てた後、管理されたAndroidデバイスで保護が有効であることを確認してください。

1. デバイスで、[**設定]**&gt;**[Apps**&gt;**Microsoft Defender** に移動します。
2. Microsoft Defenderが Android のバッテリー最適化の制限から除外されていることを確認します。 Android 14 以降では、アプリ設定のバッテリー最適化オプションは使用できず、無制限に設定 **されます**。
3. **[強制停止**] オプションが使用できないことを確認します。
4. [データの **クリア** ] オプションが使用できないことを確認します。
5. Microsoft Defenderがバックグラウンドで想定どおりに動作し続けるのを確認します。

Note

アプリ設定への正確なパスは、デバイスの製造元によって異なる場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/android-new-ux"} -->
## Android 上の Microsoft Defender for Endpoint におけるユーザーエクスペリエンス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/android-new-ux
- Service: defender-endpoint / android
- Article date: 2025-11-06
- Summary: Android版Microsoft Defender for Endpointは、新しいダッシュボード、機能タイル、アラートカードを備えた刷新されたインターフェースを備えました。 これらのアップデートがユーザーをどのように役立てるかを学びましょう。

優れたユーザー エクスペリエンスを提供するという継続的な取り組みの一環として、ユーザー インターフェイスの今後の一連の変更と**、Microsoft Defender for Endpoint** モバイル アプリの全体的なエクスペリエンスをお知らせします。

新しい拡張機能は、使いやすさを向上させ、ナビゲーションを合理化し、アプリがユーザーの進化するニーズを確実に満たすように設計されています。

### 2025 年 11 月

このリリースでは、ユーザーがログを含むフィードバックをMicrosoft Defenderチームと共有しやすくなっています。 変更内容は次のとおりです。

- ユーザーがフィードバックとログを簡単に共有できるようにする新しい下部ウィンドウ
- ユーザーが **Microsoft にログをすばやく送信** できるようにする新しい [Microsoft にログを送信する] オプション

#### 下部ウィンドウ エクスペリエンス

ユーザーが左側のナビゲーション ウィンドウ (プロフィール画像をタップしてアクセスできる画面 1) で **[ヘルプとフィードバック** ] を選択すると、新しい下部のフィードバック ウィンドウが開きます (画面 2)。 このウィンドウは、読みやすさを向上させ、ユーザーがフィードバックを簡単に共有できるように更新されました。

更新された下部パネルの**「フィードバックを送信**」オプションでは、ユーザーがポジティブまたはネガティブなフィードバックを共有でき、Microsoft Defenderや認証ツールのログも共有できます。 これらのリソースはMicrosoft Defenderチームでも利用可能です。 ユーザーが [フィードバックの **送信**] を選択すると、フィードバックの送信と共にログを含めることができる新しい画面 (画面 3) にリダイレクトされます。

[Image: Microsoft Defender モバイル アプリ のオプション メニューからフィードバックとログを送信する方法を示すスクリーンショット。]

#### [ログの *送信* ] エクスペリエンスを 1 回クリックします

新しい [ **Microsoft にログを送信する]** オプションが左側のナビゲーション ウィンドウに直接追加されました。 これにより、ユーザーは Microsoft にログをすばやく送信できます。 ログの送信ページにリダイレクトされます (画面 2)。

このオプションは、サポート ケースが作成され、サポート エンジニアが割り当てられ、ユーザーがログを送信するための便利な方法を提供する場合に特に便利です。 このオプションではユーザーが書面でのフィードバックを含めることができないため、DefenderチームはインシデントIDがメールやサポートリクエストで明示的に共有されていない限りログにアクセスできません。 このオプションは、Defender アプリと Authenticator アプリの両方からログを収集します。

[Image: Microsoft Defender モバイル アプリ オプション メニューから Microsoft にログを直接送信する方法を示すスクリーンショット。]

### 2025 年 10 月

サインイン後にユーザーがオンボードを開始したときに表示される新しいオンボード画面を紹介します。

主な変更点は次のとおりです。

- EULA 画面の改訂
- 権限統合画面の変更
- アクセス許可フロー中の中間画面

#### EULA 画面の改訂

[Image: ライト モードでの再設計後の EULA 画面を示すスクリーンショット。]

#### 権限統合画面の変更

[Image: ライトモードでリデザイン後の権限統合画面のスクリーンショットです。]

##### アクセス許可情報の新しい下部シート

[Image: 許可情報のスクリーンショットが下のシートです。]

#### オプションの VPN 同意画面

[Image: ライトモードでオプションのVPN同意画面を示すスクリーンショットです。]

#### アクセス許可フロー中に表示される中間画面

これらは、古いエンタープライズ画面からコンシューマー画面のような新しい外観の画面に移行された次の画面です。

##### ネットワーク保護の同意画面

[Image: ライトモードでNPの同意画面のスクリーンショット。]

##### 同意画面Microsoft Defender 脆弱性の管理

[Image: ライトモードで「脆弱性を発見する」同意画面のスクリーンショット。]

### 2025 年 5 月

#### 開いているワイヤレス接続と証明書に関連するアクティビティのアラートがイベントとして検出されるようになりました

2025 年 5 月 19 日から、セキュリティ オペレーション センター (SOC) アナリストは、アラートの代わりに次のイベントを表示できるようになりました。

- 開いているワイヤレス ネットワークへの接続または切断
- 自己署名証明書のダウンロード、インストール、削除

これらのイベントは、デバイス ページの [タイムライン] タブで表示できます。 詳細については、「 [ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure#configure-network-protection)」を参照してください。

### 2025 年 4 月

#### Google Play の実稼働前トラックを使用して Android デバイスに Defender for Endpoint プレリリース ビルドをデプロイする

##### Android 上の Defender for Endpoint のプレリリース ビルドをテストするためのセキュリティで保護された環境を設定する

Android 上の Defender for Endpoint のプレリリース テスト用に環境を設定する方法について説明します。 これらの手順は、次の方法でMicrosoft Defender for Endpointにオンボードされている Android デバイス用です。

- Android Enterprise シナリオ
- モバイル アプリケーション管理 (MAM) 登録シナリオ

詳細については、「 [Google Play の実稼働前トラックを使用して Android デバイスに Defender for Endpoint プレリリース ビルドをデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/mobile-pretest-android)する」を参照してください。

### 2025 年 3 月

企業向けに、 **アプリセキュリティ**、 **ウェブ保護**、 **セキュリティ履歴** 機能を含むデバイス保護機能カードを導入できることを嬉しく思います。これらはより使いやすくアクセスしやすいよう設計されています。

更新された **機能カード** には、アクティブなアラートが目立つように表示されるレコメンデーション カードも含まれており、情報を常に把握できます。 ユーザー エクスペリエンスとナビゲーション効率を向上させるために、L2 画面に機能がタイルとして表示されるようになりました。

主な変更点は次のとおりです。

- メイン ダッシュボードの変更
- 1 つの機能カード内の機能を一覧表示する
- 詳細な機能エクスペリエンス
- アラート

#### メイン ダッシュボードの変更

次の図は、アプリケーションに対する拡張機能の最新のロールアウトに従って、企業のユーザーに表示されるメインのダッシュボード画面を示しています。 次の図は、メイン ダッシュボードの以前のバージョンと新しいバージョンを示しています。

[Image: 新しい更新プログラムの前に Android デバイスのMicrosoft Defender for Endpointモバイル ダッシュボードを示すスクリーンショット。]

#### 1 つのフィーチャー カード内の機能を一覧表示する

**App Security** と **Web Protection** の機能が、**Device Protection** というタイトルの 1 つの機能カード統合されるようになりました。 以前は、各機能には、ダッシュボード画面に個別のカードがありました。 次の図は、新しいバージョンの **Device Protection** 機能カードを示しています。

[Image: 新しい更新プログラムの前にMicrosoft Defender for Endpoint機能カードを示すスクリーンショット。]

#### 詳細な機能エクスペリエンス

機能に関連するすべての従属画面が更新されます。

1. **Web 保護**:

    [Image: MDE Android アプリの Web 保護機能を示すスクリーンショット。]
2. **アプリ のセキュリティ** と **アプリのスキャン**:

    [Image: MDE Android アプリのアプリ セキュリティ機能を示すスクリーンショット。]
3. **脅威が見つかりました**:

    次の図では、"Threat Found" 機能が強調表示されており、最近の更新プログラムの前後でその機能が示されています。

    [Image: MDE Android アプリで検出された脅威の機能を示すスクリーンショット。]
4. **脅威のアンインストール**:

    [Image: MDE Android アプリの新しいアンインストール脅威機能を示すスクリーンショット。]
5. **セキュリティ履歴**:

    [Image: MDE Android アプリのセキュリティ履歴機能を示すスクリーンショット。]

#### アラート

ダッシュボードに **複数のアラート** を一緒に表示する新しいセクションを追加しました。

[Image: MDE Android アプリのアラート機能の新しい更新を示すスクリーンショット。]

### 2025 年 2 月

#### Android 上の Defender for Endpoint で Android 10 が最小バージョンとしてサポートされるようになりました

Defender for Endpoint は、2025 年 4 月 30 日に Android 8、8.1、および 9 のサポートを終了します。 今後は、Android 10 以降を実行しているデバイスのみがサポートされています。

この変更は、organizationのユーザーにどのような影響を与えますか?

- **新規ユーザー:**Android 10未満のデバイスでは新規インストールが終了しました。 Androidバージョン10未満のユーザーがMicrosoft Defenderアプリをダウンロードしようとすると、Google Playストアからデバイスが互換性がないと通知されます。
- **既存ユーザー:**Microsoft DefenderアプリはAndroid 8、8.1、9の既存ユーザー向けに引き続き動作していますが、最低SDKのバージョン要件を満たしていないため、Google Playストアからのアップデートは受け取れません。 アプリの新しいアップデートは、バージョン10以前のAndroidバージョンを使用しているユーザーには利用できません。

非推奨のバージョンのサポートを中止した後、Microsoft はバグに対処したり、サポートされていないオペレーティング システムのバージョンのメンテナンスを提供したりしなくなりました。 バージョン 10 より前の Android バージョンを実行しているデバイスで発生した問題は調査されません。

### 主な変更 - 2025 年 1 月

#### エクスペリエンスのアップグレード: 今後の機能強化について知っておくべきこと

**主な変更点**:

より使いやすく、アクセスしやすく設計されたエンタープライズ ユーザー向けの新しいダッシュボードを紹介できることを嬉しく思います。 更新されたダッシュボード構造に、アラートと機能タイルのレコメンデーション カードが含まれるようになりました。

レコメンデーション カードはアクティブなアラートを目立つように表示し、常に情報を得られるようにします。 さらに、機能がタイルの形で表示され、使いやすさとナビゲーションが強化されました。

次のスクリーンショットは、ユーザーがダッシュボードに表示する内容の例です。

[Image: 新しいダッシュボード構造 (タイルとレコメンデーション カード) のスクリーンショット。]

**アラートのレコメンデーション カード**:

ダッシュボードの構造は更新され、アクティブなアラート(あれば)を含む推奨カードが追加されました。 複数のアラートがある場合は、上位のアラートを解決すると、次のアラートが転送されます。

レコメンデーション カードは、よりまとまりのあるユーザー エクスペリエンスを提供するために実装されています。 これらのカードは、次の表に示すように、重要なアラートと通知をダッシュボードに目立つように設計されています。

| カード | 説明 |
| --- | --- |
| [Image: セキュリティで保護されたネットワークに接続するための推奨事項のスクリーンショット。] | **ネットワーク保護**ユーザーは、セキュリティで保護されたネットワークに切り替えるようお勧めします。 |
| [Image: VPN 接続を設定するための推奨事項を示すスクリーンショット。] | **VPN オプション**ユーザーは、デバイスで VPN 接続を設定するように求められます。 |
| [Image: 検出された脅威に対してアクションを実行するための推奨事項を示すスクリーンショット。] | **マルウェア検出**検出された脅威に対してアクションを実行するように求められます。 |

**機能タイル**:

現在のエンタープライズ ダッシュボード エクスペリエンスでは、セキュリティ チームのタイル ビューが機能するようになりました。 次の表では、セキュリティ チームに表示されるタイルについて説明します。

| Tile | 説明 |
| --- | --- |
| [Image: セキュリティ管理者のネットワーク保護タイルを示すスクリーンショット。] | **ネットワーク保護**ユーザーは、接続がセキュリティで保護されているか、セキュリティで保護されていないかを確認できます。 |
| [Image: デバイスで Web 保護が有効になっているかどうかを示すタイルのスクリーンショット。] | **Web 保護**ユーザーは、ユーザーのデバイスで Web 保護が有効になっているかどうかを確認できます。 |
| [Image: アプリのセキュリティ タイルを示すスクリーンショット。] | **アプリのセキュリティ**ユーザーは、ユーザーのデバイスにインストールされているアプリで脅威が見つかったかどうかを確認できます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/android-privacy"} -->
## Microsoft Defender for Endpoint on Android - プライバシー情報 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/android-privacy
- Service: defender-endpoint / android
- Article date: 2025-03-21
- Summary: Android版のMicrosoft Defender for Endpointで収集された診断データに関するプライバシーや情報に影響を与えるポリシー設定の設定方法を学びましょう。

Android 上の Defender for Endpoint は、構成済みの Android デバイスから情報を収集し、Defender for Endpoint があるのと同じテナントに格納します。 この情報は、Defender for Endpoint for Android をセキュリティで保護し、最新の状態に保ち、期待どおりに実行し、サービスをサポートするために収集されます。

データ ストレージの詳細については、「データ ストレージ[とプライバシーのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/data-storage-privacy)」を参照してください。

Android および iOS モバイル デバイスでのMicrosoft Defender for Endpointに関する最も一般的なプライバシーに関する質問の詳細については、「[Android および iOS モバイル デバイスでのMicrosoft Defender for Endpointとプライバシー](https://support.microsoft.com/defender/microsoft-defender-for-endpoint-and-your-privacy-on-android-and-ios-mobile-devices)」を参照してください。

### 必須データ

必要なデータは、Defender for Endpoint for Android を想定どおりに動作させるために必要なデータで構成されます。 このデータはサービスの運用に不可欠です。 このデータには、エンドユーザー、組織、デバイス、アプリに関連するデータが含まれます。

#### アプリ情報

デバイス上の **悪意のある** Androidアプリケーションパッケージ(APK)に関する情報には以下が含まれます:

- ソースのインストール
- APK の保存場所 (ファイル パス)
- インストール時間、APK のサイズ、アクセス許可

Android Enterprise のフル マネージド デバイスについては、次を含む、デバイスにインストールされている Android アプリケーション パッケージ (APK) に関する情報。

- アプリの名前とパッケージ名
- アプリのバージョン番号
- ベンダー名

Android Enterpriseの業務プロファイルでは、デバイスのWorkプロファイルにインストールされたAndroidアプリケーションパッケージ(APK)に関する情報(以下を含む):

- アプリの名前とパッケージ名
- アプリのバージョン番号
- ベンダー名

Tip

organizationは、デバイスにインストールされているすべてのアプリに関する情報を送信するように Defender for Endpoint を構成することもできます。 既定では、この情報はorganizationに送信されません。

#### Web ページ/ネットワーク情報

- 悪意のある接続やウェブページが検出されブロックされた場合のみ、ウェブサイトの完全なURLを表示します
- 接続情報
- HTTP や HTTPS などのプロトコルの種類

#### デバイスとアカウントの情報

- デバイス情報(日付と時間、Androidバージョン、OEMモデル、CPU情報、デバイス識別子など)
- デバイス識別子は次の値のいずれかです:

    - Wi-Fi アダプターの MAC アドレス
    - [Android ID](https://developer.android.com/reference/android/provider/Settings.Secure#ANDROID_ID) は、デバイスの最初の起動時に Android が生成したものです
    - ランダムに生成されたグローバル一意識別子 (GUID)
- テナント、デバイス、ユーザーの情報

    - Microsoft Entra Device ID と Azure User ID:Microsoft Entra ID でデバイスとユーザーを一意に識別します。
    - Azure テナント ID: Microsoft Entra ID 内で組織を識別する GUID。
    - Microsoft Defender for Endpoint 組織 ID: デバイスが属する組織に関連付けられた一意の識別子。 Microsoft は、問題が一連の企業に影響を与えているかどうか、および影響を受ける企業の数を特定できます。
    - ユーザー プリンシパル名: ユーザーのメール ID。

#### 製品とサービスの使用状況データ

次の情報は、デバイスにインストールMicrosoft Defender for Endpointアプリに対してのみ収集されます。

- アプリ パッケージ情報（名前、バージョン、アプリのアップグレード状況を含む）
- アプリ内で行われる操作
- 脅威名やカテゴリなどの脅威検出情報
- Androidが生成するクラッシュレポートログ

### 省略可能なデータ

オプションのデータには、診断データとフィードバック データが含まれます。 オプションの診断データ: 製品の改良に役立ち、問題の検出、診断、修正に役立つ高度な情報を提供する追加データです。 オプションの診断データには、次のものが含まれます。

- アプリ、CPU、ネットワークの使用状況
- アプリ視点から見るデバイスの状態(スキャン状態、スキャンタイミング、付与されたアプリの権限、アップグレードステータスなど)
- 管理者が設定した機能
- デバイス上のブラウザに関する基本情報

**フィードバック データ** は、ユーザーが提供するアプリ内フィードバックを通じて収集されます

- ユーザーが提供する場合のメールアドレス
- フィードバックの種類(笑顔、しかめ面、アイデア)とユーザーが投稿したフィードバックコメント
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/android-support-signin"} -->
## Android版Microsoft Defender for Endpointのトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/android-support-signin
- Service: defender-endpoint / android
- Article date: 2026-04-12
- Summary: Android版のDefender for Endpointのオンボーディング問題、特にXiaomiデバイスでのPermanent Protection エラーを解決しましょう。 これらの手順に従ってデバイスを保護しましょう。

デバイスを登録する際に、アプリのインストール後にサインインの問題が発生する可能性があります。 この記事では、サインインの問題に対処するための解決策を提供します。

### サインインに失敗しました - 予期しないエラー

**サインインに失敗しました:***予期しないエラーです。後でもう一度お試しください*

[Image: スクリーンショットは、Microsoft Defender 365 ポータルのサインイン ページに表示されている「サインインの失敗エラー: 予期しないエラー」を示しています。]

**メッセージ：**

予期しないエラー、後でもう一度お試しください

**原因:**

あなたのデバイスには古いバージョンのMicrosoft Authenticatorアプリがインストールされています。

**解決方法：**

Google Playストアから最新バージョンの[Microsoft Authenticator](https://play.google.com/store/apps/details?id=com.azure.authenticator)をインストールして、再度試してください。

### サインインに失敗しました - 無効なライセンス

**サインインに失敗しました:***ライセンスが無効です。管理者に問い合わせてください*

[Image: スクリーンショットは、Microsoft Defender 365 ポータルのサインイン ページに表示されている担当者の連絡先情報を示しています。]

**メッセージ:***ライセンスが無効です。管理者に問い合わせてください*

**原因:**

Microsoft 365 ライセンスが割り当てられていないか、組織に Microsoft 365 Enterprise サブスクリプションのライセンスがありません。

**解決方法：**

管理者に問い合わせてください。

### 安全でないサイトを報告する

フィッシング詐欺の Web サイトは、お客様の個人情報または財務情報を取得するために、信頼できる Web サイトになりすまします。 フィッシングサイトの可能性があるウェブサイトを報告するには、「 [ネットワーク保護に関するフィードバックの提供](https://www.microsoft.com/wdsi/filesubmission/exploitguard/networkprotection)」をご覧ください。

### 一部の OEM デバイスでフィッシング ページがブロックされない

**適用対象:** 特定の OEM のみ

- **Xiaomi**

Android 用 Defender for Endpoint によって検出されたフィッシングと有害な Web 脅威は、一部の Xiaomi デバイスではブロックされません。 これらのデバイスでは、次の機能は機能しません。

[Image: スクリーンショットには安全でないサイトの通知メッセージが示されています。]

**原因:**

Xiaomi デバイスには、新しいアクセス許可モデルが含まれています。 このアクセス許可モデルは、Defender for Endpoint for Android がバックグラウンドで実行されている間にポップアップ ウィンドウを表示しないようにします。

Xiaomiデバイスの権限: バックグラウンドで動作中にポップアップウィンドウを表示

[Image: スクリーンショットはMicrosoft Defender 365ポータルの設定パネルを示しています。]

**解決方法：**

Xiaomi デバイスで必要なアクセス許可を有効にします。

- バックグラウンドで実行中にポップアップ ウィンドウを表示します。

### 一部の OEM デバイスでのオンボーディング中に "永続的な保護" のアクセス許可を許可できない

**適用対象:** 特定の OEM デバイスのみ。

- **Xiaomi**

Defender アプリは、アプリの初期設定時にデバイスでバッテリー最適化/常時保護のアクセス許可を求めますが、**許可** を選択すると、アクセス許可を設定できなかったというエラーが返されます。 これは「*永久保護*」と呼ばれる最後の権限にのみ影響します。

**原因:**

Xiaomiは、Android 11以降、バッテリー最適化の権限を変更しました。 Defender for Endpoint では、バッテリーの最適化を無視するようにこの設定を構成することはできません。

**解決方法 1:**

Android デバイスのバッテリー最適化画面は、ユーザーがアクセス許可を付与する必要があるオンボード フローの一部として自動的に開きます。 その後、ユーザーは次の手順に従ってオンボーディングを完了する必要があります。

1. すべてのワークプロファイルアプリを見るには「ワークプロファイル」を選択します。

    [Image: スクリーンショットはバッテリー最適化画面を示しています。]
2. 「 **最適化されていない** 」をタップして「 **すべてのアプリ**」を選択してください。

    [Image: スクリーンショットはバッテリー最適化画面と「最適化されていない」ドロップダウンメニューを示しています。]

    [Image: スクリーンショットは「すべてのアプリ」が選択されたバッテリーの最適化画面を示しています。]
3. スクロールして**Microsoft Defender**を見つけてタップしてください。

    [Image: スクリーンショットはMicrosoft Defenderオプション付きのBatter最適化画面を示しています。]
4. 「 **最適化しない」** オプションを選び、「 **完了**」をタップします。

    [Image: スクリーンショットには「最適化しない」オプションと「完了」ボタンがあるバッテリー最適化画面が示されています。]
5. Defender に戻る

**解決策 2** (ソリューション 1 が機能しない場合に必要):

1. 個人用プロファイルにMicrosoft Defender for Endpoint アプリをインストールします。 サインインは必須ではありません。
2. ポータル サイト を開き、[設定] をタップします。
3. [バッテリーの最適化] セクションに移動し、[**オフにする**] ボタンをタップし、[**許可**] を選択して、ポータル サイト の [バッテリーの最適化] をオフにします。
4. もう一度、[バッテリーの最適化] セクションに移動し、[ **オンにする** ] ボタンをタップします。 バッテリー セーバー セクションが開きます。
5. Defender アプリを見つけて、そのアプリをタップします。
6. **制限なし** を選択します。 仕事用プロファイルで Defender アプリに戻り、[**許可**] ボタンをタップします。

この解決策が機能するためには、アプリケーションを個人プロフィールからアンインストールしてはいけません。

### Microsoft Defender for Endpoint アプリ (VPN) と共に特定のサード パーティ製アプリケーションを使用できない

**適用対象:** (次に限定されません) 銀行業務、政府機関向けサービス、または機密性の高い個人情報を取り扱うアプリ。

**原因:** 銀行業務、政府サービス、機密個人情報の取り扱いなど、一部のアプリケーションは、VPNが検出されるとアクセスを制限することがあります。 これらの制限はアプリ開発者が実装の一環として決定し、デバイス上のサードパーティVPNを含むすべてのVPNに適用されます。 Microsoft Defenderは、設定またはポリシーを使用してこの動作を制御または強制しません。

**回避策:** VPN が有効になっているか仕事用プロファイルにある場合にアプリが機能しないときは、アプリを使用する際に VPN または仕事用プロファイルを無効にする必要がある可能性があります。 ユーザーは、デバイスが確実に保護されるように、アプリを使用する必要がなくなったら VPN を有効にする必要があります。

### アプリ内フィードバックを送信する

上記のセクションで未対処の問題、または一覧表示されているステップを使用して解決できない問題に直面している場合、ユーザーは**アプリ内フィードバック**と**診断データ**を提供できます。 その後、チームはログを調査して適切なソリューションを提供できます。 ユーザーは、次の手順に従って同じ操作を行うことができます。

1. デバイスで**Microsoft Defender for Endpoint アプリケーション**を開き、左上隅にある**プロファイル アイコン**を選択します。
2. **ヘルプ & フィードバック**&gt;**フィードバックの送信** を選択します。

    [Image: スクリーンショットはMicrosoft Defenderのモバイルアプリのオプションメニューからフィードバックやログを送信する方法を示しています。]
3. 直面している問題の詳細を提供し、**診断データを含める**にチェックを入れてください。 チームがソリューションまたはフォローアップで連絡できるように、[ **メール アドレスを含める** ] を選択することをお勧めします。
4. **[送信]** を選択して、フィードバックを正常に送信します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api-microsoft-flow"} -->
## Microsoft Defender for Endpoint Power Automate コネクタを使用してイベントによってトリガーされるフローを作成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api-microsoft-flow
- Service: defender-endpoint / reference
- Article date: 2026-07-02
- Summary: Microsoft Defender for Endpoint コネクタを使用してPower Automate フローを作成し、テナントでイベントやアラートが発生したときに自動化されたセキュリティ ワークフローをトリガーします。

セキュリティ手順の自動化は、最新のすべての Security Operations Center (SOC) の標準的な要件です。 SOC チームが最も効率的な方法で運用するには、自動化が必須です。 Microsoft Power Automateを使用して、自動化されたワークフローを作成し、数分以内にエンドツーエンドの手順の自動化を構築できます。 Microsoft Power Automateでは、セキュリティ ワークフローを自動化するために正確に構築されたさまざまなコネクタがサポートされています。

このガイドを使用して、テナントで新しいアラートが作成されたときに実行されるワークフローなど、Power Automateでイベントによってトリガーされる自動化を作成します。 Microsoft Defender API には、多くの機能を備えた公式の Power Automate コネクタがあります。

[Image: Microsoft Defender 365 ポータルの [アクション] ページ]

注:

Premium コネクタのライセンスの前提条件の詳細については、「 [Premium コネクタのライセンス](https://learn.microsoft.com/ja-jp/power-automate/triggers-introduction#licensing-for-premium-connectors)」を参照してください。

### 例: イベントによってトリガーされるフローを作成する

この例では、テナントで新しいアラートが発生するたびにトリガーされるフローを作成する方法を示します。 フローを開始するイベントと、トリガーが発生したときにフローが実行するフォローアップ アクションを定義します。

1. [Microsoft Power Automate](https://make.powerautomate.com)にログインします。
2. **マイ フロー**&gt;**新規**&gt;**自動化 - 空白から**に移動します。

    a. [Image: Microsoft Defender 365 ポータルの [マイ フロー] メニュー項目の [新しいフロー] ウィンドウ]
3. Flow の名前を選択し、トリガーとして "MICROSOFT DEFENDER ATP トリガー" を検索し、新しいアラート トリガーを選択します。

    [Image: Microsoft Defender 365 ポータルの [フローのトリガーの選択] セクション]

    これで、新しいアラートが発生するたびにトリガーされるフローが作成されました。

    [Image: トリガーの説明]

    次に、アラートの詳細を取得し、自動応答を定義するアクションを追加します。 たとえば、アラートの重大度が高い場合はデバイスを分離し、アラートに関する電子メールを送信できます。 アラート トリガーは、アラート ID とマシン ID のみを提供します。 Microsoft Defender ATP コネクタを使用して、これらのエンティティを展開できます。

#### コネクタを使用して Alert エンティティを取得する

コネクタを使用して完全な Alert エンティティを取得するには、次の手順を実行します。

1. 新しいステップ**Microsoft Defender ATP** を選択します。
2. [ **アラート ] - [単一アラート API の取得**] を選択します。
3. 最後の手順の **アラート ID を** **[入力]** に設定します。

    [Image: [アラート] ウィンドウ]

#### アラートの重大度が高い場合にデバイスを分離する

アラートの重大度が高い場合は、次の手順に従ってデバイスを分離します。

1. 新しい手順として **条件** を追加します。
2. [アラートの重大度] が [高 **] に等しい** かどうかを確認します。

    はいの場合は、**Microsoft Defender ATP - マシン** ID とコメントを使用してマシンの分離アクションを追加します。

    [Image: [操作] ウィンドウ]
3. アラートと分離に関する電子メールを送信するための新しい手順を追加します。 Outlook や Gmail など、使いやすい複数のメール コネクタがあります。
4. フローを保存します。

    高度なハンティング クエリなどを実行する **スケジュールされた** フローを作成することもできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/add-a-new-scan-definition"} -->
## スキャン定義を追加、更新、または削除する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/add-a-new-scan-definition
- Service: defender-endpoint / reference
- Article date: 2025-11-10
- Summary: スキャン定義の追加、更新、または削除を使用する方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

認証されたスキャンを追加、更新、または削除する API。

### 制限事項

- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。
- 構成した保有期間に従って、最後に表示されたマシンに投稿できます。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- データを表示するには、少なくとも `ViewData` または `TvmViewData` ロールのアクセス許可が必要です。 詳細については、「[ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- データを編集するには、少なくとも次のロールのアクセス許可が必要です: `ManageSecurity` 。 詳細については、「[ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | すべてのスキャン情報を読み書きします。 |
| 委任 (職場または学校のアカウント) | Machine.Read.Write | すべてのスキャン情報を読み書きします。 |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/DeviceAuthenticatedScanDefinitions
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| `scanType` | 列挙 | スキャンの種類。 使用可能な値は、"Network" です。 **必須**。 |
| `scanName` | String | スキャンの名前。 **必須**。 |
| `isActive` | ブール値 | スキャンがアクティブに実行されているかどうかを示す状態。 **必須**。 |
| `target` | String | スキャンするターゲットのコンマ区切りのリスト (IP アドレスまたはホスト名)。 **必須**。 |
| `intervalInHours` | Int | スキャンを実行する間隔。 **必須**。 |
| `targetType` | String | ターゲット フィールドのターゲットの種類。 使用可能な種類は、"IP アドレス" または "ホスト名" です。 既定値は IP アドレスです。 **必須**。 |
| `scannerAgent` | オブジェクト | マシン ID。 **必須**です。 |
| `scanAuthenticationParams` | オブジェクト | 認証パラメーターを表すオブジェクトについては、「想定されるフィールドの [認証パラメーター オブジェクトのプロパティ](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-authenticated-scan-properties#authentication-parameters-object-properties) 」を参照してください。 このプロパティは、新しいスキャンを作成するときに必須であり、スキャンを更新する場合は省略可能です。 |

### 応答

成功した場合、このメソッドは 200 - Ok 応答コードと、応答本文の新しいスキャン定義または更新されたスキャン定義を返します。

### 新しいスキャンを追加する要求の例

新しいスキャンを追加する要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/DeviceAuthenticatedScanDefinitions
```

```json
 {
"scanType": "Network",
"scanName": "Test Network scan",
"isActive": true,
"target": "127.0.0.1",
"intervalInHours": 1,
"targetType": "Ip",
"scannerAgent": {
    "machineId": "eb663a27ae9d032f61bc268a79eedf14c4b90f77"
},
"scanAuthenticationParams": {
    "@odata.type": "#microsoft.windowsDefenderATP.api.SnmpAuthParams",
    "type": "AuthPriv",
    "username": "username",
    "authProtocol": "authProtocol",
    "authPassword": "authPassword",
    "privProtocol": "privProtocol",
    "privPassword": "privPassword",
    "communityString": "community-string"
    }
}
```

### 応答の例

応答の例を下に示します。

```json
 {
  "@odata.context": "https://api.security.microsoft.com/api/$metadata#DeviceAuthenticatedScanDefinitions/$entity",
  "id": "d14cefe1-0301-488c-ad17-a86c428c3727",
  "scanType": "Network",
  "scanName": "Test Network scan",
  "isActive": true,
  "target": "127.0.0.1",
  "orgId": "0335a792-18d2-424b-aeed-559567054570",
  "intervalInHours": 1,
  "createdBy": "username@contoso.com",
  "targetType": "Ip",
  "scanAuthenticationParams": null,
  "scannerAgent": {
    "id": "0335a792-18d2-424b-aeed-559567054570_ eb663a27ae9d032f61bc268a79eedf14c4b90f77",
    "machineId": "eb663a27ae9d032f61bc268a79eedf14c4b90f77",
    "machineName": "DESKTOP-TEST",
    "lastSeen": "2025-12-18T14:04:34.2258259Z",
    "assignedApplicationId": "f23c76e1-a6b5-4f77-9468-3a57916c910e",
    "scannerSoftwareVersion": "9.3.15.19",
    "lastCommandExecutionTimestamp": "2025-12-18T13:29:48Z",
    "mdeClientVersion": null
  },
  "latestScan": {
    "status": null,
    "failureReason": null,
    "executionDateTime": null
  },
  "advancedActiveConfiguration": null
}
```

### スキャンを更新する要求の例

スキャンを更新する要求の例を次に示します。

```http
PATCH  https://api.security.microsoft.com/api/DeviceAuthenticatedScanDefinitions/aaaabbbb-0000-cccc-1111-dddd2222eeee
```

```json
{
"scanType": "Network",
"scanName": "Test Network scan",
"isActive": true,
"target": "127.0.0.1,127.0.0.2",
"intervalInHours": 1,
"targetType": "Ip",
"scannerAgent": {
    "machineId": "eb663a27ae9d032f61bc268a79eedf14c4b90f77"
},
"scanAuthenticationParams": {
    "@odata.type": "#microsoft.windowsDefenderATP.api.SnmpAuthParams",
    "type": "AuthPriv",
    "username": "username",
    "authProtocol": "authProtocol",
    "authPassword": "authPassword",
    "privProtocol": "privProtocol",
    "privPassword": "privPassword",
    "communityString": "community-string"
    }
}
```

### 応答の例

応答の例を下に示します。

```json
{
  "@odata.context": "https://api.security.microsoft.com/api/$metadata#DeviceAuthenticatedScanDefinitions/$entity%22",
  "id": "d14cefe1-0301-488c-ad17-a86c428c3727",
  "scanType": "Network",
  "scanName": "Test Network scan",
  "isActive": true,
  "target": "127.0.0.1,127.0.0.2",
  "orgId": "0000000-0000-0000-0000-000000000000",
  "intervalInHours": 1,
  "createdBy": "username@contoso.com",
  "targetType": "Ip",
  "scanAuthenticationParams": null,
  "scannerAgent": {
    "id": "0335a792-18d2-424b-aeed-559567054570_ eb663a27ae9d032f61bc268a79eedf14c4b90f77",
    "machineId": "eb663a27ae9d032f61bc268a79eedf14c4b90f77",
    "machineName": "DESKTOP-TEST",
    "lastSeen": "2025-12-18T14:34:39.3296383Z",
    "assignedApplicationId": "f23c76e1-a6b5-4f77-9468-3a57916c910e",
    "scannerSoftwareVersion": "9.3.15.19",
    "lastCommandExecutionTimestamp": "2025-12-18T14:33:48Z",
    "mdeClientVersion": null
  },
  "latestScan": {
    "status": "Fail",
    "failureReason": null,
    "executionDateTime": "2025-12-18T14:33:49.413596Z"
  },
  "advancedActiveConfiguration": null
}

```

### スキャンを削除する要求の例

スキャンを削除する要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/DeviceAuthenticatedScanDefinitions/BatchDelete
```

```json
{
  "ScanDefinitionIds": ["td32f17af-5cc2-4e4e-964a-4c4ef7d216e2", "ab32g20af-5dd2-4a5e-954a-4c4ef7d216e2"],
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/add-or-remove-machine-tags"} -->
## マシンのタグを追加または削除する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/add-or-remove-machine-tags
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: マシン タグの追加または削除 API を使用して、Microsoft Defender for Endpoint内のコンピューターのタグを追加または削除する方法について説明します。

### API の説明

特定のデバイスのタグを追加または削除 [します](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine)。

### 制限事項

- 構成した保有期間に従って、最後に表示されたマシンに投稿できます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも次のロールアクセス許可が必要です。"セキュリティ設定の管理" です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、マシン グループの設定に基づいて、マシンにアクセスできる必要があります。 詳細については、「 [マシン グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.ReadWrite | 'マシン情報の読み取りと書き込み' |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/machines/{id}/tags
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

マシン タグを削除するには、要求本文で [追加] ではなく [アクション] を [削除] に設定します。

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| 値 | String | タグ名。 **必須**。 |
| アクション | 列挙 | 追加または削除します。 使用できる値は、'Add' または 'Remove' です。 **必須**。 |

### 応答

成功した場合、このメソッドは 200 - OK 応答コードと、応答本文で更新された Machine を返します。

### 要求の例

マシン タグを追加する要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/machines/1e5bc9d7e413ddd7902c2932e418702b84d0cc07/tags
```

```json
{
  "Value" : "test Tag 2",
  "Action": "Add"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/add-or-remove-multiple-machine-tags"} -->
## 複数のマシンのタグを追加または削除する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/add-or-remove-multiple-machine-tags
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: マシン タグの追加または削除 API を使用して、Microsoft Defender for Endpoint内の複数のデバイスのタグを追加または削除する方法について説明します。

### API の説明

指定したマシン セットのタグを追加または削除します。

### 制限事項

- 構成した保有期間に従って、最後に表示されたマシンに投稿できます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。
- API 呼び出しごとに最大 500 台のマシンのタグを追加または削除できます。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも次のロールアクセス許可が必要です。"セキュリティ設定の管理" です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、マシン グループの設定に基づいて、マシンにアクセスできる必要があります。 詳細については、「 [マシン グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.ReadWrite | 'マシン情報の読み取りと書き込み' |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/machines/AddOrRemoveTagForMultipleMachines
```

ヒント

パフォーマンスを向上させるには、api.security.microsoft.com を使用する代わりに、位置情報に近いサーバーを使用します。

- us.api.security.microsoft.com
- eu.api.security.microsoft.com
- uk.api.security.microsoft.com
- au.api.security.microsoft.com
- swa.api.security.microsoft.com
- ina.api.security.microsoft.com
- aea.api.security.microsoft.com

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| 値 | String | タグ名。 **必須**。 |
| アクション | 列挙 | 追加または削除します。 使用できる値は、'Add' または 'Remove' です。 **必須**。 |
| MachineIds | リスト (文字列) | 更新するコンピューター ID の一覧。 必須です。 |

### 応答

成功した場合、このメソッドは 200 - Ok 応答コードと、応答本文で更新されたマシンを返します。

### 要求の例

マシン タグを削除するには、要求本文で [追加] ではなく [アクション] を [削除] に設定します。

複数のマシンにタグを追加する要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/machines/AddOrRemoveTagForMultipleMachines
```

```json
{
  "Value" : "Tag",
  "Action": "Add",
  "MachineIds": ["34e83ca3feea4dae2353006ba389262c033a025e",
  "2a398439b4975924e87a65943972bc702469b329",
  "a610c00c65fdf79960cc0077d9d8c569d23f09a5"]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/alerts"} -->
## アラート API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: Microsoft Defender for Endpointのアラート リソースの種類のメソッドとプロパティについて説明します。

すべての Microsoft Defenders 製品で使用可能なアラート API エクスペリエンスの詳細については、「 [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

### プロパティ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| ID | 文字列 | アラート ID。 |
| title | 文字列 | 警告タイトル。 |
| 説明 | 文字列 | 警告の説明。 |
| alertCreationTime | Null 許容 DateTimeOffset | アラートが作成された日付と時刻 (UTC)。 |
| lastEventTime | Null 許容 DateTimeOffset | 同じデバイスでアラートをトリガーしたイベントの最後の発生。 |
| firstEventTime | Null 許容 DateTimeOffset | そのデバイスでアラートをトリガーしたイベントの最初の発生。 |
| lastUpdateTime | Null 許容 DateTimeOffset | アラートが最後に更新された日付と時刻 (UTC)。 |
| resolvedTime | Null 許容 DateTimeOffset | アラートの状態が *解決*済みに変更された日時。 |
| incidentId | Null 許容長 | アラートの [インシデント](https://learn.microsoft.com/ja-jp/defender-endpoint/view-incidents-queue) ID。 |
| investigationId | Null 許容長 | アラートに関連する [調査](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations) ID。 |
| investigationState | Null 許容列挙型 | [調査](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)の現在の状態。 使用可能な値は、*不明*、*終了*、*正常に修復*された、*良性*、*失敗*、*部分修復済み*、*実行中*、*PendingApproval*、*PendingResource*、*PartiallyInvestigated*、*TerminatedBySystem*、*Queued*、*InnerFailure*、*PreexistingAlert*、*UnsupportedAlertType*、*です。SuppressedAlert*。 |
| assignedTo | 文字列 | アラートの所有者。 |
| rbacGroupName | 文字列 | ロールベースのアクセス制御デバイス グループ名。 |
| mitreTechniques | 文字列 | Mitre Enterprise の手法 ID。 |
| relatedUser | 文字列 | 特定のアラートに関連するユーザーの詳細。 |
| severity | 列挙 | アラートの重大度。 使用可能な値は、 *UnSpecified*、 *Informational*、 *Low*、 *Medium*、 *High です*。 |
| 状態 | 列挙 | アラートの現在の状態を指定します。 使用可能な値は*、Unknown*、*New*、*InProgress、* *Resolved です*。 |
| classification | Null 許容列挙型 | アラートの仕様。 使用可能な値は、 `TruePositive`、 `Informational, expected activity`、および `FalsePositive`です。 |
| 決定 | Null 許容列挙型 | アラートの決定を指定します。 <br>分類ごとに考えられる決定値は次のとおりです。 <br>- **True positive**: `Multistage attack` (MultiStagedAttack)、 `Malicious user activity` (MaliciousUserActivity)、 `Compromised account` (CompromisedUser) - パブリック API の列挙型名を適宜変更することを検討してください。それに応じて、 `Malware` (マルウェア)、 `Phishing` (フィッシング)、 `Unwanted software` (UnwantedSoftware)、 `Other` (Other)。<br>- **情報提供、期待されるアクティビティ:**`Security test` (SecurityTesting)、 `Line-of-business application` (LineOfBusinessApplication)、 `Confirmed activity` (ConfirmedUserActivity) - パブリック API の列挙名を適宜変更し、 `Other` (その他) を検討してください。<br>- **誤検知:**`Not malicious` (クリーン) - パブリック API の列挙名を適宜、 `Not enough data to validate` (InsufficientData)、 `Other` (その他) に変更することを検討してください。 |
| カテゴリ | 文字列 | アラートのカテゴリ。 |
| detectionSource | 文字列 | 検出ソース。 |
| threatFamilyName | 文字列 | 脅威ファミリ。 |
| threatName | 文字列 | 脅威名。 |
| MachineId | 文字列 | アラートに関連付けられている [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) エンティティの ID。 |
| computerDnsName | 文字列 | [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) の完全修飾名。 |
| aadTenantId | 文字列 | Microsoft Entra ID。 |
| detectorId | 文字列 | アラートをトリガーした検出機能の ID。 |
| comments | アラート コメントの一覧 | Alert Comment オブジェクトには、コメント文字列、createdBy 文字列、createTime 日付時刻が含まれます。 |
| 証拠 | アラートの証拠の一覧 | アラートに関連する証拠。 次の例をご覧ください。 |

注:

2022 年 8 月 29 日頃、以前にサポートされていたアラート決定値 (*Apt* と *SecurityPersonnel*) は非推奨となり、API を介して使用できなくなります。

#### 1 つのアラートを取得するための応答の例:

```http
GET https://api.security.microsoft.com/api/alerts/da637472900382838869_1364969609
```

```json
{
    "id": "da637472900382838869_1364969609",
    "incidentId": 1126093,
    "investigationId": null,
    "assignedTo": null,
    "severity": "Low",
    "status": "New",
    "classification": null,
    "determination": null,
    "investigationState": "Queued",
    "detectionSource": "WindowsDefenderAtp",
    "detectorId": "17e10bbc-3a68-474a-8aad-faef14d43952",
    "category": "Execution",
    "threatFamilyName": null,
    "title": "Low-reputation arbitrary code executed by signed executable",
    "description": "Binaries signed by Microsoft can be used to run low-reputation arbitrary code. This technique hides the execution of malicious code within a trusted process. As a result, the trusted process might exhibit suspicious behaviors, such as opening a listening port or connecting to a command-and-control (C&C) server.",
    "alertCreationTime": "2021-01-26T20:33:57.7220239Z",
    "firstEventTime": "2021-01-26T20:31:32.9562661Z",
    "lastEventTime": "2021-01-26T20:31:33.0577322Z",
    "lastUpdateTime": "2021-01-26T20:33:59.2Z",
    "resolvedTime": null,
    "machineId": "111e6dd8c833c8a052ea231ec1b19adaf497b625",
    "computerDnsName": "temp123.middleeast.corp.microsoft.com",
    "rbacGroupName": "A",
    "aadTenantId": "a839b112-1253-6432-9bf6-94542403f21c",
    "threatName": null,
    "mitreTechniques": [
        "T1064",
        "T1085",
        "T1220"
    ],
    "relatedUser": {
        "userName": "temp123",
        "domainName": "DOMAIN"
    },
    "comments": [
        {
            "comment": "test comment for docs",
            "createdBy": "secop123@contoso.com",
            "createdTime": "2021-01-26T01:00:37.8404534Z"
        }
    ],
    "evidence": [
        {
            "entityType": "User",
            "evidenceCreationTime": "2021-01-26T20:33:58.42Z",
            "sha1": null,
            "sha256": null,
            "fileName": null,
            "filePath": null,
            "processId": null,
            "processCommandLine": null,
            "processCreationTime": null,
            "parentProcessId": null,
            "parentProcessCreationTime": null,
            "parentProcessFileName": null,
            "parentProcessFilePath": null,
            "ipAddress": null,
            "url": null,
            "registryKey": null,
            "registryHive": null,
            "registryValueType": null,
            "registryValue": null,
            "accountName": "name",
            "domainName": "DOMAIN",
            "userSid": "S-1-5-21-11111607-1111760036-109187956-75141",
            "aadUserId": "11118379-2a59-1111-ac3c-a51eb4a3c627",
            "userPrincipalName": "temp123@microsoft.com",
            "detectionStatus": null
        },
        {
            "entityType": "Process",
            "evidenceCreationTime": "2021-01-26T20:33:58.6133333Z",
            "sha1": "ff836cfb1af40252bd2a2ea843032e99a5b262ed",
            "sha256": "a4752c71d81afd3d5865d24ddb11a6b0c615062fcc448d24050c2172d2cbccd6",
            "fileName": "rundll32.exe",
            "filePath": "C:\\Windows\\SysWOW64",
            "processId": 3276,
            "processCommandLine": "rundll32.exe  c:\\temp\\suspicious.dll,RepeatAfterMe",
            "processCreationTime": "2021-01-26T20:31:32.9581596Z",
            "parentProcessId": 8420,
            "parentProcessCreationTime": "2021-01-26T20:31:32.9004163Z",
            "parentProcessFileName": "rundll32.exe",
            "parentProcessFilePath": "C:\\Windows\\System32",
            "ipAddress": null,
            "url": null,
            "registryKey": null,
            "registryHive": null,
            "registryValueType": null,
            "registryValue": null,
            "accountName": null,
            "domainName": null,
            "userSid": null,
            "aadUserId": null,
            "userPrincipalName": null,
            "detectionStatus": "Detected"
        },
        {
            "entityType": "File",
            "evidenceCreationTime": "2021-01-26T20:33:58.42Z",
            "sha1": "8563f95b2f8a284fc99da44500cd51a77c1ff36c",
            "sha256": "dc0ade0c95d6db98882bc8fa6707e64353cd6f7767ff48d6a81a6c2aef21c608",
            "fileName": "suspicious.dll",
            "filePath": "c:\\temp",
            "processId": null,
            "processCommandLine": null,
            "processCreationTime": null,
            "parentProcessId": null,
            "parentProcessCreationTime": null,
            "parentProcessFileName": null,
            "parentProcessFilePath": null,
            "ipAddress": null,
            "url": null,
            "registryKey": null,
            "registryHive": null,
            "registryValueType": null,
            "registryValue": null,
            "accountName": null,
            "domainName": null,
            "userSid": null,
            "aadUserId": null,
            "userPrincipalName": null,
            "detectionStatus": "Detected"
        }
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/api-explorer"} -->
## Microsoft Defender for Endpointの API エクスプローラー - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/api-explorer
- Service: defender-endpoint / reference
- Article date: 2020-12-18
- Summary: API エクスプローラーを使用して、API クエリの構築と実行、使用可能な API の要求のテスト、送信を行う

Microsoft Defender for Endpoint API エクスプローラーは、さまざまな Defender for Endpoint API を対話形式で探索するのに役立つツールです。

API エクスプローラーを使用すると、使用可能な Defender for Endpoint API エンドポイントに対する API クエリの構築と実行、テスト、および要求の送信が簡単になります。 API エクスプローラーを使用して、ユーザー インターフェイスでまだ使用できない可能性のあるアクションを実行したり、データを見つけたりします。

このツールは、アプリの開発中に役立ちます。 これにより、ユーザーのアクセス設定を尊重する API クエリを実行できるため、アクセス トークンを生成する必要が減ります。

このツールを使用して、サンプル クエリのギャラリーを探索したり、結果コード サンプルをコピーしたり、デバッグ情報を生成したりすることもできます。

API エクスプローラーを使用すると、次のことができます。

- 任意のメソッドに対して要求を実行し、リアルタイムで応答を確認します。
- API サンプルをすばやく参照し、サポートされているパラメーターを確認します。
- API 呼び出しを簡単に行います。管理ポータルのサインインを超えて認証する必要はありません。

### API エクスプローラーにアクセスする

左側のナビゲーション メニューで、[**パートナー & API**&gt;**[API エクスプローラー](https://security.microsoft.com/interoperability/api-explorer)**] を選択します。

### サポートされている API

API エクスプローラーでは、Defender for Endpoint によって提供されるすべての API がサポートされます。

サポートされている API の一覧については、 [API ドキュメントを参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)。

### API エクスプローラーの概要

1. 左側のウィンドウには、使用できるサンプル要求の一覧があります。
2. リンクに従って、[ **クエリの実行**] をクリックします。

一部のサンプルでは、URL にパラメーターを指定する必要がある場合があります (例: {machine- ID})。

### FAQ

#### API エクスプローラーを使用するには API トークンが必要ですか?\*\*

API にアクセスするための資格情報は必要ありません。 API エクスプローラーは、要求を行うたびに Defender for Endpoint 管理ポータル トークンを使用します。

ログインユーザー認証資格情報は、API エクスプローラーがユーザーに代わってデータにアクセスする権限があることを確認するために使用されます。

特定の API 要求は、RBAC 特権に基づいて制限されます。 たとえば、"インジケーターの送信" 要求は、セキュリティ管理者ロールに制限されます。

ヒント

さらに多くの情報を得るには、 Tech Community 内の Microsoft Security コミュニティ ([Microsoft Defender for Endpoint Tech Community](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/bd-p/MicrosoftDefenderATP)) にご参加ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/api-hello-world"} -->
## Microsoft Defender for Endpoint API のHello World - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/api-hello-world
- Service: defender-endpoint / reference
- Article date: 2026-01-08
- Summary: Microsoft Defender for Endpoint API に対する "Hello world" スタイルの API 呼び出しを作成します。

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

### 単純な PowerShell スクリプトを使用してアラートを取得する

#### この例を実行するのにどのくらいの時間がかかりますか?

次の 2 つの手順で 5 分しか実行されません。

- アプリケーションの登録
- 例を使用する: 短い PowerShell スクリプトのコピー/貼り付けのみが必要です

#### 接続にアクセス許可が必要ですか?

アプリケーション登録ステージでは、Microsoft Entra テナントに適切なロールが割り当てられている必要があります。 ロールの詳細については、「 [アクセス許可オプション](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles#permission-options)」を参照してください。

#### 手順 1 - Microsoft Entra IDでアプリを作成する

1. [Azure portal](https://portal.azure.com) にサインインし
2. **[Microsoft Entra ID**&gt;&gt;] に移動します。

    [Image: Microsoft Entra 管理センターの [管理] ウィンドウの [アプリの登録] オプション]
3. 登録フォームで、アプリケーションの名前を選択し、[ **登録**] を選択します。
4. アプリケーションが Defender for Endpoint にアクセスし **、"すべてのアラートの読み取り"** アクセス許可を割り当てることを許可します。

    - アプリケーション ページで、[**API のアクセス許可**]&gt;、[**アクセス許可の追加**&gt;**AP** organizationで使用する API を選択し&gt;**「WindowsDefenderATP**」と入力し、[**WindowsDefenderATP**] を選択します。

        注:

        WindowsDefenderATP は元の一覧に表示されません。 テキスト ボックスに名前を書き込んで表示する必要があります。

        [Image: Microsoft Entra 管理センターの [管理] ウィンドウの [API アクセス許可] オプション]
    - [ **アプリケーションのアクセス許可**&gt;**Alert.Read.All**] を選択し、[ **アクセス許可の追加**] を選択します。

        [Image: [API のアクセス許可の要求] ページのアクセス許可の種類と設定ペイン]

        重要

        関連するアクセス許可を選択する必要があります。 **すべてのアラートの読み取り** は一例にすぎません。

        例:

        - [高度なクエリを実行するには、\[詳細クエリ](https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-advanced-query-api)の実行] アクセス許可を選択します。
        - [マシンを分離するには、\[マシンの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/isolate-machine)分離] アクセス許可を選択します。
        - 必要なアクセス許可を決定するには、呼び出す API の **アクセス許可** に関するセクションを参照してください。
5. [ **同意の付与] を選択します**。

    注:

    アクセス許可を追加するたびに、[同意の **付与** ] をクリックして新しいアクセス許可を有効にする必要があります。

    [Image: Microsoft Entra 管理センターの [アクセス許可の付与同意] オプション]
6. アプリケーションにシークレットを追加します。

    [ **証明書 & シークレット**] を選択し、シークレットに説明を追加し、[ **追加**] を選択します。

    重要

    [追加] をクリックした後、 **生成されたシークレット値をコピー**します。 出発後は取得できません。

    [Image: Microsoft Entra 管理センターの [管理] ウィンドウの [証明書 & シークレット] メニュー項目]
7. アプリケーション ID とテナント ID を書き留めます。

    アプリケーション ページで、[ **概要** ] に移動し、次の内容をコピーします。

    [Image: Microsoft Entra 管理センターの [概要] メニュー項目の下にあるアプリケーションの詳細ウィンドウ]

完了! アプリケーションが正常に登録されました。

#### 手順 2 - アプリを使用してトークンを取得し、このトークンを使用して API にアクセスする

ヒント

一部のMicrosoft Defender for Endpoint API では、レガシ リソース `https://api.securitycenter.microsoft.com`に対して発行されたアクセス トークンが引き続き必要です。 トークンの対象ユーザーが API で予想されるリソースと一致しない場合、API エンドポイントが`403 Forbidden`を使用している場合でも、要求は`https://api.security.microsoft.com`で失敗します。 トークンを取得するときに、リソースまたはスコープとして `https://api.securitycenter.microsoft.com` を使用します。

次のスクリプトを PowerShell ISE またはテキスト エディターにコピーし、 `Get-Token.ps1`として保存します。 このスクリプトを実行すると、トークンが生成され、 `Latest-token.txt`という名前の作業フォルダーに保存されます。

```powershell
# This code gets the application context token and saves it to a file named "Latest-token.txt" in the current directory.

$tenantId = '' ### Paste your tenant ID here
$appId = '' ### Paste your Application (client) ID here
$appSecret = '' ### Paste your Application secret (App key) here to test, and then store it in a safe place!

$resourceAppIdUri = 'https://api.securitycenter.microsoft.com/'
$oAuthUri = "https://login.microsoftonline.com/$TenantId/oauth2/token"
$authBody = [Ordered] @{
  resource = "$resourceAppIdUri"
  client_id = "$appId"
  client_secret = "$appSecret"
  grant_type = 'client_credentials'
}
$authResponse = Invoke-RestMethod -Method Post -Uri $oAuthUri -Body $authBody -ErrorAction Stop
$token = $authResponse.access_token
Out-File -FilePath "./Latest-token.txt" -InputObject $token
return $token
```

##### トークンを検証する

1. スクリプトを実行して、 `Latest-token.txt` ファイルを生成します。
2. Web ブラウザーでhttps://jwt.ms/を開き、下の [トークンの`Latest-token.txt`] ボックスにトークン (の内容) をコピーします。
3. [ **デコードされたトークン** ] タブで、[ **ロール** ] セクションを見つけて、次の図に示すように **Alert.Read.All** アクセス許可が含まれていることを確認します。

[Image: [ロール] セクションと [Alert.Read.All] アクセス許可が強調表示されている、コピーされたトークンとデコードされたトークンを示す jwt.ms のスクリーンショット。]

#### アラートを取得しましょう。

- 次のスクリプトでは、 `Get-Token.ps1` を使用して API にアクセスし、過去 48 時間のアラートを取得します。
- 前のスクリプト `Get-Token.ps1`を保存したのと同じフォルダーにこのスクリプトを保存します。
- スクリプトは、スクリプトと同じフォルダーにデータを含む 2 つのファイル (json と csv) を作成します。

```powershell
# Returns Alerts created in the past 48 hours.

$token = ./Get-Token.ps1       #run the script Get-Token.ps1  - make sure you are running this script from the same folder of Get-Token.ps1

# Get Alert from the last 48 hours. Make sure you have alerts in that time frame.
$dateTime = (Get-Date).ToUniversalTime().AddHours(-48).ToString("o")

# The URL contains the type of query and the time filter we created previously.
# Learn more about other query options and filters: https://learn.microsoft.com/defender-endpoint/api/get-alerts.
$url = "https://api.security.microsoft.com/api/alerts?`$filter=alertCreationTime ge $dateTime"

# Set the WebRequest headers
$headers = @{
  'Content-Type' = 'application/json'
  Accept = 'application/json'
  Authorization = "Bearer $token"
}

# Send the web request and get the results.
$response = Invoke-WebRequest -Method Get -Uri $url -Headers $headers -ErrorAction Stop

# Extract the alerts from the results.
$alerts =  ($response | ConvertFrom-Json).value | ConvertTo-Json

# Get string with the execution time. We concatenate that string to the output file to avoid overwrite the file.
$dateTimeForFileName = Get-Date -Format o | foreach {$_ -replace ":", "."}

# Save the result as json and as csv.
$outputJsonPath = "./Latest Alerts $dateTimeForFileName.json"
$outputCsvPath = "./Latest Alerts $dateTimeForFileName.csv"

Out-File -FilePath $outputJsonPath -InputObject $alerts
($alerts | ConvertFrom-Json) | Export-CSV $outputCsvPath -NoTypeInformation
```

これで完了です。 正常に次の操作が行われます。

- 作成および登録およびアプリケーション。
- そのアプリケーションにアラートを読み取るためのアクセス許可を付与しました。
- API を接続しました。
- PowerShell スクリプトを使用して、過去 48 時間以内に作成されたアラートを返しました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/api-power-bi"} -->
## Microsoft Defender for Endpoint API を使用してPower BI レポートを作成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/api-power-bi
- Service: defender-endpoint / reference
- Article date: 2026-07-02
- Summary: Microsoft Defender for Endpoint API の上に Power Business Intelligence (BI) レポートを作成します。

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

エンドポイント API のDefender上にPower BI レポートを作成します。

最初の例では、Power BI を Advanced Hunting API に接続する方法を示し、2 番目の例では、マシンアクションやアラートなどの OData API への接続を示しています。

### Power BI を Advanced Hunting API に接続する

次の手順を実行して、Power BIを Advanced Hunting API に接続し、クエリ結果からレポートを作成します。

1. Microsoft Power BIを開きます。
2. **Get Data**&gt;**Blank Query** の順に選択します。

    [Image: [データの取得] メニュー項目の [空のクエリ] オプション]
3. [**詳細エディター**] を選択します。

    [Image: 詳細エディターメニュー項目]
4. 以下のコード スニペットをコピーし、エディターに貼り付けます。 このクエリでは、Advanced Hunting API を使用して、アクションの種類に "Anti" が含まれる最大 20 個の`DeviceEvents` エントリを取得し、応答スキーマをPower BIデータ型にマップします。

    ```dax
        let
            AdvancedHuntingQuery = "DeviceEvents | where ActionType contains 'Anti' | limit 20",
    
            HuntingUrl = "https://api.security.microsoft.com/api/advancedqueries",
    
            Response = Json.Document(Web.Contents(HuntingUrl, [Query=[key=AdvancedHuntingQuery]])),
    
            TypeMap = #table(
                { "Type", "PowerBiType" },
                {
                    { "Double",   Double.Type },
                    { "Int64",    Int64.Type },
                    { "Int32",    Int32.Type },
                    { "Int16",    Int16.Type },
                    { "UInt64",   Number.Type },
                    { "UInt32",   Number.Type },
                    { "UInt16",   Number.Type },
                    { "Byte",     Byte.Type },
                    { "Single",   Single.Type },
                    { "Decimal",  Decimal.Type },
                    { "TimeSpan", Duration.Type },
                    { "DateTime", DateTimeZone.Type },
                    { "String",   Text.Type },
                    { "Boolean",  Logical.Type },
                    { "SByte",    Logical.Type },
                    { "Guid",     Text.Type }
                }),
    
            Schema = Table.FromRecords(Response[Schema]),
            TypedSchema = Table.Join(Table.SelectColumns(Schema, {"Name", "Type"}), {"Type"}, TypeMap , {"Type"}),
            Results = Response[Results],
            Rows = Table.FromRecords(Results, Schema[Name]),
            Table = Table.TransformColumnTypes(Rows, Table.ToList(TypedSchema, (c) => {c{0}, c{2}}))
    
        in Table
    ```
5. **[完了]** を選択します。
6. [ **資格情報の編集] を選択します**。

    [Image: [資格情報の編集] メニュー項目]
7. [ **組織アカウント**&gt;**サインイン] を選択します**。

    [Image: [組織アカウント] メニュー項目の [サインイン] オプション]
8. 資格情報を入力し、サインインするまで待ちます。
9. **[接続]** を選択します。

    [Image: [組織アカウント] メニュー項目のサインイン確認メッセージ]

これで、クエリの結果がテーブルとして表示され、その上に視覚化の構築を開始できます。 このテーブルを複製し、名前を変更し、内部の高度なハンティング クエリを編集して、必要なデータを取得できます。

### Power BI を OData API に接続する

Advanced Hunting API の例と OData API の例の唯一の違いは、エディター内のクエリです。

1. Microsoft Power BIを開きます。
2. **Get Data**&gt;**Blank Query** の順に選択します。

    [Image: [データの取得] メニュー項目の [空のクエリ] オプション]
3. [**詳細エディター**] を選択します。

    [Image: 詳細エディターメニュー項目]
4. 次のコードをコピーし、エディターに貼り付けます。 このクエリでは、OData API を使用して組織からすべての **マシン アクション** を取得します。これを使用して、デバイスの分離やウイルス対策スキャンなどの応答アクティビティに関するレポートを作成できます。

    ```dax
        let
    
            Query = "MachineActions",
    
            Source = OData.Feed("https://api.security.microsoft.com/api/" & Query, null, [Implementation="2.0", MoreColumns=true])
        in
            Source
    ```

    アラートと**マシン**でも同じ操作**を**実行できます。 クエリ フィルターに OData クエリを使用することもできます。 [「OData クエリの使用」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)参照してください。

### GitHub の Power BI ダッシュボード サンプル

[Power BI レポート テンプレートを](https://github.com/microsoft/MicrosoftDefenderATP-PowerBI)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/api-release-notes"} -->
## Microsoft Defender for Endpoint API のリリース ノート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/api-release-notes
- Service: defender-endpoint / reference
- Article date: 2025-03-21
- Summary: Microsoft Defender for Endpoint API のセットに対して行われた更新のリリース ノート。

次の情報は、Microsoft Defender for Endpoint API に対して行われた更新とその日付を示しています。

### リリース ノート - 最新から最も古いもの (dd.mm.yyyy)

#### 08.08.2022

- 新しい Export Device Health API メソッドを追加しました - GET /api/public/avdeviceshealth [デバイスの正常性メソッドとプロパティをエクスポートする](https://learn.microsoft.com/ja-jp/defender-endpoint/api/device-health-api-methods-properties)

#### 06.10.2021

- 新しい Export Assessment API メソッド - *Delta Export ソフトウェア脆弱性評価 (JSON 応答)*[デバイスごとのエクスポート評価方法とプロパティ](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-methods-properties)を追加しました。

#### 25.05.2021

- デバイスごとに新しい API [Export 評価メソッドとプロパティを](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-methods-properties)追加しました。

#### 03.05.2021

- 新しい API: [修復アクティビティのメソッドとプロパティを](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-remediation-methods-properties)追加しました。

#### 10.02.2021

- 新しい API: [バッチ更新アラートを追加しました](https://learn.microsoft.com/ja-jp/defender-endpoint/api/batch-update-alerts)。

#### 25.01.2021

- [Advanced Hunting API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-advanced-query-api) のレート制限を 1 分あたり 15 から 45 要求に更新しました。

#### 21.01.2021

- 新しい API: [タグでデバイスを検索する](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags)を追加しました。
- 新しい API: [インジケーターのインポートを](https://learn.microsoft.com/ja-jp/defender-endpoint/api/import-ti-indicators)追加しました。

#### 03.01.2021

- アラートの証拠の更新: ***detectionStatus***、 ***parentProcessFilePath*** 、 ***parentProcessFileName プロパティを*** 追加しました。
- [アラート エンティティ](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts)の更新: ***detectorId プロパティを***追加しました。

#### 15.12.2020

- [更新されたデバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) エンティティ: ***IpInterfaces リストを***追加しました。 「 [デバイスの一覧表示」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-machines)参照してください。

#### 04.11.2020

- 新しい API を追加しました: [デバイス値を設定します](https://learn.microsoft.com/ja-jp/defender-endpoint/api/set-device-value)。
- [更新されたデバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) エンティティ: ***deviceValue プロパティを***追加しました。

#### 01.09.2020

- 関連する証拠を含む Alert エンティティを展開するオプションを追加しました。 「 [アラートの一覧表示」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-alerts)参照してください。

ヒント

さらに多くの情報を得るには、 Tech Community 内の Microsoft Security コミュニティ ([Microsoft Defender for Endpoint Tech Community](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/bd-p/MicrosoftDefenderATP)) にご参加ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/apis-intro"} -->
## Microsoft Defender for Endpoint API にアクセスする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: API を使用してワークフローを自動化し、Microsoft Defender for Endpoint機能に基づいてイノベーションを行う方法について説明します

重要

高度なハンティング機能は、Defender for Businessには含まれていません。

注:

米国政府機関のお客様の場合は、[米国政府機関のお客様向けのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/gov#api)に記載されている URI を使用します。

Defender for Endpoint は、一連のプログラム API を通じて、そのデータとアクションの多くを公開します。 これらの API を使用すると、Defender for Endpoint 機能に基づいてワークフローを自動化し、イノベーションを行うことができます。 API アクセスには OAuth2.0 認証が必要です。 詳細については、「 [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-code)」を参照してください。

Defender for Endpoint の API の概要については、このビデオをご覧ください。

一般に、API を使用するには、次の手順を実行する必要があります。

- [Microsoft Entra アプリケーション](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-create-app-nativeapp)を作成する
- このアプリケーションを使用してアクセス トークンを取得する
- トークンを使用して Defender for Endpoint API にアクセスする

Defender for Endpoint API には **、アプリケーション コンテキスト** または **ユーザー コンテキスト**を使用してアクセスできます。

- **アプリケーション コンテキスト: (推奨)**

    サインインしているユーザーが存在せずに実行されるアプリで使用されます。 たとえば、バックグラウンド サービスまたはデーモンとして実行されるアプリなどです。

    アプリケーション コンテキストを使用して Defender for Endpoint API にアクセスするために実行する必要がある手順:

    1. Microsoft Entra Web-Application を作成します。
    2. アプリケーションに目的のアクセス許可を割り当てます (たとえば、"アラートの読み取り"、"マシンの分離" など)。
    3. このアプリケーションのキーを作成します。
    4. キーを使用してアプリケーションを使用してトークンを取得します。
    5. トークンを使用してMicrosoft Defender for Endpoint API にアクセスする

        詳細については、「 [アプリケーション コンテキストを使用してアクセスを取得する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-create-app-webapp)」を参照してください。
- **ユーザー コンテキスト:**

    ユーザーの代わりに API でアクションを実行するために使用されます。

    ユーザー コンテキストを使用して Defender for Endpoint API にアクセスするための手順:

    1. Native-Application Microsoft Entra作成します。
    2. "アラートの読み取り"、"マシンの分離" など、目的のアクセス許可をアプリケーションに割り当てます。
    3. ユーザー資格情報を使用してアプリケーションを使用してトークンを取得します。
    4. トークンを使用してMicrosoft Defender for Endpoint API にアクセスする

        詳細については、「 [ユーザー コンテキストを使用してアクセスを取得する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-create-app-nativeapp)」を参照してください。

ヒント

すべての結果を取得するために複数のクエリ要求が必要な場合、Microsoft Graph は、結果の次のページへの URL を含む応答に `@odata.nextLink` プロパティを返します。 詳細については、[アプリで Microsoft Graph データをページングする](https://learn.microsoft.com/ja-jp/graph/paging)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/batch-delete-ti-indicators"} -->
## バッチ削除インジケーター API - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/batch-delete-ti-indicators
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: Batch Delete Indicators API を使用して、Microsoft Defender for Endpointの ID によってインジケーター エンティティを削除する方法について説明します。

### API の説明

ID で [インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) エンティティを削除します。

### 制限事項

- この API のレート制限は、1 分あたり 30 呼び出しと 1 時間あたり 1,500 呼び出しです。
- 最大 500 [個のインジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) ID のバッチ サイズ制限。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [概要](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Ti.ReadWrite.All | '読み取りと書き込みインジケーター' |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/indicators/BatchDelete
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| IndicatorIds | リスト *文字列* | 削除するインジケーターの ID の一覧。 **必須** |

### 応答

- インジケーターがすべて存在し、正常に削除された場合 - コンテンツなしで 204 OK。
- インジケーター ID リストが空であるか、サイズ制限 - 400 無効な要求を超えている場合。
- インジケーター ID が無効な場合 - 400 無効な要求。
- 要求者がインジケーターのデバイス グループに公開されていない場合 - 403 禁止。
- インジケーター ID が見つからなかった場合 - 404 が見つかりません。

### 例

#### 要求

要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/indicators/BatchDelete
```

```json
{
    "IndicatorIds": [ "1", "2", "5" ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/batch-update-alerts"} -->
## Batch Update アラート エンティティ API - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/batch-update-alerts
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: この API を使用してMicrosoft Defender for Endpointアラートをバッチで更新する方法について説明します。 状態、決定、分類、および assignedTo プロパティを更新できます。

### API の説明

既存のアラートのバッチのプロパティをUpdates[します](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts)。

**コメント**の送信は、プロパティを更新する場合と更新しない場合に使用できます。

更新可能なプロパティは、 `status`、 `determination`、 `classification`、 `assignedTo`です。

### 制限事項

- API で使用できるアラートを更新できます。 詳細については、「アラートの [一覧表示](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-alerts)」を参照してください。
- この API のレート制限は、1 分あたり 10 回の呼び出しと 1 時間あたり 500 回の呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "アラート調査" というロールのアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、アラートに関連付けられているデバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可を選択する方法の詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Alert.ReadWrite.All | 'すべてのアラートの読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Alert.ReadWrite | 'アラートの読み取りと書き込み' |

### HTTP 要求

```http
POST /api/alerts/batchUpdate
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | String | application/json. **必須**。 |

### 要求本文

要求本文で、更新するアラートの ID と、これらのアラートに対して更新する関連フィールドの値を指定します。

要求本文に含まれていない既存のプロパティは、以前の値を維持するか、他のプロパティ値の変更に基づいて再計算されます。

最適なパフォーマンスを得るためには、変更されていない既存の値を含めないでください。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| alertIds | List&lt;String&gt; | 更新するアラートの ID の一覧。 **必須** |
| 状態 | String | 指定したアラートの更新された状態を指定します。 プロパティの値は、'New'、'InProgress'、および 'Resolved' です。 |
| assignedTo | String | 指定されたアラートの所有者 |
| classification | String | 指定したアラートの仕様を指定します。 プロパティの値は、 `TruePositive`、 `Informational, expected activity`、 `FalsePositive`です。 |
| 決定 | String | 指定したアラートの決定を指定します。 <br>分類ごとに考えられる決定値は次のとおりです。 <br>- **True positive**: `Multistage attack` (MultiStagedAttack)、 `Malicious user activity` (MaliciousUserActivity)、 `Compromised account` (CompromisedUser) - パブリック API の列挙型名を適宜変更することを検討してください。それに応じて、 `Malware` (マルウェア)、 `Phishing` (フィッシング)、 `Unwanted software` (UnwantedSoftware)、 `Other` (Other)。<br>- **情報提供、期待されるアクティビティ:**`Security test` (SecurityTesting)、 `Line-of-business application` (LineOfBusinessApplication)、 `Confirmed activity` (ConfirmedUserActivity) - パブリック API の列挙名を適宜変更し、 `Other` (その他) を検討してください。<br>- **誤検知:**`Not malicious` (クリーン) - パブリック API の列挙名を適宜、 `Not enough data to validate` (InsufficientData)、 `Other` (その他) に変更することを検討してください。 |
| コメント | String | 指定したアラートに追加するコメント。 |

注:

2022 年 8 月 29 日ごろ、以前にサポートされていたアラート判定値 ('Apt' と 'SecurityPersonnel') は非推奨となり、API を介して使用できなくなります。

### 応答

成功した場合、このメソッドは空の応答本文で 200 OK を返します。

### 例

#### 要求

要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/alerts/batchUpdate
```

```json
{
    "alertIds": ["da637399794050273582_760707377", "da637399989469816469_51697947354"],
    "status": "Resolved",
    "assignedTo": "secop2@contoso.com",
    "classification": "FalsePositive",
    "determination": "Malware",
    "comment": "Resolve my alert and assign to secop2"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/cancel-machine-action"} -->
## マシン アクション API を取り消す - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/cancel-machine-action
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: 既に起動されているマシン アクションを取り消す方法について説明します

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

まだ最終状態 (完了、取り消し、失敗) になっていない、起動済みのマシン アクションを取り消します。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [概要](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.CollectForensics  Machine.Isolate  Machine.RestrictExecution  Machine.Scan  Machine.Offboard  Machine.StopAndQuarantine  Machine.LiveResponse | フォレンジックを収集する マシンの隔離コードの実行制限 スキャン マシン コンピューターのオフロード 停止と検疫 特定のマシンでライブ応答を実行する |
| 委任 (職場または学校のアカウント) | Machine.CollectForensics Machine.Isolate Machine.RestrictExecution Machine.Scan Machine.Offboard Machine.StopAndQuarantineMachine.LiveResponse | フォレンジックを収集する マシンの隔離 コードの実行制限 スキャン マシンコンピューターのオフロード 停止と検疫 特定のマシンでライブ応答を実行する |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/machineactions/<machineactionid>/cancel
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 必須です。 |
| Content-Type | 文字列 | application/json. 必須です。 |

### 要求本文

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| コメント | String | キャンセル アクションに関連付けるコメント。 |

### 応答

成功した場合、このメソッドは、Machine Action エンティティを含む 200 OK 応答コードを返します。 指定した ID を持つマシン アクション エンティティが見つからなかった場合 - 404 Not Found。

### 例

#### 要求

要求の例を次に示します。

```HTTP
POST
https://api.security.microsoft.com/api/machineactions/aaaabbbb-0000-cccc-1111-dddd2222eeee/cancel
```

```JSON
{
    "Comment": "Machine action was canceled by automation"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/collect-investigation-package"} -->
## 調査パッケージ API を収集する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/collect-investigation-package
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: この API を使用して、デバイスからの調査パッケージの収集に関連する呼び出しを作成します。

### API の説明

デバイスから調査パッケージを収集します。

### 制限事項

- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "アラート調査" というロールアクセス許可が必要です。 詳細については、「[ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、デバイスにアクセスできる必要があります。 詳細については、「[デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.CollectForensics | 'フォレンジックの収集' |
| 委任 (職場または学校のアカウント) | Machine.CollectForensics | 'フォレンジックの収集' |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/machines/{id}/collectInvestigationPackage
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| コメント | String | アクションに関連付けるコメント。 **必須**。 |

### 応答

成功した場合、このメソッドは応答本文で 201 - 作成された応答コードと [Machine Action を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction) 返します。 コレクションが既に実行されている場合は、400 の無効な要求が返されます。

### 例

#### 要求

以下は、要求の例です。

```http
POST https://api.security.microsoft.com/api/machines/fb9ab6be3965095a09c057be7c90f0a2/collectInvestigationPackage
```

```json
{
  "Comment": "Collect forensics due to alert 1234"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/common-errors"} -->
## 一般的なMicrosoft Defender for Endpoint API エラー - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/common-errors
- Service: defender-endpoint / reference
- Article date: 2020-12-18
- Summary: 説明を含む一般的なMicrosoft Defender for Endpoint API エラーの一覧。

HTTP エラー応答は、次の 2 つのカテゴリに分類されます。

- クライアント エラー (400 コード レベル) – クライアントが無効な要求を送信したか、要求が定義に従っていません。
- サーバー エラー (500 レベル) – サーバーが一時的に要求を満たさなかったか、サーバー エラーが発生しました。 HTTP 要求をもう一度送信してみてください。

次の表に示すエラー コードは、Microsoft Defender for Endpoint API のいずれかの操作によって返される場合があります。

- エラー コードに加えて、すべてのエラー応答にエラー メッセージが含まれており、問題の解決に役立ちます。
- メッセージは、変更可能なフリー テキストです。
- ページの下部には、応答の例があります。

| エラー コード | HTTP ステータス コード | メッセージ |
| --- | --- | --- |
| BadRequest | BadRequest (400) | 一般的な不適切な要求エラー メッセージ。 |
| ODataError | BadRequest (400) | OData URI クエリが無効です (特定のエラーが指定されています)。 |
| InvalidInput | BadRequest (400) | 無効な入力 {無効な入力}。 |
| InvalidRequestBody | BadRequest (400) | 要求本文が無効です。 |
| InvalidHashValue | BadRequest (400) | ハッシュ値 {無効なハッシュ} が無効です。 |
| InvalidDomainName | BadRequest (400) | ドメイン名 {無効なドメイン} が無効です。 |
| InvalidIpAddress | BadRequest (400) | IP アドレス {無効な IP} が無効です。 |
| InvalidUrl | BadRequest (400) | URL {無効な URL} が無効です。 |
| MaximumBatchSizeExceeded | BadRequest (400) | 最大バッチ サイズを超えました。 受信済み: {batch size received},allowed: {batch size allowed}. |
| MissingRequiredParameter | BadRequest (400) | パラメーター {不足しているパラメーター} がありません。 |
| OsPlatformNotSupported | BadRequest (400) | OS プラットフォーム {クライアント OS プラットフォーム} は、このアクションではサポートされていません。 |
| ClientVersionNotSupported | BadRequest (400) | {要求されたアクション} は、クライアント バージョン {サポートされているクライアント バージョン} 以降でサポートされています。 |
| 権限がありません (Unauthorized) | 未承認 (401) | 未承認 (無効または期限切れの承認ヘッダー)。 |
| 禁止されています | 禁止 (403) | 禁止 (有効なトークンが、アクションのアクセス許可が不十分)。 |
| DisabledFeature | 禁止 (403) | テナント機能が有効になっていません。 |
| DisallowedOperation | 禁止 (403) | {許可されていない操作と理由}。 |
| NotFound | 見つかりません (404) | 一般的な見つからないエラー メッセージ。 |
| ResourceNotFound | 見つかりません (404) | リソース {要求されたリソース} が見つかりませんでした。 |
| TooManyRequests | 要求が多すぎます (429) | 応答は、要求の数または CPU によってクォータ制限に達することを表します。 |
| InternalServerError | 内部サーバー エラー (500) | (エラー メッセージは表示されません。操作を再試行してください)。 |

### 調整

HTTP クライアントは、特定の時間枠内の HTTP 要求の数が API ごとの呼び出しの許可数を超えると、"要求が多すぎるエラー (429)" を受け取る可能性があります。

HTTP クライアントは、さらに HTTPS 要求の再送信を遅らせ、レート制限に準拠した方法で送信する必要があります。 新しい要求を行う前に待機する時間 (秒単位) を示す応答ヘッダーの Retry-After

429 応答を無視するか、短い時間枠で HTTP 要求を再送信しようとすると、429 エラー コードが返されます。

### 本文パラメーターでは大文字と小文字が区別されます

送信された本文パラメーターでは、現在、大文字と小文字が区別されます。

**InvalidRequestBody** または **MissingRequiredParameter** エラーが発生した場合は、パラメーターの大文字または小文字が間違っている可能性があります。

API ドキュメント ページを確認し、送信されたパラメーターが関連する例と一致することをチェックします。

### 関連付け要求 ID

各エラー応答には、追跡用の一意の ID パラメーターが含まれています。

このパラメーターのプロパティ名は "target" です。

エラーについてお問い合わせの際は、この ID を添付すると、問題の根本原因を特定できます。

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

ヒント

さらに多くの情報を得るには、 Tech Community 内の Microsoft Security コミュニティ ([Microsoft Defender for Endpoint Tech Community](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/bd-p/MicrosoftDefenderATP)) にご参加ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/create-alert-by-reference"} -->
## イベント API からアラートを作成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/create-alert-by-reference
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: アラートの作成 API を使用して、Microsoft Defender for Endpointのイベントの上に新しいアラートを作成する方法について説明します。

### API の説明

イベントの上に新しい [アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts) を作成 **します**。

- **Microsoft Defender for Endpoint イベント**は、アラートの作成に必要です。
- 要求の Event から、イベント **時間**、 **マシン ID**、 **レポート ID** の 3 つのパラメーターを指定する必要があります。 次の例を参照してください。
- Advanced Hunting API またはポータルで見つかったイベントを使用できます。
- 同じデバイスに同じタイトルの開いているアラートが存在する場合は、新しく作成されたアラートがそれにマージされます。
- API を介して作成されたアラートに対して、自動調査が自動的に開始されます。

### 制限事項

この API のレート制限は、1 分あたり 15 回の呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーは、少なくとも次のロールのアクセス許可を持っている必要があります: *アラートの調査*。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、アラートに関連付けられているデバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可を選択する方法の詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Alert.ReadWrite.All | 'すべてのアラートの読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Alert.ReadWrite | 'アラートの読み取りと書き込み' |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/alerts/CreateAlertByReference
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | String | application/json. **必須**。 |

### 要求本文

要求本文で、次の値を指定します (すべて必須)。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| eventTime | DateTime(UTC) | 高度なハンティングから取得した文字列としてのイベントの正確な時刻。 たとえば、「 `2018-08-03T16:45:21.7115183Z` 」のように入力します。 **必須**。 |
| reportId | String | 高度なハンティングから取得したイベントの reportId。 **必須**。 |
| MachineId | String | イベントが識別されたデバイスの ID。 **必須**。 |
| severity | String | アラートの重大度。 プロパティの値は、'Low'、'Medium'、および 'High' です。 **必須**。 |
| title | String | アラートのタイトル。 **必須**。 |
| 説明 | String | アラートの説明。 **必須**。 |
| recommendedAction | String | セキュリティ責任者は、アラートを分析するときにこのアクションを実行する必要があります。 **必須**。 |
| カテゴリ | String | アラートのカテゴリ。 プロパティの値は、"General"、"CommandAndControl"、"Collection"、"CredentialAccess"、"DefenseEvasion"、"Discovery"、"Exfiltration"、"Exploit"、"Execution"、"InitialAccess"、"LateralMovement"、"Malware"、"Persistence"、"PrivilegeEscalation"、"ランサムウェア"、"SuspiciousActivity" **必須**です。 |

### 応答

成功した場合、このメソッドは 200 OK を返し、応答本文に新しい [アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts) オブジェクトを返します。 指定したプロパティ (*reportId*、 *eventTime* 、 *machineId*) を持つイベントが見つからなかった場合 - 404 Not Found。

### 例

#### 要求

要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/alerts/CreateAlertByReference
```

```json
{
    "machineId": "1e5bc9d7e413ddd7902c2932e418702b84d0cc07",
    "severity": "Low",
    "title": "example",
    "description": "example alert",
    "recommendedAction": "nothing",
    "eventTime": "2018-08-03T16:45:21.7115183Z",
    "reportId": "20776",
    "category": "Exploit"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/delete-library"} -->
## ライブ応答ライブラリからファイルを削除する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/delete-library
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: ライブ応答ライブラリからファイルを削除する方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

ライブ応答ライブラリからファイルを削除します。

ヒント

Microsoft Defender ポータルの [\[ライブラリ管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-libraries-live-response)] ページからライブ応答ファイルを削除することもできます。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [概要](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Library.Manage | ライブ応答ライブラリを管理する |
| 委任 (職場または学校のアカウント) | Library.Manage | ライブ応答ライブラリを管理する |

### HTTP 要求

削除 [https://api.security.microsoft.com/api/libraryfiles/{fileName}](https://api.security.microsoft.com/api/libraryfiles/%7BfileName%7D)

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー&lt;トークン&gt;。 **必須**。 |

### 要求本文

Empty

### 応答

- ファイルがライブラリに存在し、正常に削除された場合 204 コンテンツなし。
- 指定されたファイル名が見つからなかった場合 404 Not Found。

### 例

要求

以下は、要求の例です。

```http
DELETE https://api.security.microsoft.com/api/libraryfiles/script1.ps1
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/delete-ti-indicator-by-id"} -->
## インジケーター API を削除します。 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/delete-ti-indicator-by-id
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: インジケーターの削除 API を使用して、Microsoft Defender for Endpointの ID によってインジケーター エンティティを削除する方法について説明します。

### API の説明

[ID で Indicator](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) エンティティを削除します。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [概要](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Ti.ReadWrite.All | '読み取りと書き込みインジケーター' |

### HTTP 要求

```http
Delete https://api.security.microsoft.com/api/indicators/{id}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

インジケーターが存在し、正常に削除された場合 - コンテンツなしで 204 OK。

指定した ID を持つ Indicator が見つからなかった場合 - 404 が見つかりません。

### 例

#### 要求

要求の例を次に示します。

```http
DELETE https://api.security.microsoft.com/api/indicators/995
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/device-health-api-methods-properties"} -->
## Microsoft Defender ウイルス対策エクスポート デバイス ウイルス対策の正常性の詳細 API メソッドとプロパティ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/device-health-api-methods-properties
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: Microsoft Defender ウイルス対策デバイスの正常性の詳細のリストをエクスポートする方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### デバイス ウイルス対策の正常性の詳細 API の説明をエクスポートする

Microsoft Defender ウイルス対策デバイスの正常性の詳細のリストを取得します。 この API には、さまざまな種類のデータを取得するための異なる API 呼び出し (メソッド) があります。 データの量は大きくなる可能性があるため、取得する方法は 2 つあります。

- **Json**API は、organization内のすべてのデータを JSON 応答としてプルします。 この方法は、 *100 K 未満のデバイスを持つ小規模な組織*に最適です。 応答はページ分割されるため、応答の@odata.nextLink フィールドを使用して、次の結果をフェッチできます。
- **Files** この API ソリューションを使用すると、大量のデータをより迅速かつ確実にプルでき、100,000 を超えるデバイスを持つ大規模な組織に推奨されます。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からすべてのデータをダウンロードできます:

    1. すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。
    2. ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。

`JSON response`またはファイルを使用して収集されるデータは、現在の状態のスナップショットです。 このデータには履歴データは含まれません。 履歴データを収集するには、データを独自のデータ ストレージに保存する必要があります。

Microsoft Defender ポータルで**デバイスの正常性とウイルス対策コンプライアンス** レポート ツールを使用する方法については、「Microsoft Defender for Endpoint[のデバイスの正常性とウイルス対策レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports)」を参照してください。

#### 前提条件

- Windows Server 2012 R2 とWindows Server 2016をデバイス正常性レポートに表示するには、最新の統合ソリューション パッケージを使用してこれらのデバイスをオンボードする必要があります。 詳細については、「[Windows Server 2012 R2 と 2016 の最新の統合ソリューションの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)」を参照してください。

#### 1.1 デバイスウイルス対策正常性の詳細 API メソッドをエクスポートする

| Method | データ型 | 説明 |
| --- | --- | --- |
| **(JSON 応答)** | デバイス コレクションあたりの Microsoft Defender ウイルス対策の正常性。 参照: 1.2 デバイス ウイルス対策正常性の詳細 API プロパティのエクスポート (JSON 応答) | DeviceId、ConfigurationId のすべての一意の組み合わせのエントリを含むテーブルを返します。  API は、組織内のすべてのデータを JSON 応答としてプルします。 この方法は、10 万個未満のデバイスのある小規模な組織に最適です。 応答はページ分割されているため、応答の @odata.nextLink フィールドを使用して次の結果を取得できます。 |
| **(ファイル経由)** | デバイス コレクションあたりの Microsoft Defender ウイルス対策の正常性。 参照: 1.3 デバイスウイルス対策正常性の詳細 API プロパティのエクスポート (ファイル経由) | DeviceId、ConfigurationId のすべての一意の組み合わせのエントリを含むテーブルを返します。  この API ソリューションを使用すると、より大量のデータをより迅速かつ確実にプルできます。 そのため、100 K を超えるデバイスを持つ大規模な組織におすすめです。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からすべてのデータをダウンロードできます: <br>1. すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。<br>2. ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。 |

#### 1.2 制限事項

- 最大ページ サイズ: 200,000
- この API のレート制限: 1 分あたり 30 呼び出し、1 時間あたり 1,000 呼び出し

#### 1.3 デバイスウイルス対策の正常性の詳細 API プロパティのエクスポート (JSON 応答)

- 次のテーブルで定義されているプロパティは、プロパティ ID でアルファベット順にリスト表示されます。 この API を使用する場合、結果の出力は必ずしもこの表に記載されている順序で返されるとは限りません。
- **rbacgroupname** と **ID** は、フィルター演算子としてサポートされていないことに注意してください。
- 応答でさらに列が返される場合があります。 これらの列は一時的な場合があり、削除される場合があります。は、文書化された列のみを使用します。

| プロパティ (ID) | データ型 | 説明 | 戻り値の例 |
| --- | --- | --- | --- |
| `avEngineUpdateTime` | DateTimeOffset | デバイスでウイルス対策エンジンが最後に更新された日時 | "2022-08-04T12:44:02Z" |
| `avEngineVersion` | String | ウイルス対策エンジンのバージョン | `1.1.19400.3` |
| `avIsEngineUpToDate` | String | ウイルス対策エンジンの最新の状態 | `True`、`False`、または `Unknown` |
| `avIsPlatformUpToDate` | String | ウイルス対策プラットフォームの最新の状態 | `True`、`False`、または `Unknown` |
| `avIsSignatureUpToDate` | String | ウイルス対策署名の最新の状態 | `True`、`False`、または `Unknown` |
| `avMode` | String | ウイルス対策モード。 | 各モードは、0 ~ 5 の範囲の文字列型の整数値です。 `''` = `Other``0` = `Active``1` = `Passive``2` = `Disabled``3` = `Other``4` = `EDRBlocked``5` = `PassiveAudit` |
| `avPlatformUpdateTime` | DateTimeOffset | デバイスでウイルス対策プラットフォームが最後に更新された日時 | "2022-08-04T12:44:02Z" |
| `avPlatformVersion` | String | ウイルス対策プラットフォームのバージョン | `4.18.2203.5` |
| `avSignaturePublishTime` | DateTimeOffset | ウイルス対策セキュリティ インテリジェンス ビルドがリリースされた日時 | "2022-08-04T12:44:02Z" |
| `avSignatureUpdateTime` | DateTimeOffset | ウイルス対策セキュリティ インテリジェンスがデバイスで最後に更新された日時 | "2022-08-04T12:44:02Z" |
| `avSignatureVersion` | String | ウイルス対策セキュリティ インテリジェンスのバージョン | `1.371.1323.0` |
| `computerDnsName` | String | DNS 名 | `SampleDns` |
| `dataRefreshTimestamp` | DateTimeOffset | このレポートのデータが更新される日付/時刻 | `2022-08-04T12:44:02Z` |
| `fullScanError` | String | フル スキャンのエラー コード | "0x80508023" |
| `fullScanResult` | String | デバイスのフル スキャン結果 | `Completed`、`Canceled`、または `Failed` |
| `fullScanTime` | DateTimeOffset | 完全スキャンが完了した日時 | `2022-08-04T12:44:02Z` |
| `id` | String | マシン GUID | `30a8fa2826abf24d24379b23f8a44d471f00feab` |
| `lastSeenTime` | DateTimeOffset | このマシンの最終表示日付/時刻 | `2022-08-04T12:44:02Z` |
| `machineId` | String | マシン GUID | `30a8fa2826abf24d24379b23f8a44d471f00feab` |
| `osKind` | String | オペレーティング システムの種類 | `windows`、`mac`、または `linux` |
| `osPlatform` | String | オペレーティング システムのメジャー バージョン名 | `Windows 10` または `macOS` |
| `osVersion` | String | オペレーティング システムのバージョン | `10.0.18363.1440, 12.4.0.0` |
| `quickScanError` | String | クイック スキャンのエラー コード | `0x80508023` |
| `quickScanResult` | String | このデバイスのクイック スキャン結果 | `Completed`、`Canceled`、または `Failed` |
| `quickScanTime` | DateTimeOffset | クイック スキャンが完了した日時 | `2022-08-04T12:44:02Z` |
| `rbacGroupId` | Long | このマシンが属するデバイス グループ ID | `712` |
| `rbacGroupName` | String | このマシンが属するデバイス グループの名前 | `SampleGroup` |

#### 1.4 デバイスウイルス対策の正常性の詳細 API プロパティをエクスポートする (ファイル経由)

重要

このセクションの情報は、市販される前に大幅に変更できるリリース済み製品に関連しています。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

各エクスポート ファイルには、ウイルス対策データを含む `DeviceGatheredInfo` というプロパティがあります。 各属性は、デバイスの正常性とその状態に関する情報を提供できます。

- ファイルは gzip 圧縮され、複数行 `.json` 形式です。
- ダウンロード URL は 3 時間だけ有効です。それ以外の場合は、パラメーターを使用できます。
- データの最大ダウンロード速度を得るために、データが存在するのと同じAzureリージョンからダウンロードしていることを確認できます。
- 各レコードでは、約 1 KB のデータが使用されます。 正しい `pageSize` パラメーターを選択する場合は、これを考慮する必要があります。
- 応答でさらに多くの列が返される場合があります。 これらの列は一時的であり、削除される可能性があるため、文書化されている列のみを使用してください。

| プロパティ (ID) | データ型 | 説明 | 戻り値の例 |
| --- | --- | --- | --- |
| ファイルをエクスポートする | array[string] | 組織の現在のスナップショットを保持しているファイルのダウンロード URL のリスト。 | ["https://tvmexportstrstgeus.blob.core.windows.net/tvm-export...1", "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export...2"] |
| GeneratedTime | String | エクスポートが生成された時刻。 | 2022-05-20T08:00:00Z |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/device-health-export-antivirus-health-report-api"} -->
## Microsoft Defenderウイルス対策デバイスの正常性のエクスポート デバイスウイルス対策の正常性レポート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/device-health-export-antivirus-health-report-api
- Service: defender-endpoint / reference
- Article date: 2026-02-05
- Summary: ウイルス対策デバイスの正常性の詳細Microsoft Defender取得するメソッドを提示します。

この API には、ウイルス対策デバイスウイルス対策の正常性の詳細Microsoft Defender取得する 2 つの方法があります。

- **方法 1:**1 正常性レポートのエクスポート (**JSON 応答**) メソッドは、organization内のすべてのデータを JSON 応答としてプルします。 この方法は、 *100 K 未満のデバイスを持つ小規模な組織*に最適です。 応答はページ分割されるため、応答の@odata.nextLink フィールドを使用して、次の結果をフェッチできます。
- **方法 2:**2 (**ファイルを使用して**) 正常性レポートをエクスポートするこの 方法を使用すると、大量のデータをより迅速かつ確実にプルできます。 そのため、100 K を超えるデバイスを持つ大規模な組織におすすめです。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からすべてのデータをダウンロードできます:

    - すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。
    - ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。

"*JSON 応答* または *ファイル経由*" を使用して収集されるデータは、現在の状態の現在のスナップショットです。 履歴データは含まれません。 履歴データを収集するには、お客様が独自のデータ ストレージにデータを保存する必要があります。 「 [デバイス正常性の詳細 API のメソッドとプロパティをエクスポートする」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/device-health-api-methods-properties)参照してください。

Microsoft Defender ポータルで**デバイスの正常性とウイルス対策コンプライアンス** レポート ツールを使用する方法については、「Microsoft Defender for Endpoint[のデバイスの正常性とウイルス対策コンプライアンス レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports)」を参照してください。

### 前提条件

Windows Server 2012 R2 とWindows Server 2016をデバイス正常性レポートに表示するには、最新の統合ソリューション パッケージを使用してこれらのデバイスをオンボードする必要があります。 詳細については、「[Windows Server 2012 R2 と 2016 の最新の統合ソリューションの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)」を参照してください。

### 1 正常性レポートのエクスポート (JSON 応答)

#### 1.1 API メソッドの説明

この API は、ウイルス対策デバイスウイルス対策の正常性の詳細Microsoft Defender一覧を取得します。 次の一意の組み合わせごとにエントリを持つテーブルを返します。

- DeviceId
- デバイス名
- AV モード
- 最新の状態
- スキャン結果

##### 1.1.1 制限事項

- 最大ページ サイズは 200,000 です
- この API のレート制限は、1 分あたり 30 呼び出しと 1 時間あたり 1000 呼び出しです。

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

- `$filter`次のプロパティを使用します。
    - `machineId`
    - `computerDnsName`
    - `osKind`
    - `osPlatform`
    - `osVersion`
    - `avMode`
    - `avSignatureVersion`
    - `avEngineVersion`
    - `avPlatformVersion`
    - `quickScanResult`
    - `quickScanError`
    - `fullScanResult`
    - `fullScanError`
    - `avIsSignatureUpToDate`
    - `avIsEngineUpToDate`
    - `avIsPlatformUpToDate`
    - `rbacGroupId`
- `$top` 最大値が 10,000 です。
- `$skip`

Microsoft Defender for Endpointを使用した [OData クエリの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)例を参照してください。

重要

`rbacgroupname` および `Id` は、フィルター演算子をサポートしていません。

#### 1.2 アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「エンドポイント API に Microsoft Defender を使用する」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.Read.All | 'すべてのマシン プロファイルを読み取る' |
| 委任 (職場または学校のアカウント) | Machine.Read | 'マシン情報の読み取り' |

ユーザーなしで API を呼び出す必要がある場合 (サービス間)、公式ドキュメント「ユーザー[なしでMicrosoft Defender for Endpointにアクセスするアプリを作成する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-create-app-webapp#get-an-access-token)」を参照してください。

Defender for Endpoint API の Device Health にスコープが正しく定義されていることを確認するには、次のスクリプトを使用します。

ヒント

一部のMicrosoft Defender for Endpoint API では、レガシ リソース `https://api.securitycenter.microsoft.com`に対して発行されたアクセス トークンが引き続き必要です。 トークンの対象ユーザーが API で予想されるリソースと一致しない場合、API エンドポイントが`403 Forbidden`を使用している場合でも、要求は`https://api.security.microsoft.com`で失敗します。 トークンを取得するときに、リソースまたはスコープとして `https://api.securitycenter.microsoft.com` を使用します。

```powershell
# This script acquires the App Context Token and stores it in the variable $token for later use.
# Paste your Tenant ID, App ID, and App Secret (App key) into the quotes below.

$tenantId    = '' ### Paste your Tenant ID here
$appId       = '' ### Paste your Application ID here
$appSecret   = '' ### Paste your Application key here

# Corrected Source App ID URI
$sourceAppIdUri = '[https://api.securitycenter.microsoft.com/.default](https://api.securitycenter.microsoft.com/.default)'
$oAuthUri       = "[https://login.microsoftonline.com/$tenantId/oauth2/v2.0/token](https://login.microsoftonline.com/$tenantId/oauth2/v2.0/token)"

$authBody = [Ordered] @{
    scope         = "$sourceAppIdUri"
    client_id     = "$appId"
    client_secret = "$appSecret"
    grant_type    = 'client_credentials'
}

$authResponse = Invoke-RestMethod -Method Post -Uri $oAuthUri -Body $authBody -ErrorAction Stop
$token = $authResponse.access_token

# Output the token
$token
```

重要

**WindowsDefenderATP** でアクセス許可が定義されている場合、スコープは次のように設定する必要があります。`https://api.securitycenter.microsoft.com/.default`

#### 1.3 URL (HTTP 要求)

```http
URL: GET: /api/deviceavinfo
```

##### 1.3.1 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

##### 1.3.2 要求本文

Empty

##### 1.3.3 応答

成功した場合、このメソッドは 200 OK をデバイスの正常性の詳細のリストと共に返します。

#### 1.4 パラメーター

- 既定のページ サイズは 20 です
- Microsoft Defender for Endpointを使用した [OData クエリの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)例を参照してください。

#### 1.5 プロパティ

参照: [1.3 デバイスウイルス対策正常性の詳細 API プロパティのエクスポート (JSON 応答)](https://learn.microsoft.com/ja-jp/defender-endpoint/api/device-health-api-methods-properties#13-export-device-antivirus-health-details-api-properties-json-response)

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。

#### 1.6 例

##### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/deviceavinfo
```

##### 応答の例

応答の例を次に示します。

```json
{

    @odata.context: "https://api.security.microsoft.com/api/$metadata#DeviceAvInfo",

"value": [{

            "id": "Sample Guid",

            "machineId": "Sample Machine Guid",

            "computerDnsName": "appblockstg1",

            "osKind": "windows",

            "osPlatform": "Windows10",

            "osVersion": "10.0.19044.1865",

            "avMode": "0",

            "avSignatureVersion": "1.371.1279.0",

            "avEngineVersion": "1.1.19428.0",

            "avPlatformVersion": "4.18.2206.108",

            "lastSeenTime": "2022-08-02T19:40:45Z",

            "quickScanResult": "Completed",

            "quickScanError": "",

            "quickScanTime": "2022-08-02T18:40:15.882Z",

            "fullScanResult": "",

            "fullScanError": "",

            "fullScanTime": null,

            "dataRefreshTimestamp": "2022-08-02T21:16:23Z",

            "avEngineUpdateTime": "2022-08-02T00:03:39Z",

            "avSignatureUpdateTime": "2022-08-02T00:03:39Z",

            "avPlatformUpdateTime": "2022-06-20T16:59:35Z",

            "avIsSignatureUpToDate": "True",

            "avIsEngineUpToDate": "True",

            "avIsPlatformUpToDate": "True",

            "avSignaturePublishTime": "2022-08-02T00:03:39Z",

            "rbacGroupName": "TVM1",

            "rbacGroupId": 4415

        },

        ...

     ]

}
```

### 2 正常性レポートのエクスポート (ファイル経由)

重要

このセクションの情報は、市販される前に大幅に変更される可能性があるリリース済み製品に関連しています。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

#### 2.1 API メソッドの説明

この API 応答には、デバイスごとのウイルス対策の正常性と状態のすべてのデータが含まれています。 次の一意の組み合わせごとにエントリを持つテーブルを返します。

- DeviceId
- デバイス名
- AV モード
- 最新の状態
- スキャン結果

##### 2.1.2 制限事項

- 最大ページ サイズは 200,000 です。
- この API のレート制限は、1 分あたり 30 呼び出しと 1 時間あたり 1000 呼び出しです。

#### 2.2 権限

この API を呼び出すには、次のいずれかのアクセス許可が必要です。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '"脅威と脆弱性の管理" の脆弱性情報を読み取る |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '"脅威と脆弱性の管理" の脆弱性情報を読み取る |

アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)。

#### 2.3 URL

```http
GET /api/machines/InfoGatheringExport
```

#### 2.4 パラメーター

- `sasValidHours`: ダウンロード URL が有効になる時間数 (最大 24 時間)。

#### 2.5 プロパティ

「 [1.4 デバイスウイルス対策の正常性の詳細 API プロパティをファイル経由でエクスポートする」](https://learn.microsoft.com/ja-jp/defender-endpoint/api/device-health-api-methods-properties#14-export-device-antivirus-health-details-api-properties-via-files)を参照してください。

#### 2.6 例

##### 2.6.1 要求の例

要求の例を次に示します。

```HTTP
GET https://api.security.windows.com/api/machines/InfoGatheringExport
```

##### 2.6.2 応答の例

応答の例を次に示します。

```json
{

   "@odata.context": "https://api.security.windows.com/api/$metadata#microsoft.windowsDefenderATP.api.ExportFilesResponse",

   "exportFiles": [

       "https://tvmexportexternalprdeus.blob.core.windows.net/temp-../2022-08-02/2201/InfoGatheringExport/json/OrgId=../_RbacGroupId=../part-00055-12fc2fcd-8f56-4e09-934f-e8efe7ce74a0.c000.json.gz?sv=2020-08-04&st=2022-08-02T22%3A47%3A11Z&se=2022-08-03T01%3A47%3A11Z&sr=b&sp=r&sig=..",

       "https://tvmexportexternalprdeus.blob.core.windows.net/temp-../2022-08-02/2201/InfoGatheringExport/json/OrgId=../_RbacGroupId=../part-00055-12fc2fcd-8f56-4e09-934f-e8efe7ce74a0.c000.json.gz?sv=2020-08-04&st=2022-08-02T22%3A47%3A11Z&se=2022-08-03T01%3A47%3A11Z&sr=b&sp=r&sig=.."

   ],

   "generatedTime": "2022-08-02T22:01:00Z"

}
```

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

パフォーマンス アナライザーを使用して収集した情報を使用して、パフォーマンスの問題をより適切に評価し、修復アクションを適用できます。 「[Microsoft Defender ウイルス対策のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/download-assessment-export-files"} -->
## 評価エクスポートファイルをダウンロード - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/download-assessment-export-files
- Service: defender-endpoint / reference
- Article date: 2026-11-19
- Summary: 評価エクスポート URL を取得し、非同期 blob コピーの状態を確認し、Microsoft Defender for Endpoint API から評価ファイルをダウンロードします。

評価エクスポートAPIを使ってダウンロードURLを取得し、その後Azure Blob Storageからファイルをダウンロードします。 各ファイルには評価スナップショットの一部が含まれています。 そのスナップショットで返されたすべてのファイルをダウンロードし、処理します。

非同期の Azure Blob Storage コピーによってエクスポートファイルが準備されると、コピーが完了する前にダウンロード URL が利用可能になることがあります。 ダウンロードする前に、コピー先の BLOB のコピー状態を確認してください。 自分でコピー作業を始める必要はありません。

### 始める前の準備

呼び出す評価方法について文書化されているライセンス要件、権限、パラメーター、レート制限を使用してください。 blobプロパティを確認しても、追加の評価データへのアクセスは得られません。

| Assessment | ファイルエクスポートリクエスト |
| --- | --- |
| [安全な構成](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-secure-config#2-export-secure-configuration-assessment-via-files) | `GET /api/machines/SecureConfigurationsAssessmentExport` |
| [ソフトウェアインベントリ](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-software-inventory#2-export-software-inventory-assessment-via-files) | `GET /api/machines/SoftwareInventoryExport` |
| [非製品コードソフトウェアインベントリ](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-non-cpe-software-inventory#2-export-non-product-code-software-inventory-assessment-via-files) | `GET /api/machines/SoftwareInventoryNonCpeExport` |
| [ソフトウェアの脆弱性](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-software-vulnerabilities#2-export-software-vulnerabilities-assessment-via-files) | `GET /api/machines/SoftwareVulnerabilitiesExport` |

### エクスポートURLをリクエストする

必要な評価のファイルエクスポートメソッドを呼び出してください。 例えば、ソフトウェア脆弱性エクスポートを要求します：

```http
GET https://api.security.microsoft.com/api/machines/SoftwareVulnerabilitiesExport
Authorization: Bearer <access-token>
```

レスポンスには、ダウンロードURLの `exportFiles` 配列と、スナップショットが生成された時期を示す `generatedTime` 値が含まれています。 ストレージアカウント名やファイルパスを構築せず、サービスが返す完全なURLを使用してください。

ダウンロード URL には共有アクセス署名(SAS)クエリパラメータが含まれています。 コピー状態の確認やファイルのダウンロード時も、これらのパラメータは変更せずに保ちましょう。 URLの有効性およびサポートされている `sasValidHours` パラメータについては、個別メソッドリファレンスを参照してください。

Important

ダウンロードURLを認証情報として扱ってください。 ログやスクリーンショット、共有された例などでSASトークンを公開しないでください。 各署名済みストレージURLを使ってそのBlobにアクセスしてください。Blob StorageにDefender APIのベアラートークンを送信しないでください。

### 各ファイルが準備完了かどうか確認

`exportFiles` 内の各 URL について、コンテンツをダウンロードせずに宛先 Blob のプロパティを取得するための `HEAD` リクエストを送信します。 以下のプレースホルダーを、API から返される SAS クエリ文字列を含む完全な URL に置き換えます。

```http
HEAD https://<storage-account>.blob.core.windows.net/<container>/<blob>?<sas-token>
```

`HEAD`応答が成功したら、`x-ms-copy-status`ヘッダーを確認してください。

| Value | Meaning | Action |
| --- | --- | --- |
| `pending` | コピーは現在進行中です。 | 待ってから、backoffと制限付きリトライ期間を付けて `HEAD` リクエストを繰り返します。 まだダウンロードしないでください。 |
| `success` | コピーが正常に完了しました。 | ファイルのダウンロードを進めてください。 |
| `failed` | コピー操作に失敗しました。 | ダウンロードしないでください。 詳細は`x-ms-copy-status-description`を確認し、失敗箇所を調査してください。 |
| `aborted` | コピーはキャンセルされました。 | ダウンロードしないでください。 次のエクスポートを依頼する前に調査してください。 |

`HEAD`への`200 OK`応答だけでは、非同期コピーが完了したとは限りません。 非同期でコピーされているブロブの場合は、`success` が `x-ms-copy-status` になるまで待ちます。

Copy Blob によって作成されていない場合や、コピー完了後に変更された場合、ヘッダーが存在しないことがあります。 欠如だけでは成功や失敗を示すものではありません。 非同期でコピーされたファイルを期待してもヘッダーが欠落しているか認識されていない場合は、そのファイルの処理を停止し、準備ができていると決めつけるのではなく調査してください。

Azure Storage は、Copy Blob 操作の開始時に `202 Accepted` を返すことがあります。 これはコピー要求を受け付けたことを示すものであり、完了を認めたわけではありません。 ここで使われた `HEAD` リクエストに対する期待される反応ではありません。 詳細については、「 [Blob のコピー](https://learn.microsoft.com/ja-jp/rest/api/storageservices/copy-blob) 」と「 [Blob プロパティの取得](https://learn.microsoft.com/ja-jp/rest/api/storageservices/get-blob-properties)」を参照してください。

### ファイルをダウンロードして処理します

コピーが成功したら、同じ完全なダウンロードURLに `GET` リクエストを送信してください。

```http
GET https://<storage-account>.blob.core.windows.net/<container>/<blob>?<sas-token>
```

1. ファイルをダウンロード済みとみなす前に、HTTP 転送が完了することを検証してください。 コピーが成功しても、後のネットワーク転送が成功する保証はありません。
2. GZIP ファイルを解凍し、その多行 JSON コンテンツを解析します。
3. エクスポート応答内のすべてのURLについて準備状況確認とダウンロードを繰り返してください。 すべてのファイルが正常にダウンロード・処理された後にのみスナップショットを完了とマークしてください。

### 再試行および有効期限切れのURLを処理する

保留中のコピーや一時的なリクエスト失敗にはバックオフ付きの制限付き再試行を使用します。 `Retry-After` が提供されている場合はそれに従ってください。 既存の blob のコピー状態をポーリングするために、エクスポート API を繰り返し呼び出さないでください。返された URL に対して `HEAD` を使用してください。

- ポーリング期限に達した時点でコピーがまだ保留中の場合は、ファイルを未完了として報告してください。 コピーが成功したかのようにダウンロードしないでください。
- HTTP リクエストが失敗した場合は、copy-status 値とは別にその失敗を処理してください。 エラー応答や応答本文が欠けている場合を、完成したファイルとして扱わないでください。
- ダウンロードが中断された場合は、そのURLが有効なうちにそのファイルを再試行してください。 不完全なローカルダウンロードは破棄または分離し、完全なファイルとして処理されないようにしてください。
- URLが期限切れの場合は、評価エクスポートAPIを通じて新しいURLをリクエストしてください(ただし、そのレート制限に従います)。 新しい応答は新しいスナップショットを記述できます。異なるスナップショットのファイルを静かに結合しないでください。
- 認証失敗の場合は、URLの有効期限を確認し、その完全なSASクエリ文字列を保持してください。 エラーを報告する際に無期限に再試行したり、トークンを公開したりしないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/export-assessment-server-side-filtering"} -->
## エクスポート評価APIでサーバーサイドフィルタリングを使用する(プレビュー) - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/export-assessment-server-side-filtering
- Service: defender-endpoint / reference
- Article date: 2026-11-02
- Summary: $filterクエリパラメーターを使用して、Microsoft Defender 脆弱性の管理 JSON エクスポート評価を絞り込みます。

Important

エクスポート評価APIを用いたサーバーサイドフィルタリングはプレビュー中です。 一部の情報は、リリース前に大幅に修正される可能性のあるプレリリース製品に関するものです。 Microsoft は、ここに記載されている情報に関して、明示または黙示を問わず、一切の保証を行いません。

サポートされている JSON エクスポートメソッドに `$filter` クエリパラメーターを追加し、返される前に対象となるエクスポートレコードを絞り込みます。 これにより、転送や処理するデータを削減できます。 既存の権限およびデバイスグループアクセスは引き続き適用されます。

### ライセンスとアクセス許可

- ライセンスは、エクスポートする評価額をカバーしなければなりません。 Microsoft Defender for Endpoint Plan 2 には、コアとなる脆弱性管理機能が含まれていますが、一部の評価では追加機能が必要です。 Defender for Endpoint Plan 1だけではこれらの脆弱性管理機能には不十分です。 プラン1のお客様は、適切なDefender 脆弱性の管理スタンドアロンサブスクリプションを利用できます。 脆弱性 [管理の前提条件とライセンス](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-prerequisites)を参照してください。
- 各メソッドごとに記載されている権限とレート制限を使用してください。 フィルタリングは追加データへのアクセスを許可しません。

Important

アクセス制御の境界として、 `$filter`ではなく認可を使用してください。 フィルタリングは追加のレコードへのアクセスを許可しません。

### サポートされているメソッド

以下の JSON レスポンス方式は、上記のライセンスおよび権限要件に従い、サーバーサイドのフィルタリングをサポートします。

| Method | HTTP 要求 |
| --- | --- |
| [エクスポートソフトウェア脆弱性評価](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-software-vulnerabilities) | `GET /api/machines/SoftwareVulnerabilitiesByMachine` |
| [Deltaエクスポートソフトウェア脆弱性評価](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-software-vulnerabilities) | `GET /api/machines/SoftwareVulnerabilityChangesByMachine` |
| [エクスポートソフトウェア在庫評価](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-software-inventory) | `GET /api/machines/SoftwareInventoryByMachine` |
| [エクスポートセキュア構成評価](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-secure-config) | `GET /api/machines/SecureConfigurationsAssessmentByMachine` |
| [輸出安全保障基準評価](https://learn.microsoft.com/ja-jp/defender-endpoint/api/export-security-baseline-assessment) | `GET /api/machines/BaselineComplianceAssessmentByMachine` |
| [非製品コードのソフトウェアインベントリをエクスポートする](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-non-cpe-software-inventory) | `GET /api/machines/SoftwareInventoryNoProductCodeByMachine` |
| [エクスポートハードウェアおよびファームウェア評価](https://learn.microsoft.com/ja-jp/defender-endpoint/api/export-firmware-hardware-assessment) | `GET /api/machines/HardwareFirmwareInventoryByMachine` |
| [エクスポートブラウザ拡張機能の評価](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-browser-extensions) | `GET /api/machines/BrowserExtensionsInventoryByMachine` |
| [輸出証明書評価](https://learn.microsoft.com/ja-jp/defender-endpoint/api/export-certificate-inventory-assessment) | `GET /api/machines/CertificateAssessmentByMachine` |

サーバーサイドフィルタリングは JSON 応答 API のみでサポートされています。

**ファイルエクスポートAPIはサポートされていません。**

### サーバー側フィルタリングとクライアント側処理の比較

サーバー側のフィルタリングでは、条件に一致するエクスポートレコードのみが返されます。 ソート、グループ化、結合、カウント、集計、プロパティの追加は行いません。 レコードを取得した後、アプリケーション内でこれらの操作を実行してください。

| Task | サーバー側の行フィルタリング(`$filter`) | クライアント側処理 |
| --- | --- | --- |
| 条件に合わないレコードを削除する | Yes | はい、採取後に |
| JSON エクスポートで転送されるレコードを減らす | Yes | No |
| レコードの並べ替え | No | Yes |
| レコードのグループ化、カウント、または集計 | No | Yes |
| レコードを他のデータと結合する | No | Yes |
| ダウンロード済みエクスポートファイル内の行をフィルタリングする | No | Yes |

### 構文

```http
GET https://api.security.microsoft.com/api/machines/SoftwareVulnerabilitiesByMachine?$filter=osPlatform eq 'Windows11' and cvssScore ge 7
```

各比較は次のようになる `<property> <operator> <constant>`。 比較を `and` または `or`と組み合わせ、括弧を使ってグループ化を制御します。 演算子は小文字で書きます。

| Operator | Meaning | 比較カテゴリ |
| --- | --- | --- |
| `eq`、`ne` | 等しい、等しいわけではない | 文字列、数値、ブール値、日付、null |
| `gt`、`ge`、`lt`、`le` | 大きい、大きい、等しい、小さい、小さい、以下または等しい | 番号、日付、または文字列の順序付け |
| `in` | デバイスグループを選択してください | 特別な `rbacGroups` 式のみ |

文字列順序付けは順序付きで大文字・小文字を区別せず、数値や意味別バージョンの順序付けではありません。 例えば、ソフトウェアのバージョンが新しいかどうかを判別するために文字列順序比較は使わないでください。 ブール値には `eq` と `ne` を使用してください。テキストによるブール順序に頼らないでください。

| Value | 推奨される形式 | Example |
| --- | --- | --- |
| String | シングルクォート | `softwareName eq 'chrome'` |
| Number | 引用符のない有限数 | `cvssScore ge 7` |
| ブール値 | 引用なしの `true` または `false` | `securityUpdateAvailable eq true` |
| Date | 引用されたISO-8601 UTCタイムスタンプ;引用済みの日付のみの値も受け付けます | `lastSeenTimestamp ge '2026-10-01T00:00:00Z'` |
| Null | 引用なし `null` | `lastSeenTimestamp ne null` |

- プロパティ名や通常の文字列比較は大文字・文字を区別しません。
- `osPlatform`には`Windows11`などの実際の応答値を使用してください。
- 文字列内の単一引用符を二重にして脱出するには、例えば `'O''Brien'`。
- 通常のプロパティの複数の値にマッチするには、`(osPlatform eq 'Windows11' or osPlatform eq 'Windows10')` などの`or`を使用します。
- `cvssScore ge 7`のような固定価値の物件を比較します。 `firstSeenTimestamp lt lastSeenTimestamp`のような2つの物件を比較することはできません。
- `contains(softwareName,'chrome')`や`startswith(softwareName,'ch')`のような機能は使えません。 代わりにサポートされている比較( `softwareName eq 'chrome'` )を使用してください。
- `not` を使って条件を無効化したり、`any`/`all` を使ってリスト内の項目を検索することはできません。
- リクエストを送信する際にフィルター式をURLエンコードします。 本記事の例は読みやすさのために符号化なしで示しています。
- 有効な数値と日付リテラルを使用してください。 すべてのタイプミスや値が `400 Bad Request`で拒否されるわけではありません。

### クエリパラメータとページ設定

| Parameter | スコープとガイダンス |
| --- | --- |
| `pageSize` | 上記の JSON メソッドで利用可能です。 デフォルトは50,000です。最大値は200,000です。 ページ付き取得に使ってください。 選択的フィルターは、要求されたページサイズよりも少ないレコードを生成することがあります。 |
| `$top` | 限定的な返答を求めます。 完全なエクスポートが必要な場合は `pageSize` リンクと継続リンクを優先してください。完全なページ設定の代わりに `$top` を使わないでください。 個別メソッドのパブリックページング契約については、参考文献を参照してください。 |
| `sinceTime` | デルタ脆弱性メソッドでのみ使用されます。 初回のデルタリクエストには、過去14日以内のUTCタイムスタンプが必要です。 |
| `$skiptoken` | サービスが提供する不透明な継続カーソル。 自分で組み立てるよりも、返品された `@odata.nextLink` に従う方がいいでしょう。 |

完全なページ付きJSONエクスポートの場合:

1. 最初のリクエストには `pageSize` とフィルターを付けて送ってください。
2. `@odata.nextLink`が存在する場合は、選択条件を変更しずにそのURLをたどってください。
3. `@odata.nextLink`がなくなるまで続けてください。

返された `@odata.nextLink` には、エクスポートを続行するために必要なクエリパラメータ(フィルターや該当する `sinceTime`が含まれます)。 そのURLを再構成するのではなく、そのままたどってください。

### タイムアウトと部分ページ

#### サーバー側スキャンの制限

このサービスは、各リクエストに対応するレコードを見つけるために **100秒の検索予算** を使用します。 さらにデータが残っている場合は、これまでに見つかった一致を `@odata.nextLink` とともに返すことができます。 そのリンクをたどって、結果の取得を続けてください。

全体のリクエストには100秒以上かかることがあります。 すべてのリクエストが100秒以内に完了するとは思わないでくださいし、その数字をクライアントのタイムアウト設定に直接コピーしてください。 クライアントのタイムアウトを設定する際は、完全なレスポンスを受信するまで追加の時間を確保してください。

完全な `200 OK` JSON レスポンスは、 `pageSize` 未満のレコードや空の `value` 配列だけを含めることができますが、 `@odata.nextLink` を含めてしまいます。 これは失敗したリクエストではなく、成功したページです。

| 受け取るもの | 何をすべきか |
| --- | --- |
| 空のページを含む `@odata.nextLink`で JSON を正常に完了する | 完了したページを処理し、次のリンクをたどってください。 短い、または空っぽだからといって、同じページを最初からやり直さないでください。 |
| 成功する JSON を完了する `@odata.nextLink` | この要請に関する追加のページはありません。 `$top`で要求された結果は、完全な輸出とみなしてはならない。 |
| リクエストのタイムアウト、切断、または不完全な応答本文 | そのページを失敗として扱います。 部分的な回答から保存された継続の位置を進めないでください。 |

#### リクエストが実際にタイムアウトした場合

- 一時的な失敗の場合は、同じ **失敗したページURL** を同じフィルター、該当する `sinceTime`、および継続トークンで再試行してください。 意図的な回復判断でない限り、先進したりエクスポートを最初からやり直したりしないでください。
- バウンドリトライを使い、バックオフやオナー `Retry-After` が提供されている場合は使いましょう。 メソッドのレート制限に従ってください。 検証や権限エラーをタイムアウトのように繰り返し試行しないでください。
- チェックポイントを進めるべきは、ページが完了し確認された後だけです。 ページが終了する前にレコードを処理できる場合は、ロールバックまたは重複セーフ処理を使用してください。リトライで再再生される可能性があります。
- アプリケーションのタイムアウト制限内で完全な応答を受け取るまでの十分な時間を確保してください。 再試行では、評価が変更された場合、異なるデータが返されることがあります。

#### 繰り返し発生する長期実行リクエストを削減する

デバイスグループ選択 `rbacGroups in (...)` リクエストに含まれるグループを制限します。 これは、 `cvssScore`などのプロパティによる個別のレコードのフィルタリングとは別物です。 必要なグループだけを選択すると、検索するデータ量が減ります。

`pageSize`を小さくすれば応答サイズは小さくなりますが、必ずしもフィルタリングされたリクエストが速くなるわけではありません。 繰り返し最初のページをリクエストするのではなく、続編リンクをたどってください。

### デバイスグループでフィルタリングする

`rbacGroups in ('Group A','Group B')`を使用して、リクエストに含めるデバイスグループを選択します。 これは各レコードのプロパティを比較するのではなく、グループを選択します。 `and`などのレコード条件と組み合わせて`rbacGroups in ('Group A') and cvssScore ge 7`しましょう。

`rbacGroups`がない場合、リクエストはリクエスト済みグループリストに絞られず、既存の認可によって利用可能なグループが決定されます。 グループ名を入力してもアクセス権は得られません。

- この条項は任意です。 最大でも1つの `rbacGroups` 句を使用し、その `in` リスト内の要求された名前をすべて結合します。
- `and`を通じて条項に参加してください。 括弧内のグループ外の`or`を含め、いかなる`or`式の下にも表示されてはなりません。
- 読みやすさのために `rbacGroups` を優先することは推奨されますが、必須ではありません。
- グループ名の照合は大文字・文字を区別しません。 通常のフィールド名のケーシングや節間隔は柔軟です。
- `rbacGroupName` また `rbacGroupId` 行ごとのフィルタープロパティとしてはサポートされていません。

以下の例は、リクエストがそれ以外の場合に認証と認可を通過することを前提としています。

| Filter | Result |
| --- | --- |
| `rbacGroups in ('Group A','Group B') and (osPlatform eq 'Windows11' or osPlatform eq 'Windows10')` | 有効 |
| `osPlatform eq 'Linux' and rbacGroups in ('Group A')` | 有効 |
| `rbacGroupName eq 'Group A'` | `400 Bad Request` |
| `rbacGroupId eq 1` | `400 Bad Request` |
| `rbacGroups in ('Group A') or osPlatform eq 'Linux'` | `400 Bad Request` |
| `(rbacGroups in ('Group A') and osPlatform eq 'Linux') or cvssScore ge 7` | `400 Bad Request` |
| `rbacGroups in ('Group A') and rbacGroups in ('Group B')` | `400 Bad Request`。 名前を組み合わせて `rbacGroups in ('Group A','Group B')`。 |

### CVE公開日でフィルタリング

`cvePublishedDate`を使用して、CVEの公開日でフルおよびデルタ脆弱性エクスポートをフィルタリングします。

このプロパティはフィルタリングのみで利用可能で、回答には含まれていません。 これは、脆弱性がデバイス上で初めて発見された時点やデルタイベントの発生時ではなく、CVEが公開された時点を表しています。

```http
GET https://api.security.microsoft.com/api/machines/SoftwareVulnerabilitiesByMachine?$filter=cvePublishedDate ge '2026-10-01T00:00:00Z' and cvssScore ge 7
```

引用済みのISO-8601タイムスタンプを使用し、できればUTCと `Z`を併用してください。 同じ瞬間を表すタイムスタンプは、タイムゾーンのオフセットが異なっても同等に比較されます。

利用できない公開日は、 `cvePublishedDate ge '2026-10-01'` のような日付範囲条件と一致しません。 `cvePublishedDate eq null`を使用して、利用可能な公開日のないレコードを選択します。

`cvePublishedDate` フィルタリングはフルおよびデルタ脆弱性エクスポートにのみサポートされています。

### 欠落した値、未知の名前、複雑なプロパティ

エクスポートレコードの実際のプロパティ名を使用してください。 フィルタリングは以下の表に記載されている名前に限定されません。 名前が不明または誤記されている場合は、欠落物件として扱われ、必ずしも `400 Bad Request`が返ってくるわけではありません。 物件名を注意深く確認し、空洞や予期せぬ範囲に広がった結果を避けるようにしてください。

値が欠落または null の場合:

| Comparison | その比較の結果 |
| --- | --- |
| `eq` 非ゼロ定数 | `false` |
| `ne` 非ゼロ定数 | `true` |
| `eq null` | `true` |
| `ne null` | `false` |
| `gt`、 `ge`、 `lt`、または `le` | `false` |

これらの結果は他の条件や承認を無視するものではありません。

**フィルタリングは配列(リスト)やオブジェクトの内部を探すことはありません。** 例えば、 `softwareName eq 'chrome'`で絞り込むことはできますが、 `diskPaths` リストに特定のファイルパスが含まれているかどうかでレコードを絞り込むことはできません。

**これらのプロパティでは、個別のアイテムや入れ子されたフィールドをフィルタリングすることはできません。**

- 脆弱性とソフトウェアインベントリ: `diskPaths` および `registryPaths`
- ソフトウェアインベントリ: `softwareTags`
- セキュアな構成: `context`
- セキュリティベースライン: `recommendedValue`、 `currentValue`、 `source`、および `rawValue`
- ブラウザ拡張機能: `permissions`

配列やオブジェクトはスカラー比較では null として扱われます。 例えば、 `diskPaths eq null` はリストが空かどうかを教えてくれません。

ハードウェア/ファームウェア `additionalFields` や証明書 `issuedTo`、 `issuedBy`、 `keyUsage`、 `extendedKeyUsage`のように、JSON のようなテキストを 1 つの文字列として格納するプロパティもあります。 文字列全体を比較することはできますが、その中の入れ子された値をフィルタリングすることはできません。

### 方法別フィルタ可能なプロパティ

**サポートされている JSON エクスポートの場合、返されるレコードのトップレベルのスカラープロパティ(表に記載されている名前だけでなく)でフィルタリングできます。**

例外および条件は以下の通りです:

- 配列要素やオブジェクトの子はスカラー行フィルターでサポートされていません。
- デバイスグループについては、`rbacGroupName`や`rbacGroupId`での行ごとの比較ではなく、`rbacGroups in (...)`を使用してください。

表には、フィルター可能なプロパティとその比較カテゴリが一覧表示されます。 値が欠落したり null になったりすることがありますが、フィルタリングによって返されるプロパティは変わりません。 日付はレスポンス内で文字列として表現できます。 フルおよびデルタ脆弱性エクスポートは、 `cvePublishedDate` をフィルターのみのプロパティとしてサポートします。

`rbacGroups` は別個のグループスコープであり、通常の行プロパティとしてカウントまたは繰り返されません。

#### ソフトウェア脆弱性(JSON応答)

| 比較カテゴリ | プロパティ |
| --- | --- |
| String | `id`、 `deviceId`、 `deviceName`、 `osPlatform`、 `osVersion`、 `osArchitecture`、 `softwareVendor`、 `softwareName`、 `softwareVersion`、 `cveId`、 `vulnerabilitySeverityLevel`、 `exploitabilityLevel`、 `recommendationReference`、 `recommendedSecurityUpdate`、 `recommendedSecurityUpdateId`、 `recommendedSecurityUpdateUrl`、 `cveBatchUrl`、 `cveBatchTitle`、 `cveMitigationStatus` |
| Number | `cvssScore` |
| ブール値 | `isOnboarded`、`securityUpdateAvailable` |
| Date | `firstSeenTimestamp`、`lastSeenTimestamp` |
| 日付(フィルターのみ) | `cvePublishedDate` |

公開日フィルタリングおよび欠落日時の動作については、「 CVE公開日によるフィルター」を参照してください。

#### Delta エクスポートソフトウェアの脆弱性(JSON 回答)

ステータスでデルタイベントを選択するには、 `New`、 `Updated`、または `Fixed`(例: `status eq 'New'`)を使用します。

| 比較カテゴリ | プロパティ |
| --- | --- |
| String | `id`、 `deviceId`、 `deviceName`、 `osPlatform`、 `osVersion`、 `osArchitecture`、 `softwareVendor`、 `softwareName`、 `softwareVersion`、 `cveId`、 `vulnerabilitySeverityLevel`、 `exploitabilityLevel`、 `recommendationReference`、 `recommendedSecurityUpdate`、 `recommendedSecurityUpdateId`、 `recommendedSecurityUpdateUrl`、 `status` |
| Number | `cvssScore` |
| ブール値 | `isOnboarded`、`securityUpdateAvailable` |
| Date | `eventTimestamp`、`firstSeenTimestamp`、`lastSeenTimestamp` |
| 日付(フィルターのみ) | `cvePublishedDate` |

#### ソフトウェアインベントリ(JSON応答)

| 比較カテゴリ | プロパティ |
| --- | --- |
| String | `deviceId`､`deviceName`、`osPlatform`、`softwareVendor`、`softwareName`、`softwareVersion`、`endOfSupportStatus` |
| Number | `numberOfWeaknesses` |
| ブール値 | `isOnboarded` |
| Date | `endOfSupportDate`、`softwareFirstSeenTimestamp`、`softwareLastSeenTimestamp` |

#### セキュア構成(JSONレスポンス)

| 比較カテゴリ | プロパティ |
| --- | --- |
| String | `configurationCategory`、 `configurationId`、 `configurationName`、 `configurationSubcategory`、 `deviceId`、 `deviceName`、 `osPlatform`、 `osVersion`、 `recommendationReference` |
| Number | `configurationImpact` |
| ブール値 | `isApplicable`、`isCompliant`、`isExpectedUserImpact` |
| Date | `timestamp` |

#### セキュリティベースライン(JSONレスポンス)

| 比較カテゴリ | プロパティ |
| --- | --- |
| String | `id`、 `configurationId`、 `deviceId`、 `deviceName`、 `osPlatform`、 `osVersion`、 `profileId`、 `complianceEvaluationDetails`、 `assessmentMethod`、 `complianceCalculationTimeOffset`、 `dataCollectionTimeOffset` |
| ブール値 | `isApplicable`、`isCompliant`、`isExempt` |

非適合の基準評価を選択するには、 `isCompliant eq false`を使用します。 引用された形式 `isCompliant eq 'false'`も受け入れられています。

`complianceCalculationTimeOffset`と`dataCollectionTimeOffset`を日付ではなくテキストとして比較してください。

`profileId` を使用してベースラインプロファイルで絞り込みます。

#### 非製品コードソフトウェアインベントリ(JSON応答)

| 比較カテゴリ | プロパティ |
| --- | --- |
| String | `deviceId`､`deviceName`、`osPlatform`、`softwareVendor`、`softwareName`、`softwareVersion`、`registryPath` |
| Date | `softwareLastSeenTimestamp` |

`registryPath` このメソッドではスカラーリングで構成されており、脆弱性やソフトウェアインベントリ法の `registryPaths` 配列とは異なります。

#### ハードウェアおよびファームウェア評価(JSON応答)

| 比較カテゴリ | プロパティ |
| --- | --- |
| String | `deviceId`､`deviceName`、`componentType`、`manufacturer`、`componentName`、`componentVersion`、`additionalFields` |

#### ブラウザ拡張機能の評価(JSON応答)

| 比較カテゴリ | プロパティ |
| --- | --- |
| String | `deviceId`、 `deviceName`、 `browserName`、 `extensionId`、 `extensionName`、 `extensionDescription`、 `extensionVersion`、 `extensionRisk`、 `extensionVendor` |
| ブール値 | `isActivated` |
| Date | `installationTime` |

#### 証明書評価(JSON応答)

| 比較カテゴリ | プロパティ |
| --- | --- |
| String | `deviceId`、`deviceName`、`thumbprint`、`path`、`signatureAlgorithm`、`friendlyName`、`subjectType`、`serialNumber`、`issuedTo`、`issuedBy`、`keyUsage`、`extendedKeyUsage` |
| Number | `keySize` |
| Date | `expirationDate`、`issueDate` |

### Examples

フィルター式は読みやすさのために未エンコードで表示されます。 日付は一例です。 デルタリクエストを実行するときは、 `sinceTime` を過去14日以内のUTCタイムスタンプに置き換えてください。古い例の日付は最終的にその期間外にあってしまいます。

セキュリティアップデートによる高重大度の脆弱性、1つのデバイスグループでの発生:

```http
GET https://api.security.microsoft.com/api/machines/SoftwareVulnerabilitiesByMachine?pageSize=50000&$filter=rbacGroups in ('Finance') and cvssScore ge 7 and securityUpdateAvailable eq true
```

最近のデルタウィンドウにおける新たな重大脆弱性イベント:

```http
GET https://api.security.microsoft.com/api/machines/SoftwareVulnerabilityChangesByMachine?sinceTime=2026-10-19T00:00:00Z&pageSize=50000&$filter=status eq 'New' and vulnerabilitySeverityLevel eq 'Critical'
```

これは選択されたイベントストリームであり、完全な同期フィードではありません。

サポート終了に達したソフトウェアバージョン:

```http
GET https://api.security.microsoft.com/api/machines/SoftwareInventoryByMachine?$filter=endOfSupportStatus eq 'EOS Version'
```

影響が少なくとも7の該当し非準拠構成:

```http
GET https://api.security.microsoft.com/api/machines/SecureConfigurationsAssessmentByMachine?$filter=rbacGroups in ('Group A') and isApplicable eq true and isCompliant eq false and configurationImpact ge 7
```

Windows 11 における該当し、非準拠のベースライン構成:

```http
GET https://api.security.microsoft.com/api/machines/BaselineComplianceAssessmentByMachine?$filter=rbacGroups in ('Group A') and osPlatform eq 'Windows11' and isApplicable eq true and isCompliant eq false
```

高リスク分類のアクティブなブラウザ拡張機能:

```http
GET https://api.security.microsoft.com/api/machines/BrowserExtensionsInventoryByMachine?$filter=isActivated eq true and extensionRisk eq 'High'
```

例示的なカットオフより前に有効期限が切れる証明書:

```http
GET https://api.security.microsoft.com/api/machines/CertificateAssessmentByMachine?$filter=expirationDate lt '2026-11-01T00:00:00Z'
```

### デルタ統合と調整

フィルターされたデルタは、以前ダウンロードしたレコードの更新がフィルターに一致しない場合に省略されることがあります。

例えば、スコア8のレコードを `cvssScore ge 7`でダウンロードします。 後のデルタ更新でスコアが5の場合、フィルターはその更新を除外します。 ローカルコピーには、変更が届いていなかったため、旧スコアの8点が表示される場合があります。

`status eq 'New'`のようなフィルターは、更新や修正も除外します。

エクスポートを使ってローカルコピーを最新の状態に保つ場合:

- 行プロパティフィルターなしで完全なエクスポートとそのデルタ更新を取得し、その後レポートフィルターをローカルに適用します。 同じ認可されたデバイスグループスコープを保持してください。
- フルエクスポートから定期的に、フィルター条件が変更されたときに更新してください。 APIレポートを変更する [デルタ参照](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-software-vulnerabilities) を参照してください。

### 制限事項

- 行フィルタリングは、上記に挙げた JSON 応答 API ではサポートされており、ファイルエクスポート API には対応していません。
- トップレベルのスカラープロパティまたはフィルターのみの `cvePublishedDate` プロパティをフィルターします。 オブジェクト内の配列やフィールド内のアイテムを検索することはできません。
- 各プロパティを他のプロパティではなく、固定値と比較してください。 `contains(softwareName,'chrome')`や`firstSeenTimestamp lt lastSeenTimestamp`のような表現はサポートされていません。 サポートされている比較については構 文 を参照してください。
- フィルタリングはフィールドテーブルに限定されていません。 返されるトップレベルのスカラープロパティは、 `rbacGroupName` と `rbacGroupId`を除きフィルタリングできます。デバイスグループ選択には `rbacGroups` を使用します。 不明または利用不可のプロパティは、必ずしもエラーを返すのではなく、欠落または空として扱われます。
- 文字列の順序付けは数値的または意味的バージョンの順序ではなく語彙的です。
- フィルタリングは、応答プロパティを並べ替え、グループ化、結合、カウント、集計、または追加することはありません。
- ページが空になっても続きリンクを追いましょう。 ページ間でフィルター条件を変更しないでください。 部分ページおよび失敗したリクエストについては、「 タイムアウトおよび部分ページ」を参照してください。
- デルタフィルターは、もはや一致しないレコードの更新を非表示にし、ローカルコピーに古いレコードを残すことがあります。 Delta 統合と照合の例を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/export-certificate-inventory-assessment"} -->
## デバイスごとの証明書評価方法とプロパティ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/export-certificate-inventory-assessment
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: "Microsoft Defender 脆弱性の管理" データをプルする証明書 API に関する情報を提供します。 さまざまな種類のデータを取得するためのさまざまな API 呼び出しがあります。 一般に、各 API 呼び出しには、organization内のデバイスに必要なデータが含まれています。

さまざまな種類のデータを取得するためのさまざまな API 呼び出しがあります。 一般に、各 API 呼び出しには、organization内のデバイスに必要なデータが含まれています。 特に明記されていない限り、一覧表示されているすべてのエクスポート セキュリティ ベースライン評価方法は ***、完全なエクスポート*** と ***デバイス別*** ( ***デバイス別***とも呼ばれます) です。

データは、次の 2 つの方法で取得できます。

- **Json**API は、organization内のすべてのデータを JSON 応答としてプルします。 この方法は、 *100 K 未満のデバイスを持つ小規模な組織*に最適です。 応答はページ分割されるため、応答の@odata.nextLink フィールドを使用して、次の結果をフェッチできます。
- **Files** この API ソリューションを使用すると、大量のデータをより迅速かつ確実にプルできます。 そのため、100 K を超えるデバイスを持つ大規模な組織におすすめです。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 Azure Storage から次のようにデータをダウンロードできます。

    - すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。
    - ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。

"*JSON 応答* または *ファイル経由*" を使用して収集されるデータは、現在の状態の現在のスナップショットです。 履歴データは含まれません。 履歴データを収集するには、お客様が独自のデータ ストレージにデータを保存する必要があります。

### 1. 証明書評価のエクスポート (JSON 応答)

#### 1.1 API メソッドの説明

デバイスごとに、すべてのデバイスのすべての証明書評価を返します。 DeviceId、拇印、および Path の一意の組み合わせごとに、個別のエントリを持つテーブルが返されます。

##### 1.1.1 制限事項

- 最大ページ サイズは 200,000 です。
- この API のレート制限は、1 分あたり 30 呼び出しと 1 時間あたり 1000 呼び出しです。

#### 1.2 アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可を選択する方法の詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

#### 1.3 URL

```http
GET /api/machines/certificateAssessmentByMachine
```

#### 1.4 パラメーター

- pageSize (既定値 = 50,000): 応答の結果の数。
- $top: 返す結果の数 ( @odata.nextLink は返されないため、すべてのデータをプルしません)。

#### 1.5 プロパティ (JSON 応答)

- 各レコードは約 1 KB のデータです。 正しい pageSize パラメーターを選択するときは、これを考慮する必要があります。
- 応答で追加の列が返される場合があります。 これらの列は一時的なもので、削除される可能性があります。 ドキュメント化された列のみを使用します。

次の表で定義されているプロパティは、プロパティ ID でアルファベット順に一覧表示されます。 この API を実行する場合、結果の出力は必ずしもこのテーブルにリストされているのと同じ順序で返されるとは限りません。

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| DeviceId | 文字列 | サービス内のデバイスの一意の識別子。 |
| DeviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 |
| Thumbprint | ブール値 | 証明書の一意の識別子。 |
| Path | 文字列 | 証明書の場所。 |
| SignatureAlgorithm | 文字列 | 使用されるハッシュ アルゴリズムと暗号化アルゴリズム。 |
| KeySize | 文字列 | 署名アルゴリズムで使用されるキーのサイズ。 |
| ExpirationDate | 文字列 | 証明書が無効になった日付と時刻。 |
| IssueDate | 文字列 | 証明書が有効になった最も早い日時。 |
| SubjectType | 文字列 | 証明書の所有者が CA またはエンド エンティティであるかどうかを示します。 |
| シリアル番号 | 文字列 | 証明機関のシステム内の証明書の一意の識別子。 |
| IssuedTo | オブジェクト | 証明書が属するエンティティ。には、デバイス、個人、またはorganizationがあります。 |
| IssuedBy | オブジェクト | 情報を検証し、証明書に署名したエンティティ。 |
| KeyUsage | 文字列 | 証明書の公開キーの有効な暗号化の使用。 |
| ExtendedKeyUsage | 文字列 | 証明書のその他の有効な用途。 |
| RbacGroupId | 文字列 | ロールベースのアクセス制御 (RBAC) グループ ID。 |
| RbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 このデバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" になります。organizationに RBAC グループが含まれていない場合、値は "None" になります。 |

### 1.6 例

#### 1.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/CertificateAssessmentByMachine
```

#### 1.6.2 応答の例

```json

  {
     "@odata.context":"https://127.0.0.1/api/$metadata#Collection(microsoft.windowsDefenderATP.api.AssetCertificateAssessment)",
      "value":[
        {
        "deviceId":"49126b9e4a5473b5229c73799e9e55c48668101b",
        "deviceName":"testmachine5",
        "thumbprint":"AA11BB22CC33DD44EE55FF66AA77BB88CC99DD00",
        "path":"LocalMachine\\TestSignRoot\\AA11BB22CC33DD44EE55FF66AA77BB88CC99DD00",
        "signatureAlgorithm":"sha384ECDSA",
        "keyLength":0,"notAfter":"0001-01-01T00:00:00Z",
        "notBefore":"0001-01-01T00:00:00Z",
        "subjectType":"CA",
        "serialNumber":"6086A185EAFA2B9943B4671603F40323",
        "subjectObject":null,
        "issuerObject":null,
        "keyUsageArray":null,
        "extendedKeyUsageArray":null,
        "isSelfSigned":false,
        "rbacGroupId":4226,
        "rbacGroupName":"testO6343398Gq31"}],
        "@odata.nextLink":"https://127.0.0.1/api/machines/CertificateAssessmentByMachine?pagesize=1&$skiptoken=eyJFeHBvcnREZWZpbml0aW9uIjp7IlRpbWVQYXRoIjoiMjAyMi0wMy0yMS8wNTAxLyJ9LCJFeHBvcnRGaWxlSW5kZXgiOjAsIkxpbmVTdG9wcGVkQXQiOjF9"
  }
```

### 2. 証明書評価のエクスポート (ファイル経由)

#### 2.1 API メソッドの説明

デバイスごとに、すべてのデバイスのすべての証明書評価を返します。 DeviceId、拇印、および Path の一意の組み合わせごとに、個別のエントリを持つテーブルが返されます。

##### 2.1.1 制限事項

- この API のレート制限は、1 分あたり 5 回の呼び出しと 1 時間あたり 20 回の呼び出しです。

#### 2.2 権限

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

#### 2.3 URL

```http
GET /api/machines/certificateAssessmentExport
```

#### 2.4 パラメーター

- sasValidHours: ダウンロード URL が有効になる時間数 (最大 24 時間)。

#### 2.5 プロパティ (JSON 応答)

- ファイルは、複数行の JSON 形式の gzip 圧縮されています。
- ダウンロード URL は 3 時間のみ有効です。それ以外の場合は、 パラメーターを使用できます。
- ダウンロード速度を最大化するには、データが存在するのと同じAzureリージョンからデータをダウンロードしていることを確認します。
- 各レコードは約 1 KB のデータです。 これは、自分に合った pageSize パラメーターを選択するときに考慮する必要があります。
- 応答で追加の列が返される場合があります。 これらの列は一時的なもので、削除される可能性があります。 ドキュメント化された列のみを使用します。

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| ファイルをエクスポートする | String[array] | 組織の現在のスナップショットを保持しているファイルのダウンロード URL のリスト。 |
| GeneratedTime | DateTime | エクスポートが生成された時刻。 |

### 2.6 例

#### 2.6.1 要求の例

```http
GET https://api.security.contoso.com/api/machines/certificateAssessmentExport
```

#### 2.6.2 応答の例

```json
    {
        "@odata.context":"https://127.0.0.1/api/$metadata#microsoft.windowsDefenderATP.api.ExportFilesResponse",
        "exportFiles":["https://tvmexportexternalstgeus.blob.core.windows.net/temp-5c080622-f613-42bb-9fee-e17ccdff90d3/2022-03-20/1318/CertificateAssessmentExport/json/OrgId=47d41a0c-188d-46d3-bbea-a93dbc0bfcaa/_RbacGroupId=4226/part-00000-65a62a9d-7a01-4d78-bbdb-6d3e07b34cc9.c000.json.gz?sv=2020-02-10&st=2022-03-20T13%3A35%3A37Z&se=2022-03-20T16%3A35%3A37Z&sr=b&sp=r&sig=IMmwTOYmGvU0ei5AHLNAxnFCmZkE2jvBHzRmuAu9xaA%3D","https://tvmexportexternalstgeus.blob.core.windows.net/temp-5c080622-f613-42bb-9fee-e17ccdff90d3/2022-03-20/1318/CertificateAssessmentExport/json/OrgId=47d41a0c-188d-46d3-bbea-a93dbc0bfcaa/_RbacGroupId=4414/part-00000-65a62a9d-7a01-4d78-bbdb-6d3e07b34cc9.c000.json.gz?sv=2020-02-10&st=2022-03-20T13%3A35%3A37Z&se=2022-03-20T16%3A35%3A37Z&sr=b&sp=r&sig=2r0y74WZsATa0DjQTwfBxNqL5vN2Wl0AZKHMNrxuJ30%3D","https://tvmexportexternalstgeus.blob.core.windows.net/temp-5c080622-f613-42bb-9fee-e17ccdff90d3/2022-03-20/1318/CertificateAssessmentExport/json/OrgId=47d41a0c-188d-46d3-bbea-a93dbc0bfcaa/_RbacGroupId=75/part-00000-65a62a9d-7a01-4d78-bbdb-6d3e07b34cc9.c000.json.gz?sv=2020-02-10&st=2022-03-20T13%3A35%3A37Z&se=2022-03-20T16%3A35%3A37Z&sr=b&sp=r&sig=uVdY4%2BBpMdPMwaD3G0RJTZkS4R9J8oN8I3tu%2FOcG35c%3D"],
        "generatedTime":"2022-03-20T13:18:00Z"
   }
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/export-firmware-hardware-assessment"} -->
## デバイスごとのハードウェアとファームウェアの評価方法とプロパティ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/export-firmware-hardware-assessment
- Service: defender-endpoint / reference
- Article date: 2025-01-22
- Summary: "Microsoft Defender 脆弱性の管理" データをプルするファームウェア API とハードウェア API に関する情報を提供します。 さまざまな種類のデータを取得するためのさまざまな API 呼び出しがあります。 一般に、各 API 呼び出しには、organization内のデバイスに必要なデータが含まれています。

>
> Microsoft Defender 脆弱性の管理を体験するには [Microsoft Defender 脆弱性の管理パブリック プレビュー試用版](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/get-defender-vulnerability-management)にサインアップする方法について説明します。

さまざまな種類のデータを取得するためのさまざまな API 呼び出しがあります。 一般に、各 API 呼び出しには、organization内のデバイスに必要なデータが含まれています。

- **JSON 応答**API は、organization内のすべてのデータを JSON 応答としてプルします。 この方法は、 *100 K 未満のデバイスを持つ小規模な組織*に最適です。 応答はページ分割されるため、応答の@odata.nextLink フィールドを使用して、次の結果をフェッチできます。
- **ファイル経由** この API ソリューションを使用すると、大量のデータをより迅速かつ確実にプルできます。 そのため、100 K を超えるデバイスを持つ大規模な組織におすすめです。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 Azure Storage から次のようにデータをダウンロードできます。

    - すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。
    - ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。

"*JSON 応答* または *ファイル経由*" を使用して収集されるデータは、現在の状態の現在のスナップショットです。 履歴データは含まれません。 履歴データを収集するには、お客様が独自のデータ ストレージにデータを保存する必要があります。

注:

特に明記されていない限り、一覧に記載されているすべてのエクスポート ハードウェアとファームウェアの評価方法は ***、完全なエクスポート*** と ***デバイス別*** ( ***デバイス別***とも呼ばれます) です。

### 1. ハードウェアとファームウェアの評価をエクスポートする (JSON 応答)

#### 1.1 API メソッドの説明

デバイスごとに、すべてのデバイスのすべてのハードウェアとファームウェアの評価を返します。 deviceId と componentType の一意の組み合わせごとに、個別のエントリを持つテーブルが返されます。

##### 1.1.1 制限事項

- 最大ページ サイズは 200,000 です。
- この API のレート制限は、1 分あたり 30 呼び出しと 1 時間あたり 1000 呼び出しです。

#### 1.2 アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

#### 1.3 URL

```http
GET api/machines/HardwareFirmwareInventoryByMachine
```

#### 1.4 パラメーター

- pageSize (既定値 = 50,000): 応答の結果の数。
- $top: 返す結果の数 ( @odata.nextLink は返されないため、すべてのデータをプルしません)。

#### 1.5 プロパティ (JSON 応答)

注:

各レコードは約 1 KB のデータです。 正しい pageSize パラメーターを選択するときは、これを考慮する必要があります。

応答で追加の列が返される場合があります。 これらの列は一時的なもので、削除される可能性があります。 ドキュメント化された列のみを使用します。

次の表で定義されているプロパティは、プロパティ ID でアルファベット順に一覧表示されます。 この API を実行する場合、結果の出力は必ずしもこのテーブルにリストされているのと同じ順序で返されるとは限りません。

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| deviceId | 文字列 | サービス内のデバイスの一意の識別子。 |
| rbacGroupId | Int | ロールベースのアクセス制御 (RBAC) グループ ID。デバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" になります。organizationに RBAC グループが含まれていない場合、値は "None" になります。 |
| rbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 デバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" になります。organizationに RBAC グループが含まれていない場合、値は "None" になります。 |
| deviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 |
| componentType | 文字列 | ハードウェアまたはファームウェア コンポーネントの種類。 |
| 製造元 | 文字列 | 特定のハードウェアまたはファームウェア コンポーネントの製造元。 |
| componentName | 文字列 | 特定のハードウェアまたはファームウェア コンポーネントの名前。 |
| componentVersion | 文字列 | 特定のハードウェアまたはファームウェア コンポーネントのバージョン。 |
| additionalFields | 文字列 | JSON 配列形式のコンポーネントに関する追加情報。 |

### 1.6 例

#### 1.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/HardwareFirmwareInventoryByMachine
```

#### 1.6.2 応答の例

```json
      {
        "@odata.context": "https://api.security.microsoft.com/api/$metadata#Collection(microsoft.windowsDefenderATP.api.AssetHardwareFirmware)",
        "value":[
        {
            "deviceId": "49126b9e4a5473b5229c73799e9e55c48668101b",
            "rbacGroupId": 39,
            "rbacGroupName": "testO6343398Gq31",
            "deviceName": "testmachine5",
            "componentType": "Hardware",
            "manufacturer": "razer",
            "componentName": "blade_15_advanced_model_(mid_2021)_-_rz09-0409",
            "componentVersion": "7.04",
            "additionalFields": "{\"SystemSKU\":\"RZ09-0409CE53\",\"BaseBoardManufacturer\":\"Razer\",\"BaseBoardProduct\":\"CH570\",\"BaseBoardVersion\":\"4\",\"DeviceFamily\":\"Workstation\"}"
          }
        ]
      },
```

### 2. ハードウェアとファームウェアの評価をエクスポートする (ファイル経由)

#### 2.1 API メソッドの説明

デバイスごとに、すべてのデバイスのすべてのハードウェアとファームウェアの評価を返します。 DeviceId、ComponentType、ComponentName の一意の組み合わせごとに、個別のエントリを持つテーブルが返されます。

##### 2.1.1 制限事項

- この API のレート制限は、1 分あたり 5 回の呼び出しと 1 時間あたり 20 回の呼び出しです。

#### 2.2 権限

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

#### 2.3 URL

```http
GET /api/machines/HardwareFirmwareInventoryExport
```

#### 2.4 パラメーター

- `sasValidHours`: ダウンロード URL が有効な時間数。 最大は 6 時間です。

#### 2.5 プロパティ (JSON 応答)

注:

- ファイルは、複数行の JSON 形式で GZIP 圧縮 & されます。
- ダウンロード URL は、 `sasValidHours` パラメーターを使用しない限り、1 時間有効です。
- ダウンロード速度を最大化するには、データが存在するのと同じAzureリージョンからデータをダウンロードしていることを確認します。
- 各レコードは約 1 KB のデータです。 これは、自分に合った pageSize パラメーターを選択するときに考慮する必要があります。
- 応答で追加の列が返される場合があります。 これらの列は一時的なもので、削除される可能性があります。 ドキュメント化された列のみを使用します。

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| ファイルをエクスポートする | String[array] | 組織の現在のスナップショットを保持しているファイルのダウンロード URL のリスト。 |
| GeneratedTime | DateTime | エクスポートが生成された時刻。 |

### 2.6 例

#### 2.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/HardwareFirmwareInventoryExport
```

#### 2.6.2 応答の例

```json
    {
        "@odata.context":"https://api.security.microsoft.com/api/$metadata#microsoft.windowsDefenderATP.api.ExportFilesResponse",
    "exportFiles": [
        "https://tvmexportstrprdcane.blob.core.windows.net/tvm-firmware-export/2022-07-11/1101/FirmwareHardwareExport/json/OrgId=3837d1f5-0d51-40cb-a99d-69ebedc9dcc8/_RbacGroupId=39/part-00999-71eea973-1bb1-4d0a-829d-80cb07aff5d8.c000.json.gz?sv=2020-08-04&st=2022-07-11T13%3A10%3A06Z&se=2022-07-11T16%3A10%3A06Z&sr=b&sp=r&sig=muN8Sq6rVN6bFMtR0u3S5Wzh3D9qNPgN5vpU7lWvULg%3D",
        "https://tvmexportstrprdcane.blob.core.windows.net/tvm-firmware-export/2022-07-11/1101/FirmwareHardwareExport/json/OrgId=3837d1f5-0d51-40cb-a99d-69ebedc9dcc8/_RbacGroupId=9/part-00968-71eea973-1bb1-4d0a-829d-80cb07aff5d8.c000.json.gz?sv=2020-08-04&st=2022-07-11T13%3A10%3A06Z&se=2022-07-11T16%3A10%3A06Z&sr=b&sp=r&sig=%2BA0%2B4qOOBCS5E4UenJPbMdLM%2FkbXHnz%2F1pvfSOCq%2F2s%3D",
        "https://tvmexportstrprdcane.blob.core.windows.net/tvm-firmware-export/2022-07-11/1101/FirmwareHardwareExport/json/OrgId=3837d1f5-0d51-40cb-a99d-69ebedc9dcc8/_RbacGroupId=9/part-00969-71eea973-1bb1-4d0a-829d-80cb07aff5d8.c000.json.gz?sv=2020-08-04&st=2022-07-11T13%3A10%3A06Z&se=2022-07-11T16%3A10%3A06Z&sr=b&sp=r&sig=sZUgYMwSr5zk6BZvS%2BoYIWlHJWk2oJ7YjiC8R26S1X4%3D"
    ],
    "generatedTime": "2022-07-11T11:01:00Z"

   }
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/export-security-baseline-assessment"} -->
## デバイスごとのセキュリティ ベースライン評価方法とプロパティ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/export-security-baseline-assessment
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: "Microsoft Defender 脆弱性の管理" データをプルするセキュリティ ベースライン API に関する情報を提供します。 さまざまな種類のデータを取得するためのさまざまな API 呼び出しがあります。 一般に、各 API 呼び出しには、organization内のデバイスに必要なデータが含まれています。

さまざまな種類のデータを取得するためのさまざまな API 呼び出しがあります。 一般に、各 API 呼び出しには、organization内のデバイスに必要なデータが含まれています。

- **JSON 応答**API は、organization内のすべてのデータを JSON 応答としてプルします。 この方法は、 *100 K 未満のデバイスを持つ小規模な組織*に最適です。 応答はページ分割されるため、応答の@odata.nextLink フィールドを使用して、次の結果をフェッチできます。
- **ファイル経由** この API ソリューションを使用すると、大量のデータをより迅速かつ確実にプルできます。 そのため、100 K を超えるデバイスを持つ大規模な組織におすすめです。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 Azure Storage から次のようにデータをダウンロードできます。

    - すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。
    - ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。

"*JSON 応答* または *ファイル経由*" を使用して収集されるデータは、現在の状態の現在のスナップショットです。 履歴データは含まれません。 履歴データを収集するには、お客様が独自のデータ ストレージにデータを保存する必要があります。

注:

特に明記されていない限り、一覧表示されているすべてのエクスポート セキュリティ ベースライン評価方法は ***、完全なエクスポート*** と ***デバイス別*** ( ***デバイス別***とも呼ばれます) です。

### 1. セキュリティ ベースライン評価をエクスポートする (JSON 応答)

#### 1.1 API メソッドの説明

デバイスごとに、すべてのデバイスのすべてのセキュリティ ベースライン評価を返します。 DeviceId、ProfileId、ConfigurationId の一意の組み合わせごとに、個別のエントリを持つテーブルが返されます。

#### 1.2 アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | SecurityBaselinesAssessment.Read.All | 'すべてのセキュリティ ベースライン評価情報の読み取り' |
| 委任 (職場または学校のアカウント) | SecurityBaselinesAssessment.Read | 'セキュリティ ベースライン評価情報の読み取り' |

#### 1.3 制限事項

- 最大ページ サイズは 200,000 です。
- この API のレート制限は、1 分あたり 30 呼び出しと 1 時間あたり 1000 呼び出しです。

#### 1.4 パラメーター

- pageSize (既定値 = 50,000): 応答の結果の数。
- $top: 返す結果の数 ( @odata.nextLink は返されないため、すべてのデータをプルしません)。

#### 1.5 HTTP 要求

```http
GET /api/machines/baselineComplianceAssessmentByMachine
```

#### 1.6 プロパティ (JSON 応答)

注:

各レコードは約 1 KB のデータです。 正しい pageSize パラメーターを選択するときは、これを考慮する必要があります。

応答で追加の列が返される場合があります。 これらの列は一時的なもので、削除される可能性があります。 ドキュメント化された列のみを使用します。

次の表で定義されているプロパティは、プロパティ ID でアルファベット順に一覧表示されます。 この API を実行する場合、結果の出力は必ずしもこのテーブルにリストされているのと同じ順序で返されるとは限りません。

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| configurationId | 文字列 | ベースライン ベンチマークの特定の構成の一意識別子。 |
| profileId | 文字列 | 評価されたプロファイルの一意の識別子。 |
| deviceId | 文字列 | サービス内のデバイスの一意の識別子。 |
| deviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 |
| isApplicable | ブール値 | 構成がこのデバイスに適用されるかどうかを示します。 |
| isCompliant | ブール値 | デバイスが構成に準拠しているかどうかを示します。 |
| id | 文字列 | DeviceId、ProfileId、ConfigurationId の組み合わせであるレコードの一意識別子。 |
| osVersion | 文字列 | デバイスで実行されているオペレーティング システムの特定のバージョン。 |
| osPlatform | 文字列 | デバイスで実行されているオペレーティング システム プラットフォーム。 Windows 10やWindows 11など、同じファミリ内のバリエーションを持つ特定のオペレーティング システム。 詳細については、「 [MDVM でサポートされるオペレーティング システムとプラットフォーム](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-supported-os) 」を参照してください。 |
| rbacGroupId | Int | ロールベースのアクセス制御 (RBAC) グループ ID。デバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" になります。organizationに RBAC グループが含まれていない場合、値は "None" になります。 |
| rbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 デバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" になります。organizationに RBAC グループが含まれていない場合、値は "None" になります。 |
| DataCollectionTimeOffset | DateTime | デバイスからデータが収集された時刻。 データが収集されなかった場合、このフィールドは表示されない場合があります。 |
| ComplianceCalculationTimeOffset | DateTime | 評価の計算が行われた時刻。 |
| RecommendedValue | 文字列 | 現在のデバイス設定に対して苦情を申し立てる必要がある値のセット。 |
| CurrentValue | 文字列 | デバイスで検出された値のセット。 |
| ソース | 文字列 | 現在のデバイス設定を決定するために使用されるレジストリ パスまたはその他の場所。 |

### 1.7 例

#### 1.7.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/BaselineComplianceAssessmentByMachine
```

#### 1.7.2 応答の例

```json
{
"@odata.context": " https://api.security.microsoft.com /api/$metadata#Collection(microsoft.windowsDefenderATP.api.AssetBaselineAssessment)",
"value": [
{
    "id": "0000682575d5d473e82ed4d8680425d152411251_9e1b90be-e83e-485b-a5ec-4a429412e734_1.1.1",
    "configurationId": "1.1.1",
    "deviceId": "0000682575d5d473242222425d152411251",
    "deviceName": " ComputerPII_365f5c0bb7202c163937dad3d017969b2d760eb4.DomainPII_29596 ",
    "profileId": "9e1b90be-e83e-485b-a5ec-4a429412e734",
    "osPlatform": "WindowsServer2019",
    "osVersion": "10.0.17763.2330",
    "rbacGroupId": 86,
    "rbacGroupName": "UnassignedGroup",
    "isApplicable": true,
    "isCompliant": false,
    "dataCollectionTimeOffset": "2021-12-22T00:08:02.478Z",
    "recommendedValue": [
                    "Greater than or equal '24'"
                ],
                "currentValue": [
                    "24"
                ],
                "source": [
                    "password_hist_len"
                ],
}
```

### 2. セキュリティ ベースライン評価をエクスポートする (ファイル経由)

#### 2.1 API メソッドの説明

デバイスごとに、すべてのデバイスのすべてのセキュリティ ベースライン評価を返します。 DeviceId、ProfileId、ConfigurationId の一意の組み合わせごとに、個別のエントリを持つテーブルが返されます。

#### 2.2 制限事項

- この API のレート制限は、1 分あたり 5 回の呼び出しと 1 時間あたり 20 回の呼び出しです。

#### 2.3 URL

```http
GET /api/machines/BaselineComplianceAssessmentExport
```

#### 2.4 パラメーター

- `sasValidHours`: ダウンロード URL が有効な時間数。 最大は 6 時間です。

#### 2.5 プロパティ (ファイル経由)

注:

- ファイルは、複数行の JSON 形式で GZIP 圧縮 & されます。
- ダウンロード URL は、 `sasValidHours` パラメーターを使用しない限り、1 時間有効です。
- ダウンロード速度を最大化するには、データが存在するのと同じAzureリージョンからデータをダウンロードしていることを確認します。
- 応答で追加の列が返される場合があります。 これらの列は一時的なもので、削除される可能性があります。 ドキュメント化された列のみを使用します。

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| ファイルをエクスポートする | array[string] | 組織の現在のスナップショットを保持しているファイルのダウンロード URL のリスト。 |
| GeneratedTime | 文字列 | エクスポートが生成された時刻。 |

### 2.6 例

#### 2.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/BaselineComplianceAssessmentExport
```

#### 2.6.2 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#microsoft.windowsDefenderATP.api.ExportFilesResponse",
    "exportFiles":
    [
    "https://tvmexportexternalstgeus.blob.core.windows.net/temp-1ebd3d09-d06a-4aad-ab80-ebc536cec61c/2021-12-22/0500/BaselineAssessmentExport/json/OrgId= OrgId=<Org Id>/_RbacGroupId=<Rbac Group Id>/part-00000-c09dfd00-2278-4735-b23a-71733751fcbc.c000.json.gz?sv=ABCD",
   "https://tvmexportexternalstgeus.blob.core.windows.net/temp-1ebd3d09-d06a-4aad-ab80-ebc536cec61c/2021-12-22/0500/BaselineAssessmentExport/json/OrgId=<Org Id>/_RbacGroupId=<Rbac Group Id>/part-00001-c09dfd00-2278-4735-b23a-71733751fcbc.c000.json.gz?sv= ABCD",
    ],
    "generatedTime": "2021-01-11T11:01:00Z"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/exposed-apis-create-app-nativeapp"} -->
## Microsoft Defender for Endpoint API を使用する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-create-app-nativeapp
- Service: defender-endpoint / reference
- Article date: 2026-06-09
- Summary: ネイティブ Windows アプリを設計して、ユーザーなしでMicrosoft Defender for Endpointにプログラムでアクセスできるようにする方法について説明します。

重要

高度なハンティング機能は、Defender for Businessには含まれていません。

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

このページでは、ユーザーの代わりに Defender for Endpoint にプログラムでアクセスするためのアプリケーションを作成する方法について説明します。

ユーザーなしでプログラムによるアクセスMicrosoft Defender for Endpointが必要な場合は、「アプリケーション コンテキストを使用した[アクセスMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-create-app-webapp)」を参照してください。

必要なアクセスが不明な場合は、 [概要ページ](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)を参照してください。

Microsoft Defender for Endpointは、一連のプログラム API を通じて、そのデータとアクションの多くを公開します。 これらの API を使用すると、作業フローを自動化し、Microsoft Defender for Endpoint機能に基づいてイノベーションを行うことができます。 API アクセスには OAuth2.0 認証が必要です。 詳細については、「 [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-code)」を参照してください。

一般に、API を使用するには、次の手順を実行する必要があります。

- Microsoft Entra アプリケーションを作成する
- このアプリケーションを使用してアクセス トークンを取得する
- トークンを使用して Defender for Endpoint API にアクセスする

このページでは、Microsoft Entra アプリケーションを作成し、アクセス トークンを取得してMicrosoft Defender for Endpointし、トークンを検証する方法について説明します。

注:

ユーザーの代わりに Microsoft Defender for Endpoint API にアクセスする場合は、適切なアプリケーションのアクセス許可とユーザーアクセス許可が必要です。 Microsoft Defender for Endpointに対するユーザーのアクセス許可に慣れていない場合は、「[ロールベースのアクセス制御を使用してポータル アクセスを管理](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)する」を参照してください。

ヒント

ポータルでアクションを実行するアクセス許可がある場合は、API でアクションを実行するアクセス許可があります。

### アプリを作成する

1. [Azure portal](https://portal.azure.com) にサインインし
2. **[Microsoft Entra ID**&gt;&gt;] に移動します。

    [Image: Microsoft Azure portal の [アプリの登録] ページ]
3. [**アプリケーションの登録**] ページが表示されたら、以下のアプリケーションの登録情報を入力します。

    - **[名前** ] - アプリのユーザーに表示されるわかりやすいアプリケーション名を入力します。
    - **サポートされているアカウントの種類** - アプリケーションでサポートするアカウントを選択します。

        | サポートされているアカウントの種類 | 説明 |
        | --- | --- |
        | **この組織のディレクトリ内のアカウントのみ** | 基幹業務 (LOB) アプリケーションを作成している場合は、このオプションを選択します。 このオプションは、アプリケーションをディレクトリに登録していない場合は使用できません。  このオプションは、Microsoft Entra専用のシングルテナントにマップされます。  このオプションは、ディレクトリの外部でアプリを登録しない限り、既定のオプションです。 アプリがディレクトリの外部に登録されている場合、既定値はマルチテナントおよび個人用の Microsoft アカウントMicrosoft Entraされます。 |
        | **組織のディレクトリ内のアカウント** | 企業および教育機関のすべてのユーザーを対象とする場合は、このオプションを選択します。  このオプションは、Microsoft Entra専用マルチテナントにマップされます。  アプリをMicrosoft Entra専用のシングルテナントとして登録した場合は、[**認証**] ブレードを使用してマルチテナントMicrosoft Entraシングルテナントに戻すようにアプリを更新できます。 |
        | **組織のディレクトリ内のアカウントと個人用 Microsoft アカウント** | 最も広い範囲の顧客を対象とする場合は、このオプションを選択します。  このオプションは、マルチテナントおよび個人用の Microsoft アカウントMicrosoft Entraにマップされます。  マルチテナントおよび個人用の Microsoft アカウントMicrosoft Entraとしてアプリを登録した場合、UI でこれを変更することはできません。 代わりに、アプリケーション マニフェスト エディターを使用して、サポートされているアカウントの種類を変更する必要があります。 |
    - **リダイレクト URI (オプション) ** - 構築しているアプリの種類として **Web** または **パブリック クライアント (モバイルとデスクトップ)** を選択し、アプリケーションのリダイレクト URI (または応答 URL) を入力します。

        - Web アプリケーションの場合は、アプリのベース URL を指定します。 たとえば、`http://localhost:31544` はローカル マシンで実行されている Web アプリの URL になる場合があります。 ユーザーはこの URL を使用して、Web クライアント アプリケーションにサインインします。
        - パブリック クライアント アプリケーションの場合は、トークン応答を返すためにMicrosoft Entra IDによって使用される URI を指定します。 `myapp://auth` などのアプリケーションに固有の値を入力します。

        Web アプリケーションまたはネイティブ アプリケーションの具体的な例を見るには、「[クイック スタート](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/#quickstarts)」を参照してください。

        終了したら、[**登録**] を選択します。
4. アプリケーションがMicrosoft Defender for Endpointにアクセスし、"アラートの読み取り" アクセス許可を割り当てることを許可します。

    - アプリケーション ページで[**API のアクセス許可**]、[&gt;]、[アクセス許可の追加&gt;**AP organizationで使用**します&gt;**「WindowsDefenderATP**」と入力し、**WindowsDefenderATP** を選択します。

        注:

        *WindowsDefenderATP* は元の一覧に表示されません。 テキスト ボックスに名前を書き込み、表示されるようにします。

        [Image: アクセス許可を追加します。]
    - [**委任されたアクセス許可**] を選択&gt;**Alert.Read**&gt; [**アクセス許可の追加]** を選択します。

        [Image: アプリケーションの種類とアクセス許可ペイン]

    重要

    関連するアクセス許可を選択します。 アラートの読み取りは一例にすぎません。

    例:

    - [高度なクエリを実行](https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-advanced-query-api)するには、[**高度なクエリの実行**] アクセス許可を選択します。
    - [デバイスを分離](https://learn.microsoft.com/ja-jp/defender-endpoint/api/isolate-machine)するには、[**マシンの分離**アクセス許可] を選択します。
    - 必要なアクセス許可を決定するには、呼び出す API の **[アクセス許可]** セクションを表示します。
    - [ **同意の付与] を選択します**。

        注:

        アクセス許可を追加するたびに、[新しいアクセス許可を有効にするために **同意を付与** する] を選択する必要があります。

        [Image: グランド管理者の同意オプション]
5. アプリケーション ID とテナント ID を書き留めます。

    アプリケーション ページで、[ **概要** ] に移動し、次の情報をコピーします。

    [Image: 作成されたアプリ ID]

### アクセス トークンを取得する

Microsoft Entra トークンの詳細については、「[Microsoft Entra チュートリアル](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-client-creds)」を参照してください。

注:

この記事の例はインタラクティブなサインインを使い、ユーザーにブラウザでの認証を促し、多要素認証と条件付きアクセスをサポートしています。 ユーザーのパスワードを直接収集または処理しなければならない認証フローは避けましょう。 サインインしていないユーザーなしでプログラムアクセスが必要な場合は、管理型IDや証明書認証情報付きの [アプリケーションコンテキスト](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-create-app-webapp) を使いましょう。

#### C の使用#

ヒント

一部のMicrosoft Defender for Endpoint API では、レガシ リソース `https://api.securitycenter.microsoft.com`に対して発行されたアクセス トークンが引き続き必要です。 トークンの対象ユーザーが API で予想されるリソースと一致しない場合、API エンドポイントが`403 Forbidden`を使用している場合でも、要求は`https://api.security.microsoft.com`で失敗します。 トークンを取得するときに、リソースまたはスコープとして `https://api.securitycenter.microsoft.com` を使用します。

この例では、[Microsoft Authentication Library(MSAL)](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/)を使ってトークンをインタラクティブに取得します。 実行する前に:

- [`Microsoft.Identity.Client`](https://www.nuget.org/packages/Microsoft.Identity.Client) NuGet パッケージをプロジェクトに追加します。
- アプリ登録時に、リダイレクトURIを使った`http://localhost`プラットフォームを設定し、インタラクティブフローがトークンを返すようにしてください。
- 次のクラスをアプリケーションにコピー&ペーストし、アプリケーションIDとテナントIDで AcquireUserTokenAsync を呼び出します。 ユーザーはインタラクティブにサインインするよう促されます。彼らのパスワードはあなたのアプリケーションによって決して処理されません。

```csharp
    namespace WindowsDefenderATP
    {
        using System.Linq;
        using System.Threading.Tasks;
        using Microsoft.Identity.Client;

        public static class WindowsDefenderATPUtils
        {
            private const string Authority = "https://login.microsoftonline.com";

            // Microsoft Defender for Endpoint APIs expect tokens issued for this resource.
            private static readonly string[] Scopes = { "https://api.securitycenter.microsoft.com/.default" };

            public static async Task<string> AcquireUserTokenAsync(string appId, string tenantId)
            {
                // Public client application for a native (desktop) app.
                // No client secret or user password is stored or handled by the app.
                var app = PublicClientApplicationBuilder
                    .Create(appId)
                    .WithAuthority($"{Authority}/{tenantId}")
                    .WithDefaultRedirectUri() // http://localhost - register as a public client redirect URI
                    .Build();

                var account = (await app.GetAccountsAsync().ConfigureAwait(false)).FirstOrDefault();

                try
                {
                    // Reuse a cached token when one is available.
                    var silentResult = await app
                        .AcquireTokenSilent(Scopes, account)
                        .ExecuteAsync()
                        .ConfigureAwait(false);

                    return silentResult.AccessToken;
                }
                catch (MsalUiRequiredException)
                {
                    // First run or expired session: prompt the user to sign in.
                    // Uses the authorization code flow with PKCE and supports
                    // multifactor authentication and Conditional Access.
                    var interactiveResult = await app
                        .AcquireTokenInteractive(Scopes)
                        .ExecuteAsync()
                        .ConfigureAwait(false);

                    return interactiveResult.AccessToken;
                }
            }
        }
    }
```

ヒント

ヘッドレスやブラウザなし環境では、 [デバイスコードフロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/device-code-flow) (`AcquireTokenWithDeviceCode`)を `AcquireTokenInteractive`ではなく使用してください。

### トークンを検証する

正しいトークンが取得されていることを確認します。

- 前の手順で取得したトークンを [JWT](https://jwt.ms) にコピー/貼り付けてデコードします。
- 目的のアプリのアクセス許可を持つ "scp" 要求を取得したことを検証します。
- 次のスクリーンショットでは、チュートリアルでアプリから取得したデコードされたトークンを確認できます。

    [Image: トークン検証ページ]

### トークンを使用して API にアクセスMicrosoft Defender for Endpoint

- 使用する API - [サポートされているMicrosoft Defender for Endpoint API を選択します](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-list)。
- 送信する HTTP 要求の Authorization ヘッダーを "Bearer {token}" に設定します (ベアラーは承認スキームです)。
- トークンの有効期限は 1 時間です (同じトークンで複数の要求を送信できます)。
- **C# を使用して**アラートの一覧を取得する要求を送信する例:

    ```csharp
    var httpClient = new HttpClient();
    
    var request = new HttpRequestMessage(HttpMethod.Get, "https://api.security.microsoft.com/api/alerts");
    
    request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);
    
    var response = httpClient.SendAsync(request).GetAwaiter().GetResult();
    
    // Do something useful with the response
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/exposed-apis-create-app-partners"} -->
## Microsoft Defender for Endpoint API を使用したパートナー アクセス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-create-app-partners
- Service: defender-endpoint / reference
- Article date: 2025-03-21
- Summary: ユーザーに代わってMicrosoft Defender for Endpointにプログラムでアクセスできるように Web アプリを設計する方法について説明します。

重要

高度なハンティング機能は、Defender for Businessには含まれていません。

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

このページでは、Microsoft Entra アプリケーションを作成して、顧客に代わってMicrosoft Defender for Endpointにプログラムでアクセスする方法について説明します。

Microsoft Defender for Endpointは、一連のプログラム API を通じて、そのデータとアクションの多くを公開します。 これらの API は、Microsoft Defender for Endpoint機能に基づいて作業フローを自動化し、イノベーションを行うのに役立ちます。 API アクセスには OAuth2.0 認証が必要です。 詳細については、「 [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-code)」を参照してください。

一般に、API を使用するには、次の手順を実行する必要があります。

1. マルチテナント Microsoft Entra アプリケーションを作成します。
2. 顧客管理者が、必要な Defender for Endpoint リソースにアクセスするためのアプリケーションの承認 (同意) を取得します。
3. このアプリケーションを使用してアクセス トークンを取得します。
4. トークンを使用して、Microsoft Defender for Endpoint API にアクセスします。

次の手順では、Microsoft Entra アプリケーションを作成し、アクセス トークンを取得してトークンをMicrosoft Defender for Endpointし、検証する方法について説明します。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### マルチテナント アプリを作成する

1. [Azure テナント](https://portal.azure.com)にサインインします。
2. **[Microsoft Entra ID**&gt;&gt;] に移動します。

    [Image: アプリケーション登録ウィンドウへのナビゲーション]
3. 登録フォームで、次の手順を実行します。

    - アプリケーションの名前を選択します。
    - サポートされているアカウントの種類 - 任意の組織のディレクトリ内のアカウント。
    - リダイレクト URI - 型: Web、URI: https://portal.azure.com

        [Image: Microsoft Azure パートナー アプリケーションの登録ページ]
4. アプリケーションがMicrosoft Defender for Endpointにアクセスし、統合を完了するために必要な最小限のアクセス許可セットを割り当てることができるようにします。

    - アプリケーション ページで[**API のアクセス許可**]、[&gt;]、[アクセス許可の追加&gt;**AP organizationで使用**します&gt;**「WindowsDefenderATP**」と入力し、**WindowsDefenderATP** を選択します。
    - `WindowsDefenderATP` は元のリストに表示されません。 テキスト ボックスに名前を書き込み、表示されるようにします。

        [Image: [アクセス許可の追加] オプション]

#### API のアクセス許可を要求する

必要なアクセス許可を確認するには、呼び出す API の **[アクセス許可]** セクションを確認します。 例:

- [高度なクエリを実行](https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-advanced-query-api)するには、[**高度なクエリの実行**] アクセス許可を選択します。
- [デバイスを分離](https://learn.microsoft.com/ja-jp/defender-endpoint/api/isolate-machine)するには、[マシンの**分離**] アクセス許可を選択します。

次の例では、 **すべてのアラートの読み取り** アクセス許可を使用します。

1. [**アプリケーションのアクセス許可**] を選択&gt;**Alert.Read.All**&gt;**[アクセス許可の追加]** を選択します

    [Image: アクセス許可の追加を許可するオプション]
2. [ **同意の付与] を選択します**

    - アクセス許可を追加するたびに、[新しいアクセス許可を有効にするために **同意を付与** する] を選択する必要があります。

    [Image: 同意を許可するオプション]
3. アプリケーションにシークレットを追加します。

    - [ **証明書 & シークレット**] を選択し、シークレットに説明を追加し、[ **追加**] を選択します。

    **[追加]** を選択したら、生成されたシークレット値を必ずコピーしてください。 退出後は取得できません。

    [Image: アプリの作成キー]
4. アプリケーション ID を書き留めます。

    - アプリケーション ページで、[ **概要** ] に移動し、次の情報をコピーします。

        [Image: アプリケーションの作成 ID]
5. アプリケーションを顧客のテナントに追加します。

    アプリケーションを使用する各顧客テナントでアプリケーションを承認する必要があります。 この承認は、アプリケーションが顧客に代わってMicrosoft Defender for Endpointアプリケーションと対話するため必要です。

    顧客のテナントに適切なアクセス許可を持つユーザー アカウントは、同意リンクを選択し、アプリケーションを承認する必要があります。

    同意リンクは次の形式です。

    ```http
    https://login.microsoftonline.com/common/oauth2/authorize?prompt=consent&client_id=00000000-0000-0000-0000-000000000000&response_type=code&sso_reload=true
    ```

    ここで、 `00000000-0000-0000-0000-000000000000` をアプリケーション ID に置き換える必要があります。

    同意リンクを選択したら、顧客のテナントにサインインし、アプリケーションに同意を付与します。

    [Image: [Accept](https://learn.microsoft.com/ja-jp/defender-endpoint/api/同意) ボタン]

    さらに、顧客にテナント ID を要求し、トークンを取得するときに将来使用できるように保存する必要があります。
6. **完了!** アプリケーションを正常に登録しました。 トークンの取得と検証については、次の例を参照してください。

### アクセス トークンの例を取得する

顧客に代わってアクセス トークンを取得するには、次のトークン取得で顧客のテナント ID を使用します。

Microsoft Entra トークンの詳細については、「[Microsoft Entra チュートリアル](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-client-creds)」を参照してください。

ヒント

一部のMicrosoft Defender for Endpoint API では、レガシ リソース `https://api.securitycenter.microsoft.com`に対して発行されたアクセス トークンが引き続き必要です。 トークンの対象ユーザーが API で予想されるリソースと一致しない場合、API エンドポイントが`403 Forbidden`を使用している場合でも、要求は`https://api.security.microsoft.com`で失敗します。 トークンを取得するときに、リソースまたはスコープとして `https://api.securitycenter.microsoft.com` を使用します。

#### PowerShell の使用

```powershell
# This code gets the application context token and saves it to a file named "Latest-token.txt" in the current directory.

$tenantId = '' ### Paste your tenant ID here.
$appId = '' ### Paste your Application (client) ID here.
$appSecret = '' ### Paste your Application secret (App key) here to test, and then store it in a safe place!

$resourceAppIdUri = 'https://api.securitycenter.microsoft.com'
$oAuthUri = "https://login.microsoftonline.com/$TenantId/oauth2/token"
$authBody = [Ordered] @{
  resource = "$resourceAppIdUri"
  client_id = "$appId"
  client_secret = "$appSecret"
  grant_type = 'client_credentials'
}
$authResponse = Invoke-RestMethod -Method Post -Uri $oAuthUri -Body $authBody -ErrorAction Stop
$token = $authResponse.access_token
Out-File -FilePath "./Latest-token.txt" -InputObject $token
return $token
```

#### C の使用#

重要

[Microsoft.IdentityModel.Clients.ActiveDirectory](https://www.nuget.org/packages/Microsoft.IdentityModel.Clients.ActiveDirectory) NuGet パッケージとAzure AD Authentication ライブラリ (ADAL) は非推奨になりました。 2020 年 6 月 30 日以降、新機能は追加されていません。 アップグレードするには、 [移行ガイド](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-migration)を参照してください。

1. 新しいコンソール アプリケーションを作成します。
2. NuGet [Microsoft.Identity.Client をインストールします](https://www.nuget.org/packages/Microsoft.Identity.Client/)。
3. コードを使用して次を追加します。

    ```console
     using Microsoft.Identity.Client;
    ```

    このコードは NuGet `Microsoft.Identity.Client`でテストされました。
4. アプリケーションに次のコードをコピー/貼り付けます ( `tenantId`、 `appId`、 `appSecret`の 3 つの変数を更新することを忘れないでください)。

    ```csharp
    string tenantId = "00000000-0000-0000-0000-000000000000"; // Paste your own tenant ID here
    string appId = "11111111-1111-1111-1111-111111111111"; // Paste your own app ID here
    string appSecret = "22222222-2222-2222-2222-222222222222"; // Paste your own app secret here for a test, and then store it in a safe place!
    const string authority = https://login.microsoftonline.com;
    const string audience = https://api.security.microsoft.com;
    
    IConfidentialClientApplication myApp = ConfidentialClientApplicationBuilder.Create(appId).WithClientSecret(appSecret).WithAuthority($"{authority}/{tenantId}").Build();
    
    List<string> scopes = new List<string>() { $"{audience}/.default" };
    
    AuthenticationResult authResult = myApp.AcquireTokenForClient(scopes).ExecuteAsync().GetAwaiter().GetResult();
    
    string token = authResult.AccessToken;
    ```

#### Python の使用

[「Python を使用してトークンを取得する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-advanced-query-sample-python#get-token)」を参照してください。

#### Curl の使用

注:

次の手順では、Curl for Windows がコンピューターに既にインストールされていると想定されています

1. コマンド ウィンドウを開きます。
2. `CLIENT_ID`をAzureアプリケーション ID に設定します。
3. `CLIENT_SECRET`をAzure アプリケーション シークレットに設定します。
4. `TENANT_ID`を、アプリケーションを使用してアプリケーションにアクセスする顧客のAzureテナント ID Microsoft Defender for Endpoint設定します。
5. 次のコマンドを実行します。

    ```curl
    curl -i -X POST -H "Content-Type:application/x-www-form-urlencoded" -d "grant_type=client_credentials" -d "client_id=%CLIENT_ID%" -d "scope=https://api.securitycenter.microsoft.com/.default" -d "client_secret=%CLIENT_SECRET%" "https://login.microsoftonline.com/%TENANT_ID%/oauth2/v2.0/token" -k
    ```

    次のコード スニペットのような回答が得られます。

    ```console
    {"token_type":"Bearer","expires_in":3599,"ext_expires_in":0,"access_token":"eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIn <truncated> aWReH7P0s0tjTBX8wGWqJUdDA"}
    ```

### トークンを検証する

正しいトークンを受け取ったかどうかを確認します。

1. 前の手順で取得したトークンを [JWT](https://jwt.ms) にコピー/貼り付けてデコードします。
2. 適切なアクセス許可を持つロール要求を取得することを確認します。

    次のスクリーンショットでは、Microsoft Defender for Endpointする複数のアクセス許可を持つアプリケーションから取得されたデコードされたトークンを確認できます。

    [Image: トークン検証ページ]

    "tid" 要求は、トークンが属するテナント ID です。

### トークンを使用して API にアクセスMicrosoft Defender for Endpoint

1. 使用する API を選択します。 詳細については、「[サポートされているMicrosoft Defender for Endpoint API」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-list)参照してください。
2. `Bearer {token}`に送信する Http 要求で Authorization ヘッダーを設定します (ベアラーは承認スキームです)。 トークンの有効期限は 1 時間です (同じトークンで複数の要求を送信できます)。

    C# を使用してアラートの一覧を取得する要求を送信する例を次に示します。

    ```csharp
    var httpClient = new HttpClient();
    
    var request = new HttpRequestMessage(HttpMethod.Get, "https://api.security.microsoft.com/api/alerts");
    
    request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);
    
    var response = httpClient.SendAsync(request).GetAwaiter().GetResult();
    
     // Do something useful with the response
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/exposed-apis-create-app-webapp"} -->
## ユーザーなしでMicrosoft Defender for Endpointにアクセスするアプリを作成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-create-app-webapp
- Service: defender-endpoint / reference
- Article date: 2026-07-28
- Summary: ユーザーなしで Web アプリにMicrosoft Defender for Endpointへのアクセス権を付与する方法について説明します。

[Microsoft Defender for Endpoint API を使用](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)する場合は、ユーザーなしでMicrosoft Defender for Endpointにアクセスすることが必要になる場合があります。 たとえば、バックグラウンドで実行され、組織に代わって Defender for Endpoint とやり取りするサービスを作成できます。 サインインしているユーザーなしでバックグラウンド サービスにアクセスする必要がある場合は、ユーザーなしでエンドポイントのDefenderにアクセスできるアプリケーションを作成します。

この記事では、アプリケーションをMicrosoft Entra IDに登録し、アプリ専用のアクセス許可を付与し、エンドポイント API アクセスのDefenderのアクセス トークンを取得する方法について説明します。 API アクセスには [、OAuth 2.0 クライアント資格情報フローが必要です](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-code)。

### 前提条件

Azureでアプリの登録を作成するには、アプリケーション管理者などのアプリの作成を許可する[アプリ登録アクセス許可を持つMicrosoft Entra ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal?tabs=admin-center)*が*必要です。

### 手順 1: Azureでアプリを作成する

アプリを登録し、Azureで API アクセス許可を付与するには、次の手順を実行します。

1. [Azure portal](https://portal.azure.com) にサインインし
2. **アプリの登録**を検索し、*アプリの登録*に移動します。
3. **[新規登録]** を選択します。
4. アプリケーションの名前を選択し、[ **登録**] を選択します。
5. アプリケーション ページで、*［管理&gt; API のアクセス許可&gt; アクセス許可の追加&gt; 組織で使用している API］* に移動します。
6. [ *API のアクセス許可の要求* ] ページで、 **WindowsDefenderATP** を検索して選択します。
7. 必要なアクセス許可の種類を選択し、[ **アクセス許可の追加**] を選択します。

    - **委任されたアクセス許可** - ユーザーであるかのようにアプリでサインインします。
    - **アプリケーションのアクセス許可** - API にサービスとしてアクセスします。
8. アプリの適切なアクセス許可を選択します。 必要なアクセス許可を特定するには、呼び出している API の *[アクセス許可]* セクションを参照してください。 次に、2 つの例を紹介します。

    - [高度なクエリを実行](https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-advanced-query-api)するには、[*詳細クエリの実行*] を選択します。
    - [デバイスを分離](https://learn.microsoft.com/ja-jp/defender-endpoint/api/isolate-machine)するには、[*マシンの分離*] を選択します。
9. **[アクセス許可の追加]** を選択します。

### 手順 2: アプリにシークレットを追加する

次の手順では、アプリ シークレットを使用してアプリを認証する方法について説明します。 証明書を使用してアプリを認証するには、「 [自己署名パブリック証明書を作成してアプリケーションを認証する](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-create-self-signed-certificate)」を参照してください。

1. アプリケーション ページから、*［証明書とシークレット］*&gt;*［新しいクライアント シークレット］*を選択します。
2. [ *クライアント シークレットの追加] ウィンドウで* 、説明と有効期限を追加します。
3. **[追加]** を選択します。
4. 作成したシークレットの **値** をコピーします。 ページを離れた後、この値を取得することはできません。
5. アプリの *概要* ページで、 **アプリケーション (クライアント) ID** と **ディレクトリ (テナント) ID をコピーします**。 アプリを認証するには、この ID が必要です。
6. アプリケーション ID とテナント ID を書き留めます。 アプリケーション ページで、[ **概要** ] に移動し、次の内容をコピーします。

### マルチテナント アプリ

Microsoft Defender for Endpointパートナーは、アプリをマルチテナントに設定する必要があります。 複数の顧客のテナントで実行されるアプリを作成する予定の場合は、アプリをマルチテナント アプリに設定します。

1. Azure アプリ ページで、[**&gt; 認証の管理**] に移動します。
2. **プラットフォームを追加します**。
3. [ *プラットフォームの構成* ] ウィンドウで、[ **Web**] を選択します。
4. `https://portal.azure.com` に  を追加し、**構成** を選択します。
5. [ *サポートされているアカウントの種類* ] オプション **で、[任意の組織のディレクトリにあるアカウント** ] を選択し、[保存] を選択 **します**。

アプリを実行したら、アプリを使用する予定の各テナントで承認する必要があります。 これは、アプリケーションが顧客の代わりに Defender for Endpoint と対話するためです。 ユーザーまたは顧客は、同意リンクを選択してアプリを承認する必要があります。 管理者権限を持つユーザーで同意してください。

同意リンクを形成する方法を次に示します。 テナント管理者がこの URL にアクセスすると、顧客テナントがアプリを承認できるように、Microsoft ID プラットフォーム同意フローが開きます。 `00000000-0000-0000-0000-000000000000`をアプリ ID に置き換えます。

```https
https://login.microsoftonline.com/common/oauth2/authorize?prompt=consent&client_id=00000000-0000-0000-0000-000000000000&response_type=code&sso_reload=true
```

### アクセス トークンを取得する

次のメソッドは、アプリの [アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow#get-a-token)を取得する方法を示しています。

ヒント

一部のMicrosoft Defender for Endpoint API では、レガシ リソース `https://api.securitycenter.microsoft.com`に対して発行されたアクセス トークンが引き続き必要です。 トークンの対象ユーザーが API で予想されるリソースと一致しない場合、API エンドポイントが`403 Forbidden`を使用している場合でも、要求は`https://api.security.microsoft.com`で失敗します。 トークンを取得するときに、リソースまたはスコープとして `https://api.securitycenter.microsoft.com` を使用します。

## [PowerShell](#tab/PowerShell)
```powershell
# This script acquires the App Context Token and stores it in the variable $token for later use.
# Paste your Tenant ID, App ID, and App Secret (App key) into the quotes below.

$tenantId = '' ### Paste your tenant ID here
$appId = '' ### Paste your Application ID here
$appSecret = '' ### Paste your Application key here

$sourceAppIdUri = 'https://api.securitycenter.microsoft.com/.default'
$oAuthUri = "https://login.microsoftonline.com/$TenantId/oauth2/v2.0/token"
$authBody = [Ordered] @{
    scope = "$sourceAppIdUri"
    client_id = "$appId"
    client_secret = "$appSecret"
    grant_type = 'client_credentials'
}
$authResponse = Invoke-RestMethod -Method Post -Uri $oAuthUri -Body $authBody -ErrorAction Stop
$token = $authResponse.access_token
$token
```

## [Python](#tab/Python)
[Python を使用してトークンを取得します](https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-advanced-query-sample-python#get-token)。

## [curl](#tab/Curl)
次の手順では、Curl for Windows がコンピューターに既にインストールされていることを前提としています。

1. コマンド プロンプトを開き、`CLIENT_ID`を Azure アプリケーション ID に設定します。
2. `CLIENT_SECRET`をAzure アプリケーション シークレットに設定します。
3. `TENANT_ID`を、アプリを使用して Defender for Endpoint にアクセスする顧客のAzureテナント ID に設定します。
4. 次のコマンドを実行して、Microsoft ID プラットフォームからアプリ専用アクセス トークンを要求し、後続の API 呼び出しで使用するためにそれを返します。

    ```console
    curl -i -X POST -H "Content-Type:application/x-www-form-urlencoded" -d "grant_type=client_credentials" -d "client_id=%CLIENT_ID%" -d "scope=https://api.securitycenter.microsoft.com/.default" -d "client_secret=%CLIENT_SECRET%" "https://login.microsoftonline.com/%TENANT_ID%/oauth2/v2.0/token" -k
    ```

    成功した応答は、ベアラー トークンの種類、有効期限 (秒単位)、API 呼び出しに使用する `access_token` 値を含む JSON オブジェクトを返します。 応答は次の例のようになります。

    ```console
     {"token_type":"Bearer","expires_in":3599,"ext_expires_in":0,"access_token":"eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIn <truncated> aWReH7P0s0tjTBX8wGWqJUdDA"}
    ```

### トークンを検証する

次のトークン検証手順に従って、正しいトークンを取得したことを確認します。 同じトークンを使用して複数の要求を送信できます。 トークンの有効期限は 1 時間です。

1. 前の手順で取得したアクセス トークンをコピーし、[JWT デコーダー (jwt.ms)](https://jwt.ms) に貼り付けてデコードします。
2. 必要なアクセス許可を含む roles クレームを取得できることを確認します。

### トークンを使用して Microsoft Defender for Endpoint API にアクセスする

有効なトークンを取得したら、次のように API 要求でそれを使用します。

1. 使用する[エンドポイント API でサポートされているDefender](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-list)を選択します。
2. `http`に送信する`Bearer {token}`要求で承認ヘッダーを設定します。 *ベアラー* は承認スキームです。

#### 例

次の C# スニペットは、前に取得したベアラー トークンを使用して、エンドポイント アラート エンドポイントのDefenderに認証済みの GET 要求を送信し、アラートの一覧を取得します。

```csharp
var httpClient = new HttpClient();
var request = new HttpRequestMessage(HttpMethod.Get, "https://api.security.microsoft.com/api/alerts");
request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);
var response = httpClient.SendAsync(request).GetAwaiter().GetResult();
```

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/exposed-apis-full-sample-powershell"} -->
## PowerShell API ガイドを使用した高度な追求 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-full-sample-powershell
- Service: defender-endpoint / reference
- Article date: 2025-03-21
- Summary: これらのコード サンプルを使用して、いくつかのMicrosoft Defender for Endpoint API のクエリを実行します。

重要

高度なハンティング機能は、Microsoft Defender for Businessには含まれていません。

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

Microsoft Defender for Endpointから複数の API を使用する完全なシナリオ。

このセクションでは、PowerShell サンプルを次のように共有します。

- トークンを取得します。
- トークンを使用して、Microsoft Defender for Endpointで最新のアラートを取得します。
- アラートごとに、アラートの優先度が中程度または高く、まだ進行中の場合は、デバイスが不審な URL に接続した回数をチェックします。

**前提条件**: 最初に [アプリを作成する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)必要があります。

### 準備手順

1. PowerShell のウィンドウを開きます。
2. ポリシーで PowerShell コマンドを実行できない場合は、次のコマンドを実行できます。

    ```powershell
    Set-ExecutionPolicy -ExecutionPolicy Bypass
    ```

詳細については、 [PowerShell のドキュメントを参照してください](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.security/set-executionpolicy)。

### トークンを取得する

情報を次のように使用して、次のコマンドを実行します。

- `$tenantId`: クエリを実行するテナントの ID (つまり、クエリはこのテナントのデータに対して実行されます)。
- `$appId`: Microsoft Entra アプリの ID (アプリには Defender for Endpoint に対する "高度なクエリの実行" アクセス許可が必要です)。
- `$appSecret`: Microsoft Entra アプリのシークレット。
- `$suspiciousUrl`: URL。

ヒント

一部のMicrosoft Defender for Endpoint API では、レガシ リソース `https://api.securitycenter.microsoft.com`に対して発行されたアクセス トークンが引き続き必要です。 トークンの対象ユーザーが API で予想されるリソースと一致しない場合、API エンドポイントが`403 Forbidden`を使用している場合でも、要求は`https://api.security.microsoft.com`で失敗します。 トークンを取得するときに、リソースまたはスコープとして `https://api.securitycenter.microsoft.com` を使用します。

```powershell
$tenantId = '00000000-0000-0000-0000-000000000000' # Paste your own tenant ID here
$appId = '11111111-1111-1111-1111-111111111111' # Paste your own app ID here
$appSecret = '22222222-2222-2222-2222-222222222222' # Paste your own app secret here
$suspiciousUrl = 'www.suspiciousUrl.com' # Paste your own URL here

$resourceAppIdUri = 'https://api.securitycenter.microsoft.com'
$oAuthUri = "https://login.microsoftonline.com/$TenantId/oauth2/token"
$authBody = [Ordered] @{
    resource = "$resourceAppIdUri"
    client_id = "$appId"
    client_secret = "$appSecret"
    grant_type = 'client_credentials'
}
$authResponse = Invoke-RestMethod -Method Post -Uri $oAuthUri -Body $authBody -ErrorAction Stop
$aadToken = $authResponse.access_token

#Get latest alert
$alertUrl = "https://api.security.microsoft.com/api/alerts?`$top=10"
$headers = @{
    'Content-Type' = 'application/json'
    Accept = 'application/json'
    Authorization = "Bearer $aadToken"
}
$alertResponse = Invoke-WebRequest -Method Get -Uri $alertUrl -Headers $headers -ErrorAction Stop
$alerts =  ($alertResponse | ConvertFrom-Json).value

$machinesToInvestigate = New-Object System.Collections.ArrayList

Foreach($alert in $alerts)
{
    #echo $alert.id $alert.machineId    $alert.severity $alert.status

    $isSevereAlert = $alert.severity -in 'Medium', 'High'
    $isOpenAlert = $alert.status -in 'InProgress', 'New'
    if($isOpenAlert -and $isSevereAlert)
    {
        if (-not $machinesToInvestigate.Contains($alert.machineId))
        {
            $machinesToInvestigate.Add($alert.machineId) > $null
        }
    }
}

$commaSeparatedMachines = '"{0}"' -f ($machinesToInvestigate -join '","')

$query = "NetworkCommunicationEvents
| where MachineId in ($commaSeparatedMachines)
| where RemoteUrl  == `"$suspiciousUrl`"
| summarize ConnectionsCount = count() by MachineId"

$queryUrl = "https://api.security.microsoft.com/api/advancedqueries/run"

$queryBody = ConvertTo-Json -InputObject @{ 'Query' = $query }
$queryResponse = Invoke-WebRequest -Method Post -Uri $queryUrl -Headers $headers -Body $queryBody -ErrorAction Stop
$response =  ($queryResponse | ConvertFrom-Json).Results
$response
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/exposed-apis-list"} -->
## サポート対象 Microsoft Defender for Endpoint API - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-list
- Service: defender-endpoint / reference
- Article date: 2025-03-21
- Summary: API 呼び出しを作成できる、サポートされている特定のMicrosoft Defender for Endpoint エンティティについて説明します。

重要

高度なハンティング機能は、Defender for Businessには含まれていません。

### エンドポイント URI とバージョン管理

#### エンドポイント URI

>
> サービス ベース URI は次のとおりです。 https://api.security.microsoft.com
>
> クエリ ベースの OData には、'/api' プレフィックスがあります。 たとえば、アラートを取得するには、 に GET 要求を送信できます。 https://api.security.microsoft.com/api/alerts

#### バージョン管理

>
> API では、バージョン管理がサポートされています。
>
>
> >
> > 現在のバージョンは **V1.0 です**。 特定のバージョンを使用するには、次の形式を使用します: `https://api.security.microsoft.com/api/{Version}`。 例: `https://api.security.microsoft.com/api/v1.0/alerts`
>
>
> バージョン ( `https://api.security.microsoft.com/api/alerts`など) を指定しない場合は、最新バージョンにアクセスします。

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

に対して API 呼び出しを実行できる個々のサポートされるエンティティと、HTTP 要求値、要求ヘッダー、予想される応答などの詳細について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/exposed-apis-odata-samples"} -->
## Microsoft Defender for Endpointを使用した OData クエリ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples
- Service: defender-endpoint / reference
- Article date: 2025-05-20
- Summary: これらの Open Data Protocol (OData) クエリの例を使用して、Microsoft Defender for Endpointのデータ アクセス プロトコルに役立ちます。

重要

高度なハンティング機能は、Microsoft Defender for Businessには含まれていません。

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

OData クエリに慣れていない場合は、「[OData V4 クエリ](https://www.odata.org/documentation/)」を参照してください。

すべてのプロパティがフィルター可能なわけではありません。

### $filterをサポートするプロパティ

- [アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts): `alertCreationTime`、 `lastUpdateTime`、 `incidentId`、`InvestigationId`、 `status`、 `severity`、 `category`。
- [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine): `ComputerDnsName`、 `LastSeen`、 `exposureLevel`、 `HealthStatus`、 `OsPlatform`、 `onboardingStatus`、 `RiskScore`、 `RbacGroupId`。
- [MachineAction](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction): `Status`、 `MachineId`、 `Type`、 `Requestor`、 `CreationDateTimeUtc`。
- [インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator): `indicatorValue`、 `indicatorType`、 `creationTimeDateTimeUtc`、 `createdBy`、 `severity`、 `action`。

#### 例 1

関連する証拠を含む 10 件の最新のアラートを取得します。

```http
HTTP GET  https://api.security.microsoft.com/api/alerts?$top=10&$expand=evidence
```

##### 応答

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Alerts",
    "value": [
        {
            "id": "da637472900382838869_1364969609",
            "incidentId": 1126093,
            "investigationId": null,
            "assignedTo": null,
            "severity": "Low",
            "status": "New",
            "classification": null,
            "determination": null,
            "investigationState": "Queued",
            "detectionSource": "WindowsDefenderAtp",
            "detectorId": "17e10bbc-3a68-474a-8aad-faef14d43952",
            "category": "Execution",
            "threatFamilyName": null,
            "title": "Low-reputation arbitrary code executed by signed executable",
            "description": "Binaries signed by Microsoft can be used to run low-reputation arbitrary code. This technique hides the execution of malicious code within a trusted process. As a result, the trusted process might exhibit suspicious behaviors, such as opening a listening port or connecting to a command-and-control (C&C) server.",
            "alertCreationTime": "2021-01-26T20:33:57.7220239Z",
            "firstEventTime": "2021-01-26T20:31:32.9562661Z",
            "lastEventTime": "2021-01-26T20:31:33.0577322Z",
            "lastUpdateTime": "2021-01-26T20:33:59.2Z",
            "resolvedTime": null,
            "machineId": "111e6dd8c833c8a052ea231ec1b19adaf497b625",
            "computerDnsName": "temp123.middleeast.corp.microsoft.com",
            "rbacGroupName": "A",
            "aadTenantId": "a839b112-1253-6432-9bf6-94542403f21c",
            "threatName": null,
            "mitreTechniques": [
                "T1064",
                "T1085",
                "T1220"
            ],
            "relatedUser": {
                "userName": "temp123",
                "domainName": "DOMAIN"
            },
            "comments": [
                {
                    "comment": "test comment for docs",
                    "createdBy": "secop123@contoso.com",
                    "createdTime": "2021-01-26T01:00:37.8404534Z"
                }
            ],
            "evidence": [
                {
                    "entityType": "User",
                    "evidenceCreationTime": "2021-01-26T20:33:58.42Z",
                    "sha1": null,
                    "sha256": null,
                    "fileName": null,
                    "filePath": null,
                    "processId": null,
                    "processCommandLine": null,
                    "processCreationTime": null,
                    "parentProcessId": null,
                    "parentProcessCreationTime": null,
                    "parentProcessFileName": null,
                    "parentProcessFilePath": null,
                    "ipAddress": null,
                    "url": null,
                    "registryKey": null,
                    "registryHive": null,
                    "registryValueType": null,
                    "registryValue": null,
                    "accountName": "name",
                    "domainName": "DOMAIN",
                    "userSid": "S-1-5-21-11111607-1111760036-109187956-75141",
                    "aadUserId": "11118379-2a59-1111-ac3c-a51eb4a3c627",
                    "userPrincipalName": "temp123@microsoft.com",
                    "detectionStatus": null
                },
                {
                    "entityType": "Process",
                    "evidenceCreationTime": "2021-01-26T20:33:58.6133333Z",
                    "sha1": "ff836cfb1af40252bd2a2ea843032e99a5b262ed",
                    "sha256": "a4752c71d81afd3d5865d24ddb11a6b0c615062fcc448d24050c2172d2cbccd6",
                    "fileName": "rundll32.exe",
                    "filePath": "C:\\Windows\\SysWOW64",
                    "processId": 3276,
                    "processCommandLine": "rundll32.exe  c:\\temp\\suspicious.dll,RepeatAfterMe",
                    "processCreationTime": "2021-01-26T20:31:32.9581596Z",
                    "parentProcessId": 8420,
                    "parentProcessCreationTime": "2021-01-26T20:31:32.9004163Z",
                    "parentProcessFileName": "rundll32.exe",
                    "parentProcessFilePath": "C:\\Windows\\System32",
                    "ipAddress": null,
                    "url": null,
                    "registryKey": null,
                    "registryHive": null,
                    "registryValueType": null,
                    "registryValue": null,
                    "accountName": null,
                    "domainName": null,
                    "userSid": null,
                    "aadUserId": null,
                    "userPrincipalName": null,
                    "detectionStatus": "Detected"
                },
                {
                    "entityType": "File",
                    "evidenceCreationTime": "2021-01-26T20:33:58.42Z",
                    "sha1": "8563f95b2f8a284fc99da44500cd51a77c1ff36c",
                    "sha256": "dc0ade0c95d6db98882bc8fa6707e64353cd6f7767ff48d6a81a6c2aef21c608",
                    "fileName": "suspicious.dll",
                    "filePath": "c:\\temp",
                    "processId": null,
                    "processCommandLine": null,
                    "processCreationTime": null,
                    "parentProcessId": null,
                    "parentProcessCreationTime": null,
                    "parentProcessFileName": null,
                    "parentProcessFilePath": null,
                    "ipAddress": null,
                    "url": null,
                    "registryKey": null,
                    "registryHive": null,
                    "registryValueType": null,
                    "registryValue": null,
                    "accountName": null,
                    "domainName": null,
                    "userSid": null,
                    "aadUserId": null,
                    "userPrincipalName": null,
                    "detectionStatus": "Detected"
                }
            ]
        },
        ...
    ]
}
```

#### 例 2

2019 年 11 月 22 日 00:00:00 以降に最後に更新されたすべてのアラートを取得します。

```http
HTTP GET  https://api.security.microsoft.com/api/alerts?$filter=lastUpdateTime+ge+2019-11-22T00:00:00Z
```

##### 応答

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Alerts",
    "value": [
        {
            "id": "da637308392288907382_-880718168",
            "incidentId": 7587,
            "investigationId": 723156,
            "assignedTo": "secop123@contoso.com",
            "severity": "Low",
            "status": "New",
            "classification": "TruePositive",
            "determination": null,
            "investigationState": "Queued",
            "detectionSource": "WindowsDefenderAv",
            "category": "SuspiciousActivity",
            "threatFamilyName": "Meterpreter",
            "title": "Suspicious 'Meterpreter' behavior was detected",
            "description": "Malware and unwanted software are undesirable applications that perform annoying, disruptive, or harmful actions on affected machines. Some of these undesirable applications can replicate and spread from one machine to another. Others are able to receive commands from remote attackers and perform activities associated with cyber attacks.\n\nA malware is considered active if it is found running on the machine or it already has persistence mechanisms in place. Active malware detections are assigned higher severity ratings.\n\nBecause this malware was active, take precautionary measures and check for residual signs of infection.",
            "alertCreationTime": "2020-07-20T10:53:48.7657932Z",
            "firstEventTime": "2020-07-20T10:52:17.6654369Z",
            "lastEventTime": "2020-07-20T10:52:18.1362905Z",
            "lastUpdateTime": "2020-07-20T10:53:50.19Z",
            "resolvedTime": null,
            "machineId": "12ee6dd8c833c8a052ea231ec1b19adaf497b625",
            "computerDnsName": "temp123.middleeast.corp.microsoft.com",
            "rbacGroupName": "MiddleEast",
            "aadTenantId": "a839b112-1253-6432-9bf6-94542403f21c",
            "threatName": null,
            "mitreTechniques": [
                "T1064",
                "T1085",
                "T1220"
            ],
            "relatedUser": {
                "userName": "temp123",
                "domainName": "DOMAIN"
            },
            "comments": [
                {
                    "comment": "test comment for docs",
                    "createdBy": "secop123@contoso.com",
                    "createdTime": "2020-07-21T01:00:37.8404534Z"
                }
            ],
            "evidence": []
        }
        ...
    ]
}
```

#### 例 3

'High' 'RiskScore' のすべてのデバイスを取得します。

```http
HTTP GET  https://api.security.microsoft.com/api/machines?$filter=riskScore+eq+'High'
```

##### 応答

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Machines",
    "value": [
        {
            "id": "1e5bc9d7e413ddd7902c2932e418702b84d0cc07",
            "computerDnsName": "mymachine1.contoso.com",
            "firstSeen": "2018-08-02T14:55:03.7791856Z",
            "lastSeen": "2021-01-25T07:27:36.052313Z",
            "osPlatform": "Windows10" "Windows11",
            "osProcessor": "x64",
            "version": "1901",
            "lastIpAddress": "10.166.113.46",
            "lastExternalIpAddress": "167.220.203.175",
            "osBuild": 19042,
            "healthStatus": "Active",
            "deviceValue": "Normal",
            "rbacGroupName": "The-A-Team",
            "riskScore": "High",
            "exposureLevel": "Low",
            "aadDeviceId": "fd2e4d29-7072-4195-aaa5-1af139b78028",
            "machineTags": [
                "Tag1",
                "Tag2"
            ],
            "ipAddresses": [
                {
                    "ipAddress": "10.166.113.47",
                    "macAddress": "8CEC4B897E73",
                    "operationalStatus": "Up"
                },
                {
                    "ipAddress": "2a01:110:68:4:59e4:3916:3b3e:4f96",
                    "macAddress": "8CEC4B897E73",
                    "operationalStatus": "Up"
                }
            ]
        },
        ...
    ]
}
```

#### 例 4

'HealthStatus' が 'Active' と等しくない上位 100 台のデバイスを取得します。

```http
HTTP GET  https://api.security.microsoft.com/api/machines?$filter=healthStatus+ne+'Active'&$top=100
```

##### 応答

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Machines",
    "value": [
        {
            "id": "1e5bc9d7e413ddd7902c2932e418702b84d0cc07",
            "computerDnsName": "mymachine1.contoso.com",
            "firstSeen": "2018-08-02T14:55:03.7791856Z",
            "lastSeen": "2021-01-25T07:27:36.052313Z",
            "osPlatform": "Windows10",
            "osProcessor": "x64",
            "version": "1901",
            "lastIpAddress": "10.166.113.46",
            "lastExternalIpAddress": "167.220.203.175",
            "osBuild": 19042,
            "healthStatus": "Active",
            "deviceValue": "Normal",
            "rbacGroupName": "The-A-Team",
            "riskScore": "Low",
            "exposureLevel": "Low",
            "aadDeviceId": "fd2e4d29-7072-4195-aaa5-1af139b78028",
            "machineTags": [
                "Tag1",
                "Tag2"
            ],
            "ipAddresses": [
                {
                    "ipAddress": "10.166.113.47",
                    "macAddress": "8CEC4B897E73",
                    "operationalStatus": "Up"
                },
                {
                    "ipAddress": "2a01:110:68:4:59e4:3916:3b3e:4f96",
                    "macAddress": "8CEC4B897E73",
                    "operationalStatus": "Up"
                }
            ]
        },
        ...
    ]
}
```

#### 例 5

2018 年 10 月 20 日以降に最後に表示されたすべてのデバイスを取得します。

```http
HTTP GET  https://api.security.microsoft.com/api/machines?$filter=lastSeen gt 2018-08-01Z
```

##### 応答

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Machines",
    "value": [
        {
            "id": "1e5bc9d7e413ddd7902c2932e418702b84d0cc07",
            "computerDnsName": "mymachine1.contoso.com",
            "firstSeen": "2018-08-02T14:55:03.7791856Z",
            "lastSeen": "2021-01-25T07:27:36.052313Z",
            "osPlatform": "Windows10",
            "osProcessor": "x64",
            "version": "1901",
            "lastIpAddress": "10.166.113.46",
            "lastExternalIpAddress": "167.220.203.175",
            "osBuild": 19042,
            "healthStatus": "Active",
            "deviceValue": "Normal",
            "rbacGroupName": "The-A-Team",
            "riskScore": "Low",
            "exposureLevel": "Low",
            "aadDeviceId": "fd2e4d29-7072-4195-aaa5-1af139b78028",
            "machineTags": [
                "Tag1",
                "Tag2"
            ],
            "ipAddresses": [
                {
                    "ipAddress": "10.166.113.47",
                    "macAddress": "8CEC4B897E73",
                    "operationalStatus": "Up"
                },
                {
                    "ipAddress": "2a01:110:68:4:59e4:3916:3b3e:4f96",
                    "macAddress": "8CEC4B897E73",
                    "operationalStatus": "Up"
                }
            ]
        },
        ...
    ]
}
```

#### 例 6

ユーザーがMicrosoft Defender for Endpointを使用して作成Analyst@examples.onmicrosoft.comウイルス対策スキャンを取得します。

```http
HTTP GET  https://api.security.microsoft.com/api/machineactions?$filter=requestor eq 'Analyst@contoso.com' and type eq 'RunAntiVirusScan'
```

##### 応答

```json
json{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#MachineActions",
    "value": [
        {
            "id": "2e9da30d-27f6-4208-81f2-9cd3d67893ba",
            "type": "RunAntiVirusScan",
            "scope": "Full",
            "requestor": "Analyst@contoso.com",
            "requestorComment": "Check machine for viruses due to alert 3212",
            "status": "Succeeded",
            "machineId": "f46b9bb259ed4a7fb9981b73510e3cc7aa81ec1f",
            "computerDnsName": "desktop-39g9tgl",
            "creationDateTimeUtc": "2018-12-04T12:18:27.1293487Z",
            "lastUpdateTimeUtc": "2018-12-04T12:18:57.5511934Z",
            "relatedFileInfo": null
        },
        ...
    ]
}
```

#### 例 7

特定のデバイスの開いているアラートの数を取得します。

```http
HTTP GET  https://api.security.microsoft.com/api/machines/123321d0c675eaa415b8e5f383c6388bff446c62/alerts/$count?$filter=status ne 'Resolved'
```

##### 応答

```json
4
```

#### 例 8

`mymachine`以降の 'computerDnsName' を持つすべてのデバイスを取得します。

```http
HTTP GET  https://api.security.microsoft.com/api/machines?$filter=startswith(computerDnsName,'mymachine')
```

##### 応答

```json
json{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Machines",
    "value": [
        {
            "id": "1e5bc9d7e413ddd7902c2932e418702b84d0cc07",
            "computerDnsName": "mymachine1.contoso.com",
            "firstSeen": "2018-08-02T14:55:03.7791856Z",
            "lastSeen": "2021-01-25T07:27:36.052313Z",
            "osPlatform": "Windows10",
            "osProcessor": "x64",
            "version": "1901",
            "lastIpAddress": "10.166.113.46",
            "lastExternalIpAddress": "167.220.203.175",
            "osBuild": 19042,
            "healthStatus": "Active",
            "deviceValue": "Normal",
            "rbacGroupName": "The-A-Team",
            "riskScore": "Low",
            "exposureLevel": "Low",
            "aadDeviceId": "fd2e4d29-7072-4195-aaa5-1af139b78028",
            "machineTags": [
                "Tag1",
                "Tag2"
            ],
            "ipAddresses": [
                {
                    "ipAddress": "10.166.113.47",
                    "macAddress": "8CEC4B897E73",
                    "operationalStatus": "Up"
                },
                {
                    "ipAddress": "2a01:110:68:4:59e4:3916:3b3e:4f96",
                    "macAddress": "8CEC4B897E73",
                    "operationalStatus": "Up"
                }
            ]
        },
        ...
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/fetch-alerts-mssp"} -->
## MSSPの顧客テナントからMicrosoft Defenderアラートを取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/fetch-alerts-mssp
- Service: defender-endpoint / reference
- Article date: 2026-09-21
- Summary: MSSPが対応するSIEM統合やMicrosoft GraphセキュリティAPIを用いて、顧客テナントからMicrosoft Defenderアラートを取得する方法を学びましょう。

注:

本記事ではマネージドセキュリティサービスプロバイダー(MSSP)が構成を行います。 各顧客テナントのMicrosoft Entra管理者が必要なアプリケーション同意を与えます。

MSSPは、サポートされたセキュリティ情報・イベント管理(SIEM)統合やMicrosoft GraphセキュリティAPIを用いて、顧客テナントからMicrosoft Defenderアラートを取得することができます。 各顧客テナントごとに個別に認可を設定してください。

### アラート取得方法を選択します

あなたのセキュリティ運用プラットフォームに合った方法を選択してください:

- **SIEM統合**:サポートされているコネクタを使ってMicrosoft Defender XDRインシデントとそれに関連するアラートを取り込みます。 一部の統合はストリーミングイベントデータもサポートしています。
- **Microsoft GraphセキュリティAPI**:MSSP管理のマルチテナントアプリケーションを使用して、各顧客テナントから直接アラートを取得します。

### SIEMを通じてインシデントやアラートを取得する

「[Microsoft Defender XDRとのSIEMツールの統合](https://learn.microsoft.com/ja-jp/defender-xdr/configure-siem-defender)」に従って、対応する統合を選択し設定してください。 各顧客テナントのコネクタ認証を完成させてください。

サポートされている統合は、Microsoft Defender XDR インシデントREST APIまたはMicrosoft Defender XDR Streaming APIを使用します。 レガシーのDefender for Endpoint SIEM APIに依存した新しい統合は設定しないでください。 移行情報については、「[MDE SIEM API から Microsoft Defender XDR アラート API への移行](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-siem)」を参照してください。

### Microsoft GraphセキュリティAPIを通じてアラートを取得する

無人MSSPサービスやSIEMコネクタにはアプリケーションレベルの認可を使用します。 アプリケーションレベルの認可では、アプリケーション権限によってアプリケーションがアクセスできるセキュリティデータを決定します。

#### 前提条件

APIアクセスを設定する前に、以下の点を確認してください:

- MSSPのMicrosoft Entraテナントに登録されたアプリケーション。 任意の **組織ディレクトリから「アカウント**」を選択して、アプリケーションをマルチテナントとして設定します。
- Microsoft Graph `SecurityAlert.Read.All` アプリケーション権限、アラート取得のための最も権限が低い権限です。
- アプリケーションの認証資格情報です。 本番環境では、可能であればクライアントシークレットの代わりに証明書やフェデレーテッド認証情報を使用してください。
- 各顧客テナントにはMicrosoft Entra管理者がいて、要求された権限を確認し、テナント全体の管理者権限を付与できます。

#### Microsoft Graphアクセスの設定

MSSPアプリケーションを設定し、各顧客テナントで認証します:

1. [Microsoft Entra ID にアプリケーションを登録します](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)。 サポートアカウント **タイプ**については、 **任意の組織ディレクトリ内のアカウント**を選択し、 **アプリケーション(クライアント)ID**を記録します。
2. [Microsoft Graphアプリケーション権限を追加](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-access-web-apis#add-permissions-to-access-microsoft-graph)し、`SecurityAlert.Read.All`を選択します。 [alerts_v2権限のリスト](https://learn.microsoft.com/ja-jp/graph/api/security-list-alerts_v2#permissions)では、この権限がアラート取得のための最も権限の低いアプリケーション権限として示されています。
3. 申請書に[証明書やフェデレーテッド認証](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials)を追加してください。 組織のシークレット管理プロセスを活用して認証情報を保護しましょう。
4. 各顧客テナントの認可管理者に、アプリケーションに対する [テナント全体の管理者同意](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/grant-admin-consent) を依頼してください。 同意は入居者ごとに異なり、申請で追加の許可が求められた場合は再度許可が必要です。

    管理者は以下のテナント固有の同意URLを使用できます:

    `https://login.microsoftonline.com/<customer-tenant-id>/adminconsent?client_id=<application-client-id>`
5. [OAuth 2.0のクライアント認証フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)を使って、顧客テナントからアプリケーショントークンを要求してください。 `https://graph.microsoft.com/.default`をスコープとして使ってください。
6. `GET https://graph.microsoft.com/v1.0/security/alerts_v2`へのリクエストでトークンをベアラートークンとして送ります。 サポートされているフィルター、ページ番号、応答の詳細、例についてはリスト [alerts_v2](https://learn.microsoft.com/ja-jp/graph/api/security-list-alerts_v2)を参照してください。
7. 各顧客テナントごとに同意とトークン取得の手順を繰り返します。 各顧客テナントIDをコネクタ構成とともに保存し、トークンリクエストが正しいテナントエンドポイントを使えるようにします。

### レガシーSIEM API統合を特定する

レガシーセットアップでは[LoginBrowser.psm1モジュール](https://github.com/shawntabrizi/Microsoft-Authentication-with-PowerShell-and-MSAL/blob/master/Authorization%20Code%20Grant%20Flow/LoginBrowser.psm1)と`MsspTokensAcquisition.ps1`というスクリプトを使って、廃止されたAzure Active Directoryグラフ(Azure AD Graph)リソースの委任トークンを要求していました。 このフローは新しい統合には使わないでください。 既存のコネクタに以下のスクリプトが含まれている場合は、対応するSIEM統合かMicrosoft GraphセキュリティAPIに移行してください。

注:

サンプルはレガシーコネクタの特定を目的としてのみ保管されています。 廃止されたコンポーネントを使用しており、サポートされていない実装です。

1. 既存のコネクタとこのレガシースクリプトを比較してください:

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

`https://graph.windows.net`、委任されたリフレッシュトークン、外部ブラウザモジュールの使用によりレガシーフローが特定されます。 スクリプトを実行したり、PowerShellの実行ポリシーを弱めてサポートしないでください。

レガシーの**SIEM**ページと**Authorizeアプリケーション**アクションは、非推奨のDefender for Endpoint SIEM APIにのみ適用されました。 現在のSIEMコネクタやMicrosoft Graph連携は、代わりにMicrosoft Entraアプリケーションコンセントを使用しています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/files"} -->
## ファイル リソースの種類 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/files
- Service: defender-endpoint / reference
- Article date: 2025-11-12
- Summary: ファイルに関連する最近のMicrosoft Defender for Endpointアラートを取得します。

### プロパティ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| sha1 | 文字列 | ファイル コンテンツの Sha1 ハッシュ |
| sha256 | 文字列 | ファイル コンテンツの Sha256 ハッシュ |
| globalPrevalence | Null 許容長 | organization全体のファイルの普及率 |
| globalFirstObserved | DateTimeOffset | ファイルが初めて観察されたとき |
| globalLastObserved | DateTimeOffset | ファイルが最後に観察された時刻 |
| size | Null 許容長 | ファイルのサイズ |
| Filetype | 文字列 | ファイルの種類 |
| isPeFile | ブール値 | ファイルが移植可能な実行可能ファイルである場合は true ( `DLL`、 `EXE`など) |
| filePublisher | 文字列 | ファイル発行元 |
| fileProductName | 文字列 | 製品名 |
| 署名 | 文字列 | ファイル署名者 |
| 発行者 | 文字列 | ファイル発行者 |
| signerHash | 文字列 | 署名証明書のハッシュ |
| isValidCertificate | ブール値 | Microsoft Defender for Endpoint エージェントによって証明書の署名が正常に検証されました |
| determinationType | 文字列 | ファイルの決定タイプ |
| determinationValue | 文字列 | 判定値 |

### Json 表現

```json
{
    "sha1": "4388963aaa83afe2042a46a3c017ad50bdcdafb3",
    "sha256": "413c58c8267d2c8648d8f6384bacc2ae9c929b2b96578b6860b5087cd1bd6462",
    "globalPrevalence": 180022,
    "globalFirstObserved": "2017-09-19T03:51:27.6785431Z",
    "globalLastObserved": "2020-01-06T03:59:21.3229314Z",
    "size": 22139496,
    "fileType": "APP",
    "isPeFile": true,
    "filePublisher": "CHENGDU YIWO Tech Development Co., Ltd.",
    "fileProductName": "EaseUS MobiSaver for Android",
    "signer": "CHENGDU YIWO Tech Development Co., Ltd.",
    "issuer": "VeriSign Class 3 Code Signing 2010 CA",
    "signerHash": "6c3245d4a9bc0244d99dff27af259cbbae2e2d16",
    "isValidCertificate": false,
    "determinationType": "Pua",
    "determinationValue": "PUA:Win32/FusionCore"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/find-machine-info-by-ip"} -->
## 内部 IP API でデバイス情報を検索する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/find-machine-info-by-ip
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: この API を使用して、内部 IP による特定のタイムスタンプに関するデバイス エントリの検索に関連する呼び出しを作成します。

内部 IP でデバイスを検索します。

タイムスタンプは過去 30 日以内である必要があります。

### アクセス許可

この API を呼び出すには、次のアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |

### HTTP 要求

```http
GET /api/machines/find(timestamp={time},key={IP})
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、マシンが存在する場合 - 200 OK。 マシンが見つからない場合 - 404 が見つかりません。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://graph.microsoft.com/testwdatppreview/machines/find(timestamp=2018-06-19T10:00:00Z,key='10.166.93.61')
Content-type: application/json
```

#### 応答の例

応答の例を下に示します。

応答は、タイムスタンプの 16 分前と後にこの IP アドレスを報告したすべてのデバイスの一覧を返します。

```json
HTTP/1.1 200 OK
Content-type: application/json
{
    "@odata.context": "https://graph.microsoft.com/testwdatppreview/$metadata#Machines",
    "value": [
        {
            "id": "04c99d46599f078f1c3da3783cf5b95f01ac61bb",
            "computerDnsName": "",
            "firstSeen": "2017-07-06T01:25:04.9480498Z",
            "osPlatform": "Windows10",
...
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/find-machines-by-ip"} -->
## 内部 IP API でデバイスを検索する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/find-machines-by-ip
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: 特定のタイムスタンプの 15 分前と後の時間範囲で、要求された内部 IP で表示されるデバイスを検索します

### API の説明

特定のタイムスタンプの 15 分前と後の時間範囲で、要求された内部 IP で見られる [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) を検索します。

### 制限事項

- 指定されたタイムスタンプは、過去 30 日間である必要があります。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- 応答には、デバイス グループの設定に基づいてユーザーがアクセスできるデバイスのみが含まれます。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。
- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- 応答には、デバイス グループの設定に基づいてユーザーがアクセスできるデバイスのみが含まれます。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.ReadWrite | 'マシン情報の読み取りと書き込み' |

### HTTP 要求

```http
GET /api/machines/findbyip(ip='{IP}',timestamp={TimeStamp})
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合 - 応答本文のマシンの一覧で 200 OK。 タイムスタンプが過去 30 日から 400 不正な要求に含まれていない場合。

### 例

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/machines/findbyip(ip='10.248.240.38',timestamp=2019-09-22T08:44:05Z)
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/find-machines-by-tag"} -->
## タグ API でデバイスを検索する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/find-machines-by-tag
- Service: defender-endpoint / reference
- Article date: 2021-02-02
- Summary: 特定のタグを含むすべてのデバイスを検索する

### API の説明

タグで [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) を検索 [します](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags)。

`startswith` クエリがサポートされています。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- 応答には、デバイス グループの設定に基づいてユーザーがアクセスできるデバイスのみが含まれます。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。
- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「[ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- 応答には、デバイス グループの設定に基づいてユーザーがアクセスできるデバイスのみが含まれます。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.ReadWrite | 'マシン情報の読み取りと書き込み' |

### HTTP 要求

```http
GET /api/machines/findbytag?tag={tag}&useStartsWithFilter={true/false}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求 URI パラメーター

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| タグ | String | タグ名。 **必須**。 |
| useStartsWithFilter | ブール値 | true に設定すると、検索では、クエリで指定されたタグで始まるタグ名を持つすべてのデバイスが検索されます。 既定は false です。 **オプション**。 |

### 要求本文

Empty

### 応答

成功した場合 - 応答本文のマシンの一覧で 200 OK。

### 例

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/machines/findbytag?tag=testTag&useStartsWithFilter=true
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-agent-details"} -->
## ID でスキャン エージェントを取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-agent-details
- Service: defender-endpoint / reference
- Article date: 2025-11-10
- Summary: "Get-Agent-Details" API の使用方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

指定したエージェントの詳細を ID で取得します。

### 制限事項

- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- データを表示するには、ユーザーが少なくとも次のロールのアクセス許可を持っている必要があります: `ViewData` または `TvmViewData`。 詳細については、「[ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.Read.All | すべてのスキャン情報を読み取る。 |
| 委任 (職場または学校のアカウント) | Machine.Read.All | すべてのスキャン情報を読み取る。 |

### HTTP 要求

```http
GET /api/DeviceAuthenticatedScanAgents
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは、指定されたエージェントの詳細を含む 200 - OK 応答コードを返します。

### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/DeviceAuthenticatedScanAgents/7f3d76a6976818553e996875dc91f55df6b26625
```

### 応答の例

```json
{
"@odata.context": "https://api.security.microsoft.com/api/$metadata#DeviceAuthenticatedScanAgents/$entity",
    "value": [
    {
    "id": "47df41a0c-asad-4fd6d3-bbea-a93dbc0bfcaa_4edd75b2407a5b64d704b4e53d74f15",
    "machineId": "4ejh675b240118fbehiuiy5b64d704b4e53d15",
    "lastSeen": "2022-05-08T12:18:41.538203Z",
    "computerDnsName": "TEST_DOMAIN",
    "AssignedApplicationId": "9E0FA0EB-0A51-4357-9C87-C21BFBE07571",
    "ScannerSoftwareVersion": "7.1.1",
    "LastCommandExecutionTimestamp": "2022-05-08T12:18:41.538203Z",
    "mdeClientVersion": "10.8295.22621.1195"
    },
   ]
}

```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-alert-info-by-id"} -->
## ID API でアラート情報を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-alert-info-by-id
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: ID によるアラート情報の取得 API を使用して、Microsoft Defender for Endpoint内の ID によって特定のアラートを取得する方法について説明します。

### API の説明

ID で特定の [アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts) を取得します。

### 制限事項

- 構成した保有期間に応じて、最後に更新されたアラートを取得できます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、アラートに関連付けられているデバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Alert.ReadWrite.All | 'すべてのアラートの読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Alert.ReadWrite | 'アラートの読み取りと書き込み' |

### HTTP 要求

```http
GET /api/alerts/{id}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは 200 OK と応答本文の [アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts) エンティティを返します。 指定した ID を持つアラートが見つからなかった場合 - 404 Not Found。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-alert-related-domain-info"} -->
## アラート関連のドメイン情報を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-alert-related-domain-info
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: Microsoft Defender for Endpointを使用して、特定のアラートに関連するすべてのドメインを取得します。

### API の説明

特定のアラートに関連するすべてのドメインを取得します。

### 制限事項

- 構成した保有期間に応じて、最後に更新されたアラートに対してクエリを実行できます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、アラートに関連付けられているデバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可を選択する方法の詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Url。Read.All | 'URL の読み取り' |
| 委任 (職場または学校のアカウント) | Url。Read.All | 'URL の読み取り' |

### HTTP 要求

```http
GET /api/alerts/{id}/domains
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、アラートとドメインが存在する場合 - 200 OK。 アラートが見つからない場合 - 404 が見つかりません。

### 例

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/alerts/636688558380765161_2136280442/domains
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/$metadata#Domains",
    "value": [
        {
            "host": "www.example.com"
        },
        {
            "host": "www.example2.com"
        }
        ...
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-alert-related-files-info"} -->
## アラート関連のファイル情報を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-alert-related-files-info
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: Microsoft Defender for Endpointを使用して、特定のアラートに関連するすべてのファイルを取得します。

### API の説明

特定のアラートに関連するすべてのファイルを取得します。

### 制限事項

- 構成した保有期間に応じて、最後に更新されたアラートに対してクエリを実行できます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です (詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles) 」を参照してください)
- ユーザーは、デバイス グループの設定に基づいて、アラートに関連付けられているデバイスにアクセスできる必要があります (詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups) 」を参照してください)

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | File.Read.All | 'ファイル プロファイルの読み取り' |
| 委任 (職場または学校のアカウント) | File.Read.All | 'ファイル プロファイルの読み取り' |

### HTTP 要求

```http
GET /api/alerts/{id}/files
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、アラートとファイルが存在する場合 - 200 OK。 アラートが見つからない場合 - 404 が見つかりません。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/alerts/636688558380765161_2136280442/files
```

#### 応答の例

以下は、応答の例です。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Files",
    "value": [
        {
            "sha1": "f2a00fd2f2de1be0214b8529f1e9f67096c1aa70",
            "sha256": "dcd71ef5fff4362a9f64cf3f96f14f2b11d6f428f3badbedcb9ff3361e7079aa",
            "md5": "8d5b7cc9a832e21d22503057e1fec8e9",
            "globalPrevalence": 29,
            "globalFirstObserved": "2019-03-23T23:54:06.0135204Z",
            "globalLastObserved": "2019-04-23T00:43:20.0489831Z",
            "size": 113984,
            "fileType": null,
            "isPeFile": true,
            "filePublisher": "Microsoft Corporation",
            "fileProductName": "Microsoft&copy; Windows&copy; Operating System",
            "signer": "Microsoft Corporation",
            "issuer": "Microsoft Code Signing PCA",
            "signerHash": "9dc17888b5cfad98b3cb35c1994e96227f061675",
            "isValidCertificate": true,
            "determinationType": "Unknown",
            "determinationValue": null
        }
        ...
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-alert-related-ip-info"} -->
## アラート関連の IP の情報を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-alert-related-ip-info
- Service: defender-endpoint / reference
- Article date: 2025-11-04
- Summary: Microsoft Defender for Endpointを使用して、特定のアラートに関連するすべての IP を取得します。

### API の説明

特定のアラートに関連するすべての IP を取得します。

### 制限事項

- 構成した保有期間に応じて、最後に更新されたアラートに対してクエリを実行できます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「[ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、アラートに関連付けられているデバイスにアクセスできる必要があります。 詳細については、「[デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Ip.Read.All | 'IP アドレス プロファイルの読み取り' |
| 委任 (職場または学校のアカウント) | Ip.Read.All | 'IP アドレス プロファイルの読み取り' |

### HTTP 要求

```http
GET /api/alerts/{id}/ips
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、アラートと IP が存在する場合 - 200 OK。 アラートが見つからない場合 - 404 が見つかりません。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/alerts/636688558380765161_2136280442/ips
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/$metadata#Ips",
    "value": [
                {
                    "id": "104.80.104.128"
                },
                {
                    "id": "23.203.232.228
                }
                ...
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-alert-related-machine-info"} -->
## アラート関連のコンピューター情報を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-alert-related-machine-info
- Service: defender-endpoint / reference
- Article date: 2025-11-04
- Summary: Microsoft Defender for Endpointを使用して、特定のアラートに関連するすべてのデバイスを取得します。

### API の説明

特定のアラートに関連する [デバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) を取得します。

### 制限事項

- 構成した保有期間に応じて、最後に更新されたアラートに対してクエリを実行できます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、アラートに関連付けられているデバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.Read.All | 'すべてのマシン情報を読み取る' |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.Read | 'マシン情報の読み取り' |
| 委任 (職場または学校のアカウント) | Machine.ReadWrite | 'マシン情報の読み取りと書き込み' |

### HTTP 要求

```http
GET /api/alerts/{id}/machine
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、アラートとデバイスが存在する場合 - 200 OK。 アラートが見つからない場合、またはデバイスが見つからない場合 - 404 が見つかりません。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/alerts/636688558380765161_2136280442/machine
```

#### 応答の例

応答の例を下に示します。

```json
{
    "id": "1e5bc9d7e413ddd7902c2932e418702b84d0cc07",
    "computerDnsName": "mymachine1.contoso.com",
    "firstSeen": "2018-08-02T14:55:03.7791856Z",
    "lastSeen": "2021-01-25T07:27:36.052313Z",
    "osPlatform": "Windows10" "Windows11",
    "osProcessor": "x64",
    "version": "1901",
    "lastIpAddress": "10.166.113.46",
    "lastExternalIpAddress": "167.220.203.175",
    "osBuild": 19042,
    "healthStatus": "Active",
    "deviceValue": "Normal",
    "rbacGroupName": "The-A-Team",
    "riskScore": "Low",
    "exposureLevel": "Low",
    "aadDeviceId": "fd2e4d29-7072-4195-aaa5-1af139b78028",
    "machineTags": [
        "Tag1",
        "Tag2"
    ],
    "ipAddresses": [
        {
            "ipAddress": "10.166.113.47",
            "macAddress": "8CEC4B897E73",
            "operationalStatus": "Up"
        },
        {
            "ipAddress": "2a01:110:68:4:59e4:3916:3b3e:4f96",
            "macAddress": "8CEC4B897E73",
            "operationalStatus": "Up"
        }
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-alert-related-user-info"} -->
## アラート関連のユーザー情報を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-alert-related-user-info
- Service: defender-endpoint / reference
- Article date: 2025-11-04
- Summary: アラート関連のユーザー情報の取得 API を使用して、Microsoft Defender for Endpointの特定のアラートに関連するユーザーを取得する方法について説明します。

### API の説明

特定のアラートに関連するユーザーを取得します。

### 制限事項

- 構成した保有期間に応じて、最後に更新されたアラートに対してクエリを実行できます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です (詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles) 」を参照してください)
- ユーザーは、デバイス グループの設定に基づいて、アラートに関連付けられているデバイスにアクセスできる必要があります (詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups) 」を参照してください)。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | User.Read.All | 'ユーザー プロファイルの読み取り' |
| 委任 (職場または学校のアカウント) | User.Read.All | 'ユーザー プロファイルの読み取り' |

### HTTP 要求

```http
GET /api/alerts/{id}/user
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、アラートとユーザーが存在する場合 - 本文のユーザーで 200 OK。 アラートまたはユーザーが見つからない場合 - 404 が見つかりません。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/alerts/636688558380765161_2136280442/user
```

#### 応答の例

以下は、応答の例です。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Users/$entity",
    "id": "contoso\\user1",
    "accountName": "user1",
    "accountDomain": "contoso",
    "accountSid": "S-1-5-21-72051607-1745760036-109187956-93922",
    "firstSeen": "2019-12-08T06:33:39Z",
    "lastSeen": "2020-01-05T06:58:34Z",
    "mostPrevalentMachineId": "0111b647235c26159bec3e5eb6c8c3a0cc3ab766",
    "leastPrevalentMachineId": "0111b647235c26159bec3e5eb6c8c3a0cc3ab766",
    "logonTypes": "Network",
    "logOnMachinesCount": 1,
    "isDomainAdmin": false,
    "isOnlyNetworkUser": false
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-alerts"} -->
## アラート API の一覧表示 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-alerts
- Service: defender-endpoint / reference
- Article date: 2025-11-04
- Summary: List alerts API を使用して、Microsoft Defender for Endpoint内のアラートのコレクションを取得する方法について説明します。

### API の説明

アラートのコレクションを取得します。

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

- `$filter`次のプロパティを使用します。
    - `alertCreationTime`
    - `lastUpdateTime`
    - `incidentId`
    - `InvestigationId`
    - `id`
    - `asssignedTo`
    - `detectionSource`
    - `lastEventTime`
    - `status`
    - `severity`
    - `category`
- `$top` 最大値が 10,000 です。
- `$skip`
- `$expand` の `evidence`。

Microsoft Defender for Endpointを使用した [OData クエリの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)例を参照してください。

### 制限事項

- 構成した保有期間に応じて、最後に更新されたアラートを取得できます。
- 最大ページ サイズは 10,000 です。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーは、少なくとも次のロールアクセス許可を持っている必要があります: `View Data`。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- 応答には、デバイス グループの設定に基づいて、ユーザーがアクセスできるデバイスに関連付けられているアラートのみが含まれます。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Alert.ReadWrite.All | `Read and write all alerts` |
| 委任 (職場または学校のアカウント) | Alert.ReadWrite | `Read and write alerts` |

### HTTP 要求

```http
GET /api/alerts
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは 200 OK と応答本文の [アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts) オブジェクトの一覧を返します。

### 例 1 - 既定値

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/alerts
```

#### 応答

ここに示す応答リストが短縮されました。 呼び出しは、アラートの完全なセットを返します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Alerts",
    "value": [
        {
            "id": "da637308392288907382_-880718168",
            "incidentId": 7587,
            "investigationId": 723156,
            "assignedTo": "secop123@contoso.com",
            "severity": "Low",
            "status": "New",
            "classification": "TruePositive",
            "determination": null,
            "investigationState": "Queued",
            "detectionSource": "WindowsDefenderAv",
            "category": "SuspiciousActivity",
            "threatFamilyName": "Meterpreter",
            "title": "Suspicious 'Meterpreter' behavior was detected",
            "description": "Malware and unwanted software are undesirable applications that perform annoying, disruptive, or harmful actions on affected machines. Some of these undesirable applications can replicate and spread from one machine to another. Others are able to receive commands from remote attackers and perform activities associated with cyber attacks.\n\nA malware is considered active if it is found running on the machine or it already has persistence mechanisms in place. Active malware detections are assigned higher severity ratings.\n\nBecause this malware was active, take precautionary measures and check for residual signs of infection.",
            "alertCreationTime": "2020-07-20T10:53:48.7657932Z",
            "firstEventTime": "2020-07-20T10:52:17.6654369Z",
            "lastEventTime": "2020-07-20T10:52:18.1362905Z",
            "lastUpdateTime": "2020-07-20T10:53:50.19Z",
            "resolvedTime": null,
            "machineId": "12ee6dd8c833c8a052ea231ec1b19adaf497b625",
            "computerDnsName": "temp123.middleeast.corp.microsoft.com",
            "rbacGroupName": "MiddleEast",
            "aadTenantId": "a839b112-1253-6432-9bf6-94542403f21c",
            "threatName": null,
            "mitreTechniques": [
                "T1064",
                "T1085",
                "T1220"
            ],
            "relatedUser": {
                "userName": "temp123",
                "domainName": "DOMAIN"
            },
            "comments": [
                {
                    "comment": "test comment for docs",
                    "createdBy": "secop123@contoso.com",
                    "createdTime": "2020-07-21T01:00:37.8404534Z"
                }
            ],
            "evidence": []
        }
        ...
    ]
}
```

### 例 2 - 関連する証拠を含む最新のアラートを 10 個取得する

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/alerts?$top=10&$expand=evidence
```

#### 応答

ここに示す応答リストが短縮されました。 呼び出しは、アラートの完全なセットを返します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Alerts",
    "value": [
        {
            "id": "da637472900382838869_1364969609",
            "incidentId": 1126093,
            "investigationId": null,
            "assignedTo": null,
            "severity": "Low",
            "status": "New",
            "classification": null,
            "determination": null,
            "investigationState": "Queued",
            "detectionSource": "WindowsDefenderAtp",
            "detectorId": "17e10bbc-3a68-474a-8aad-faef14d43952",
            "category": "Execution",
            "threatFamilyName": null,
            "title": "Low-reputation arbitrary code executed by signed executable",
            "description": "Binaries signed by Microsoft can be used to run low-reputation arbitrary code. This technique hides the execution of malicious code within a trusted process. As a result, the trusted process might exhibit suspicious behaviors, such as opening a listening port or connecting to a command-and-control (C&C) server.",
            "alertCreationTime": "2021-01-26T20:33:57.7220239Z",
            "firstEventTime": "2021-01-26T20:31:32.9562661Z",
            "lastEventTime": "2021-01-26T20:31:33.0577322Z",
            "lastUpdateTime": "2021-01-26T20:33:59.2Z",
            "resolvedTime": null,
            "machineId": "111e6dd8c833c8a052ea231ec1b19adaf497b625",
            "computerDnsName": "temp123.middleeast.corp.microsoft.com",
            "rbacGroupName": "A",
            "aadTenantId": "a839b112-1253-6432-9bf6-94542403f21c",
            "threatName": null,
            "mitreTechniques": [
                "T1064",
                "T1085",
                "T1220"
            ],
            "relatedUser": {
                "userName": "temp123",
                "domainName": "DOMAIN"
            },
            "comments": [
                {
                    "comment": "test comment for docs",
                    "createdBy": "secop123@contoso.com",
                    "createdTime": "2021-01-26T01:00:37.8404534Z"
                }
            ],
            "evidence": [
                {
                    "entityType": "User",
                    "evidenceCreationTime": "2021-01-26T20:33:58.42Z",
                    "sha1": null,
                    "sha256": null,
                    "fileName": null,
                    "filePath": null,
                    "processId": null,
                    "processCommandLine": null,
                    "processCreationTime": null,
                    "parentProcessId": null,
                    "parentProcessCreationTime": null,
                    "parentProcessFileName": null,
                    "parentProcessFilePath": null,
                    "ipAddress": null,
                    "url": null,
                    "registryKey": null,
                    "registryHive": null,
                    "registryValueType": null,
                    "registryValue": null,
                    "accountName": "name",
                    "domainName": "DOMAIN",
                    "userSid": "S-1-5-21-11111607-1111760036-109187956-75141",
                    "aadUserId": "11118379-2a59-1111-ac3c-a51eb4a3c627",
                    "userPrincipalName": "temp123@microsoft.com",
                    "detectionStatus": null
                },
                {
                    "entityType": "Process",
                    "evidenceCreationTime": "2021-01-26T20:33:58.6133333Z",
                    "sha1": "ff836cfb1af40252bd2a2ea843032e99a5b262ed",
                    "sha256": "a4752c71d81afd3d5865d24ddb11a6b0c615062fcc448d24050c2172d2cbccd6",
                    "fileName": "rundll32.exe",
                    "filePath": "C:\\Windows\\SysWOW64",
                    "processId": 3276,
                    "processCommandLine": "rundll32.exe  c:\\temp\\suspicious.dll,RepeatAfterMe",
                    "processCreationTime": "2021-01-26T20:31:32.9581596Z",
                    "parentProcessId": 8420,
                    "parentProcessCreationTime": "2021-01-26T20:31:32.9004163Z",
                    "parentProcessFileName": "rundll32.exe",
                    "parentProcessFilePath": "C:\\Windows\\System32",
                    "ipAddress": null,
                    "url": null,
                    "registryKey": null,
                    "registryHive": null,
                    "registryValueType": null,
                    "registryValue": null,
                    "accountName": null,
                    "domainName": null,
                    "userSid": null,
                    "aadUserId": null,
                    "userPrincipalName": null,
                    "detectionStatus": "Detected"
                },
                {
                    "entityType": "File",
                    "evidenceCreationTime": "2021-01-26T20:33:58.42Z",
                    "sha1": "8563f95b2f8a284fc99da44500cd51a77c1ff36c",
                    "sha256": "dc0ade0c95d6db98882bc8fa6707e64353cd6f7767ff48d6a81a6c2aef21c608",
                    "fileName": "suspicious.dll",
                    "filePath": "c:\\temp",
                    "processId": null,
                    "processCommandLine": null,
                    "processCreationTime": null,
                    "parentProcessId": null,
                    "parentProcessCreationTime": null,
                    "parentProcessFileName": null,
                    "parentProcessFilePath": null,
                    "ipAddress": null,
                    "url": null,
                    "registryKey": null,
                    "registryHive": null,
                    "registryValueType": null,
                    "registryValue": null,
                    "accountName": null,
                    "domainName": null,
                    "userSid": null,
                    "aadUserId": null,
                    "userPrincipalName": null,
                    "detectionStatus": "Detected"
                }
            ]
        },
        ...
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-all-recommendations"} -->
## すべての推奨事項を一覧表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-all-recommendations
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: organizationに影響するすべてのセキュリティに関する推奨事項の一覧を取得します。

organizationに影響するすべてのセキュリティに関する推奨事項の一覧を取得します。

### API の説明

organizationに影響を与えるセキュリティに関するすべての推奨事項に関する情報を返します。

*Url：* GET:/api/recommendations:

- [OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:
    - `$filter`次のプロパティを使用します。
        - `id`
        - `productName`
        - `vendor`
        - `recommendedVersion`
        - `recommendationCategory`
        - `subCategory`
        - `severityScore`
        - `remediationType`
        - `recommendedProgram`
        - `recommendedVendor`
        - `status`
    - `$top` 最大値が 10,000 です。
    - `$skip`

Microsoft Defender for Endpointを使用した [OData クエリの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)例を参照してください。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | SecurityRecommendation.Read.All | '脅威と脆弱性管理のセキュリティに関する推奨事項情報の読み取り' |
| 委任 (職場または学校のアカウント) | SecurityRecommendation.Read | '脅威と脆弱性管理のセキュリティに関する推奨事項情報の読み取り' |

### HTTP 要求

```http
GET /api/recommendations
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは本文のセキュリティに関する推奨事項の一覧を含む 200 OK を返します。

### 例

#### 要求

以下は、要求の例です。

```http
GET https://api.security.microsoft.com/api/recommendations
```

#### 応答

以下は、応答の例です。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Recommendations",
    "value": [
        {
            "id": "va-_-microsoft-_-edge_chromium-based",
            "productName": "edge_chromium-based",
            "recommendationName": "Update Microsoft Edge Chromium-based to version 127.0.2651.74",
            "weaknesses": 762,
            "vendor": "microsoft",
            "recommendedVersion": "127.0.2651.74",
            "recommendedVendor": "",
            "recommendedProgram": "",
            "recommendationCategory": "Application",
            "subCategory": "",
            "severityScore": 0,
            "publicExploit": true,
            "activeAlert": false,
            "associatedThreats": [
                "71d9120e-7eea-4058-889a-1a60bbf7e312"
            ],
            "remediationType": "Update",
            "status": "Active",
            "configScoreImpact": 0,
            "exposureImpact": 1.1744086343876479,
            "totalMachineCount": 261,
            "exposedMachinesCount": 193,
            "nonProductivityImpactedAssets": 0,
            "relatedComponent": "Edge Chromium-based",
            "hasUnpatchableCve": false,
            "tags": [
            "internetFacing"
            ],
            "exposedCriticalDevices": 116
        }
     ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-all-scan-agents"} -->
## すべてのスキャン エージェントを取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-all-scan-agents
- Service: defender-endpoint / reference
- Article date: 2025-11-10
- Summary: すべてのスキャン エージェントの取得 API を使用する方法について説明します

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

すべてのスキャン エージェントの一覧を取得します。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.Read.All | すべてのスキャン情報を読み取る。 |
| 委任 (職場または学校のアカウント) | Machine.Read.All | すべてのスキャン情報を読み取る。 |

ユーザー資格情報を使用してトークンを取得する場合、データを表示するには、少なくとも次のロールアクセス許可が必要です。 `ViewData` または `TvmViewData` ( [「ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください)

### HTTP 要求

```http
GET /api/DeviceAuthenticatedScanAgents
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは認証されたスキャン エージェントの一覧を含む 200 - OK 応答コードを返します。

### 例

#### 要求の例

要求の例を次に示します。

```http
https://api.security.microsoft.com/api/DeviceAuthenticatedScanAgents
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api..security.microsoft.com/api/$metadata#DeviceAuthenticatedScanAgents",
    "value": [
        {
            "id": "47df41a0c-asad-4fd6d3-bbea-a93dbc0bfcaa_4edd75b2407a5b64d704b4e53d74f15",
            "machineId": "4ejh675b240118fbehiuiy5b64d704b4e53d15",
            "lastSeen": "2022-05-08T12:18:41.538203Z",
            "computerDnsName": "TEST_DOMAIN",
            "AssignedApplicationId": "9E0FA0EB-0A51-4357-9C87-C21BFBE07571",
            "ScannerSoftwareVersion": "7.1.1",
            "LastCommandExecutionTimestamp": "2022-05-08T12:18:41.538203Z",
            "mdeClientVersion": "10.8295.22621.1195"
        },
        {
            "id": "47d41a0c-1dfd-46d3-bbea-a93dbc0bfcaa_eb663a27ae9d032f61bc268oiu4c4b90f77",
            "machineId": "eb663a27ae9d032sdf9dfd79eedf14c4b90f77",
            "lastSeen": "2022-12-19T20:29:04.8242449Z",
            "computerDnsName": "TEST_DOMAIN2",
            "AssignedApplicationId": "9E0FA0EB-0A51-4357-9C87-C21BFBE07571",
            "ScannerSoftwareVersion": "7.1.1",
            "LastCommandExecutionTimestamp": "2022-12-19T20:29:04.8242449Z",
            "mdeClientVersion": "10.8295.22621.1010"
        },
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-all-scan-definitions"} -->
## スキャン定義を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-all-scan-definitions
- Service: defender-endpoint / reference
- Article date: 2025-11-10
- Summary: すべてのスキャン定義 API を取得する方法について説明します

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

すべてのスキャン定義の一覧を取得します。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合、データを表示するには、少なくとも、 `ViewData` または `TvmViewData` というロールのアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.Read.All | すべてのスキャン情報を読み取る。 |
| 委任 (職場または学校のアカウント) | Machine.Read.All | すべてのスキャン情報を読み取る。 |

### HTTP 要求

```http
GET /api/DeviceAuthenticatedScanDefinitions
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは認証されたスキャン定義の一覧を含む 200 - OK 応答コードを返します。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/DeviceAuthenticatedScanDefinitions
```

#### 応答の例

応答の例を下に示します。

```json
{
"@odata.context": "https://api.security.microsoft.com/api/$metadata#DeviceAuthenticatedScanDefinitions",
    "value": [
    {
    "id": "60c4aa57-ioi3-1290-7ff6-09fr14792a92",
    "scanType": "Network",
    "scanName": "Network-test-scan",
    "isActive": true,
    "target": "127.0.0.1",
    "orgId": "asdf781a0c-792d-46d3-bbea-a93dbc0bfcaa",
    "intervalInHours": 1,
    "createdBy": "test@contoso.com",
    "targetType": "Ip",
    "scanAuthenticationParams": {
    "@odata.type": "#microsoft.windowsDefenderATP.api.SnmpAuthParams"",
        type": "AuthPriv",
        "username": "username",
        "authProtocol": "authProtocol",
        "authPassword": "authPassword",
        "privProtocol": "privProtocol",
        "privPassword": "privPassword",
        "communityString": "community-string"
            },
    "scannerAgent": {
        "id": "4asdff0c-3344-46d3-bxxe-a9334rtgfcaa_eb6df89dfdf9032f61eedf14c4b90f77",
        "machineId": "eb663a27676kjhj61bc268a79eedf14c4t78u7",
        "machineName": "DESKTOP-Test",
        "lastSeen": "2022-12-21T14:34:19.5698988Z",
        "AssignedApplicationId": "9E0FA0EB-0A51-4357-9C87-C21BFBE07571",
        "ScannerSoftwareVersion": "7.1.1",
        "LastCommandExecutionTimestamp": "2022-12-21T14:34:19.5698988Z",
        "mdeClientVersion": "10.8295.22621.1195"
                },
    "latestScan": {
    "status": "Fail",
    "failureReason": null,
    "executionDateTime": "2022-12-21T14:35:55.6702703Z"
        }
    }
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-all-vulnerabilities"} -->
## すべての脆弱性を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-all-vulnerabilities
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: organizationに影響を与えるすべての脆弱性の一覧を取得します

### API の説明

すべての脆弱性の一覧を取得します。

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

- `$filter`次のプロパティを使用します。
    - `id`
    - `name`
    - `description`
    - `cvssV3`
    - `publishedOn`
    - `severity`
    - `updatedOn`
- `$top` 最大値は 8,000 です。
- `$skip`

Microsoft Defender for Endpointを使用した [OData クエリの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)例を参照してください。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

### HTTP 要求

```http
GET /api/vulnerabilities
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは本文の脆弱性の一覧を含む 200 OK を返します。

`status` フィールドに使用できる値は次のとおりです。

- RemediationRequired
- NoActionRequired
- UnderException
- PartialException

このフィールドは [、CVE 例外](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exception-overview#cve-exceptions-preview)に対してサポートされています。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/Vulnerabilities
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Vulnerabilities",
    "value": [
        {
            "id": "CVE-2024-7256",
            "name": "CVE-2024-7256",
            "description": "Summary: Google Chrome is vulnerable to a security bypass due to insufficient data validation in Dawn. An attacker can exploit this vulnerability by tricking a user into visiting a malicious website, allowing them to bypass security restrictions. Impact: If successfully exploited, this vulnerability could allow a remote attacker to bypass security restrictions in Google Chrome. Remediation: Apply the latest patches and updates provided by the respective vendors. Generated by AI",
            "severity": "High",
            "cvssV3": 8,
            "cvssVector": "CVSS:3.0/AV:N/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:H/E:U/RL:O/RC:C",
            "exposedMachines": 23,
            "publishedOn": "2024-07-30T00:00:00Z",
            "updatedOn": "2024-07-31T00:00:00Z",
            "firstDetected": "2024-07-31T01:55:47Z",
            "publicExploit": false,
            "exploitVerified": false,
            "exploitInKit": false,
            "exploitTypes": [],
            "exploitUris": [],
            "cveSupportability": "Supported",
            "tags": [],
            "epss": 0.632,
            "status": "RemediationRequired",
        }
    ]

}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-all-vulnerabilities-by-machines"} -->
## マシンとソフトウェアによってすべての脆弱性を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-all-vulnerabilities-by-machines
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: コンピューターとソフトウェアによってorganizationに影響を与えるすべての脆弱性の一覧を取得します

[コンピューター](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine)と[ソフトウェア](https://learn.microsoft.com/ja-jp/defender-endpoint/api/software)ごとのorganizationに影響を与えるすべての脆弱性の一覧を取得します。

この API は、 [Power BI 統合](https://learn.microsoft.com/ja-jp/defender-endpoint/api/api-power-bi)に使用できます。

- 脆弱性に修正 KB がある場合は、応答に表示されます。
- [OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

    - `$filter`は、次のプロパティでサポートされています。
        - `id`
        - `cveId`
        - `machineId`
        - `fixingKbId`
        - `productName`
        - `productVersion`
        - `severity`
        - `productVendor`
    - `$stop` 最大値が 10,000 です。
    - `$skip`

    Microsoft Defender for Endpointを使用した [OData クエリの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)例を参照してください。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

### HTTP 要求

```http
GET /api/vulnerabilities/machinesVulnerabilities
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは本文の脆弱性の一覧を含む 200 OK を返します。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/vulnerabilities/machinesVulnerabilities
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Collection(microsoft.windowsDefenderATP.api.PublicAssetVulnerabilityDto)",
    "value": [
        {
            "id": "5afa3afc92a7c63d4b70129e0a6f33f63a427e21-_-CVE-2020-6494-_-microsoft-_-edge_chromium-based-_-81.0.416.77-_-",
            "cveId": "CVE-2020-6494",
            "machineId": "5afa3afc92a7c63d4b70129e0a6f33f63a427e21",
            "fixingKbId": null,
            "productName": "edge_chromium-based",
            "productVendor": "microsoft",
            "productVersion": "81.0.416.77",
            "severity": "Low"
        },
        {
            "id": "7a704e17d1c2977c0e7b665fb18ae6e1fe7f3283-_-CVE-2016-3348-_-microsoft-_-windows_server_2012_r2-_-6.3.9600.19728-_-3185911",
            "cveId": "CVE-2016-3348",
            "machineId": "7a704e17d1c2977c0e7b665fb18ae6e1fe7f3283",
            "fixingKbId": "3185911",
            "productName": "windows_server_2012_r2",
            "productVendor": "microsoft",
            "productVersion": "6.3.9600.19728",
            "severity": "Low"
        },
        ...
    ]

}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-assessment-browser-extensions"} -->
## ブラウザー拡張機能の評価のエクスポート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-browser-extensions
- Service: defender-endpoint / reference
- Article date: 2025-11-10
- Summary: DeviceId、BrowserName、ExtensionID のすべての一意の組み合わせのエントリを持つテーブルを返します。

既知のインストールされているすべてのブラウザー拡張機能と、すべてのデバイスの詳細をデバイスごとに返します。 特に明記されていない限り、一覧に記載されているすべてのエクスポート評価方法は ***、完全なエクスポート*** と ***デバイス別*** ( ***デバイス別***とも呼ばれます) です。

API 呼び出しによって、さまざまな種類のデータが取得されます。 データの量は大きくなる可能性があるため、取得する方法は 2 つあります。

- ブラウザー拡張機能の評価 **JSON 応答を**エクスポートするAPI は、organization内のすべてのデータを Json 応答としてプルします。 この方法は、 *100 K 未満のデバイスを持つ小規模な組織*に最適です。 応答はページ分割されるため、応答の@odata.nextLink フィールドを使用して、次の結果をフェッチできます。
- **ファイルを使用して**ブラウザー拡張機能の評価をエクスポートするこの API ソリューションを使用すると、大量のデータをより迅速かつ確実にプルできます。 これは、100 K を超えるデバイスを持つ大規模な組織に推奨されます。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からすべてのデータをダウンロードできます:

    - すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。
    - ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。

収集されたデータ (*Json 応答*または*ファイル経由*) は、現在の状態の現在のスナップショットです。 履歴データは含まれません。 履歴データを収集するには、お客様が独自のデータ ストレージにデータを保存する必要があります。

### 1. ブラウザー拡張機能評価のエクスポート (JSON 応答)

#### 1.1 API メソッドの説明

この API 応答には、デバイスごとにインストールされているブラウザー拡張機能のすべてのデータが含まれています。 DeviceId、BrowserName、ExtensionId のすべての一意の組み合わせのエントリを持つテーブルを返します。

##### 1.1.1 制限事項

- 最大ページ サイズは 200,000 です。
- この API のレート制限は、1 分あたり 30 呼び出しと 1 時間あたり 1,000 呼び出しです。

#### 1.2 アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

#### 1.3 URL

```http
GET /api/Machines/BrowserExtensionsInventoryByMachine
```

#### 1.4 パラメーター

- pageSize (既定値 = 50,000): 応答の結果の数。
- $top: 返す結果の数 ( @odata.nextLink を返さないため、すべてのデータをプルしない)

#### 1.5 プロパティ

- 各レコードは 0.5 KB のデータです。 適切な pageSize パラメーターを選択するときは、このサイズを考慮する必要があります。
- 次のテーブルで定義されているプロパティは、プロパティ ID でアルファベット順にリスト表示されます。 この API を実行する場合、結果の出力は必ずしもこの表に記載されている順序で返されるわけではありません。
- 応答で他の列が返される場合があります。 これらの列は一時的であり、削除される可能性があるため、文書化された列のみを使用します。

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| BrowserName | 文字列 | 拡張機能がインストールされているブラウザーの名前。 |
| DeviceId | 文字列 | デバイスの一意識別子。 |
| DeviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 |
| ExtensionDescription | 文字列 | 特定のブラウザー拡張機能の説明。 |
| ExtensionId | 文字列 | 特定のブラウザー拡張機能の一意識別子。 |
| ExtensionName | 文字列 | 特定のブラウザー拡張機能の名前。 |
| ExtensionRisk | 文字列 | ブラウザー拡張機能によって生成される最も高いリスク レベル。 使用可能な値は、"None"、"Low"、"Medium"、"High"、"Critical" です。 |
| ExtensionVersion | 文字列 | 特定のブラウザー拡張機能のバージョン番号。 |
| IsActivated | ブール値 | ブラウザー拡張機能がアクティブかどうかを示します。 |
| RbacGroupId | 整数 | ロールベースのアクセス制御 (RBAC) グループ ID。 |
| RbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 このデバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" です。organizationに RBAC グループが含まれていない場合、値は "None" です。 |
| InstallationTime | 文字列 | ブラウザー拡張機能がインストールされた時刻。 |
| アクセス許可 | Array[string] | 特定のブラウザー拡張機能によって要求されるアクセス許可のセット。 |

#### 1.6 例

##### 1.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/Machines/BrowserExtensionsInventoryByMachine?pageSize=5  &sinceTime=2021-05-19T18%3A35%3A49.924Z
```

##### 1.6.2 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Collection(contoso.windowsDefenderATP.api.AssetSoftware)",
    "value": [
        {
            "DeviceId": "1c32162b42e9efa1f5de42f951775f22f435c997",
            "DeviceName": "computerpii_1363c2e016e2225cb03974df58f14e6968067aa8.domainpii_f260e982985f7e8eee198b4332e0ae5b2a069cd6.corp.microsoft.com",
            "RbacGroupId": 86,
            "RbacGroupName": "UnassignedGroup",
            "InstallationTime": "2022-05-26T18:46:27.000Z",
            "BrowserName": "chrome",
            "ExtensionId": "dkpejdfnpdkhifgbancbammdijojoffk",
            "ExtensionName": "Logitech Smooth Scrolling",
            "ExtensionDescription": "Buttery-smooth scrolling for Logitech mice and touchpads.",
            "ExtensionVersion": "6.65.62",
            "ExtensionRisk": "High",
            "IsActivated": true,
            "Permissions": [
                        {
                                    "Id": "tabs",
                                    "IsRequired": true,
                                    "Risk": "High"
                        },
                        {
                                    "Id": http://*/*,
                                    "IsRequired": true,
                                    "Risk": "High"
                        },
                        {
                                    "Id": https://*/*,
                                    "IsRequired": true,
                                    "Risk": "High"
                        }
            ]
}
    ],
    "@odata.nextLink": "https://api.security.microsoft.com/api/Machines/BrowserExtensionsInventoryByMachine?pagesize=5&$skiptoken=eyJFeHBvcnREZWZpbml0aW9uIjp7IlRpbWVQYXRoIjoiMjAyMS0wMS0yNS8wMjAwLyJ9LCJFeHBvcnRGaWxlSW5kZXgiOjAsIkxpbmVTdG9wcGVkQXQiOjV9"
}
```

### 2. ブラウザー拡張機能評価のエクスポート (ファイル経由)

#### 2.1 API メソッドの説明

この API 応答には、デバイスごとにインストールされているブラウザー拡張機能のすべてのデータが含まれています。 DeviceId、BrowserName、ExtensionId のすべての一意の組み合わせのエントリを持つテーブルを返します。

##### 2.1.1 制限事項

この API のレート制限は、1 分あたり 5 回の呼び出しと 1 時間あたり 20 回の呼び出しです。

#### 2.2 権限

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

#### 2.3 URL

```http
GET /api/machines/browserextensionsinventoryExport
```

#### 2.4 パラメーター

- `sasValidHours`: ダウンロード URL が有効な時間数。 最大は 6 時間です。

#### 2.5 プロパティ

- ファイルは、複数行の JSON 形式で GZIP 圧縮 & されます。
- ダウンロード URL は、 `sasValidHours` パラメーターを使用しない限り、1 時間有効です。
- データの最大ダウンロード速度を得るために、データが存在するのと同じAzureリージョンからダウンロードしていることを確認できます。

| プロパティ (ID) | データ型 | 説明 | 戻り値の例 |
| --- | --- | --- | --- |
| ファイルをエクスポートする | array[string] | organizationの現在のスナップショットを保持しているファイルのダウンロード URL の一覧 | "[Https://tvmexportstrstgeus.blob.core.windows.net/tvm-export...1", "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export...2"]" |
| GeneratedTime | 文字列 | エクスポートが生成された時刻。 | 2021-05-20T08:00:00Z |

#### 2.6 例

##### 2.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/browserextensionsinventoryExport
```

##### 2.6.2 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#microsoft.windowsDefenderATP.api.ExportFilesResponse",
    "exportFiles": [
        "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export/2021-01-11/1101/BrowserExtensions/json/OrgId=12345678-195f-4223-9c7a-99fb420fd000/part-00393-e423630d-4c69-4490-8769-a4f5468c4f25.c000.json.gz?sv=2019-12-12&st=2021-01-11T11%3A55%3A51Z&se=2021-01-11T14%3A55%3A51Z&sr=b&sp=r&sig=...",
        "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export/2021-01-11/1101/BrowserExtensions/json/OrgId=12345678-195f-4223-9c7a-99fb420fd000/part-00394-e423630d-4c69-4490-8769-a4f5468c4f25.c000.json.gz?sv=2019-12-12&st=2021-01-11T11%3A55%3A51Z&se=2021-01-11T14%3A55%3A51Z&sr=b&sp=r&sig=...",
        "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export/2021-01-11/1101/BrowserExtensions/json/OrgId=12345678-195f-4223-9c7a-99fb420fd000/part-00394-e423630d-4c69-4490-8769-a4f5468c4f25.c001.json.gz?sv=2019-12-12&st=2021-01-11T11%3A55%3A51Z&se=2021-01-11T14%3A55%3A51Z&sr=b&sp=r&sig=..."
    ],
    "generatedTime": "2021-01-11T11:01:00Z"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-assessment-information-gathering"} -->
## 情報の収集評価のエクスポート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-information-gathering
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: DeviceId、DeviceName、追加フィールドのすべての一意の組み合わせのエントリを持つテーブルを返します。

この API 応答は、デバイスごとに、すべてのデバイスのすべての情報収集評価を返します。 すべての DeviceId に対して個別のエントリを持つテーブルが返されます。

特に明記されていない限り、一覧表示されているすべてのエクスポート評価方法は ***、完全なエクスポート*** と ***デバイス別*** ( ***デバイス別***とも呼ばれます) です。

organization内のすべての関連データがダウンロード ファイルとしてプルされます。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からすべてのデータをダウンロードできます:

- すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。
- ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。

(*ファイル経由で*) 収集されるデータは、現在の状態の現在のスナップショットです。 履歴データは含まれません。 履歴データを収集するには、お客様が独自のデータ ストレージにデータを保存する必要があります。

### 1. 情報収集評価のエクスポート (ファイル経由)

#### 1.1 API メソッドの説明

デバイスごとに、すべてのデバイスのすべての情報収集評価を返します。 すべての DeviceId に対して個別のエントリを持つテーブルが返されます。

##### 制限事項

この API のレート制限は、1 分あたり 5 回の呼び出しと 1 時間あたり 20 回の呼び出しです。

#### 1.2 アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

#### 1.3 URL

```http
GET /api/Machines/InfoGatheringExport
```

#### 1.4 パラメーター

- `sasValidHours`: ダウンロード URL が最大で有効な時間数は 6 時間です。

#### 1.5 プロパティ

- ファイルは、複数行の JSON 形式で GZIP 圧縮 & されます。
- ダウンロード URL は、 `sasValidHours` パラメーターを使用しない限り、1 時間有効です。
- ダウンロード速度を最大化するには、データが存在するのと同じAzureリージョンからデータをダウンロードしていることを確認します。
- 応答で追加の列が返される場合があります。 これらの列は一時的なもので、削除される可能性があります。 ドキュメント化された列のみを使用します。

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| ファイルをエクスポートする | String[array] | 組織の現在のスナップショットを保持しているファイルのダウンロード URL のリスト。 |
| GeneratedTime | DateTime | エクスポートが生成された時刻。 |

#### 1.6 例

##### 1.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/InfoGatheringExport?$sasValidHours=1
```

##### 1.6.2 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#microsoft.windowsDefenderATP.api.ExportFilesResponse",
    "exportFiles": [
        "https://tvmexportexternalprdcanc.blob.core.windows.net/temp-43b2fdb7-c985-4f14-bed5-ae66959a95a5/2022-07-26/1001/InfoGatheringExport/json/OrgId=47d41a0c-188d-46d3-bbea-a93dbc0bfcaa/_RbacGroupId=0/part-00001-42240b35-4a40-45f7-9b46-96a5ce6d23b8.c000.json.gz?sv=2020-08-04&st=2022-07-26T13%3A36%3A30Z&se=2022-07-26T16%3A36%3A30Z&sr=b&sp=r&sig=9GVFFNbgkLc69u32nO944SosmcTUj0usPJqkJwx5iow%3D",
        "https://tvmexportexternalprdcanc.blob.core.windows.net/temp-43b2fdb7-c985-4f14-bed5-ae66959a95a5/2022-07-26/1001/InfoGatheringExport/json/OrgId=47d41a0c-188d-46d3-bbea-a93dbc0bfcaa/_RbacGroupId=1/part-00002-42240b35-4a40-45f7-9b46-96a5ce6d23b8.c000.json.gz?sv=2020-08-04&st=2022-07-26T13%3A36%3A30Z&se=2022-07-26T16%3A36%3A30Z&sr=b&sp=r&sig=BJ3SfwcyI7JnoTVhHAgiyvqWviA%2BUKdF80KeVIUc%2FIU%3D",
        "https://tvmexportexternalprdcanc.blob.core.windows.net/temp-43b2fdb7-c985-4f14-bed5-ae66959a95a5/2022-07-26/1001/InfoGatheringExport/json/OrgId=47d41a0c-188d-46d3-bbea-a93dbc0bfcaa/_RbacGroupId=1001/part-00005-42240b35-4a40-45f7-9b46-96a5ce6d23b8.c000.json.gz?sv=2020-08-04&st=2022-07-26T13%3A36%3A30Z&se=2022-07-26T16%3A36%3A30Z&sr=b&sp=r&sig=6ZsI%2FysPufyNgx234GX8A5xVuz%2FtCtq%2FQ42R2P%2F3XO4%3D",
        "https://tvmexportexternalprdcanc.blob.core.windows.net/temp-43b2fdb7-c985-4f14-bed5-ae66959a95a5/2022-07-26/1001/InfoGatheringExport/json/OrgId=47d41a0c-188d-46d3-bbea-a93dbc0bfcaa/_RbacGroupId=12275/part-00010-42240b35-4a40-45f7-9b46-96a5ce6d23b8.c000.json.gz?sv=2020-08-04&st=2022-07-26T13%3A36%3A30Z&se=2022-07-26T16%3A36%3A30Z&sr=b&sp=r&sig=iqJUkdUsR%2FvGL6hSA2Vqnv02%2BkRJtDhUReJHYd5TOdM%3D"
    ],
    "generatedTime": "2022-07-26T10:01:00Z"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-assessment-methods-properties"} -->
## デバイスごとに評価方法とプロパティをエクスポートする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-methods-properties
- Service: defender-endpoint / reference
- Article date: 2025-11-04
- Summary: "Microsoft Defender 脆弱性の管理" データをプルする API に関する情報を提供します。 さまざまな種類のデータを取得するためのさまざまな API 呼び出しがあります。 一般に、各 API 呼び出しには、organization内のデバイスに必要なデータが含まれています。

### API の説明

デバイスごとに脆弱性管理データをプルする API に関するメソッドとプロパティの詳細を提供します。 さまざまな種類のデータを取得するためのさまざまな API 呼び出しがあります。各 API 呼び出しには、organization内のデバイスに必要なデータが含まれています。

特に明記されていない限り、一覧表示されているすべてのエクスポート評価方法は ***、完全なエクスポート*** と ***デバイス別*** ( ***デバイス別***とも呼ばれます) です。

エクスポート評価 API を使用して、さまざまな種類の情報を取得 (エクスポート) できます。

- 1. セキュリティで保護された構成評価をエクスポートする
- 2. ソフトウェア インベントリ評価のエクスポート
- 3. ソフトウェアの脆弱性評価をエクスポートする
- 4. 製品コード以外のソフトウェア インベントリ評価をエクスポートする

エクスポート情報の種類に対応する API については、セクション 1、2、および 3 で説明します。

各メソッドには、さまざまな種類のデータを取得するための異なる API 呼び出しがあります。 データの量は大きくなる可能性があるため、取得する方法は 2 つあります。

- **Json**API は、organization内のすべてのデータを JSON 応答としてプルします。 この方法は、 *100 K 未満のデバイスを持つ小規模な組織*に最適です。 応答はページ分割されるため、応答の@odata.nextLink フィールドを使用して、次の結果をフェッチできます。
- **Files** この API ソリューションを使用すると、大量のデータをより迅速かつ確実にプルできます。 100 K を超えるデバイスを持つ大規模な組織に推奨されます。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からすべてのデータをダウンロードできます:

    - すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。
    - ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。

"*JSON 応答* または *ファイル経由*" を使用して収集されるデータは、現在の状態の現在のスナップショットです。 履歴データは含まれません。 履歴データを収集するには、お客様が独自のデータ ストレージにデータを保存する必要があります。

### 1. セキュリティで保護された構成評価をエクスポートする

デバイスごとに、すべての構成とその状態を返します。

#### 1.1 メソッド

| Method | データ型 | 説明 |
| --- | --- | --- |
| セキュリティで保護された構成評価 **(JSON 応答) を**エクスポートする | デバイスコレクションによるセキュリティで保護された構成。 参照: 1.2 プロパティ (JSON 応答) | DeviceId、ConfigurationId のすべての一意の組み合わせのエントリを含むテーブルを返します。 API は、組織内のすべてのデータを JSON 応答としてプルします。 この方法は、10 万個未満のデバイスのある小規模な組織に最適です。 応答はページ分割されているため、応答の @odata.nextLink フィールドを使用して次の結果を取得できます。 |
| セキュリティで保護された構成評価 **をエクスポートする (ファイル経由)** | デバイスコレクションによるセキュリティで保護された構成。 参照: 1.3 プロパティ (ファイル経由) | DeviceId、ConfigurationId のすべての一意の組み合わせのエントリを含むテーブルを返します。 この API ソリューションを使用すると、より大量のデータをより迅速かつ確実にプルできます。 そのため、100 K を超えるデバイスを持つ大規模な組織におすすめです。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からすべてのデータをダウンロードできます: <br>1. すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。<br>2. ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。 |

#### 1.2 プロパティ (JSON 応答)

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| configurationCategory | 文字列 | 構成が属するカテゴリまたはグループ: アプリケーション、OS、ネットワーク、アカウント、セキュリティ コントロール。 |
| configurationId | 文字列 | 特定の構成の一意識別子。 |
| configurationImpact | 文字列 | 構成の全体的な構成スコアに対する評価された効果 (1 から 10)。 |
| configurationName | 文字列 | 構成の表示名。 |
| configurationSubcategory | 文字列 | 構成が属するサブカテゴリまたはサブグループ。 多くの場合、特定の機能または機能。 |
| deviceId | 文字列 | サービス内のデバイスの一意の識別子。 |
| deviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 |
| isApplicable | ブール | 構成またはポリシーが適用可能かどうかを示します。 |
| isCompliant | ブール | 構成またはポリシーが適切に構成されているかどうかを示します。 |
| isExpectedUserImpact | ブール | 構成が適用される場合にユーザーが影響を受けるかどうかを示します。 |
| osPlatform | 文字列 | デバイスで実行されているオペレーティング システムのプラットフォーム。 Windows 10やWindows 11など、同じファミリ内のバリエーションを持つ特定のオペレーティング システム。 詳細については [、「サポートされているオペレーティング システム、プラットフォーム、機能](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-supported-os) 」を参照してください。 |
| osVersion | 文字列 | デバイスで実行されているオペレーティング システムの特定のバージョン。 |
| rbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 デバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" になります。organizationに RBAC グループが含まれていない場合、値は "None" になります。 |
| rbacGroupId | 文字列 | ロールベースのアクセス制御 (RBAC) グループ ID。 |
| recommendationReference | 文字列 | ソフトウェアに関連する推奨事項 ID への参照。 |
| timestamp | 文字列 | デバイスで構成が最後に表示された時刻。 |

#### 1.3 プロパティ (ファイル経由)

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| ファイルをエクスポートする | array[string] | 組織の現在のスナップショットを保持しているファイルのダウンロード URL のリスト。 |
| GeneratedTime | 文字列 | エクスポートが生成された時刻。 |

### 2. ソフトウェア インベントリ評価のエクスポート

インストールされているすべてのソフトウェアとその詳細を各デバイスに返します。

#### 2.1 メソッド

| Method | データ型 | 説明 |
| --- | --- | --- |
| ソフトウェア インベントリ評価 **のエクスポート (JSON 応答)** | デバイス コレクション別のソフトウェア インベントリ。 参照: 2.2 プロパティ (JSON 応答) | DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion のすべての一意の組み合わせのエントリを持つテーブルを返します。 API は、組織内のすべてのデータを JSON 応答としてプルします。 この方法は、10 万個未満のデバイスのある小規模な組織に最適です。 応答はページ分割されているため、応答の @odata.nextLink フィールドを使用して次の結果を取得できます。 |
| ソフトウェア インベントリ評価 **のエクスポート (ファイル経由)** | デバイス ファイル別のソフトウェア インベントリ。 参照: 2.3 プロパティ (ファイル経由) | DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion のすべての一意の組み合わせのエントリを持つテーブルを返します。 この API ソリューションを使用すると、より大量のデータをより迅速かつ確実にプルできます。 そのため、100 K を超えるデバイスを持つ大規模な組織におすすめです。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からデータをダウンロードできます。 <br>1. API を呼び出して、organization データを含むダウンロード URL の一覧を取得します<br>2. ダウンロード URL を使用してファイルをダウンロードし、好きなようにデータを処理します。 |

#### 2.2 プロパティ (JSON 応答)

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| DeviceId | 文字列 | サービス内のデバイスの一意の識別子。 |
| DeviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 |
| DiskPaths | Array[string] | デバイスに製品がインストールされていることを示すディスク証拠。 |
| EndOfSupportDate | 文字列 | このソフトウェアのサポートが終了する日付。 |
| EndOfSupportStatus | 文字列 | サポート終了の状態。 次の値を含めることができます:None、EOS バージョン、今後の EOS バージョン、EOS ソフトウェア、今後の EOS ソフトウェア。 |
| NumberOfWeaknesses | Int | このデバイス上のこのソフトウェアの弱点の数。 |
| OSPlatform | 文字列 | デバイスで実行されているオペレーティング システムのプラットフォーム。Windows 10やWindows 11など、同じファミリ内のバリエーションを持つ特定のオペレーティング システム。 詳細については [、「サポートされているオペレーティング システム、プラットフォーム、機能](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-supported-os) 」を参照してください。 |
| RbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 このデバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" になります。organizationに RBAC グループが含まれていない場合、値は "None" になります。 |
| rbacGroupId | 文字列 | ロールベースのアクセス制御 (RBAC) グループ ID。 |
| RegistryPaths | Array[string] | 製品がデバイスにインストールされていることを示すレジストリの証拠。 |
| SoftwareFirstSeenTimestamp | 文字列 | このソフトウェアがデバイスで初めて見られた時。 |
| SoftwareName | 文字列 | ソフトウェア製品の名前。 |
| SoftwareVendor | 文字列 | ソフトウェア ベンダーの名前。 |
| SoftwareVersion | 文字列 | ソフトウェア製品のバージョン番号。 |

#### 2.3 プロパティ (ファイル経由)

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| ファイルをエクスポートする | array[string] | 組織の現在のスナップショットを保持しているファイルのダウンロード URL のリスト。 |
| GeneratedTime | 文字列 | エクスポートが生成された時刻。 |

### 3. ソフトウェアの脆弱性評価をエクスポートする

すべてのデバイスについて、デバイス上のすべての既知の脆弱性とその詳細を返します。

#### 3.1 メソッド

| Method | データ型 | 説明 |
| --- | --- | --- |
| ソフトウェア脆弱性評価のエクスポート **(JSON 応答)** | 調査コレクション参照: 3.2 プロパティ (JSON 応答) | DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion、CveId のすべての一意の組み合わせのエントリを含むテーブルを返します。 API は、組織内のすべてのデータを JSON 応答としてプルします。 この方法は、10 万個未満のデバイスのある小規模な組織に最適です。 応答はページ分割されているため、応答の @odata.nextLink フィールドを使用して次の結果を取得できます。 |
| ソフトウェア脆弱性評価のエクスポート **(ファイル経由)** | 調査エンティティ参照: 3.3 プロパティ (ファイル経由) | DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion、CveId のすべての一意の組み合わせのエントリを含むテーブルを返します。 この API ソリューションを使用すると、より大量のデータをより迅速かつ確実にプルできます。 そのため、100 K を超えるデバイスを持つ大規模な組織におすすめです。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からすべてのデータをダウンロードできます: <br>1. すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。<br>2. ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。 |
| **差分エクスポート** ソフトウェアの脆弱性評価 **(JSON 応答)** | 調査コレクション参照: 3.4 プロパティ デルタ エクスポート (JSON 応答) | DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion、CveId、EventTimestamp の一意の組み合わせごとにエントリを含むテーブルを返します。 <br> API は、organization内のデータを JSON 応答としてプルします。 応答はページ分割されているため、応答の @odata.nextLink フィールドを使用して次の結果を取得できます。 完全なソフトウェア脆弱性評価 (JSON 応答) は、デバイスごとのorganizationのソフトウェア脆弱性評価のスナップショット全体を取得するために使用されます。 ただし、デルタ エクスポート API 呼び出しは、選択した日付と現在の日付 ("delta" API 呼び出し) の間で発生した変更のみをフェッチするために使用されます。 毎回大量のデータを含む完全なエクスポートを取得する代わりに、新しい、修正された、更新された脆弱性に関する特定の情報のみを取得します。 デルタ エクスポート API 呼び出しを使用して、"修正された脆弱性の数" や "organization に追加された新しい脆弱性の数" などのさまざまな KPI を計算することもできます。 <br><br> ソフトウェアの脆弱性に対する Delta export API 呼び出しでは、対象の日付範囲についてのみデータが返されるため、 *完全なエクスポート*とは見なされません。 |

#### 3.2 プロパティ (JSON 応答)

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| CveId | 文字列 | 一般的な脆弱性と公開 (CVE) システムのセキュリティの脆弱性に割り当てられた一意の識別子。 |
| CvssScore | 文字列 | CVE の CVSS スコア。 |
| DeviceId | 文字列 | サービス内のデバイスの一意の識別子。 |
| DeviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 |
| DiskPaths | Array[string] | デバイスに製品がインストールされていることを示すディスク証拠。 |
| ExploitabilityLevel | 文字列 | この脆弱性の悪用可能性レベル (NoExploit、ExploitIsPublic、ExploitIsVerified、ExploitIsInKit) |
| FirstSeenTimestamp | 文字列 | この製品の CVE がデバイスに初めて表示されたとき。 |
| ID | 文字列 | レコードの一意識別子。 |
| LastSeenTimestamp | 文字列 | 前回、CVE がデバイスに表示されました。 |
| OSPlatform | 文字列 | デバイスで実行されているオペレーティング システムのプラットフォーム。Windows 10やWindows 11など、同じファミリ内のバリエーションを持つ特定のオペレーティング システム。 詳細については [、「サポートされているオペレーティング システム、プラットフォーム、機能](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-supported-os) 」を参照してください。 |
| RbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 このデバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" になります。organizationに RBAC グループが含まれていない場合、値は "None" になります。 |
| rbacGroupId | 文字列 | ロールベースのアクセス制御 (RBAC) グループ ID。 |
| RecommendationReference | 文字列 | このソフトウェアに関連する推奨事項 ID への参照。 |
| RecommendedSecurityUpdate | 文字列 | ソフトウェア ベンダーが脆弱性に対処するために提供するセキュリティ更新プログラムの名前または説明。 |
| RecommendedSecurityUpdateId | 文字列 | 該当するセキュリティ更新プログラムの識別子、または対応するガイダンスまたはサポート情報 (KB) 記事の識別子。 |
| レジストリ パス | Array[string] | 製品がデバイスにインストールされていることを示すレジストリの証拠。 |
| SecurityUpdateAvailable | ブール値 | ソフトウェアでセキュリティ更新プログラムを使用できるかどうかを示します。 |
| SoftwareName | 文字列 | ソフトウェア製品の名前。 |
| SoftwareVendor | 文字列 | ソフトウェア ベンダーの名前。 |
| SoftwareVersion | 文字列 | ソフトウェア製品のバージョン番号。 |
| VulnerabilitySeverityLevel | 文字列 | CVSS スコアに基づいてセキュリティの脆弱性に割り当てられる重大度レベル。 |

#### 3.3 プロパティ (ファイル経由)

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| ファイルをエクスポートする | array[string] | 組織の現在のスナップショットを保持しているファイルのダウンロード URL のリスト。 |
| GeneratedTime | 文字列 | エクスポートが生成された時刻。 |

#### 3.4 プロパティ (デルタ エクスポート JSON 応答)

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| CveId | 文字列 | 一般的な脆弱性と公開 (CVE) システムのセキュリティの脆弱性に割り当てられた一意の識別子。 |
| CvssScore | 文字列 | CVE の CVSS スコア。 |
| DeviceId | 文字列 | サービス内のデバイスの一意の識別子。 |
| DeviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 |
| DiskPaths | Array[string] | デバイスに製品がインストールされていることを示すディスク証拠。 |
| EventTimestamp | 文字列 | デルタ イベントが見つかった時刻。 |
| ExploitabilityLevel | 文字列 | 脆弱性の悪用可能性レベル (NoExploit、ExploitIsPublic、ExploitIsVerified、ExploitIsInKit) |
| FirstSeenTimestamp | 文字列 | デバイスに製品の CVE が初めて表示されたとき。 |
| ID | 文字列 | レコードの一意識別子。 |
| LastSeenTimestamp | 文字列 | 前回、CVE がデバイスに表示されました。 |
| OSPlatform | 文字列 | デバイスで実行されているオペレーティング システムのプラットフォーム。Windows 10やWindows 11など、同じファミリ内のバリエーションを持つ特定のオペレーティング システム。 詳細については [、「サポートされているオペレーティング システム、プラットフォーム、機能](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-supported-os) 」を参照してください。 |
| RbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 このデバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" になります。organizationに RBAC グループが含まれていない場合、値は "None" になります。 |
| RecommendationReference | 文字列 | このソフトウェアに関連する推奨事項 ID への参照。 |
| RecommendedSecurityUpdate | 文字列 | ソフトウェア ベンダーが脆弱性に対処するために提供するセキュリティ更新プログラムの名前または説明。 |
| RecommendedSecurityUpdateId | 文字列 | 該当するセキュリティ更新プログラムの識別子、または対応するガイダンスまたはサポート情報 (KB) 記事の識別子 |
| RegistryPaths | Array[string] | 製品がデバイスにインストールされていることを示すレジストリの証拠。 |
| SoftwareName | 文字列 | ソフトウェア製品の名前。 |
| SoftwareVendor | 文字列 | ソフトウェア ベンダーの名前。 |
| SoftwareVersion | 文字列 | ソフトウェア製品のバージョン番号。 |
| 状態 | 文字列 | **New** (デバイスに導入された新しい脆弱性の場合)。 **修正済み** (デバイスに存在しなくなった脆弱性の場合は、修復されたことを意味します)。 **更新 (** 変更されたデバイスの脆弱性の場合)。可能な変更は、CVSS スコア、悪用可能性レベル、重大度レベル、DiskPaths、RegistryPaths、RecommendedSecurityUpdate) です。 |
| VulnerabilitySeverityLevel | 文字列 | CVSS スコアに基づいてセキュリティの脆弱性に割り当てられた重大度レベル。 |

### 4. 製品コード以外のソフトウェア インベントリ評価をエクスポートする

[共通プラットフォーム列挙 (CPE)](https://nvd.nist.gov/products/cpe) と各デバイスの詳細を持たない、インストールされているすべてのソフトウェアを返します。

#### 4.1 メソッド

| Method | データ型 | 説明 |
| --- | --- | --- |
| 製品コード以外のソフトウェア インベントリ評価 **のエクスポート (JSON 応答)** | デバイスコレクション別の製品コード以外のソフトウェア インベントリ。 参照: 4.2 プロパティ (JSON 応答) | DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion のすべての一意の組み合わせのエントリを持つテーブルを返します。 API は、組織内のすべてのデータを JSON 応答としてプルします。 この方法は、10 万個未満のデバイスのある小規模な組織に最適です。 応答はページ分割されているため、応答の @odata.nextLink フィールドを使用して次の結果を取得できます。 |
| 製品コード以外のソフトウェア インベントリ評価 **をエクスポートする (ファイル経由)** | デバイス ファイル別の製品コード 以外のソフトウェア インベントリ。 参照: 4.3 プロパティ (ファイル経由) | DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion のすべての一意の組み合わせのエントリを持つテーブルを返します。 この API ソリューションを使用すると、より大量のデータをより迅速かつ確実にプルできます。 そのため、100 K を超えるデバイスを持つ大規模な組織におすすめです。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からデータをダウンロードできます。 <br>1. API を呼び出して、organization データを含むダウンロード URL の一覧を取得します<br>2. ダウンロード URL を使用してファイルをダウンロードし、好きなようにデータを処理します。 |

#### 4.2 プロパティ (JSON 応答)

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| DeviceId | 文字列 | サービス内のデバイスの一意の識別子。 |
| DeviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 |
| OSPlatform | 文字列 | デバイスで実行されているオペレーティング システムのプラットフォーム。 これらは、Windows 10やWindows 11など、同じファミリ内のバリエーションを持つ特定のオペレーティング システムです。 詳細については [、「サポートされているオペレーティング システム、プラットフォーム、機能](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-supported-os) 」を参照してください。 |
| RbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 このデバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" になります。organizationに RBAC グループが含まれていない場合、値は "None" になります。 |
| RbacGroupId | 文字列 | ロールベースのアクセス制御 (RBAC) グループ ID。 |
| SoftwareLastSeenTimestamp | 文字列 | このソフトウェアがデバイスで最後に見られた時刻。 |
| SoftwareName | 文字列 | ソフトウェア製品の名前。 |
| SoftwareVendor | 文字列 | ソフトウェア ベンダーの名前。 |
| SoftwareVersion | 文字列 | ソフトウェア製品のバージョン番号。 |

#### 4.3 プロパティ (ファイル経由)

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| ファイルをエクスポートする | array[string] | 組織の現在のスナップショットを保持しているファイルのダウンロード URL のリスト。 |
| GeneratedTime | 文字列 | エクスポートが生成された時刻。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-assessment-non-cpe-software-inventory"} -->
## デバイスごとに製品コード以外のソフトウェア インベントリ評価をエクスポートする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-non-cpe-software-inventory
- Service: defender-endpoint / reference
- Article date: 2025-11-04
- Summary: 共通プラットフォーム列挙 (CPE) を持たないソフトウェアの DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion のすべての一意の組み合わせのエントリを含むテーブルを返します。

この API は、 [Common Platform Enum(CPE)](https://nvd.nist.gov/products/cpe) を持たないインストール済みソフトウェアのすべてのデータを、デバイスごとに返します。 この API によって返される情報と、ソフトウェア [インベントリ評価 API のエクスポートによって](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-non-cpe-software-inventory)返される情報は、CPE を持つソフトウェアに対して、organization全体にインストールされているソフトウェアとインストールされているデバイスを完全に把握できます。

注:

脆弱性管理では、CPE を使用しないソフトウェア製品はサポートされません。 これらの製品はソフトウェア インベントリ ページに表示されますが、CVE は脆弱性管理によってソフトウェアと脆弱性を特定するために使用されるため、悪用、公開されているデバイスの数、弱点などの情報は使用できません。 詳細については、「 [ソフトウェア インベントリ](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-software-inventory)」を参照してください。

API 呼び出しによって、さまざまな種類のデータが取得されます。 データの量は大きくなる可能性があるため、取得する方法は 2 つあります。

- 製品コード以外のソフトウェアの在庫評価 **JSON 回答**をエクスポートする:API は組織内のすべてのデータを JSON 回答として取得します。 この方法は、 *100 K 未満のデバイスを持つ小規模な組織*に最適です。 応答はページ分割されるため、応答の@odata.nextLink フィールドを使用して、次の結果をフェッチできます。
- 非製品コードソフトウェアの在庫評価を**ファイル経由で**エクスポート:このAPIソリューションにより、より高速かつ信頼性の高い大量データ取得が可能となり、10万台以上の機器を持つ大規模組織に推奨されます。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からすべてのデータをダウンロードできます:

    - すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。
    - ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。

記載されているすべてのエクスポート評価方法は、特に指定がない限り ***、完全なエクスポート*** と ***デバイス別*** ( ***デバイス別***とも呼ばれます) によって行われます。

収集されたデータ (*Json 応答*または*ファイル経由*) は、現在の状態の現在のスナップショットです。 履歴データは含まれません。 履歴データを収集するには、お客様が独自のデータ ストレージにデータを保存する必要があります。

### 1. 製品コード以外のソフトウェア インベントリ評価をエクスポートする (JSON 応答)

#### 1.1 API メソッドの説明

この API 応答には、デバイスごとに [共通プラットフォーム列挙 (CPE)](https://nvd.nist.gov/products/cpe) がないインストール済みソフトウェアのすべてのデータが含まれています。 DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion のすべての一意の組み合わせのエントリを持つテーブルを返します。

##### 制限事項

- 最大ページ サイズは 200,000 です。
- この API のレート制限は、1 分あたり 30 呼び出しと 1 時間あたり 1,000 呼び出しです。

#### 1.2 アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

#### 1.3 URL

```http
GET /api/machines/SoftwareInventoryNoProductCodeByMachine
```

#### 1.4 パラメーター

- pageSize (既定値 = 50,000): 応答の結果の数。
- $top: 返す結果の数 ( @odata.nextLink を返さないため、すべてのデータをプルしない)

#### 1.5 プロパティ

- 各レコードは 0.5 KB のデータです。 適切な pageSize パラメーターを選択するときは、このサイズを考慮する必要があります。
- 次のテーブルで定義されているプロパティは、プロパティ ID でアルファベット順にリスト表示されます。 この API を実行する場合、結果の出力は必ずしもこの表に記載されている順序で返されるわけではありません。
- 応答で他の列が返される場合があります。 これらの列は一時的であり、削除される可能性があるため、文書化された列のみを使用します。

| プロパティ (ID) | データ型 | 説明 |
| --- | --- | --- |
| DeviceId | 文字列 | サービス内のデバイスの一意の識別子。 |
| DeviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 |
| OSPlatform | 文字列 | デバイスで実行されているオペレーティング システムのプラットフォーム。 これらは、Windows 10やWindows 11など、同じファミリ内のバリエーションを持つ特定のオペレーティング システムです。 詳細については、「 [サポートされているオペレーティング システム、プラットフォーム、および機能](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-supported-os) 」を参照してください。 |
| RbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 このデバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" です。organizationに RBAC グループが含まれていない場合、値は "None" です。 |
| RbacGroupId | 文字列 | ロールベースのアクセス制御 (RBAC) グループ ID。 |
| SoftwareLastSeenTimestamp | 文字列 | このソフトウェアがデバイスで最後に見られた時刻。 |
| SoftwareName | 文字列 | ソフトウェア製品の名前。 |
| SoftwareVendor | 文字列 | ソフトウェア ベンダーの名前。 |
| SoftwareVersion | 文字列 | ソフトウェア製品のバージョン番号。 |
| RegistryPath | 文字列 | 製品がデバイスにインストールされていることを示すレジストリの証拠。 |

#### 1.6 例

##### 1.6.1 要求の例

```http
https://api.security.microsoft.com/api/machines/SoftwareInventoryNoProductCodeByMachine?pageSize=3  &sinceTime=2021-05-19
```

##### 1.6.2 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Collection(microsoft.windowsDefenderATP.api.AssetNonCpeSoftware)",
    "value": [
        {
           "deviceId": "1234512345123451234512345",
            "rbacGroupId": 11,
            "rbacGroupName": "London",
            "deviceName": "Device1",
            "osPlatform": "Windows11",
            "softwareVendor": "microsoft",
            "softwareName": "vs_communitymsi",
            "softwareVersion": "11.11.31111.1",
            "softwareLastSeenTimestamp": "2021-01-30 11:31:12.271"
        },
        {
            "deviceId": "232323232323232322323232323",
            "rbacGroupId": 23,
            "rbacGroupName": "Tokyo",
            "deviceName": "Device23",
            "osPlatform": "Windows10",
            "softwareVendor": "intel",
            "softwareName": "intel®_software_installer",
            "softwareVersion": "22.20.2.2",
            "softwareLastSeenTimestamp": "2022-05-30 15:35:12.271"
        },
        {
            "deviceId": "6565656565",
            "rbacGroupId": 65,
            "rbacGroupName": "Center",
            "deviceName": "Device56",
            "osPlatform": "Windows10",
            "softwareVendor": "Lob Apps",
            "softwareName": "Headtrax",
            "softwareVersion": "60.273.3",
            "softwareLastSeenTimestamp": "2022-05-05 15:35:12.271"
        },
    ],
        "@odata.nextLink": "https://api.security.microsoft.com/api/machines/SoftwareInventoryNoProductCodeByMachine?pagesize=3%20%20&sincetime=2021-05-19&$skiptoken=eyJFeHBvcnREZWZpbml0aW9uIjp7IlRpbWVQYXRoIjoiMjAyMi0wNS0zMC8xMTAxLyJ9LCJFeHBvcnRGaWxlSW5kZXgiOjAsIkxpbmVTdG9wcGVkQXQiOjV9"
}

```

### 2. 製品コード以外のソフトウェア インベントリ評価をエクスポートする (ファイル経由)

非同期コピー状態のチェックや再試行を含むダウンロードワークフローについては、「 [評価エクスポートファイルのダウンロード](https://learn.microsoft.com/ja-jp/defender-endpoint/api/download-assessment-export-files)」を参照してください。

#### 2.1 API メソッドの説明

この API 応答には、デバイスごとに [共通プラットフォーム列挙 (CPE)](https://nvd.nist.gov/products/cpe) がないインストール済みソフトウェアのすべてのデータが含まれています。 DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion のすべての一意の組み合わせのエントリを持つテーブルを返します。

##### 2.1.1 制限事項

この API のレート制限は、1 分あたり 5 回の呼び出しと 1 時間あたり 20 回の呼び出しです。

#### 2.2 権限

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

#### 2.3 URL

```http
GET /api/machines/SoftwareInventoryNonCpeExport
```

#### 2.4 パラメーター

- `sasValidHours`: ダウンロードURLが有効となる時間数。 最大は 6 時間です。

#### 2.5 プロパティ

- ファイルは、複数行の JSON 形式で GZIP 圧縮 & されます。
- ダウンロード URL は、 `sasValidHours` パラメーターを使用しない限り、1 時間有効です。
- データの最大ダウンロード速度を得るために、データが存在するのと同じAzureリージョンからダウンロードしていることを確認できます。

| プロパティ (ID) | データ型 | 説明 | 戻り値の例 |
| --- | --- | --- | --- |
| ファイルをエクスポートする | array[string] | organizationの現在のスナップショットを保持しているファイルのダウンロード URL の一覧 | 「[Https://tvmexportstrstgeus.blob.core.windows.net/tvm-export...1", "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export...2"] |
| GeneratedTime | 文字列 | エクスポートが生成された時刻。 | 2021-05-20T08:00:00Z |

#### 2.6 例

##### 2.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/SoftwareInventoryNonCpeExport
```

##### 2.6.2 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#microsoft.windowsDefenderATP.api.ExportFilesResponse",
    "exportFiles": [
        "https://tvmexportexternalprdcanc.blob.core.windows.net/temp-ffd80447-7b3d-4ad2-b366-f0979b129662/2022-05-30/1101/NonCpeSoftwareInventory/json/OrgId=47d41a0c-188d-46d3-bbea-a93dbc0bfcaa/_RbacGroupId=1/part-00337-5e15412b-5c85-4896-ac60-b7b3ab8da096.c000.json.gz?sv=2020-08-04&st=2022-05-30T13%3A41%3A59Z&se=2022-05-30T16%3A41%3A59Z&sr=b&sp=r&sig=aHnmuOKlIvpR0PsdamYfmCCDZ1nhpuXBzK2%2FkJ9xTpg%3D",
        "https://tvmexportexternalprdcanc.blob.core.windows.net/temp-ffd80447-7b3d-4ad2-b366-f0979b129662/2022-05-30/1101/NonCpeSoftwareInventory/json/OrgId=47d41a0c-188d-46d3-bbea-a93dbc0bfcaa/_RbacGroupId=1/part-00338-5e15412b-5c85-4896-ac60-b7b3ab8da096.c000.json.gz?sv=2020-08-04&st=2022-05-30T13%3A41%3A59Z&se=2022-05-30T16%3A41%3A59Z&sr=b&sp=r&sig=0fQg%2Ft469x26KvPLmvctLl0g6DC38CNM3lXYi9dnFfo%3D",
        "https://tvmexportexternalprdcanc.blob.core.windows.net/temp-ffd80447-7b3d-4ad2-b366-f0979b129662/2022-05-30/1101/NonCpeSoftwareInventory/json/OrgId=47d41a0c-188d-46d3-bbea-a93dbc0bfcaa/_RbacGroupId=1/part-00339-5e15412b-5c85-4896-ac60-b7b3ab8da096.c000.json.gz?sv=2020-08-04&st=2022-05-30T13%3A41%3A59Z&se=2022-05-30T16%3A41%3A59Z&sr=b&sp=r&sig=P6HGHoLXXipMauBpLueoQVrwHL7qmvLoCjcij6ERx8o%3D",
        "https://tvmexportexternalprdcanc.blob.core.windows.net/temp-ffd80447-7b3d-4ad2-b366-f0979b129662/2022-05-30/1101/NonCpeSoftwareInventory/json/OrgId=47d41a0c-188d-46d3-bbea-a93dbc0bfcaa/_RbacGroupId=1/part-00340-5e15412b-5c85-4896-ac60-b7b3ab8da096.c000.json.gz?sv=2020-08-04&st=2022-05-30T13%3A41%3A59Z&se=2022-05-30T16%3A41%3A59Z&sr=b&sp=r&sig=VnpVct%2F8vdiIFTf2xXP9DF7ngWv1Zqew30q2jBPVghg%3D",
        "https://tvmexportexternalprdcanc.blob.core.windows.net/temp-ffd80447-7b3d-4ad2-b366-f0979b129662/2022-05-30/1101/NonCpeSoftwareInventory/json/OrgId=47d41a0c-188d-46d3-bbea-a93dbc0bfcaa/_RbacGroupId=1/part-00341-5e15412b-5c85-4896-ac60-b7b3ab8da096.c000.json.gz?sv=2020-08-04&st=2022-05-30T13%3A41%3A59Z&se=2022-05-30T16%3A41%3A59Z&sr=b&sp=r&sig=GY0zxMfEmr9v9fZBWYyKEtT2k%2F0ELQIlOP0ct%2B6SdGU%3D",
    ],
    "generatedTime": "2022-05-30T11:01:00Z"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-assessment-secure-config"} -->
## デバイスごとのセキュリティで保護された構成評価をエクスポートする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-secure-config
- Service: defender-endpoint / reference
- Article date: 2025-11-04
- Summary: DeviceId、ConfigurationId のすべての一意の組み合わせのエントリを返します。

デバイスごとに、すべての構成とその状態を返します。 特に明記されていない限り、一覧に記載されているすべてのエクスポート評価方法は ***、完全なエクスポート*** と ***デバイス別*** ( ***デバイス別***とも呼ばれます) です。

さまざまな種類のデータを取得するためのさまざまな API 呼び出しがあります。 データの量は大きくなる可能性があるため、取得する方法は 2 つあります。

- 安全な構成評価の**JSON応答**をエクスポート:APIは組織内のすべてのデータをJson応答として取得します。 この方法は、 *100 K 未満のデバイスを持つ小規模な組織*に最適です。 応答はページ分割されるため、応答の@odata.nextLink フィールドを使用して、次の結果をフェッチできます。
- **ファイルによる**安全な構成評価をエクスポート:このAPIソリューションにより、より速く、より信頼性の高い大量データ取得が可能になります。 そのため、100 K を超えるデバイスを持つ大規模な組織に推奨されます。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からすべてのデータをダウンロードできます:

    - すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。
    - ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。

収集されたデータ (*JSON 応答*または*ファイル経由*) は現在の状態の現在のスナップショットであり、履歴データは含まれません。 履歴データを収集するには、データを独自のデータ ストレージに保存する必要があります。

### 1. セキュリティで保護された構成評価 (JSON 応答) をエクスポートする

#### 1.1 API メソッドの説明

この API 応答には、公開されているデバイスのセキュリティで保護された構成評価が含まれており、DeviceId、ConfigurationId の一意の組み合わせごとにエントリが返されます。

##### 1.1.1 制限事項

- 最大ページ サイズは 200,000 です。
- この API のレート制限は、1 分あたり 30 呼び出しと 1 時間あたり 1000 呼び出しです。

#### 1.2 アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

#### 1.3 URL

```http
GET /api/machines/SecureConfigurationsAssessmentByMachine
```

#### 1.4 パラメーター

- pageSize (既定値 = 50,000): 応答の結果の数。
- $top: 返す結果の数 (@odata.nextLink は返されないため、すべてのデータをプルするわけではありません)。

#### 1.5 プロパティ

- 次のテーブルで定義されているプロパティは、プロパティ ID でアルファベット順にリスト表示されます。 この API を実行する場合、結果の出力は必ずしもこのテーブルにリストされているのと同じ順序で返されるとは限りません。
- 応答で追加の列が返される場合があります。 これらの列は一時的なものであり、削除される可能性があります。ドキュメント化された列のみを使用してください。

| プロパティ (ID) | データ型 | 説明 | 戻り値の例 |
| --- | --- | --- | --- |
| ConfigurationCategory | 文字列 | 構成が属するカテゴリまたはグループ: アプリケーション、OS、ネットワーク、アカウント、セキュリティ制御 | セキュリティ コントロール |
| ConfigurationId | 文字列 | 特定の構成の一意の識別子 | scid-10000 |
| ConfigurationImpact | 文字列 | 構成が全体の構成スコアに与える影響の評価 (1-10) | 9 |
| ConfigurationName | 文字列 | 構成の表示名 | デバイスを Microsoft Defender for Endpoint にオンボードする |
| ConfigurationSubcategory | 文字列 | 構成が属するサブカテゴリまたはサブグループ。 多くの場合、これは特定の機能または機能を説明します。 | デバイスのオンボード |
| DeviceId | 文字列 | サービス内のデバイスの一意の識別子。 | 9eaf3a8b5962e0e6b1af9ec756664a9b823df2d1 |
| DeviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 | johnlaptop.europe.contoso.com |
| IsApplicable | bool | 構成またはポリシーが適用されるかどうかを示します | true |
| IsCompliant | bool | 構成やポリシーが正しく構成されているかどうかを示します | false |
| IsExpectedUserImpact | bool | 構成が適用される場合にユーザーへの影響があるかどうかを示します | true |
| OSPlatform | 文字列 | デバイスで実行されているオペレーティング システムのプラットフォーム。 これは、Windows 10やWindows 11など、同じファミリ内のバリエーションを含む特定のオペレーティング システムを示します。 詳細については、「Microsoft Defender 脆弱性の管理 (MDVM) でサポートされているオペレーティング システムとプラットフォーム」を参照してください。 | Windows10 とWindows 11 |
| RbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 このデバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" になります。organizationに RBAC グループが含まれていない場合、値は "None" になります。 | サーバー |
| RecommendationReference | 文字列 | このソフトウェアに関連する推奨事項 ID への参照。 | sca-\_-scid-20000 |
| Timestamp | 文字列 | デバイスで構成が最後に表示された時刻 | 2020-11-03 10:13:34.8476880 |

#### 1.6 例

##### 1.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/SecureConfigurationsAssessmentByMachine?pageSize=5
```

##### 1.6.2 応答の例

```json
{
    "@odata.context": "api.security.microsoft.com/api/$metadata#Collection(microsoft.windowsDefenderATP.api.AssetConfiguration)",
    "value": [
        {
            "deviceId": "00013ee62c6b12345b10214e1801b217b50ab455c293d",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_5d96860d69c73fdd06fc8d1679e1eb73eceb8330",
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "NT kernel 6.x",
            "timestamp": "2021-01-11 09:47:58.854",
            "configurationId": "scid-10000",
            "configurationCategory": "Network",
            "configurationSubcategory": "",
            "configurationImpact": 5,
            "isCompliant": true,
            "isApplicable": true,
            "isExpectedUserImpact": false,
            "configurationName": "Disable insecure administration protocol - Telnet",
            "recommendationReference": "sca-_-scid-10000"
        },
        {
            "deviceId": "0002a1be533813b9a8c6de739785365bce7910",
            "rbacGroupName": "hhh",
            "deviceName": null,
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0",
            "timestamp": "2021-01-11 09:47:58.854",
            "configurationId": "scid-20000",
            "configurationCategory": "Security controls",
            "configurationSubcategory": "Onboard Devices",
            "configurationImpact": 9,
            "isCompliant": false,
            "isApplicable": true,
            "isExpectedUserImpact": false,
            "configurationName": "Onboard devices to Microsoft Defender for Endpoint",
            "recommendationReference": "sca-_-scid-20000"
        },
        {
            "deviceId": "0002a1de123456a8c06de736785395d4ce7610",
            "rbacGroupName": "hhh",
            "deviceName": null,
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0",
            "timestamp": "2021-01-11 09:47:58.854",
            "configurationId": "scid-10000",
            "configurationCategory": "Network",
            "configurationSubcategory": "",
            "configurationImpact": 5,
            "isCompliant": true,
            "isApplicable": true,
            "isExpectedUserImpact": false,
            "configurationName": "Disable insecure administration protocol - Telnet",
            "recommendationReference": "sca-_-scid-10000"
        },
        {
            "deviceId": "00044f912345bdaf756492dbe6db733b6a9c59ab4",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_18663d45912eed224b2be2f5ea3142726e63f16a.DomainPII_21eeb80b086e76bdfa178eadfa25e8de9acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0.17763.1637",
            "timestamp": "2021-01-11 09:47:58.854",
            "configurationId": "scid-39",
            "configurationCategory": "OS",
            "configurationSubcategory": "",
            "configurationImpact": 5,
            "isCompliant": true,
            "isApplicable": true,
            "isExpectedUserImpact": false,
            "configurationName": "Enable 'Domain member: Digitally sign secure channel data (when possible)'",
            "recommendationReference": "sca-_-scid-39"
        },
        {
            "deviceId": "00044f912345daf759462bde6bd733d6a9c56ab4",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_18663b45612eeb224d2de2f5ea3142726e63f16a.DomainPII_21eed80d086e76dbfa178eadfa25e8be9acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0.17763.1637",
            "timestamp": "2021-01-11 09:47:58.854",
            "configurationId": "scid-6093",
            "configurationCategory": "Security controls",
            "configurationSubcategory": "Antivirus",
            "configurationImpact": 5,
            "isCompliant": false,
            "isApplicable": false,
            "isExpectedUserImpact": false,
            "configurationName": "Enable Microsoft Defender Antivirus real-time behavior monitoring for Linux",
            "recommendationReference": "sca-_-scid-6093"
        }
    ],
    "@odata.nextLink": "https://api.security.microsoft.com/api/machines/SecureConfigurationsAssessmentByMachine?pagesize=5&$skiptoken=eyJFeHBvcnREZWZpbml0aW9uIjp7IlRpbWVQYXRoIjoiMjAyMS0wMS0xMS8xMTAxLyJ9LCJFeHBvcnRGaWxlSW5kZXgiOjAsIkxpbmVTdG9wcGVkQXQiOjV9"
}
```

### 2. セキュリティで保護された構成評価をエクスポートする (ファイル経由)

非同期コピー状態のチェックや再試行を含むダウンロードワークフローについては、「 [評価エクスポートファイルのダウンロード](https://learn.microsoft.com/ja-jp/defender-endpoint/api/download-assessment-export-files)」を参照してください。

#### 2.1 API メソッドの説明

この API 応答には、公開されているデバイスのセキュリティで保護された構成評価が含まれており、DeviceId、ConfigurationId の一意の組み合わせごとにエントリが返されます。

##### 2.1.1 制限事項

この API のレート制限は、1 分あたり 5 回の呼び出しと 1 時間あたり 20 回の呼び出しです。

#### 2.2 権限

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

#### 2.3 URL

```http
GET /api/machines/SecureConfigurationsAssessmentExport
```

#### 2.4 パラメーター

- `sasValidHours`: ダウンロードURLが有効となる時間数。 最大は 6 時間です。

#### 2.5 プロパティ

- ファイルは、複数行の JSON 形式で GZIP 圧縮 & されます。
- ダウンロード URL は、 `sasValidHours` パラメーターを使用しない限り、1 時間有効です。
- データの最大ダウンロード速度を得るために、データが存在するのと同じAzureリージョンからダウンロードしていることを確認できます。

| プロパティ (ID) | データ型 | 説明 | 戻り値の例 |
| --- | --- | --- | --- |
| ファイルをエクスポートする | array[string] | organizationの現在のスナップショットを保持しているファイルのダウンロード URL の一覧 | ["Https://tvmexportstrstgeus.blob.core.windows.net/tvm-export...1", "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export...2"] |
| GeneratedTime | 文字列 | エクスポートが生成された時刻。 | 2021-05-20T08:00:00Z |

#### 2.6 例

##### 2.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/SecureConfigurationsAssessmentExport
```

##### 2.6.2 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#contoso.windowsDefenderATP.api.ExportFilesResponse",
    "exportFiles": [
        "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export/2021-01-11/1101/ScaExport/json/OrgId=12345678-195f-4223-9c7a-99fb420fd000/part-00393-e423630d-4c69-4490-8769-a4f5468c4f25.c000.json.gz?sv=2019-12-12&st=2021-01-11T11%3A55%3A51Z&se=2021-01-11T14%3A55%3A51Z&sr=b&sp=r&sig=...",
        "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export/2021-01-11/1101/ScaExport/json/OrgId=12345678-195f-4223-9c7a-99fb420fd000/part-00394-e423630d-4c69-4490-8769-a4f5468c4f25.c000.json.gz?sv=2019-12-12&st=2021-01-11T11%3A55%3A51Z&se=2021-01-11T14%3A55%3A51Z&sr=b&sp=r&sig=...",
        "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export/2021-01-11/1101/ScaExport/json/OrgId=12345678-195f-4223-9c7a-99fb420fd000/part-00394-e423630d-4c69-4490-8769-a4f5468c4f25.c001.json.gz?sv=2019-12-12&st=2021-01-11T11%3A55%3A51Z&se=2021-01-11T14%3A55%3A51Z&sr=b&sp=r&sig=..."
    ],
    "generatedTime": "2021-01-11T11:01:00Z"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-assessment-software-inventory"} -->
## デバイスごとのソフトウェア インベントリ評価のエクスポート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-software-inventory
- Service: defender-endpoint / reference
- Article date: 2025-11-04
- Summary: DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion のすべての一意の組み合わせのエントリを持つテーブルを返します。

この API は、 [Common Platform Enum(CPE)](https://nvd.nist.gov/products/cpe) を持つインストール済みソフトウェアのすべてのデータをデバイスごとに返します。 特に明記されていない限り、一覧表示されているすべてのエクスポート評価方法は ***、完全なエクスポート*** と ***デバイス別*** ( ***デバイス別***とも呼ばれます) です。

API 呼び出しによって、さまざまな種類のデータが取得されます。 データの量は大きくなる可能性があるため、取得する方法は 2 つあります。

- ソフトウェアインベントリ評価の**JSONレスポ**ンスをエクスポート:APIは組織内のすべてのデータをJsonレスポンスとして取得します。 この方法は、 *100 K 未満のデバイスを持つ小規模な組織*に最適です。 応答はページ分割されるため、応答の@odata.nextLink フィールドを使用して、次の結果をフェッチできます。
- **ファイルによる**ソフトウェアインベントリ評価のエクスポート:このAPIソリューションにより、より高速かつ信頼性の高い大量データ取得が可能となり、10万台以上のデバイスを持つ大規模組織に推奨されます。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からすべてのデータをダウンロードできます:

    - すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。
    - ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。

収集されたデータ (*Json 応答*または*ファイル経由*) は、現在の状態の現在のスナップショットです。 履歴データは含まれません。 履歴データを収集するには、お客様が独自のデータ ストレージにデータを保存する必要があります。

### 1. ソフトウェア インベントリ評価のエクスポート (JSON 応答)

#### 1.1 API メソッドの説明

この API 応答には、デバイスごとに [Common Platform Enum(CPE)](https://nvd.nist.gov/products/cpe)を持つインストール済みソフトウェアのすべてのデータが含まれています。 DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion のすべての一意の組み合わせのエントリを持つテーブルを返します。

この API によって返される情報と、CPE を持たない[ソフトウェアの製品コード以外のソフトウェア インベントリ評価](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-non-cpe-software-inventory) API によって返される情報は、organization全体にインストールされているソフトウェアとインストールされているデバイスを完全に把握できます。

##### 1.1.1 制限事項

- 最大ページ サイズは 200,000 です。
- この API のレート制限は、1 分あたり 30 呼び出しと 1 時間あたり 1,000 呼び出しです。

#### 1.2 アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

#### 1.3 URL

```http
GET /api/machines/SoftwareInventoryByMachine
```

#### 1.4 パラメーター

- pageSize (既定値 = 50,000): 応答の結果の数。
- $top: 返す結果の数 ( @odata.nextLink を返さないため、すべてのデータをプルしない)

#### 1.5 プロパティ

- 各レコードは 0.5 KB のデータです。 適切な pageSize パラメーターを選択するときは、このサイズを考慮する必要があります。
- 次のテーブルで定義されているプロパティは、プロパティ ID でアルファベット順にリスト表示されます。 この API を実行する場合、結果の出力は必ずしもこの表に記載されている順序で返されるわけではありません。
- 応答で他の列が返される場合があります。 これらの列は一時的であり、削除される可能性があるため、文書化された列のみを使用します。

| プロパティ (ID) | データ型 | 説明 | 戻り値の例 |
| --- | --- | --- | --- |
| DeviceId | 文字列 | サービス内のデバイスの一意の識別子。 | 9eaf3a8b5962e0e6b1af9ec756664a9b823df2d1 |
| DeviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 | johnlaptop.europe.contoso.com |
| DiskPaths | Array[string] | デバイスに製品がインストールされていることを示すディスク証拠。 | ["C:\Program Files (x86)\Microsoft\Silverlight\Application\silverlight.exe"] |
| EndOfSupportDate | 文字列 | このソフトウェアのサポートが終了する日付、またはサポートが終了する日付。 | 2020-12-30 |
| EndOfSupportStatus | 文字列 | サポート終了の状態。 次の値を含めることができます:None、EOS バージョン、今後の EOS バージョン、EOS ソフトウェア、今後の EOS ソフトウェア。 | 今後の EOS |
| NumberOfWeaknesses | int | このデバイス上のこのソフトウェアの弱点の数 | 3 |
| OSPlatform | 文字列 | デバイスで実行されているオペレーティング システムのプラットフォーム。 これらは、Windows 10やWindows 11など、同じファミリ内のバリエーションを持つ特定のオペレーティング システムです。 詳細については、「サポートされているオペレーティング システムとプラットフォームMicrosoft Defender 脆弱性の管理」を参照してください。 | Windows10 とWindows 11 |
| RbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 このデバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" です。organizationに RBAC グループが含まれていない場合、値は "None" です。 | サーバー |
| RegistryPaths | Array[string] | 製品がデバイスにインストールされていることを示すレジストリの証拠。 | ["HKEY\_LOCAL\_MACHINE\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\Microsoft Silverlight"] |
| SoftwareFirstSeenTimestamp | 文字列 | このソフトウェアがデバイスで初めて見られた時。 | 2019-04-07 02:06:47 |
| SoftwareName | 文字列 | ソフトウェア製品の名前。 | Silverlight |
| SoftwareVendor | 文字列 | ソフトウェア ベンダーの名前。 | マイクロソフト |
| SoftwareVersion | 文字列 | ソフトウェア製品のバージョン番号。 | 81.0.4044.138 |

#### 1.6 例

##### 1.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/SoftwareInventoryByMachine?pageSize=5  &sinceTime=2021-05-19T18%3A35%3A49.924Z
```

##### 1.6.2 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Collection(contoso.windowsDefenderATP.api.AssetSoftware)",
    "value": [
        {
            "deviceId": "00044f68765bbaf712342dbe6db733b6a9c59ab4",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_18993b45912eeb224b2be2f5ea3142726e63f16a.DomainPII_21eeb80d086e79dbfa178eadfa25e8de9acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "softwareVendor": "microsoft",
            "softwareName": "windows_10" "Windows_11",
            "softwareVersion": "10.0.17763.1637",
            "numberOfWeaknesses": 58,
            "diskPaths": [],
            "registryPaths": [],
            "softwareFirstSeenTimestamp": "2020-12-30 11:07:15",
            "endOfSupportStatus": "Upcoming EOS Version",
            "endOfSupportDate": "2021-05-11T00:00:00+00:00"
        },
        {
            "deviceId": "00044f68765bbaf712342dbe6db733b6a9c59ab4",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_18993b45912eeb224b2be2f5ea3142726e63f16a.DomainPII_21eeb80d086e79dbfa178eadfa25e8de9acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "softwareVendor": "microsoft",
            "softwareName": ".net_framework",
            "softwareVersion": "4.0.0.0",
            "numberOfWeaknesses": 0,
            "diskPaths": [],
            "registryPaths": [
                "SOFTWARE\\Microsoft\\NET Framework Setup\\NDP\\v4.0\\Client\\Install"
            ],
            "softwareFirstSeenTimestamp": "2020-12-30 11:07:15",
            "endOfSupportStatus": "None",
            "endOfSupportDate": null
        },
        {
            "deviceId": "00044f68765bbaf712342dbe6db733b6a9c59ab4",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_18993b45912eeb224b2be2f5ea3142726e63f16a.DomainPII_21eed80d086e79bdfa178eadfa25e8de9acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "softwareVendor": "microsoft",
            "softwareName": "system_center_2012_endpoint_protection",
            "softwareVersion": "4.7.214.0",
            "numberOfWeaknesses": 0,
            "diskPaths": [],
            "registryPaths": [
                "HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\Microsoft Security Client"
            ],
            "softwareFirstSeenTimestamp": "2020-12-30 11:07:15",
            "endOfSupportStatus": "None",
            "endOfSupportDate": null
        },
        {
            "deviceId": "00044f68765ddaf71234bde6bd733d6a9c59ad4",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_18993b45912eeb224b2be2f5ea3142726e63f16a.DomainPII_21eeb80d086e79dbfa178aedfa25e8be9acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "softwareVendor": "microsoft",
            "softwareName": "configuration_manager",
            "softwareVersion": "5.0.8634.1000",
            "numberOfWeaknesses": 0,
            "diskPaths": [],
            "registryPaths": [
                "HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\{B7D3A842-E826-4542-B39B-1D883264B279}"
            ],
            "softwareFirstSeenTimestamp": "2020-12-30 11:07:15",
            "endOfSupportStatus": "None",
            "endOfSupportDate": null
        },
        {
            "deviceId": "00044f38765bbaf712342dbe6db733b6a9c59ab4",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_18993b45912eeb224b2de2f5ea3142726e63f16a.DomainPII_21eeb80d086e79bdfa178eadfa25e8be9acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "softwareVendor": "microsoft",
            "softwareName": "system_center_2012_endpoint_protection",
            "softwareVersion": "4.10.209.0",
            "numberOfWeaknesses": 0,
            "diskPaths": [],
            "registryPaths": [
                "HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\Microsoft Security Client"
            ],
            "softwareFirstSeenTimestamp": "2020-12-30 11:07:15",
            "endOfSupportStatus": "None",
            "endOfSupportDate": null
        }
    ],
    "@odata.nextLink": "https://api.security.microsoft.com/api/machines/SoftwareInventoryByMachine?pagesize=5&$skiptoken=eyJFeHBvcnREZWZpbml0aW9uIjp7IlRpbWVQYXRoIjoiMjAyMS0wMS0yNS8wMjAwLyJ9LCJFeHBvcnRGaWxlSW5kZXgiOjAsIkxpbmVTdG9wcGVkQXQiOjV9"
}
```

### 2. ソフトウェア インベントリ評価のエクスポート (ファイル経由)

非同期コピー状態のチェックや再試行を含むダウンロードワークフローについては、「 [評価エクスポートファイルのダウンロード](https://learn.microsoft.com/ja-jp/defender-endpoint/api/download-assessment-export-files)」を参照してください。

#### 2.1 API メソッドの説明

この API 応答には、デバイスごとにインストールされているソフトウェアのすべてのデータが含まれています。 DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion のすべての一意の組み合わせのエントリを持つテーブルを返します。

##### 2.1.1 制限事項

この API のレート制限は、1 分あたり 5 回の呼び出しと 1 時間あたり 20 回の呼び出しです。

#### 2.2 権限

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

#### 2.3 URL

```http
GET /api/machines/SoftwareInventoryExport
```

#### 2.4 パラメーター

- `sasValidHours`: ダウンロードURLが有効となる時間数。 最大は 6 時間です。

#### 2.5 プロパティ

- ファイルは、複数行の JSON 形式で GZIP 圧縮 & されます。
- ダウンロード URL は、 `sasValidHours` パラメーターを使用しない限り、1 時間有効です。
- データの最大ダウンロード速度を得るために、データが存在するのと同じAzureリージョンからダウンロードしていることを確認できます。

| プロパティ (ID) | データ型 | 説明 | 戻り値の例 |
| --- | --- | --- | --- |
| ファイルをエクスポートする | array[string] | organizationの現在のスナップショットを保持しているファイルのダウンロード URL の一覧 | 「[Https://tvmexportstrstgeus.blob.core.windows.net/tvm-export...1", "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export...2"]」 |
| GeneratedTime | 文字列 | エクスポートが生成された時刻。 | 2021-05-20T08:00:00Z |

#### 2.6 例

##### 2.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/SoftwareInventoryExport
```

##### 2.6.2 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#microsoft.windowsDefenderATP.api.ExportFilesResponse",
    "exportFiles": [
        "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export/2021-01-11/1101/SoftwareInventory/json/OrgId=12345678-195f-4223-9c7a-99fb420fd000/part-00393-e423630d-4c69-4490-8769-a4f5468c4f25.c000.json.gz?sv=2019-12-12&st=2021-01-11T11%3A55%3A51Z&se=2021-01-11T14%3A55%3A51Z&sr=b&sp=r&sig=...",
        "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export/2021-01-11/1101/SoftwareInventory/json/OrgId=12345678-195f-4223-9c7a-99fb420fd000/part-00394-e423630d-4c69-4490-8769-a4f5468c4f25.c000.json.gz?sv=2019-12-12&st=2021-01-11T11%3A55%3A51Z&se=2021-01-11T14%3A55%3A51Z&sr=b&sp=r&sig=...",
        "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export/2021-01-11/1101/SoftwareInventory/json/OrgId=12345678-195f-4223-9c7a-99fb420fd000/part-00394-e423630d-4c69-4490-8769-a4f5468c4f25.c001.json.gz?sv=2019-12-12&st=2021-01-11T11%3A55%3A51Z&se=2021-01-11T14%3A55%3A51Z&sr=b&sp=r&sig=..."
    ],
    "generatedTime": "2021-01-11T11:01:00Z"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-assessment-software-vulnerabilities"} -->
## デバイスごとのソフトウェア脆弱性評価のエクスポート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-software-vulnerabilities
- Service: defender-endpoint / reference
- Article date: 2025-11-04
- Summary: API 応答はデバイスごとであり、公開されているデバイスにインストールされている脆弱なソフトウェアと、これらのソフトウェア製品の既知の脆弱性が含まれています。 このテーブルには、オペレーティング システム情報、CVE ID、および脆弱性の重要度の情報も含まれます。

デバイスごとにソフトウェアの脆弱性をエクスポートする機能は、既知のすべてのソフトウェア脆弱性とその詳細をデバイスごとに返します。 特に明記されていない限り、一覧表示されているすべてのエクスポート評価方法は ***、完全なエクスポート*** と ***デバイス別*** ( ***デバイス別***とも呼ばれます) です。

API 呼び出しによって、さまざまな種類のデータが取得されます。 データの量は大きくなる可能性があるため、次の 3 つの方法で取得できます。

1. ソフトウェア脆弱性評価のエクスポート: **JSON レスポ** ンスAPI は、組織内のすべてのデータを JSON レスポンスとして取得します。 この方法は、 *100 K 未満のデバイスを持つ小規模な組織*に最適です。 応答はページ分割されるため、応答の@odata.nextLink フィールドを使用して、次の結果をフェッチできます。
2. エクスポートソフトウェア脆弱性評価: **ファイル経由** このAPIソリューションにより、大量のデータをより速く、より信頼性高く取得できます。 100 K を超えるデバイスを持つ大規模な組織には、ビア ファイルを使用することをお勧めします。 この API は、組織内のすべてのデータをダウンロード ファイルとしてプルします。 応答には、Azure Storage からすべてのデータをダウンロードするための URL が含まれています。 この API を使用すると、次のように Azure Storage からすべてのデータをダウンロードできます:

    - すべての組織データを含むダウンロード URL の一覧を取得するには、API を呼び出します。
    - ダウンロード URL を使用してすべてのファイルをダウンロードし、データを好きなように処理します。
3. Delta エクスポートソフトウェア脆弱性評価: **JSON 応答** DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion、CveId、EventTimestamp の各ユニークな組み合わせに対するエントリを含むテーブルを返します。 API は、organization内のデータを Json 応答としてプルします。 応答はページ分割されているため、応答の @odata.nextLink フィールドを使用して次の結果を取得できます。

    完全な "ソフトウェア脆弱性評価 (JSON 応答)" は、デバイスごとのorganizationのソフトウェア脆弱性評価のスナップショット全体を取得するために使用されます。 ただし、デルタ エクスポート API 呼び出しは、選択した日付と現在の日付 ("delta" API 呼び出し) の間で発生した変更のみをフェッチするために使用されます。 毎回大量のデータを含む完全なエクスポートを取得する代わりに、新しい、修正された、更新された脆弱性に関する特定の情報のみを取得します。 デルタ エクスポート JSON 応答 API 呼び出しを使用して、"修正された脆弱性の数" や "organization に追加された新しい脆弱性の数" などのさまざまな KPI を計算することもできます。

    ソフトウェアの脆弱性に対する Delta export JSON 応答 API 呼び出しでは、対象の日付範囲についてのみデータが返されるため、 *完全なエクスポート*とは見なされません。

収集されたデータ (*Json 応答*または*ファイル経由*) は、現在の状態の現在のスナップショットです。 履歴データは含まれません。 履歴データを収集するには、お客様が独自のデータ ストレージにデータを保存する必要があります。

### 1. ソフトウェア脆弱性評価のエクスポート (JSON 応答)

#### 1.1 API メソッドの説明

この API 応答には、デバイスごとにインストールされているソフトウェアのすべてのデータが含まれています。 DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion、CVEID のすべての一意の組み合わせのエントリを含むテーブルを返します。

##### 1.1.1 制限事項

- 最大ページ サイズは 200,000 です。
- この API のレート制限は、1 分あたり 30 呼び出しと 1 時間あたり 1,000 呼び出しです。

#### 1.2 アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

#### 1.3 URL

```http
GET /api/machines/SoftwareVulnerabilitiesByMachine
```

#### 1.4 パラメーター

- pageSize (既定値 = 50,000): 応答の結果の数。
- $top: 返す結果の数 ( @odata.nextLink は返されないため、すべてのデータをプルしません)。

#### 1.5 プロパティ

- 各レコードは 1 KB のデータです。 適切な pageSize パラメーターを選択するときは、このサイズを考慮する必要があります。
- 応答で他の列が返される場合があります。 これらの列は一時的であり、削除される可能性があるため、文書化された列のみを使用します。
- 次のテーブルで定義されているプロパティは、プロパティ ID でアルファベット順にリスト表示されます。 この API の実行中に、結果の出力は必ずしもこの表に記載されている順序で返されるとは限りません。

| プロパティ (ID) | データ型 | 説明 | 戻り値の例 |
| --- | --- | --- | --- |
| CveId | 文字列 | 一般的な脆弱性と公開 (CVE) システムのセキュリティの脆弱性に割り当てられた一意の識別子。 | CVE-2020-15992 |
| CvssScore | 倍精度浮動小数点数 | CVE の CVSS スコア。 | 6.2 |
| DeviceId | 文字列 | サービス内のデバイスの一意の識別子。 | 9eaf3a8b5962e0e6b1af9ec756664a9b823df2d1 |
| DeviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 | johnlaptop.europe.contoso.com |
| DiskPaths | Array[string] | デバイスに製品がインストールされていることを示すディスク証拠。 | ["C:\Program Files (x86)\Microsoft\Silverlight\Application\silverlight.exe"] |
| ExploitabilityLevel | 文字列 | この脆弱性の悪用可能性レベル (NoExploit、ExploitIsPublic、ExploitIsVerified、ExploitIsInKit) | ExploitIsInKit |
| FirstSeenTimestamp | 文字列 | この製品 CVE がデバイスに初めて表示されたとき。 | 2020-11-03 10:13:34.8476880 |
| ID | 文字列 | レコードの一意識別子。 | 123ABG55\_573AG&mnp! |
| LastSeenTimestamp | 文字列 | ソフトウェアがデバイスで最後に報告された時刻。 | 2020-11-03 10:13:34.8476880 |
| OSPlatform | 文字列 | デバイスで実行されているオペレーティング システムのプラットフォーム。 このプロパティは、Windows 10やWindows 11など、同じファミリ内のバリエーションを持つ特定のオペレーティング システムを示します。 詳細については、「サポートされているオペレーティング システムとプラットフォームMicrosoft Defender 脆弱性の管理」を参照してください。 | Windows10 とWindows 11 |
| RbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 このデバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" です。organizationに RBAC グループが含まれていない場合、値は "None" です。 | サーバー |
| RecommendationReference | 文字列 | このソフトウェアに関連する推奨事項 ID への参照。 | va*--microsoft--*silverlight |
| RecommendedSecurityUpdate (省略可能) | 文字列 | ソフトウェア ベンダーが脆弱性に対処するために提供するセキュリティ更新プログラムの名前または説明。 | 2020 年 4 月セキュリティ Updates |
| RecommendedSecurityUpdateId (省略可能) | 文字列 | 該当するセキュリティ更新プログラムの識別子、または対応するガイダンスまたはサポート情報 (KB) 記事の識別子 | 4550961 |
| RegistryPaths | Array[string] | 製品がデバイスにインストールされていることを示すレジストリの証拠。 | ["HKEY\_LOCAL\_MACHINE\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\MicrosoftSilverlight"] |
| SecurityUpdateAvailable | ブール値 | ソフトウェアでセキュリティ更新プログラムを使用できるかどうかを示します。 | 指定できる値は true または false です。 |
| SoftwareName | 文字列 | ソフトウェア製品の名前。 | Chrome |
| SoftwareVendor | 文字列 | ソフトウェア ベンダーの名前。 | Google |
| SoftwareVersion | 文字列 | ソフトウェア製品のバージョン番号。 | 81.0.4044.138 |
| VulnerabilitySeverityLevel | 文字列 | CVSS スコアに基づいてセキュリティの脆弱性に割り当てられた重大度レベル。 | 中 |

#### 1.6 例

##### 1.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/SoftwareVulnerabilitiesByMachine?pageSize=5
```

##### 1.6.2 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Collection(microsoft.windowsDefenderATP.api.AssetVulnerability)",
    "value": [
        {
            "id": "00044f612345baf759462dbe6db733b6a9c59ab4_edge_10.0.17763.1637__",
            "deviceId": "00044f612345daf756462bde6bd733b9a9c59ab4",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_18663b45912eed224b2de2f5ea3142726e63f16a.DomainPII_21eeb80d089e79bdfa178eabfa25e8de9acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0.17763.1637",
            "osArchitecture": "x64",
            "softwareVendor": "microsoft",
            "softwareName": "edge",
            "softwareVersion": "10.0.17763.1637",
            "cveId": null,
            "vulnerabilitySeverityLevel": null,
            "recommendedSecurityUpdate": null,
            "recommendedSecurityUpdateId": null,
            "recommendedSecurityUpdateUrl": null,
            "diskPaths": [],
            "registryPaths": [],
            "lastSeenTimestamp": "2020-12-30 14:17:26",
            "firstSeenTimestamp": "2020-12-30 11:07:15",
            "exploitabilityLevel": "NoExploit",
            "recommendationReference": "va-_-microsoft-_-edge",
            "securityUpdateAvailable": true
        },
        {
            "id": "00044f912345baf756462bde6db733b9a9c56ad4_.net_framework_4.0.0.0__",
            "deviceId": "00044f912345daf756462bde6db733b6a9c59ad4",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_18663b45912eed224b2be2f5ea3142726e63f16a.DomainPII_21eeb80b086e79bdfa178eabfa25e8de6acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0.17763.1637",
            "osArchitecture": "x64",
            "softwareVendor": "microsoft",
            "softwareName": ".net_framework",
            "softwareVersion": "4.0.0.0",
            "cveId": null,
            "vulnerabilitySeverityLevel": null,
            "recommendedSecurityUpdate": null,
            "recommendedSecurityUpdateId": null,
            "recommendedSecurityUpdateUrl": null,
            "diskPaths": [],
            "registryPaths": [
                "SOFTWARE\\Microsoft\\NET Framework Setup\\NDP\\v4.0\\Client\\Install"
            ],
            "lastSeenTimestamp": "2020-12-30 13:18:33",
            "firstSeenTimestamp": "2020-12-30 11:07:15",
            "exploitabilityLevel": "NoExploit",
            "recommendationReference": "va-_-microsoft-_-.net_framework",
            "securityUpdateAvailable": true
        },
        {
            "id": "00044f912345baf756462dbe6db733d6a9c59ab4_system_center_2012_endpoint_protection_4.10.209.0__",
            "deviceId": "00044f912345daf756462bde6db733b6a9c59ab4",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_18663b45912eed224b2be2f5ea3142726e63f16a.DomainPII_21eed80b089e79bdfa178eadfa25e8be6acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0.17763.1637",
            "osArchitecture": "x64",
            "softwareVendor": "microsoft",
            "softwareName": "system_center_2012_endpoint_protection",
            "softwareVersion": "4.10.209.0",
            "cveId": null,
            "vulnerabilitySeverityLevel": null,
            "recommendedSecurityUpdate": null,
            "recommendedSecurityUpdateId": null,
            "recommendedSecurityUpdateUrl": null,
            "diskPaths": [],
            "registryPaths": [
                "HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\Microsoft Security Client"
            ],
            "lastSeenTimestamp": "2020-12-30 14:17:26",
            "firstSeenTimestamp": "2020-12-30 11:07:15",
            "exploitabilityLevel": "NoExploit",
            "recommendationReference": "va-_-microsoft-_-system_center_2012_endpoint_protection",
            "securityUpdateAvailable": true
        },
        {
            "id": "00044f612345bdaf759462dbe6bd733b6a9c59ab4_onedrive_20.245.1206.2__",
            "deviceId": "00044f91234daf759492dbe6bd733b6a9c59ab4",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_189663d45612eed224b2be2f5ea3142729e63f16a.DomainPII_21eed80b086e79bdfa178eadfa25e8de6acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0.17763.1637",
            "osArchitecture": "x64",
            "softwareVendor": "microsoft",
            "softwareName": "onedrive",
            "softwareVersion": "20.245.1206.2",
            "cveId": null,
            "vulnerabilitySeverityLevel": null,
            "recommendedSecurityUpdate": null,
            "recommendedSecurityUpdateId": null,
            "recommendedSecurityUpdateUrl": null,
            "diskPaths": [],
            "registryPaths": [
                "HKEY_USERS\\S-1-5-21-2944539346-1310925172-2349113062-1001\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\OneDriveSetup.exe"
            ],
            "lastSeenTimestamp": "2020-12-30 13:18:33",
            "firstSeenTimestamp": "2020-12-30 11:07:15",
            "exploitabilityLevel": "NoExploit",
            "recommendationReference": "va-_-microsoft-_-onedrive",
            "securityUpdateAvailable": true
        },
        {
            "id": "00044f912345daf759462bde6db733b6a9c56ab4_windows_10_10.0.17763.1637__",
            "deviceId": "00044f912345daf756462dbe6db733d6a9c59ab4",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_18663b45912eeb224d2be2f5ea3142729e63f16a.DomainPII_21eeb80d086e79bdfa178eadfa25e8de6acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0.17763.1637",
            "osArchitecture": "x64",
            "softwareVendor": "microsoft",
            "softwareName": "windows_10" "Windows_11",
            "softwareVersion": "10.0.17763.1637",
            "cveId": null,
            "vulnerabilitySeverityLevel": null,
            "recommendedSecurityUpdate": null,
            "recommendedSecurityUpdateId": null,
            "recommendedSecurityUpdateUrl": null,
            "diskPaths": [],
            "registryPaths": [],
            "lastSeenTimestamp": "2020-12-30 14:17:26",
            "firstSeenTimestamp": "2020-12-30 11:07:15",
            "exploitabilityLevel": "NoExploit",
            "recommendationReference": "va-_-microsoft-_-windows_10" "va-_-microsoft-_-windows_11",
            "securityUpdateAvailable": true
        }
    ],
    "@odata.nextLink": "https://api.security.microsoft.com/api/machines/SoftwareVulnerabilitiesByMachine?pagesize=5&$skiptoken=eyJFeHBvcnREZWZpbml0aW9uIjp7IlRpbWVQYXRoIjoiMjAyMS0wMS0xMS8xMTAxLyJ9LCJFeHBvcnRGaWxlSW5kZXgiOjAsIkxpbmVTdG9wcGVkQXQiOjV9"
}
```

### 2. ソフトウェア脆弱性評価のエクスポート (ファイル経由)

非同期コピー状態のチェックや再試行を含むダウンロードワークフローについては、「 [評価エクスポートファイルのダウンロード](https://learn.microsoft.com/ja-jp/defender-endpoint/api/download-assessment-export-files)」を参照してください。

#### 2.1 API メソッドの説明

この API 応答には、デバイスごとにインストールされているソフトウェアのすべてのデータが含まれています。 DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion、CVEID のすべての一意の組み合わせのエントリを含むテーブルを返します。

##### 2.1.2 制限事項

この API のレート制限は、1 分あたり 5 回の呼び出しと 1 時間あたり 20 回の呼び出しです。

#### 2.2 権限

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

#### 2.3 URL

```http
GET /api/machines/SoftwareVulnerabilitiesExport
```

#### 2.4 パラメーター

- `sasValidHours`: ダウンロードURLが有効となる時間数。 最大は 6 時間です。

#### 2.5 プロパティ

- ファイルは、複数行の JSON 形式で GZIP 圧縮 & されます。
- ダウンロード URL は、 `sasValidHours` パラメーターを使用しない限り、1 時間有効です。
- データの最大ダウンロード速度を得るために、データが存在するのと同じAzureリージョンからダウンロードしていることを確認できます。
- 各レコードは 1 KB のデータです。 正しい pageSize パラメーターを選択するときは、これを考慮する必要があります。
- 応答で追加の列が返される場合があります。 これらの列は一時的であり、削除される可能性があるため、文書化された列のみを使用します。

| プロパティ (ID) | データ型 | 説明 | 戻り値の例 |
| --- | --- | --- | --- |
| ファイルをエクスポートする | array[string] | 組織の現在のスナップショットを保持しているファイルのダウンロード URL のリスト。 | ["https://tvmexportstrstgeus.blob.core.windows.net/tvm-export...1", "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export...2"] |
| GeneratedTime | 文字列 | エクスポートが生成された時刻。 | 2021-05-20T08:00:00Z |

#### 2.6 例

##### 2.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/SoftwareVulnerabilitiesExport
```

##### 2.6.2 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#microsoft.windowsDefenderATP.api.ExportFilesResponse",
    "exportFiles": [
        "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export/2021-01-11/1101/VaExport/json/OrgId=12345678-195f-4223-9c7a-99fb420fd000/part-00393-bcc26c4f-e531-48db-9892-c93ac5d72d5c.c000.json.gz?sv=2019-12-12&st=2021-01-11T11%3A35%3A13Z&se=2021-01-11T14%3A35%3A13Z&sr=b&sp=r&sig=...",
        "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export/2021-01-11/1101/VaExport/json/OrgId=12345678-195f-4223-9c7a-99fb420fd000/part-00393-bcc26c4f-e531-48db-9892-c93ac5d72d5c.c001.json.gz?sv=2019-12-12&st=2021-01-11T11%3A35%3A13Z&se=2021-01-11T14%3A35%3A13Z&sr=b&sp=r&sig=...",
        "https://tvmexportstrstgeus.blob.core.windows.net/tvm-export/2021-01-11/1101/VaExport/json/OrgId=12345678-195f-4223-9c7a-99fb420fd000/part-00393-bcc26c4f-e531-48db-9892-c93ac5d72d5c.c002.json.gz?sv=2019-12-12&st=2021-01-11T11%3A35%3A13Z&se=2021-01-11T14%3A35%3A13Z&sr=b&sp=r&sig=..."
    ],
    "generatedTime": "2021-01-11T11:01:00Z"
}
```

### 3. デルタ エクスポート ソフトウェアの脆弱性評価 (JSON 応答)

#### 3.1 API メソッドの説明

DeviceId、SoftwareVendor、SoftwareName、SoftwareVersion、CveId のすべての一意の組み合わせのエントリを含むテーブルを返します。 API は、organization内のデータを Json 応答としてプルします。 応答はページ分割されているため、応答の @odata.nextLink フィールドを使用して次の結果を取得できます。 デバイス別のorganizationのソフトウェア脆弱性評価のスナップショット全体を取得するために使用される完全なソフトウェア脆弱性評価 (JSON 応答) とは異なり、デルタ エクスポート JSON 応答 API 呼び出しは、選択した日付と現在の日付 ("delta" API 呼び出し) の間で発生した変更のみをフェッチするために使用されます。 毎回大量のデータを含む完全なエクスポートを取得する代わりに、新しい、修正された、更新された脆弱性に関する特定の情報のみを取得します。 デルタ エクスポート JSON 応答 API 呼び出しを使用して、"修正された脆弱性の数" や "organization に追加された新しい脆弱性の数" などのさまざまな KPI を計算することもできます。

デバイス別の**完全***なソフトウェア脆弱性評価 (フラット/フル VA)* を **6 時間**ごとに更新し、各スナップショットを BLOB ストレージに格納します。 API は常に最新のスナップショットを提供します。Get Endpoint の呼び出しが世代をトリガーしないことを強調するために、get エンドポイントの呼び出しは最新の Flat OR Delta After sinceTime を読み取るだけです。

完全 VA エクスポートが正常に完了すると **、Delta** によって処理された最新の Flat VA から新しいフラット VA への変更をキャプチャするデルタ エクスポートがトリガーされます。

**RBACスコープの重複:**

エクスポートのスコープは **RBACGroup です**。 ある RBAC グループから別の RBAC グループに移動するデバイスは、グローバル ビュー () でクエリを実行すると、Delta エクスポートに `RBACGroup=*`表示されます。前のグループの下に 1 回、状態が "固定" で、現在のグループの下に "新規" と表示されます。 デバイスごとに 1 つの権限のあるレコードが必要な場合は、 `rbacGroupId` とデバイス識別子を組み合わせて使用します (または、側で重複を解除します)。

##### 3.1.0 推奨されるプル パターン

1. **基準値** – お好みのペデンス(週1回で十分)のVA(フラットVA)エクスポートの完全な出力をダウンロードしてください。
2. **最新の状態を保つ** – フルスナップショット間でのデルタエクスポート(デルタは過去14日まで問い合わせ可能です)。
3. **RBAC 移動を処理** – デルタを処理する際、同じ `Id(deviceId_software_` バージョン \_ cve`)` が複数の `rbacGroupId` 値に表示されているエントリを重複排除します。
4. `Status`が`Fixed`されると、`EventTimestamp`と`FirstSeenTimestamp`の差から、CVEが修正された時期の推定値が得られ、デルタ生成間隔のため最大24時間まで細かく設定できます。

##### 3.1.1 制限事項

- 最大ページ サイズは 200,000 です。
- sinceTime パラメーターの最大日数は 14 日です。
- この API のレート制限は、1 分あたり 30 呼び出しと 1 時間あたり 1,000 呼び出しです。

#### 3.2 権限

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

#### 3.3 URL

```http
GET /api/machines/SoftwareVulnerabilityChangesByMachine
```

#### 3.4 パラメーター

- sinceTime (必須): データの変更を確認する開始時刻。 脆弱性管理は、6〜24時間ごとに新規および更新された脆弱性に関するデータを生成します。 返されるデータには、指定された SinceTime が属する世代期間に記録されたすべての変更と、その後の生成期間における最も最近生成されたデータまでの変更が含まれます。
- pageSize (既定値 = 50,000): 応答の結果の数。
- $top: 返す結果の数 ( @odata.nextLink は返されないため、すべてのデータをプルしません)。

#### 3.5 プロパティ

返される各レコードには、デバイス API による完全なエクスポート ソフトウェア脆弱性評価のすべてのデータと、 ***EventTimestamp*** と Status という 2 つのフィールドが含 ***まれています***。

- 応答で他の列が返される場合があります。 これらの列は一時的であり、削除される可能性があるため、文書化された列のみを使用します。
- 次のテーブルで定義されているプロパティは、プロパティ ID でアルファベット順にリスト表示されます。 この API を実行する場合、結果の出力は必ずしもこの表に記載されている順序で返されるわけではありません。

| プロパティ (ID) | データ型 | 説明 | 戻り値の例 |
| --- | --- | --- | --- |
| CveId | 文字列 | 一般的な脆弱性と公開 (CVE) システムのセキュリティの脆弱性に割り当てられた一意の識別子。 | CVE-2020-15992 |
| CvssScore | 倍精度浮動小数点数 | CVE の CVSS スコア。 | 6.2 |
| DeviceId | 文字列 | サービス内のデバイスの一意の識別子。 | 9eaf3a8b5962e0e6b1af9ec756664a9b823df2d1 |
| DeviceName | 文字列 | デバイスの完全修飾ドメイン名 (FQDN)。 | johnlaptop.europe.contoso.com |
| DiskPaths | Array[string] | デバイスに製品がインストールされていることを示すディスク証拠。 | ["C:\Program Files (x86)\Microsoft\Silverlight\Application\silverlight.exe"] |
| EventTimestamp | 文字列 | このデルタ イベントが見つかった時刻。 | 2020-11-03 10:13:34.8476880 |
| ExploitabilityLevel | 文字列 | この脆弱性の悪用可能性レベル (NoExploit、ExploitIsPublic、ExploitIsVerified、ExploitIsInKit) | ExploitIsInKit |
| IsOnboarded | ブール値 | デバイスがオンボードされているかどうかを示します。 | 指定できる値は true または false です。 |
| FirstSeenTimestamp | 文字列 | この製品の CVE がデバイスに初めて表示されたとき。 | 2020-11-03 10:13:34.8476880 |
| ID | 文字列 | レコードの一意識別子。 | 123ABG55\_573AG&mnp! |
| LastSeenTimestamp | 文字列 | ソフトウェアがデバイスで最後に報告された時刻。 | 2020-11-03 10:13:34.8476880 |
| OSPlatform | 文字列 | デバイスで実行されているオペレーティング システムのプラットフォーム。Windows 10やWindows 11など、同じファミリ内のバリエーションを持つ特定のオペレーティング システム。 詳細については、「サポートされているオペレーティング システムとプラットフォームMicrosoft Defender 脆弱性の管理」を参照してください。 | Windows10 とWindows 11 |
| RbacGroupName | 文字列 | ロールベースのアクセス制御 (RBAC) グループ。 このデバイスが RBAC グループに割り当てられていない場合、値は "未割り当て" です。 | サーバー |
| RecommendationReference | 文字列 | このソフトウェアに関連する推奨事項 ID への参照。 | va--microsoft--silverlight |
| RecommendedSecurityUpdate | 文字列 | ソフトウェア ベンダーが脆弱性に対処するために提供するセキュリティ更新プログラムの名前または説明。 | 2020 年 4 月セキュリティ Updates |
| RecommendedSecurityUpdateId | 文字列 | 該当するセキュリティ更新プログラムの識別子、または対応するガイダンスまたはサポート情報 (KB) 記事の識別子 | 4550961 |
| RegistryPaths | Array[string] | 製品がデバイスにインストールされていることを示すレジストリの証拠。 | ["HKEY\_LOCAL\_MACHINE\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\Google Chrome"] |
| SoftwareName | 文字列 | ソフトウェア製品の名前。 | Chrome |
| SoftwareVendor | 文字列 | ソフトウェア ベンダーの名前。 | Google |
| SoftwareVersion | 文字列 | ソフトウェア製品のバージョン番号。 | 81.0.4044.138 |
| 状態 | 文字列 | **新規** (デバイスに導入された新たな脆弱性の場合)(1) **修正** 済み(この脆弱性がデバイスに存在しなくなった場合、つまり修復済み)。 (2) **更新 (** デバイスの脆弱性が変更された場合)。可能な変更は、CVSS スコア、悪用可能性レベル、重大度レベル、DiskPaths、RegistryPaths、RecommendedSecurityUpdate) です。 | Fixed |
| VulnerabilitySeverityLevel | 文字列 | セキュリティの脆弱性に割り当てられ、CVSS スコアに基づく重大度レベル。 | 中 |

##### 説明

- ソフトウェアがバージョン 1.0 からバージョン 2.0 に更新され、両方のバージョンが CVE-A に公開されている場合は、次の 2 つの別個のイベントを受け取ります。

    1. 修正済み: バージョン 1.0 の CVE-A が修正されました。
    2. 新規: バージョン 2.0 の CVE-A が追加されました。
- 特定の脆弱性 (CVE-A など) が、バージョン 1.0 のソフトウェアで特定の時刻 (たとえば 1 月 10 日) に最初に検出され、数日後にソフトウェアがバージョン 2.0 に更新され、同じ CVE-A にも公開された場合、次の 2 つの分離されたイベントが発生します。

    1. 修正済み: CVE-X、FirstSeenTimestamp 1 月 10 日バージョン 1.0。
    2. 新機能: CVE-X、FirstSeenTimestamp 1 月 10 日バージョン 2.0。

#### 3.6 例

##### 3.6.1 要求の例

```http
GET https://api.security.microsoft.com/api/machines/SoftwareVulnerabilityChangesByMachine?pageSize=5&sinceTime=2021-05-19T18%3A35%3A49.924Z
```

##### 3.6.2 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Collection(microsoft.windowsDefenderATP.api.DeltaAssetVulnerability)",
    "value": [
        {
            "id": "008198251234544f7dfa715e278d4cec0c16c171_chrome_87.0.4280.88__",
            "deviceId": "008198251234544f7dfa715e278b4cec0c19c171",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_1c8fee370690ca24b6a0d3f34d193b0424943a8b8.DomainPII_0dc1aee0fa366d175e514bd91a9e7a5b2b07ee8e.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0.19042.685",
            "osArchitecture": "x64",
            "softwareVendor": "google",
            "softwareName": "chrome",
            "softwareVersion": "87.0.4280.88",
            "cveId": null,
            "vulnerabilitySeverityLevel": null,
            "recommendedSecurityUpdate": null,
            "recommendedSecurityUpdateId": null,
            "recommendedSecurityUpdateUrl": null,
            "diskPaths": [
                "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe"
            ],
            "registryPaths": [
                "HKEY_LOCAL_MACHINE\\SOFTWARE\\WOW6432Node\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\Google Chrome"
            ],
            "lastSeenTimestamp": "2021-01-04 00:29:42",
            "firstSeenTimestamp": "2020-11-06 03:12:44",
            "exploitabilityLevel": "NoExploit",
            "recommendationReference": "va-_-google-_-chrome",
            "status": "Fixed",
            "eventTimestamp": "2020-11-03 10:13:34.8476880"
        },
        {
            "id": "00e59c61234533860738ecf488eec8abf296e41e_onedrive_20.64.329.3__",
            "deviceId": "00e56c91234533860738ecf488eec8abf296e41e",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_82c13a8ad8cf3dbaf7bf34fada9fa3aebc124116.DomainPII_21eeb80d086e79dbfa178eadfa25e8de9acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0.18363.1256",
            "osArchitecture": "x64",
            "softwareVendor": "microsoft",
            "softwareName": "onedrive",
            "softwareVersion": "20.64.329.3",
            "cveId": null,
            "vulnerabilitySeverityLevel": null,
            "recommendedSecurityUpdate": null,
            "recommendedSecurityUpdateId": null,
            "recommendedSecurityUpdateUrl": null,
            "diskPaths": [],
            "registryPaths": [
                "HKEY_USERS\\S-1-5-21-2127521184-1604012920-1887927527-24918864\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\OneDriveSetup.exe"
            ],
            "lastSeenTimestamp": "2020-12-11 19:49:48",
            "firstSeenTimestamp": "2020-12-07 18:25:47",
            "exploitabilityLevel": "NoExploit",
            "recommendationReference": "va-_-microsoft-_-onedrive",
            "status": "Fixed",
            "eventTimestamp": "2020-11-03 10:13:34.8476880"
        },
        {
            "id": "01aa8c73095bb12345918663f3f94ce322107d24_firefox_83.0.0.0_CVE-2020-26971_",
            "deviceId": "01aa8c73065bb12345918693f3f94ce322107d24",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_42684eb981bea2d670027e7ad2caafd3f2b381a3.DomainPII_21eed80b086e76dbfa178eabfa25e8de9acfa346.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0.19042.685",
            "osArchitecture": "x64",
            "softwareVendor": "mozilla",
            "softwareName": "firefox",
            "softwareVersion": "83.0.0.0",
            "cveId": "CVE-2020-26971",
            "vulnerabilitySeverityLevel": "High",
            "recommendedSecurityUpdate": "193220",
            "recommendedSecurityUpdateId": null,
            "recommendedSecurityUpdateUrl": null,
            "diskPaths": [
                "C:\\Program Files (x86)\\Mozilla Firefox\\firefox.exe"
            ],
            "registryPaths": [
                "HKEY_LOCAL_MACHINE\\SOFTWARE\\WOW6432Node\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\Mozilla Firefox 83.0 (x86 en-US)"
            ],
            "lastSeenTimestamp": "2021-01-05 17:04:30",
            "firstSeenTimestamp": "2020-05-06 12:42:19",
            "exploitabilityLevel": "NoExploit",
            "recommendationReference": "va-_-mozilla-_-firefox",
            "status": "Fixed",
            "eventTimestamp": "2020-11-03 10:13:34.8476880"
        },
        {
            "id": "026f0fcb12345fbd2decd1a339702131422d362e_project_16.0.13701.20000__",
            "deviceId": "029f0fcb13245fbd2decd1a336702131422d392e",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_a5706750acba75f15d69cd17f4a7fcd268d6422c.DomainPII_f290e982685f7e8eee168b4332e0ae5d2a069cd6.corp.contoso.com",
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0.19042.685",
            "osArchitecture": "x64",
            "softwareVendor": "microsoft",
            "softwareName": "project",
            "softwareVersion": "16.0.13701.20000",
            "cveId": null,
            "vulnerabilitySeverityLevel": null,
            "recommendedSecurityUpdate": null,
            "recommendedSecurityUpdateId": null,
            "recommendedSecurityUpdateUrl": null,
            "diskPaths": [],
            "registryPaths": [
                "HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\ProjectProRetail - en-us"
            ],
            "lastSeenTimestamp": "2021-01-03 23:38:03",
            "firstSeenTimestamp": "2019-08-01 22:56:12",
            "exploitabilityLevel": "NoExploit",
            "recommendationReference": "va-_-microsoft-_-project",
            "status": "Fixed",
            "eventTimestamp": "2020-11-03 10:13:34.8476880"
        },
        {
            "id": "038df381234510b357ac19d0113ef622e4e212b3_chrome_81.0.4044.138_CVE-2020-16011_",
            "deviceId": "038df381234510d357ac19b0113ef922e4e212b3",
            "rbacGroupName": "hhh",
            "deviceName": "ComputerPII_365f5c0bb7202c163937dad3d017969b2d760eb4.DomainPII_29596a43a2ef2bbfa00f6a16c0cb1d108bc63e32.DomainPII_3c5fefd2e6fda2f36257359404f6c1092aa6d4b8.net",
            "osPlatform": "Windows10" "Windows11",
            "osVersion": "10.0.18363.1256",
            "osArchitecture": "x64",
            "softwareVendor": "google",
            "softwareName": "chrome",
            "softwareVersion": "81.0.4044.138",
            "cveId": "CVE-2020-16011",
            "vulnerabilitySeverityLevel": "High",
            "recommendedSecurityUpdate": "ADV 200002",
            "recommendedSecurityUpdateId": null,
            "recommendedSecurityUpdateUrl": null,
            "diskPaths": [
                "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe"
            ],
            "registryPaths": [
                "HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\{C4EBFDFD-0C55-3E5F-A919-E3C54949024A}"
            ],
            "lastSeenTimestamp": "2020-12-10 22:45:41",
            "firstSeenTimestamp": "2020-07-26 02:13:43",
            "exploitabilityLevel": "NoExploit",
            "recommendationReference": "va-_-google-_-chrome",
            "status": "Fixed",
            "eventTimestamp": "2020-11-03 10:13:34.8476880"
        }
    ],
    "@odata.nextLink": "https://wpatdadi-eus-stg.cloudapp.net/api/machines/SoftwareVulnerabilitiesTimeline?sincetime=2021-01-11&pagesize=5&$skiptoken=eyJFeHBvcnREZWZpbml0aW9uIjp7IlRpbWVQYXRoIjoiMjAyMS0wMS0xMS8xMTAxLyJ9LCJFeHBvcnRGaWxlSW5kZXgiOjAsIkxpbmVTdG9wcGVkQXQiOjV9"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-authenticated-scan-properties"} -->
## 認証済みスキャンの方法とプロパティ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-authenticated-scan-properties
- Service: defender-endpoint / reference
- Article date: 2025-11-10
- Summary: API 応答には、テナントMicrosoft Defender 脆弱性の管理作成された認証済みスキャンが含まれています。 すべてのスキャン、すべてのスキャン定義を要求したり、認証されたスキャンの新しいネットワークを追加したりできます。

[ネットワーク認証スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/network-devices)の詳細については、こちらをご覧ください。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### プロパティ

| プロパティ | データ型 | 説明 |
| --- | --- | --- |
| id | 文字列 | スキャン ID。 |
| scanType | 列挙 | スキャンの種類。 使用可能な値は、 `Network`です。 |
| scanName | 文字列 | スキャンの名前。 |
| isActive | ブール値 | スキャンがアクティブに実行されているかどうかを示す状態。 |
| Orgid | 文字列 | 関連するorganization ID。 |
| intervalInHours | Int | スキャンを実行する間隔。 |
| createdBy | 文字列 | スキャンを作成したユーザーの一意の ID。 |
| Targettype | 文字列 | ターゲット フィールドのターゲットの種類。 使用できる型は、 `IP Address` または `Hostname`です。 既定値は IP アドレスです。 |
| ターゲット | 文字列 | スキャンするターゲットのコンマ区切りのリスト (IP アドレスまたはホスト名)。 |
| scanAuthenticationParams | オブジェクト | 認証パラメーターを表すオブジェクトについては、「想定されるフィールドの 認証パラメーター オブジェクトのプロパティ 」を参照してください。 このプロパティは、新しいスキャンを作成するときに必須であり、スキャンを更新する場合は省略可能です。 |
| scannerAgent | オブジェクト | スキャナー エージェントを表すオブジェクトには、スキャン デバイスのマシン ID が含まれます。 |

#### 認証パラメーター オブジェクトのプロパティ

| プロパティ | データ型 | 説明 |
| --- | --- | --- |
| @odata.type | 列挙 | スキャンの種類の認証パラメーター。 使用可能な値は、`#microsoft.windowsDefenderATP.api.SnmpAuthParams` スキャンの種類に`Network`です。 |
| 型 | 列挙 | 認証方法。 使用可能な値は、 @odata.type プロパティによって異なります。  - @odata.type が `SnmpAuthParams`の場合、使用可能な値は `CommunityString`、 `NoAuthNoPriv`、 `AuthNoPriv`、 `AuthPriv`。 |
| KeyVaultUrl | String (省略可能) | スキャナーが資格情報を取得する KeyVault を指定する省略可能なプロパティ。 KeyVault が指定されている場合は、ユーザー名、パスワードを指定する必要はありません。 |
| KeyVaultSecretName | String (省略可能) | スキャナーが資格情報を取得する KeyVault シークレット名を指定する省略可能なプロパティ。 KeyVault が指定されている場合は、ユーザー名、パスワードを指定する必要はありません。 |
| Username | String (省略可能) | `SnmpAuthParams`以外の種類の`CommunityString`を選択する場合のユーザー名。 |
| CommunityString | String (省略可能) | で `SnmpAuthParams` を選択するときに使用するコミュニティ文字列 `CommunityString` |
| AuthProtocol | String (省略可能) | `SnmpAuthParams`と`AuthNoPriv`または`AuthPriv`で使用する認証プロトコル。 使用可能な値は、 `MD5`、 `SHA1`です。 |
| AuthPassword | String (省略可能) | `SnmpAuthParams`と`AuthNoPriv`または`AuthPriv`で使用する認証パスワード。 |
| PrivProtocol | String (省略可能) | `SnmpAuthParams`と`AuthPriv`で使用する Priv プロトコル。 使用可能な値は、`DES`、`3DES`、`AES` です。 |
| PrivPassword | String (省略可能) | `SnmpAuthParams`と`AuthPriv`で使用するプライベート パスワード。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-browser-extensions-permission-info"} -->
## ブラウザー拡張機能のアクセス許可情報を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-browser-extensions-permission-info
- Service: defender-endpoint / reference
- Article date: 2025-11-10
- Summary: ブラウザー拡張機能に必要なすべてのアクセス許可の一覧を取得します

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

特定のブラウザー拡張機能によって要求されたすべてのアクセス許可の一覧を取得します。 これは静的なデータの説明であり、主に [ブラウザー拡張機能のエクスポート評価 API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-browser-extensions) によって返されるデータを強化するために使用されます。

これらの API を組み合わせることにより、ブラウザー拡張機能の [エクスポート評価](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-browser-extensions) 結果に表示されるブラウザー拡張機能によって要求されたアクセス許可の説明が表示されます。

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

- `$filter`次のプロパティを使用します。
    - `id`
    - `name`
    - `description`
    - `cvssV3`
    - `publishedOn`
    - `severity`
    - `updatedOn`
- `$top` 最大値が 10,000 です。
- `$skip`

Microsoft Defender for Endpointを使用した [OData クエリの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)例を参照してください。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

### HTTP 要求

```http
GET api/browserextensions/permissionsinfo
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは 200 OK を返し、本文のブラウザー拡張機能によって要求されたすべてのアクセス許可の一覧が返されます。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/browserextensions/permissionsinfo
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#BrowserExtension",
    "value": [
{
  "value": [
    {
      "key": "audioCapture",
      "permissionName": "Capture audio from attached mic or webcam",
      "description": "Capture audio from attached mic or webcam. Could be used to listen in on use."
    },
    {
      "key": "app.window.fullscreen.overrideEsc",
      "permissionName": "Prevent escape button from exiting fullscreen",
      "description": "Can prevent escape button from exiting fullscreen."
    },
    {
      "key": "browsingData",
      "permissionName": "Clear browsing data",
      "description": "Clears browsing data which could result in a forensics/logging issues."
    },
    {
      "key": "content_security_policy",
      "permissionName": "Can manipulate default Content Security Policy (CSP)",
      "description": "CSP works as a block/allow listing mechanism for resources loaded or executed by your extensions. Can manipulate default CSP."
    }

            ]
}
    ]
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-device-secure-score"} -->
## デバイスのセキュリティ スコアを取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-device-secure-score
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: 組織のデバイスのセキュリティ スコアを取得します。

[デバイスの Microsoft セキュリティ スコアを取得します](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-microsoft-secure-score-devices)。 デバイスの Microsoft セキュア スコアが高いということは、エンドポイントがサイバー セキュリティの脅威攻撃に対してより回復力があることを意味します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Score.Read.All | '脅威と脆弱性の管理スコアの読み取り' |
| 委任 (職場または学校のアカウント) | Score.Read | '脅威と脆弱性の管理スコアの読み取り' |

### HTTP 要求

```http
GET /api/configurationScore
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは 200 OK を返し、応答本文にはデバイスのセキュリティ スコア データが含まれます。

### 例

#### 要求の例

以下は、要求の例です。

```http
GET https://api.security.microsoft.com/api/configurationScore
```

#### 応答の例

短い応答リストの例を次に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#ConfigurationScore/$entity",
    "time": "2019-12-03T09:15:58.1665846Z",
    "score": 340
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-discovered-vulnerabilities"} -->
## 検出された脆弱性を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-discovered-vulnerabilities
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: 特定のデバイス ID に関連して検出された脆弱性のコレクションを取得します。

### API の説明

特定のデバイス ID に関連して検出された脆弱性のコレクションを取得します。

### 制限事項

この API のレート制限は、1 分あたり 50 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

### HTTP 要求

```http
GET /api/machines/{machineId}/vulnerabilities
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは、検出された脆弱性情報を本文に含む 200 OK を返します。

### 例

#### 要求

以下は、要求の例です。

```http
GET https://api.security.microsoft.com/api/machines/ac233fa6208e1579620bf44207c4006ed7cc4501/vulnerabilities
```

#### 応答

以下は、応答の例です。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Collection(Analytics.Contracts.PublicAPI.PublicVulnerabilityDto)",
    "value": [
        {
            "id": "CVE-2019-1348",
            "name": "CVE-2019-1348",
            "description": "Git could allow a remote attacker to bypass security restrictions, caused by a flaw in the --export-marks option of git fast-import. By persuading a victim to import specially-crafted content, an attacker could exploit this vulnerability to overwrite arbitrary paths.",
            "severity": "Medium",
            "cvssV3": 4.3,
            "exposedMachines": 1,
            "publishedOn": "2019-12-13T00:00:00Z",
            "updatedOn": "2019-12-13T00:00:00Z",
            "publicExploit": false,
            "exploitVerified": false,
            "exploitInKit": false,
            "exploitTypes": [],
            "exploitUris": []
        }
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-domain-related-alerts"} -->
## ドメイン関連のアラート API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-domain-related-alerts
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: Get domain-relateds alerts API を使用して、Microsoft Defender for Endpointの特定のドメイン アドレスに関連するアラートを取得する方法について説明します。

### API の説明

特定のドメイン アドレスに関連 [するアラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts) のコレクションを取得します。

### 制限事項

- 構成した保有期間に応じて、最後に更新されたアラートに対してクエリを実行できます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合、ユーザーは少なくとも次のロールのアクセス許可を持っている必要があります: `View Data`。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

応答には、デバイス グループの設定に基づいて、ユーザーがアクセスできるデバイスに関連付けられたアラートのみが含まれます。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Alert.ReadWrite.All | 'すべてのアラートの読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Alert.ReadWrite | 'アラートの読み取りと書き込み' |

### HTTP 要求

```http
GET /api/domains/{domain}/alerts
```

### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| Authorization | String |

### 要求本文

Empty

### 応答

成功し、ドメインが存在する場合 - [アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts) エンティティの一覧で 200 OK。 ドメインが存在しない場合 - 空のセットで 200 OK。

### 例

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/domains/client.wns.windows.com/alerts
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-domain-related-machines"} -->
## ドメイン関連のマシン API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-domain-related-machines
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: ドメイン関連のマシンの取得 API を使用して、Microsoft Defender for Endpointのドメインとの間で通信するマシンを取得する方法について説明します。

### API の説明

特定のドメイン アドレスとの間で通信した [Machines](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) のコレクションを取得します。

### 制限事項

- 構成した保有期間に応じて、最終更新日時のデバイスに対してクエリを実行できます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。
- 結果の応答は、500 台のデバイスに制限されます。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも次のロールのアクセス許可が必要です: `View Data`。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- 応答には、デバイス グループの設定に基づいて、ユーザーがアクセスできるデバイスのみが含まれます。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | `Machine.ReadWrite.All` | `Read and write all machine information` |
| 委任 (職場または学校のアカウント) | `Machine.ReadWrite` | `Read and write machine information` |

### HTTP 要求

```http
GET /api/domains/{domain}/machines
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | `Bearer {token}`。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、ドメインが存在する場合:

- [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) エンティティの一覧で 200 OK

ドメインが存在しない場合:

- 空のセットで 200 OK

### 例

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/domains/api.security.microsoft.com/machines
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-domain-statistics"} -->
## ドメイン統計 API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-domain-statistics
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: Get domain statistics API を使用して、Microsoft Defender for Endpointで指定されたドメインの統計情報を取得する方法について説明します。

### API の説明

指定されたドメインの統計を取得します。

### 制限事項

- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。
- `lookbackhours`の最大値は 720 時間 (30 日) です。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Url。Read.All | 'URL の読み取り' |
| 委任 (職場または学校のアカウント) | Url。Read.All | 'URL の読み取り' |

### HTTP 要求

```http
GET /api/domains/{domain}/stats
```

### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| Authorization | ベアラー {token}。 **必須**。 |

### 要求 URI パラメーター

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| lookBackHours | Int32 | 統計を取得するために検索する時間を定義します。 既定値は 30 日です。 **オプション**。 |

### 要求本文

Empty

### 応答

成功し、ドメインが存在する場合 - 200 OK、応答本文に統計オブジェクト。 ドメインが存在しない場合 - 200 OK、普及率を 0 に設定します。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/domains/example.com/stats?lookBackHours=48
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#microsoft.windowsDefenderATP.api.InOrgDomainStats",
    "host": "example.com",
    "organizationPrevalence": 4070,
    "orgFirstSeen": "2017-07-30T13:23:48Z",
    "orgLastSeen": "2017-08-29T13:09:05Z"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-exposure-score"} -->
## 暴露スコアを取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-exposure-score
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: 組織の公開スコアを取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

組織の公開スコアを取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Score.Read.All | '脅威と脆弱性の管理スコアの読み取り' |
| 委任 (職場または学校のアカウント) | Score.Read | '脅威と脆弱性の管理スコアの読み取り' |

### HTTP 要求

```http
GET /api/exposureScore
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは応答本文に露出データを含む 200 OK を返します。

### 例

#### 要求

以下は、要求の例です。

```http
GET https://api.security.microsoft.com/api/exposureScore
```

#### 応答

短縮された応答リストの例を次に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#ExposureScore/$entity",
    "time": "2019-12-03T07:23:53.280499Z",
    "score": 33.491554051195706
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-file-information"} -->
## ファイル情報 API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-file-information
- Service: defender-endpoint / reference
- Article date: 2025-11-12
- Summary: ファイル情報の取得 API を使用して、Microsoft Defender for Endpointで Sha1、Sha256、または MD5 識別子によってファイルを取得する方法について説明します。

### API の説明

識別子 Sha1 または Sha256 でファイルを取得[します](https://learn.microsoft.com/ja-jp/defender-endpoint/api/files)

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | File.Read.All | 'すべてのファイル プロファイルの読み取り' |
| 委任 (職場または学校のアカウント) | File.Read.All | 'すべてのファイル プロファイルの読み取り' |

### HTTP 要求

```http
GET /api/files/{id}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、ファイルが存在する場合 - 本文の [ファイル](https://learn.microsoft.com/ja-jp/defender-endpoint/api/files) エンティティで 200 OK。 ファイルが存在しない場合 - 404 が見つかりません。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/files/4388963aaa83afe2042a46a3c017ad50bdcdafb3
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Files/$entity",
    "sha1": "4388963aaa83afe2042a46a3c017ad50bdcdafb3",
    "sha256": "413c58c8267d2c8648d8f6384bacc2ae9c929b2b96578b6860b5087cd1bd6462",
    "globalPrevalence": 180022,
    "globalFirstObserved": "2017-09-19T03:51:27.6785431Z",
    "globalLastObserved": "2020-01-06T03:59:21.3229314Z",
    "size": 22139496,
    "fileType": "APP",
    "isPeFile": true,
    "filePublisher": "CHENGDU YIWO Tech Development Co., Ltd.",
    "fileProductName": "EaseUS MobiSaver for Android",
    "signer": "CHENGDU YIWO Tech Development Co., Ltd.",
    "issuer": "VeriSign Class 3 Code Signing 2010 CA",
    "signerHash": "6c3245d4a9bc0244d99dff27af259cbbae2e2d16",
    "isValidCertificate": false,
    "determinationType": "Pua",
    "determinationValue": "PUA:Win32/FusionCore"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-file-related-alerts"} -->
## ファイル関連のアラート API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-file-related-alerts
- Service: defender-endpoint / reference
- Article date: 2025-11-12
- Summary: ファイル関連のアラートの取得 API を使用して、Microsoft Defender for Endpointの特定のファイル ハッシュに関連するアラートのコレクションを取得する方法について説明します。

### API の説明

特定のファイル ハッシュに関連するアラートのコレクションを取得します。

### 制限事項

- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。
- SHA-1 ハッシュ関数のみがサポートされています (MD5 または SHA-256 ではありません)。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- 応答には、デバイス グループの設定に基づいて、ユーザーがアクセスできるデバイスに関連付けられたアラートのみが含まれます。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Alert.ReadWrite.All | 'すべてのアラートの読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Alert.ReadWrite | 'アラートの読み取りと書き込み' |

### HTTP 要求

```http
GET /api/files/{id}/alerts
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、ファイルが存在する場合 - 本文に [アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts) エンティティの一覧を含む 200 OK。 ファイルが存在しない場合 - 空のセットで 200 OK。

### 例

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/files/6532ec91d513acc05f43ee0aa3002599729fd3e1/alerts
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-file-related-machines"} -->
## ファイル関連のマシン API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-file-related-machines
- Service: defender-endpoint / reference
- Article date: 2025-11-12
- Summary: ファイル関連のマシンの取得 API を使用して、Microsoft Defender for Endpointのファイル ハッシュに関連するマシンのコレクションを取得する方法について説明します。

### API の説明

特定のファイル ハッシュに関連する [Machines](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) のコレクションを取得します。

### 制限事項

- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。
- SHA-1 ハッシュ関数のみがサポートされています (MD5 または SHA-256 ではありません)。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- 応答には、デバイス グループの設定に基づいて、ユーザーがアクセスできるデバイスのみが含まれます。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.ReadWrite | 'マシン情報の読み取りと書き込み' |

### HTTP 要求

```http
GET /api/files/{id}/machines
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、ファイルが存在する場合 - 本文に [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) エンティティの一覧を含む 200 OK。 ファイルが存在しない場合 - 空のセットで 200 OK。

### 例

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/files/1e5bc9d7e413ddd7902c2932e418702b84d0cc07/machines
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-file-statistics"} -->
## ファイル統計 API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-file-statistics
- Service: defender-endpoint / reference
- Article date: 2025-11-12
- Summary: ファイル統計の取得 API を使用して、Microsoft Defender for Endpointで指定されたファイルの統計情報を取得する方法について説明します。

### API の説明

指定されたファイルの統計情報を取得します。

### 制限事項

- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。
- `lookbackhours`の最大値は 720 時間 (30 日) です。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | File.Read.All | 'ファイル プロファイルの読み取り' |
| 委任 (職場または学校のアカウント) | File.Read.All | 'ファイル プロファイルの読み取り' |

### HTTP 要求

```http
GET /api/files/{id}/stats
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求 URI パラメーター

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| lookBackHours | Int32 | 統計を取得するために検索する時間を定義します。 既定値は 30 日です。 **オプション**。 |

### 要求本文

Empty

### 応答

成功し、ファイルが存在する場合 - 本文に統計データを含む 200 OK。 ファイルが存在しない場合 - 404 が見つかりません。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/files/0991a395da64e1c5fbe8732ed11e6be064081d9f/stats?lookBackHours=48
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#microsoft.windowsDefenderATP.api.InOrgFileStats",
    "sha1": "0991a395da64e1c5fbe8732ed11e6be064081d9f",
    "organizationPrevalence": 14850,
    "orgFirstSeen": "2019-12-07T13:44:16Z",
    "orgLastSeen": "2020-01-06T13:39:36Z",
    "globallyPrevalence": 705012,
    "globalFirstObserved": "2015-03-19T12:20:07.3432441Z",
    "globalLastObserved": "2020-01-06T13:39:36Z",
    "topFileNames": [
        "MREC.exe"
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-installed-software"} -->
## インストールされたソフトウェアを取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-installed-software
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: 特定のデバイス ID に関連するインストール済みソフトウェアのコレクションを取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

特定のデバイス ID に関連するインストール済みソフトウェアのコレクションを取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

### HTTP 要求

```http
GET /api/machines/{machineId}/software
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは、本体にインストールされているソフトウェア情報を含む 200 OK を返します。

### 例

#### 要求の例

以下は、要求の例です。

```http
GET https://api.security.microsoft.com/api/machines/ac233fa6208e1579620bf44207c4006ed7cc4501/software
```

#### 応答の例

応答の例を下に示します。

```json
{
"@odata.context": "https://api.security.microsoft.com/api/$metadata#Software",
"value": [
        {
"id": "microsoft-_-internet_explorer",
"name": "internet_explorer",
"vendor": "microsoft",
"weaknesses": 67,
"publicExploit": true,
"activeAlert": false,
"exposedMachines": 42115,
"impactScore": 46.2037163
        }
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-investigation-collection"} -->
## 調査 API の一覧表示 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-investigation-collection
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: この API を使用して、Investigations コレクションの取得に関連する呼び出しを作成します。

### API の説明

調査のコレクションを取得 [します](https://learn.microsoft.com/ja-jp/defender-endpoint/api/investigation)。

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

- `$filter`次のプロパティを使用します。
    - `startTime`
    - `id`
    - `state`
    - `machineId`
    - `triggeringAlertId`
- `$stop` 最大値が 10,000 です。
- `$skip`

Microsoft Defender for Endpointを使用した [OData クエリの例を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)参照してください

### 制限事項

- 最大ページ サイズは 10,000 です。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーは、少なくとも次のロールアクセス許可を持っている必要があります: `View Data`。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Alert.ReadWrite.All | `Read and write all alerts` |
| 委任 (職場または学校のアカウント) | Alert.ReadWrite | `Read and write alerts` |

### HTTP 要求

```http
GET https://api.security.microsoft.com/api/investigations
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは [、Investigations](https://learn.microsoft.com/ja-jp/defender-endpoint/api/investigation) エンティティのコレクションを含む 200 OK 応答コードを返します。

### 例

#### 要求の例

すべての調査を取得する要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/investigations
```

#### 応答の例

応答の例を次に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Investigations",
    "value": [
        {
            "id": "63017",
            "startTime": "2020-01-06T14:11:34Z",
            "endTime": null,
            "state": "Running",
            "cancelledBy": null,
            "statusDetails": null,
            "machineId": "a69a22debe5f274d8765ea3c368d00762e057b30",
            "computerDnsName": "desktop-gtrcon0",
            "triggeringAlertId": "da637139166940871892_-598649278"
        }
        ...
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-investigation-object"} -->
## 調査オブジェクト API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-investigation-object
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: この API を使用して、調査オブジェクトの取得に関連する呼び出しを作成する

### API の説明

ID で特定の [調査](https://learn.microsoft.com/ja-jp/defender-endpoint/api/investigation) を取得します。  ID には、調査 ID または調査トリガーアラート ID を指定できます。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 T アクセス許可を選択する方法の詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Alert.ReadWrite.All | 'すべてのアラートの読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Alert.ReadWrite | 'アラートの読み取りと書き込み' |

### HTTP 要求

```http
GET https://api.security.microsoft.com/api/investigations/{id}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは [、Investigations](https://learn.microsoft.com/ja-jp/defender-endpoint/api/investigation) エンティティを含む 200 OK 応答コードを返します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-ip-related-alerts"} -->
## IP 関連のアラート API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-ip-related-alerts
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: Microsoft Defender for Endpointを使用して、特定の IP アドレスに関連するアラートのコレクションを取得します。

### API の説明

特定の IP アドレスに関連するアラートのコレクションを取得します。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーは、少なくとも次のロールアクセス許可を持っている必要があります: `View Data`。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles) 」を参照してください。
- 応答には、デバイス グループの設定に基づいて、ユーザーがアクセスできるデバイスに関連付けられたアラートのみが含まれます (詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups) 」を参照してください)

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Alert.Read.All | `Read all alerts` |
| アプリケーション | Alert.ReadWrite.All | `Read and write all alerts` |
| 委任 (職場または学校のアカウント) | Alert.Read | `Read alerts` |
| 委任 (職場または学校のアカウント) | Alert.ReadWrite | `Read and write alerts` |

### HTTP 要求

```http
GET /api/ips/{ip}/alerts
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、IP が存在する場合 - 本文に [アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts) エンティティの一覧を含む 200 OK。 IP アドレスが不明だが有効な場合は、空のセットが返されます。 IP アドレスが無効な場合は、HTTP 400 が返されます。

### 例

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/ips/10.209.67.177/alerts
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-ip-statistics"} -->
## IP 統計 API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-ip-statistics
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: Microsoft Defender for Endpointを使用して、IP の最新の統計情報を取得します。

### API の説明

指定された IP の統計情報を取得します。 この統計情報は、過去 30 日間のデータに基づいています。

### 制限事項

- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。
- Lookbackhours の最大値は 720 時間 (30 日) です。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Ip.Read.All | 'IP アドレス プロファイルの読み取り' |
| 委任 (職場または学校のアカウント) | Ip.Read.All | 'IP アドレス プロファイルの読み取り' |

### HTTP 要求

```http
GET /api/ips/{ip}/stats
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求 URI パラメーター

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| lookBackHours | Int32 | 統計を取得するために検索する時間を定義します。 既定値は 30 日です。 **オプション**。 |

### 要求本文

Empty

### 応答

成功し、IP が存在する場合 - 本文に統計データを含む 200 OK。 IP は有効ですが、存在しません - organizationPrevalence 0、IP が無効です - HTTP 400。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/ips/10.209.67.177/stats?lookBackHours=48
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#microsoft.windowsDefenderATP.api.InOrgIPStats",
    "ipAddress": "10.209.67.177",
    "organizationPrevalence": 63515,
    "orgFirstSeen": "2017-07-30T13:36:06Z",
    "orgLastSeen": "2017-08-29T13:32:59Z"
}
```

| 名前 | 説明 |
| --- | --- |
| 組織の普及率 | この IP へのネットワーク接続を開いたデバイスの個別の数。 |
| 最初に表示された組織 | organization内のこの IP の最初の接続。 |
| 最後に表示された組織 | organizationのこの IP の最後の接続。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-live-response-result"} -->
## ライブ応答の結果を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-live-response-result
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: インデックスによって特定のライブ応答コマンドの結果を取得する方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### 前提条件

デバイスは、次のいずれかのバージョンの Windows を実行している必要があります。

#### サポートされるオペレーティング システム

- ウィンドウズ11
- ウィンドウズ10

    - [バージョン 1909](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1909) 以降
    - [バージョン 1903](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1903)と[KB4515384](https://support.microsoft.com/servicing/os/windows-10/2019/09/september-10-2019-kb4515384-os-build-18362-356)
    - [バージョン 1809 (RS 5)](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1809)[とKB4537818](https://support.microsoft.com/servicing/os/windows-10/2020/02/february-25-2020-kb4537818-os-build-17763-1075)
    - [1803 (バージョンRS 4)](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1803) と [KB4537795](https://support.microsoft.com/topic/february-25-2020-kb4537795-os-build-17134-1345-36b35e62-d897-2dc3-289c-44a1327c2d8e)
    - [バージョン1709 (RS 3)](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1709) と[KB4537816](https://support.microsoft.com/servicing/os/windows-10/2020/02/february-25-2020-kb4537816-os-build-16299-1717)
- Windows Server 2019 - パブリック プレビューにのみ適用

    - バージョン 1903 以降 ( [KB4515384](https://support.microsoft.com/servicing/os/windows-10/2019/09/september-10-2019-kb4515384-os-build-18362-356)) 以降
    - バージョン 1809 ( [KB4537818](https://support.microsoft.com/servicing/os/windows-10/2020/02/february-25-2020-kb4537818-os-build-17763-1075))
- Windows Server 2022 以降
- Azure Stack HCI OS バージョン 23H2 以降

### API の説明

インデックスによって特定のライブ応答コマンドの結果を取得します。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [概要](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | すべてのマシン情報の読み取りと書き込み |
| 委任 (職場または学校のアカウント) | Machine.LiveResponse | 特定のマシンでライブ応答を実行する |

### HTTP 要求

```HTTP
GET https://api.security.microsoft.com/api/machineactions/{machine action
id}/GetLiveResponseResultDownloadLink(index={command-index})
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 必須です。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは、コマンドへのリンクを保持するオブジェクトを持つ 200 の OK 応答コードを返します。結果として *value* プロパティが返されます。 このリンクは 30 分間有効であり、パッケージをローカル ストレージにダウンロードするためにすぐに使用する必要があります。 期限切れのリンクは別の呼び出しで再作成でき、ライブ応答を再度実行する必要はありません。

*Runscript トランスクリプト プロパティ:*

| プロパティ | 説明 |
| --- | --- |
| script\_name | 実行されたスクリプト名 |
| exit\_code | 実行されたスクリプト終了コード |
| script\_output | 実行されたスクリプトの標準出力 |
| script\_errors | 実行されたスクリプト標準エラー出力 |

### 例

#### 要求の例

要求の例を次に示します。

```HTTP
GET https://api.security.microsoft.com/api/machineactions/aaaabbbb-0000-cccc-1111-dddd2222eeee/GetLiveResponseResultDownloadLink(index=0)
```

#### 応答の例

応答の例を下に示します。

HTTP/1.1 200 Ok

Content-type: application/json

```JSON
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Edm.String",
    "value": "https://core.windows.net/investigation-actions-data/ID/CustomPlaybookCommandOutput/4ed5e7807ad1fe59b00b664fe06a0f07?se=2021-02-04T16%3A13%3A50Z&sp=r&sv=2019-07-07&sr=b&sig=1dYGe9rPvUlXBPvYSmr6/OLXPY98m8qWqfIQCBbyZTY%3D"
}
```

*ファイルの内容:*

```JSON
{
    "script_name": "minidump.ps1",
    "exit_code": 0,
    "script_output": "Transcript started, output file is C:\\ProgramData\\Microsoft\\Windows Defender Advanced Threat Protection\\Temp\\PSScriptOutputs\\PSScript_Transcript_{TRANSCRIPT_ID}.txt
C:\\windows\\TEMP\\OfficeClickToRun.dmp.zip\n51 MB\n\u0000\u0000\u0000",
    "script_errors":""
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-machine-by-id"} -->
## ID API でマシンを取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-machine-by-id
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: GET MACHINE by ID API を使用して、Microsoft Defender for Endpoint内のデバイス ID またはコンピューター名でコンピューターを取得する方法について説明します。

### API の説明

デバイス ID またはコンピューター名で特定の [コンピューター](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) を取得します。

### 制限事項

- 構成したアイテム保持ポリシーに従って、デバイスを最後に確認できます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、デバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.ReadWrite | 'マシン情報の読み取りと書き込み' |

### HTTP 要求

```http
GET /api/machines/{id}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、デバイスが存在する場合 - 本文の [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) エンティティで 200 OK。 指定した ID を持つマシンが見つからなかった場合 - 404 が見つかりません。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/machines/1e5bc9d7e413ddd7902c2932e418702b84d0cc07
```

#### 応答の例

応答の例を下に示します。

```http
HTTP/1.1 200 OK
Content-type: application/json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Machine",
    "id": "1e5bc9d7e413ddd7902c2932e418702b84d0cc07",
    "computerDnsName": "mymachine1.contoso.com",
    "firstSeen": "2018-08-02T14:55:03.7791856Z",
    "lastSeen": "2018-08-02T14:55:03.7791856Z",
    "osPlatform": "Windows10" "Windows11",
    "version": "1709",
    "osProcessor": "x64",
    "lastIpAddress": "172.17.230.209",
    "lastExternalIpAddress": "167.220.196.71",
    "osBuild": 18209,
    "healthStatus": "Active",
    "rbacGroupId": 140,
    "rbacGroupName": "The-A-Team",
    "riskScore": "Low",
    "exposureLevel": "Medium",
    "isAadJoined": true,
    "aadDeviceId": "80fe8ff8-2624-418e-9591-41f0491218f9",
    "machineTags": [ "test tag 1", "test tag 2" ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-machine-group-exposure-score"} -->
## デバイス グループ別に露出スコアを一覧表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-machine-group-exposure-score
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: デバイス グループ別の露出スコアの一覧を取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

各マシン グループの露出スコアを取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Score.Read.All | '脅威と脆弱性の管理スコアの読み取り' |
| 委任 (職場または学校のアカウント) | Score.Read | '脅威と脆弱性の管理スコアの読み取り' |

### HTTP 要求

```http
GET /api/exposureScore/ByMachineGroups
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。**必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは 200 OK を返し、応答本文のデバイス グループ データごとの露出スコアの一覧が返されます。

### 例

#### 要求の例

以下は、要求の例です。

```http
GET https://api.security.microsoft.com/api/exposureScore/ByMachineGroups
```

#### 応答の例

以下は、応答の例です。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#ExposureScore",
    "value": [
        {
            "time": "2019-12-03T09:51:28.214338Z",
            "score": 41.38041766305988,
            "rbacGroupName": "GroupOne"
        },
        {
            "time": "2019-12-03T09:51:28.2143399Z",
            "score": 37.403726933165366,
            "rbacGroupName": "GroupTwo"
        }
        ...
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-machine-log-on-users"} -->
## マシン ログオン ユーザーの取得 API - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-machine-log-on-users
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: コンピューター ログオン ユーザーの取得 API を使用して、Microsoft Defender for Endpoint内のデバイスでログオンしているユーザーのコレクションを取得する方法について説明します。

### API の説明

特定のデバイスでログオンしているユーザーのコレクションを取得します。

### 制限事項

- 構成した保有期間に応じて、最後に更新されたアラートに対してクエリを実行できます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- 応答には、デバイス グループの設定に基づいて、デバイスがユーザーに表示される場合にのみユーザーが含まれます。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | User.Read.All | 'ユーザー プロファイルの読み取り' |
| 委任 (職場または学校のアカウント) | User.Read.All | 'ユーザー プロファイルの読み取り' |

### HTTP 要求

```http
GET /api/machines/{id}/logonusers
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、デバイスが存在する場合 - 本文に [ユーザー](https://learn.microsoft.com/ja-jp/defender-endpoint/api/user) エンティティの一覧を含む 200 OK。 デバイスが見つからなかった場合 - 404 が見つかりません。

### 例

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/machines/1e5bc9d7e413ddd7902c2932e418702b84d0cc07/logonusers
```

#### 応答

応答の例を下に示します。

```http
HTTP/1.1 200 OK
Content-type: application/json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Users",
    "value": [
        {
            "id": "contoso\\user1",
            "accountName": "user1",
            "accountDomain": "contoso",
            "firstSeen": "2019-12-18T08:02:54Z",
            "lastSeen": "2020-01-06T08:01:48Z",
            "logonTypes": "Interactive",
            "isDomainAdmin": true,
            "isOnlyNetworkUser": false
        },
        ...
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-machine-related-alerts"} -->
## マシン関連のアラート API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-machine-related-alerts
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: Get machine related alerts API を使用する方法について説明します。 この API を使用すると、Microsoft Defender for Endpoint内の特定のデバイスに関連するすべてのアラートを取得できます。

### API の説明

特定のデバイスに関連するすべての [アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts) を取得します。

### 制限事項

- 構成した保有期間に応じて、最終更新日時のデバイスに対してクエリを実行できます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 アクセス許可の詳細については、「ロールの [作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、デバイスにアクセスできる必要があります。 デバイス グループの設定の詳細については、「デバイス グループ [の作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Alert.ReadWrite.All | 'すべてのアラートの読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Alert.ReadWrite | 'アラートの読み取りと書き込み' |

### HTTP 要求

```http
GET /api/machines/{id}/alerts
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、デバイスが存在する場合: 本文に [アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts) エンティティの一覧を含む 200 OK。 デバイスが見つからなかった場合: 404 が見つかりません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-machineaction-object"} -->
## MachineAction オブジェクト API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-machineaction-object
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: Get MachineAction API を使用して、Microsoft Defender for Endpointの ID で特定のマシン アクションを取得する方法について説明します。

### API の説明

特定の [マシン アクション](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction) を ID で取得します。

### 制限事項

- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.ReadWrite | 'マシン情報の読み取りと書き込み' |

### HTTP 要求

```http
GET https://api.security.microsoft.com/api/machineactions/{id}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは [、Machine Action](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction) エンティティを含む 200 OK 応答コードを返します。 指定した ID を持つマシン アクション エンティティが見つからなかった場合 - 404 が見つかりません。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/machineactions/aaaabbbb-0000-cccc-1111-dddd2222eeee
```

#### 応答の例

応答の例を下に示します。

```json
HTTP/1.1 200 Ok
Content-type: application/json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#MachineActions/$entity",
    "id": "5382f7ea-7557-4ab7-9782-d50480024a4e",
    "type": "Isolate",
    "scope": "Selective",
    "requestor": "Analyst@TestPrd.onmicrosoft.com",
    "requestorComment": "test for docs",
    "status": "Succeeded",
    "machineId": "7b1f4967d9728e5aa3c06a9e617a22a4a5a17378",
    "computerDnsName": "desktop-test",
    "creationDateTimeUtc": "2019-01-02T14:39:38.2262283Z",
    "lastUpdateDateTimeUtc": "2019-01-02T14:40:44.6596267Z",
    "relatedFileInfo": null
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-machineactions-collection"} -->
## machineActions API の一覧表示 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-machineactions-collection
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: List MachineActions API を使用して、Microsoft Defender for Endpointで Machine Actions のコレクションを取得する方法について説明します。

### API の説明

[Machine Actions](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction) のコレクションを取得します。

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

- `$filter` 次のプロパティを使用します。

    - `id`
    - `status`
    - `machineId`
    - `type`
    - `requestor`
    - `creationDateTimeUtc`
- `$stop` 最大値が 10,000 です。
- `$skip`

Microsoft Defender for Endpointを使用した [OData クエリの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)例を参照してください。

### 制限事項

- 最大ページ サイズは 10,000 です。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.ReadWrite | 'マシン情報の読み取りと書き込み' |

### HTTP 要求

```http
GET https://api.security.microsoft.com/api/machineactions
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは [machineAction](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction) エンティティのコレクションを含む 200 OK 応答コードを返します。

### 例 1

#### 例 1 要求

3 つの MachineActions を持つorganizationに対する要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/machineactions
```

#### 例 1 の応答

応答の例を下に示します。

```json
HTTP/1.1 200 Ok
Content-type: application/json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#MachineActions",
    "value": [
        {
            "id": "69dc3630-1ccc-4342-acf3-35286eec741d",
            "type": "CollectInvestigationPackage",
            "scope": null,
            "requestor": "Analyst@contoso.com",
            "requestorComment": "test",
            "status": "Succeeded",
            "machineId": "f46b9bb259ed4a7fb9981b73510e3cc7aa81ec1f",
            "computerDnsName": "desktop-39g9tgl",
            "creationDateTimeUtc": "2018-12-04T12:43:57.2011911Z",
            "lastUpdateTimeUtc": "2018-12-04T12:45:25.4049122Z",
            "relatedFileInfo": null
        },
        {
            "id": "2e9da30d-27f6-4208-81f2-9cd3d67893ba",
            "type": "RunAntiVirusScan",
            "scope": "Full",
            "requestor": "Analyst@contoso.com",
            "requestorComment": "Check machine for viruses due to alert 3212",
            "status": "Succeeded",
            "machineId": "f46b9bb259ed4a7fb9981b73510e3cc7aa81ec1f",
            "computerDnsName": "desktop-39g9tgl",
            "creationDateTimeUtc": "2018-12-04T12:18:27.1293487Z",
            "lastUpdateTimeUtc": "2018-12-04T12:18:57.5511934Z",
            "relatedFileInfo": null
        },
        {
            "id": "44cffc15-0e3d-4cbf-96aa-bf76f9b27f5e",
            "type": "StopAndQuarantineFile",
            "scope": null,
            "requestor": "Analyst@contoso.com",
            "requestorComment": "test",
            "status": "Succeeded",
            "machineId": "f46b9bb259ed4a7fb9981b73510e3cc7aa81ec1f",
            "computerDnsName": "desktop-39g9tgl",
            "creationDateTimeUtc": "2018-12-04T12:15:40.6052029Z",
            "lastUpdateTimeUtc": "2018-12-04T12:16:14.2899973Z",
            "relatedFileInfo": {
                "fileIdentifier": "a0c659857ccbe457fdaf5fe21d54efdcbf6f6508",
                "fileIdentifierType": "Sha1"
            }
        }
    ]
}
```

### 例 2

#### 例 2 要求

MachineActions をマシン ID でフィルター処理し、最新の 2 つの MachineActions を表示する要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/machineactions?$filter=machineId eq 'f46b9bb259ed4a7fb9981b73510e3cc7aa81ec1f'&$top=2
```

#### 例 2 応答

応答の例を下に示します。

```json
HTTP/1.1 200 Ok
Content-type: application/json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#MachineActions",
    "value": [
        {
            "id": "69dc3630-1ccc-4342-acf3-35286eec741d",
            "type": "CollectInvestigationPackage",
            "scope": null,
            "requestor": "Analyst@contoso.com",
            "requestorComment": "test",
            "status": "Succeeded",
            "machineId": "f46b9bb259ed4a7fb9981b73510e3cc7aa81ec1f",
            "computerDnsName": "desktop-39g9tgl",
            "creationDateTimeUtc": "2018-12-04T12:43:57.2011911Z",
            "lastUpdateTimeUtc": "2018-12-04T12:45:25.4049122Z",
            "relatedFileInfo": null
        },
        {
            "id": "2e9da30d-27f6-4208-81f2-9cd3d67893ba",
            "type": "RunAntiVirusScan",
            "scope": "Full",
            "requestor": "Analyst@contoso.com",
            "requestorComment": "Check machine for viruses due to alert 3212",
            "status": "Succeeded",
            "machineId": "f46b9bb259ed4a7fb9981b73510e3cc7aa81ec1f",
            "computerDnsName": "desktop-39g9tgl",
            "creationDateTimeUtc": "2018-12-04T12:18:27.1293487Z",
            "lastUpdateTimeUtc": "2018-12-04T12:18:57.5511934Z",
            "relatedFileInfo": null
        }
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-machines"} -->
## マシン API の一覧表示 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-machines
- Service: defender-endpoint / reference
- Article date: 2026-06-28
- Summary: List machines API を使用して、クラウドと通信したマシンのコレクションMicrosoft Defender for Endpoint取得する方法について説明します。

### API の説明

Microsoft Defender for Endpointと通信した Machines のコレクションを取得[します](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine)。

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

- `$filter`次のプロパティを使用します。
    - `computerDnsName`
    - `id`
    - `version`
    - `deviceValue`
    - `aadDeviceId`
    - `machineTags`
    - `lastSeen`
    - `exposureLevel`
    - `onboardingStatus`
    - `lastIpAddress`
    - `healthStatus`
    - `osPlatform`
    - `riskScore`
    - `rbacGroupId`
- `$top` 最大値が 10,000 です。
- `$skip`

[Defender for Endpoint を使用した OData クエリの例を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)参照してください

### 制限事項

- デバイスは、構成した保持期間に従って最後に表示されます。
- 最大ページ サイズは 10,000 です。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.Read.All | 'すべてのマシン プロファイルを読み取る' |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.Read | 'マシン情報の読み取り' |
| 委任 (職場または学校のアカウント) | Machine.ReadWrite | 'マシン情報の読み取りと書き込み' |

ユーザー資格情報を使用してトークンを取得する場合、ユーザーは少なくとも次のロールアクセス許可を持っている必要があります。 `View Data` (「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください)。

応答には、デバイス グループの設定に基づいて、ユーザーがアクセスできるデバイスのみが含まれます (「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください)。

デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。

### HTTP 要求

```http
GET https://api.security.microsoft.com/api/machines
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、マシンが存在する場合は、本文に`200 OK` エンティティの一覧を含むが表示されます。 最近使用したマシンがない場合は、 `404 Not Found`が表示されます。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/machines
```

#### 応答の例

応答の例を下に示します。

```http
HTTP/1.1 200 OK
Content-type: application/json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Machines",
    "value": [
        {
            "id": "1e5bc9d7e413ddd7902c2932e418702b84d0cc07",
            "computerDnsName": "mymachine1.contoso.com",
            "firstSeen": "2018-08-02T14:55:03.7791856Z",
            "lastSeen": "2018-08-02T14:55:03.7791856Z",
            "osPlatform": "Windows10" "Windows11",
            "version": "1709",
            "osProcessor": "x64",
            "lastIpAddress": "172.17.230.209",
            "lastExternalIpAddress": "167.220.196.71",
            "osBuild": 18209,
            "healthStatus": "Active",
            "rbacGroupId": 140,
            "rbacGroupName": "The-A-Team",
            "riskScore": "Low",
            "exposureLevel": "Medium",
            "isAadJoined": true,
            "aadDeviceId": "80fe8ff8-2624-418e-9591-41f0491218f9",
            "machineTags": [ "test tag 1", "test tag 2" ]
        }
        ...
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-machines-by-software"} -->
## ソフトウェア別にデバイスを一覧表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-machines-by-software
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: このソフトウェアがインストールされているデバイスの一覧を取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

このソフトウェアがインストールされているデバイス参照の一覧を取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

### HTTP 要求

```http
GET /api/Software/{Id}/machineReferences
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。**必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは 200 OK とソフトウェアが本体にインストールされているデバイスの一覧を返します。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/Software/microsoft-_-edge/machineReferences
```

#### 応答の例

応答の例を次に示します。

```json

{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#MachineReferences",
    "value": [
        {
            "id": "7c7e1896fa39efb0a32a2cf421d837af1b9bf762",
            "computerDnsName": "dave_desktop",
            "osPlatform": "Windows10" "Windows11",
            "rbacGroupName": "GroupTwo"
        },
        {
            "id": "7d5cc2e7c305e4a0a290392abf6707f9888fda0d",
            "computerDnsName": "jane_PC",
            "osPlatform": "Windows10" "Windows11",
            "rbacGroupName": "GroupTwo"
        }
        ...
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-machines-by-vulnerability"} -->
## 脆弱性別にデバイスを一覧表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-machines-by-vulnerability
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: 脆弱性の影響を受けるデバイスの一覧を取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

脆弱性の影響を受けるデバイスの一覧を取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

### HTTP 要求

```http
GET /api/vulnerabilities/{cveId}/machineReferences
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは本文に脆弱性情報を含む 200 OK を返します。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/vulnerabilities/CVE-2019-0608/machineReferences
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#MachineReferences",
    "value": [
        {
            "id": "235a2e6278c63fcf85bab9c370396972c58843de",
            "computerDnsName": "h1mkn_PC",
            "osPlatform": "Windows10" "Windows11",
            "rbacGroupName": "GroupTwo"
        },
        {
            "id": "afb3f807d1a185ac66668f493af028385bfca184",
            "computerDnsName": "chat_Desk ",
            "osPlatform": "Windows10" "Windows11",
            "rbacGroupName": "GroupTwo"
        }
        ...
    ]
 }
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-missing-kbs-machine"} -->
## デバイス ID で不足している KB を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-missing-kbs-machine
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: デバイス ID で不足しているセキュリティ更新プログラムを取得します

不足している KB (セキュリティ更新プログラム) をデバイス ID 別に取得します

### HTTP 要求

```http
GET /api/machines/{machineId}/getmissingkbs
```

### アクセス許可

この API を呼び出すには、次のアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは 200 OK を返し、指定されたデバイスに本文に kb データがありません。

### 例

#### 要求

以下は、要求の例です。

```http
GET https://api.security.microsoft.com/api/machines/2339ad14a01bd0299afb93dfa2550136057bff96/getmissingkbs
```

#### 応答

以下は、応答の例です。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Collection(microsoft.windowsDefenderATP.api.PublicProductFixDto)",
    "value": [
        {
            "id": "4540673",
            "name": "March 2020 Security Updates",
            "productsNames": [
                "windows_10",
                "edge",
                "internet_explorer"
            ],
            "url": "https://catalog.update.microsoft.com/v7/site/Search.aspx?q=KB4540673",
            "machineMissedOn": 1,
            "cveAddressed": 97
        }
        ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-missing-kbs-software"} -->
## ソフトウェア ID で不足している KB を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-missing-kbs-software
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: ソフトウェア ID で不足しているセキュリティ更新プログラムを取得します

ソフトウェア ID によって不足している KB (セキュリティ更新プログラム) を取得します

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

### HTTP 要求

```http
GET /api/Software/{Id}/getmissingkbs
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは 200 OK を返し、指定されたソフトウェアに本文に kb データがありません。

### 例

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/Software/microsoft-_-edge/getmissingkbs
```

#### 応答

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Collection(microsoft.windowsDefenderATP.api.PublicProductFixDto)",
    "value": [
         {
            "id": "4540673",
            "name": "March 2020 Security Updates",
            "productsNames": [
                "edge"
            ],
            "url": "https://catalog.update.microsoft.com/v7/site/Search.aspx?q=KB4540673",
            "machineMissedOn": 240,
            "cveAddressed": 14
         },
         ...
        ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-package-sas-uri"} -->
## パッケージ SAS URI API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-package-sas-uri
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: この API を使用して、調査パッケージをダウンロードできる URI を取得します。

### API の説明

[調査パッケージ](https://learn.microsoft.com/ja-jp/defender-endpoint/api/collect-investigation-package)のダウンロードを許可する URI を取得します。

### 前提条件

デバイスは、次のいずれかのバージョンの Windows を実行している必要があります。

#### サポートされるオペレーティング システム

- ウィンドウズ11
- Windows 10 バージョン 1703 以降。

### 制限事項

この API のレート制限は、1 分あたり 2 回の呼び出しと 1 時間あたり 120 回の呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "アラート調査" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、デバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API へのアクセス](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | "Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.CollectForensics | 'フォレンジックの収集' |

### HTTP 要求

```http
GET https://api.security.microsoft.com/api/machineactions/{machine action id}/getPackageUri
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは 200 の OK 応答コードを返し、"value" パラメーターのパッケージへのリンクを保持する オブジェクトを返します。 このリンクは短時間有効であり、パッケージをローカル ストレージにダウンロードするためにすぐに使用する必要があります。 コレクションのマシン アクションが存在していても完了していない場合、404 Not Found が返されます。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/machineactions/7327b54fd718525cbca07dacde913b5ac3c85673/GetPackageUri
```

#### 応答の例

応答の例を下に示します。

```json
HTTP/1.1 200 Ok
Content-type: application/json

{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Edm.String",
    "value": "\"https://api.security.microsoft.com:443/safedownload/WDATP_Investigation_Package.zip?token=gbDyj7y%2fbWGAZjn2sFiZXlliBTXOCVG7yiJ6mXNaQ9pLByC2Wxeno9mENsPFP3xMk5l%2bZiJXjLvqAyNEzUNROxoM2I1er9dxzfVeBsxSmclJjPsAx%2btiNyxSz1Ax%2b5jaT5cL5bZg%2b8wgbwY9urXbTpGjAKh6FB1e%2b0ypcWkPm8UkfOwsmtC%2biZJ2%2bPqnkkeQk7SKMNoAvmh9%2fcqDIPKXGIBjMa0D9auzypOqd8bQXp7p2BnLSH136BxST8n9IHR4PILvRjAYW9kvtHkBpBitfydAsUW4g2oDZSPN3kCLBOoo1C4w4Lkc9Bc3GNU2IW6dfB7SHcp7G9p4BDkeJl3VuDs6esCaeBorpn9FKJ%2fXo7o9pdcI0hUPZ6Ds9hiPpwPUtz5J29CBE3QAopCK%2fsWlf6OW2WyXsrNRSnF1tVE5H3wXpREzuhD7S4AIA3OIEZKzC4jIPLeMu%2bazZU9xGwuc3gICOaokbwMJiZTqcUuK%2fV9YdBdjdg8wJ16NDU96Pl6%2fgew2KYuk6Wo7ZuHotgHI1abcsvdlpe4AvixDbqcRJthsg2PpLRaFLm5av44UGkeK6TJpFvxUn%2f9fg6Zk5yM1KUTHb8XGmutoCM8U9er6AzXZlY0gGc3D3bQOg41EJZkEZLyUEbk1hXJB36ku2%2bW01cG71t7MxMBYz7%2bdXobxpdo%3d%3bRWS%2bCeoDfTyDcfH5pkCg6hYDmCOPr%2fHYQuaUWUBNVnXURYkdyOzVHqp%2fe%2f1BNyPdVoVkpQHpz1pPS3b5g9h7IMmNKCk5gFq5m2nPx6kk9EYtzx8Ndoa2m9Yj%2bSaf8zIFke86YnfQL4AYewsnQNJJh4wc%2bXxGlBq7axDcoiOdX91rKzVicH3GSBkFoLFAKoegWWsF%2fEDZcVpF%2fXUA1K8HvB6dwyfy4y0sAqnNPxYTQ97mG7yHhxPt4Pe9YF2UPPAJVuEf8LNlQ%2bWHC9%2f7msF6UUI4%2fca%2ftpjFs%2fSNeRE8%2fyQj21TI8YTF1SowvaJuDc1ivEoeopNNGG%2bGI%2fX0SckaVxU9Hdkh0zbydSlT5SZwbSwescs0IpzECitBbaLUz4aT8KTs8T0lvx8D7Te3wVsKAJ1r3iFMQZrlk%2bS1WW8rvac7oHRx2HKURn1v7fDIQWgJr9aNsNlFz4fLJ50T2qSHuuepkLVbe93Va072aMGhvr09WVKoTpAf1j2bcFZZU6Za5PxI32mr0k90FgiYFJ1F%2f1vRDrGwvWVWUkR3Z33m4g0gHa52W1FMxQY0TJIwbovD6FaSNDx7xhKZSd5IJ7r6P91Gez49PaZRcAZPjd%2bfbul3JNm1VqQPTLohT7wa0ymRiXpSST74xtFzuEBzNSNATdbngj3%2fwV4JesTjZjIj5Dc%3d%3blumqauVlFuuO8MQffZgs0tLJ4Fq6fpeozPTdDf8Ll6XLegi079%2b4mSPFjTK0y6eohstxdoOdom2wAHiZwk0u4KLKmRkfYOdT1wHY79qKoBQ3ZDHFTys9V%2fcwKGl%2bl8IenWDutHygn5IcA1y7GTZj4g%3d%3d\""
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-recommendation-by-id"} -->
## Id で推奨事項を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-recommendation-by-id
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: ID でセキュリティに関する推奨事項を取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

ID でセキュリティに関する推奨事項を取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | SecurityRecommendation.Read.All | '脅威と脆弱性管理のセキュリティに関する推奨事項情報の読み取り' |
| 委任 (職場または学校のアカウント) | SecurityRecommendation.Read | '脅威と脆弱性管理のセキュリティに関する推奨事項情報の読み取り' |

### HTTP 要求

```http
GET /api/recommendations/{id}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは本文のセキュリティに関する推奨事項を含む 200 OK を返します。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/recommendations/va-_-google-_-chrome
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Recommendations/$entity",
    "id": "va-_-google-_-chrome",
    "productName": "chrome",
    "recommendationName": "Update Chrome",
    "weaknesses": 38,
    "vendor": "google",
    "recommendedVersion": "",
    "recommendationCategory": "Application",
    "subCategory": "",
    "severityScore": 0,
    "publicExploit": false,
    "activeAlert": false,
    "associatedThreats": [],
    "remediationType": "Update",
    "status": "Active",
    "configScoreImpact": 0,
    "exposureImpact": 3.9441860465116285,
    "totalMachineCount": 6,
    "exposedMachinesCount": 5,
    "nonProductivityImpactedAssets": 0,
    "relatedComponent": "Chrome",
    "tags": [
    "internetFacing"
    ],
    "exposedCriticalDevices": 116
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-recommendation-machines"} -->
## 推奨事項でデバイスを一覧表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-recommendation-machines
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: セキュリティに関する推奨事項に関連付けられているデバイスの一覧を取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

セキュリティに関する推奨事項に関連付けられているデバイスの一覧を取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | SecurityRecommendation.Read.All | '脅威と脆弱性管理のセキュリティに関する推奨事項情報の読み取り' |
| 委任 (職場または学校のアカウント) | SecurityRecommendation.Read | '脅威と脆弱性管理のセキュリティに関する推奨事項情報の読み取り' |

### HTTP 要求

```http
GET /api/recommendations/{id}/machineReferences
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは、セキュリティに関する推奨事項に関連付けられているデバイスの一覧で 200 OK を返します。

### 例

#### 要求の例

以下は、要求の例です。

```http
GET https://api.security.microsoft.com/api/recommendations/va-_-google-_-chrome/machineReferences
```

#### 応答の例

以下は、応答の例です。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#MachineReferences",
    "value": [
        {
            "id": "e058770379bc199a9c179ce52a23e16fd44fd2ee",
            "computerDnsName": "niw_pc",
            "osPlatform": "Windows10" "Windows11",
            "rbacGroupName": "GroupTwo"
        }
        ...
    ]
}
```
<!-- /MSL-PAGE -->
