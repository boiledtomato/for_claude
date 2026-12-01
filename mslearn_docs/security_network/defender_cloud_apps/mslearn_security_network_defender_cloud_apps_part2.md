# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Cloud Apps (part 2)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 65

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/get-started"} -->
## はじめに | Microsoft Defender for Cloud Apps - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/get-started
- Service: defender-for-cloud-apps
- Article date: 2025-07-24
- Summary: このクイック スタートでは、クラウド アプリの使用、分析情報、制御を行えるように、Defender for Cloud Appsを起動して実行するプロセスについて説明します。

このクイック スタートでは、Microsoft Defender ポータルでMicrosoft Defender for Cloud Appsの操作を開始する方法について説明します。

Defender for Cloud Appsは、企業リソースの制御を維持しながら、クラウド アプリケーションの利点を利用するのに役立ちます。 Defender for Cloud Appsにより、クラウド アクティビティの可視性が向上し、企業データに対する保護が強化されます。

ヒント

この記事のコンパニオンとして、Microsoft 365 管理センターにサインインするときに[、自動セットアップ ガイドMicrosoft Defender for Cloud Apps](https://go.microsoft.com/fwlink/?linkid=2251562)使用することをお勧めします。 このガイドでは、環境に基づいてエクスペリエンスをカスタマイズします。 サインインせずに自動セットアップ機能をアクティブ化せずにベスト プラクティスを確認するには、Microsoft 365 セットアップ ポータルにアクセスします。

### 前提条件

Defender for Cloud Appsを設定するには、少なくとも Microsoft Entra ID または Microsoft 365 のセキュリティ管理者である必要があります。

管理者ロールを持つユーザーは、ロールを割り当てた場所に関係なく、organizationがサブスクライブされているクラウド アプリ全体で同じ管理者アクセス許可を持ちます。 詳細については、「[管理者ロールの割り当て](https://learn.microsoft.com/ja-jp/microsoft-365/admin/add-users/assign-admin-roles)」と[「Microsoft Entra IDでの管理者ロールの割り当て](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference)」を参照してください。

Microsoft Defender for Cloud Appsはセキュリティ ツールであるため、Microsoft 365 Productivity Suite ライセンスは必要ありません。 Microsoft 365 Cloud App Security（Microsoft 365 向け Microsoft Defender for Cloud Apps のみ）については、「[Microsoft Defender for Cloud Apps と Microsoft 365 Cloud App Security の違いは何ですか。](https://learn.microsoft.com/ja-jp/defender-cloud-apps/editions-cloud-app-security-o365)」を参照してください。

Microsoft Defender for Cloud Appsは、次のMicrosoft Entra IDアプリケーションが正常に機能するかどうかによって異なります。 Microsoft Entra IDでこれらのアプリケーションを無効にしないでください。

- Microsoft Defender for Cloud Apps - API (または API コネクタ (ファースト パーティ)) (ID: 972bb84a-1d27-4bd3-8306-6b8e57679e8c)
- Microsoft Defender for Cloud Apps - カスタマー エクスペリエンス (ID: ac6dbf5e-1087-4434-beb2-0ebf7bd1b883)
- Microsoft Defender for Cloud Apps - 情報保護 (ID: 9ba4f733-be8f-4112-9c4a-e3b417c44e7d)
- Microsoft Defender for Cloud Apps - MIP サーバー (ID: 0858ddce-8fca-4479-929b-4504feeed95e)
- Microsoft Defender for Cloud Apps - データ損失防止 - SPO (ID: 71559765-2fa9-4207-b59f-a8bd85269d4a)

### Defender for Cloud Apps にアクセスする

1. Defender for Cloud Appsによって保護する各ユーザーのDefender for Cloud Apps ライセンスを取得します。 詳細については、 [Microsoft 365 ライセンスデータシートを参照してください](https://aka.ms/M365EnterprisePlans)。

    Defender for Cloud Apps試用版は、Microsoft 365 E5試用版の一部として利用でき、Microsoft 365 管理センター &gt;**Marketplace** からライセンスを購入できます。 詳細については、「[Microsoft 365 の試用または購入」または「ビジネス](https://learn.microsoft.com/ja-jp/microsoft-365/commerce/try-or-buy-microsoft-365)[向け Microsoft 365 のサポートを受ける」を](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)参照してください。

    注:

    Microsoft Defender for Cloud Appsはセキュリティ ツールであるため、Microsoft 365 Productivity Suite ライセンスは必要ありません。 詳細については、「[Microsoft Defender for Cloud Appsと Microsoft 365 Cloud App Securityの違い](https://learn.microsoft.com/ja-jp/defender-cloud-apps/editions-cloud-app-security-o365)について」を参照してください。
2. Microsoft Defender ポータルの [\[Cloud Apps](https://security.microsoft.com)] で**Defender for Cloud Apps**にアクセスします。 例:

    [Image: Defender for Cloud Apps Cloud Discovery ページのスクリーンショット。]

### 手順 1: アプリの即時可視性、保護、ガバナンス アクションを設定する

**ページを作成する方法**: [アプリの即時可視性、保護、ガバナンス アクションを設定する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)

**必要なタスク**: アプリを接続する

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. [ **接続済みアプリ] で**、[ **アプリ コネクタ**] を選択します。
3. **+Connect アプリを**選択してアプリを追加し、アプリを選択します。
4. 構成手順に従ってアプリを接続します。

**アプリを接続する理由** アプリを接続すると、より詳細な可視性を得ることができるので、クラウド環境内のアプリのアクティビティ、ファイル、アカウントを調査できます。

### 手順 2: DLP ポリシーを使用して機密情報を保護する

**[方法] ページ**: [DLP ポリシーを使用して機密情報を保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/policies-information-protection)

**推奨されるタスク**

- ファイル監視を有効にし、ファイル ポリシーを作成する

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 ファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

- Microsoft 365 ファイルのファイル監視を有効にするには、アプリケーション管理者やクラウド アプリケーション管理者などの関連する Entra 管理 ID を使用する必要があります。 詳細については、「[Microsoft Entra の組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)」を参照してください。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. [**Information Protection**] で [ファイル] を選択**します**。
3. [ **ファイルの監視を有効にする]** を選択し、[保存] を選択 **します**。
4. Microsoft Purview Information Protectionの秘密度ラベルを使用する場合は、[**Information Protection**] で [**Microsoft Information Protection**] を選択します。
5. 必要な設定を選択し、[ **保存**] を選択します。
6. 手順 3 で、組織の要件を満たす[ファイル ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/data-protection-policies)を作成します。

**移行に関する推奨事項** Defender for Cloud Apps機密情報保護は、現在の Cloud Access Security Broker (CASB) ソリューションと並行して使用することをお勧めします。 まず、[保護するアプリを](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)Microsoft Defender for Cloud Appsに接続します。 API コネクタは帯域外接続を使用するため、競合は発生しません。 その後、[現在の](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies) CASB ソリューションからDefender for Cloud Appsにポリシーを段階的に移行します。

注:

サード パーティ製アプリの場合は、現在の読み込みがアプリの許可される API 呼び出しの最大数を超えていないことを確認します。

### 手順 3: ポリシーを使用してクラウド アプリを制御する

**[方法] ページ**: [ポリシーを使用してクラウド アプリを制御する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies)

**必須タスク**: ポリシーを作成する

#### ポリシーを作成するには

1. Microsoft Defender ポータルの **[Cloud Apps**] で、[**ポリシー**] -&gt;**[ポリシー テンプレート]** を選択します。
2. 一覧からポリシー テンプレートを選択し、 **+** アイコンを選択してポリシーを作成します。
3. ポリシーをカスタマイズし (フィルター、アクション、その他の設定を選択)、[ **作成**] を選択します。
4. [**Cloud Apps**] で、[**ポリシー**] -&gt;**[ポリシー管理]** を選択してポリシーを選択し、関連する一致 (アクティビティ、ファイル、アラート) を表示します。

ヒント

クラウド環境のすべてのセキュリティ シナリオに対応するには、 **リスク カテゴリ**ごとにポリシーを作成します。

#### ポリシーは、organizationにどのように役立ちますか?

ポリシーを使用すると、傾向の監視、セキュリティの脅威の表示、カスタマイズされたレポートとアラートの生成に役立ちます。 ポリシーを使用すると、ガバナンス アクションを作成し、データ損失防止とファイル共有制御を設定できます。

### 手順 4: クラウド検出を設定する

**[方法] ページ**: [クラウド検出を設定する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery)

**必要なタスク**: Defender for Cloud Appsを有効にしてクラウド アプリの使用を表示する

1. [Microsoft Defender for Endpoint との統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)により、社内外の Windows 10 および Windows 11 デバイスに対して Defender for Cloud Apps による監視が自動的に有効化されるようにします。
2. [Zscaler](https://learn.microsoft.com/ja-jp/defender-cloud-apps/zscaler-integration) を使用する場合は、Defender for Cloud Appsと統合します。
3. 包括的なカバレッジを実現するには、継続的なクラウド検出レポートを作成してください

    1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
    2. [ **Cloud Discovery]\(クラウド検出\)** で、[ **自動ログ アップロード**] を選択します。
    3. [ **データ ソース** ] タブで、ソースを追加します。
    4. [ **ログ コレクター** ] タブで、ログ コレクターを構成します。

**移行に関する推奨事項** Defender for Cloud Apps検出は、現在の CASB ソリューションと並行して使用することをお勧めします。 まず、Defender for Cloud Apps [ログ コレクター](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)へのファイアウォール ログの自動アップロードを構成します。 Defender for Endpointを使っている場合は、DefenderポータルでDefender for Cloud Appsへのシグナル転送オプションをオンにしてください。 クラウド検出の構成は、現在の CASB ソリューションのログ コレクションと競合しません。

#### スナップショット クラウド検出レポートを作成するには

1. Microsoft Defender ポータルの [**Cloud Apps**] で、[**クラウド検出**] を選択します。
2. 右上隅で、**Actions** -&gt;**Create Cloud Discovery snapshot report** を選択します。

#### クラウド検出レポートを構成する必要があるのはなぜですか?

組織内に存在するシャドウ IT を可視化することは非常に重要です。 ログを分析すると、どのようなクラウド アプリが、どのユーザーによって、どのデバイスで使用されているかを簡単に把握できます。

### 手順 5: エクスペリエンスをカスタマイズする

**[方法] ページ**: [エクスペリエンスをカスタマイズする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mail-settings)

**推奨タスク**: organizationの詳細を追加する

#### メール設定を入力するには

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. [ **システム] で**、[ **メール設定**] を選択します。
3. **メール送信者 ID** で、メール アドレスと表示名を入力します。
4. [**メール デザイン**] で、組織のメールテンプレートをアップロードします。

#### 管理者通知を設定するには

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次**に、[Microsoft Defender XDR**] を選択します。
2. [**Email通知] を選択します**。
3. システム通知に設定するメソッドを構成します。

#### スコア メトリクスをカスタマイズするには

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. **Cloud Discovery** で、**スコア指標** を選択します。
3. さまざまなリスク値の重要性を構成します。
4. 保存] を選択します。

以上で、検出されたアプリに与えられるリスク スコアが、組織のニーズと優先課題に合わせて正確に構成されました。

#### 環境をカスタマイズする理由

一部の機能については、最適な動作のためにニーズに合わせてカスタマイズすることが想定されている場合があります。 独自の電子メール テンプレートを使用して、ユーザーに優れたエクスペリエンスを提供します。 受け取る通知を決定し、organizationの好みに合わせてリスク スコア メトリックをカスタマイズします。

### 手順 6: ニーズに応じてデータを整理する

**操作方法ページ**: [IP 範囲とタグの操作](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ip-tags)

**推奨タスク**: 重要な設定を構成する

#### IP アドレス タグを作成するには

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. [ **システム] で**、[ **IP アドレス範囲**] を選択します。
3. [ **+ IP アドレス範囲の追加]** を選択して、IP アドレス範囲を追加します。
4. [IP 範囲 **名]**、[ **IP アドレス範囲**]、[ **カテゴリ**]、[ **タグ]** を入力します。
5. **[作成]** を選択します。

    ポリシーを作成するとき、および継続的なレポートをフィルター処理して作成するときに、IP タグを使用できるようになりました。

#### 継続的なレポートを作成するには

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. [ **Cloud Discovery]\(クラウド検出\)** で、[ **継続的なレポート**] を選択します。
3. [ **レポートの作成] を選択します**。
4. 構成手順に従います。
5. **[作成]** を選択します。

これで、ビジネス ユニットや IP 範囲など、独自の好みに基づいて検出されたデータを表示できるようになりました。

#### ドメインを追加するには

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. [ **システム] で**、[ **組織の詳細**] を選択します。
3. 組織の内部ドメインを追加する。
4. 保存] を選択します。

#### これらの設定を構成する必要があるのはなぜですか?

これらの設定は、コンソールの機能をより適切に制御するのに役立ちます。 IP タグを使用すると、ニーズに合ったポリシーを作成し、データを正確にフィルター処理する方が簡単です。 データ ビューを使用して、データを論理カテゴリにグループ化します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/governance-actions"} -->
## 接続されているアプリの管理 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、Defender for Cloud Appsで実行できるすべてのガバナンス アクションと、それらを追跡するログ メッセージの一覧と説明を行います。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 ファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

ガバナンスを使用すると、ユーザーがアプリ全体で実行する操作を制御できます。 接続されているアプリの場合は、ファイルまたはアクティビティにガバナンス アクションを適用できます。 ガバナンス アクションは、ファイルまたはアクティビティでMicrosoft Defender for Cloud Appsから直接実行できる統合アクションです。 ガバナンス アクションは、接続されているアプリ全体でユーザーが実行する操作を制御します。

注:

Microsoft Defender for Cloud Appsがファイルに対してガバナンス アクションを実行しようとしたときに、ファイルがロックされているために失敗すると、ガバナンス アクションが自動的に再試行されます。

### 使用可能なファイル ガバナンス アクション

接続されているアプリに対して、特定のファイル、ユーザー、または特定のポリシーから、次のガバナンス アクションを実行できます。

- **通知：**

    - **アラート** – アラートはシステムでトリガーされ、重大度レベルに基づいて電子メールで伝達できます。
    - **ユーザー電子メール通知** – Emailメッセージはカスタマイズでき、違反しているすべてのファイル所有者に送信されます。
    - **特定のユーザーに通知** する – これらの通知を受け取る電子メール アドレスの特定の一覧。
    - **[最後のファイル エディターに通知** する] – ファイルを最後に変更したユーザーに通知を送信します。
- **アプリのガバナンス アクション** - アプリごとにきめ細かいアクションを適用できます。特定のアクションはアプリの用語によって異なります。

    - **ラベル付け**

        - **ラベルの適用** - Microsoft Purview Information Protection の秘密度ラベルを追加できる機能。
        - **ラベルの削除** - Microsoft Purview Information Protection秘密度ラベルを削除する機能。
    - **共有の変更**

        - **パブリック共有を削除** する – 名前付きコラボレーターにのみアクセスを許可します。たとえば、Google ワークスペースの *パブリック アクセスを削除* し、Box と Dropbox の *直接共有リンクを削除* します。
        - **外部ユーザーの削除 – 会社のユーザー** にのみアクセスを許可します。 内部メンバーと外部メンバーの両方を含むグループがコラボレーターとして追加されると、アクションは個別ではなくグループ レベルのメンバーを削除します。
        - **非公開にする** – サイト管理者のみがファイルにアクセスでき、すべての共有が削除されます。
        - **コラボレーターを削除する** – ファイルから特定のコラボレーターを削除します。
        - **パブリック アクセスを減らす** - パブリックに利用可能なファイルを共有リンクでのみ使用できるように設定します。 (Google)
        - **共有リンクを期限切れにする** - 共有リンクに有効期限を設定し、その期限を過ぎるとリンクは無効になります。 （ボックス）
        - **共有リンクのアクセス レベルの変更** - 会社、コラボレーターのみ、およびパブリック間の共有リンクのアクセス レベルを変更する機能。 （ボックス）
    - **Quarantine**

        - **ユーザー検疫に入れる – ユーザー** が制御する検疫フォルダーにファイルを移動してセルフサービスを許可する
        - **管理者検疫に入れる** – ファイルは管理者ドライブの検疫に移動され、管理者はそれを承認する必要があります。
    - **親からアクセス許可を継承** する - このガバナンス アクションを使用すると、Microsoft 365 のファイルまたはフォルダーに対して設定された特定のアクセス許可を削除できます。 次に、親フォルダーに設定されているアクセス許可に戻します。
    - **ごみ箱** – ファイルをごみ箱フォルダーに移動します。 (Box、Dropbox、Google Drive、OneDrive、SharePoint、Cisco Webex)

        [Image: Box と Dropbox で使用できるファイル ガバナンス アクションを示すスクリーンショット。]

### 使用可能なマルウェア ガバナンス アクション (プレビュー)

接続されているアプリに対して、特定のファイル、ユーザー、または特定のポリシーから、次のガバナンス アクションを実行できます。 セキュリティ上の理由から、このセクションに記載されているマルウェア ガバナンス アクションは、ユーザーまたはテナントのリスクを意味しないマルウェア関連のアクションのみに限定されます。

- **通知：**

    - **アラート** – アラートはシステムでトリガーされ、重大度レベルに基づいて電子メールとテキスト メッセージを介して伝達できます。
- **アプリのガバナンス アクション** - アプリごとにきめ細かいアクションを適用できます。特定のアクションはアプリの用語によって異なります。

    - **共有の変更**

        - **外部ユーザーの削除 – 会社のユーザー** にのみアクセスを許可します。 (Box、Google Drive、OneDrive、SharePoint)
        - **直接共有リンクを削除** する – 以前の共有リンクのアクセス許可を削除する (Box,Dropbox)
    - **Quarantine**

        - **ユーザー検疫に入れる** – ユーザーが制御する検疫フォルダー (Box、OneDrive、SharePoint) にファイルを移動してセルフサービスを許可する
        - **管理者検疫に入れる** – ファイルは管理者ドライブの検疫に移動され、管理者はそれを承認する必要があります。 （ボックス）
    - **ごみ箱** – ファイルをごみ箱フォルダーに移動します。 (Box、Dropbox、Google ドライブ、OneDrive、SharePoint)

利用可能なマルウェアガバナンスアクション(プレビュー)に記載されているマルウェアガバナンスアクションは、特定の管理者権限を持つユーザーに限定されています。 前述のマルウェアガバナンスアクションオプションが見えないかアクセスできない場合は、システム管理者にアカウントに以下のいずれかの役割が割り当てられているか確認してください:

- セキュリティ オペレーター
- セキュリティ管理者
- クラウド アプリセキュリティ管理者

[Image: マルウェア ガバナンス アクションを示すスクリーンショット。]

注:

SharePoint と OneDrive では、Defender for Cloud Apps は、ユーザーによる検疫を、Shared Documents ライブラリ内のファイルに対してのみサポートします。具体的には、SharePoint Online では、パスに英語の “Shared Documents” を含むファイルのみが対象であり、OneDrive for Business では、Documents ライブラリ内のファイルのみが対象です。 さらに、マルウェアの検出と応答のサポートを取得するには、サービス プリンシパル ([servicePrincipal の取得 - Microsoft Graph API](https://learn.microsoft.com/ja-jp/graph/api/serviceprincipal-get) を参照) を有効にする必要があります (このサービス API は既定で有効になっています)。 API が有効になると、Defender for Cloud Appsはログの取得を開始します (遅延は 24 時間から 72 時間)。

Microsoft Defender for Office 365 のお客様は、 にある Microsoft Defender ポータルの **Quarantine** ページの https://security.microsoft.com/quarantine?viewid=Files タブで、SharePoint と OneDrive で検出されたマルウェア ファイルを管理できます。 たとえば、サポートされているアクティビティには、ファイルの回復、ファイルの削除、パスワードで保護された ZIP ファイル内のファイルのダウンロードなどがあります。 これらのアクティビティは、Microsoft Defender for Cloud Appsによってまだ検疫されていないファイルに限定されます。

マルウェアガバナンスのアクションは接続されたアプリのみに表示されます。

### 使用可能なアクティビティ ガバナンス アクション

接続されているアプリのアクティビティでは、次のガバナンス アクションを使用できます。

- **通知**

    - **アラート** – アラートはシステムでトリガーされ、重大度レベルに基づいて電子メールで伝達できます。
    - **ユーザー電子メール通知** – Emailメッセージはカスタマイズでき、違反しているすべてのファイル所有者に送信されます。
    - **追加のユーザーに通知** する – これらの通知を受け取る電子メール アドレスの特定の一覧。
- **アプリのガバナンス アクション** - アプリごとにきめ細かいアクションを適用できます。特定のアクションはアプリの用語によって異なります。
- **ユーザーの一時停止** – アプリケーションからユーザーを一時停止します。

    注:

    Microsoft Entra IDがActive Directoryオンプレミス環境のユーザーと自動同期するように設定されている場合、オンプレミス環境の設定がMicrosoft Entraの設定を上書きし、「ユーザーガバナンス**停止**」アクションは元に戻されます。

    - **ユーザーに再度サインインを要求** する – ユーザーをサインアウトし、もう一度サインインする必要があります。
    - **ユーザーが侵害されたことを確認** する - ユーザーのリスク レベルを高に設定します。 これにより、Microsoft Entra IDで定義されている関連ポリシー アクションが適用されます。 Microsoft Entra IDがリスクレベルに対してどのように機能するかについての詳細は、「[Microsoft Entra IDが私のリスクフィードバックをどのように活用するか](https://learn.microsoft.com/ja-jp/azure/active-directory/identity-protection/howto-identity-protection-risk-feedback#how-does-azure-ad-use-my-risk-feedback)」をご覧ください。

    [Image: ユーザーの一時停止、サインイン要求、ユーザーの侵害オプション確認などの活動ガバナンス操作のスクリーンショット。]

### OAuth アプリを取り消してユーザーに通知する

接続アプリの管理の一環として、OAuthアプリの権限管理も可能です。 Google ワークスペースと Salesforce の場合、OAuth アプリへのアクセス許可を取り消したり、アクセス許可を変更する必要があることをユーザーに通知したりできます。 アクセス許可を取り消すと、Microsoft Entra IDの [エンタープライズ アプリケーション] でアプリケーションに付与されたすべてのアクセス許可が削除されます。

1. [**アプリ ガバナンス**] ページの **[Google**] タブまたは **[Salesforce**] タブで、アプリ行の末尾にある 3 つのドットを選択し、[**ユーザーに通知**] を選択します。 既定では、ユーザーには次のように通知されます。*Google ワークスペース アカウントへのアクセスをアプリに承認しました。このアプリは、organizationのセキュリティ ポリシーと競合します。Google ワークスペース アカウントでこのアプリに付与したアクセス許可の付与または取り消しを再検討します。アプリアクセスを取り消すには、次のhttps://security.google.com/settings/security/permissions?hl=en&ampに移動[します。pli=1](https://security.google.com/settings/security/permissions?hl=en&amp;pli=1) アプリを選択し、右側のメニュー バーで [アクセスの取り消し] を選択します。*送信されるメッセージをカスタマイズできます。
2. ユーザーのアプリを使用するためのアクセス許可を取り消すこともできます。 テーブルのアプリ行の末尾にあるアイコンを選択し、[ **アプリの取り消**し] を選択します。 例:

    [Image: [アプリの取り消し] オプションの例のスクリーンショット。]

### ガバナンスの競合

複数のポリシーを作成した後、複数のポリシーのガバナンス アクションが重複する状況が発生する可能性があります。 この場合、Defender for Cloud Appsはガバナンス アクションを次のように処理します。

#### ポリシー間の競合

Defender for Cloud Appsは、次の結果に基づいて、ポリシー間で重複するガバナンス アクションを処理します。

- 2 つのポリシーに、相互に含まれるアクションが含まれている場合 (たとえば、[**外部共有の削除**] は [**プライベート**にする] に含まれています)、Defender for Cloud Appsは競合を解決し、より強力なアクションが適用されます。
- アクションが関連しない場合 (たとえば、所有者に **通知** し、 **プライベートにする**)。 どちらのアクションも実行されます。
- アクションが競合する場合（たとえば、**所有者をユーザー A に変更する** や **所有者をユーザー B に変更する** など）、一致ごとに結果が異なる可能性があります。 検出が困難なドライブに不要な変更が発生する可能性があるため、競合を防ぐためにポリシーを変更することが重要です。

#### ユーザー同期の競合

オンプレミスの Active DirectoryとMicrosoft Entra ID間のユーザー同期は、ガバナンス アクションの適用方法に影響する可能性があります。

- Microsoft Entra IDがActive Directoryオンプレミス環境のユーザーと自動的に同期するように設定されている場合、オンプレミス環境の設定がMicrosoft Entraの設定を上書きし、影響を受けたガバナンス操作は元に戻されます。

### ガバナンス ログを確認する

ガバナンス ログには、手動タスクと自動タスクの両方を含め、実行Defender for Cloud Apps設定した各タスクの状態レコードが表示されます。 これらのタスクには、ポリシーで設定したもの、ファイルとユーザーに対して設定したガバナンス アクション、およびDefender for Cloud Appsに設定したその他のアクションが含まれます。 ガバナンス ログには、これらのアクションの成功または失敗に関する情報も表示されます。 一部のガバナンス アクションをガバナンス ログから再試行するか元に戻すかを選択できます。

ガバナンス ログを表示するには、Microsoft Defender ポータルの [**Cloud Apps**] で [**ガバナンス ログ**] を選択します。

次の表は、Microsoft Defender for Cloud Apps で実行できるアクションの完全な一覧です。 [ **場所** ] 列で説明されているように、これらのアクションはコンソール全体のさまざまな場所で有効になります。 実行された各ガバナンス アクションは、ガバナンス ログに一覧表示されます。 複数のポリシーが重複する場合、Defender for Cloud Appsはより強力なアクションを適用し、競合を自動的に解決します。 ポリシーの競合がある場合のガバナンス アクションの処理方法の詳細については、ポリシーを使用した [クラウド アプリの制御](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies) に関する別の記事を参照してください。

| 場所 | ターゲット オブジェクトの種類 | ガバナンス アクション | 説明 | 関連コネクタ |
| --- | --- | --- | --- | --- |
| アカウント | ファイル | ユーザーのコラボレーションを削除する | 任意のファイルに対する特定のユーザーのすべてのコラボレーションを削除します。退職するユーザーに適しています。 | Box、Google ワークスペース |
| アカウント | アカウント | ユーザーの停止を解除 | ユーザーの停止を解除する | Google ワークスペース、Box、Office、Salesforce |
| アカウント | アカウント | アカウント設定 | 特定のアプリ (Salesforce 内など) のアカウント設定ページに移動します。 | すべてのアプリ - One Drive と SharePoint の設定は Office 内から構成されます。 |
| アカウント | ファイル | すべてのファイルの所有権を転送する | アカウントでは、あるユーザーのファイルの所有権を、新たに選択したユーザーに移管できます。 前の所有者がエディターになり、共有設定を変更できなくなります。 新しい所有者は、所有権の変更に関する電子メール通知を受け取ります。 | Google ワークスペース |
| アカウント、アクティビティ ポリシー | アカウント | ユーザーを一時停止する | ユーザーにアクセス権がなく、サインインする機能がないことを設定します。 このアクションを設定したときにログインすると、すぐにロックアウトされます。 | Google ワークスペース、Box、Office、Salesforce |
| アクティビティ ポリシー、アカウント | アカウント | ユーザーに再度サインインを要求する | ユーザーがアプリケーションに対するすべての更新トークンとセッション Cookie の問題を取り消します。 このアクションにより、organizationのデータへのアクセスが禁止され、ユーザーはすべてのアプリケーションに再度サインインするように強制されます。 | Google ワークスペース、Office |
| アクティビティ ポリシー、アカウント | アカウント | ユーザーが侵害されたことを確認する | ユーザーのリスク レベルを高に設定します。 これにより、Microsoft Entra IDで定義されている関連ポリシー アクションが適用されます。 | Office |
| アクティビティ ポリシー、アカウント | アカウント | 管理者特権を取り消す | 管理者アカウントの特権を取り消します。 たとえば、ログイン試行が 10 回失敗した後に管理者特権を取り消すアクティビティ ポリシーを設定します。 | Google ワークスペース |
| アプリ ダッシュボード &gt; アプリのアクセス許可 | 権限 | アプリの禁止解除 | Google と Salesforce: アプリから禁止を削除し、ユーザーが Google または Salesforce を使用してサード パーティ製アプリにアクセス許可を付与できるようにします。 Microsoft 365: サード パーティ製アプリのアクセス許可を Office に復元します。 | Google ワークスペース、Salesforce、Office |
| アプリ ダッシュボード &gt; アプリのアクセス許可 | 権限 | アプリのアクセス許可を無効にする | サード パーティ製アプリのアクセス許可を取り消すことは、Google、Salesforce、または Office に適用される 1 回限りのアクションです。 失効は既存のすべてのアクセス許可で行われますが、今後の接続を妨げるわけではありません。 | Google ワークスペース、Salesforce、Office |
| アプリ ダッシュボード &gt; アプリのアクセス許可 | 権限 | アプリのアクセス許可を有効にする | Google、Salesforce、または Office にサード パーティ製アプリのアクセス許可を付与します。 アプリのアクセス許可の付与は、既存のすべてのアクセス許可で発生する 1 回限りのアクションですが、今後の接続を妨げることはありません。 | Google ワークスペース、Salesforce、Office |
| アプリ ダッシュボード &gt; アプリのアクセス許可 | 権限 | アプリを禁止する | Google と Salesforce: Google または Salesforce に対するサード パーティ製アプリのアクセス許可を取り消し、今後アクセス許可の受信を禁止します。 Microsoft 365 では、サードパーティ製アプリが Office にアクセスすることを許可しませんが、そのアクセス許可を取り消すわけではありません。 | Google ワークスペース、Salesforce、Office |
| アプリ ダッシュボード &gt; アプリのアクセス許可 | 権限 | アプリの取り消し | Google または Salesforce に対するサード パーティ製アプリのアクセス許可を取り消します。 アプリのアクセス許可の取り消しは、既存のすべてのアクセス許可で発生する 1 回限りのアクションですが、今後の接続を妨げることはありません。 | Google ワークスペース、Salesforce |
| アプリ ダッシュボード &gt; アプリのアクセス許可 | アカウント | アプリからユーザーを取り消す | [ユーザー] の下の番号をクリックすると、特定のユーザーを取り消すことができます。 画面に特定のユーザーが表示され、X を使用して任意のユーザーのアクセス許可を削除できます。 | Google ワークスペース、Salesforce |
| 検出 &gt; アプリ/IP アドレス/ユーザーを検出する | クラウド検出 | 検出データをエクスポートする | 検出データから CSV を作成します。 | 検出 |
| ファイル ポリシー | ファイル | ゴミ箱 | ユーザーのごみ箱内のファイルを移動します。 | Box、Dropbox、Google Drive、OneDrive、SharePoint、Cisco Webex (完全に削除) |
| ファイル ポリシー | ファイル | 最後のファイル エディターに通知する | ポリシーに違反したことをファイルを編集した最後のユーザーに通知するメールを送信します。 | Google ワークスペース、Box |
| ファイル ポリシー | ファイル | ファイル所有者に通知する | ファイルがポリシーに違反した場合に、ファイル所有者に電子メールを送信します。 Dropbox では、所有者がファイルに関連付けられていない場合、設定した特定のユーザーに通知が送信されます。 | すべてのアプリ |
| ファイル ポリシー、アクティビティ ポリシー | ファイル、アクティビティ | 特定のユーザーに通知する | ポリシーに違反するファイルについて特定のユーザーに通知するメールを送信します。 | すべてのアプリ |
| ファイル ポリシーとアクティビティ ポリシー | ファイル、アクティビティ | ユーザーに通知する | ユーザーに電子メールを送信して、自分が行ったことや自分が所有するファイルがポリシーに違反していることをユーザーに通知します。 カスタム通知を追加して、違反の内容を通知できます。 | すべて |
| ファイルポリシーとファイル | ファイル | エディターの共有機能を削除する | Google ドライブでは、ファイルの既定のエディターアクセス許可でも共有が許可されます。 このガバナンス アクションは、このオプションを制限し、ファイル共有を所有者に制限します。 | Google ワークスペース |
| ファイルポリシーとファイル | ファイル | [管理者検疫に移す](https://learn.microsoft.com/ja-jp/defender-cloud-apps/use-case-admin-quarantine) | ファイルからアクセス許可を削除し、管理者の場所にある検疫フォルダーにファイルを移動します。このアクションにより、管理者はファイルを確認して削除できます。 | Microsoft 365 SharePoint、OneDrive for Business、Box |
| ファイルポリシーとファイル | ファイル | 秘密度ラベルを適用する | ポリシーで設定された条件に基づいて、Microsoft Purview Information Protection秘密度ラベルをファイルに自動的に適用します。 | Box、One Drive、Google ワークスペース、SharePoint |
| ファイルポリシーとファイル | ファイル | 秘密度ラベルを削除する | ポリシーで設定された条件に基づいて、Microsoft Purview Information Protection秘密度ラベルをファイルから自動的に削除します。 ラベルは、保護が含まれていない場合にのみ削除でき、Information Protectionに直接適用されるラベルではなく、Defender for Cloud Apps内から適用されます。 | Box、One Drive、Google ワークスペース、SharePoint |
| ファイル ポリシー、アクティビティ ポリシー、アラート | アプリ | ユーザーに再度サインインを要求する | 疑わしいユーザー アクティビティ アラートと侵害されたアカウントの迅速かつ効果的な修復として、すべての Microsoft 365 アプリとMicrosoft Entra アプリに再度サインインするようにユーザーに要求できます。 新しいガバナンスは、[ユーザーの中断] オプションの横にあるポリシー設定とアラート ページにあります。 | Microsoft 365、Microsoft Entra ID |
| Files | ファイル | ユーザー検疫からの復元 | ユーザーを検疫から復元します。 | ボックス |
| Files | ファイル | 自分に読み取り権限を付与する | ファイルにアクセスし、違反があるかどうかを把握できるように、ファイルの読み取りアクセス許可を自分で付与します。 | Google ワークスペース |
| Files | ファイル | エディターの共有を許可する | Google ドライブでは、ファイルの既定のエディター権限によって共有も許可されます。 このガバナンス アクションは、エディターの共有を削除する機能とは反対であり、エディターがファイルを共有できるようにします。 | Google ワークスペース |
| Files | ファイル | 保護 | organization テンプレートを適用して、Microsoft Purview でファイルを保護します。 | Microsoft 365 (SharePoint および OneDrive) |
| Files | ファイル | 読み取りアクセス許可フォームを自分で取り消す | 自分でファイルの読み取りアクセス許可を取り消します。これは、ファイルに違反があるかどうかを理解するためのアクセス許可を自分に付与した後に役立ちます。 | Google ワークスペース |
| [ファイル]、[ファイル ポリシー] | ファイル | ファイルの所有権を転送する | 所有者の変更 - ポリシーで特定の所有者を選択します。 | Google ワークスペース |
| [ファイル]、[ファイル ポリシー] | ファイル | パブリック アクセスを減らす | このアクションを使用すると、パブリックに利用可能なファイルを共有リンクでのみ使用できるように設定できます。 | Google ワークスペース |
| [ファイル]、[ファイル ポリシー] | ファイル | コラボレーターを削除する | 特定のコラボレーターをファイルから削除します。 | Google ワークスペース、Box、One Drive、SharePoint |
| [ファイル]、[ファイル ポリシー] | ファイル | プライベートにする | サイト管理者のみがファイルにアクセスでき、すべての共有が削除されます。 | Google ワークスペース、One Drive、SharePoint |
| [ファイル]、[ファイル ポリシー] | ファイル | 外部ユーザーを削除する | [設定] で内部として構成されているドメインの外部にあるすべての外部コラボレーターを削除します。 | Google ワークスペース、Box、One Drive、SharePoint |
| [ファイル]、[ファイル ポリシー] | ファイル | ドメインに読み取りアクセス許可を付与する | ドメイン全体または特定のドメインに対して、指定したドメインにファイルの読み取りアクセス許可を付与します。 このアクションは、作業する必要があるユーザーのドメインへのアクセスを許可した後でパブリック アクセスを削除する場合に便利です。 | Google ワークスペース |
| [ファイル]、[ファイル ポリシー] | ファイル | ユーザー検疫に入れる | ファイルからすべてのアクセス許可を削除し、ファイルをユーザーのルート ドライブの下の検疫フォルダーに移動します。 このアクションを使用すると、ユーザーはファイルを確認して移動できます。 手動で戻された場合、ファイル共有は復元されません。 | Box、One Drive、SharePoint |
| Files | ファイル | 共有リンクの期限切れ | 共有リンクの有効期限を設定します。その後、そのリンクはアクティブではなくなります。 | ボックス |
| Files | ファイル | 共有リンクのアクセス レベルを変更する | 会社のみ、コラボレーターのみ、およびパブリック間の共有リンクのアクセス レベルを変更します。 | ボックス |
| [ファイル]、[ファイル ポリシー] | ファイル | パブリック アクセスを削除する | ファイルが自分のものであり、パブリック アクセスに入れた場合、ファイルへのアクセス権を持つ他のユーザーがアクセスできるようになります (ファイルが持っていたアクセスの種類に応じて)。 | Google ワークスペース |
| [ファイル]、[ファイル ポリシー] | ファイル | 直接共有リンクを削除する | パブリックで特定のユーザーとのみ共有されているファイル用に作成されたリンクを削除します。 | Box、Dropbox |
| 設定&gt; Cloud Discovery の設定 | クラウド検出 | クラウド検出スコアを再計算する | スコア メトリックの変更後に Cloud アプリ カタログのスコアを再計算します。 | 検出 |
| 設定&gt; Cloud Discovery の設定 &gt; データ ビューの管理 | クラウド検出 | カスタム クラウド検出フィルター データ ビューを作成する | 検出結果をより詳細に表示するための新しいデータ ビューを作成します。 たとえば、特定の IP 範囲などです。 | 検出 |
| 設定&gt; Cloud Discovery の設定 &gt; データの削除 | クラウド検出 | クラウド検出データを削除する | 検出ソースから収集されたすべてのデータを削除します。 | 検出 |
| 設定&gt; Cloud Discovery の設定 &gt; 手動でログをアップロードする/ログを自動的にアップロードする | クラウド検出 | クラウド検出データを解析する | すべてのログ データが解析されたことを通知します。 | 検出 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/governance-discovery"} -->
## 検出されたアプリを管理する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-discovery
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: 承認されたアプリを承認するか、組織内の不要なアプリを承認およびブロックすることで、検出されたアプリを管理します。

Microsoft Defender for Cloud Appsは、安全なアプリを承認(**制裁済み**)や不要なアプリを禁止する(**制裁**済み)などで発見されたアプリを管理できます。 公認されたアプリは使用許可済みとしてマークされ、非公認のアプリは監視またはブロックされることがあります。 この記事では、アプリの制裁や制裁解除、組み込みストリームやブロックスクリプトによるアプリのブロック、ガバナンス上の競合の解決方法について解説します。

### 前提条件

発見されたクラウドアプリをブロックする前に、以下の要件を満たしていることを確認してください:

- [Microsoft Defender for Endpoint で**Cloud Protection**を構成](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)
- [Microsoft Defender for Endpointで**ネットワーク保護**をオンにする](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection#required-browser-configuration)
- 組織内のすべての非Microsoftブラウザに**Microsoft Defenderブラウザ保護**アドオンをインストールしてください。

### アプリの承認/承認解除

行の末尾にある 3 つのドットをクリックすると、特定の危険なアプリを承認されていないものとしてマークできます。 次に、[ **承認なし**] を選択します。 アプリの承認を解除しても使用はブロックされませんが、クラウド検出フィルターを使用してアプリの使用をより簡単に監視できます。 その後、承認されていないアプリをユーザーに通知し、使用する別の安全なアプリを提案したり、[Defender for Cloud Apps API を使用してブロック スクリプトを生成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/api-discovery-script)して、承認されていないアプリをすべてブロックしたりできます。

[Image: 承認されていないとしてタグを付けます。]

注:

インライン プロキシにオンボードされているアプリ、またはアプリ コネクタ経由で接続されているアプリは、そのようなすべてのアプリケーションが Cloud Discovery の自動承認状態になります。

### 組み込みのストリームを使用してアプリをブロックする

もし組織のMicrosoft 365テナントがMicrosoft Defender for Endpointを使用している場合、非承認とマークしたアプリは自動的にブロックされます。 ブロックは特定のデバイスグループに限定し、アプリを監視し、 [リスクのあるアプリの機能にアクセスする際に警告や教育](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern#educate-users-when-accessing-risky-apps) 機能を使うこともできます。 詳細については、「[Microsoft Defender for Endpointを使用して検出されたアプリを管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern)する」を参照してください。

テナントがZscaler NSS、iboss、Corrata、Menlo、Open Systemsを使用している場合、非公式アプリもブロックされます。 ただし、デバイスグループごとにブロックを適用したり、 [リスクの高いアプリの機能にアクセスする際に警告や教育](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern#educate-users-when-accessing-risky-apps) 機能を使うことはできません。 詳細については、 [Zscaler との統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/zscaler-integration)、 [iboss との統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/iboss-integration)、 [Corrata との統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/corrata-integration)、 [Menlo との統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/menlo-integration)、 [およびオープン システムとの統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/open-systems-integration)に関するページを参照してください。

### ブロック スクリプトをエクスポートしてアプリをブロックする

Defender for Cloud Appsを使用すると、既存のオンプレミスのセキュリティ アプライアンスを使用して、承認されていないアプリへのアクセスをブロックできます。 専用のブロック スクリプトを生成し、アプライアンスにインポートできます。 ブロックスクリプトを使う場合、組織のすべてのウェブトラフィックをプロキシにリダイレクトする必要はありません。

始める前に、対応可能なオンプレミスのセキュリティアプライアンスが設定されていて、ブロックスクリプトをインポートできることを確認してください。

1. クラウド検出ダッシュボードで、ブロックするアプリに **[承認なし]** としてタグを付けます。

    [Image: 承認されていないとしてタグを付けます。]
2. タイトル バーで [ **アクション** ] を選択し、[ **ブロック スクリプトの生成]を選択します**。

    [Image: Microsoft Defender for Cloud Appsの [アクション] メニューの [ブロック スクリプトの生成] オプションのスクリーンショット。]
3. [**ブロック スクリプトの生成**] で、ブロック スクリプトを生成するアプライアンスを選択します。

    [Image: ブロック スクリプトを生成するためのアプライアンス選択オプションを示す [ブロック スクリプトの生成] ダイアログのスクリーンショット。]
4. 次に、[ **スクリプトの生成** ] ボタンを選択して、承認されていないすべてのアプリのブロック スクリプトを作成します。 既定では、ファイルの名前は、エクスポートされた日付と、選択したアプライアンスの種類で指定されます。 *2017-02-19\_CAS\_Fortigate\_block\_script.txt* ファイル名の例を指定します。

    [Image: 承認されていないすべてのアプリのブロック スクリプトを作成するために使用される [スクリプトの生成] ボタンのスクリーンショット。]
5. 作成したファイルをアプライアンスにインポートします。

### サポートされていないストリームのブロック

もしテナントがMicrosoft Defender for Endpoint、Zscaler NSS、iboss、Corrata、Menlo、Open Systemsを使っていない場合、非公式アプリのドメインをすべてエクスポートできます。 その後、サードパーティのアプライアンスでそれらのドメインをブロックするように設定してください。

[ **検出されたアプリ** ] ページで、すべての *承認されていない* アプリをフィルター処理し、エクスポート機能を使用してすべてのドメインをエクスポートします。

### ブロックできないアプリケーション

一部のサービスはビジネス運営に不可欠です。 ダウンタイムを防ぐために、Defender for Cloud AppsではUIやポリシーを通じてこれらのサービスをブロックすることはできません。

- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- Microsoft Defender セキュリティ センター
- Microsoft 365 セキュリティ センター
- Microsoft Defender for Identity
- Microsoft Purview
- Microsoft Entra Permissions Management
- Microsoft 条件付きアクセス アプリケーション制御
- Microsoft セキュア スコア
- Microsoft Purview
- Microsoft Intune
- Microsoft サポート
- Microsoft AD FS ヘルプ
- Microsoft サポート
- Microsoft オンライン サービス

### 手動アクションとポリシー間のガバナンスの競合を解決する

手動の制裁または制裁解除アクションと [クラウドディスカバリーポリシーによって設定されたガバナンスアクション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-policies)と競合がある場合、最後に適用された操作が優先されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/iboss-integration"} -->
## iboss との統合 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/iboss-integration
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、シームレスなクラウド検出と承認されていないアプリの自動ブロックのために、Microsoft Defender for Cloud Appsを iboss セキュリティで保護されたクラウド ゲートウェイと統合する方法について説明します。

Defender for Cloud Appsと ibos の両方で作業する場合は、2 つの製品を統合して、セキュリティ クラウド検出エクスペリエンスを強化できます。 iboss は、organizationのトラフィックを監視し、トランザクションをブロックするポリシーを設定できるスタンドアロンのセキュリティで保護されたクラウド ゲートウェイです。 Defender for Cloud Appsと iboss を組み合わせると、次の機能が提供されます。

- クラウド検出のシームレスなデプロイ - iboss を使用してトラフィックをプロキシし、Defender for Cloud Appsに送信します。 iBossを通じたトラフィックのプロキシは、クラウドディスカバリーを可能にするためにネットワークエンドポイントにログコレクタをインストールする必要をなくします。
- iboss のブロック機能は、Defender for Cloud Appsで承認されていないと設定したアプリに自動的に適用されます。
- iboss 管理ポータルで直接表示できる、organizationの上位 100 個のクラウド アプリのDefender for Cloud Apps リスク評価を使用して、iboss 管理ポータルを強化します。

### 前提条件

始める前に、以下のライセンスを持っていることを確認してください:

- Microsoft Defender for Cloud Apps の有効なライセンス
- iboss セキュア クラウド ゲートウェイの有効なライセンス (リリース 9.1.100.0 以降)

### iBoss統合を展開してください

ibossとDefender for Cloud Apps連携を展開するには、以下の手順を踏みます:

1. [Microsoft Defender ポータル](https://security.microsoft.com/)で、次の統合手順を実行します。

    1. [**設定**] を選択します。 次に、[ **Cloud Apps**] を選択します。
    2. [ **Cloud Discovery]\(クラウド検出\)** で、[ **自動ログ アップロード**] を選択します。 次に、[ **+ データ ソースの追加]** を選択します。
    3. [ **データ ソースの追加]** ページで、次の設定を入力します。

        - 名前 = iboss
        - ソース = iboss Secure Cloud Gateway
        - レシーバーの種類 = Syslog - UDP

        [Image: iboss Secure Cloud Gatewayを選択し、Syslog UDP受信機タイプを設定した「Add data source」ページのスクリーンショットです。]
    4. [ **View sample of expected log file]\(予想されるログ ファイルのサンプルを表示する**\) を選択します。 次に、[ **サンプル ログのダウンロード** ] を選択してサンプル検出ログを表示し、ログと一致することを確認します。
2. ネットワーク上で検出されたクラウド アプリを調査します。 詳細と調査手順については、「 [クラウド検出の操作](https://learn.microsoft.com/ja-jp/defender-cloud-apps/working-with-cloud-discovery-data)」を参照してください。
3. Defender for Cloud Appsで未承認として設定したアプリは、iboss によって 10 分に 1 回 ping され、iboss によって自動的にブロックされます。 アプリの承認解除の詳細については、「アプリ [の承認/承認解除](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-discovery#sanctioningunsanctioning-an-app)」を参照してください。
4. Microsoft Defender for Cloud Appsにトラフィック ログを送信するように iboss を構成するには、iboss サポートにお問い合わせください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/in-browser-protection"} -->
## Microsoft Edge for Businessを使用したブラウザー内保護 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Microsoft Defender for Cloud Apps セッション ポリシーとMicrosoft Edge for Businessでブラウザー内保護を使用する方法について説明します。

Defender for Cloud Apps Edge で Cloud Apps のMicrosoft Edge for Businessまたは Purview データ損失防止ポリシーを使用し、セッション ポリシーの対象となるユーザーは、ブラウザー内から直接保護されます。 ブラウザー内保護により、プロキシの必要性が減り、セキュリティと生産性の両方が向上します。

保護されたユーザーは、待機時間やアプリの互換性の問題がなく、より高いレベルのセキュリティ保護を使用して、クラウド アプリでスムーズなエクスペリエンスを実現します。

注:

Microsoft Edge を使用したブラウザー内保護は、Microsoft Defender for Cloud Apps商用テナントでのみ使用できます。

### ブラウザー内保護の要件

ブラウザー内保護を使用するには、ユーザーがブラウザーの仕事用プロファイルに含まれる必要があります。

Microsoft Edge プロファイルを使用すると、ユーザーは閲覧データを個別のプロファイルに分割できます。ここで、各プロファイルに属するデータは他のプロファイルとは別に保持されます。 たとえば、ユーザーが個人の閲覧と仕事用に異なるプロファイルを持っている場合、個人用のお気に入りと履歴は仕事用プロファイルと同期されません。

ユーザーが個別のプロファイルを持っている場合、作業ブラウザー (Microsoft Edge for Business) と個人用ブラウザー (Microsoft Edge) には別々のキャッシュとストレージの場所があり、情報は個別のままになります。

ブラウザー内保護を使用するには、ユーザーは次の環境要件も満たしている必要があります。

| 要件 | 説明 |
| --- | --- |
| **オペレーティング システム** | Windows 10または 11、macOS |
| **ID プラットフォーム** | Microsoft Entra ID |
| **Microsoft Edge for Business バージョン** | 最後の 2 つの安定したバージョン。 たとえば、最新の Microsoft Edge が 126 の場合、ブラウザー内保護は v126 と v125 に対して機能します。  詳細については、「 [Microsoft Edge リリース](https://learn.microsoft.com/ja-jp/deployedge/microsoft-edge-release-schedule#microsoft-edge-releases)」を参照してください。 |
| **サポートされているセッション ポリシー** | - ファイル ダウンロードのブロック\監視（すべてのファイル\\*機密ファイル）<br>- Block\Monitor ファイルのアップロード (すべてのファイル\\*機密ファイル)<br>- ブロック\監視 コピー\切り取り\貼り付け<br>- 監視\印刷をブロック<br>- マルウェアのアップロードをブロック/監視<br>- マルウェアのダウンロードをブロック／監視<br><br> Microsoft Edge for Businessでサポート*されていない*少なくとも 1 つのポリシーを含む、複数のポリシーによって提供されるユーザーは、常にリバース プロキシによってサービスされます。  Microsoft Entra ID ポータルで定義されているポリシーは、常にリバース プロキシによって提供されます。 \*組み込みの DLP スキャンによって識別される機密ファイルは、Microsoft Edge のブラウザー内保護ではサポートされていません |
| **サポートされている Purview DLP ポリシー** | 参照: [ブラウザーで監視およびアクションを実行できるアクティビティ](https://learn.microsoft.com/ja-jp/purview/dlp-browser-dlp-learn#activities-you-can-monitor-and-take-action-on)Purview ポリシーは、常にブラウザー内保護によって提供されます。 |

その他のすべてのシナリオは、ブラウザー内保護をサポートしていないブラウザーからのユーザー セッションや、ブラウザー内保護でサポートされていないポリシーなど、標準のリバース プロキシ テクノロジを使用して自動的に提供されます。

たとえば、次のシナリオはリバース プロキシによって処理されます。

- Google Chrome ユーザー。
- 保護ファイル ダウンロード セッション ポリシーのスコープが設定されている Microsoft Edge ユーザー。
- Android デバイス上の Microsoft Edge ユーザー。
- OKTA 認証方法を使用するアプリ内のユーザー。
- InPrivate モードの Microsoft Edge ユーザー。
- 古いブラウザー バージョンの Microsoft Edge ユーザー。
- B2B ゲスト ユーザー。
- セッションのスコープは、Microsoft Entra ID ポータルで定義されている条件付きアクセス ポリシーです。

### ブラウザー内保護のユーザー エクスペリエンス

ブラウザー内保護がアクティブであることを確認するには、ブラウザーのアドレス バーで "ロック" アイコンを選択し、表示されるフォームで "スーツケース" 記号を探す必要があります。 スーツケースのシンボルは、そのセッションがDefender for Cloud Appsによって保護されていることを示しています。 以下に例を示します。

[Image: Edgeアドレスバーのロックアイコンのスクリーンショットで、セッションがDefender for Cloud Appsによって保護されていることを示すスーツケースのシンボルが示されています。]

また、 `.mcas.ms` サフィックスは、標準の条件付きアクセス アプリ制御と同様に、ブラウザー内保護を備えたブラウザー アドレス バーには表示されません。また、開発者ツールはブラウザー内保護でオフになっています。

#### ブラウザー内保護に対する業務プロファイルの強制適用

ブラウザー内保護を使用 *して contoso.com* の作業リソースにアクセスするには、 `username@contoso.com` プロファイルでサインインする必要があります。 作業プロファイルの外部から作業リソースにアクセスしようとすると、作業プロファイルに切り替えたり、存在しない場合は作成するように求められます。 Microsoft Edge 仕事用プロファイルからのアクセスが強制されていない場合は、現在のプロファイルを続行することもできます。その場合は、 [リバース プロキシ アーキテクチャ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)によって処理されます。

新しい仕事用プロファイルを作成することにした場合は、**組織によるデバイスの管理を許可する** オプションを含むメッセージが表示されます。 このような場合は、このオプションを選択して作業プロファイルを作成したり、ブラウザー内保護を利用したりする必要はありません。

詳細については、「[ビジネス向けMicrosoft Edge](https://learn.microsoft.com/ja-jp/deployedge/microsoft-edge-for-business)」と[「サインイン」を参照し、Microsoft Edgeで複数のプロファイルを作成](https://support.microsoft.com/en-us/microsoft-edge/sign-in-and-create-multiple-profiles-in-microsoft-edge-df94e622-2061-49ae-ad1d-6f0e43ce6435)します。

### ブラウザー内の保護設定を構成する

Microsoft Edge for Businessを使用したブラウザー内保護は既定で有効になっています。[**強制しない**] が選択されています。 統合のオン/オフを切り替え、設定を変更してMicrosoft Edge for Businessの使用を強制し、Microsoft Edge 以外のユーザーがパフォーマンスとセキュリティを強化するために Microsoft Edge に切り替えるプロンプトを構成できます。

1. https://security.microsoft.comのMicrosoft Defender ポータルで、[**System**&gt;**Settings**&gt;**Cloud apps**&gt;**Conditional Access App Control**] セクション &gt;**Edge for Business Protection** に移動します。 または、 **Edge for Business 保護** ページに直接移動するには、 https://security.microsoft.com/cloudapps/settings?tabid=edgeIntegrationを使用します。
2. [ **Edge for Business 保護** ] ページで、必要に応じて次の設定を構成します。

    - **Edge for Business ブラウザー保護を有効にする**: [ **Edge for Business ブラウザー保護を有効にする** ] の既定値は **[オン]** ですが、この設定を **[オフ**] に切り替えることができます。
    - **パフォーマンスとセキュリティを向上させるために Microsoft Edge for Business を使用するように Edge 以外のブラウザーのユーザーに通知**する: このチェック ボックスをオンにした場合は、表示される次のいずれかの値を選択します。

        - **既定のメッセージを使用** する (既定値)
        - **メッセージのカスタマイズ**: 表示されるボックスにカスタム テキストを入力します。

        **[プレビュー**] リンクを使用して、Edge 以外のブラウザー通知メッセージを表示します。

    **[Edge for Business 保護**] ページが完了したら、[保存] を選択**します**。

### Microsoft Purview エンドポイント データ損失防止の操作

エンドポイントデータ損失防止(DLP)ポリシーは、エンドポイントポリシーとDefender for Cloud Appsのセッションポリシーまたはクラウド[アプリ用のPurview DLPポリシー](https://learn.microsoft.com/ja-jp/purview/dlp-browser-dlp-learn#activities-you-can-monitor-and-take-action-on)のいずれかに同じコンテキストとアクションを設定している場合に優先順位付け・適用されます。

例えば、SalesforceへのファイルアップロードをブロックするエンドポイントのDLPポリシーと、Salesforceへのファイルアップロードを監視するDefender for Cloud Appsのセッションポリシーがある場合、Endpoint DLPポリシーが優先され適用されます。

詳細については、「 [エンドポイントデータ損失防止の詳細](https://learn.microsoft.com/ja-jp/purview/endpoint-dlp-learn-about)」を参照してください。

### ビジネス アプリにアクセスするときに Microsoft Edge ブラウザー保護を適用する

Microsoft Edgeを使用してセッション制御を回避する障壁はリバース プロキシ テクノロジよりもはるかに高いため、管理者はユーザーに企業リソースへのアクセス時にMicrosoft Edgeの使用を要求できます。 Purview DLP ポリシーの場合、これらの設定は、ユーザーが Edge for Business の [Cloud Apps と機密情報を共有できないようにする](https://learn.microsoft.com/ja-jp/purview/dlp-create-policy-prevent-cloud-sharing-from-edge-biz)ポリシーを使用する場合に、Microsoft Edge for Business アプリケーションからのアクセスのみをオンにして強制する必要があります。

1. https://security.microsoft.comのMicrosoft Defender ポータルで、[**System**&gt;**Settings**&gt;**Cloud apps**&gt;**Conditional Access App Control**] セクション &gt;**Edge for Business Protection** に移動します。 または、 **Edge for Business 保護** ページに直接移動するには、 https://security.microsoft.com/cloudapps/settings?tabid=edgeIntegrationを使用します。
2. [ **Edge for Business 保護** ] ページ **で、[Edge for Business ブラウザー保護を有効にする** ] がオンになっている限り、次の値を使用して **Edge for Business の使用を強制** できます。

    - **強制しない** (既定値)
    - **Edge からのアクセスのみを許可**する: ビジネス アプリケーションへのアクセス (セッション ポリシーの範囲) は、Microsoft Edge ブラウザー経由でのみ使用できます。
    - **可能な限り Edge からのアクセスを強制**する: コンテキストが許可されている場合、ユーザーは Microsoft Edge を使用してアプリケーションにアクセスする必要があります。 それ以外の場合は、別のブラウザーを使用して保護されたアプリケーションにアクセスする可能性があります。

        たとえば、ユーザーは、ブラウザー内の保護機能 (ダウンロード **時にファイルを保護**するなど) と一致しないポリシーの対象となる場合や、オペレーティング システムに互換性がない (Android など) 場合などです。

        ポリシーやオペレーティングシステムがブラウザ内保護と互換性がない場合、ユーザーは別のブラウザを選択することがあります。

        該当するポリシーで許可され、オペレーティング システムに互換性がある (Windows 10、11、macOS) 場合、ユーザーは Microsoft Edge を使用する必要があります。
3. [ **Microsoft Edge からのアクセスのみを許可する** ] または [ **可能な場合は Microsoft Edge からのアクセスを強制**する] を選択した場合、[ **どのデバイスに適用しますか?** ] 設定は次の値で使用できます。

    - **すべてのデバイス** (既定値)
    - **アンマネージド デバイスのみ**
4. **[Edge for Business 保護**] ページが完了したら、[保存] を選択**します**。

    [Image: Microsoft Edge for Business の保護設定のスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/investigate"} -->
## クラウド アプリのリスクと疑わしいアクティビティを調査する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、Defender for Cloud Appsを使用してアラート、問題、疑わしいアクティビティを調査するプロセスの概要について説明します。

クラウド環境でMicrosoft Defender for Cloud Apps実行した後、学習と調査の段階が必要になります。 Microsoft Defender for Cloud Apps ツールを使用して、クラウド環境で何が起こっているのかをより深く理解する方法について説明します。 特定の環境とその使用方法に基づいて、organizationをリスクから保護するための要件を特定できます。 この記事では、調査を行ってクラウド環境の理解を深める方法について説明します。

### アプリに承認または承認されていないタグを付けます

クラウドを理解するための重要な手順は、アプリに承認または承認されていないタグを付ける方法です。 アプリを承認したら、承認されていないアプリをフィルター処理し、同じアプリ カテゴリの承認されたアプリへの移行を開始できます。

- Microsoft Defender ポータルの **[Cloud Apps**] で、[**クラウド アプリ カタログ**] または [**クラウド検出** - &gt;**検出されたアプリ**] に移動します。
- アプリの一覧で、承認としてタグ付けするアプリが表示される行で、行の末尾にある 3 つのドットを選択します。アプリに [Image: 承認済みとしてタグ付けするために使用されるアプリ行の末尾にある 3 つのドット メニュー アイコンのスクリーンショット。] をクリックし、[ **承認済み**] を選択します。

    [Image: クラウド アプリを Microsoft Defender for Cloud Apps で承認済みとしてマークするコンテキスト メニュー オプションのスクリーンショット。]

### 調査ツールを使用する

次の手順を使用して、クラウド環境のアクティビティ、ファイル、ID、接続されているアプリを調査します。

1. Microsoft Defender ポータルの **[Cloud Apps**] で、[**アクティビティ ログ**] に移動し、特定のアプリでフィルター処理します。 次の項目を確認します。

    - クラウド環境にアクセスしているユーザー
    - どの IP 範囲からですか?
    - 管理者アクティビティとは
    - 管理者はどのような場所から接続していますか?
    - 古いデバイスがクラウド環境に接続していますか?
    - 失敗したログインは、予想される IP アドレスから送信されますか?
2. Microsoft Defender ポータルの **[Cloud Apps] で** 、[**ファイル**] に移動し、次の項目をチェックします。

    - 誰もがリンクなしでアクセスできるように、パブリックに共有されるファイルの数はいくつですか?
    - ファイルをどのパートナーと共有していますか（外部共有）?
    - 機密性の高い名前を持つファイルはありますか?
    - 他のユーザーの個人用アカウントと共有されているファイルはありますか?
3. Microsoft Defender ポータルで、[**ID]** に移動し、次の項目をチェックします。

    - 特定のサービスでアカウントが長時間非アクティブになっていますか? そのユーザーのライセンスをそのサービスに取り消すことができる場合があります。
    - 特定のロールを持つユーザーを知りたいですか?
    - 誰かが解雇されましたが、それでもアプリにアクセスでき、そのアクセス権を使用して情報を盗むことができますか?
    - 特定のアプリに対するユーザーのアクセス許可を取り消すか、特定のユーザーに多要素認証の使用を要求しますか?
    - ユーザーのアカウント行の末尾にある 3 つのドットを選択し、実行するアクションを選択することで、ユーザーのアカウントにドリルダウンできます。 **[ユーザーの中断]** や **[ユーザーのコラボレーションの削除]** などのアクションを実行します。 ユーザーがMicrosoft Entra ID からインポートされた場合は、**アカウント設定Microsoft Entra**選択して、高度なユーザー管理機能に簡単にアクセスすることもできます。 管理機能の例としては、グループ管理、MFA、ユーザーのサインインに関する詳細、サインインをブロックする機能などがあります。
4. Microsoft Defender ポータルで**、[設定]** を選択し、[**Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択し、アプリを選択します。 アプリ ダッシュボードが開き、情報と分析情報が表示されます。 上部のタブを使用して、次のチェックできます。

    - ユーザーがアプリに接続するために使用しているデバイスの種類は何ですか?
    - クラウドに保存されているファイルの種類は何ですか?
    - アプリで現在どのようなアクティビティが発生していますか?
    - お使いの環境に接続されているサード パーティ製アプリはありますか?
    - これらのアプリに精通していますか?
    - 許可されているアクセスレベルに対する権限が付与されていますか?
    - デプロイしたユーザーの数はいくつですか? これらのアプリは一般的にどのくらい一般的ですか?

    [Image: デバイス、ファイル、アクティビティの分析情報を示すMicrosoft Defender for Cloud Appsの接続済みアプリ ダッシュボードのスクリーンショット。]
5. Microsoft Defender ポータルの [**Cloud Apps**] で、[**Cloud Discovery**] に移動します。 [**ダッシュボード**] タブを選択し、次の項目をチェックします。

    - どのクラウド アプリがどの程度、どのユーザーによって使用されているか。
    - どのような目的で使用されていますか?
    - これらのクラウド アプリにアップロードされているデータの量はどのくらいですか?
    - どのカテゴリでクラウド アプリを承認しても、ユーザーは代替ソリューションを使用していますか?
    - 代替ソリューションの場合、organization内のクラウド アプリを承認解除しますか?
    - 使用されているが、organizationのポリシーに準拠していないクラウド アプリはありますか?

### 危険な IP アドレス アクセスのサンプル調査

リスクの高い IP アドレスによってクラウド環境にアクセスできないとします。 たとえば、Tor とします。 ただし、リスク IP のポリシーを作成して、次のことを確認します。

1. Microsoft Defender ポータルの **[Cloud Apps] で**、[**ポリシー**] -&gt;**Policy テンプレート**に移動します。
2. **種類**の**アクティビティ ポリシー**を選択します。
3. **[危険な IP アドレスからのログオン**] 行の最後で、プラス記号 (**+**) を選択して新しいポリシーを作成します。
4. 識別できるようにポリシー名を変更します。
5. [ **次のすべてに一致するアクティビティ**] で、[ **+** ] を選択してフィルターを追加します。 **[IP タグ**] まで下にスクロールし、[**Tor**] を選択します。

    [Image: tor in Microsoft Defender for Cloud Apps などの危険な IP アドレスからのサインインを検出するように構成されたアクティビティ ポリシーのスクリーンショット。]

リスクの高い IP ポリシーが設定されたので、ポリシーに違反したことを示すアラートが表示されます。

1. Microsoft Defender ポータルで、[**インシデント] & [アラート]** -&gt;**[アラート**] に移動し、ポリシー違反に関するアラートを表示します。
2. アラートが実際のポリシー違反のように見える場合は、リスクを抑えるか、ポリシー違反を是正したいと考えています。

    リスクを抑えるために、ポリシー違反が意図的だったか、ユーザーがそれを認識していたかをユーザーに通知することができます。

    アラートをさらに詳しく解析し、適切な対応手順が決まるまでユーザーを一時停止することもできます。
3. イベントが許可されていて、繰り返し発生する可能性がない場合は、アラートを無視できます。

    イベントが許可されていて、イベントが繰り返し発生することが予想される場合は、その承認されたソースからのログオンが今後違反と見なされないようにポリシーを更新できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/investigate-anomaly-alerts"} -->
## 異常検出アラートを調査する方法 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-anomaly-alerts
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、組織に対する攻撃が検出されたときに生成される Defender for Cloud Apps の異常検出アラートを調査する方法について説明します。

Microsoft Defender for Cloud Appsは、悪意のあるアクティビティに対するセキュリティ検出とアラートを提供します。 このガイドの目的は、調査と修復のタスクを支援するために、各アラートについての一般的で実用的な情報を提供することです。 このガイドに記載されているのは、アラートがトリガーされる条件に関する一般的な情報です。 ただし、異常検出は本質的に非決定的であるため、標準から逸脱した動作がある場合にのみトリガーされることに注意してください。 最後に、一部のアラートはプレビュー段階にある可能性があるため、更新されたアラートの状態については、公式ドキュメントを定期的に確認してください。

重要

2025 年 6 月から、Microsoft Defender for Cloud Appsは異常検出ポリシーを動的脅威検出モデルに移行し始めました。 このモデルは、検出ロジックを進化する脅威環境に自動的に適応させ、手動構成やポリシー更新なしで検出を最新の状態に保ちます。 これらの全体的なセキュリティの強化の一環として、より正確でタイムリーなアラートを提供するために、レガシ ポリシーは [ポリシー管理] ページから無効になります。

既存のセキュリティ カバレッジを中断することなく、引き続き同じ保護標準を受け取ります。 自分の側からアクションは必要ありません。

### 異常検出アラートに対する MITRE ATT&CK の対応状況

Defender for Cloud Appsアラートと使い慣れた MITRE ATT&CK マトリックスの関係を説明し、マップしやすくするために、対応する MITRE ATT&CK 戦術によってアラートを分類しました。 このMITRE ATT&CKマッピングにより、Defender for Cloud Appsのアラートが発動した際に使用されている可能性のある攻撃手法の理解が容易になります。

本ガイドは、以下のMITRE ATT&でDefender for Cloud Appsアラートの調査および是正に関する情報を提供します。CK戦術カテゴリ:

- 初期アクセス
- 永続性
- 特権エスカレーション
- 資格情報へのアクセス
- コレクション
- 流出

### セキュリティ アラートの分類

適切な調査の後、すべてのDefender for Cloud Appsアラートを次のアクティビティの種類のいずれかに分類できます。

- **真陽性 (TP):** 確認された悪意のあるアクティビティに関するアラート。
- **問題のない真陽性 (B-TP):** 侵入テストやその他の承認された疑わしいアクションなど、疑わしいが悪意のないアクティビティに関するアラート。
- **誤検知 (FP)**: 非マルウェアアクティビティに関するアラート。

### 一般的な調査手順

推奨されるアクションを適用する前に、潜在的な脅威をより明確に理解するために、任意の種類のアラートを調査する場合は、次の一般的なガイドラインを使用する必要があります。

- **TP** を特定する場合は、すべてのユーザーのアクティビティを確認して、影響を理解します。
- 他の侵害のインジケーターについてすべてのユーザー アクティビティを確認し、影響の原因と範囲を調べます。 たとえば、次のユーザー デバイス情報を確認し、既知のデバイス情報と比較します。
    - オペレーティング システムとバージョン
    - ブラウザーとバージョン
    - IP アドレスと場所

### 初期アクセス アラート: 最初の足掛かりを取得する試行を検出する

初期アクセスアラートは、悪意のあるアクターが組織に最初の足がかりを得ようとしている可能性があることを示します。

#### 匿名 IP アドレスからのアクティビティ

注:

Defender for Cloud Appsアラート脅威保護機能の継続的な改善の一環として、このポリシーは無効にされ、新しい動的モデルに移行され、**TOR IP アドレス**と**匿名プロキシ アクティビティ**から [アクティビティ] に名前が変更されました。

**説明**

Microsoft Threat Intelligence または組織によって匿名プロキシ IP アドレスであると特定された IP アドレスからのアクティビティ。 これらのプロキシは、デバイスの IP アドレスを非表示にするために使用でき、悪意のあるアクティビティに使用される可能性があります。

**TP**、 **B-TP**、または **FP**?

匿名プロキシ検出は、組織内で広く利用されている誤タグ付けのIPアドレスなどの **B-TP** インシデントを減らす機械学習アルゴリズムを使用します。

1. **TP**: アクティビティが匿名または TOR IP アドレスから実行されたことを確認できる場合。

    **推奨されるアクション**: ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **B-TP**: ユーザーが職務の範囲で匿名 IP アドレスを使用することがわかっている場合。 たとえば、セキュリティ アナリストが、organizationに代わってセキュリティまたは侵入テストを実行する場合などです。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

- すべてのユーザー アクティビティと、侵害のその他のインジケーターに関するアラートを確認します。 たとえば、異常な ファイルのダウンロード (ユーザー別) や 不審な受信トレイ転送 アラートなど、アラートの後に別の不審なアラートが続いた場合、多くの場合、攻撃者がデータを流出させようとしていることを示します。

#### ほとんどアクセスがない国からのアクティビティ

悪意のあるアクティビティを示す可能性がある国/地域からのアクティビティ。 このポリシーは、環境をプロファイルし、organization内のユーザーが最近アクセスしなかった場所またはアクセスしたことがない場所からアクティビティが検出されたときにアラートをトリガーします。

このポリシーは、ユーザーのサブセットにさらにスコープを設定することも、リモートの場所に移動することが知られているユーザーを除外することもできます。

**学習期間**

まれな国検知は、正確な警報を出す前に通常の位置パターンを学習する時間を必要とします。 異常な場所を検出するには、新しい場所に対してアラートがトリガーされない 7 日間の初期学習期間が必要です。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アクティビティが正当なユーザーによって実行されなかったことを確認できる場合。

    **推奨されるアクション**:

    1. ユーザーを一時停止し、パスワードをリセットし、アカウントを安全に再度有効にするための適切なタイミングを特定します。
    2. 省略可能: Power Automate を使用してプレイブックを作成し、頻度の低い場所からの接続として検出されたユーザーとそのマネージャーに連絡して、アクティビティを確認します。
2. **B-TP:**ユーザーがアラートで特定された国や地域にいることが確認されている場合。 たとえば、頻繁に移動し、現在指定した場所にいるユーザー。

    **推奨されるアクション**:

    1. アラートを閉じ、ポリシーを変更してユーザーを除外します。
    2. 頻繁に旅行するユーザー グループを作成し、グループをDefender for Cloud Appsにインポートし、このアラートからユーザーを除外する
    3. 省略可能: Power Automate を使用してプレイブックを作成し、頻度の低い場所からの接続として検出されたユーザーとそのマネージャーに連絡して、アクティビティを確認します。

**攻撃対象を理解する**

- 潜在的なデータのダウンロードなど、侵害された可能性のあるリソースを確認します。

#### 疑わしい IP アドレスからのアクティビティ

注:

Defender for Cloud Apps のアラート脅威保護機能に対する継続的な改善の一環として、このポリシーは無効化され、新しい動的モデルに移行され、**疑わしい IP アドレスからのログオン成功**に名前が変更されました。

Microsoft Threat Intelligence またはお客様の組織によってリスクがあると特定された IP アドレスからのアクティビティ。 これらの IP アドレスは、パスワード スプレー、botnet コマンドと制御 (C&C) の実行など、悪意のあるアクティビティに関与していると識別され、侵害されたアカウントを示している可能性があります。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アクティビティが正当なユーザーによって実行されなかったことを確認できる場合。

    **推奨されるアクション**: ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **B-TP**: ユーザーが職務の範囲で IP アドレスを使用することがわかっている場合。 たとえば、セキュリティ アナリストが、organizationに代わってセキュリティまたは侵入テストを実行する場合などです。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. アクティビティ ログを確認し、同じ IP アドレスからアクティビティを検索します。
2. 潜在的なデータのダウンロードや管理上の変更など、侵害された可能性のあるリソースを確認します。
3. これらのアラートを自発的にトリガーするセキュリティ アナリスト向けのグループを作成し、ポリシーから除外します。

#### 不可能な旅行

2 つの場所間の予想される移動時間よりも短い期間内に、異なる場所にある同じユーザーからのアクティビティ。 これは資格情報の侵害を示している可能性がありますが、VPN を使用するなどして、ユーザーの実際の場所がマスクされている可能性もあります。

侵害の強い兆候がある場合にのみ精度とアラートを向上させるために、Defender for Cloud Appsは、organization内の各ユーザーにベースラインを確立し、異常な動作が検出された場合にのみアラートを生成します。 不可能な旅行ポリシーは、要件に合わせて微調整できます。

**学習期間**

Impossibleの移動検知には、各ユーザーの通常の移動パターンを確立するための初期観察期間が必要です。 新しいユーザーのアクティビティ パターンを確立するには、新しい場所に対してアラートがトリガーされない 7 日間の初期学習期間が必要です。

**TP**、 **B-TP**、または **FP**?

Impossible旅行検出は、両側のIPアドレスが安全とみなされ、その移動が信頼され、不可能な旅行検出から除外されるなど、明らかな **B-TP** 条件を無視する機械学習アルゴリズムを使用しています。 たとえば、企業 [としてタグ付けされている](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ip-tags)場合、両側は安全と見なされます。 ただし、旅行の一方の側のみの IP アドレスが安全と見なされる場合、検出は通常どおりトリガーされます。

1. **TP**: 不可能な旅行アラート内の場所がユーザーにとって可能性が低いことを確認できる場合。

    **推奨されるアクション**: ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **FP** (検出されないユーザーの移動): ユーザーがアラートに詳しく記載されている宛先に最近移動したことを確認できる場合。 たとえば、機内モードのユーザーの電話が、会社のネットワーク上のExchange Onlineなどのサービスに接続されたままで、別の場所に移動している場合などです。 ユーザーが新しい場所に到着すると、スマートフォンは Exchange Online に接続し、その結果、移動不可能アラートがトリガーされます。

    **推奨されるアクション**: アラートを無視します。
3. **FP** (タグなし VPN): IP アドレス範囲が承認された VPN からであることを確認できる場合。

    **推奨されるアクション**: アラートを無視し、[VPN の IP アドレス範囲](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ip-tags#create-an-ip-address-range)をDefender for Cloud Appsに追加し、それを使用して VPN の IP アドレス範囲にタグを付けます。

**攻撃対象を理解する**

1. アクティビティ ログを確認して、同じ場所と IP アドレス内の同様のアクティビティについて理解します。
2. 新しい場所から大量のファイルをダウンロードするなど、ユーザーが他の危険なアクティビティを実行した場合、これは侵害の可能性を強く示します。
3. 企業 VPN と IP アドレスの範囲を追加します。
4. Power Automate を使用してプレイブックを作成し、ユーザーのマネージャーに連絡して、ユーザーが正当に旅行しているかどうかを確認します。
5. 最大分単位の組織の旅行レポート用の既知の旅行者データベースを作成し、それを使用して旅行アクティビティを相互参照することを検討してください。

#### 誤解を招く OAuth アプリ名

誤解を招くOAuthアプリ名検出は、ラテン文字に似た外国文字などの文字を持つアプリを識別します。 これは、悪意のあるアプリを既知の信頼できるアプリとして偽装し、攻撃者がユーザーを欺いて悪意のあるアプリをダウンロードしようとする試みを示している可能性があります。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アプリに誤解を招く名前があることを確認できる場合。

    **推奨されるアクション**: このアプリによって要求されたアクセス許可のレベルと、アクセスを許可したユーザーを確認します。 調査に基づいて、このアプリへのアクセスの禁止を選択できます。

アプリへのアクセスを禁止するには、[**アプリ ガバナンス**] ページの **[Google**] タブまたは **[Salesforce**] タブで、禁止するアプリが表示される行で禁止アイコンを選択します。 - インストールされ、承認されたアプリが禁止されていることをユーザーに伝えるかどうかを選択できます。 通知を使用すると、ユーザーはアプリが無効になっており、接続されているアプリにアクセスできないことを知ることができます。 ユーザーに知られたくない場合は、ダイアログで [ **この禁止アプリへのアクセスを許可したユーザーに通知** する] をオフにします。 - アプリユーザーに、アプリの使用が禁止されていることを知らせることをお勧めします。

1. **FP**: アプリの名称が誤解を招くものであっても、組織内で正当な業務上の用途があることを確認する場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

- 危険な [OAuth アプリの調査](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-risky-oauth) に関するチュートリアルに従ってください。

#### OAuth アプリの誤解を招く発行元名

誤解を招く出版社名検出は、外国語の文字などラテン文字に似たアプリを識別します。 これは、悪意のあるアプリを既知の信頼できるアプリとして偽装し、攻撃者がユーザーを欺いて悪意のあるアプリをダウンロードしようとする試みを示している可能性があります。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アプリに誤解を招く発行元名があることを確認できる場合。

    **推奨されるアクション**: このアプリによって要求されたアクセス許可のレベルと、アクセスを許可したユーザーを確認します。 調査に基づいて、このアプリへのアクセスの禁止を選択できます。
2. **FP**: アプリに誤解を招く発行元名があるが、正当な発行元であることを確認する場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. [**アプリ ガバナンス**] ページの **[Google**] タブまたは **[Salesforce**] タブで、アプリを選択して**アプリ ドロワー**を開き、[**関連アクティビティ**] を選択します。 これにより、アプリによって実行されたアクティビティに対してフィルター処理された [アクティビティ **ログ** ] ページが開きます。 一部のアプリでは、ユーザーによって実行されたものとして登録されたアクティビティが実行されます。 これらのアクティビティは、アクティビティ ログの結果から自動的に除外されます。 アクティビティ ログを使用した詳細な調査については、「 [アクティビティ ログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters)」を参照してください。
2. アプリが疑わしいと思われる場合は、アプリの名前と発行元を別のアプリ ストアで調査することをお勧めします。 アプリ ストアを確認するときは、次の種類のアプリに注目します。
    - ダウンロード数が少ないアプリ。
    - 低い評価またはスコアまたは不適切なコメントを持つアプリ。
    - 疑わしい発行元または Web サイトを持つアプリ。
    - 最近更新されていないアプリ。 これは、サポートされなくなったアプリを示している可能性があります。
    - 無関係なアクセス許可を持つアプリ。 これは、アプリが危険であることを示している可能性があります。
3. それでもアプリが疑わしいと思われる場合は、アプリ名、発行元、URL をオンラインで調べることができます。

### 永続化アラート: 足掛かりを維持するための試行を検出する

永続化アラートは、悪意のあるアクターが組織内の足掛かりを維持しようとしている可能性があることを示します。

#### 使用を終了したユーザーによって実行されたアクティビティ

終了したユーザーによって実行されるアクティビティは、会社のリソースにまだアクセスできる終了した従業員が悪意のあるアクティビティを実行しようとしていることを示すことができます。 Defender for Cloud Appsは、organization内のユーザーをプロファイルし、終了したユーザーがアクティビティを実行したときにアラートをトリガーします。

**TP**、 **B-TP**、または **FP**?

1. **TP**: 終了したユーザーが引き続き特定の企業リソースにアクセスし、アクティビティを実行していることを確認できる場合。

    **推奨されるアクション**: ユーザーを無効にします。
2. **B-TP**: ユーザーが一時的に無効にされたか、削除されて再登録されたと判断できる場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. ユーザーが退職していることを確認するために、人事記録を照合してください。
2. Microsoft Entra ユーザー アカウントの存在を検証します。

    注:

    Microsoft Entra Connect を使用している場合は、オンプレミスの Active Directory オブジェクトを検証し、正常な同期サイクルを確認します。
3. 終了したユーザーがアクセス権を持っていたすべてのアプリを特定し、アカウントの使用を停止します。
4. 使用停止手順を更新します。

#### 疑わしいメール削除アクティビティ (ユーザー別)

注:

アラートの脅威保護機能の継続的な Defender for Cloud Apps改善の一環として、このポリシーは無効にされ、新しい動的モデルに移行され、**疑わしいメール削除アクティビティ**に名前が変更されました。

ユーザーが疑わしい電子メールの削除を実行したことを示す 1 つのセッションでのアクティビティ。 削除の種類は "ハード削除" の種類でした。これにより、電子メール アイテムが削除され、ユーザーのメールボックスでは使用できません。 削除は、ISP、国/地域、ユーザー エージェントなどの一般的でない設定を含む接続から行われました。 これは、攻撃者がスパム アクティビティに関連するメールを削除して操作をマスクしようとするなど、organizationの侵害が試行されたことを示している可能性があります。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アクティビティが正当なユーザーによって実行されなかったことを確認できる場合。

    **推奨されるアクション**: ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **FP**: ユーザーがメッセージを削除するルールを正当に作成したことを確認できる場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

- 不審な受信トレイ転送アラートに続いてあり得ない移動アラートが発生していないかなど、侵害の兆候となる他の指標について、すべてのユーザー アクティビティを確認してください。 以下を探します:

    1. 新しい SMTP 転送規則を次に示します。
        - 悪意のある転送ルール名を確認します。 ルール名は、"すべてのメールの転送" や "自動転送" などの単純な名前や、ほとんど表示されない "" などの詐欺的な名前とは異なる場合があります。 転送ルール名は空にすることもでき、転送先は 1 つのメール アカウントまたはリスト全体にすることができます。 悪意のあるルールは、ユーザー インターフェイスから非表示にすることもできます。 検出されると、 [MFCMAPI を使用してメールボックスから破損した非表示の受信トレイ ルールを削除する方法を](https://learn.microsoft.com/ja-jp/archive/blogs/hkong/how-to-delete-corrupted-hidden-inbox-rules-from-a-mailbox-using-mfcmapi)学習できます。
        - 不明な内部または外部のメール アドレスへの認識されない転送ルールを検出した場合は、受信トレイ アカウントが侵害されたと見なすことができます。
    2. "すべて削除"、"メッセージを別のフォルダーに移動する"、名前付け規則が不明なルール ("... など) などの新しい受信トレイ ルール。
    3. 送信済みメールの増加。

#### 疑わしい受信トレイ操作ルール

注:

アラートの脅威保護機能の継続的な改善 Defender for Cloud Appsの一環として、このポリシーは無効になっており、新しい動的モデルに移行されています。 このポリシーのガバナンス アクションまたは電子メール通知を以前に構成した場合は、cloud Apps &gt; ポリシー管理ページ&gt;Microsoft Defender ポータルでいつでも再度有効にすることができます。

攻撃者がユーザーの受信トレイにアクセスし、疑わしいルールを作成したことを示すアクティビティ。 ユーザーの受信トレイからメッセージやフォルダーを削除または移動するなどの操作ルールは、organizationから情報を流出させる試みである可能性があります。 同様に、ユーザーが表示する情報を操作しようとしたり、受信トレイを使用してスパム、フィッシングメール、またはマルウェアを配布しようとしたりすることを示すことができます。 Defender for Cloud Appsは環境をプロファイルし、ユーザーの受信トレイで疑わしい受信トレイ操作ルールが検出されたときにアラートをトリガーします。 不審な受信トレイ操作ルールを検出すると、ユーザーのアカウントが侵害されている可能性があります。

**TP**、 **B-TP**、または **FP**?

1. **TP**: 悪意のある受信トレイルールが作成され、アカウントが侵害されたことを確認できる場合。

    **推奨されるアクション**: ユーザーを一時停止し、パスワードをリセットし、転送ルールを削除します。
2. **FP**: ユーザーが規則を正当に作成したことを確認できる場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. 不審な受信トレイ転送アラートに続いてあり得ない移動アラートが発生していないかなど、侵害の兆候となる他の指標について、すべてのユーザー アクティビティを確認してください。 検索対象:
    - 新しい SMTP 転送ルール。
    - "すべて削除"、"メッセージを別のフォルダーに移動する"、名前付け規則が不明なルール ("... など) などの新しい受信トレイ ルール。
2. アクションの IP アドレスと位置情報を収集します。
3. 他の侵害されたユーザーを検出するためのルールの作成に使用される IP アドレスから実行されたアクティビティを確認します。

### 特権エスカレーション アラート: 上位レベルのアクセス許可を取得する試行を検出する

特権エスカレーション アラートは、悪意のあるアクターが組織内の高レベルのアクセス許可を取得しようとしている可能性があることを示します。

#### 異常な管理アクティビティ (ユーザー別)

攻撃者がユーザー アカウントを侵害し、そのユーザーに共通しない管理アクションを実行したことを示すアクティビティ。 たとえば、攻撃者は、一般的なユーザーにとって比較的まれな操作であるユーザーのセキュリティ設定を変更しようとする可能性があります。 Defender for Cloud Appsは、ユーザーの動作に基づいてベースラインを作成し、異常な動作が検出されたときにアラートをトリガーします。

**学習期間**

検出には新規ユーザーの活動パターンを特定するための初期7日間の学習期間が必要です。 この期間中は、新しい場所のアラートは発生しません。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アクティビティが正当な管理者によって実行されなかったことを確認できる場合。

    **推奨されるアクション**: ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **FP**: 管理者が通常とは異なる量の管理アクティビティを正当に実行したことを確認できる場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. 疑わしい受信トレイ転送や不可能な旅行など、他の侵害のインジケーターについて、すべてのユーザー アクティビティを確認します。
2. 永続化に使用される可能性があるユーザー アカウントの作成など、他の構成の変更を確認します。

### 資格情報アクセス アラート: アカウントの資格情報を盗もうとする試行を検出する

資格情報アクセスアラートは、悪意のあるアクターが組織からアカウント名とパスワードを盗もうとしている可能性があることを示します。

#### 複数回のログイン試行の失敗

サインイン試行の失敗は、アカウントへの侵害の試行を示している可能性があります。 ただし、失敗したログインは通常の動作にもなります。 たとえば、ユーザーが誤って間違ったパスワードを入力した場合などです。 侵害が試みられたことを強く示す場合にのみ正確さとアラートを実現するために、Defender for Cloud Appsでは、organization内の各ユーザーのサインイン習慣のベースラインを確立し、異常な動作が検出されたときにのみアラートを生成します。

**学習期間**

複数回のログイン失敗検出は、各ユーザーの通常のサインイン動作を把握する時間がかかり、その後に正確に警告が出せません。 新しいユーザーのアクティビティ パターンを確立するには、新しい場所に対してアラートがトリガーされない 7 日間の初期学習期間が必要です。

**TP**、 **B-TP**、または **FP**?

複数回のログイン失敗ポリシーは、ユーザーの通常のサインイン動作を学習することに基づいています。 標準からの逸脱が検出されると、アラートがトリガーされます。 検出が同じ動作を続けるのを確認し始めた場合、アラートは 1 回だけ発生します。

1. **TP** (MFA が失敗する): MFA が正しく動作していることを確認できる場合は、ブルート フォース攻撃が試行された兆候である可能性があります。

    **推奨されるアクション**:

    1. ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
    2. 失敗した認証を実行したアプリを見つけて再構成します。
    3. そのアクティビティが発生した時刻の前後にログインした他のユーザーを確認してください。それらのユーザーも侵害されている可能性があります。 ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **B-TP** (MFA が失敗する): アラートが MFA の問題によって引き起こされていることを確認できる場合。

    **推奨されるアクション**: Power Automate を使用してプレイブックを作成してユーザーに連絡し、MFA に問題がある場合はチェックします。
3. **B-TP** (不適切に構成されたアプリ): 誤って構成されたアプリが、有効期限が切れた資格情報でサービスに複数回接続しようとしていることを確認できる場合。

    **推奨されるアクション**: アラートを無視します。
4. **B-TP** (パスワードの変更): ユーザーが最近パスワードを変更したが、ネットワーク共有全体の資格情報に影響を与えなかったことを確認できる場合。

    **推奨されるアクション**: アラートを無視します。
5. **B-TP** (セキュリティ テスト): organizationに代わってセキュリティ アナリストによってセキュリティまたは侵入テストが実施されていることを確認できる場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. アラートの後に、次のいずれかのアラートが続くなど、侵害のその他のインジケーターについてすべてのユーザー アクティビティを確認します。次のいずれかのアラートが表示されます。 "不可能な旅行"、 "匿名 IP アドレスからのアクティビティ"、または " 頻度の低い国からのアクティビティ" です。
2. 次のユーザー デバイス情報を確認し、既知のデバイス情報と比較します。
    - オペレーティング システムとバージョン
    - ブラウザーとバージョン
    - IP アドレスと場所
3. 認証試行が発生したソース IP アドレスまたは場所を特定します。
4. ユーザーが最近パスワードを変更したかどうかを確認し、すべてのアプリとデバイスに更新されたパスワードがあることを確認します。

#### 通常と異なる OAuth アプリへの認証情報の追加

資格情報検出の異例の追加は、OAuthアプリに特権認証情報が疑わしい追加されていることを指摘します。 これは、攻撃者がアプリを侵害し、悪意のあるアクティビティに使用していることを示している可能性があります。

**学習期間**

organizationの環境を学習するには、大量のアラートが発生する可能性がある 7 日間が必要です。

#### OAuth アプリの通常とは異なる ISP

この検出により、アプリでは珍しい ISP からクラウド アプリケーションに接続する OAuth アプリが識別されます。 OAuthアプリが珍しいISPから接続されている場合、攻撃者が正当な侵害されたアプリを使ってあなたのクラウドアプリケーションに悪意のある行為を行おうとした可能性もあります。

**学習期間**

この検出の学習期間は 30 日間です。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アクティビティが OAuth アプリの正当なアクティビティではなかったか、この ISP が正当な OAuth アプリによって使用されていないことを確認できる場合。

    **推奨されるアクション**: OAuth アプリのすべてのアクセス トークンを取り消し、攻撃者が OAuth アクセス トークンの生成にアクセスできるかどうかを調査します。
2. **FP**: アクティビティが正規の OAuth アプリによって正当に行われたかどうかを確認できる場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. OAuth アプリによって実行されたアクティビティを確認します。
2. 攻撃者が OAuth アクセス トークンの生成にアクセスできるかどうかを調査します。

### 収集アラート: 組織からのデータ収集の試行を検出する

コレクション アラートは、悪意のあるアクターが組織の目標に対して関心のあるデータを収集しようとしている可能性があることを示します。

#### 複数の Power BI レポート共有アクティビティ

学習したベースラインと比較して、ユーザーが Power BI で通常とは異なる数の共有レポート アクティビティを実行したことを示す 1 つのセッションのアクティビティ。 これは、あなたの組織への侵害の試みを示している可能性があります。

**学習期間**

新しいユーザーのアクティビティ パターンを確立するには、新しい場所に対してアラートがトリガーされない 7 日間の初期学習期間が必要です。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アクティビティが正当なユーザーによって実行されなかったことを確認できる場合。

    **推奨されるアクション**: Power BI から共有アクセスを削除します。 アカウントが侵害されていることを確認できる場合は、ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **FP**: ユーザーがこれらのレポートを共有するビジネス上の正当な理由があることを確認できる場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. アクティビティ ログを確認して、ユーザーが実行した他のアクティビティについて理解を深めます。 ログイン元の IP アドレスとデバイスの詳細を確認します。
2. レポートを内部および外部で共有するためのガイドラインを理解するには、Power BI チームまたは Information Protection チームに問い合わせてください。

#### 疑わしい Power BI レポート共有

ユーザーが自然言語処理(NLP)を用いてメタデータを分析した上で特定された機密情報を含む可能性のあるPower BIレポートを共有したことを示す活動。 レポートは、外部メール アドレスと共有され、Web に発行されたか、外部サブスクライブされた電子メール アドレスにスナップショットが配信されました。 これは、あなたの組織への侵害の試みを示している可能性があります。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アクティビティが正当なユーザーによって実行されなかったことを確認できる場合。

    **推奨されるアクション**: Power BI から共有アクセスを削除します。 アカウントが侵害されていることを確認できる場合は、ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **FP**: ユーザーがこれらのレポートを共有するためのビジネス上の正当な理由を持っていることを確認できる場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. アクティビティ ログを確認して、ユーザーが実行した他のアクティビティについて理解を深めます。 ログイン元の IP アドレスとデバイスの詳細を確認します。
2. レポートを内部および外部で共有するためのガイドラインを理解するには、Power BI チームまたは Information Protection チームに問い合わせてください。

#### 通常とは異なる偽装アクティビティ (ユーザー別)

一部のソフトウェアでは、他のユーザーが他のユーザーの偽装を許可するオプションがあります。 たとえば、電子メール サービスを使用すると、ユーザーは他のユーザーが自分の代わりに電子メールを送信することを承認できます。 この行為は、攻撃者が組織に関する情報を引き出そうとしてフィッシングメールを作成するために、一般的によく利用されます。 Defender for Cloud Appsは、ユーザーの動作に基づいてベースラインを作成し、異常な偽装アクティビティが検出されたときにアクティビティを作成します。

**学習期間**

新しいユーザーのアクティビティ パターンを確立するには、新しい場所に対してアラートがトリガーされない 7 日間の初期学習期間が必要です。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アクティビティが正当なユーザーによって実行されなかったことを確認できる場合。

    **推奨されるアクション**: ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **FP** (異常な動作): ユーザーが通常とは異なるアクティビティを正当に実行したか、確立されたベースラインよりも多くのアクティビティを実行したことを確認できる場合。

    **推奨されるアクション**: アラートを無視します。
3. **FP**: Teams などのアプリがユーザーを正当に偽装したことを確認できる場合。

    **推奨されるアクション**: アクションを確認し、必要に応じてアラートを無視します。

**攻撃対象を理解する**

1. すべてのユーザーのアクティビティとアラートを確認し、侵害の追加の兆候を特定します。
2. 偽装アクティビティを確認して、潜在的な悪意のあるアクティビティを特定します。
3. 委任されたアクセス構成を確認します。

### 流出アラート: 組織からデータを盗もうとする試みを検出する

流出アラートは、悪意のあるアクターが組織からデータを盗もうとしている可能性があることを示します。

#### 受信トレイからの疑わしい転送

注:

Defender for Cloud Appsアラートの脅威保護機能の継続的な改善の一環として、このポリシーは無効になり、新しい動的モデルに移行され、**サード パーティのアプリによって作成された不審なメール転送ルール**に名前が変更されました。

攻撃者がユーザーの受信トレイにアクセスし、疑わしいルールを作成したことを示すアクティビティ。 すべてのメールや特定のメールを別のメール アカウントに転送するなどの操作ルールは、organizationから情報を流出させようとする可能性があります。 Defender for Cloud Appsは環境をプロファイルし、ユーザーの受信トレイで疑わしい受信トレイ操作ルールが検出されたときにアラートをトリガーします。 これは、ユーザーのアカウントが侵害されていることを示している可能性があります。

**TP**、 **B-TP**、または **FP**?

1. **TP**: 悪意のある受信トレイ転送ルールが作成され、アカウントが侵害されたことを確認できる場合。

    **推奨されるアクション**: ユーザーを一時停止し、パスワードをリセットし、転送ルールを削除します。
2. **FP**: 正当な理由で、ユーザーが新しいまたは個人用の外部メール アカウントに転送ルールを作成したことを確認できる場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. すべてのユーザー アクティビティを確認し、たとえば当該アラートの後に Impossible Travel アラートが続いているかどうかなど、侵害の追加指標を探します。 以下を探します:

    1. 新しい SMTP 転送規則を次に示します。
        - 悪意のある転送ルール名を確認します。 ルール名は、"すべてのメールの転送" や "自動転送" などの単純な名前や、ほとんど表示されない "" などの詐欺的な名前とは異なる場合があります。 転送ルール名は空にすることもでき、転送先は 1 つのメール アカウントまたはリスト全体にすることができます。 悪意のあるルールは、ユーザー インターフェイスから非表示にすることもできます。 検出されると、 [MFCMAPI を使用してメールボックスから破損した非表示の受信トレイ ルールを削除する方法を](https://learn.microsoft.com/ja-jp/archive/blogs/hkong/how-to-delete-corrupted-hidden-inbox-rules-from-a-mailbox-using-mfcmapi)学習できます。
        - 不明な内部または外部のメール アドレスへの認識されない転送ルールを検出した場合は、受信トレイ アカウントが侵害されたと見なすことができます。
    2. "すべて削除"、"メッセージを別のフォルダーに移動する"、名前付け規則が不明なルール ("... など) などの新しい受信トレイ ルール。
2. 他の侵害されたユーザーを検出するためのルールの作成に使用される IP アドレスから実行されたアクティビティを確認します。
3. Exchange Onlineメッセージ追跡を使用して、転送されたメッセージの一覧を確認します。

#### 異常なファイルのダウンロード (ユーザー別)

学習したベースラインと比較して、ユーザーがクラウド ストレージ プラットフォームから異常な数のファイルダウンロードを実行したことを示すアクティビティ。 これは、organizationに関する情報を取得しようとしていることを示している可能性があります。 Defender for Cloud Appsは、ユーザーの動作に基づいてベースラインを作成し、異常な動作が検出されたときにアラートをトリガーします。

**学習期間**

新しいユーザーのアクティビティ パターンを確立するには、新しい場所に対してアラートがトリガーされない 7 日間の初期学習期間が必要です。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アクティビティが正当なユーザーによって実行されなかったことを確認できる場合。

    **推奨されるアクション**: ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **FP** (異常な動作): ユーザーが、確立されたベースラインよりも多くのファイル ダウンロード アクティビティを正当に実行したことを確認できる場合。

    **推奨されるアクション**: アラートを無視します。
3. **FP** (ソフトウェア同期): OneDrive などのソフトウェアが、アラートの原因となった外部バックアップと同期されていることを確認できる場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. ダウンロード アクティビティを確認し、ダウンロードしたファイルの一覧を作成します。
2. リソース所有者と共にダウンロードしたファイルの機密性を確認し、アクセス レベルを検証します。

#### 異常なファイル アクセス (ユーザー別)

学習したベースラインと比較して、ユーザーが SharePoint または OneDrive で財務データまたはネットワーク データを含むファイルに異常な数のファイル アクセスを実行したことを示すアクティビティ。 これは、金銭的な目的であれ、認証情報へのアクセスやラテラルムーブメントを目的としたものであれ、組織に関する情報を得ようとする試みを示している可能性があります。 Defender for Cloud Appsは、ユーザーの動作に基づいてベースラインを作成し、異常な動作が検出されたときにアラートをトリガーします。

**学習期間**

学習期間は、ユーザーのアクティビティによって異なります。 一般に、ほとんどのユーザーの学習期間は 21 日から 45 日です。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アクティビティが正当なユーザーによって実行されなかったことを確認できる場合。

    **推奨されるアクション**: ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **FP** (異常な動作): ユーザーが確立されたベースラインよりも多くのファイル アクセス アクティビティを正当に実行したことを確認できる場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. アクセス アクティビティを確認し、アクセスされたファイルの一覧を作成します。
2. リソース所有者と共にアクセスされたファイルの機密性を確認し、アクセス レベルを検証します。

#### 異常なファイル共有アクティビティ (ユーザー別)

学習したベースラインと比較して、ユーザーがクラウド ストレージ プラットフォームから異常な数のファイル共有アクションを実行したことを示すアクティビティ。 これは、organizationに関する情報を取得しようとしていることを示している可能性があります。 Defender for Cloud Appsは、ユーザーの動作に基づいてベースラインを作成し、異常な動作が検出されたときにアラートをトリガーします。

**学習期間**

新しいユーザーのアクティビティ パターンを確立するには、新しい場所に対してアラートがトリガーされない 7 日間の初期学習期間が必要です。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アクティビティが正当なユーザーによって実行されなかったことを確認できる場合。

    **推奨されるアクション**: ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **FP** (異常な動作): ユーザーが、確立されたベースラインよりも多くのファイル共有アクティビティを正当に実行したことを確認できる場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. 共有アクティビティを確認し、共有ファイルの一覧を作成します。
2. リソース所有者との共有ファイルの機密性を確認し、アクセス レベルを検証します。
3. 機密ファイルの将来の共有を検出するために、類似のドキュメント用のMicrosoft Purview DLP ポリシーを作成します。

#### ランサムウェアのアクティビティ

ランサムウェアは、攻撃者がデバイスから被害者をロックしたり、被害者が身代金を支払うまでファイルへのアクセスをブロックしたりするサイバー攻撃です。 ランサムウェアは、悪意のある共有ファイルまたは侵害されたネットワークによって拡散される可能性があります。 Defender for Cloud Appsでは、セキュリティ調査の専門知識、脅威インテリジェンス、学習した行動パターンを使用してランサムウェア アクティビティを識別します。 たとえば、ファイルのアップロード率が高い場合や、ファイルが削除された場合は、ランサムウェア操作の間で一般的な暗号化プロセスを表している可能性があります。

この検出により、ユーザーがクラウドにアクセスしたときや、クラウドで一般的に実行される操作など、organization内の各ユーザーの通常の作業パターンのベースラインが確立されます。

Defender for Cloud Apps自動化された脅威検出ポリシーは、接続した時点からバックグラウンドで実行を開始します。 セキュリティ研究の専門知識を活用して組織内でのランサムウェア活動を示す行動パターンを特定することで、Defender for Cloud Apps は高度なランサムウェア攻撃に対して包括的な保護を提供します。

**学習期間**

新しいユーザーのアクティビティ パターンを確立するには、新しい場所に対してアラートがトリガーされない 7 日間の初期学習期間が必要です。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アクティビティがユーザーによって実行されなかったことを確認できる場合。

    **推奨されるアクション**: ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **FP** (異常な動作): ユーザーは、同様のファイルの複数の削除とアップロードアクティビティを短期間で正当に実行しました。

    **推奨されるアクション**: アクティビティ ログを確認し、ファイル拡張子が疑わしいではないことを確認した後、アラートを無視します。
3. **FP** (一般的なランサムウェア ファイル拡張子): 影響を受けるファイルの拡張子が既知のランサムウェア拡張機能と一致していることを確認できる場合。

    **推奨されるアクション**: ユーザーに連絡し、ファイルが安全であることを確認してから、アラートを無視します。

**攻撃対象を理解する**

1. ファイルの一括ダウンロードや一括削除などの侵害の他のインジケーターについては、アクティビティ ログを確認します。
2. Microsoft Defender for Endpointを使用している場合は、ユーザーのコンピューターアラートを確認して、悪意のあるファイルが検出されたかどうかを確認します。
3. アクティビティ ログで、悪意のあるファイルのアップロードと共有アクティビティを検索します。

#### 異常なファイル削除アクティビティ (ユーザー別)

学習したベースラインと比較して、ユーザーが異常なファイル削除アクティビティを実行したことを示すアクティビティ。 これはランサムウェア攻撃を示している可能性があります。 たとえば、攻撃者はユーザーのファイルを暗号化し、元のファイルをすべて削除することができ、被害者に身代金の支払いを強制するために使用できる暗号化されたバージョンのみを残すことができます。 Defender for Cloud Appsは、ユーザーの通常の動作に基づいてベースラインを作成し、異常な動作が検出されたときにアラートをトリガーします。

**学習期間**

新しいユーザーのアクティビティ パターンを確立するには、新しい場所に対してアラートがトリガーされない 7 日間の初期学習期間が必要です。

**TP**、 **B-TP**、または **FP**?

1. **TP**: アクティビティが正当なユーザーによって実行されなかったことを確認できる場合。

    **推奨されるアクション**: ユーザーを一時停止し、ユーザーを侵害済みとしてマークし、パスワードをリセットします。
2. **FP**: ユーザーが、確立されたベースラインよりも多くのファイル削除アクティビティを正当に実行したことを確認できる場合。

    **推奨されるアクション**: アラートを無視します。

**攻撃対象を理解する**

1. 削除アクティビティを確認し、削除されたファイルの一覧を作成します。 必要に応じて、削除されたファイルを回復します。
2. 必要に応じて、Power Automate を使用してプレイブックを作成し、ユーザーとそのマネージャーに連絡してアクティビティを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/investigate-risky-oauth"} -->
## 危険な OAuth アプリを調査して修復する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-risky-oauth
- Service: defender-for-cloud-apps
- Article date: 2026-11-16
- Summary: このチュートリアルでは、Defender for Cloud Appsで危険な OAuth アプリを調査して修復する方法について説明します。

OAuth は、トークン ベースの認証と承認のオープン標準です。 OAuth を使用すると、ユーザーのパスワードを公開することなく、ユーザーのアカウント情報をサード パーティのサービスで使用できます。 OAuth は、ユーザーに代わって仲介役として機能し、特定のアカウント情報の共有を承認するアクセス トークンをサービスに提供します。

たとえば、ユーザーの予定表を分析し、生産性を高める方法に関するアドバイスを提供するアプリでは、ユーザーの予定表にアクセスする必要があります。 OAuth では、ユーザーの資格情報を指定する代わりに、次の図に示すように、ユーザーがページに同意したときに生成されるトークンのみに基づいてデータにアクセスできます。

[Image: OAuth アプリの権限。]

ビジネス ユーザーがorganizationにインストールする可能性がある多くのサード パーティ製アプリは、ユーザー情報とデータにアクセスするためのアクセス許可を要求し、他のクラウド アプリでユーザーの代わりにサインインします。 ユーザーがこれらのアプリをインストールすると、多くの場合、アプリへのアクセス許可の付与など、プロンプトの詳細を詳細に確認せずに [ **同意** ] をクリックします。 サード パーティ製アプリのアクセス許可を受け入れることは、organizationに対する潜在的なセキュリティ リスクです。

たとえば、次の OAuth アプリの同意ページは、平均的なユーザーにとって正当に見える場合がありますが、"Google API エクスプローラー" は Google 自体にアクセス許可を要求する必要はありません。 これは、アプリがフィッシング詐欺の試みであり、Google にはまったく関連していない可能性があることを示しています。

[Image: OAuth フィッシング google。]

セキュリティ管理者は、環境内のアプリを表示および制御する必要があり、これにはアクセス許可が含まれます。 取り消すリソースへのアクセス許可を必要とするアプリの使用を禁止する機能が必要です。 そのため、Microsoft Defender は、ユーザーが付与したアプリの権限を調査・監視するための SaaS セキュリティ機能を提供します。 この記事では、organizationの OAuth アプリを調査し、疑わしい可能性が高いアプリに焦点を当てるのに役立ちます。

私たちの推奨方法は、Defenderが提供する機能や情報を活用してアプリを調査し、リスクの可能性が低いアプリをフィルタリングし、疑わしいアプリに集中することです。

このチュートリアルでは、次の方法について学ぶことができます。

- リスクの高いOAuthアプリを検出する
- リスクのあるOAuthアプリを調査する
- リスクの高いOAuthアプリに対処する

注:

この記事では、 **OAuth アプリ** ページのサンプルとスクリーンショットを使用します。これは、アプリ ガバナンスを有効にしていない場合に使用されます。

[プレビュー機能](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/preview)を使用していて、アプリ ガバナンスが有効になっている場合は、代わりにアプリ **ガバナンス** ページから同じ機能を使用できます。

詳細については、「[Microsoft Defender for Cloud Appsのアプリ ガバナンス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-manage-app-governance)」を参照してください。

### 危険な OAuth アプリを検出する方法

危険な OAuth アプリの検出は、次を使用して実行できます。

- **アラート**:既存のポリシーによってトリガーされたアラートに反応します。
- **ハンティング**: 利用可能なすべてのアプリの中から、リスクについて具体的な疑いがない状態で、リスクの高いアプリを探します。

#### アラートを使用して危険なアプリを検出する

OAuth アプリが特定の条件を満たしている場合に通知を自動的に送信するようにポリシーを設定できます。 たとえば、高いアクセス許可を必要とし、50 人以上のユーザーによって承認されたアプリが検出されたときに自動的に通知するポリシーを設定できます。 OAuth ポリシーの作成の詳細については、「 [OAuth アプリ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-permission-policy) ポリシー」を参照してください。

#### ハンティングによって危険なアプリを検出する

1. Microsoft Defender ポータルの [**Cloud Apps**] で、[**OAuth アプリ**] に移動します。 フィルターとクエリを使用して、環境内で発生している内容を確認します。

    - フィルターを **[アクセス許可レベルの高い重大度]** に設定し、 **コミュニティでは一般的ではありません**。 このフィルターを使用すると、ユーザーがリスクを過小評価している可能性がある、非常に危険な可能性があるアプリに焦点を当てることができます。
    - [ **アクセス許可]** で、特定のコンテキストで特に危険なオプションをすべて選択します。 たとえば、 **すべてのメールボックスへのフル アクセス** など、メール アクセスのアクセス許可を提供するすべてのフィルターを選択し、アプリの一覧を確認して、メール関連のアクセスが本当に必要であることを確認できます。 これは、特定のコンテキスト内で調査し、正当と思われるが不要なアクセス許可が含まれているアプリを見つけるのに役立ちます。 これらのアプリは危険である可能性が高くなります。

        [Image: OAuth フィッシングは危険です。]
    - 保存されたクエリ**外部ユーザーによって承認されたアプリ**を選択します。 このフィルターを使用すると、会社のセキュリティ基準と一致しない可能性があるアプリを見つけることができます。
2. アプリを確認した後は、正当と思われるが実際には危険な可能性があるクエリのアプリに焦点を当てることができます。 フィルターを使用して検索します。

    - **少数のユーザーによって承認されたアプリを**フィルター処理します。 これらのアプリに焦点を当てると、侵害されたユーザーによって承認された危険なアプリを探すことができます。
    - アプリの目的に一致しないアクセス許可を持つアプリ (たとえば、すべてのメールボックスへのフル アクセス権を持つ時計アプリ)。
3. 各アプリを選択してアプリ ドロワーを開き、アプリに不審な名前、発行元、または Web サイトがあるかどうかを確認チェック。
4. [ **最終承認** 日] の日付が最新ではないアプリとターゲット アプリの一覧を確認します。 これらのアプリは不要になる場合があります。

    [Image: OAuth アプリ ドロワー。]

### 疑わしい OAuth アプリを調査する方法

アプリが疑わしいと判断し、調査する場合は、効率的な調査のために次の重要な原則をお勧めします。

- アプリが、あなたの組織内でもオンラインでも、広く普及しよく使われているほど、安全である可能性が高くなります。
- アプリには、アプリの目的に関連するアクセス許可のみが必要です。 そうでない場合は、アプリが危険である可能性があります。
- 高い特権または管理者の同意を必要とするアプリは、リスクが高くなります。

1. アプリを選択してアプリ ドロワーを開き、[ **関連アクティビティ**] の下にあるリンクを選択します。 これにより、アプリによって実行されたアクティビティに対してフィルター処理された [アクティビティ ログ] ページが開きます。 一部のアプリでは、ユーザーによって実行されたものとして登録されたアクティビティが実行されます。 これらのアクティビティは、アクティビティ ログの結果から自動的に除外されます。 アクティビティ ログを使用した詳細な調査については、「 [アクティビティ ログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters)」を参照してください。
2. ドロワーで [ **同意アクティビティ** ] を選択して、アクティビティ ログ内のアプリに対するユーザーの同意を調査します。
3. アプリが疑わしいと思われる場合は、アプリの名前と発行元を別のアプリ ストアで調査することをお勧めします。 疑いがある可能性がある次のアプリに焦点を当てます。
    - ダウンロード数が少ないアプリ。
    - 低い評価またはスコアまたは不適切なコメントを持つアプリ。
    - 疑わしい発行元または Web サイトを持つアプリ。
    - 最近更新されていないアプリ これは、サポートされなくなったアプリを示している可能性があります。
    - 無関係なアクセス許可を持つアプリ。 これは、アプリが危険であることを示している可能性があります。
4. アプリがまだ疑わしい場合は、アプリ名、発行元、および URL をオンラインで調査できます。
5. OAuth アプリ監査をエクスポートして、アプリを承認したユーザーをさらに分析できます。 詳細については、「 [OAuth アプリの監査](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-app-permissions#oauth-app-auditing)」を参照してください。

### 疑わしい OAuth アプリを修復する方法

OAuthアプリがリスクであると判断した後、Defenderは以下の修復オプションを提供します:

- **手動修復**: OAuthアプリページから、簡単にアプリを[禁止または無効化することができます](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-app-permissions#ban-or-approve-an-app)
- **自動修復**: [アプリを自動的に取り消したり、アプリから特定のユーザーを取り消したり](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-permission-policy)するポリシーを作成できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/ip-tags"} -->
## IP 範囲とタグを操作する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/ip-tags
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: IPアドレス範囲の定義、カテゴリやカスタムタグの割り当て、組み込みのクラウドおよび脅威インテリジェンスタグの使い方、そしてMicrosoft Defender for Cloud Appsでのジオロケーションデータのオーバーライド方法を学びましょう。

物理オフィスの IP アドレスなど、既知の IP アドレスを簡単に識別するには、IP アドレス範囲を設定する必要があります。 IP アドレス範囲を使用すると、ログとアラートの表示方法と調査方法をタグ付け、分類、カスタマイズできます。 IP 範囲の各グループは、IP カテゴリのプリセット リストに基づいて分類できます。 IP 範囲のカスタム IP タグを作成することもできます。 また、内部ネットワークの知識に基づいて、パブリック位置情報をオーバーライドすることもできます。 IPv4 と IPv6 の両方がサポートされています。

Defender for Cloud Appsには、Azureや Microsoft 365 などの一般的なクラウド プロバイダー向けの組み込みの IP 範囲が事前構成されています。 さらに、匿名プロキシ、Botnet、Tor など、Microsoft の脅威インテリジェンスに基づく組み込みのタグ付けも用意されています。 IPアドレス範囲のドロップダウンで内蔵IPタグの全リストを見ることができます。

注:

- これらの組み込みタグを検索の一部として使用するには、Defender for Cloud Apps APIドキュメントのタグIDを参照してください。
- IP アドレス範囲 API を使用してスクリプトを作成することで [、IP 範囲](https://learn.microsoft.com/ja-jp/defender-cloud-apps/api-data-enrichment)を一括で追加できます。
- IP アドレスが重複する IP 範囲を追加することはできません。
- API ドキュメントを表示するには、 [API ドキュメント](https://learn.microsoft.com/ja-jp/defender-cloud-apps/api-introduction)に移動します。

組み込みの IP アドレス タグとカスタム IP タグは、階層的に考慮されます。 カスタム IP タグは、組み込みの IP タグよりも優先されます。 たとえば、脅威インテリジェンスに基づいて IP アドレスに **Risky** というタグが付けられているが、 **それを企業**として識別するカスタム IP タグがある場合は、カスタム カテゴリとタグが優先されます。

### IP アドレス範囲を作成する

Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **システム] で**、[ **IP アドレス範囲**] を選択します。 [ **IP アドレス範囲の追加]** を選択して IP アドレス範囲を追加し、次のフィールドを設定します。

1. IP 範囲に**名前を付**けます。 アクティビティ ログに名前が表示されません。 IP 範囲の管理にのみ使用されます。
2. 構成する各 **IP アドレス範囲** を入力します。 IPv4 の場合は 192.168.1.0/32、IPv6 の場合は 2001:db8::/32 など、ネットワーク プレフィックス表記 (CIDR 表記とも呼ばれます) を使用して、必要な数の IP アドレスとサブネットを追加できます。
3. **カテゴリ** は、ログとアラートの重要な IP アドレスからアクティビティを簡単に認識するために使用されます。 カテゴリはポータルで使用できます。 ただし、通常、各カテゴリに含まれる IP アドレスを決定するには、ユーザー構成が必要です。 この構成の例外は、匿名プロキシ、Botnet、Tor の 3 つの IP タグを含む **危険な** カテゴリです。

    次のカテゴリを使用できます。

    - **管理**: これらの IP は、管理者が使用するすべての IP アドレスである必要があります。
    - **クラウド プロバイダー**: これらの IP は、クラウド プロバイダーによって使用される IP アドレスである必要があります。 クラウド プロバイダーが自動的に識別されない場合は、このカテゴリを適用します。
    - **企業**: これらの IP は、内部ネットワーク、ブランチ オフィス、および Wi-Fi ローミング アドレスのすべてのパブリック IP アドレスである必要があります。
    - **危険**: これらの IP は、リスクがあると考えられる任意の IP アドレスである必要があります。 これには、過去に見た不審な IP アドレス、競合他社のネットワーク内の IP アドレスなどが含まれます。 悪意のあるアクターにサービスを提供する IP も正当な従業員によって使用されている場合があるため、リスクの高い IP のみに基づいて自動ガバナンス アクションを適用することに注意することをお勧めします。そのため、各ケースを単独で調べることをお勧めします。
    - **VPN**: これらの IP は、リモート ワーカーに使用する IP アドレスである必要があります。 このカテゴリを使用すると、従業員が会社の VPN を介して自宅の場所から接続するときに [、不可能な旅行](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel) アラートを発生させないようにすることができます。

    IP範囲をカテゴリに含めるには、「 **カテゴリ** 」ドロップダウンメニューからカテゴリを選択してください。
4. これらの IP アドレスからアクティビティに **タグ** を付けるには、タグを入力します。 ボックスに単語を入力すると、タグが作成されます。 タグを作成した後、既存のタグリストからそのタグを選択することで、そのタグを追加のIP範囲に追加できます。 範囲ごとに複数の IP タグを追加できます。 IP タグは、ポリシーを構築するときに使用できます。 構成する IP タグと共に、Defender for Cloud Appsには構成できない組み込みのタグがあります。 [IPタグ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters#ip-address-insights)フィルターの中に組み込みのIPタグのリストが見えます。

    注:

    - IP タグは、データをオーバーライドせずにアクティビティに追加されます。
    - 同じ IP 範囲に複数のタグを適用できます。
5. **[登録済みの ISP をオーバーライド**する] または **[場所をオーバーライドする]** または [これらのアドレス] を選択するには、関連するチェック ボックスをオンにします。 たとえば、パブリックにアイルランドにあると見なされる IP アドレスがあるが、IP が米国にあることがわかっている場合です。 その IP アドレス範囲の位置情報を上書きします。 または、登録された ISP に IP アドレス範囲を関連付けたくない場合は、登録されている ISP をオーバーライドできます。
6. 完了したら、[ **作成**] を選択します。

    [Image: Defender for Cloud Appsで新しいIPアドレス範囲を作成するダイアログのスクリーンショットです。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/log-collector-advanced-management"} -->
## 高度なログ コレクター管理 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/log-collector-advanced-management
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: FTP 構成、プロキシのセットアップ、証明書管理、カスタム ポート、トラフィック検証など、Defender for Cloud Appsクラウド検出ログ コレクターの詳細設定を構成します。

### クラウドディスカバリーログコレクタの高度なオプションを設定する

この記事では、クラウド検出ログ コレクターの詳細オプションDefender for Cloud Apps構成する方法について説明します。

Defender for Cloud Appsクラウド検出は、引き続き基本ファイアウォール形式に焦点を当てています。 ファイアウォール レベルで転送されるログに対する変更が引き続き機能しない場合や、解析に問題が発生する可能性があります。 ファイアウォールログ形式の変更による解析エラーが発生した場合は、基本ファイアウォール形式の使用を続けるか、カスタムログコレクタのオプションを使うことをお勧めします。 詳細については、「[カスタム ログ パーサーの使用](https://learn.microsoft.com/ja-jp/defender-cloud-apps/custom-log-parser)」を参照してください。

この記事では、Defender for Cloud Apps クラウド検出 Docker の構成を変更する方法について説明します。

### ログ コレクターの FTP 構成を変更する

ログ コレクターのバージョンの確認、FTP パスワードの変更、証明書ファイルの追加に関するページの手順を使用して、Defender for Cloud Apps cloud discovery Docker の構成を変更します。

#### ログ コレクターのバージョンを確認する

システムに現在インストールされているログ コレクターのバージョンを確認するには、ログ コレクター ホストに接続し、次のコマンドを実行して、インストールされているコレクター コンポーネントのバージョンを確認します。

```bash
cat /var/adallom/versions | grep columbus-
```

#### FTP パスワードを変更する

この手順では、ログ コレクター ファイルへのアクセスに使用するパスワードを変更する方法について説明します。

1. ログ コレクター ホストに接続し、次を実行します。

    ```bash
    docker exec -it <collector name> pure-pw passwd <ftp user>
    ```
2. 新しいパスワードを入力し、もう一度入力して確認します。
3. 次のコマンドを実行して変更を適用します。

    ```bash
    docker exec -it <collector name> pure-pw mkdb
    ```

ログ コレクターの FTP ルート ディレクトリで、次の内容を表示できる必要があります。

- `run_logs`
- `ssl_update`
- `config.json`

#### 証明書ファイルを追加する

この手順では、クラウド検出 Docker インスタンスへのセキュリティで保護された接続に使用する必要な証明書ファイルを追加する方法について説明します。

1. FTP クライアントを開き、ログ コレクター ホストに接続します。
2. `ssl_update` ディレクトリに移動し、次のファイルを含む新しい証明書ファイルをアップロードします。

    | 受信側の種類 | 必要なファイル |
    | --- | --- |
    | **FTP** | - **pure-ftpd.pem**: キーと証明書のデータが含まれます |
    | **Syslog** | - **ca.pem**: クライアントの証明書の署名に使用された証明機関の証明書。  - **server-key.pem** と **server-cert.pem**: ログ コレクターの証明書とキー Syslog メッセージは TLS 経由でログ コレクターに送信されます。これには、クライアント証明書とサーバー証明書の両方の認証を含む、相互 TLS 認証が必要です。 |

ファイルは必須です。 受信側の種類のファイルのいずれかが見つからない場合、更新は失敗します。

1. ターミナル ウィンドウで、次のコマンドを実行します。

    ```bash
    docker exec -t <collector name> update_certs
    ```

    出力は次のコードのようになります。

    ```bash
    root@DockerPlayground:~# docker exec -t columbus update_certs
    rsyslog: stopped
    rsyslog: started
    ftpd: stopped
    ftpd: started
    root@DockerPlayground:~#
    ```
2. ターミナル ウィンドウで、次のコマンドを実行します。

    ```bash
    docker exec <collector name> chmod -R 700 /etc/ssl/private/
    ```

### プロキシの背後でログ コレクターを有効にする

プロキシの背後で実行している場合、ログ コレクターがDefender for Cloud Appsにデータを送信するときに問題が発生する可能性があります。 たとえば、ログ コレクターがプロキシのルート証明機関を信頼せず、Microsoft Defender for Cloud Appsに接続して構成を取得したり、受信したログをアップロードしたりできないため、接続エラーが発生する可能性があります。

プロキシの背後でログ コレクターを有効にするには、 プロキシの背後でログ コレクターを設定し、 Docker ログ コレクター コンテナーの作成を検証し、 プロキシ ルート CA 証明書をコンテナーにコピーして、 CA 証明書を操作するように構成を設定します。

ヒント

また、Syslog または FTP のログ コレクターで使用される証明書を変更したり、ファイアウォールとプロキシからログ コレクターへの接続の問題を解決したりすることもできます。 詳細については、「 ログ コレクターの FTP 構成を変更する」を参照してください。

#### プロキシの背後にログ コレクターを設定する

Windows または Linux マシンで Docker を実行するために必要な手順を実行し、Defender for Cloud Apps Docker イメージをホスト コンピューターに正常にダウンロードしたことを確認します。

設定の前提条件やデプロイ手順については、「 [連続レポートのための自動ログアップロードの設定](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)」を参照してください。

#### Docker ログ コレクター コンテナーの作成を検証する

コンテナーが作成され、実行中であることを確認します。 シェルで、次を実行します。

```bash
docker ps
```

次のような出力が表示されます。

[Image: 実行中の Docker コンテナーのスクリーンショット。]

#### プロキシ ルート CA 証明書をコンテナーにコピーする

仮想マシンから、CA 証明書を Defender for Cloud Apps コンテナーにコピーします。 次の例では、コンテナーの名前は *Ubuntu-LogCollector* 、CA 証明書の名前は *Proxy-CA.crt です*。

次のコマンドは、ログ コレクターがプロキシを信頼できるように、実行中のコンテナーの探索フォルダーにプロキシ CA 証明書をコピーします。 Ubuntu ホストでコマンドを実行します。

```bash
docker cp Proxy-CA.crt Ubuntu-LogCollector:/var/adallom/ftp/discovery
```

#### CA 証明書で動作するように構成を設定する

次の手順を実行して、ログ コレクターがプロキシを信頼できるように、コンテナーの Java KeyStore にプロキシ CA 証明書をインポートします。

1. コンテナーに移動します。 次のコマンドを実行して、ログ コレクター コンテナーで bash を開きます。

    ```bash
    docker exec -it Ubuntu-LogCollector /bin/bash
    ```
2. コンテナー内の bash ウィンドウから、Java `jre` フォルダーに移動します。 バージョン関連のパス エラーを回避するには、次のコマンドを使用します。

    ```bash
    cd "$(find /opt/jdk/*/jre -name "bin" -printf '%h' -quit)"
    cd bin
    ```
3. 前にコピーしたルート証明書を *検出* フォルダーから Java KeyStore にインポートし、パスワードを定義します。

    既定のパスワードは `changeit`です。 既定のパスワードを変更するには、「Java KeyStore パスワードを変更する」を参照してください。

    ```bash
    ./keytool --import --noprompt --trustcacerts --alias SelfSignedCert --file /var/adallom/ftp/discovery/Proxy-CA.crt --keystore ../lib/security/cacerts --storepass <password>
    ```
4. 証明書が CA キーストアに正しくインポートされたことを確認します。 次のコマンドを実行して、インポート時に指定したエイリアス (*SelfSignedCert*) を検索します。

    ```bash
    ./keytool --list --keystore ../lib/security/cacerts | grep self
    ```

    インポートしたプロキシ CA 証明書が表示されます。

#### Linux 上のログ コレクターに syslog メッセージを送信する IP アドレスを制限する

Docker イメージをセキュリティで保護し、syslog メッセージをログ コレクターに送信できる IP アドレスが 1 つだけであることを確認するには、ホスト マシンに IP テーブル ルールを作成して、入力トラフィックを許可し、TCP/601 や UDP/514 などの特定のポート経由のトラフィックをドロップします。

次のコマンドは、ホスト コンピューターに追加できる IP テーブル ルールを作成する方法の例を示しています。 このテーブル ルールを使用すると、IP アドレス `1.2.3.4` は TCP ポート 601 経由でログ コレクター コンテナーに接続し、他の IP アドレスから送信される他のすべての接続を同じポート経由で削除できます。

```bash
iptables -I DOCKER-USER \! --src 1.2.3.4 -m tcp -p tcp --dport 601 -j DROP
```

#### 新しい構成で実行するようにログ コレクターを設定する

これでコンテナーの準備ができました。

ログ コレクターの作成中に使用した API トークンを使用して、 `collector_config` コマンドを実行します。 以下に例を示します。

[Image: [ログ コレクターの作成] ダイアログのスクリーンショット。]

コマンドを実行するときは、次のような独自の API トークンを指定します。 `collector_config abcd1234abcd1234abcd1234abcd1234 ${CONSOLE} ${COLLECTOR}`

以下に例を示します。

[Image: 構成の更新例のスクリーンショット。]

ログ コレクターは、Defender for Cloud Appsと通信できるようになりました。 Defender for Cloud Appsにデータを送信すると、ログ コレクターの状態が **[正常]** から **[接続済み**] に変わります。 以下に例を示します。

[Image: データのアップロード後にログ コレクターの状態が [正常] から [接続済み] に変わるスクリーンショット。]

注:

たとえば、ログ コレクターの構成を更新する必要がある場合、データ ソースを追加または削除するには、通常、コンテナーを**削除**し、「新しい構成で実行するようにログ コレクターを設定する」を使用して、プロキシの背後にあるログ コレクターを設定する手順を繰り返す必要があります。

コンテナを削除して再作成しないように、Defender for Cloud Appsで生成された新しいAPIトークンで*collector\_config*ツールを再実行できます。

#### Java KeyStore パスワードを変更する

ログ コレクターによって使用される Java KeyStore パスワードを変更するには、次の手順を実行します。

1. Java KeyStore サーバーを停止します。
2. コンテナー内で bash シェルを開き、 *appdata/conf* フォルダーに移動します。
3. サーバーの KeyStore パスワードを変更するには、次を実行します。

    ```bash
    keytool -storepasswd -new newStorePassword -keystore server.keystore
    -storepass changeit
    ```

    既定のサーバー パスワードは `changeit`。
4. 証明書のパスワードを変更するには、次を実行します。

    ```bash
    keytool -keypasswd -alias server -keypass changeit -new newKeyPassword -keystore server.keystore -storepass newStorePassword
    ```

    既定のサーバー エイリアスは *サーバー*です。
5. テキスト エディターで、 *server-install\conf\server\secured-installed.properties ファイルを* 開きます。 次のコード行を追加し、変更を保存します。

    1. サーバーの新しい Java KeyStore パスワードを指定します。 `server.keystore.password=newStorePassword`
    2. サーバーの新しい証明書パスワードを指定します。 `server.key.password=newKeyPassword`
6. サーバーを起動します。

### Linux 上の別のデータ パーティションにログ コレクターを移動する

多くの企業では、データを別のパーティションに移動する必要があります。 この手順では、Defender for Cloud Apps Docker ログ コレクター イメージを Linux ホスト上のデータ パーティションに移動する方法について説明します。

この手順では、 *データストア* と呼ばれるパーティションへのデータの移動について説明し、パーティションを既にマウントしていることを前提としています。 以下に例を示します。

[Image: ログ コレクター データ用にマウントされたデータストア パーティションを示す Linux ディスク パーティションのスクリーンショット。]

Linux ホストに新しいパーティションを追加して構成することは、このガイドの範囲外です。

**ログ コレクターを別のパーティションに移動するには**:

1. Docker サービスを停止します。 実行:

    ```bash
    service docker stop
    ```
2. ログ コレクター データを新しいパーティションに移動します。 実行:

    ```bash
    mv /var/lib/docker /datastore/docker
    ```
3. 古い Docker ストレージ ディレクトリ (*/var/lib/docker*) を削除し、新しいディレクトリ (*/データストア/docker*) へのシンボリック リンクを作成します。 実行:

    ```bash
    rm -rf /var/lib/docker && ln -s /datastore/docker /var/lib/
    ```
4. Docker サービスを開始します。 実行:

    ```bash
    service docker start
    ```
5. 必要に応じて、アクティブな Docker コンテナーを一覧表示して、ログ コレクター コンテナーが実行されていることを確認します。 実行:

    ```bash
    docker ps
    ```

### Linux 上のログ コレクター ディスクの使用状況を調べる

この手順では、ログ コレクターのディスクの使用状況と場所を確認する方法について説明します。

1. ログ コレクター データが格納されているディレクトリへのパスを特定します。 実行:

    ```bash
    docker inspect <collector_name> | grep WorkDir
    ```

    以下に例を示します。

    [Image: ログ コレクター ディレクトリを識別する方法のスクリーンショット。]
2. "/work" サフィックスなしで識別されたパスを使用して、ログ コレクターのディスク上のサイズを取得します。 実行:

    ```bash
    du -sh /var/lib/docker/overlay2/<log_collector_id>/
    ```

    [Image: ディスク上のログ コレクター のディレクトリ サイズを示す du コマンド出力のスクリーンショット。]

    注:

    ディスク上のサイズのみを把握する必要がある場合は、代わりに次のコマンドを使用できます。 `docker ps -s`

### アクセス可能なホストにログ コレクターを移動する

規制された環境では、ログ コレクター イメージがホストされている Docker Hubs へのアクセスがブロックされる可能性があります。 これにより、Defender for Cloud Appsがログ コレクターからデータをインポートできなくなり、アクセス可能なホストへのログ コレクター イメージの移動を解決できます。

この手順では、Docker Hubにアクセスできるコンピューターを使用してログ コレクター イメージをダウンロードし、移行先ホストにインポートする方法について説明します。

ダウンロードしたイメージは、プライベート リポジトリまたはホストに直接インポートできます。 この手順では、ログ コレクター イメージを Windows コンピューターにダウンロードし、WinSCP を使用してログ コレクターを宛先ホストに移動する方法について説明します。

#### 前提条件

開始する前に、次の前提条件が満たされていることを確認します。

1. ホストに Docker がインストールされていることを確認します。 たとえば、次のいずれかのダウンロードを使用します。

    - https://download.docker.com/linux/ubuntu
    - https://download.docker.com/linux/centos/
2. ダウンロード後、Docker の [オフライン インストール ガイド](https://docs.docker.com/engine/install/binaries/) を使用してオペレーティング システムをインストールします。

    ログ コレクター イメージをエクスポートし、そのイメージを宛先ホストにインポートして、オフライン転送ワークフローを開始します。

#### Docker Hubからログ コレクター イメージをエクスポートする

ログ コレクター イメージをエクスポートするには、オペレーティング システムに応じて、Linux でイメージをエクスポートするか、Windowsでイメージをエクスポートします。

##### Linux でイメージをエクスポートする

Linux マシンからログ コレクター イメージをエクスポートするには、次の手順に従います。

1. Docker Hubにアクセスできる Linux コンピューターで、次のコマンドを実行して Docker をインストールし、ログ コレクター イメージをダウンロードします。

    ```bash
    curl -o /tmp/MCASInstallDocker.sh https://discoveryresources-cdn-prod.cloudappsecurity.com/prod1/public-files/MCASInstallDocker.sh && chmod +x /tmp/MCASInstallDocker.sh; /tmp/MCASInstallDocker.sh 
    ```
2. ログ コレクター イメージをエクスポートします。 実行:

    ```bash
    docker save --output /tmp/mcasLC.targ mcr.microsoft.com/mcas/logcollector
    chmod +r /tmp/mcasLC.tar
    ```

    重要

    **STDOUT** の代わりに*出力*パラメーターを使用してファイルに書き込みます。
3. WinSCP を使用して、 `C:\mcasLogCollector\` の下の Windows コンピューターにログ コレクター イメージをダウンロードします。 以下に例を示します。

    [Image: Windows コンピューターにログ コレクターをダウンロードするスクリーンショット。]

##### Windows でイメージをエクスポートする

Windows コンピューターからログ コレクター イメージをエクスポートするには、次の手順に従います。

1. Docker HubにアクセスできるWindows 10 コンピューターに、[Docker Desktop](https://docs.docker.com/docker-for-windows/install/) をインストールします。
2. ログ コレクター イメージをダウンロードします。 実行:

    ```cmd
    docker login -u caslogcollector -p C0llector3nthusiast
    docker pull mcr.microsoft.com/mcas/logcollector
    ```
3. ログ コレクター イメージをエクスポートします。 実行:

    ```cmd
    docker save --output C:\mcasLogCollector\mcasLC.targ mcr.microsoft.com/mcas/logcollector
    ```

    重要

    **STDOUT** の代わりに*出力*パラメーターを使用してファイルに書き込みます。

#### ログ コレクター イメージをインポートして宛先ホストに読み込む

この手順では、エクスポートしたイメージを宛先ホストに転送する方法について説明します。

1. [ `/tmp/`] で、ログ コレクター イメージを宛先ホストにアップロードします。 以下に例を示します。

    [Image: 宛先ホストにアップロードされているログ コレクターイメージファイルを示す WinSCP 転送ウィンドウのスクリーンショット。]
2. 宛先ホストで、ログ コレクター イメージを Docker イメージ リポジトリにインポートします。 実行:

    ```bash
    docker load --input /tmp/mcasLC.tar
    ```

    以下に例を示します。

    [Image: ログ コレクター イメージがローカル リポジトリに追加されたことを確認する docker load コマンドの出力のスクリーンショット。]
3. 必要に応じて、インポートが正常に完了したことを確認します。 実行:

    ```bash
    docker image ls
    ```

    以下に例を示します。

    [Image: ログ コレクターのインポートが成功したことを確認するスクリーンショット。]

    移行先ホストのイメージを使用して [、ログ コレクターの作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker) に進むことができます。

### Linux 上のログ コレクターの Syslog および FTP レシーバーのカスタム ポートを定義する

一部の組織では、Syslog および FTP サービスのカスタム ポートを定義する必要があります。

データ ソースを追加すると、Defender for Cloud Appsログ コレクターは特定のポート番号を使用して、1 つ以上のデータ ソースからのトラフィック ログをリッスンします。

次の表に、受信側の既定のリッスン ポートの一覧を示します。

| 受信側の種類 | ポート |
| --- | --- |
| Syslog | \* UDP/514 - UDP/51x\* TCP/601 - TCP/60x |
| FTP | \* TCP/21 |

カスタム ポートを定義するには、次の手順に従います。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. [ **Cloud Discovery]\(クラウド検出\)** で、[ **自動ログ アップロード**] を選択します。 次に、[ **ログ コレクター** ] タブを選択します。
3. [ **ログ コレクター** ] タブで、ログ コレクターを追加または編集し、データ ソースを更新した後、ダイアログから run コマンドをコピーします。 以下に例を示します。

    [Image: コピーに使用できる生成された実行コマンドを示すログ コレクター ウィザードのスクリーンショット。]

    指定したとおりに使用する場合、ウィザードが提供するコマンドは、ポート 514/udp と 515/udp を使用するようにログ コレクターを構成します。 以下に例を示します。

    ```bash
    (echo <credentials>) | docker run --name LogCollector1 -p 514:514/udp -p 515:515/udp -p 21:21 -p 20000-20099:20000-20099 -e "PUBLICIP='10.0.0.100'" -e "PROXY=" -e "SYSLOG=true" -e "CONSOLE=machine.us2.portal.cloudappsecurity.com" -e "COLLECTOR=LogCollector1" --security-opt apparmor:unconfined --cap-add=SYS_ADMIN --restart unless-stopped -a stdin -i mcr.microsoft.com/mcas/logcollector starter
    ```

    以下に例を示します。

    [Image: ログ コレクター ウィザードからのコマンド実行のスクリーンショット。]
4. ホスト コンピューターでコマンドを使用する前に、カスタム ポートを使用するようにコマンドを変更します。 たとえば、UDP ポート 414 と 415 を使用するようにログ コレクターを構成するには、コマンドを次のように変更します。

    ```bash
    (echo <credentials>) | docker run --name LogCollector1 -p 414:514/udp -p 415:515/udp -p 21:21 -p 20000-20099:20000-20099 -e "PUBLICIP='10.0.0.100'" -e "PROXY=" -e "SYSLOG=true" -e "CONSOLE=machine.us2.portal.cloudappsecurity.com" -e "COLLECTOR=LogCollector1" --security-opt apparmor:unconfined --cap-add=SYS_ADMIN --restart unless-stopped -a stdin -i mcr.microsoft.com/mcas/logcollector starter
    ```

    以下に例を示します。

    [Image: カスタマイズされた実行コマンドのスクリーンショット。]

    注:

    Docker マッピングのみが変更されます。 内部的に割り当てられたポートは変更されず、ホスト上のリッスン ポートを選択できます。

### Linux 上のログ コレクターによって受信されたトラフィックとログ形式を検証する

場合によっては、次のような問題を調査する必要があります。

- **ログ コレクターがデータを受信している**: ログ コレクターがアプライアンスから Syslog メッセージを受信しており、ファイアウォールによってブロックされていないことを検証します。
- **受信したデータが正しいログ形式である**: Defender for Cloud Appsで予想されるログ形式と、アプライアンスによって送信されたログ形式を比較することで、解析エラーのトラブルシューティングに役立つログ形式を検証します。

次の手順を使用して、トラフィックがログ コレクターによって受信されることを確認します。

1. Docker コンテナーをホストしているサーバーにサインインします。
2. ログ コレクターが次のいずれかの方法を使用して Syslog メッセージを受信していることを検証します。

    - ***tcpdump* または同様のコマンドを使用して、ポート 514 のネットワーク トラフィックを分析します**。

        ```bash
        tcpdump -Als0 port 514
        ```

        すべてが正しく構成されている場合は、アプライアンスからのネットワーク トラフィックが表示されます。 以下に例を示します。

        [Image: ポート 514 のアプライアンスからの受信 Syslog トラフィックを示す tcpdump 出力のスクリーンショット。]
    - ***netcat* または同様のコマンドを使用して、ホスト コンピューター上のネットワーク トラフィックを分析**します。

        1. *netcat* と *wget* をインストールします。
        2. Defenderポータルからサンプルログファイルをダウンロードしてください。 必要に応じて、ログ ファイルを解凍します。

            1. Defender ポータルで、**Cloud Apps** の下の **Cloud Discovery**&gt;**Actions**&gt;**Cloud Discovery スナップショット レポートの作成** を選択します。
            2. ログ ファイルをアップロードする **データ ソース** を選択します。
            3. [ **表示して確認** ] を選択し、[ **サンプル ログのダウンロード** ] を右クリックし、[URL アドレス] リンクをコピーします。
            4. [ **閉じる**&gt;**Cancel] を選択します**。
        3. 実行:

            ```bash
            wget <URL_address_to_sample_log>
            ```
        4. `netcat`を実行して、ログ コレクターにデータをストリーミングします。

            ```bash
            cat <path_to_downloaded_sample_log>.log | nc -w 0 localhost <datasource_port>
            ```

        コレクターが正しく構成されている場合、ログ データはメッセージ ファイルに存在し、書き込まれた直後にDefender for Cloud Appsにアップロードされます。
    - **Defender for Cloud Apps Docker コンテナー内の関連ファイルを検査します**。

        1. コンテナーにサインインします。 実行:

            ```bash
            docker exec -it <Container Name> bash
            ```
        2. Syslog メッセージがメッセージ ファイルに書き込まれているかどうかを判断します。 実行:

            ```bash
            cat /var/adallom/syslog/<your_log_collector_port>/messages
            ```

        すべてが正しく構成されている場合は、アプライアンスからのネットワーク トラフィックが表示されます。 以下に例を示します。

        [Image: cat コマンドを使用したトラフィックの分析のスクリーンショット。]

        注:

        このファイルは、サイズが 40 KB に達するまで引き続き に書き込まれます。 以下に例を示します。
3. `/var/adallom/discoverylogsbackup` ディレクトリのDefender for Cloud Appsにアップロードされたログを確認します。 以下に例を示します。

    [Image: 収集された Syslog エントリを示す discoverylogsbackup ディレクトリにアップロードされたログ ファイルのスクリーンショット。]
4. ログ コレクターが受信したログ形式を検証するには、`/var/adallom/discoverylogsbackup`に格納されているメッセージと、Defender for Cloud Apps**ログ コレクターの作成**ウィザードで提供されるサンプル ログ形式を比較します。

#### *メッセージ* ファイルの出力をローカル ファイルに書き込む

独自のサンプル ログを使用するが、アプライアンスにアクセスできない場合は、トラブルシューティングのために特定のデータ ソース ポートからローカル ファイルに受信 Syslog メッセージをキャプチャできます。

以下のコマンドを実行して、特定のデータソースポートに対するコレクタのSyslogメッセージをホスト上のローカルファイルにストリーミングし、ログの取り込みの検証や接続性のトラブルシューティングを行います。

```bash
docker exec CustomerLogCollectorName tail -f -q /var/adallom/syslog/<datasource_port>/messages > /tmp/log.log
```

出力ファイル (`/tmp/log.log`) を、 `/var/adallom/discoverylogsbackup` ディレクトリに格納されているメッセージと比較します。

### ログ コレクターのバージョンを更新する

ログ コレクターを更新する場合:

- **新しいバージョンをインストールする前**に、ログ コレクターを停止し、現在のイメージを削除してください。
- **新しいバージョンをインストールしたら**、 証明書ファイルを更新します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/mail-settings"} -->
## Defender for Cloud Apps のユーザー メール通知を構成する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/mail-settings
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Defender for Cloud Appsで、ブランド名、タイトル、コンテンツのプレースホルダーを含むHTMLテンプレートをアップロードすることで、エンドユーザーのメール通知をカスタマイズできます。 どの通知タイプがこれらのカスタマイズをサポートし、管理者通知とどのように異なるのかを学びましょう。

この記事では、侵害が検出されたときにDefender for Cloud Appsによってユーザーに送信される電子メール通知をカスタマイズする方法について説明します。 会社のロゴ、ポリシー駆動型タイトル、コンテンツ プレースホルダーを含む HTML テンプレートをアップロードすることで、電子メールのデザインをカスタマイズできます。 これらのカスタマイズは、セキュリティ アラート、データ損失防止、ファイル共有レポートなどのエンド ユーザー通知に適用されます。

注:

カスタム電子メール通知設定は、エンド ユーザーに送信された通知にのみ影響し、Defender for Cloud Apps管理者に送信される通知には影響しません。

### 電子メール通知の基本設定を設定する

注:

米国政府機関が顧客に提供するカスタム メール設定は使用できません。

Microsoft Defender for Cloud Appsを使用すると、侵害に関与するエンド ユーザーに送信される電子メール通知をカスタマイズできます。 電子メール通知のパラメーターを設定するには、次の手順に従います。 スパム対策サービスで許可する必要があるMicrosoft Defender for Cloud Appsメール サーバーの IP アドレスについては、「[ネットワーク要件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements)」を参照してください。

1. Microsoft Defender ポータルで、**設定**&gt;**Cloud Apps**&gt;**System**&gt;**Mail 設定を選択します**。

    [Image: Microsoft Defender ポータルの [メール設定] タブのスクリーンショット。]

    **[既定の設定**] オプションは常に**Email送信者 ID** に対して選択され、Defender for Cloud Appsは常に既定の設定を使用して通知を送信します。
2. **Email設計**では、html ファイルを使用して、システムから送信される電子メール メッセージをカスタマイズおよび設計できます。 テンプレートに使用する html ファイルには、次のものが含まれている必要があります。

    - テンプレート内のすべてのテンプレート CSS ファイルをインラインにする必要があります。
    - テンプレートには、編集できないプレースホルダーが 3 つ必要です:

        - **%%logo%%** - [全般] 設定ページにアップロードされた会社のロゴへの URL。
        - **%%title%%** - ポリシーによって設定されたメールのタイトルのプレースホルダー。
        - **%%content%%** - ポリシーによって設定されたエンド ユーザーに含まれるコンテンツのプレースホルダー。
3. [ **テンプレートのアップロード]を** 選択し、作成したファイルを選択します。
4. [**保存**] を選択します。
5. 作成したテンプレートの例を自分自身にメールで送信するには、**テストメールを送信** を選択します。 電子メールは、ポータルへのログインに使用したアカウントに送信されます。 テスト メールに、次の項目が表示され、確認されます。

    - メタデータ フィールド
    - テンプレート
    - メールの件名
    - メール本文のタイトル
    - コンテンツ

### カスタム電子メール テンプレートを使用する通知の種類

次の種類の通知では、カスタム電子メール テンプレートが使用されます。

- アップロードしようとしたファイルをインポートできませんでした。破損している可能性があります。
- セキュリティ通知
- データ損失防止
- ファイル所有権レポート
- アクティビティ ポリシーの一致通知
- アプリの削除通知
- アプリが削除されました
- OAuth アプリが取り消されました
- ファイル共有レポート
- Cloud App Security テストメール [これはテスト目的です]
- お客様に譲渡されたアイテムの所有権

注:

一部の通知の種類は管理者にのみ送信されます。 管理者専用の通知では、カスタム テンプレートの代わりに既定のテンプレートが使用されます。

### 電子メール テンプレートのサンプル

以下のコードはサンプルメールテンプレートです:

```html
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "https://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
  <html>
       <head>
            <meta http-equiv="Content-Type" content="text/html; charset=UTF-8"/>
            <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
          </head>
          <body class="end-user">
          <table border="0" cellpadding="20%" cellspacing="0" width="100%" id="background-table">
            <tr>
              <td align="center">
                <!--[if (gte mso 9)|(IE)]>
                <table width="600" align="center" cellpadding="0" cellspacing="0" border="0">
                  <tr>
                    <td>
                <![endif]-->
                <table bgcolor="#ffffff" align="center" border="0" cellpadding="0" cellspacing="0" style="padding-bottom: 40px;" id="container-table">
                  <tr>
                    <td align="right" id="header-table-cell">
                      <img src="%%logo%%" alt="Microsoft Defender for Cloud Apps" id="org-logo" />
                    </td>
                  </tr>
                  <tr>
                    <td style="padding-top: 58px;" align="center" valign="top">
                      <table width="100%" cellpadding="12">
                        <tr>
                          <td align="center" class="round-title">
                            %%title%%
                          </td>
                        </tr>
                      </table>
                    </td>
                  </tr>
                  <tr>
                    <td style="padding: 0 40px 79px 40px;" class="content-table-cell" align="left" valign="top">
                        %%content%%
                    </td>
                  </tr>
                  <tr>
                    <td class="last-row"></td>
                  </tr>
                </table>
                <!--[if (gte mso 9)|(IE)]>
                </td>
                </tr>
                </table>
                  <![endif]-->
              </td>
              </tr>
          </table>
            </body>
          </html>
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/manage-admins"} -->
## Microsoft Defender で SaaS セキュリティの管理者アクセスを構成する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins
- Service: defender-for-cloud-apps
- Article date: 2026-11-08
- Summary: Microsoft DefenderでSaaSセキュリティのためにロールベースの管理者アクセスを設定し、Microsoft Entra IDやMicrosoft 365の役割が権限にどのように影響するかを理解しましょう。

Microsoft DefenderのSaaSセキュリティ機能は、ロールベースのアクセス制御をサポートしています。 この記事では、管理者の Microsoft Defender for Cloud Apps へのアクセス権を設定する手順について説明します。 管理者ロールの割り当ての詳細については、[Microsoft Entra ID](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference)と [Microsoft 365](https://learn.microsoft.com/ja-jp/microsoft-365/admin/add-users/assign-admin-roles) の記事を参照してください。

### Microsoft Defender の SaaS セキュリティにアクセスできる Microsoft 365 および Microsoft Entra のロール

注:

- Microsoft 365 ロールとMicrosoft Entraロールは、[**管理者アクセスの管理**] ページDefender for Cloud Apps一覧に表示されません。 Microsoft 365 またはMicrosoft Entra IDでロールを割り当てるには、そのサービスに関連する RBAC 設定に移動します。
- Defender for Cloud Appsでは、Microsoft Entra IDを使用して、ユーザーの[ディレクトリ レベルの非アクティブ タイムアウト設定を決定します](https://learn.microsoft.com/ja-jp/azure/azure-portal/set-preferences#change-the-directory-timeout-setting-admin)。 ユーザーが非アクティブ時にサインアウトされないようにMicrosoft Entra IDで構成されている場合は、Defender for Cloud Appsでも同じ設定が適用されます。
- Defender for Cloud Apps Information Protection有効化には、アプリケーション管理者やクラウド アプリケーション管理者などのMicrosoft Entra 管理 ID が必要です。 詳細については、「[組み込みロールのMicrosoft Entra](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)」と「[Microsoft 365 環境を保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-office-365)する」を参照してください。

注:

Microsoft Defender完全に統合された ID プラットフォームに移行するにつれて、一部のDefender for Cloud Apps データ パイプラインは分離されたままです。 DEFENDER FOR CLOUD APPS RBAC スコーピングでは、[ID インベントリ](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory)とまだ統合されていない個別のデータ パイプラインが使用されます。 ID インベントリで定義された相関関係は、Defender for Cloud Apps のスコープ設定には影響しません。 影響を受ける機能の完全な一覧については、「 [ID インベントリ統合を有効にする」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/general-setup#enable-identity-inventory-integration)参照してください。

デフォルトでは、以下のMicrosoft 365および[Microsoft Entra ID](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference)管理者ロールはMicrosoft DefenderのSaaSセキュリティ機能にアクセスできます:

| ロール名 | 説明 |
| --- | --- |
| **セキュリティ管理者** | **フル アクセス**権を持つ管理者は、Defender for Cloud Appsで完全なアクセス許可を持ちます。 管理者の追加、ポリシーと設定の追加、ログのアップロード、ガバナンス アクションの実行、SIEM エージェントへのアクセスと管理を行うことができます。 |
| **Cloud App Security 管理者** | Defender for Cloud Appsでのフル アクセスとアクセス許可を許可します。 このロールは、Microsoft Entra ID グローバル管理者 ロールなど、Defender for Cloud Appsに対する完全なアクセス許可**を**付与します。 ただし、このロールのスコープはDefender for Cloud Appsであり、他の Microsoft セキュリティ製品間で完全なアクセス許可を付与することはありません。 |
| **コンプライアンス管理者** | 読み取り専用アクセス許可があり、アラートを管理できる。 クラウド プラットフォームのセキュリティに関する推奨事項にアクセスできません。 ファイル ポリシーを作成および変更したり、ファイル ガバナンス アクションを許可したり、データ管理のすべての組み込みレポートを表示したりできます。 |
| **コンプライアンスデータ管理者** | 読み取り専用のアクセス許可を持ち、ファイル ポリシーの作成と変更、ファイル ガバナンス アクションの許可、すべての検出レポートの表示を行うことができます。 クラウド プラットフォームのセキュリティに関する推奨事項にアクセスできません。 |
| **セキュリティオペレーター** | 読み取り専用アクセス許可があり、アラートを管理できる。 これらの管理者は、次の操作を実行できないように制限されます。 <br>- ポリシーの作成、または既存のポリシーの編集と変更<br>- すべてのガバナンス操作の実行<br>- 検出ログのアップロード<br>- Microsoft 以外のアプリの禁止または承認<br>- IP アドレス範囲設定ページへのアクセスと表示<br>- システム設定ページへのアクセスと表示<br>- 検出設定へのアクセスと表示<br>- [アプリ コネクタ] ページへのアクセスと表示<br>- ガバナンス ログへのアクセスと表示<br>- [スナップショット レポートの管理] ページへのアクセスと表示 |
| **セキュリティ閲覧者** | 読み取り専用のアクセス許可を持ち、API アクセス トークンを作成できます。 これらの管理者は、次の操作を実行できないように制限されます。 <br>ポリシーの作成、または既存のポリシーの編集と変更- すべてのガバナンス操作の実行<br>- 検出ログのアップロード<br>- Microsoft 以外のアプリの禁止または承認<br>- IP アドレス範囲設定ページへのアクセスと表示<br>- システム設定ページへのアクセスと表示<br>- 検出設定へのアクセスと表示<br>- [アプリ コネクタ] ページへのアクセスと表示<br>- ガバナンス ログへのアクセスと表示<br>- [スナップショット レポートの管理] ページへのアクセスと表示 |
| **グローバルリーダー** | Defender for Cloud Appsのすべての側面への完全な読み取り専用アクセス権を持っています。 設定を変更したり、アクションを実行したりすることはできません。 |

^\*^Microsoftは権限が最も少ないロールを使うことを推奨しています。 最小権限の役割を使うことで、組織のセキュリティ向上に役立ちます。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

注:

ほぼすべてのアプリ ガバナンス エクスペリエンスは、Microsoft Entra IDロール**によってのみ**制御されます。 唯一の例外は、 [高度なハンティングの OAuthAppInfo テーブルです](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-oauthappinfo-table)。 [Defender for Cloud Appsの統一RBAC権限は](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles#map-microsoft-defender-for-cloud-apps-permissions-to-the-microsoft-defender-xdr-unified-rbac-permissions-preview)、この特定のテーブル内のアプリガバナンスデータへのアクセスを許可します。

Defender XDRの[統合アラートとインシデント エクスペリエンス](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)では、アプリ ガバナンス データへのアクセスはMicrosoft Entra ID**によってのみ制御されます**。

アプリ ガバナンスのアクセス許可の詳細については、「 [アプリ ガバナンス ロール](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-get-started#roles)」を参照してください。

#### ロールと権限

| アクセス許可 | グローバル管理者 | セキュリティ管理者 | コンプライアンス管理者 | コンプライアンスデータ管理 | セキュリティオペレーター | セキュリティReader | グローバルReader | PBI 管理者 | クラウド アプリセキュリティ管理者 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| アラートを読み取る | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| アラートの管理 | ✔ | ✔ | ✔ | ✔ | ✔ |  |  | ✔ | ✔ |
| OAuth アプリケーションの読み取り | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| OAuth アプリケーション アクションを実行する | ✔ | ✔ |  |  |  |  |  | ✔ | ✔ |
| 検出されたアプリ、クラウド アプリ カタログ、およびその他のクラウド検出データにアクセスする | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |  | ✔ |
| API コネクタを構成する | ✔ | ✔ |  |  | ✔ |  |  |  | ✔ |
| クラウド検出アクションを実行する | ✔ | ✔ |  |  |  |  |  |  | ✔ |
| ファイル データとファイル ポリシーにアクセスする | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| ファイル アクションを実行する | ✔ | ✔ |  |  |  |  |  | ✔ | ✔ |
| アクセス ガバナンス ログ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| ガバナンス ログ アクションを実行する | ✔ | ✔ |  |  |  |  |  | ✔ | ✔ |
| スコープ付き検出ガバナンス ログにアクセスする | ✔ | ✔ |  |  |  |  |  |  | ✔ |
| ポリシーを読む | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| すべてのポリシー アクションを実行する | ✔ | ✔ |  |  |  |  |  | ✔ | ✔ |
| ファイル ポリシーアクションを実行する | ✔ | ✔ | ✔ | ✔ |  |  |  |  | ✔ |
| OAuth ポリシー アクションを実行する | ✔ | ✔ |  |  |  |  |  | ✔ | ✔ |
| 管理者アクセスの管理を表示する | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |  | ✔ |
| 管理者とアクティビティのプライバシーを管理する | ✔ | ✔ |  |  |  |  |  |  | ✔ |

### Defender for Cloud Apps の組み込み管理者ロール

Microsoft Defender ポータルの [**アクセス許可] &gt; [Cloud Apps &gt; ロール**] 領域で、次の特定の管理者ロールを構成できます。

| ロール名 | 説明 |
| --- | --- |
| **グローバル管理者** | Microsoft Entra グローバル管理者ロールに似た**フル アクセス**権を持っていますが、Defender for Cloud Appsに対してのみアクセスできます。 |
| **コンプライアンス管理者** | Microsoft Entraコンプライアンス管理者ロールと同じアクセス許可を付与しますが、Defender for Cloud Appsに対してのみ許可します。 |
| **セキュリティ閲覧者** | Microsoft Entra セキュリティ閲覧者ロールと同じアクセス許可を付与しますが、Defender for Cloud Appsに対してのみ許可します。 |
| **セキュリティオペレーター** | Microsoft Entra Security オペレーター ロールと同じアクセス許可を付与しますが、Defender for Cloud Appsに対してのみ許可します。 |
| **アプリ/インスタンス管理者** | 選択したアプリの特定のアプリまたはインスタンスのみを扱うDefender for Cloud Apps内のすべてのデータに対する完全または読み取り専用のアクセス許可を持ちます。 たとえば、Box European インスタンスに対してユーザー管理者アクセス許可を付与します。 管理者は、ファイル、アクティビティ、ポリシー、動作、アラートなど、Box European インスタンスに関連するデータのみを表示します。 <br>- [アクティビティ] ページ - 特定のアプリに関するアクティビティのみ<br>- Alerts/Behaviors - 特定のアプリにのみ関連します。 場合によっては、データが特定のアプリと関連付けられている場合に、別のアプリに関連するアラート/動作データ。 別のアプリに関連するアラート データの可視性は制限されており、詳細についてはドリルダウンするアクセス権がありません<br>- ポリシー - すべてのポリシーを表示でき、完全なアクセス許可が割り当てられている場合は、アプリ/インスタンスのみを扱うポリシーのみを編集または作成できます<br>- [アカウント] ページ - 特定のアプリ/インスタンスのアカウントのみ<br>- アプリのアクセス許可 - 特定のアプリ/インスタンスに対するアクセス許可のみ<br>- Files ページ - 特定のアプリ/インスタンスからのファイルのみ<br>- 条件付きアクセス アプリの制御 - アクセス許可なし<br>- クラウド検出アクティビティ - 権限なし<br>- セキュリティ拡張機能 - ユーザーアクセス許可を持つ API トークンのアクセス許可のみ<br>- ガバナンス アクション - 特定のアプリ/インスタンスに対してのみ<br>- クラウド プラットフォームのセキュリティに関する推奨事項 - アクセス許可なし<br>- IP 範囲 - アクセス許可なし |
| **ユーザーグループ管理者** | 割り当てられた特定のグループのみを扱うDefender for Cloud Apps内のすべてのデータに対する完全または読み取り専用のアクセス許可を持ちます。 たとえば、グループ "Germany - all users" にユーザー管理者のアクセス許可を割り当てた場合、管理者はそのユーザー グループに対してのみDefender for Cloud Appsで情報を表示および編集できます。 ユーザー グループ管理者は、次のアクセス権を持っています。 <br>- [アクティビティ] ページ - グループ内のユーザーに関するアクティビティのみ<br>- [アラート] - グループ内のユーザーに関連するアラートのみ。 場合によっては、データがグループ内のユーザーと関連付けられている場合は、別のユーザーに関連するアラート データが発生します。 別のユーザーに関連するアラート データの可視性は限られており、詳細についてはドリルダウンするアクセス権がありません。<br>- ポリシー - すべてのポリシーを表示でき、割り当てられた完全なアクセス許可がある場合は、グループ内のユーザーのみを扱うポリシーのみを編集または作成できます<br>- [アカウント] ページ - グループ内の特定のユーザーのアカウントのみ<br>- アプリのアクセス許可 – アクセス許可なし<br>- Files ページ – 権限がありません<br>- 条件付きアクセス アプリの制御 - アクセス許可なし<br>- クラウド検出アクティビティ - 権限なし<br>- セキュリティ拡張機能 - グループ内のユーザーに対する API トークンのアクセス許可のみ<br>- ガバナンス アクション - グループ内の特定のユーザーに対してのみ<br>- クラウド プラットフォームのセキュリティに関する推奨事項 - アクセス許可なし<br>- IP 範囲 - アクセス許可なし<br><br>**注**： <br>- ユーザー グループ管理者にグループを割り当てるには、まず接続されているアプリから [ユーザー グループをインポート](https://learn.microsoft.com/ja-jp/defender-cloud-apps/user-groups) する必要があります。<br>- ユーザー グループ管理者のアクセス許可は、インポートされたMicrosoft Entra グループにのみ割り当てることができます。 |
| **Cloud Discovery グローバル管理者** | すべてのクラウド検出設定とデータを表示および編集するためのアクセス許可を持ちます。 グローバル検出管理者は、次のアクセス権を持っています。 <br>- 設定: システム設定 - 表示のみ。Cloud Discovery の設定 - すべてを表示および編集します (匿名化のアクセス許可は、ロールの割り当て中に許可されたかどうかによって異なります)<br>- クラウド検出アクティビティ - 完全なアクセス許可<br>- アラート - 関連するクラウド検出レポートに関連するアラートのみを表示および管理する<br>- ポリシー - すべてのポリシーを表示でき、クラウド検出ポリシーのみを編集または作成できます<br>- [アクティビティ] ページ - アクセス許可なし<br>- [アカウント] ページ - アクセス許可なし<br>- アプリのアクセス許可 – アクセス許可なし<br>- Files ページ – 権限がありません<br>- 条件付きアクセス アプリの制御 - アクセス許可なし<br>- セキュリティ拡張機能 - 独自の API トークンの作成と削除<br>- ガバナンス アクション - Cloud Discovery 関連のアクションのみ<br>- クラウド プラットフォームのセキュリティに関する推奨事項 - アクセス許可なし<br>- IP 範囲 - アクセス許可なし |
| **クラウドディスカバリーレポート管理者** | - 設定: システム設定 - 表示のみ。クラウド検出設定 - すべて表示 (匿名化のアクセス許可は、ロールの割り当て中に許可されたかどうかによって異なります)<br>- クラウド検出アクティビティ - 読み取り権限のみ<br>- アラート – 関連するクラウド検出レポートに関連するアラートのみを表示する<br>- ポリシー - すべてのポリシーを表示でき、アプリケーション (タグ付け、承認、承認なし) を管理することなく、クラウド検出ポリシーのみを作成できます<br>- [アクティビティ] ページ - アクセス許可なし<br>- [アカウント] ページ - アクセス許可なし<br>- アプリのアクセス許可 – アクセス許可なし<br>- Files ページ – 権限がありません<br>- 条件付きアクセス アプリの制御 - アクセス許可なし<br>- セキュリティ拡張機能 - 独自の API トークンの作成と削除<br>- ガバナンス アクション – 関連するクラウド検出レポートに関連するアクションのみを表示する<br>- クラウド プラットフォームのセキュリティに関する推奨事項 - アクセス許可なし<br>- IP 範囲 - アクセス許可なし |

注:

**アプリ/インスタンス管理者**、**ユーザーグループ管理者**、**Cloud Discoveryグローバル管理者**、**Cloud Discoveryレポート管理者**の役割割り当ては、プラットフォーム統合の一環として新規構成では利用できなくなりました。 既存の構成は影響を受けず、引き続きサポートされています。 もし組織がこれらの機能を必要とする場合は、Microsoft サポートにお問い合わせください。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 最小権限の役割を使うことで、組織のセキュリティ向上に役立ちます。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

組み込みのDefender for Cloud Apps管理者ロールは、Defender for Cloud Appsへのアクセス許可のみを提供します。

### 管理者のアクセス許可を上書きする

Microsoft Entra IDやMicrosoft 365からユーザーの権限を上書きできます。 そのためには、ユーザーを手動でDefender for Cloud Appsに追加し、新しい権限を割り当ててください。

例えば、StephanieはMicrosoft Entra IDのセキュリティ閲覧者です。 Defender for Cloud Appsで**彼女にフルアクセス**を与えるには、手動で追加して**フルアクセス**を割り当ててください。 新しい役割は彼女の既存の権限を上書きします。

すでにフルアクセス権を持つMicrosoft Entraの役割(グローバル管理者、Security administrator、Cloud App Security administrator)は上書きできません。

### 管理者を追加する

Microsoft Entra管理ロールにユーザーを追加することなく、Defender for Cloud Appsに追加の管理者を追加できます。

#### 前提条件

- **管理者アクセス管理**ページにアクセスするには、以下のいずれかのグループに所属している必要があります: グローバル管理者、セキュリティ管理者、コンプライアンス管理者、コンプライアンス データ管理者、セキュリティ オペレーター、セキュリティ閲覧者、またはグローバル閲覧者。
- **[管理者アクセスの管理**] ページを編集し、他のユーザーにDefender for Cloud Appsへのアクセス権を付与するには、少なくともセキュリティ管理者ロールが必要です。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 最小権限の役割を使うことで、組織のセキュリティ向上に役立ちます。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

追加の管理者を追加するには、次の手順を実行します。

1. Microsoft Defender ポータルの左側のメニューで、[**アクセス許可**] を選択します。
2. **Cloud Apps** で、**ロール** を選択します。

    [Image: アクセス許可メニュー。]
3. [**+ ユーザーの追加]** を選択して、Defender for Cloud Appsへのアクセス権を持つ管理者を追加します。 組織内のユーザーのメール アドレスを入力してください。

    注:

    Defender for Cloud Appsの管理者として外部のマネージドセキュリティサービスプロバイダー(MSSP)を追加したい場合は、まずMSSPをゲストとして組織に招待してください。

    [Image: Defender for Cloud Appsで追加管理者を追加するための「追加ユーザー」ダイアログのスクリーンショットです。]
4. 次に、ドロップダウンを選択して、管理者が持つロールの種類を設定します。 **[App/Instance admin]\(アプリ/インスタンス管理者**\) を選択した場合は、管理者がアクセス許可を持つアプリとインスタンスを選択します。

    注:

    制限付きページへのアクセスまたは制限付きアクションの実行を試みるアクセス制限付き管理者は、ページにアクセスしたりアクションを実行したりするためのアクセス許可がないことを示すエラーを受け取ります。
5. [ **管理者の追加] を選択します**。

### 外部管理者を招待する

Defender for Cloud Appsを使用すると、外部管理者 (MSSP) をorganizationの (MSSP 顧客) Defender for Cloud Apps サービスの管理者として招待できます。 MSSP を追加するには、MSSP テナントで Defender for Cloud Apps が有効になっていることを確認してから、MSSP 顧客の Azure portal で [Microsoft Entra B2B Collaboration ユーザー](https://learn.microsoft.com/ja-jp/azure/active-directory/external-identities/add-users-administrator)として MSSP を追加します。 追加すると、MSSP を管理者として構成し、Defender for Cloud Appsで使用可能なすべてのロールを割り当てることができます。

#### MSSP カスタマーの Defender for Cloud Apps サービスに MSSP を追加するには

複数の MSSP を MSSP の顧客向け Defender for Cloud Apps サービスに追加するには、以下の手順を実行します。

1. 「organization外のユーザーをディレクトリに追加する」の手順を使用して、MSSP を MSSP 顧客ディレクトリの[organizationの外部のユーザーとして追加します](https://learn.microsoft.com/ja-jp/azure/active-directory/external-identities/add-users-administrator#add-guest-users-to-the-directory)。
2. Add additional admins の手順に従って、MSSP 顧客の Defender for Cloud Apps に MSSP を追加し、管理者ロールを割り当てます。 MSSP 顧客ディレクトリにゲストとして追加するときに使用されるのと同じ外部メール アドレスを指定します。

#### MSSP による MSSP 顧客の Defender for Cloud Apps サービスへのアクセス

既定では、マネージド セキュリティ サービス プロバイダー (MSP) は、次の URL を使用してDefender for Cloud Apps テナントにアクセスします: `https://security.microsoft.com`。

ただし、MSSP は、次の形式でテナント固有の URL を使用して MSSP カスタマー Microsoft Defender ポータルにアクセスする必要があります: `https://security.microsoft.com/?tid=<tenant_id>`。

MSSP カスタマー ポータルのテナント ID を取得し、テナント固有の URL にアクセスするには、次の手順を実行します。

1. MSSP として、資格情報を使用してMicrosoft Entra IDにサインインします。
2. ディレクトリを MSSP 顧客のテナントに切り替えます。
3. **Microsoft Entra ID**&gt;**プロパティ** を選択します。 MSSP 顧客テナント ID は、[ **テナント ID** ] フィールドにあります。
4. 次の URL の `<tenant_id>` 値を置き換えて、MSSP カスタマー ポータルにアクセスします: `https://security.microsoft.com/?tid=<tenant_id>`。

### 管理 アクティビティの監査

Defender for Cloud Appsでは、管理者サインイン アクティビティのログと、調査の一環として実行された特定のユーザーまたはアラートのビューの監査をエクスポートできます。

ログをエクスポートするには、次の手順を実行します。

1. Microsoft Defender ポータルの左側のメニューで、[**アクセス許可**] を選択します。
2. **Cloud Apps** で、**ロール** を選択します。
3. [**管理ロール**] ページの右上隅にある [**管理者アクティビティのエクスポート**] を選択します。
4. 必要な時間範囲を指定します。
5. [**エクスポート**] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/manage-app-permissions"} -->
## OAuth アプリを管理する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-app-permissions
- Service: defender-for-cloud-apps
- Article date: 2026-11-16
- Summary: サードパーティの OAuth アプリのアクセス許可を確認し、Microsoft 365、Google Workspace、Salesforce で許可、禁止、監視するアプリを決定します。

organizationのビジネス ユーザーによってインストールされる可能性のある多くのサードパーティの生産性アプリは、ユーザー情報とデータにアクセスし、Microsoft 365、Google ワークスペース、Salesforce などの他のクラウド アプリでユーザーの代わりにサインインするアクセス許可を要求します。 ユーザーがこれらのアプリをインストールすると、多くの場合、アプリへのアクセス許可の付与など、プロンプトの詳細を詳細に確認せずに [同意] をクリックします。 この権限審査の欠如は、IT部門がアプリケーションのセキュリティリスクと生産性向上の利点を十分に評価できないことによってさらに悪化しています。 サード パーティ製アプリのアクセス許可を受け入れることは、organizationに対する潜在的なセキュリティ リスクであるため、ユーザーの付与するアプリのアクセス許可を監視すると、ユーザーとアプリケーションを保護するために必要な可視性と制御が提供されます。

Microsoft Defender の SaaS セキュリティ機能により、ユーザーがインストールした OAuth アプリケーションが Microsoft 365 データ、Google Workspace データ、Salesforce データにアクセスできるかどうかを確認できます。 Defender は、アプリがどのような権限を持っているか、そしてどのユーザーがこれらのアプリから Microsoft 365、Google Workspace、Salesforce アカウントへのアクセス権を付与したかを教えてくれます。 アプリのアクセス許可は、ユーザーがアクセスできるようにするアプリと禁止するアプリを決定するのに役立ちます。

詳細については、「 [危険な OAuth アプリを調査する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-risky-oauth)」を参照してください。

注:

次のサンプルとスクリーンショットは、アプリ ガバナンスを有効にしていない場合に使用される **OAuth** アプリ ページから取得したものです。

[Microsoft Defenderのプレビュー機能](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/preview)を使用していてアプリガバナンスが有効になっている場合、OAuthアプリ権限管理は**アプリガバナン**スページから利用可能です。

詳細については、「[Microsoft Defender for Cloud Appsのアプリ ガバナンス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-manage-app-governance)」を参照してください。

### 前提条件

Microsoft 365、Google ワークスペース、Salesforce など、サポートされている 1 つ以上のプラットフォームをDefender for Cloud Appsに接続している必要があります。

### [OAuth アプリの操作] ページ

**[OAuth アプリ**] ページには、接続されているアプリのアプリのアクセス許可に関する情報が表示されます。

**OAuth アプリ** ページにアクセスするには:

Microsoft Defender ポータルの [**Cloud Apps**] で [**OAuth アプリ**] を選択します。

[Image: OAuth アプリのページのスクリーンショットで、権限レベル、アプリの状態、コミュニティ使用状況、認可の詳細を含むアプリの権限が表示されます。]

[OAuth アプリ] ページには、アクセス許可が付与された各 OAuth アプリに関する次の情報が表示されます。 Defender for Cloud Apps[*委任された*アクセス許可](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/developer-glossary#permissions)を要求するアプリのみを識別します。

| アイテム | 意味 | 適用対象 |
| --- | --- | --- |
| アプリ クエリ バーの基本アイコン | 基本ビューでクエリに切り替えます。 | Microsoft 365、Google ワークスペース、Salesforce |
| アプリ クエリ バーの [詳細] アイコン | 詳細ビューでクエリに切り替えます。 | Microsoft 365、Google ワークスペース、Salesforce |
| アプリ一覧のすべての詳細アイコンを開くまたは閉じる | 各アプリの詳細を表示します。 |  |
| アプリ一覧のエクスポート アイコン | アプリの一覧、各アプリのユーザー数、アプリに関連付けられているアクセス許可、アクセス許可レベル、アプリの状態、コミュニティの使用レベルを含む CSV ファイルをエクスポートします。 | Microsoft 365、Google ワークスペース、Salesforce |
| アプリ | アプリの名前。 説明、発行元 (Microsoft 365 の場合)、アプリ Web サイト、ID など、詳細情報を表示するには、名前を選択します。 | Microsoft 365、Google ワークスペース、Salesforce |
| 承認者 | アプリのアカウントへのアクセスを承認し、アプリのアクセス許可を付与したユーザーの数。 ユーザーのメールの一覧や、管理者がアプリに以前に同意したかどうかなど、詳細情報を表示する番号を選択します。 | Microsoft 365、Google ワークスペース、Salesforce |
| アクセス許可レベル | アクセス許可レベルのアイコンと、高、中、または低のいずれかを示すテキスト。 そのレベルは、OAuthアプリが接続されたアプリのデータにどれだけアクセスできるかを示しています。 たとえば、Low は、OAuth アプリがユーザーのプロファイルと名前にのみアクセスすることを示している場合があります。 レベルを選択すると、アプリに付与されたアクセス許可、コミュニティの使用、 [ガバナンス ログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)の関連アクティビティなど、詳細情報が表示されます。 | Microsoft 365、Google ワークスペース |
| アプリ状態 | 管理者は、アプリを承認済みまたは禁止としてマークするか、未決定のままにできます。 | Microsoft 365、Google ワークスペース、Salesforce |
| コミュニティ使用 | アプリがすべてのユーザーにどの程度人気があるかを示します (一般的、珍しい、まれ) | Microsoft 365、Google ワークスペース、Salesforce |
| 最後に承認された | ユーザーがこのアプリにアクセス許可を付与した最新の日付。 | Microsoft 365、Salesforce |
| 発行元 | アプリを提供するベンダーの名前。 発行元の検証 - パブリッシャーの検証は、管理者とエンド ユーザーが、アプリケーション開発者がMicrosoft ID プラットフォームと統合することの信頼性を理解するのに役立ちます。 詳細については、「 [Publisher の検証](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/publisher-verification-overview)」を参照してください。 | Microsoft 365 |
| 前回使用 | このアプリがorganization内の誰かによって使用された最新の日付。 | Salesforce |

### アプリを禁止または承認する

アプリを禁止または承認するには、次の手順を実行します。

1. [**アプリ ガバナンス**] ページの **[Google**] タブまたは **[Salesforce**] タブで、アプリを選択して**アプリ ドロワー**を開き、アプリと付与されたアクセス許可に関する詳細情報を表示します。

    - [ **アクセス許可]** を選択して、アプリに付与されたアクセス許可の完全な一覧を表示します。
    - [ **コミュニティの使用**] で、アプリが他の組織でどのように一般的であるかを確認できます。
    - [ **アプリ アクティビティ** ] を選択して、このアプリに関連するアクティビティ ログに一覧表示されているアクティビティを表示します。
2. アプリを禁止するには、テーブルのアプリ行の末尾にある禁止アイコンを選択します。

    [Image: アプリガバナンスページでOAuthアプリを禁止するためのアイコン。]

    - インストールされ、承認されたアプリが禁止されていることをユーザーに伝えるかどうかを選択できます。 通知を使用すると、ユーザーはアプリが無効になり、接続されているアプリにアクセスできないことを知ることができます。 ユーザーに知られたくない場合は、ダイアログで [ **この禁止アプリへのアクセスを許可したユーザーに通知** する] をオフにします。
    - アプリの使用が禁止されることをアプリ ユーザーに知らせることをお勧めします。

    [Image: 禁止されたアプリへのアクセスを許可したユーザーに通知するオプション付きの禁止アプリダイアログのスクリーンショット。]
3. [カスタム通知メッセージの入力] ボックスに、アプリ ユーザーに送信するメッセージを入力します。 [ **アプリの禁止** ] を選択してメールを送信し、接続されているアプリ ユーザーからアプリを禁止します。
4. アプリを承認するには、テーブル内の行の末尾にある承認アイコンを選択します。

    [Image: OAuth アプリを承認済みとしてマークする際に使用される、アプリ行の末尾にある承認アイコンのスクリーンショット。]

    - アイコンが緑色に変わり、接続されているすべてのアプリ ユーザーに対してアプリが承認されます。
    - アプリを承認済みとしてマークしても、エンド ユーザーには影響しません。 緑色の承認済みアイコンは、承認したアプリを特定し、まだレビューしていないアプリと区別するのに役立ちます。

### OAuth アプリのクエリ

OAuth アプリのクエリは **、Basic** ビューまたは **詳細** ビューで実行できます。 1 つまたは複数のドロップダウンから値を選択して、Basic ビューに特定のアプリを表示します。 詳細ビューで、[ **フィルターの選択** ] ドロップダウンを使用して検索を絞り込みます。 選択した値に「等しい」または「等しくない」演算子を追加して、クエリを完成させます。

- [ **フィルターの追加] アイコンを** 選択して、クエリをさらに絞り込むフィルターを追加します。 フィルターが自動的に適用され、アプリの一覧が更新されます。
- フィルターの横にある **[フィルターの削除** ] アイコンを選択して、フィルターを削除します。

### OAuth アプリの監査

DefenderはすべてのOAuth承認活動を監査し、実施された活動の包括的な監視と調査を提供します。 また、特定の OAuth アプリを承認したユーザーの詳細をエクスポートして、ユーザーに関する追加情報を提供することもできます。さらに分析するために使用できます。

ログをエクスポートするには、次の手順を実行します。

1. [**アプリ ガバナンス**] ページの **[Google**] タブまたは **[Salesforce**] タブで、関連するアプリが表示される行の [**承認者] で**、アプリを承認したユーザーの数を示すリンクを選択します。
2. ポップアップで、[エクスポート] を選択 **します**。

    [Image: OAuth アプリ監査データのエクスポートボタン付きの「ユーザーによる承認済み」ポップアップのスクリーンショット。]

### OAuth アプリに関するフィードバックを送信する

もし組織内で悪意のあるOAuthアプリが検出された場合は、Defenderチームにフィードバックを送ってお知らせください。 この機能を使用すると、セキュリティ コミュニティに参加し、OAuth アプリのリスク スコアと分析を強化できます。

1. [**アプリ ガバナンス**] ページの **[Google**] タブまたは **[Salesforce**] タブで、アプリ行の末尾にある 3 つのドットを選択し、[**アプリのレポート**] を選択します。

    [Image: Report app オプションが選択されているアプリの行のコンテキスト メニューのスクリーンショット。]
2. [**このアプリのレポート**] 画面では、アプリを悪意のあるものとして報告するか、アプリの認識方法に関する別の問題Defender for Cloud Apps報告するかを選択できます。 たとえば、**誤った発行元**、**誤ったアクセス許可**、または**その他**を選択できます。 送信したデータは、アプリのリスク スコアやアプリに関するその他の分析を更新するために使用されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/mde-govern"} -->
## Microsoft Defender for Endpointを使用して検出されたアプリを管理する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Defender for Endpoint とのMicrosoft Defender for Cloud Apps統合を使用して、承認されていないアプリをブロックまたは警告することで、検出されたクラウド アプリを管理します。

Microsoft Defender for Cloud Apps[統合Defender for Cloud AppsとMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)は、シームレスなシャドウ IT 可視性と制御ソリューションを提供します。 この統合により、Defender for Cloud Apps管理者は、Defender for Cloud Apps アプリ ガバナンスコントロールをMicrosoft Defender for Endpointのネットワーク保護とネイティブに統合することで、クラウド アプリへのエンド ユーザーのアクセスをブロックできます。 または、管理者は、リスクの高いクラウド アプリにアクセスするときに、ユーザーに警告を表示する優しいアプローチを取ることができます。

Defender for Cloud Appsでは、組み込みの**承認されていない**アプリ タグを使用して、クラウド アプリを使用禁止としてマークし、**Cloud Discovery** ページと **Cloud App Catalog** ページの両方で使用できます。 詳細については、「アプリの [承認または承認解除」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-discovery#sanctioningunsanctioning-an-app)参照してください。 Defender for Endpoint との統合を有効にすると、Defender for Cloud Appsを 1 回クリックするだけで、承認されていないアプリへのアクセスをシームレスにブロックできます。

Defender for Cloud Appsで**承認されていない**とマークされたアプリは、Defender for Endpoint に自動的に同期されます。 具体的には、これらの承認されていないアプリで使用されるドメインはエンドポイント デバイスに伝達され、ネットワーク保護 SLA 内の Microsoft Defender ウイルス対策によってブロックされます。

注:

Defender for Endpoint を使用してアプリをブロックする時間の待機時間は、アプリを Defender for Cloud Apps で承認されていないとマークした時点から、デバイスでアプリがブロックされた時点まで最大 3 時間です。 この遅延は、Defender for Cloud Apps の承認済み/未承認アプリが Defender for Endpoint に同期されるまでに最大 1 時間かかることと、Defender for Endpoint でインジケーターが作成された後、そのアプリをブロックするためのポリシーがデバイスに配信されるまでに最大 2 時間かかることによるものです。

### 前提条件

開始する前に、次の要件を満たしていることを確認してください。

- 次のいずれかのライセンス:

    - Defender for Cloud Apps + エンドポイント
    - Microsoft 365 E5
- Microsoft Defenderウイルス対策。 詳細については、以下を参照してください:

    - [リアルタイム保護が有効](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus)
    - [クラウド配信保護が有効](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)
    - [ネットワーク保護が有効で、ブロック モードに構成されている](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/enable-network-protection)
- 次のいずれかのオペレーティング システムがサポートされています。

    - Windows: Windows バージョン 10 18.09 (RS5) OS ビルド 1776.3、11 以降
    - Android: 最小バージョン 8.0: 詳細については、「[Android でのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/microsoft-defender-endpoint-android#system-requirements)」を参照してください。
    - iOS: 最小バージョン 14.0: 詳細については、「[iOS でのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/microsoft-defender-endpoint-ios#prerequisites)」を参照してください。
    - macOS: 最小バージョン 11: 詳細については、「[macOS のネットワーク保護](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/network-protection-macos)」を参照してください。
    - [Linuxシステム要件](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/microsoft-defender-endpoint-linux): 詳細については、「[Linuxのネットワーク保護](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/network-protection-linux)」を参照してください。
- Microsoft Defender for Endpoint に登録されました。 詳細については、[Defender for Endpoint を使用して Defender for Cloud Apps をオンボードする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration#how-to-integrate-microsoft-defender-for-endpoint-with-defender-for-cloud-apps)を参照してください。
- Defender for Cloud Appsで変更を加える管理者アクセス。 詳細については、「 [管理者アクセスの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins)」を参照してください。

### Defender for Endpoint でクラウド アプリのブロックを有効にする

クラウド アプリのアクセス制御を有効にするには、次の手順に従います。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 **クラウド検出** で、**Microsoft Defender for Endpoint** を選択し、次に **アプリ アクセスを適用する** を選択します。

    [Image: Cloud DiscoveryのEnforce App Access オプションが表示されているMicrosoft Defender for Endpointの設定のスクリーンショットです。]

    注:

    **Enforceアプリのアクセス**設定が有効になるまで最大30分かかることがあります。
2. Microsoft Defender XDR で、**設定**&gt;**エンドポイント**&gt;**高度な機能** に移動し、**カスタム ネットワーク インジケーター** を選択します。 ネットワーク インジケーターの詳細については、「 [IP と URL/ドメインのインジケーターを作成する」を](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/indicator-ip-domain)参照してください。

    カスタム ネットワーク インジケーターを有効にすると、Microsoft Defenderウイルス対策ネットワーク保護機能を利用して、アプリ タグを使用してアプリを手動で[承認または承認解除](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-discovery#sanctioningunsanctioning-an-app)するか、アプリ[検出ポリシーを作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-policies#creating-an-app-discovery-policy)することによって、Defender for Cloud Appsを使用して定義済みの URL セットへのアクセスをブロックできます。

    [Image: Microsoft Defender XDRのカスタムネットワークインジケーター切り替えを含む詳細機能設定ページのスクリーンショットです。]

### ブロックされたアプリにアクセスするときにユーザーを教育 & ブロック ページをカスタマイズする

管理者は、ブロック ページのサポート/ヘルプ URL を構成して埋め込むようになりました。 この構成により、管理者はブロックされたアプリにアクセスするときにユーザーを教育できます。 ユーザーは、使用がブロックされているアプリを一覧表示する会社のページへのカスタム リダイレクト リンクと、ブロック ページで例外をセキュリティで保護するために必要な手順を実行するように求められます。 エンド ユーザーは、ブロック ページの [サポート ページにアクセス] をクリックすると、管理者によって構成されたこの URL にリダイレクトされます。

Defender for Cloud Appsは、組み込みの**承認されていない**アプリ タグを使用して、クラウド アプリを使用禁止としてマークします。 タグは、 **Cloud Discovery** ページと **Cloud App Catalog** ページの両方で使用できます。 Defender for Endpoint との統合を有効にすると、使用がブロックされたアプリについてユーザーをシームレスに教育し、Defender for Cloud Appsを 1 回クリックするだけで例外をセキュリティで保護する手順を実行できます。

**承認されていない**とマークされたアプリは、Defender for Endpoint のカスタム URL インジケーター (通常は数分以内) に自動的に同期されます。 具体的には、ブロックされたアプリで使用されるドメインがエンドポイント デバイスに伝達され、ネットワーク保護 SLA 内の Microsoft Defender ウイルス対策によってメッセージが提供されます。

#### ブロック ページのカスタム リダイレクト URL の設定

次の手順を使用して、会社の Web ページまたは Sharepoint リンクを指すカスタム ヘルプ/サポート URL を構成します。このリンクを使用すると、従業員がアプリケーションへのアクセスをブロックされた理由を教育し、例外をセキュリティで保護する手順の一覧を提供したり、企業アクセス ポリシーを共有してorganizationのリスク受け入れに準拠したりできます。

1. Microsoft Defender ポータルで、**設定**&gt;**クラウド アプリ**&gt;**クラウド検出**&gt;**Microsoft Defender for Endpoint** を選択します。
2. 「**アラート**」ドロップダウンで、「**情報**」を選択します。
3. [ **ユーザーの警告**&gt;**ブロックされたアプリの通知 URL**] に、URL を入力します。 例:

    [Image: ブロックされたアプリのカスタム URL を追加する構成を示すスクリーンショット。]

### 承認されていないアプリ アクセスに関する情報アラートを無効にする (プレビュー)

既定では、ユーザーが承認されていないアプリにアクセスすると、Defender for Cloud Appsによって情報アラートが生成されます。 アラート ノイズを減らし、Microsoft Defender XDRでの SOC フォーカスを向上させるには、[**ブロックされたアプリアクセスのアラートを生成**する] トグルを使用して、これらのアラートをオフにすることができます。

トグルがオフの場合:

- Defender for Cloud Appsは、承認されていないアプリまたはブロックされたアプリ アクセスに関するアラートの生成を停止します。
- 既存のアラートはさかのぼって削除されません。
- その他の Cloud Discovery または Defender アラートは影響を受けません。
- ブロックの適用は引き続き期待どおりに機能します。

情報アラートをオフにするには:

1. Microsoft Defender ポータルで、**セットアップと構成**&gt;**設定**&gt;**Cloud Apps**&gt;**Cloud Discovery**&gt;**Microsoft Defender for Endpoint** を選択します。
2. [ **ブロックされたアプリ アクセスのアラートを生成する** ] トグルを見つけます。
3. トグルをオフにして、ブロックされたアプリ アクセスの情報アラートを無効にします。

### 特定のデバイス グループのアプリをブロックする

特定のデバイス グループの使用をブロックするには、次の手順を実行します。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 次 **に、[クラウド検出**] で [ **アプリ タグ** ] を選択し、[ **スコープ付きプロファイル** ] タブに移動します。
2. [ **プロファイルの追加] を選択します**。 スコーププロファイルは、アプリのブロックまたは解除のために含めるエンティティや除外するエンティティを設定します。
3. 説明的なプロファイル名と説明を指定します。
4. プロファイルを **[含める]** または [ **除外** ] プロファイルにするかどうかを選択します。

    - **含める**: 含まれているエンティティのセットのみが、アクセスの適用の影響を受ける。 たとえば、 *プロファイル myContoso* にはデバイス グループ A と B に **対してインクルード** があります。 *myContoso* プロファイルでアプリ Y をブロックすると、グループ A と B のアプリ アクセスのみがブロックされます。
    - **除外**: 除外された一連のエンティティは、アクセスの適用の影響を受けることはありません。 たとえば、プロファイル *myContoso* にはデバイス グループ A と B に対して**除外**があります。*myContoso* プロファイルでアプリ Y をブロックすると、グループ A と B を除き、organization全体のアプリ アクセスがブロックされます。
5. プロファイルに関連するデバイス グループを選択します。 一覧表示されたデバイス グループは、Microsoft Defender for Endpointからプルされます。 詳細については、「 [デバイス グループの作成](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/machine-groups#create-a-device-group)」を参照してください。
6. [**保存**] を選択します。

    [Image: include または exclude デバイス グループ プロファイルを作成するためのスコープ付きプロファイル タブのスクリーンショット。]

アプリをブロックするには、次の手順を実行します。

1. Microsoft Defender ポータルの [**Cloud Apps**] で、[**Cloud Discovery**] に移動し、[**検出されたアプリ**] タブに移動します。
2. ブロックするアプリを選択します。
3. アプリに承認されていないというタグを **付けます**。

    [Image: 検出されたアプリに承認されていないタグを付けるDefender for Cloud Apps ページのスクリーンショット。]
4. organization内のすべてのデバイスをブロックするには、[**承認されていないタグ]** ダイアログで [保存] を選択**します**。 組織内の特定のデバイス グループをブロックするには、[ **プロファイルの選択] を選択して、グループがブロックされないように含めるか除外**します。 次に、アプリがブロックされるプロファイルを選択し、[保存] を選択 **します**。

    [Image: アプリを承認されていないものとしてタグ付けするときにスコープ付きプロファイルを選択するために使用されるプロファイル選択ダイアログのスクリーンショット。]

    [ **承認されていないタグ]** ダイアログは、テナントが Defender for Endpoint を有効にしてクラウド アプリをブロックしている場合、および管理者が変更を行うアクセス権を持っている場合にのみ表示されます。

注:

- 適用機能は、Defender for Endpoint のカスタム URL インジケーターに基づいています。
- この機能のリリース前にDefender for Cloud Appsによって作成されたインジケーターに対して手動で設定された組織のスコープは、Defender for Cloud Appsによってオーバーライドされます。 アプリブロックに必要な組織のスコーピングは、Defender for Cloud Appsのスコーププロファイルの経験から設定すべきです。
- 承認されていないアプリから選択したスコープ プロファイルを削除するには、承認されていないタグを削除し、必要なスコープ付きプロファイルでアプリにもう一度タグを付けます。
- 関連するタグまたはスコープでマークされると、アプリ ドメインがエンドポイント デバイスに反映されて更新されるまでに最大 2 時間かかることがあります。
- アプリが *[監視対象*] としてタグ付けされている場合、スコープ付きプロファイルを適用するオプションは、組み込みの *Win10 Endpoint Users* データ ソースが過去 30 日間に一貫してデータを受信した場合にのみ表示されます。
- Microsoft Defender for Business(MDB)のデバイスグループは管理方法が異なるため、MDBライセンスを持つ顧客のMDAデバイスグループにはデバイスグループが表示されません。

### 危険なアプリにアクセスするときにユーザーを教育する

管理者は、リスクの高いアプリにアクセスするときにユーザーに警告するオプションがあります。 ユーザーをブロックするのではなく、使用が承認されたアプリを一覧表示する会社のページへのカスタム リダイレクト リンクを提供するメッセージが表示されます。 警告プロンプトには、ユーザーが警告をバイパスしてアプリに進むためのオプションが表示されます。 管理者は、警告メッセージをバイパスするユーザーの数を監視することもできます。

Defender for Cloud Appsは、組み込みの**監視対象**アプリ タグを使用して、クラウド アプリを危険な状態としてマークします。 タグは、 **Cloud Discovery** ページと **Cloud App Catalog** ページの両方で使用できます。 Defender for Endpoint との統合を有効にすると、Defender for Cloud Appsを 1 回クリックするだけで、監視対象アプリへのアクセスをユーザーにシームレスに警告できます。

監視対象としてマーク **された** アプリは、通常数分以内に Defender for Endpoint のカスタム URL インジケーターに自動的に同期されます。 具体的には、監視対象のアプリで使用されるドメインがエンドポイント デバイスに伝達され、ネットワーク保護 SLA 内でウイルス対策Microsoft Defenderによって警告メッセージが表示されます。

#### 警告メッセージのカスタム リダイレクト URL を設定する

次の手順を使用して、会社の Web ページを指すカスタム URL を構成し、従業員が警告を受けた理由を教育し、organizationのリスク受け入れに準拠しているか、organizationによって既に管理されている代替承認済みアプリの一覧を提供できます。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [**Cloud Discovery]\(クラウド検出\)** **で、[Microsoft Defender for Endpoint**] を選択します。
2. [ **通知 URL** ] ボックスに、URL を入力します。

    [Image: Microsoft Defender for Endpointのクラウドディスカバリー設定のスクリーンショットで、監視されているアプリの警告に関する通知URLフィールドが示されています。]

#### ユーザーのバイパス期間の設定

ユーザーは警告メッセージをバイパスできるため、次の手順を使用して、バイパスが有効な期間を構成できます。 期間が経過すると、次回監視対象アプリにアクセスすると、警告メッセージが表示されます。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [**Cloud Discovery]\(クラウド検出\)** **で、[Microsoft Defender for Endpoint**] を選択します。
2. [ **バイパス期間** ] ボックスに、ユーザー バイパスの期間 (時間) を入力します。

    [Image: Microsoft Defender for EndpointのCloud Discovery設定のスクリーンショットで、監視されたアプリの警告に対するバイパス時間フィールドが示されています。]

#### 適用されたアプリ コントロールを監視する

アクセス、ブロック、またはバイパスコントロールが適用されたら、次の手順を使用して、これらのコントロールのアプリの使用パターンを監視できます。

1. Microsoft Defender ポータルの **Cloud Apps** で、**Cloud Discovery** に移動し、[**検出されたアプリ**] タブに移動します。[検出されたアプリ クエリ フィルター](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-app-queries)を使用して、関連する監視対象アプリを検索します。
2. アプリの概要ページで適用されているアプリ コントロールを表示するには、アプリの名前を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/mde-integration"} -->
## Microsoft Defender for Endpointの統合 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、シャドウ IT とリスク管理の可視性を高めるために、Microsoft Defender for EndpointをDefender for Cloud Appsと統合する方法について説明します。

[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/microsoft-defender-endpoint)は、インテリジェントな保護、検出、調査、対応のためのセキュリティ プラットフォームです。 Defender for Endpoint は、エンドポイントをサイバー脅威から保護し、高度な攻撃とデータ侵害を検出し、セキュリティ インシデントを自動化し、セキュリティ体制を改善します。

Microsoft Defender for Cloud AppsとMicrosoft Defender for Endpointの間のすぐに使用できる統合により、クラウド検出が簡素化され、デバイスベースの調査が可能になります。

重要

この記事では、Defender for Endpoint ログからのシャドウ IT 検出機能について説明します。 Defender for Endpoint を使用したシャドウ IT ガバナンス機能の詳細については、「[Microsoft Defender for Endpointを使用して検出されたアプリを管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern)する」を参照してください。

### 前提条件

統合を設定する前に、以下の前提条件を満たしていることを確認してください:

- Microsoft Defender for Cloud Apps ライセンス
- デバイスを[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)にオンボードする必要があります
- 以下のいずれか:

    - Microsoft Defender for Endpoint を Plan 2 と統合する
    - Microsoft Defender for Business (スタンドアロンまたはMicrosoft 365 Business Premiumの一部として)

    詳細については、「 [Microsoft エンドポイント セキュリティ プランの比較](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/defender-endpoint-plan-1-2)」を参照してください。
- 次のいずれかのオペレーティング システムを使用するアプリ:

    - Windows 10 バージョン 1709 (OS ビルド 16299.1085 とKB4493441)
    - Windows 10 バージョン 1803 (OS ビルド 17134.704 とKB4493464)
    - Windows 10 バージョン 1809 (OS ビルド 17763.379 とKB4489899)、またはそれ以降のWindows 10およびWindows 11 バージョン
    - macOS( [Defender for Endpoint バージョン 20.123072.25.0](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-whatsnew) 以上のデバイス上)
- macOS アプリの統合をサポートするには、Microsoft Defender for Endpointでネットワーク保護機能を有効にする必要があります。 ネットワーク保護は TCP 接続のクローズ イベントのみを監査するため、UDP プロトコルは macOS サポートの対象になりません。 詳細については、「[ネットワーク保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)」を参照してください。
- (推奨)Microsoft Defenderウイルス対策を有効にする:

    - **[リアルタイム保護が有効](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus)**
    - **[クラウド配信保護が有効](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)**
    - **[ネットワーク保護が有効で、ブロック モードに構成されている](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/enable-network-protection)**

注:

Microsoft Defenderウイルス対策は検出に強くお勧めしますが、必須ではありません。 Defender ウイルス対策が無効になっている場合、一部の検出データは引き続き使用できます。

### メカニズム

Defender for Cloud Appsは、[アップロードしたログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/create-snapshot-cloud-discovery-reports)を使用するか、自動ログ アップロードを構成して、エンドポイントから[ログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)を収集します。 すぐに使用できる統合により、Defender for Endpoint のエージェントが Windows 上で実行され、ネットワーク トランザクションを監視するときに作成されるログを利用できます。 ネットワーク上の Windows デバイス全体にわたるシャドウ IT の検出には、これらの Defender for Endpoint のネットワーク トランザクション ログを使用します。

この統合は追加のデプロイ作業や、エンドポイントからのトラフィックのルーティングやミラーリングを必要としません。 これは次の機能を提供します:

- **Defender for Cloud Appsに送信されるエンドポイントからのログは、トラフィック アクティビティのユーザーとデバイスの情報を提供**します。 デバイス コンテキストとユーザー名をペアリングすると、ネットワーク全体の全体像が表示され、どのユーザーがどのデバイスからどのアクティビティを実行したかを判断できます。
- **危険なユーザーを特定する場合は、ユーザーがアクセスしたデバイスをチェックして潜在的なリスクを検出します**。 危険なデバイスを特定する場合は、それを使用したすべてのユーザーをチェックして、さらに潜在的なリスクを検出します。
- **トラフィック情報が収集されたら、organizationでの[クラウド アプリの使用について詳しく](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-apps#deep-dive-into-discovered-apps)調べる準備が整**います。 Defender for Cloud Appsは、Defender for Endpoint Network Protection 機能を利用して、クラウド アプリへのエンドポイント デバイス アクセスをブロックします。 検出されたアプリの管理の詳細については、「[Microsoft Defender for Endpointを使用して検出されたアプリを管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern)する」を参照してください。

macOS デバイスと統合しているお客様は、CPU 消費量が急増する可能性があります。

ヒント

Defender for Endpoint を Defender for Cloud Apps と併用する利点を紹介する次の動画をご覧ください: [Defender for Endpoint を使用してシャドウ IT を検出してブロックする](https://www.youtube.com/watch?v=MsHkTOoqSQo) と [企業ネットワークの外部におけるシャドウ IT の検出](https://www.youtube.com/watch?v=f8hbvbY1Hnc)。

### Microsoft Defender for EndpointとDefender for Cloud Appsの統合

Microsoft Defender サービスの中央管理[ポータルである Microsoft Defender ポータル](https://security.microsoft.com)を使用して、統合を構成します。

Defender for Endpoint と Defender for Cloud Appsの統合を有効にするには:

1. Microsoft Defender ポータルのナビゲーション ウィンドウで、**設定**&gt;**Endpoints**&gt;**General**&gt;**Advanced 機能を**選択します。
2. **Microsoft Defender for Cloud Apps**を **[オン]** に切り替えます。
3. **[環境設定の保存]** を選択します。

注:

データがDefender for Cloud Appsに表示されるまでに、統合を有効にしてから最大 2 時間かかります。

[Image: Microsoft Defender for Cloud Apps のトグルが有効になっている Defender for Endpoint の高度な機能の設定ページのスクリーンショット。]

Microsoft Defender for Endpointに送信されるアラートの重大度を構成するには:

1. Microsoft Defender ポータルで、**設定**&gt;**クラウド アプリ**&gt;**クラウド検出**&gt;**Microsoft Defender for Endpoint** を選択します。
2. [ **アラート] で**、アラートのグローバル重大度レベルを選択します。
3. [**保存**] を選択します。

    [Image: Defender for Endpoint のアラート設定が表示されたスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/mde-investigation"} -->
## Microsoft Defender for Endpointによって検出されたアプリを調査する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-investigation
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Microsoft Defender for Cloud Appsを使用して、検出されたデバイス、ネットワーク イベント、アプリの使用状況Microsoft Defender for Endpoint調査する方法について説明します。

Microsoft Defender for Endpoint[とのMicrosoft Defender for Cloud Apps統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)により、シームレスなシャドウ IT 可視性と制御ソリューションが提供されます。 この統合により、Defender for Cloud Apps管理者は検出されたデバイス、ネットワーク イベント、アプリの使用状況を調査できます。 開始する前に、エンドポイント統合のDefenderの構成など、前提条件を満たしていることを確認してください。

### 前提条件

この記事の手順を実行する前に、[Defender for Endpoint と Defender for Cloud Apps の統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)が完了していることを確認してください。

### Defender for Cloud Appsで検出されたデバイスを調査する

Defender for Endpoint とDefender for Cloud Appsを統合した後、クラウド検出ダッシュボードで検出されたデバイス データを調査します。

1. Microsoft Defender ポータルの [**Cloud Apps] で**、[**Cloud Discovery**&gt;**Dashboard**] を選択します。
2. **Cloud Discovery Dashboard**のページ上部で、「**Defender管理エンドポイント**」を選択します。 Defenderマネージド エンドポイント ストリームには、[Defender for Cloud Apps統合の前提条件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration#prerequisites)に記載されているオペレーティング システムからのデータが含まれています。

Cloud Discoveryダッシュボードの上部には、Defender for EndpointとDefender for Cloud Appsの統合設定後に追加された発見済みデバイス数が表示されます。

1. [ **デバイス** ] タブを選択します。
2. 一覧表示されている各デバイスにドリルダウンし、タブを使用して調査データを表示します。 インシデントに関与したデバイス、ユーザー、IP アドレス、アプリ間の相関関係を見つけます。

    - **概要**:

        - **デバイス リスク レベル**: 重大度 (高、中、低、情報) によって示されるように、デバイスのプロファイルがorganization内の他のデバイスに対してどの程度危険であるかを示します。 Defender for Cloud Apps は、高度な分析に基づいて、デバイスごとに Defender for Endpoint のデバイス プロファイルを使用します。 デバイスのベースラインに対して異常なアクティビティが評価され、デバイスのリスク レベルが決定されます。 デバイス リスク レベルを使用して、最初に調査するデバイスを決定します。
        - **トランザクション**: 選択した期間にデバイスで行われたトランザクションの数に関する情報。
        - **トラフィックの合計**: 選択した期間のトラフィックの合計量 (MB 単位) に関する情報。
        - アップロード: 選択した期間にデバイスによってアップロードされたトラフィックの合計量 (MB 単位) に関する情報。
        - **ダウンロード**: 選択した期間にデバイスによってダウンロードされたトラフィックの合計量 (MB 単位) に関する情報。
    - **検出されたアプリ**: デバイスによってアクセスされたすべての検出されたアプリをListsします。
    - **ユーザー履歴**: デバイスにサインインしたすべてのユーザーをListsします。
    - **IP アドレス履歴**: デバイスに割り当てられたすべての IP アドレスをListsします。

他のクラウド検出ソースと同様に、 **Defender で管理されるエンドポイント** レポートからデータをエクスポートして、さらに調査できます。

注:

- Defender for Endpoint は、データを ~4 MB (約 4,000 個のエンドポイント トランザクション) のチャンクでDefender for Cloud Appsに転送します
- 4 MB の制限に 1 時間以内に到達しなかった場合、Defender for Endpoint は過去 1 時間に実行されたすべてのトランザクションを報告します。

#### エンドポイントがネットワーク プロキシの背後にある場合に Defender for Endpoint 経由でアプリを検出する

Defender for Cloud Appsは、ネットワーク プロキシと同じ環境で動作している Defender for Endpoint デバイスから検出されたシャドウ IT ネットワーク イベントを検出できます。 たとえば、Windows 10 エンドポイント デバイスが ZScalar と同じ環境にある場合、**Defender for Cloud Appsは Win10 エンドポイント ユーザー** ストリームを介してシャドウ IT アプリケーションを検出できます。

### Microsoft Defenderでデバイスネットワークイベントを調査する

ネットワークイベントは、Defender for Endpointがキャプチャしたデバイス接続のタイムライン記録で、特定のデバイスでのアプリ関連活動の調査に役立ちます。

注:

ネットワーク イベントは、検出されたアプリを調査するために使用し、不足しているデータのデバッグには使用しないでください。

次の手順を使用して、Microsoft Defender for Endpointでのデバイスのネットワーク アクティビティをより詳細に把握します。

1. Microsoft Defender ポータルの [**Cloud Apps**] で、[**Cloud Discovery**] を選択します。 次に、[ **デバイス** ] タブを選択します。
2. 調査するマシンを選択し、左上の [**Microsoft Defender for Endpointで表示**] を選択します。
3. Defenderポータルの**Assets** -&gt;**Devices**&gt;{selected device}で「**Timeline**」を選択してください。
4. [ **フィルター] で**、[ **ネットワーク イベント**] を選択します。
5. 必要に応じて、デバイスのネットワーク イベントを調査します。

[Image: 選択したデバイスのネットワークイベントを表示するようにフィルタリングされたMicrosoft Defender XDRデバイスタイムラインのスクリーンショット。]

### 高度なハンティングを使用してMicrosoft Defender XDRでのアプリの使用状況を調査する

[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)は、生のテレメトリ データを探索できるMicrosoft Defender XDRのクエリベースの脅威ハンティング ツールです。 Defender for Endpoint でアプリ関連のネットワーク イベントをより詳細に表示するには、次の手順を使用します。

1. Microsoft Defender ポータルの [**Cloud Apps**] で、[**Cloud Discovery**] を選択します。 次に、[ **検出されたアプリ** ] タブを選択します。
2. 調査するアプリを選択して、そのドロワーを開きます。
3. アプリの **[ドメイン] リストを** 選択し、ドメインの一覧をコピーします。
4. [Microsoft Defender XDR] の [**ハンティング**] で、[**高度なハンティング**] を選択します。
5. 次のクエリを貼り付け、 `<DOMAIN_LIST>` を前にコピーしたドメインの一覧に置き換えます。

    ```kusto
    DeviceNetworkEvents
    | where RemoteUrl has_any ("<DOMAIN_LIST>")
    | order by Timestamp desc
    ```
6. クエリを実行し、このアプリのネットワーク イベントを調査します。

    [Image: 調査対象のアプリ ドメインのネットワーク イベントを示すMicrosoft Defender XDRの高度なハンティング クエリ結果のスクリーンショット。]

### Microsoft Defenderで非公認アプリの調査

非公式アプリへのアクセスを試みるたびに、Defenderポータルにセッション全体の詳細な情報を含むアラートが発動します。 アラートの詳細を使用すると、承認されていないアプリにアクセスしようとする試みについてより詳細な調査を実行できるほか、エンドポイント デバイスの調査で使用するための追加の関連情報を提供できます。

エンドポイント デバイスが正しく構成されていないか、適用ポリシーがまだエンドポイントに伝達されていないため、承認されていないアプリへのアクセスがブロックされない場合があります。 エンドポイントの設定ミスやポリシー伝播の遅延で非公式アプリへのアクセスがブロックされない場合、Defender for Endpointの管理者はDefenderポータルで非公式アプリがブロックされていないというアラートを受け取ります。

[Image: Microsoft Defender XDRアラートのスクリーンショットで、エンドポイントデバイス上で非公式アプリへのアクセスが検出されたもののブロックされていないことを示しています。]

注:

- アプリ ドメインがエンドポイント デバイスに反映されるまでに、アプリを **承認されていない** としてタグ付けしてから最大 2 時間かかります。
- 既定では、Defender for Cloud Appsで**承認されていない**とマークされたアプリとドメインは、organization内のすべてのエンドポイント デバイスに対してブロックされます。
- 現時点では、承認されていないアプリでは完全な URL はサポートされていません。 そのため、完全な URL で構成されたアプリを承認解除しても、Defender for Endpoint に伝達されず、ブロックされません。 たとえば、 `google.com/drive` はサポートされていませんが、 `drive.google.com` はサポートされています。
- ブラウザー内通知は、ブラウザーによって異なる場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/menlo-integration"} -->
## Menlo Security との統合 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/menlo-integration
- Service: defender-for-cloud-apps
- Article date: 2023-01-29
- Summary: この記事では、シームレスなクラウド検出と承認されていないアプリの自動ブロックのために、Microsoft Defender for Cloud Appsを Menlo Security と統合する方法について説明します。

Defender for Cloud Appsと Menlo Security の両方で作業する場合は、2 つの製品を統合して、セキュリティ クラウド検出エクスペリエンスを強化できます。 Menlo Security は、スタンドアロンの Secure Web ゲートウェイとして、organizationのトラフィックを監視し、トランザクションをブロックするためのポリシーを設定できるようにします。 Defender for Cloud Appsと Menlo Security を組み合わせると、次の機能が提供されます。

- クラウド検出のシームレスなデプロイ - Menlo Security を使用してトラフィックをプロキシし、Defender for Cloud Appsに送信します。 これにより、クラウド検出を有効にするために、ネットワーク エンドポイントにログ コレクターをインストールする必要がなくなります。
- Menlo Security のブロック機能は、Defender for Cloud Appsで承認されていないアプリとして設定したアプリに自動的に適用されます。

### 前提条件

- Microsoft Defender for Cloud Appsの有効なライセンス、または Microsoft Entra ID P1 の有効なライセンス
- Menlo Security の有効なライセンス

### デプロイ

1. Menlo 管理 ポータルにログインし、[Menlo Security Integration with Microsoft Cloud Access Security Setup Guide](https://admin.menlosecurity.com/docs/guides/web_admin_settings_casb.html?highlight=microsoft) を使用して製品を統合します。
2. ネットワーク上で検出されたクラウド アプリを調査します。 詳細と調査手順については、「 [クラウド検出の操作](https://learn.microsoft.com/ja-jp/defender-cloud-apps/working-with-cloud-discovery-data)」を参照してください。
3. Defender for Cloud Appsで未承認として設定したアプリは、2 時間ごとに Menlo Security によって ping され、Menlo Security によって自動的にブロックされます。 アプリの承認解除の詳細については、「アプリ [の承認/承認解除](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-discovery#sanctioningunsanctioning-an-app)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/microsoft-365-security-center-defender-cloud-apps"} -->
## Microsoft Defender ポータルでのMicrosoft Defender for Cloud Apps - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/microsoft-365-security-center-defender-cloud-apps
- Service: defender-xdr
- Article date: 2026-02-01
- Summary: Microsoft Defender ポータルでのMicrosoft Defender for Cloud Appsの使用について説明します。

Microsoft Defender for Cloud Appsは、Microsoft Defender ポータル内で使用できます。 Defender ポータルは、Microsoft の ID、データ、デバイス、アプリ、インフラストラクチャ全体のセキュリティを監視および管理するためのホームであり、セキュリティ管理者は複数のMicrosoft Defender サービス間で 1 か所でセキュリティ タスクを実行できます。

SOCアナリストは、クラウドアプリを含むすべてのMicrosoft Defender XDRワークロードをトリアージ、調査、検索することができます。

https://security.microsoft.comのMicrosoft Defender ポータルを見てみましょう。

利点の詳細については、「[Microsoft Defender XDRの概要](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)」を参照してください。

### クラウド アプリのセキュリティ タスクを実行する

Microsoft Defender ポータルの [**Cloud Apps**] でDefender for Cloud Apps機能を見つけます。 例:

[Image: [Defender for Cloud Apps クラウド検出] ページを示すスクリーンショット。]

### クラウド アプリのアラートを調査する

Defender for Cloud Appsアラートは Defender ポータルのインシデント キューとアラート キューに表示され、アラートの種類ごとにアラート ページ内の関連コンテンツが表示されます。 詳細については、「[Microsoft Defender XDRでのインシデントの調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents)」を参照してください。

### 接続されたクラウド アプリのグローバル検索

ページの上部にあるMicrosoft Defender ポータルのグローバル検索 バーを使用して、Defender for Cloud Appsで接続されているアプリを検索します。

[Image: 接続されているアプリの検索を示すスクリーンショット。]

### 資産と ID

**[Assets &gt; ID]** ページを使用して、接続されたクラウド アプリケーションからプルされたエンティティに関する包括的な詳細 (ユーザーのアクティビティ履歴やユーザーに関連するセキュリティ アラートなど) を見つけます。 例:

[Image: [ID] ページにクラウド アプリ エンティティを示すスクリーンショット。]

### 関連するビデオ

Microsoft Defenderでクラウドアプリを保護する方法を学びましょう:

**Microsoft Defender XDRでのクラウド アプリの保護**:
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/migrate-file-policies-to-purview"} -->
## ファイル ポリシーをMicrosoft Purviewに移行する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview
- Service: defender-for-cloud-apps
- Article date: 2026-08-28
- Summary: 2027 年 1 月 6 日の廃止期限より前に、Microsoft Defender for Cloud Apps ファイル ポリシーを DLP または自動ラベル付けポリシーをMicrosoft Purviewに移行します。

重要

Defender for Cloud Appsのファイル ポリシーは**、2027 年 1 月 6** 日に廃止されます。 この日付より前に、ファイル ポリシー Microsoft Purviewデータ損失防止 (DLP) または自動ラベル付けポリシーとして再作成します。

Defender for Cloud Appsでは、SaaS アプリの検出、ポスチャ管理、脅威検出が引き続き提供されます。 ファイル ベースのデータ保護は、Microsoft Purviewに移行しています。

### Prerequisites

開始する前に、次の内容を確認します。

- **Microsoft Purview ロール**: Microsoft Purview コンプライアンス ポータルの次のいずれかのロール グループのメンバーシップ。
    - コンプライアンス管理者
    - コンプライアンス データ管理者
- **Defender for Cloud Apps ロール**: 既存のファイル ポリシーを確認する Cloud App Security 管理者。
- **Microsoft 365 E5**または**Microsoft 365 E5 Compliance** ライセンス (または同等のスタンドアロン Microsoft Purview DLP ライセンス)。

### DLPからPurviewへの移行ツールでポリシーを移行する

**DLPからPurviewへの移行**ツールを使って、対象となるファイルポリシーを手動で作成せずにMicrosoft Purviewに移行できます。 ツールは既存のポリシーを読み取り、移行準備度でグループ化し、作成予定のPurviewペイロードを示し、その後Purview内でポリシーを作成します。

#### 移行ツールの前提条件

始める前に、以下の要件を満たしていることを確認してください。

- **サポート環境**:あなたは本番環境を利用している商用クラウドの顧客です。 このツールは政府やソブリンクラウドには対応できません。
- **権限:**Defender for Cloud AppsのDLPポリシーを表示するセキュリティ管理者権限と、Microsoft PurviewでDLPポリシーを作成するためのコンプライアンス管理者権限があります。
- **既存のポリシー:**移行したいDefender for Cloud AppsのDLPファイルポリシーが1つ以上あります。
- ライセンス: Purview 製品に必要な E5 または Information Protection and Governance (IP&G) ライセンスがあります。
- **Purviewアクセス**:Microsoft Purview ポータルにコンプライアンス管理者ロールでサインインし、移行したポリシーを確認できます。
- **ブラウザとセッション**:現在サポートされているブラウザを使用し、セッションをアクティブに保ち、移行が中断されないようにします。

#### このツールでサポートされる機能

移行ツールは以下をサポートします:

1. MicrosoftワークロードのDLPファイルポリシー移行:SharePointおよびOneDrive。
2. Microsoft ワークロード向け自動ラベル付けポリシーの移行: SharePoint および OneDrive。
3. Google Workspace、Box、Dropbox、Salesforce などを含む非Microsoftワークロード向けのDLPファイル ポリシーの移行。

Tip

始める前に保険内容を確認しましょう。 ツールグループには「 **移行可能**」「 **部分移行**」「 **移行不可**」といったツールグループがあり、どのポリシーを移動したいかを知っておくことで実行計画に役立ちます。

#### 移行ツールを開く

1. [Microsoft Defenderポータル](https://security.microsoft.com)でCloud **apps**&gt;**Policies**&gt;**Policy management**に行ってください。
2. **「すべてのポリシー**」タブを選択してください。バナーには、Defender for Cloud Appsのファイルポリシーが2027年1月6日に廃止され、カバレッジを維持するために既存のポリシーをMicrosoft Purviewに移行するよう指示されています。
3. バナーで **「移行** 」を選択してください。 **DLPからPurviewへの移行**ウィザードは開き、4つのステップを案内します。

[Image: Microsoft Defenderポータルのポリシーページのスクリーンショットで、ファイルポリシーのリタイアバナーと移行ボタンが表示されます。]

#### ステップ1/4:保険を選ぶ

1. ポリシーを確認してください。これらは「 **移行可能**」「 **部分移行**」「 **移行不可** 」タブにまとめられています。 各タブは含まれるポリシーの数を示しています。
2. ポリシーの **ノート** を展開して、なぜそのグループに属しているのか確認してください。例えば、 *Purview DLPでサポートされているターゲットアプリ* や *コンテンツ検査はPurview SITにマッピングできます*。
3. 移行したいポリシーを選択するためにチェックボックスを使ってください。 複数を選択できます。 すでに **「移行済み** 」とマークされたポリシーは再選択できません。
4. 検索 **ポリシー** のボックスを使って、名前で特定のポリシーを探してください。
5. 今後のリリースで計画されている機能については、「 **近日公開** 」のコールアウトを確認してください。
6. パネルの下部で「 *移行準備完了のポリシー1*つ」など数を確認し、「 **次」**を選択します。

[Image: DLPからPurviewへの移行ウィザードのステップ1のスクリーンショットで、「移行可能」「部分移行」「移行不可」タブの下にグループ化されたポリシーが示されています。]

#### ステップ2/4:ペイロードのレビュー

1. ツールが選択した各ポリシーごとに作成するPurviewペイロードを確認してください。 警告は手動で注意が必要な分野を指摘します。
2. 完全*移行*型などの各保険の**判定**を確認してください。
3. **ペイロードを表示** を選択してペイロード全体を展開し、コピー アイコンを使用して記録用としてコピーしてください。
4. 保険名を入力する必要はありません。 このツールは自動的にPurviewポリシー名を生成します。
5. Purviewでポリシー作成を開始するには **「移行」** を選択してください。

[Image: ウィザードのステップ2のスクリーンショットで、選択したポリシーの移行判定と「ペイロード表示」オプションが表示されます。]

#### ステップ3/4:進行中の移住

ツールはポリシーを作成し、*1 件中 0 件のポリシーを処理済み* のような進行中のカウントを表示します。 プロセスが完了するまで待ちます。 移行が完了すると、この画面は自動的にステップ4に進みます。

重要

移行が完了するまでこのウィンドウを閉じないでください。 ツールを早期に閉じると、Purviewで不適切なまたは不完全なポリシーが作成される可能性があります。 完了画面が読み込まれるのを待ちます。

[Image: ウィザードのステップ3のスクリーンショットで、移行の進行状況とウィンドウを閉じないように警告が表示されています。]

#### ステップ4/4:移行完了

1. 結果表を確認し、各ポリシーが **MDAポリシー**、 **パービューポリシー**、 **ステータス**の3つの列で一覧化されています。 **MDAポリシー**の列には、各ソースポリシーのポリシーGUIDおよびルールGUIDも表示されます。
2. 各行のステータスを確認してください。 成功した行は **Purviewで作成**済みを表示します。
3. [Microsoft PurviewのDLPポリシーページ](https://purview.microsoft.com/datalossprevention/policies)を開き、Purviewで作成されたポリシーを確認してください。
4. [ **完了] を選択** してウィザードを閉じます。

[Image: ウィザードのステップ4のスクリーンショットで、MDAポリシー、Purviewポリシー、ステータスの各カラムを含む結果表が表示されます。]

#### Purviewで移行したポリシーを確認してください

移行されたポリシーは、Microsoft Purview ポータルの**データ損失防止**&gt;**ポリシー**ページに表示され、以下の特徴を示します。

- **ネーミング**:ツールは各ポリシーの `[Migrated] <original policy name> (1P DLP)`に名前を付けます。 SharePointとOneDriveの両方を対象としたソースポリシーは、各場所ごとに2つのPurviewポリシーを生成します。
- **モード**: **通知モード付きのテスト** モードで新しいポリシーが作成されるため、強制を有効にするまでアクションは強制されません。
- **ポリシー同期の状態**:新たに作成されたポリシーは、展開が完了するまで同期 **進行** 中と表示されます。

強制をオンにして元のファイルポリシーを無効にする前に、テストモードで各ポリシーを検証してください。

[Image: Microsoft Purview ポータルのデータ損失防止ポリシーページのスクリーンショットで、移行されたポリシーが一覧です。]

#### マイグレーションツールに関するよくある質問

##### ツールはどの環境に対応していますか?

この移行ツールは、すべての本番環境の商用クラウド顧客向けに利用可能です。 現時点では政府や主権の雲は対象外です。

##### マイグレーションツールはどうやって開けばいいですか?

Microsoft Defenderポータルの**ポリシー**ページにある退職バナーで**「移行**」を選択してください。 移動ウィザードはバナーから直接開きます。

##### 新しいPurviewのポリシーに名前を付ける必要がありますか?

No. ツールはPurviewのポリシー名を自動的に生成し、フォーマット `[Migrated] <original policy name> (1P DLP)`を使用します。

##### 「移住可能」「部分移住」「移転不可」とはどういう意味ですか?

既存の保険は、どれだけ完全に移動できるかによってグループ化されています。 **移行可能**ポリシーは完全に移行され、**部分的に移行可能**ポリシーは手動で確認が必要になる可能性がある設定とともに移行され、**移行不可**ポリシーは移行に対応していません。

##### 一度に複数の保険を選べますか?

Yes. Step 1はチェックボックス付きのマルチセレクトに対応しており、複数の対象ポリシーを一度に移行できます。

##### 移行後のポリシーはどこで確認できますか?

移行が完了した後、[Microsoft PurviewのDLPポリシーページ](https://purview.microsoft.com/datalossprevention/policies)を開き、Purviewで作成されたポリシーを確認してください。

##### 移行すると元のファイルポリシーは削除されますか?

No. 移民はPurviewで同等の新たな政策を生み出します。 元のポリシーを廃止する前に、Purviewポータルでソースポリシーとターゲットポリシーを確認してください。

##### Step 1の「近日公開」セクションとは何ですか?

今後のリリースで計画されている移行機能を強調しています。

#### 移行ツールに関する既知の問題点

| 問題点 | 原因 | Workaround |
| --- | --- | --- |
| 移行中にツールを閉じる | Step 3が実行中にウィンドウを閉じたり、離れたりすると、不完全または不適切に設定されたポリシーが作成される可能性があります。 | ステップ4が表示されるまでツールを開いたままにしてください。 もし早期閉鎖した場合は、Purviewで影響を受けたポリシーを確認し、不完全なものは再度移行を実行してください。 |
| ポリシーは**「移行不可**」の項目に表示されています | このポリシーは自動移行でまだサポートされていない設定を使っています。 | Purview でポリシーを手動で再作成するか、**近日公開** の吹き出しに記載されているサポートの拡張が提供されるまで待ちます。 |
| 完結テーブルの部分的な結果 | 一部の選択したポリシーは、Step 4の結果表で不成功状態と表示されます。 | 影響を受けた **MDAポリシー** の行を確認し、それらのポリシーだけのウィザードを再度実行してください。 具体的な理由については **ステータス** 欄を確認してください。 |
| バナーは見えません | 以前に無効にされたバナーや、閲覧が更新されていない場合は表示されないことがあります。 | ポータルを更新します。 それでもバナーが表示されない場合は、サポート対象の商用 Production 環境を使用していることをご確認ください。 |

回避策を試しても問題が解決しない場合は、サポートチャネルに連絡し、ポリシー名とステータスをステップ4の結果表に記載してください。

### 既存のファイル ポリシーを確認する

1. Microsoft Defender ポータルで、**Cloud Apps**&gt;**Policies**&gt;**Policy 管理**に移動します。
2. **[種類**] フィルターを **[ファイル] ポリシー**に設定します。
3. ファイル ポリシーごとに、次の内容を文書化します。
    - ポリシー名と説明
    - ターゲット アプリ (SharePoint、OneDrive、Box、Dropbox など)
    - コンテンツ検査方法 (データ分類サービス、正規表現など)
    - ポリシーが検出する機密情報の種類またはラベル
    - コンテキスト フィルター (共有レベル、ファイルの種類、ユーザー グループ)
    - ガバナンス アクション (検疫、共有の削除、ラベルの適用)
4. 各ポリシーを目的別に分類します。
    - **DLP の検出と対応**: 機密性の高いコンテンツを検出し、保護措置を取るポリシー。 これらをMicrosoft Purview DLP ポリシーに移行します。
    - **自動ラベル付け**: コンテンツに基づいて秘密度ラベルを適用するポリシー。 これらを Microsoft Purview の自動ラベル付けポリシーに移行します。

### 機能の比較

次の表は、ファイル ポリシー機能と同等のMicrosoft Purviewを比較しています。 これを使用して、保護が同じままの場所を確認し、直接同等の機能がない機能の代替手段を計画します。

| Capability | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） | Microsoft Purview | 推奨されるアクション |
| --- | --- | --- | --- |
| Architecture | 既存のファイルの API ベースのスキャン | クラウド アプリ用の API ベースに加え、Exchange、Teams、エンドポイントのプロアクティブ スキャン | アクションは必要ありません。保護が同等以上である |
| ポリシー構造 | 1 セットのフィルターとアクションを含む 1 つのポリシー | 複数のルールを持つ 1 つのポリシー(それぞれ独自の条件とアクションを含む) | 各Defender for Cloud Apps ファイル ポリシーを 1 つ以上の Purview DLP ルールとして再作成する |
| 秘密度ラベル付け | ファイル ポリシー内のガバナンス アクション | Information Protectionで自動ラベル付けポリシーを分離する | ラベル付けファイル ポリシーごとに Purview 自動ラベル付けポリシーを作成する |
| 共有の問題の修正 | 特定のコラボレーターの削除、リンク アクセスの変更、パブリック アクセスの削除 | 組織外の人や特定の外部ドメインやユーザーをブロックし、既存の共有は変わりません | アクセスの制限アクションを使用する。Power Automateを使用して既存の共有を削除する |
| ユーザー検疫 | 専用ユーザー検疫フォルダー | SharePointとOneDriveのファイル隔離は、ファイルを管理者管理の隔離サイトに移動し、ユーザーアクセスを除去します | ネイティブのファイル隔離アクションを使い、カスタムの目的地やワークフロー要件にのみPower Automateをご利用ください |
| 管理者検疫 | レビュー ワークフローを使用した管理者検疫 | 管理者管理のSharePointサイトでのファイル隔離 | 同等の封止性能 |
| シミュレーション モード | 該当なし | 適用前の完全なシミュレーション モード | 適用を有効にする前に、シミュレーション モードでポリシーを実行する |
| ポリシーの制限 | テナントあたり 50 個のファイル ポリシー | 10,000 の情報保護とガバナンス ポリシー。テナントあたり 600 個の DLP ルール | アクションは必要ありません |
| フォルダーのスコープ | 親フォルダー フィルターがサポートされています | サイト レベルでの適用範囲のみ | ポリシーを特定のSharePointサイトに最も近いものとしてスコープ設定する |
| 正規表現を使用したコンテンツ検査 | 組み込みの正規表現エンジン | 正規表現を使用したカスタムの機密情報の種類 | Purview でカスタムの機密情報の種類として正規表現パターンを再作成する |
| ファイル メタデータ フィルター (20 を超えるフィルター) | フォルダー、ファイル ID、検疫の状態など、ネイティブメタデータベースのフィルター処理 | コンテンツ、ラベル、共有スコープ、ファイル拡張子に基づく条件 | 使用可能な Purview 条件を近い同等の条件として使用します。サポートされていないフィルターに直接同等のものがない |

#### ファイル ポリシー条件のマッピング

次の表は、特定のDefender for Cloud Apps ファイル ポリシー条件を Purview と同等の条件にマップします。

| Defender for Cloud Apps の条件 | Purview に相当する | 同等のサポート | Notes |
| --- | --- | --- | --- |
| アクセス レベル: 外部またはパブリック | Microsoft 365から組織外のユーザーとコンテンツを共有する | 同等物 |  |
| アクセス レベル: 内部 | コンテンツはMicrosoft 365から組織内のユーザーとのみ共有されます | 同等物 |  |
| コラボレーター (組織全体) | コラボレーター (ドメイン) | 部分的に同等 | Purview では、1 対 1 の一致はサポートされていません。 ドメイン名が組織名にマップされるコラボレーター (ドメイン) を使用します。 |
| ユーザー グループの選択 | ユーザー グループの条件 | 同等物 |  |
| ファイルに適用する | ファイルに適用する | 同等物 |  |
| 感度ラベル | コンテンツには &gt; 秘密度ラベルが含まれています | 同等物 |  |
| コンテンツ検査: 定義済み式またはデータ分類サービス | コンテンツに機密情報の種類 &gt; 含まれている | 同等物 | 各プリセット式を一致する機密情報の種類にマップします。 Purview DLP では、同じ検出エンジンが使用されます。 |
| コンテンツ検査: カスタム正規表現 | コンテンツに機密情報の種類 &gt; 含まれている (カスタム) | 同等物 | 最初にパターンからカスタムの機密情報の種類を作成します。 |
| 最小違反数 | 機密情報の種類ごとのインスタンス数 (最小と最大) | 同等物 |  |
| ファイル名 | ドキュメント名に指定の単語または語句が含まれている | 同等物 |  |
| ファイル拡張子 | ファイル拡張子は | 同等物 |  |
| 作成日 | ドキュメントの作成日 | 部分的に同等 | SharePointとOneDriveのみ。 |
| 最終更新日 | ドキュメントの最終更新日 | 部分的に同等 | SharePointとOneDriveのみ。 |
| 親フォルダー | SharePoint のサイト レベル スコープ | 部分的に同等 | フォルダー レベルのスコープなし。 代わりに、SharePoint サイトにスコープを設定します。 |
| ファイルID | なし | 同等の値はありません | Purview は条件としてファイル ID をサポートしていないため、この条件は移行できません。 |

#### Microsoft アプリのサポート

| Defender for Cloud Apps アプリ | Purview の場所 | 同等のサポート | Notes |
| --- | --- | --- | --- |
| SharePoint オンライン | SharePoint サイト | 同等物 |  |
| OneDrive for Business | OneDrive アカウント | 同等物 |  |

#### 非Microsoftアプリサポート

Microsoft Purview DLPは非Microsoft接続アプリにも適用されており、非Microsoft SaaSアプリケーション内の静止状態の機密データを検出、監視、保護できます。 これらのポリシーは、Microsoft 365のロケーションと同じ分類エンジンおよびポリシーフレームワークを使用しています。

| Defender for Cloud Apps アプリ | Purview の場所 | 同等のサポート | Notes |
| --- | --- | --- | --- |
| ボックス | ボックス | 同等 (プレビュー) | Defender for Cloud Appsのアプリコネクタが必要です。 |
| Dropbox | Dropbox | 同等 (プレビュー) | Defender for Cloud Appsのアプリコネクタが必要です。 |
| Google ワークスペース | Google ワークスペース | 同等 (プレビュー) | Defender for Cloud Appsのアプリコネクタが必要です。 |
| Salesforce | Salesforce | 同等 (プレビュー) | Defender for Cloud Appsのアプリコネクタが必要です。 |

Note

Microsoft接続されていないアプリのサポートはプレビュー段階で、アプリは段階的に展開されます。 すべてのアプリがすべてのテナントで同時に利用できるわけではありません。

この移行の段階を計画する際には、以下の要件を念頭に置いてください:

- **アプリコネクターが必要**:Purview DLPポリシーを適用する前に、各アプリをApp ConnectorでDefender for Cloud Appsに接続してください。 Purviewは既存のDefender for Cloud Appsコネクタを使ってアプリにアクセスしています。 詳細については、「[アプリを接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)」を参照してください。
- **カスタムポリシーテンプレートのみ**:これらのポリシーは **カスタム** ポリシーテンプレートで作成してください。 事前に定義された財務、医療、健康、プライバシーテンプレートは、Microsoft以外のアプリロケーションをサポートしていません。
- **場所タイプごとに別々のポリシー:**1つのポリシーで複数のMicrosoft以外のアプリを選択できますが、SharePoint、OneDrive、Exchange、Fabric、Devicesのロケーションと同一ポリシー内で組み合わせることはできません。
- **高度なDLPルールのみ**:これらのポリシーは高度なDLPルールで設定してください。 利用可能な条件や行動はアプリによって異なります。
- **通知制限**:ポリシーのヒントやユーザーオーバーライドは、Microsoft以外のアプリではサポートされていません。

DLPからPurviewへの移行ツールはまだMicrosoft以外のアプリポリシーを移行していないため、今はPurviewで手動でこれらのポリシーを再作成してください。

Tip

**詳細はこちら:**サポートアプリリスト、前提条件、DLPポリシー作成の手順については、Microsoft Purviewドキュメントの「[Microsoft Purview 非Microsoft接続アプリに対するデータ損失防止ポリシー](https://learn.microsoft.com/ja-jp/purview/dlp-non-microsoft-connected-applications)の使用」をご覧ください。

重要

Defender for Cloud Appsと Purview のポリシーは共存できません。 両方の製品で同等のポリシーを同時に実行すると、強制の競合が発生します。 purview ポリシーを検証して有効にした後でのみ、Defender for Cloud Apps ポリシーを無効にします。

### DEFENDER DLP 検出ポリシーと応答ポリシーをMicrosoft Purview DLP ポリシーに移行する

"DLP 検出と応答" として分類したファイル ポリシーごとに、Microsoft Purviewで同等の DLP ポリシーを作成します。

1. [Microsoft Purview ポータル](https://purview.microsoft.com)に移動します。
2. [ **データ損失防止**&gt;**ポリシー**&gt;**作成ポリシー**を選択します。
3. ファイル ポリシーに最適なポリシー テンプレートを選択するか、[ **カスタム ポリシー** ] を選択して手動で条件を定義します。
4. ポリシー スコープをファイル ポリシーと同じ場所に設定します。 SharePointとOneDriveでは、**SharePointサイト**と**OneDriveアカウントを選択します**。
5. ファイル ポリシーに一致するコンテンツ条件を定義します。

    - Purview で同じ機密情報の種類を選択します。
    - ファイル ポリシーでコンテンツ検査に DCS (データ分類サービス) が使用されている場合、Purview DLP は同じ検出エンジンを使用します。
    - ファイル ポリシーで正規表現パターンを使用している場合は、Purview でカスタムの機密情報の種類として再作成します。
6. ファイル ポリシー ガバナンス アクションに一致する保護アクションを構成します。

    | Defender for Cloud Apps ガバナンス アクション | Purview DLP に相当する | 同等のサポート | Notes |
    | --- | --- | --- | --- |
    | ファイル所有者に通知する | ユーザー通知: 最後に変更したユーザーに通知する | 同等物 |  |
    | 特定のユーザーに通知する | ユーザー通知: 特定のユーザーに通知する | 同等物 |  |
    | アラートの送信 | インシデント レポート: 管理者にアラートを送信する | 同等物 |  |
    | パブリック アクセスを削除する | アクセスを制限する: 所有者を除くすべてのユーザーをブロックする | 同等物 |  |
    | 外部ユーザーを削除する | アクセスを制限する: 組織外のユーザーをブロックする | 同等物 |  |
    | 直接共有リンクを削除する | アクセスを制限する: 共有リンクを削除する | 同等物 |  |
    | 非公開にする | アクセスを制限する: 所有者を除くすべてのユーザーをブロックする | 同等物 |  |
    | 管理者検疫 | SharePointとOneDriveのファイル隔離 | 同等物 | ファイルを管理者管理の隔離サイトに移動し、権限や共有リンクを削除し、調査のためにファイルを保存します |
    | 機密ラベルを適用する | 秘密度ラベルを適用する (自動ラベル付けポリシー) | 同等物 | Purview &gt; 情報保護 &gt; 自動ラベル付け |
    | 秘密度ラベルを削除する | 自動ラベル付け ラベルのみの削除ポリシー | 同等物 | Purview &gt; Information Protection &gt; 自動ラベル付け &gt; ラベルの削除 |
    | ユーザー検疫 | SharePointとOneDriveのファイル隔離 | 部分的に同等 | Purviewはファイルをユーザー隔離フォルダではなく管理者管理の隔離サイトに移動します |
    | ファイルをごみ箱に移動または削除 | 直接同等の機能はありません | 同等の値はありません | DLP によるアクセスとPower Automateの制限 (アラート時の削除) |
    | 特定のコラボレーターを削除する | アクセス制限:特定の外部ドメインやユーザーのアクセスをブロックする(プレビュー) | 部分的に同等 | 設定済みの外部ドメインやユーザーのアクセスをブロックしますが、既存の共有関係は削除しません |
    | 共有リンクの期限切れ | 直接同等の機能はありません | 同等の値はありません | SharePoint共有ポリシーとMicrosoft Entra 条件付きアクセス |
    | ファイルの所有権を転送する | 直接同等の機能はありません | 同等の値はありません | 手動プロセスまたはPower Automate (Google ワークスペース固有) |
7. ファイル ポリシーのアラート設定に合わせて、ユーザー通知とポリシーヒントを設定します。
8. ポリシーを **シミュレーション モード** に設定して、ファイル ポリシーと同じコンテンツが検出されたことを確認します。
9. 結果が正確であることを確認したら、ポリシーをオンにします。

SharePointとOneDriveでは、隔離アクションを使う前にPurview DLPファイルの隔離場所を設定してください。 ルールがトリガーされると、Purviewはファイルの権限と共有リンクを削除し、ファイルを管理者管理の隔離サイトに移動させ、通知ファイルを元の場所に残します。 詳細については、「[SharePointおよびOneDriveのDLPファイル隔離について学ぶ](https://learn.microsoft.com/ja-jp/purview/dlp-spo-odb-quarantine-learn)」をご覧ください。

### 自動ラベル付けファイル ポリシーをMicrosoft Purviewに移行する

"自動ラベル付け" として分類したファイル ポリシーごとに、Microsoft Purviewで自動ラベル付けポリシーを作成します。

1. [Microsoft Purview ポータル](https://purview.microsoft.com)に移動します。
2. [ **情報保護**&gt;**自動ラベル付けを選択します**。
3. [ **自動ラベル付けポリシーの作成] を選択します**。
4. ファイル ポリシーのコンテンツ検査規則に一致する機密情報の種類または条件を選択します。
5. 適用する秘密度ラベルを選択します (ファイル ポリシーが適用されているのと同じラベルを使用します)。
6. スコープを同じ場所に設定します。
    - SharePoint**サイト**と**OneDriveアカウント**を選択して、ファイル ポリシーのターゲット アプリと一致させます。
    - ポリシーのスコープが特定のグループまたは場所である場合は、特定のサイトまたはアカウントを追加します。
7. 自動ラベル付けを有効にする前に、 **シミュレーション モード** でポリシーを実行して、一致したファイルを確認します。
8. 結果が正確であることを確認したら、自動ラベル付けポリシーを有効にします。

Note

自動ラベル付けポリシーでは、今後新しいファイルと変更されたファイルにラベルが付けられます。 SharePointおよびOneDriveに既に保存されているファイル内の機密コンテンツを検索してラベル付けするには、同じ機密情報の種類に対して[オンデマンド分類](https://learn.microsoft.com/ja-jp/purview/on-demand-classification)スキャンを実行します。

### 移行の例

次の例は、一般的なファイル ポリシーが Purview ポリシーにどのようにマップされるかを示しています。

#### クレジット カード番号を使用して外部共有ファイルを検出する

*ファイル ポリシー*: SharePointとOneDriveにクレジット カード番号を含む外部で共有されているファイルを検出し、ファイル所有者に通知し、外部ユーザーを削除して、アラートを送信します。

Purview DLP ポリシーを作成します。

1. スコープを**SharePoint サイト**と**OneDrive アカウント**に設定します。
2. 条件の追加: **コンテンツには**&gt;**センシティブな情報の種類**&gt;**クレジット カード番号**が含まれており、**コンテンツは組織**&gt;Microsoft 365から共有されます。
3. アクションの追加: **アクセスを制限**する&gt;**組織外のユーザーのみをブロックします**。
4. ユーザー通知を [ **コンテンツを最後に変更したユーザーに通知する] に**設定します。
5. コンプライアンス チームにアラートを送信するようにインシデント レポートを設定します。

#### 複数のアプリでファイルを検出してラベル付けする

*ファイル ポリシー*: **機密 - PII** ラベルを適用し、所有者に通知し、SharePointとOneDriveの社会保障番号またはパスポート番号を含むファイルに関するアラートを送信します。

このファイル ポリシーは検出してラベルを付け、次の 2 つの Purview ポリシーとして再作成します。

- 社会保障とパスポートの機密情報の種類の条件を含む **Confidential - PII** を適用する自動ラベル付けポリシー。
- 所有者に通知してアラートを送信するのと同じ条件を持つ DLP ポリシー。

### Purview ポリシーを段階的にロールアウトする

段階的に適用に移行します。

1. シミュレーション モードで新しいポリシーを実行し、ファイル ポリシーと一致を比較します。
2. 小規模なパイロット グループに適用し、アクションとユーザー エクスペリエンスを確認します。
3. パイロットが安定したら、組織全体に適用を拡大します。

### 移行を確認する

Purview ポリシーを作成したら、保護が完了していることを確認します。

1. 新しい Purview ポリシーの数とスコープを、ファイル ポリシー インベントリと比較します。
2. すべての機密情報の種類とラベルが含まれていることを確認します。
3. シミュレーション モードで Purview DLP ポリシーを実行し、アクティブなファイル ポリシーと結果を比較します。

### ファイル ポリシーを廃止する

Purview ポリシーが正常に実行され、同等の保護が提供されたら、ファイル ポリシーを廃止します。

1. 各ファイル ポリシーの構成のスクリーンショットをエクスポートまたは取得し、参照用に保持します。
2. Microsoft Defender ポータルで、移行された各ファイル ポリシーを編集し、その状態を **[無効]** に設定します。 まだ削除しないでください。
3. Purview ポリシーが同等の保護を提供することを確認するために監視します。
4. ファイル ポリシーを無効にして検証した後、それぞれを削除します。

### 移行後のアラートとアクティビティを検索する

移行後にポリシーの一致とアクティビティを確認するには、次の場所を使用します。

| データ | 場所 |
| --- | --- |
| DLP ポリシーの一致項目とアラート | [Microsoft Purview ポータル](https://purview.microsoft.com)&gt;**データ損失防止**&gt;**Alerts** |
| アクティビティの履歴 | Microsoft Purview ポータル &gt;**データ損失防止**&gt;**Activity エクスプローラー** |
| 自動ラベル付けの一致項目 | Microsoft Purview ポータル &gt;**情報保護**&gt;**自動ラベル付け**&gt;*ポリシー*&gt;**確認する項目** |
| Incidents | Microsoft Defender ポータル &gt;**インシデントとアラート** |

### Troubleshooting

| 問題点 | 原因 | Resolution |
| --- | --- | --- |
| DLP ポリシーが予想されるファイルと一致しない | 機密情報の種類の信頼度レベルが高すぎるか、場所のスコープが正しくありません | 信頼レベルを下げ、関連するすべてのサイトがスコープ内に存在していることを確認します。 |
| 誤検出が多すぎる。 | 機密情報の種類が広すぎるか、サポート コンテキストが不足しています | 高い信頼度レベルを使用し、カスタムの機密情報の種類にキーワード リストを追加します。 |
| 自動ラベル付けではラベルが適用されない | ラベルがユーザー向けに公開されていないか、シミュレーションがまだ実行中です | ラベルが発行されていることを確認し、自動ラベル付けのシミュレーション結果を確認します。 |
| アラートが生成されない | インシデント レポートが有効になっていないか、アラート受信者が構成されていない | ルールでインシデント レポートを有効にし、受信者を確認します。 |
| ポリシーが一致するが、アクションが適用されない | ポリシーはまだテスト モードまたはシミュレーション モードです | 結果を検証した後、ポリシーをオンにします。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/migrate-to-supported-api-solutions"} -->
## サポートされている API ソリューションへの移行 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-to-supported-api-solutions
- Service: defender-for-cloud-apps
- Article date: 2025-05-19
- Summary: この記事では、レガシ Defender for Cloud Apps SIEM エージェントからサポートされている API に移行する方法について説明します。

レガシ [Defender for Cloud Apps SIEM エージェント](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem)からサポートされている API に移行すると、エンリッチされたアクティビティとアラート データへの継続的なアクセスが可能になります。 API には、従来の Common Event Format (CEF) スキーマへの正確な 1 対 1 のマッピングがない場合があります。これらの API は、複数のMicrosoft Defender ワークロード間の統合を通じて包括的で強化されたデータを提供します。

### 移行に推奨される API

>
> Microsoft Defender for Cloud Apps SIEM エージェントを通じて現在利用可能なデータへの継続性とアクセスを確保するには、次のサポートされている API に移行することをお勧めします。
>
> - アラートとアクティビティについては、「[Microsoft Defender XDR ストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)」を参照してください。
> - Microsoft Entra ID 保護 のログオン イベントについては、高度なハンティング スキーマの [IdentityLogonEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identitylogonevents-table) テーブルを参照してください。
> - Microsoft Graph セキュリティ アラート API については、「[リスト alerts_v2](https://learn.microsoft.com/ja-jp/graph/api/security-list-alerts_v2?view=graph-rest-1.0&tabs=http&preserve-view=true)」を参照してください。
> - Microsoft Defender XDR インシデント API で Microsoft Defender for Cloud Apps のアラート データを表示するには、「[Microsoft Defender XDR インシデント API とインシデント リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/security-list-alerts_v2?view=graph-rest-1.0&tabs=http&preserve-view=true)」を参照してください。
>

### レガシ SIEM からサポートされている API へのフィールド マッピング

次の表は、従来の SIEM エージェントの CEF フィールドを、Defender XDR ストリーミング API (高度なハンティング イベント スキーマ) と Microsoft Graph セキュリティ アラート API の最も近い同等のフィールドと比較したものです。

| CEF フィールド (MDA SIEM) | 説明 | Defender XDR ストリーミング API (CloudAppEvents/AlertEvidence/AlertInfo) | Graph セキュリティ アラート API (v2) |
| --- | --- | --- | --- |
| `start` | アクティビティまたはアラートのタイムスタンプ | `Timestamp` | `firstActivityDateTime` |
| `end` | アクティビティまたはアラートのタイムスタンプ | なし | `lastActivityDateTime` |
| `rt` | アクティビティまたはアラートのタイムスタンプ | `createdDateTime` | `createdDateTime` / `lastUpdateDateTime` / `resolvedDateTime` |
| `msg` | 人間が判読できる形式でポータルに表示されるアラートまたはアクティビティの説明 | 同様の説明に貢献する最も近い構造化フィールド: `actorDisplayName`、 `ObjectName`、 `ActionType`、 `ActivityType` | `description` |
| `suser` | アクティビティまたはアラートの対象ユーザー | `AccountObjectId`、`AccountId`、`AccountDisplayName` | リソースの種類 `userEvidence` 参照 |
| `destinationServiceName` | 元のアプリからのアクティビティまたはアラート (SharePoint、Box など) | `CloudAppEvents > Application` | リソースの種類 `cloudApplicationEvidence` 参照 |
| `cs<X>Label`、`cs<X>` | アラートまたはアクティビティの動的フィールド (ターゲット ユーザー、オブジェクトなど) | `Entities`、`Evidence`、`additionalData`、`ActivityObjects` | さまざまな `alertEvidence` リソースの種類 |
| `EVENT_CATEGORY_*` | 高レベルのアクティビティ カテゴリ | `ActivityType` / `ActionType` | `category` |
| `<name>` | 一致したポリシー名 | `Title`、`alertPolicyId` | `Title`、`alertPolicyId` |
| `<ACTION>` (アクティビティ) | 特定のアクティビティの種類 | `ActionType` | 該当なし |
| `externalId` (アクティビティ) | イベント ID | `ReportId` | 該当なし |
| `requestClientApplication` (アクティビティ) | アクティビティ内のクライアント デバイスのユーザー エージェント | `UserAgent` | 該当なし |
| `Dvc` (アクティビティ) | クライアント デバイス IP | `IPAddress` | 該当なし |
| `externalId` (アラート) | アラートID | `AlertId` | `id` |
| `<alert type>` | アラートの種類 (たとえば、ALERT\_CABINET\_EVENT\_MATCH\_AUDI) | - | - |
| `Src` / `c6a1` (アラート) | 接続元 IP | `IPAddress` | `ipEvidence` リソースの種類 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/network-requirements"} -->
## ネットワーク要件 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements
- Service: defender-for-cloud-apps
- Article date: 2025-12-17
- Summary: この記事では、Defender for Cloud Appsを操作するために開く必要がある IP アドレスとポートについて説明します。

この記事では、許可する必要があるポートと IP アドレスの一覧を提供し、許可リストでMicrosoft Defender for Cloud Appsを操作します。

IP 範囲を最新の状態に保つために、Microsoft Defender for Cloud Apps サービスの次のAzure サービス タグを参照することをお勧めします。 最新の IP 範囲は、サービス タグにあります。 詳細については、「[AZURE IP 範囲](https://azureipranges.azurewebsites.net/)」を参照してください。

| サービス タグ名 | Defender for Cloud Appsサービスが含まれています |
| --- | --- |
| MicrosoftCloudAppSecurity | ポータル アクセス、アクセスとセッション制御、SIEM エージェント接続、アプリ コネクタ、メール サーバー、ログ コレクター。 |
| AzureFrontDoor.MicrosoftSecurity | ポータル アクセス、SIEM エージェント接続。 |

次の表に、MicrosoftCloudAppSecurity サービス タグでカバーされている現在の静的 IP 範囲を示します。 最新の一覧については、[Azure サービス タグ](https://learn.microsoft.com/ja-jp/azure/virtual-network/service-tags-overview)のドキュメントを参照してください。

### データ センターを表示する

以下の要件の一部は、接続先のデータ センターによって異なります。

接続先のデータ センターを確認するには、次の手順を実行します。

1. Microsoft Defender ポータルで、[**システム &gt;設定] &gt; [Cloud Apps &gt; System &gt; About**] を選択します。
2. [ **バージョン情報** ] 画面で、リージョンとデータ センターを確認できます。

    [Image: データ センターを表示します。]

### ポータル アクセス

Microsoft Defender ポータルでDefender for Cloud Appsを使用するには:

1. 次の IP アドレスと DNS 名の **送信ポート 443** をファイアウォールの許可リストに追加します。

    ```ini
    cdn.cloudappsecurity.com
    cdn-discovery.cloudappsecurity.com
    adaproddiscovery.azureedge.net
    *.s-microsoft.com
    *.msecnd.net
    dev.virtualearth.net
    flow.microsoft.com
    static2.sharepointonline.com
    *.blob.core.windows.net
    discoveryresources-cdn-prod.cloudappsecurity.com
    ```
2. データ センターに基づいて次の項目を許可します。

    | データ センター | IP アドレス | DNS 名 |
    | --- | --- | --- |
    | US1 | 13.107.219.0/24, 13.107.227.0/24, 13.107.228.0/24, 13.107.229.0/24, 150.171.97.0/24, 13.64.26.88, 13.64.29.32, 13.80.125.22, 13.91.91.243, 40.74.1.235, 40.74.6.204, 51.143.58.207, 52.137.89.147, 52.183.75.62 | \*.us.portal.cloudappsecurity.com |
    | US2 | 13.107.219.0/24, 13.107.227.0/24, 13.107.228.0/24, 13.107.229.0/24, 150.171.97.0/24, 13.80.125.22, 20.36.222.59, 20.36.222.60, 40.74.1.235, 40.74.6.204, 51.143.58.207, 52.137.89.147, 52.183.75.62, 52.184.165.82 | \*.us2.portal.cloudappsecurity.com |
    | US3 | 13.107.219.0/24, 13.107.227.0/24, 13.107.228.0/24, 13.107.229.0/24, 150.171.97.0/24, 13.80.125.22, 40.74.1.235, 40.74.6.204, 40.90.218.196, 40.90.218.198, 51.143.58.207, 52.137.89.147, 52.183.75.62 | \*.us3.portal.cloudappsecurity.com |
    | EU1 | 13.107.219.0/24, 13.107.227.0/24, 13.107.228.0/24, 13.107.229.0/24, 150.171.97.0/24, 13.80.125.22, 40.74.1.235, 40.74.6.204, 40.119.154.72, 51.143.58.207, 52.137.89.147, 52.157.238.58, 52.174.56.180, 52.183.75.62 | \*.eu.portal.cloudappsecurity.com |
    | EU2 | 13.107.219.0/24, 13.107.227.0/24, 13.107.228.0/24, 13.107.229.0/24, 150.171.97.0/24, 13.80.125.22, 40.74.1.235, 40.74.6.204, 40.81.156.154, 40.81.156.156, 51.143.58.207, 52.137.89.147, 52.183.75.62 | \*.eu2.portal.cloudappsecurity.com |
    | Gov US1 | 13.72.19.4, 52.227.143.223, 51.54.53.136/29, 51.54.114.160/29, 62.11.173.176/29, 62.11.165.44, 20.140.131.96 | \*.us1.portal.cloudappsecurity.us |
    | GCC | 52.227.23.181, 52.227.180.126, 51.54.53.136/29, 51.54.114.160/29, 62.11.173.176/29, 62.11.165.45, 52.227.23.181 | \*.us1.portal.cloudappsecuritygov.com |

    注:

    ポータルアクセスの場合、ワイルドカード (\*)の代わりに、特定のテナント URL のみを開くことができます。 たとえば、上のスクリーンショットに基づいて、 `contoso.us.portal.cloudappsecurity.com`を開くことができます。 テナントの URL を確認するには、前のセクション 「データ センターを表示する」を参照し、 **API URL を探します**。

### アクセスとセッションの制御

アクセスとセッション制御リージョンは、ユーザー エクスペリエンスの向上とアップタイムの向上に役立ちます。

ユーザーは、最も近いリージョンから提供される可能性があります。 たとえば、英国の IP アドレスを持つユーザーは、英国西部リージョンによって提供される可能性があります。

負荷が高い場合や停止した場合、ユーザーは別のリージョンからサービスを受ける可能性があります。

環境に関連する設定を使用して、条件付きアクセス アプリ制御用のファイアウォールを構成します。 Microsoft Edge ユーザーは、ブラウザー内保護の恩恵を受けることができます。 アクセスとセッションの制御は、リバース プロキシを使用して他のブラウザーで適用されます。

詳細については、「[Microsoft Defender for Cloud Apps条件付きアクセス アプリ制御を使用してアプリを保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)する」および「[Microsoft Edge for Businessによるブラウザー内保護 (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection)を参照してください。

#### 商用のお客様

商用のお客様の場合は、リバース プロキシDefender for Cloud Apps有効にするには、次の IP アドレスと DNS 名の**送信ポート 443** をファイアウォールの許可リストに追加します。

```ini
*.cas.ms
*.mcas.ms
*.admin-mcas.ms
```

さらに、リバース プロキシリージョンで使用される次の IP アドレスは、受信接続と送信接続の両方で許可する必要があります。

注:

- 受信 IP アドレスは、プロキシによってエンド ユーザーから受信接続を受信するために使用されます。
- 送信 IP アドレスは、プロキシからアプリケーションへの接続を確立するために使用されます。

| - | IP アドレス | DNS 名 |
| --- | --- | --- |
| **セッション コントロール** | オーストラリア南東部: 40.81.58.184、40.81.58.180、20.40.163.96、20.40.163.88、 40.81.62.221、40.81.62.206、20.40.160.184、20.40.163.130、20.11.210.40、4.198.66.78、 4.198.66.135、20.190.102.146、4.198.66.126、4.198.66.117、4.198.66.10 5、4.198.66.90、20.92.29.167、4.198.66.94、4.198.66.92、4.198.154.866ブラジル南部: 191.235.123.114、191.235.121.164、191.235.122.101、191.235.119.253、191.233.23.29、191.234.216.181、191.233.21.52、191.234.216.10、20.226.100.200、191.235.57.180、 191.235.58.203、191.235.58.201、191.235.58.255、191.235.59.0、20.206.229.223、191.235.58.56、191.235.58.85、191.235.54.192、191.235.55.73、20.206.75.66カナダ中部: 40.82.187.211、40.82.187.164、52.139.18.234、52.139.20.118、 40.82.187.199、40.82.187.179、52.139.19.215、52.139.18.236、4.205.74.7、20.175.142.143、 20.175.143.220、20.175.140.191、20.175.140.128、20.175.140.185、20.175.143.23 3、20.175.151.201、20.175.142.19、20.175.142.34、20.175.151.166、20.104.25.35インド中部: 20.193.137.191、20.193.137.153、20.193.138.1、20.193.136.234、20.193.131.246、 20.193.131.250、20.193.131.247、20.193.131.248、20.219.218.134、20.204.236.74、20.204.236.213、20.204.236.115、20.204.235.50、20.219.226.117、20.219.226.224、20.204.236.147、20.204.235.230、20.204.236.17、20.204.236.111、20.235.115.136北ヨーロッパ: 52.156.205.222、52.156.204.99、52.155.166.50、52.142.127.127、52.155.181.183、 52.155.168.45、52.156.202.7、52.142.124.23、68.219.99.63、20.166.182.182、20.166.182.163、20.166.182.165、4.231.129.246、20.166.182.193、4.231.129.248、20.54.22.195、20.166.182.159、20.166.182.171、20.166.182.204、40.127.131.206東南アジア: 40.65.170.125、40.65.170.123、52.139.245.40、52.139.245.48、 40.119.203.158、40.119.203.209、20.184.61.67、20.184.60.77、20.187.114.1788西ヨーロッパ: 52.157.233.49、52.157.235.27、51.105.164.234、 51.105.164.241、20.229.66.63、20.76.151.201、20.76.199.32、20.76.199.126、 20.76.199.12、20.76.198.169、20.76.198.91、20.76.199.14、 20.76.199.49、20.93.194.151、20.76.198.36、20.160.197.20英国西部: 40.81.121.140、40.81.121.135、 51.137.137.121、51.137.137.118、20.90.50.115、20.90.53.162、20.90.53.126、20.68.124.199、 20.90.53.127、20.68.122.206、20.90.53.132、20.90.49.200、51.142.187.141、51.142.187.196、20.90.53.133、20.254.168.148米国東部: 104.45.170.196、104.45.170.182、52.151.238.5、52.151.237.243、104.45.170.173、 104.45.170.176、52.224.188.157、52.224.188.168、20.168.249.164、20.237.16.198、20.124.59.146、20.237.18.20、20.121.150.131、20.237.16.199、20.237.22.162、20.237.162 20.237.18.21、20.237.22.163、20.237.23.162、20.124.59.116、172.173.135.1488米国西部 2: 52.156.88.173、52.149.61.128、 52.149.61.214、52.149.63.211、20.190.7.24、20.190.6.224、20.190.7.239、20.190.7.233米国西部 3: 20.106.103.34、20.150.153.126、 20.118.150.70、20.150.157.146、20.150.153.110、20.118.145.8、20.150.152.101、20.150.157.211、20.150.158.183、20.106.80.235、20.106.81.123、20.14.38.249、20.14.38.222、20.163.100.176東アジア: 20.195.89.219、20.195.89.186、20.239.27.66、20.195.89.166、20.239.26.193、20.195.89.213、20.195.89.72、20.195.89.128、20.195.89.62、20.195.89.56、20.205.119.722フランス中部: 51.103.95.227、20.74.94.42、20.74.94.220、20.74.94.113、20.74.115.131、20.74.94.109、20.74.95.102、20.74.114.253、20.74.94.73、20.74.94.136、20.74.94.139、51.103.31.141 | \*.mcas.ms\*.admin-mcas.ms |
| **アクセス制御** | オーストラリア南東部: 20.42.228.161、 20.211.237.204、4.198.66.78、4.198.66.135、20.190.102.146、4.198.66.126、4.198.66.117、 4.198.66.105、4.198.66.90、20.92.29.167、4.198.66.94、4.198.66.92、4.198.154.866ブラジル南部: 191.235.228.36、104.41.37.185、20.201.80.33、 104.41.37.185、191.235.57.180、191.235.58.203、191.235.58.201、191.235.58.255、191.235.59.0、20.206.229.223、191.235.58.56、191.235.58.85、191.235.54.192、191.235.55.73、20.206.75.66北ヨーロッパ: 68.219.99.39、 20.166.182.182、20.166.182.163、20.166.182.165、4.231.129.246、20.166.182.193、 4.231.129.248、20.54.22.195、20.166.182.159、2 0.166.182.171、20.166.182.204、40.127.131.206西ヨーロッパ: 13.69.81.118、 20.103.48.225、20.76.151.201、20.76.199.32、20.76.199.126、20.76.199.12、20.76.198.169、 20.76.198.91、20.76.199.14、20.76.199.49、20.93.194.151、20.76.198.36、20.160.197.20東南アジア: 20.43.132.128、20.24.14.233、20.195.116.193、20.187.116.207英国西部: 51.137.163.32、 20.90.50.109、20.90.53.162、20.90.53.126、20.68.124.199、20.90.53.127、20.68.122.206、20.90.53.132、20.90.49.200、51.142.187.141、51.142.187.196、20.90.53.133、20.254.168.148.148米国東部: 20.49.104.46、40.117.113.165、52.249.211.17、 40.117.113.165、20.237.16.198、20.124.59.146、20.237.18.20、20.121.150.131、20.237.16.199、20.237.22.162、20.237.18.21、20.237.2 2.163、20.237.23.162、20.124.59.116、172.173.135.148 フランス中部: 20.111.40.153、20.74.94.42、20.74.94.220、20.74.94.113、20.74.115.131、20.74.94.109、20.74.95.102、20.74.114.253、20.74.94.73、20.74.94.136、20.74.94.139、51.103.31.141米国西部 2: 20.115.232.7カナダ中部: 20.48.202.161、4.205.74.15、 20.175.142.143、20.175.143.220、20.175.140.191、20.175.140.128、20.175.140.185、20.175.143.233、20.175.151.201、20.175.142.19、20.175.142.34、20.175.151.166、20.104.25.35東アジア: 20.187.116.207、 20.195.89.219、20.195.89.186、20.239.27.66、20.195.89.166、20.239.26.193、 20.195.89.213、20.195.89.72、20.195.89.128、20.195.89.62、20.195.89.56、20.205.119.722 米国西部 3: 20.150.143.88、20.150.153.126、 20.118.150.70、20.150.157.146、20.150.153.110、20.118.145.8、20.150.152.101、20.150.157.211、20.150.158.183、20.106.80.235、20.106.81.123、20.14.38.249、20.14.38.222、20.163.100.176インド中部: 20.235.81.243、 20.204.236.74、20.204.236.213、20.204.236.115、20.204.235.50、20.219.226.117、20.219.226.224、20.204.236.147、20.204.235.230、 20.204.236.17、20.204.236.111、20.235.115.136 | \*.access.mcas.ms |
| **SAML プロキシ** | 北ヨーロッパ: 20.50.64.15、40.127.131.206米国東部: 20.49.104.26、172.173.135.148米国西部 2: 20.42.128.102米国西部 2: 20.163.100.176 | \*.us.saml.cas.ms \*.us2.saml.cas.ms \*.us3.saml.cas.ms \*.eu.saml.cas.ms \*.eu2.saml.cas.ms |

#### 米国政府機関向けオファリング

米国政府 GCC High のお客様の場合、リバース プロキシDefender for Cloud Apps有効にするには、次の DNS 名の**送信ポート 443** をファイアウォールの許可リストに追加します。

```ini
*.mcas-gov.us
*.admin-mcas-gov.us
```

さらに、リバース プロキシリージョンで使用される次の IP アドレスは、受信接続と送信接続の両方で許可する必要があります。

注:

- 受信 IP アドレスは、プロキシによってエンド ユーザーから受信接続を受信するために使用されます。
- 送信 IP アドレスは、プロキシからアプリケーションへの接続を確立するために使用されます。

**米国政府 GCC High** のお客様:

| - | IP アドレス | DNS 名 |
| --- | --- | --- |
| **セッション コントロール** | US Gov アリゾナ: 52.244.144.65、 52.244.43.90、52.244.43.225、52.244.215.117、52.235.134.195、52.126.54.167、52.126.55.56 US Gov バージニア: 13.72.27.223、 13.72.27.219、13.72.27.220、13.72.27.222、20.141.230.137、52.235.179.167、52.235.184.12 | \*.mcas-gov.us\*.admin-mcas-gov.us |
| **アクセス制御** | US Gov アリゾナ: 52.244.215.83、52.244.212.197、52.127.2.97、 52.126.54.254、52.126.55.65、52.235.156.231、52.235.156.197、52.235.157.183、 52.235.156.9、52.235.156.225、52.235.157.175、52.235. 157.131、52.235.157.11、52.126.39.112、52.235.156.151 US Gov バージニア: 13.72.27.216、13.72.27.215、52.127.50.130、 52.235.179.123、52.245.252.18、52.245.252.131、52.245.252.191、52.245.253.12、52.245.253.58、52.245.253.229、52.245.254.39、52.245.254.51、5 2.245.254.212、52.245.254.245、52.235.184.112、52.235.184.112 | \*.access.mcas-gov.us\*.access.cloudappsecurity.us |
| **SAML プロキシ** | US Gov アリゾナ: 20.140.49.129、52.126.55.65US Gov バージニア: 52.227.216.80、52.235.184.112 | \*.saml.cloudappsecurity.us |

**米国政府機関 GCC** のお客様:

| - | IP アドレス | DNS 名 |
| --- | --- | --- |
| **セッション コントロール** | US Gov アリゾナ: 52.235.147.86、52.126.49.55、52.126.48.233  US Gov バージニア: 52.245.225.0、52.245.224.229、52.245.224.234、 52.245.224.228、20.141.230.215、52.227.10.254、52.126.48.233、52.227.3.2077 | \*.mcas-gov.ms\*.admin-mcas-gov.ms |
| **アクセス制御** | US Gov アリゾナ: 52.127.2.97、52.235.143.220、 52.126.48.233、52.126.33.153、52.126.39.65、52.235.138.253、52.235.139.4、52.235.139.36、52.235.139.75、52.235.139.92、5 2.235.139.103、52.235.139.134、52.235.139.141 US Gov バージニア: 52.245.224.235、52.245.224.227、52.127.50.130、 52.245.222.168、52.245.222.172、52.245.222.180、52.245.222.209、52.245.223.38、52.245.223.72、52.245.223.177、52.245.223.181、52.245.223.182、52.245.223.190、23.97.12.140、52.227.3.207 | \*.access.mcas-gov.ms |
| **SAML プロキシ** | US Gov アリゾナ: 52.126.48.233  US Gov バージニア: 52.227.216.80、52.126.48.233、52.227.3.207 | \*.saml.cloudappsecuritygov.com |

### SIEM エージェント接続

Defender for Cloud Appsが SIEM に接続できるようにするには、次の IP アドレスの**送信ポート 443** をファイアウォールの許可リストに追加します。

| データ センター | IP アドレス |
| --- | --- |
| US1 | 13.107.219.0/24, 13.107.227.0/24, 13.107.228.0/24, 13.107.229.0/24, 150.171.97.0/24, 13.64.26.88, 13.64.29.32, 13.80.125.22, 13.91.91.243, 40.74.1.235, 40.74.6.204, 51.143.58.207, 52.137.89.147, 52.183.75.62 |
| US2 | 13.107.219.0/24, 13.107.227.0/24, 13.107.228.0/24, 13.107.229.0/24, 150.171.97.0/24, 13.80.125.22, 20.36.222.59, 20.36.222.60, 40.74.1.235, 40.74.6.204, 51.143.58.207, 52.137.89.147, 52.183.75.62, 52.184.165.82 |
| US3 | 13.107.219.0/24, 13.107.227.0/24, 13.107.228.0/24, 13.107.229.0/24, 150.171.97.0/24, 13.80.125.22, 40.74.1.235, 40.74.6.204, 40.90.218.196, 40.90.218.198, 51.143.58.207, 52.137.89.147, 52.183.75.62 |
| EU1 | 13.107.219.0/24, 13.107.227.0/24, 13.107.228.0/24, 13.107.229.0/24, 150.171.97.0/24, 13.80.125.22, 40.74.1.235, 40.74.6.204, 40.119.154.72, 51.143.58.207, 52.137.89.147, 52.157.238.58, 52.174.56.180, 52.183.75.62 |
| EU2 | 13.107.219.0/24, 13.107.227.0/24, 13.107.228.0/24, 13.107.229.0/24, 150.171.97.0/24, 13.80.125.22, 40.74.1.235, 40.74.6.204, 40.81.156.154, 40.81.156.156, 51.143.58.207, 52.137.89.147, 52.183.75.62 |
| Gov US1 | 13.72.19.4, 52.227.143.223, 51.54.53.136/29, 51.54.114.160/29, 62.11.173.176/29, 62.11.165.44, 20.140.131.96 |
| GCC | 52.227.23.181, 52.227.180.126, 51.54.53.136/29, 51.54.114.160/29, 62.11.173.176/29, 62.11.165.45, 52.227.23.181 |

注:

- Defender for Cloud Apps SIEM エージェントを設定するときにプロキシを指定しなかった場合は、[[Azure TLS 証明書の変更](https://learn.microsoft.com/ja-jp/azure/security/fundamentals/tls-certificate-changes#will-this-change-affect-me)] ページに一覧表示されている URL に対してポート 80 で http 接続を許可する必要があります。 これは、Defender for Cloud Appsに接続するときに証明書失効状態を確認するために使用されます。
- SIEM エージェント接続には、正規のMicrosoft Defender for Cloud Apps証明書の使用が必要です。

### アプリ コネクタ

一部のサード パーティ製アプリにDefender for Cloud Appsアクセスするには、これらの IP アドレスが使用される場合があります。 IP アドレスを使用すると、Defender for Cloud Appsはログを収集し、Defender for Cloud Apps コンソールへのアクセスを提供できます。

注:

Defender for Cloud Appsはこれらの IP アドレスからガバナンス アクションとスキャンを実行するため、これらの IP アドレスがベンダーのアクティビティ ログに表示される場合があります。

サード パーティ製アプリに接続するには、Defender for Cloud Appsで次の IP アドレスから接続できるようにします。

| データ センター | IP アドレス |
| --- | --- |
| US1 | 13.64.26.88, 13.64.29.32, 13.64.30.76, 13.64.30.117, 13.64.30.118, 13.64.31.116, 13.64.196.27, 13.64.198.19, 13.64.198.97, 13.64.199.41, 13.68.76.47, 13.86.176.189, 13.86.176.211, 13.91.61.249, 13.91.91.243, 13.91.98.185, 13.93.216.68, 13.93.233.42, 40.118.211.172, 104.42.54.148, 104.209.35.177, 40.83.194.192, 40.83.194.193, 40.83.194.194, 40.83.194.195, 40.83.194.196, 40.83.194.197, 40.83.194.198, 40.83.194.199, 40.83.194.200, 40.83.194.201, 40.83.194.202, 40.83.194.203,40.83.194.204, 40.83.194.205, 40.83.194.206, 40.83.194.207, 13.64.16.134, 13.64.16.130, 13.64.16.131, 13.64.16.136, 13.64.16.133, 13.64.16.137, 13.64.16.132, 13.64.16.129, 13.64.16.138, 13.64.16.135, 20.245.106.190, 20.245.106.217, 20.253.255.143, 20.253.255.153, 20.253.255.130, 20.253.255.157, 20.66.8.42, 20.253.255.134, 20.253.255.128, 20.253.255.146, 20.237.121.229, 20.237.122.187, 20.232.229.26, 20.232.228.132, 20.232.228.47, 20.232.228.143, 20.232.228.80, 20.232.228.94,20.232.228.153, 20.232.228.85, 13.86.219.235, 13.86.219.238, 13.86.219.239, 13.86.219.236, 13.86.219.249, 13.86.219.247, 13.86.219.231, 13.86.219.228, 13.86.219.244, 13.86.219.233, 13.86.219.232, 13.86.219.237, 13.86.219.230, 13.86.219.241, 13.86.219.234, 13.86.219.250, 13.86.219.248, 13.86.219.240, 13.86.219.226, 13.86.219.227, 13.86.219.245, 13.86.219.229, 13.86.219.225, 13.86.219.246, 13.86.219.243, 13.86.219.242, 13.86.219.224, 57.154.150.43, 52.159.213.129, 52.159.213.130, 57.154.150.44, 48.211.16.6, 57.152.118.9, 48.211.15.75, 57.152.118.10 |
| US2 | 13.68.76.47, 20.36.222.59, 20.36.222.60, 40.67.152.91, 40.67.154.160, 40.67.155.146, 40.67.159.55, 40.84.2.83, 40.84.4.93, 40.84.4.119, 52.184.165.82, 52.232.224.227, 52.232.225.84, 104.42.54.148, 104.46.116.211, 104.46.116.211, 104.46.121.72, 104.46.121.72, 104.46.122.189, 104.46.122.189, 20.57.54.192, 20.57.54.193, 20.57.54.194, 20.57.54.195, 20.57.54.196, 20.57.54.197, 20.57.54.198, 20.57.54.199, 20.57.54.200, 20.57.54.201, 20.57.54.202, 20.57.54.203, 20.57.54.204,20.57.54.205, 20.57.54.206, 20.57.54.207, 20.85.63.179, 20.85.63.177, 20.85.63.185, 20.85.63.183, 20.85.63.180, 20.85.63.184, 20.85.63.182, 20.85.63.178, 20.85.63.181, 20.85.63.186, 20.96.151.151, 20.96.151.147, 20.96.151.153, 20.96.151.149, 20.96.151.148, 20.96.151.145, 20.96.151.144, 20.96.151.146, 20.96.151.152, 20.96.151.150, 20.96.83.110, 20.96.87.32, 20.7.102.52, 20.22.87.7, 20.7.102.59, 20.7.101.234, 20.7.102.51, 20.7.102.40, 20.7.96.98, 20.7.102.54, 52.154.237.66,52.154.234.32, 20.12.128.213, 20.12.130.50, 20.12.130.20, 20.221.93.63, 20.12.128.239, 20.221.93.52 ,20.12.128.152, 20.12.130.57, 40.84.91.224, 40.84.91.225, 135.237.169.1, 40.84.96.29, 172.212.246.154, 172.212.242.240, 172.212.242.241, 172.212.208.1 |
| US3 | 13.68.76.47, 40.90.218.196, 40.90.218.197, 40.90.218.198, 40.90.218.203, 40.90.220.190, 40.90.220.196, 51.143.120.236, 51.143.120.242, 104.42.54.148, 52.156.123.128, 52.156.123.129, 52.156.123.130, 52.156.123.131, 52.156.123.132, 52.156.123.133, 52.156.123.134, 52.156.123.135, 52.156.123.136, 52.156.123.137, 52.156.123.138, 52.156.123.139, 52.156.123.140, 52.156.123.141, 52.156.123.142, 52.156.123.143, 20.115.249.168, 20.115.249.160, 20.115.249.161, 20.115.249.169,20.115.249.164, 20.115.249.166, 20.115.249.165, 20.115.249.170, 20.115.249.163, 20.115.249.167, 20.115.170.133, 20.115.170.129, 20.115.170.131, 20.115.170.128, 20.115.170.135, 20.115.170.137, 20.115.170.132, 20.115.170.136, 20.115.170.130, 20.115.170.134, 20.112.52.85, 20.112.52.87, 20.112.52.80, 20.112.52.83, 20.112.52.81, 20.112.52.82, 20.112.52.86, 20.112.52.88, 20.112.52.84, 20.112.52.89, 20.64.198.145, 20.64.198.151, 20.64.198.149, 20.64.198.146, 20.64.198.147,20.64.198.150, 20.64.198.148, 20.64.198.153, 20.64.198.144, 20.64.198.152, 20.115.170.117, 20.115.170.112, 20.115.170.113, 20.115.170.120, 20.115.170.114, 20.115.170.121, 20.115.170.116, 20.115.170.115, 20.115.170.118, 20.115.170.119, 20.190.20.133, 20.64.193.51, 20.99.133.17, 20.99.133.32, 20.99.133.43, 20.99.133.83, 20.99.132.218, 20.99.133.64, 20.99.133.71, 20.99.133.63, 20.69.33.38, 20.69.33.177, 20.165.241.40, 20.165.243.11, 20.165.243.57, 20.165.143.180, 20.165.240.158,20.165.143.148, 20.165.241.61, 20.165.240.156, 172.179.162.236, 52.183.56.43, 52.229.14.50, 52.229.14.55, 52.183.60.99, 52.229.14.79, 52.183.60.44, 52.191.128.12, 52.183.66.205, 52.229.14.25, 52.229.14.48, 52.229.14.72, 52.183.60.91, 52.229.14.29, 52.229.14.88, 52.183.56.41, 52.183.63.140, 52.229.14.39, 52.183.56.92, 52.229.14.86, 52.229.14.37, 52.229.14.70, 52.191.128.16, 52.229.14.59, 52.229.14.91, 52.229.14.32, 52.229.14.65, 172.179.218.192, 172.179.39.130, 172.179.39.97,172.179.39.129, 172.208.163.128, 172.215.249.0, 172.208.163.129, 172.215.249.1 |
| EU1 | 13.80.22.71, 13.95.29.177, 13.95.30.46, 40.67.219.133, 40.114.217.8, 40.114.217.8, 40.115.24.65, 40.115.24.65, 40.115.25.50, 40.115.25.50, 40.119.154.72, 51.105.55.62, 51.105.179.157, 51.137.200.32, 52.157.232.110, 52.157.233.92, 52.157.233.133, 52.157.238.58, 52.157.239.110, 52.174.56.180, 20.73.240.208, 20.73.240.209, 20.73.240.210, 20.73.240.211, 20.73.240.212, 20.73.240.213, 20.73.240.214, 20.73.240.215, 20.73.240.216, 20.73.240.217, 20.73.240.218, 20.73.240.219,20.73.240.220, 20.73.240.221, 20.73.240.222, 20.73.240.223, 20.101.177.19, 20.101.177.21, 20.101.177.18, 20.101.177.20, 20.101.177.17, 20.101.177.16, 20.101.177.23, 20.101.177.25, 20.101.177.22, 20.101.177.24, 20.101.177.27, 20.101.177.30, 20.101.177.31, 20.101.177.26, 20.101.177.28, 20.101.177.29, 20.101.250.216, 20.101.251.166, 20.23.198.95, 20.23.198.34, 20.23.198.132, 20.23.198.198, 20.23.199.120, 20.23.198.119, 20.23.198.195, 20.23.198.244, 20.166.184.39, 20.166.184.36,40.127.213.98, 40.127.213.99, 40.127.213.91, 40.127.213.90, 40.127.213.75, 40.127.213.67, 40.127.213.74, 40.127.213.66, 57.153.217.133, 57.153.217.131, 172.211.127.253, 57.153.217.27, 4.207.252.48, 4.207.252.49, 4.207.252.13, 4.207.252.50 |
| EU2 | 40.81.152.171, 40.81.152.172, 40.81.156.153, 40.81.156.154, 40.81.156.155, 40.81.156.156, 51.105.55.62, 51.137.200.32, 51.145.108.227, 51.145.108.250, 20.58.119.224, 20.58.119.225, 20.58.119.226, 20.58.119.227, 20.58.119.228, 20.58.119.229, 20.58.119.230, 20.58.119.231, 20.58.119.232, 20.58.119.233, 20.58.119.234, 20.58.119.235, 20.58.119.236, 20.58.119.237, 20.58.119.238, 20.58.119.239, 20.108.77.57, 20.108.77.54, 20.108.77.49, 20.108.77.53, 20.108.77.52, 20.108.77.55,20.108.77.51, 20.108.77.58, 20.108.77.50, 20.108.77.56, 20.26.34.120, 20.108.140.27, 20.108.139.189, 20.108.140.32, 20.108.140.44, 20.108.140.64, 20.108.139.112, 20.108.139.147, 20.108.139.131, 20.108.140.55, 20.108.139.199, 20.108.139.236, 20.108.139.172, 20.108.139.132, 20.108.139.213, 20.108.139.145, 20.26.179.11, 20.26.179.32, 4.234.34.182, 4.234.34.92, 4.234.34.186, 4.234.34.124, 4.234.34.202, 4.234.34.86, 4.234.34.91, 4.234.34.123, 20.254.173.207, 20.254.174.189,51.11.108.110, 51.11.108.92, 51.11.108.75, 51.11.108.101, 51.11.108.72, 51.11.108.103, 51.11.108.107, 51.11.108.85, 85.210.105.83, 85.210.105.64, 85.210.105.65, 85.210.105.82, 172.187.37.21, 172.187.37.24, 172.186.6.145, 172.187.37.23 |
| Gov US1 | 52.227.138.248, 52.227.142.192, 52.227.143.223, 20.141.237.150, 20.141.168.108, 20.141.229.90, 52.245.229.181, 20.141.169.206, 20.141.66.57, 52.245.248.176, 20.141.83.238, 52.235.172.25, 20.141.65.135, 20.141.168.228, 20.141.228.42, 20.141.229.9, 20.141.169.251, 20.141.70.136, 20.141.225.225, 20.158.9.149, 20.158.10.67, 20.158.10.226, 20.158.10.234, 20.158.11.18, 20.158.11.199, 20.158.11.236, 20.158.11.239, 20.158.11.244, 20.158.33.105, 20.158.33.122, 20.158.33.126,52.245.254.197, 52.243.227.26, 52.243.227.27, 52.243.227.32, 52.243.227.33, 52.243.227.48, 52.243.227.49, 52.243.227.66, 52.243.227.67, 52.243.227.72, 52.243.227.73, 52.243.227.80, 52.243.227.81, 52.243.227.96, 62.11.165.44, 20.140.131.96, 62.10.85.110, 62.11.49.221, 62.11.49.222, 62.11.49.224, 62.11.82.68, 20.159.108.184, 62.11.82.67, 20.159.106.34 |
| GCC | 52.227.23.181, 52.227.180.126, 20.141.235.17, 20.141.236.69, 52.245.248.46, 20.141.235.182, 52.245.248.186, 20.141.236.251, 20.141.238.58, 20.141.238.71, 52.245.248.137, 52.245.249.102, 20.141.236.184, 52.245.249.161, 20.141.236.160, 52.245.249.166, 52.245.249.194, 20.141.237.71, 52.245.212.156, 52.245.233.180, 20.141.93.154, 20.141.93.206, 20.141.94.107, 20.141.94.119, 20.141.94.127, 20.141.94.248, 20.141.95.95, 20.141.95.101, 20.141.95.166, 20.141.95.176, 20.141.143.35,20.141.143.56, 20.141.143.153, 52.243.225.220, 52.243.226.58, 52.243.226.194, 52.243.226.195, 52.243.226.216, 52.243.226.217, 52.243.226.230, 52.243.226.231, 52.243.231.139, 52.243.231.186, 52.243.231.212, 52.243.232.76, 52.245.182.218, 62.11.165.45, 52.227.23.181, 62.10.85.112, 62.10.85.113, 62.10.85.111, 62.10.85.116, 62.11.82.69, 20.159.108.185, 20.159.108.188, 62.11.78.146 |

### メール サーバー

既定のテンプレートと設定から通知を送信できるようにするには、これらの IP アドレスをスパム対策許可リストに追加します。 Defender for Cloud Apps専用の電子メール IP アドレスは次のとおりです。

- 65.55.234.192/26
- 207.46.50.192/26
- 65.55.52.224/27
- 94.245.112.0/27
- 111.221.26.0/27
- 207.46.200.0/27

### ログ コレクター

ログ コレクターを使用してクラウド検出機能を有効にし、organizationでシャドウ IT を検出するには、次の項目を開きます。

- ログ コレクターが、データ ソース用に構成された受信 FTP および Syslog トラフィックを受信できるようにします。
- ログ コレクターがポート 443 のDefender for Cloud Apps API (`<mytenant>.us2.cloudappsecurity.com` など) への送信トラフィックを開始し、ポート 53 (DNS サービス) にアクセスできるようにします。 テナント URL を見つけるには、「 データ センターを表示する」を参照してください。
- ログ コレクターがポート 443 でAzure BLOB ストレージへの送信トラフィックを開始できるようにします。

    | データ センター | URL |
    | --- | --- |
    | US1 | `https://adaprodconsole.blob.core.windows.net/` |
    | US2 | `https://prod03use2console1.blob.core.windows.net/` |
    | US3 | `https://prod5usw2console1.blob.core.windows.net/` |
    | EU1 | `https://prod02euwconsole1.blob.core.windows.net/` |
    | EU2 | `https://prod4uksconsole1.blob.core.windows.net/` |
    | Gov US1 | `https://gprd1usgvconsole1.blob.core.usgovcloudapi.net/` |
    | GCC | `https://gccm1usgvconsole1.blob.core.usgovcloudapi.net/` |

注:

- ファイアウォールで静的 IP アドレス アクセス リストが必要で、URL に基づく許可がサポートされていない場合は、ログ コレクターがポート 443 の [Microsoft Azure データセンター IP 範囲](https://www.microsoft.com/download/details.aspx?id=56519)への送信トラフィックを開始できるようにします。
- ログ コレクターを設定するときにプロキシを指定しなかった場合は、[[Azure TLS 証明書の変更](https://learn.microsoft.com/ja-jp/azure/security/fundamentals/tls-certificate-changes#will-this-change-affect-me)] ページに一覧表示されている URL に対してポート 80 で http 接続を許可する必要があります。 これは、Defender for Cloud Apps API に接続するときに証明書失効状態を確認するために使用されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/open-systems-integration"} -->
## Open Systems との統合 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/open-systems-integration
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、シームレスなクラウド検出と承認されていないアプリの自動ブロックのために、Microsoft Defender for Cloud Appsを Open Systems と統合する方法について説明します。

Defender for Cloud Appsと Open Systems の両方で作業する場合は、2 つの製品を統合して、セキュリティ クラウド検出エクスペリエンスを強化できます。 Open Systems は、スタンドアロンの Secure Web Gateway として、organizationのトラフィックを監視し、トランザクションをブロックするためのポリシーを設定できるようにします。 Defender for Cloud Appsとオープン システムを組み合わせると、次の機能が提供されます。

- クラウド検出のシームレスなデプロイ - Open Systems を使用してトラフィックをプロキシし、Defender for Cloud Appsに送信します。 これにより、クラウド検出を有効にするために、ネットワーク エンドポイントにログ コレクターをインストールする必要がなくなります。
- Open Systems のブロック機能は、Defender for Cloud Apps で未承認として設定したアプリに自動的に適用されます。

### 前提条件

始める前に、以下のライセンスを持っていることを確認してください:

- Microsoft Defender for Cloud Apps の有効なライセンス
- Open Systems Secure Web Gateway の有効なライセンス

### デプロイ

Defender for Cloud AppsとOpen Systemsの統合を展開するには、以下の手順に従ってください:

1. Open Systems のテクニカル アカウント マネージャーに問い合わせて、*Microsoft Cloud App Securityと Secure Web Gateway 構成ガイド*を入手して、製品を統合してください。
2. ネットワーク上で検出されたクラウド アプリを調査します。 詳細と調査手順については、「 [クラウド検出の操作](https://learn.microsoft.com/ja-jp/defender-cloud-apps/working-with-cloud-discovery-data)」を参照してください。
3. Defender for Cloud Appsで未承認として設定したアプリは、Open Systems によって取得され、自動的にブロックされます。 Open Systems Secure Web Gateway でアプリがブロックされるまでに最大 1 時間かかる場合があります。 アプリを **承認されていない**としてタグ付けした直後にブロックする必要がある場合は、Open Systems カスタマー サポートにお問い合わせください。 アプリの承認解除の詳細については、「アプリ [の承認/承認解除](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-discovery#sanctioningunsanctioning-an-app)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/ops-guide/ops-guide"} -->
## 運用ガイド - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide
- Service: defender-for-cloud-apps
- Article date: 2023-12-13
- Summary: この記事では、セキュリティ運用チームがセキュリティ アクティビティを計画および実行するのに役立つ運用上の推奨事項について説明します。

Microsoft Defender for Cloud Apps ドキュメントのこのセクションは、セキュリティ運用 (SOC) チームとセキュリティ管理者が、Microsoft Defender for Cloud Appsを使用して定期的なセキュリティ アクティビティを計画および実行するのに役立ちます。

### 前提条件

この記事のアクティビティでは、Defender for Cloud Appsをデプロイしたことを前提としています。 詳細については、「[Defender for Cloud Appsの基本的なセットアップ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/general-setup)」と[「Defender for Cloud Apps Ninja トレーニング](https://aka.ms/MDCANinjaTraining)」を参照してください。

### アクティビティリファレンス

次の表に、Defender for Cloud Appsで定期的に実行することをお勧めします。

| 頻度 | アクティビティ |
| --- | --- |
| **毎日** | - [アラートとインシデントを確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-daily#review-alerts-and-incidents) - [脅威検出データを確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-daily#review-threat-detection-data) - [アプリケーション ガバナンスを確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-daily#review-application-governance) - [条件付きアクセス アプリの制御を確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-daily#review-conditional-access-app-control) - [シャドウ IT - クラウド検出を確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-daily#review-shadow-it---cloud-discovery) - [クラウド検出ダッシュボードを確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-daily#review-the-cloud-discovery-dashboard) - [情報保護を確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-daily#review-information-protection) |
| **毎週** | - [SaaS セキュリティ体制の管理を確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-weekly#review-saas-security-posture-management) - [アプリ コネクタ、ログ コレクター、SIEM エージェントの正常性を確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-weekly#check-app-connectors-log-collectors-and-siem-agent-health) - [Microsoft Defender XDRで新しい変更を追跡する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-weekly#track-new-changes-in-microsoft-defender-xdr) - [ガバナンス ログを確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-weekly#review-the-governance-log) |
| **毎月** | - [ポリシー評価を確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-monthly#review-policy-assessments) - [アクティビティ ログを確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-monthly#review-activity-logs) |
| **アドホック** | - [Microsoft サービスの正常性を確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-ad-hoc#review-microsoft-service-health) - [高度なハンティング クエリを実行する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-ad-hoc#run-advanced-hunting-queries) - [ファイル検疫を確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-ad-hoc#review-file-quarantines) - [アプリのリスク スコアを確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-ad-hoc#review-app-risk-scores) - [クラウド検出データを削除する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-ad-hoc#delete-cloud-discovery-data) - [クラウド検出エグゼクティブ レポートを生成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-ad-hoc#generate-a-cloud-discovery-executive-report) - [クラウド検出スナップショットレポートを生成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-ad-hoc#generate-a-cloud-discovery-snapshot-report) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/ops-guide/ops-guide-ad-hoc"} -->
## アドホック運用ガイド - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-ad-hoc
- Service: defender-for-cloud-apps
- Article date: 2023-12-17
- Summary: この記事では、セキュリティ運用チームがセキュリティ アクティビティを計画および実行するのに役立つ、アドホックな運用に関する推奨事項について説明します。

この記事では、Microsoft Defender for Cloud Appsで実行することをお勧めする毎月の運用アクティビティの一覧を示します。

毎月のアクティビティは、環境やニーズに応じて、より頻繁に、または必要に応じて実行できます。

### Microsoft サービスの正常性を確認する

**場所**: 次の場所を確認します。

- Microsoft 365 管理センターで、[**正常性] &gt; サービス正常性**
- [Microsoft 365 サービス正常性の状態](https://status.office365.com/)
- X： https://twitter.com/MSFT365status

クラウド サービスで問題が発生している場合は、サポートを呼び出す前に、またはトラブルシューティングに時間を費やす前に、サービス正常性の更新プログラムを確認して、既知の問題であるかどうかを判断し、解決が進行中かどうかを判断することをお勧めします。

### 高度なハンティング クエリを実行する

**場所**: https://security.microsoft.comのMicrosoft Defender ポータルで、[**ハンティング] &gt; [高度なハンティング**] を選択し、Defender for Cloud Apps データのクエリを実行します。

**ペルソナ**: SOC アナリスト

アクティビティ ログの確認と同様に、高度なハンティングは、カスタム検出またはアドホック クエリを使用して、脅威を事前に検出するスケジュールされたアクティビティとして使用できます。

高度なハンティングは、Microsoft Defenderで脅威を検出できる統合ツールです。 頻繁に使用されるクエリを保存して、手動による脅威の検出と修復を高速化することをお勧めします。

次のサンプル クエリは、Defender for Cloud Apps データのクエリを実行するときに役立ちます。

#### *Office - FileDownloaded イベント レコードを*検索する

```kusto
CloudAppEvents
| where ActionType == "FileDownloaded"
| extend FileName = RawEventData.SourceFileName, Site = RawEventData.SiteUrl, FileLabel = RawEventData.SensitivityLabelId, SiteLabel = RawEventData.SiteSensitivityLabelId
| project Timestamp,AccountObjectId,ActionType,Application,FileName,Site,FileLabel,SiteLabel
```

#### *Office - MailItemsAccessed Details レコードを*検索する

```kusto
CloudAppEvents
| where ActionType == "MailItemsAccessed" //Defines the action type we want to filter on 16
| extend Folders = RawEventData.Folders[0] //Set variable and then use the index to trim the [] to data can be accessed
| extend MailboxPath = Folders.Path //set a variable for the path
| mv-expand Folders.FolderItems //expand the list of items because some entries might contain multiple items which were accessed
| extend MessageIDs = tostring(Folders_FolderItems.InternetMessageId) //extend and then convert to string so table can be joined
| join EmailEvents on $left.MessageIDs == $right.InternetMessageId //join the email events table to access subject and mailbox information
| project Timestamp,AccountType,AccountDisplayName,AccountObjectId,UserAgent,IPAddress,CountryCode,City,ISP,NetworkMessageId,MailboxPath,Subject,SenderFromAddress,RecipientEmailAddress
| sort by Timestamp desc
```

#### *抽出アクティビティ オブジェクト* レコードを検索する

```kusto
CloudAppEvents
| take 100
| mv-expand(ActivityObjects)
| evaluate bag_unpack(ActivityObjects)
```

#### *Microsoft Entra IDを検索する - ロール レコードに追加する*

```kusto
CloudAppEvents
| where ActionType in ("Add member to role.") 
| extend FirstElement = ActivityObjects[0], SecondElement = ActivityObjects[1], ThirdElement = ActivityObjects[2]
| extend Type = FirstElement.ServiceObjectType, RoleName = FirstElement.Name,  UserAddedName = SecondElement.Name, UserAddedId = SecondElement.Id
| project Timestamp,Type,ActionType,RoleName,UserAddedName,UserAddedId,AccountId,Account DisplayName
```

#### *Microsoft Entra IDの検索 - グループレコードの追加*

```kusto
CloudAppEvents
| where ActionType in ("Add member to group.") and AccountType == "Regular"
| extend SecondElement = RawEventData.ModifiedProperties[1]
| extend UserAddedId = RawEventData.ObjectId, GroupName = 
SecondElement.NewValue
| project Timestamp, ActionType,UserAddedId,PerformedBy = 
AccountDisplayName,GroupName
```

### ファイル検疫を確認する

**場所**: [Microsoft Defender ポータル](https://security.microsoft.com)で、[**クラウド アプリ] &gt; [ファイル**] を選択します。 **Quarantined** = True の項目を照会**します**。

**ペルソナ**: コンプライアンス管理者

Defender for Cloud Appsを使用して、クラウドに格納されている不要なファイルを検出し、脆弱なままにします。 管理検疫を使用して脅威を引き起こすファイルをロックダウンして、トラック内でそれらを停止する即時のアクションを実行します。 管理検疫は、クラウド内のファイルを保護し、問題を修復し、将来のリークが発生するのを防ぐのに役立ちます。

検疫管理ファイルは、アラート調査の一環として確認される場合があり、ガバナンスとコンプライアンス上の理由から検疫されたファイルを管理することが必要になる場合があります。

詳細については、「 [検疫のしくみについて](https://learn.microsoft.com/ja-jp/defender-cloud-apps/use-case-admin-quarantine#understand-how-quarantine-works)」を参照してください。

### アプリのリスク スコアを確認する

**場所**: [Microsoft Defender ポータル](https://security.microsoft.com)で、[**クラウド アプリ] &gt; [クラウド アプリ カタログ**] を選択します。

**ペルソナ**: コンプライアンス管理者

クラウド アプリ カタログは、規制認定、業界標準、ベスト プラクティスに基づいて、クラウド アプリのリスクを評価します。 環境内の各アプリのスコアを確認して、会社の規制と一致していることを確認することをお勧めします。

アプリのリスク スコアを確認した後、スコアを変更する要求を送信したり、 **Cloud Discovery &gt; スコア メトリック**でリスク スコアをカスタマイズしたりできます。

詳細については、「 [クラウド アプリを検索し、リスク スコアを計算](https://learn.microsoft.com/ja-jp/defender-cloud-apps/risk-score)する」を参照してください。

### クラウド検出データを削除する

**場所**: [Microsoft Defender ポータル](https://security.microsoft.com)で、**Cloud Discovery &gt; [クラウド アプリ&gt;設定] &gt; [データの削除] を選択します**。

**ペルソナ**: コンプライアンス管理者

次のシナリオでは、クラウド検出データを削除することをお勧めします。

- 古いログ ファイルを手動でアップロードしていて、古いデータが結果に影響を与えるのを望まない場合。
- 新しいカスタム データ ビューで、古いファイルを含むすべてのログ ファイル データにイベントを含める場合。 カスタム データ ビューは、その時点以降に使用可能な新しいデータにのみ適用されるため、古いデータを削除し、カスタム データ ビューに含めるためにもう一度アップロードすることをお勧めします。
- 多くのユーザーまたは IP アドレスがしばらくオフラインになった後に再び作業を開始したら、古いデータを削除して、新しいアクティビティが異常と識別されるのを防ぎ、誤検知違反が発生します。

詳細については、「 [クラウド検出データの削除](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-apps#deleting-cloud-discovery-data)」を参照してください。

### クラウド検出エグゼクティブ レポートを生成する

**場所**: [Microsoft Defender ポータル](https://security.microsoft.com)で、[**Cloud apps &gt; Cloud Discovery &gt; Dashboard &gt; Actions]** を選択します

**ペルソナ**: コンプライアンス管理者

クラウド検出エグゼクティブ レポートを使用して、organization全体で使用されるシャドウ IT の概要を確認することをお勧めします。 クラウド検出エグゼクティブ レポートは、潜在的なリスクの上位を特定し、リスクが解決されるまでリスクを軽減および管理するためのワークフローを計画するのに役立ちます。

詳細については、「 [クラウド検出エグゼクティブ レポートを生成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-apps#generate-a-cloud-discovery-executive-report)」を参照してください。

### クラウド検出スナップショットレポートを生成する

**場所**: [Microsoft Defender ポータル](https://security.microsoft.com)で、[**Cloud apps &gt; Cloud Discovery &gt; Dashboard &gt; Actions]** を選択します

**ペルソナ**: セキュリティとコンプライアンスの管理者

まだログを持っておらず、表示される可能性のあるサンプルを表示する場合は、サンプル ログ ファイルをダウンロードします。

詳細については、「[クラウド検出レポートスナップショット作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/create-snapshot-cloud-discovery-reports)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/ops-guide/ops-guide-daily"} -->
## 毎日の運用ガイド - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-daily
- Service: defender-for-cloud-apps
- Article date: 2026-11-16
- Summary: この記事では、セキュリティ運用チームがセキュリティ アクティビティを計画および実行するのに役立つ、毎日の運用に関する推奨事項について説明します。

この記事では、Defender for Cloud Appsで実行することをお勧めする毎日の運用アクティビティの一覧を示します。

### アラートとインシデントを確認する

アラートとインシデントは、セキュリティ運用 (SOC) チームが毎日確認する必要がある最も重要な項目の 2 つです。

- インシデントとアラートをMicrosoft Defender XDRの[インシデント キュー](https://security.microsoft.com/incidents)から定期的にトリアージし、重大度の高いアラートと中程度のアラートを優先します。
- SIEM システムを使用している場合は、通常、SIEM システムがトリアージの最初の停止です。 SIEM システムでは、追加のログと SOAR 機能により多くのコンテキストが提供されます。 次に、アラートまたはインシデント タイムラインをより深く理解するには、Microsoft Defender XDRを使用します。

#### Microsoft Defenderからインシデントをトリアージする

場所:Defender ポータルで「インシデント&アラート」を選択します。

**ペルソナ**:SOCアナリスト

**事案のトリアージを行う際**:

1. インシデント ダッシュボードで、次の項目をフィルター処理します。

    | Filter | 値 |
    | --- | --- |
    | **状態** | 新規、進行中 |
    | **重症度** | 高、中、低 |
    | **サービスソース** | すべてのサービス ソースをオンのままにします。 すべてのサービス ソースをチェックしたままにすると、最も忠実度の高いアラートが一覧表示され、他のMicrosoft Defenderワークロードでの相関関係が示されます。 **[Defender for Cloud Apps**] を選択すると、Defender for Cloud Appsから特別に取得された項目が表示されます。 |
2. 各インシデントを選択して、すべての詳細を確認します。 インシデント内のすべてのタブ、アクティビティ ログ、高度なハンティングを確認します。

    インシデントの [ **証拠と応答** ] タブで、各証拠項目を選択します。 [&gt;] オプション メニューを選択し、必要に応じて [**アクティビティ ログ**] または **[Go hunt**] を選択します。
3. インシデントをトリアージします。 インシデントごとに、[インシデントの **管理** ] を選択し、次のいずれかのオプションを選択します。

    - **真陽性**
    - **偽陽性**
    - **情報提供型、期待される活動**

    真のアラートの場合は、治療の種類を指定して、セキュリティ チームが脅威パターンを確認し、organizationをリスクから守るのに役立ちます。
4. アクティブな調査を開始する準備ができたら、インシデントをユーザーに割り当て、インシデントの状態を **[進行中**] に更新します。
5. インシデントが修復されたら、それを解決して、リンクされたすべてのアクティブなアラートを解決します。

詳細については、以下を参照してください:

- [Microsoft Defender でインシデントの優先順位をつける](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/incident-queue)
- [Microsoft Defender でアラートを調査する](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/investigate-alerts)
- [インシデント対応プレイブック](https://learn.microsoft.com/ja-jp/security/operations/incident-response-playbooks)
- [異常検出アラートを調査する方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-anomaly-alerts)
- [アプリガバナンスアラートを管理する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-manage-alerts)
- [脅威検出アラートを調査する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-anomaly-detection-alerts)

#### SIEM システムからインシデントをトリアージする

**ペルソナ**:SOCアナリスト

**前提条件**:SIEMシステムに接続されている必要があり、Microsoft Sentinelとの統合を推奨します。 詳細については、以下を参照してください:

- [Microsoft Sentinel 統合(Preview)](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem-sentinel)
- [Microsoft Defender XDRからMicrosoft Sentinelへデータを接続する](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-microsoft-365-defender)
- [一般的な SIEM 統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem)

Microsoft DefenderとMicrosoft Sentinelを統合すると、すべてのMicrosoft Defender インシデントをMicrosoft Sentinelにストリーミングし、両方のポータル間で同期を維持できます。 Microsoft SentinelのMicrosoft Defenderインシデントには、関連するすべてのアラート、エンティティ、関連情報が含まれており、事前調査をトリアージして実行するのに十分なコンテキストが提供されます。

Microsoft Sentinelに入ると、インシデントはMicrosoft Defenderと同期され、調査で両方のポータルの機能を使用できるようになります。

- Microsoft Defender XDR用Microsoft Sentinelのデータ コネクタをインストールするときは、必ず Microsoft Defender for Cloud Apps オプションを含めます。
- [ストリーミング API](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/streaming-api) を使用してイベント ハブにデータを送信することを検討します。この API は、イベント ハブ コネクタを使用して任意のパートナー SIEM を介して使用したり、Azure Storage に配置したりできます。

詳細については、以下を参照してください:

- [Microsoft Defender XDR と Microsoft Sentinel の統合](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-365-defender-sentinel-integration)
- [Microsoft Sentinel でインシデントをナビゲートし調査する](https://learn.microsoft.com/ja-jp/azure/sentinel/investigate-incidents)
- [脅威を検出するためのカスタム分析ルールを作成する](https://learn.microsoft.com/ja-jp/azure/sentinel/detect-threats-custom)

### 脅威検出データを確認する

**どこ:**[Microsoft Defender ポータル](https://security.microsoft.com)で、以下を選択します:

- **インシデントとアラート**
- **クラウドアプリ &gt; ポリシー &gt; ポリシー管理 &gt; 脅威検出**
- **クラウドアプリ &gt; Oauthアプリ**

**ペルソナ**:セキュリティ管理者およびSOCアナリスト

クラウド アプリの脅威検出では、多くの SOC アナリストが毎日のアクティビティに焦点を当て、異常な動作を示すリスクの高いユーザーを特定します。

Defender for Cloud Apps脅威検出では、Microsoft の脅威インテリジェンスとセキュリティ調査データが使用されます。 アラートはDefender ポータルで使用でき、定期的にトリアージする必要があります。

セキュリティ管理者と SOC アナリストがアラートを処理する場合、次の主要な種類の脅威検出ポリシーを処理します。

- [活動方針](https://learn.microsoft.com/ja-jp/defender-cloud-apps/user-activity-policies)
- [異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)
- [OAuth ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-permission-policy) および [アプリガバナンスポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-manage-app-governance)

**ペルソナ**:セキュリティ管理者

前提条件の処理など、organizationで必要な脅威保護ポリシーを必ず作成してください。

### アプリケーション ガバナンスを確認する

**どこ:**[Microsoft Defender ポータル](https://security.microsoft.com)で、以下を選択します:

- **インシデントとアラート**
- **インシデント&アラート / アプリガバナンス**

**ペルソナ**:SOCアナリスト

アプリ ガバナンスでは、OAuth アプリの詳細な可視性と制御が提供されます。 アプリ ガバナンスは、オンプレミスやクラウド インフラストラクチャにデプロイされたアプリを悪用する高度なキャンペーンに対処し、特権エスカレーション、横移動、およびデータ流出の出発点を確立するのに役立ちます。

アプリ ガバナンスは、Defender for Cloud Appsと共に提供されます。 アラートは、Defender ポータルでも使用でき、定期的にトリアージする必要があります。

詳細については、以下を参照してください:

- [ディスカバリーアラート](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-anomaly-detection-alerts#discovery-alerts)
- [あらかじめ定義されたアプリポリシーアラートを調査する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-investigate-predefined-policies)
- [リスクの高い OAuth アプリを調査し、修正する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-risky-oauth)

#### アプリ ガバナンスの概要ページを確認する

**どこ:**[Microsoft Defender ポータル](https://security.microsoft.com)で、以下を選択します:

- **インシデントとアラート**
- **クラウドアプリ &gt; アプリガバナンス &gt; 概要**

**ペルソナ**:SOCアナリストおよびセキュリティ管理者

アプリとインシデントのコンプライアンス体制を毎日迅速に評価することをお勧めします。 たとえば、次の詳細をチェックします。

- 特権を超えるアプリまたは高い特権を持つアプリの数
- 未確認の発行元を持つアプリ
- Graph APIを使用してアクセスされたサービスとリソースのデータ使用量
- 最も一般的な秘密度ラベルを持つデータにアクセスしたアプリの数
- Microsoft 365 サービス全体で秘密度ラベルの有無にかかわらずデータにアクセスしたアプリの数
- アプリ ガバナンス関連のインシデントの概要

レビューするデータに基づいて、新しいポリシーを作成したり、アプリ ガバナンス ポリシーを調整したりできます。

詳細については、以下を参照してください:

- [インシデントとアラートを表示・管理する](https://learn.microsoft.com/ja-jp/defender-xdr/mto-incidents-alerts)
- [アプリガバナンスでアプリ詳細を表示する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps)
- [アプリガバナンスでアプリポリシーを作成します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-app-policies-create)。

#### OAuth アプリ データを確認する

**どこ:**[Microsoft Defender ポータル](https://security.microsoft.com)で、以下を選択します:

- **インシデントとアラート**
- **クラウドアプリ&gt;アプリガバナンス&gt; Microsoft 365**

OAuth 対応アプリの一覧を、関連するアプリのメタデータと使用状況データと共に毎日チェックすることをお勧めします。 アプリを選択すると、より深い分析情報と情報が表示されます。

アプリガバナンスは、機械学習ベースの検出アルゴリズムを使用して Microsoft Defender テナント内の異常なアプリ挙動を検出し、あなたが確認・調査・解決できるアラートを生成します。 この組み込みの検出機能を超えて、一連の既定のポリシー テンプレートを使用したり、他のアラートを生成する独自のアプリ ポリシーを作成したりできます。

詳細については、以下を参照してください:

- [インシデントとアラートを表示・管理する](https://learn.microsoft.com/ja-jp/defender-xdr/mto-incidents-alerts)
- [アプリガバナンスでアプリ詳細を表示する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps)
- [アプリの詳細情報を取得](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps#get-detailed-information-about-an-app)

#### アプリ ガバナンス ポリシーの作成と管理

**どこ:**[Microsoft Defenderポータル](https://security.microsoft.com)で、**クラウドアプリ&gt;アプリガバナンス&gt;ポリシー**を選択します。

**ペルソナ**:セキュリティ管理者

定期的な詳細な可視性と制御のために、OAuth アプリを毎日チェックすることをお勧めします。 機械学習アルゴリズムに基づいてアラートを生成し、アプリ ガバナンス用のアプリ ポリシーを作成します。

詳細については、以下を参照してください:

- [アプリガバナンスでアプリポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-app-policies-create)
- [アプリポリシーを管理する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-app-policies-create#manage-app-policies)

### 条件付きアクセス アプリの制御を確認する

**どこ:**[Microsoft Defender ポータル](https://security.microsoft.com)で、以下を選択します:

- **インシデントとアラート**
- **クラウドアプリ &gt; ポリシー &gt; ポリシー管理 &gt; 条件付きアクセス**

条件付きアクセス アプリ制御を構成するには、[条件付きアクセス アプリ制御**] &gt; [クラウド アプリ&gt;設定]** を選択します

**ペルソナ**:セキュリティ管理者

条件付きアクセス アプリ制御を使用すると、アクセス ポリシーとセッション ポリシーに基づいて、ユーザー アプリのアクセスとセッションをリアルタイムで監視および制御できます。

生成されたアラートは、Defender ポータルで使用でき、定期的にトリアージする必要があります。

既定では、アクセス ポリシーやセッション ポリシーはデプロイされていないため、関連するアラートは使用できません。 アクセスとセッション制御を操作するために任意の Web アプリをオンボードできます。Microsoft Entra IDアプリは自動的にオンボードされます。 organizationに必要に応じて、セッション ポリシーとアクセス ポリシーを作成することをお勧めします。

詳細については、以下を参照してください:

- [インシデントとアラートを表示・管理する](https://learn.microsoft.com/ja-jp/defender-xdr/mto-incidents-alerts)
- [Microsoft Defender for Cloud Apps の条件付きアクセスアプリコントロールでアプリを保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)
- [管理されていない、またはリスクの高いデバイスへの機密データのダウンロードをブロックし保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)
- [リアルタイムのセッションコントロールを適用して外部ユーザーとのコラボレーションを確実にします](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)

**ペルソナ**:SOC管理者

条件付きアクセス アプリ制御アラートを毎日確認し、アクティビティ ログを確認することをお勧めします。 ソース、アクセス制御、セッション制御によってアクティビティ ログをフィルター処理します。

詳細については、「アラートとインシデントを確認する」を参照してください。

### シャドウ IT - クラウド検出を確認する

**どこ:**[Microsoft Defender ポータル](https://security.microsoft.com)で、以下を選択します:

- **インシデントとアラート**
- **クラウドアプリ &gt; クラウドディスカバリー/クラウドアプリカタログ**
- **クラウドアプリ &gt; ポリシー &gt; ポリシー管理 &gt; シャドウIT**

**ペルソナ**:セキュリティ管理者

Defender for Cloud Apps は、31,000 を超えるクラウド アプリのクラウド アプリ カタログに対してトラフィック ログを分析します。 アプリは、クラウドの使用、シャドウ IT、およびシャドウ IT がorganizationに与えるリスクを継続的に可視化するために、90 を超えるリスク要因に基づいてランク付けされ、スコア付けされます。

クラウド検出に関連するアラートは、Defender ポータルで入手でき、定期的にトリアージする必要があります。

リスク スコア、カテゴリ、毎日のトラフィックやダウンロードされたデータなどのアプリの動作など、特定の条件に基づいて新しく検出されたアプリのアラートとタグ付けを開始するアプリ検出ポリシーを作成します。

ヒント

Defender for Cloud AppsをMicrosoft Defender for Endpointと統合して、企業ネットワークやセキュリティで保護されたゲートウェイ以外のクラウド アプリを検出し、エンドポイントにガバナンス アクションを適用することをお勧めします。

詳細については、以下を参照してください:

- [インシデントとアラートを表示・管理する](https://learn.microsoft.com/ja-jp/defender-xdr/mto-incidents-alerts)
- [クラウド検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/policies-cloud-discovery)
- [クラウド検出ポリシーの作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-policies)
- [クラウドディスカバリーの設定](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery)
- [クラウドアプリを発見し、評価する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#discover-and-assess-cloud-apps)

**ペルソナ**:セキュリティおよびコンプライアンス管理者、SOCアナリスト

検出されたアプリが多数ある場合は、フィルター処理オプションを使用して、検出されたアプリの詳細を確認できます。

詳細については、「[Microsoft Defender for Cloud Appsで検出されたアプリのフィルターとクエリ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-app-queries)」を参照してください。

### クラウド検出ダッシュボードを確認する

**場所**:[Microsoft Defenderポータル](https://security.microsoft.com)で、**ダッシュボード&gt;クラウド検出&gt;クラウドアプリ**を選択します。

**ペルソナ**:セキュリティおよびコンプライアンス管理者、SOCアナリスト

クラウド検出ダッシュボードを毎日確認することをお勧めします。 クラウド検出ダッシュボードは、organizationでのクラウド アプリの使用方法に関するより多くの洞察を提供するように設計されており、使用されているアプリの子、開いているアラート、organization内のアプリのリスク レベルの概要をひとめで確認できます。

**クラウドディスカバリーダッシュボードで**:

1. ページの上部にあるウィジェットを使用して、クラウド アプリの全体的な使用状況を把握します。
2. 関心に応じて、ダッシュボード グラフをフィルター処理して特定のビューを生成します。 以下に例を示します。

    - 特に承認されたアプリに対して、組織で使用されるアプリの上位カテゴリについて理解します。
    - 検出されたアプリのリスク スコアを確認します。
    - ビューをフィルター処理して、特定のカテゴリの上位アプリを表示します。
    - 上位のユーザーと IP アドレスを表示して、organizationでクラウド アプリの最も主要なユーザーであるユーザーを特定します。
    - 世界地図上のアプリ データを表示して、検出されたアプリが地理的な場所によってどのように広がっているかを理解します。

環境内で検出されたアプリの一覧を確認した後、安全なアプリ (*承認された* アプリ) を承認するか、不要なアプリ (*承認されていない* アプリ) を禁止するか、カスタム タグを適用して、環境をセキュリティで保護することをお勧めします。

また、環境内で検出される前に、クラウド アプリ カタログで利用可能なアプリにタグを事前に確認して適用することもできます。 これらのアプリケーションの管理を支援するには、特定のタグによってトリガーされる関連するクラウド検出ポリシーを作成します。

詳細については、以下を参照してください:

- [ディスカバリーデータの扱い方](https://learn.microsoft.com/ja-jp/defender-cloud-apps/working-with-cloud-discovery-data)
- [発見されたアプリの操作](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-apps)

ヒント

環境の構成によっては、シームレスで自動化されたブロック、またはMicrosoft Defender for Endpointによって提供される*警告と教育*機能の恩恵を受ける場合があります。 詳細については、「[Microsoft Defender for EndpointとMicrosoft Defender for Cloud Appsの統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)」を参照してください。

### 情報保護を確認する

**どこ:**[Microsoft Defender ポータル](https://security.microsoft.com)で、以下を選択します:

- **インシデントとアラート**
- **クラウドアプリ &gt; ファイル**
- **クラウドアプリ &gt; ポリシー &gt; ポリシー管理 &gt; 情報保護**

**ペルソナ**:セキュリティおよびコンプライアンス管理者、SOCアナリスト

Defender for Cloud Appsファイル ポリシーとアラートを使用すると、さまざまな自動プロセスを適用できます。 継続的なコンプライアンス スキャン、法的電子情報開示タスク、公開されている機密コンテンツのデータ損失保護 (DLP) など、情報保護を提供するポリシーを作成します。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 ファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

アラートとインシデントのトリアージに加えて、SOC チームが追加のプロアクティブなアクションとクエリを実行することをお勧めします。 [**クラウド アプリ &gt; ファイル]** ページで、次の質問をチェックします。

- 誰もがリンクなしでアクセスできるように、パブリックに共有されるファイルの数はいくつですか?
- 送信共有を使用してファイルを共有しているパートナーはどれですか?
- 機密性の高い名前を持つファイルはありますか?
- 他のユーザーの個人用アカウントと共有されているファイルはありますか?

これらのクエリの結果を使用して、既存のファイル ポリシーを調整するか、新しいポリシーを作成します。

詳細については、以下を参照してください:

- [インシデントとアラートを表示・管理する](https://learn.microsoft.com/ja-jp/defender-xdr/mto-incidents-alerts)
- [情報保護方針](https://learn.microsoft.com/ja-jp/defender-cloud-apps/policies-information-protection)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/ops-guide/ops-guide-monthly"} -->
## 月次運用ガイド - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-monthly
- Service: defender-for-cloud-apps
- Article date: 2023-12-13
- Summary: この記事では、セキュリティ運用チームがセキュリティ アクティビティを計画および実行するのに役立つ月単位の運用上の推奨事項について説明します。

この記事では、Microsoft Defender for Cloud Appsで実行することをお勧めする毎月の運用アクティビティの一覧を示します。

毎月のアクティビティは、環境やニーズに応じて、より頻繁に、または必要に応じて実行できます。

### ポリシー評価を確認する

**場所**: [Microsoft Defender ポータル](https://security.microsoft.com)で、[**クラウド アプリ] &gt; [ポリシー] &gt; [ポリシー管理**] を選択します

**ペルソナ**: セキュリティとコンプライアンスの管理者

ポリシーを確認し、必要な更新を行って、organizationに適していることを確認します。

- **誤検知率と良性の真陽性率を確認し、レートが高すぎるポリシーを調整します**。 たとえば、新しい企業 IP アドレスがDefender for Cloud Apps設定で適切に構成されていることを確認して、旅行の誤検知を回避します。
- **ビジネス ニーズを確認し、カスタム ポリシーの要件を評価します**。 たとえば、各ポリシーによって検出された脅威は引き続き関連していますか? それとも、その脅威を検出するための新しい組み込みのソリューションはありますか?
- **古いアラートをクリアします**。 以下に例を示します。

    1. 過去 6 か月間のアラートを表示します。 *解決済*みとしてマークされているアラートを除外し、同様のアラートをグループ化して表示を簡単にします。
    2. 表示される各アラートがアドレス指定されていない理由を確認します。
    3. アラートが問題のない場合は、アラートを無視し、必要に応じてポリシーを調整します。

詳細については、「 [ポリシーを使用してクラウド アプリを制御する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies)」を参照してください。

### アクティビティ ログを確認する

**場所**: [Microsoft Defender ポータル](https://security.microsoft.com)の [**クラウド アプリ**] で、[**アクティビティ ログ**] を選択します。

**ペルソナ**: セキュリティとコンプライアンスの管理者

アラートと脅威調査の一環として、アクティビティ ログを頻繁に確認します。 複数の検索や同じユーザーによるサインインなど、同じエンティティによるアクティビティを繰り返す場合は、アクティビティ ログを毎月見直してチェックすることをお勧めします。

1. 失敗したサインイン、特権の削除または割り当てなど、アクティビティの種類別にピボット結果。
2. アクティビティをアプリまたはユーザーに絞り込みます。
3. 結果を使用して、より緊密に監視し、潜在的な脅威に対応するのに役立つ新しいポリシーを作成します。

詳細については、「 [アクティビティ クエリ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters-queries#activity-queries)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/ops-guide/ops-guide-weekly"} -->
## 週単位の運用ガイド - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/ops-guide/ops-guide-weekly
- Service: defender-for-cloud-apps
- Article date: 2023-11-28
- Summary: この記事では、セキュリティ運用チームがセキュリティ アクティビティを計画および実行するのに役立つ、毎週の運用に関する推奨事項について説明します。

この記事では、Microsoft Defender for Cloud Appsで実行することをお勧めする週単位の運用アクティビティを示します。

### SaaS セキュリティ体制の管理を確認する

**場所**: [Microsoft Defender ポータル](https://security.microsoft.com)で、[Secure Score]\(**セキュリティ スコア\**) を選択します。

**ペルソナ**: セキュリティとコンプライアンスの管理者、SOC アナリスト

Microsoft Defender for Cloud Appsの SaaS Security Posture Management (SSPM) 機能を使用すると、より詳細な可視性を取得し、SaaS アプリの構成ミスを自動的に特定し、それらの構成ミスを修復して組織のセキュリティを向上させることができます。

Defender for Cloud Apps SSPM 機能はMicrosoft Defenderに統合されているため、セキュリティ チームは、Microsoft セキュア スコアを使用して企業全体の全体的なセキュリティ体制を確認できます。

製品ごとのセキュリティ スコアの推奨事項を表示するには、Microsoft Defender XDRで [**Secure Score**&gt;**Recommended actions**] を選択し、一覧を**製品**別にグループ化します。

### アプリ コネクタ、ログ コレクター、SIEM エージェントの正常性を確認する

**場所**: [Microsoft Defender ポータル](https://security.microsoft.com)で、[**設定] &gt; [クラウド アプリ]** を選択します。

**ペルソナ**: セキュリティとコンプライアンスの管理者、SOC アナリスト

コネクタ、エージェント、またはログ コレクターが失敗し、Defender for Cloud Apps管理者に通知を送信できない場合、システム アラートが発生します。 アプリ コネクタ、ログ コレクター、SIEM エージェントの正常性を監視するために、システム アラートを定期的に確認することをお勧めします。

SIEM エージェントを使用している場合は、システム アラートを SIEM システムに直接送信できます。 Microsoft Defender XDRで、[**システム &gt; SIEM エージェント&gt;クラウド アプリ&gt;設定]** を選択し、[SIEM エージェントを構成します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem)。 [ **データ型]** セクションで [ **アラート**] を選択し、[ **アラートの種類] フィルター** にシステム アラートが含まれていることを確認します。

また、次の設定を確認して、正しく最新の状態であることを確認することをお勧めします。

| 状態をチェック | Defender ポータルでチェックインする場所 |
| --- | --- |
| **アプリ コネクタ** | **クラウド アプリ &gt; 接続済みアプリ &gt; アプリ コネクタ &gt; 設定** |
| **条件付きアクセス アプリ制御アプリ** | **クラウド アプリ &gt; 条件付きアクセス アプリ &gt; 接続済みアプリ &gt; 設定** |
| **ログの自動アップロード** | **Cloud Discovery &gt;自動ログ アップロード&gt;クラウド アプリ&gt;設定** |
| **API トークン** | **システム &gt; API トークン&gt;クラウド アプリ&gt;設定** |

詳細については、以下を参照してください:

- [Microsoft Defender for Cloud Apps を使用してアプリを接続して可視性と制御を実現する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)
- [アプリの条件付きアクセス制御Microsoft Defender for Cloud Apps使用してアプリを保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)
- [継続的レポートのために自動ログ アップロードを構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)
- [API トークンの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/api-authentication)

### Microsoft Defender XDRで新しい変更を追跡する

**場所**: Microsoft 365 管理センターで、[**正常性] &gt; [メッセージ センター**] を選択します

**ペルソナ**: セキュリティ管理者

Microsoft 365 **メッセージ センター**を使用すると、新機能、計画メンテナンス、Defender for Cloud Apps環境に影響を与える可能性があるその他の重要なお知らせなど、今後の変更を追跡できます。

詳細については、「[Microsoft 365 メッセージ センターの新機能と変更された機能を追跡する](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/message-center)」を参照してください。

### ガバナンス ログを確認する

**場所**: [Microsoft Defender ポータル](https://security.microsoft.com)の [**クラウド アプリ**] で、[**ガバナンス ログ**] を選択します。

**ペルソナ**: セキュリティとコンプライアンスの管理者

ガバナンス ログには、手動タスクと自動タスクの両方を含め、Defender for Cloud Appsを実行するように構成した各タスクの状態レコードが表示されます。 これらのタスクには、ポリシーで構成されたタスク、ファイルとユーザーに対して設定したガバナンス アクション、およびDefender for Cloud Appsに設定したその他のアクションが含まれます。

詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/policies-cloud-discovery"} -->
## クラウド検出ポリシー - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/policies-cloud-discovery
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Defender for Cloud Appsでのクラウド検出を開始して、シャドウ IT を可視化し、組織全体のクラウド アプリの使用状況を分析します。

この記事では、クラウド検出を使用して組織全体のシャドウ IT を可視化するために、Defender for Cloud Apps の使用を開始する方法の概要を説明します。

Defender for Cloud Appsを使用すると、organizationの環境で使用されているクラウド アプリを検出して分析できます。 クラウド検出ダッシュボードには、環境内で実行されているすべてのクラウド アプリが表示され、機能とエンタープライズの準備によって分類されます。 アプリごとに、関連付けられているユーザー、IP アドレス、デバイス、トランザクションを検出し、エンドポイント デバイスにエージェントをインストールすることなくリスク評価を行います。

### 新しい大量または広範なアプリの使用を検出する

ユーザー数やorganization内のトラフィック量の観点から、使用頻度の高い新しいアプリを検出します。

#### 前提条件

「継続的なレポートの自動ログ アップロードを構成する」の説明に従って、継続的なクラウド検出[レポートの自動ログ アップロードを構成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)するか、「Microsoft Defender for Endpointと統合する」で説明されているように、Defender for Endpoint とのDefender for Cloud Apps統合を有効にします[Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)。

#### 大量のアプリ検出ポリシーを作成する

新しい大量または人気のあるアプリを検出するためのポリシーを作成するには、次の手順を実行します。

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **アプリ検出ポリシー**を作成します。
2. [ **ポリシー テンプレート** ] フィールドで、[ **新しい大容量アプリ** ] または [ **新しい人気アプリ** ] を選択し、テンプレートを適用します。
3. 組織の要件を満たすようにポリシー フィルターをカスタマイズします。
4. アラートがトリガーされたときに実行されるアクションを構成します。

注:

アラートは、過去 180 日間に検出されなかった新しいアプリごとに 1 回生成されます。

### 新しい危険なアプリまたは準拠していないアプリの使用を検出する

セキュリティ標準を満たしていないクラウド アプリ内で、組織が露出する可能性を検出します。

#### 前提条件

「継続的なレポートの自動ログ アップロードを構成する」の説明に従って、継続的なクラウド検出[レポートの自動ログ アップロードを構成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)するか、「Microsoft Defender for Endpointと統合する」で説明されているように、Defender for Endpoint とのDefender for Cloud Apps統合を有効にします[Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)。

#### 危険なアプリ検出ポリシーを作成する

危険なアプリまたは非準拠のアプリの使用を検出するポリシーを作成するには、次の手順を実行します。

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **アプリ検出ポリシー**を作成します。
2. [ **ポリシー テンプレート** ] フィールドで、[ **新しい危険なアプリ** ] テンプレートを選択し、テンプレートを適用します。
3. **次のすべてに一致するアプリ** で、[リスク スコア](https://learn.microsoft.com/ja-jp/defender-cloud-apps/risk-score) スライダーとコンプライアンス リスク要因を設定して、アラートをトリガーするリスク レベルをカスタマイズし、組織のセキュリティ要件を満たすように他のポリシー フィルターを設定します。

    1. 省略可能: より意味のある検出を取得するには、アラートをトリガーするトラフィックの量をカスタマイズします。
    2. [ **次のすべてが同じ日に発生した場合にポリシーの一致をトリガーする** ] チェック ボックスをオンにします。
    3. 2,000 GB (またはその他) を超える **毎日のトラフィック** を選択します。
4. アラートがトリガーされたときに実行されるガバナンス アクションを構成します。 [**ガバナンス**] で、[**アプリを承認されていないものとしてタグ付け**する] を選択します。

    Important

    **[承認されていないとしてアプリにタグ付けする]** を選択すると、ポリシーに一致した場合に、そのアプリへのアクセスは自動的にブロックされます。
5. オプション: Secure Web Gateways で[Defender for Cloud Apps のネイティブ統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery)を適用して、アプリへのアクセスをブロックします。

### 承認されていないビジネス アプリの使用を検出する

承認されたビジネス対応アプリの代わりに、従業員が承認されていないアプリを引き続き使用するタイミングを検出できます。

#### 前提条件

- 「継続的なレポートの自動ログ アップロードを構成する」の説明に従って、継続的なクラウド検出[レポートの自動ログ アップロードを構成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)するか、「Microsoft Defender for Endpointと統合する」で説明されているように、Defender for Endpoint とのDefender for Cloud Apps統合を有効にします[Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)。

#### 承認されていないアプリ検出ポリシーを作成する

App Tagは、発見したアプリに割り当てるラベルで、ディスカバリーポリシーでフィルタリングやターゲットを絞り込むためのものです。 承認されていないビジネス アプリの使用を検出するには、次の手順を実行します。

1. クラウド アプリ カタログで、ビジネス向けアプリを検索し、 [カスタム アプリ タグ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-app-queries#creating-and-managing-custom-app-tags)でマークします。
2. 「 新しい大量または広範なアプリの使用状況を検出する」の手順に従います。
3. **アプリ タグ** フィルターを追加し、ビジネス対応アプリ用に作成したアプリ タグを選択します。
4. アラートがトリガーされたときに実行されるガバナンス アクションを構成します。 **ガバナンス**で、**アプリを非認可としてタグ付け**を選択します。

    Important

    タグ **アプリを非承認** として選択すると、ポリシーが一致すると自動的にアプリへのアクセスがブロックされます。
5. オプション: アプリへのアクセスをブロックするには、[Secure Web Gateways と Defender for Cloud Apps のネイティブ統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery)を使用します。

### 危険な OAuth アプリを検出する

Google ワークスペース、Microsoft 365、Salesforce などのアプリ内にインストールされている [OAuth](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-risky-oauth) アプリの可視性と制御を取得します。 高いアクセス許可を要求し、コミュニティでまれに使用する OAuth アプリは危険と見なされる場合があります。

#### 前提条件

Google ワークスペース、Microsoft 365、または Salesforce アプリが [アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されている必要があります。

#### 危険な OAuth アプリ ポリシーを作成する

危険な OAuth アプリを検出するためのポリシーを作成するには、次の手順を実行します。

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **OAuth アプリ ポリシー**を作成します。
2. フィルター [ **アプリ** ] を選択し、ポリシーでカバーするアプリ (Google ワークスペース、Microsoft 365、Salesforce) を設定します。
3. **権限レベル** フィルターで **高** を選択します（Google Workspace と Microsoft 365 で利用できます）。
4. **コミュニティでの使用** が **レア** に等しいフィルターを追加します。
5. アラートがトリガーされたときに実行するアクションを構成します。 たとえば、Microsoft 365 の場合は、ポリシーによって検出された OAuth アプリについて、**アプリの取り消し**を確認します。

注:

Google ワークスペース、Microsoft 365、Salesforce アプリ ストアでサポートされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/policies-information-protection"} -->
## 一般的に使用される情報保護ポリシー - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/policies-information-protection
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、Defender for Cloud Appsで多くの情報保護ポリシーを構成する手順について説明します。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 ファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

この記事では、一般的な情報保護シナリオ向けにDefender for Cloud Appsのファイルおよびセッションポリシーの作成と設定方法を紹介します。 これらのシナリオには、機密データの外部共有の検出、静止データの暗号化、ダウンロードのブロックなどが含まれます。 各シナリオには、接続アプリやMicrosoft Purview Information Protectionの統合など、独自の前提条件が記載されています。

Defender for Cloud Appsはどんなファイル形式でも監視できます。 アクセスレベルやファイルタイプなど、20以上のメタデータフィルターをサポートしています。 この記事のいくつかのポリシーは、ファイル内容を検査して機密情報タイプを特定するData Classification Service(DCS)を利用しています。 詳細については、「 [ファイル ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/data-protection-policies#file-policy-reference)」を参照してください。

### 機密データの外部共有を検出して防止する

個人を特定する情報やその他の機密データを含むファイルがクラウド サービスに保存され、会社のセキュリティ ポリシーに違反し、コンプライアンス違反の可能性があるorganizationの外部にいるユーザーと共有されるタイミングを検出します。

このセクションの一部のポリシーでは、データ分類サービス(DCS)を検査手段として使用し、ファイル内の機密情報を特定しています。

#### 前提条件

アプリを接続するには、アプリ コネクタを使用して少なくとも 1 つの [アプリを接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)必要があります。

#### 手順

外部共有の機密データを検出するファイル ポリシーを作成するには:

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **ファイル ポリシー**を作成します。
2. フィルターの **[アクセス レベル** ] を **[パブリック (インターネット)] / [パブリック] / [外部]** に設定します。
3. [ **検査方法**] で [ **データ分類サービス (DCS)]** を選択し、[ **種類の選択]** で DCS で検査する機密情報の種類を選択します。
4. アラートがトリガーされたときに実行される **ガバナンス** アクションを構成します。 たとえば、Google ワークスペースで検出されたファイル違反に対して実行されるガバナンス アクションを作成できます。このアクションでは、[ **外部ユーザーの削除** ] オプションと [ **パブリック アクセスの削除]** オプションを選択できます。
5. ファイル ポリシーを作成します。

### 外部共有の機密データを検出する

クラウドサービスで **機密** とラベル付けされたファイルが外部ユーザーと共有されているかどうかを検出します。 この共有は会社の方針に違反しています。

#### 前提条件

- [アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。
- [Microsoft Purview Information Protection統合を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)有効にします。

#### 手順

外部共有の機密データを検出するファイル ポリシーを作成するには:

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **ファイル ポリシー**を作成します。
2. フィルターの**Sensitivityラベル**を**Microsoft Purview Information Protection**に設定してください。 機密 **ラベル、** または御社の同等のラベルを選択してください。
3. フィルターの **[アクセス レベル** ] を **[パブリック (インターネット)] / [パブリック] / [外部]** に設定します。
4. オプション:違反が検出された際の **ファイルのガバナンス** アクションを設定すること。 利用可能な行動はサービスによって異なります。
5. ファイル ポリシーを作成します。

### 保管中の機密データを検出して暗号化する

クラウドアプリで共有された個人データやその他の機密データを含むファイルを検出します。 次に、社内の従業員へのアクセスを制限するためにセンシティブ(敏感度ラベル)を適用します。

#### 前提条件

- [アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。
- [Microsoft Purview Information Protection統合を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)有効にします。

#### 手順

このポリシーは、ファイルの機密情報タイプを検査するデータ分類サービス(DCS)を使用します。

ポリシーを作成するには以下の手順を踏みます:

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **ファイル ポリシー**を作成します。
2. **検査方法**の中で、**データ分類サービス(DCS)**を選択してください。 **「タイプ選択**」で、DCSに検査させたい機密データの種類を選択します。
3. **ガバナンスアクション**の「**感度ラベルを適用**」にチェックを入れてください。 従業員のアクセスを制限するために会社が使っているラベルを選択してください。

    注:

    Defender for Cloud Appsで秘密度ラベルを直接適用する機能は、現在、Box、Google Workspace、SharePoint Online、OneDrive for Businessでのみサポートされています。
4. ファイル ポリシーを作成します。

### 未承認の場所からデータ アクセスを検出する

organizationの一般的な場所に基づいて、未承認の場所からファイルにアクセスするタイミングを検出して、潜在的なデータ 漏洩や悪意のあるアクセスを特定します。

#### 前提条件

アプリを接続するには、アプリ コネクタを使用して少なくとも 1 つの [アプリを接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)必要があります。

#### 手順

アクティビティ ポリシーを作成するには、次の手順に従います。

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **アクティビティ ポリシー**を作成します。
2. フィルターアクティビティの **種類** を、関心のあるファイルとフォルダーのアクティビティ ( **表示**、 **ダウンロード**、 **アクセス**、 **変更**など) に設定します。
3. フィルター「**場所**が等しくない」を設定し、組織がアクティビティを想定している国/地域を入力します。

    - オプション: 組織が特定の国/地域からのアクセスをブロックしている場合は、逆の方法を使用して、フィルターを **Location** が等しい に設定できます。
4. 省略可能: **一時停止ユーザー**など、検出された違反 (サービスによって可用性が異なります) に適用する**ガバナンス** アクションを作成します。
5. アクティビティ ポリシーを作成します。

### 非準拠のSharePoint サイトで機密データ ストアを検出して保護する

機密としてラベル付けされ、準拠していない SharePoint サイトに格納されているファイルを検出します。

#### 前提条件

秘密度ラベルは、組織内で構成および使用されます。

#### 手順

非準拠のSharePoint サイトで機密データを検出して保護するには、次の手順を実行します。

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **ファイル ポリシー**を作成します。
2. フィルターの**秘密度ラベル**を、**Microsoft Purview Information Protection** の **Confidential** ラベル、または組織内の同等のラベルに設定します。
3. フィルター **親フォルダー** が等しくない を設定し、次に **フォルダーの選択** で、組織内の準拠しているすべてのフォルダーを選択します。
4. [ **アラート** ] で、[ **一致するファイルごとにアラートを作成する**] を選択します。
5. 省略可能: 違反が検出されたときにファイルに対して実行される **ガバナンス** アクションを設定します。 使用できるガバナンス アクションは、サービスによって異なります。 たとえば、[ **Box]** を [ **ポリシー一致ダイジェストをファイル所有者に送信する** ] と [ **管理者検疫に入れる] に設定します**。
6. ファイル ポリシーを作成します。

### 外部共有ソース コードを検出する

ソース コードである可能性のあるコンテンツを含むファイルがパブリックに共有されるか、organizationの外部でユーザーと共有されるタイミングを検出します。

#### 前提条件

[アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

テンプレートからポリシーを作成するには、次の手順に従います。

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **ファイル ポリシー**を作成します。
2. **外部共有されたソース コード** ポリシーテンプレートを選択して適用します。
3. 任意: 組織のソース コード ファイルの**拡張子**に合わせて、ファイル拡張子の一覧をカスタマイズします。
4. 省略可能: 違反が検出されたときにファイルに対して実行される **ガバナンス** アクションを設定します。 使用できるガバナンス アクションは、サービスによって異なります。 たとえば、Box では、 **ポリシー一致ダイジェストをファイル所有者に送信** し、 **管理者検疫に入れます**。
5. ファイル ポリシーを作成します。

### グループ データへの未承認のアクセスを検出する

特定のユーザー グループに属する特定のファイルが、グループに属していないユーザーによって過度にアクセスされていることを検出します。これは、インサイダーの脅威になる可能性があります。

#### 前提条件

[アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

グループ データへの不正アクセスを検出するには、次の手順を実行します。

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **アクティビティ ポリシー**を作成します。
2. [**操作] で** [**繰り返しアクティビティ**] を選択し、[**最小繰り返しアクティビティ**] をカスタマイズし、organizationのポリシーに準拠する**時間枠**を設定します。
3. フィルターアクティビティの **種類** を、関心のあるファイルとフォルダーのアクティビティ ( **表示**、 **ダウンロード**、 **アクセス**、 **変更**など) に設定します。
4. フィルター [ **ユーザー** ] を **[From group** equals] に設定し、関連するユーザー グループを選択します。

    注:

    [ユーザー グループは、サポートされているアプリから手動でインポートできます](https://learn.microsoft.com/ja-jp/defender-cloud-apps/user-groups) 。
5. フィルター [ **ファイルとフォルダー** ] を **[特定のファイルまたはフォルダー** と等しい] に設定し、監査対象のユーザー グループに属するファイルとフォルダーを選択します。
6. 違反が検出されたときにファイルに対して実行される **ガバナンス** アクションを設定します。 使用できるガバナンス アクションは、サービスによって異なります。 たとえば、[ **ユーザーの中断**] を選択できます。
7. ファイル ポリシーを作成します。

### パブリックにアクセスできる S3 バケットを検出する

AWS S3 バケットからの潜在的なデータ リークを検出して保護します。

#### 前提条件

[アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されている AWS インスタンスが必要です。

#### 手順

パブリックにアクセスできる S3 バケットを検出するには、次の手順を実行します。

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **ファイル ポリシー**を作成します。
2. ポリシー テンプレート [ **パブリックにアクセス可能な S3 バケット (AWS)] を**選択して適用します。
3. 違反が検出されたときにファイルに対して実行される **ガバナンス** アクションを設定します。 使用できるガバナンス アクションは、サービスによって異なります。 たとえば、AWS を **[プライベートにする]** に設定すると、S3 バケットがプライベートになります。
4. ファイル ポリシーを作成します。

### ファイル ストレージ アプリ間で GDPR 関連データを検出して保護する

個人データやその他の機密データを含むクラウドストレージアプリ内のファイルを検出します。 次に、権限を持つ人員へのアクセスを制限するためにセンシティブラベルを適用します。

#### 前提条件

- [アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。
- [Microsoft Purview Information Protection統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)が有効になっており、GDPR ラベルが Microsoft Purview で構成されている

#### 手順

GDPR 関連のデータ保護ポリシーを作成するには、次の手順に従います。

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **ファイル ポリシー**を作成します。
2. **検査方法**の中で、**データ分類サービス(DCS)**を選択してください。 **「選択タイプ**」では、1つ以上のGDPR関連情報タイプを選択します。 例としては、EUデビットカード番号、EU運転免許証番号、EU国籍・地域識別番号、EUパスポート番号、EU社会保障番号、EU税務識別番号などがあります。
3. 違反が検出された際のファイルの **ガバナンス** アクションを設定します。 サポートアプリごとに **「感度ラベルを適用** 」を選択します。

    注:

    現時点では、 **秘密度ラベルの適用** は、Box、Google ワークスペース、SharePoint Online、OneDrive for Business でのみサポートされています。
4. ファイル ポリシーを作成します。

### 外部ユーザーのダウンロードをリアルタイムでブロックする

Defender for Cloud Apps [セッション コントロール](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)を使用して、ファイルのダウンロードをリアルタイムでブロックすることで、会社のデータが外部ユーザーによって流出されないようにします。

#### 前提条件

アプリが、シングル サインオンにMicrosoft Entra ID を使用する SAML ベースのアプリであるか、条件付きアクセス アプリ制御のDefender for Cloud Appsにオンボードされていることを確認します。

サポートされているアプリの詳細については、「 [サポートされているアプリとクライアント](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad#supported-apps-and-clients)」を参照してください。

#### 手順

外部ユーザーのダウンロードをリアルタイムでブロックするには、次の手順を実行します。

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **セッション ポリシー**を作成します。
2. [ **セッション制御の種類**] で、[ **ファイルのダウンロードの制御 (検査あり)]** を選択します。
3. **アクティビティ フィルター** で **ユーザー** を選択し、**グループから** が **外部ユーザー** と等しいように設定します。

    注:

    このポリシーをすべてのアプリに適用できるようにするために、アプリ フィルターを設定する必要はありません。
4. **[ファイル] フィルター**を使用して、ファイルの種類をカスタマイズできます。 これにより、セッション ポリシーによって制御されるファイルの種類をより詳細に制御できます。
5. **アクション**で、**ブロック**を選択します。 [ **ブロック メッセージのカスタマイズ** ] を選択して、ユーザーに送信するカスタム メッセージを設定して、コンテンツがブロックされる理由と、適切な秘密度ラベルを適用してコンテンツを有効にする方法を理解できるようにします。
6. **[作成]** を選択します。

### 外部ユーザーに読み取り専用モードをリアルタイムで適用する

Defender for Cloud Apps [セッション コントロール](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)を使用して、印刷およびコピー/貼り付けアクティビティをリアルタイムでブロックすることで、会社のデータが外部ユーザーによって流出されないようにします。

#### 前提条件

アプリが、シングル サインオンにMicrosoft Entra ID を使用する SAML ベースのアプリであるか、条件付きアクセス アプリ制御のDefender for Cloud Appsにオンボードされていることを確認します。

サポートされているアプリの詳細については、「 [サポートされているアプリとクライアント](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad#supported-apps-and-clients)」を参照してください。

#### 手順

外部ユーザーに読み取り専用モードを適用するには、次の手順を実行します。

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **セッション ポリシー**を作成します。
2. [ **セッション コントロールの種類**] で、[ **アクティビティのブロック**] を選択します。
3. **[アクティビティ ソース**] フィルターで、次の操作を行います。

    1. [**ユーザー]** を選択し、[**グループから** **外部ユーザー]** に設定します。
    2. [**アクティビティの種類**] を [**印刷] と [** **切り取り/コピー] の順**に選択します。

    注:

    このポリシーをすべてのアプリに適用できるようにするために、アプリ フィルターを設定する必要はありません。
4. オプション: [ **検査方法**] で、適用する検査の種類を選択し、DLP スキャンに必要な条件を設定します。
5. **アクション**で、**ブロック**を選択します。 [ **ブロック メッセージのカスタマイズ** ] を選択して、ユーザーに送信するカスタム メッセージを設定して、コンテンツがブロックされる理由と、適切な秘密度ラベルを適用してコンテンツを有効にする方法を理解できるようにします。
6. **[作成]** を選択します。

### 未分類ドキュメントのアップロードをリアルタイムでブロックする

Defender for Cloud Apps [セッション コントロール](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)を使用して、保護されていないデータをクラウドにアップロードできないようにします。

#### 前提条件

- アプリが、シングル サインオンにMicrosoft Entra ID を使用する SAML ベースのアプリであるか、条件付きアクセス アプリ制御のDefender for Cloud Appsにオンボードされていることを確認します。

サポートされているアプリの詳細については、「 [サポートされているアプリとクライアント](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad#supported-apps-and-clients)」を参照してください。

- Microsoft Purview Information Protection の秘密度ラベルは、組織内で構成および使用する必要があります。

#### 手順

未分類のドキュメントのアップロードをリアルタイムでブロックするには、次の手順に従います。

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **セッション ポリシー**を作成します。
2. [ **セッション制御の種類**] で、[ **ファイルのアップロードの制御 (検査あり)]** または [ **ファイルのダウンロードの制御 (検査あり)]** を選択します。

    注:

    このポリシーをすべてのユーザーとアプリに適用できるようにフィルターを設定する必要はありません。
3. ファイル フィルター **[秘密度ラベル]** で "等しくない" を選択し、会社で分類済みファイルにタグを付けるために使用するラベルを選択します。
4. オプション: [ **検査方法**] で、適用する検査の種類を選択し、DLP スキャンに必要な条件を設定します。
5. **アクション**で、**ブロック**を選択します。 [ **ブロック メッセージのカスタマイズ** ] を選択して、ユーザーに送信するカスタム メッセージを設定して、コンテンツがブロックされる理由と、適切な秘密度ラベルを適用してコンテンツを有効にする方法を理解できるようにします。
6. **[作成]** を選択します。

注:

Microsoft Purview Information Protection の秘密度ラベルについて Defender for Cloud Apps が現在サポートしているファイルの種類の一覧は、[Microsoft Purview Information Protection 統合の前提条件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration#prerequisites)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/policies-threat-protection"} -->
## 一般的な脅威保護ポリシー - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/policies-threat-protection
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: このトピックでは、Defender for Cloud Appsで多数の脅威保護ポリシーを構成する手順について説明します。

この記事では、Defender for Cloud Appsの一般的な脅威保護ポリシーについて説明し、それらを構成する方法について説明します。 これらのポリシーを使用して、危険度の高い使用を特定し、異常なユーザーの動作を検出し、承認されたクラウド アプリの脅威を防ぎます。 各セクションでは、組み込みの異常検出とカスタム アクティビティ ポリシーの両方を含む、特定のポリシーを設定するための前提条件と手順について説明します。

注:

Defender for Cloud Appsを ID のMicrosoft Defenderと統合すると、Defender for Identity のポリシーも [ポリシー] ページに表示されます。 Defender for Identity ポリシーの一覧については、「 [セキュリティ アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/suspicious-activity-guide)」を参照してください。

### 見慣れない場所からユーザー アクティビティを検出して制御する

見知らぬ場所からの活動検出は、組織内で誰も訪れたことのない場所からのユーザーアクセスや活動を特定します。

#### 前提条件

[アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

見知らぬ場所検出は、新しい場所からのアクセスが入った際に通知を出すようにデフォルト設定されています。 このポリシーを有効にする操作は必要ありません。 詳細については、「 [異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。

### 不可能な場所 (不可能な旅行) によって侵害されたアカウントを検出する

不可能移動検知は、移動時間よりも短い時間内に、異なる2つの場所からユーザーのアクセスや活動を特定します。

#### 前提条件

[アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

1. この検出は、既定で自動的に構成され、不可能な場所からのアクセスがある場合にアラートが表示されます。 このポリシーを構成するためにアクションを実行する必要はありません。 詳細については、「 [異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。
2. 省略可能: [異常検出ポリシーをカスタマイズ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#scope-anomaly-detection-policies)できます。

    - ユーザーとグループの観点から検出範囲をカスタマイズする
    - 考慮するサインインの種類を選択する
    - アラートの感度を設定する
3. あり得ない移動異常検出ポリシーを作成します。

### "休暇中" の従業員から不審なアクティビティを検出する

無給休暇中で、組織のリソースでアクティブではないユーザーが、organizationのクラウド リソースのいずれかにアクセスしているタイミングを検出します。

#### 前提条件

- [アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。
- 無給休暇中のユーザーのMicrosoft Entra ID にセキュリティ グループを作成し、監視するすべてのユーザーを追加します。

#### 手順

1. [[ユーザー グループ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/user-groups)] 画面で、[**ユーザー グループの作成**] を選択し、関連するMicrosoft Entra グループをインポートします。
2. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **アクティビティ ポリシー**を作成します。
3. [**ユーザー グループ**] フィルターを、未払い休暇ユーザーのMicrosoft Entra ID で作成したユーザー グループの名前と等しく設定します。
4. オプション:違反が検出された際に取る **ガバナンス** アクションを設定すること。 ガバナンスアクションとは、ユーザーに通知したり、アカウントを一時停止したり、アクセスを取り消したりするなどの自動応答であり、サービスによって異なります。 **ユーザーを一時停止** を選択できます。
5. アクティビティ ポリシーを作成します。

### 古いブラウザー OS が使用されている場合の検出と通知

ユーザーが古いバージョンのクライアントでブラウザーを使用している場合に、organizationにコンプライアンスやセキュリティ上のリスクが発生する可能性があることを検出します。

#### 前提条件

[アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **アクティビティ ポリシー**を作成します。
2. フィルター [ **ユーザー エージェント タグ** ] を [ **古いブラウザー** ] と [ **古いオペレーティング システム**] に設定します。
3. 違反が検出されたときにファイルに対して実行される **ガバナンス** アクションを設定します。 使用できるガバナンス アクションは、サービスによって異なります。 [ **すべてのアプリ**] で [ **ユーザーに通知**] を選択して、ユーザーがアラートに対処し、必要なコンポーネントを更新できるようにします。
4. アクティビティ ポリシーを作成します。

### 危険な IP アドレス管理アクティビティが検出されたときに検出してアラートする

危険な IP アドレスは、Defender for Cloud Apps脅威インテリジェンスに基づいて疑わしいと識別される IP アドレスです。 危険な IP アドレスから実行された管理者アクティビティを検出し、システム管理者に詳細な調査を通知するか、管理者のアカウントに対してガバナンス アクションを設定します。 [IP 範囲と危険な IP を操作する方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ip-tags)の詳細については、こちらをご覧ください。

#### 前提条件

- [アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。
- [設定] 歯車から **[IP アドレス範囲** ] を選択し、[+] を選択して、内部サブネットとそのエグレス パブリック IP アドレスの IP アドレス範囲を追加します。 **[カテゴリ**] を **[内部]** に設定します。

#### 手順

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **アクティビティ ポリシー**を作成します。
2. **Act on** を **単一のアクティビティ** に設定します。
3. フィルター**IP アドレス**を**カテゴリ**が**Risky**であるに設定します
4. フィルターの **[管理アクティビティ]** を **[True]** に設定します
5. 違反が検出されたときにファイルに対して実行される **ガバナンス** アクションを設定します。 使用できるガバナンス アクションは、サービスによって異なります。 [ **すべてのアプリ**] で [ **ユーザーに通知**] を選択して、ユーザーがアラートに対処し、 **ユーザーのマネージャー**に必要なコンポーネント CC を更新できるようにします。
6. アクティビティ ポリシーを作成します。

### 外部 IP アドレスからサービス アカウントによってアクティビティを検出する

内部以外の IP アドレスから発生するサービス アカウント アクティビティを検出します。 内部以外の IP アドレスからのアクティビティは、疑わしい動作または侵害されたアカウントを示している可能性があります。

#### 前提条件

- [アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。
- [設定] 歯車から **[IP アドレス範囲** ] を選択し、[+] を選択して、内部サブネットとそのエグレス パブリック IP アドレスの IP アドレス範囲を追加します。 **[カテゴリ**] を **[内部]** に設定します。
- 環境内のサービス アカウントの名前付け規則を標準化します。たとえば、すべてのアカウント名を "svc" で始まるよう設定します。

#### 手順

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **アクティビティ ポリシー**を作成します。
2. フィルター [ **ユーザー** ] を **[名前]** に設定し、[ **開始] を** 選択して、名前付け規則 (svc など) を入力します。
3. [フィルター **IP アドレス**] を **[カテゴリ**] に設定すると、[**その他] と [** **会社**] と等しくない。
4. 違反が検出されたときにファイルに対して実行される **ガバナンス** アクションを設定します。 使用できるガバナンス アクションは、サービスによって異なります。
5. ポリシーを作成します。

### 大量ダウンロードの検出 (データ流出)

特定のユーザーが短時間で大量のファイルにアクセスまたはダウンロードするタイミングを検出します。

#### 前提条件

[アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **アクティビティ ポリシー**を作成します。
2. フィルター **IP アドレス**を **[タグ**が **Microsoft Azure**と等しくない] に設定します。 これにより、非対話型のデバイス ベースのアクティビティが除外されます。
3. [アクティビティの **種類** ] フィルターを に設定し、関連するすべてのダウンロード アクティビティを選択します。
4. 違反が検出されたときにファイルに対して実行される **ガバナンス** アクションを設定します。 使用できるガバナンス アクションは、サービスによって異なります。
5. ポリシーを作成します。

### 潜在的なランサムウェア アクティビティを検出する

潜在的なランサムウェア アクティビティの自動検出。

#### 前提条件

- ランサムウェア検出はMicrosoft 365、Google Workspace、Box、Dropboxにのみ適用されます。
- [アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

1. この検出は、ランサムウェアのリスクが見つかった場合にアラートを生成するように既定で設定されます。 このポリシーを有効にする操作は必要ありません。 詳細については、「 [異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。
2. ランサムウェア検出の **スコープ** を構成し、アラートが発生したときに実行するガバナンス アクションを選択できます。 Defender for Cloud Apps がランサムウェアをどのように検出するかについては、[ランサムウェアから組織を保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware) を参照してください。

### クラウド内のマルウェアを検出する

マルウェアを含むファイルを、Microsoft Threat IntelligenceとのDefender for Cloud Apps連携を活用し、マルウェアのシグネチャや疑わしいIPアドレスなどの既知の悪意ある指標を特定するMicrosoftのセキュリティ分析機能を活用して、クラウド環境内のマルウェアを含むファイルを検出します。

#### 前提条件

- Microsoft 365 マルウェア検出の場合は、Microsoft 365 P1 のMicrosoft Defenderの有効なライセンスが必要です。
- [アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

- マルウェア検出は、マルウェアが含まれている可能性のあるファイルがある場合にアラートを生成するように、すぐに使用できるように自動的に構成されます。 このポリシーを構成するためにアクションを実行する必要はありません。 詳細については、「 [異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。

### 不正な管理者による乗っ取りを検出する

悪意のある意図を示す可能性がある繰り返しの管理者アクティビティを検出します。

#### 前提条件

[アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 新しい **アクティビティ ポリシー**を作成します。
2. [**Act on**] を **[繰り返しアクティビティ]** に設定し、[**最小繰り返しアクティビティ]** をカスタマイズし、organizationのポリシーに準拠するように**時間枠**を設定します。
3. フィルター [ **ユーザー** ] を **[From group** equals] に設定し、関連するすべての管理グループを **[アクターのみ**] として選択します。
4. フィルターアクティビティの **種類** を、パスワードの更新、変更、リセットに関連するすべてのアクティビティに等しく設定します。
5. 違反が検出されたときにファイルに対して実行される **ガバナンス** アクションを設定します。 使用できるガバナンス アクションは、サービスによって異なります。
6. ポリシーを作成します。

### 不審な受信トレイ操作ルールを検出する

不審な受信トレイルールがユーザーの受信トレイに設定されている場合は、ユーザー アカウントが侵害されていること、およびメールボックスを使用してorganizationでスパムやマルウェアを配布していることを示している可能性があります。

#### 前提条件

- メールに Microsoft Exchange を使用する。

#### 手順

- 疑わしい受信トレイ ルールの検出は、疑わしい受信トレイ ルールが設定された場合に警告が送信されるよう、既定で自動的に構成されています。 このポリシーを構成するためにアクションを実行する必要はありません。 詳細については、「 [異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。

### 漏洩した資格情報を検出する

サイバー犯罪者が正当なユーザーの有効なパスワードを侵害する場合、多くの場合、それらの資格情報を共有します。 これは通常、暗いウェブやペーストサイトに公開したり、闇市場で資格情報を取引または販売することによって行われます。

Defender for Cloud Appsは、Microsoft の脅威インテリジェンスを利用して、そのような資格情報をorganization内で使用される資格情報と照合します。

#### 前提条件

[アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

認証情報の漏えい検出は、認証情報の漏えいの可能性が検出された場合にアラートを出すよう、初期設定で自動的に構成されています。 このポリシーを構成するためにアクションを実行する必要はありません。 詳細については、「 [異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。

### 異常なファイルのダウンロードを検出する

学習したベースラインを基準に、ユーザーが 1 つのセッションで複数のファイルダウンロード アクティビティを実行するタイミングを検出します。 これは、侵害の試行を示している可能性があります。

#### 前提条件

[アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

1. この検出は、異常なダウンロードが発生した際にアラートで通知するよう、初期設定で自動的に設定されています。 このポリシーを構成するためにアクションを実行する必要はありません。 詳細については、「 [異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。
2. 検出のスコープを構成し、アラートがトリガーされたときに実行されるアクションをカスタマイズできます。

### ユーザーによる異常なファイル共有の検出

学習したベースラインに関して、ユーザーが 1 つのセッションで複数のファイル共有アクティビティを実行するタイミングを検出します。これは、侵害の試行を示す可能性があります。

#### 前提条件

[アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

1. この検出は既定で自動的に構成されており、ユーザーがファイルを複数回共有するとアラートを生成します。 このポリシーを構成するためにアクションを実行する必要はありません。 詳細については、「 [異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。
2. 検出のスコープを構成し、アラートがトリガーされたときに実行されるアクションをカスタマイズできます。

### 頻度の低い国/地域からの異常なアクティビティを検出する

最近ではない、またはユーザーまたはorganization内の任意のユーザーがアクセスしたことがない場所からアクティビティを検出します。

注:

この検出には、7 日間の初期学習期間が必要です。 学習期間中、Defender for Cloud Appsは新しい場所のアラートを生成しません。

#### 前提条件

[アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

1. この検出は、通常アクセスの少ない国/地域から異常なアクティビティが発生した場合にアラートを出すよう、既定で自動的に構成されています。 このポリシーを構成するためにアクションを実行する必要はありません。 詳細については、「 [異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。
2. 検出のスコープを構成し、アラートがトリガーされたときに実行されるアクションをカスタマイズできます。

### 終了したユーザーによって実行されたアクティビティを検出する

organizationの従業員でなくなったユーザーが、承認されたアプリでアクティビティを実行するタイミングを検出します。 これは、会社のリソースに引き続きアクセスできる、退職した従業員による悪意のあるアクティビティを示している可能性があります。

#### 前提条件

[アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を使用して接続されているアプリが少なくとも 1 つ必要です。

#### 手順

1. この検出は初期状態で自動的に設定されており、退職者によってアクティビティが行われた場合にアラートを生成します。 このポリシーを構成するためにアクションを実行する必要はありません。 詳細については、「 [異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。
2. 検出のスコープを構成し、アラートがトリガーされたときに実行されるアクションをカスタマイズできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/policy-template-reference"} -->
## Microsoft Defender for Cloud Apps ポリシー テンプレート - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/policy-template-reference
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、Microsoft Defender for Cloud Appsに含まれるポリシー テンプレートについて説明します。

可能な限り、既存のテンプレートから開始することで、ポリシーの作成を簡略化することをお勧めします。 この記事では、Microsoft Defender for Cloud Appsで使用できるいくつかのポリシー テンプレートの一覧を示します。

テンプレートの全リストについては、[Microsoft Defender Portal](https://security.microsoft.com)をご覧ください。

### ポリシー テンプレートのハイライト

| リスク カテゴリ | テンプレート名 | 説明 |
| --- | --- | --- |
| クラウド検出 | コラボレーション アプリのコンプライアンス チェック | SOC2 および SSAE 16 に準拠していない新しいコラボレーション アプリが検出され、1 日の合計使用量が 50 MB を超える 50 を超えるユーザーによって使用されている場合にアラートを生成します。 |
| クラウド検出 | クラウド ストレージ アプリのコンプライアンス チェック | SOC2、SSAE 16、ISAE 3402、PCI DSS に準拠していない新しいクラウド ストレージ アプリが検出され、1 日の合計使用量が 50 MB を超える 50 人以上のユーザーによって使用されている場合にアラートを生成します。 |
| クラウド検出 | CRM アプリコンプライアンス チェック | SOC2、SSAE 16、ISAE 3402、ISO 27001、HIPAA に準拠していない新しい CRM アプリが検出され、1 日の合計使用量が 50 MB を超える 50 人以上のユーザーによって使用されている場合にアラートを生成します。 |
| クラウド検出 | 新しいクラウド ストレージ アプリ | 1 日の使用量が 50 MB を超える 50 人以上のユーザーによって使用されている新しいクラウド ストレージ アプリが検出されたときにアラートを生成します。 |
| クラウド検出 | 新しいコードホスティングアプリ | 1 日の合計使用量が 50 MB を超える 50 人以上のユーザーによって使用されている新しいコード ホスティング アプリが検出されたときにアラートを生成します。 |
| クラウド検出 | 新しいコラボレーション アプリ | 1 日の合計使用量が 50 MB を超える 50 人以上のユーザーが使用する新しいコラボレーション アプリが検出されたときにアラートを生成します。 |
| クラウド検出 | 新しい CRM アプリ | 50 MB を超える 1 日の合計使用量を持つ 50 人以上のユーザーが使用する新しい CRM アプリが検出されたときにアラートを生成します。 |
| クラウド検出 | 新しい大容量アプリ | 1 日の合計トラフィックが 500 MB を超える新しいアプリが検出されたときにアラートを生成します。 |
| クラウド検出 | 新しい大量アップロード アプリ | 1 日のアップロード トラフィックの合計が 500 MB を超える新しいアプリが検出されたときにアラートを生成します。 |
| クラウド検出 | 新しい人事管理アプリ | 新しく検出された Human-Resource 管理アプリが 50 人以上のユーザーによって使用され、1 日の合計使用量が 50 MB を超えたときにアラートが表示されます。 |
| クラウド検出 | 新しいオンライン会議アプリ | 1 日の合計使用量が 50 MB を超える 50 人以上のユーザーが使用する新しいオンライン会議アプリが検出されたときにアラートを生成します。 |
| クラウド検出 | 新しい人気アプリ | 500 を超えるユーザーが使用する新しいアプリが検出されたときにアラートを生成します。 |
| クラウド検出 | 新しい危険なアプリ | リスク スコアが 6 未満で新しいアプリが検出され、1 日の合計使用量が 50 MB を超える 50 人以上のユーザーによって使用される場合にアラートを生成します。 |
| クラウド検出 | 新しい販売アプリ | 1 日の合計使用量が 50 MB を超える 50 人以上のユーザーによって使用されている新しい販売アプリが検出されたときにアラートを生成します。 |
| クラウド検出 | 新しいベンダー管理システム アプリ | 1 日の合計使用量が 50 MB を超える 50 を超えるユーザーによって使用されている新しいベンダー管理システム アプリが検出されたときにアラートを生成します。 |
| 脅威の検出 | 企業以外の IP アドレスからの管理アクティビティ | 管理者ユーザーが、会社の IP アドレス範囲カテゴリに含まれていない IP アドレスから管理アクティビティを実行したときにアラートを生成します。 まず、[設定] ページに移動し、IP アドレス範囲を設定して、会社の **IP アドレスを**構成します。 |
| 脅威の検出 | 危険な IP アドレスからログオンする | ユーザーが危険な IP アドレスから承認されたアプリにサインインしたときにアラートを生成します。 既定では、危険な IP アドレスのカテゴリには、匿名プロキシ、TOR、またはボットネットの IP アドレス タグを持つアドレスが含まれています。 [IP アドレス範囲の設定] ページで、このカテゴリに IP アドレスを追加できます。 |
| 脅威の検出 | 1 人のユーザーによる一括ダウンロード | 1 人のユーザーが 1 分以内に 50 を超えるダウンロードを実行するとアラートが表示されます。 |
| 脅威の検出 | 1 つのアプリに対するユーザー のサインイン試行が複数回失敗しました | 1 人のユーザーが 1 つのアプリにサインインしようとして、5 分以内に 10 回以上失敗した場合にアラートを生成します。 |
| 脅威の検出 | 潜在的なランサムウェア アクティビティ | ランサムウェアに感染している可能性のあるファイルをユーザーがクラウドにアップロードしたときにアラートを生成します。 |
| 制御の共有 | 個人用メール アドレスと共有されるファイル | ファイルがユーザーの個人用メール アドレスと共有されている場合にアラートを生成します。 |
| 制御の共有 | 未承認のドメインと共有されるファイル | ファイルが承認されていないドメイン (競合他社など) と共有されている場合にアラートを生成します。 |
| 制御の共有 | 共有デジタル証明書 (ファイル拡張子) | デジタル証明書を含むファイルがパブリックに共有されたときのアラート。 このテンプレートは、AWS ストレージの管理に役立ちます。 |
| 制御の共有 | パブリックにアクセス可能な S3 バケット (AWS) | AWS S3 バケットがパブリックに共有されたときにアラートを生成します。 |

### ポリシー テンプレートの完全な一覧を表示する

ポリシー テンプレートの完全な一覧を表示するには、Microsoft Defender ポータルの **[Cloud Apps**] で、[**ポリシー**] -&gt;**[ポリシー テンプレート]** に移動します。 以下に例を示します。

[Image: ポリシー テンプレート。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/posture-overview"} -->
## Microsoft Defender for Cloud Appsでの SaaS セキュリティ体制管理 (SSPM) - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/posture-overview
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Defender for Cloud AppsがSSPMを使ってSaaSのセキュリティ構成を評価し、Microsoft Security Exposure Managementで推奨事項を表示し、OAuthアプリケーションリスクの可視化をどのように行っているかを理解しましょう。

Microsoft Defender for Cloud Appsの柱の 1 つは、SaaS セキュリティ体制管理 (SSPM) です。 SSPM では、サービスとしてのソフトウェア (SaaS) アプリケーションのセキュリティ状態を詳細に把握できます。 また、セキュリティ体制を効率的に強化するのに役立つ実用的なガイダンスも提供します。

Defender for Cloud Appsでは、SaaS アプリケーション環境の潜在的なリスクを特定して軽減するのに役立つセキュリティ構成評価が提供されます。 これらの推奨事項は、Defender for Cloud Appsのアプリ コネクタを使用して SaaS アプリケーションを接続した後、Microsoft Security [Exposure Management](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management) に表示されます。

さらに、Defender for Cloud Appsには、攻撃パスと攻撃 Surface Map エクスペリエンスの両方に OAuth アプリケーションが含まれています。 OAuth アプリケーション攻撃パスの調査の詳細については、[Defender for Cloud Apps (プレビュー) で OAuth アプリケーション攻撃パスを調査する方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/attack-paths)に関するページを参照してください。

注:

Microsoft セキュリティ露出管理データと機能は、現在、米国政府機関向けクラウド (GCC、GCC High、DoD) では使用できません。 米国政府機関向けクラウド (GCC、GCC High、DoD) の場合は、[Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/tvm-security-recommendation)経由で SaaS セキュリティ体制の推奨事項を使用することをお勧めします。

以下のスクリーンショットは、Salesforceアプリに対するSecure Scoreの推奨を示しています:

[Image: セキュリティ スコアの Salesforce レコメンデーションのスクリーンショット。]

### 前提条件

SaaS のセキュリティに関する推奨事項を有効にする前に、次の前提条件が満たされていることを確認してください。

- 組織には Microsoft Defender for Cloud Apps のライセンスが必要です。
- アプリがDefender for Cloud Appsに接続されている必要があります。 接続の詳細と、セキュリティに関する推奨事項を提供するアプリ コネクタについては、「[アプリを接続して、Microsoft Defender for Cloud Appsで可視性と制御を取得する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)」を参照してください。

### SaaS のセキュリティに関する推奨事項を有効にする

アプリケーション コネクタがMicrosoft セキュリティ露出管理にデータを表示するように設定されていることを確認するには、次の手順に従います。

1. Microsoft Defender XDRで、[&gt;&gt;&gt;。
2. フィルターを使用して、セキュリティに関する推奨事項を有効にするアプリケーションを見つけます。
3. インスタンス ドロワーを開き、 **セキュリティに関する推奨事項** がオンかオフかを確認します。 次のスクリーンショットでは、 **セキュリティに関する推奨事項** が有効になっています。

    [Image: セキュリティ スコアの推奨事項が有効になっているアプリ インスタンスのスクリーンショット。]

    インスタンスが現在 **[オフ**] に設定されている場合は、オプション メニュー (**...**) を示す省略記号を選択し、[ **セキュリティに関する推奨事項を有効にする**] を選択します。

    [Image: セキュリティに関する推奨事項を有効にするコマンドを示すスクリーンショット。]

    注:

    同じアプリのインスタンスが複数ある場合は、インスタンスごとにセキュリティに関する推奨事項を個別に送信できます。 選択したインスタンスのセキュリティに関する推奨事項は、現在の推奨事項に加えて、Microsoft セキュリティ露出管理に追加されます。

セキュリティに関する推奨事項は、Microsoft セキュリティ露出管理に自動的に表示されます。 推奨事項は Microsoft ベンチマークに基づいており、更新に時間がかかる場合があります。

[Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) で、[**推奨されるアクション**] タブを製品別にフィルター処理して、推奨されるアクションを表示します。 アプリのインスタンスが複数ある場合は、特定のインスタンスからの推奨事項のみをフィルター処理できます。 以下のスクリーンショットは、特定のアプリインスタンスのフィルターオプションを示しています:

[Image: アプリの複数のインスタンスを示す Secure Score フィルターのスクリーンショット。]

推奨事項を選択し、詳細ウィンドウの [ **実装** ] タブを選択して、手順を追った修復ガイドを確認します。

詳細については、「 [Microsoft セキュア スコア を使用してセキュリティ体制を評価](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score-improvement-actions)する」を参照してください。

### organizationの SaaS セキュリティ体制を管理する

organizationの SaaS セキュリティ体制を効果的に管理するには、[SaaS セキュリティ イニシアチブ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/saas-security-initiative)から始めてお勧めします。 SaaS セキュリティ イニシアチブは、SaaS アプリケーションをセキュリティで保護するためのベスト プラクティスと測定可能なメトリックを統合し、SaaS 環境に最も影響を与える推奨事項に優先順位を付け、対処できるようにします。 以下のスクリーンショットは、SaaSセキュリティイニシアチブのセキュリティ指標を示しています。

[Image: SaaS セキュリティ イニシアチブのメトリックのスクリーンショット。]

その他のイニシアティブでは、さまざまな SSPM の推奨事項も確認できます。

- CIS Microsoft 365 基礎ベンチマーク
- ランサムウェア保護
- ID セキュリティ
- ビジネスメール詐欺（金融詐欺）
- ゼロ トラスト (基本)

#### OAuth アプリの攻撃パスを調査する (プレビュー)

Defender for Cloud Appsで SaaS ポスチャの推奨事項を構成したら、攻撃パス機能を使用して調査を拡張できます。 攻撃パスは、攻撃者が脆弱なエントリ ポイントから OAuth アプリケーションを介して横方向に移動して、Microsoft 365 SaaS 環境で高い特権を得る方法を示します。 攻撃パスの可視性は、潜在的な脅威を調査し、それらを修復するための手順を実行するのに役立ちます。 詳細については、「[Defender for Cloud Appsで OAuth アプリケーション攻撃パスを調査する方法 (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/attack-paths)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-asana"} -->
## Asana 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-asana
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Asana を API コネクタを使用してMicrosoft Defender for Cloud Appsに接続して、ユーザーのアクティビティを監視し、可視性を向上させ、脅威を検出します。

Asanaはプロジェクト管理のためのクラウドベースのツールです。 ユーザーは組織全体やパートナーとプロジェクトやタスクで協力できます。 Asanaは重要なデータを保持しており、悪意ある攻撃者の標的となっています。

AsanaをDefender for Cloud Appsに接続して、ユーザーの活動をより詳しく把握しましょう。 また、機械学習による異常検出による脅威検出も可能です。

この記事では、App Connector APIを使ってAsanaをDefender for Cloud Appsに接続する方法、Asanaの活動監視ポリシーの設定、ガバナンス操作の自動化方法を説明します。

主な脅威は次のとおりです。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### ポリシーを使用して Asana を制御する

次の表に、Asana アクティビティの監視と制御に使用できるポリシーの種類を示します。

| **Type** | **Name** |
| --- | --- |
| **組み込みの異常検出ポリシー** | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要) [複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts) |
| **アクティビティ ポリシー** | [Asana 監査ログ](https://developers.asana.com/docs/audit-log-events) アクティビティを使用してカスタマイズされたポリシーを構築しました |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

また、検出された脅威を修正するためにAsanaガバナンスの自動化も可能です。 次の表に、使用可能なアクションの一覧を示します。

| **Type** | **操作** |
| --- | --- |
| **ユーザー ガバナンス** | ユーザーにアラートを通知する (Microsoft Entra ID経由) ユーザーに再度サインインを要求する (Microsoft Entra ID経由)  ユーザーの一時停止 (Microsoft Entra ID経由) |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### Asana をDefender for Cloud Appsに接続する

App Connector APIを使って、既存のAsanaアカウントにMicrosoft Defender for Cloud Appsを接続してください。 この接続により、組織のAsana使用状況を可視化し、コントロールできます。

#### 前提条件

Asana に接続する前に、次の要件を満たしていることを確認してください。

- Asana Enterprise アカウント。
- Asana の管理者としてサインインしている必要があります。

#### Asana を接続する

以下の手順を踏んでAsanaからアクセストークンとワークスペースIDを取得してください。

1. 管理者アカウントで [Asana](https://app.asana.com/) にサインインします。
2. 既存のサービス アカウントがある場合は、続行する前に [リセット] を選択 **し、新しいトークンを生成** することが必要になる場合があります。 サービス アカウント トークンをコピーします。
3. URL からワークスペース ID をコピーし、後で参照するために保存します。

#### Defender for Cloud Appsの構成

必要な Asana 値を収集したら、Microsoft Defender for Cloud Appsで接続を完了します。

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、[**設定] &gt; [Cloud Apps &gt;接続済みアプリ] &gt; [アプリ コネクタ] に移動します**。
2. [ **アプリの接続] を** 選択し、[Asana] を選択します **。**
3. インスタンス名を入力し、[次へ] を選択 **します。**
4. コピーしたアクセス トークンとワークスペース ID を [API キー] フィールドと [ワークスペース ID] フィールドに入力します。 入力したら、[送信] を選択 **します。**
5. 接続が正常に確立されると、Defender for Cloud Appsは Asana 監査ログのフェッチを開始します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-atlassian"} -->
## Atlassian 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-atlassian
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: AtlassianをMicrosoft Defender for Cloud Appsに接続して、Confluence、Jira、Bitbucketでのユーザーの活動を監視し、異常な挙動を検出しましょう。

この記事では、AtlassianをMicrosoft Defender for Cloud Appsに接続する方法、Confluence、Jira、Bitbucketでコネクタが監視する活動、必要な権限の設定方法を説明します。

Atlassianはコラボレーションとソフトウェア開発のためのオンラインプラットフォームです。 Confluence、Jira、Bitbucketが含まれています。 クラウドコラボレーションには多くの利点がありますが、同時に最も重要な資産を脅威にさらすこともあります。 これらの資産には、パートナーシップやその他のトピックに関する機密情報を含む投稿、タスク、ファイルが含まれます。 悪意のある行為者や不注意な内部者がこのデータを漏洩させるのを防ぐためには、継続的な監視が必要です。

AtlassianをDefender for Cloud Appsに接続すると、ユーザーの活動をより深く把握し、異常な行動に対するアラートが得られます。 コネクターは組織内のすべてのユーザーをカバーし、Confluence、Jira、Bitbucketの活動を表示します。

主な脅威は次のとおりです。

- 侵害されたアカウントとインサイダーの脅威
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### ポリシーを使用して Atlassian を制御する

次の表に、Defender for Cloud Appsで Atlassian を制御するために使用できるポリシーの種類を示します。

| **Type** | **Name** |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[通常とは異なる管理アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる偽装アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| アクティビティ ポリシー | Atlassian [監査ログ アクティビティ](https://support.atlassian.com/security-and-access-policies/docs/track-organization-activities-from-the-audit-log/#Auditlogging-Accessauditlogactivities)によってカスタマイズされたポリシーを構築しました。 |

ポリシーの作成の詳細については、「[Defender for Cloud Appsでポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

また、Atlassianのガバナンスアクションを自動化して脅威に対応することも可能です。 以下の表は、使用できるアクションを一覧に示しています。

| **Type** | **操作** |
| --- | --- |
| ユーザー ガバナンス | ユーザーにアラートを通知する (Microsoft Entra ID経由) ユーザーに再度サインインを要求する (Microsoft Entra ID経由)  ユーザーの一時停止 (Microsoft Entra ID経由) |

アプリからの脅威の対処についての詳細は、「 [接続されたアプリの統治](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」をご覧ください。

### リアルタイムで Atlassian を保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Atlassian の SaaS セキュリティ体制を管理する

SaaSセキュリティ体制管理は、SaaSアプリのセットアップ方法をチェックし改善するのに役立ちます。 Microsoft セキュア スコアで役立つヒントが表示されます。

この記事のApp Connector手順でAtlassianに接続すると、Microsoft セキュア スコアでセキュリティのヒントが得られます。 これらのヒントを見るには:

1. Atlassian ポータルで各ポリシーを開いて保存することで、ポリシーを更新します。
2. Microsoft セキュア スコア で [ **推奨されるアクション** ] を選択し、 **Product** = **Atlassian** でフィルター処理します。

たとえば、Atlassian の推奨事項は次のとおりです。

- *多要素認証を有効にする*
- *Web ユーザーのセッション タイムアウトを有効にする*
- *パスワード要件を強化する*
- *Atlassian モバイル アプリのセキュリティ*
- *アプリ データ保護*

詳細については、以下を参照してください:

- [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### Atlassian をMicrosoft Defender for Cloud Appsに接続する

Microsoft Defender for Cloud Appsを既存の Atlassian 製品に接続するには、App Connector API を使用します。 この接続により、organizationの Atlassian の使用を可視化して制御できます。

注:

コネクタは、Atlassian プラットフォームを使用するorganization内のすべてのユーザーをカバーし、Confluence、Jira、および特定の Bitbucket アクティビティからのアクティビティを表示します。 Atlassian アクティビティの詳細については、「 [Atlassian 監査ログ アクティビティ](https://support.atlassian.com/security-and-access-policies/docs/track-organization-activities-from-the-audit-log/#Auditlogging-Accessauditlogactivities)」を参照してください。

#### 前提条件

- [Atlassian Access](https://www.atlassian.com/software/access#about-atlassian-access) プランが必要です。
- 組織管理者として Atlassian に署名する必要があります。

注:

Microsoft Defender for Cloud Appsは、Atlassian Access プランに関連付けられている Atlassian organizationを監視します。 監視は、同じ Atlassian 環境に存在する可能性があるサブ組織には拡張されません。

#### Atlassian の構成

AtlassianでAPIキーを作成し、コネクタに必要な値を収集するために以下の手順を行ってください。

1. 管理者アカウントを使用して Atlassian 管理 ポータルにサインインします。
2. **API キーを作成します**。 Atlassian App Connector では現在、スコープなしの API キーのみがサポートされています。 Microsoft Defender for Cloud Apps用の Atlassian API キーを作成するときは、**スコープを選択しないでください**。 スコープ (読み取り専用スコープを含む) で作成された API キーは認証に失敗する可能性があります。 詳細については、「[管理者 API を使用してorganizationを管理する」を](https://support.atlassian.com/organization-administration/docs/manage-an-organization-with-the-admin-apis/)参照してください。
3. API キーに次の値を指定します。

    - **名前：** 任意の名前を指定できます。 推奨される名前は*Microsoft Defender for Cloud Apps*されているため、この統合に注意してください。
    - **有効期限:** 有効期限を作成日から 1 年間として設定します (これは、有効期限の Atlassian の最大時間です)。
4. **組織 ID** と **API キー**をコピーします。 後で必要になります。

    注:

    Atlassian では、ドメインを使用して、organizationで管理できるユーザー アカウントを決定します。 Atlassian 構成でドメインが検証されていない場合、ユーザーとそのアクティビティは表示されません。 Atlassian でドメインを確認するには、「 [アカウントを管理するドメインを確認する](https://support.atlassian.com/user-management/docs/verify-a-domain-to-manage-accounts/)」を参照してください。

#### Defender for Cloud Appsの構成

Defender for Cloud AppsでAtlassianコネクタを作成するには以下の手順を踏みます。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、次に **Atlassian** を選択します。
3. 次のウィンドウで、インスタンスにわかりやすい名前を付け、[ **次へ**] を選択します。

    [Image: Microsoft Defender for Cloud Appsの Atlassian 接続ページのスクリーンショット。]
4. 次のページで、前に保存した **組織 ID** と **API キー** を入力します。

注:

- 最初の接続では、すべてのユーザーとそのアクティビティを取得するのに最大 4 時間かかることがあります。
- Defender for Cloud Appsコネクタが接続された時点から生成されたアクティビティのみが表示されます。
- Defender for Cloud Apps は、Atlassian Access の監査ログからアクティビティを取得します。 [「製品監査ログ」](https://support.atlassian.com/security-and-access-policies/docs/track-organization-activities-from-the-audit-log/)を参照してください。
- コネクタの **[状態]** が **[接続済み**] としてマークされると、コネクタはライブ状態になり、動作します。

#### API キーの取り消しと更新

デフォルトではAPIキーは1年間有効で、自動的に有効期限切れとなります。 セキュリティのベストプラクティスとして、Microsoftはアプリ接続時に短命なキーやトークンの使用を推奨しています。 有効期限に関する問題を避けるために、Atlassian APIキーは6ヶ月ごとに更新してください。

キーを取り消して交換するには:

1. **admin.atlassian.com**&gt;**設定** **&gt;APIキー**に行き、Microsoft Defender for Cloud Apps統合に使われるAPIキーを特定し、「**Revoke**」を選択します。
2. Atlassian 管理ポータルで API キーを再作成します。
3. Microsoft Defender ポータルで、[**アプリ コネクタ**] ページに移動し、コネクタを編集します。
4. 新しい **APIキー** を入力し、 **Connect Atlassian**を選択します。
5. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

### レート制限と制限事項

- **レート制限には** 、APIキー/コネクタインスタンスあたり1,000リクエストと1分間8,000イベントが含まれます。

    Atlassian API の制限事項の詳細については、「 [Atlassian admin REST API」を](https://developer.atlassian.com/cloud/admin/about/#about-the-cloud-admin-rest-apis)参照してください。
- **制限事項は** 次のとおりです。

    - アクティビティは、検証済みドメインを持つユーザーに対してのみDefender for Cloud Appsに表示されます。
    - API キーの有効期限の上限は 1 年です。 1 年後、Atlassian 管理ポータルから新しい API キーを作成し、Defender for Cloud Apps コンソールで古い API キーを新しい API キーに置き換える必要があります。
    - ユーザーが管理者であるかどうかをDefender for Cloud Appsで確認することはできません。
    - システム アクティビティは **Atlassian 内部システム** アカウント名で表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-aws"} -->
## Amazon Web Services 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-aws
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: API コネクタを使用してアクティビティを監視し、脅威を検出するために、アマゾン ウェブ サービス (AWS) 環境をMicrosoft Defender for Cloud Appsに接続する方法について説明します。

Amazon Web Services(AWS)は、組織がクラウド上でワークロードをホスト・管理できるIaaSプロバイダーです。 クラウドインフラは多くの利点を提供しますが、同時に重要な資産を脅威にさらすこともあります。 これらの資産には、機密データを含むストレージインスタンス、主要なアプリケーションを実行する計算リソース、ポート、仮想プライベートネットワークが含まれます。

AWSとDefender for Cloud Appsを接続して資産を保護し、脅威を検出しましょう。 コネクターは管理者およびサインインの活動を監視します。 ブルートフォース攻撃、特権アカウントの悪用、異常なVM削除、公開されているストレージバケットについて通知します。

### 主な脅威

AWS を Defender for Cloud Apps に接続すると、次の脅威を検出して対応するのに役立ちます。

- クラウド リソースの悪用
- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- リソースの構成ミスとアクセス制御の不十分

### Defender for Cloud Appsで環境を守りましょう

Defender for Cloud Appsは、以下の支援を通じてあなたのAWS環境を保護します:

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [共有データの露出を制限し、コラボレーション ポリシーを実施する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#limit-exposure-of-shared-data-and-enforce-collaboration-policies)
- [フォレンジック調査に操作の監査証跡を活用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### 組み込みのポリシーとポリシー テンプレートを使用して AWS を制御する

次の組み込みのポリシー テンプレートを使用して、潜在的な脅威を検出して通知できます。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 このアプリのファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

| タイプ | 氏名 |
| --- | --- |
| アクティビティ ポリシー テンプレート | 管理 コンソールのサインインエラーEC2 インスタンス構成の変更IAM ポリシーの変更危険な IP アドレスからのログオンネットワーク アクセス制御リスト (ACL) の変更ネットワーク ゲートウェイの変更S3 バケット アクティビティセキュリティ グループの構成の変更仮想プライベート ネットワークの変更 |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要)[複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[通常とは異なる管理アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| ファイル ポリシー テンプレート | S3 バケットはパブリックにアクセス可能 |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

また、検出された脅威を修正するためにAWSガバナンスアクションを適用・自動化することもできます:

| タイプ | アクション |
| --- | --- |
| ユーザー ガバナンス | - ユーザーにアラートを通知する (Microsoft Entra ID経由)- ユーザーに再度サインインを要求する (Microsoft Entra ID経由)- ユーザーを一時停止する (Microsoft Entra ID経由) |
| データ ガバナンス | - S3 バケットをプライベートにする- S3 バケットのコラボレーターを削除する |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### リアルタイムで AWS を保護する

[管理されていないデバイスまたは危険なデバイスへの機密データのダウンロードをブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Amazon Web Services を Microsoft Defender for Cloud Apps に接続する

Defender for Cloud Appsは、対応するクラウドサービスと連携してアクティビティデータを取り込むコネクタAPIを提供します。 これらのAPIを使って、既存のAmazon Web Services(AWS)アカウントをDefender for Cloud Appsに接続してください。 DEFENDER FOR CLOUD APPSが AWS を保護する方法については、「AWS を[保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-aws)する」を参照してください。

AWS **セキュリティ監査を**Defender for Cloud Apps接続に接続して、AWS アプリの使用を可視化して制御できます。

#### 手順 1: Amazon Web Services 監査を構成する

Defender for Cloud Appsの AWS 監査を構成するには、次の手順に従います。

1. [アマゾン ウェブ サービス コンソール](https://aws.amazon.com/console/)にサインインする
2. Defender for Cloud Appsの新しいユーザーを追加し、ユーザーに**プログラムによるアクセス**権を付与します。
3. [ **ポリシーの作成** ] を選択し、新しいポリシーの名前を入力します。
4. [ **JSON** ] タブを選択し、次のスクリプトを貼り付けます。

    ```json
    {
      "Version" : "2012-10-17",
      "Statement" : [{
          "Action" : [
            "cloudtrail:DescribeTrails",
            "cloudtrail:LookupEvents",
            "cloudtrail:GetTrailStatus",
            "cloudwatch:Describe*",
            "cloudwatch:Get*",
            "cloudwatch:List*",
            "iam:List*",
            "iam:Get*",
            "s3:ListAllMyBuckets",
            "s3:PutBucketAcl",
            "s3:GetBucketAcl",
            "s3:GetBucketLocation"
          ],
          "Effect" : "Allow",
          "Resource" : "*"
        }
      ]
     }
    ```
5. [ **.csvのダウンロード ** ] を選択して、新しいユーザーの資格情報のコピーを保存します。 これらの資格情報は後で必要になります。

    注:

    AWS に接続すると、接続の 7 日前にイベントが受信されます。 CloudTrail を有効にしたばかりの場合は、CloudTrail を有効にした時点からイベントを受け取ります。

#### 手順 2: Amazon Web Services 監査を Defender for Cloud Apps に接続する

AWS 監査をDefender for Cloud Appsに接続するには、次の手順を実行します。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、AWS コネクタの資格情報を指定するには、次のいずれかの操作を行います。

**新しいコネクタの場合**

1. **+Connect an app**、次に**Amazon Web Services**を選択します。

    [Image: Microsoft Defender ポータルで [+Connect an app](https://learn.microsoft.com/ja-jp/defender-cloud-apps/アプリの接続) ボタンを見つける場所を示すスクリーンショット。]
2. 次のウィンドウで、コネクタの名前を指定し、[ **次へ**] を選択します。

    [Image: 新しい AWS コネクタのインスタンス名を追加する方法を示すスクリーンショット。]
3. [ **アマゾン ウェブ サービスの接続** ] ページで、[ **セキュリティ監査**] を選択し、[ **次へ**] を選択します。
4. [ **セキュリティ監査] ページ**で、.csv ファイルの **アクセス キー** と **シークレット キー** を関連するフィールドに貼り付け、[ **次へ**] を選択します。

    [Image: AWS アプリのセキュリティ監査ページと、アクセス キーとシークレット キーを入力する場所を示すスクリーンショット。]

**既存のコネクタの場合**

1. コネクタの一覧で、AWS コネクタが表示される行で、[ **設定の編集**] を選択します。
2. [ **インスタンス名]** ページと [ **Connect Amazon Web Services]** ページで、[ **次へ**] を選択します。 [ **セキュリティ監査] ページ**で、.csv ファイルの **アクセス キー** と **シークレット キー** を関連するフィールドに貼り付け、[ **次へ**] を選択します。

    [Image: AWS アプリのセキュリティ監査ページと、アクセス キーとシークレット キーを入力する場所を示すスクリーンショット。]
3. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-azure"} -->
## Azure環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-azure
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: API コネクタを使用してAzure環境をMicrosoft Defender for Cloud Appsに接続し、アクティビティを監視し、脅威を検出する方法について説明します。

Azureは、組織がワークロードをホストおよび管理できるようにするクラウド プロバイダーです。 クラウド ホスティングには多くの利点がありますが、重要な資産を脅威にさらす可能性もあります。 これらの資産には、機密データを含むストレージ、主要なアプリを実行するコンピューティング リソース、ポート、仮想プライベート ネットワークが含まれます。

AzureをDefender for Cloud Appsに接続すると、資産をセキュリティで保護し、脅威を特定できます。 このサービスは、管理者とサインインのアクティビティを監視します。 ブルート フォース攻撃、特権アカウントの誤用、通常とは異なる VM の削除を警告します。

### 主な脅威

Azure環境に対する主な脅威は次のとおりです。

- クラウド リソースの悪用
- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- リソースの構成ミスとアクセス制御の不十分

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsを使用してAzure環境を保護するには、次のベスト プラクティスを使用します。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [共有データの露出を制限し、コラボレーション ポリシーを実施する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#limit-exposure-of-shared-data-and-enforce-collaboration-policies)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### 組み込みのポリシーとポリシー テンプレートを使用してAzureを制御する

次の組み込みのポリシー テンプレートを使用して、潜在的な脅威を検出して通知できます。

| タイプ | 氏名 |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要)[複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[通常とは異なる管理アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

Azureガバナンス アクションを自動化して、検出された脅威を修正することもできます。 次の表に、使用可能なアクションの一覧を示します。

| タイプ | アクション |
| --- | --- |
| ユーザー ガバナンス | - ユーザーにアラートを通知する (Microsoft Entra ID経由)- ユーザーに再度サインインを要求する (Microsoft Entra ID経由)- ユーザーを一時停止する (Microsoft Entra ID経由) |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### リアルタイムでAzureを保護する

[ゲストとの保護と協力](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、管理[されていないまたはリスクの高いデバイスへの機密データのダウンロードをブロック・保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)するためのベストプラクティスを確認しましょう。

### AzureをMicrosoft Defender for Cloud Appsに接続する

アプリ コネクタ API を使用して、Azure アカウントをDefender for Cloud Appsに接続します。 この接続を使用すると、Azureの使用を可視化して制御できます。 Azure Defender for Cloud Apps保護する方法については、「Azureの[保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-azure)」を参照してください。

#### 前提条件

Azure を Microsoft Defender for Cloud Apps に接続する前に、Azure Active Directory でそのユーザーが **セキュリティ管理者** ロールを持っていることを確認してください。

- Azureに接続するユーザーは、Azure Active Directory で**セキュリティ管理者**ロールを持っている必要があります。

#### スコープと制限事項

AzureをDefender for Cloud Appsに接続する場合は、次のスコープと制限事項に注意してください。

>
> - Defender for Cloud Apps**は、すべての**サブスクリプションからのアクティビティを表示します。
> - ユーザーがAzureでアクティビティを実行すると、ユーザー アカウント情報がDefender for Cloud Appsに入力されます。
> - Defender for Cloud Appsは ARM アクティビティのみを監視します。
>

#### AzureをDefender for Cloud Appsに接続する

AzureをDefender for Cloud Appsに接続するには、以下の手順に従ってください:

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [**アプリ コネクタ**] ページで、[**+アプリの接続**] を選択し、次に **Microsoft Azure**を選択します。

    [Image: Defender ポータルのAzure コネクタを示すスクリーンショット。]
3. [**Microsoft Azureの接続**] ページで、[**Microsoft Azureの接続**] を選択します。

    [Image: Defender ポータルの [Microsoft Azureの接続] ページを示すスクリーンショット。]
4. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

注:

Azure接続が確立された後、Defender for Cloud Appsはそのポイントからデータを前方にプルします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-box"} -->
## Box 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-box
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: アクティビティの可視性、脅威検出、修復制御のために API コネクタを使用して Box をMicrosoft Defender for Cloud Appsに接続する方法について説明します。

Boxはクラウドストレージとコラボレーションツールで、ユーザーが組織内外やパートナーとドキュメントを共有できるようにします。 しかし、Boxを使用すると機密データが外部の協力者に露出したり、共有リンクを通じて公開される可能性があります。 これらのインシデントは悪意ある行為者や無自覚な従業員によって引き起こされることがあります。

BoxをDefender for Cloud Appsに接続すると、ユーザーの活動に関するより良い洞察が得られます。 この接続は機械学習による脅威検出を提供し、外部情報共有の検出を支援し、自動修復制御を可能にします。

### 主な脅威

Box 環境で考慮すべき主な脅威は次のとおりです。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- マルウェア
- ランサムウェア
- 管理されていない私物端末の業務利用（BYOD）

### Defender for Cloud Appsが環境を保護する方法

Defender for Cloud Appsは、以下の支援を通じてBox環境を保護します:

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [クラウドに保存されている規制対象および機密データを検出、分類、ラベル付け、保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#discover-classify-label-and-protect-regulated-and-sensitive-data-stored-in-the-cloud)
- [クラウドに保存されているデータに DLP およびコンプライアンス ポリシーを適用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#enforce-dlp-and-compliance-policies-for-data-stored-in-the-cloud)
- [共有データの露出を制限し、コラボレーション ポリシーを実施する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#limit-exposure-of-shared-data-and-enforce-collaboration-policies)
- [フォレンジック調査に操作の監査証跡を活用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### 組み込みのポリシーとポリシー テンプレートを含む Control Box

次の組み込みのポリシー テンプレートを使用して、潜在的な脅威を検出して通知できます。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 このアプリのファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

| タイプ | 氏名 |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要)[マルウェア検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#malware-detection)[複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[ランサムウェア検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#ransomware-activity)[通常とは異なる管理アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[異常なファイル削除アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なるファイル共有アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる複数のファイルダウンロード アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| アクティビティ ポリシー テンプレート | 危険な IP アドレスからのログオン1 人のユーザーによる一括ダウンロード潜在的なランサムウェア アクティビティ |
| ファイル ポリシー テンプレート | 未承認のドメインと共有されているファイルを検出する個人用メール アドレスと共有されているファイルを検出するPII/PCI/PHI を使用してファイルを検出する |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

潜在的な脅威の監視に加えて、次の Box ガバナンス アクションを適用して自動化して、検出された脅威を修復できます。

| タイプ | アクション |
| --- | --- |
| データ ガバナンス | - フォルダーの共有リンク アクセス レベルを変更する- フォルダーを管理者隔離に移動する- フォルダーをユーザー隔離に移動する- フォルダーからコラボレーターを削除する- フォルダー上の直接共有リンクを削除する - ポリシー一致ダイジェストをファイル所有者に送信する- 最後のファイル エディターに違反ダイジェストを送信する- フォルダー共有リンクに有効期限を設定する - ごみ箱フォルダー |
| ユーザー ガバナンス | - ユーザーの一時停止- ユーザーにアラートを通知する (Microsoft Entra ID経由)- ユーザーに再度サインインを要求する (Microsoft Entra ID経由)- ユーザーを一時停止する (Microsoft Entra ID経由) |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### リアルタイムでボックスを保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Box を Microsoft Defender for Cloud Apps に接続する

Microsoft Defender for Cloud Appsは、Defender for Cloud Appsが対応しているSaaSアプリに接続するために使うAPIベースの統合手法であるApp Connector APIを使って既存のBoxアカウントに接続できます。 この接続により、Boxの使用状況を可視化し、コントロールできます。 Defender for Cloud Apps による Box の保護については、[Box の保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-box)を参照してください。

注:

管理 アカウントではないアカウントを使用してデプロイすると、API テストでエラーが発生し、Defender for Cloud Appsが Box 内のすべてのファイルをスキャンすることはできません。 すべてのファイルをスキャンできないことが問題である場合は、すべての権限がチェックされている Co-Admin を使用してデプロイできますが、API テストは引き続き失敗し、Box の他の管理者が所有するファイルはスキャンされません。

#### 前提条件

- Box Adminアカウント(またはすべての権限が選択された Co-Admin アカウント)。 非管理者アカウントでデプロイするとAPIテストが失敗し、Defender for Cloud AppsがBox内のすべてのファイルをスキャンできなくなります。

#### Box を設定

1. 管理 ユーザーとして Box アカウントにサインインします。
2. カスタム アプリ設定に移動します。 詳細については、「[カスタム アプリの管理 – Box サポート](https://support.box.com/hc/en-us/articles/360044196653-Managing-custom-apps#:%7E:text=Open%20your%20Admin%20Console.%20In%20the%20left%20sidebar%2C,you%20want%20to%20enforce%2C%20click%20the%20slider%20button.)」を参照してください。
3. 既定で公開されていないアプリを無効にするように設定が構成されている場合は、次の表に示すように、データ センターの Defender for Cloud Apps API キーを入力し、変更を保存します。

| **データ センター** | **Defender for Cloud Apps の API キー** |
| --- | --- |
| US1 | `nduj1o3yavu30dii7e03c3n7p49cj2qh` |
| US2 | `w0ouf1apiii9z8o0r6kpr4nu1pvyec75` |
| US3 | `dmcyvu1s9284i2u6gw9r2kb0hhve4a0r` |
| EU1 | `me9cm6n7kr4mfz135yt0ab9f5k4ze8qp` |
| EU2 | `uwdy5r40t7jprdlzo85v8suw1l4cdsbf` |

データ センターの詳細は、**[設定]** 領域にある Defender for Cloud Apps の **[バージョン情報]** ページに表示されます。 詳細については、「 [データ センターを表示する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements#view-your-data-center)」を参照してください。

#### Box を Defender for Cloud Apps に接続する

Box を構成したら、次の手順を実行して、Box インスタンスをDefender for Cloud Appsに接続します。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、[ **ボックス**] を選択します。

    [Image: Boxがコネクタオプションとして利用可能なアプリのコネクターページのスクリーンショットです。]
3. [ **インスタンス名]** ページで、接続の名前を入力します。 [**次へ**] を選択します。
4. [ **リンクのフォロー** ] ポップアップで、[ **接続ボックス**] を選択します。
5. [Box サインイン] ページが開きます。 資格情報を入力して、チームの Box アプリDefender for Cloud Appsアクセスできるようにします。
6. Box で、Defender for Cloud Apps にチーム情報やアクティビティ ログへのアクセスを許可し、チーム メンバーとして操作を実行することを許可するかどうかを確認するメッセージが表示されます。 続行するには、[許可] を選択 **します**。
7. Microsoft Defender ポータルに戻ると、Box が正常に接続されたことを示すメッセージが表示されます。
8. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

**Box を接続した後**:

- 接続の 7 日前にイベントを受け取ります。
- Defender for Cloud Appsは、すべてのファイルのフル スキャンを実行します。 ファイルとユーザーの数によっては、フル スキャンを完了するまでに時間がかかる場合があります。

ほぼリアルタイムのスキャンを有効にするには、アクティビティが検出されたファイルがスキャン キューの先頭に移動されます。 たとえば、編集、更新、または共有されたファイルは、通常のスキャン プロセスを待機するのではなく、すぐにスキャンされます。 ほぼリアルタイムスキャンは、本質的に変更されていないファイルには適用されません。 たとえば、表示、プレビュー、印刷、またはエクスポートされたファイルは、定期的にスケジュールされたスキャンの一部としてスキャンされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-citrix-sharefile"} -->
## Citrix ShareFile の接続 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-citrix-sharefile
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Citrix ShareFile を API コネクタを使用してMicrosoft Defender for Cloud Appsに接続して、ユーザー アクティビティを可視化し、脅威の検出と制御を向上させます。

Citrix ShareFile は、小規模および大規模企業のすべてのドキュメント中心のタスクとワークフローのニーズをサポートする、セキュリティで保護されたコンテンツコラボレーション、ファイル共有、同期ソリューションです。 Citrix ShareFile は組織の重要なデータを保持し、その重要な役割によって悪意のあるアクターのターゲットになります。

Citrix ShareFile を Defender for Cloud Apps に接続すると、ユーザーのアクティビティに関する分析情報が向上し、機械学習ベースの異常検出を使用した脅威検出が提供されます。 始める前に、この記事の後半で説明する 前提条件 を満たしていることを確認してください。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細情報](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) を参照してください。

### Citrix ShareFile環境に対する主な脅威

Citrix ShareFile を Defender for Cloud Apps に接続すると、次の脅威に対処できます。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsは、Citrix ShareFile環境を保護するために以下の方法で支援できます。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### Citrix ShareFileのSaaSセキュリティ態勢管理

Microsoft セキュア スコア で Citrix Share File のセキュリティ体制に関する推奨事項を確認するには、[コネクタ] タブを使用して、**所有者**と**エンタープライズ**のアクセス許可を持つ API **コネクタ**を作成します。 [セキュリティ スコア] で [ **推奨されるアクション** ] を選択し、 **Product** = **CitrixSF** でフィルター処理します。

たとえば、Citrix Share File の推奨事項は次のとおりです。

- *多要素認証 (MFA) を有効にする*
- *シングル サインオンを有効にする (SSO)*
- *Web ユーザーのセッション タイムアウトを有効にする*

コネクタが既に存在し、Citrix 共有ファイルの推奨事項がまだ表示されない場合は、API コネクタを切断してから、アクセス *会社アカウント* のアクセス許可で API コネクタを再接続して、接続を更新します。

詳細については、以下を参照してください:

- [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### Citrix ShareFile を Defender for Cloud Apps に接続する

Citrix ShareFile をMicrosoft Defender for Cloud Appsに接続するには、次の前提条件と手順を完了します。

#### 前提条件

Citrix Share ファイルへのログインに使用する Citrix Share ファイル ユーザーには、Access Company アカウントのアクセス許可が必要です。

#### API キーを作成する

コネクタに必要なAPIキーを作成するには以下の手順を実行します:

1. [ShareFile API ドキュメント](https://api.sharefile.com/)に移動し、organization アカウントにサインインします。

    [Image: API アクセス用の Citrix ShareFile サインイン ページのスクリーンショット。]
2. [ **API キーの取得] を選択します**。

    [Image: Citrix ShareFile の [API キーの取得] オプションのスクリーンショット。]
3. API キー (*クライアント ID* と *クライアント シークレット*) を生成するには、[ **新規作成**] に移動します。

    [Image: Citrix ShareFile API ポータルの [新しいキーの作成] オプションのスクリーンショット。]
4. 次の項目に入力してください:

    - **アプリケーション名**: Microsoft Defender for Cloud Apps (別の名前を選択することもできます)。
    - **リダイレクト URL**: `https://portal.cloudappsecurity.com/api/oauth/saga`。

        米国政府機関 GCC のお客様の場合は、リダイレクト URL として「 `https://portal.cloudappsecuritygov.com/api/oauth/saga` 」と入力します。

        米国政府機関 GCC High のお客様の場合は、リダイレクト URL として「 `https://portal.cloudappsecurity.us/api/oauth/saga` 」と入力します。
5. [ **API キーの生成] を選択します**。
6. *[クライアント ID*] と [*クライアント シークレット] をコピーします*。

#### Defender for Cloud Appsの構成

Defender for Cloud AppsでCitrix ShareFileコネクタを設定するには以下の手順をご利用ください:

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、[ **Citrix ShareFile**] を選択します。

    [Image: [Citrix ShareFile の接続] オプションが表示された [アプリ コネクタ] ページのスクリーンショット。]
3. ポップアップでコネクタにわかりやすい名前を付け、[ **Citrix ShareFile の接続**] を選択します。

    [Image: [インスタンス名] フィールドを含む [Citrix ShareFile コネクタ] ダイアログ]のスクリーンショット。
4. Citrix ShareFileコネクタの詳細画面で、以下のフィールドを入力してください:

    - Citrix ShareFile API ポータルで作成した **クライアント ID** と **クライアント シークレット** 。
    - **クライアント サブドメイン**: アカウントのサブドメインを入力します。 たとえば、アカウントの URL が "mycompany.sharefile.com" の場合は、「mycompany」と入力します。
5. Citrix ShareFile で **[接続]** を選択します。
6. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

### レート制限

既定のレート制限は、1 分あたり 420 要求です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-docusign"} -->
## DocuSign 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-docusign
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: 管理者のアクティビティとユーザーのサインインを監視し、異常な動作を検出するために API コネクタを使用して DocuSign をMicrosoft Defender for Cloud Appsに接続します。

注:

DocuSign App Connector では、イベントにアクセスして取得するために、アクティブで有料の DocuSign および DocuSign Monitor サブスクリプションが必要です。

DocuSign は、組織が電子契約を管理するのに役立ちます。そのため、DocuSign 環境では、organizationの機密情報が保持されます。 悪意のあるアクターによる DocuSign の悪用や人的エラーにより、最も重要な資産が潜在的な攻撃にさらされる可能性があります。

DocuSign 環境を Defender for Cloud Apps に接続すると、DocuSign 管理者アクティビティとマネージド ユーザーのサインインに関する分析情報が向上し、異常な動作に対する脅威検出が提供されます。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細情報](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) を参照してください。

### DocuSign環境に対する主な脅威

Defender for Cloud Appsがなければ、DocuSign環境は以下の脅威にさらされます:

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### Defender for Cloud Appsで環境を守りましょう

以下のベストプラクティスを活用して、DocuSign環境を守る手助けをしましょう:

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### DocuSign の SaaS セキュリティ体制管理

Microsoft セキュア スコアで DocuSign のセキュリティ体制に関する推奨事項を確認するには、[**コネクタ**] タブを使用して API コネクタを作成します。

コネクタが既に存在し、DocuSign の推奨事項がまだ表示されない場合は、接続を更新します。 API コネクタを切断し、再接続します。

[セキュリティ スコア] で [ **推奨されるアクション** ] を選択し、 **Product** = **DocuSign** でフィルター処理します。 DocuSign では、セッションのタイムアウトとパスワードの要件に関する推奨事項がサポートされています。

詳細については、以下を参照してください:

- [DocuSign を Microsoft Defender for Cloud Apps に接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-docusign#connect-docusign-to-microsoft-defender-for-cloud-apps)
- [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### ポリシーを使用して DocuSign を制御する

DocuSign アクティビティを制御するには、次のポリシーを使用できます。

| **Type** | **名前** |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国/地域からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra ID が必要) [複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts) |
| アクティビティ ポリシー | DocuSign 監査ログによってカスタマイズされたポリシーを構築する |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

潜在的な脅威の監視に加えて、次の DocuSign ガバナンス アクションを適用して自動化して、検出された脅威を修復できます。

| **Type** | **操作** |
| --- | --- |
| ユーザー ガバナンス | (Microsoft Entra ID を使用して) ユーザーにアラートを通知する ユーザーに再度サインインを要求する (Microsoft Entra ID 経由)  ユーザーを一時停止する (Microsoft Entra ID 経由) |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### DocuSign をリアルタイムで保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### DocuSign を Microsoft Defender for Cloud Apps に接続する

App Connector APIを使って、既存のDocuSign環境にMicrosoft Defender for Cloud Appsを接続してください。 この接続を使用すると、organizationの DocuSign の使用を可視化して制御できます。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細情報](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) を参照してください。

#### 前提条件

- **Monitor API が有効になっている DocuSign Enterprise Pro アカウント プラン。**

    - DocuSign Monitor API の詳細については、「[監視データを取得する方法 |docuSign](https://developers.docusign.com/docs/monitor-api/how-to/get-monitoring-data/) と [Enable DocuSign Monitor for your organization |DocuSign](https://developers.docusign.com/docs/monitor-api/how-to/enable-monitor/)。
- **organizationで使用される DNS ドメインは、DocuSign organizationで要求および検証する必要があります。** ドメインの要求と検証の詳細については、「 [ドメイン |DocuSign](https://support.docusign.com/en/guides/org-admin-guide-claim-domain/)
- **DocuSign へのログインに使用する DocuSign ユーザーは、ユーザー ロール 'Docusign Administrator' にマップする必要があり、1 つのorganizationのみのorganization管理者である必要があります。** 詳細については、[監視データを取得する方法 | DocuSign](https://developers.docusign.com/docs/monitor-api/how-to/get-monitoring-data/) の前提となるロールおよび [組織管理のための DocuSign Admin の組織管理者 | DocuSign サポートセンター](https://support.docusign.com/en/guides/org-admin-guide-org-admins) を参照してください。
- DocuSign の API の制限により、SaaS セキュリティ体制管理 (SSPM) をサポートするには、**account\_read account\_writeと** **user\_read organization\_read**という追加のアクセス許可を使用して API コネクタを再接続する必要があります。
- **DocuSign アカウントは組織に関連付けられている必要があります**。 詳細については、以下を参照してください:

    - 新しい組織を作成: [Organizations - 組織管理のための DocuSign Admin | DocuSign サポートセンター](https://support.docusign.com/en/guides/org-admin-guide-create-org)
    - アカウントを既存の組織にリンクする: [アカウントの管理 - 組織管理向け DocuSign Admin | DocuSign サポートセンター](https://support.docusign.com/en/guides/org-admin-guide-accounts)
    - DocuSign 組織管理者ガイド: [組織管理のための DocuSign 管理者ガイド (PDF) | DocuSign サポートセンター](https://support.docusign.com/guides/org-admin-guide)

#### DocuSign の構成

始める前に、組織にマッピングされアカウント管理者権限を持つDocuSignアカウントでサインインしてください。 次に、コネクタ設置時に使用する以下の値を収集します。

1. DocuSignのアカウントにアクセスしてください。
2. **[設定]** に移動し、[**アプリとキー]** に移動します。
3. [ユーザー ID] と [アカウントベース URI] をコピーします。 後で必要になります。

#### Defender for Cloud Appsの構成

Defender for Cloud Appsで DocuSign コネクタを作成するには、次の手順に従います。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、[ **DocuSign**] を選択します。
3. 表示されたウィンドウで、コネクタにわかりやすい名前を付け、[ **次へ**] を選択します。

    [Image: Defender for Cloud Appsで DocuSign を接続するダイアログのスクリーンショット。]
4. 次の画面で、次のように入力します。

    - ユーザー ID: 前にコピーしたユーザー ID。
    - エンドポイント: 前にコピーしたアカウント ベース URI。

    [Image: DocuSign ユーザー ID とエンドポイントの詳細を入力するフィールドのスクリーンショット。]
5. **[次へ]** を選択します。
6. 次の画面で、[ **DocuSign の接続**] を選択します。
7. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

注:

SaaS セキュリティ体制管理 (SSPM) データは、[**セキュリティ スコア**] ページのMicrosoft Defender ポータルに表示されます。 詳細については、「 [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)」を参照してください。

### 制限事項

DocuSign コネクタを使用する場合は、次の制限事項に注意してください。

- アクティブな DocuSign ユーザーのみがDefender for Cloud Appsに表示されます。
    - 接続された DocuSign organizationにマップされているすべての DocuSign アカウントでユーザーがアクティブでない場合、ユーザーはDefender for Cloud Appsで削除済みとして表示されます。
- SaaS セキュリティポスチャ管理 (SSPM) サポートの場合、指定された資格情報には、 **account\_read account\_write** と **user\_read organization\_read**というアクセス許可が必要です。
- Defender for Cloud Appsは、ユーザーが管理者であるかどうかは表示されません。
- Defender for Cloud Appsに表示される DocuSign アクティビティは、アカウント レベル (接続された DocuSign organizationにマップされているすべてのアカウントの) およびorganization レベルのアクティビティです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-dropbox"} -->
## Dropbox 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-dropbox
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: API コネクタを使用して Dropbox をMicrosoft Defender for Cloud Appsに接続し、ユーザー アクティビティの監視、脅威と外部共有のリスクの検出、自動修復制御の有効化を行います。

Dropboxはクラウドストレージとコラボレーションツールで、ユーザーが組織内やパートナーとドキュメントを共有できるようにします。 しかし、Dropboxは機密データを外部の協力者に公開したり、共有リンクを通じて公開したりすることができます。 悪意のある行為者や無自覚な従業員がこれらのインシデントを引き起こすことがあります。

DropboxをDefender for Cloud Appsに接続することで、ユーザーの活動をより正確に把握できます。 機械学習の異常検出や情報保護検出(外部情報共有の検出など)を通じて脅威検出を提供します。 自動修復制御を有効にすることもできます。

注:

Dropbox は共有フォルダーの保存方法を変更し、チーム スペースに移動しました。 Defender for Cloud Appsファイルスキャンは、チームスペースを含むように期限内に更新されます。

### 主な脅威

Dropbox環境は以下のような主な脅威に直面しています:

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- マルウェア
- ランサムウェア
- 管理されていない私物端末の業務利用（BYOD）

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud AppsでDropbox環境を守るための以下のベストプラクティスを活用してください:

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [クラウドに保存されている規制対象および機密データを検出、分類、ラベル付け、保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#discover-classify-label-and-protect-regulated-and-sensitive-data-stored-in-the-cloud)
- [クラウドに保存されているデータに DLP およびコンプライアンス ポリシーを適用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#enforce-dlp-and-compliance-policies-for-data-stored-in-the-cloud)
- [共有データの露出を制限し、コラボレーション ポリシーを実施する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#limit-exposure-of-shared-data-and-enforce-collaboration-policies)
- [フォレンジック調査に操作の監査証跡を活用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### 組み込みのポリシーとポリシー テンプレートを使用して Dropbox を制御する

次の組み込みのポリシー テンプレートを使用して、潜在的な脅威を検出して通知できます。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 このアプリのファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

| タイプ | 氏名 |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要)[マルウェア検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#malware-detection)[複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[ランサムウェア検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#ransomware-activity)[異常なファイル削除アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なるファイル共有アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる複数のファイルダウンロード アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| アクティビティ ポリシー テンプレート | 危険な IP アドレスからのログオン1 人のユーザーによる一括ダウンロード潜在的なランサムウェア アクティビティ |
| ファイル ポリシー テンプレート | 未承認のドメインと共有されているファイルを検出する個人用メール アドレスと共有されているファイルを検出するPII/PCI/PHI を使用してファイルを検出する |

ポリシーの作成の詳細については、「[Defender for Cloud Appsでポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

また、検出された脅威を修正するためにDropboxガバナンスアクションを適用・自動化することもできます:

| タイプ | アクション |
| --- | --- |
| データ ガバナンス | - 直接共有リンクを削除する- DLP 違反ダイジェストをファイル所有者に送信する- ごみ箱ファイル |
| ユーザー ガバナンス | - ユーザーにアラートを通知する (Microsoft Entra ID経由) - ユーザーに再度サインインを要求する (Microsoft Entra ID経由) - ユーザーを一時停止する (Microsoft Entra ID経由) |

アプリからの脅威の修正について詳しく知りたい方は、「 [接続されたアプリのガバネリング」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)をご覧ください。

### Dropbox をリアルタイムで保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Dropbox の SaaS セキュリティ体制管理

Dropbox を接続 して、Microsoft セキュア スコア で Dropbox のセキュリティ体制に関する推奨事項を自動的に取得します。 [セキュリティ スコア] で [ **推奨されるアクション** ] を選択し、 **Product** = **Dropbox** でフィルター処理します。 Dropbox では、 *Web ユーザーの Web セッション タイムアウトを有効にするセキュリティに関する推奨事項が*サポートされています。

詳細については、以下を参照してください:

- [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### Dropbox を Microsoft Defender for Cloud Apps に接続する

コネクタ API を使用して既存の Dropbox アカウントにMicrosoft Defender for Cloud Appsを接続するには、次の手順に従います。 コネクタAPIにより、Defender for Cloud Appsは監視やガバナンスのためにサポートアプリと直接接続できます。 この接続により、Dropbox の使用を可視化して制御できます。

Dropboxはサインインせずに共有リンクからファイルにアクセスできるようにします。 Defender for Cloud Appsは、サインインせずにファイルにアクセスするユーザーを認証されていないユーザーとして登録します。 認証されていない Dropbox ユーザーが表示される場合は、organizationにいないユーザーを示している場合や、サインインしていないユーザーがorganization内から認識される可能性があります。

**Dropbox を Defender for Cloud Apps に接続するには**

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、[Dropbox] を選択 **します**。

    [Image: Microsoft Defender ポータルで Dropbox を接続する方法を示すスクリーンショット。]
3. 次のウィンドウで、コネクタに名前を付け、[ **次へ**] を選択します。
4. [ **詳細の入力** ] ウィンドウで、管理者アカウントのメール アドレスを入力します。
5. [ **リンクに従う** ] ウィンドウで、[ **Dropbox の接続**] を選択します。

    [Dropbox サインイン] ページが開きます。 資格情報を入力して、チームの Dropbox インスタンスDefender for Cloud Appsアクセスできるようにします。
6. Dropbox から、チーム情報へのDefender for Cloud Appsアクセス、アクティビティ ログ、およびチーム メンバーとしてのアクティビティの実行を許可するかどうかを確認するメッセージが表示されます。 続行するには、[許可] を選択 **します**。
7. Defender for Cloud Apps コンソールに戻ると、Dropbox が正常に接続されたことを示すメッセージが表示されます。
8. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

    DropBox を接続すると、接続の 7 日前にイベントが受信されます。

注:

ファイルを追加するための Dropbox イベントは、[ファイルのアップロード] としてDefender for Cloud Appsに表示され、Defender for Cloud Appsに接続されている他のすべてのアプリに合わせて調整されます。

アプリの接続に問題がある場合は、「 [アプリ コネクタのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-api-connectors-using-error-messages)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-egnyte"} -->
## Egnyte 環境を保護する (プレビュー) - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-egnyte
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: API コネクタを使用して Egnyte をMicrosoft Defender for Cloud Appsに接続し、ユーザー アクティビティを可視化し、異常な動作を検出します。

Egnyteはファイル共有とデータガバナンスのためのクラウドプラットフォームです。 Egnyteのようなクラウドツールはチームの協力を助けますが、重要な資産を脅威にさらすこともあります。 悪意ある行為者や不注意な内部者が機密データを漏洩させないように、Egnyteを監視する必要があります。

Egnyte をDefender for Cloud Appsに接続すると、ユーザーのアクティビティに関する分析情報が向上し、異常な動作に対する脅威検出が提供されます。

### 主な脅威

Defender for Cloud Appsなしで Egnyte を使用すると、組織は次の脅威にさらされます。

- 侵害されたアカウントとインサイダーの脅威
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsは、次の方法で Egnyte 環境を保護するのに役立ちます。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### ポリシーを使用して Egnyte を制御する

次の表に、Egnyte アクティビティの監視と制御に使用できるポリシーの種類を示します。

| **Type** | **Name** |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国/地域からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要) [複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts) |
| アクティビティ ポリシー | Egnyte アクティビティによってカスタマイズされたポリシーを構築する |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

また、検出された脅威に対応するためのEgnyteガバナンスアクションの自動化も可能です:

| **Type** | **操作** |
| --- | --- |
| ユーザー ガバナンス | ユーザーにアラートを通知する (Microsoft Entra ID経由) ユーザーに再度サインインを要求する (Microsoft Entra ID経由)  ユーザーの一時停止 (Microsoft Entra ID経由) |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### Egnyte をリアルタイムで保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Egnyte をMicrosoft Defender for Cloud Appsに接続する

App Connector APIを使って、Microsoft Defender for Cloud Appsを既存のEgnyte環境に接続してください。 結果として得られる接続により、organizationの Egnyte の使用を可視化して制御できます。

#### 前提条件

EgnyteをDefender for Cloud Appsに接続する前に、以下の要件を満たしていることを確認してください:

- 承認ユーザーは、次のいずれかである必要があります。

    - **レポートを実行できる**役割を持つパワーユーザー
    - 管理者
- 監査レポートは Egnyte のプランで使用できる必要があります

**Egnyte をMicrosoft Defender for Cloud Appsに接続するには**:

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、[ **Egnyte**] を選択します。
3. 表示されたウィンドウで、コネクタにわかりやすい名前を付け、[ **次へ**] を選択します。
4. [ **詳細の入力** ] ページの **[アプリケーション URL]** に、次の形式を使用して Egnyte URL を挿入します。 `https://<domain_name>.egnyte.com`
5. [**次へ**] を選択します。
6. [ **Egnyte の接続**] を選択します。
7. リダイレクトされたページで、[許可] を選択 **します**。
8. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

注:

- Microsoft では、有効期間の短いアクセス トークンを使用することをお勧めします。 Egnyte は現在、有効期間の短いトークンをサポートしていません。 セキュリティのベスト プラクティスとして、アクセス トークンを 6 か月ごとに更新することをお勧めします。 アクセス トークンを更新するには、古いトークンを取り消します。 詳細については、「 [oAuth トークンの取り消し](https://developers.egnyte.com/docs/read/Public_API_Authentication#Revoking-an-OAuth-Token)」を参照してください。 古いトークンが取り消されたら、Egnyte コネクタを再接続します。
- Microsoft Defender for Cloud Apps API 制約を超えないように、意図的に Egnyte の最大値よりも低いレート制限を提供します。 詳細については、関連する Egnyte のドキュメント [「レート制限](https://developers.egnyte.com/docs/read/Best_Practices) と [監査レポート API v2」を](https://developers.egnyte.com/docs/read/Audit_Reporting_API_V2)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-gcp"} -->
## Google Cloud Platform 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-gcp
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: API コネクタを使用して Google Cloud Platform をMicrosoft Defender for Cloud Appsに接続し、管理者とサインインのアクティビティを監視し、ブルート フォース攻撃や通常とは異なる VM の削除などの脅威を検出します。

Google Cloud Platform(GCP)は、組織がクラウド上でワークロードをホストし管理できるクラウドプロバイダーです。 クラウドは多くの利点を提供しますが、重要資産を脅威にさらすこともあります。 これらの資産には、機密データを含むストレージ、主要なアプリを実行するコンピューティング リソース、ポート、仮想プライベート ネットワークが含まれます。

GCPをDefender for Cloud Appsに接続することで、資産をより安全に守り、脅威を検出できます。 このサービスは管理およびサインイン活動を監視します。 ブルートフォース攻撃、特権アカウントの悪用、仮想マシン(VM)の異常な削除などを警告します。

### GCP環境への主な脅威

Defender for Cloud Appsは、以下のGCP脅威を特定し対処する手助けをします:

- クラウド リソースの悪用
- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- リソースの構成ミスとアクセス制御の不十分

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

GCP 環境の保護に役立つDefender for Cloud Appsについては、次のベスト プラクティスを確認してください。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### 組み込みのポリシーとポリシー テンプレートを使用して GCP を制御する

次の組み込みのポリシー テンプレートを使用して、潜在的な脅威を検出して通知できます。

| タイプ | 氏名 |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要) |
| アクティビティ ポリシー テンプレート | コンピューティング エンジン リソースの変更StackDriver 構成の変更ストレージ リソースの変更仮想プライベート ネットワークの変更危険な IP アドレスからのログオン |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

潜在的な脅威の監視に加えて、次の GCP ガバナンス アクションを適用して自動化して、検出された脅威を修復できます。

| タイプ | アクション |
| --- | --- |
| ユーザー ガバナンス | - ユーザーに Google へのパスワードのリセットを要求する (接続されたリンクされた Google ワークスペース インスタンスが必要)- ユーザーを一時停止する (接続されたリンクされた Google ワークスペース インスタンスが必要)- ユーザーにアラートを通知する (Microsoft Entra ID経由)- ユーザーに再度サインインを要求する (Microsoft Entra ID経由)- ユーザーを一時停止する (Microsoft Entra ID経由) |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### リアルタイムで GCP を保護する

[外部ユーザーのセキュリティ保護と共同作業、](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)[および管理されていないデバイスまたは危険なデバイスへの機密データのダウンロードのブロックと保護に関する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Google Cloud Platform をMicrosoft Defender for Cloud Appsに接続する

次の手順では、コネクタ API を使用して既存の Google Cloud Platform (GCP) アカウントにMicrosoft Defender for Cloud Appsを接続する方法について説明します。 コネクターはGCPの使用状況を把握し、コントロールできます。 Defender for Cloud Apps による GCP の保護方法については、「[GCP の保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-gcp)」を参照してください。

Defender for Cloud Apps–GCP統合には専用プロジェクトを使用し、プロジェクトへのアクセスを制限して安定した統合を維持し、セットアッププロセスの削除や変更を防ぐことを推奨します。

注:

監査のために GCP 環境を接続する手順は、集計されたログを使用するための [Google の推奨事項](https://cloud.google.com/blog/products/it-ops/best-practices-for-working-with-google-cloud-audit-logging) に従います。 この統合では Google StackDriver が活用され、課金に影響を与える可能性のある追加のリソースが消費されます。 使用されるリソースは次のとおりです。

- [集約されたエクスポート シンク – 組織レベル](https://cloud.google.com/logging/docs/export/aggregated_sinks#concept)
- [Pub/Sub トピック – GCP プロジェクト レベル](https://cloud.google.com/logging/docs/export/using_exported_logs#pubsub-overview)
- [Pub/Sub サブスクリプション – GCP プロジェクト レベル](https://cloud.google.com/logging/docs/export/using_exported_logs#pubsub-overview)

Defender for Cloud Apps の監査接続では、管理者アクティビティ監査ログのみをインポートします。データ アクセス監査ログとシステム イベント監査ログはインポートされません。 GCP ログの詳細については、「 [クラウド監査ログ](https://go.microsoft.com/fwlink/?linkid=2109230)」を参照してください。

#### 前提条件

統合 GCP ユーザーには、次のアクセス許可が必要です。

- **IAM と管理者編集** – 組織レベル
- **プロジェクトの作成と編集**

GCP **セキュリティ監査を**Defender for Cloud Apps接続に接続して、GCP アプリの使用を可視化して制御できます。

#### Google Cloud Platform を構成する

1. 統合の分離と安定性を実現するために、organizationの下に GCP で専用プロジェクトを作成します。
2. 専用プロジェクトの **クラウド ログ API** と **Cloud Pub/Sub API** を有効にします。

    注:

    **[Pub/Sub Lite API**] を選択していないことを確認します。

##### 必要なロールを持つ専用サービス アカウントを作成する

サービス アカウントを作成し、必要なロールを割り当てるには、次の手順に従います。

1. 専用サービス アカウントを作成します。
2. **メール**の値をコピーしてください。 後でサービスアカウントのメールアドレスが必要になります。
3. **Pub/Sub 管理** ロールをサービス アカウントに割り当てます。
4. **ログ構成ライター** ロールを、organization レベルのサービス アカウントに割り当てます。

##### 専用サービス アカウントの秘密キーを作成する

サービス アカウントの秘密キーを生成するには、次の手順に従います。

1. プロジェクト レベルに切り替えます。
2. [ **サービス アカウント] を選択します**。
3. **JSON 秘密キー**を生成します。

    注:

    後でデバイスにダウンロードされる JSON ファイルが必要になります。

##### 組織 ID を取得する

**組織ID**をメモしておく。 後で組織IDが必要になる。 詳細については、「[organization ID の取得](https://cloud.google.com/resource-manager/docs/creating-managing-organization#retrieving_your_organization_id)」を参照してください。

#### Google Cloud Platform 監査をDefender for Cloud Appsに接続する

この手順では、GCP 接続の詳細を追加して、Google Cloud Platform 監査をDefender for Cloud Appsに接続する方法について説明します。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、GCP コネクタの資格情報を指定するには、次のいずれかの操作を行います。

    注:

    統合されたユーザー管理とガバナンスを取得するには、Google ワークスペース インスタンスを接続することをお勧めします。 これは、Google ワークスペース製品を使用せず、GCP ユーザーが Google ワークスペース ユーザー管理システムを介して管理されている場合でも推奨されます。

**新しいコネクタの場合**

1. [ **+ アプリの接続] を**選択し、次に **Google Cloud Platform** を選択します。

    [Image: Defender ポータルで Google Cloud Platform アプリ コネクタを見つける場所を示すスクリーンショット。]
2. 次のウィンドウで、コネクタの名前を指定し、[ **次へ**] を選択します。

    [Image: Defender ポータルでインスタンス名を追加する場所を示すスクリーンショット。]
3. [ **詳細の入力** ] ページで、次の操作を行い、[送信] を選択 **します**。

    1. **組織ID**ボックスに、以前保存した**組織ID**を入力してください。
    2. **プライベートキーファイル**ボックスで、サービスアカウントキーを作成した際にダウンロードしたJSONプライベートキーファイルに移動します。

    [Image: Defender ポータルでorganization ID と秘密キー ファイルを入力する場所を示すスクリーンショット。]

**既存のコネクタの場合**

1. コネクタの一覧で、GCP コネクタが表示される行で、[ **設定の編集**] を選択します。
2. [ **詳細の入力** ] ページで、次の操作を行い、[送信] を選択 **します**。

    1. **組織ID**ボックスに、以前保存した**組織ID**を入力してください。
    2. **プライベートキーファイル**ボックスで、サービスアカウントキーを作成した際にダウンロードしたJSONプライベートキーファイルに移動します。

    [Image: Defender ポータルでorganization ID と秘密キー ファイルを入力する場所を示すスクリーンショット。]
3. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

    注:

    Defender for Cloud Appsは、統合プロジェクトの統合サービス アカウントを使用して、集約されたエクスポート シンク (organization レベル)、Pub/Sub トピック、および Pub/Sub サブスクリプションを作成します。

    集約されたエクスポート シンクは、GCP organization全体のログを集計するために使用され、作成された Pub/Sub トピックが宛先として使用されます。 Defender for Cloud Appsは、GCP organization全体の管理者アクティビティ ログを取得するために作成された Pub/Sub サブスクリプションを通じてこのトピックをサブスクライブします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-github"} -->
## GitHub Enterprise 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-github
- Service: defender-for-cloud-apps
- Article date: 2026-11-16
- Summary: API コネクタを使用して GitHub Enterprise Cloud をMicrosoft Defender for Cloud Appsに接続し、ユーザー アクティビティを監視し、機密性の高いリポジトリやコラボレーション データを公開する可能性がある異常な動作を検出します。

GitHub Enterprise Cloud は、組織がコードを保存および管理したり、コードの変更を追跡および制御したりするのに役立つサービスです。 クラウドでコード リポジトリを構築およびスケーリングする利点と共に、organizationの最も重要な資産が脅威にさらされる可能性があります。 公開される資産には、機密情報の可能性があるリポジトリ、コラボレーションとパートナーシップの詳細などが含まれます。 このデータの漏えいを防ぐには、悪意のあるアクターやセキュリティに気付いていないインサイダーが機密情報を流出させるのを防ぐために、継続的な監視が必要です。

GitHub Enterprise Cloud を Defender for Cloud Apps に接続すると、ユーザーのアクティビティに関する分析情報が向上し、異常な動作に対する脅威検出が提供されます。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細はこちら](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)。

### 主な脅威

GitHub Enterprise Cloud 環境に対する主な脅威は次のとおりです。

- デバイスコードのフィッシングおよび関連するOAuthトークンの悪用
- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsは、次のベスト プラクティスを使用して、GitHub Enterprise 環境を保護するのに役立ちます。

- [クラウド脅威、侵害されたアカウント、悪意ある内部者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [活動の監査履歴をフォレンジック調査に活用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### GitHub Enterprise CloudのSaaSセキュリティ態勢管理

Microsoft セキュア スコア で GitHub のセキュリティ体制に関する推奨事項を確認するには、[コネクタ] タブを使用して、**所有者**と*エンタープライズ*のアクセス許可を持つ API *コネクタ*を作成します。 [セキュリティ スコア] で [ **推奨されるアクション** ] を選択し、 **Product** = **GitHub** でフィルター処理します。

たとえば、GitHub の推奨事項は次のとおりです。

- *多要素認証(MFA)を有効にする*
- *シングルサインオン(SSO)を有効にする*
- *「メンバーがこの組織のリポジトリの可視性を変更できるようにする」を無効にする*
- *「リポジトリの管理者権限を持つメンバーはリポジトリを削除または転送できる」を無効にします。*

コネクタが既に存在し、GitHub の推奨事項がまだ表示されない場合は、API コネクタを切断し、 *所有者* と *エンタープライズ* のアクセス許可で再接続して接続を更新します。

詳細については、以下を参照してください:

- [SaaS アプリのセキュリティ態勢管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### リアルタイムで GitHub を保護する

[ゲストとのセキュリティ確保とコラボレーション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)に関する Defender for Cloud Apps のベスト プラクティスを確認してください。

### GitHub Enterprise Cloud をMicrosoft Defender for Cloud Appsに接続する

App Connector API を使用して既存の GitHub Enterprise Cloud 組織にMicrosoft Defender for Cloud Appsを接続するには、次の手順に従います。 この接続により、organizationの GitHub Enterprise Cloud の使用を可視化して制御できます。 **組織**レベルまたは**エンタープライズ**レベルのいずれかで接続できます。 Defender for Cloud Appsで GitHub Enterprise Cloud を保護する方法の詳細については、「[GitHub Enterprise を保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-github)する」を参照してください。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細はこちら](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)。

### 接続レベルを選択してください

GitHub Enterprise Cloud への接続方法を選択するには、以下のガイダンスを使用してください。

| 接続レベル | 最適な用途 | 対象範囲 | 管理モデル | Recommendation |
| --- | --- | --- | --- | --- |
| **エンタープライズレベル** | 1つ以上の組織を持つ企業 | 企業内のすべての組織 | 単一コネクタ | **推奨** されており、高度な検知および無効化機能も備えています |
| 組織階層 | 単一組織でのオンボーディング | 1つの組織が対象となります | 組織ごとにコネクターは1つ | Supported |

Important

GitHub を**エンタープライズレベルで**接続すると、そのエンタープライズ内の既存の**組織レベルの**コネクタは、重複イベントの取り込みを防ぐために自動的に無効化されます。

#### 前提条件

GitHub Enterprise Cloud を Defender for Cloud Apps に接続する前に、次の前提条件が満たされていることを確認してください。

- organizationには **GitHub Enterprise Cloud** ライセンスが必要です。
- 使用する接続レベルを決めてください：**組織** または **エンタープライズ**。
- **組織レベルの**接続の場合、Defender for Cloud Apps に接続する際に使用する GitHub アカウントは、組織の所有者権限を持っている必要があります。 SSPM 機能の場合、指定されたアカウントはEnterprise アカウントの所有者である必要があります。
- **エンタープライズレベルの**接続の場合、Defender for Cloud Apps に接続する際に使用する GitHub アカウントは、エンタープライズに対して Enterprise オーナー権限を持っている必要があります。
- 組織の所有者を確認するには、組織のページに移動し、**People** を選択してから、*Owner* でフィルター処理します。
- 企業の所有者を確認するには、企業のページに移動し、**ユーザー**を選択してから、*所有者*で絞り込みます。

#### GitHub ドメインを確認する

ドメインの確認は省略可能です。 Defender for Cloud Appsが GitHub organization のメンバーのドメイン メールを対応する Azure Active Directory ユーザーと照合できるように、ドメインを確認することをお勧めします。

ドメイン検証は省略可能であり、GitHub Enterprise Cloud アプリの構成プロセスとは別です。 ドメインが既に検証されている場合は、この手順をスキップします。

1. 組織を[法人向け利用規約](https://help.github.com/en/github/setting-up-and-managing-organizations-and-teams/upgrading-to-the-corporate-terms-of-service)にアップグレードします。
2. [組織のドメインを確認する](https://help.github.com/en/github/setting-up-and-managing-organizations-and-teams/verifying-your-organizations-domain)

    注:

    Defender for Cloud Apps設定に一覧表示されている各マネージド ドメインを確認してください。 マネージド ドメインは、Microsoft Defender ポータルの &gt;&gt;&gt;&gt;の一覧に表示されます。

#### GitHub Enterprise Cloud を構成する

1. エンタープライズスラッグをコピーしてください。 後で設定の際に必要になります。 **エンタープライズスラッグ**(エンタープライズ名とも呼ばれる)は、組織レベルの接続におけるSSPMに使用され、エンタープライズレベルでの接続に必要です。

    **GitHub プロファイルの画像** -&gt;**ご利用の企業**を選択します。

    **エンタープライズスラッグ**を見つけるには:

    1. **Enterprise アカウントを**選択し、Microsoft Defender for Cloud Appsに接続するアカウントを選択します。
    2. URL にエンタープライズ スラグが含まれていることを確認します。 たとえば、`https://github.com/enterprises/testEnterprise` です。
    3. URL 全体ではなく、エンタープライズ スラグのみを入力します。 この例では、 *testEnterprise* はエンタープライズ スラグです。
2. 組織のサインイン名をコピーしてください。 **組織**レベルで接続する場合は、後で組織のサインイン名が必要になります。

    注:

    ページには、 `https://github.com/<your-organization>`のような URL が表示されます。 たとえば、organizationのページが`https://github.com/sample-organization`されている場合、organizationのサインイン名は *sample-organization*です。
3. Defender for Cloud Apps 用の OAuth アプリを作成する:

    - **組織レベルの**接続については、接続したい組織の下に OAuth アプリを作成します。
    - **エンタープライズレベルの**接続の場合、OAuth アプリをユーザーレベルまたはその企業内の任意の組織で作成します。
4. **[新しい OAuth アプリの登録] の詳細を**入力し、[**アプリケーションの登録**] を選択します。

    - [ **アプリケーション名** ] ボックスに、アプリの名前を入力します。
    - [ **ホームページ URL** ] ボックスに、アプリのホームページの URL を入力します。
    - [ **Authorization callback URL]\(承認コールバック URL\** ) ボックスに、次の値を入力します: `https://portal.cloudappsecurity.com/api/oauth/connect`。
    - **「ユーザーアクセストークンの有効期限切れ」**のチェックを外します。

    注:

    - 米国政府機関 GCC のお客様の場合は、次の値を入力します。 `https://portal.cloudappsecuritygov.com/api/oauth/connect`
    - 米国政府機関 GCC High のお客様の場合は、次の値を入力します。 `https://portal.cloudappsecurity.us/api/oauth/connect`
    - 組織が所有するアプリは、組織のアプリにアクセスできます。 詳細については、「 [OAuth アプリのアクセス制限について](https://help.github.com/en/github/setting-up-and-managing-organizations-and-teams/about-oauth-app-access-restrictions)」を参照してください。
5. 作成した OAuth アプリを選択し、 **クライアント ID** と **クライアント シークレット**をコピーします。

#### Defender for Cloud Appsの構成

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、その後に **GitHub** を選択します。
3. **インスタンス名**ウィンドウでコネクターに説明的な名前を付け、次に「**次へ**」を選択します。
4. セットアップフローで接続レベルを選択します:

    - **組織**
    - **Enterprise**
5. 詳細**入力**ウィンドウで、OAuth アプリの**クライアント ID** と**クライアント シークレット**、そして GitHub Enterprise Cloud の設定時にコピーした組織ログイン**名**、**エンタープライズスラッグ**を入力します。

    [Image: エンタープライズレベルの接続用 GitHub コネクタの「Enter 詳細」画面のスクリーンショットで、クライアント ID、クライアント シークレット、およびエンタープライズ スラッグが表示されます。]

    接続レベルとして **Enterprise** を選択する場合は、 **Client ID**、 **Client Secret**、 **Enterprise slug** を入力します。

    [Image: 組織レベルの接続に関する GitHub コネクタの「エントリー」詳細画面のスクリーンショット。クライアント ID、クライアントシークレット、組織ログイン名、およびエンタープライズ スラッグが表示されます。]

    接続レベルとして **「組織」** を選択した場合は、 **クライアント ID**、 **クライアントシークレット**、 **組織ログイン名**、 **およびエンタープライズスラッグ**を入力します。
6. [ **GitHub の接続**] を選択します。

    必要に応じて、GitHub 管理者の資格情報を入力して、チームの GitHub Enterprise Cloud インスタンスへのDefender for Cloud Appsアクセスを許可します。
7. アクセスを要求し、アプリへのアクセスを許可します。 Defender for Cloud Apps は接続レベルごとに異なる OAuth スコープを必要とします:

    **エンタープライズレベルの接続**

    - **read:user** と **user:email** - 組織メンバーの同期に必要
    - **read:enterprise** - SSPM 機能に必要。 指定されたユーザーは、Enterprise アカウントの所有者である必要があります。
    - **read:audit\_log** - エンタープライズレベルの監査ログを読むために必要

    注:

    上記のエンタープライズレベルの権限は読み取り専用です。

    **組織レベルの接続**

    - **admin:org** - 組織の監査ログを同期するために必要です
    - **read:user** と **user:email** - 組織メンバーの同期に必要
    - **repo:status** - 監査ログでリポジトリ関連イベントを同期するために必要です
    - **read:enterprise** - SSPM 機能に必要

    OAuth スコープの詳細については、「 [OAuth Apps のスコープについて](https://docs.github.com/developers/apps/building-oauth-apps/scopes-for-oauth-apps)」を参照してください。

    Defender for Cloud Apps コンソールに戻ると、GitHub が正常に接続されたことを示すメッセージが表示されます。
8. 組織で OAuth アプリのアクセス制限が適用されている場合は、GitHub の**サードパーティ アクセス**設定で作成された OAuth アプリに組織へのアクセス権を付与できるよう、GitHub 組織のオーナーと連携してください。 詳細については、「 [組織のOAuthアプリアクセス制限を有効にする](https://docs.github.com/en/organizations/managing-oauth-access-to-your-organizations-data/enabling-oauth-app-access-restrictions-for-your-organization)」をご覧ください。

    organization所有者は、GitHub をDefender for Cloud Appsに接続した後にのみ、OAuth アプリからの要求を見つけます。
9. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

GitHub Enterprise Cloud を接続すると、接続の 7 日前にイベントが受信されます。

#### 高度な脅威検出と妨害

GitHub Copilot CLI に対するデバイスコードフィッシングシナリオの高度な検出および中断については、**エンタープライズ**レベルで GitHub に接続してください。

詳細については、「 [信頼されたアイデンティティ攻撃からAIエージェントを保護する(プレビュー)](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/protect-ai-agents-from-trusted-identity-attacks)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-google-workspace"} -->
## Google ワークスペース環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-google-workspace
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: API コネクタを使用して、ユーザーアクティビティの監視、脅威の検出、共有データの保護、危険なサードパーティ製アプリの特定を行うことで、Google Workspace をMicrosoft Defender for Cloud Appsに接続します。

Google Workspace を使用すると、ユーザーは組織全体およびパートナーとドキュメントを共有できます。 ただし、機密データを外部ユーザーに公開したり、共有リンクを介して公開したりすることもできます。 これらのリスクは、悪意のあるアクターや、危険を認識できない従業員から生じる可能性があります。 Google Workspace には、大規模なサード パーティ製アプリ エコシステムもあります。 これらのアプリは、悪意のあるアプリやアクセス許可が多すぎるアプリから組織を危険にさらす可能性があります。

Google Workspace をDefender for Cloud Appsに接続すると、ユーザー アクティビティの可視性が向上します。 また、機械学習、データ保護アラート (外部共有など)、自動修復制御、サード パーティ製アプリからの脅威の検出を通じて脅威検出を取得することもできます。

### Google Workspace 環境に対する主な脅威

Google Workspace を Defender for Cloud Apps に接続すると、次の脅威に対処できます。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 悪意のあるサード パーティ製アプリと Google アドオン
- マルウェア
- ランサムウェア
- 管理されていない私物端末の業務利用（BYOD）

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Google Workspace でDefender for Cloud Appsを使用して、次の作業を行います。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [クラウド内の機密データの検出、分類、ラベル付け、保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#discover-classify-label-and-protect-regulated-and-sensitive-data-stored-in-the-cloud)
- [環境内の OAuth アプリを検出して管理する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-app-permissions)
- [クラウド データに DLP ポリシーとコンプライアンス ポリシーを適用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#enforce-dlp-and-compliance-policies-for-data-stored-in-the-cloud)
- [共有データの公開を制限し、コラボレーション ポリシーを適用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#limit-exposure-of-shared-data-and-enforce-collaboration-policies)
- [調査にアクティビティの監査証跡を使用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### Google Workspace の SaaS セキュリティ体制管理

Google Workspace を接続して、Microsoft セキュア スコアのセキュリティに関するヒントを取得します。 接続したら、[セキュリティ スコア **] で [推奨されるアクション** ] を選択します。 次に **、Product** = **Google ワークスペース** でフィルター処理して結果を表示します。

Google Workspace では、 *MFA の適用を有効にする*セキュリティに関する推奨事項がサポートされています。

詳細については、以下を参照してください:

- [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### 組み込みのポリシーとポリシー テンプレートを使用して Google ワークスペースを制御する

次の組み込みのポリシー テンプレートを使用して、潜在的な脅威を検出して通知できます。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 このアプリのファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

| タイプ | 氏名 |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要)[マルウェア検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#malware-detection)[複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[通常とは異なる管理アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| アクティビティ ポリシー テンプレート | 危険な IP アドレスからのログオン |
| ファイル ポリシー テンプレート | 未承認のドメインと共有されているファイルを検出する個人用メール アドレスと共有されているファイルを検出するPII/PCI/PHI を使用してファイルを検出する |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

潜在的な脅威の監視に加えて、次の Google ワークスペース ガバナンス アクションを適用して自動化して、検出された脅威を修復できます。

| タイプ | アクション |
| --- | --- |
| データ ガバナンス | - Microsoft Purview Information Protection の秘密度ラベルを適用する- ドメインに読み取りアクセス許可を付与する- Google ドライブでファイル/フォルダーをプライベートにする- ファイル/フォルダーへのパブリック アクセスを減らす- ファイルからコラボレーターを削除する- Microsoft Purview Information Protection の秘密度ラベルを削除する- ファイル/フォルダーの外部コラボレーターを削除する- ファイル エディターの共有機能を削除する- ファイル/フォルダーへのパブリック アクセスを削除する- ユーザーに Google へのパスワードのリセットを要求する- DLP 違反ダイジェストをファイル所有者に送信する- DLP 違反を最後のファイル エディターに送信する- ファイルの所有権を転送する- ごみ箱ファイル |
| ユーザー ガバナンス | - ユーザーの一時停止- ユーザーにアラートを通知する (Microsoft Entra ID経由)- ユーザーに再度サインインを要求する (Microsoft Entra ID経由)- ユーザーを一時停止する (Microsoft Entra ID経由) |
| OAuth アプリ ガバナンス | - OAuth アプリのアクセス許可を取り消す |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### Google ワークスペースをリアルタイムで保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Google ワークスペースをMicrosoft Defender for Cloud Appsに接続する

次の手順では、コネクタ API を使用して既存の Google Workspace アカウントにMicrosoft Defender for Cloud Appsを接続する方法について説明します。 この接続を使用すると、Google ワークスペースの使用を可視化して制御できます。

次の Google Workspace コネクタのセットアップ手順は、Google Workspace 管理者が完了する必要があります。Google Workspace の構成手順の詳細については、Google Workspace のドキュメントを参照してください。 [Google ワークスペースで開発する |開発者向け Google](https://developers.google.com/workspace/guides/get-started)

注:

Defender for Cloud Appsには、Google ワークスペースのファイルダウンロード アクティビティは表示されません。

#### Google ワークスペースを構成する

Google ワークスペース スーパー 管理として、次の手順を実行して環境を準備します。

1. [Google ワークスペース](https://console.cloud.google.com)にスーパー 管理としてサインインします。
2. Defender for Cloud Apps という名前の新しいプロジェクト**を**作成します。
3. **プロジェクト番号**をコピーします。 後で必要になります。
4. 次の API を有効にします。

    - 管理者 SDK API
    - Google ドライブ API
5. 次の詳細を含むサービス アカウントの資格情報を作成します。

    1. 名前: *Defender for Cloud Apps*
    2. 説明: *Defender for Cloud Appsから Google ワークスペース アカウントへの API コネクタ*。
6. このサービス アカウントにプロジェクトへのアクセス権を付与します。
7. サービス アカウントの次の情報をコピーします。 後で必要になります

    - Email
    - クライアント ID
8. 新しいキーを作成します。 ファイルとファイルを使用するために必要なパスワードをダウンロードして保存します。
9. API コントロールで、上記でコピーしたクライアント ID を使用して、ドメイン全体の委任に新しいクライアント ID を追加します。
10. 次の承認を追加します。 必要なスコープの次の一覧を入力します (テキストをコピーし、[ **OAuth スコープ** ] ボックスに貼り付けます)。

    ```txt
    
    https://www.googleapis.com/auth/admin.reports.audit.readonly,https://www.googleapis.com/auth/admin.reports.usage.readonly,https://www.googleapis.com/auth/drive,https://www.googleapis.com/auth/drive.appdata,https://www.googleapis.com/auth/drive.apps.readonly,https://www.googleapis.com/auth/drive.file,https://www.googleapis.com/auth/drive.metadata.readonly,https://www.googleapis.com/auth/drive.readonly,https://www.googleapis.com/auth/drive.scripts,https://www.googleapis.com/auth/admin.directory.user.readonly,https://www.googleapis.com/auth/admin.directory.user.security,https://www.googleapis.com/auth/admin.directory.user.alias,https://www.googleapis.com/auth/admin.directory.orgunit,https://www.googleapis.com/auth/admin.directory.notifications,https://www.googleapis.com/auth/admin.directory.group.member,https://www.googleapis.com/auth/admin.directory.group,https://www.googleapis.com/auth/admin.directory.device.mobile.action,https://www.googleapis.com/auth/admin.directory.device.mobile,https://www.googleapis.com/auth/admin.directory.user
    ```

Google 管理コンソールで、コネクタに使用される Super 管理 ユーザーの Google Drive のサービス状態を有効にします。 すべてのユーザーに対してサービスの状態を有効にすることをお勧めします。

#### Defender for Cloud Appsの構成

google Workspace 接続を完了するには、Defender for Cloud Appsで次の手順を実行します。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [+ **アプリの接続] を** 選択し、アプリの一覧から **[Google ワークスペース** ] を選択します。

    [Image: Microsoft Defender ポータルで Google ワークスペース アプリ コネクタを見つける場所を示すスクリーンショット。]
3. Google Workspace 接続の詳細を指定するには、[ **アプリ コネクタ**] で、組織に既に接続されている GCP インスタンスがあるかどうかに応じて、次のいずれかの操作を行います。

    **すでに接続済みの GCP インスタンスがある Google Workspace 組織の場合**

    - コネクタの一覧で、GCP インスタンスが表示される行の末尾にある 3 つのドットを選択し、[ **Google ワークスペース インスタンスの接続**] を選択します。

    **まだ接続された GCP インスタンスがない Google Workspace 組織の場合**

    - [ **接続済みアプリ** ] ページで、[ **+アプリの接続**] を選択し、[ **Google ワークスペース**] を選択します。
4. [ **インスタンス名** ] ウィンドウで、コネクタに名前を付けます。 [**次へ**] を選択します。
5. [ **Google キーの追加** ] ウィンドウで、サービス アカウント ID、プロジェクト番号、P12 証明書、スーパー管理者のメール アドレスを入力します。

    [Image: Defender for Cloud Appsの Google ワークスペース構成を示すスクリーンショット。]

    1. 前にコピーした**Email**、**サービス アカウント ID を**入力します。
    2. 先ほどコピーした **プロジェクト番号 (アプリ ID) を** 入力します。
    3. 前に保存した P12 **証明書** ファイルをアップロードします。
    4. **Google Workspace Super 管理**のメール アドレスを入力します。

        Google Workspace Super 管理ではないアカウントを使用してデプロイすると、API テストでエラーが発生し、Defender for Cloud Appsが正しく機能しません。 特定のスコープが必要なため、Super Admin の場合でも、Defender for Cloud Apps は引き続き制限されます。
    5. Google ワークスペース ビジネスまたは Enterprise アカウントをお持ちの場合は、[チェック] ボックスを選択します。 Google Workspace Business または Enterprise のDefender for Cloud Appsで使用できる機能の詳細については、「[アプリの即時可視性、保護、ガバナンス アクションを有効にする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)」を参照してください。
    6. [ **Google ワークスペースの接続]** を選択します。
6. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

Google ワークスペースを接続すると、接続の 7 日前にイベントが受信されます。

Google ワークスペースを接続した後、Defender for Cloud Appsはフル スキャンを実行します。 ファイルとユーザーの数によっては、フル スキャンを完了するまでに時間がかかる場合があります。 ほぼリアルタイムのスキャンを有効にするには、アクティビティが検出されたファイルがスキャン キューの先頭に移動されます。 たとえば、編集、更新、共有されたファイルはすぐにスキャンされます。 ほぼリアルタイムスキャンは、本質的に変更されていないファイルには適用されません。 たとえば、表示、プレビュー、印刷、またはエクスポートされたファイルは、通常のスキャン中にスキャンされます。

SaaS セキュリティ体制管理 (SSPM) データ (プレビュー) は、[**セキュリティ スコア**] ページのMicrosoft Defender ポータルに表示されます。 詳細については、「 [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)」を参照してください。

アプリの接続に問題がある場合は、「 [アプリ コネクタのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-api-connectors-using-error-messages)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-miro"} -->
## Miro 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-miro
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: API コネクタを使用して Miro をMicrosoft Defender for Cloud Appsに接続し、ユーザー アクティビティを可視化し、異常な動作を検出します。

Miro は、分散型の機能を持つチームがプロジェクトを整理して共同作業できるようにするオンライン ワークスペースです。 Miro は組織の重要なデータを保持しているため、Miro は悪意のあるアクターのターゲットになります。

Miro を Defender for Cloud Apps に接続すると、ユーザーのアクティビティに関する分析情報が向上し、機械学習ベースの異常検出を使用した脅威検出が提供されます。 接続前に、MiroをDefender for Cloud Appsに接続するための前提条件を確認し、環境が整っているか確認してください。

### Miro環境への主な脅威

Miro 環境で考慮すべき主な脅威は次のとおりです。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsは、次の方法で Miro 環境を保護するのに役立ちます。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### ポリシーを使用して Miro を制御する

次の表に、Defender for Cloud Appsの Miro で使用できる検出ポリシーの一覧を示します。

| **Type** | **Name** |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要) [複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts) |
| アクティビティ ポリシー | [Miro 監査ログ](https://help.miro.com/hc/en-us/articles/360017571434-Audit-logs) アクティビティを使用してカスタマイズされたポリシーを構築しました |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

潜在的な脅威の監視に加えて、次の Miro ガバナンス アクションを適用および自動化して、検出された脅威を修復できます。

#### サポートされているガバナンス アクション

以下の表は、Miroが支持したガバナンス対策を示しています。

| **Type** | **操作** |
| --- | --- |
| ユーザー ガバナンス | ユーザーにアラートを通知する (Microsoft Entra ID経由) ユーザーに再度サインインを要求する (Microsoft Entra ID経由)  ユーザーの一時停止 (Microsoft Entra ID経由) |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### Miro をMicrosoft Defender for Cloud Appsに接続する

このセクションでは、App Connector API を使用して既存の Miro アカウントにMicrosoft Defender for Cloud Appsを接続する手順について説明します。 この接続を使用すると、Miro の使用状況を可視化して制御できます。

**前提条件**:

- エンタープライズ プランを持つ Miro アカウントが必要です。

#### Miro の設定

コネクタに必要なアプリの登録を作成するには、Miro で次の手順を実行します。

1. 会社の管理者アカウントで [Miro](https://miro.com/app/dashboard/) ポータルにサインインします。
2. 既定のアクセス許可を持つ開発者チームを作成します。
3. 開発者チームで新しいアプリケーションを作成し、[ユーザー認証トークンの有効期限が切れる] 設定がオンになっていることを確認します。
4. **[クライアント ID**] と [**クライアント シークレット] をコピーします**。 後で必要になります。
5. リダイレクト URL を 'https://portal.cloudappsecurity.com/api/oauth/saga' に設定して、'OAuth2.0' を構成します。
6. これらの必要なアクセス許可を付与し、[アプリのインストール] を選択 **して OAuth トークンを取得します**。

- 'auditlogs:read'
- ‘organization:read’

#### Microsoft Defender for Cloud Apps に接続する

Miro を構成したら、次の手順に従ってDefender for Cloud Appsで接続を完了します。

1. [Defender for Cloud Apps](https://portal.cloudAppSecurity.com) ポータルで、[接続済みアプリ&gt;調査] に移動します。
2. [ **アプリ コネクタ** ] ページで、[ **アプリの接続**] を選択し、[ **Miro**] を選択します。
3. 接続ウィザードで、Miro 接続の名前を入力し、[ **Miro の接続**] を選択します。
4. **クライアント ID、クライアント シークレットを**入力し、**Miro で [接続**] を選択します。
5. Defender for Cloud Appsで接続する Miro チームを選択し、もう一度 **[追加**] を選択します。 この Miro チームは、アプリを作成した開発者チームとは異なります。
6. [ **今すぐテスト]** を選択して、接続が成功したことを確認します。 接続が正常に確立された時点から、Defender for Cloud アプリへの監査イベントのフローが開始されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-mural"} -->
## 壁画環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-mural
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: API コネクタを使用して、ユーザー アクティビティを監視し、異常な動作を検出することで、Mural をMicrosoft Defender for Cloud Appsに接続します。

Muralはチームが組織し、プロジェクトに協力して取り組めるオンラインワークスペースです。 Muralは組織にとって重要なデータを保持しており、悪意ある攻撃者の標的となります。

MuralをDefender for Cloud Appsに接続すると、ユーザーの活動をよりよく把握できます。 また、機械学習に基づく異常検出による脅威検知も可能です。

### ミューラル環境への主な脅威

適切な保護なしで壁を接続すると、組織は次の脅威にさらされます。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsは、次の方法で、自分の壁の環境を保護するのに役立ちます。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### ポリシーを使用して壁画を制御する

これらのポリシータイプを使ってMuralを監視・制御できます。

注

**終了したユーザーポリシーによる活動**は、IDプロバイダー(IdP)としてMicrosoft Entra IDが必要です。

| **Type** | **Name** |
| --- | --- |
| **組み込みの異常検出ポリシー** | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要) [複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts) |
| **アクティビティ ポリシー** | [Mural Audit Log API](https://support.mural.co/s/article/audit-logs)を使ってカスタムポリシーを構築しましょう。 |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

また、検出された脅威を修正するために、これらのMuralガバナンスアクションを適用・自動化することもできます:

| **Type** | **操作** |
| --- | --- |
| **ユーザー ガバナンス** | ユーザーにアラートを通知する (Microsoft Entra ID経由) ユーザーに再度サインインを要求する (Microsoft Entra ID経由)  ユーザーの一時停止 (Microsoft Entra ID経由) |

アプリからの脅威の修正について詳しく知りたい方は、「 [接続されたアプリのガバネリング」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)をご覧ください。

### 壁画をMicrosoft Defender for Cloud Appsに接続する

以下の手順では、App Connector APIを使ってMicrosoft Defender for Cloud Appsを既存のMuralアカウントに接続する方法を説明しています。 この接続を使用すると、壁画の使用状況を可視化して制御できます。

#### 前提条件

- Mural Enterprise アカウント。
- 管理者として Mural にサインインしている必要があります。

#### Connect Mural to Defender for Cloud Apps

次の手順を実行して、Mural をDefender for Cloud Appsに接続します。

1. [Mural](https://app.mural.co/) アカウントにサインインします。
2. API キーを作成し、キーをコピーします。
3. Microsoft Defender ポータル**で、[Cloud Apps &gt;&gt; 接続済みアプリ &gt; アプリ コネクタ] &gt; [アプリ&gt; Mural に接続する] の [設定] を**選択します。
4. 接続ウィザードで、インスタンス名を入力し、[ **次へ**] を選択します。
5. Mural ポータルからコピーした API キーを貼り付けて、[送信] を選択 **します**。

接続が確立されると、Defender for Cloud AppsはMural監査ログの取得を開始します。 MuralのAPIログが48時間遅れるため、監査ログのDefender for Cloud Appsへの取り込みも48時間遅れます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-netdocuments"} -->
## NetDocuments 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-netdocuments
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: API コネクタを使用して NetDocuments をMicrosoft Defender for Cloud Appsに接続し、アクティビティを可視化し、異常な動作を検出します。

NetDocumentsは、生産性とコラボレーションのためのクラウドソリューションであり、機密データを保存します。 悪意ある行為者による悪用や人的ミスは、重要な資産を攻撃にさらす可能性があります。

NetDocumentsをDefender for Cloud Appsに接続することで、ユーザーの活動をより正確に把握し、異常な動作を検出できます。

### NetDocuments 環境に対する主な脅威

NetDocuments 環境は、次の主要なセキュリティ上の脅威に直面しています。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsは、次のベスト プラクティスを使用して NetDocuments 環境を保護するのに役立ちます。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### ポリシーを使用して NetDocuments を制御する

次の表に、NetDocuments の制御に使用できるポリシーの種類を示します。

| **Type** | **Name** |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによる活動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user)(IDプロバイダーとしてMicrosoft Entra IDが必要)[通常とは異なるファイル共有アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[異常なファイル削除アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる管理アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる複数のファイルダウンロード アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| アクティビティ ポリシー | NetDocuments [監査ログ](https://support.netdocuments.com/hc/en-us/articles/205220260-Consolidated-Activity-Log) アクティビティによってカスタマイズされたポリシーを構築しました |

注:

ログイン/ログアウト アクティビティは、NetDocuments ではサポートされていません。

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy) 」を参照してください。

### ガバナンス制御を自動化する

また、検出された脅威を修正するためにNetDocumentsのガバナンスアクションを適用・自動化することもできます:

| **Type** | **操作** |
| --- | --- |
| ユーザー ガバナンス | ユーザーにアラートを通知する (Microsoft Entra ID経由) ユーザーに再度サインインを要求する (Microsoft Entra ID経由)  ユーザーの一時停止 (Microsoft Entra ID経由) |

アプリからの脅威の修正について詳しく知りたい方は、「 [接続されたアプリのガバネリング」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)をご覧ください。

### NetDocuments をリアルタイムで保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### SaaS セキュリティ体制管理 (プレビュー)

NetDocumentsをDefender for Cloud Appsに接続すると、Microsoft セキュア スコアで自動的にNetDocumentsのセキュリティ状況の推奨が表示されます。 [セキュリティ スコア] で [ **推奨されるアクション** ] を選択し、 **Product** = **NetDocument** でフィルター処理します。 NetDocument では、 *NetDocument で SSO (シングル サインオン) を採用*するためのセキュリティに関する推奨事項がサポートされています。

詳細については、以下をご覧ください。

- [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### NetDocuments を Microsoft Defender for Cloud Apps に接続する

このセクションでは、App Connector API を使用して既存の NetDocuments アカウントにMicrosoft Defender for Cloud Appsを接続する手順について説明します。 NetDocuments へのDefender for Cloud Apps接続により、管理者は組織の NetDocuments の使用を可視化し、制御できます。

#### NetDocuments の構成

NetDocuments で次の手順を実行して、コネクタのセットアップに必要な値を収集します。

1. 完全な NetDocuments リポジトリ 管理 ユーザーを使用して NetDocuments アカウントにサインインします。
2. リポジトリ ID をコピーします。 Defender for Cloud Appsを構成するときに、[リポジトリ ID] フィールドに**リポジトリ ID を**入力します。
3. アカウントの URL をコピーします。 Defender for Cloud Appsを構成するときに、[アプリケーション URL] フィールドにアカウント **URL を**入力します。 アカウント URL が、次のいずれかの NetDocuments サービス URL と一致していることを確認します。

    | 場所 | URL |
    | --- | --- |
    | 英国 | https://eu.netdocuments.com |
    | オーストラリア | https://au.netdocuments.com |
    | ドイツ | https://de.netdocuments.com |
    | 米国またはその他の場所 | https://vault.netvoyage.com |

#### Defender for Cloud Appsの構成

netDocuments コネクタを作成するには、Defender for Cloud Appsで次の手順を実行します。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、[ **NetDocuments**] を選択します。
3. コネクタのセットアップ ウィンドウで、コネクタにわかりやすい名前を付け、[ **次へ**] を選択します。

    [Image: ユーザーにコネクタの名前を指定するよう求める NetDocuments 接続画面のスクリーンショット。]
4. 詳細の **入力** 画面で、 **リポジトリ ID** と **アプリケーション URL** の値を入力します。

    - **リポジトリ ID**: 保存したアプリ リポジトリ ID。
    - **アプリケーション URL**: 保存した URL。
5. [**次へ**] を選択します。
6. **NetDocuments に接続** を選択します。
7. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

### レート制限と制限事項

NetDocuments コネクタの次のレート制限と制限事項に注意してください。

- 既定のレート制限は、1 分あたり 100,000 要求です。
- ログイン/ログアウト アクティビティは、NetDocuments ではサポートされていません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-office-365"} -->
## Microsoft 365 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-office-365
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Microsoft 365をMicrosoft Defender for Cloud Appsに接続して、アクティビティの監視、監査ログの統合、脅威の検出、共有データの保護、危険なサードパーティ製アプリの特定を行います。

Microsoft 365 は、クラウド ファイル ストレージ、コラボレーション、ビジネス インテリジェンス (BI)、顧客関係管理 (CRM) 用のツールを提供する生産性スイートです。 Microsoft 365は、ユーザーが効率的で効率的な方法で組織内のドキュメントを共有したり、外部パートナーとドキュメントを共有したりするのに役立ちます。 Microsoft 365 を使用すると、機密データが内部だけでなく外部のコラボレーターにも公開されたり、さらに悪いことに共有リンクを介して公開されたりする可能性があります。 これらのデータ露出は、悪意のある行為者や無自在な従業員によって引き起こされることがあります。 Microsoft 365 には、生産性を高めるのに役立つ大規模なサード パーティ製アプリ エコシステムも用意されています。 Microsoft 365でサードパーティ製アプリを使用すると、悪意のあるアプリや過剰な権限を持つアプリの使用リスクにさらされる可能性があります。

Microsoft 365 をDefender for Cloud Appsに接続すると、ユーザーのアクティビティに関する分析情報が向上します。 Defender for Cloud Appsは、機械学習ベースの異常検出と情報保護検出 (外部情報共有の検出など) を使用して脅威を検出するのに役立ちます。 Defender for Cloud Appsでは、自動修復制御も適用され、組織内で有効になっているサード パーティ製アプリからの脅威が検出されます。

Defender for Cloud Apps[は、Microsoft 365 の監査ログ](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/detailed-properties-in-the-office-365-audit-log?view=o365-worldwide&preserve-view=true)と直接統合され、サポートされているすべてのサービスの保護を提供します。 サポートされているサービスの一覧については、「 [監査をサポートする Microsoft 365 サービス](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/search-the-audit-log-in-security-and-compliance#microsoft-365-services-that-support-auditing)」を参照してください。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細情報](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) を参照してください。

### Microsoft 365 のファイル スキャン更新プログラム

Microsoft 365 環境におけるファイル スキャンの効率と精度を向上させるため、Defender for Cloud Apps は Microsoft 365 向けのファイル スキャン プロセスを更新しました。 情報保護ポリシーをアクティブ化しない限り、Defender for Cloud Appsは組織のファイルをスキャンまたは格納しません。

情報保護ポリシーを積極的に使用すると、大量のファイル スキャン アクティビティが原因で、組織のファイルのスキャン期間が長くなる可能性があります。

Defender for Cloud Apps SharePoint と OneDrive の新しいファイル スキャンの機能強化が追加されました。

- SharePoint と OneDrive のファイルのほぼリアルタイムスキャン速度の高速化。
- SharePoint でのファイルのアクセス レベルの識別の向上: SharePoint のファイル アクセス レベルは既定では **内部**としてマークされ、 **プライベート** としてマークされません (SharePoint 内のすべてのファイルにはサイト所有者だけでなく、ファイル所有者がアクセスできるため)。

    注:

    既定の SharePoint ファイル アクセス レベルを **Private** から **Internal** に変更すると、ファイル ポリシーに影響する可能性があります (ファイル ポリシーがSharePointで**内部**ファイルまたは**プライベート** ファイルを探している場合)。

### Microsoft 365環境に対する主な脅威

Microsoft 365環境に対する主な脅威には以下が含まれます:

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 悪意のあるサード パーティ製アプリ
- マルウェア
- フィッシング詐欺
- ランサムウェア
- 管理されていない私物端末の業務利用（BYOD）

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsは、次の方法で環境を保護するのに役立ちます。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [クラウドに保存されている規制対象および機密データを検出、分類、ラベル付け、保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#discover-classify-label-and-protect-regulated-and-sensitive-data-stored-in-the-cloud)
- [環境にアクセスできる OAuth アプリを検出して管理する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-app-permissions)
- [クラウドに保存されているデータに DLP およびコンプライアンス ポリシーを適用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#enforce-dlp-and-compliance-policies-for-data-stored-in-the-cloud)
- [共有データの露出を制限し、コラボレーション ポリシーを実施する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#limit-exposure-of-shared-data-and-enforce-collaboration-policies)
- [フォレンジック調査に操作の監査証跡を活用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### 組み込みのポリシーとポリシー テンプレートを使用して Microsoft 365 を制御する

次の組み込みのポリシー テンプレートを使用して、潜在的な脅威を検出して通知できます。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 このアプリのファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

| タイプ | 氏名 |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要) [マルウェア検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#malware-detection)[複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[ランサムウェア検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#ransomware-activity)[疑わしいメール削除アクティビティ (プレビュー)](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#suspicious-email-deletion-activity-preview)[不審なメール転送](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#suspicious-inbox-forwarding)[異常なファイル削除アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なるファイル共有アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる複数のファイルダウンロード アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| アクティビティ ポリシー テンプレート | 危険な IP アドレスからのログオン  1 人のユーザーによる一括ダウンロード  潜在的なランサムウェア アクティビティ  アクセスレベルの変更 (Teams)  外部ユーザーが追加されました (Teams)  一括削除 (Teams) |
| ファイル ポリシー テンプレート | 未承認のドメインと共有されているファイルを検出する  個人用メール アドレスと共有されているファイルを検出する  PII/PCI/PHI を使用してファイルを検出する |
| OAuth アプリの異常検出ポリシー | [誤解を招く OAuth アプリ名](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-permission-policy#oauth-app-anomaly-detection-policies)[OAuth アプリの誤解を招く発行元名](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-permission-policy#oauth-app-anomaly-detection-policies)[悪意のある OAuth アプリの同意](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-permission-policy#oauth-app-anomaly-detection-policies) |

ポリシーの作成の詳細については、「[Defender for Cloud Apps ポリシーの作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

潜在的な脅威の監視に加えて、次の Microsoft 365 ガバナンス アクションを適用して自動化して、検出された脅威を修復できます。

| タイプ | アクション |
| --- | --- |
| データ ガバナンス | **Onedrive：**<br>- 親フォルダーのアクセス許可を継承する<br>- ファイル/フォルダーをプライベートにする<br>- ファイル/フォルダーを管理者隔離に移動する<br>- ファイル/フォルダーをユーザー隔離領域に移動する<br>- ごみ箱ファイル/フォルダー<br>- 特定のコラボレーターを削除する<br>- ファイル/フォルダーの外部コラボレーターを削除する<br>- Microsoft Purview Information Protection の秘密度ラベルを適用する<br>- Microsoft Purview Information Protection の秘密度ラベルを削除<br><br>**Sharepoint：**<br>- 親フォルダーのアクセス許可を継承する<br>- ファイル/フォルダーをプライベートにする<br>- ファイル/フォルダーを管理者隔離に移動する<br>- ファイル/フォルダーをユーザー隔離領域に移動する<br>- ファイル/フォルダーをユーザー検疫に配置し、所有者のアクセス許可を追加する<br>- ごみ箱ファイル/フォルダー<br>- ファイル/フォルダーの外部コラボレーターを削除する<br>- 特定のコラボレーターを削除する<br>- Microsoft Purview Information Protection の秘密度ラベルを適用する<br>- Microsoft Purview Information Protection の秘密度ラベルを削除 |
| ユーザー ガバナンス | - ユーザーにアラートを通知する (Microsoft Entra ID経由)<br>- ユーザーに再度サインインを要求する (Microsoft Entra ID経由)<br>- ユーザーが侵害されたことを確認する (Microsoft Entra ID経由)<br>- ユーザーの一時停止 (Microsoft Entra ID経由)<br><br>**メモ：** **[ユーザーの再サインインを要求する**]、[**ユーザーが侵害されたことを確認**する]、および **[ユーザーの中断**] アクションは、ゲスト ユーザーではサポートされていません。 |
| OAuth アプリ ガバナンス | - OAuth アプリのアクセス許可を取り消す |

接続されたクラウドアプリからの脅威の是正については、「 [接続アプリのガバナンス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」をご覧ください。

### Microsoft 365 をリアルタイムで保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Defender for Cloud Apps Microsoft 365 との統合

Defender for Cloud Appsでは、従来の Microsoft 365 専用プラットフォームと、一般に Microsoft 365 の *vNext* リリース ファミリと呼ばれる Microsoft 365 サービスの最新のオファリングがサポートされています。

場合によっては、vNextリリースファミリーのサービスが、管理レベルや管理レベルで標準的なマルチテナントMicrosoft 365サービスと若干異なる場合があります。

#### Defender for Cloud Appsでの監査ログのしくみ

Defender for Cloud Apps[は、Microsoft 365 の監査ログ](https://learn.microsoft.com/ja-jp/purview/audit-log-detailed-properties)と直接統合され、サポートされているすべてのサービスから監査されたすべてのイベントを受け取ります。 サポートされているサービスの一覧については、「 [監査をサポートする Microsoft 365 サービス](https://learn.microsoft.com/ja-jp/purview/audit-search#microsoft-365-services-that-support-auditing)」を参照してください。

- Exchange 管理者監査ログは、Microsoft 365 で既定で有効になっています。 管理者 (または管理者権限を持つユーザー) がExchange Online organizationを変更すると、Microsoft 365 監査ログにイベントが記録されます。 Exchange 管理センターを使用するか、Windows PowerShellでコマンドレットを実行して行った変更は、Exchange 管理者監査ログに記録されます。 Exchange での管理者監査ログの詳細については、「 [管理者監査ログ](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/exchange-auditing-reports/view-administrator-audit-log)」を参照してください。
- **Exchange**、**Power BI**、**および Teams** からのイベントは、これらのサービスからのアクティビティがポータルで検出された後にのみ表示されます。
- [複数地域のデプロイ](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/microsoft-365-multi-geo) は、OneDrive でのみサポートされます。
- **Exchange** からのイベントには、アクションを実行したアクター (アプリケーションまたはユーザー) が反映されます。

#### Microsoft Entra統合のしくみ

Microsoft Entraの統合には以下の挙動と制限があります:

- Microsoft Entra IDが Active Directory オンプレミス環境のユーザーと自動的に同期するように設定されている場合、オンプレミス環境の設定はMicrosoft Entra設定をオーバーライドし、[ユーザー ガバナンスの**中断**] アクションの使用が元に戻されます。
- Microsoft Entraサインイン アクティビティの場合、Defender for Cloud Appsは、ActiveSync などのレガシ プロトコルからの対話型サインイン アクティビティとサインイン アクティビティのみを表示します。

    注:

    Microsoft Defender for Cloud Appsは、`Call: OrgIdWsTrust2:process`というラベルが付いたサインイン アクティビティなど、特定のシナリオで非対話型のサインイン イベントを表示します。

    非対話型のサインイン アクティビティは、Microsoft Entra監査ログで表示できます。
- Office アプリが有効になっている場合、Microsoft 365 の一部であるグループも、特定の Office アプリからDefender for Cloud Appsにインポートされます。 たとえば、SharePoint が有効になっている場合、Microsoft 365 グループは SharePoint グループとしてインポートされます。

#### Microsoft 365での検疫のサポート

SharePointとOneDriveの検疫のサポートには、次の制限があります。

- SharePoint と OneDrive では、Defender for Cloud Appsでは、**共有ドキュメント** ライブラリ (SharePoint Online) 内のファイルと**ドキュメント** ライブラリ (OneDrive for Business) 内のファイルに対してのみユーザー検疫がサポートされます。
- SharePoint では、Defender for Cloud Appsは、英語のパスで**共有ドキュメント**を持つファイルに対してのみ検疫タスクをサポートします。

### Microsoft 365 をMicrosoft Defender for Cloud Appsに接続する

アプリ コネクタ API を使用して既存のMicrosoft 365 アカウントにMicrosoft Defender for Cloud Appsを接続するには、次の手順に従います。 Defender for Cloud AppsをMicrosoft 365に接続すると、Microsoft 365の使用を可視化して制御できます。 Microsoft 365 Defender for Cloud Apps保護する方法の詳細については、「[Microsoft 365 の保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-office-365)」を参照してください。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細情報](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) を参照してください。

#### 前提条件

Microsoft 365をDefender for Cloud Appsに接続する前に、以下の前提条件が満たされていることを確認してください。

- Microsoft 365 ファイルのファイル監視を有効にするには、アプリケーション管理者やクラウド アプリケーション管理者などの適切な管理者ロールを持つMicrosoft Entra アカウントでサインインする必要があります。 詳細については、「[Microsoft Entra組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)」を参照してください。
- Microsoft 365 をDefender for Cloud Appsに接続するには、少なくとも 1 つの Microsoft 365 ライセンスが割り当てられている必要があります。
- Defender for Cloud Appsで Microsoft 365 アクティビティの監視を有効にするには、[Microsoft Purview](https://learn.microsoft.com/ja-jp/purview/audit-log-enable-disable) で監査を有効にする必要があります。
- Exchange Onlineのユーザー アクティビティがログに記録される前に、各ユーザー メールボックスに対して Exchange メールボックス監査ログを有効にする必要があります。[「Exchange メールボックスのアクティビティ](https://support.office.com/article/Search-the-audit-log-in-the-Office-365-Security-Compliance-Center-0d4d0f35-390b-4518-800e-0c7ec95e946c)」を参照してください。
- そこからログを取得するには、 [Power BI で監査を有効にする](https://learn.microsoft.com/ja-jp/power-bi/admin/service-admin-auditing) 必要があります。 監査が有効になると、Defender for Cloud Appsはログの取得を開始します (24 時間から 72 時間の遅延)。
- そこからログを取得するには[、Dynamics 365で監査を有効にする](https://learn.microsoft.com/ja-jp/power-platform/admin/enable-use-comprehensive-auditing#enable-auditing)必要があります。 監査が有効になると、Defender for Cloud Appsはログの取得を開始します (24 時間から 72 時間の遅延)。
- マルウェア検出および対応のサポートを受けるには [、サービスプリンシパルAPIを有効にする](https://learn.microsoft.com/ja-jp/graph/api/serviceprincipal-get) 必要があります(サービスプリンシパルAPIはデフォルトで有効です)。 サービス プリンシパル API が有効になると、Defender for Cloud Appsはログの取得を開始します (24 ~ 72 時間の遅延)。

**Microsoft 365 をDefender for Cloud Appsに接続するには**:

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、[ **Microsoft 365**] を選択します。

    [Image: [アプリの接続] ボタンを示すスクリーンショット。]
3. [ **Microsoft 365 コンポーネントの選択** ] ページで、保護するコンポーネントを選択し、[ **接続**] を選択します。 既定では、保護を最大限に行うすべてのコンポーネントが選択されます。

    注:

    - 2026 年 1 月には、完全なセキュリティ カバレッジをサポートするために既定値が追加されました。 2026 年 1 月より前にアプリケーションを構成した場合は、すべての既定のオプションを選択し、もう一度 **[接続** ] を選択して構成を更新してください。
    - 最大限の保護を実現するには、すべての Microsoft 365 コンポーネントを選択することをお勧めします。 **一部の脅威検出と対応機能は、必要なすべてのコンポーネントが適切に選択されていない限り機能しません**。
    - **Microsoft 365 ファイル**の保護を有効にするには、Defender for Cloud Apps ファイルの監視 (**設定**&gt;**Cloud Apps**&gt;&gt;) を有効にする必要があります。

    [Image: [Microsoft 365 ファイル] ボックスがオンになっている [Office 365 コンポーネントの接続] ページを示すスクリーンショット。]
4. [ **リンクのフォロー] ページで** 、[ **Microsoft 365 の接続**] を選択します。
5. Microsoft 365 が正常に接続済みとして表示されたら、[完了] を選択 **します**。
6. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
7. 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

    SaaS セキュリティ体制管理 (SSPM) データは、[**セキュリティ スコア**] ページのMicrosoft Defender ポータルに表示されます。 詳細については、「 [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)」を参照してください。

    注:

    - Microsoft 365 を接続すると、API をプルしている Microsoft 365 に接続されているサード パーティ製アプリケーションなど、過去 1 週間のデータが表示されます。 接続前に API をプルしていないサード パーティ製アプリの場合、既定でオフになっている API がオンになっているDefender for Cloud Appsが原因で、Microsoft 365 に接続した時点から始まるイベントが表示されます。
    - SharePoint または OneDrive でパブリックに共有 ('誰と共有') されているFilesとフォルダーが、間違ってプライベートとして表示される可能性があります。

    Microsoft 365の接続に問題がある場合は、「[App Connector のトラブルシューティング」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-api-connectors-using-error-messages)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-okta"} -->
## Okta 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-okta
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Okta を API コネクタでMicrosoft Defender for Cloud Appsに接続して、管理者アクティビティ、マネージド ユーザー、サインインを監視し、異常な動作を検出します。

ID とアクセス管理ソリューションとして、Okta は組織にとって最もビジネス クリティカルなサービスの鍵を保持します。 Okta は、ユーザーと顧客の認証と承認プロセスを管理します。 悪意のあるアクターによる Okta の悪用や人的エラーによって、最も重要な資産とサービスが潜在的な攻撃にさらされる可能性があります。

Okta を Defender for Cloud Apps に接続すると、Okta 管理者アクティビティ、マネージド ユーザー、顧客サインインに関する分析情報が向上し、異常な動作に対する脅威検出が提供されます。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細情報](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) を参照してください。

### Okta環境に対する主な脅威

- 侵害されたアカウントとインサイダーの脅威

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsは、次のベスト プラクティスを使用して Okta 環境を保護するのに役立ちます。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### OktaのためのSaaSセキュリティ態勢管理

以下の手順でOktaをMicrosoft Defender for Cloud Appsに接続すると、Microsoft セキュア スコアで自動的にセキュリティ推奨を受け取ることができます。

[セキュリティ スコア] で [ **推奨されるアクション** ] を選択し、[ **Product** = **Okta** でフィルター処理します。 たとえば、Okta の推奨事項は次のとおりです。

- *多要素認証を有効にする*
- *Web ユーザーのセッション タイムアウトを有効にする*
- *パスワード要件を強化する*

詳細については、以下を参照してください:

- [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### 組み込みのポリシーとポリシー テンプレートを使用して Okta を制御する

次の組み込みのポリシー テンプレートを使用して、潜在的な脅威を検出して通知できます。

| タイプ | 氏名 |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[ランサムウェア検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#ransomware-activity)[通常とは異なる管理アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| アクティビティ ポリシー テンプレート | 危険な IP アドレスからのログオン |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

現時点では、Okta に使用できるガバナンス コントロールはありません。 このコネクターのガバナンスアクションに興味がある場合は、必要なアクションの詳細を[Microsoft Defenderサポートにお問い合わせください](https://learn.microsoft.com/ja-jp/defender-xdr/contact-defender-support)。

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### Okta をリアルタイムで保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### 前提条件

Okta をDefender for Cloud Appsに接続するには:

- Defender for Cloud Apps専用のOkta管理サービスアカウントを作成しましょう。 このアカウントを使ってコネクタに必要なAPIトークンを生成します。
- Super 管理 アクセス許可を持つアカウントを使用していることを確認します。
- Okta アカウントが確認されていることを確認します。

### Okta をMicrosoft Defender for Cloud Appsに接続する

次の手順では、コネクタ API を使用して既存の Okta アカウントにMicrosoft Defender for Cloud Appsを接続する手順を示します。 この接続を使用すると、Okta の使用を可視化して制御できます。 okta Defender for Cloud Apps保護する方法については、「[Okta を保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-okta)する」を参照してください。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細情報](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) を参照してください。

#### Okta の構成

Okta コンソールで、API のトークンを作成します。 トークンの値をコピーします。 後でトークンの価値が必要になります。

#### Defender for Cloud Appsの構成

Okta接続を完了するために、Defender for Cloud Appsで以下の手順を実行してください:

1. Microsoft Defender ポータルで、**設定**&gt;**Cloud Apps** を選択します。
2. [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
3. [ **アプリ コネクタ] ページで**、[ **+アプリの接続**] を選択し、[ **Okta] を**選択します。

    [Image: Connect Oktaオプション付きのApp connectorsページのスクリーンショットです。]
4. 次のウィンドウで、接続に名前を付け、[ **次へ**] を選択します。
5. [ **詳細の入力** ] ウィンドウの [ **ドメイン** ] フィールドに Okta ドメインを入力し、[ **トークン** ] フィールドにトークンを貼り付けます。
6. [**送信] を**選択して、Defender for Cloud Appsで Okta のトークンを作成します。
7. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

Okta を接続すると、接続の 7 日前にイベントが受信されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-onelogin"} -->
## OneLogin 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-onelogin
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: OneLogin を API コネクタを使用してMicrosoft Defender for Cloud Appsに接続して、管理者アクティビティとマネージド ユーザーサインインを可視化し、異常な動作を検出します。

OneLogin は、ID およびアクセス管理ソリューションとして、組織にとって最もビジネス クリティカルなサービスのキーを保持します。 OneLogin は、ユーザーの認証と承認プロセスを管理します。 悪意のあるアクターまたは人的エラーによる OneLogin の悪用により、最も重要な資産とサービスが潜在的な攻撃にさらされる可能性があります。

OneLogin を Defender for Cloud Apps に接続すると、OneLogin 管理者アクティビティとマネージド ユーザーのサインインに関する分析情報が向上し、異常な動作に対する脅威検出が提供されます。

### OneLogin環境への主な脅威

OneLogin 環境で考慮すべき主な脅威は次のとおりです。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsは、次の方法で OneLogin 環境を保護するのに役立ちます。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### ポリシーを使用して OneLogin を制御する

次の表に、OneLogin アクティビティの監視と制御に使用できるポリシーの種類と検出を示します。

| **Type** | **Name** |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要) [複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[通常とは異なる管理アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる偽装アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| アクティビティ ポリシー | [OneLogin アクティビティ](https://developers.onelogin.com/api-docs/1/events/event-resource)によってカスタマイズされたポリシーを構築しました |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

潜在的な脅威の監視に加えて、次の OneLogin ガバナンス アクションを適用して自動化し、検出された脅威を修正できます。

| **Type** | **操作** |
| --- | --- |
| ユーザー ガバナンス | ユーザーにアラートを通知する (Microsoft Entra ID経由) ユーザーに再度サインインを要求する (Microsoft Entra ID経由)  ユーザーの一時停止 (Microsoft Entra ID経由) |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### OneLogin をリアルタイムで保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### OneLogin を Microsoft Defender for Cloud Apps に接続する

以下の手順では、App Connector APIを使って既存のOneLoginアプリにMicrosoft Defender for Cloud Appsを接続する方法を説明します。 この接続により、organizationの OneLogin の使用を可視化して制御できます。

#### 前提条件

始める前に、以下の前提条件を満たしていることを確認してください。

- OneLogin へのログインに使用される OneLogin アカウントは、スーパー ユーザーである必要があります。 詳細については、「 [OneLogin の管理特権](https://onelogin.service-now.com/kb_view_customer.do?sysparm_article=KB0010391)」を参照してください。

#### OneLogin の構成

コネクタに必要な資格情報を作成するには、OneLogin で次の手順を実行します。

1. OneLogin 管理ポータルにサインインします。
2. **新しい資格情報** を選択します。
3. アプリケーションに**Microsoft Defender for Cloud Apps**という名前を付け、**すべての読み取り**アクセス許可を割り当てます。
4. **クライアント ID** と**クライアント シークレット**をコピーします。 Defender for Cloud Appsで OneLogin コネクタを構成するときに入力します。

#### Defender for Cloud Appsの構成

oneLogin コネクタを作成するには、Defender for Cloud Appsで次の手順を実行します。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、[ **OneLogin] を選択します**。
3. 次のウィンドウで、コネクタにわかりやすい名前を付け、[ **次へ**] を選択します。

    [Image: Defender ポータルで OneLogin を接続するときにインスタンス名を追加する場所を示すスクリーンショット。]
4. [ **詳細の入力** ] ウィンドウで、コピーした **クライアント ID** と **クライアント シークレット** を入力し、[送信] を選択 **します**。
5. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。
6. コネクタが確立された後、すべてのユーザーとそのアクティビティを取得するには、最初の接続に最大 4 時間かかることがあります。
7. コネクタの **[状態]** が **[接続済み**] としてマークされると、コネクタはライブで動作します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-salesforce"} -->
## Salesforce 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-salesforce
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: SALESforce を API コネクタを使用してMicrosoft Defender for Cloud Appsに接続し、ユーザー アクティビティの監視、脅威と外部共有の検出、自動修復の有効化を行います。

主要な CRM クラウド プロバイダーとして、Salesforce には、顧客、価格プレイブック、および主要な取引に関する大量の機密情報がorganization内に組み込まれています。 ビジネスクリティカルなアプリであるため、組織内のユーザーとその外部の他のユーザー (パートナーや請負業者など) は、さまざまな目的で Salesforce にアクセスして使用します。 多くの場合、Salesforce にアクセスするユーザーの大部分はセキュリティに対する意識が低く、意図せずに共有することで機密情報が危険にさらされる可能性があります。 他のインスタンスでは、悪意のあるアクターが最も機密性の高い顧客関連の資産にアクセスする可能性があります。

Salesforce を Defender for Cloud Apps に接続すると、ユーザーのアクティビティに関する分析情報が向上し、機械学習ベースの異常検出と情報保護検出 (外部情報共有の検出など) を使用した脅威検出が提供されます。 Defender for Cloud Appsは、自動修復制御を有効にし、組織内で有効になっているサード パーティ製アプリから脅威を検出することもできます。 始める前に、SalesforceとDefender for Cloud Appsを接続するための前提条件を確認しましょう。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細情報](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) を参照してください。

### Salesforce 環境に対する主な脅威

SalesforceとDefender for Cloud Appsを接続することで、以下の主要な脅威を検出し対応できます。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- 昇格された特権
- セキュリティに対する認識が不十分
- 悪意のあるサード パーティ製アプリと Google アドオン
- ランサムウェア
- 管理されていない私物端末の業務利用（BYOD）

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsは、次の方法で Salesforce 環境を保護するのに役立ちます。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [クラウドに保存されている規制対象および機密データを検出、分類、ラベル付け、保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#discover-classify-label-and-protect-regulated-and-sensitive-data-stored-in-the-cloud)
- [環境にアクセスできる OAuth アプリを検出して管理する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-app-permissions)
- [クラウドに保存されているデータに DLP およびコンプライアンス ポリシーを適用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#enforce-dlp-and-compliance-policies-for-data-stored-in-the-cloud)
- [共有データの露出を制限し、コラボレーション ポリシーを実施する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#limit-exposure-of-shared-data-and-enforce-collaboration-policies)
- [フォレンジック調査に操作の監査証跡を活用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### Salesforce の SaaS セキュリティ体制管理

SalesforceをMicrosoft Defender for Cloud Appsに接続すると、Microsoft セキュア スコアで自動的にSalesforceのセキュリティ推奨を受け取ることができます。 接続手順については、「SalesforceをMicrosoft Defender for Cloud Appsに接続」をご覧ください。

[セキュリティ スコア] で [ **推奨されるアクション** ] を選択し、 **Product** = **Salesforce** でフィルター処理します。 たとえば、Salesforce の推奨事項には次のようなものがあります。

- *多要素認証 (MFA) の登録時に ID 検証を要求する*
- *すべての要求にログイン IP 範囲を適用する*
- *無効なログイン試行の最大数*
- *パスワードの複雑さの要件*

詳細については、以下を参照してください:

- [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### 組み込みのポリシーとポリシー テンプレートを使用して Salesforce を制御する

次の組み込みのポリシー テンプレートを使用して、潜在的な脅威に関する通知を検出して取得します。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 このアプリのファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

| タイプ | 氏名 |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要)[複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[通常とは異なる管理アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[異常なファイル削除アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) (Salesforce API の制限により一時的にサポートされていません)[通常とは異なるファイル共有アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる偽装アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる複数のファイルダウンロード アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| アクティビティ ポリシー テンプレート | 危険な IP アドレスからのログオン1 人のユーザーによる一括ダウンロード |
| ファイル ポリシー テンプレート | 未承認のドメインと共有されているファイルを検出する個人用メール アドレスと共有されているファイルを検出する |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

潜在的な脅威の監視に加えて、次の Salesforce ガバナンス アクションを適用および自動化して、検出された脅威を修復できます。

| タイプ | アクション |
| --- | --- |
| ユーザー ガバナンス | - 保留中のアラートをユーザーに通知する- DLP 違反ダイジェストをファイル所有者に送信する- ユーザーの一時停止- ユーザーにアラートを通知する (Microsoft Entra ID経由)- ユーザーに再度サインインを要求する (Microsoft Entra ID経由)- ユーザーを一時停止する (Microsoft Entra ID経由) |
| OAuth アプリ ガバナンス | - ユーザーの OAuth アプリを取り消す |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### Salesforce をリアルタイムで保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Salesforce をMicrosoft Defender for Cloud Appsに接続する

Salesforce をMicrosoft Defender for Cloud Appsに接続するには、次の前提条件と手順を使用します。

#### 前提条件

SaaSのセキュリティ・ポスチャー管理(SSPM)にはSalesforce Shieldは必要ありません。 その他の統合については、Salesforce ShieldがSalesforceインスタンスで利用可能であることを確認しましょう。

アプリ コネクタ API を使用して既存の Salesforce アカウントにMicrosoft Defender for Cloud Appsを接続するには、次の手順に従います。 Salesforce アプリ コネクタを使用すると、Salesforce の使用を可視化し、制御できます。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細情報](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) を参照してください。

- 接続プロセスを開始する前に、ターゲット Salesforce 組織に Salesforce 接続済みアプリをインストールして承認します。 Salesforce では、接続済みアプリに使用制限が適用されます。 詳細については、「 [接続アプリの使用制限の変更の準備](https://help.salesforce.com/s/articleView?id=005132365&amp;type=1)」を参照してください。
- Microsoft Defender for Cloud Appsの接続に使用する Salesforce サービス アカウントに [**アンインストール済み接続済みアプリの承認]** アクセス許可を割り当てます。 Salesforce では、OAuth 経由でサード パーティ製アプリを接続するには、このアクセス許可が必要です。
- Salesforce アカウントが、REST API アクセスをサポートする次のいずれかのエディションに割り当てられていることを確認します。
    - パフォーマンス
    - Enterprise
    - 無制限
    - Developer
    - プロ。 REST API は、Professional エディションに個別に追加する必要があります。

#### Salesforce の構成

アプリを接続する前に、Salesforceで以下の手順を実行してください:

1. Salesforce アカウントで、Defender for Cloud Apps専用のサービス管理者アカウントを作成します。
2. Defender for Cloud Apps サービス アカウントの新しいプロファイルを作成します。 このプロファイルを使用して、アプリ コネクタを構成します。
3. サービス アカウント プロファイルに次のアクセス許可が含まれていることを確認します。

    - **API が有効**
    - **すべてのデータを表示する**
    - **Salesforce CRM コンテンツの管理**
    - **ユーザーの管理**
    - **[すべてのファイルに対してクエリを実行する](https://go.microsoft.com/fwlink/?linkid=2106480)**
    - **メタデータ API 関数を使用してメタデータを変更する**
    - **セットアップと構成の表示**
4. **Salesforce CRM Content**が組織で有効になっている場合:

    - Defender for Cloud Apps サービス管理者アカウントにSalesforce CRMコンテンツ アクセス権を付与します。
    - サービス アカウント プロファイル **の送信元 IP アドレスへのセッションのロック** をオフにします。
    - **コンテンツ配信とパブリック リンクを**有効にします。

注:

ファイル共有データのクエリを実行するには、Defender for Cloud Appsのコンテンツ配信機能を有効にします。 詳細については、「 [ContentDistribution](https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_contentdistribution.htm)」を参照してください。

#### Defender for Cloud Appsの構成

Defender for Cloud Appsを Salesforce に接続するには、次の手順を実行します。

1. Defender for Cloud Apps コンソールで、[**調査**] を選択し、[**接続済みアプリ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+ アプリの接続** ] を選択し、その後に **Salesforce** を選択します。

    [Image: Defender ポータルで Salesforce アプリ コネクタを追加する方法を示すスクリーンショット。]
3. 次のウィンドウで、接続の名前を入力し、[ **次へ**] を選択します。
4. [ **Follow the link]\(リンクに従って**\) **で、[Connect Salesforce]\(Salesforce の接続**\) を選択します。
5. 「 **Connect Salesforce** 」を選択するとSalesforceのサインインページが開きます。 資格情報を入力して、チームDefender for Cloud Apps Salesforce アプリへのアクセスを許可します。

    [Image: ポップアップと Salesforce 資格情報を入力する方法を示すスクリーンショット。]
6. Salesforce は、チーム情報とアクティビティ ログへのDefender for Cloud Appsアクセスを許可し、任意のチーム メンバーとして任意のアクティビティを実行するかどうかを確認します。 [ **許可] を** 選択して続行します。
7. デプロイの成功または失敗に関する通知を受け取ります。 Defender for Cloud Appsが Salesforce.com で承認されるようになりました。
8. Defender for Cloud Appsコンソールに戻ると、**Salesforce が正常に接続された**というメッセージが表示されます。
9. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

Salesforce に接続した後、Defender for Cloud Appsは、接続の 7 日前からログイン イベントとセットアップ監査証跡エントリを収集し、Salesforce イベント監視ライセンスに応じて過去 30 日間または 1 日のイベント監視データを収集します。

Defender for Cloud Appsは Salesforce API を直接呼び出します。 Salesforce では期間あたりの API 呼び出しの数が制限されるため、Defender for Cloud Appsは各 Salesforce 応答で返される API カウンターを読み取り、使用可能な呼び出しの% を常に 10 個保持します。

Salesforce リアルタイム イベント監視 (プレビュー) を有効にすると、ID 攻撃と OAuth 攻撃の検出待機時間が数時間から数分に短縮されます。 検出には、接続されているアプリ名と ID、アプリのアクセス許可、ユーザー エージェント、IP アドレス、セッション情報など、より多くのコンテキストも含まれます。

注:

- Defender for Cloud Apps のスロットリングは、Salesforce に対して Defender for Cloud Apps 自身が行う API 呼び出しのみに基づいて計算され、Salesforce に対して API 呼び出しを行う他のアプリケーションの呼び出しは考慮されません。 調整による API 呼び出しを制限すると、Defender for Cloud Appsでのデータ インジェストが一時的に遅くなる可能性がありますが、通常、プロセスは夜間に追いつく可能性があります。
- Salesforce インスタンスが英語でない場合は、統合サービス管理者アカウントの適切な **言語** 属性値を選択します。 言語属性を変更するには、 **Administration**&gt;**Users**&gt;**User** に移動し、統合システム管理者アカウントを開きます。 次に **、ロケール設定**&gt;**Language** に移動し、目的の言語を選択します。

Defender for Cloud Appsは、次のスケジュールで Salesforce イベントを処理します。

- 15 分ごとにサインイン イベント
- 監査証跡を 15 分ごとに設定する
- イベント ログは 1 時間ごとに記録されます。 Salesforce イベントの詳細については、「 [イベント監視の使用](https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/using_resources_event_log_files.htm)」を参照してください。

### Salesforce リアルタイム イベント監視を有効にする (プレビュー)

Salesforce コネクタから最も多くの検出範囲と豊富な調査コンテキストを取得するには、Salesforce 管理者が Salesforce Event Manager で一連のイベントの **データの格納** を有効にする必要があります。 その後、Defender for Cloud Apps数分以内に Salesforce Real-Time イベント監視からこれらのイベントを取り込み、それらを使用して、OAuth の不正使用、セッションハイジャック、資格情報の詰め込み、異常な API アクティビティの検出範囲を向上させます。

Salesforce OAuth アプリインベントリには、接続済みアプリと外部クライアント アプリ (ECA) と、各アプリに付与されたアクセス許可と最後に使用された日付も含まれます。 Salesforce の**高度な特権**と**未使用**のアプリの分析情報は、レビューが必要な OAuth アプリを特定するのに役立ちます。 詳細については、「 [アプリケーション インベントリ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/applications-inventory) 」および「 [アプリガバナンスを使用してアプリの詳細を表示](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps)する」を参照してください。

これらのイベントを有効にして、最適な検出範囲を実現します。 これらのイベントを有効にすると、待機時間が短縮され、より堅牢な検出が可能になります。

#### Salesforce Event Manager でイベントを有効にする

必要なイベントを有効にするために、Salesforce Event Managerで以下の手順を実行してください:

1. Salesforce に管理者としてサインインします。
2. `https://YOURDOMAIN.lightning.force.com/lightning/setup/EventManager/home` にアクセスします。
3. 次の各イベントを検索し、 **データの格納を**有効にします。

    - API 異常イベント
    - API イベント
    - 資格情報詰め込みイベント
    - ゲスト ユーザーの異常イベント
    - ID プロバイダー イベント
    - ID 検証イベント
    - 権限セットイベント
    - 異常イベントの報告
    - イベントを報告
    - セッション ハイジャック イベント
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-servicenow"} -->
## ServiceNow 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-servicenow
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: ServiceNow を API コネクタでMicrosoft Defender for Cloud Appsに接続して、ユーザー アクティビティを監視し、異常な動作と機密データの公開を検出します。

ServiceNowは主要なCRMクラウドプロバイダーです。 顧客、内部プロセス、インシデント、レポートに関する機密データを保存します。 ビジネスに不可欠なアプリとして、組織内外のパートナーや契約者など、利用者が利用しています。 多くのユーザーはセキュリティのベストプラクティスを守っていない可能性があります。 意図せずに機密データを共有できたのです。 悪意のあるアクターは、最も機密性の高い顧客資産にアクセスしようとする可能性もあります。

ServiceNow を Defender for Cloud Apps に接続すると、ユーザーのアクティビティに関する分析情報が向上します。 また、機械学習の異常検出と情報保護 (機密性の高い顧客データが ServiceNow にアップロードされるタイミングの識別など) を使用して脅威を検出するのにも役立ちます。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細情報](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) を参照してください。

### 主な脅威

ServiceNow を Defender for Cloud Apps に接続すると、次の脅威に対処できます。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 管理されていない私物端末の業務利用（BYOD）

### Defender for Cloud Appsで環境を守りましょう

以下の方法でServiceNow環境を保護することができます:

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [クラウドに保存されている規制対象および機密データを検出、分類、ラベル付け、保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#discover-classify-label-and-protect-regulated-and-sensitive-data-stored-in-the-cloud)
- [クラウドに保存されているデータに DLP およびコンプライアンス ポリシーを適用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#enforce-dlp-and-compliance-policies-for-data-stored-in-the-cloud)
- [共有データの露出を制限し、コラボレーション ポリシーを実施する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#limit-exposure-of-shared-data-and-enforce-collaboration-policies)
- [フォレンジック調査に操作の監査証跡を活用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### ServiceNow の SaaS セキュリティ体制管理

ServiceNowをMicrosoft Defender for Cloud Appsに接続して、Microsoft セキュア スコアでServiceNowのセキュリティヒントを入手してください。

Secure Scoreで **「推奨アクション**」を選択します。 **Product** = **ServiceNow**でフィルタリングしてください。 その例は次のとおりです。

- *MFA を有効にする*
- *明示的なロール プラグインをアクティブ化する*
- *高セキュリティ プラグインを有効にする*
- *スクリプト要求の承認を有効にする*

詳細については、以下を参照してください:

- [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### 組み込みのポリシーとポリシー テンプレートを使用して ServiceNow を制御する

次の組み込みのポリシー テンプレートを使用して、潜在的な脅威を検出して通知できます。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 このアプリのファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

| タイプ | 氏名 |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country) |
| [疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要)[複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[ランサムウェア検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#ransomware-activity)[通常とは異なる複数のファイルダウンロード アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |  |
| アクティビティ ポリシー テンプレート | 危険な IP アドレスからのログオン1 人のユーザーによる一括ダウンロード |
| ファイル ポリシー テンプレート | 未承認のドメインと共有されているファイルを検出する個人用メール アドレスと共有されているファイルを検出するPII/PCI/PHI を使用してファイルを検出する |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

また、検出された脅威を修正するためにServiceNowのガバナンス操作を自動化することもできます。 これらの操作はMicrosoft Entra IDを通じて実行されます:

| タイプ | アクション |
| --- | --- |
| ユーザー ガバナンス | - ユーザーにアラートを通知する (Microsoft Entra ID経由)- ユーザーに再度サインインを要求する (Microsoft Entra ID経由)- ユーザーを一時停止する (Microsoft Entra ID経由) |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### ServiceNow をリアルタイムで保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### ServiceNow をMicrosoft Defender for Cloud Appsに接続する

App Connector APIを使って、既存のServiceNowアカウントにMicrosoft Defender for Cloud Appsを接続してください。 ServiceNow アプリ コネクタを使用すると、ServiceNow の使用を可視化し、制御できます。 脅威検出、ガバナンス管理、リアルタイム保護のガイダンスについては、 [Protect ServiceNow](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-servicenow)をご覧ください。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細情報](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) を参照してください。

#### 前提条件

- ServiceNow を Defender for Cloud Apps に接続するには、
- ServiceNow インスタンスは API アクセスをサポートする必要があります。
- 管理者ロールが必要です。
- 接続を確立するために使用する管理者アカウントには、API を使用するためのアクセス許可が必要です。

Defender for Cloud Appsでは、次の ServiceNow バージョンがサポートされています。

- ユーレカ
- フィジー
- ジュネーブ
- ヘルシンキ
- イスタンブール
- ジャカルタ
- キングストン
- ロンドン
- マドリード
- ニューヨーク
- オーランド
- パリ
- ケベック
- ローマ
- サンディエゴ
- 東京
- ユタ 州
- Vancouver
- ワシントン
- ザナドゥ
- 横浜
- チューリッヒ
- Australia

詳細については、 [ServiceNow OAuth アプリケーションのドキュメントを参照してください](https://docs.servicenow.com/bundle/paris-platform-administration/page/administer/security/concept/c_OAuthApplications.html#c_OAuthApplications)。

ヒント

Fuji 以降のリリースで使用できる OAuth アプリ トークンを使用して ServiceNow をデプロイすることをお勧めします。 詳細については、「 [ServiceNow で OAuth アプリケーションを構成する」を](https://docs.servicenow.com/bundle/paris-platform-administration/page/administer/security/concept/c_OAuthApplications.html#c_OAuthApplications)参照してください。

以前のリリースでは、ユーザー名とパスワードを使用する レガシ接続モード が使用されています。指定されたユーザー名とパスワードは API トークンの生成にのみ使用され、初期接続プロセスの後には保存されません。

#### OAuth を使用して ServiceNow をDefender for Cloud Appsに接続する方法

ServiceNow で OAuth プロファイルを作成し、Defender for Cloud Appsに接続するには、次の手順を実行します。

1. 管理 アカウントで ServiceNow アカウントにサインインします。

    注:

    以前のリリースでは、ユーザー/パスワードに基づいて レガシ接続モード を使用できます。 指定されたユーザー名/パスワードは API トークンの生成にのみ使用され、最初の接続プロセスの後には保存されません。
2. 新しい OAuth プロファイルを作成し、[ **外部クライアント用の OAuth API エンドポイントの作成**] を選択します。
3. 次の **アプリケーション レジストリの [新しいレコード** ] フィールドに入力します。

    1. OAuth プロファイルの名前 (CloudAppSecurity など) を入力します。
    2. **クライアント ID** をコピーします。 後で必要になります。
    3. [ **クライアント シークレット** ] フィールドに文字列を入力します。 空のままにすると、ランダムシークレットが自動的に生成されます。 後でコピーして保存します。
    4. **アクセス トークンの有効期間**を少なくとも 3,600 に増やします。
    5. **範囲**制限値を**広範囲**に変更してください。
4. 定義された OAuth の名前を選択し、[ **更新トークンの有効期間]** を **7,776,000 秒** (90 日) に変更します。
5. 接続がアクティブなままになるように、内部プロシージャを確立します。

    1. 更新トークンの有効期限が予想される前に、古い更新トークンを取り消してください。
    2. Microsoft Defender ポータルで、同じクライアント ID とクライアント シークレットを使用して、既存のコネクタを編集します。 これにより、新しい更新トークンが生成されます。

    注:

    トークンローテーションは90日ごとに繰り返されるプロセスです。 トークンの有効期限が切れると、ServiceNowの接続が機能しなくなります。

#### ServiceNow をMicrosoft Defender for Cloud Appsに接続する

Microsoft Defender ポータルで接続を完了するには、次の手順に従います。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、[ **ServiceNow**] を選択します。

    [Image: Defender ポータルで ServiceNow コネクタを見つける場所を示すスクリーンショット。]
3. 次のウィンドウで、接続に名前を付け、[ **次へ**] を選択します。
4. [ **詳細の入力** ] ページで、[ **OAuth トークンを使用して接続する (推奨)]** を選択します。 [**次へ**] を選択します。

    [Image: ServiceNow App Connector の詳細ダイアログのスクリーンショット。]
5. ServiceNowのユーザー名を見つけるには、ServiceNowポータルで「 **Users** 」へ行き、表で自分の名前を見つけてください。 (任意)このステップで非管理者ユーザーを使用するには、以下のセクションの手順に従って非管理者ユーザーを作成します。
6. [ **OAuth の詳細] ページで** 、 **クライアント ID** と **クライアント シークレット**を入力します。 [**次へ**] を選択します。
7. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

ServiceNow に接続すると、接続の 1 時間前にイベントが受信されます。

#### オプション:ServiceNowで非管理者ユーザーを作成する

##### ステップ1:ServiceNowでカスタムアクセス制御リスト(ACL)を作成する

1. 管理者アカウントでServiceNowにサインインしてください。
2. **Elevate Roles**メニューを開き、**管理者**と**security\_admin**の両方を有効にしてください。 これらの昇格ロールは、特定のテーブルのACLを作成するために必要です。
3. **Access Control(ACL)**設定へナビゲーションします。
4. 以下のテーブルそれぞれに対して **Read**ACLを作成します:
    - sys\_user
    - sys\_user\_group
    - sys\_user\_grmember
    - sys\_user\_has\_role
    - sys\_properties
    - v\_plugin
    - sysevent\_script\_action
    - sys\_attachment
    - sys\_attachment\_doc
    - sysevent(システムイベント)
    - syslog\_transaction
    - インシデント
    - sys\_user\_role\_contains
5. 各ACLについて、 **Type** = **record**、 **Operation** = **read**、 **Name** = テーブル名、 **Required Role** = **custom\_table\_access**などのカスタムロールを設定します。
6. 管理を簡素化するために、すべてのACLで同じカスタムロールを使いましょう。

##### ステップ2:非管理者ユーザーを作成する

1. ServiceNow で、[**ユーザー管理**] &gt;**[ユーザー]** に移動します。
2. 新しいユーザー アカウントを作成します。
3. ユーザー名とパスワードは、統合設定時に使うために記録してください。
4. 新しく作成したユーザープロフィールを開きます。
5. **ロール**セクションへスクロールしてください。
6. ステップ1で作成したカスタムロール(例えば **custom\_table\_access**)をユーザーに割り当てます。

#### レガシ ServiceNow 接続

ServiceNow をDefender for Cloud Appsに接続するには、管理者レベルのアクセス許可を持ち、ServiceNow インスタンスが API アクセスをサポートしていることを確認する必要があります。

1. 管理 アカウントで ServiceNow アカウントにサインインします。
2. Defender for Cloud Appsの新しいサービス アカウントを作成し、新しく作成したアカウントに管理ロールをアタッチします。
3. REST API プラグインがオンになっていることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-slack"} -->
## Slack Enterprise 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-slack
- Service: defender-for-cloud-apps
- Article date: 2026-06-16
- Summary: Slack Enterprise を API コネクタを使用してMicrosoft Defender for Cloud Appsに接続して、ユーザー アクティビティを可視化し、異常な動作を検出します。

Slack は、組織が 1 か所で共同作業やコミュニケーションを行うのに役立つクラウド サービスです。 クラウドでの効果的なコラボレーションの利点と共に、organizationの最も重要な資産が脅威にさらされる可能性があります。 公開される資産には、潜在的に機密情報、コラボレーション、パートナーシップの詳細などを含むメッセージ、チャネル、ファイルが含まれます。 このデータの漏えいを防ぐには、悪意のあるアクターやセキュリティに気付いていないインサイダーが機密情報を流出させるのを防ぐために、継続的な監視が必要です。

Slack Enterprise をDefender for Cloud Appsに接続すると、ユーザーのアクティビティに関する分析情報が向上し、異常な動作に対する脅威検出が提供されます。

### Slack Enterprise 環境に対する主な脅威

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsは、次のベスト プラクティスを使用して Slack Enterprise 環境を保護するのに役立ちます。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### ポリシーを使用して Slack を制御する

次の表に、Slack アクティビティの監視と制御に使用できるポリシーの種類を示します。

| **Type** | **Name** |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要) [複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[通常とは異なる管理アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる偽装アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| アクティビティ ポリシー | [Slack 監査ログ](https://api.slack.com/admins/audit-logs#audit_logs_actions) アクティビティによってカスタマイズされたポリシーを構築しました |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

潜在的な脅威の監視に加えて、次の Slack ガバナンス アクションを適用して自動化して、検出された脅威を修復できます。

| **Type** | **操作** |
| --- | --- |
| ユーザー ガバナンス | ユーザーにアラートを通知する (Microsoft Entra ID経由) ユーザーに再度サインインを要求する (Microsoft Entra ID経由)  ユーザーの一時停止 (Microsoft Entra ID経由) |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### Slack をリアルタイムで保護する

[ゲストをセキュリティで保護して共同作業し、](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Slack をMicrosoft Defender for Cloud Appsに接続する

次の手順では、App Connector API を使用して既存の Slack にMicrosoft Defender for Cloud Appsを接続する方法について説明します。 この接続により、organizationの Slack の使用を可視化して制御できます。

#### 前提条件

- Slack テナントは、次の要件を満たす必要があります。
    - Slack テナントには **Enterprise** ライセンスが必要です。 Defender for Cloud Appsは、非エンタープライズ ライセンスをサポートしていません。
    - Slack テナントで **Discovery API** が有効になっている必要があります。 Slack テナントに対して **Discovery API** を有効にするには、Slack サポートにお問い合わせください。
- 組織の所有者は、コネクタをインストールする前に、ブラウザー内で Slack organizationにログインする必要があります。

#### Slack をDefender for Cloud Appsに接続する

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、[Slack] を選択 **します**。
3. 次のウィンドウで、コネクタにわかりやすい名前を付け、[ **次へ**] を選択します。

    [Image: Defender ポータルでインスタンス名を入力する場所を示すスクリーンショット。]
4. [ **外部リンク** ] ページで、[ **Slack の接続**] を選択します。

    [Image: 外部リンクを入力して Slack に接続する場所を示すスクリーンショット。]
5. Slack ページにリダイレクトされます。 組織の所有者が Slack organizationに既にログインしていることを確認します。
6. Slack認証ページで、右上のドロップダウンから正しい組織を選択してください。
7. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

    注:

    - 最初の接続には、接続の 7 日前にすべてのユーザーとそのアクティビティを取得するまでに最大 4 時間かかることがあります。
    - コネクタの **[状態]** が **[接続済み**] としてマークされると、コネクタはライブ状態になり、動作します。
    - 受信したアクティビティは、Slack 監査ログ API からのアクティビティです。 [Slack のドキュメント](https://api.slack.com/admins/audit-logs#audit_logs_actions)で確認できます。
    - **Slack メッセージの送信** アクティビティは、Slack API コネクタからではなく、 [条件付きアクセス アプリ制御](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)から受信できるアクティビティです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-smartsheet"} -->
## Smartsheet を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-smartsheet
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Smartsheet を API コネクタを使用してMicrosoft Defender for Cloud Appsに接続して、アクティビティを監視し、異常な動作を検出します。

生産性向上とコラボレーションを支援するクラウドソリューションとして、Smartsheet はお客様の組織にとって重要な機密情報を保持しています。 悪意のあるアクターによる Smartsheet の悪用や人的エラーにより、最も重要な資産とサービスが潜在的な攻撃にさらされる可能性があります。

Smartsheet をDefender for Cloud Appsに接続すると、Smartsheet アクティビティに関する分析情報が向上し、異常な動作に対する脅威検出が提供されます。

### Smartsheet環境に対する主な脅威

Smartsheet をDefender for Cloud Appsに接続すると、次のような脅威に対処できます。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

次のベスト プラクティスを使用して、環境を保護します。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### ポリシーを使用して Smartsheet を制御する

次のポリシーは、Smartsheet の監視と制御に役立ちます。

| **Type** | **名前** |
| --- | --- |
| 組み込みの異常検出ポリシー | [通常とは異なるファイル共有アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[異常なファイル削除アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる管理アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる複数のファイルダウンロード アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| アクティビティ ポリシー | Smartsheet [監査ログ](https://smartsheet.redoc.ly/tag/eventsObjects) アクティビティによってカスタマイズされたポリシーを構築する |

注:

- ログイン/ログアウト アクティビティは Smartsheet ではサポートされていません。
- Smartsheet アクティビティには IP アドレスが含まれていません。

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

検出された脅威を修正するために、Defender for Cloud Appsで次の Smartsheet ガバナンス アクションを自動化できます。

| **Type** | **操作** |
| --- | --- |
| ユーザー ガバナンス | (Microsoft Entra ID を使用して) ユーザーにアラートを通知する ユーザーに再度サインインを要求する (Microsoft Entra ID 経由)  ユーザーを一時停止する (Microsoft Entra ID 経由) |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### Smartsheet をリアルタイムで保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Smartsheet を Microsoft Defender for Cloud Apps に接続する

以下の手順では、Microsoft Defender for Cloud AppsをApp Connector APIを通じて既存のSmartsheetに接続する方法を説明しています。 結果として得られる接続により、organizationの Smartsheet の使用を可視化して制御できます。

#### 前提条件

Smartsheetを接続する前に、以下の前提条件が満たされているか確認してください:

- Platinum パッケージを使用する Enterprise プランの一部である Smartsheet ライセンスが必要です。
- Smartsheet へのログインに使用する Smartsheet ユーザーは、システム 管理である必要があります。
- イベント レポートは、スタンドアロン購入または Advance Platinum パッケージを使用した Enterprise プランを使用して、Smartsheet で有効にする必要があります。
- Smartsheet アカウントは、 **smartsheet.com**ドメインに存在する必要があります。 これらのドメインは現在サポートされていません。
    - smartsheet.au
    - smartsheet.eu
    - smartsheetgov.com

#### Smartsheet の構成

1. 登録して、既存の Smartsheet アカウントに開発者ツールを追加します。

    1. [\[Developer Sandbox Account Registration\]\(開発者サンドボックス アカウントの登録](https://developers.smartsheet.com/register/)\) ページに移動します。
    2. テキスト ボックスに Smartsheet のメール アドレスを入力します。

        [Image: 開発者サンドボックスアカウント登録ページのスクリーンショットで、開発者ツール登録用のメールアドレステキストボックスがあります。]
    3. アクティブ化メールがメールボックスに表示されます。 ライセンス認証メールを使用して開発者ツールをアクティブ化します。
    4. Smartsheet で、[ **開発者プロファイルの作成**] を選択します。 名前とメール アドレスを入力します。 [ **保存] を選択** し、[ **閉じる**] を選択します。

        [Image: 名前とメールアドレスを入力するための欄がある「開発者プロフィール作成」フォームのスクリーンショットです。]
2. Smartsheet で、[ **開発者ツール**] を選択します。

    [Image: 開発者ツールオプションを選択していたSmartsheetメニューのスクリーンショットです。]
3. [ **開発者ツール** ] ダイアログで、[ **新しいアプリの作成**] を選択します。

    [Image: 開発者ツールのスクリーンショットで「新しいアプリを作成」オプションがあります。]
4. [ **新しいアプリの作成** ] ダイアログで、次の値を指定します。

    - **アプリ名**: たとえば、**Microsoft Defender for Cloud Apps**。
    - **アプリの説明**: たとえば、**Microsoft Defender for Cloud Appsはその API を介して Smartsheet に接続し、ユーザーのアクティビティ内の脅威を検出します。**
    - **アプリ URL**: `https://portal.cloudappsecurity.com`
    - **アプリの連絡先/サポート**: `https://learn.microsoft.com/cloud-app-security/support-and-ts`
    - **アプリ リダイレクト URL**: `https://portal.cloudappsecurity.com/api/oauth/saga`
    - **アプリの発行?**: を選択します。
    - **ロゴ**: 空白のままにします。

        [Image: OAuthアプリの詳細(アプリ名、説明、リダイレクトURLなど)を入力するための「Create New App」ダイアログのスクリーンショットです。]
5. [**保存**] を選択します。 生成された **アプリ クライアント ID** と **アプリ シークレット** をコピーします。 これらの値は、Defender for Cloud Appsを構成するときに必要になります。

#### Defender for Cloud Appsの構成

注:

統合を構成する Smartsheet ユーザーは、コネクタがインストールされた後でも、常に Smartsheet 管理者のままである必要があります。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] タブで、[ **+アプリの接続**] を選択し、[ **Smartsheet**] を選択します。
3. 次のウィンドウで、コネクタにわかりやすい名前を付け、[ **次へ**] を選択します。

    [Image: Connect Smartsheetオプションが選択されたアプリのコネクタダイアログのスクリーンショットです。]
4. [ **詳細の入力** ] 画面で、これらの値を入力し、[ **次へ**] を選択します。

    - **クライアント ID**: 前に保存したアプリ クライアント ID。
    - **クライアント シークレット**: 前に保存したアプリ シークレット。
5. [ **外部リンク** ] ページで、[ **スマートシートの接続**] を選択します。
6. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。
7. 最初の接続には、接続の 7 日前にすべてのユーザーとそのアクティビティを取得するまでに最大 4 時間かかることがあります。
8. コネクタの **[状態]** が **[接続済み**] としてマークされると、コネクタはライブ状態になり、動作します。

### レート制限と制限事項

既定のレート制限は、1 分あたり 300 要求です。 詳細については、 [Smartsheet のドキュメントを参照してください](https://smartsheet.redoc.ly/#section/Work-at-Scale/Rate-Limiting)。

制限事項は次のとおりです。

- Smartsheet では、ログインおよびログアウト アクティビティはサポートされていません。
- Smartsheet アクティビティには IP アドレスが含まれていません。
- システム アクティビティは Smartsheet アカウント名で表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-webex"} -->
## Cisco Webex 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-webex
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: API コネクタを使用して Cisco Webex をMicrosoft Defender for Cloud Appsに接続し、アクティビティの可視性、情報保護の検出、自動化されたガバナンス制御を実現します。

Cisco Webex は通信およびコラボレーション プラットフォームとして、organization全体で効率的なコミュニケーションとコラボレーションを実現します。 データと資産交換に Cisco Webex を使用すると、機密性の高い組織の情報が外部ユーザーに公開される場合があります。たとえば、従業員との会話に参加しているチャット ルームなどです。

Cisco Webex を Defender for Cloud Apps に接続すると、ユーザーのアクティビティに関する分析情報が向上し、情報保護の検出が提供され、自動ガバナンス制御が可能になります。

### 主な脅威

Cisco Webex の使用により、組織が次の脅威にさらされる可能性があります。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- ランサムウェア
- 管理されていない私物端末の業務利用（BYOD）

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsは、次のベスト プラクティスを使用して Cisco Webex 環境を保護するのに役立ちます。

- [クラウドに保存されているデータに DLP およびコンプライアンス ポリシーを適用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#enforce-dlp-and-compliance-policies-for-data-stored-in-the-cloud)
- [共有データの露出を制限し、コラボレーション ポリシーを実施する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#limit-exposure-of-shared-data-and-enforce-collaboration-policies)
- [フォレンジック調査に操作の監査証跡を活用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### 組み込みのポリシーとポリシー テンプレートを使用して Cisco Webex を制御する

次の組み込みのポリシー テンプレートを使用して、潜在的な脅威を検出して通知できます。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 このアプリのファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

| タイプ | 氏名 |
| --- | --- |
| 組み込みの異常検出ポリシー | [終了したユーザーによる活動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user)(IDプロバイダーとしてMicrosoft Entra IDが必要)[ランサムウェア検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#ransomware-activity)[異常なファイル削除アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なるファイル共有アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる複数のファイルダウンロード アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| ファイル ポリシー テンプレート | 未承認のドメインと共有されているファイルを検出する個人用メール アドレスと共有されているファイルを検出する |
| アクティビティ ポリシー テンプレート | 1 人のユーザーによる一括ダウンロード潜在的なランサムウェア アクティビティ |

注:

Cisco Webex を接続した後、Webex 会議を使用すると、添付ファイルはチャットで共有されている場合にのみDefender for Cloud Appsに取り込まれます。 会議で共有されている添付ファイルは取り込まれません。

ポリシーの作成の詳細については、「[Defender for Cloud Appsでポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

潜在的な脅威の監視に加えて、次の Cisco Webex ガバナンス アクションを適用および自動化して、検出された脅威を修復できます。

| タイプ | アクション |
| --- | --- |
| ユーザー ガバナンス | - ユーザーにアラートを通知する (Microsoft Entra ID 経由)- ユーザーにもう一度サインインすることを要求する (Microsoft Entra ID 経由)- ユーザーの一時停止 (Microsoft Entra ID 経由) |
| データ ガバナンス | - ごみ箱ファイル |

アプリからの脅威の修復の詳細については、「 [接続されているアプリのガバナンス アクション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### Cisco Webex をリアルタイムで保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Cisco Webex をMicrosoft Defender for Cloud Appsに接続する

コネクタ API を使用して、Microsoft Defender for Cloud Appsを既存の Cisco Webex アカウントに接続します。 Microsoft Defender for Cloud AppsをCisco Webexアカウントに接続することで、Webexユーザー、アクティビティ、ファイルを可視化し管理できます。 Defender for Cloud Appsが Cisco Webex を保護する方法については、「Cisco Webex を[保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-webex)する」を参照してください。

**前提条件**:

- 接続用の専用サービス アカウントを作成することをお勧めします。 これにより、Webex で送信されたメッセージの削除など、Webex で実行されたガバナンス アクションがこのアカウントから実行されていることを確認できます。 そうしないと、Defender for Cloud Apps Webex に接続した管理者の名前が、アクションを実行したユーザーとして表示されます。
- Webex には、完全な管理者**ロールと**コンプライアンス責任者ロールが必要です ([**ロールとセキュリティ**]&gt;**管理者ロール**)。

    [Image: Webex で必要な前提条件の完全管理者およびコンプライアンス責任者ロールのスクリーンショット。]

**Webex をDefender for Cloud Appsに接続するには**:

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] をクリックし、その後に **Cisco Webex** をクリックします。
3. 次のウィンドウで、コネクタに名前を付け、[ **次へ**] を選択します。

    [Image: Defender for Cloud Appsの [Cisco Webex コネクタ名と構成] ダイアログのスクリーンショット。]
4. [ **リンクに従う** ] ページで、[ **Cisco Webex の接続**] を選択します。 [Webex サインイン] ページが開きます。 資格情報を入力して、チームの Webex インスタンスへのDefender for Cloud Appsアクセスを許可します。
5. Webex から、チーム情報へのDefender for Cloud Appsアクセス、アクティビティ ログ、およびチーム メンバーとしてのアクティビティの実行を許可するかどうかを確認するメッセージが表示されます。 続行するには、[ **許可**] をクリックします。
6. Defender for Cloud Apps コンソールに戻ると、Webex が正常に接続されたことを示すメッセージが表示されます。
7. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

Webex を接続すると、接続の 7 日前にイベントが受信されます。 Defender for Cloud Appsは、過去 3 か月間のイベントをスキャンします。 デフォルトの3か月間のDefender for Cloud Appsイベントスキャン期間を延長するには、Cisco Webex Proライセンスを持ち、Defender for Cloud Appsサポートにチケットを開設する必要があります。

アプリの接続に問題がある場合は、「 [アプリ コネクタのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-api-connectors-using-error-messages)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-workday"} -->
## Workday 環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-workday
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Workday を API コネクタでMicrosoft Defender for Cloud Appsに接続して、ユーザー アクティビティを監視し、異常な動作を検出します。

Workday は、主要な HCM ソリューションとして、従業員の個人データ、契約、ベンダーの詳細など、organizationで最も機密性の高い情報の一部を保持します。 このデータの漏えいを防ぐには、悪意のあるアクターやセキュリティに気付いていない内部関係者が機密情報を流出させるのを防ぐために、継続的な監視が必要です。

Workday を Defender for Cloud Apps に接続すると、ユーザーのアクティビティに関する分析情報が向上し、異常な動作に対する脅威検出が提供されます。 始める前に、WorkdayとDefender for Cloud Appsを接続するための前提条件を確認してください。

### Workday環境に対する主な脅威

Workday デプロイは、一般的に次の脅威に直面します。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsを使用して Workday 環境を保護するには、次のガイダンスを使用します。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### 組み込みのポリシーとポリシー テンプレートを使用して Workday を制御する

次の組み込みのポリシー テンプレートを使用して、潜在的な脅威を検出して通知できます。

| タイプ | 氏名 |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel) |
| アクティビティ ポリシー テンプレート | 危険な IP アドレスからのログオン |

ポリシー作成の詳細については、「 [クラウドアプリ制御のためのポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」をご覧ください。

### ガバナンス制御を自動化する

現時点では、Workday で使用できるガバナンス コントロールはありません。 このコネクターのガバナンスアクションにご興味がある場合は、必要なアクションの詳細を[Microsoft Defenderサポートにご連絡](https://learn.microsoft.com/ja-jp/defender-xdr/contact-defender-support)ください。

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### リアルタイムで Workday を保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Workday をMicrosoft Defender for Cloud Appsに接続する

次の手順では、アプリ コネクタ API を使用して既存の Workday アカウントにMicrosoft Defender for Cloud Appsを接続する方法について説明します。 App Connector APIを通じてDefender for Cloud AppsをWorkdayアカウントに接続することで、Workdayの使用状況を可視化し、コントロールできます。 Defender for Cloud Appsが Workday を保護する方法の詳細については、「Protect [Workday](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-workday)」を参照してください。

#### クイックスタート:WorkdayをDefender for Cloud Appsに接続する

前提条件を構成し、Workday の手順を実行する方法を示すクイック スタート ビデオをご覧ください。 クイックスタート動画で示されたWorkdayの前提条件と設定ステップを完了したら、次にWorkdayコネクターを追加できます。

注:

この動画には、セキュリティ グループの**Set Up: Tenant Setup – System**権限を構成するための前提となる手順は含まれていません。 セットアップ **:テナント設定 – システム** 権限も必ず設定してください。

#### 前提条件

Defender for Cloud Appsへの接続に使用される Workday アカウントは、セキュリティ グループ (新規または既存) のメンバーである必要があります。 Workday 統合システム ユーザーの使用をお勧めします。 セキュリティ グループには、次のドメイン セキュリティ ポリシーに対して次のアクセス許可が選択されている必要があります。

| 機能領域 | ドメイン セキュリティ ポリシー | サブドメイン セキュリティ ポリシー | レポート/タスク権限 | 統合アクセス許可 |
| --- | --- | --- | --- | --- |
| システム | セットアップ: テナント設定 – 全般 | セットアップ: テナントのセットアップ – セキュリティ | 表示 | 取得、配置 |
| システム | セットアップ: テナント設定 – 全般 | 設定: テナント設定 – システム | 表示 | なし |
| システム | セキュリティ管理 |  | 表示 | 取得、配置 |
| システム | システム監査 |  | 表示 | 取得 |
| スタッフ | ワーカー データ: スタッフ | 作業者データ: 公開作業者レポート | 表示 | 取得 |

注:

- セキュリティ グループのアクセス許可を設定するために使用されるアカウントは、Workday 管理者である必要があります。
- アクセス許可を設定するには、"機能領域のドメイン セキュリティ ポリシー" を検索し、各機能領域 ("System"/"Staffing") を検索し、表に一覧表示されているアクセス許可を付与します。
- すべてのアクセス許可が設定されたら、"保留中のセキュリティ ポリシーの変更のアクティブ化" を検索し、変更を承認します。

Workday 統合ユーザー、セキュリティ グループ、およびアクセス許可の設定の詳細については、「統合 [または外部エンドポイントへの Workday へのアクセスを許可](https://go.microsoft.com/fwlink/?linkid=2103212) する」ガイド (Workday ドキュメント/コミュニティ資格情報を使用してアクセス可能) の手順 1 から 4 を参照してください。

#### OAuth を使用して Workday をDefender for Cloud Appsに接続する方法

Workday で次の手順を実行して、OAuth 接続を準備します。

1. 前提条件で説明されているセキュリティ グループのメンバーであるアカウントで Workday にサインインします。
2. [テナントのセットアップ - システムの編集] を検索し、[ **ユーザー アクティビティ ログ]** で [ **ユーザー アクティビティ ログを有効にする]** を選択します。

    [Image: [ユーザー アクティビティログを有効にする] オプションが選択されている [Workday テナントのセットアップ] ページのスクリーンショット。]
3. [テナントのセットアップ - セキュリティの編集] を検索し、[ **OAuth 2.0 設定]** で [ **OAuth 2.0 クライアントが有効]** を選択します。
4. [API クライアントの登録] を検索し、[ **API クライアントの登録 - タスク**] を選択します。
5. [ **API クライアントの登録** ] ページで、次の情報を入力し、[ **OK**] を選択します。

    | フィールド名 | 値 |
    | --- | --- |
    | クライアント名 | Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス） |
    | クライアント許可タイプ | 承認コードの付与 |
    | アクセス トークンの種類 | ベアラー |
    | リダイレクトURI | `https://portal.cloudappsecurity.com/api/oauth/connect`**注**: 米国政府機関 GCC High のお客様の場合は、次の値を入力します。 `https://portal.cloudappsecurity.us/api/oauth/connect` |
    | 期限切れでない更新トークン | はい |
    | スコープ (機能領域) | **スタッフ配置** と **システム** |

    [Image: クライアント名、許可の種類、およびスコープ フィールドを含む Workday Register API クライアント ページのスクリーンショット。]
6. 登録が完了したら、次のパラメーターをメモし、[完了] を選択 **します**。

    - クライアント ID
    - クライアント シークレット
    - Workday REST API エンドポイント
    - トークン エンドポイント
    - 承認エンドポイント

    [Image: クライアント ID、クライアント シークレット、エンドポイントの値を示す Workday API クライアント登録確認のスクリーンショット。]

注:

Workday アカウントが SAML SSO で有効になっている場合は、 `'redirect=n'` クエリ文字列パラメーターを承認エンドポイントに追加します。

承認エンドポイントに他のクエリ文字列パラメーターが既にある場合は、承認エンドポイントの末尾に `'&redirect=n'` を追加します。 承認エンドポイントにクエリ文字列パラメーターがない場合は、承認エンドポイントの末尾に `'?redirect=n'` を追加します。

#### Defender for Cloud Appsを Workday に接続する方法

workday コネクタを追加するには、Microsoft Defender for Cloud Appsの次の手順を実行します。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、[ **Workday**] を選択します。

    [Image: [アプリの接続] オプションが選択され、[Workday] が選択されている [アプリ コネクタ] ページのスクリーンショット。]
3. 次の画面で、コネクタに名前を付け、[ **次へ**] を選択します。

    [Image: [Workday app connector setup](Workday アプリ コネクタのセットアップ) ページのスクリーンショット。コネクタ インスタンス名フィールドが表示されています。]
4. 詳細 **入力** ページで、Workday APIクライアント登録時に確認したClient ID、Client Secret、Workday REST APIエンドポイント、トークンエンドポイント、認証エンドポイントの各値を入力し、「 **次」**を選択します。

    [Image: Workday コネクタの [Enter details](https://learn.microsoft.com/ja-jp/defender-cloud-apps/詳細の入力) ページのスクリーンショット。[クライアント ID]、[クライアント シークレット]、および [エンドポイント] フィールドが表示されています。]
5. [ **外部リンク** ] ページで、[ **Connect Workday]\(Workday の接続\**) を選択します。
6. Workday に、Workday アカウントへのDefender for Cloud Appsアクセスを許可するかどうかを確認するポップアップが表示されます。 続行するには、[許可] を選択 **します**。

    [Image: Defender for Cloud Apps にアカウントへのアクセスを許可するよう求める Workday のアクセス許可プロンプトのスクリーンショット。]
7. Defender for Cloud Appsに、Workday が正常に接続されたことを示すメッセージが表示されます。
8. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。

注:

Workday に接続すると、接続の 7 日前にイベントが受信されます。

注:

テストのためにDefender for Cloud Appsを Workday サンドボックス アカウントに接続している場合は、Workday によってサンドボックス アカウントが毎週更新され、Defender for Cloud Apps接続が失敗することに注意してください。 テストを続行するには、Defender for Cloud Appsでサンドボックス環境を毎週再接続する必要があります。

アプリの接続に問題がある場合は、「 [アプリ コネクタのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-api-connectors-using-error-messages)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-workplace"} -->
## 職場の環境を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-workplace
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Workplace by Meta を API コネクタを使用してMicrosoft Defender for Cloud Appsに接続して、ユーザー アクティビティを監視し、疑わしい動作を検出します。

Workplace by MetaはMetaが開発したコラボレーションツールです。 グループワーク、インスタントメッセージ、ビデオ通話、ニュース共有を一つの場所でまとめています。 クラウドコラボレーションには多くの利点がありますが、同時に重要な資産が脅威にさらされることもあります。 これらの資産には、機密データやパートナーシップの詳細を含む可能性のあるメッセージ、投稿、ファイルが含まれます。 悪意のある行為者や不注意な内部者がこのデータを漏洩するのを防ぐためには、継続的な監視が必要です。

Workplace by MetaをDefender for Cloud Appsに接続することで、ユーザーの活動をより正確に把握し、異常な行動を検出できます。

### Workplace by Meta に対する主な脅威

Metaによる職場の主な脅威は以下の通りです:

- 侵害されたアカウントとインサイダーの脅威
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Defender for Cloud Appsは、次の方法で Workplace by Meta 環境を保護するのに役立ちます。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### ポリシーを使用して Workplace by Meta を制御する

次の表に、Workplace by Meta を制御するために使用できるポリシーの種類を示します。

| タイプ | 氏名 |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[通常とは異なる国/地域からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[不審な IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[無効化されたユーザーによって実行されたアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (ID プロバイダー (IdP) として Microsoft Entra ID が必要)[複数回のログイン失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[異常な管理アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[異常ななりすましアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| アクティビティ ポリシー | Workplace by Meta アクティビティによってカスタマイズされたポリシーを構築しました |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

脅威の監視に加え、職場ガバナンスの自動化も可能で、検出された問題を修正できます。

| タイプ | アクション |
| --- | --- |
| ユーザー ガバナンス | アラート時にユーザーに通知する (Microsoft Entra ID を介して) ユーザーに再度サインインすることを要求する (Microsoft Entra ID 経由) ユーザーを一時停止する (Microsoft Entra ID 経由) |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### リアルタイムで Workplace by Meta を保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Workplace by Meta の SaaS セキュリティ体制管理 (プレビュー)

APIコネクタを使ってWorkplace by MetaをDefender for Cloud Appsに接続すると、Microsoft セキュア スコア内のWorkplaceのセキュリティ状況の推奨が自動的に表示されます。 [セキュリティ スコア] で [ **推奨されるアクション** ] を選択し、 **Product** = **Workplace** でフィルター処理します。 Workplace では、 *Workplace by Meta で SSO (シングル サインオン) を採用*するためのセキュリティに関する推奨事項がサポートされています。

詳細については、以下を参照してください:

- [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### Workplace by Meta to Connect Workplace to Microsoft Defender for Cloud Apps

以下の情報は、APIコネクターを使ってWorkplace by MetaとDefender for Cloud Appsを接続する現在のサポート状況を説明しています。

注:

[Meta from Meta による Workplace from Meta の予定廃止に関する通知](https://www.workplace.com/help/work/1167689491269151)により、Meta API コネクタから Workplace への新しい接続はサポートされなくなりました。 既存の Workplace from Meta 接続がある場合は、引き続き期待どおりに動作します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-zendesk"} -->
## Zendesk を保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-zendesk
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: API コネクタを使用して Zendesk をMicrosoft Defender for Cloud Appsに接続して、管理者アクティビティを可視化し、異常な動作を検出します。

Zendeskはカスタマーサービス向けソフトウェアソリューションとして、お客様の組織の機密情報を保持しています。 悪意のあるアクターによる Zendesk の悪用や人的エラーによって、最も重要な資産とサービスが潜在的な攻撃にさらされる可能性があります。

Zendesk を Defender for Cloud Apps に接続すると、Zendesk の管理者アクティビティに関する分析情報が向上し、Zendesk の異常なユーザーと管理者のアクティビティに対する脅威検出が提供されます。

### Zendesk環境に対する主な脅威

適切な保護なしで Zendesk を使用すると、組織が次の脅威にさらされる可能性があります。

- 侵害されたアカウントとインサイダーの脅威
- データ漏洩
- セキュリティに対する認識が不十分
- 未管理の私物デバイス持ち込み (BYOD)

### Defender for Cloud Appsが環境を保護するのにどのように役立つか

Zendesk 環境を保護するには、次のDefender for Cloud Appsベスト プラクティスを使用します。

- [クラウドの脅威、侵害されたアカウント、悪意のある内部関係者を検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#detect-cloud-threats-compromised-accounts-malicious-insiders-and-ransomware)
- [フォレンジック調査のために操作の監査証跡を利用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#use-the-audit-trail-of-activities-for-forensic-investigations)

### ポリシーを使用して Zendesk を制御する

次の表に、Zendesk アクティビティの監視と制御に使用できるポリシーの種類を示します。

| タイプ | 氏名 |
| --- | --- |
| 組み込みの異常検出ポリシー | [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)[頻度の低い国からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)[疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)[不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)[終了したユーザーによって実行されるアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-performed-by-terminated-user) (IdP としてMicrosoft Entra IDが必要) [複数回のログイン試行の失敗](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)[通常とは異なる管理アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user)[通常とは異なる偽装アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#unusual-activities-by-user) |
| アクティビティ ポリシー | Zendesk 監査ログによってカスタマイズされたポリシーを構築しました |

ポリシーの作成の詳細については、「ポリシーの [作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#create-a-policy)」を参照してください。

### ガバナンス制御を自動化する

潜在的な脅威の監視に加えて、次の Zendesk ガバナンス アクションを適用して自動化して、検出された脅威を修復できます。

| タイプ | アクション |
| --- | --- |
| ユーザー ガバナンス | ユーザーにアラートを通知する (Microsoft Entra ID経由) ユーザーに再度サインインを要求する (Microsoft Entra ID経由)  ユーザーの一時停止 (Microsoft Entra ID経由) |

アプリからの脅威の修復の詳細については、「 [接続されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

### Zendesk をリアルタイムで保護する

[外部ユーザーをセキュリティで保護して共同作業し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#secure-collaboration-with-external-users-by-enforcing-real-time-session-controls)、[機密データのダウンロードをアンマネージド デバイスまたは危険なデバイスにブロックして保護するための](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#block-and-protect-download-of-sensitive-data-to-unmanaged-or-risky-devices)ベスト プラクティスを確認します。

### Zendesk向けSaaSセキュリティポスチャー管理

サービスとしてのソフトウェア (SaaS) のセキュリティ体制管理は、SaaS アプリのセキュリティ構成の評価と改善に役立ちます。 Zendesk をMicrosoft Defender for Cloud Appsに接続すると、Microsoft セキュア スコアで Zendesk のセキュリティ体制に関する推奨事項が自動的に表示されます。 [セキュリティ スコア] で [ **推奨されるアクション** ] を選択し、 **Product** = **Zendesk** でフィルター処理します。 たとえば、Zendesk の推奨事項は次のとおりです。

- *多要素認証を有効にする (MFA)*
- *ユーザーのセッション タイムアウトを有効にする*
- *IP 制限を有効にする*
- *管理者がパスワードを設定することをブロックします。*

詳細については、以下を参照してください:

- [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### Zendesk を Microsoft Defender for Cloud Apps に接続する

次の手順では、App Connector API を使用して既存の Zendesk にMicrosoft Defender for Cloud Appsを接続する方法について説明します。 この接続により、organizationの Zendesk の使用を可視化して制御できます。

#### 前提条件

- Zendesk へのログインに使用する Zendesk ユーザーは管理者である必要があります。
- サポートされている Zendesk ライセンス:
    - Enterprise
    - エンタープライズ・プラス

注:

管理者ではない Zendesk ユーザーと Zendesk をDefender for Cloud Appsに接続すると、接続エラーが発生します。

#### Zendesk の構成

コネクタに必要なOAuth認証情報を作成するには、Zendeskで以下の手順を実行します。

1. [ **OAuth クライアントの追加] を選択します**。
2. **新しい資格情報** を選択します。 次の項目に入力してください:

    - クライアント名: **Microsoft Defender for Cloud Apps** (別の名前を選択することもできます)。
    - 説明: **Microsoft Defender for Cloud Apps API Connector** (別の説明を選択することもできます)。
    - 会社: **Microsoft Defender for Cloud Apps** (別の会社を選択することもできます)。
    - 一意の識別子: **microsoft\_cloud\_app\_security**（別の一意の識別子を選択することもできます）。
    - クライアントの種類: **機密**
    - リダイレクト先 URL: `https://portal.cloudappsecurity.com/api/oauth/saga`

        注:

        - 米国政府機関 GCC のお客様の場合は、次の値を入力します。 `https://portal.cloudappsecuritygov.com/api/oauth/saga`
        - 米国政府機関 GCC High のお客様の場合は、次の値を入力します。 `https://portal.cloudappsecurity.us/api/oauth/saga`
3. 生成された **シークレット** をコピーします。 今後の手順で必要になります。

#### Defender for Cloud Appsの構成

注:

統合を構成している Zendesk ユーザーは、コネクタのインストール後も常に Zendesk 管理者のままである必要があります。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
2. [ **アプリ コネクタ** ] ページで、[ **+アプリの接続**] を選択し、[ **Zendesk**] を選択します。
3. 次のウィンドウで、コネクタにわかりやすい名前を付け、[ **次へ**] を選択します。

    [Image: Defender ポータルでインスタンス名を追加する場所を示すスクリーンショット。]
4. [ **詳細の入力** ] ページで、次のフィールドを入力し、[ **次へ**] を選択します。

    - **クライアント ID**: Zendesk 管理ポータルで OAuth アプリを作成したときに使用した一意の識別子。
    - **クライアント シークレット**: 保存したシークレット。
    - **クライアント エンドポイント**: Zendesk URL。 `<account_name>.zendesk.com`である必要があります。
5. [ **外部リンク** ] ページで、[ **Zendesk の接続**] を選択します。
6. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。 接続されている App Connector の状態が **[接続済み**] になっていることを確認します。
7. 最初の接続には、接続の 7 日前にすべてのユーザーとそのアクティビティを取得するまでに最大 4 時間かかることがあります。
8. コネクタの **[状態]** が **[接続済み**] としてマークされると、コネクタはライブ状態になり、動作します。

注:

- Microsoft では、有効期間の短いアクセス トークンを使用することをお勧めします。 Zendesk は現在、有効期間の短いトークンをサポートしていません。 セキュリティのベスト プラクティスとして、6 か月ごとにトークンを更新することをお勧めします。 古いアクセス トークンを更新および取り消すには、「トークンの [取り消し](https://developer.zendesk.com/api-reference/ticketing/oauth/oauth_tokens/#revoke-token)」を参照してください。 古いトークンを取り消した後、新しいシークレットを作成し、Zendesk コネクタを再接続します。
- システム アクティビティは **Zendesk** アカウント名で表示されます。

### Zendeskコネクターのレート制限

既定のレート制限は、1 分あたり 200 要求です。 レート制限を引き上げるには、 [サポート チケットを開きます](https://learn.microsoft.com/ja-jp/defender-xdr/contact-defender-support)。

すべてのサブスクリプションの最大レート制限の詳細については、「 [Zendesk Suite プランの制限](https://developer.zendesk.com/api-reference/ticketing/account-configuration/usage_limits/#zendesk-support-plan-limits)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/protect-zoom"} -->
## Zoom に接続 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-zoom
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、使用を可視化および制御するために API コネクタを使用して Zoom 環境をDefender for Cloud Appsに接続する方法について説明します。

Zoom は、オンラインのビデオ会議とコラボレーション ツールです。 Zoomは組織の重要なデータを保持しており、この露出がZoomを悪意ある攻撃者の標的にしています。 この記事では、API コネクタを使用して Zoom 環境をMicrosoft Defender for Cloud Appsに接続する方法について説明します。 この接続が完了したら、Zoom アクティビティを監視し、脅威を検出し、セキュリティ体制の推奨事項を確認して、組織の Zoom データを保護できます。 始める前に、以下のセクションに記載されている前提条件を確認し、ZoomをDefender for Cloud Appsに接続する環境が整っているか確認してください。

このアプリ コネクタを使用して、Microsoft セキュア スコア に反映されたセキュリティ制御を使用して SaaS セキュリティ態勢管理 (SSPM) 機能にアクセスします。 [詳細情報](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) を参照してください。

### SaaS セキュリティ体制管理

Microsoft セキュア スコア のズームに関するセキュリティ体制の推奨事項を確認するには、[ **コネクタ** ] タブを使用して、 `“account:read:admin`、 `chat_channel:read:admin` 、 `user:read:admin”` のアクセス許可を持つ API コネクタを作成します。 [セキュリティ スコア] で [ **推奨されるアクション** ] を選択し、 **Product** = **Zoom** でフィルター処理します。

たとえば、Zoom の推奨事項は次のとおりです。

- *多要素認証を有効にする (MFA)*
- Web ユーザーのセッション タイムアウトを有効にする
- *すべての Zoom 会議でエンドツーエンドの暗号化を適用する*

コネクタが既に存在し、Zoom の推奨事項がまだ表示されない場合は、API コネクタを切断し、 `“account:read:admin`、 `chat_channel:read:admin` 、 `user:read:admin”` のアクセス許可で再接続して接続を更新します。

SaaS セキュリティ体制の管理とMicrosoft セキュア スコアの詳細については、以下を参照してください。

- [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

#### 前提条件

Zoom をDefender for Cloud Appsに接続する前に、次の前提条件があることを確認してください。

- Zoom PRO プラン以上
- Zoom API にアクセスするために必要な、アカウント所有者または管理者として Zoom にアクセスします。

#### 制限事項

Zoom をDefender for Cloud Appsに接続する場合は、次の制限事項に注意してください。

- 管理者アカウントは、Zoom to Defender for Cloud Appsの接続中に最初の同意を付与するためにのみ使用されます。 Defender for Cloud Appsは、毎日のトランザクションに OAuth アプリを使用します。
- Zoom コネクタで使用される認証メカニズムでは、同じユーザー資格情報を使用する 2 つの個別のコネクタはサポートされていません。
- 既存の認証トークンを使用して新しいインスタンスを作成すると、古いコネクタ トークンが取り消され、"不正な資格情報" エラーが発生します。

#### レート制限

Zoom コネクタには、次の API レート制限が適用されます。

- **Pro アカウント**: 1 秒あたり 30 要求
- **ビジネス アカウント**: 1 秒あたり 80 要求

### Zoom to Defender for Cloud Appsに接続する方法

ZoomをMicrosoft Defender for Cloud Appsに接続するには以下の手順を実行してください:

1. アカウント所有者または管理者として Zoom にサインインします。
2. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **アプリ コネクタ**] を選択します。
3. [ **アプリ コネクタ** ] ページで、[ **+ アプリの接続**] を選択し、[ズーム] を選択 **します**。

    [Image: App Connectors の &gt; Zoom ポップアップのスクリーンショット。]
4. ポップアップの [ **インスタンス名** ] ページで、コネクタにわかりやすい名前を付け、[ **次へ**] を選択します。
5. [ **外部リンク** ] ページで、[ **ズームの接続**] を選択します。 [ズーム] ページにリダイレクトされます。そこで、接続を許可するように求められます。
6. [ズーム] で、 を選択して接続を許可します。

    Microsoft Defender XDR、ポップアップの **[外部リンク**] ページが更新され、接続されていることを確認します。 例:

    [Image: Microsoft Defender XDRの成功メッセージのスクリーンショット。]
7. Microsoft Defender XDRポップアップで、[完了] を選択**します**。

    注:

    コネクタの **[状態]** が **[接続済み**] としてマークされると、コネクタはライブ状態になり、動作します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/proxy-deployment-any-app-idp"} -->
## 条件付きアクセス アプリ制御用に Microsoft IdP 以外のカスタム アプリをオンボードする - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-any-app-idp
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Microsoft IdP 以外のカスタム アプリに対して、Microsoft Defender for Cloud Appsを使用して条件付きアクセス アプリ制御をデプロイする方法について説明します。

Microsoft Defender for Cloud アプリのアクセスとセッション制御は、カタログ アプリとカスタム アプリの両方で機能します。 Microsoft Entra ID アプリは、条件付きアクセス アプリ制御を使用するように自動的にオンボードされますが、Microsoft IdP 以外で作業している場合は、アプリを手動でオンボードする必要があります。

このセクションでは、Defender for Cloud Appsで動作するように IdP を構成する方法と、各カスタム アプリを手動でオンボードする方法について説明します。 一方、[Microsoft IdP 以外のカタログ アプリは、IdP](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-featured-idp) とDefender for Cloud Appsの統合を構成すると自動的にオンボードされます。

### 前提条件

始める前に、環境が以下の要件を満たしているか確認してください:

- 条件付きアクセス アプリ制御を使用するには、組織で次のライセンスを所有している必要があります。

    - ID プロバイダー (IdP) ソリューションで必要なライセンス
    - Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- シングル サインオンでアプリを構成する必要がある
- アプリは SAML 2.0 認証プロトコルで構成する必要があります。

### アプリのオンボード/メンテナンスリストに管理者を追加する

アプリの条件付きアクセス制御のオンボードと保守を行う管理者を追加します。

1. Defenderポータルで、**条件付きアクセスアプリコントロール&gt;Cloud Apps &gt;設定を選択してください。アプリのオンボーディング/メンテナンス&gt;**。
2. アプリをオンボードするユーザーのユーザー名またはメールを入力し、[保存] を選択 **します**。

詳細については、「[管理 表示ツール バーを使用した診断とトラブルシューティング」を参照してください](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-proxy#diagnose-and-troubleshoot-with-the-admin-view-toolbar)。

### Defender for Cloud Appsで動作するように IdP を構成する

次の手順では、他の IdP ソリューションからアプリ セッションをDefender for Cloud Appsにルーティングする方法について説明します。

ヒント

次の記事では、この手順の詳細な例を示します。

- [PingOne IdP を構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-idp-pingone)
- [AD FS IdP を構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-idp-adfs)
- [Okta IdP を構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-idp-okta)

**Defender for Cloud Appsで動作するように IdP を構成するには**:

1. Microsoft Defender XDRで、[**設定] &gt; [Cloud Apps &gt;接続済みアプリ] &gt; [条件付きアクセス アプリ制御アプリ**] を選択します。
2. [ **条件付きアクセス アプリ制御アプリ** ] ページで、[ **+ 追加**] を選択します。
3. [ **ID プロバイダーを使用して SAML アプリケーションを追加** する] ダイアログで、[ **アプリの検索** ] ドロップダウンを選択し、デプロイするアプリを選択します。 アプリが選択されている状態で、[ **スタート ウィザード**] を選択します。
4. ウィザードの **[APP INFORMATION]** ページで、アプリからメタデータ ファイルをアップロードするか、アプリ データを手動で入力します。

    次の情報を必ず入力してください。

    - **アサーション コンシューマー サービスの URL**。 これは、アプリが IdP から SAML アサーションを受信するために使用する URL です。
    - アプリで SAML 証明書が提供されている場合。 このような場合は、**... SAML 証明書を使用** オプションを選択し、その後、証明書ファイルをアップロードします。

    完了したら、[ **次へ** ] を選択して続行します。
5. ウィザードの **[IDENTITY PROVIDER** ] ページで、指示に従って IdP のポータルで新しいカスタム アプリを設定します。

    注:

    IdP によっては、必要な手順が異なる場合があります。 次の理由で説明されているように、外部構成を実行することをお勧めします。

    - 一部の ID プロバイダーでは、ギャラリー/カタログ アプリの SAML 属性または URL プロパティを変更できません。
    - カスタム アプリを構成する場合は、organizationの既存の構成された動作を変更することなく、Defender for Cloud Appsアクセスとセッション制御を使用してアプリをテストできます。

    アプリのシングル サインオン構成情報をコピーします。 これらの値は、この手順のステップ8でIdPのカスタムアプリ設定を設定する際に入力します。 完了したら、[ **次へ** ] を選択して続行します。
6. ウィザードの **[IDENTITY PROVIDER** ] ページで、IdP からメタデータ ファイルをアップロードするか、アプリ データを手動で入力します。

    次の情報を必ず入力してください。

    - **シングル サインオン サービス URL**。 これは、IdP がシングル サインオン要求を受信するために使用する URL です。
    - ご利用のIdPから提供される場合は、SAML証明書。 このような場合は、[ **ID プロバイダーの SAML 証明書を使用** する] オプションを選択し、証明書ファイルをアップロードします。
7. ウィザードの **IDENTITY PROVIDER** ページを進め、シングルサインオンURLと、この手順のステップ8でIdPのカスタムアプリ設定を設定する際に入力するすべての属性と値をコピーしてください。

    完了したら、[ **次へ** ] を選択して続行します。
8. IdP のポータルを参照し、IdP 構成にコピーする値を入力します。 通常、これらの設定は IdP のカスタム アプリ設定領域にあります。

    1. 前の手順からコピーしたアプリのシングル サインオン URL を入力します。 一部のプロバイダーは、シングル サインオン URL を *応答 URL* として参照できます。
    2. 前の手順からコピーした属性と値をアプリのプロパティに追加します。 一部のプロバイダーは、 *ユーザー属性* または *要求*と参照できます。

        新しいアプリの属性が 1024 文字に制限されている場合は、まず関連する属性を含まないアプリを作成し、後でアプリを編集して追加します。
    3. 名前識別子がメール アドレスの形式であることを確認します。
    4. 完了したら、必ず設定を保存してください。
9. Defender for Cloud Appsに戻り、ウィザードの **[APP CHANGES]** ページで、SAML シングル サインオン URL をコピーし、Microsoft Defender for Cloud Apps SAML 証明書をダウンロードします。 SAML シングル サインオン URL は、Defender for Cloud Apps の条件付きアクセス アプリ制御で使用する場合の、アプリ用にカスタマイズされた URL です。
10. アプリのポータルを参照し、次のようにシングル サインオン設定を構成します。

    1. (推奨)現在の設定のバックアップを作成します。
    2. ID プロバイダーのサインイン URL フィールドの値を、前の手順でコピーしたDefender for Cloud Apps SAML シングル サインオン URL に置き換えます。 このフィールドの特定の名前は、アプリによって異なる場合があります。
    3. 前の手順でダウンロードしたDefender for Cloud Apps SAML 証明書をアップロードします。
    4. 変更は必ず保存してください。
11. ウィザードで [ **完了]** を選択して構成を完了します。

Defender for Cloud Appsによってカスタマイズされた値でアプリのシングル サインオン設定を保存すると、アプリに関連付けられているすべてのサインイン要求が、Defender for Cloud Appsと条件付きアクセス アプリ制御によってルーティングされます。

注:

Defender for Cloud Apps SAML 証明書は 1 年間有効です。 有効期限が切れた後、新しいを生成する必要があります。

### アプリを条件付きアクセス アプリ制御に登録する

アプリ カタログに自動的に設定されないカスタム アプリを使用している場合は、手動で追加する必要があります。

**アプリが既に追加されているかどうかをチェックするには**:

1. Microsoft Defender XDRで、[**Cloud Apps &gt;設定] &gt; [接続済みアプリ] &gt; [条件付きアクセス アプリ制御アプリ**] を選択します。
2. [ **アプリ: アプリの選択...** ] ドロップダウン メニューを選択して、アプリを検索します。

アプリが既に一覧に表示されている場合は、[そのポリシーの対象ユーザーを使用してアプリにサインイン](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-featured-idp#sign-in-to-your-app-using-a-user-scoped-to-the-policy)に進みます。

**アプリを手動で追加するには**:

1. 新しいアプリがある場合は、オンボードする新しいアプリがあることを通知するバナーがページの上部に表示されます。 [ **新しいアプリの表示** ] リンクを選択して表示します。
2. [**検出された Azure AD アプリ**] ダイアログで、たとえば [**ログイン URL**] の値を使用して、アプリを探します。 [ **+** ] ボタンを選択し、[ **追加] を選択** してカスタム アプリとしてオンボードします。

### ルート証明書をインストールする

アプリごとに正しい **現在の CA** 証明書または **次の CA** 証明書を使用していることを確認します。

**証明書をインストールするには、証明書**ごとに次の手順を繰り返します。

1. [ **現在のユーザー** ] または [ **ローカル コンピューター**] を選択して、証明書を開いてインストールします。
2. 証明書を配置する場所を確認するメッセージが表示されたら、[ **信頼されたルート証明機関**] を参照します。
3. [ **OK] を** 選択し、必要に応じて **[完了] を選択** して手順を完了します。
4. ブラウザーを再起動し、アプリをもう一度開き、メッセージが表示されたら **[続行** ] を選択します。
5. Microsoft Defender XDRで、[**設定] &gt; [Cloud Apps &gt;接続済みアプリ&gt;条件付きアクセス アプリ制御アプリ**] を選択し、アプリが引き続き表に一覧表示されていることを確認します。

詳細については、「 [アプリが条件付きアクセス アプリ制御アプリ ページに表示されない](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-proxy#app-doesnt-appear-on-the-conditional-access-app-control-apps-page)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/proxy-deployment-featured-idp"} -->
## 条件付きアクセス アプリ制御用に Microsoft 以外の IdP カタログ アプリをオンボードする - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-featured-idp
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Microsoft IdP 以外のカタログ アプリに対して、Microsoft Defender for Cloud Appsを使用して条件付きアクセス アプリ制御を展開する方法について説明します。

Microsoft Defender for Cloud アプリのアクセスとセッション制御は、カタログ アプリとカスタム アプリの両方で機能します。 Microsoft Entra ID アプリは、条件付きアクセス アプリ制御を使用するように自動的にオンボードされますが、Microsoft IdP 以外で作業している場合は、アプリを手動でオンボードする必要があります。

この記事では、Defender for Cloud Appsで動作するように IdP を構成する方法について説明します。 IdP とDefender for Cloud Appsを統合すると、条件付きアクセス アプリ制御のために IdP からすべてのカタログ アプリが自動的にオンボードされます。

### 前提条件

始める前に、環境が以下の要件を満たしているか確認してください:

- 条件付きアクセス アプリ制御を使用するには、組織で次のライセンスを所有している必要があります。

    - ID プロバイダー (IdP) ソリューションで必要なライセンス
    - Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- シングル サインオンでアプリを構成する必要がある
- アプリは SAML 2.0 認証プロトコルで構成する必要があります。

この記事の手順を完全に実行してテストするには、セッションまたはアクセス ポリシーが構成されている必要があります。 詳細については、以下を参照してください:

- [Microsoft Defender for Cloud Apps アクセス ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/access-policy-aad)
- [Microsoft Defender for Cloud Apps セッション ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad)

### Defender for Cloud Appsで動作するように IdP を構成する

次の手順では、他の IdP ソリューションからアプリ セッションをDefender for Cloud Appsにルーティングする方法について説明します。

ヒント

次の記事では、この手順の詳細な例を示します。

- [PingOne IdP を構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-idp-pingone)
- [AD FS IdP を構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-idp-adfs)
- [Okta IdP を構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-idp-okta)

**Defender for Cloud Appsで動作するように IdP を構成するには**:

1. Microsoft Defender XDRで、[**設定] &gt; [Cloud Apps &gt;接続済みアプリ] &gt; [条件付きアクセス アプリ制御アプリ**] を選択します。
2. [ **条件付きアクセス アプリ制御アプリ** ] ページで、[ **+ 追加**] を選択します。
3. [ **ID プロバイダーを使用して SAML アプリケーションを追加** する] ダイアログで、[ **アプリの検索** ] ドロップダウンを選択し、デプロイするアプリを選択します。 アプリが選択されている状態で、[ **スタート ウィザード**] を選択します。
4. ウィザードの **[APP INFORMATION]** ページで、アプリからメタデータ ファイルをアップロードするか、アプリ データを手動で入力します。

    次の情報を必ず入力してください。

    - **アサーション コンシューマー サービスの URL**。 これは、アプリが IdP から SAML アサーションを受信するために使用する URL です。
    - アプリで SAML 証明書が提供されている場合。 このような場合は、**... SAML 証明書を使用** オプションを選択し、その後、証明書ファイルをアップロードします。

    完了したら、[ **次へ** ] を選択して続行します。
5. ウィザードの **[IDENTITY PROVIDER** ] ページで、指示に従って IdP のポータルで新しいカスタム アプリを設定します。

    注:

    IdP によっては、必要な手順が異なる場合があります。 次の理由で説明されているように、外部構成を実行することをお勧めします。

    - 一部の ID プロバイダーでは、ギャラリー/カタログ アプリの SAML 属性または URL プロパティを変更できません。
    - カスタム アプリを構成する場合は、organizationの既存の構成された動作を変更することなく、Defender for Cloud Appsアクセスとセッション制御を使用してアプリをテストできます。

    アプリのシングルサインオン設定情報をコピーしてください。以下のIdP設定ステップで入力します。 完了したら、[ **次へ** ] を選択して続行します。
6. ウィザードの **[IDENTITY PROVIDER** ] ページで、IdP からメタデータ ファイルをアップロードするか、アプリ データを手動で入力します。

    次の情報を必ず入力してください。

    - **シングル サインオン サービス URL**。 これは、IdP がシングル サインオン要求を受信するために使用する URL です。
    - ご利用のIdPから提供される場合は、SAML証明書。 このような場合は、[ **ID プロバイダーの SAML 証明書を使用** する] オプションを選択し、証明書ファイルをアップロードします。
7. ウィザードの **IDENTITY PROVIDER** ページを進め、シングルサインオンURLとすべての属性・値をコピーし、次のステップでIdPのカスタムアプリ設定に入力できるようにします。

    完了したら、[ **次へ** ] を選択して続行します。
8. IdP のポータルを参照し、IdP 構成にコピーする値を入力します。 通常、これらの設定は IdP のカスタム アプリ設定領域にあります。

    1. 前の手順からコピーしたアプリのシングル サインオン URL を入力します。 一部のプロバイダーは、シングル サインオン URL を *応答 URL* として参照できます。
    2. 前の手順からコピーした属性と値をアプリのプロパティに追加します。 一部のプロバイダーは、 *ユーザー属性* または *要求*と参照できます。

        新しいアプリの属性が 1024 文字に制限されている場合は、まず関連する属性を含まないアプリを作成し、後でアプリを編集して追加します。
    3. 名前識別子がメール アドレスの形式であることを確認します。
    4. 完了したら、必ず設定を保存してください。
9. Defender for Cloud Appsに戻り、ウィザードの **[APP CHANGES]** ページで、SAML シングル サインオン URL をコピーし、Microsoft Defender for Cloud Apps SAML 証明書をダウンロードします。 SAML シングル サインオン URL は、Defender for Cloud Apps の条件付きアクセス アプリ制御で使用する場合の、アプリ用にカスタマイズされた URL です。
10. アプリのポータルを参照し、次のようにシングル サインオン設定を構成します。

    1. (推奨)現在の設定のバックアップを作成します。
    2. ID プロバイダーのサインイン URL フィールドの値を、前の手順でコピーしたDefender for Cloud Apps SAML シングル サインオン URL に置き換えます。 このフィールドの特定の名前は、アプリによって異なる場合があります。
    3. 前の手順でダウンロードしたDefender for Cloud Apps SAML 証明書をアップロードします。
    4. 変更は必ず保存してください。
11. ウィザードで [ **完了]** を選択して構成を完了します。

Defender for Cloud Appsによってカスタマイズされた値でアプリのシングル サインオン設定を保存すると、アプリに関連付けられているすべてのサインイン要求が、Defender for Cloud Appsと条件付きアクセス アプリ制御によってルーティングされます。

注:

Defender for Cloud Apps SAML 証明書は 1 年間有効です。 有効期限が切れた後、新しいを生成してアップロードする必要があります。

### ポリシーの対象ユーザーを使用してアプリにサインインする

アクセス ポリシーまたはセッション ポリシーを作成したら、ポリシーで構成されている各アプリにサインインします。 既存のすべてのセッションから最初にサインアウトしていること、およびポリシーで構成されたユーザーでサインインしていることを確認します。

Defender for Cloud Appsは、サインインする新しいアプリごとにポリシーの詳細をサーバーに同期します。 これには最大 1 分かかる場合があります。

詳細については、以下を参照してください:

- [Microsoft Defender for Cloud Apps アクセス ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/access-policy-aad)
- [Microsoft Defender for Cloud Apps セッション ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad)

### アクセスとセッションの制御を使用するようにアプリが構成されていることを確認する

この手順では、Defender for Cloud Appsでアクセスとセッションの制御を使用するようにアプリが構成されていることを確認し、必要に応じてそれらの設定を構成する方法について説明します。

注:

アプリのセッション制御設定を削除することはできませんが、アプリ用にセッションまたはアクセス ポリシーを構成するまで動作は変更されません。

1. Microsoft Defender XDRで、[**Cloud Apps &gt;設定] &gt; [接続済みアプリ] &gt; [条件付きアクセス アプリ制御アプリ**] を選択します。
2. アプリ テーブルでアプリを検索し、**IDP 型**列の値をチェックします。 アプリに **対して MS 以外の認証アプリ** と **セッション 制御** が表示されていることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/proxy-idp-adfs"} -->
## AD FS を使用して任意の Web アプリの条件付きアクセス アプリ制御をデプロイする - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-idp-adfs
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、AD FS を ID プロバイダーとして使用するすべての Web アプリに対してMicrosoft Defender for Cloud Apps条件付きアクセス アプリ制御をデプロイする方法について説明します。

Microsoft Defender for Cloud Appsでセッション コントロールを構成して、任意の Web アプリと Microsoft 以外の IdP を操作できます。 この記事では、アプリ セッションを AD FS からDefender for Cloud Appsにルーティングして、リアルタイム のセッション 制御を行う方法について説明します。

この記事では、セッション コントロールを使用するように構成されている Web アプリの例として、Salesforce アプリDefender for Cloud Apps使用します。

### 前提条件

- あなたの組織は条件付きアクセスアプリ制御のために以下の機能を持っている必要があります:

    - 事前設定されたActive Directory フェデレーション サービス (AD FS)(AD FS)環境
    - Microsoft Defender for Cloud Apps ライセンス
- SAML 2.0を使用する既存のAD FSシングルサインオンセットアップ

注:

ここでの手順は、サポートされているバージョンのWindows Serverで実行されるすべてのバージョンの AD FS に適用されます。

### AD FS を IdP として使用してアプリのセッション制御を構成する

次の手順を使用して、WEB アプリ セッションを AD FS からDefender for Cloud Appsにルーティングします。

注:

AD FS によって提供されるアプリの SAML シングル サインオン情報は、次のいずれかの方法で構成できます。

- **オプション 1**: アプリの SAML メタデータ ファイルをアップロードする。
- **オプション 2**: アプリの SAML データを手動で提供する。

次の手順では、オプション 2 を使用します。

**手順 1: アプリの SAML シングル サインオン設定を取得する**

**手順 2: アプリの SAML 情報を使用してDefender for Cloud Appsを構成する**

**手順 3: 新しい AD FS 証明書利用者信頼とアプリのシングル サインオン構成を作成**します。

**手順 4: AD FS アプリの情報を使用してDefender for Cloud Appsを構成する**

**手順 5: AD FS 証明書利用者信頼の構成を完了する**

**手順 6: Defender for Cloud Appsでアプリの変更を取得する**

**手順 7: アプリの変更を完了する**

**手順 8: Defender for Cloud Appsで構成を完了する**

### 手順 1: アプリの SAML シングル サインオン設定を取得する

アプリの現在の SAML シングル サインオン設定を収集するには、次の手順に従います。

1. Salesforce で、[ **Setup**&gt;**Settings**&gt;**Identity**&gt;**Single Sign-On Settings]** を参照します。
2. [ **単一 Sign-On 設定]** で、既存の AD FS 構成の名前をクリックします。

    [Image: 既存の AD FS 構成を示す Salesforce Single Sign-On Settings ページのスクリーンショット。]
3. [**SAML シングル サインオン設定**] ページに表示されている Salesforce の [**ログイン URL**] をメモしておきます。 これは、後でDefender for Cloud Appsを構成するときに必要になります。

    注:

    アプリで SAML 証明書が提供されている場合は、証明書ファイルをダウンロードします。

    [Image: コピーするログイン URL を示す Salesforce SAML シングル Sign-On 設定ページのスクリーンショット。]

### 手順 2: アプリの SAML 情報を使用してDefender for Cloud Appsを構成する

次の手順を使用して、Defender for Cloud Appsにアプリを追加し、その SAML の詳細を入力します。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. [ **接続済みアプリ**] で、[ **条件付きアクセス アプリ制御アプリ**] を選択します。
3. [ **+ 追加]** を選択し、ポップアップで展開するアプリを選択し、[ **ウィザードの開始**] を選択します。
4. [APP INFORMATION]\( **アプリ情報** \) ページ **で、[データを手動で入力**する] を選択し、[ **アサーション コンシューマー サービス URL]** に前にメモした Salesforce **ログイン URL を** 入力し、[ **次へ**] をクリックします。

    注:

    アプリで SAML 証明書が提供されている場合は、[SAML 証明書**&lt;app\_name&gt;使用**] を選択し、証明書ファイルをアップロードします。

    [Image: Salesforce SAML の詳細を手動で入力するフィールドを含む [Defender for Cloud Apps APP INFORMATION] ページのスクリーンショット。]

### 手順 3: 新しい AD FS 証明書利用者信頼関係とアプリのシングル サインオン構成を作成する

注:

エンド ユーザーのダウンタイムを制限し、既存の既知の適切な構成を保持するには、新しい **証明書利用者信頼** と **単一 Sign-On 構成**を作成することをお勧めします。 これが不可能な場合は、関連する手順をスキップします。 たとえば、構成するアプリで複数の **シングル Sign-On 構成**の作成がサポートされていない場合は、新しいシングル サインオンの作成手順をスキップします。

1. **AD FS 管理**コンソールの [**証明書利用者信頼**] で、アプリの既存の証明書利用者信頼のプロパティを表示し、設定をメモします。
2. [ **アクション] で**、[ **証明書利用者信頼の追加]** をクリックします。 一意の名前である必要がある **Identifier** 値とは別に、前に説明した設定を使用して新しい信頼を構成します。 この信頼は、後で Defender for Cloud Apps を構成するときに必要になります。
3. フェデレーション メタデータ ファイルを開き、AD FS **SingleSignOnService の場所**を書き留めます。 後でこの値が必要になります。

    注:

    次のエンドポイントを使用して、フェデレーション メタデータ ファイルにアクセスできます。 `https://<Your_Domain>/federationmetadata/2007-06/federationmetadata.xml`

    [Image: Salesforce アプリの AD FS SingleSignOnService の場所を示すフェデレーション メタデータ ファイルのスクリーンショット。]
4. ID プロバイダーの署名証明書をダウンロードします。 後でこの値が必要になります。

    1. [ **サービス**&gt;**証明書]** で、AD FS 署名証明書を右クリックし、[ **証明書の表示**] を選択します。

        [Image: AD FS の ID プロバイダー署名証明書のプロパティ ウィンドウのスクリーンショット。]
    2. 証明書の [詳細] タブで、[ **ファイルにコピー** ] をクリックし、 **証明書のエクスポート ウィザード** の手順に従って、 *Base-64 でエンコードされた X.509 () として証明書をエクスポートします。CER)* ファイル。

        [Image: IdP 署名証明書をファイルとして保存する手順を示す証明書のエクスポート ウィザードのスクリーンショット。]
5. Salesforce に戻り、既存の AD FS シングル サインオン設定ページで、すべての設定を書き留めます。
6. 新しい SAML シングル サインオン構成を作成します。 証明書利用者信頼**識別子**と一致する必要がある**エンティティ ID** 値とは別に、前に説明した設定を使用してシングル サインオンを構成します。 これは、後でDefender for Cloud Appsを構成するときに必要になります。

### 手順 4: AD FS アプリの情報を使用してDefender for Cloud Appsを構成する

収集した AD FS 値を使用して、Defender for Cloud Appsで ID プロバイダーの構成を完了します。

1. [**ID プロバイダー**のDefender for Cloud Apps] ページに戻り、[**次へ**] をクリックして続行します。
2. **[IDENTITY PROVIDER** details]\(ID プロバイダーの詳細\) ページ**で、[データの手動入力**] を選択し、次の操作を行い、[**次へ**] をクリックします。

    - **シングルサインオンサービスのURL**については、ステップ3のフェデレーションメタデータファイルから記載したAD FS **SingleSignOnServiceの位置**を入力してください。
    - [ **ID プロバイダーの SAML 証明書のアップロード] を** 選択し、先ほどダウンロードした証明書ファイルをアップロードします。

    [Image: SSO サービス URL と SAML 証明書のフィールドを含む [Defender for Cloud Apps ID プロバイダー] ページのスクリーンショット。]
3. [ **外部構成** ] ページで、次の情報を書き留め、[ **次へ**] をクリックします。 AD FSの信頼関係を設定し、アプリの更新を行う際には、シングルサインオンのURLと属性・値が必要です。

    - Defender for Cloud Apps のシングル サインオン URL
    - Defender for Cloud Apps の属性と値

    注:

    **ID プロバイダーのDefender for Cloud Apps SAML 証明書**をアップロードするオプションが表示される場合は、リンクをクリックして証明書ファイルをダウンロードします。 後でこの値が必要になります。

    [Image: シングル サインオン URL、属性、SAML 証明書のダウンロード リンクを示すDefender for Cloud Appsのスクリーンショット。]

### 手順 5: AD FS 証明書利用者信頼の構成を完了する

必要な要求規則と証明書の設定を使用して AD FS 証明書利用者信頼を更新するには、次の手順を実行します。

1. **AD FS 管理**コンソールに戻り、先ほど作成した証明書利用者信頼を右クリックし、[**要求発行ポリシーの編集**] を選択します。

    [Image: [要求発行ポリシーの編集] オプションが表示されている証明書利用者信頼コンテキスト メニューを含む AD FS 管理コンソールのスクリーンショット。]
2. [ **要求発行ポリシーの編集** ] ダイアログ ボックスの [ **発行変換規則**] で、次の表の指定した情報を使用して、カスタム 規則を作成する手順を完了します。

    | クレーム ルール名 | カスタム規則 |
    | --- | --- |
    | McasSigningCert | `=> issue(type="McasSigningCert", value="<value>");`ここで`<value>`は、前に説明したDefender for Cloud Apps ウィザードの **McasSigningCert** 値です |
    | McasAppId | `=> issue(type="McasAppId", value="<value>");`は、前に説明したDefender for Cloud Apps ウィザードの **McasAppId** 値です |

    1. [ **規則の追加]** をクリックし、[ **要求規則テンプレート** ] で [ **カスタム規則を使用して要求を送信**] を選択し、[ **次へ**] をクリックします。
    2. [ **規則の構成** ] ページで、指定した要求 **規則名** と **カスタム 規則** を入力します。

    注:

    これらのルールは、設定しているアプリに必要なクレーム ルールまたは属性に加えて適用されます。
3. [ **証明書利用者信頼** ] ページに戻り、先ほど作成した証明書利用者信頼を右クリックし、[ **プロパティ**] を選択します。
4. [**エンドポイント**] タブで[**SAML Assertion Consumer Endpoint]\(SAML アサーション コンシューマー エンドポイント**\) を選択し、[**編集**] をクリックし、[**信頼された URL] を**前にメモしたDefender for Cloud Appsシングル サインオン URL に置き換えて、[OK] をクリック**します**。

    [Image: SAML アサーション コンシューマー エンドポイントの [信頼された URL] フィールドを示す証明書利用者信頼エンドポイントのプロパティ ダイアログのスクリーンショット。]
5. **ID プロバイダーのDefender for Cloud Apps SAML 証明書を**ダウンロードした場合は、[**署名**] タブの [証明書ファイルの**追加**とアップロード] をクリックし、[OK] をクリック**します**。

    [Image: SAML 証明書の構成を示す証明書利用者信頼署名のプロパティ ダイアログのスクリーンショット。]
6. 設定内容を保存します。

### 手順 6: Defender for Cloud Appsでアプリの変更を取得する

[**アプリの変更**のDefender for Cloud Apps] ページに戻り、次の操作を行いますが**、[完了] をクリックしないでください**。 後で情報が必要になります。

- Defender for Cloud Apps SAML シングル サインオン URL をコピーする
- Defender for Cloud Apps SAML 証明書をダウンロードする

[Image: SAML シングル サインオン URL と証明書のダウンロード オプションを示す [Defender for Cloud Apps APP CHANGES] ページのスクリーンショット。]

### 手順 7: アプリの変更を完了する

Salesforce で、 **Setup**&gt;**Settings**&gt;**Identity**&gt;**Single Sign-On Settings** に移動し、次の操作を行います。

1. 推奨: 現在の設定のバックアップを作成します。
2. **[ID プロバイダー ログイン URL]** フィールドの値を、前にメモしたDefender for Cloud Apps SAML シングル サインオン URL に置き換えます。
3. 前にダウンロードしたDefender for Cloud Apps SAML 証明書をアップロードします。
4. [**保存**] をクリックします。

    注:

    Defender for Cloud Apps SAML 証明書は 1 年間有効です。 有効期限が切れた後、新しい証明書を生成する必要があります。

### 手順 8: Defender for Cloud Appsで構成を完了する

条件付きアクセス アプリ制御によるルーティングを有効にするには、ウィザードを完了します。

- [**アプリの変更**のDefender for Cloud Apps] ページに戻り、[**完了**] をクリックします。 ウィザードを完了すると、設定されたアプリへのすべてのログインリクエストは条件付きアクセスアプリの制御を通じてルーティングされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/proxy-idp-okta"} -->
## Okta を使用して任意の Web アプリの条件付きアクセス アプリ制御をデプロイする - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-idp-okta
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、ID プロバイダーとして Okta を使用して、任意の Web アプリに対してMicrosoft Defender for Cloud Apps条件付きアクセス アプリ制御をデプロイする方法について説明します。

Microsoft Defender for Cloud Appsでセッション コントロールを構成して、任意の Web アプリと Microsoft 以外の IdP を操作できます。 この記事では、Okta からリアルタイム セッション コントロールのDefender for Cloud Appsにアプリ セッションをルーティングする方法について説明します。

この記事では、セッション コントロールを使用するように構成されている Web アプリの例として、Salesforce アプリDefender for Cloud Apps使用します。

### 前提条件

- 条件付きアクセス アプリ制御を使用するには、組織で次のライセンスを所有している必要があります。

    - 構成済みの Okta テナント。
    - Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- SAML 2.0 認証プロトコルを使用したアプリの既存の Okta シングル サインオン構成

### Okta を IdP として使用してアプリのセッション 制御を構成する

次の手順を使用して、Web アプリ セッションを Okta からDefender for Cloud Appsにルーティングします。

注:

Okta から提供されるアプリの SAML シングル サインオン情報は、次のいずれかの方法で構成できます。

- **オプション 1**: アプリの SAML メタデータ ファイルをアップロードする。
- **オプション 2**: アプリの SAML データを手動で提供する。

次の手順では、オプション 2 を使用します。

**手順 1: アプリの SAML シングル サインオン設定を取得する**

**手順 2: アプリの SAML 情報を使用してDefender for Cloud Appsを構成する**

**手順 3: 新しい Okta カスタム アプリケーションとアプリのシングル サインオン構成を作成する**

**手順 4: Okta アプリの情報を使用してDefender for Cloud Appsを構成する**

**手順 5: Okta カスタム アプリケーションの構成を完了する**

**手順 6: Defender for Cloud Appsでアプリの変更を取得する**

**手順 7: アプリの変更を完了する**

**手順 8: Defender for Cloud Appsで構成を完了する**

### 手順 1: アプリの SAML シングル サインオン設定を取得する

Salesforce からアプリの現在の SAML シングル サインオン設定を収集します。

1. Salesforce で、[ **Setup**&gt;**Settings**&gt;**Identity**&gt;**Single Sign-On Settings]** を参照します。
2. [ **単一 Sign-On 設定]** で、既存の Okta 構成の名前をクリックします。

    [Image: 選択する既存の Okta 構成を示す Salesforce Single Sign-On 設定ページのスクリーンショット。]
3. [**SAML シングル サインオン設定**] ページに表示されている Salesforce の [**ログイン URL**] をメモしておきます。 これは、後でDefender for Cloud Appsを構成するときに必要になります。

    注:

    アプリで SAML 証明書が提供されている場合は、証明書ファイルをダウンロードします。

    [Image: [ログイン URL] フィールドを示す Salesforce SAML シングル Sign-On 設定ページのスクリーンショット。]

### 手順 2: アプリの SAML 情報を使用してDefender for Cloud Appsを構成する

アプリの SAML シングル サインオンの詳細をDefender for Cloud Appsに入力します。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. [ **接続済みアプリ**] で、[ **条件付きアクセス アプリ制御アプリ**] を選択します。
3. [ **+ 追加]** を選択し、ポップアップで展開するアプリを選択し、[ **ウィザードの開始**] を選択します。
4. [APP INFORMATION]\(**アプリ情報**\) ページ**で、[データを手動で入力**する] を選択し、[**Assertion consumer service URL]\(アサーション コンシューマー サービス URL**\) に**手順 1** の Salesforce ログイン URL を入力し、[**次へ**] をクリックします。

    注:

    アプリで SAML 証明書が提供されている場合は、[SAML 証明書**&lt;app\_name&gt;使用**] を選択し、証明書ファイルをアップロードします。

    [Image: Salesforce の手動 SAML 構成フィールドを含む [Defender for Cloud Apps APP INFORMATION] ページのスクリーンショット。]

### 手順 3: 新しい Okta カスタム アプリケーションと App Single Sign-On 構成を作成する

注:

エンドユーザーのダウンタイムを制限し、既存の既知の適切な構成を保持するには、新しい **カスタム アプリケーション** と **シングル Sign-On 構成**を作成することをお勧めします。 新しいカスタムアプリケーションおよび単一 Sign-On 構成の作成が不可能な場合は、該当する手順を省略してください。 たとえば、構成するアプリで複数の **シングル Sign-On 構成**の作成がサポートされていない場合は、新しいシングル サインオンの作成手順をスキップします。

1. **Okta 管理** コンソールの [**アプリケーション**] で、アプリの既存の構成のプロパティを表示し、設定をメモします。
2. [ **アプリケーションの追加]** をクリックし、[ **新しいアプリの作成**] をクリックします。 一意の名前である必要がある **対象ユーザー URI (SP エンティティ ID)** の値とは別に、前の手順で記録した既存の Okta アプリケーションの設定を使用して新しいアプリケーションを構成します。 このアプリケーションは、後でDefender for Cloud Appsを構成するときに必要になります。
3. **[アプリケーション]** に移動し、既存の Okta 構成を表示し、[サインオン] タブ**で** [**セットアップ手順の表示**] を選択します。

    [Image: [セットアップ手順の表示] オプションと SSO サービスの場所を示す [Okta application Sign On](Okta アプリケーションのサインオン) タブのスクリーンショット。]
4. **ID プロバイダーの単一 Sign-On URL を**書き留め、ID プロバイダーの署名証明書 (X.509) をダウンロードします。 Defender for Cloud Appsの設定には、ステップ4でURLと署名証明書の両方が必要です。
5. Salesforce に戻り、既存の Okta シングル サインオン設定ページで、すべての設定を書き留めます。
6. 新しい SAML シングル サインオン構成を作成します。 カスタム アプリケーションの**対象ユーザー URI (SP エンティティ ID)** と一致する必要がある**エンティティ ID** 値とは別に、前の手順で説明した既存の Okta シングル サインオン設定ページの設定を使用してシングル サインオンを構成します。 この新しい構成は、後でDefender for Cloud Appsを構成するときに必要になります。
7. 新しいアプリケーションを保存したら、[**割り当て]** ページに移動し、アプリケーションへのアクセスを必要とする**People**または**グループ**を割り当てます。

ׂ

### 手順 4: Okta アプリの情報を使用してDefender for Cloud Appsを構成する

okta ID プロバイダーの詳細をDefender for Cloud Appsに指定します。

1. Defender for Cloud Appsの**IDENTITY PROVIDER**ページで「**Next**」をクリックして進めます。
2. **IDENTITY PROVIDER** ウィザードの次のページで、[データの**手動入力**] を選択し、次の操作を行い、[**次へ**] をクリックします。

    - [ **シングル サインオン サービス URL] に**、前にメモした Salesforce **ログイン URL を** 入力します。
    - [ **ID プロバイダーの SAML 証明書のアップロード] を** 選択し、先ほどダウンロードした証明書ファイルをアップロードします。

    [Image: SSO サービス URL と SAML 証明書のアップロード フィールドを表示した、Defender for Cloud Apps の ID プロバイダー設定のスクリーンショット。]
3. [ **外部構成** ] ページで、次の情報を書き留め、[ **次へ**] をクリックします。 Oktaカスタムアプリケーションをステップ5で設定する際には、Defender for Cloud AppsのシングルサインオンURLと属性値が必要です。

    - Defender for Cloud Apps のシングル サインオン URL
    - Defender for Cloud Apps の属性と値

    注:

    **IDプロバイダー用のDefender for Cloud Apps SAML証明書**をアップロードするオプションが表示されたら、ダウンロードリンクをクリックして証明書ファイルをダウンロードしてください。 Oktaのカスタムアプリケーションを設定するには 、ステップ5 でこの証明書ファイルが必要です。

    [Image: SSO URL と属性値を示すDefender for Cloud Apps構成ページのスクリーンショット。]

### 手順 5: Okta カスタム アプリケーションの構成を完了する

カスタム Okta アプリケーションの SAML 設定を、Defender for Cloud Appsの値で更新します。

1. **Okta 管理** コンソールに戻り、[**アプリケーション**] で、前に作成したカスタム アプリケーションを選択し、[**全般**&gt;**SAML 設定**] で [**編集**] をクリックします。

    [Image: カスタム アプリケーションの [全般] タブと [SAML 設定] と [編集] オプションが表示されている Okta 管理コンソールのスクリーンショット。]
2. [**シングル サインオン URL**] フィールドで、URL を手順 4 の Defender for Cloud Apps シングル サインオン URL に置き換え、設定を保存します。
3. [**ディレクトリ**] で、[**プロファイル エディター**] を選択し、先ほど作成したカスタム アプリケーションを選択し、[**プロファイル**] をクリックします。 次の情報を使用して属性を追加します。

    | 表示名 | 変数名 | データ型 | 属性の種類 |
    | --- | --- | --- | --- |
    | McasSigningCert | McasSigningCert | 文字列 | カスタム |
    | McasAppId | McasAppId | 文字列 | カスタム |

    [Image: カスタム プロファイル属性を追加するためのフィールドを示す Okta プロファイル エディターのスクリーンショット。]
4. [**プロファイル エディター**] ページに戻り、前に作成したカスタム アプリケーションを選択し、[**マッピング**] をクリックし、[**Okta User to {custom\_app\_name}**] を選択します。 **McasSigningCert** 属性と **McasAppId** 属性を、手順 4 で記録したDefender for Cloud Apps属性値にマップします。

    注:

    - 値を二重引用符 (") で囲んでください
    - Okta では、属性を 1024 文字に制限します。 この制限を軽減するには、説明に従って**プロファイル エディター**を使用して属性を追加します。

    [Image: McasSigningCert と McasAppId のマッピングを示す [Okta 属性マッピング] ページのスクリーンショット。]
5. 設定内容を保存します。

### 手順 6: Defender for Cloud Appsでアプリの変更を取得する

[**アプリの変更**のDefender for Cloud Apps] ページに戻り、次の操作を行いますが**、[完了] をクリックしないでください**。 手順 7 で SAML シングル サインオン URL と証明書が必要になります。

- Defender for Cloud Apps SAML シングル サインオン URL をコピーする
- Defender for Cloud Apps SAML 証明書をダウンロードする

[Image: SAML SSO URL と証明書のダウンロード オプションを示す Defender for Cloud Apps APP CHANGES ページのスクリーンショット。]

### 手順 7: アプリの変更を完了する

Salesforce で、 **Setup**&gt;**Settings**&gt;**Identity**&gt;**Single Sign-On Settings** に移動し、次の操作を行います。

1. [推奨]現在の設定のバックアップを作成します。
2. **[Identity Provider Login URL]\(ID プロバイダーログイン URL**\) フィールドの値を、手順 6 でコピーしたDefender for Cloud Apps SAML シングル サインオン URL に置き換えます。
3. 手順 6 でダウンロードしたDefender for Cloud Apps SAML 証明書をアップロードします。
4. [**保存**] をクリックします。

    注:

    - 設定を保存すると、関連付けられているすべてのログイン要求がこのアプリに対して条件付きアクセス アプリ制御によってルーティングされます。
    - Defender for Cloud Apps SAML 証明書は 1 年間有効です。 有効期限が切れた後、新しい証明書を生成する必要があります。

    [Image: 更新された SSO 構成フィールドを示す Salesforce Single Sign-On Settings ページのスクリーンショット。]

### 手順 8: Defender for Cloud Appsで構成を完了する

条件付きアクセス アプリ制御を使用してセッション ルーティングをアクティブ化するには、Defender for Cloud Appsのウィザードを終了します。

- [**アプリの変更**のDefender for Cloud Apps] ページに戻り、[**完了**] をクリックします。 ウィザードが完了すると、このアプリに関連付けられているすべてのログイン要求が条件付きアクセス アプリ制御によってルーティングされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/proxy-idp-pingone"} -->
## PingOne を使用して任意の Web アプリの条件付きアクセス アプリ制御をデプロイする - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-idp-pingone
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、PingOne ID プロバイダーを使用して、任意の Web アプリのMicrosoft Defender for Cloud Apps条件付きアクセス アプリ制御をデプロイする方法について説明します。

Microsoft Defender for Cloud Appsでセッション コントロールを構成して、任意の Web アプリと Microsoft 以外の IdP を操作できます。 この記事では、PingOne からリアルタイム セッション コントロールのDefender for Cloud Appsにアプリ セッションをルーティングする方法について説明します。

この記事では、セッション コントロールを使用するように構成されている Web アプリの例として、Salesforce アプリDefender for Cloud Apps使用します。 他のアプリを構成するには、要件に従って同じ手順を実行します。

### 前提条件

- 条件付きアクセス アプリ制御を使用するには、組織で次のライセンスを所有している必要があります。

    - 関連する PingOne ライセンス (シングル サインオンに必要)
    - Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- SAML 2.0 認証プロトコルを使用したアプリの既存の PingOne シングル サインオン構成

### IdP として PingOne を使用してアプリのセッション 制御を構成する

次の手順を使用して、Web アプリ セッションを PingOne からDefender for Cloud Appsにルーティングします。

注:

PingOne によって提供されるアプリの SAML シングル サインオン情報は、次のいずれかの方法で構成できます。

- **オプション 1**: アプリの SAML メタデータ ファイルをアップロードする。
- **オプション 2**: アプリの SAML データを手動で提供する。

次の手順では、オプション 2 を使用します。

**手順 1: アプリの SAML シングル サインオン設定を取得する**

**手順 2: アプリの SAML 情報を使用してDefender for Cloud Appsを構成する**

**手順 3: PingOne でカスタム アプリを作成する**

**手順 4: PingOne アプリの情報を使用してDefender for Cloud Appsを構成する**

**手順 5: PingOne でカスタム アプリを完了する**

**手順 6: Defender for Cloud Appsでアプリの変更を取得する**

**手順 7: アプリの変更を完了する**

**手順 8: Defender for Cloud Appsで構成を完了する**

### 手順 1: アプリの SAML シングル サインオン設定を取得する

Salesforce でアプリの既存の SAML シングル サインオン設定を見つけるには、次の手順に従います。

1. Salesforce で、[ **Setup**&gt;**Settings**&gt;**Identity**&gt;**Single Sign-On Settings]** を参照します。
2. [ **単一 Sign-On 設定]** で、既存の SAML 2.0 構成の名前を選択します。

    [Image: SAML 2.0 構成が選択されている Salesforce Single Sign-On Settings ページのスクリーンショット。]
3. [**SAML シングル サインオン設定**] ページに表示されている Salesforce の [**ログイン URL**] をメモしておきます。 後でこの値が必要になります。

    注:

    アプリで SAML 証明書が提供されている場合は、証明書ファイルをダウンロードします。

    [Image: ログイン URL を示す Salesforce SAML シングル Sign-On 設定ページのスクリーンショット。]

### 手順 2: アプリの SAML 情報を使用してDefender for Cloud Appsを構成する

アプリの SAML 情報をDefender for Cloud Appsに追加するには、次の手順に従います。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. [ **接続済みアプリ**] で、[ **条件付きアクセス アプリ制御アプリ**] を選択します。
3. [ **+ 追加]** を選択し、ポップアップで展開するアプリを選択し、[ **ウィザードの開始**] を選択します。
4. [APP INFORMATION]\( **アプリ情報** \) ページ **で、[データを手動で入力**する] を選択し、[ **アサーション コンシューマー サービス URL]** に前にメモした Salesforce **ログイン URL を** 入力し、[ **次へ**] を選択します。

    注:

    アプリで SAML 証明書が提供されている場合は、[SAML 証明書**&lt;app\_name&gt;使用**] を選択し、証明書ファイルをアップロードします。

    [Image: Salesforce アプリの手動 SAML 構成を含む [APP INFORMATION] ページのスクリーンショット。]

### 手順 3: PingOne でカスタム アプリを作成する

続行する前に、次の手順を使用して、既存の Salesforce アプリから情報を取得します。

1. PingOne で、既存の Salesforce アプリを編集します。
2. **[SSO 属性マッピング]** ページで、SAML\_SUBJECT 属性と値を書き留めてから、**[署名証明書]** および **[SAML メタデータ]** ファイルをダウンロードします。

    [Image: コピーする属性を示す既存の Salesforce アプリの SSO 属性マッピング ページのスクリーンショット。]
3. SAML メタデータ ファイルを開き、PingOne **SingleSignOnService の場所**を書き留めます。 後でこの値が必要になります。

    [Image: SingleSignOnService Location の値を示す既存の Salesforce アプリ SAML メタデータのスクリーンショット。]
4. [ **グループ アクセス** ] ページで、割り当てられたグループをメモします。

    [Image: 割り当てられたグループを示す既存の Salesforce アプリの [グループ アクセス] ページのスクリーンショット。]

次に、「ID プロバイダーを使用して **SAML アプリケーションを追加** する」ページの手順を使用して、IdP のポータルでカスタム アプリを構成します。

[Image: SAML アプリケーションを手動で追加するための ID プロバイダーのセットアップ ページのスクリーンショット。]

注:

カスタム アプリを構成すると、organizationの現在の動作を変更することなく、アクセス制御とセッション制御を使用して既存のアプリをテストできます。

1. **[新しい SAML アプリケーション]** を作成します。

    [Image: 新しいカスタム Salesforce SAML アプリケーションを作成するための PingOne ページのスクリーンショット。]
2. [ **アプリケーションの詳細** ] ページでフォームに入力し、[ **次のステップに進む**] を選択します。

    ヒント

    カスタム アプリと既存の Salesforce アプリを区別するのに役立つアプリ名を使用します。

    [Image: PingOne のカスタム Salesforce アプリアプリケーションの詳細フォームのスクリーンショット。]
3. [ **アプリケーション構成** ] ページで、次の操作を行い、[ **次のステップに進む**] を選択します。

    - [ **Assertion Consumer Service (ACS)]** フィールドに、前にメモした Salesforce **ログイン URL を** 入力します。
    - [ **エンティティ ID** ] フィールドに、 `https://`で始まる一意の ID を入力します。 これは、Salesforce PingOne アプリの構成を終了する場合とは異なっていることを確認してください。
    - **エンティティ ID** を書き留めます。 後でこの値が必要になります。

    [Image: SAML の詳細が入力されたカスタム Salesforce アプリの [アプリケーション構成] ページのスクリーンショット。]
4. [ **SSO 属性マッピング** ] ページで、前にメモした既存の Salesforce アプリの **SAML\_SUBJECT** 属性と値を追加し、[ **次のステップに進む**] を選択します。

    [Image: カスタム Salesforce アプリの SSO 属性マッピング ページのスクリーンショット。属性が追加されています。]
5. [ **グループ アクセス** ] ページで、前に説明した既存の Salesforce アプリのグループを追加し、構成を完了します。

    [Image: PingOne でグループが割り当てられているカスタム Salesforce アプリの [グループ アクセス] ページのスクリーンショット。]

### 手順 4: PingOne アプリの情報を使用してDefender for Cloud Appsを構成する

Defender for Cloud Appsに PingOne アプリの詳細を入力するには、次の手順に従います。

1. [**ID プロバイダー**のDefender for Cloud Apps] ページに戻り、[**次へ**] を選択して続行します。
2. 次のページ **で、[データを手動で入力**する] を選択し、次の操作を行い、[ **次へ**] を選択します。

    - **[Assertion consumer service URL]\(アサーション コンシューマー サービス URL**\) に、前にメモした Salesforce **ログイン URL を**入力します。
    - [ **ID プロバイダーの SAML 証明書のアップロード] を** 選択し、先ほどダウンロードした証明書ファイルをアップロードします。

    [Image: [DEFENDER FOR CLOUD APPS ID プロバイダー] ページのスクリーンショット。SSO サービスの URL と SAML 証明書のフィールドが表示されています。]
3. 次のページで、次の情報を書き留め、[ **次へ**] を選択します。 後で情報が必要になります。

    - Defender for Cloud Apps のシングル サインオン URL
    - Defender for Cloud Apps の属性と値

    [Image: コピーする SSO URL と SAML 属性を示す [Defender for Cloud Apps] ページのスクリーンショット。]

### 手順 5: PingOne でカスタム アプリを完了する

PingOne でカスタム アプリ構成を完了するには、次の手順に従います。

1. PingOne で、カスタム Salesforce アプリを見つけて編集します。

    [Image: 編集用にカスタム Salesforce アプリが選択されている PingOne アプリの一覧のスクリーンショット。]
2. [**Assertion Consumer Service (ACS)]** フィールドで、URL を前にメモしたDefender for Cloud Appsシングル サインオン URL に置き換え、[**次へ**] を選択します。

    [Image: ACS URL が置き換えられたカスタム Salesforce アプリの SAML 設定のスクリーンショット。]
3. 前に示したDefender for Cloud Appsの属性と値をアプリのプロパティに追加します。

    [Image: Defender for Cloud Apps属性が追加されたカスタム Salesforce アプリ属性マッピングのスクリーンショット。]
4. 設定内容を保存します。

### 手順 6: Defender for Cloud Appsでアプリの変更を取得する

Defender for Cloud Apps ウィザードの [**アプリの変更**] ページで、次の操作を行いますが、[**完了] を選択しないでください**。 後で情報が必要になります。

- Defender for Cloud Apps SAML シングル サインオン URL をコピーする
- Defender for Cloud Apps SAML 証明書をダウンロードする

[Image: [DEFENDER FOR CLOUD APPS APP CHANGES] ページのスクリーンショット。SAML SSO URL と証明書のダウンロード オプションが表示されています。]

### 手順 7: アプリの変更を完了する

Salesforce で、 **Setup**&gt;**Settings**&gt;**Identity**&gt;**Single Sign-On Settings** に移動し、次の操作を行います。

1. 推奨: 現在の設定のバックアップを作成します。
2. **[ID プロバイダー ログイン URL]** フィールドの値を、前にメモしたDefender for Cloud Apps SAML シングル サインオン URL に置き換えます。

    注:

    Defender for Cloud Apps SAML 証明書は 1 年間有効です。 有効期限が切れた後、新しい証明書を生成する必要があります。
3. 前にダウンロードしたDefender for Cloud Apps SAML 証明書をアップロードします。
4. **[エンティティ ID]** フィールドの値を、先ほどメモしておいた PingOne カスタム アプリ エンティティ ID に置き換えます。
5. [**保存**] を選択します。

    注:

    Defender for Cloud Apps SAML 証明書は 1 年間有効です。 有効期限が切れた後、新しい証明書を生成する必要があります。

    [Image: Defender for Cloud Apps の SAML 詳細で更新された Salesforce の SSO 設定のスクリーンショット。]

### 手順 8: Defender for Cloud Appsで構成を完了する

Defender for Cloud Apps ウィザードの最後の手順を完了して、構成を完了します。

- Defender for Cloud Appsで、[**アプリの変更**] ページに戻り、[**完了]** を選択します。 ウィザードが完了すると、このアプリに関連付けられているすべてのログイン要求が条件付きアクセス アプリ制御によってルーティングされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/proxy-intro-aad"} -->
## 条件付きアクセス アプリの制御 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad
- Service: defender-for-cloud-apps
- Article date: 2024-02-29
- Summary: Microsoft Defender for Cloud Appsが条件付きアクセス アプリ制御を提供する方法について説明します。

今日の職場では、事実の後にクラウド環境で何が起こったかを理解するだけでは十分ではありません。侵害やデータ漏洩が発生したら、それを停止する必要があります。 これには、従業員が意図的または誤ってデータやorganizationを危険にさらすのを防ぐことが含まれます。 Microsoft Defender for Cloud Appsは、データをリアルタイムで保護しながら、最適なクラウド アプリで生産性を実現することで、適切なバランスを取るのに役立ちます。 強力な**アクセス**とセッション ポリシーを使用して、任意の ID プロバイダー (IdP) との統合を通じて[、ブラウザー ベース](https://learn.microsoft.com/ja-jp/defender-cloud-apps/access-policy-aad)の[セッション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad)を詳細に可視化し、制御できます。

例:

- **アクセス ポリシーを使用して、次の手順を実行します。**

    - 管理されていないデバイスのユーザーに対する Salesforce へのアクセスをブロックします。
    - ネイティブ クライアントの Dropbox へのアクセスをブロックします。
- **セッション ポリシーを使用して、次の手順を実行します**。

    - OneDrive からアンマネージド デバイスへの機密ファイルのダウンロードをブロックします。
    - SharePoint Online へのマルウェア ファイルのアップロードをブロックします。

Microsoft Edge ユーザーは [、ブラウザー内の直接的な保護の恩恵を受けることができます](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection)。 ブラウザーのアドレス バーのロック  アイコンは、この保護を示します。

他のブラウザーのユーザーは、リバース プロキシ経由でDefender for Cloud Appsにリダイレクトされます。 これらのブラウザーでは、リンクの URL に `*.mcas.ms` サフィックスが表示されます。 たとえば、アプリ URL が `myapp.com`されている場合、アプリ URL は `myapp.com.mcas.ms`に更新されます。

この保護をバイパスしないようにするには、管理者は、ネイティブ クライアント アクセスをブロックし、ブラウザー ベースのセッションのみを許可するようにアクセス ポリシーを構成する必要があります。

この記事では、[Microsoft Entra 条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview) ポリシーを使用した Defender for Cloud Apps における条件付きアクセス アプリ制御について説明します。

### 条件付きアクセス アプリ制御のアクティビティ

条件付きアクセス アプリ制御では、アクセス ポリシーとセッション ポリシーを使用して、organization全体でユーザー アプリのアクセスとセッションをリアルタイムで監視および制御します。

各ポリシーには、ポリシーを適用する *ユーザー* (ユーザーまたはグループ)、 *何* (どのクラウド アプリ)、および *ポリシーを* 適用する場所 (場所とネットワーク) を定義する条件があります。 条件を決定したら、まずユーザーをDefender for Cloud Appsにルーティングします。 そこで、データの保護に役立つアクセス制御とセッション制御を適用できます。

条件付きアクセス ポリシーは、個々のファイル レベルではなく、アプリケーション レベルで適用されます。 その結果、ポリシー設定から特定のファイルを除外することはできません。

アクセス ポリシーとセッション ポリシーには、次の種類のアクティビティが含まれます。

| アクティビティ | 説明 |
| --- | --- |
| **データ流出の防止** | 非管理対象デバイス上の機密ドキュメントのダウンロード、切り取り、コピー、印刷をブロックします。 |
| **認証コンテキストを要求する** | 多要素認証の要求など、機密性の高いアクションがセッションで発生したときに、Microsoft Entra条件付きアクセス ポリシーを再評価します。 |
| **ダウンロード時に保護する** | 機密ドキュメントのダウンロードをブロックする代わりに、Microsoft Purview Information Protectionと統合するときにドキュメントのラベル付けと暗号化を行う必要があります。 このアクションは、ドキュメントを保護し、リスクの高いセッションでユーザー アクセスを制限するのに役立ちます。 |
| **ラベル付けされていないファイルのアップロードを禁止する** | ユーザーがコンテンツを分類するまで、機密性の高いコンテンツを含むラベル付けされていないファイルのアップロードがブロックされていることを確認します。 ユーザーが機密ファイルをアップロード、配布、または使用する前に、ファイルに、organizationのポリシーが定義したラベルが必要です。 |
| **潜在的なマルウェアをブロックする** | 悪意のある可能性のあるファイルのアップロードをブロックすることで、マルウェアから環境を保護するのに役立ちます。 ユーザーがアップロードまたはダウンロードを試みるすべてのファイルは、Microsoft 脅威インテリジェンスに対してスキャンされ、瞬時にブロックされます。 |
| **コンプライアンスのユーザー セッションを監視する** | ユーザーの動作を調査して分析し、今後、セッション ポリシーを適用する必要がある場所と条件を把握します。 危険なユーザーは、アプリにサインインすると監視され、そのアクションはセッション内からログに記録されます。 |
| **[アクセスのブロック]** | いくつかのリスク要因に応じて、特定のアプリとユーザーのアクセスをきめ細かくブロックします。 たとえば、デバイス管理の形式としてクライアント証明書を使用している場合は、それらをブロックできます。 |
| **カスタム アクティビティをブロックする** | 一部のアプリには、リスクを伴う独自のシナリオがあります。 たとえば、Microsoft Teamsや Slack などのアプリで機密性の高いコンテンツを含むメッセージを送信します。 このようなシナリオでは、機密性の高いコンテンツのメッセージをスキャンし、リアルタイムでブロックします。 |

詳細については、以下を参照してください:

- [Microsoft Defender for Cloud Apps アクセス ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/access-policy-aad)
- [Microsoft Defender for Cloud Apps セッション ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad)

### ユーザビリティ

条件付きアクセス アプリ制御では、デバイスに何もインストールする必要がないため、管理されていないデバイスまたはパートナー ユーザーからのセッションを監視または制御する場合に最適です。

Defender for Cloud Appsは、特許を取得したヒューリスティックを使用して、ターゲット アプリのユーザー アクティビティを識別および制御します。 ヒューリスティックは、セキュリティを最適化し、使いやすさとバランスを取るために設計されています。

まれなシナリオでは、サーバー側でアクティビティをブロックするとアプリが使用できなくなるため、組織はクライアント側でのみこれらのアクティビティをセキュリティで保護します。 このアプローチにより、悪意のある内部関係者による悪用を受けやすくなります。

### システム パフォーマンスとデータ ストレージ

Defender for Cloud Appsは、世界中のAzureデータセンターを使用して、位置情報を通じて最適化されたパフォーマンスを提供します。 ユーザーのセッションは、トラフィック パターンとその場所に応じて、特定のリージョンの外部でホストされる場合があります。 ただし、ユーザーのプライバシーを保護するために、これらのデータセンターにはセッション データは格納されません。

Defender for Cloud Apps プロキシ サーバーは保存データを保存しません。 コンテンツをキャッシュするときは、 [RFC 7234 (HTTP キャッシュ)](https://tools.ietf.org/html/rfc7234) に記載されている要件に従い、パブリック コンテンツのみをキャッシュします。

### サポートされているアプリとクライアント

SAML 2.0 認証プロトコルを使用する対話型シングル サインオンにセッションとアクセス制御を適用します。 アクセス制御は、組み込みのモバイル およびデスクトップ クライアント アプリでもサポートされています。

さらに、Microsoft Entra ID アプリを使用している場合は、次の対象にセッション制御とアクセス制御を適用します。

- OpenID Connect 認証プロトコルを使用する対話型のシングル サインオン。
- オンプレミスでホストされ、[Microsoft Entra アプリケーション プロキシ](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy/)で構成されたアプリ。

Microsoft Entra IDアプリは条件付きアクセス アプリ制御にも自動的にオンボードされますが、他の IdP を使用するアプリは[手動でオンボード](https://learn.microsoft.com/ja-jp/defender-cloud-apps/conditional-access-app-control-how-to-overview)する必要があります。

Defender for Cloud Appsクラウド アプリ カタログのデータを使用してアプリを識別します。 プラグインを使用してアプリをカスタマイズした場合は、関連するカスタム ドメインをカタログ内の関連アプリに追加する必要があります。 詳細については、「 [クラウド アプリを検索し、リスク スコアを計算](https://learn.microsoft.com/ja-jp/defender-cloud-apps/risk-score)する」を参照してください。

注:

Authenticator アプリやその他の組み込みアプリなど、 *非対話型* のサインイン フローを持つインストール済みアプリをアクセス制御で使用することはできません。 その場合の推奨事項は、Microsoft Defender for Cloud Appsアクセス ポリシーに加えて、Microsoft Entra 管理センターでアクセス ポリシーを作成することです。

### セッション制御のサポート範囲

セッション制御は Web ブラウザーベースのアクセスにのみ適用され、対話型ブラウザー セッション中に適用されます。

セッション コントロールは、任意のオペレーティング システム上の任意の主要なプラットフォーム上の任意のブラウザーで動作するように構築されていますが、次のブラウザーの最新バージョンをサポートしています。

- [Microsoft Edge](https://www.microsoft.com/edge)
- [Google Chrome](https://www.google.com/chrome/)
- [Mozilla Firefox](https://www.mozilla.org/firefox/)
- [アップルサファリ](https://www.apple.com/safari/)

Microsoft Edge ユーザーは、リバース プロキシにリダイレクトすることなく、ブラウザー内保護の恩恵を受けることができます。 詳細については、「[Microsoft Edge for Businessによるブラウザー内保護 (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection)を参照してください。

重要

Microsoft Teams デスクトップ アプリケーションは、条件付きアクセス アプリ制御セッション制御ではサポートされていません。 ダウンロードの *ブロック (プレビュー)* などのセッション コントロールは、Microsoft Teams デスクトップ アプリケーションには適用されません。

#### サポートされていないクライアントのアクセスを制限する

Microsoft Teams内のコンテンツへのアクセスを制限する必要がある場合、使用可能なコントロールはクライアントの種類によって異なります。

- **ブラウザー アクセス (セッション制御でサポート):** サポートされているブラウザー セッションに、 *ダウンロードのブロック (プレビュー)* などの条件付きアクセス アプリ制御セッション制御を適用します。
- **デスクトップ アプリケーションMicrosoft Teams (セッション コントロールではサポートされていません)。** 対象ユーザーのデスクトップ アプリケーションからのサインインを防ぎ、セッション制御を適用できるブラウザー アクセスを許可するアクセス制御アプローチを使用します。

注:

デスクトップ アクセスが許可されている場合、ブラウザー セッション コントロールが構成されている場合でも、ユーザーはMicrosoft Teams デスクトップ アプリケーションを介してコンテンツをダウンロードできる可能性があります。

#### 構成を検証する

ポリシーを構成した後、サポートされているクライアントとサポートされていないクライアント間の動作を確認します。

1. ポリシー スコープに一致するユーザーでサインインします。
2. サポートされているブラウザー セッションで、予期される制限が適用されていることを確認します。
3. Microsoft Teams デスクトップ アプリケーションでの動作を確認して、アクセスが制限されていることを確認します。

### TLS 1.2 以降のアプリサポート

Defender for Cloud Appsは、トランスポート層セキュリティ (TLS) 1.2 以降のプロトコルを使用して暗号化を提供します。 TLS 1.2 以降をサポートしていない組み込みのクライアント アプリとブラウザーには、セッション制御を使用して構成する場合はアクセスできません。

ただし、TLS 1.1 以前を使用するサービスとしてのソフトウェア (SaaS) アプリは、Defender for Cloud Appsで構成すると、TLS 1.2 以降を使用するようにブラウザーに表示されます。
<!-- /MSL-PAGE -->
