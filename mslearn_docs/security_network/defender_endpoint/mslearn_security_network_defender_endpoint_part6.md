# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Endpoint (part 6)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 68

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-updates"} -->
## macOS でMicrosoft Defender for Endpointの更新プログラムをデプロイする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-updates
- Summary: macOS上でMicrosoft AutoUpdateとmsupdateを使ってMicrosoft Defender for Endpointのソフトウェアアップデートやアップデートチャネルを管理する方法を学びましょう。

macOS版のMicrosoft Defender for Endpointは、Microsoft AutoUpdate(MAU)を通じてソフトウェアアップデートを受け取ります。 セキュリティ管理者は、MAUの設定プロファイルを使って自動更新や更新チャネルを制御したり、 `msupdate` コマンドラインツールを使ってオンデマンドで更新を開始することができます。

デフォルトでは、MAUは定期的にアップデートをチェックし、自動的にダウンロード・インストールを行います。 組織内のmacOSデバイスのアップデート動作を設定するために管理された設定を展開してください。

警告

macOS 上の Defender for Endpoint の各バージョンは、6 か月後に自動的に期限切れに設定されます。 期限切れのバージョンは引き続きセキュリティ インテリジェンス更新プログラムを受け取りますが、最新バージョンをインストールして、利用可能なすべての機能強化と機能強化を取得することをお勧めします。 インストール済みの製品バージョンの有効期限を確認するには、 `product_expiration` ヘルスフィールドを使ってください:

```bash
mdatp health --field product_expiration
```

### Msupdate の使用

MAUには `msupdate` コマンドラインツールが含まれており、IT管理者が更新開始のタイミングをより正確に管理できます。 コマンドの完全な構文と要件については、「[msupdateを使ってMac用のMicrosoftアプリケーションを更新](https://learn.microsoft.com/ja-jp/deployoffice/mac/update-office-for-mac-using-msupdate)する」をご覧ください。

エンドポイントのDefenderのMAUアプリケーション識別子は`WDAV00`です。 Terminalで以下のコマンドを実行して、最新のDefender for Endpointアップデートをダウンロード・インストールしてください:

```bash
cd /Library/Application\ Support/Microsoft/MAU2.0/Microsoft\ AutoUpdate.app/Contents/MacOS
./msupdate --install --apps wdav00
```

### Microsoft AutoUpdate の基本設定を設定する

モバイルデバイス管理(MDM)ソリューションを通じて、デバイスレベルの設定プロファイルでMAUの設定を展開します。 以下の設定は、アップデートチャネルおよびローカルユーザーが利用できる更新オプションを制御します。

#### チャネル名を設定する

完全な優先定義については [`ChannelName`](https://learn.microsoft.com/ja-jp/deployoffice/mac/mau-preferences#channelname)を参照してください。

チャンネルはMAUを通じて提供される更新の種類と頻度を決定します。 `Beta`に割り当てられたデバイスは、`Preview`や`Current`に割り当てられたデバイスより先にエンドポイント機能の新しいDefenderを受け取ります。

`Current`チャンネルは最も安定した製品バージョンを含み、デフォルトです。 `ChannelName`が欠落または無効であれば、MAUは`Current`を使用します。

重要

Microsoft AutoUpdate バージョン4.29(2020年11月)以前は、チャンネル名が異なっていました:

- `Beta` は `InsiderFast` と名付けられました。
- `Preview` は `External` と名付けられました。
- `Current` は `Production` と名付けられました。

ヒント

`Beta`や`Preview`に少数のテストデバイスを割り当て、新機能を評価し、より広範な展開前に早期フィードバックを提供しましょう。

- **ドメイン**: `com.microsoft.autoupdate2`
- **キー**: `ChannelName`
- **データ型:** 文字列
- **Defender for Endpoint でサポートされている値**:
    - `Beta`開発中の最新機能を受け取ります。 このチャンネルはテストおよび問題報告のみに使用されます。
    - `Preview`公式リリースのプレビューを受け取る。
    - `Current`公式リリースを受け取り、デフォルトのチャンネルです。

警告

グローバル `ChannelName` 設定は、MAUを通じて更新されたすべてのアプリケーションのチャンネルを変更します。 エンドポイントチャネルのDefenderのみを変更する場合は、`[channel-name]`を`Beta`、`Preview`、または`Current`に置き換え、以下のコマンドを実行します。

```bash
defaults write com.microsoft.autoupdate2 Applications -dict-add "/Applications/Microsoft Defender.app" " { 'Application ID' = 'WDAV00' ; 'App Domain' = 'com.microsoft.wdav' ; ChannelName = '[channel-name]' ; }"
```

管理者は、Deployの例設定プロファイル内のDefender固有の設定プロファイルを使用することで、アプリごとの設定を展開することもできます。

#### 制御マニュアルの更新チェック

完全な優先定義については [`EnableCheckForUpdatesButton`](https://learn.microsoft.com/ja-jp/deployoffice/mac/mau-preferences#enablecheckforupdatesbutton)を参照してください。

`EnableCheckForUpdatesButton` 設定は、ローカルユーザーが MAU のユーザー インターフェイスで更新の確認を開始したり、**Update All** を選択したりできるかどうかを制御します。

- **ドメイン**: `com.microsoft.autoupdate2`
- **キー**: `EnableCheckForUpdatesButton`
- **データ型**:ブール値
- **使用可能な値**:
    - `true` (デフォルト):手動更新制御を有効にします。
    - `false`: 手動更新制御を無効にします。

#### 更新チャネルの選択を制御

完全な優先定義については [`DisableInsiderCheckbox`](https://learn.microsoft.com/ja-jp/deployoffice/mac/mau-preferences#disableinsidercheckbox)を参照してください。

過去の `DisableInsiderCheckbox` の優先順位は、ローカルユーザーがMAUユーザーインターフェースで `Beta` チャネルか `Preview` チャネルを選択できるかを制御します。

- **ドメイン**: `com.microsoft.autoupdate2`
- **キー**: `DisableInsiderCheckbox`
- **データ型**:ブール値
- **使用可能な値**:
    - `false` (デフォルト):ユーザーが更新チャネルを選択できます。
    - `true`: チャンネル選択の更新を無効にします。

### 設定プロファイルの例をデプロイする

MDMソリューションやグローバルMAUチャネル、Defender専用チャネルの設定に基づき、以下の例プロファイルのいずれかをご利用ください。 世界的な例:

- デバイスを `Current` チャンネルに割り当ててください。
- 自動的にアップデートをダウンロード・インストールします。
- MAUユーザーインターフェースで手動更新コントロールを有効にしてください。
- ユーザーが更新チャンネルを選択できるようにしましょう。

警告

本番環境でプロファイルをデプロイする前に、これらの例設定を確認してカスタマイズしてください。

#### JAMF Pro

>
> Jamf Proは別のサードパーティ製品で、Defender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていません。 Jamf Proを使用するには、組織内で別のJamf Proサブスクリプションが必要です。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。 もし御社でJamf Proを使用していない場合は、この記事の別の設定方法を使ってください。

Jamf Proの場合、以下のプロパティリストを使って `com.microsoft.autoupdate2` 好みドメイン内のグローバルMAU設定を設定します:

```XML
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>ChannelName</key>
    <string>Current</string>
    <key>HowToCheck</key>
    <string>AutomaticDownload</string>
    <key>EnableCheckForUpdatesButton</key>
    <true/>
    <key>DisableInsiderCheckbox</key>
    <false/>
</dict>
</plist>
```

#### Intune

>
> Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Intuneの場合は、以下の完全な構成プロファイルを使用してグローバルMAU設定を設定できます:

```XML
<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1">
    <dict>
        <key>PayloadUUID</key>
        <string>B762FF60-6ACB-4A72-9E72-459D00C936F3</string>
        <key>PayloadType</key>
        <string>Configuration</string>
        <key>PayloadOrganization</key>
        <string>Microsoft</string>
        <key>PayloadIdentifier</key>
        <string>com.microsoft.autoupdate2</string>
        <key>PayloadDisplayName</key>
        <string>Microsoft AutoUpdate settings</string>
        <key>PayloadDescription</key>
        <string>Microsoft AutoUpdate configuration settings</string>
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
            <string>5A6F350A-CC2C-440B-A074-68E3F34EBAE9</string>
            <key>PayloadType</key>
            <string>com.microsoft.autoupdate2</string>
            <key>PayloadOrganization</key>
            <string>Microsoft</string>
            <key>PayloadIdentifier</key>
            <string>com.microsoft.autoupdate2</string>
            <key>PayloadDisplayName</key>
            <string>Microsoft AutoUpdate configuration settings</string>
            <key>PayloadDescription</key>
            <string/>
            <key>PayloadVersion</key>
            <integer>1</integer>
            <key>PayloadEnabled</key>
            <true/>
            <key>ChannelName</key>
            <string>Current</string>
            <key>HowToCheck</key>
            <string>AutomaticDownload</string>
            <key>EnableCheckForUpdatesButton</key>
            <true/>
            <key>DisableInsiderCheckbox</key>
            <false/>
            </dict>
        </array>
    </dict>
</plist>
```

#### IntuneでDefender専用チャンネルを設定する

他のMicrosoftアプリケーションを既存のチャネルに残し、エンドポイントに`Current`Defenderを割り当てるには、前のグローバルプロファイルの代わりに以下のプロファイルを使用してください。 グローバルチャネルとDefender専用オーバーライドを設定するには、両方の設定を1つの管理プロファイルに統合してください。

```XML
<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1">
    <dict>
        <key>PayloadUUID</key>
        <string>B762FF60-6ACB-4A72-9E72-459D00C936F3</string>
        <key>PayloadType</key>
        <string>Configuration</string>
        <key>PayloadOrganization</key>
        <string>Microsoft</string>
        <key>PayloadIdentifier</key>
        <string>com.microsoft.autoupdate2</string>
        <key>PayloadDisplayName</key>
        <string>Microsoft AutoUpdate settings</string>
        <key>PayloadDescription</key>
        <string>Microsoft AutoUpdate configuration settings</string>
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
            <string>5A6F350A-CC2C-440B-A074-68E3F34EBAE9</string>
            <key>PayloadType</key>
            <string>com.microsoft.autoupdate2</string>
            <key>PayloadOrganization</key>
            <string>Microsoft</string>
            <key>PayloadIdentifier</key>
            <string>com.microsoft.autoupdate2</string>
            <key>PayloadDisplayName</key>
            <string>Microsoft AutoUpdate configuration settings</string>
            <key>PayloadDescription</key>
            <string/>
            <key>PayloadVersion</key>
            <integer>1</integer>
            <key>PayloadEnabled</key>
            <true/>
            <key>Applications</key>
            <dict>
                <key>/Applications/Microsoft Defender.app</key>
                <dict>
                    <key>App Domain</key>
                    <string>com.microsoft.wdav</string>
                    <key>Application ID</key>
                    <string>WDAV00</string>
                    <key>ChannelName</key>
                    <string>Current</string>
                </dict>
            </dict>
            </dict>
        </array>
    </dict>
</plist>
```

管理方法の維持手順を用いて適切なプロファイルを展開します:

- **Jamf Pro**: [カスタムコンピュータ構成プロファイルを展開](https://learn.jamf.com/r/technical-articles/Deploying_Custom_Computer_Configuration_Profiles_Using_the_Application_and_Custom_Settings_Payload)する手順に従ってください。 Jamf Proプロパティリストをアップロードし、 **プリファレンスドメイン** を `com.microsoft.autoupdate2`に設定してください。
- **Microsoft Intune**:[ステップ8:Microsoft AutoUpdate](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune#step-8-microsoft-autoupdate)に従い、選択した完全な構成プロファイルをデバイスチャネルカスタムプロファイルとして展開します。

Endpointの別チャンネルをDefenderに割り当てるには、`Applications`辞書のDefenderエントリの下に`ChannelName`キーを追加してください。 エンドポイント値の対応Defenderは`Beta`、`Preview`、`Current`です。

設定の詳細については、「[Microsoft AutoUpdate](https://learn.microsoft.com/ja-jp/deployoffice/mac/mau-preferences#howtocheck)の設定設定」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/machine-groups"} -->
## Microsoft Defender for Endpointでデバイス グループを作成および管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups
- Summary: デバイス グループを作成し、そのグループに適用されるルールを確認して自動修復レベルを設定する

### Overview

注:

デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。

エンタープライズ シナリオでは、セキュリティ運用チームには通常、一連のデバイスが割り当てられます。 これらのデバイスは、ドメイン、コンピューター名、指定されたタグなどの属性のセットに基づいてグループ化されます。

Microsoft Defender for Endpointでは、デバイス グループを作成し、それらを使用して次のことができます。

- 関連するアラートとデータへのアクセスを、[RBAC ロールが割り当てられている](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)特定のMicrosoft Entraユーザー グループに制限する
- デバイスのセットごとに異なる自動修復設定を構成する
- 自動調査中に適用する特定の修復レベルを割り当てる
- 調査では、**グループ** フィルターを使用して、特定のデバイス グループに対して [**デバイス] リスト**をフィルター処理します。

ロールベースのアクセス (RBAC) のコンテキストでデバイス グループを作成して、特定のアクションを実行できるユーザーを制御したり、デバイス グループをユーザー グループに割り当てて情報を表示したりできます。 詳細については、「 [ロールベースのアクセス制御を使用したポータル アクセスの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)」を参照してください。

ヒント

RBAC アプリケーションの詳細については、「RBAC を [使用して SOC をフラットに実行していますか](https://techcommunity.microsoft.com/t5/Windows-Defender-ATP/Is-your-SOC-running-flat-with-limited-RBAC/ba-p/320015)」を参照してください。

デバイス グループを作成するプロセスの一環として、次の作業を行います。

- そのグループの自動修復レベルを設定します。 修復レベルの詳細については、「 [自動調査を使用した脅威の調査と修復](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)」を参照してください。
- デバイス名、ドメイン、タグ、および OS プラットフォームに基づいて、デバイス グループに属するデバイスを決定する一致する規則を指定します。 デバイスが他のグループにも一致する場合は、最上位のデバイス グループにのみ追加されます。
- デバイス グループにアクセスできる必要があるMicrosoft Entra ユーザー グループを選択します。
- デバイス グループは、作成後に他のグループと比較してランク付けします。

注:

デバイス グループにMicrosoft Entraグループを割り当てない場合は、すべてのユーザーがデバイス グループにアクセスできます。

### デバイス グループを作成する

注:

Defender for Businessのデバイス グループは、別の方法で管理されます。 詳細については、「[Microsoft Defender for Businessのデバイス グループ](https://learn.microsoft.com/ja-jp/defender-business/mdb-create-edit-device-groups)」を参照してください。

注:

テナントごとに最大 2,000 個のデバイス グループを作成できます。

Important

開始する前に、割り当てるMicrosoft Entraユーザー グループが [RBAC ロール](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)で既に構成されていることを確認します。

1. https://security.microsoft.comのMicrosoft Defender ポータルで、[&gt;&gt;] セクション &gt; に移動します。 または、デバイス グループ タブに直接移動するには、 https://security.microsoft.com/securitysettings/endpoints/machine_groupsを使用します。
2. [デバイス グループ] タブで、[ **デバイス グループの追加**] を選択します。
3. **[デバイス グループの追加]** ウィザードが開きます。 [ **全般** ] ページで、次の設定を構成します。

    - **デバイス グループ名: デバイス グループ**の一意のわかりやすい名前を入力します。
    - **修復レベル**: 次のいずれかの値を選択します。
        - **自動応答なし**
        - **Semi - すべてのフォルダーに承認が必要**
        - **セミ - 一時フォルダー以外のフォルダーには承認が必要**
        - **Semi - システム フォルダーの承認が必要**
        - **完全修復**
    - **説明**: 省略可能な説明を入力します。

    **[次へ]** を選択します。
4. [ **デバイス** ] ページで、グループに属するデバイスを決定する照合ルールを構成します。 デバイス名、ドメイン、タグ、OS プラットフォームに基づいて条件を定義できます。 指定されたすべての条件に一致するデバイスがグループに追加されます。 照合ルールと自動調査がどのように連携するかについては、「 [自動調査の開始方法](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations#how-the-automated-investigation-starts)」を参照してください。

    ヒント

    デバイスのグループ化にタグ付けを使用するには、「デバイス [タグの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags)」を参照してください。

    **[次へ]** を選択します。
5. [ **デバイスのプレビュー** ] ページで、[ **プレビューの表示** ] を選択して、前のページで構成したデバイス ルールに一致する最大 10 台のデバイスを表示します。 プレビュー対象のデバイスに問題がない場合は、[ **次へ**] を選択します。
6. [ **ユーザー アクセス** ] ページで、作成したデバイス グループにアクセスできるユーザー グループを割り当てます。

    注:

    RBAC ロールに割り当てられているMicrosoft Entraユーザー グループにのみアクセス権を付与できます。

    デバイス グループを作成する準備ができたら、[送信] を選択 **します**。

### デバイス グループを管理する

デバイス グループのランクを昇格または降格して、一致中に優先順位を高くまたは低くすることができます。 ランクが 1 のデバイス グループは、ランクが最も高いグループです。 デバイスが複数のグループに一致すると、最上位のランク付けグループにのみ追加されます。 グループを編集および削除することもできます。

警告

デバイス グループを削除すると、電子メール通知ルールに影響する可能性があります。 電子メール通知ルールの下でデバイス グループが構成されている場合、その規則から削除されます。 デバイス グループが電子メール通知用に構成された唯一のグループである場合、その電子メール通知ルールはデバイス グループと共に削除されます。

既定では、デバイス グループにはポータル アクセス権を持つすべてのユーザーがアクセスできます。 既定の動作を変更するには、Microsoft Entraユーザー グループをデバイス グループに割り当てます。

グループに一致しないデバイスは、グループ化されていないデバイス (既定) グループに追加されます。 このグループのランクを変更したり、削除したりすることはできません。 ただし、このグループの修復レベルを変更し、このグループにアクセスできるMicrosoft Entraユーザー グループを定義できます。

注:

デバイス グループの構成に変更を適用するには、数分かかる場合があります。 一部の環境では、変更が完全に反映されるまでに数時間かかることがあります。 たとえば、新しいデバイス グループは、 **Assets**&gt;**Devices** のフィルター オプションとして、作成後最大数時間は表示されない場合があります。

#### デバイス グループ定義を追加する

デバイス グループ定義には、条件ごとに複数の値を含めることができます。 複数のタグ、デバイス名、ドメインを 1 つのデバイス グループの定義に設定できます。

1. 新しいデバイス グループを作成し、[ **デバイス** ] タブを選択します。
2. いずれかの条件の最初の値を追加します。
3. `+`を選択して、同じプロパティ型の行をさらに追加します。

ヒント

同じ条件型の行間で 'OR' 演算子を使用します。これにより、プロパティごとに複数の値を使用できます。 タグ、デバイス名、ドメインなど、プロパティの種類ごとに最大 10 行 (値) を追加できます。

デバイス グループ定義の詳細については、「[デバイス グループ - Microsoft 365 セキュリティ](https://sip.security.microsoft.com/homepage)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/machine-tags"} -->
## デバイス タグとターゲット デバイスの作成と管理 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags
- Summary: デバイス タグ、デバイス グループ、およびターゲット設定を使用して、デバイスを整理し、Microsoft Defender for Endpointで大規模なセキュリティ アクションを適用します。

Microsoft Defender for Endpointのデバイス ターゲット設定は、2 つのステージに従います。最初に、ビジネス コンテキストでデバイスにラベルを付ける**タグを作成**し、そのタグに基づいて**デバイス グループを作成**して、ロールベースのアクセス、カスタム データ収集、自動化ルール、攻撃面削減ポリシーなどの大規模なセキュリティ操作をターゲットにします。

### 前提条件

タグとターゲット デバイスを作成する前に、次の要件を確認してください。

#### アクセス許可

- **動的タグ**: [資産ルール管理](https://learn.microsoft.com/ja-jp/defender-xdr/configure-asset-rules)で適切なアクセス許可が必要です。
- **手動タグ**: Defender ポータルでデバイス レベルのアクセス許可が必要です。
- **自動化ルール**: ルール作成権限が必要です。
- **デバイス グループ**: グループを作成および管理するには、セキュリティ管理者ロールが必要です。

#### サポートされるオペレーティング システム

デバイスのタグ付けは、次の場合にサポートされています。

- Windows 11、Windows 10 (バージョン 1709 以降)、Windows 8.1、Windows 7 SP1
- Windows Server (バージョン 1803 以降)、Windows Server 2016、Windows Server 2012 R2、Windows Server 2008 R2 SP1
- macOS、Linux、iOS、Android

#### パフォーマンスに関する注意事項

- 各デバイスは複数のタグを持つことができます。 ただし、設定できるタグの数はタグ付け方法によって異なる場合があります。 例えば、Windowsのレジストリベースのタグ付けは1つのタグをサポートしています。
- 動的タグは約 1 時間ごとに更新されます。
- タグがデバイスに追加されてから、デバイスの一覧とデバイス ページの可用性までの間に待機時間が発生する可能性があります。
- 多数のタグはパフォーマンスに大きな影響を与えません。
- カスタム データ収集ルールは、複数のタグの組み合わせを対象にすることができます。

タグとグループ、動的タグと手動タグ、ターゲットシナリオの背景については、「 [デバイスのターゲット設定](https://learn.microsoft.com/ja-jp/defender-endpoint/devices-overview#device-targeting)」を参照してください。

### タグを作成する

デバイスにタグを追加するには、次の方法を使用します。 各方法は、さまざまなシナリオとデバイス プラットフォームに適しています。

| メソッド | プラットフォーム | 手順 |
| --- | --- | --- |
| **ポータル** | サポートされているすべてのプラットフォーム | 個々のデバイスまたは小さなグループにタグを手動で追加します。 「ポータルを使用してデバイス タグを追加する」を参照してください。 |
| **動的ルール** | サポートされているすべてのプラットフォーム | デバイスのプロパティに基づいてタグを自動的に割り当て、削除するルールを Defender ポータルで作成します。 「 [資産ルール管理 - デバイスの動的ルール」を参照](https://learn.microsoft.com/ja-jp/defender-xdr/configure-asset-rules)してください。 |
| **レジストリ キー** | Windows | タグ名（最大 200 文字）を含む REG\_SZ 値 `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows 高度な脅威保護\DeviceTagging\` を使用して、レジストリ キー `Group` を設定します。 タグは 1 日 1 回同期されます。デバイスを再起動して即時同期します。タグを削除するには、 `Group` キーを削除するのではなく、値データをクリアします。 |
| **セキュリティ設定の管理** | macOS、Linux | エンドポイント検出と応答のセキュリティ ポリシーを作成します。 [「MDEオンボード デバイスのエンドポイント セキュリティ ポリシーを管理する」](https://learn.microsoft.com/ja-jp/mem/intune/protect/mde-security-integration)と「[Defender for Endpoint でエンドポイント セキュリティ ポリシーを管理する」を参照](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)してください。 |
| **構成プロファイル** | macOS、Linux | **macOS**: `.plist` 構成プロファイルを作成し、手動または管理ツールを使用してデプロイします。 「[macOS でMDEの基本設定を設定する」](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)と「Intune[の macOS のカスタム設定」を参照](https://learn.microsoft.com/ja-jp/mem/intune/configuration/custom-settings-macos)してください。 **Linux**: `.json`構成プロファイルを作成します。 Linux[でのMDEの設定に関するページを参照](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)してください。 |
| **カスタム Intune プロファイル** | Windows 10 以降 | Intuneでカスタム設定を使用してデバイス構成プロファイルを作成します。 データ型 String で OMA-URI `./Device/Vendor/MSFT/WindowsAdvancedThreatProtection/DeviceTagging/Group` を使用 **します**。 [Intuneの「カスタム設定を使用してプロファイルを作成](https://learn.microsoft.com/ja-jp/mem/intune/configuration/custom-settings-configure)する」を参照してください。 |
| **Intuneのアプリ構成ポリシー** | iOS、Android | Intuneでアプリ構成プロファイルを作成して、モバイル デバイスのタグを定義して適用します。 **iOS の場合は**、「[iOS 機能でMicrosoft Defender for Endpointを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)」を参照してください。 **Android の場合は**、「 [Android 機能で Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)」を参照してください。 詳細については、「[Microsoft Defender for Endpointを使用してモバイル デバイスにタグ付けする](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/announcing-mobile-device-tagging-for-ios-and-android/ba-p/3897368)」を参照してください。 |

注:

- デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。
- `DeviceTagging`レジストリキーを使ってデバイスタグを設定する場合、`Group`値に1つのタグしか指定できません。 複数のタグをデバイスに割り当てるには、別の対応タグ付け方法を使います。
- Microsoft Defenderポータルなど他の方法で割り当てられたタグは、`Group`レジストリ値に書き込まれません。 したがって、レジストリキーを使って現在デバイスに割り当てられているすべてのタグを決定しないでください。

API を使用してデバイス タグを追加するには、「[デバイス タグ API の追加または削除](https://learn.microsoft.com/ja-jp/defender-endpoint/api/add-or-remove-machine-tags)」を参照してください。

#### ポータルを使用してデバイス タグを追加する

Defender ポータルでデバイスにタグを追加するには、次の手順に従います。

1. タグを管理するデバイスを選択します。 次のいずれかのビューからデバイスを選択または検索できます。

    - **アラート キュー** - アラート キューからデバイス アイコンの横にあるデバイス名を選択します。
    - **[デバイス インベントリ** ] - デバイスの一覧からデバイス名を選択します。
    - **検索ボックス** - ドロップダウン メニューから [デバイス] を選択し、デバイス名を入力します。

        ファイル ビューと IP アドレス ビューからデバイスを選択することもできます。
2. [応答アクション] の行から [ **タグの管理** ] を選択します。

    [Image: [タグの管理] ボタンの画像]
3. 入力してタグを検索または作成します。

    [Image: device1 でのタグの追加]

タグはデバイス ビューに追加され、 **デバイス インベントリ** ビューにも反映されます。 その後、[ **タグ]** フィルターを使用して、関連するデバイスの一覧を表示できます。

注:

かっこまたはコンマを含むタグ名では、フィルター処理が機能しない場合があります。

新しいタグを作成すると、既存のタグの一覧が表示されます。 一覧には、ポータルで作成されたタグのみが表示されます。 クライアント デバイスから作成された既存のタグは表示されません。

デバイス ページからタグを削除することもできます。

[Image: device2 でのタグの追加]

### デバイス グループを作成する

デバイスにタグを付けた後、デバイス グループを使用して、特定のデバイス セットにアクセスして管理できるセキュリティ チームを制御します。 デバイス グループは、多くの場合、タグに基づく照合ルールを使用してメンバーシップを決定し、ロールベースのアクセス制御、自動修復レベル、スコープ付きセキュリティ ポリシーを有効にします。

デバイス グループの作成、ランク付け、管理の手順については、「デバイス グループの [作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

### セキュリティ アクションを適用する

デバイスをタグとグループで整理したら、大規模なセキュリティ操作を対象にすることができます。 デバイス グループとタグにより、調査と脅威ハンティング、カスタム データ収集、自動化ルール、ロールベースのアクセス、攻撃面の縮小規則、条件付きアクセス ポリシーなどの機能が利用可能になります。

シナリオやリンクなど、デバイス グループを対象にできるセキュリティ アクションの完全な一覧については、「 [ターゲット設定によるセキュリティ アクション](https://learn.microsoft.com/ja-jp/defender-endpoint/devices-overview#security-actions-powered-by-targeting)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/machines-view-overview"} -->
## デバイス インベントリ内のデバイスを調べる - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview
- Summary: Microsoft Defender for Endpoint デバイス インベントリ内のデバイスを表示、カスタマイズ、管理する方法について説明します。

**デバイス インベントリ**は、Microsoft Defender for Endpointに表示されるすべてのデバイスの権限のあるソースです。 デバイス検出の概要を通じて、オンボードされているデバイス (完全なエージェントがインストールされているデバイス) とネットワーク上で検出された [デバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery)が表示されます。

この記事では、デバイス インベントリ内のデバイスを表示、カスタマイズ、管理する方法について説明します。

IoT/OT デバイスや検出ソースなど、オンボードと検出を通じてインベントリにデバイスがどのように表示されるかについては、「[Microsoft Defender for Endpointのデバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/devices-overview)」を参照してください。

### デバイス インベントリ内のデバイスを表示する

デバイス インベントリにアクセスし、環境内のデバイスを確認します。

#### デバイス インベントリに移動する

Defender ポータルで、[ **Assets**&gt;**Devices** ] に移動するか、[ **デバイス インベントリ** ] ページに直接移動するには、 https://security.microsoft.com/machinesを使用します。

#### デバイス情報とカウントを確認する

デバイス インベントリは **[すべてのデバイス]** タブで開きます。デバイス名、ドメイン、リスク レベル、露出レベル、OS プラットフォーム、重要度、オンボーディング状況、センサーの正常性、緩和状況などの情報を確認でき、リスクの高いデバイスを容易に特定できます。

注:

デバイス インベントリは、Microsoft Defender サービスで使用できます。 利用可能な情報は、ライセンスによって異なる場合があります。 デバイス インベントリ機能を最も包括的に利用するには、[Microsoft Defender for Endpoint Plan 2](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) を使用します。

Microsoft Intuneの条件付きアクセスやその他のセキュリティ ポリシーの適用に影響を与える可能性があるリスク レベルは、Windows デバイスで使用できます。

デバイス インベントリを開くと、次のことができます。

- **[デバイス カテゴリの表示**]: タブ (すべてのデバイス、コンピューター & モバイル、ネットワーク デバイス、IoT/OT、未分類) を切り替えて、特定のデバイスの種類に焦点を当てます。
- **デバイス数を確認する**: 各タブの上部にあるカウント ピル (合計、重要な資産、高リスク、高い露出、オンボードされていない、新しく検出された) を確認して、作業に優先順位を付けます。
- **特殊なカードを表示**する: 重要な資産を分類するか、攻撃パスの警告をチェックします。
- **デバイスの詳細を確認**する: リスク レベル、露出レベル、オンボード状態、センサーの正常性、管理対象、タグなどの列をデバイスごとに表示します。

注:

[Defender ポータル (プレビュー) の Microsoft Defender for IoT](https://learn.microsoft.com/ja-jp/defender-for-iot/microsoft-defender-iot) とのデバイス検出統合により、OT/IoT 資産インベントリ全体の特定、識別、保護が可能になります。 この統合によって検出されたデバイスは、**[IoT/OT デバイス]** タブに表示されます。

Defender for IoT を使用すると、プリンター、スマート テレビ、会議システムなどのエンタープライズ IoT デバイスを、エンタープライズ IoT モニタリングの一環として表示および管理することもできます。 詳細については、「[Defender for Endpoint でエンタープライズ IoT セキュリティを有効にする](https://learn.microsoft.com/ja-jp/azure/defender-for-iot/organizations/eiot-defender-for-endpoint/)」を参照してください。

### デバイス インベントリ ビューをカスタマイズする

列の追加または削除、フィルターの適用、データの検索、エクスポートを行うことで、インベントリ内のデバイスの表示方法をカスタマイズします。

#### デバイスを検索する

インベントリ内のデバイスを検索するには、次の検索オプションを使用します。

| タスク | 手順 |
| --- | --- |
| **デバイス名で検索** | デバイス インベントリの上部にある検索ボックスを使用して、名前でデバイスを検索します。 |
| **IP アドレスで検索する** | 最近使用した IP アドレスまたは IP アドレス プレフィックスでデバイスを検索します。 |
| **MAC アドレスで検索** | MAC アドレスでデバイスを検索します。 |

#### 列のカスタマイズ

デバイス インベントリ ビューに表示する列を選択します。

1. [デバイス インベントリの上部にある**列をカスタマイズ**する] を選択します。
2. 表示または非表示にする列のチェック ボックスをオンまたはオフにします。 変更はすぐに適用されます。

既定の列はタブによって異なります。

ヒント

すべての列を表示するには、次の 1 つ以上の手順を実行する必要があります。

- Web ブラウザーで水平方向にスクロールします。
- 適切な列の幅を狭くします。
- ウェブブラウザーで表示を縮小します。

#### フィルターの適用

フィルターを使用してデバイスの一覧を絞り込み、特定のデバイス カテゴリに焦点を当てます。

1. デバイス インベントリの右上にある **[フィルター]** アイコンを選択します。
2. フィルター パネルで、フィルター カテゴリ (たとえば、 **リスク レベル**、 **オンボード状態**、 **タグ**) を選択します。
3. フィルター処理する値を選択または入力します。
4. **[適用]** を選択します。 アクティブなフィルターは、デバイス インベントリの上部に丸薬として表示されます。 ピルの **[X** ] を選択して特定のフィルターを削除するか、フィルター パネル **で [すべてのフィルターをクリア** ] を選択してリセットします。

注:

一部のデバイスが表示されない場合は、フィルターをクリアしてみてください。

フィルターをクリアするには、**[デバイス一覧]** の右上にある **[フィルター]** アイコンを選択してください。 フライトアウト ペインで、**[すべてのフィルターをクリア]** ボタンを選択します。

#### 推奨事項とデバイス インベントリの同期に関する考慮事項

作業を開始するための一般的なフィルター シナリオを次に示します。

- **[リスク レベル**&gt;**High** でフィルター処理して、即時調査が必要なデバイスを見つけます。
- **オンボーディング状態**&gt;**オンボード可能**で絞り込むと、エージェントを展開する準備ができている検出済みデバイスを見つけることができます。
- **タグ**でフィルター処理して、ビューを特定のビジネス グループ（たとえば `Finance` や `HQ-Building-A`）に絞り込みます。
- **[Managed by**&gt;**Unknown**] でフィルター処理して、アンマネージド デバイスを識別します。

#### デバイスの並べ替え

列ヘッダーを使用して、デバイス リストを 1 つ以上のフィールドで並べ替えます。

1. 任意の列ヘッダーを選択して、その列でデバイスを並べ替えます。 もう一度ヘッダーを選択して、並べ替え順序を逆にします。
2. 複数の列で並べ替えるには、 **Shift キーを** 押しながら追加の列ヘッダーを選択します。

#### デバイスの一覧をエクスポートする

オフラインで確認またはレポートを行うために、デバイス インベントリを CSV ファイルにエクスポートします。

1. デバイス インベントリの上部にある [ **エクスポート]** を選択します。
2. エクスポートが完了するまで待ちます。 大規模な組織では、エクスポートに時間がかかる場合があります。
3. organization内のすべてのデバイスを含む CSV ファイルをダウンロードします。

注:

エクスポートされた CSV には、UI に適用されたフィルターに関係なく、organization内のすべてのデバイスのフィルター処理されていないデータが含まれます。

ウイルス対策の状態は、エクスポートで `Not-Supported` として表示されます。 ウイルス対策の状態については、代わりに[Microsoft Defenderウイルス対策の正常性レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health)を使用します。

ヒント

API、UI、エクスポート、および高度なハンティング (AH) インターフェイスはすべて、1 つの権限のあるデータ ソースから取得されます。 ただし、それぞれが異なる更新頻度を持つ個別のバックエンド システムによって動作しているため、ビュー間で若干の差異が生じる場合があります。特に、短期的なクエリや最近再びアクティブになったデバイスでは、その傾向が見られます。 エクスポート インターフェイスは、大規模なデータ取得、タグ管理などの高速な対話型タスク用の UI、および時間の経過に伴うデバイスの更新履歴を追跡するための高度なハンティング用に最適化されています。

### 一般的なデバイス インベントリ タスク

デバイス インベントリを使用して、一般的なセキュリティ タスクを実行します。

| タスク | 説明 | 手順 |
| --- | --- | --- |
| **リスクの高いデバイスを特定する** | アクティブなアラートまたは高リスク レベルのデバイスを検索する | 1. **リスク レベル** 列で並べ替える (降順)2. または **、リスク レベル** フィルターを使用して高リスク デバイスのみを表示する3. デバイスを確認し、適切なアクションを実行する |
| **オンボーディングの進捗を把握する** | オンボードされているデバイスと検出されたデバイスを監視する | 1. **オンボード状態フィルターを使用する**2. [ **オンボード可能]** を選択して、オンボードする必要がある検出されたデバイスを表示します3. 優先度の高いデバイスのオンボードを開始する |
| **注意が必要なデバイスを見つける** | セキュリティ構成の問題があるデバイスを特定する | 1. **露出レベル** 列で並べ替え (降順)2. 露出が高いデバイスを確認する3. デバイス ページでセキュリティに関する推奨事項を確認する |
| **センサーの正常性を監視する** | 正常なセンサーを持つデバイスを確認する | 1. **センサー正常性状態** フィルターを使用する2. **[非アクティブ]** または [ **正しく構成されていません]** を選択して、問題のあるデバイスを見つけます3. 異常な [センサーの修正](https://learn.microsoft.com/ja-jp/defender-endpoint/fix-unhealthy-sensors) に関するガイダンスに従う |
| **インターネットに接続しているデバイスを表示する** | インターネットに公開されているデバイスを特定する | 1. **[タグ]** 列またはフィルターを使用して、"インターネットに接続する" タグを持つデバイスを検索する2. または **インターネットに接続する** フィルターを使用する (使用可能な場合)3. これらのデバイスで追加のセキュリティ対策を確認する |
| **一時的なデバイスを管理する** | 断続的に表示されるデバイスを表示または非表示にする | 1. **一時的なデバイス フィルターを** 使用する2. 一時的なデバイスのみを表示するには、[ **はい** ] を選択します3. **[いいえ** ] を選択してビューから除外します4. [「デバイスのスコープと関連性を管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-device-scope-relevance)」を参照してください |
| **除外されたデバイスを確認する** | 脆弱性管理から除外されるデバイスを確認する | 1. **除外状態** フィルターを使用する2. **[除外]** を選択して、除外されたデバイスを表示します3. 除外の詳細を確認し、必要に応じて除外を停止する |
| **タグでデバイスを整理する** | カスタム タグを使用してデバイスをグループ化およびフィルター処理する | 1. **タグ** フィルターを使用して、特定のタグを持つデバイスを表示する2. **[タグ** ] 列を追加して、すべてのデバイス タグを表示する3. [「デバイス タグの作成と管理」を](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags)参照してください |
| **重要な資産に焦点を当てる** | ビジネス クリティカルなデバイスのみを表示する | 1. **重要度レベル フィルターを** 使用する2. **[非常に高い** ] を選択すると、ビジネス クリティカルな資産が表示されます3. タブの上部にある重要な資産数を確認する |
| **管理方法でフィルター処理する** | 特定のツールによって管理されるデバイスを表示する | 1. **管理者** フィルターを使用する2. Intune、ConfigMgr、MDE、または [不明] を選択します3. コンプライアンスの管理状態を確認する |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/coinminer-malware"} -->
## コイン マイナー - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/coinminer-malware
- Summary: コイン鉱山労働者、デバイスに感染する方法、自分を守るためにできることについて説明します。

サイバー犯罪者は、常にお金を稼げる新しい方法を探しています。 仮想通貨とも呼ばれるデジタル通貨の台頭に伴い、犯罪者はマルウェアを再構成することで、organizationに潜入し、密かにコインを採掘するユニークな機会を見ることができます。

### コイン鉱夫のしくみ

多くの感染症は、から始まります:

- マルウェアのインストールを試みる添付ファイルを含むメッセージをEmailします。
- Web ブラウザーやその他のソフトウェアの脆弱性を使用してコイン マイナーをインストールしようとする悪用キットをホストしている Web サイト。
- ユーザーが Web サイトを閲覧している間にスクリプトを実行することで、コンピューター処理能力を利用する Web サイト。

マイニングは、ブロックチェーン台帳を維持するために必要な複雑な数学的計算を実行するプロセスです。 このプロセスはコインを生成しますが、重要なコンピューティング リソースが必要です。

コイン鉱夫は本質的に悪意がありません。 一部の個人や組織は、正当なコインマイニング事業のためにハードウェアと電力に投資しています。 しかし、他の人はコンピューティング能力の代替ソースを探し、企業ネットワークへの道を見つけようとします。 これらのコインマイナーは、貴重なコンピューティング リソースを使い切るため、エンタープライズ環境では望まれません。

サイバー犯罪者は、他のユーザーのコンピューティング リソースを犠牲にして、トロイの木馬の鉱山労働者を配布、インストール、実行するマルウェア キャンペーンを実行することで、お金を稼げる機会を見ることができます。

#### 例

ランサムウェアを配布することが知られている DDE の悪用は、現在、マイナーを提供しています。

たとえば、トロイの木馬として検出されたマルウェアのサンプル:Win32/Coinminer (SHA-256: 7213cbbb1a634d780f9bb861418eb262f58954e6e5dca09ca50c1e1e1324451293) は Exploit:O97M/DDEDownloader.PA によってインストールされます。 DDE の悪用を含むWord ドキュメント。

この悪用は、悪意のある PowerShell スクリプト (トロイの木馬:PowerShell/Maponeir.A) を実行するコマンドレットを起動します。 トロイの木馬化された鉱夫、マイナーXMRigの変更されたバージョンをダウンロードし、Monero暗号通貨を採掘します。

### コイン鉱夫から保護する方法

**望ましくない可能性のあるアプリケーション (PUA) の検出を有効にします**。 一部のコイン マイニング ツールはマルウェアとは見なされませんが、PUA として検出されます。 PUA として検出された多くのアプリケーションは、マシンのパフォーマンスと従業員の生産性に悪影響を与える可能性があります。 エンタープライズ環境では、PUA 検出を有効にすることで、アドウェア、急流のダウンローダー、コイン マイニングを停止できます。

コイン鉱山労働者は、さまざまな種類の攻撃で人気のあるペイロードになっているので、 [マルウェアの感染を防ぐ](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/prevent-malware-infection)方法に関する一般的なヒントを参照してください。

コインマイナーの詳細については、ブログ記事 [「目に見えないリソース泥棒:暗号通貨マイナーの脅威の増大](https://cloudblogs.microsoft.com/microsoftsecure/2018/03/13/invisible-resource-thieves-the-increasing-threat-of-cryptocurrency-miners/)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/exploits-malware"} -->
## エクスプロイトとエクスプロイト キット - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/exploits-malware
- Summary: 悪用が一般的なソフトウェアの脆弱性を使用して、攻撃者にコンピューターへのアクセスを許可し、他のマルウェアをインストールする方法について説明します。

悪用はソフトウェアの脆弱性を利用します。 脆弱性は、マルウェアがデバイスにアクセスするために使用できるソフトウェアの穴のようなものです。 マルウェアはこれらの脆弱性を悪用して、コンピューターのセキュリティ保護策をバイパスしてデバイスに感染させます。

### エクスプロイトキットとエクスプロイト キットのしくみ

多くの場合、悪用は大規模な攻撃の最初の部分です。 ハッカーは、重大な脆弱性を含む古いシステムをスキャンし、対象となるマルウェアを展開して悪用します。 多くの場合、悪用にはシェルコードが含まれます。これは、攻撃者が制御するネットワークから追加のマルウェアをダウンロードするために使用される小さなマルウェア ペイロードです。 シェルコードを使用すると、ハッカーはデバイスに感染し、組織に侵入できます。

エクスプロイト キットは、悪用のコレクションを含む、より包括的なツールです。 これらのキットは、さまざまな種類のソフトウェアの脆弱性についてデバイスをスキャンし、検出された場合は、追加のマルウェアを展開してデバイスをさらに感染させます。 キットでは、Adobe Flash Player、Adobe Reader、インターネット エクスプローラー、Oracle Java、Sun Java など、さまざまなソフトウェアを対象とした悪用を使用できます。

攻撃者が悪用や悪用キットを配布するために使用する最も一般的な方法は、Web ページを介して行われますが、悪用はメールにも届く可能性があります。 一部のウェブサイトでは、悪意のあるコードや悪用を知らずに、不本意にホストしています。

次のインフォグラフィックは、侵害された Web ページにアクセスした後に、エクスプロイト キットがデバイスの悪用を試みる方法を示しています。

[Image: エクスプロイト キットのしくみの例を示します。]

*図 1. キットを悪用する方法の例*

注目すべき脅威は、悪用キットを使用して、JSSLoader を含むランサムウェアを拡散します。 Storm-0324 (DEV-0324) として Microsoft によって追跡された脅威アクターは、このマルウェアを使用して、サービスとしてのランサムウェア (RaaS) アクター [Sangria Tempest](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/[https:/www.microsoft.com/en-us/security/blog/2022/05/09/ransomware-as-a-service-understanding-the-cybercrime-gig-economy-and-how-to-protect-yourself/#ELBRUS)](https://www.microsoft.com/en-us/security/blog/2022/05/09/ransomware-as-a-service-understanding-the-cybercrime-gig-economy-and-how-to-protect-yourself/#ELBRUS%5D) (ELBRUS、Carbon Spider、FIN7) へのアクセスを容易にします。

エクスプロイト キットの例:

- アングラー/ [アスペルグル](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?name=JS/Axpergle)
- [ニュートリノ](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?name=JS/NeutrinoEK)
- [核](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?name=JS/Neclu)

悪用の詳細については、[ESETとの共同捜索で発見された二重ゼロ日サンプルを分解](https://cloudblogs.microsoft.com/microsoftsecure/2018/07/02/taking-apart-a-double-zero-day-sample-discovered-in-joint-hunt-with-eset/)する方法に関するブログ記事を参照してください。

### エクスプロイトに名前を付けます

マルウェア百科事典の悪用は、対象となる "プラットフォーム" によって分類されます。 たとえば、Exploit:Java/CVE-2013-1489 などです。は、Java の脆弱性を対象とする悪用です。

"Common Vulnerabilities and Exposures (CVE)" というプロジェクトは、多くのセキュリティ ソフトウェア ベンダーによって使用されています。 このプロジェクトでは、脆弱性ごとに一意の数値 (CVE-2016-0778 など) が提供されます。 "2016" 部分は、脆弱性が検出された年を指します。 "0778" は、この特定の脆弱性の一意の ID です。

詳細については、 [CVE Web サイトを参照してください](https://cve.mitre.org/)。

### 悪用から保護する方法

悪用に対する最善の予防策は、organizationの[ソフトウェアを最新の状態に保つこと](https://portal.msrc.microsoft.com/)です。 ソフトウェア ベンダーは、多くの既知の脆弱性の更新プログラムを提供するため、これらの更新プログラムがすべてのデバイスに適用されていることを確認します。

一般的なヒントについては、「 [マルウェア感染の防止](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/prevent-malware-infection)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/fileless-threats"} -->
## ファイルレスの脅威 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/fileless-threats
- Summary: 土地の外に住むファイルレスの脅威とマルウェアのカテゴリについて説明します

ファイルレス脅威とは "fileless" という用語は、コンピューターのメモリにのみ存在するバックドアなど、脅威がファイルに含まれていないことを示唆しています。 ただし、ファイルレス マルウェアの定義は 1 つもありません。 この用語は広く使用され、ファイルを操作するために依存するマルウェア ファミリを記述する場合があります。

攻撃には、実行、永続化、情報の盗難などの機能 [のいくつかの段階](https://attack.mitre.org) が含まれます。 攻撃チェーンの一部はファイルレスである場合もあれば、ファイル システムに何らかの形で関与する部分もあります。

わかりやすくするために、ファイルレス脅威は異なるカテゴリにグループ化されます。

[Image: ファイルレス マルウェアの包括的な図。]*図 1. ファイルレス マルウェアの包括的な図*

ファイルレス脅威は、エントリ ポイントによって分類できます。これは、ファイルレスマルウェアがマシンに到達する方法を示します。 これらは、悪用、侵害されたハードウェア、またはアプリケーションとスクリプトの定期的な実行を介して到着する可能性があります。

次に、エントリ ポイントの形式を一覧表示します。 たとえば、悪用はファイルまたはネットワーク データに基づく場合があり、PCI 周辺機器はハードウェア ベクターの一種であり、スクリプトと実行可能ファイルは実行ベクトルのサブカテゴリです。

最後に、感染のホストを分類します。 たとえば、Flash アプリケーションには、悪用、単純な実行可能ファイル、ハードウェア デバイスからの悪意のあるファームウェアなど、さまざまな脅威が含まれている場合があります。

分類は、さまざまな種類のファイルレス脅威を分割して分類するのに役立ちます。 より危険なものもあれば、実装が難しいものもありますが、(または正確に) 高度ではないにもかかわらず、より一般的に使用されるものもあります。

この分類から、感染したマシンに残す可能性のある指紋の量に基づいて、3 種類のファイルレス脅威を収集できます。

### 種類 I: ファイル アクティビティが実行されない

完全なファイルレスマルウェアは、ディスクにファイルを書き込む必要のないマルウェアと見なすことができます。 そもそも、このようなマルウェアはどのようにしてマシンに感染するのでしょうか? 1 つの例として、ターゲット マシンが、EternalBlue の脆弱性を悪用する悪意のあるネットワーク パケットを受信する場合があります。 この脆弱性により、DoublePulsar バックドアがインストールされ、最終的にカーネル メモリにのみ存在します。 この場合、ファイルやファイルに書き込まれたデータはありません。

また、侵害されたデバイスには、悪意のあるコードがデバイス ファームウェア (BIOS など)、USB 周辺機器 (BadUSB 攻撃など)、またはネットワーク カードのファームウェアに隠れている可能性もあります。 これらすべての例では、ディスク上のファイルを実行する必要はありません。理論的にはメモリ内でのみ動作できます。 悪意のあるコードは、再起動、ディスクの再フォーマット、OS の再インストールから存続します。

ほとんどのウイルス対策製品にはファームウェアを検査する機能がないため、この種類の感染を検出するのが特に困難な場合があります。 製品が悪意のあるファームウェアを検査および検出する能力を持っている場合、このレベルでの脅威の修復に関連する重大な課題がまだあります。 この種類のファイルレス マルウェアは高度なレベルを必要とし、多くの場合、特定のハードウェアまたはソフトウェアの構成に依存します。 簡単かつ確実に悪用できる攻撃ベクトルではありません。 危険ですが、このタイプの脅威は珍しく、ほとんどの攻撃には実用的ではありません。

### 型 II: 間接ファイル アクティビティ

マルウェアが、かなりのエンジニアリング作業を必要とせずにコンピューター上でファイルレスプレゼンスを実現できる他の方法があります。 この種類のファイルレス マルウェアは、ファイル システムにファイルを直接書き込むわけではありませんが、ファイルを間接的に使用する可能性があります。 たとえば、 [Poshspy バックドア](https://www.fireeye.com/blog/threat-research/2017/03/dissecting_one_ofap.html) 攻撃者が WMI リポジトリ内に悪意のある PowerShell コマンドをインストールし、コマンドを定期的に実行するように WMI フィルターを構成しました。

バックドアをファイルに既に配置する必要なく、コマンド ライン経由でこのようなインストールを実行できます。 マルウェアはインストールされ、理論的にはファイルシステムに触れることなく実行できます。 ただし、WMI リポジトリは CIM オブジェクト マネージャーによって管理される中央ストレージ領域の物理ファイルに格納され、通常は正当なデータが含まれます。 感染チェーンは技術的には物理ファイルを使用しますが、WMI リポジトリは検出および削除できない多目的データ コンテナーであるため、ファイルレス攻撃と見なされます。

### タイプ III: 操作Files必要

一部のマルウェアは一種のファイルレス永続化を持つことができますが、ファイルを使用せずに操作することはできません。 このシナリオの例として、Kovter があります。これは、ランダムなファイル拡張子のシェルオープン動詞ハンドラーをレジストリに作成します。 そのような拡張子を持つファイルを開くと、正当なツール mshta.exe を介してスクリプトが実行されます。

[Image: Kovter のレジストリ キーの画像。]*図 2. Kovter のレジストリ キー*

オープン動詞が呼び出されると、レジストリから関連付けられているコマンドが起動され、小さなスクリプトが実行されます。 このスクリプトは、追加のレジストリ キーからデータを読み取って実行し、最終的なペイロードの読み込みにつながります。 ただし、最初にオープン動詞をトリガーするには、動詞を対象とする拡張子が同じファイルを削除する必要があります (上の例では、拡張子は .bbf5590fd です)。 また、マシンの起動時にこのようなファイルを開くように構成された自動実行キーを設定する必要もあります。

Kovter は、ファイル システムが実用的に使用されないため、ファイルレスの脅威と見なされます。 ランダムな拡張子を持つファイルには、脅威の存在を確認する上で使用できない迷惑データが含まれています。 レジストリを格納するファイルは、悪意のあるコンテンツが存在する場合に検出および削除できないコンテナーです。

### 感染ホストによるファイルレス脅威の分類

広範なカテゴリについて説明した後、詳細を掘り下げ、感染ホストの内訳を提供できるようになりました。 この包括的な分類は、通常、ファイルレス マルウェアと呼ばれるもののパノラマをカバーします。 これは、攻撃のクラスを中和し、マルウェアが軍拡競争で優位に立たないようにする新しい保護機能を研究および開発するための取り組みを推進します。

#### 悪用

**ファイル ベース** (タイプ III: 実行可能ファイル、Flash、Java、ドキュメント): 最初のファイルは、オペレーティング システム、ブラウザー、Java エンジン、フラッシュ エンジンなどを悪用してシェルコードを実行し、メモリにペイロードを配信する可能性があります。 ペイロードはファイルレスですが、初期エントリ ベクターはファイルです。

**ネットワーク ベース** (タイプ I): ターゲット コンピューターの脆弱性を利用するネットワーク通信は、アプリケーションまたはカーネルのコンテキストでコード実行を実現できます。 たとえば WannaCry は、SMB プロトコルの以前に修正された脆弱性を悪用して、カーネル メモリ内にバックドアを配信します。

#### ハードウェア

**デバイス ベース** (タイプ I: ネットワーク カード、ハード ディスク): ハード ディスクやネットワーク カードなどのデバイスでは、チップセットと専用ソフトウェアが機能する必要があります。 デバイスのチップセットに存在し、実行されているソフトウェアはファームウェアと呼ばれます。 複雑なタスクですが、ファームウェアはマルウェアに感染する可能性があります。

**CPU ベース** (タイプ I): 最新の CPU は複雑であり、管理目的でファームウェアを実行するサブシステムが含まれる場合があります。 このようなファームウェアは、ハイジャックに対して脆弱であり、CPU 内から動作する悪意のあるコードの実行を許可する可能性があります。 2017 年 12 月、2 人の研究者から、Intel の最新の CPU に存在する [管理エンジン (ME)](https://en.wikipedia.org/wiki/Intel_Management_Engine) 内で攻撃者がコードを実行できる脆弱性が報告されました。 一方、攻撃者グループ PLATINUM には、インストールされているオペレーティング システムをバイパスして、Intel の [Active Management Technology (AMT)](https://en.wikipedia.org/wiki/Intel_Active_Management_Technology) を使用して [目に見えないネットワーク通信](https://cloudblogs.microsoft.com/microsoftsecure/2017/06/07/platinum-continues-to-evolve-find-ways-to-maintain-invisibility/)を実行する機能が観察されています。 ME と AMT は、基本的に CPU 内に存在し、非常に低いレベルで動作する自律マイクロ コンピューターです。 これらのテクノロジの目的は、リモート管理を提供するため、ハードウェアに直接アクセスでき、オペレーティング システムに依存せず、コンピューターがオフになっている場合でも実行できます。

ファームウェア レベルで脆弱であるだけでなく、ハードウェア回線にバックドアを直接挿入して CPU を製造することもできます。 この攻撃は過去に調査され、可能であることが証明されました。 x86 プロセッサの特定のモデルには、通常のアプリケーションが特権実行を得ることができる [バックドアを効果的に提供](https://www.theregister.co.uk/2018/08/10/via_c3_x86_processor_backdoor/) できる、セカンダリ埋め込み RISC のような CPU コアが含まれていることが報告されています。

**USB ベース** (タイプ I): あらゆる種類の USB デバイスは、悪意のあるファームウェアを使用して、悪意のある方法でオペレーティング システムと対話できる再プログラミングが可能です。 たとえば、[BadUSB 手法](https://arstechnica.com/information-technology/2014/07/this-thumbdrive-hacks-computers-badusb-exploit-makes-devices-turn-evil/)を使用すると、再プログラミングされた USB スティックは、キーストロークを介してマシンにコマンドを送信するキーボードとして機能したり、トラフィックをリダイレクトできるネットワーク カードとして機能したりできます。

**BIOS ベース** (タイプ I): BIOS は、チップセット内で実行されているファームウェアです。 マシンの電源が入ると実行され、ハードウェアが初期化され、ブート セクターに制御が転送されます。 BIOS は、低レベルで動作し、ブート セクターの前に実行される重要なコンポーネントです。 [Mebromi ルートキット](https://www.webroot.com/blog/2011/09/13/mebromi-the-first-bios-rootkit-in-the-wild/)で過去に発生したように、悪意のあるコードを使用して BIOS ファームウェアを再プログラミングすることができます。

**ハイパーバイザー ベース** (タイプ I): 最新の CPU はハードウェア ハイパーバイザーのサポートを提供し、オペレーティング システムが堅牢な仮想マシンを作成できるようにします。 仮想マシンは、限られたシミュレートされた環境で実行され、エミュレーションを認識せずに理論上です。 コンピューターを引き継ぐマルウェアは、実行中のオペレーティング システムの領域外に隠すために小さなハイパーバイザーを実装する可能性があります。 この種のマルウェアは過去に理論化されており、最終的には実際のハイパーバイザールートキットが [観察されてきました](http://seclists.org/fulldisclosure/2017/Jun/29)が、現在までに知られているものはほとんどありません。

#### 実行と挿入

**ファイル ベース** (タイプ III: 実行可能ファイル、DLL、LNK ファイル、スケジュールされたタスク): これは標準の実行ベクトルです。 単純な実行可能ファイルは、メモリ内で追加のペイロードを実行する第 1 段階のマルウェアとして起動することも、他の正当な実行中のプロセスに挿入することもできます。

**マクロ ベース** (Type III: Office ドキュメント): [VBA 言語](https://learn.microsoft.com/ja-jp/office/vba/Library-Reference/Concepts/getting-started-with-vba-in-office) は、編集タスクを自動化し、ドキュメントに動的な機能を追加するように設計された柔軟で強力なツールです。 そのため、攻撃者によって悪用され、デコード、実行、または実行可能ペイロードの挿入などの悪意のある操作を実行したり、 [qkG の場合](https://blog.trendmicro.com/trendlabs-security-intelligence/qkg-filecoder-self-replicating-document-encrypting-ransomware/)のようにランサムウェア全体を実装したりする可能性があります。 マクロは、Office プロセス (Winword.exe など) のコンテキスト内で実行され、スクリプト言語で実装されます。 ウイルス対策で検査できるバイナリ実行可能ファイルはありません。 Office アプリでは、ドキュメントからマクロを実行するにはユーザーからの明示的な同意が必要ですが、攻撃者はソーシャル エンジニアリング手法を使用して、ユーザーをだましてマクロの実行を許可します。

**スクリプト ベース** (タイプ II: ファイル、サービス、レジストリ、WMI リポジトリ、シェル): JavaScript、VBScript、PowerShell のスクリプト言語は、Windows プラットフォームで既定で使用できます。 スクリプトにはマクロと同じ利点があり、テキスト ファイル (バイナリ実行可能ファイルではありません) であり、インタープリターのコンテキスト (wscript.exe、powershell.exe など) 内で実行されます。これは、クリーンで正当なコンポーネントです。 スクリプトは汎用性が高く、ファイルから (ダブルクリックして) 実行することも、インタープリターのコマンド ラインで直接実行することもできます。 コマンド ラインで実行すると、悪意のあるスクリプトを、WMI リポジトリから [WMI イベント サブスクリプション](https://www.gdatasoftware.com/blog/2014/07/23947-poweliks-the-persistent-malware-without-a-file)として[自動実行レジストリ キー](https://www.fireeye.com/blog/threat-research/2017/03/dissecting_one_ofap.html)内の自動起動サービスとしてエンコードできます。 さらに、感染したコンピューターへのアクセス権を取得した攻撃者は、コマンド プロンプトでスクリプトを入力する可能性があります。

**ディスク ベース** (タイプ II: ブート レコード): ブート レコードはディスクまたはボリュームの最初のセクターであり、オペレーティング システムのブート プロセスを開始するために必要な実行可能コードが含まれています。 [Petya](https://cloudblogs.microsoft.com/microsoftsecure/2017/06/27/new-ransomware-old-techniques-petya-adds-worm-capabilities/?source=mmpc) のような脅威は、ブート レコードを悪意のあるコードで上書きすることで感染できます。 マシンが起動すると、マルウェアはすぐに制御を取得します。 ブート レコードはファイル システムの外部に存在しますが、オペレーティング システムからアクセスできます。 最新のウイルス対策製品には、スキャンして復元する機能があります。

### ファイルレスマルウェアを倒す

Microsoft では、セキュリティ環境を積極的に監視して、新しい脅威の傾向を特定し、脅威のクラスを軽減するためのソリューションを開発しています。 広範な脅威に対して有効な耐久性のある保護をインストルメント化します。 マルウェア対策スキャン インターフェイス (AMSI)、動作監視、メモリ スキャン、ブート セクター保護を通じて、[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)は、難読化が多い場合でもファイルレスの脅威を検査できます。 クラウドの機械学習テクノロジを使用すると、新しい脅威や新たな脅威に対してこれらの保護をスケーリングできます。

詳細については、「[見えないが見えない: 動作監視、AMSI、次世代 AV を使用したファイルレス マルウェアの無効化](https://cloudblogs.microsoft.com/microsoftsecure/2018/09/27/out-of-sight-but-not-invisible-defeating-fileless-malware-with-behavior-monitoring-amsi-and-next-gen-av/)」を参照してください。

### その他のリソースと情報

[Microsoft 365 E5全体に脅威保護機能をデプロイ](https://learn.microsoft.com/ja-jp/microsoft-365/solutions/deploy-threat-protection)する方法について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/macro-malware"} -->
## マクロ マルウェア - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/macro-malware
- Summary: ドキュメントに埋め込まれており、悪意のあるペイロードを削除し、他の脅威を配布するために使用されるマクロ ウイルスとマルウェアについて説明します。

マクロは、Microsoft Office の一般的なタスクを自動化するための強力な方法であり、ユーザーの生産性を高めることができます。 ただし、マクロマルウェアは、この機能を使用してデバイスに感染します。

### マクロ マルウェアのしくみ

マクロ マルウェアは Microsoft Office ファイルで非表示になり、電子メールの添付ファイルとして、または ZIP ファイル内に配信されます。 これらのファイルは、ユーザーを開くよう誘導または怖がらせるために意図された名前を使用します。 多くの場合、請求書、領収書、法的書類などのようになります。

マクロマルウェアは、ドキュメントが開かれるたびにマクロが自動的に実行されるため、数年前はかなり一般的でした。 Microsoft Office の最新バージョンでは、マクロは既定で無効になっています。 マルウェアの作成者は、マルウェアを実行できるようにマクロを有効にするようにユーザーを誘導する必要があります。 悪意のあるドキュメントが開かれたときに偽の警告を表示して、ユーザーを怖がらせようとします。

マクロ マルウェアダウンロードの脅威は、次のファミリから見てきました。

- [身代金:MSIL/Swappa](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=Ransom:MSIL/Swappa.A)
- [身代金:Win32/Teerac](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=Ransom:Win32/Teerac&amp;threatId=-2147277789)
- [TrojanDownloader:Win32/Chanitor](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=TrojanDownloader:Win32/Chanitor.A)
- [TrojanSpy:Win32/Ursnif](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=TrojanSpy:Win32/Ursnif)
- [Win32/Fynloski](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=Win32/Fynloski)
- [Worm:Win32/Gamarue](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=Win32/Gamarue)

### マクロ マルウェアから保護する方法

- Microsoft Office アプリケーションでマクロが無効になっていることを確認します。 企業では、IT 管理者はマクロの既定の設定を設定します。

    - Office ドキュメントで[マクロを有効または無効にする](https://support.office.com/article/Enable-or-disable-macros-in-Office-documents-7b4fdd2e-174f-47e2-9611-9efe4f860b12)
- 不審なメールや不審な添付ファイルを開かないでください。
- 不明なユーザーまたは不審なコンテンツを含むメールを削除します。 スパムメールは、マクロマルウェアが拡散する主な方法です。
- 企業は、[ASR ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction)を使用してマクロ マルウェアが実行可能なコンテンツを実行できないようにすることができます

不審なメールから身を守るためのヒントの詳細については、「 [フィッシング」](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/phishing)を参照してください。

一般的なヒントについては、「 [マルウェア感染の防止](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/prevent-malware-infection)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/phishing"} -->
## フィッシング攻撃から保護する方法 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/phishing
- Summary: フィッシング攻撃のしくみ、デバイスにマルウェアを配信する方法、および自分を保護するために実行できる手順について説明します。

### フィッシング攻撃について

フィッシング攻撃は、電子メール、Web サイト、テキスト メッセージ、またはその他の形式の電子通信を通じて機密情報を盗もうとする行為です。 正当な企業や個人からの公式のコミュニケーションのように見えます。

サイバー犯罪者は、多くの場合、ユーザー名、パスワード、クレジット カードの詳細、銀行口座情報、またはその他の資格情報を盗もうとします。 盗まれた情報は、ハッキング、ID の盗難、銀行口座やクレジット カードからの直接の盗みなど、悪意のある目的で使用されます。 この情報は、サイバー犯罪の地下市場でも販売できます。

ソーシャル エンジニアリング攻撃は、ユーザーが意思決定を失う可能性を利用するように設計されています。 電子メールや不明な Web サイト、または電話で機密情報や個人情報を提供しないでください。 フィッシングメールは正当に見えるように設計されています。

この記事では、フィッシング詐欺の兆候を認識する方法、組織を保護するのに役立つソフトウェア ソリューション、および被害者になった場合の対応について説明します。

### フィッシング詐欺の兆候を確認する

最善の保護は、意識と教育です。 電子メールが認識されたソースから送信された場合でも、迷惑メールの添付ファイルやリンクを開かないでください。 メールが予期しない場合は、添付ファイルを開いて URL を確認してください。

企業は、個人または財務情報を要求するコミュニケーションを警戒するように従業員を教育し、トレーニングする必要があります。 また、脅威を直ちに会社のセキュリティ運用チームに報告するよう従業員に指示する必要があります。

フィッシング詐欺の兆候をいくつか次に示します。

- 電子メールで提供されるリンクまたは URL が **正しい場所を指していない** か、電子メールの送信者と提携していないサード パーティのサイトを指しています。 たとえば、次のスクリーンショットでは、表示される URL が実際の宛先 URL と一致しません。

    [Image: リンクにカーソルを合わせると実際のリンク先 URL が表示され、フィッシング攻撃の可能性を示す不一致が確認できるスクリーンショット。]
- 社会保障番号や銀行、財務 **情報などの個人情報の要求** があります。 公式の通信では、通常、電子メールの形式でユーザーに個人情報を要求することはありません。
- **メール アドレス内のアイテムは、** 正当なメール アドレスと十分に似ていますが、数字を追加したり、文字を変更したりするように変更されます。
- メッセージは **予期せず、一方的です**。 普段ほとんどやり取りのない組織や相手から突然メールを受け取った場合は、そのメールを不審なものと考えてください。
- **マクロの有効化、セキュリティ設定の調整、またはアプリケーションのインストール**を求めるメッセージまたは添付ファイル。 通常のメールでは、これを行うように求められません。
- メッセージに **エラー**が含まれています。 正当な企業メッセージは、文字体裁や文法上のエラーが発生したり、間違った情報が含まれている可能性が低くなります。
- **送信者アドレスがメッセージ自体の署名と一致しません**。 たとえば、電子メールは Contoso Corp の Mary からであると言われますが、送信者のアドレスは john@example.com です。
- [宛先] フィールドには **複数の受信者** が存在し、ランダムなアドレスのように見えます。 通常、会社のメッセージは個々の受信者に直接送信されます。
- メッセージ自体のあいさつ文は**あなた個人に宛てたものではありません**。 誤って別の人にアドレスを付けるメッセージとは別に、自分の名前を誤用したり、メール アドレスから直接自分の名前を引っ張ったりする挨拶は悪意がある傾向があります。
- Web サイトは使い慣れているように見えますが、 **不整合やまったく正しくないもの**があります。 警告記号には、古いロゴ、入力ミス、または正当なサインイン Web サイトから要求されない追加情報の提供をユーザーに求めるメッセージが含まれます。
- 開くページは **ライブ ページではなく**、使い慣れたサイトのように設計されたイメージです。 資格情報を要求するポップアップが表示される場合があります。

疑わしい場合は、既知のチャネルでビジネスに問い合わせて、疑わしいメールが実際に正当であるかどうかを確認します。

### 組織向けのソフトウェア ソリューション

組織は、次のソフトウェア ソリューションを使用して、フィッシング攻撃から保護できます。

- [Microsoft Edge](https://learn.microsoft.com/ja-jp/microsoft-edge/deploy/index) と [Windows Defender Application Guard は](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-isolation/microsoft-defender-application-guard/md-app-guard-overview) 、Microsoft の業界をリードする Hyper-V 仮想化テクノロジを使用して、標的型攻撃の脅威の増大から保護します。 参照された Web サイトが信頼されていないと見なされた場合、Hyper-V コンテナーは、そのデバイスをネットワークの残りの部分から分離し、エンタープライズ データへのアクセスを防ぎます。
- [すべてのクラウド メールボックスの組み込みのセキュリティ機能は、](https://products.office.com/exchange/exchange-email-security-spam-protection) 緊急時および緊急時のメールへのアクセスを維持しながら、スパムやマルウェアに対するエンタープライズ クラスの信頼性と保護を提供します。 さまざまなレイヤーのフィルター処理を使用して、すべてのクラウド メールボックスの組み込みのセキュリティ機能を使用すると、一括メール制御や国際スパムなど、スパム フィルター処理に対してさまざまな制御を提供し、保護を向上させることができます。
- [Office 365にMicrosoft Defender](https://products.office.com/exchange/online-email-threat-protection?ocid=cx-blog-mmpc)を使用して、メール、ファイル、オンライン ストレージをマルウェアから保護します。 Microsoft Teams、Word、Excel、PowerPoint、Visio、SharePoint Online、OneDrive for Businessで包括的な保護を提供します。 安全でない添付ファイルから保護し、悪意のあるリンクに対する保護を拡張することで、すべてのクラウド メールボックスの組み込みのセキュリティ機能を補完して、ゼロデイ保護を強化します。

### フィッシング詐欺の被害を受けた場合の対策

フィッシング攻撃の被害を受けたと思う場合:

1. 職場のコンピューターにいる場合は、IT 管理者に問い合わせてください
2. アカウントに関連付けられているすべてのパスワードを直ちに変更する
3. 詐欺行為を銀行や信用カード会社に報告する

#### フィッシングまたはスパム メッセージを報告する

スパムまたはフィッシング メッセージを報告するには、次のオプションを使用します。

- **Outlook.com**: 個人情報を求める不審な電子メール メッセージが表示される場合は、Outlook の受信トレイのメッセージの横にある [チェック] ボックスを選択します。 [ **迷惑メール**] の横にある矢印を選択し、[ **フィッシング**] を選択します。
- **Microsoft Office Outlook**: 不審なメッセージの中で、リボンから **[レポート メッセージ** ] を選択し、[ **フィッシング]** を選択します。
- **Microsoft 365**: [Microsoft 365 Defender の申請ポータル](https://learn.microsoft.com/ja-jp/defender-office-365//submissions-admin) を使用して、分析のために迷惑メールまたはフィッシングのサンプルを Microsoft に送信します。 詳細については、「[不審なメールまたはファイルを Microsoft に報告操作方法」を](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)参照してください。
- **フィッシング対策作業グループ**: phishing-report@us-cert.gov。 グループは、フィッシング詐欺やハッカーと戦うために送信された電子メールから生成されたレポートを使用します。 ISP、セキュリティ ベンダー、金融機関、法執行機関が関与しています。

#### 疑わしい Web サイトを報告する

疑わしい Web サイトが発生した場合は、次のブラウザー固有の手順を使用して報告します。

- **Microsoft Edge**: 不審なサイトにいる間に、[**その他] (...) アイコン**&gt;**Help とフィードバック**&gt;**[安全でないサイトを報告**する] を選択します。 Web サイトを報告するには、表示される Web ページの指示に従います。
- **インターネット エクスプローラー**: 不審なサイトにいる間に、歯車アイコンを選択し、[**安全**] をポイントし、[**安全でない Web サイトの報告**] を選択します。 Web サイトを報告するには、表示される Web ページの指示に従います。

### 関連するリソース

フィッシング攻撃の種類と防止に関するその他のガイダンスについては、次のリソースを参照してください。

- [フィッシングから身を守る](https://support.microsoft.com/security/protect-yourself-from-phishing)
- [フィッシングの傾向](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/phishing-trends)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/phishing-trends"} -->
## フィッシングの傾向と手法 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/phishing-trends
- Summary: フィッシング手法を見つける方法について説明します

フィッシング攻撃は、ソーシャル エンジニアリングの餌や誘惑コンテンツを頻繁に使用する詐欺です。 フィッシング サイトへのリンクを示す正当な見た目の通信 (通常はメール) は、フィッシング攻撃で使用される最も一般的な方法の 1 つです。 フィッシング サイトは通常、ユーザーが資格情報とアカウント情報を入力する必要があるサインイン ページを模倣します。 その後、フィッシング サイトは、ユーザーが機密情報を提供するとすぐに機密情報をキャプチャし、攻撃者に情報へのアクセスを許可します。

以下は、攻撃者が情報を盗んだり、デバイスにアクセスしたりするために使用する最も一般的なフィッシング手法の一部です。

### 請求書フィッシング

この詐欺では、攻撃者は、既知のベンダーまたは会社からの未処理の請求書があることを示す電子メールをユーザーに誘導しようとします。 その後、請求書にアクセスして支払うリンクが表示されます。 あなたがサイトにアクセスすると、攻撃者はあなたの個人情報と資金を盗む準備が整います。

### 支払い/配信詐欺

お客様は、クレジット カードまたはその他の個人情報を提供して、お客様の支払い情報を一般的に知られているベンダーまたはサプライヤーに更新するように求められます。 注文した商品の配送を受け取ることができるように、更新が要求されます。 一般的に、あなたは会社に精通していて、過去に彼らと取引をした可能性があります。 ただし、最近購入したアイテムは認識されません。

### 税金をテーマにしたフィッシング詐欺

一般的なIRSフィッシング詐欺は、IRSにお金を借りていることを示す緊急の電子メールレターを受け取っています。 サイトにタイムリーにアクセスして税金を支払わないと、多くの場合、電子メールは法的措置を脅かします。 サイトにアクセスすると、攻撃者は個人のクレジットカードや銀行情報を盗み、アカウントを流出させることができます。

### ダウンロード

攻撃者は、PDF、Microsoft Wordドキュメント、カレンダー招待状(`.ics`)、添付メール(`.eml`)などの添付ファイルを開く・ダウンロードを求めて詐欺メールを送信します。 添付ファイルには、メールやファイル共有サイトへのサインインを求めるリンクやメッセージが含まれていることがあります。

攻撃者はカレンダー招待を含むメールなどの添付ファイルをネストして、多段階のフィッシングフローを作り出すこともあります。 フィッシングサイトに認証情報を入力すると、攻撃者はあなたのアカウント情報にアクセスしてしまいます。

### QRコードフィッシング

QRコードフィッシング(クイッシングとも呼ばれる)は、画像、PDF、またはWord文書にQRコードを埋め込むことです。 メッセージではモバイル端末でコードをスキャンするよう求められ、認証情報収集サイトが開きます。 この技術は、メールリンクのスキャンから、送信先URLを開く前に確認しにくいデバイスに操作を移します。

### キャプチャゲートによるフィッシング

キャプチャゲートされたフィッシングサイトは、誘惑が表示されたり、偽のサインインページにリダイレクトされたりする前に、キャプチャーや他のやり取りをクリアする必要があります。 攻撃者はこの追加ステップを利用してサイトを正当に見せかけ、自動セキュリティ分析を妨害します。 最終ページでは、資格情報を盗もうとすることが多いです。

### 他の脅威を提供するフィッシングメール

フィッシングメールは効果的であることが多いため、攻撃者はそれらを使用して、電子メール内のリンクや添付ファイルを介して [ランサムウェア](https://learn.microsoft.com/ja-jp/security/compass/human-operated-ransomware) を配布することがあります。 実行すると、ランサムウェアによってファイルが暗号化され、身代金のメモが表示されます。これにより、ファイルにアクセスするために合計金額を支払うように求められます。

[また、テクニカル サポート](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/support-scams)詐欺 Web サイトへのリンクがあるフィッシングメールも見てきました。 これらの Web サイトでは、さまざまな恐怖の戦術を使用して、ホットラインを呼び出し、有害なデバイス、プラットフォーム、またはソフトウェアの問題を解決する不要な "テクニカル サポート サービス" の支払いを行います。

### スピア フィッシング

スピア フィッシングは、高度にカスタマイズされた魅力的なコンテンツを含む標的型フィッシング攻撃です。 攻撃者は通常、目的のターゲットに関するソーシャル メディアやその他の情報ソースを調査することで、偵察作業を行います。

スピアフィッシングは、偽サイトにログインさせて資格情報を入力させる可能性があります。 攻撃者は文書を開くよう誘い込んだり、マルウェアをインストールするリンクを選んだりすることもあります。 マルウェアは攻撃者に感染したコンピュータのリモート操作を許可させることができます。

埋め込まれたマルウェアは、高度な永続的な脅威 (APT) と呼ばれる、より高度な攻撃のエントリ ポイントとして機能します。 APT は、長期間にわたってデータの制御と盗用を確立するように設計されています。 攻撃者は、より隠れたハッキング ツールを展開したり、他のコンピューターに横移動したり、特権アカウントを侵害したり、特権アカウントを作成したり、侵害されたネットワークから定期的に情報を流出させたりしようとする可能性があります。

### 捕鯨

捕声は、特定の企業内の高レベルまたは上級幹部に対して、資格情報や銀行情報へのアクセスを求めるフィッシングの一種です。 電子メールの内容は、法的召喚状、顧客の苦情、またはその他のエグゼクティブの問題として書き込まれる場合があります。 この種の攻撃は、organization内の APT 攻撃にもつながり得る。

### ビジネス メールの侵害

ビジネス 電子メール侵害 (BEC) は、外国のサプライヤーと頻繁に仕事をしたり、電信送金を行ったりする企業を対象とする高度な詐欺です。 BEC 攻撃者が使用する最も一般的なスキームの 1 つは、スピア フィッシング攻撃を通じて会社のネットワークにアクセスすることです。 攻撃者は、自分がターゲットとしている会社と同様のドメインを作成するか、電子メールを偽装してユーザーを詐欺し、送金の個人用アカウント情報を公開します。

### フィッシング攻撃の詳細

最新のフィッシング攻撃、手法、傾向については、 [Microsoft セキュリティ ブログ](https://www.microsoft.com/security/blog/)で次のエントリを参照してください。

- [メール脅威の現状:2026年第2四半期のトレンドと洞察](https://www.microsoft.com/security/blog/2026/07/23/email-threat-landscape-q2-2026-trends-and-insights/)
- [Tycoon2FAの内部:主要な敵対者中間フィッシングキットが大規模に活動した方法](https://www.microsoft.com/security/blog/2026/03/04/inside-tycoon2fa-how-a-leading-aitm-phishing-kit-operated-at-scale/)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/prevent-malware-infection"} -->
## マルウェアの感染を防ぐ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/prevent-malware-infection
- Summary: マルウェアや望ましくない可能性のあるソフトウェアがコンピューターに感染するのを防ぐために実行できる手順について説明します。

攻撃者は常にコンピューターに感染する新しい方法を探しています。 以下のヒントに従って保護を維持し、データとアカウントに対する脅威を最小限に抑えます。

### ソフトウェアを最新の状態に保つ

[悪用は通常、](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/exploits-malware) ソフトウェアの脆弱性を使用します。 ソフトウェア、アプリ、オペレーティング システムを最新の状態に保つことが重要です。

Microsoft ソフトウェアを最新の状態に保つために、[自動 Microsoft Updates](https://support.microsoft.com/Windows/Deployment/Updates-Lifecycle/windows-update-faq)が有効になっていることを確認します。 また、最新バージョンの Windows にアップグレードして、最新の組み込みのセキュリティ強化の恩恵を受けることができます。

### リンクや添付ファイルに注意する

Email、SMS メッセージ、Microsoft Teams チャット、その他のメッセージング ツールは、攻撃者がデバイスに感染する最も一般的な方法の 1 つです。 メッセージ内の添付ファイルやリンクは、マルウェアを直接開いたり、ダウンロードを密にトリガーしたりできます。

- 悪意のある添付ファイル、リンク、および不正な送信者に対する保護を提供するメール サービスを使用します。 [Microsoft Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)には、マルウェア対策、リンク保護、スパム フィルタリングが組み込まれています。 Microsoft Outlook には、有効にできる追加のセキュリティ構成と設定が含まれています。 [「Microsoft 365 サブスクライバー向けの高度な Outlook.com セキュリティ](https://support.microsoft.com/Outlook/advanced-outlook-com-security-for-microsoft-365-subscribers)」を参照してください
- 一部の攻撃者は、ログイン情報、パスワードなどの情報を共有しようとします。 攻撃者がトリックを試みるために使用する一般的な戦術の一部に注意してください。 詳細については、「 [フィッシング」](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/phishing)を参照してください。

### 悪意のある Web サイトや侵害された Web サイトに注意する

悪意のあるサイトや侵害されたサイトにアクセスすると、デバイスが自動的にマルウェアに感染したり、マルウェアのダウンロードやインストールにだまされたりする可能性があります。 これらのサイトの一部がマルウェアをコンピューターに自動的にインストールする方法の例として、 [悪用と悪用キット](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/exploits-malware) を参照してください。

有害な可能性のある Web サイトを特定するには、次の点に注意してください。

- Web サイト アドレスの最初の部分 (ドメイン) は、アクセスするサイトを所有する会社を表す必要があります。 ドメインのスペルミスを確認します。 たとえば、悪意のあるサイトでは、通常、文字 O を 0 (0) に入れ替えるドメイン名、または L と I の文字を 1 に置き替えるドメイン名が使用されます。 `example.com``examp1e.com`スペルが設定されている場合、アクセスしているサイトが疑わしいと見なされます。
- ポップアップを積極的に開き、誤解を招くボタンを表示するサイトは、多くの場合、ユーザーをだまして、一定のポップアップや誤ったラベル付けされたボタンを通じてコンテンツを受け入れます。

悪意のある Web サイトをブロックするには、 [Microsoft Edge](https://www.microsoft.com/windows/microsoft-edge?ocid=cx-wdsi-articles) などの最新の Web ブラウザーを使用して、フィッシングやマルウェアの Web サイトを識別し、マルウェアのダウンロードをチェックします。

安全でないサイトが見つかった場合は、[**その他] [...] &gt;** Microsoft Edge でフィードバックを送信します。 [安全でないサイトを Microsoft に直接報告](https://www.microsoft.com/wdsi/support/report-unsafe-site)することもできます。

#### 侵害された Web サイト上の海賊版素材

海賊版コンテンツの使用は違法であるだけでなく、デバイスをマルウェアに公開することもできます。 海賊版ソフトウェアやメディアを提供するサイトは、サイトにアクセスしたときにマルウェアを配布するためにもよく使用されます。 時には海賊版ソフトウェアは、マルウェアやダウンロード時に他の不要なソフトウェアにバンドルされています, 侵入ブラウザプラグインやアドウェアを含みます.

ユーザーはこれらのサイトへの訪問についてオープンに話し合わないので、不都合なエクスペリエンスは報告されない可能性が高くなります。

安全を保つには、公式の発行元の Web サイトまたはストアから映画、音楽、アプリをダウンロードします。

### 見慣れないリムーバブル ドライブを取り付けないでください

一部の種類のマルウェアは、USB フラッシュ ドライブまたはその他のリムーバブル ドライブにコピーすることで拡散します。 悪意のある個人は、疑いのない個人のために、感染したドライブを公共の場所に置き去りにして意図的に準備し、配布します。

使い慣れたリムーバブル ドライブ、または信頼できるソースからのリムーバブル ドライブのみを使用します。 カフェやライブラリ内のコンピューターなど、パブリックにアクセスできるデバイスでドライブが使用されている場合は、ドライブを使用する前に、コンピューターでマルウェア対策が実行されていることを確認してください。 Office や PDF ドキュメント、実行可能ファイルなど、疑わしいドライブで見つかる見慣れないファイルを開かないようにします。

### 管理者以外のアカウントを使用する

ユーザーが誤って起動した場合でも、自動的に起動した場合でも、ほとんどのマルウェアはアクティブ ユーザーと同じ特権で実行されます。 つまり、アカウント特権を制限することで、マルウェアが任意のデバイスに結果的な変更を加えるのを防ぐことができます。

既定では、Windows は [ユーザー アカウント制御 (UAC)](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/user-account-control) を使用して、特権を自動的にきめ細かく制御します。これにより、アプリケーションがシステムに結果的に変更を加えようとするたびに、権限が一時的に制限され、アクティブ ユーザーにプロンプトが表示されます。 UAC は管理者ユーザーの特権を制限するのに役立ちますが、ユーザーはプロンプトが表示されたときにこの制限をオーバーライドできます。 その結果、管理者ユーザーが誤ってマルウェアの実行を許可するのは非常に簡単です。

日常的なアクティビティがマルウェア感染やその他の致命的な可能性のある変更を引き起こさないように、通常の使用には管理者以外のアカウントを使用することをお勧めします。 管理者以外のアカウントを使用すると、未承認のアプリのインストールを防ぎ、システム設定への不注意による変更を防ぐことができます。 管理者特権を持つアカウントを使用して Web を閲覧したり、メールを確認したりしないでください。

必要に応じて、管理者としてログインしてアプリをインストールするか、管理者特権を必要とする構成変更を行います。

[ユーザー アカウントの作成と管理者特権の付与に関する記事を参照してください](https://support.microsoft.com/Windows/Security/Identity-Signin/manage-user-accounts-in-windows)

### その他の安全に関するヒント

データがマルウェアやその他の脅威から保護されるようにするには、次の手順を実行します。

- バックアップ ファイル。 3-2-1 ルールに従います。 **3 つのコピー**を作成し、少なくとも **2 つの場所**に保存し、少なくとも **1 つのオフライン コピー**で保存します。 [OneDrive](https://onedrive.live.com/about) を使用して、複数のデバイスからファイルにアクセスできる信頼性の高いクラウドベースのコピーを作成し、ランサムウェアによってロックされたファイルなど、破損したファイルや紛失したファイルの回復に役立ちます。
- パブリック Wi-Fi ホットスポット 、特に認証を必要としないホットスポットに接続する場合は注意してください。
- [強力なパスワード](https://support.microsoft.com/accounts-billing/manage/how-to-help-keep-your-microsoft-account-secure)を使用し、多要素認証を有効にします。
- 信頼されていないデバイスを使用して、メール、ソーシャル メディア、および企業アカウントにログオンしないでください。
- 古いアプリのダウンロードや実行は避けてください。 これらのアプリの一部に脆弱性が存在する可能性があります。 また、Office 2003 (.doc、.pps、.xls) の古いファイル形式では、マクロまたは実行が許可されます。 これはセキュリティ リスクである可能性があります。

### ソフトウェア ソリューション

Microsoft は、脅威から保護するのに役立つ包括的なセキュリティ機能を提供します。 次のようにお勧めします。

- [Microsoft の自動更新は](https://support.microsoft.com/Windows/Deployment/Updates-Lifecycle/windows-update-faq) 、最新の保護を取得するためにソフトウェアを最新の状態に保ちます。
- [Microsoft Edge](https://learn.microsoft.com/ja-jp/microsoft-edge/deploy/index) ブラウザーは、悪用キットの実行を防ぐことで、ランサムウェアなどの脅威から保護します。 [Windows Defender SmartScreen を](https://learn.microsoft.com/ja-jp/microsoft-edge/deploy/index)使用すると、Microsoft Edge は悪意のある Web サイトへのアクセスをブロックします。
- [Microsoft Defenderウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)は Windows に組み込まれており、ウイルス、マルウェア、その他の攻撃に対してリアルタイムで保護するのに役立ちます。
- [Microsoft Safety Scanner](https://learn.microsoft.com/ja-jp/defender-endpoint/safety-scanner-download)は、コンピューターから悪意のあるソフトウェアを削除するのに役立ちます。 注: このツールでは、マルウェア対策製品は置き換えられません。
- [Microsoft Defender](https://support.microsoft.com/defender/getting-started-with-microsoft-defender)は、デジタルライフとすべてのデバイスを保護するための簡単な方法です。 追加費用なしで、Microsoft 365 Familyまたは個人用サブスクリプションの一部として含まれます。

#### ゼロ トラストを使用する

企業は、[ゼロ トラストセキュリティ戦略](https://learn.microsoft.com/ja-jp/security/zero-trust/zero-trust-overview)に移行する必要があります。 ゼロ トラストは製品やサービスではなく、次のセキュリティ原則のセットを設計および実装するアプローチです。

- 明確に確認する
- 最小限の特権アクセスを使用する
- 侵害発生を前提とする

#### ビジネス向けソフトウェア ソリューション

- [Microsoft Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview)は、特に中小企業 (最大 300 人) 向けに設計されたセキュリティ ソリューションです。 このエンドポイント セキュリティ ソリューションを使用すると、ランサムウェア、マルウェア、フィッシングなどの脅威から会社のデバイスをより適切に保護できます。
- [すべてのクラウド メールボックスの組み込みのセキュリティ機能は、](https://products.office.com/exchange/exchange-email-security-spam-protection) 緊急時および緊急時のメールへのアクセスを維持しながら、スパムやマルウェアに対するエンタープライズ クラスの信頼性と保護を提供します。
- [Office 365のMicrosoft Defender](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/office-365-advanced-threat-protection-service-description)には、ランサムウェア ダウンローダーを含む何百万ものメールなど、危険なメールをブロックする機械学習機能が含まれています。
- [OneDrive for Business](https://support.office.com/article/restore-a-previous-version-of-a-file-in-onedrive-159cad6d-d76e-4981-88ef-de6e96c93893?ui=en-US&amp;rs=en-US&amp;ad=US)はファイルをバックアップできます。これは、感染が発生した場合にファイルを復元するために使用します。
- [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)は、ランサムウェアの防止に役立つ包括的なエンドポイント保護、検出、応答機能を提供します。 違反が発生した場合、Microsoft Defender for Endpointは疑わしいアクティビティについてセキュリティ運用チームに警告し、自動的に問題の解決を試みます。
- [Windows Hello for Business](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/deploy)は、パスワードをデバイス上の強力な 2 要素認証に置き換えます。 これは、デバイスと生体認証または PIN の使用に関連付けられる新しい種類のユーザー資格情報で構成された認証です。 これにより、ユーザーは Active Directory または Azure Active Directory のアカウントに対して認証を行うことができます。

### マルウェア感染の対処方法

Microsoft Defender for Endpointウイルス対策機能は、感染の可能性を減らし、検出された脅威を自動的に削除するのに役立ちます。

脅威の削除が失敗した場合は、 [マルウェアの検出と削除に関する問題のトラブルシューティング](https://support.microsoft.com/defender/troubleshoot-problems-with-detecting-and-removing-malware)に関する記事を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/rootkits-malware"} -->
## ルートキット - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/rootkits-malware
- Summary: ルートキットは、マルウェアの作成者がコンピュータ上の悪意のあるコードを隠し、マルウェアや望ましくない可能性のあるソフトウェアを削除しにくくするために使用される可能性があります。

マルウェアの作成者は、ルートキットを使用してデバイス上のマルウェアを非表示にし、マルウェアを可能な限り長く保持できるようにします。 ルートキットが検出されなければ、侵入に成功したルートキットは何年にもわたって潜伏し続ける可能性があります。 この間、情報とリソースが盗まれます。

### ルートキットのしくみ

ルートキットは、標準的なオペレーティング システム プロセスをインターセプトして変更します。 ルートキットがデバイスに感染した後、デバイスが自身について報告する情報を信頼することはできません。

実行中のすべてのプログラムを一覧表示するようにデバイスに求められた場合、ルートキットは、知りたくないプログラムを密に削除する可能性があります。 ルートキットは、物事を隠蔽することが本質です。 デバイスで自分と悪意のあるアクティビティの両方を非表示にしたいと考えています。

最新のマルウェア ファミリの多くは、ルートキットを使用して、検出と削除を回避しようとします。

- [Alureon](https://www.microsoft.com/wdsi/threats/malware-encyclopedia-description?Name=Win32%2FAlureon)
- [Cutwail](https://www.microsoft.com/wdsi/threats/malware-encyclopedia-description?Name=Win32%2FCutwail)
- [ダトラヘレ](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=Trojan:Win64/Detrahere) (ザシンロ)
- [Rustock](https://www.microsoft.com/wdsi/threats/malware-encyclopedia-description?Name=Win32%2FRustock)
- [Sinowal](https://www.microsoft.com/wdsi/threats/malware-encyclopedia-description?Name=Win32%2FSinowal)
- [Sirefef](https://www.microsoft.com/wdsi/threats/malware-encyclopedia-description?Name=Win32%2FSirefef)

### ルートキットから身を守る方法

他の種類のマルウェアと同様に、ルートキットを回避する最善の方法は、最初にインストールされないようにすることです。

- オペレーティング システムとアプリに最新の更新プログラムを適用します。
- 不審な Web サイトやメールを警戒できるように従業員を教育します。
- 重要なファイルを定期的にバックアップします。 3-2-1 ルールを使用します。 データの 3 つのバックアップを、2 つの異なるストレージの種類に保持し、少なくとも 1 つのバックアップオフサイトに保持します。

一般的なヒントについては、「 [マルウェア感染の防止](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/prevent-malware-infection)」を参照してください。

#### デバイスにルートキットがあると思ったらどうなりますか?

Microsoft セキュリティ ソフトウェアには、ルートキットを削除するために特別に設計された多くのテクノロジが含まれています。 ルートキットがあると思われる場合は、既知の信頼できる環境で起動するのに役立つ追加のツールが必要な場合があります。

[Microsoft Defenderオフライン](https://support.microsoft.com/Windows/Security/Threat-Malware-Protection/virus-and-threat-protection-in-the-windows-security-app)は、Windows セキュリティ アプリから起動でき、Microsoft の最新のマルウェア対策更新プログラムがあります。 これは、マルウェア感染の可能性があるため、正しく動作しないデバイスで使用するように設計されています。

Windows 10の [System Guard](https://cloudblogs.microsoft.com/microsoftsecure/2017/10/23/hardening-the-system-and-maintaining-integrity-with-windows-defender-system-guard/) は、システムの整合性に影響を与えるルートキットと脅威から保護します。

#### ルートキットを削除できない場合はどうすればよいですか?

問題が解決しない場合は、オペレーティング システムとセキュリティ ソフトウェアを再インストールすることを強くお勧めします。 次に、バックアップからデータを復元します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/supply-chain-malware"} -->
## サプライ チェーン攻撃 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/supply-chain-malware
- Summary: サプライ チェーン攻撃のしくみ、マルウェアを配信する方法、デバイスを保護するためにできることについて説明します

サプライ チェーン攻撃は、ソフトウェア開発者とサプライヤーを対象とする新たな脅威です。 目標は、正当なアプリに感染してマルウェアを配布することで、ソース コードにアクセスしたり、プロセスを構築したり、更新メカニズムを更新したりすることです。

### サプライ チェーン攻撃のしくみ

攻撃者は、セキュリティで保護されていないネットワーク プロトコル、保護されていないサーバー インフラストラクチャ、安全でないコーディングプラクティスを探します。 彼らは侵入し、ソースコードを改変し、ビルドおよび更新プロセスにマルウェアを潜ませます。

ソフトウェアは信頼できるベンダーによって構築およびリリースされるため、これらのアプリと更新プログラムは署名され、認定されます。 ソフトウェア サプライ チェーン攻撃では、ベンダーは、アプリや更新プログラムが一般に公開されたときに悪意のあるコードに感染していることを認識していない可能性があります。 悪意のあるコードは、アプリと同じ信頼とアクセス許可で実行されます。

一部のアプリの人気を考えると、潜在的な被害者の数は重要です。 無料のファイル圧縮アプリが有害で、トップユーティリティアプリである国/地域の顧客に展開されたケースが発生しました。

#### サプライ チェーン攻撃の種類

- 侵害されたソフトウェア構築ツールまたは更新インフラストラクチャ
- 開発会社の ID を使用してコード署名証明書または署名された悪意のあるアプリを盗まれた
- ハードウェアまたはファームウェア コンポーネントに組み込まれた、侵害された専用コード
- デバイス (カメラ、USB、電話など) にプレインストールされたマルウェア

サプライ チェーン攻撃の詳細については、このブログ記事「 [攻撃開始: サプライ チェーン内の侵害されたサプライ チェーンが新しいリスクをもたらす](https://www.microsoft.com/security/blog/2018/07/26/attack-inception-compromised-supply-chain-within-a-supply-chain-poses-new-risks/)」を参照してください。

### サプライ チェーン攻撃から保護する方法

- 承認されたアプリのみを実行できるように、強力なコード整合性ポリシーをデプロイします。
- 疑わしいアクティビティを自動的に検出して修復できるエンドポイント検出と応答ソリューションを使用します。

#### ソフトウェア ベンダーと開発者向け

- 高度にセキュリティで保護されたビルドと更新インフラストラクチャを維持します。

    - OS とソフトウェアのセキュリティ パッチを直ちに適用します。
    - 必須の整合性制御を実装して、信頼できるツールのみを確実に実行します。
    - 管理者に多要素認証を要求する。
- ソフトウェア開発ライフサイクルの一部として、セキュリティで保護されたソフトウェア アップデーターを構築します。

    - 更新チャネルに TLS を要求し、証明書のピン留めを実装します。
    - 構成ファイル、スクリプト、XML ファイル、パッケージなど、すべての署名を行います。
    - デジタル署名を確認し、ソフトウェア アップデーターが汎用の入力とコマンドを受け入れないようにします。
- サプライ チェーン攻撃のインシデント対応プロセスを開発する。

    - サプライチェーンインシデントを開示し、正確かつタイムリーな情報を顧客に通知する

システムとデバイスの保護に関する一般的なヒントについては、「 [マルウェア感染の防止](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/prevent-malware-infection)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/support-scams"} -->
## テクニカル サポート詐欺 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/support-scams
- Summary: Microsoft セキュリティ ソフトウェアは、マルウェアやウイルスをスキャンすると主張し、偽の検出と警告を表示する技術サポート詐欺からユーザーを保護できます。

技術サポート詐欺は、詐欺師が不要なテクニカル サポート サービスの支払いにユーザーをだますために恐怖の戦術を使用する業界全体の問題です。 これらのサービスは、おそらく、デバイス、プラットフォーム、またはソフトウェアの問題を解決します。

### テクニカル サポート詐欺のしくみ

詐欺師は、電話で直接電話をかけ、ソフトウェア会社の代表者のふりをすることがあります。 信頼できる会社の正当なサポート電話番号を表示するように、発信者 ID を偽装する場合もあります。 その後、デバイスへのリモート アクセスを許可するアプリケーションのインストールを求めることができます。 攻撃者がリモート アクセスを使用する場合、これらの経験豊富なアクターは、通常のシステム出力を問題の兆候として誤って表示する可能性があります。

詐欺師は、訪問した Web サイトに偽のエラー メッセージを表示し、サポート番号を表示し、電話をかけることで、連絡先を開始する可能性もあります。 また、ブラウザーを全画面表示にして消えないポップアップメッセージを表示し、事実上ブラウザーをロックすることもあります。 これらの偽のエラー メッセージは、示されたテクニカル サポート ホットラインを呼び出すためにあなたを欺くために目指しています。 Microsoft のエラー メッセージと警告メッセージに電話番号は含まれていません。

詐欺師と関わるとき、彼らはあなたの「問題」のための偽の解決策を提供し、主張されたサポートサービスへの1回限りの料金またはサブスクリプションの形で支払いを求めることができます。

**詳細については、既知の [テクニカル サポート詐欺番号と一般的な Web 詐欺に関するページを](https://support.microsoft.com/Office/protect-yourself-from-tech-support-scams)参照してください。**

### テクニカル サポート詐欺から保護する方法

[マルウェア感染を防ぐ](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/prevent-malware-infection)方法に関する一般的なヒントを共有して実装します。

また、次の点に留意することも重要です。

- Microsoft は、個人情報や財務情報を要求したり、コンピューターを修正したりするために、未承諾のメール メッセージを送信したり、一方的な電話をかけったりすることはありません。
- Microsoft との通信は、ユーザーが開始する必要があります。
- ポップアップで番号を呼び出さないでください。 Microsoft のエラー メッセージと警告メッセージに電話番号は含まれていません。
- 公式ベンダーの Web サイトまたは Microsoft Store からのみソフトウェアをダウンロードします。 サードパーティのサイトからソフトウェアをダウンロードすることに注意してください, それらのいくつかは、詐欺マルウェアやその他の脅威をサポートバンドルするために著者の知識なしで変更されている可能性があります.
- インターネットを閲覧するときは [、Microsoft Edge](https://www.microsoft.com/windows/microsoft-edge) を使用します。 Windows Defender SmartScreen (インターネット エクスプローラーでも使用される) を使用して、既知のサポート詐欺サイトをブロックします。 さらに、Microsoft Edge では、これらのサイトで使用されるポップアップ ダイアログ ループを停止できます。
- [Windows 10でMicrosoft Defenderウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)を有効にします。 既知のサポート詐欺マルウェアを検出して削除します。

### テクニカル サポート担当者に情報が提供された場合の対応

- 詐欺師がインストールを求めたアプリケーションをアンインストールします。 デバイスを出荷時の状態にリセットすることを検討してください。
- Microsoft Defenderウイルス対策でフル スキャンを実行して、マルウェアを削除します。 利用可能になったらすぐにすべてのセキュリティ更新プログラムを適用します。
- パスワードを変更します。
- 異常なサインイン アクティビティを監視します。 Windows ファイアウォールを使用して、通常はアクセスしないサービスへのトラフィックをブロックします。
- 支払いを行った場合は、銀行やその他の金融機関にお問い合わせください。

#### テクニカル サポート詐欺の報告

Microsoft または他の技術系企業の者だと名乗っている場合でも、テクニカル サポート詐欺を報告して、Microsoft による詐欺行為の阻止にご協力ください。

**www.microsoft.com/reportascam**

また、フィッシング Web サイトと思われる **安全でない Web サイト** を報告したり、悪意のあるコンテンツを Microsoft に直接含めたりするには、[ [安全でないサイトの報告\] フォーム](https://www.microsoft.com/wdsi/support/report-unsafe-site) に入力するか、組み込みの Web ブラウザー機能を使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/trojans-malware"} -->
## トロイの木馬マルウェア - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/trojans-malware
- Summary: トロイの木馬は、デバイスに感染する可能性のある脅威の一種です。 この記事では、トロイの木馬のしくみと、トロイの木馬を削除する方法について説明します。

トロイの木馬は、ウイルスとは異なり、独自に拡散できない一般的な種類のマルウェアです。 これは、手動でダウンロードする必要があるか、別のマルウェアがダウンロードしてインストールする必要があることを意味します。

トロイの木馬は、多くの場合、実際の正当なアプリと同じファイル名を使用します。 正当なアプリだと思ってトロイの木馬を誤ってダウンロードするのは簡単です。

### トロイの木馬のしくみ

トロイの木馬にはさまざまな種類がありますが、一般的に次のタスクを実行します。

- ウイルスやワームなどの他のマルウェアをダウンロードしてインストール [します](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/worms-malware)。
- 感染したデバイスを使用して、不正使用を選択します。
- アクセスしたキーストロークと Web サイトを記録します。
- 感染したデバイスに関する情報を、パスワード、Web サイトのサインインの詳細、閲覧履歴など、悪意のあるハッカーに送信します。
- 感染したデバイスを悪意のあるハッカーに制御します。

### トロイの木馬から保護する方法

次の無料の Microsoft ソフトウェアを使用して検出して削除します。

- Windows 10 と 11 用の Microsoft Defender [ウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)。
- [Microsoft セーフティ スキャナー](https://learn.microsoft.com/ja-jp/defender-endpoint/safety-scanner-download)

一般的なヒントについては、「 [マルウェア感染の防止](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/prevent-malware-infection)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/understanding-malware"} -->
## マルウェア & 他の脅威について - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/understanding-malware
- Summary: 最も一般的なウイルス、マルウェア、およびその他の脅威について説明します。 彼らはシステムに感染する方法を理解します, 彼らはどのように動作します, そして、それらを防ぐと、それらを削除する方法.

マルウェアは、デバイスの通常の使用に損害を与え、中断させる可能性がある悪意のあるアプリケーションとコードの記述に対して使われる用語です。 マルウェアは、不正アクセスの許可、システム リソースの使用、パスワードの盗用、コンピューターからのロックアウト、身代金の要求などを行うことができます。

マルウェアを配布するサイバー犯罪者は、多くの場合、お金によって動機付けられ、感染したコンピューターを使用して攻撃を開始したり、銀行の資格情報を取得したり、販売できる情報を収集したり、コンピューティング リソースへのアクセスを販売したり、被害者からの支払いを強要したりします。

犯罪者が攻撃によってより高度になるにつれて、Microsoft は支援を受けています。 Windows 10は、まだ最も安全なバージョンの Windows であり、自宅、職場、外出先のどちらでも保護するのに役立つ多くの機能が含まれています。 [Microsoft Defender for Endpoint](https://www.microsoft.com/microsoft-365/windows/microsoft-defender-atp)を使用すると、企業は次世代の保護やその他のセキュリティ機能を使用して保護を維持できます。

一般的なヒントについては、「[マルウェア感染の防止](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/prevent-malware-infection)」トピックをチェックしてください。

マルウェアには、次のような多くの種類があります。

- [コイン マイナー](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/coinminer-malware)
- [エクスプロイトとエクスプロイト キット](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/exploits-malware)
- [マクロ マルウェア](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/macro-malware)
- [フィッシング](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/phishing)
- [ランサムウェア](https://learn.microsoft.com/ja-jp/security/compass/human-operated-ransomware)
- [ルートキット](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/rootkits-malware)
- [サプライ チェーン攻撃](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/supply-chain-malware)
- [テクニカル サポート詐欺](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/support-scams)
- [トロイの木馬](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/trojans-malware)
- [望ましくないソフトウェア](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/unwanted-software)
- [ワーム](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/worms-malware)

### その他のリソースと情報

- 最新のマルウェアのニュースや調査に追いついておく。 [Microsoft のセキュリティ ブログを](https://www.microsoft.com/security/blog/product/microsoft-defender/)確認し、[Twitter](https://twitter.com/wdsecurity) で最新のニュース、発見、保護についてフォローしてください。
- [Windows セキュリティ](https://learn.microsoft.com/ja-jp/security)の詳細については、こちらをご覧ください。
- [Microsoft 365 E5全体に脅威保護機能をデプロイ](https://learn.microsoft.com/ja-jp/microsoft-365/solutions/deploy-threat-protection)する方法について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/unwanted-software"} -->
## 望ましくないソフトウェア - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/unwanted-software
- Summary: 不要なソフトウェアが、同意なしに既定の設定を変更する方法と、自分を保護するためにできることについて説明します。

望ましくないソフトウェアは、お客様の同意や制御なしに Windows エクスペリエンスを変更するプログラムです。 これは、変更された閲覧エクスペリエンス、ダウンロードとインストールの制御の欠如、誤解を招くメッセージ、Windows 設定への未承認の変更の形を取る可能性があります。

### 不要なソフトウェアのしくみ

不要なソフトウェアは、ユーザーがインターネットからアプリケーションを検索してダウンロードするときに導入できます。 一部のアプリケーションはソフトウェア バンドルです。これは、他のアプリケーションでパックされていることを意味します。 その結果、元のアプリケーションのダウンロード時に他のプログラムが誤ってインストールされる可能性があります。

望ましくないソフトウェアの兆候を次に示します。

- インストールしなかったプログラムがあり、アンインストールが困難な場合があります
- ブラウザーの機能または設定が変更され、表示または変更することはできません
- デバイスの正常性やファイルやプログラムに関する過剰なメッセージがある
- 簡単に閉じることができない広告がある

一部のインジケーターは、中断が少ないが、依然として望ましくないため、認識が困難です。 たとえば、望ましくないソフトウェアは、Web ページを変更して特定の広告を表示したり、閲覧アクティビティを監視したり、ブラウザーの制御を削除したりできます。

### 望ましくないソフトウェアから保護する方法

望ましくないソフトウェアの感染を防ぐには、公式の Web サイトまたは Microsoft Store からのみソフトウェアをダウンロードします。 サード パーティのサイトからソフトウェアをダウンロードすることに注意してください。

インターネットを閲覧するときは [、Microsoft Edge](https://learn.microsoft.com/ja-jp/microsoft-edge/deploy/index) を使用します。 Microsoft Edge には、ブラウザーの設定を変更できるブラウザー修飾子を効果的にブロックする追加の保護が含まれています。 Microsoft Edge では、[Windows Defender SmartScreen](https://learn.microsoft.com/ja-jp/microsoft-edge/deploy/index) (インターネット エクスプローラーでも使用される) を使用して、不要なソフトウェアをホストする既知の Web サイトもブロックします。

Windows 10 および 11 でMicrosoft Defender[ウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)を有効にします。 脅威に対するリアルタイム保護を提供し、既知の不要なソフトウェアを検出して削除します。

一般的なヒントについては、「 [マルウェア感染の防止](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/prevent-malware-infection)」を参照してください。

#### デバイスが感染した場合はどうすればよいですか?

不要なソフトウェアがあると思われる場合は、 [分析のためにファイルを送信](https://www.microsoft.com/wdsi/filesubmission)できます。

不要なソフトウェアによってはアンインストール エントリが追加されるため、 **設定を使用して削除**できます。

1. [スタート] ボタンを選択します
2. **設定 &gt; アプリ &gt; アプリと機能** に移動します。
3. アンインストールするアプリを選択し、[アンインストール] を選択 **します**。

最近不要なソフトウェア感染の症状が発生した場合は、インストール日でアプリを並べ替えてから、インストールしなかった最新のアプリをアンインストールすることを検討してください。

また、インターネット エクスプローラー、Firefox、Chrome など、ブラウザーのブラウザー **アドオンを削除**する必要がある場合もあります。

脅威の削除が失敗した場合は、 [マルウェアの検出と削除に関する問題のトラブルシューティング](https://support.microsoft.com/defender/troubleshoot-problems-with-detecting-and-removing-malware)に関する記事を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/malware/worms-malware"} -->
## ワーム - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/malware/worms-malware
- Summary: ワームが他のコンピューターまたはネットワークにレプリケートおよび拡散する方法について説明します。 最も人気のあるワームと、それらを停止するために実行できる手順について説明します。

ワームは、セキュリティの脆弱性を悪用して、それ自体をコピーし、多くの場合、ネットワークを介して広がるマルウェアの一種です。 電子メールの添付ファイル、テキスト メッセージ、ファイル共有プログラム、ソーシャル ネットワーク サイト、ネットワーク共有、リムーバブル ドライブ、ソフトウェアの脆弱性を通じて広がる可能性があります。

### ワームのしくみ

ワームは、マルウェアの大きなカテゴリを表します。 異なるワームは、デバイスに感染するために異なる方法を使用します。 バリアントによっては、機密情報の盗み取り、セキュリティ設定の変更、悪意のあるハッカーへの情報の送信、ユーザーによるファイルへのアクセスの停止、その他の悪意のあるアクティビティを行うことができます。

Jenxcus (Dunihi とも呼ばれます)、Gamarue (Androm とも呼ばれます)、Bondat は、Microsoft ソフトウェアを実行しているユーザーに感染するマルウェアの一覧の一番上に一貫して残っています。 これらのワームはいくつかの共通点を共有していますが、彼らはまた、異なる特性を持っていることに注意することは興味深いです。

- **Jenxcus** には、リムーバブル ドライブに感染するだけでなく、サーバーに接続するバックドアとしても機能する機能があります。 この脅威は通常、ドライブバイ ダウンロード攻撃からデバイスに侵入します。つまり、ユーザーが侵害された Web ページにアクセスしたときにインストールされます。
- **Gamarue** は通常、スパム キャンペーン、悪用、ダウンローダー、ソーシャル ネットワーク サイト、リムーバブル ドライブを介して到着します。 Gamarue がデバイスに感染すると、他のマルウェアの配布チャネルになります。 情報盗み、スパム、クリッカー、ダウンローダー、不正など、他のマルウェアを配布しているのを見てきました。
- **Bondat** は通常、架空の Nullsoft Scriptable Install System (NSIS)、Java インストーラー、リムーバブル ドライブを介して到着します。 Bondat がシステムに感染すると、デバイス名、グローバル一意識別子 (GUID)、OS ビルドなどのマシンに関する情報が収集されます。 その後、その情報をリモート サーバーに送信します。

Bondat と Gamarue の両方に、検出を回避するために自分自身を隠す賢い方法があります。 実行内容を非表示にすることで、セキュリティ ソフトウェアによる検出を回避しようとします。

- [**WannaCrypt**](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=Ransom%3AWin32%2FWannaCrypt)はここでもメンションに値します。 多くの場合、可能性があるために広がる古いワームとは異なり、最新のワームはペイロード (ランサムウェアなど) をドロップするように広がることが多いです。

この画像は、ワームが共有 USB ドライブを介してすばやく広がる方法を示しています。

[Image: ワームの例。]

#### *共有 USB ドライブからのウォーム 拡散の図*

### ワームから保護する方法

[Windows 10でMicrosoft Defenderウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)を有効にします。 脅威に対するリアルタイム保護を提供し、既知の不要なソフトウェアを検出して削除します。

脅威の削除が失敗した場合は、 [マルウェアの検出と削除に関する問題のトラブルシューティング](https://www.microsoft.com/wdsi/help/troubleshooting-infection)に関する記事を参照してください。

一般的なヒントについては、「 [マルウェア感染の防止](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/prevent-malware-infection)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-auto-investigation"} -->
## 自動調査後の修復アクションを確認する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-auto-investigation
- Summary: 自動調査の後、修復アクションを確認して承認 (または拒否) します。

この記事では、Microsoft Defender for Endpointでの自動調査に起因する修復アクションを確認、承認、または拒否する方法について説明します。 組織の自動化設定に応じて、一部の修復アクションは自動的に実行されますが、承認が必要な修復アクションもあります。

### 修復アクション

[自動調査](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)が実行されると、調査対象の証拠ごとに判定が生成されます。 判定は、*悪意のある*、*疑わしい*、または*脅威なし*のいずれかです。

修復アクションが自動的に行われるか、組織のセキュリティ運用チームによる承認が必要かは、脅威の種類、結果の判定、組織の [デバイス グループ](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups) の構成方法によって異なります。

注:

デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。

いくつかの例を示します。

- **例 1**: Fabrikam のデバイス グループは [**完全 - 脅威を自動的に修復する**] (推奨設定) に設定されています。 この設定では、自動調査の後に悪意があると見なされるアーティファクトに対して修復アクションが自動的に実行されます (完了した アクションの確認を参照)。
- **例 2**: Contoso のデバイスは、[**準 - あらゆる修復に承認が必要**] に設定されているデバイス グループに含まれています。 この設定では、Contoso のセキュリティ運用チームは、自動調査の後にすべての修復アクションを確認して承認する必要があります (保留中の アクションの確認を参照)。
- **例 3**: Tailspin Toys では、デバイス グループが [**自動対応なし**] に設定されています (推奨されません)。 この設定では、自動調査は行われません。 修復アクションが実行されたり保留中になったり、デバイスの [[アクション センター](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center)] にアクションが記録されることはありません (「[デバイス グループの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups#manage-device-groups)」を参照してください)。

自動的に実行される場合も、承認時に行われた場合でも、自動調査と修復によって、1 つ以上の修復アクションが発生する可能性があります。

- ファイルを隔離する
- レジストリ キーの削除
- プロセスの強制終了
- サービスの停止
- ドライバーの無効化
- スケジュールされたタスクの削除

### 保留中のアクションを確認する

アクション センターで保留中の修復アクションを確認するには、次の手順を実行します。

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動し、サインインします。
2. ナビゲーション ウィンドウで、[**アクション センター**] を選択します。
3. [**保留中**] タブの項目を確認します。
4. 対応するフライアウト ペインを開くには、アクションを選択します。
5. ポップアップ ウィンドウで情報を確認し、次のいずれかの手順を実行します:

    - [**調査ページを開く**] を選択して、調査に関する詳細情報を表示します。
    - [**承認する**] を選択して、保留中のアクションを開始します。
    - [**拒否する**] を選択して、保留中のアクションが実行されないようにします。
    - [**追求する**] を選択して [[高度な追求](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)] に移動します。

#### 修復アクションの承認または拒否

修復状態が**承認待ち**のインシデントの場合は、インシデント内から修復アクションを承認または拒否することもできます。

1. ナビゲーション ペインで、**Incidents & alerts**&gt;**Incidents** に移動します。
2. 自動調査の状態で**保留中のアクション**を指定して絞り込みます（任意）。
3. インシデント名を選択してサマリー ページを開きます。
4. [**証拠と応答**] タブを選択します。
5. リストから項目を選択して、ポップアップ ウィンドウを開きます。
6. 情報を確認し、次のいずれかの手順を実行します:
    - 保留中のアクションを開始するには、[保留中のアクションの承認] オプションを選択します。
    - 保留中のアクションが実行されないようにするには、[保留中のアクションを拒否する] オプションを選択します。

[Image: Microsoft Defender ポータルのインシデントの [証拠と応答] 管理ウィンドウの [承認]\[拒否] オプション]

### 完了した処理を確認する

完了した修復アクションを確認するには、次の手順に従います。

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動し、サインインします。
2. ナビゲーション ウィンドウで、[**アクション センター**] を選択します。
3. [**履歴**] タブの項目を確認します。
4. 項目を選択すると、その修復アクションの詳細が表示されます。

### 完了したアクションを元に戻す

デバイスまたはファイルが脅威ではないと判断した場合は、それらのアクションが自動的に実行されたか手動で実行されたかに関係なく、実行された修復アクションを元に戻すことができます。 [アクション センター] の [**履歴**] タブでは、次のいずれかの操作を元に戻すことができます。

| アクションの発生元 | サポートされているアクション |
| --- | --- |
| - 自動調査<br>- 手動対応アクション (以下の注を参照)<br>- Microsoft Defender ウイルス対策 | - ドライバーの無効化<br>- デバイスの分離<br>- ファイルを隔離する<br>- レジストリ キーの削除<br>- スケジュールされたタスクの削除<br>- コードの実行制限<br>- サービスの停止 |

注:

[Defender for Endpoint Plan 1](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-plan-1) と [Microsoft Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview) には、次の手動対応アクションのみが含まれます:

- ウイルス対策スキャンの実行
- デバイスの分離
- ファイルを停止して隔離する
- ファイルのブロックまたは許可するインジケーターの追加

#### 複数のアクションを一度に元に戻す

複数の修復アクションを一度に元に戻すには、次の手順に従います。

1. [アクション センター](https://security.microsoft.com/action-center)に移動し、サインインします。
2. **[履歴]** タブで、元に戻す処理を選択します。 必ず、同じアクションの種類を持つ項目を選択してください。 ポップアップ ウィンドウが開きます。
3. ポップアップ ウィンドウで **[元に戻す]** を選択します。

#### 複数のデバイスで検疫からファイルを削除するには

検疫済みファイルを複数のデバイスから一度に削除するには、次の手順に従います。

1. [アクション センター](https://security.microsoft.com/action-center)に移動し、サインインします。
2. [**履歴**] タブで、アクションの種類が [**検疫ファイル**] のファイルを選択します。
3. ポップアップ ウィンドウで、[**このファイルの X 個のインスタンスに適用]** を選択し、[**元に戻す**] を選択します。

### オートメーション レベル、自動調査の結果、結果のアクション

自動化レベルでは、修復アクションが自動的に実行されるか、承認が必要かを制御します。 セキュリティ運用チームは、調査結果に基づいて追加の手順を実行する必要がある場合があります。 次の表に、各オートメーション レベル、その結果、および実行する操作を示します。

| デバイス グループの設定 | 自動調査の結果 | 対処方法 |
| --- | --- | --- |
| **フル - 脅威を自動的に修復**(推奨) | 証拠の一部について、*悪意あり*という判定に達しました。 <br> 適切な修復アクションが自動的に実行されます | 完了した処理を確認する |
| [**準 - すべての修復に承認が必要**] | 証拠の一部について *悪意あり*または*疑わしい*の判定に達しました。 <br> 修復アクションが続行承認待ちです。 | 保留中のアクションを承認 (または拒否) する |
| [**準 - コア フォルダーの修復に承認が必要**] | 証拠の一部について、*悪意あり*という判定に達しました。 <br> アーティファクトがファイルまたは実行可能ファイルであり、Windows フォルダーや Program files フォルダーなどのオペレーティング システム ディレクトリにある場合、修復アクションは承認待ちになります。 <br><br> 成果物がオペレーティング システム ディレクトリに存在しない場合は、修復アクションが自動的に実行されます。 | 1. 保留中のアクションを承認 (または拒否) する<br>2. 完了した処理を確認する |
| [**準 - コア フォルダーの修復に承認が必要**] | 証拠の一部について*疑わしい*という判定に達しました。 <br> 推奨される修復アクションが承認待ちです。 | 保留中のアクションを承認 (または拒否) する |
| **半自動 - 一時フォルダー以外のフォルダーの修復処理には承認を要求** | 証拠の一部について、*悪意あり*という判定に達しました。 <br> 成果物が、ユーザーのダウンロード フォルダーや一時フォルダーなど、一時フォルダーにないファイルまたは実行可能ファイルである場合、修復アクションは承認待ちです。 <br><br> アーティファクトが一時フォルダー内にあるファイルまたは実行可能ファイル*である*場合、修復アクションが自動的に実行されます。 | 1. 保留中のアクションを承認 (または拒否) する<br>2. 完了した処理を確認する |
| **半自動 - 一時フォルダー以外のフォルダーの修復処理には承認を要求** | 証拠の一部について*疑わしい*という判定に達しました。 <br> 推奨される修復アクションが承認待ちです。 | 保留中のアクションを承認 (または拒否) する |
| **完全**または**準**のいずれかのオートメーション レベル | 証拠の一部について、*脅威が見つからない*という判定に達しました。 <br> 修復アクションは実行されず、承認待ちのアクションもありません。 | [自動調査の詳細と結果を表示する](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center) |
| **自動対応なし** (推奨されません) | 自動調査は実行されないため、判定に達せず、修復アクションが実行されたり、承認待ちになったりすることはありません。 | [**完全**オートメーションまたは**準**オートメーションを使用するようにデバイス グループを設定または 変更することを検討してください](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups) |

すべての判定は [[アクション センター](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center#the-unified-action-center)] で追跡されます。

注:

[Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview) では、自動調査と修復の機能は既定で **フル - 脅威を自動的に修復する** を使用するよう設定されています。 これらの機能は、既定ですべてのデバイスに適用されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-automation-file-uploads"} -->
## 自動化ファイルのアップロードを管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-automation-file-uploads
- Summary: コンテンツ分析を有効にし、ファイルと電子メールの添付ファイル拡張機能を指定して、Microsoft Defender for Endpointの自動調査中にクラウド検査用に自動的にアップロードします。

コンテンツ分析機能を有効にして、特定のファイルと電子メールの添付ファイルをクラウドに自動的にアップロードして、自動調査の追加検査を行うことができます。

Microsoftでは、クラウドベースのファイル検査メカニズムを使用して、ファイルを検査および分析します。

ファイル拡張子の名前と電子メールの添付ファイル拡張子の名前を指定して、ファイルと電子メールの添付ファイルを識別します。

たとえば、ファイルまたは添付ファイルの拡張子名として *exe* と *bat* を追加すると、自動調査中に追加の検査のために、それらの拡張子を持つすべてのファイルまたは添付ファイルが自動的にクラウドに送信されます。

注:

Microsoft は、送信されたファイルを 6 か月間安全に保存します。 Filesは、6 か月後にすぐに削除されます。

### ファイル拡張子名と添付ファイル拡張子の名前を追加する

自動調査のためにファイル拡張子名と添付ファイル拡張子名を追加するには、次の手順に従います。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

1. セキュリティ管理者または グローバル管理者 ロールが割り当てられているアカウントを使用して、Microsoft Defender [ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077139)にサインインします。
2. ナビゲーション ペインで、**Settings**&gt;**Endpoints**&gt;**Rules**&gt;**Automation uploads** を選択します。
3. **コンテンツ分析**をオンと**オフ**の間**で**切り替えます。
4. 次の拡張機能名と個別の拡張名をコンマで構成します。

    - **ファイル拡張子の名前** - 電子メールの添付ファイルを除く疑わしいファイルは、追加の検査のために送信されます

注:

既定では、複数の拡張機能名が自動的に入力されます。 そのうちの 1 つは ***二重引用符 (")*** です。これには、ファイル拡張子がまったくないファイルが含まれます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-device-scope-relevance"} -->
## Microsoft Defender for Endpointでデバイスのスコープと関連性を管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-device-scope-relevance
- Summary: 自動一時的なタグ付けと手動のデバイス除外を使用して、セキュリティ操作に関連するデバイスを制御します。

ネットワーク内で検出されたすべてのデバイスに、同じレベルのセキュリティ注意が必要なわけではありません。 一部のデバイスはネットワーク (ゲスト、テスト デバイス) に短時間表示されますが、他のデバイスは脆弱性管理 (分離されたラボ、使用停止されたシステム) の範囲外です。 この記事では、一時的なデバイスのタグ付けとデバイスの除外を使用して、脆弱性管理の対象となるデバイスを管理する方法について説明します。 これらのツールを使用してデバイススコープを管理することで、セキュリティ チームは関連するデバイスに集中し、正確な露出とセキュリティ スコアを確保し、真の運用環境を反映したよりクリーンなレポートを生成できます。

### タグまたは除外を使用する

Defender for Endpoint には、デバイスの関連性を管理するための 2 つの補完的なメカニズムが用意されています。 次の表を使用して、状況に合ったアプローチを決定します。

| 状況 | 方法 | メカニズム | 影響 |
| --- | --- | --- | --- |
| デバイスが頻繁に表示および非表示になる (ゲスト、テスト VM、有効期間の短いコンテナー) | **一時的なデバイスのタグ付け** (自動) | 内部アルゴリズムは、デバイスと一致する断続的なネットワーク パターンとタグを検出します。 サーバー、ネットワーク デバイス、プリンター、産業用およびスマートファシリティ デバイスには、一時的なタグは付けされません。 | 一時的なデバイスは既定のインベントリ ビューから除外されますが、フィルターを変更しても表示されたままです。 露出スコア、セキュリティ スコア、脆弱性レポート、高度なハンティングには、引き続きこれらのデバイスが含まれます。 |
| 永続的なラボまたはサンドボックス環境 | **デバイスの除外** (手動) | 文書化された正当な理由により、デバイスを個別に、または一括で除外します。 | 除外されたデバイスは脆弱性管理ページやレポートには表示されません。また、露出やセキュリティスコアには影響しません。 これらはデバイス インベントリに残りますが、除外としてマークされます。 |
| 使用停止のスケジュールされたデバイス | **デバイスの除外** (手動) | 正当な理由を指定して除外し、予定されている退職日に関するメモを付けます。 | 除外されたデバイスは脆弱性管理ページやレポートには表示されません。また、露出やセキュリティスコアには影響しません。 履歴レコードはインベントリに残ります。 |
| 再イメージ化後の重複エントリ | **デバイスの除外** (手動) | "重複するデバイス" の正当な理由がある古いエントリを除外します。アクティブなデバイスをスコープ内に保持します。 | インベントリをクリーンアップし、正確なデバイス数を確保します。 |
| 長期間オフラインのデバイス | 既に一時的なタグが付けられているかどうかを確認します。そうでない場合は、除外を検討してください | 一時的なタグ付けでは、このシナリオが既に処理されている可能性があります。 デバイスが返されない場合にのみ、手動で除外します。 | 選択したアプローチによって異なります。 |
| 一時的に無視するアクティブなデバイス | **デバイス フィルターまたはカスタム タグ** | インベントリ フィルターを使用するか [、デバイス タグを作成および管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags) して、対象となるビューを作成します。 | 完全な可視性が維持されます。 死角を作成するアクティブなデバイスを除外しないでください。 |
| 別のチームによって管理されるデバイス | **デバイス フィルターまたはカスタム タグ** | デバイス タグとフィルターを使用して、チームごとのビューのスコープを設定します。 | organization全体で完全な可視性が維持されます。 |

重要

一時的なタグ付けされたデバイスと除外されたデバイスを定期的に確認します。 デバイスを除外する場合は、常に意味のあるメモを追加します。 ネットワークに接続されたアクティブなデバイスを除外しないでください。除外は脆弱性管理の可視性にのみ影響し、実際のリスクには影響しません。

### 一時的なデバイスの表示と管理

一時的なデバイスのタグ付けは自動であり、無効にすることはできません。 フィルターを使用して可視性を制御します。

#### インベントリ内の一時的なデバイスを表示する

デバイス インベントリの一時的なデバイスを表示するには、次の手順に従います。

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、[**Assets**&gt;**Devices]** に移動します。
2. **フィルター** のアイコンを選択します。
3. [ **一時的なデバイス** ] フィルターで、[ **はい** ] を選択して一時的なデバイスのみを表示するか、[ **いいえ** ] を選択して一覧から除外します。

[ **一時的なデバイス** ] 列をインベントリ ビューに追加して、一時的な状態を他のデバイスの詳細と共に表示することもできます。

#### 一時的なタグ付けのしくみ

エンドポイントのDefenderでの一時的なタグ付けの動作を次の点で説明します。

- **自動検出**: 内部アルゴリズムは、ネットワークの外観パターンに基づいて一時的なデバイスを識別します。
- **除外されるデバイスの種類**: サーバー、ネットワーク デバイス、プリンター、産業用デバイス、監視機器、スマートファシリティ デバイス、スマート アプライアンスは、一時的なタグ付けされることはありません。
- **既定のフィルター処理**: 一時的なデバイスは、既定でデバイス インベントリから除外されます。
- **手動によるオーバーライドなし**: デバイスに一時的なタグを手動でタグ付けしたり、タグを解除したりすることはできません。 フィルター設定を調整して可視性を制御します。

### デバイスを除外する

デバイスの除外を使用すると、脆弱性管理の可視性から特定のデバイスを手動で削除できます。 除外されたデバイスはデバイス インベントリ (除外済みとしてマーク) に残りますが、脆弱性管理ページやレポートには表示されません。また、露出やセキュリティスコアには影響しません。

警告

除外されたデバイスはネットワークに接続されたままであり、セキュリティ 上のリスクが引き続き発生する可能性があります。 デバイスの除外は脆弱性管理の可視性にのみ影響します。攻撃を防いだり、実際のリスクを軽減したりすることはありません。 アクティブなデバイスを除外しようとすると、Defender for Endpoint に警告が表示され、確認を求められます。

#### 1 つのデバイスを除外する

脆弱性管理の可視性から 1 つのデバイスを除外するには、次の手順に従います。

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、[**Assets**&gt;**Devices]** に移動します。
2. 除外するデバイスを選択します。
3. デバイスのポップアップまたはデバイス ページで、[除外] を選択 **します**。
4. 正当な理由を選択します。
    - 非アクティブなデバイス
    - デバイスを複製
    - デバイスが存在しない
    - 対象外
    - その他
5. 除外の理由を説明するメモを入力します。
6. [ **デバイスの除外] を選択します**。

[Image: 理由オプションを含む [デバイスの除外] ダイアログのスクリーンショット。]

#### 複数のデバイスを除外する

注:

脆弱性管理ビューとデータからデバイスが完全に除外されるまでに最大 10 時間かかることがあります。

複数のデバイスを一度に除外するには、次の手順を実行します。

1. [ **デバイス インベントリ**] で、チェックボックスを使用して複数のデバイスを選択します。
2. アクション バーから [除外] を選択 **します**。
3. 正当な理由を選択し、メモを追加します。
4. [ **デバイスの除外] を選択します**。

除外状態が混在するデバイスを選択すると、既に除外されている数がダイアログに表示されます。 デバイスを除外し直すことができますが、新しい理由によって以前の値がオーバーライドされます。

[Image: 複数の選択したデバイスを示す一括デバイス除外のスクリーンショット。]

#### 除外されたデバイスの表示と管理

インベントリ内の除外されたデバイスを表示するには、次の手順に従います。

1. **[デバイス インベントリ**] で、[**フィルター**] アイコンを選択します。
2. **[除外状態**] フィルターを使用して、次の情報を表示します。
    - **除外されない**: 通常のデバイス
    - **除外**: 脆弱性管理から削除されたデバイス

[ **除外状態** ] 列をインベントリ ビューに追加することもできます。

#### デバイスの除外を停止する

注:

デバイスの除外を停止すると、脆弱性管理ページ、レポート、高度なハンティングに脆弱性データが再び表示されます。 変更が有効になるまでに最大 8 時間かかることがあります。

デバイスをアクティブな脆弱性管理に復元するには:

1. [ **デバイス インベントリ] で**、除外されたデバイスを選択します。
2. デバイスのフライアウトで、**[除外の詳細]** を選択します。
3. [ **除外の停止] を選択します**。

[Image: 除外を停止するオプションを含む除外の詳細を示すスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-event-based-updates-microsoft-defender-antivirus"} -->
## 特定のイベントの後Microsoft Defenderウイルス対策更新プログラムを適用する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-event-based-updates-microsoft-defender-antivirus
- Summary: ウイルス対策Microsoft Defender起動後またはクラウド配信の検出レポートを受信した後にセキュリティ インテリジェンス更新プログラムを適用する方法を管理します。

Microsoft Defenderウイルス対策を使用すると、特定のイベントの後に更新プログラムが発生するかどうかを制御できます。 たとえば、起動時またはクラウド保護サービスからレポートを受信した後に更新をトリガーできます。 この記事では、グループ ポリシー、PowerShell、WMI、Microsoft Intune、Microsoft Configuration Managerを使用してイベント ベースの保護更新プログラムを構成する方法について説明します。

>
> Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

### 前提条件

イベント ベースの強制更新を構成する前に、環境が次の要件を満たしていることを確認します。

#### サポートされるオペレーティング システム

次のオペレーティング システムがサポートされています。

- Windows

### スキャンを実行する前に保護の更新プログラムを確認する

Microsoft Defender for Endpoint のセキュリティ設定の管理、Microsoft Intune、Microsoft Configuration Manager、グループ ポリシー、PowerShell コマンドレット、WMI を使用して、Microsoft Defender ウイルス対策でスケジュールされたスキャンを実行する前に、保護の更新プログラムを確認してダウンロードするように強制できます。

#### スキャンを実行する前に、Defender for Endpointのセキュリティ設定管理を使って保護の更新を確認してください

詳細な手順については、「 [エンドポイントセキュリティポリシーを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy) 」または [「エンドポイントセキュリティポリシーを編集](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#edit-an-endpoint-security-policy) (リンクで新しいタブを開く)」をご覧ください。

https://security.microsoft.com/policy-inventory?osPlatform=WindowsのDefenderポータルの**エンドポイントセキュリティポリシー**ページの**Windowsポリシー**タブでポリシーを作成する際は、以下の特定の設定をご利用ください:

- **[プラットフォームの選択**]: **[Windows**] を選択します。
- **[テンプレートの選択]: [** **Microsoft Defenderウイルス対策]** を選択します。

ポリシーを作成または変更する際は、「Use Microsoft Intune」で説明されている設定と同じ方法で、**設定**タブでスキャンを実行する前に保護の更新を確認してください。

ポリシーを割り当てると、Defender for Endpointのセキュリティ設定管理で管理されるデバイスには割り当てグループの制限が適用されます。 詳細については、「 [割り当て」の手順を](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy)参照してください。

#### Microsoft Intuneを使用して、スキャンを実行する前に保護更新プログラムをチェックする

Microsoft Intuneでスキャンする前に保護更新チェックを構成するには、次の手順に従います。

1. [Microsoft Intune管理センター](https://intune.microsoft.com/)で、[**Endpoints**&gt;**Configuration management**&gt;**Endpoint セキュリティ ポリシー**] に移動し、[**新しいポリシーの作成**] を選択します。

    - [**プラットフォーム**] ボックスの一覧**で、[Windows 10]、[Windows 11]、[Windows Server] を選択します**。
    - **テンプレートの選択**一覧で、**Microsoft Defender Antivirus** を選択します。
2. 名前と説明を入力し、[ **次へ**] を選択します。
3. [ **スケジュールされたスキャン** ] セクションに移動し、[ **スキャンを実行する前に署名を確認** する] を **[有効]** に設定します。
4. ポリシーを保存して展開します。

#### Configuration Managerを使用して、スキャンを実行する前に保護更新プログラムをチェックする

Configuration Managerでスキャンする前に保護更新チェックを構成するには、次の手順に従います。

1. Microsoft Configuration Manager コンソールで、変更するマルウェア対策ポリシーを開きます (ナビゲーション ウィンドウで [**資産とコンプライアンス**] を選択し、ツリーを [**概要**]&gt;、[**Endpoint Protection**&gt;**Antimalware Policies**] に展開します)。
2. [ **スケジュールされたスキャン** ] セクションに移動し、[ **スキャンを実行する前に最新のセキュリティ インテリジェンス更新プログラムを確認** する] を **[はい**] に設定します。
3. [**OK**] を選択します。
4. [更新されたポリシーを通常どおりにデプロイ](https://learn.microsoft.com/ja-jp/sccm/protect/deploy-use/endpoint-antimalware-policies#deploy-an-antimalware-policy-to-client-computers)します。

#### グループ ポリシーを使用して、スキャンを実行する前に保護更新プログラムをチェックする

グループ ポリシーでスキャンする前に保護更新チェックを構成するには、次の手順を実行します。

1. グループ ポリシー管理マシンで、[グループ ポリシー管理コンソール](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/gpmc/group-policy-management-console-portal)を開きます。
2. 構成するグループ ポリシー オブジェクトを右クリックし、[編集] を選択**します**。
3. **グループ ポリシー管理エディター**を使用して**、[コンピューターの構成]** に移動します。
4. [**ポリシー]、[** **管理用テンプレート] の順に選択します**。
5. ツリーで **Windows コンポーネント**&gt;**Microsoft Defender Antivirus**&gt;**スキャン** を展開します。
6. **スケジュールされたスキャンを実行する前に、[最新のウイルスとスパイウェアの定義を確認**する] をダブルクリックし、オプションを **[有効]** に設定します。
7. [**OK**] を選択します。

#### PowerShell コマンドレットを使用して、スキャンを実行する前に保護更新プログラムをチェックする

スケジュールされたスキャンを開始する前に、Microsoft Defenderウイルス対策で更新された署名を確認するように要求するには、次のコマンドレットを実行します。

```PowerShell
Set-MpPreference -CheckForSignaturesBeforeRunningScan
```

詳細については、「[PowerShell コマンドレットを使用して Microsoft Defender ウイルス対策を構成および実行する](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus)」および「[Defender ウイルス対策 コマンドレット](https://learn.microsoft.com/ja-jp/powershell/module/defender/index)」を参照してください。

#### Windows Management Instrumentation (WMI) を使用して、スキャンを実行する前に保護更新プログラムをチェックする

スキャンを実行する前に更新されたシグネチャをチェックするようにMicrosoft Defenderウイルス対策を構成するには、次のプロパティを使用して[**、MSFT\_MpPreference** クラスの **Set** メソッド](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/legacy/dn455323%28v=vs.85%29)を使用します。

```WMI
CheckForSignaturesBeforeRunningScan
```

詳細については、「 [Windows Defender WMIv2 API」を](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/windows-defender-wmiv2-apis-portal)参照してください。

### 起動時に保護の更新プログラムを確認する

グループ ポリシーを使用すると、コンピューターの起動時にウイルス対策Microsoft Defender強制的に保護更新プログラムをチェックしてダウンロードできます。

1. グループ ポリシー管理コンピューターで、[\[グループ ポリシー管理コンソール\]](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/gpmc/group-policy-management-console-portal) を開き、構成するグループ ポリシー オブジェクトを右クリックして、**[編集]** をクリックします。
2. **グループ ポリシー管理エディター**を使用して**、[コンピューターの構成]** に移動します。
3. [**ポリシー]、[** **管理用テンプレート] の順に選択します**。
4. ツリーで **Windows コンポーネント**&gt;**Microsoft Defender Antivirus**&gt;**セキュリティ インテリジェンス更新プログラム**を展開します。
5. **[起動時に最新のウイルスとスパイウェアの定義を確認**する] をダブルクリックし、オプションを **[有効]** に設定します。
6. [**OK**] を選択します。

グループ ポリシー、PowerShell、または WMI を使用して、Microsoft Defender ウイルス対策が実行されていない場合でも、起動時に更新プログラムを確認するように構成することもできます。

#### グループ ポリシーを使用して、ウイルス対策が存在しない場合Microsoft Defender更新プログラムをダウンロードする

Microsoft Defenderウイルス対策が存在しない場合に更新プログラムをダウンロードするようにグループ ポリシーを構成するには、次の手順に従います。

1. グループ ポリシー管理マシンで、[グループ ポリシー管理コンソール](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/gpmc/group-policy-management-console-portal)を開き、構成するグループ ポリシー オブジェクトを右クリックし、[編集] を選択**します**。
2. **グループ ポリシー管理エディター**を使用して、[**コンピューターの構成]** に移動します。
3. [**ポリシー]、[** **管理用テンプレート] の順に選択します**。
4. ツリーで **Windows コンポーネント**&gt;**Microsoft Defender Antivirus**&gt;**セキュリティ インテリジェンス更新プログラム**を展開します。
5. **[起動時にセキュリティ インテリジェンス更新プログラムを開始**する] をダブルクリックし、オプションを **[有効]** に設定します。
6. [**OK**] を選択します。

#### PowerShell コマンドレットを使用して、ウイルス対策が存在しない場合Microsoft Defender更新プログラムをダウンロードする

マルウェア対策エンジンが実行されていないときに、Microsoft Defenderウイルス対策が起動時に署名の更新プログラムをダウンロードするかどうかを制御するには、次のコマンドレットを実行します。

```PowerShell
Set-MpPreference -SignatureDisableUpdateOnStartupWithoutEngine
```

詳細については、「[PowerShell コマンドレットを使用して Microsoft Defender ウイルス対策を管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus)」と[「Defender ウイルス対策 コマンドレット](https://learn.microsoft.com/ja-jp/powershell/module/defender/index)」を参照Microsoft Defender、 [ウイルス対策] で PowerShell を使用する方法の詳細を参照してください。

#### Windows Management Instrumentation (WMI) を使用して、ウイルス対策が存在しない場合Microsoft Defender更新プログラムをダウンロードする

マルウェア対策エンジンが実行されていないときに起動時にシグネチャの更新が行われるかどうかを構成するには、次のプロパティを使用して[**、MSFT\_MpPreference** クラスの **Set** メソッド](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/legacy/dn455323%28v=vs.85%29)を使用します。

```WMI
SignatureDisableUpdateOnStartupWithoutEngine
```

詳細については、「 [Windows Defender WMIv2 API」を](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/windows-defender-wmiv2-apis-portal)参照してください。

### クラウド提供の保護に基づく保護に対するアドホック変更を許可する

Microsoft Defenderウイルス対策は、クラウドによる保護に基づいて保護を更新できます。 これらの更新プログラムは、通常の更新プログラムまたはスケジュールされた更新プログラム以外で発生する可能性があります。

クラウドによる保護が有効になっている場合、Microsoft Defenderウイルス対策は疑わしいファイルを分析のためにクラウドに送信します。 ファイルが悪意があるとクラウドから報告された場合は、グループ ポリシーを使用して、その保護の更新プログラムをすぐに取得できます。 Microsoft Defenderウイルス対策は、クラウド サービスによって識別されるその他の重要な保護更新プログラムを自動的に適用することもできます。

#### グループ ポリシーを使用して、クラウド配信の保護に基づいて最近の更新プログラムを自動的にダウンロードする

クラウドによる保護に基づいて最新の更新プログラムを自動的にダウンロードするようにグループ ポリシーを構成するには、次の手順を実行します。

1. グループ ポリシー管理マシンで、[グループ ポリシー管理コンソール](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/gpmc/group-policy-management-console-portal)を開き、構成するグループ ポリシー オブジェクトを右クリックし、[編集] を選択**します**。
2. **グループ ポリシー管理エディター**を使用して**、[コンピューターの構成]** に移動します。
3. [**ポリシー]、[** **管理用テンプレート] の順に選択します**。
4. ツリーで **Windows コンポーネント**&gt;**Microsoft Defender Antivirus**&gt;**セキュリティ インテリジェンス更新プログラム**を展開します。
5. **[Microsoft MAPS へのレポートに基づくリアルタイム セキュリティ インテリジェンス更新プログラムを許可する**] をダブルクリックし、オプションを **[有効]** に設定します。 次に [**OK**] を選びます。
6. **Microsoft MAPS への定義ベースのレポートを無効にし** 、オプションを **[有効]** に設定する通知を許可します。 次に [**OK**] を選びます。

    注:

    **定義ベースのレポートを無効にするための通知を許可** すると、Microsoft MAPS では、誤検知レポートが発生することがわかっている定義を無効にすることができます。 この機能を機能させるには、Microsoft MAPS に参加するようにコンピューターを構成する必要があります。

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune 向け Microsoft Defender ウイルス対策の macOS のウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux における Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-gradual-rollout"} -->
## Microsoft Defender更新プログラムの段階的ロールアウト プロセスを管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout
- Summary: Microsoft Defenderエンジンとプラットフォームの更新プログラムが展開リングを通じて徐々にロールアウトされる方法と、管理者がデバイスの更新チャネルを制御する方法について説明します。

重要な保護機能を提供し、攻撃を防ぐために、クライアント コンポーネントを最新の状態にすることが重要です。

機能は、いくつかのコンポーネントを通じて提供されます。

- [エンドポイント検知と対応](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response)
- [クラウド経由の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)による[次世代の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)
- [Attack Surface Reduction](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview)

Updatesは、段階的なリリース プロセスを使用して毎月リリースされます。 段階的なリリース プロセスは、早期障害検出を有効にして、発生した問題を特定し、大規模なロールアウトの前に迅速に対処するのに役立ちます。

アップデートで問題が発生した場合、`MpCmdRun.exe`を使って Windows 上の Microsoft Defender Antivirus プラットフォームのアップデートを前のバージョン、または Windows に含まれるバージョンにロールバックできます。 プラットフォーム バージョン 4.18.26030.3011 以降では、バックアップが利用可能な場合、エンドポイント検出および応答 (EDR) の更新をインボックス バージョンまたは以前にインストールされた (N-1) バージョンにロールバックすることもできます。 要件およびコマンドオプションについては、「[Microsoft Defender Antivirusを管理するコマンドラインを使う](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus)」をご覧ください。

注:

毎日のセキュリティ インテリジェンス更新プログラムを制御する方法の詳細については、「[Microsoft Defenderウイルス対策保護の更新プログラムをスケジュール](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-update-schedule-microsoft-defender-antivirus)する」を参照してください。 Updates、クラウド配信の保護がエンドポイントで使用できない場合でも、次世代の保護が新しい脅威から防御できることを確認します。

Important

安全な展開プロセス(SDP)チャネルはプレビュー中です。 SDPチャネルは、本記事で説明するWindows向け月次プラットフォームおよびエンジン更新、およびEDR更新を含むLinuxプラットフォーム更新の更新チャネルに代わります。 詳細については、「 SDP展開チャネル(プレビュー)」をご覧ください。

### 前提条件

Microsoft Defender更新プログラムの段階的なロールアウト プロセスを構成する前に、環境が次の要件を満たしていることを確認します。

#### サポートされるオペレーティング システム

次のオペレーティング システムがサポートされています。

- Windows

### Microsoft の段階的ロールアウト モデル

毎月の Defender 更新プログラムでは、次の段階的ロールアウト モデルに従います。

1. 最初のリリースは、ベータ チャネルサブスクライバーに送信されます。
2. 検証、フィードバック、修正の後、調整された方法で段階的なロールアウト プロセスを開始し、最初にチャネル サブスクライバーをプレビューします。
3. 次に、更新プログラムをグローバル人口の残りの部分にリリースし、10 ~ 100% からスケールアウトします。

当社のエンジニアは、影響の状況を継続的に監視し、問題があればエスカレーションして、必要に応じて修正対応を行います。

### 内部デプロイ プロセスをカスタマイズする方法

コンピューターがWindows Updateから Defender 更新プログラムを受け取っている場合、段階的なロールアウト プロセスにより、一部のデバイスが他のデバイスよりも早く Defender 更新プログラムを受信する可能性があります。 更新チャネル構成を使用して、特定のデバイス グループに自動更新をルーティングする方法を定義できます。

注:

独自の段階的なリリースを計画する場合は、プレビューとステージングされたチャネルにサブスクライブされているデバイスを常に選択してください。 これにより、お客様の組織と Microsoft は、お客様の環境に特有の問題を未然に防いだり、特定して修正したりする機会を得られます。

Windows Server Update Services (WSUS) やMicrosoft Configuration Managerなど、更新プログラムを受け取るマシンの場合は、Microsoft Defender for Endpointのオプションなど、すべての Windows 更新プログラムでさらに多くのオプションを使用できます。

- WSUS や ConfigMgr などのソリューションを使用して更新プログラムの配布とアプリケーションを管理する方法の詳細については、「[Microsoft Defenderウイルス対策更新プログラムを管理し、ベースラインを適用する - Windows セキュリティ](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates#product-updates)」を参照してください。

### 月次更新プログラムの更新チャネル

マシンを更新チャネルに割り当てて、マシンが毎月のエンジンとプラットフォームの更新プログラムを受け取る頻度を定義できます。

Defender更新チャネルと段階的ロールアウト プロセスを構成する方法の詳細については、「Microsoft Defender[更新プログラムのカスタム段階的ロールアウト プロセスを作成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-updates)」を参照してください。

### SDP展開チャネル(プレビュー)

一部の情報は、リリース前に大幅に修正される可能性のあるプレリリース製品に関するものです。 Microsoft は、ここに記載されている情報に関して、明示または黙示を問わず、一切の保証を行いません。

安全な展開プロセス(SDP)展開チャネルは、デバイスが毎月Defenderアップデートを受け取るタイミングをより簡単に制御する方法です。 SDPチャネルを使用して、ミッションクリティカルなワークロードを実行するデバイスを含め、更新が環境全体に届く前に、ごく少数のデバイス群で更新を検証します。

SDPチャネルは以下に適用されます:

- **Windows**:月次プラットフォームおよびエンジンのアップデート。
- **Linux**: プラットフォームの更新。

SDP チャネルは、毎月の更新用の更新チャネルに取って代わります。 この変更により、Microsoft Defender ポータルのグループポリシー、Microsoft Intune、およびセキュリティ設定管理の既存の更新チャネル設定の一部が*非推奨*としてマークされている場合があります。

デバイスをSDPチャネルに割り当てるには、「 [デバイスをSDP展開チャネルに割り当てる(プレビュー)](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-updates#assign-devices-to-sdp-deployment-channels-preview)」を参照してください。

#### SDPチャンネル

| Channel | 説明 | アプリケーション |
| --- | --- | --- |
| 検証チャネル | 他のユーザーより前に更新プログラムをテストする | このチャネルのデバイスは、毎月新しいアップデートを最初に受け取ります。 新たな問題が発生する可能性が高いため、リスク許容度の高いデバイスだけを追加してください。 環境内のデバイスの1%以下に推奨されます。 |
| リリースチャネル - 早期 | 段階的なリリース プロセス中に、より早く Release Channel の更新プログラムを入手する | このチャネルのデバイスには、リリース チャネルの更新プログラムが他のチャネルよりも早く提供されます。 より早いチャネルを活用して予期せぬ挙動を早期に発見し、広範な展開前に信頼を得ましょう。 |
| リリース チャネル - 高速 | 段階的なリリース プロセスの後半でリリース チャネルの更新を受け取る | このチャネルのデバイスは、段階的なリリースサイクルの後半でアップデートが提供されます。 |
| リリース チャネル - 広範囲 | 段階的リリースプロセスの終了時にアップデートを受け取る | このチャネルのデバイスには、段階的なリリースサイクルの終了時にアップデートが提供されます。 |
| 遅延チャンネル | Defender の更新の遅延 | Windows では、このチャネルのデバイスは、リリースチャネル - Broad のデバイスから約 48 時間後にアップデートが提供されます。 このチャネルは、重要インフラや高価値資産 (デバイスの約 1％ 以下) に利用してください。 |
| 未設定 (既定) | 既定の動作 | この設定を構成しない場合、デバイスはリリース チャネルに追加され、Microsoft がそのチャネル内で更新を早く受け取るか遅く受け取るかを決定します。 |

リリースチャネルは、ほとんどの本番環境に適しています。 リスク許容度に応じて、デバイスを Release Channel - Early、Release Channel - Fast、Release Channel - Broad に分散させます。

#### 既存の更新チャネルが SDP チャネルにどのようにマッピングされるか

2027年5月以前にデバイス用のSDPチャネルを選択してください。 その日以降、Microsoftは毎月のプラットフォームおよびエンジンアップデートをSDPチャネルのみで展開し、既存のアップデートチャネルを利用する新しいポリシーは適用されません。

SDPチャネルポリシーを作成しない場合、2027年5月以前に作成された既存のポリシーは以下のマッピングを使用して引き続き機能します。

| 既存の更新チャネル | SDPチャネル |
| --- | --- |
| ベータ チャネル - プレリリース | 検証チャネル |
| 現在のチャネル (プレビュー) | リリースチャネル - 早期 |
| 現在のチャネル (ステージング済み) | リリース チャネル - 高速版 |
| 現在のチャネル (広範) | リリース チャネル - 広範囲 |
| 重要: 時間遅延 | 遅延チャンネル |
| 未構成 (既定) | リリース チャネル (Microsoft が Early、Fast、または Broad を割り当てます) |

SDPチャンネルが一般に利用可能になった際に、以下の更新チャネルが置き換えられます:

| チャネル名 | 説明 | アプリケーション |
| --- | --- | --- |
| ベータ チャネル - プレリリース | 他のユーザーより前に更新プログラムをテストする | このチャネルに設定されているデバイスは、新しい月次更新プログラムを受け取る最初のデバイスです。 Microsoft への問題の特定と報告に参加するには、[ベータ チャネル] を選択します。 Windows Insider Program のデバイスは、既定でこのチャネルにサブスクライブされます。 テスト環境でのみ使用します。 |
| 現在のチャネル (プレビュー) | Current Channel の更新プログラムを**より早く**段階的リリースで入手する | このチャネルに設定されたデバイスは、段階的なリリース サイクル中に最も早く更新プログラムが提供されます。 運用前/検証環境に推奨されます。 |
| 現在のチャネル (ステージング済み) | 段階的リリースの後半に Current Channel の更新プログラムを受け取る | デバイスは、段階的なリリース サイクル中に後で更新プログラムが提供されます。 デバイス群の代表的な小規模の一部（約 10%）に適用することをお勧めします。 |
| 現在のチャネル (広範) | 段階的なリリースの最後に更新プログラムを取得する | デバイスは、段階的なリリース サイクルが完了した後にのみ更新プログラムが提供されます。 運用環境の広範なデバイス セット (~10-100%) に適用することをお勧めします。 |
| 重要: 時間遅延 | Defender の更新の遅延 | デバイスには、48 時間の遅延で更新プログラムが提供されます。 限られた更新プログラムのみを受け取るデータセンター マシンに最適です。 重要な環境にのみ推奨されます。 |
| (既定値) |  | このポリシーを無効にした場合、または構成しなかった場合、デバイスは現在のチャネル (既定値): 段階的なリリース サイクル中に自動的に最新の状態に保たれたままになります。 つまり、Microsoft はデバイスにチャネルを割り当てます。 Microsoft によって選択されたチャネルは、段階的なリリース サイクルの早い段階で更新プログラムを受け取るチャネルである可能性があります。これは、運用環境または重要な環境のデバイスには適していません。 |

#### セキュリティ インテリジェンス更新プログラムの更新チャネル

また、コンピューターをチャネルに割り当てて、セキュリティ インテリジェンス更新プログラム (以前は署名、定義、または毎日の更新と呼ばれた) を受け取る頻度を定義することもできます。 毎月のプロセスとは異なり、この段階的なリリース サイクルは 1 日に複数回発生します。

| チャネル名 | 説明 | アプリケーション |
| --- | --- | --- |
| 現在のチャネル (ステージング済み) | 段階的リリース中に Current Channel の更新をより早く受け取る | デバイスは、段階的なリリース サイクル中に更新プログラムが提供されます。 デバイス群の代表的な小規模の一部（約 10%）に適用することをお勧めします。 |
| 現在のチャネル (広範) | 段階的なリリースの最後に更新プログラムを取得する | デバイスは、段階的なリリース サイクルの後に更新プログラムが提供されます。 運用環境を含め、すべての母集団の広範なデバイス セットに適用することをお勧めします。 注: この設定は、すべての Defender 更新プログラムに適用されます。 |
| (既定値) |  | このポリシーを無効にするか、構成しなかった場合、Microsoft は段階的なリリース サイクルの早い段階で、デバイスを Current Channel (Broad) またはベータ チャネルに割り当てます。 Microsoft によって選択されたチャネルは、段階的なリリース サイクルの早い段階で更新プログラムを受け取るチャネルであり、運用環境または重要な環境のデバイスには適していない可能性があります。 |

注:

遅延時間を利用するのではなく、最新の署名に更新を強制する場合は、まずセキュリティ インテリジェンス更新チャネル ポリシーを削除する必要があります。

### 更新ガイダンス

ほとんどの場合、Windows Updateを使用する場合に推奨される構成は、エンドポイントが受信したときに毎月の Defender 更新プログラムを受信して適用できるようにすることです。 このオプションは、保護と、導入可能な変更に関連する可能性のある影響の最適なバランスを提供します。

自動 Defender 更新プログラムの段階的なロールアウトをより制御する必要がある環境の場合は、展開グループのアプローチを検討してください。

1. Windows Insider プログラムに参加するか、複数のデバイスをベータチャンネルに割り当ててください(現在パブリックプレビュー中のバリデーションチャネルに置き換えられます)。
2. プレビュー チャネル (現在パブリック プレビュー中のリリース チャネル - 早期に置き換えられる) にオプトインする、通常は検証環境で構成されるパイロット グループを指定し、新しい更新プログラムを早期に受け取れるようにします。
3. Staged Channel からの段階的な展開中に後から更新を受けるマシン群を指定します(現在パブリックプレビュー中のリリースチャネル - Fast に置き換えられます)。 通常、このグループは母集団の約 10% を代表します。
4. 段階的なリリース サイクルが完了した後に更新プログラムを受け取るマシンのグループを指定します。 これらは通常、重要な運用システムです。 デバイスの残りの部分では、既定の設定では、Microsoft の段階的なロールアウト プロセス中に新しい更新プログラムが到着したときに新しい更新プログラムを受信するため、それ以上の構成は必要ありません。

この展開グループロールアウト モデルの採用:

- 運用環境に到達する前に早期リリースをテストできます
- 運用環境で引き続き定期的な更新プログラムを受け取り、重大な脅威に対する保護を確保します。

### 管理ツール

毎月の更新プログラム用に独自のカスタム 段階的ロールアウト プロセスを作成するには、次のツールを使用できます。

- グループ ポリシー
- Microsoft Intune
- PowerShell
- Defender for Endpoint ポータルにおけるセキュリティ設定管理

グループ ポリシー、Microsoft Intune、PowerShell の使用方法の詳細については、「Microsoft Defender[更新プログラムのカスタム段階的ロールアウト プロセスを作成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-updates)」を参照してください。

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

- [macOS 上の Microsoft Defender for Endpoint の環境設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 版 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [macOS Microsoft Defender Antivirus for Intune のウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上の Microsoft Defender for Endpoint の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux 版 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android で Defender for Endpoint の機能を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 上の Microsoft Defender for Endpoint の機能を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-incidents"} -->
## Microsoft Defender for Endpoint インシデントを管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-incidents
- Summary: インシデントを割り当てる、状態を更新する、または分類を設定することで、インシデントを管理します。

インシデントの管理は、すべてのサイバーセキュリティ操作の重要な部分です。 インシデントを管理するには、[ **インシデント] キュー** または [ **インシデント管理] ウィンドウからインシデントを選択します**。

**インシデント キュー**からインシデントを選択すると**、[インシデント管理] ウィンドウ**が表示され、インシデント ページを開いて詳細を確認できます。

[Image: インシデント管理ウィンドウ]

インシデントを自分に割り当てる、状態と分類を変更する、名前を変更する、またはコメントを付けて進行状況を追跡できます。

ヒント

インシデント名は、影響を受けるエンドポイントの数、影響を受けるユーザー、検出ソース、カテゴリなどのアラート属性に基づいて自動的に生成されます。 これにより、インシデントの範囲をすばやく把握できます。

たとえば、 *複数のソースによって報告された複数のエンドポイントに対するマルチステージ インシデント。*

自動インシデントの名前付けのロールアウトの前に存在していたインシデントは、その名前を保持します。

[Image: インシデントの詳細ページ]

### インシデントを割り当てる

インシデントがまだ割り当てられていない場合は、[ **自分に割り当てる** ] を選択してインシデントを自分に割り当てることができます。 これにより、インシデントの所有権だけでなくそのインシデントと関連するすべての警告の所有権が自分に割り当てられます。

### 状態と分類を設定する

#### インシデントの状態

インシデントは、調査の進捗に合わせて状態を変更することにより、**Active (アクティブ)** または **Resolved (解決済み)** に分類できます。 こうすることで、チームでのインシデントへの対応方法を整理して管理できます。

たとえば、SOC アナリストは、その日の緊急 **のアクティブ** インシデントを確認し、調査のために自己に割り当てることを決定できます。

または、SOC アナリストは、インシデントが修復された場合にインシデントを **解決** 済みとして設定することもできます。

#### 分類

分類を設定しないことも、インシデントが真または偽であると指定することもできます。 こうすることで、チームにはインシデントの傾向が示され、チームの学習につながります。

#### コメントを追加する

警告にはコメントを追加することができ、インシデントに関する過去のイベントを表示して、以前に行われた変更を確認できます。

アラートに変更またはコメントが加えられた場合は常に、[コメントと履歴] セクションに記録されます。

追加されたコメントは直ちにウィンドウに表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-outdated-endpoints-microsoft-defender-antivirus"} -->
## Microsoft Defenderウイルス対策保護の更新プログラムを古いエンドポイントに適用する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-outdated-endpoints-microsoft-defender-antivirus
- Summary: Microsoft Defender ウイルス対策で古いエンドポイントに対して更新プログラムを適用するタイミングと方法を定義します。

Microsoft Defenderウイルス対策を使用すると、セキュリティ チームは、エンドポイントが更新を回避できる期間、または更新プログラムを受信してスキャンを実行するために必要になるまでに見逃す可能性があるスキャンの数を定義できます。 この記事では、キャッチアップ保護の更新を構成し、古いレポートのしきい値を設定し、スケジュールされた更新プログラムまたはスキャンを実行できなかったエンドポイントのキャッチアップ スキャンを有効にする方法について説明します。 この機能は、デバイスが企業ネットワークや外部ネットワークに頻繁に接続されていない環境や、日常的に使用されていないデバイスに特に役立ちます。

たとえば、特定のコンピューターを使用する従業員は、3 日間の仕事を休み、その間コンピューターにサインインしません。 従業員が職場に戻り、コンピューターにサインインすると、Microsoft Defenderウイルス対策はすぐにチェックされ、最新の保護更新プログラムがダウンロードされ、スキャンが実行されます。

### 前提条件

#### サポートされるオペレーティング システム

次のオペレーティング システムでは、キャッチアップ保護の更新プログラムとキャッチアップ スキャンがサポートされています。

- Windows

### しばらく更新されていないエンドポイントのキャッチアップ保護更新プログラムを設定する

Microsoft Defenderウイルス対策が指定した期間に保護更新プログラムをダウンロードしなかった場合は、エンドポイントに次回サインインするときに、自動的にチェックし、最新の更新プログラムをダウンロードするように設定できます。 起動時に [自動更新のダウンロードをグローバルに無効に](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-event-based-updates-microsoft-defender-antivirus)している場合は、サインイン時に更新プログラムをチェックするようにキャッチアップ保護更新プログラムを構成すると便利です。

いくつかの方法のいずれかを使用して、キャッチアップ保護更新プログラムを設定できます。

- Configuration Managerを使用してキャッチアップ保護の更新プログラムを構成する
- グループ ポリシーを使用してキャッチアップ更新機能を有効にして構成する
- PowerShell コマンドレットを使用してキャッチアップ保護の更新プログラムを構成する
- Windows Management Instrumentation (WMI) を使用してキャッチアップ保護の更新プログラムを構成する

#### Configuration Managerを使用してキャッチアップ保護の更新プログラムを構成する

Configuration Managerでキャッチアップ保護の更新プログラムを構成するには、次の手順に従います。

1. Microsoft Configuration Manager コンソールで、変更するマルウェア対策ポリシーを開きます (左側のナビゲーション ウィンドウで [**資産とコンプライアンス**] を選択し、ツリーを [**概要**&gt;**Endpoint Protection**&gt;**Antimalware ポリシー**] に展開します)。
2. [ **セキュリティ インテリジェンスの更新]** セクションに移動し、次の設定を構成します。

    - **[クライアント コンピューターが 2 つ以上の連続したスケジュールされた更新プログラムでオフラインになっている場合は、セキュリティ インテリジェンスの更新を強制**する] を **[はい**] に設定します。
    - If **Configuration Manager がセキュリティ インテリジェンス更新プログラムのソースとして使用されます。..**. では、Configuration Managerによって提供されるセキュリティ インテリジェンス更新プログラムを古いと見なす時間を指定します。 更新プログラムが古いと見なされた場合、**If Configuration Managerはセキュリティ インテリジェンス更新プログラムのソースとして使用されます。...** 設定により、エンドポイントは構成された[フォールバック ソースの順序](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus#fallback-order)で次のソースから更新プログラムをダウンロードします。
3. [**OK**] を選択します。
4. [マルウェア対策ポリシーをクライアント コンピューターに展開します](https://learn.microsoft.com/ja-jp/sccm/protect/deploy-use/endpoint-antimalware-policies#deploy-an-antimalware-policy-to-client-computers)。

#### グループ ポリシーを使用してキャッチアップ更新機能を有効にして構成する

グループ ポリシーでキャッチアップ更新機能を有効にして構成するには、次の手順に従います。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defender**ウイルス対策&gt;**セキュリティインテリジェンスアップデート**へ進みます。

    注:

    Windows 10 バージョン 2004（2020 年 5 月）より前のグループ ポリシー パスでは、*Windows* Defender Antivirus ではなく、*Microsoft* Defender Antivirus が使用される場合があります。 Windows 10、バージョン1909(2019年11月)以前のグループポリシーパスでは、*Security Intelligence Updates*の代わりに*Signature Updates*が使われる場合があります。 古い名前と新しい名前は同じ保険所在地を指しています。
5. **セキュリティインテリジェンスアップデート**の詳細パネルで、「**キャッチアップセキュリティインテリジェンスアップデートが必要になる**日数を定義する」設定を開きます。 設定を開くには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。
6. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. Microsoft Defender Antivirus が最新の保護更新プログラムを確認してダウンロードするまでの日数を入力します。

    完了したら、[ **OK] を選択します**。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路に進みます:**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**セキュリティインテリジェンスの更新**。

#### PowerShell コマンドレットを使用してキャッチアップ保護の更新プログラムを構成する

次のコマンドレットを使用して、キャッチアップ セキュリティ インテリジェンス更新プログラムが必要になるまでの日数を設定します。

```PowerShell
Set-MpPreference -SignatureUpdateCatchupInterval
```

Microsoft Defender ウイルス対策で PowerShell を使用する方法の詳細については、次の記事を参照してください。

- [PowerShell コマンドレットを使用して Microsoft Defender ウイルス対策を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus)
- [Defender ウイルス対策コマンドレット](https://learn.microsoft.com/ja-jp/powershell/module/defender/)

#### Windows Management Instrumentation (WMI) を使用してキャッチアップ保護更新プログラムを構成する

次のプロパティを持つ [**MSFT\_MpPreference** クラスの **Set** メソッド](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/legacy/dn455323%28v=vs.85%29)を使用して、キャッチアップ セキュリティ インテリジェンスの更新が必要になるまでの日数を構成します。

```WMI
SignatureUpdateCatchupInterval
```

詳細と許可されるパラメーターについては、「 [Windows Defender WMIv2 API」を](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/windows-defender-wmiv2-apis-portal)参照してください。

### 保護が古いとして報告されるまでの日数を設定する

また、Microsoft Defender Antivirus の保護が古い、または最新ではないと見なされるまでの日数を指定することもできます。 指定した日数が経過すると、クライアントはそれ自体を "古い" と報告し、エンドポイント ユーザーにエラーを表示します。 エンドポイントが古いと見なされる場合、Microsoft Defenderウイルス対策は、(定義された[フォールバック ソースの順序](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus#fallback-order)に基づいて) 他のソースから更新プログラムをダウンロードしようとすることがあります。

グループ ポリシーを使用して、エンドポイント保護が古いと見なされる日数を指定できます。

#### 保護が古いと見なされるまでの日数を指定するには、グループ ポリシーを使用します

グループ ポリシーを使用して保護が古いと見なされるタイミングを指定するには、次の手順を使用します。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defender**ウイルス対策&gt;**セキュリティインテリジェンスアップデート**へ進みます。

    注:

    Windows 10 バージョン 2004（2020 年 5 月）より前のグループ ポリシー パスでは、*Windows* Defender Antivirus ではなく、*Microsoft* Defender Antivirus が使用される場合があります。 Windows 10、バージョン1909(2019年11月)以前のグループポリシーパスでは、*Security Intelligence Updates*の代わりに*Signature Updates*が使われる場合があります。 古い名前と新しい名前は同じ保険所在地を指しています。
5. **セキュリティインテリジェンスアップデート**の詳細パネルでは、利用可能な設定は以下の通りです:

    - スパイウェアセキュリティインテリジェンスが時代遅れとみなされるまでの日数を定義してください
    - ウイルスセキュリティインテリジェンスが時代遅れと見なされるまでの日数を定義します

    セキュリティインテリジェンス時代の設定を開いて設定するには、以下のいずれかの方法を用いてください。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路に進みます:**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**セキュリティインテリジェンスの更新**。

##### スパイウェアセキュリティインテリジェンス時代設定を有効にし設定する

1. **セキュリティインテリジェンスアップデート**の詳細パネルで、「**スパイウェアセキュリティインテリジェンスが無効と見なされるまでの日数を定義**」設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **スパイウェアのセキュリティ インテリジェンスが古いと見なされるまでの日数を定義**します。**オプション** セクションで、Microsoft Defender Antivirus がスパイウェアのセキュリティ インテリジェンスを古いと見なすまでの日数を入力します。

    完了したら、[ **OK] を選択します**。

##### ウイルスセキュリティインテリジェンスの年齢設定を有効にして設定します

1. **セキュリティインテリジェンスアップデート**の詳細パネルで、「**ウイルスセキュリティインテリジェンスが古くなっているとみなされるまでの日**数を定義する」設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **ウイルス セキュリティ インテリジェンスが古いと見なされるまでの日数を、オプション セクションで設定してください**: Microsoft Defender Antivirus がウイルス セキュリティ インテリジェンスを古いと見なすまでの日数を入力してください。

    完了したら、[ **OK] を選択します**。

### しばらくスキャンされていないエンドポイントのキャッチアップ スキャンを設定する

Microsoft Defender Antivirus がスキャンを強制的に実行するまでに、連続して実行されなかったスケジュールされたスキャンの回数を設定できます。

キャッチアップ スキャンを有効にするプロセスは次のとおりです。

1. スケジュールされたスキャンを少なくとも 1 つ設定します。
2. キャッチアップ スキャン機能を有効にします。
3. キャッチアップ スキャンが発生する前にスキップできるスキャンの数を定義します。

キャッチアップ スキャンは、フル スキャンとクイック スキャンの両方で有効にすることができます。

Important

キャッチアップ スキャンを構成する前に、少なくとも 1 つのスケジュールされたスキャンを設定します。 キャッチアップ スキャンは、既存のスケジュールされたスキャン構成によって異なります。

ヒント

ほとんどの状況でクイック スキャンを使用することをお勧めします。 詳細については、「 [スケジュールされたスキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans#comparing-the-quick-scan-full-scan-and-custom-scan)」を参照してください。

いくつかの方法のいずれかを使用して、キャッチアップ スキャンを設定できます。

- グループ ポリシーを使用してキャッチアップ スキャン機能を有効にして構成する
- PowerShell コマンドレットを使用してキャッチアップ スキャンを構成する
- Windows Management Instrumentation (WMI) を使用してキャッチアップ スキャンを構成する
- Configuration Managerを使用してキャッチアップ スキャンを構成する

#### グループ ポリシーを使用してキャッチアップ スキャン機能を有効にして構成する

グループ ポリシーでキャッチアップ スキャン機能を有効にして構成するには、次の手順に従います。

1. スケジュールされたスキャンを少なくとも 1 つ設定していることを確認します。
2. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
3. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
4. GPO を右クリックし、[編集] を選択 **します**。
5. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defenderウイルス&gt;** **スキャン**を選択します。

    注:

    Windows 10 バージョン 2004（2020 年 5 月）より前のグループ ポリシー パスでは、*Windows* Defender Antivirus ではなく、*Microsoft* Defender Antivirus が使用される場合があります。 どちらの名前も同じポリシーの保存場所を指します。
6. **Scan**の詳細パネルでは、利用可能な設定は以下の通りです:

    - 追いつきクイックスキャンをオンにしてください
    - キャッチアップフルスキャンをオンにしてください
    - キャッチアップスキャンが強制される日数を定義してください

    キャッチアップスキャン設定を開いて設定するには、以下のいずれかの方法をご利用ください。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路に移動します:**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**スキャン**。

##### キャッチアップクイックスキャンを有効にして設定する

1. **Scan** の詳細ペインで、**キャッチアップ クイック スキャンを有効にする**設定を開きます。
2. 開いた設定ウィンドウで、[ **有効]** を選択し、[ **OK]** を選択します。

##### キャッチアップフルスキャンを有効化・設定

1. **Scan** の詳細パネルで、**キャッチアップ フル スキャンを有効にする**設定を開きます。
2. 開いた設定ウィンドウで、[ **有効]** を選択し、[ **OK]** を選択します。

##### 強制キャッチアップスキャンを有効化・設定する

1. **Scan**の詳細パネルで「**キャッチアップスキャンが強制される**日数を定義」設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. ユーザーが次にエンドポイントにサインインした際に自動的にスキャンが実行される前に、見逃しうるスキャン数を入力します。

    実行されるスキャンの種類は、 **スケジュールされたスキャン設定で使用するスキャンタイプ** を指定することによって決まります。 詳細は「 [予定されたスキャンについて」](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans)をご覧ください。

    完了したら、[ **OK] を選択します**。

注:

グループ ポリシー設定のタイトルは、日数を示します。 ただし、この設定は、キャッチアップ スキャンが実行される前のスキャンの数 (日数ではなく) に適用されます。

#### PowerShell コマンドレットを使用してキャッチアップ スキャンを構成する

次のコマンドレットを使用して、スケジュールされた完全スキャンおよびクイック スキャンのキャッチアップ スキャンを有効または無効にします。 既定では、キャッチアップの完全スキャンとクイック スキャンは無効になっています。 対応する値を `$false` に設定し、キャッチアップ動作を有効にし、スケジュールされたスキャンを逃した後にスキャンを強制します:

```PowerShell
Set-MpPreference -DisableCatchupFullScan
Set-MpPreference -DisableCatchupQuickScan

```

Microsoft Defender ウイルス対策で PowerShell を使用する方法の詳細については、次の記事を参照してください。

- [PowerShell コマンドレットを使った Microsoft Defender ウイルス対策の管理](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus)
- [Defender ウイルス対策コマンドレット](https://learn.microsoft.com/ja-jp/powershell/module/defender/)

#### Windows Management Instrumentation (WMI) を使用してキャッチアップ スキャンを構成する

次のプロパティを使用して[**、MSFT\_MpPreference** クラスの **Set** メソッド](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/legacy/dn455323%28v=vs.85%29)を使用して、完全かつ迅速にスケジュールされたスキャンのキャッチアップ動作を有効または無効にします。

```WMI
DisableCatchupFullScan
DisableCatchupQuickScan
```

詳細と許可されるパラメーターについては、「 [Windows Defender WMIv2 API」を](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/windows-defender-wmiv2-apis-portal)参照してください。

#### Configuration Managerを使用してキャッチアップ スキャンを構成する

Configuration Managerでキャッチアップ スキャンを構成するには、次の手順に従います。

1. Microsoft Configuration Manager コンソールで、変更するマルウェア対策ポリシーを開きます (左側のナビゲーション ウィンドウで [**資産とコンプライアンス**] を選択し、ツリーを [**概要**&gt;**Endpoint Protection**&gt;**Antimalware ポリシー**] に展開します)。
2. [**スケジュールされたスキャン**] セクションに移動し**、クライアント コンピューターがオフラインの場合に選択したスキャンの種類のスキャンを強制します。[** **はい**] に移動します。
3. [**OK**] を選択します。
4. [マルウェア対策ポリシーをクライアント コンピューターに展開します](https://learn.microsoft.com/ja-jp/sccm/protect/deploy-use/endpoint-antimalware-policies#deploy-an-antimalware-policy-to-client-computers)。

#### グループ ポリシーを使用して、従量制課金接続経由でセキュリティ インテリジェンス更新プログラムを構成する

グループ ポリシーを使用して従量制課金接続経由でセキュリティ インテリジェンス更新プログラムを構成するには、次の手順を使用します。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defender**ウイルス対策&gt;**セキュリティインテリジェンスアップデート**へ進みます。
5. **セキュリティインテリジェンスアップデート**の詳細パネルで、「**Microsoft Defender Antivirusがメーター接続で更新および通信できるように**」を開いてください。設定。 設定を開くには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路に進みます:**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**セキュリティインテリジェンスの更新**。

1. 開いた設定ウィンドウで、[ **有効]** を選択し、[ **OK]** を選択します。

| 設定 | 説明 | 既定値 |
| --- | --- | --- |
| Microsoft Defender Antivirusがメーター接続で更新・通信できるようにします。 | このポリシーを有効にすると、メーター接続(料金が発生する場合もあります)でも自動的にアップデートをダウンロードします。 | 無効 |

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune 向け Microsoft Defender ウイルス対策の macOS のウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Microsoft Defender for Endpoint on Linux](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-preview-features"} -->
## Microsoft Defender for Endpoint(プレビュー)における個別プレビュー機能の管理 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-preview-features
- Summary: Microsoft Defender for Endpointのプレビュー機能ページとは何か、テナントや安全な展開チャネルで個別の機能をオン・オフする方法を学びましょう。

Important

プレビュー機能ページは公開プレビュー中です。 一部の情報は、リリース前に大幅に修正される可能性のあるプレリリース製品に関するものです。 Microsoft は、ここに記載されている情報に関して、明示または黙示を問わず、一切の保証を行いません。

Microsoft Defenderポータルのプレビュー機能ページでは、個別のMicrosoft Defender for Endpointのパブリックプレビュー機能をオンまたはオフできます。 すべてのプレビュー機能を一度にオプトインするのではなく、どの機能を試すか、ある機能ではどのデバイスが先に適用されるかを選べます。

### なぜプレビュー機能を個別に管理するのか

これまでは**、プレビュー機能**設定でテナント全体のDefender for Endpointのパブリックプレビュー機能が有効になっていました。 ミッションクリティカルなデバイスを持つ組織にとって、全か無かの選択が、すべてのプレビューを一度に受け入れずに新しい機能を試すのを難しくしました。

プレビュー機能ページでは、機能の採用をより意図的にコントロールできます:

- **特徴を一つずつ選びましょう。** 組織にとって重要なプレビュー機能だけをオンにし、それ以外はオフにしてください。
- **段階的に導入しましょう。** 一部の機能は安全な展開チャネルごとに適用範囲を設定できます。 初期チャネルのデバイスから始めて、機能が期待どおりに動作することを確認し、その後、環境の残りの部分に展開しましょう。
- **変更を予測しやすく保ちましょう。** 新しいプレビュー機能はデフォルトでオフにされており、テナントがプライベートプレビューに参加していない限り、機能はあなたが指定したときにしかデバイスに届きません。
- **一般公開前に検証してください。** お使いの環境で機能を早めに試し、最終リリースに影響を与える時間があるうちにフィードバックを共有しましょう。

プレビュー機能ページは、MicrosoftのDefender for Endpointの安全な展開手順の一部であり、小規模で意図的に選ばれた範囲の変更を他のデバイスに届く前に検証するのに役立ちます。

### 管理できるプレビュー機能

ここには、Defender for Endpoint のすべてのパブリック プレビュー機能のうち一部のみが表示されます。このページには、この画面で有効または無効にできるパブリック プレビュー機能のみが含まれているためです。

今後、ページにプレビュー機能が追加されていく予定です。 機能が一般に利用可能になると、それを操作することはできなくなります。 通常利用可能とマークされ、後で削除されます。

### 特徴のスコープ設定

ページ上の各機能は2つのスコープのいずれかを使用しています:

- **テナント全体**:この機能はテナント内のすべてのデバイスでオンまたはオフされます。
- **安全な展開チャネル別**:この機能は選択したチャネル内のデバイスでのみ有効になります。 このスコープを使用するには、まずデバイスを安全な展開チャネルに割り当ててください。 詳細については、「[Microsoft Defender更新プログラムの段階的なロールアウト プロセスを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout)」を参照してください。

### Prerequisites

- **設定**&gt;**エンドポイント**&gt;**オプション機能**で、**プレビュー機能**の設定が有効になっています。 プレビュー機能ページはこの設定がオンの時のみ表示されます。
- チャネルごとに対象機能をスコープ化するには、デバイスを安全な展開チャネルに割り当てる必要があります。 機能をチャネルごとにスコープ指定できる場合は、その旨が説明文に記載されます。

### プレビュー機能のオン・オフを切り替えてください

1. [Microsoft Defenderポータル](https://security.microsoft.com)で、&gt;**エンドポイント**&gt;**プレビュー機能**に移動してください。
2. 変更したい機能を見つけてください。
3. 機能をオンまたはオフにしてください。 機能がチャンネル スコープに対応している場合は、機能の適用先となるチャンネルを選択してください。

パブリックプレビュー機能をオンにしたら、その機能のドキュメントで説明されている通りに使ってください。 例えば、埋め込みオフボーディングをオンにした後、「**設定**&gt;**エンドポイント**&gt;**オフボーディング**」に移動し、「**オフボード**」を選択して、オフボーディング キー付きのデプロイメント ツールを生成します。

機能が期待通りに動作しない場合は、最低限の機能要件を満たしていることを確認してください。 もしセーフデプロイメントチャネルを使って機能が展開された場合、Microsoftがそのチャネルでその機能を利用可能にするまで、指定されたチャネルでその機能は見られません。

### 既定の設定

- ページのプレビュー機能は、テナントがその機能のプライベート プレビューに参加していた場合を除き、デフォルトでオフになっています。
- 組織のプライベートプレビュー時に機能を使った場合、その機能はパブリックプレビューに到達するとデフォルトで有効になります。

### このページがプレビュー機能設定とどのように関連しているか

**オプション機能**の**プレビュー機能設定**は、プレビュー機能ページでまだ管理できない公開プレビュー機能を引き続き制御します。 より多くの機能がプレビュー機能ページに移動したら、そこで個別に管理できるようになります。 プレビュー機能ページが一般公開されると、オプション機能でプレビュー機能設定を有効にしていなくても、すべてのテナントが利用可能になります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-profiles-approve-sys-extensions-intune"} -->
## Microsoft Intune で Microsoft Defender for Endpoint の拡張機能を承認する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-profiles-approve-sys-extensions-intune
- Summary: Microsoft Intuneの設定カタログを使って、Microsoft Defender for Endpointで必要なmacOSシステム拡張機能を承認する方法を学びましょう。

管理型macOSデバイス上でMicrosoft Intuneの設定カタログを使って、Microsoft Defender for Endpointで必要なエンドポイントセキュリティおよびネットワーク拡張を承認してください。

この記事の手順はMicrosoft Intuneが必要です。 IntuneはMicrosoft Defender for Endpointの一部ではない別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune を使用していない場合は、[Jamf Pro を使用して Microsoft Defender for Endpoint のシステム拡張機能プロファイルを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-sysext-policies#configure-profiles-with-jamf-pro)を参照してください。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

注:

IntuneのmacOS **拡張機能テンプレート** は、2024年8月のサービスリリース(2408)で非推奨となりました。 テンプレートで作成したポリシーは引き続き動作しますが、新しいポリシーは作成できません。

設定カタログを使ってmacOSのSystem Extensionsペイロードを設定するポリシーを作成します。

### 前提条件

ポリシーを作成する前に、以下の要件を確認してください:

- これらのデバイスは[macOSのMicrosoft Defender for Endpointの前提](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)条件を満たしています。
- デバイスは **Automated Device Enrollment** または **Device Enrollment**を使ってIntuneに登録されます。 詳細については、[登録ガイド: macOS デバイスを Microsoft Intune に登録する](https://learn.microsoft.com/ja-jp/intune/device-enrollment/apple/guide-macos) を参照してください。
- あなたのアカウントにはIntune **ポリシーとプロファイルマネージャー** の役割があります。 詳細は「[Microsoft Intuneの組み込み役割](https://learn.microsoft.com/ja-jp/intune/fundamentals/role-based-access-control/ref-built-in-roles#policy-and-profile-manager)」をご覧ください。

### Intune システム拡張機能ポリシーを構成する

ポリシーは「[Microsoft Intuneの設定カタログを使ってポリシーを作成](https://learn.microsoft.com/ja-jp/intune/device-configuration/settings-catalog/)してください(リンクは新しいウィンドウで開きます)」の指示に従って作成します。

**デバイス | の** **ポリシー**タブでポリシーを作成する際、[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/~/configuration](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/%7E/configuration)のMicrosoft Intune管理センターの設定ページで「**Create**&gt;**New policy**」を選択し、以下の特定の設定をご利用ください:

- **プラットフォーム**: **macOS** を選択します。
- **プロファイルの種類**: **[設定カタログ] を選択します**。

**設定カタログ**ウィザードで、**設定設定**タブのDefender for Endpointシステム拡張設定を追加・設定してください:

1. [ **設定の追加**] を選択します。
2. **設定ピッカー**で検索ボックスに`allowed system`を入力し、**検索を選択します。**
3. カテゴリ **別ブラウズ**の「 **システム構成**&gt;**システム拡張**」を選択します。
4. 次の設定を選択します。

    - **許可されるシステム拡張機能の種類**
    - **許可されるシステム拡張機能**

    [Image: Intune設定ピッカーのスクリーンショットで、「Allowed System Extension Types」と「Allowed System Extensions」を選択しています。]
5. **[設定] ピッカー**を閉じます。
6. **許可されたシステム拡張**の設定:

    1. **「Allowed System Extensions**」セクションで「**+ Edit instance**」を選択してください。
    2. **インスタンス構成**のフライアウトで、以下のバンドル識別子を各ボックスに1つ入力します:
        - `com.microsoft.wdav.epsext`
        - `com.microsoft.wdav.netext`
    3. **チーム識別**子の場合は`UBF8T346G9`を入力してください。
    4. **保存**を選びます。

    [Image: Defender for Endpointのバンドル識別子とチーム識別子を入力した「Conconfigure instance」のフライアウトのスクリーンショットです。]
7. **許可されるシステム拡張タイプ**の設定:

    1. **「Allowed System Extension Types**」セクションで「**+ Edit instance**」を選択します。
    2. インスタンス **の配置**フライアウトで、各ボックスに1つずつ次の値を入力します:
        - `Network`
        - `EndpointSecurity`
    3. **チーム識別**子の場合は`UBF8T346G9`を入力してください。
    4. **保存**を選びます。

    [Image: Network、EndpointSecurity、Microsoftチーム識別子を入力した「Conconfigure instance flyout」のスクリーンショットです。]
8. 両方のエントリが **設定** タブに表示されているか確認してください。

    [Image: 設定タブのスクリーンショットで、「Allowed System Extensions」と「Allowed System Extension Types」が設定済みです。]

**割り当て**タブで、ポリシーを受け取るべきデバイスに割り当てます。 残りのタブを埋めてからポリシーを作成します。

次にターゲットデバイスがチェックインした際には、システム拡張設定が表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-protection-update-schedule-microsoft-defender-antivirus"} -->
## Microsoft Defender ウイルス対策の保護の更新プログラムをスケジュールする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-update-schedule-microsoft-defender-antivirus
- Summary: 保護アップデートのダウンロード日、時間、間隔をスケジュールしてください。

重要

2022 年 3 月の Microsoft Defender エンジン更新プログラム (**1.1.19100.5**) を適用したお客様は、高いリソース使用率 (CPU またはメモリ) が発生した可能性があります。 Microsoft は、以前のバージョンで導入されたバグを解決する更新プログラム (**1.1.19200.5**) をリリースしました。 お客様は、Microsoft Defender ウイルス対策エンジン ビルド **1.1.19200.5** に更新することをお勧めします。 パフォーマンスの問題が完全に修正されるようにするには、ウイルス対策エンジンの更新プログラム 1.1.19200.5 Microsoft Defender適用した後にマシンを再起動することをお勧めします。 詳細については、「 [月単位のプラットフォームとエンジンのバージョン](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#microsoft-defender-antivirus-releases)」を参照してください。

この記事では、Configuration Manager、グループ ポリシー、PowerShell、または WMI を使用して、Microsoft Defender ウイルス対策のスケジュールされた保護更新プログラムを構成する方法について説明します。 Microsoft Defenderウイルス対策を使用すると、更新プログラムを検索してダウンロードするタイミングを決定できます。

エンドポイントの更新プログラムは、次の方法でスケジュールできます。

- 保護更新プログラムにチェックする曜日を指定する
- 保護更新プログラムのチェック間隔の指定
- 保護更新プログラムのチェック時間の指定

また、各エンドポイントが保護更新プログラムをチェックしてダウンロードする時間をランダム化することもできます。 詳細については、「 [スケジュール スキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans)」を参照してください。

### 前提条件

スケジュールされた保護更新プログラムを構成する前に、次の要件が満たされていることを確認してください。

#### サポートされるオペレーティング システム

次のオペレーティング システムがサポートされています。

- Windows

### Configuration Managerを使用して保護更新プログラムをスケジュールする

Configuration Managerを使用して保護の更新をスケジュールするには、次の手順に従います。

1. Microsoft Configuration Manager コンソールで、変更するマルウェア対策ポリシーを開きます (左側のナビゲーション ウィンドウで [**資産とコンプライアンス**] を選択し、ツリーを [**概要**]&gt;、[**Endpoint Protection**&gt;**Antimalware Policies**] に展開します)。
2. [ **セキュリティ インテリジェンスの更新]** セクションに移動します。
3. 特定の時刻に更新プログラムをチェックしてダウンロードするには:

    - **[特定の間隔で Endpoint Protection セキュリティ インテリジェンスの更新プログラムを確認**する]を **0** に設定します。
    - **[Endpoint Protection セキュリティ インテリジェンスの更新プログラムを毎日確認する]** を、更新プログラムを確認する時刻に設定します。
4. 更新プログラムを一定間隔で確認してダウンロードするには、**Check for Endpoint Protection security intelligence updates at a specific interval...** を、更新と更新の間の時間数に設定します。
5. [更新されたポリシーを通常どおりにデプロイ](https://learn.microsoft.com/ja-jp/sccm/protect/deploy-use/endpoint-antimalware-policies#deploy-an-antimalware-policy-to-client-computers)します。

### グループ ポリシーを使用して保護の更新プログラムをスケジュールする

重要

既定では、更新スケジュールの日 (`SignatureScheduleDay`) は "8" (指定されていない日) に設定され、更新チェック間隔 (`SignatureUpdateInterval`) は "0" (無効) に設定されているため、Microsoft Defenderウイルス対策では保護の更新が自動的にスケジュールされません。 `SignatureScheduleDay`または`SignatureUpdateInterval`を有効にすると、その既定値がオーバーライドされます。

グループポリシーを使って保護更新をスケジュールするには、以下の手順を実行してください:

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defender**ウイルス対策&gt;**セキュリティインテリジェンスアップデート**へ進みます。

    Note

    Windows 10 バージョン 2004（2020 年 5 月）より前のグループ ポリシー パスでは、*Windows* Defender Antivirus ではなく、*Microsoft* Defender Antivirus が使用される場合があります。 Windows 10、バージョン1909(2019年11月)以前のグループポリシーパスでは、*Security Intelligence Updates*の代わりに*Signature Updates*が使われる場合があります。 古い名前と新しい名前は同じ保険所在地を指しています。
5. **セキュリティインテリジェンスアップデート**の詳細パネルでは、利用可能な設定は以下の通りです:

    - セキュリティ情報の更新を確認する曜日を指定してください
    - セキュリティインテリジェンスの更新を確認する間隔を指定してください
    - セキュリティインテリジェンスの更新を確認する時間を指定してください

    セキュリティインテリジェンスの更新スケジュール設定を開いて設定するには、以下のいずれかの方法を用いてください。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路に進みます:**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**セキュリティインテリジェンスの更新**。

#### セキュリティインテリジェンス更新日を有効化・設定してください

1. **セキュリティインテリジェンスアップデート**の詳細パネルで「**曜日指定」を開いてセキュリティインテリジェンスアップデートの設定を確認してください**。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **オプション**セクションで**セキュリティインテリジェンスの更新を確認する曜日を指定する**:更新を確認する曜日を選択します。

    完了したら、[ **OK] を選択します**。

#### セキュリティインテリジェンスの更新間隔を有効にし設定してください

1. **セキュリティインテリジェンスアップデート**の詳細パネルで、「**セキュリティインテリジェンスアップデートを確認するための間隔を指定する**」設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **オプション**セクションで**セキュリティインテリジェンスの更新を確認する間隔を指定**してください:更新間隔を分ける時間数を `1` から `24` まで入力してください。

    完了したら、[ **OK] を選択します**。

#### セキュリティインテリジェンスの更新時間を有効にして設定してください

1. **セキュリティインテリジェンスアップデート**の詳細パネルで、「**セキュリティインテリジェンス更新を確認する時間**を指定する」設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **オプション**セクションで**セキュリティインテリジェンスの更新を確認する時間を指定**してください:更新を確認するべき深夜0時以降の分を入力してください。 例えば、午前2時の `120` を入力しましょう。 スケジュールは終点の現地時刻に基づいています。

    完了したら、[ **OK] を選択します**。

### PowerShell コマンドレットを使用して保護の更新プログラムをスケジュールする

次のコマンドレットを使用して、保護の更新チェックの日、時刻、間隔を設定します。

```PowerShell
Set-MpPreference -SignatureScheduleDay
Set-MpPreference -SignatureScheduleTime
Set-MpPreference -SignatureUpdateInterval
```

Microsoft Defender ウイルス対策で PowerShell を使用する方法の詳細については、「[PowerShell コマンドレットを使用して Microsoft Defender ウイルス対策を構成および実行する](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus)」および「[Defender ウイルス対策のコマンドレット](https://learn.microsoft.com/ja-jp/powershell/module/defender/)」を参照してください。

### Windows Management Instrumentation (WMI) を使用して保護更新プログラムをスケジュールする

次のプロパティに対[して **MSFT\_MpPreference** クラスの **Set** メソッド](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/legacy/dn455323%28v=vs.85%29)を使用して、署名の更新スケジュールの日、時刻、間隔を構成します。

```WMI
SignatureScheduleDay
SignatureScheduleTime
SignatureUpdateInterval
```

詳細と許可されるパラメーターについては、次を参照してください。

- [Windows Defender WMIv2 API](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/windows-defender-wmiv2-apis-portal)

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune 向け Microsoft Defender ウイルス対策の macOS のウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux における Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-protection-updates-microsoft-defender-antivirus"} -->
## Microsoft Defender ウイルス対策が更新プログラムを受け取る方法と場所を管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus
- Summary: Microsoft Defender ウイルス対策が保護更新プログラムを受け取る方法のフォールバック順序を管理します。

ウイルス対策の保護を最新の状態に保つことが重要です。 Microsoft Defender ウイルス対策の保護更新プログラムを管理するための次の 2 つのコンポーネントがあります。

- 更新プログラムがダウンロードされる*場所*。および
- 更新プログラムをダウンロードして適用*する場合*

この記事では、更新プログラムをダウンロードする場所を指定する方法について説明します (更新プログラムのダウンロード 元の順序を指定することはフォールバック順序とも呼ばれます)。 [更新プログラムのしくみの概要と、更新プログラムの](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)その他の側面 (更新プログラムのスケジュールなど) を構成する方法については、「Microsoft Defenderウイルス対策の更新プログラムを管理してベースラインを適用する」を参照してください。

重要

Microsoft Defenderウイルス対策セキュリティ インテリジェンスの更新プログラムとプラットフォーム更新プログラムは、Windows Updateを通じて配信され、2019 年 10 月 21 日 (月曜日) から開始され、すべてのセキュリティ インテリジェンス更新プログラムは SHA-2 専用で署名されています。 セキュリティ インテリジェンスを更新するには、SHA-2 をサポートするようにデバイスを更新する必要があります。 詳細については、「[Windows および WSUS の 2019 SHA-2 コード署名サポートの要件](https://support.microsoft.com/servicing/os/windows/2020/09/2019-sha-2-code-signing-support-requirement-for-windows-and-wsus)」を参照してください。

### 前提条件

#### サポートされるオペレーティング システム

次のオペレーティング システムがサポートされています。

- Windows

### 保護の更新ソースのフォールバック順序を理解する

通常、プライマリ ソースから更新プログラムを個別にダウンロードし、その後、ネットワーク構成に基づいて優先度の高い順に他のソースをダウンロードするようにエンドポイントを構成します。 更新プログラムは、指定した順序でソースから取得されます。 現在チェック中の更新ソースからの更新プログラムが古い場合は、フォールバック順序で次に構成された更新ソースがすぐに使用されます。

更新プログラムが発行されると、更新プログラムのサイズを最小限に抑えるためのロジックが適用されます。 ほとんどの場合、最新の更新プログラムと現在インストールされている更新プログラムの違いのみがダウンロードされ、デバイスに適用されます。 差分のセットはデルタと呼*ばれます。* デルタのサイズは、次の 2 つの主な要因によって異なります。

- デバイスの最後の更新からの経過時間。および
- 更新プログラムのダウンロードと適用に使用されるソース

エンドポイントの更新プログラムが古いほど、ダウンロードは大きくなります。 ただし、ダウンロード頻度も考慮する必要があります。 更新スケジュールの頻度が高いほど、ネットワークの使用量が増える一方で、スケジュールの頻度が低いほど、ダウンロードあたりのファイル サイズが大きくなる可能性があります。

エンドポイントが更新プログラムを取得する場所として指定できる場所は 5 つあります。

- [Microsoft更新](https://support.microsoft.com/Windows/Deployment/Updates-Lifecycle/windows-update-faq)
- [Windows Server更新サービス](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus)。 Microsoft Configuration Managerでソフトウェア更新ポイント (SUP) を使用する場合は、共同管理に移行し、オンプレミスの WSUS を更新ソースとして Intune 内部定義更新サーバー オプションを使用できます。
- [Microsoft Configuration Manager](https://learn.microsoft.com/ja-jp/intune/configmgr/core/servers/manage/updates)
- ネットワーク ファイル共有
- [Microsoft Defender ウイルス対策およびその他のMicrosoftマルウェア対策のセキュリティ インテリジェンス更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-update-schedule-microsoft-defender-antivirus)。 ポリシーとレジストリには、このソースが Microsoft Malware Protection Center (MMPC) セキュリティ インテリジェンス (以前の名前) として一覧表示される場合があります。

注:

Intune の内部定義更新サーバー: Microsoft Configuration Manager のソフトウェア更新ポイント (SUP) を使用して Microsoft Defender ウイルス対策の定義更新を取得しており、ブロックされているクライアント デバイスで Windows Update にアクセスする必要がある場合は、共同管理に移行し、エンドポイント保護ワークロードを Intune に移行できます。 Intuneで構成されたマルウェア対策ポリシーには、オンプレミスの Windows Server Update Service (WSUS) を更新ソースとして使用するように設定できる "内部定義更新サーバー" オプションがあります。 この構成は、エンタープライズ組織に対して承認される公式Windows Update (WU) サーバーからの更新プログラムを制御するのに役立ちます。 また、公式の Windows Updates ネットワークへのネットワーク トラフィックをプロキシして保存するのにも役立ちます。 ポリシーとレジストリには、以前の名前である Microsoft マルウェア プロテクション センター (MMPC) セキュリティ インテリジェンスとして表示される場合があります。

Microsoft Update では、最大限の保護を確保するために、迅速なリリースが可能になります。つまり、ダウンロードの頻度が低くなります。 Windows Server Update Service、Microsoft Configuration Manager、Microsoft セキュリティ インテリジェンス更新プログラム、およびプラットフォーム更新プログラム ソースでは、更新プログラムの頻度が低くなります。 したがって、差分パッケージが大きくなり、ダウンロードが大きくなる可能性があります。

プラットフォームの更新とエンジンの更新は、毎月リリースされます。 セキュリティ インテリジェンスの更新プログラムは 1 日に複数回配信されますが、このデルタ パッケージにはエンジンの更新プログラムは含まれません。 [「ウイルス対策セキュリティ インテリジェンスと製品の更新プログラムMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。

重要

[Microsoft Security intelligence page](https://www.microsoft.com/wdsi/defenderupdates) の更新プログラムを、Windows Server Update Service または Microsoft Update に続くフォールバック ソースとして設定している場合、更新プログラムは、現在の更新プログラムが古いと見なされたときにのみ、セキュリティ インテリジェンス更新プログラムおよびプラットフォーム更新プログラムからダウンロードされます。 (既定では、Windows Server Update Service または Microsoft Update サービスから更新プログラムを適用できないのは、連続する 7 日間です)。 ただし、[保護が最新でないとして報告されるまでの日数を設定](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-outdated-endpoints-microsoft-defender-antivirus)できます。

 2019 年 10 月 21 日 (月曜日) から、セキュリティ インテリジェンスの更新プログラムとプラットフォームの更新プログラムは SHA-2 専用で署名されています。 最新のセキュリティ インテリジェンス更新プログラムとプラットフォーム更新プログラムを取得するには、SHA-2 をサポートするようにデバイスを更新する必要があります。 詳細については、「[Windows および WSUS の 2019 SHA-2 コード署名サポートの要件](https://support.microsoft.com/servicing/os/windows/2020/09/2019-sha-2-code-signing-support-requirement-for-windows-and-wsus)」を参照してください。

各ソースには、更新プログラムを発行する頻度に加えて、ネットワークの構成方法に依存する一般的なシナリオがあります。 次の更新ソースの場所とサンプル シナリオでは、各ソースを使用するタイミングについて説明します。

| 場所 | シナリオ例 |
| --- | --- |
| Windows Server Update サービス | Windows Server Update Service を使用して、ネットワークの更新プログラムを管理しています。 |
| Microsoft更新 | エンドポイントを Microsoft Update に直接接続する必要があります。 このオプションは、エンタープライズ ネットワークに不規則に接続するエンドポイントや、Windows Server Update Service を使用して更新プログラムを管理しない場合に便利です。 |
| UNC 共有 | インターネットに接続されていないデバイス (仮想マシン、VM など) があります。 インターネットに接続された VM ホストを使用して、VM が更新プログラムを取得できるネットワーク共有に更新プログラムをダウンロードできます。 仮想デスクトップ インフラストラクチャ (VDI) 環境でファイル共有を使用する方法については、VDI [展開ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-vdi-microsoft-defender-antivirus) を参照してください。 プラットフォームの更新プログラムは、この方法を使用してデプロイすることもできます。 |
| Microsoft 構成マネージャー | Microsoft Configuration Managerを使用してエンドポイントを更新しています。 |
| Microsoft Defender ウイルス対策およびその他の Microsoft マルウェア対策 (旧称 MMPC) のセキュリティ インテリジェンス更新プログラムとプラットフォーム更新プログラム | [SHA-2 をサポートするようにデバイスが更新されていることを確認します](https://support.microsoft.com/servicing/os/windows/2020/09/2019-sha-2-code-signing-support-requirement-for-windows-and-wsus)。 Microsoft Defenderウイルス対策セキュリティ インテリジェンスとプラットフォームの更新プログラムは、Windows Update経由で配信されます。 2019 年 10 月 21 日の時点で、セキュリティ インテリジェンスの更新プログラムとプラットフォームの更新プログラムは SHA-2 専用で署名されています。 最近の感染への対処のため、または[VDI 展開](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-vdi-microsoft-defender-antivirus)向けの堅牢なベース イメージの用意に役立てるために、最新の保護更新プログラムをダウンロードしてください。 セキュリティ インテリジェンスの更新ソースは、プライマリ ソースではなく、最終的なフォールバック ソースとしてのみ使用する必要があります。 これは、保護が[古いものとして報告される前の設定された日数](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-outdated-endpoints-microsoft-defender-antivirus#set-the-number-of-days-before-protection-is-reported-as-out-of-date)の間に、Windows Server Update Services または Microsoft Update から更新プログラムをダウンロードできない場合にのみ使用されます。 |

グループ ポリシー、Microsoft Configuration Manager、PowerShell コマンドレット、WMI で更新ソースを使用する順序を管理できます。

重要

Windows Server Update Service をダウンロード場所として設定する場合は、場所の指定に使用する管理ツールに関係なく、更新プログラムを承認する必要があります。 Windows Server Update Service を使用して自動承認ルールを設定できます。これは、更新プログラムが少なくとも 1 日に 1 回届く場合などに役立ちます。 自動承認規則を構成する手順については、[スタンドアロン Windows Server Update Service でのエンドポイント保護の更新プログラムの同期](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/endpoint-definitions-wsus#to-synchronize-endpoint-protection-definition-updates-in-standalone-wsus)に関するページを参照してください。

この記事の手順では、最初に順序を設定する方法と、更新ポリシーでファイル共有ソースが有効になっている場合に Windows ファイル サーバー - **ファイル共有**オプションを設定する方法について説明します。

### グループ ポリシーを使用して更新プログラムの場所を管理する

グループ ポリシーを使用して更新プログラムの場所を構成するには、次の手順を実行します。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defender**ウイルス対策&gt;**セキュリティインテリジェンスアップデート**へ進みます。

    注:

    Windows 10 バージョン 2004（2020 年 5 月）より前のグループ ポリシー パスでは、*Windows* Defender Antivirus ではなく、*Microsoft* Defender Antivirus が使用される場合があります。 Windows 10、バージョン1909(2019年11月)以前のグループポリシーパスでは、*Security Intelligence Updates*の代わりに*Signature Updates*が使われる場合があります。 古い名前と新しい名前は同じ保険所在地を指しています。
5. **セキュリティインテリジェンスアップデート**の詳細パネルでは、利用可能な設定は以下の通りです:

    - セキュリティインテリジェンス更新のダウンロードソースの順序を定義してください
    - セキュリティインテリジェンスの更新をダウンロードするためのファイル共有を定義する

    セキュリティインテリジェンス更新ソース設定を開いて設定するには、以下のいずれかの方法を用いてください。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路に進みます:**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**セキュリティインテリジェンスの更新**。

#### セキュリティインテリジェンス更新ソースの命令を有効にし設定する

1. **セキュリティインテリジェンスアップデート**の詳細パネルで、「**ダウンロードのソースの順序を定義**」設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **オプション**セクションで**セキュリティインテリジェンス更新のダウンロード先の順序を定義**してください:更新情報源を1本のパイプ(`|`)で区切って連絡すべき順に入力してください。 利用可能な値は `InternalDefinitionUpdateServer`、 `MicrosoftUpdateServer`、 `MMPC`、 `FileShares`です。 たとえば、「 `InternalDefinitionUpdateServer|MicrosoftUpdateServer|MMPC` 」のように入力します。

    [Image: セキュリティインテリジェンスの更新ソースの順序を定義するグループポリシー設定のスクリーンショットです。]

    完了したら、[ **OK] を選択します**。

#### セキュリティインテリジェンス更新ファイル共有の有効化と設定

1. **セキュリティインテリジェンスアップデート**の詳細パネルで、「**セキュリティインテリジェンスアップデートのダウンロード用ファイル共有**」設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **オプション**セクションで**セキュリティインテリジェンス更新のダウンロード用ファイル共有を定義**します:ファイル共有ソースを、連絡すべき順に入力し、1本のパイプ(`|`)で区切ってください。 各パスには [標準的なUNC記法](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-dtyp/62e862f4-2a51-452e-8eeb-dc4ff5ee33cc) を使いましょう。 たとえば、「 `\\WindowsFileServer\share-name\object-name|\\host-name2\share-name\object-name` 」のように入力します。

    パスを入力しない場合、VM が更新プログラムをダウンロードすると、ファイル共有ソースはスキップされます。

    完了したら、[ **OK] を選択します**。

### Microsoft Configuration Managerを使用して更新場所を管理する

Microsoft Configuration Manager (Current Branch) の構成の詳細については、「[Endpoint Protection のセキュリティ インテリジェンス更新プログラムを構成する](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/endpoint-definition-updates)」を参照してください。

### PowerShell コマンドレットを使用して更新プログラムの場所を管理する

更新の順序を設定するには、次の PowerShell コマンドレットを使用します。

```PowerShell
Set-MpPreference -SignatureFallbackOrder "LOCATION|LOCATION|LOCATION|LOCATION"
Set-MpPreference -SignatureDefinitionUpdateFileSharesSource "\\UNC\PATH1|\\UNC\PATH2"
```

詳細については、次の記事を参照してください。

- [Set-MpPreference -SignatureFallbackOrder](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference)
- [Set-MpPreference -SignatureDefinitionUpdateFileSharesSource](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference#-signaturedefinitionupdatefilesharessources)
- [PowerShell コマンドレットを使用して Microsoft Defender ウイルス対策を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus)
- [Defender ウイルス対策コマンドレット](https://learn.microsoft.com/ja-jp/powershell/module/defender/index)

### Windows Management Instrumentation (WMI) を使用して更新プログラムの場所を管理する

次のプロパティには、[**MSFT\_MpPreference** クラスの **Set** メソッド](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/legacy/dn455323%28v=vs.85%29)を使用します。

```WMI
SignatureFallbackOrder
SignatureDefinitionUpdateFileSharesSource
```

詳細については、次の記事を参照してください。

- [Windows Defender WMIv2 API](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/windows-defender-wmiv2-apis-portal)

### モバイル デバイス管理 (MDM) を使用して更新プログラムの場所を管理する

MDM の構成に関する詳細については、「[ポリシー CSP - Defender/SignatureUpdateFallbackOrder](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#defender-signatureupdatefallbackorder) 」を参照してください。

### Microsoft 以外のベンダーを使用している場合はどうすればよいですか?

この記事では、Microsoft Defender ウイルス対策の更新プログラムを構成および管理する方法について説明します。 ただし、Microsoft 以外のベンダーを雇ってこれらのタスクを実行できます。

たとえば、Contoso が Fabrikam を採用して、Microsoft Defender ウイルス対策を含むセキュリティ ソリューションを管理したとします。 Fabrikam は通常、[Windows Management Instrumentation](https://learn.microsoft.com/ja-jp/defender-endpoint/use-wmi-microsoft-defender-antivirus)、[PowerShell コマンドレット](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus)、または [Windows コマンドライン](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus)を使用してパッチと更新プログラムを展開します。

注:

Microsoft では、Microsoft Defender ウイルス対策を管理するためのサードパーティ ソリューションをテストしません。

### セキュリティ インテリジェンス用の UNC 共有を作成する

Windows ファイル サーバーで、スケジュールされたタスクを使用して Microsoft Malware Protection Center (MMPC) サイトからセキュリティ インテリジェンスをダウンロードするように UNC (汎用名前付け規則) ネットワーク ファイル共有 (マップされたドライブとも呼ばれます) を設定します。

1. 共有をプロビジョニングして更新プログラムをダウンロードするシステムで、スクリプトのフォルダーを作成します。

    ```cmd
    Start, CMD (Run as admin)
    MD C:\Tool\PS-Scripts\
    ```
2. 署名の更新用のフォルダーを作成します。

    ```cmd
    MD C:\Temp\TempSigs\x64
    MD C:\Temp\TempSigs\x86
    ```
3. [PowerShell ギャラリーの SignatureDownloadCustomTask パッケージ](https://www.powershellgallery.com/packages/SignatureDownloadCustomTask/1.4)から PowerShell スクリプトをダウンロードします。
4. [ **手動ダウンロード] を選択します**。
5. **raw nupkg ファイルをダウンロード** を選択します。
6. ファイルを抽出します。
7. 前に作成したフォルダーにファイル `SignatureDownloadCustomTask.ps1` をコピー `C:\Tool\PS-Scripts\` 。
8. コマンド ラインを使用して、スケジュールされたタスクを設定します。

    注:

    更新プログラムには、完全とデルタの 2 種類があります。

    - x64 デルタの場合:

        ```powershell
        Powershell (Run as admin)
        
        C:\Tool\PS-Scripts\
        
        ".\SignatureDownloadCustomTask.ps1 -action create -arch x64 -isDelta $true -destDir C:\Temp\TempSigs\x64 -scriptPath C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1 -daysInterval 1"
        ```
    - x64 完全の場合:

        ```powershell
        Powershell (Run as admin)
        
        C:\Tool\PS-Scripts\
        
        ".\SignatureDownloadCustomTask.ps1 -action create -arch x64 -isDelta $false -destDir C:\Temp\TempSigs\x64 -scriptPath C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1 -daysInterval 1"
        ```
    - x86 デルタの場合:

        ```powershell
        Powershell (Run as admin)
        
        C:\Tool\PS-Scripts\
        
        ".\SignatureDownloadCustomTask.ps1 -action create -arch x86 -isDelta $true -destDir C:\Temp\TempSigs\x86 -scriptPath C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1 -daysInterval 1"
        ```
    - x86 フルの場合:

        ```powershell
        Powershell (Run as admin)
        
        C:\Tool\PS-Scripts\
        
        ".\SignatureDownloadCustomTask.ps1 -action create -arch x86 -isDelta $false -destDir C:\Temp\TempSigs\x86 -scriptPath C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1 -daysInterval 1"
        ```

    注:

    スケジュールされたタスクが作成されると、タスク スケジューラの `Microsoft\Windows\Windows Defender` で確認できます。
9. 各タスクを手動で実行し、次のフォルダーにデータ (`mpam-d.exe`、 `mpam-fe.exe`、 `nis_full.exe`) があることを確認します (異なる場所を使用する場合があります)。

    - `C:\Temp\TempSigs\x86`
    - `C:\Temp\TempSigs\x64`

    スケジュールされたタスクが失敗した場合は、次のコマンドを実行します。

    ```cmd
     C:\windows\system32\windowspowershell\v1.0\powershell.exe -NoProfile -executionpolicy allsigned -command "&\"C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1\" -action run -arch x64 -isDelta $False -destDir C:\Temp\TempSigs\x64"
    
     C:\windows\system32\windowspowershell\v1.0\powershell.exe -NoProfile -executionpolicy allsigned -command "&\"C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1\" -action run -arch x64 -isDelta $True -destDir C:\Temp\TempSigs\x64"
    
     C:\windows\system32\windowspowershell\v1.0\powershell.exe -NoProfile -executionpolicy allsigned -command "&\"C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1\" -action run -arch x86 -isDelta $False -destDir C:\Temp\TempSigs\x86"
    
     C:\windows\system32\windowspowershell\v1.0\powershell.exe -NoProfile -executionpolicy allsigned -command "&\"C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1\" -action run -arch x86 -isDelta $True -destDir C:\Temp\TempSigs\x86"
    ```

    注:

    スケジュールされたタスクは `-ExecutionPolicy AllSigned`を使用して PowerShell を起動するため、タスクは SYSTEM アカウントで非対話形式で実行されます。 まだ信頼済みとして分類されていない発行元からの署名済みスクリプトが初めて検出されると、PowerShell に表示される `Do you want to run software from this untrusted publisher?` プロンプトに応答できません。 `SignatureDownloadCustomTask.ps1`の最初の実行は、`UnauthorizedAccess` エラーで失敗する可能性があります。

    スケジュールされたタスク (または後で示す回復コマンド) を実行する前に、 `SignatureDownloadCustomTask.ps1`の署名に使用する Authenticode コード署名証明書をエクスポートし、ローカル コンピューターの信頼された発行元の証明書ストアにインポートします。

    または、グループ ポリシーが使用可能な環境で、証明書を**コンピューターの構成**&gt;**ポリシー**&gt;&gt;&gt;&gt;。 詳細については、「[about_Execution_Policies](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.core/about/about_execution_policies)」と「[about_Signing](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.core/about/about_signing)」を参照してください。
10. `C:\Temp\TempSigs`を指す共有を作成します (たとえば、`\\server\updates`)。

    注:

    少なくとも、認証されたユーザーには "読み取り" アクセス権が必要です。 この要件は、ドメイン コンピューター、共有、NTFS (セキュリティ) にも適用されます。
11. ポリシーの共有場所として、その共有フォルダーを設定します。

    注:

    パスに x64 (または x86) フォルダーを追加しないでください。 `MpCmdRun.exe` プロセスによって自動的に追加されます。

### UNC 共有を使用してプラットフォーム更新プログラムを有効にする

UNC 共有を使用してプラットフォームの更新を有効にするには、KB4052623をダウンロードし、 `updateplatform.exe`としてアーキテクチャ フォルダーにコピーします。 `updateplatform.exe` ファイルは毎月更新され、毎月手動で置き換える必要があります。

KB4052623は、次のアーキテクチャで使用できます。

- [x86](https://go.microsoft.com/fwlink/?LinkID=870379&amp;clcid=0x409&amp;arch=x86)
- [amd64](https://go.microsoft.com/fwlink/?LinkID=870379&amp;clcid=0x409&amp;arch=x64)
- [arm64](https://go.microsoft.com/fwlink/?LinkID=851034&amp;clcid=0x409&amp;arch=arm64)

**構造体の例**:

```dos
[UNC Share]\
    x86\
       mpam-fe.exe
       mpam-d.exe
       updateplatform.exe
    x64\
       mpam-fe.exe
       mpam-d.exe
       updateplatform.exe
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-suppression-rules"} -->
## Microsoft Defender for Endpoint の抑制ルールを管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-suppression-rules
- Summary: 抑制ルールを使用して、ポータルにアラートが表示されないようにすることが必要になる場合があります。 Microsoft Defender for Endpointで抑制ルールを管理する方法について説明します。

ポータルにアラートが表示されないようにする必要がある場合があります。 organizationの既知のツールやプロセスなど、無害であることが知られている特定のアラートに対して抑制ルールを作成できます。 アラートを抑制する方法の詳細については、「アラートの [抑制](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#manage-alerts)」を参照してください。

すべての抑制ルールの一覧を表示し、1 か所で管理できます。 アラート抑制ルールをオンまたはオフにすることもできます。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

1. セキュリティ管理者またはグローバル管理者ロールが割り当てられているアカウントを使用して、[Microsoft Defender ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077139)にサインインします。
2. ナビゲーション ウィンドウで、 **設定**&gt;**Endpoints**&gt;**Rules**&gt;**Alert 抑制を**選択します。 organizationのユーザーが作成した抑制ルールの一覧が表示されます。
3. ルール名の横にある [チェック] ボックスをクリックして、ルールを選択します。
4. [**ルールの有効化]、[ルールの** **編集]**、または **[ルールの削除] をクリックします**。 ルールに変更を加える場合、これらのアラートが新しい条件と一致するかどうかに関係なく、ルールが既に抑制しているアラートを解放することを選択できます。

### 抑制ルールの詳細を表示する

抑制ルールの詳細を表示するには、次の手順を実行します。

1. ナビゲーション ウィンドウで、 **設定**&gt;**Endpoints**&gt;**Rules**&gt;**Alert 抑制を**選択します。 organizationのユーザーが作成した抑制ルールの一覧が表示されます。
2. ルール名を選択します。 ルールの詳細が表示されます。 状態、スコープ、アクション、一致するアラートの数、作成者、ルールが作成された日付などのルールの詳細が表示されます。 関連するアラートとルールの条件を表示することもできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-sys-extensions-manual-deployment"} -->
## デプロイの手動方法を使用してシステム拡張機能を管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-sys-extensions-manual-deployment
- Summary: システム拡張機能を手動で承認し、アクセシビリティとフル ディスク アクセスのアクセス許可を付与し、macOS でMicrosoft Defender for Endpointの通知を有効にします。

モバイル デバイス管理 (MDM) ソリューションを使用せずに macOS にMicrosoft Defender for Endpointを展開する場合は、システム拡張機能を手動で承認し、必要なアクセス許可を付与する必要があります。 この記事では、macOS 管理者に対して、システム拡張機能の承認、アクセシビリティとフル ディスク アクセスのアクセス許可の付与、通知の有効化、正常な展開状態の確認について説明します。

### 手動デプロイを使用してシステム拡張機能とアクセス許可を構成する

#### システム拡張機能を手動で承認する

次のスクリーンショットに表示されるプロンプトが表示される場合があります。

[Image: システム拡張機能がプロンプト画面をブロックしました。]

1. [**OK**] を選択します。 次のスクリーンショットに示すように、2 番目のプロンプトが表示される場合があります。

    [Image: システム拡張機能がブロックされていることに関する 2 番目のプロンプト。]
2. この 2 番目のプロンプト画面で、[ **OK] を選択します**。 次のスクリーンショットに示すように、[ **インストールが成功しました**] という通知メッセージが表示されます。

    [Image: インストールに成功した通知メッセージを表示する画面。]
3. [ **インストールに成功しました** ] という通知メッセージが表示された画面で、[ **OK] を選択します**。 次の画面に戻ります。

    [Image: x 記号を含むMicrosoft Defender for Endpoint メニュー。]
4. メニュー バーから、シールドの **x** 記号を選択します。 次のスクリーンショットに示すオプションが表示されます。

    [Image: シールドの x 記号をクリックした画面。]
5. [ **必要なアクション] を選択します**。 次の画面が表示されます。

    [Image: [修正] ボタンを含む [ウイルス & 脅威保護] 画面。]
6. **[ウイルスと脅威の防止**] 画面の右上隅にある [**修正**] を選択します。 次のスクリーンショットに示すように、プロンプトが表示されます。

    [Image: [ウイルス & 脅威保護] 画面のプロンプト ダイアログ ボックス。]
7. パスワードを入力し、[ **OK] を選択します**。
8. [ [Image: システム環境設定] アイコンを選択します。]

    [ **システム環境設定]** 画面が表示されます。

    [Image: [システム環境設定] 画面。]
9. [ **セキュリティ & プライバシー]** を選択します。 [ **セキュリティ & プライバシー** ] 画面が表示されます。

    [Image: [セキュリティ & プライバシー] 画面。]
10. [ **ロックをクリックして変更を加える] を選択します**。 次のスクリーンショットに示すように、プロンプトが表示されます。

    [Image: [セキュリティ & プライバシー] 画面のプロンプト。]
11. パスワードを入力し、[ **ロック解除**] をクリックします。 次の画面が表示されます。

    [Image: [ロック解除] をクリックすると表示される画面。]
12. **一部のソフトウェア システムは、使用する前に確認が必要です** の横にある **詳細** を選択します。

    [Image: [詳細] をクリックすると表示される画面。]
13. 両方の**Microsoft Defender**チェックボックスをオンにして、[**OK] を選択します**。 次のスクリーンショットに示すように、2 つのポップアップ画面が表示されます。

    [Image: 両方のチェック ボックスをオンにするときに表示されるポップアップ。]
14. **[Microsoft Defender] [ネットワーク コンテンツをフィルター処理する**] ポップアップ画面で、[許可] を選択**します**。
15. 変更を行**うMicrosoft Defender**ポップアップ画面で、パスワードを入力し、[**OK] を選択します**。

`systemextensionsctl list`を実行すると、登録されているシステム拡張機能を示す次のスクリーンショットのような出力が表示されます。

[Image: systemextensionsdcl リストを実行した結果の画面。]

#### アクセシビリティのアクセス許可を手動で付与する

Microsoft Defenderへのアクセシビリティ アクセスを付与するには、次の手順を実行します。

1. [ **セキュリティ & プライバシー** ] 画面で、[ **プライバシー** ] タブを選択します。

    [Image: [プライバシー] タブ。]
2. 左側 **の** ナビゲーション ウィンドウから [アクセシビリティ] を選択し、[ **+**] を選択します。

    [Image: [アクセシビリティ] メニュー項目と [プラス] アイコン。]
3. [ファイルの選択] ダイアログで、画面の左側にある **[お気に入り**] ウィンドウから [**アプリケーション**] を選択します。**[Microsoft Defender**] を選択し、画面の右下にある [**開く**] を選択します。

    [Image: アプリケーションとMicrosoft Defenderを選択するプロセス。]
4. **[アクセシビリティ**] ボックスの一覧で、[**Microsoft Defender**] チェック ボックスをオンにします。

    [Image: [Microsoft Defender] チェック ボックスをオンにします。]

#### フル ディスク アクセスを手動で許可する

次の手順を実行して、Microsoft Defenderへのフル ディスク アクセスを許可します。

1. [ **セキュリティ & プライバシー** ] 画面で、[ **プライバシー** ] タブを選択します。
2. 左側のナビゲーション ウィンドウで [ **フル ディスク アクセス** ] を選択し、[ **ロック** ] アイコンを選択します。

    [Image: メニューの [フル ディスク アクセス] オプションと [ロック] アイコン。]
3. Microsoft Defender拡張機能に完全なディスク アクセスがあることを確認します。そうでない場合は、[Microsoft Defender] チェック ボックスを**チェック**します。

    [Image: [MD] チェック ボックスをオンにします。]

#### 通知を手動で有効にする

Microsoft Defenderの通知を有効にするには、次の手順に従います。

1. **[システム環境設定]** ホーム画面で、[通知] を選択**します**。

    [Image: [システム環境設定] 画面の [通知] オプション。]

    **[通知]** 画面が表示されます。
2. 左側のナビゲーション ウィンドウから **[Microsoft Defender**] を選択します。
3. [ **通知を許可] オプションを** 有効にして、[アラート] を選択 **します**。 それ以上の変更は必要ありません。その他の通知設定はすべて既定値のままにします。

    [Image: [通知] 画面Microsoft Defenderオプションを選択します。]

#### 正常なシステム状態を確認する

##### mdatp の正常性出力結果を確認する

手動デプロイの手順を完了したら、ターミナルで`mdatp health`を実行して、Microsoft Defender for Endpointが正しく実行されていることを確認します。 次のスクリーンショットは、正常な出力の例を示しています。 正常なシステムでは、リアルタイム保護が有効になり、定義が最新の状態になり、システム拡張機能がアクティブになります。

[Image: mdatp の正常性出力画面。]

##### システム拡張機能を確認する

ターミナルで、次のコマンドを実行して、システム拡張機能をチェックします。

`systemextensionsctl list`

次のスクリーンショットは、正常なシステムでの `systemextensionsctl list` の予想される出力を示しています。

[Image: システム拡張機能をチェックするコマンド。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-sys-extensions-using-jamf"} -->
## Jamf Proを使ってMicrosoft Defender for Endpointのシステム拡張を設定する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-sys-extensions-using-jamf
- Summary: Jamf Proを使ってmacOS上でMicrosoft Defender for Endpointのフルディスクアクセス、システム拡張、ネットワーク拡張を設定してください。

macOS版のMicrosoft Defender for Endpointは、Full Disk Access、システム拡張、ネットワーク拡張のための設定プロファイルが必要です。 ペイロードを手動で再作成するのではなく、Microsoftが管理するプロファイルと現在のJamf Proアップロード手順を使用してください。

Jamf ProはDefender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていない別の製品です。 これらの手順を利用するには、組織が別のJamf Proサブスクリプションを必要とします。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。 もし組織でJamf Proを使用していない場合は、Microsoft [IntuneでDefender for Endpointを展開](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune)するか、[他のモバイルデバイス管理(MDM)ソリューションを利用する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm)ことができます。

Important

Microsoftは統合シナリオをサポートするためにJamf Proに関する情報を提供していますが、このサードパーティ製品に対するトラブルシューティングサポートは提供していません。 Jamf Pro特有の問題については、Jamfサポートまでお問い合わせください。

### 前提条件

必要なプロファイルを設定する前に、[macOSのEndpoint版Defenderの前提](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)条件を確認してください。 Jamf Proアカウントがコンピュータの設定プロファイルをアップロードし、スコープできるか確認してください。

### Jamf Proでシステム拡張を設定する

管理されているJamf Pro展開記事には、現在のプロファイルダウンロード、Defender固有の識別子、Jamfのドキュメントリンクが含まれています。

#### フルディスクアクセスの許可

[ステップ6:Microsoft Defender for Endpointにフルディスクアクセスを付与](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies#step-6-grant-full-disk-access-to-microsoft-defender-for-endpoint)してください。 現在のプロファイルでは、`com.microsoft.dlp.daemon`を含むすべての必要なDefenderコンポーネントへのアクセスが許可されています。

#### システム拡張を承認してください

[ステップ7:Microsoft Defender for Endpointのシステム拡張を承認](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies#step-7-approve-system-extensions-for-microsoft-defender-for-endpoint)する。 このプロファイルは、Microsoft Team ID `UBF8T346G9` を使用して、エンドポイントセキュリティおよびネットワークのシステム拡張機能を許可します。

#### ネットワーク拡張の設定

[ステップ8を踏みます:ネットワーク拡張の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies#step-8-configure-network-extension)。 現在のMicrosoft管理されている`netfilter.mobileconfig`プロファイルと、そのセクションからリンクされている現在のJamf Pro構成プロファイルアップロード手順を使用してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/manage-updates-mobile-devices-vms-microsoft-defender-antivirus"} -->
## Microsoft Defender ウイルス対策によるモバイル デバイスの更新方法を定義する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/manage-updates-mobile-devices-vms-microsoft-defender-antivirus
- Summary: Microsoft Defender更新プログラムのフォールバックやバッテリ電源の設定など、モバイル デバイスと VM のMicrosoftウイルス対策保護の更新動作を構成します。

この記事では、モバイル デバイスと仮想マシン (VM) のMicrosoft Defenderウイルス対策の更新設定を構成して、更新中のパフォーマンスへの影響を軽減する方法について説明します。 モバイル デバイスと VM では、更新プログラムによるパフォーマンスの影響を受けないように、より多くの構成が必要になる場合があります。

Microsoft Defender ウイルス対策の場合、モバイル デバイスと VM では、次の 2 つの更新関連の設定が特に役立ちます。

- WSUS 接続のないモバイル コンピューターで Microsoft Update にオプトインする
- バッテリ電源で実行しているときにセキュリティ インテリジェンスの更新を防止する

これらの状況では、次の記事も役立つ場合があります。

- [スケジュールされたスキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans)
- [最新でないエンドポイント用の更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-outdated-endpoints-microsoft-defender-antivirus)
- [仮想デスクトップ インフラストラクチャ (VDI) 環境での Microsoft Defender ウイルス対策の展開ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-vdi-microsoft-defender-antivirus)

### 前提条件

この記事で説明する更新設定を構成する前に、環境が次の要件を満たしていることを確認してください。

#### サポートされるオペレーティング システム

次のオペレーティング システムがサポートされています。

- Windows

### WSUS 接続のないモバイル コンピューターで Microsoft Update にオプトインする

Microsoft Update を使用すると、Microsoft Defenderウイルス対策を実行しているモバイル デバイスのセキュリティ インテリジェンスを、企業ネットワークに接続していない場合や WSUS 接続がない場合に最新の状態に保つことができます。

Microsoft更新プログラムにオプトインすると、WSUS が Microsoft Update をオーバーライドするように設定されている場合でも、(Microsoft Update を介して) 保護更新プログラムをデバイスに配信できることを意味します。

モバイル デバイスで Microsoft Update をオプトインするには、次のいずれかの方法があります。

- グループ ポリシーを使用して設定を変更します。
- VBScript を使用してスクリプトを作成し、ネットワーク内の各コンピューターでスクリプトを実行します。
- **[設定]** メニューを使用して、ネットワーク上のすべてのコンピューターを手動でオプトインします。

#### グループ ポリシーを使用して Microsoft Update をオプトインする

グループ ポリシーを使用して Microsoft Update を有効にするには、次の手順を実行します。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defender**ウイルス対策&gt;**セキュリティインテリジェンスアップデート**へ進みます。

    Note

    Windows 10 バージョン 2004（2020 年 5 月）より前のグループ ポリシー パスでは、*Windows* Defender Antivirus ではなく、*Microsoft* Defender Antivirus が使用される場合があります。 Windows 10、バージョン1909(2019年11月)以前のグループポリシーパスでは、*Security Intelligence Updates*の代わりに*Signature Updates*が使われる場合があります。 古い名前と新しい名前は同じ保険所在地を指しています。
5. **セキュリティインテリジェンスアップデート**の詳細パネルで、「**Microsoft Updateからセキュリティインテリジェンスアップデートを許可**」設定を開きます。 設定を開くには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。
6. 開いた設定ウィンドウで、[ **有効]** を選択し、[ **OK]** を選択します。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路に進みます:**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**セキュリティインテリジェンスの更新**。

#### VBScript を使用して Microsoft Update をオプトインする

次のプロセスを使用して、デバイスを Microsoft Update にオプトインする VBScript を作成して実行します。

1. VBScript を作成するには、MSDN の記事 [「Microsoft Update へのオプトイン」の](https://learn.microsoft.com/ja-jp/windows/win32/wua_sdk/opt-in-to-microsoft-update) 手順を使用します。
2. ネットワーク内の各コンピューターで作成した VBScript を実行します。

#### Microsoft Update を手動でオプトインする

Microsoft Update にデバイスを手動でオプトインするには、次の手順を実行します。

1. オプトインするコンピューターの設定にある**更新とセキュリティ**で、**Windows Update**を開きます。
2. [ **詳細オプション] を選択します** 。
3. **[Windows の更新時に他の Microsoft 製品の更新プログラムを提供する**] チェック ボックスをオンにします。

### バッテリ電源で実行しているときにセキュリティ インテリジェンスの更新を防止する

PC が有線電源に接続されている場合にのみ保護更新プログラムをダウンロードするように、Microsoft Defenderウイルス対策を構成できます。

#### グループ ポリシーを使用して、バッテリ電源のセキュリティ インテリジェンスの更新を防止する

デバイスがバッテリ電源で実行されているときにセキュリティ インテリジェンスの更新を防ぐには、次の手順を実行します。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defender**ウイルス対策&gt;**セキュリティインテリジェンスアップデート**へ進みます。

    Note

    Windows 10 バージョン 2004（2020 年 5 月）より前のグループ ポリシー パスでは、*Windows* Defender Antivirus ではなく、*Microsoft* Defender Antivirus が使用される場合があります。 Windows 10、バージョン1909(2019年11月)以前のグループポリシーパスでは、*Security Intelligence Updates*の代わりに*Signature Updates*が使われる場合があります。 古い名前と新しい名前は同じ保険所在地を指しています。
5. **セキュリティインテリジェンスアップデート**の詳細パネルで、「**バッテリー電源稼働時にセキュリティインテリジェンスアップデートを許可**」設定を開きます。 設定を開くには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路に進みます:**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**セキュリティインテリジェンスの更新**。

1. 開いた設定ウィンドウで [ **無効**] を選択し、[ **OK] を選択します**。

**[バッテリ電源で実行しているときにセキュリティ インテリジェンス更新プログラムを許可**する] を無効にすると、PC のバッテリ電源がオンのときに保護更新プログラムがダウンロードされなくなります。

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune 向け Microsoft Defender ウイルス対策の macOS のウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux における Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mdav-scan-best-practices"} -->
## Microsoft Defenderウイルス対策のフル スキャンに関する考慮事項とベスト プラクティス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mdav-scan-best-practices
- Summary: Microsoft Defenderウイルス対策でフル スキャンを使用するタイミングと方法について説明します。

この記事では、Microsoft Defender for Endpointで完全なウイルス対策スキャンを実行するための考慮事項とベスト プラクティスについて説明します。 この記事では、スキャンのパフォーマンスに影響を与える要因について説明し、リソース消費の増加によって保護効果が向上するシナリオについて説明します。

### 概要

Defender for Endpoint の[リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-protection-features-microsoft-defender-antivirus)は、マルウェアの感染をリアルタイムで検出して停止するために、コンピューターを継続的にスキャンする機能です。 ヒューリスティックおよび動作ベースの検出方法を使用して、デバイス上のアクティビティを監視し、発生した脅威から保護します。 スケジュールされたスキャンに関する推奨事項は、クイック スキャンと Always-on リアルタイム保護と [クラウド保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)を組み合わせて構成することです。この組み合わせにより、システムレベルとカーネル レベルのマルウェアから始まるマルウェアに対して強力なカバレッジが提供されます。 この構成は既定の構成です。 一般に、フル スキャンをスケジュールする必要はなく、ほとんどのユーザーは手動でフル スキャンを実行する必要はありません (「 [クイック スキャン、フル スキャン、およびカスタム スキャンの比較](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans#comparing-the-quick-scan-full-scan-and-custom-scan)」を参照してください)。

ただし、組織固有の要件を満たすために、フルスキャンを実行する必要がある場合があります。 フル スキャンはクイック スキャンから始まり、マウントされているすべての固定およびリムーバブル ネットワーク ドライブのシーケンシャル ファイル スキャンを続行します。 フル スキャンは、コンテンツ ボリューム、コンテンツの種類、スキャンを実行するために割り当てられている Microsoft Defenderリソースに応じて、数時間から数日かかることがあります (「[スケジュールされたクイック スキャンまたは完全なMicrosoft Defenderウイルス対策スキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans)」を参照してください)。 スキャンのパフォーマンスはファイル サイズの関数のみでなく、主にコンテンツの種類と複雑さによって決まります。

### 前提条件

#### サポートされるオペレーティング システム

- Windows

### 保護効率とパフォーマンスへの影響

保護とシステム リソースの使用にはトレードオフが伴います。 デバイスのパフォーマンスは、環境に大きく依存します。 複雑なコンテンツが多いデバイスでフル スキャンを実行すると、完了までの時間が長くなるのは当然です。 次の表は、保護効率を向上させるために、より多くのシステム リソースを使用することを決定したシナリオをまとめたものです。

| 設定 | 既定値 | 詳細 |
| --- | --- | --- |
| アーカイブ/コンテナ（たとえば、ISO など）スキャン | `Enabled` | Microsoft Defenderウイルス対策は、1 つのオブジェクトのスキャン時間を最小限に抑えるように最適化されています。 コンテナーには多数のオブジェクトが含まれている場合があり、コンテナー内の項目を抽出するオーバーヘッドのために、それらをスキャンするのに予想以上に時間がかかる場合があります。 |
| アーカイブ スキャンの最大サイズ | `Unlimited` |  |
| マップされたネットワーク (UNC、SMB、CIFS など) | `Enabled` | 既定では、Microsoft Defenderウイルス対策では、マップされたネットワーク ドライブがスキャンされます。 |
| OneDrive 同期 | `Enabled` | 既定では、Microsoft Defenderウイルス対策は、OneDrive またはフォルダー同期によって同期されたデスクトップ、ドキュメント、またはダウンロードをスキャンします。 |
| クライアント側キャッシュ/オフライン ファイル | `Enabled` | 既定では、Defender はクライアント側キャッシュをスキャンします。 |
| スキャン平均 CPU 負荷率 | `50` | この記事の 「スキャンと CPU 調整 」セクションを参照してください。 |

注:

- リアルタイム保護が有効になっている場合、ファイルはアクセスされて実行される前にスキャンされます。 スキャンは、ファイルの場所に関係なく発生します (「[Microsoft Defender ウイルス対策のスキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus)」を参照してください)。
- 実際の CPU 使用率は、CPU コアの数、I/O パフォーマンス、メモリ不足などによって異なる場合があります。 CPU 使用率を制限すると、完全スキャンの完了に時間がかかる可能性があるため、お客様は特定の環境で取得された実際の CPU 使用率の値に応じてこの値を微調整する必要があります。

### フル スキャンのパフォーマンス最適化の設定とスイッチ

デバイスのパフォーマンスは、セキュリティ イベント処理の速度と、ファイル、ネットワーク、スキャン アクティビティの速度の重要な要因です。 イベント処理速度が高いほど、AV スキャナーのパフォーマンスへの影響が大きくなります。 異なるウイルス対策ソフトウェアの構成は、パフォーマンスと保護に影響を与える可能性があります。 Microsoft Defenderウイルス対策のパフォーマンスを調整するために構成できる設定とスイッチがあります。

Microsoft Defenderウイルス対策のスキャン オプションを構成するには、さまざまなツールを使用できます (「[Microsoft Defender ウイルス対策のスキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus)」を参照してください)。 Microsoft Defender Antivirus のフル スキャンの構成に使用できる設定とスイッチの一部を次に示します。

| 設定 | 既定値 | PowerShell/WMI パラメーターと詳細 |
| --- | --- | --- |
| アーカイブ/コンテナ（たとえば、ISO など）スキャン | `Enabled` | Microsoft Defenderウイルス対策は、1 つのオブジェクトのスキャン時間を最小限に抑えるように最適化されています。 コンテナーには多数のオブジェクトが含まれている場合があり、コンテナー内の項目を抽出するオーバーヘッドのために、それらをスキャンするのに予想以上に時間がかかる場合があります。 |
| アーカイブファイル | `Scanned` | `DisableArchiveScanning``DisableArchiveScanning`をオンにすると、ウイルス対策スキャンから次のアーカイブの種類が除外されます。 - `ZIP`- `Ace`- `Arc`- `Arj`- `BZip2`- `Cab`- `CF`- `CPIO`- `CPT`- `GZip`- `Hap`- `ISO`- `Lharc`- `PSF`- `Quantum`- `Rar`- `Stuffit`- `Zoo`- `ZCompress`- `Compress`- `VC4`- `RPM`- `BGA`- `BH`- `Universal Disk Format`- `7z`詳細については、「[DisableArchiveScanning](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true#-disablearchivescanning)」を参照してください。 |
| スキャンするアーカイブ フォルダー内のサブフォルダーのレベル | `0` | `0` は無制限を意味します。 |
| スキャン用アーカイブの最大サイズ | `0` | `0` は無制限を意味します。 |
| マップされたネットワーク ドライブ | `Scanned` | `DisableScanningMappedNetworkDrivesForFullScan`[DisableScanningMappedNetworkDrivesForFullScan](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true#-disablescanningmappednetworkdrivesforfullscan) を参照してください |
| ネットワーク ファイル | `Scanned` | `DisableScanningNetworkFiles` |
| スキャン中の最大 CPU 負荷 % | `50` | `ScanAvgCPULoadFactor`この記事の 「スキャンと CPU 調整 」セクションを参照してください。 |
| アイドル スキャンでの CPU スロットルの無効化 | `Unthrottled` | `DisableCpuThrottleOnIdleScans`この記事の 「スキャンと CPU 調整 」セクションを参照してください。 |
| スキャン前の署名チェック | `Disabled` | `CheckForSignaturesBeforeRunningScan`Microsoft Defenderウイルス対策は、署名の更新プログラムを定期的にチェックし、スケジュールされたスキャンを自動的に実行します。 既定では、スキャンは既存の定義で始まります。 この設定は、スケジュールされたスキャンにのみ適用されます。 |
| フル スキャン中のリムーバブル ドライブ | `Scanned` | `DisableRemovableDriveScanning`フル スキャン中に、フラッシュ ドライブなどのリムーバブル ドライブをスキャンするかどうかを示します。 |
| Email | `Scanned` | `DisableEmailScanning`メール本文と添付ファイルを分析するために、Windows Defender が特定の形式に従ってメールボックスとメール ファイルを解析するかどうかを示します。 |
| スクリプト | `Scanned` | `DisableScriptScanning`スクリプト ファイルのスキャンを無効にするかどうかを指定します。 |

### ベスト プラクティスと考慮事項

Microsoft の推奨事項を次に示します。

#### フル スキャン

- Microsoft Defenderウイルス対策を有効またはインストールした後にフル スキャンを 1 回実行すると、システムをスキャンして既存の脅威を検出するのに役立ちます。
- デバイスの種類と役割に基づいてスキャン ポリシーを構成することをお勧めします。たとえば、SQL Server コレクション、IIS サーバー コレクション、制限付きワークステーション コレクション、Standard ワークステーション コレクションなどです。
- ファイル サーバー ロールでドメイン コントローラーを使用しないでください。 これにより、ファイル共有でのウイルス対策スキャン アクティビティが削減され、パフォーマンスのオーバーヘッドが最小限に抑えられます。
- Microsoft Defenderウイルス対策には、以前に計算されていない場合にスキャンされるすべての実行可能ファイルのファイル ハッシュを計算するファイル ハッシュ計算機能があります。 これは、特にネットワーク共有から大きなファイルをコピーする場合にパフォーマンス コストがかかります。 インジケーターへの影響の詳細については、「 [ファイル ハッシュ計算の構成](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp) 」を参照してください。
- フル スキャンのパフォーマンスは、CPU の調整によって影響を受ける可能性があります。 CPU 制限設定は既定のままにすることをお勧めします。

注:

- 設計上、Microsoft Defenderウイルス対策は、ファイル拡張子が誤解を招くことが多く、攻撃者によって簡単になりすましを受ける可能性があり、内部コンテンツ タイプを検査します。
- スキャンのパフォーマンスは、スキャンされる実際のコンテンツ タイプによって大きく異なります。 一般に、より複雑なファイルの種類では、より多くの時間とサイクルが必要ですが、より一般的でないコンテンツ タイプではさらに多くの時間 (JavaScript ファイルなど) が必要になります。
- Microsoft Defenderウイルス対策のパフォーマンス アナライザー ツールは、ウイルス対策スキャン中に個々のエンドポイントでパフォーマンスの問題を引き起こしている可能性のあるファイル、ファイル拡張子、およびプロセスを特定するのに役立ちます。 ウイルス対策Microsoft Defender実行していて、パフォーマンスの問題が発生している場合は、パフォーマンス アナライザーを使用してパフォーマンスを最適化できます ([「Microsoft Defender ウイルス対策のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)」を参照してください)。
- Microsoft Defenderウイルス対策の信頼されたイメージ識別子は、デバイスのパフォーマンスを向上させるのに役立ちます。 「[Microsoft Defenderの信頼されたイメージ識別子を構成する」を](https://learn.microsoft.com/ja-jp/windows-hardware/manufacture/desktop/configure-a-trusted-image-identifier-for-windows-defender)参照してください。

#### スキャンと CPU 調整

CPU 使用率の制限 (CPU 調整とも呼ばれます) 設定は、Microsoft Defenderオンデマンド スキャンの最大 CPU 使用率を設定するために使用されます。 CPU 調整設定は既定で有効になっており、スケジュールされたスキャンにのみ適用され、必要に応じてカスタム スキャンにも適用されます。 実際のご使用の環境で得られた CPU 使用率に応じて、この設定を微調整することをお勧めします（`ScanAverageCPULoadFactor` の  設定を参照してください）。

Microsoft Defenderウイルス対策の CPU 負荷率は、ハード制限ではなく、スキャン エンジンがこの最大値を超えないようにするためのガイダンスです。 このスキャン ポリシー設定では、スキャン中の最大 CPU 使用率のパーセンテージとして値を指定できます。 値 0 または 100 は、調整がないことを示します。 たとえば、この値が 20 に減少した場合、スキャン エンジンは、スキャン中にシステムの平均 CPU 負荷を 20% 未満に抑え、完了するまでに時間がかかることを意味します。

- パーセンテージ値を 0 または 100 に設定した場合、CPU 調整は無効になり、Windows Defender はスケジュールされたスキャンとカスタム スキャン中に最大 100% の CPU を使用できます。 これは、応答しないアプリにつながる可能性があり、過熱する可能性があるため、慎重に進めるので、お勧めしません。
- 値を変更すると、長所と短所の両方があります。 値が大きいほど、スキャンの実行速度が向上します。ただし、スキャン中にシステムの速度が低下する可能性がありますが、値を小さくするとスキャンの完了に時間がかかりますが、スキャン中にシステムで使用可能な CPU リソースが増えます。 たとえば、サーバーで重要なワークロードを実行している場合、この設定はワークロードの機能を妨げない値に設定する必要があります。
- 手動スキャンでは、CPU 調整設定が無視され、CPU 制限なしで実行されます。 ただし、スキャン ポリシーの設定があり (`ThrottleForScheduledScanOnly` の  設定を参照)、この設定を無効にすると、手動スキャンにはスケジュール スキャンと同じ CPU 制限が適用されます。
- アイドル スキャンでの CPU 調整は、デバイスがアイドル状態の間に、スケジュールされたスキャンに対して CPU が調整されるかどうかを制御します。 この設定は既定で無効になっています。これは、CPU スロットルの設定内容に関係なく、デバイスがアイドル状態のときにスケジュール スキャンで CPU がスロットルされないようにするためです。 詳細については、`DisableCpuThrottleOnIdleScans` の  設定を参照してください。

    注:

    [タスクのアイドル状態の条件 - Win32 アプリ](https://learn.microsoft.com/ja-jp/windows/win32/taskschd/task-idle-conditions)のアイドル状態の条件を参照してください。

#### スキャンと除外

Microsoft Defender ウイルス対策には、スキャンのパフォーマンスと効率を向上させるために役立つ次の機能があります。

- このような状況では特定の最適化 (並列スキャンなど) が不可能な場合、コンテナー/アーカイブのスキャンに長い時間がかかる場合があります。 可能な限り、これらのコンテナーの内容を抽出して、フル スキャンで項目を並行して処理できるようにすることをお勧めします。
- コンプライアンス要件でこのオプションが許可されている場合は、コンテナーをスキャン対象から除外できるスキャン除外設定。
- Microsoft Defender ウイルス対策のパフォーマンス アナライザー ツールを使用して、パフォーマンスの最適化に役立つ除外を決定できます。 「[Microsoft Defender ウイルス対策用のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)」を参照してください。

Microsoft Defenderウイルス対策には、信頼性の高い (信頼できるソースによって署名されたなど) コンテンツの最適化が組み込まれています。 このようなコンテンツが検出されると、コンテンツのスキャンから署名の検証に移行して、ファイルが改ざんされていないことを確認します。

#### ウイルス対策の除外に関する推奨事項

特定の場所をスキャンから除外すると、スキャン時間が短縮される可能性があります。 除外には、プロセスの除外とファイル/フォルダーの除外の 2 種類があります。 フル スキャンには、ファイル/フォルダーの除外のみが適用されます。 スキャンの除外は、リスクを最小限に抑えながらスキャン時間を短縮するために慎重に開発する必要があります。

- コンプライアンス要件によって禁止されている場合は、圧縮ファイルを除外しないでください。
- ユーザー プロファイルの一時フォルダーまたはマルウェアでよく使用されるシステム一時フォルダーは除外しないでください。

    - `C:\Users<UserProfileName>\AppData\Local\Temp\`
    - `C:\Users<UserProfileName>\AppData\LocalLow\Temp\`
    - `C:\Users<UserProfileName>\AppData\Roaming\Temp\`
    - `%Windir%\Prefetch`
    - `%Windir%\System32\Spool`
    - `C:\Windows\System32\CatRoot2`
    - `%Windir%\Temp`
- 除外リストでのワイルドカードとしての環境変数の使用は、システム変数のみに制限されます。 Microsoft Defender Antivirus のフォルダーおよびプロセスの除外を追加する際は、ユーザー スコープの環境変数を使用しないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mde-demonstration-amsi"} -->
## Microsoft Defender for Endpointを使用した AMSI デモンストレーション - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mde-demonstration-amsi
- Summary: 無害なサンプルを使用して、Microsoft Defender for Endpointで AMSI 検出をテストします。 AMSI を使用してファイルレスおよびスクリプトベースの脅威を検出する方法と、エンジンを安全に検証する方法について説明します。

Microsoft Defender for Endpointは[マルウェア対策スキャン インターフェイス (AMSI)](https://learn.microsoft.com/ja-jp/defender-endpoint/amsi-on-mdav) を使用して、ファイルレスマルウェア、動的スクリプトベースの攻撃、およびその他の非伝統的なサイバー脅威に対する保護を強化します。 この記事では、良性のサンプルを使用して AMSI エンジンをテストする方法について説明します。

### 前提条件

開始する前に、次の前提条件が満たされていることを確認してください。

- Microsoft Defenderウイルス対策 (プライマリ) を有効にし、次の機能を有効にする必要があります。
    - リアルタイム保護 (RTP)
    - 動作監視 (BM)
    - スクリプト スキャンを有効にする

#### サポートされるオペレーティング システム

次のオペレーティング システムでは、この AMSI テスト シナリオがサポートされています。

- Windows 10 以降
- Windows Server 2016 以降

### Defender for Endpoint を使用した AMSI のテスト

この記事では、AMSI をテストする 3 つのエンジンから選択できます。

- PowerShell
- VB スクリプト
- JavaScript

#### PowerShell を使用して AMSI をテストする

PowerShell を使用して AMSI をテストするには、次の手順を実行します。

1. 次の PowerShell スクリプトを `AMSI_PoSh_script.ps1`として保存します。

    ```powershell
    $testString = "AMSI Test Sample: " + "7e72c3ce-861b-4339-8740-0ac1484c1386"
    Invoke-Expression $testString
    ```
2. デバイスで、管理者として PowerShell を開きます。
3. 「`Powershell -ExecutionPolicy Bypass AMSI_PoSh_script.ps1`」と入力して、**Enter** キーを押します。

    予想される PowerShell 出力は次のとおりです。

    ```powershell
       Invoke-Expression : At line:1 char:1
    
       + AMSI Test Sample: 7e72c3ce-861b-4339-8740-8ac1484c1386
    
       + ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    
       This script contains malicious content and has been blocked by your antivirus software.
    
       At C:\Users\Admin\Desktop\AMSI_PoSh_script.ps1:3 char:1
    
       + Invoke-Expression $testString
    
       + ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    
       + CategoryInfo          : ParserError: (:) [Invoke-Expression], ParseException
    
       + FullyQualifiedErrorId : ScriptContainedMaliciousContent,Microsoft.PowerShell.Commands.InvokeExpressionCommand
        ```

    ```

### VBScript を使用した AMSI のテスト

VBScript で AMSI をテストするには、次の手順に従います。

1. 次の VBScript を `AMSI_vbscript.vbs`として保存します。

    ```vbscript
    REM Save this sample AMSI vbscript as AMSI_vbscript.vbs
    Dim result
    result = eval("AMSI Test Sample: " + "7e72c3ce-861b-4339-8740-0ac1484c1386")
    WScript.Echo result
    ```
2. Windows デバイスで、管理者としてコマンド プロンプトを開きます。
3. 「`wscript AMSI_vbscript.vbs`」と入力して、**Enter** キーを押します。

    予想される VBScript 出力は次のとおりです。

    ```vbscript
    Windows Script Host

    Script: C:\Users\Admin\Desktop\AMSI_vbscript.vbs

    Line: 3

    Char: 1

    Error: This script contains malicious content and has been blocked by your antivirus software.: 'eval'

    Code: 800A802D

    Source: Microsoft VBScript runtime error
    ```

### JavaScript を使用した AMSI のテスト

1. 次の JavaScript を `AMSI_jscript.js`として保存します。

    ```javascript
    // Save the following file as AMSI_jscript.js
    var result = eval("AMSI Test Sample: " + "7e72c3ce-861b-4339-8740-0ac1484c1386")
    WScript.Echo(result);
    ```
2. Windows デバイスで、管理者としてコマンド プロンプトを開きます。
3. 「 `cscript AMSI_jscript.js`」と入力し、[Enter] を選択 **します**。 予想される JavaScript の出力は次のとおりです。

    ```javascript
    C:\tools>cscript AMSI_jscript.js
    Microsoft (R) Windows Script Host Version 10.0
    Copyright (C) Microsoft Corporation. All rights reserved.
    CScript Error: Loading script "C:\test\AMSI_jscript.js" failed (Operation did not complete successfully because the file contains a virus or potentially unwanted software. ).
    ```

### テスト結果の確認

保護履歴の次のサンプル出力は、AMSI がテスト ペイロードを検出してブロックしたことを確認します。

```text
Threat blocked

Detected: Virus: Win32/MpTest!amsi

Status: Cleaned

This threat or app was cleaned or quarantined before it became active on your device.

Details: This program is dangerous and replicates by infecting other files.

Affected items:

amsi: \Device\HarddiskVolume3\Windows\System32\WindowsPowershell\v1.0\powershell.exe

or

amsi: C:\Users\Admin\Desktop\AMSI_vbscript.vbs

or

amsi: C:\Users\Admin\Desktop\AMSI_jscript.js

and/or you might see:

Threat blocked

Detected: Virus: Win32/MpTest!amsi

Status: Cleaned

This threat or app was cleaned or quarantined before it became active on your device.

Details: This program is dangerous and replicates by infecting other files
```

### Microsoft Defenderウイルス対策の脅威の一覧を取得する

検出された脅威は、イベント ログまたは PowerShell を使用して表示できます。

#### イベント ログを使用する

イベント ビューアーで検出された脅威を表示するには、次の手順に従います。

1. **[スタート]** に移動し、`EventVwr.msc`を検索します。 結果の一覧でイベント ビューアーを開きます。
2. **[アプリケーションとサービス のログ**&gt;**Microsoft**&gt;**Windows**&gt;**Windows Defender の運用イベント**] に移動します。
3. `event ID 1116`を探します。 次の情報が表示されます。

    ```powershell

    Microsoft Defender Antivirus has detected malware or other potentially unwanted software.

    For more information please see the following: https://go.microsoft.com/fwlink/?linkid=37020&name=Virus:Win32/MpTest!amsi&t

    Name: Virus:Win32/MpTest!amsi

    ID: 2147694217

    Severity: Severe

    Category: Virus

    Path: \Device\HarddiskVolume3\Windows\System32\WindowsPowerShell\v1.0\powershell.exe or C:\Users\Admin\Desktop\AMSI_jscri

    Detection Origin: Local machine or Unknown

    Detection Type: Concrete

    Detection Source: System

    User: NT AUTHORITY\SYSTEM

    Process Name: C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe or C:\Windows\System32\cscript.exe or C:\Windows\Sy

    Security intelligence Version: AV: 1.419.221.0, AS: 1.419.221.0, NIS: 1.419.221.0

    Engine Version: AM: 1.1.24080.9, NIS: 1.1.24080.9
    ```

#### PowerShell を使う

PowerShell を使用して、次の手順に従って検出された脅威を一覧表示します。

1. デバイスで PowerShell を開きます。
2. 次のコマンドを入力します: `Get-MpThreat`。

    次の結果が表示される場合があります。

    ```powershell
    CategoryID     : 42

    DidThreatExecute : True

    IsActive       : True

    Resources      :

    RollupStatus   : 97

    SchemaVersion  : 1.0.0.0

    SeverityID     : 5

    ThreatID       : 2147694217

    ThreatName     : Virus:Win32/MpTest!amsi

    TypeID         : 0

    PSComputerName :
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mde-linux-deployment-on-sap"} -->
## SAP のLinuxに関するMicrosoft Defender for Endpointのデプロイ ガイダンス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-deployment-on-sap
- Summary: 推奨される OSS ノート、前提条件、構成設定、ウイルス対策の除外を使用して、linux for SAP にMicrosoft Defender for Endpointをデプロイします。

Linux for SAP のMicrosoft Defender for Endpointに関するこのデプロイ ガイダンスには、推奨される SAP OSS (オンライン サービス システム) に関する注意事項、システム要件、前提条件、重要な構成設定、推奨されるウイルス対策の除外、ウイルス対策スキャンのスケジュール設定に関するガイダンスが含まれます。

ファイアウォールの背後にあるインフラストラクチャの分離や対話型オペレーティング システムのログオンの制限など、SAP システムの保護に一般的に使用されていた従来のセキュリティ防御は、最新の高度な脅威を軽減するのに十分とは見なされなくなりました。 脅威をリアルタイムで検出して封じ込めるために、最新の防御を展開することが不可欠です。 SAP アプリケーションは、他のほとんどのワークロードとは異なり、Microsoft Defender for Endpointをデプロイする前に基本的な評価と検証を必要とします。 エンタープライズ セキュリティ管理者は、Defender for Endpoint をデプロイする前に SAP Basis チームに問い合わせる必要があります。 SAP Basis チームは、エンドポイントのDefenderに関する基本的なレベルの知識を使用してクロストレーニングする必要があります。

### 推奨される SAP OSS の注意事項

- [2248916 - Linux/Unix の SAP BusinessObjects Business Intelligence Platform 製品のウイルス対策スキャンから除外する必要があるファイルとディレクトリはどれですか? - SAP ONE サポートスタートパッド](https://launchpad.support.sap.com/#/notes/2248916)
- [1984459 - SAP Data Services のウイルス対策スキャンから除外する必要があるファイルとディレクトリ - SAP ONE サポート スタート パッド](https://launchpad.support.sap.com/#/notes/1984459)
- [2808515 - Linuxで実行されている SAP サーバーへのセキュリティ ソフトウェアのインストール - SAP ONE サポートスタートパッド](https://launchpad.support.sap.com/#/notes/2808515)
- [1730930 - SAP HANA アプライアンスでのウイルス対策ソフトウェアの使用 - SAP ONE サポートスタートパッド](https://launchpad.support.sap.com/#/notes/1730930)
- [1730997 - ウイルス対策ソフトウェアの非推奨バージョン - SAP ONE Support Launchpad](https://launchpad.support.sap.com/#/notes/1730997)

### Linux 上の SAP アプリケーション

重要

Linuxに Defender for Endpoint を展開する場合は、eBPF をお勧めします。 詳細については、 [eBPF ドキュメントを参照してください](https://ebpf.io/what-is-ebpf/)。 Defender for Endpoint は、eBPF フレームワークを使用するように強化されました。

サポートされているディストリビューションには、すべての一般的なLinuxディストリビューションが含まれますが、SUSE 12.x は含まれません。 SUSE 12.x のお客様は、SUSE 15 にアップグレードすることをお勧めします。 SUSE 12.x では、パフォーマンスの制限がある古い `auditd` ベースのセンサーが使用されます。

サポートディストリビューションの詳細については、「[LinuxでのMicrosoft Defender for Endpointに eBPF ベースのセンサーを使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-ebpf)」を参照してください。

Linux Server 上の SAP アプリケーションに関する重要なポイントを次に示します。

- SAP では、SUSE、Red Hat、Oracle Linux のみがサポートされます。 その他のディストリビューションは、SAP S4 または NetWeaver アプリケーションではサポートされていません。
- SUSE 15.x、Red Hat 9.x、Oracle Linux 9.x をお勧めします。 サポートされているディストリビューションには、すべての一般的なLinuxディストリビューションが含まれますが、SUSE 12.x は含まれません。
- SUSE 11.x、Red Hat 6.x、Oracle Linux 6.x はサポートされていません。
- Red Hat 7.x と 8.x、Oracle Linux 7.x および 8.x は技術的にサポートされていますが、SAP ソフトウェアと組み合わせてテストすることはなくなりました。
- SUSE と Red Hat は、SAP 向けにカスタマイズされたディストリビューションを提供します。 これらの "for SAP" バージョンの SUSE と Red Hat には、プレインストールされているパッケージが異なる場合があり、場合によってはカーネルが異なる場合があります。
- SAP では、特定のLinux ファイル システムのみがサポートされます。 一般に、XFS と EXT3 が使用されます。 Oracle 自動ストレージ管理 (ASM) ファイルシステムは、Oracle DBMS で使用される場合があり、Defender for Endpoint で読み取ることはできません。
- 一部の SAP アプリケーションでは、TREX、Adobe Document Server、Content Server、LiveCache などのスタンドアロン エンジンが使用されます。 これらのエンジンには、特定の構成とファイルの除外が必要です。
- SAP アプリケーションには、多くの場合、何千もの小さなファイルを含むトランスポートディレクトリとインターフェイス ディレクトリがあります。 ファイルの数が 100,000 を超える場合は、パフォーマンスに影響する可能性があります。 ファイルをアーカイブすることをお勧めします。
- 運用環境にデプロイする前に、Defender for Endpoint を非生産的な SAP ランドスケープに数週間デプロイすることをお勧めします。 SAP Basis Team では、`sysstat`、`KSAR`、`sysstat`などのツールを使用して、CPU やその他のパフォーマンス パラメーターが影響を受けるかどうかを確認する必要があります。 グローバル スコープ パラメーターを使用して広範な除外を構成し、除外されるディレクトリの数を段階的に減らすことも可能です。

### SAP VM 上のLinuxにMicrosoft Defender for Endpointをデプロイするための前提条件

- Microsoft Defender for Endpoint [ビルド: 101.24082.0004 |リリース バージョン: 30.124082.0004.0](https://learn.microsoft.com/ja-jp/defender-endpoint/release-notes-mde-archive#oct-2024-build-101240820004--release-version-3012408200040) 以降をデプロイする必要があります。
- LinuxのMicrosoft Defender for Endpointでは、SAP アプリケーションで使用[されるLinuxリリース](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites)がサポートされます。
- Linux 上のMicrosoft Defender for Endpointでは、ウイルス対策定義を更新するために、VM から特定のインターネット エンドポイントに接続する必要があります。 詳細については、「 [デバイスが Defender for Endpoint クラウド サービスに接続できることを確認する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites#verify-if-devices-can-connect-to-defender-for-endpoint-cloud-services)参照してください。
- LinuxのMicrosoft Defender for Endpointには、スキャン、ログローテーション、およびMicrosoft Defender for Endpoint更新をスケジュールするために、いくつかの`crontab` (またはその他のタスク スケジューラ) エントリが必要です。 エンタープライズ セキュリティ チームは通常、これらのエントリを管理します。 詳細については、「[LinuxでMicrosoft Defender for Endpointの更新プログラムをスケジュールする方法](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-update-mde-linux)」を参照してください。

2024 年 12 月の時点で、Linuxの Defender for Endpoint は、リアルタイム保護を有効にして安全に構成できます。

Azureウイルス対策拡張機能としてのデプロイの既定の構成オプションは*パッシブ モード*です。 つまり、Microsoft Defender for Endpointのウイルス対策/マルウェア対策コンポーネントである Microsoft Defender ウイルス対策は IO 呼び出しをインターセプトしません。 すべての SAP アプリケーションでリアルタイム保護を有効にしたエンドポイントのDefenderを実行することをお勧めします。 したがって:

- **リアルタイム保護が有効になっている**: Microsoft Defenderウイルス対策は IO 呼び出しをリアルタイムでインターセプトします。
- **オンデマンド スキャンが有効になっている**: エンドポイントでスキャン機能を使用できます。
- **脅威の自動修復が有効になっている**: Filesが移動され、セキュリティ管理者に警告が表示されます。
- **セキュリティ インテリジェンスの更新が有効になっている**: アラートは[、Microsoft Defender ポータル](https://security.microsoft.com)で使用できます。

Ksplice などのオンライン カーネル 修正ツールは、Defender for Endpoint が実行されている場合、予期しない OS の安定性につながる可能性があります。 オンラインカーネルパッチ適用を実行する前に、エンドポイントデーモンのDefenderを一時的に停止することをお勧めします。 カーネルが更新されると、Linux 上のエンドポイントのDefenderを安全に再起動できます。 このアクションは、巨大なメモリ コンテキストを持つ大規模な SAP HANA VM で特に重要です。

Microsoft Defenderウイルス対策がリアルタイム保護で実行されている場合、スキャンをスケジュールする必要はなくなりました。 ベースラインを設定するには、少なくとも 1 回スキャンを実行する必要があります。 その後、必要に応じて、Linux の crontab は通常、Microsoft Defender Antivirus のスキャンとログ ローテーション タスクのスケジュールに使用されます。 詳細については、「[Microsoft Defender for Endpointを使用してスキャンをスケジュールする方法 (Linux)」](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scan-crontab)を参照してください。

[エンドポイントの検出と応答](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) (EDR) 機能は、LinuxにMicrosoft Defender for Endpointがインストールされるたびにアクティブになります。 EDR 機能は、 [グローバル除外](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-exclusions#supported-exclusion-scopes)を使用して、コマンド ラインまたは構成を使用して無効にすることができます。 EDR のトラブルシューティングの詳細については、「 便利なコマンド 」および 「役に立つリンク 」のセクションを参照してください (この記事内)。

### sap on Linux でのMicrosoft Defender for Endpointの重要な構成設定

コマンド `mdatp health`を使用して、Defender for Endpoint のインストールと構成をチェックすることをお勧めします。

SAP アプリケーションに推奨される主なパラメーターは次のとおりです。

```output
healthy = true
release_ring = Production (Prerelease and insider rings shouldn't be used with SAP Applications.)
real_time_protection_enabled = true  (Real-time protection can be enabled for SAP NetWeaver applications and enables real-time IO interception.)
automatic_definition_update_enabled = true
definition_status = "up_to_date" (Run a manual update if a new value is identified.)
edr_early_preview_enabled = "disabled" (If enabled on SAP systems it might lead to system instability.)
conflicting_applications = [ ] (Other antivirus or security software installed on a VM such as Clam.)
supplementary_events_subsystem = "ebpf" (Don't proceed if ebpf isn't displayed. Contact the security admin team.)
```

インストールの問題のトラブルシューティングについては、「Linux[でのMicrosoft Defender for Endpointのインストールに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-install#installation-failed)」を参照してください。

### SAP on Linux 向けの Microsoft Defender for Endpoint の推奨されるウイルス対策の除外

エンタープライズ セキュリティ チームは、SAP 管理者 (通常は SAP Basis Team) からウイルス対策 [除外](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-exclusions) の完全な一覧を取得する必要があります。 最初に除外することをお勧めします。

- バックアップ ファイルを含むディスクを含む DBMS データ ファイル、ログ ファイル、および一時ファイル
- SAPMNT ディレクトリの内容全体
- SAPLOC ディレクトリの内容全体
- TRANS ディレクトリの内容全体
- **HANA**: /hana/shared、/hana/data、および /hana/log を除外します。 「注1730930」を参照してください。
- **SQL Server**: [SQL Serverで動作するようにウイルス対策ソフトウェアを構成する](https://learn.microsoft.com/ja-jp/troubleshoot/sql/database-engine/security/antivirus-and-sql-server)
- **Oracle: Oracle** データベース サーバーでウイルス対策を構成する方法 (ドキュメント ID 782354.1) を参照してください。
- **DB2**: [IBM ドキュメント: ウイルス対策ソフトウェアで除外する DB2 ディレクトリー](https://www.ibm.com/support/pages/which-db2-directories-exclude-linux-anti-virus-software)
- **SAP ASE**: SAP にお問い合わせください。
- **MaxDB**: SAP にお問い合わせください。
- Adobe Document Server、SAP Archive Directories、TREX、LiveCache、Content Server、およびその他のスタンドアロン エンジンは、運用環境でエンドポイントのDefenderをデプロイする前に、非運用環境のランドスケープで慎重にテストする必要があります

Microsoft Defender for Endpointは ASM ディスクを読み取ることができないので、Oracle ASM システムでは除外は必要ありません。

Pacemaker クラスターをお持ちのお客様は、次の除外も構成する必要があります。

```bash
mdatp exclusion folder add --path /usr/lib/pacemaker/  (for RedHat /var/lib/pacemaker/)

mdatp exclusion process add --name pacemakerd

mdatp exclusion process add --name pacemaker-controld

mdatp exclusion process add --name pacemaker-schedulerd

mdatp exclusion process add --name pacemaker-attrd

mdatp exclusion process add --name pacemaker-based

mdatp exclusion process add --name pacemaker-execd

mdatp exclusion process add --name pacemaker-fenced

mdatp exclusion process add --name crm_*
```

Azure セキュリティ セキュリティ ポリシーを実行しているお客様は、Freeware Clam AV ソリューションを使用してスキャンをトリガーする可能性があります。 VM が次のコマンドを使用してMicrosoft Defender for Endpointで保護された後に、Clam AV スキャンを無効にすることをお勧めします。

```bash
sudo azsecd config  -s clamav -d "Disabled"

sudo service azsecd restart

sudo azsecd status
```

次の記事では、個々の VM ごとにプロセス、ファイル、フォルダーのウイルス対策の除外を構成する方法について詳しく説明します。

- [Microsoft Defenderウイルス対策スキャンの除外を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)
- [Microsoft Defender ウイルス対策および Defender for Endpoint で避けるべき除外](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-common-mistakes)

### 毎日のウイルス対策スキャンをスケジュールする (省略可能)

SAP アプリケーションに推奨される構成では、ウイルス対策スキャンの IO 呼び出しをリアルタイムで傍受できます。 推奨される設定は、リアルタイム保護であり、 `real_time_protection_enabled = true`。

古いバージョンのLinuxまたはオーバーロードされているハードウェアで実行されている SAP アプリケーションでは、`real_time_protection_enabled = false`の使用を検討する場合があります。 この場合、ウイルス対策スキャンをスケジュールする必要があります。

詳細については、「[Microsoft Defender for Endpointを使用してスキャンをスケジュールする方法 (Linux)」](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scan-crontab)を参照してください。

大規模な SAP システムには 20 を超える SAP アプリケーション サーバーがあり、それぞれ SAPMNT NFS 共有に接続されている場合があります。 同じ NFS サーバーを同時にスキャンする 20 台以上のアプリケーション サーバーが NFS サーバーを過負荷にしている可能性があります。 既定では、Linuxの Defender for Endpoint では NFS ソースはスキャンされません。

SAPMNT をスキャンする必要がある場合、このスキャンは 1 つまたは 2 つの VM でのみ構成する必要があります。

SAP ECC、BW、CRM、SCM、Solution Manager、およびその他のコンポーネントのスケジュールされたスキャンは、すべての SAP コンポーネントが共有 NFS ストレージ ソースをオーバーロードしないように、異なる時間にずらす必要があります。

### 便利なコマンド

SUSE での zypper の手動インストール中に"Nothing provides 'policycoreutils'" というエラーが発生した場合は、「[LinuxでのMicrosoft Defender for Endpointのインストールに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-install)」を参照してください。

複数のコマンド ライン コマンドで mdatp の操作を制御できます。 パッシブ モードを有効にするには、次のコマンドを使用します。

```bash
mdatp config passive-mode --value enabled
```

注:

パッシブ モードは、Linuxに Defender for Endpoint をインストールする場合の既定のモードです。

リアルタイム保護を有効にするには、次のコマンドを使用します。

```bash
mdatp config real-time-protection --value enabled
```

このコマンドは、クラウドから最新の定義を取得するように mdatp に指示します。

```bash
mdatp definitions update
```

このコマンドは、mdatp がネットワーク上のクラウドベースのエンドポイントに接続できるかどうかをテストします。

```bash
mdatp connectivity test
```

これらのコマンドは、必要に応じて mdatp ソフトウェアを更新します。

```bash
yum update mdatp

zypper update mdatp
```

mdatp は Linux システム サービスとして実行されるため、サービス コマンドを使用して mdatp を制御できます。次に例を示します。

```bash
service mdatp status
```

このコマンドは、Microsoft サポートにアップロードできる診断ファイルを作成します。

```bash
sudo mdatp diagnostic create
```

### 便利なリンク

- パフォーマンスやその他の問題を分析するには、「[Linuxでクライアント アナライザーを実行する](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-linux)」を参照してください。
- Microsoft Intuneでは、現時点ではLinuxはサポートされていません。 [Intune エンドポイント セキュリティ ポリシーを使用して、Intuneに登録されていないデバイスでMicrosoft Defender for Endpointを管理する方法について説明](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)します。
- [Microsoft Tech Community: Microsoft Defender for Endpoint Linux - 構成と操作のコマンド 一覧](https://techcommunity.microsoft.com/t5/core-infrastructure-and-security/microsoft-defender-for-endpoint-linux-configuration-and/ba-p/1577902)
- [Microsoft Tech Community: Linux サーバーへのMicrosoft Defender for Endpointの展開](https://techcommunity.microsoft.com/t5/core-infrastructure-and-security/deploying-microsoft-defender-for-endpoint-on-linux-servers/ba-p/1560326)
- [LinuxでのMicrosoft Defender for Endpointに関するクラウド接続の問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-connectivity#run-the-connectivity-test)
- [LinuxでのMicrosoft Defender for Endpointのパフォーマンスに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-perf)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mde-linux-prerequisites"} -->
## LinuxでのMicrosoft Defender for Endpointの前提条件 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites
- Summary: LinuxにMicrosoft Defender for Endpointをインストールして使用するために必要な要件について説明します。

この記事では、Linux サーバーに Defender for Endpoint を展開およびオンボードするための前提条件を示します。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

### ライセンス要件

Defender for Endpoint にサーバーをオンボードするには、サーバー ライセンスが必要です。 以下のオプションから選択できます。

- サーバープラン 1 またはプラン 2 のMicrosoft Defender
- サーバー向け Microsoft Defender for Endpoint
- [Microsoft Defender for Business servers](https://learn.microsoft.com/ja-jp/defender-business/get-defender-business?tabs=findpartner#how-to-get-microsoft-defender-for-business-servers)(中小企業向け)

デスクトップをDefender for Endpointにオンボードするには、以下のオプションを選択してください:

- Microsoft Defender for Endpoint P2(Microsoft 365 E5およびMicrosoft 365 E7でも利用可能)

Microsoft Defender for Endpointのライセンス要件の詳細については、「[Microsoft Defender for Endpoint ライセンス情報](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-365-security-compliance-licensing-guidance#microsoft-defender-for-endpoint)」を参照してください。

詳細なライセンス情報については、「[製品使用条件: Microsoft Defender for Endpoint](https://www.microsoft.com/licensing/terms/productoffering/MicrosoftDefenderforEndpoint/EAEAS)」を参照し、アカウント チームと協力して使用条件の詳細を確認してください。

### システム要件

- **CPU**: 最低1 CPUコア。 パフォーマンスの高いワークロードの場合は、より多くのコアを使用することをお勧めします。
- **ディスク容量**：最小 2 GB。 パフォーマンスの高いワークロードの場合は、より多くのディスク領域が必要になる場合があります。
- **メモリ**: RAM は最低 1 GB。 パフォーマンスの高いワークロードの場合は、より多くのメモリが必要になる場合があります。
- カスタム パスでのインストールについては、「カスタム [の場所のインストールの前提条件とシステム要件](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-custom-location-installation#prerequisites-and-system-requirements)」を参照してください。

注:

ワークロードに基づいてパフォーマンスチューニングが必要になる場合があります。 詳細については、「Linux[でのMicrosoft Defender for Endpointのパフォーマンスチューニング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-perf)」を参照してください。

### ソフトウェア要件

- Linuxサーバー エンドポイントには systemd (システム マネージャー) がインストールされている必要があります。

注:

システム マネージャーを使用したLinuxディストリビューションでは、SystemV と Upstart の両方がサポートされます。 Linux エージェントのMicrosoft Defender for Endpointは、[Operation Management Suite (OMS) エージェント](https://learn.microsoft.com/ja-jp/azure/azure-monitor/agents/azure-monitor-agent-overview#log-analytics-agent)とは独立しています。 Microsoft Defender for Endpointは、独自の独立したテレメトリ パイプラインに依存しています。

- [デバイス分離機能](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#isolate-devices-from-the-network)を使用するには、次の機能を有効にする必要があります。

    `iptables`および`ip6tables`、または`iptables-nft`および`ip6tables-nft`

### ネットワーク要件

Linuxサーバー エンドポイントは、次に記載されているエンドポイントにアクセスできる必要があります。

- [Microsoft Defender for Endpoint の効率化された接続 URL - 商用](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-commercial)(商用顧客)
- [Microsoft Defender for Endpoint の接続URLを効率化 - 米国政府環境](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-gov)(米国政府の顧客)。

必要に応じて、 [静的プロキシ検出を構成します](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-static-proxy-configuration)。

警告

PAC、WPAD、認証済みプロキシはサポートされていません。 静的または透過的なプロキシのみを使用します。 セキュリティ上の理由から、SSL 検査とプロキシの傍受はサポートされていません。 SSL 検査とプロキシ サーバーの例外を構成して、Linuxの Defender for Endpoint からインターセプトなしで関連する URL への直接データ パススルーを許可します。 インターセプト証明書をグローバル ストアに追加しても、インターセプトは有効になりません。

#### デバイスが Defender for Endpoint クラウド サービスに接続できるかどうかを確認する

1. 次の記事の手順 1 で説明されているように、環境を準備します [。Defender for Endpoint サービスとの接続を確保するようにネットワーク環境を構成します](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment)。
2. 次の検出方法を使用して、Linux上の Defender for Endpoint をプロキシ サーバー経由で接続します。

    - 透過型プロキシ
    - [手動の静的プロキシ設定](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-static-proxy-configuration#installation-time-configuration)
3. プロキシまたはファイアウォールでトラフィックがブロックされている場合は、前に一覧表示した URL で匿名トラフィックを許可します。

注:

Defender for Endpoint では、透過的プロキシの構成は必要ありません。 [「手動静的プロキシ構成」を](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-static-proxy-configuration)参照してください。

トラブルシューティング手順については、「[LinuxでのMicrosoft Defender for Endpointのクラウド接続に関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-connectivity)」を参照してください。

### サポートされているLinuxディストリビューション

注:

**Microsoft Defender for Endpoint は、Defender バージョン** **101.26102.0001 以降**で、Linux デスクトップ (GA) にもサポートを拡大しました。 現在サーバーでサポートされているすべてのLinuxディストリビューションは、Linuxデスクトップでもサポートされています。 Defenderのサポートは、配布上に動作するデスクトップ環境に関係なく、基盤となるディストリビューションおよびカーネルバージョンに基づいています。 展開パッケージ、メソッド、セキュリティ機能はLinuxサーバーとデスクトップの両方で同じままです。

Microsoft Defender for Endpointは、Linuxデバイスをサーバーかワークステーションかを、複数のシステムおよび環境属性をあらかじめ定められた順序で評価することで決定します。 これらのシグナルには、オペレーティングシステムのメタデータ、ディストリビューション固有の製品情報、サブスクリプションおよびライセンスの詳細、システム目的宣言、クラウドおよびベンダーメタデータ、イメージSKU、Ubuntu Pro契約、VMwareゲストプロパティ、インストール記録、その他のディストリビューション固有の属性が含まれます。 利用可能な信号がデバイスをワークステーションとして明確に特定できない場合、Microsoft Defender for Endpointはそのデバイスをデフォルトでサーバーとして分類します。 この挙動は設計上のものであり、ワークステーション固有の指標が存在しない場合に決定論的な分類を保証します。 **Defender for Servers Plan 1 または Plan 2 ライセンスで自動プロビジョニングされたすべての Linux デバイスも、サーバーとして分類されます**。

以下のLinuxサーバーディストリビューションがサーバーおよびデスクトップでサポートされています:

| 配布 | x64(AMD64/EM64T) | ARM64 |
| --- | --- | --- |
| Red Hat Enterprise Linux | 7.2 以降、8.x、9.x、10.x | 8.x、9.x、10.x |
| CentOS | 7.2 以降、8.x | - |
| CentOS Stream (セントオーエス ストリーム) | 8.x、9.x、10.x | 8.x、9.x、10.x |
| Ubuntu LTS | 16.04, 18.04, 20.04, 22.04, 24.04, 26.04 | 20.04, 22.04, 24.04, 26.04 |
| Ubuntu Pro | 22.04, 24.04, 26.04 | 22.04, 24.04, 26.04 |
| Debian | 9–13 | 11, 12, 13 |
| SUSE Linux Enterprise Server | 12.x、15.x、16.x | 15 (SP5、SP6)、16.x |
| openSUSE Leap | 15.6、16.x | 15.6、16.x |
| Oracle Linux | 7.2 以降、8.x、9.x、10.x | 8.x、9.x、10.x |
| アマゾンLinux | 2023年2月 | 2023 年 |
| Fedora | 33–44 | 40–44 |
| ロッキー Linux | 8.7 以降、9.2 以降、10.x 以降 | 8.7 以降、9.2 以降、10.x 以降 |
| アルマ・Linux | 8.4 以降、9.2 以降、10.x | 8.4 以降、9.2 以降、10.x |
| マリナー | 2 | 2 |
| Azure Linux | 4.0 | 4.0 |

重要

**ARM64アーキテクチャ上で動作するAmazon Linux 2(AL2)上のMicrosoft Defender for Endpointのサポートは、2026年10月31日に非推奨となりました**。 顧客は、継続的な保護とサポートを確保するために、サポートされているLinuxディストリビューションへ移行することが推奨されます。

この変更は、ARM64 ベースの AL2 マシンにのみ適用されます。 **AMD64/x86\_64 アーキテクチャは影響を受けません**。

注:

上記で明示的に一覧表示されていないディストリビューションとバージョンはサポートされていませんMicrosoft Defender for Endpoint、サポートされているすべてのディストリビューションとバージョンに対してカーネル バージョンに依存しません。 カーネル バージョンの最小要件は、 `3.10.0-327` 以降です。

LinuxのMicrosoft Defender for Endpointをインストールでき、最小限のカーネル要件を満たし、Microsoft がサポートする既知の標準ベンダーが提供するLinuxディストリビューションから派生したカスタマイズされたオペレーティング システムで**機能する場合があります**。 お客様は、そのような環境で Defender for Endpoint を無料でオンボードして実行できます。Microsoft はオンボードや実行をブロックしません。 ただし、これらのカスタマイズされた環境は、Microsoft の検証済みまたは保守済みのサポート ベースラインの一部ではありません。 その結果、サポートの観点からカスタム OS 構成として扱われます。 お客様は、これらのカスタム環境内で Defender for Endpoint を検証し、必要に応じて、サポートされている標準 (変更されていない) Linuxディストリビューションに関する問題を再現することが期待されます。 サポートされている標準ベースディストリビューションで問題を再現できない場合、Microsoft はさらなる調査や修復を続行できない可能性があります。 完全なサポート範囲と予測可能なサポート エクスペリエンスについては、公式の前提条件で説明されているように、サポートされているベンダーが提供するLinuxディストリビューションで Defender for Endpoint を実行することをお勧めします。

警告

Linuxで他の Fanotify ベースのセキュリティ ソリューションと共に Defender for Endpoint を実行することはサポートされていないため、システムハングなど、予期しない動作が発生する可能性があります。 いずれかのアプリケーションがブロッキング モードで Fanotify を使用している場合、それらのアプリケーションは mdatp health コマンドの出力の conflicting\_applications フィールドに表示されます。 ウイルス対策の適用レベルをパッシブに設定することで、Linuxの Defender for Endpoint を安全に利用できます。 「[LinuxのMicrosoft Defender for Endpointでセキュリティ設定を構成する」を参照](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)してください。 **例外:**ブロックモードでFanotifyを使用するLinux `FAPolicyD`機能は、rhelおよびFedoraプラットフォームのアクティブモードでDefender for Endpointと連携し、mdatpの健康状態が正常であることを条件にサポートされます。 この例外は、これらのディストリビューションに固有の検証済みの互換性に基づいています。

### リアルタイム保護とクイック、フル、カスタム スキャンでサポートされるファイルシステム

| リアルタイム保護とクイック/フル スキャン | カスタム スキャン |
| --- | --- |
| `btrfs` | リアルタイム保護とクイック/フル スキャンでサポートされているすべてのファイルシステムは、カスタム スキャンでもサポートされます。 さらに、以下に示すファイルシステムは、カスタム スキャンでもサポートされています。 |
| `ecryptfs` | `Efs` |
| `ext2` | `S3fs` |
| `ext3` | `Blobfuse` |
| `ext4` | `Lustre` |
| `fuseblk` | `glusterfs` |
| `jfs` | `Afs` |
| `overlay` | `sshfs` |
| `ramfs` | `cifs` |
| `reiserfs` | `smb` |
| `tmpfs` | `gcsfuse` |
| `udf` | `sysfs` |
| `vfat` | `nfs` (v3) |
| `xfs` | `fuse` |
|  | `nfs4` |

注:

NFS v3 マウント ポイントをスキャンするには、必ず `no_root_squash` エクスポート オプションを設定します。 このオプションがないと、アクセス許可がないために NFS v3 のスキャンが失敗する可能性があります。

### ロールと権限

- Linuxエンドポイントの管理者権限はインストールに必要です。
- Defender for Endpoint で割り当てられた適切なロール。 [「ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/prepare-deployment#role-based-access-control)」を参照してください。

### インストール方法とツール

サポートされているLinuxディストリビューションでMicrosoft Defender for Endpointを展開するためのいくつかの方法やツールがあります。

オンボーディングプロセスを簡素化し、手作業を減らし、カスタムインストールパス、アップグレード、ローカルリポジトリなど幅広い展開シナリオをサポートするため、デプロイメントツールベースのデプロイメントを使用することが推奨されます。 すべての展開方法は、デスクトップだけでなくサーバーにも適用されます。 詳細については、こちらをご覧ください。

- [展開ツールを使用した展開（推奨）](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-defender-deployment-tool)
- [インストーラースクリプトベースのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-installer-script)
- [Ansibleベースのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-ansible)
- [Chefベースのデプロイメント](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-deploy-defender-for-endpoint-with-chef)
- [Puppet ベースのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-puppet)
- [SaltStackベースのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-saltack)
- [Golden Image ベースの展開](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-deploy-defender-for-endpoint-using-golden-images)
- [カスタムの場所へのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-custom-location-installation)
- [手動デプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-manually)
- [Defender for Cloudによる直接オンボーディング](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/onboard-machines-with-defender-for-endpoint)
- [SAP搭載Linuxエンドポイント上のDefender for Endpointのガイダンス](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-deployment-on-sap)

重要

Linuxでは、Microsoft Defender for Endpointはランダムな UID 値と GID 値を持つ mdatp ユーザーを作成します。 これらの値を制御する場合は、 `/usr/sbin/nologin` シェル オプションを使用してインストールする前に mdatp ユーザーを作成します。 `mdatp:x:UID:GID::/home/mdatp:/usr/sbin/nologin`の例を次に示します。

インストールの問題が発生した場合は、自己トラブルシューティング リソースを使用できます。 [ 関連コンテンツ] セクションのリンクを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mde-p1-setup-configuration"} -->
## Microsoft Defender for Endpoint Plan 1 を設定および構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mde-p1-setup-configuration
- Summary: Defender for Endpoint Plan 1 を設定して構成する方法について説明します。 要件を確認し、ロールアウトを計画し、環境を設定します。

このガイドを使ってMicrosoft Defender for Endpoint Plan 1を展開してください。 要件を確認し、展開方法を選択し、デバイスをオンボードし、プラン1に含まれる保護機能を設定してください。

### セットアップと構成のプロセス

[Image: Microsoft Defender for Endpoint プラン1のセットアップおよび展開プロセスの図。]

Defender for Endpoint Plan 1の一般的なセットアップおよび設定プロセスは以下の通りです。

| - | 手順 | 説明 |
| --- | --- | --- |
| 1 | 要件を確認する | ライセンス、オペレーティングシステム、ハードウェア、ネットワーク、データストレージの要件を確認してください。 |
| 2 | 展開の計画 | アーキテクチャと展開方法を選びましょう。 |
| 3 | 環境を設定する | 組織を展開に向けて準備しましょう。 |
| 4 | ロールとアクセス許可を割り当てる | セキュリティチームに必要な権限を与えてください。 |
| 5 | Defender for Endpoint にオンボードする | 各オペレーティングシステムごとにオンボーディング方法を選択してください。 |
| 6 | 次世代の保護を構成する | Microsoft IntuneでMicrosoft Defenderのウイルス対策設定を設定してください。 |
| 7 | 攻撃表面削減機能の設定 | プラン1に含まれる攻撃面削減機能を設定しましょう。 |

### システム要件を確認する

展開前に、ライセンス、対応OSやブラウザ、ハードウェア、ネットワーク接続、データストレージの要件を確認してください。 現在の要件については[、「Microsoft Defender for Endpointの最低要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)」を参照してください。

Defender for Endpoint Plan 1およびPlan 2にはサーバーライセンスが含まれていません。 サーバーライセンスおよびオンボーディング要件については、[Onboard Windows Server](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#server-plans)をご覧ください。

### デプロイを計画する

既存のデバイス管理ツールや環境に基づいてアーキテクチャと展開方法を選択してください。 展開アーキテクチャには、クラウドネイティブ、共同管理、オンプレミス、評価またはローカルオンボーディングが含まれます。

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

アーキテクチャおよび展開方法の選択に関するガイダンスについては、「[Defender for Endpointのアーキテクチャを特定し、デプロイメント方法を選択する](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy)」をご覧ください。

以下の展開ポスターは利用可能な選択肢の視覚的な概要を示しています:

[!\[Microsoft Defender for Endpointの展開戦略の図。\](/ja-jp/defender/media/defender-endpoint/mde-deployment-strategy.png)](https://download.microsoft.com/download/5/6/0/5609001f-b8ae-412f-89eb-643976f6b79c/mde-deployment-strategy.pdf)

**[デプロイ ポスターを取得する](https://download.microsoft.com/download/5/6/0/5609001f-b8ae-412f-89eb-643976f6b79c/mde-deployment-strategy.pdf)**

### 環境を設定する

以下のタスクを完了して、Defender for Endpointの環境を準備しましょう:

- 免許証を必ず確認してください。
- 組織の設定をしましょう。
- 必要に応じてプロキシ設定を設定してください。
- センサーが正しく動作しているか確認し、データをDefender for Endpointに報告してください。

詳細なセットアップガイダンスについては、「[Set up Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/production-deployment)」をご覧ください。

### ロールとアクセス許可を割り当てる

セキュリティチームがMicrosoft Defenderポータルにアクセスし、Defender for Endpointの設定を行い、検出された脅威に対応するための権限を与える役割を割り当ててください。 各タスクに必要な権限が最も少ないロールを使いましょう。

Defender for EndpointはMicrosoft Entraの役割とロールベースアクセス制御(RBAC)をサポートしています。 現在の権限に関するガイダンスについては [、「役割と権限の割り当て](https://learn.microsoft.com/ja-jp/defender-endpoint/prepare-deployment)」をご覧ください。

重要

2025年2月以降、新規のDefender for Endpoint顧客はMicrosoft Defenderの統一RBACを使用しています。 既存のお客様は、現在のロールとアクセス許可を保持します。 詳細については、「[Microsoft Defender の統合 RBAC](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」を参照してください。

### Defender for Endpoint を導入する

各オペレーティングシステムと管理環境ごとにオンボーディング方法を選択してください。 現在のデプロイメントツール一覧については、「 [デプロイメント方法を選択する](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy#step-2-select-your-deployment-method)」をご覧ください。

デバイスをオンボーディングした後は、次世代の保護機能と攻撃面削減機能を設定してください。

### 次世代の保護を構成する

組織のデバイスやセキュリティ設定の管理には、Microsoft Intuneの使用をお勧めします。

[Image: Microsoft Intune管理センターのエンドポイントセキュリティポリシーのスクリーンショットです。]

Intuneで次世代保護を設定するには、エンドポイントセキュリティの **ウイルス対策** ポリシーを使用します。 詳細な手順は「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#create-endpoint-security-policies)」をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:エンドポイントセキュリティの**管理**&gt;**アンチウイルス** **|[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)の概要**ページにアクセスし、**ポリシーを作成**。
- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**: **Microsoft Defender Antivirus** を選択します。

**設定タブ**で、組織のアンチウイルス設定を設定してください。 利用可能な設定の詳細については、[Microsoft Defender AntivirusのWindows防ウイルスポリシー設定](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/ref-antivirus-defender-settings-windows)をご覧ください。

iOSの設定オプションについては、「[iOS 機能でMicrosoft Defender for Endpointを配置](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)する」をご覧ください。

### 攻撃面の縮小機能を構成する

攻撃面の削減は、組織が攻撃を受けやすい場所を減らすことです。 Defender for Endpoint Plan 1には、以下の攻撃面削減機能が含まれています:

| 機能/性能 | 説明 |
| --- | --- |
| 攻撃面の減少 (ASR) ルール | ASR ルールは、攻撃者がマルウェアを介して一般的に悪用する Windows デバイスでの危険なソフトウェア動作を対象としています (たとえば、ファイルをダウンロードするスクリプトの起動、難読化されたスクリプトの実行、他のプロセスへのコードの挿入など)。 |
| ランサムウェアの軽減策 | フォルダー アクセス制御 (CFA) を構成してランサムウェアの軽減策を設定します。これは、ランサムウェアなどの悪意のあるアプリや脅威から組織の貴重なデータを保護するのに役立ちます。 |
| デバイス コントロール | リムーバブル デバイス (USB ドライブなど) を許可またはブロックするように、organizationのデバイス制御設定を構成します。 |
| ネットワーク保護 | ネットワーク保護を設定して、organizationのユーザーが、インターネット上の危険なドメインや悪意のあるコンテンツにアクセスするアプリケーションを使用できないようにします。 |
| Web 保護 | フィッシング サイト、悪用サイト、その他の信頼されていないサイトや低評価サイトからorganizationのデバイスを保護するように Web 脅威保護を設定します。 Web コンテンツ フィルターを設定して、コンテンツ カテゴリ (レジャー、高帯域幅、成人向けコンテンツ、法的責任など) に基づいて Web サイトへのアクセスを追跡および規制します。 |
| ネットワーク ファイアウォール | 組織のデバイスに出入りするどのネットワーク トラフィックを許可するかを定めるルールを使用して、ネットワーク ファイアウォールを構成します。 |
| アプリケーション制御 | 信頼されたアプリケーションとプロセスのみを Windows デバイスで実行できるようにする場合は、アプリケーション制御規則を構成します。 |

#### 攻撃面の減少 (ASR) ルール

攻撃表面の縮小 (ASR) ルールは、Windows デバイス上のMicrosoft Defenderウイルス対策で使用できます。 使用可能なデプロイ方法については、「 [ASR 規則のデプロイと構成方法](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#deployment-and-configuration-methods-for-asr-rules)」を参照してください。

通常、テストを行わずに[ブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules) モードまたは**警告**モードで**標準の保護規則**を有効にすることができます。 監査 **モードで** 他の ASR ルールをテストしてから、[ **ブロック** ] または [ **警告** ] モードに切り替える必要があります。 詳細については、 [ASR ルールのデプロイ ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment)を参照してください。

#### ランサムウェアの軽減策

[制御されたフォルダー アクセス](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-overview)によってランサムウェアの軽減策が得られます。これにより、信頼されたアプリのみがエンドポイント上の保護されたフォルダーにアクセスできるようになります。

Intuneで制御されたフォルダー アクセスを構成するには、「[エンドポイント セキュリティ ポリシーを使用してIntuneで ASR ルールと除外を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-intune-using-endpoint-security-policies)」を参照してください。 ポリシーの [ **フォルダー アクセスの制御**]、[ **フォルダー アクセスの保護されたフォルダーの制御**] 、および **[フォルダー アクセス許可アプリケーションの制御** ] 設定を使用します。

詳細については、「 [フォルダー アクセスの制御 (CFA) の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-overview)」を参照してください。

#### デバイス制御

リムーバブル デバイス上のリムーバブル デバイスとファイルをブロックまたは許可するように Defender for Endpoint を構成できます。 Intuneではエンドポイントセキュリティの **攻撃面削減** ポリシーを使用します。 詳細な手順は「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#create-endpoint-security-policies)」をご覧ください。

注:

Windows Serverではデバイス制御はサポートされていません。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシーの種類**: **管理**&gt; に移動し、**エンドポイント セキュリティ | 概要** ページで [https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)**ポリシーの作成** を選択します。
- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**: **[デバイス制御**] を選択します。

設定、再利用可能なグループ、割り当て、展開のガイダンスについては、「[Microsoft Intuneでデバイス制御を構成」](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-configure#configure-device-control-with-microsoft-intune)をご覧ください。

#### ネットワーク保護

ネットワーク保護は、フィッシング詐欺やエクスプロイト、その他の悪意のあるコンテンツをホストする可能性のある危険なドメインへのアプリ接続を防ぐのに役立ちます。 Intuneではエンドポイントセキュリティの **アンチウイルス** ポリシーを使いましょう。 詳細な手順は「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#create-endpoint-security-policies)」をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:エンドポイントセキュリティの**管理**&gt;**アンチウイルス** **|[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)の概要**ページにアクセスし、**ポリシーを作成**。
- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**: **Microsoft Defender Antivirus** を選択します。

**設定タブ**の**Defender**セクションで、「**ネットワーク保護を有効にする**」を**「Enabled (ブロックモード)**」に設定してください。 接続をブロックせずにネットワーク保護を評価するには、「 **Enabled(監査モード)**」を選択してください。

ヒント

その他の構成方法や詳細な要件については、「 [ネットワーク保護の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)」を参照してください。

#### Web 保護

ウェブ保護は、組織のデバイスをウェブ脅威や不要なコンテンツから守るのに役立ちます。 ウェブ 脅威保護 や コンテンツフィルタリングも含まれます。

##### Web の脅威に対する保護を構成する

従来のIntuneウェブ **保護** ポリシーは廃止されています。 デバイス上でネットワーク保護とMicrosoft Defender SmartScreenを有効にして、ウェブ脅威保護を設定しましょう。 要件および設定ガイダンスについては [、「ウェブ脅威から組織を守る」](https://learn.microsoft.com/ja-jp/defender-endpoint/web-threat-protection)をご覧ください。

##### Web コンテンツ のフィルター処理を構成する

ウェブコンテンツフィルタリングを有効にし、ポリシーを作成するには [、「ウェブコンテンツフィルタリングをオンに](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering#turn-on-web-content-filtering)する」をご覧ください。

#### ネットワーク ファイアウォール

ネットワーク ファイアウォールは、ネットワーク セキュリティの脅威のリスクを軽減するのに役立ちます。 セキュリティ チームは、組織のデバイスとの間でどのトラフィックの送受信を許可するかを定めるルールを設定できます。 Microsoft Intuneを使用してネットワーク ファイアウォールを構成することをお勧めします。

IntuneでWindowsファイアウォールを設定するには、エンドポイントセキュリティ**ファイアウォール**ポリシーを使用してください。 詳細な手順は「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#create-endpoint-security-policies)」をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:**エンドポイントセキュリティ**の**管理**&gt;**ファイアウォール** |[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)の概要ページにアクセスし、**ポリシーを作成**を選択します。
- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**:**Windowsファイアウォール**を選択します。

**設定**タブで、以下の設定をすべて**True(デフォルト)**に設定してください:

- **ドメイン ネットワーク ファイアウォールを有効にする**
- **プライベート ネットワーク ファイアウォールを有効にする**
- **パブリック ネットワーク ファイアウォールを有効にする**

Intuneのファイアウォールプロファイルについての詳細は、「[Microsoft Intuneのエンドポイントセキュリティポリシーでファイアウォール設定を管理する](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/firewall)」をご覧ください。

ヒント

ファイアウォールの設定は詳細であり、複雑に見える場合があります。 [「Windows Defender ファイアウォールを構成するためのベスト プラクティス](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/configure)」を参照してください。

#### アプリケーション制御

Business for App Control は、ユーザーが実行できるアプリやシステムコアで動作するコードを制限することで、Windowsデバイスを保護します。 App Controlはウイルス対策を補完するものであり、ウイルス対策の代替ではありません。

App Controlの展開計画を立てるには、以下のリソースをご覧ください:

- [Windows 向けアプリケーション制御](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/appcontrol)
- [ビジネスポリシー設計決定のためのアプリコントロール](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/design/understand-appcontrol-policy-design-decisions)
- [ビジネス向け一般的なアプリコントロールのユースケース](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/design/common-appcontrol-use-cases)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mde-plan1-getting-started"} -->
## Microsoft Defender for Endpoint プラン 1 の概要 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mde-plan1-getting-started
- Summary: Defender for Endpoint Plan 1 の使用を開始します。 Microsoft Defender ポータルの使用方法、アラートとデバイスの管理、レポートの表示方法について説明します。

Microsoft Defender ポータル (https://security.microsoft.com) を使用すると、検出された脅威に関する情報の表示、アラートとインシデントの管理、検出された脅威に対する必要なアクションの実行、デバイスの管理を行うことができます。 Microsoft Defender ポータルでは、Defender for Endpoint Plan 1 で取得する脅威保護機能の操作を開始できます。 次のセクションでは、作業を開始する方法について説明します。

- Microsoft Defender ポータル
- インシデント & アラートの表示と管理
- デバイスの管理
- レポートの表示

### Microsoft Defender ポータル

Microsoft Defender ポータル (https://security.microsoft.com) では、アラートの表示、デバイスの管理、レポートの表示を行うことができます。 Microsoft Defender ポータルにサインインすると、次の図のような **[ホーム**] ページから始めます。

[Image: Microsoft Defender XDRのポータル]

[ホーム] ページには、アラート、デバイスの状態、検出された脅威のスナップショット集計ビューがセキュリティ チームに表示されます。 Microsoft Defender XDRは、セキュリティ運用チームが探している情報をすばやく簡単に見つけられるように設定されています。

注:

この記事に示す例は、Microsoft Defender ポータルに表示される例とは異なる場合があります。 ポータルに表示される内容は、ライセンスとアクセス許可によって異なります。 さらに、セキュリティ チームは、カードを追加、削除、再配置することで、organizationのポータルをカスタマイズできます。

#### カードは重要な情報を強調表示し、推奨事項を含めます

[ホーム] ページには、次の図に示カードアクティブ インシデントなどのカードが含まれています。

[Image: アクティブなインシデント カード]

カードには、一目で情報が表示され、リンクまたはボタンが表示され、より詳細な情報を表示できます。 [アクティブ インシデント] カードの例を参照して、[**すべてのインシデントの表示**] を選択してインシデントの一覧に移動できます。

[Image: インシデントの一覧]

#### ナビゲーション バーを使用すると、アラートやアクション センターなどを簡単に見つけることができます

画面の左側にあるナビゲーション バーを使用すると、インシデント、アラート、アクション センター、レポート、設定間を簡単に移動できます。 次の表では、ナビゲーション バーについて説明します。

| ナビゲーション バー項目 | 説明 |
| --- | --- |
| **ホーム** | [Microsoft Defender ポータル](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-security-center-mde)の [ホーム] ページに移動します。 |
| **インシデント & アラート** | [インシデント] と [**アラート]** **を**表示するように展開します。 |
| **インシデント & アラート**&gt;**事件** | **[インシデント**] の一覧に移動します。 インシデントは、アラートがトリガーされたとき、または脅威が検出されたときに作成されます。 既定では、[ **インシデント** ] リストには過去 30 日間のデータが表示され、最新のインシデントが最初に表示されます。  詳細については、「 [インシデント](https://learn.microsoft.com/ja-jp/defender-endpoint/view-incidents-queue)」を参照してください。 |
| **インシデント & アラート**&gt;**アラート** | **[アラート**] リスト ("**アラート キュー**" とも呼ばれます) に移動します。 疑わしいファイル、悪意のあるファイル、プロセス、または動作が検出されると、アラートがトリガーされます。 既定では、[ **アラート** ] リストには過去 30 日間のデータが表示され、最新のアラートが最初に表示されます。  詳細については、「 [アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue)」を参照してください。 |
| **インシデント & アラート**&gt;**Email &コラボレーション アラート** | サブスクリプションに[Office 365のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)が含まれている場合は、電子メールと Office ファイルで潜在的な脅威が検出されたときにアラートが生成されます。 |
| **アクション & 申請**&gt;**アクション センター** | 修復アクションと手動応答アクションを追跡するアクション センターに移動します。 アクション センターでは、次のようなアクティビティが追跡されます。 - Microsoft Defenderウイルス対策で悪意のあるファイルが検出され、そのファイルがブロックまたは削除されます。 - セキュリティ チームがデバイスを分離します。- Defender for Endpoint は、ファイルを検出して検疫します。  詳細については、「 [アクション センター](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center)」を参照してください。 |
| **アクション & 申請**&gt;**提出** | 管理者がレビューのためにファイルを Microsoft に送信できる統合申請ポータルに移動します。 詳細については、「[Microsoft Defender for Endpointでファイルを送信する](https://learn.microsoft.com/ja-jp/defender-endpoint/admin-submissions-mde)」を参照してください。 |
| **セキュア スコア** | 推奨されるアクションとメトリックの一覧と共に、organizationのセキュリティ体制の表現を表示します。  詳細については、「[Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score)」をご覧ください。 |
| **ラーニング ハブ** | Microsoft 365 セキュリティ機能の詳細については、アクセスできるラーニング パスの一覧に移動します。 |
| **試験** | 開始できる無料の Microsoft 365 試用版サブスクリプションの一覧に移動します。 試用版を開始すると、購入やアップグレードに関する情報に基づいた意思決定を行うことができます。 一部の使用条件が適用されます。 [「Microsoft 365 試用版の使用条件](https://go.microsoft.com/fwlink/?linkid=2194722)」を参照してください。 |
| **パートナー カタログ** | セキュリティやその他の設定に役立つ Microsoft パートナーをお探しの場合は、このカタログのパートナーの一覧をチェックします。 |
| **アセット**&gt;**デバイス** | Defender for Endpoint にオンボードされているデバイスの一覧に移動します。 露出やリスク レベルなど、デバイスに関する情報を提供します。  詳細については、「 [デバイス インベントリ](https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview)」を参照してください。 |
| **エンドポイント**&gt;**構成管理**&gt;**ダッシュ ボード** | スコアの向上、機能の設定、デバイスのオンボード、機能の詳細を確認するためのリンクを含む、現在のセキュリティ状態を示すカード付きのダッシュボードに移動します。 |
| **レポート** | [脅威保護レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-protection-reports)、[デバイスの正常性とコンプライアンス](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports) レポート、[Web 保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview)レポートなどのレポートに移動します。 |
| **正常性** | **サービス正常性**と**メッセージ センター**へのリンクが含まれます。 |
| **正常性**&gt;**サービス正常性** | Microsoft 365 管理センターの [サービス正常性] ページに移動します。 このページでは、organizationのサブスクリプションで使用可能なすべてのサービスの正常性状態を表示できます。 |
| **正常性**&gt;**メッセージ センター** | Microsoft 365 管理センターのメッセージ センターに移動します。 メッセージ センターは、計画された変更に関する情報を提供します。 各メッセージには、今後の内容、ユーザーに与える影響、変更の管理方法が記述されています。 |
| **ロール & アクセス許可** | Microsoft Defender ポータルを使用するアクセス許可を付与できます。 アクセス許可は、Microsoft Entra IDのロールを通じて付与されます。 ロールを選択すると、ポップアップ ウィンドウが表示されます。 ポップアップには、ロール グループ内のメンバーを追加または削除できるMicrosoft Entra IDへのリンクが含まれています。  詳細については、「 [ロールベースのアクセス制御を使用したポータル アクセスの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)」を参照してください。 |
| **設定** | Microsoft Defender ポータルの全般設定 (**セキュリティ センター**として一覧表示) と Defender for Endpoint (エンドポイントとして一覧表示) に移動**します**。  詳細については、「 [設定](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender-portal)」を参照してください。 |
| **その他のリソース** | Microsoft Entra IDや Microsoft Purview ポータルなど、その他のポータルとセンターの一覧を表示します。  詳細については、「 [Microsoft セキュリティ ポータルと管理センター](https://learn.microsoft.com/ja-jp/defender-xdr/portals)」を参照してください。 |

ヒント

詳細については、[Microsoft Defender ポータルの概要に関するページを](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-security-center-mde)参照してください。

### インシデント & アラートの表示と管理

Microsoft Defender ポータルにサインインするときは、インシデントとアラートを表示して管理してください。 インシデント **の一** 覧から始めます。 次の図は、重大度が高いインシデントと重大度が中程度のインシデントの一覧を示しています。

[Image: インシデントの一覧]

インシデントを選択して、インシデントの詳細を表示します。 詳細には、トリガーされたアラート、影響を受けたデバイスとユーザーの数、その他の詳細が含まれます。 次の図は、インシデントの詳細の例を示しています。

[Image: インシデントの詳細]

**[アラート**]、[**デバイス**]、[**ユーザー**] タブを使用して、トリガーされたアラート、影響を受けたデバイス、影響を受けたユーザー アカウントなどの詳細情報を表示します。 そこから、デバイスの分離、ファイルの停止と検疫などの手動応答アクションを実行できます。

ヒント

**インシデント** ビューの使用の詳細については、「インシデントの[管理](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-incidents)」を参照してください。

### デバイスを管理する

organizationのデバイスを表示および管理するには、ナビゲーション バーの [**資産**] で [デバイス] を選択**します**。 デバイスの一覧が表示されます。 一覧には、アラートが生成されたデバイスが含まれます。 既定では、表示されるデータは過去 30 日間で、最新の項目が最初に一覧表示されます。 デバイスを選択すると、デバイスの詳細が表示されます。 次の図に示すように、ポップアップ ウィンドウが開きます。

[Image: 選択したデバイスの詳細]

ポップアップ ウィンドウには、デバイスのアクティブなアラートなどの詳細が表示され、デバイスの分離などのアクションを実行するためのリンクが含まれています。

デバイスにアクティブなアラートがある場合は、ポップアップ ウィンドウで表示できます。 個々のアラートを選択して、詳細を表示します。 または、 **デバイスの分離**などのアクションを実行して、デバイスをさらに調査しながら、他のデバイスに感染するリスクを最小限に抑えることができます。

ヒント

詳細については、「 [Defender for Endpoint デバイスの一覧でデバイスを調査する](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines)」を参照してください。

### レポートの表示

Defender for Endpoint Plan 1 では、Microsoft Defender ポータルで複数のレポートを使用できます。 レポートにアクセスするには、次の手順に従います。

1. Microsoft Defender ポータル (https://security.microsoft.com) に移動し、サインインします。
2. ナビゲーション バーで、[レポート] を選択 **します**。
3. 一覧からレポートを選択します。 レポートには以下のような情報が含まれます。

    - 脅威に対する保護のレポート
    - デバイス正常性レポート
    - Web 保護レポート

ヒント

詳細については、「 [脅威保護レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-protection-reports)」を参照してください。

#### 脅威に対する保護のレポート

脅威保護レポートにアクセスするには、Microsoft Defender ポータルで [**レポート**] を選択し、[**脅威の保護**] を選択します。 Threat Protection レポートには、アラートの傾向、状態、カテゴリなどが表示されます。 ビューは、次の図に示すように、 **アラートの傾向** と **アラートの状態**の 2 つの列に配置されます。

[Image: 脅威に対する保護のレポート]

下にスクロールして、各リストのすべてのビューを表示します。

- 既定では、[ **アラート傾向** ] 列のビューには過去 30 日間のデータが表示されますが、過去 3 か月間、過去 6 か月間、またはカスタム時間範囲 (最大 180 日間) のデータを表示するようにビューを設定できます。
- [**アラートの状態**] 列のビューは、前の営業日のスナップショットです。

ヒント

詳細については、「 [Defender for Endpoint の脅威保護レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-protection-reports)」を参照してください。

#### デバイス正常性レポート

デバイス正常性レポートにアクセスするには、Microsoft Defender ポータルで [**レポート**] を選択し、[**デバイスの正常性**] を選択します。 [デバイスの正常性] レポートには、organization内のデバイス間の正常性状態とウイルス対策が表示されます。 脅威保護レポートと同様に、次の図に示すように、ビューはデバイス**の傾向**と**デバイスの概要**の 2 つの列に配置されます。

[Image: デバイス正常性レポート]

下にスクロールして、各リストのすべてのビューを表示します。 既定では、[ **デバイス傾向** ] 列のビューには過去 30 日間のデータが表示されますが、過去 3 か月間、過去 6 か月間、またはカスタム時間範囲 (最大 180 日間) のデータを表示するようにビューを変更できます。 **[デバイスの概要**] ビューは、前の営業日のスナップショットです。

ヒント

詳細については、「デバイスの [正常性](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports)」を参照してください。

#### Web 保護レポート

デバイス正常性レポートにアクセスするには、Microsoft Defender ポータルで [**レポート**] を選択し、[**Web 保護**] を選択します。 Web 保護レポートには、次の図に示すように、悪意のある URL やブロックされた URL へのアクセスの試行など、時間の経過に伴う検出が表示されます。

[Image: Web 保護レポート]

下にスクロールして、Web 保護レポートのすべてのビューを表示します。 一部のビューには、詳細を表示したり、脅威保護機能を構成したり、Defender for Endpoint で例外として機能するインジケーターを管理したりできるリンクが含まれています。

ヒント

詳細については、「 [Web 保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mde-planning-guide"} -->
## Microsoft Defender for Endpointデプロイの概要 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mde-planning-guide
- Summary: デプロイ、セットアップ、ライセンス検証、テナント構成、ネットワーク構成の各段階を開始する方法について説明します。

ヒント

この記事のコンパニオンとして、「[Microsoft Defender for Endpoint セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268087)」を参照してベスト プラクティスを確認し、攻撃面の減少や次世代保護などの重要なツールについて学習します。 環境に基づいてカスタマイズされたエクスペリエンスを実現するには、Microsoft 365 管理センターの「[セキュリティ アナライザー自動セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268088)」にアクセスできます。

Microsoft Defender for Endpointを展開し、デバイスをオンボードすることで、使用可能なセキュリティ機能を最大化し、企業をサイバー脅威からより適切に保護します。 デバイスをオンボードすると、脅威をすばやく特定して停止し、リスクの優先順位を付け、オペレーティング システムとネットワーク デバイス全体で防御を進化させることができます。

このガイドでは、マルチプラットフォーム エンドポイント保護ソリューションとして Defender for Endpoint を展開するのに役立つ 5 つの手順について説明します。 最適なデプロイ ツールの選択、デバイスのオンボード、機能の構成に役立ちます。 各手順は、個別の記事に対応します。

Defender for Endpoint を展開する手順は次のとおりです。

[Image: デプロイ手順]

1. [手順 1 - Microsoft Defender for Endpointデプロイを設定](https://learn.microsoft.com/ja-jp/defender-endpoint/production-deployment)する: この手順では、環境をデプロイの準備に重点を置きます。
2. [手順 2 - ロールとアクセス許可を割り当てる](https://learn.microsoft.com/ja-jp/defender-endpoint/prepare-deployment): Defender for Endpoint を表示および管理するためのロールとアクセス許可を特定して割り当てます。
3. [手順 3 - アーキテクチャを特定し、デプロイ方法を選択](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy)する: アーキテクチャと、organizationに最適なデプロイ方法を特定します。
4. [手順 4 - デバイスのオンボード: デバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)を評価し、Defender for Endpoint にオンボードします。
5. [手順 5 - 機能を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure): デバイスを保護するために Defender for Endpoint セキュリティ機能を構成する準備ができました。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

### 要件

Defender for Endpoint を展開するために必要な前提条件の一覧を次に示します。

- セキュリティ管理者
- 環境が[最小要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)を満たしている
- 環境の完全なインベントリがあります。 次の表は、情報を収集し、関係者が環境を確実に理解するための出発点を示しています。 インベントリは、テクノロジまたはプロセスに必要な潜在的な依存関係や変更を特定するのに役立ちます。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

| 内容 | 説明 |
| --- | --- |
| エンドポイント数 | オペレーティング システムごとのエンドポイントの合計数。 |
| サーバー数 | オペレーティング システムのバージョン別のサーバーの合計数。 |
| 管理エンジン | 管理エンジンの名前とバージョン (System Center Configuration Manager Current Branch 1803 など)。 |
| CDOC ディストリビューション | 高レベルの CDOC 構造 (たとえば、Contoso にアウトソーシングされた階層 1、階層 2、階層 3 は、ヨーロッパとアジアに分散しています)。 |
| セキュリティ情報とイベント (SIEM) | SIEM テクノロジが使用されています。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mde-plugin-wsl"} -->
## Linux 用 Windows サブシステム用のMicrosoft Defender for Endpoint プラグイン (WSL) - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mde-plugin-wsl
- Summary: Linux 用 Windows サブシステムの Defender for Endpoint プラグインを設定して使用する方法について説明します。

この記事では、Linux 用 Windows サブシステム (WSL) 2 のMicrosoft Defender for Endpoint プラグインをインストール、構成、およびトラブルシューティングする方法について説明します。 このプラグインは、対応されるWindowsデバイス上で動作する従来のWSL 2ディストリビューションとWSLコンテナ(WSLc)の両方をサポートし、Microsoft Defender for Endpoint Plan 2にオンボーディングされています。

### 概要

Linux 用 Windows サブシステム (WSL) 2 は、以前のバージョンの WSL (プラグインなしでMicrosoft Defender for Endpointでサポート) を置き換え、Windows とシームレスに統合されたLinux環境を提供しますが、仮想化テクノロジを使用して分離されています。 Microsoft Defender for Endpointプラグインは、従来のWSL 2 Linuxディストリビューションと新しいWSLコンテナ(WSLc)の両方をサポートしています。 Defender for Endpoint for WSL プラグインを使用すると、Defender for Endpoint は、分離されたサブシステムに接続することで、実行中のすべての WSL コンテナーをより詳細に表示できます。

### 前提条件

エンドポイント WSL プラグインのDefenderをインストールする前に、次の前提条件が満たされていることを確認してください。

- WSL バージョン `2.0.7.0` 以降は、少なくとも 1 つのアクティブディストリビューションで実行されている必要があります。 `wsl --update`を実行して、最新バージョンであることを確認します。 `wsl --version`より古いバージョン`2.0.7.0`表示される場合は、`wsl --update --pre-release`を実行して最新の更新プログラムを取得します。
- WSLコンテナ(WSLc)の場合は、WSLバージョン2.9.12以降が必要です。
- Windows クライアント デバイスを Defender for Endpoint にオンボードする必要があります。

#### サポートされるオペレーティング システム

次のオペレーティング システムは、エンドポイント WSL プラグインのDefenderをサポートしています。

- Windows 10 バージョン 2004 以降 (ビルド 19044 以降)
- Windows 11、プラグインで動作する WSL バージョンをサポートします。

### 既知の問題と制限事項

開始する前に、次の考慮事項に注意してください。

- このプラグインでは、 `1.24.522.2`より前のバージョンの自動更新はサポートされていません。 バージョン `1.24.522.2` 以降の場合 すべてのリングで、Windows Update を通じた更新プログラムがサポートされます。 Windows Server Update Services (WSUS)、System Center Configuration Manager (SCCM)、および Microsoft Update カタログを使用したUpdatesは、パッケージの安定性を確保するために、運用リングでのみサポートされます。
- プラグインが完全にインスタンス化されるまで数分、WSL2 インスタンスがオンボードされるまでに最大 30 分かかります。 有効期間が短い WSL コンテナー インスタンスの場合、WSL2 インスタンスが [Microsoft Defender ポータル](https://security.microsoft.com)に表示されない可能性があります。 ディストリビューションが十分に長く (少なくとも 30 分) 実行されている場合、WSL2 インスタンスはMicrosoft Defender ポータルに表示されます。
- カスタム カーネルとカスタム カーネル コマンド ラインの実行はサポートされていません。 プラグインは、その構成での実行をブロックしませんが、カスタム カーネルとカスタム カーネル コマンド ラインを実行している場合、WSL 内での可視性を保証するものではありません。 このような構成は、[Microsoft Intune wsl 設定](https://learn.microsoft.com/ja-jp/windows/wsl/intune)でブロックすることをお勧めします。
- このプラグインは、ARM64 プロセッサを搭載したマシンではサポートされていません。
- プラグインは、Windows 10 と 11 のマルチセッションバリアントではサポートされていません。
- このプラグインは WSL からのイベントを可視化しますが、マルウェア対策、脅威と脆弱性の管理、応答コマンドなどの他の機能は WSL 論理デバイスでは使用できません。
- 検出やアラートの動作はLinuxディストリビューションによって異なる場合があります。

### ソフトウェア コンポーネントとインストーラー ファイル名

インストーラー: `Defenderplugin-x64-2.26.921.1.msi`。 インストーラーは、[Microsoft Defender ポータル](https://security.microsoft.com)のオンボード ページからダウンロードできます。 (**設定**へ&gt;**エンドポイント**&gt;**オンボーディング**&gt;**Linux 用 Windows サブシステム 2(プラグイン)**。)

インストール ディレクトリ:

- `%ProgramFiles%`
- `%ProgramData%`

インストールされているコンポーネント:

- `DefenderforEndpointPlug-in.dll`。 この DLL は、WSL 内で動作するように Defender for Endpoint を読み込むライブラリです。 `%ProgramFiles%\Microsoft Defender for Endpoint plug-in for WSL\plug-in`で見つけることができます。
- `healthcheck.exe`。 このプログラムでは、Defender for Endpoint の正常性状態を確認し、インストールされているバージョンの WSL、プラグイン、Defender for Endpoint を確認できます。 `%ProgramFiles%\Microsoft Defender for Endpoint plug-in for WSL\tools`で見つけることができます。

### エンドポイント WSL プラグインのDefenderをインストールする

Linux 用 Windows サブシステムがまだインストールされていない場合は、次の手順に従います。

1. ターミナルまたはコマンド プロンプトを開きます。 (Windows では、[**スタート]** に移動します&gt;**コマンド プロンプト**。または、スタート ボタンを右クリックし、[**ターミナル**] を選択します)。
2. コマンド`wsl --install`を実行します。
3. WSL がインストールされ、実行されていることを確認します。

    1. ターミナルまたはコマンド プロンプトを使用して、 `wsl --update` を実行して、最新バージョンがあることを確認します。
    2. `wsl` コマンドを実行して、テストの前に WSL が実行されていることを確認します。
4. 次の手順に従って、プラグインをインストールします。

    1. Microsoft Defender ポータルのオンボード セクションからダウンロードした MSI ファイルをインストールします (**設定**&gt;**Endpoints**&gt;**Onboarding**&gt;**Linux 用 Windows サブシステム 2 (プラグイン)**)。
    2. コマンド プロンプト/ターミナルを開き、 `wsl`を実行します。

    [Microsoft Intuneを使用してパッケージをデプロイ](https://learn.microsoft.com/ja-jp/intune/intune-service/apps/lob-apps-windows)できます。

注:

`WslService`が実行されている場合、インストール プロセス中に停止します。 サブシステムを個別にオンボードする必要はありません。 代わりに、プラグインは、Windows ホストがオンボードされているテナントに自動的にオンボードされます。 Microsoft Defender for Endpoint の WSL 用プラグイン向け [KB Update](https://support.microsoft.com/security/microsoft-defender-for-endpoint-update-for-plug-in-for-wsl) の更新プログラム。

### インストール検証チェックリスト

次のチェックリストを使用して、プラグインが正しくインストールされ、想定どおりに実行されていることを確認します。

1. 更新またはインストール後、プラグインが完全に初期化され、ログ出力が書き込まれるまで少なくとも 5 分間待ちます。
2. ターミナルまたはコマンド プロンプトを開きます。 (Windows では、[**スタート]** に移動します&gt;**コマンド プロンプト**。または、スタート ボタンを右クリックし、[**ターミナル**] を選択します)。
3. コマンドを実行します: `cd "%ProgramFiles%\Microsoft Defender for Endpoint plug-in for WSL\tools"`。
4. コマンド`.\healthcheck.exe`を実行します。

    WSLコンテナ(WSLc)については、すべてのアクティブなWSLc VMがHealthCheckの出力にリストアップされているか、そして各VMが健康なDefenderステータスを報告しているかを確認してください。
5. Defender と WSL の詳細を確認し、それらが次の要件と一致するか超えているかを確認します。

    - **プラグイン版**: `2.26.921.1`
    - **WSLバージョン**: `2.9.12` 以降
    - **Defender アプリのバージョン**: `101.26081.0010`
    - **Defender の正常性ステータス**: `Healthy`

### WSL で実行されている Defender のプロキシの設定

Defender for Endpoint の WSL 用プラグインのプロキシ接続を構成できます。 企業がプロキシを使用して Windows ホストで実行されている Defender for Endpoint への接続を提供する場合は、引き続き読み取りを行い、プラグイン用に構成する必要があるかどうかを判断します。

WSL プラグインのMDEにホスト [ウィンドウ EDR テレメトリ プロキシ](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet)構成を使用する場合は、それ以上必要ありません。 Windows EDR テレメトリ プロキシ構成は、プラグインによって自動的に採用されます。

WSL プラグインのMDEにホスト [winhttp プロキシ](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet#configure-the-proxy-server-manually-using-netsh-command)構成を使用する場合は、それ以上何も必要ありません。 ホスト WinHTTP プロキシ構成は、プラグインによって自動的に採用されます。

WSL プラグインのMDEにホスト [ネットワークとネットワーク プロキシ設定](https://support.microsoft.com/Windows/Experience/Connectivity-Networking/use-a-proxy-server-in-windows)を使用する場合は、それ以上何も必要ありません。 ホスト ネットワーク プロキシの構成は、プラグインによって自動的に採用されます。

注:

WSL Defender では、 `http` プロキシのみがサポートされます。

### WSL プラグインがプロキシを選択する方法

ホスト コンピューターに複数のプロキシ設定が含まれている場合、プラグインは次の階層を持つプロキシ構成を選択します。

1. Defender for Endpoint 静的プロキシ設定 (`TelemetryProxyServer`)。
2. `Winhttp` プロキシ（`netsh` コマンドで設定された）。
3. ネットワーク & インターネット プロキシ設定。

    たとえば、ホスト コンピューターに `Winhttp proxy` と `Network & Internet proxy`の両方がある場合、プラグインはプロキシ構成として `Winhttp proxy` を選択します。

注:

`DefenderProxyServer` レジストリ キーはサポートされなくなりました。 WSL で実行されているDefenderのプロキシの設定に関する記事の手順に従って、プラグインでプロキシを構成します。

### WSL で実行されている Defender for Endpoint の接続テスト

Defender for Endpoint 接続テストは、デバイスにプロキシの変更があり、1 時間ごとに実行されるようにスケジュールされるたびにトリガーされます。

wsl マシンを起動したら、5 分間待ってから `healthcheck.exe` を実行します (接続テストの結果は `%ProgramFiles%\Microsoft Defender for Endpoint plug-in for WSL\tools` にあります)。 接続テストが成功すると、正常性チェックによって成功した結果が報告されます。 接続テストが失敗した場合、正常性チェックは状態を `invalid` として報告し、WSL の MDE プラグインからエンドポイント サービス URL のDefenderへのクライアント接続が失敗していることを示します。

注:

`ConnectivityTest` レジストリ キーはサポートされなくなりました。

WSL コンテナー (サブシステムで実行されているディストリビューション) で使用するプロキシを設定するには、「 [WSL の詳細設定の構成](https://learn.microsoft.com/ja-jp/windows/wsl/wsl-config)」を参照してください。

### 機能と SOC アナリスト エクスペリエンスの検証

注:

調査体験は、デバイスタイムライン、アラート、インシデント、高度なハンティングなど、WSL 2およびWSLcワークロードでも同じです。

プラグインをインストールすると、サブシステムとその実行中のすべてのコンテナーが[Microsoft Defender ポータル](https://security.microsoft.com)にオンボードされます。

1. Microsoft Defender ポータルにサインインし、[**デバイス**] ビューを開きます。
2. デバイスインベントリをWSL2タグでフィルタリングしてください。 フィルターされた表示では、Windowsホストと関連するクラシックWSLおよびWSLコンテナデバイスが別々のエントリとして表示されます。

    [Image: デバイス インベントリ フィルターが表示されたスクリーンショット]
3. WSL 用のアクティブな Defender for Endpoint プラグインを使用すると、環境内のすべての WSL インスタンスを確認できます。 これらのインスタンスは、特定のホスト上の WSL 内で実行されているすべてのディストリビューションを表します。 *デバイス*のホスト名は、Windows ホストのホスト名と一致します。 ただし、Linux デバイスとして表されます。

    WSLcインスタンスの場合は、アプリケーション名をWindowsホスト名に付け加えてデバイス名を形成します。

    次に例を示します。

    - デバイスタイプの LAB-HOST はWorkstationがWindowsホストです。
    - デバイスタイプの LAB-HOST サーバーはクラシックなWSL Linuxデバイスです。
    - LAB-HOST-wslcはwslcアプリケーション向けのWSLcデバイスです。
    - LAB-HOST-WSLcHelloWorld はWSLcHelloWorldアプリケーション向けのWSLcデバイスです。

    WindowsホストとクラシックWSLデバイスが同じ名前の場合は、デバイスタイプ欄を使って区別してください。

    [Image: WSL2とWSLcエントリがあるデバイスポータルのスクリーンショット。]
4. デバイス ページを開きます。 [**概要**] ウィンドウのホスティング リンクには、デバイスが Windows ホストで実行されていることが示されます。 このリンクを選択すると、Windows ホストにピボットして、さらに調査や応答を行うことができます。

    [Image: デバイス概要を示すスクリーンショット。]

タイムラインは、Linux上の Defender for Endpoint と同様に設定され、サブシステム内からのイベント (ファイル、プロセス、ネットワーク) が設定されます。 アクティビティと検出は、タイムライン ビューで確認できます。 アラートとインシデントは、必要に応じて生成されます。

### WSL マシンのカスタム タグの設定

このプラグインは、タグ `WSL2`を使用して WSL マシンをオンボードします。 カスタム タグが必要な場合は、次の手順に従って構成します。

1. レジストリ エディターを管理者として開きます。
2. 次の詳細を含むレジストリ キーを作成します。

    - 名前: `GROUP`
    - 型: `REG_SZ` またはレジストリ文字列
    - 値: `Custom tag`
    - パス: `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows 高度な脅威保護\DeviceTagging`
3. レジストリが設定されたら、次の手順に従って wsl を再起動します。

    1. コマンド プロンプトを開き、 `wsl --shutdown`コマンドを実行します。
    2. `wsl` コマンドを実行します。
4. ポータルが変更を反映するまで 5 ~ 10 分待ちます。

注:

`GROUP` レジストリ エントリで構成されたカスタム タグの値には、`_WSL2`が付いています。 たとえば、 `GROUP` レジストリ値が `Microsoft`されている場合、カスタム タグはポータルに `Microsoft_WSL2` として表示されます。

#### プラグインをテストする

WSL2またはWSLc環境でのインストール後にプラグインをテストするには、以下の手順に従ってください:

1. ターミナルまたはコマンド プロンプトを開きます。 (Windows では、[**スタート]** に移動します&gt;**コマンド プロンプト**。または、スタート ボタンを右クリックし、[**ターミナル**] を選択します)。
2. コマンド`wsl`を実行します。
3. [MDE Linux EDR DIY テスト パッケージ](https://aka.ms/MDE-Linux-EDR-DIY)からスクリプト ファイルをダウンロードして抽出します。
4. Linux プロンプトで、コマンド `./mde_linux_edr_diy.sh`を実行します。

    注:

    Microsoft Defender ポータルにイベントが表示されるまでに約 5 分かかります。 WSL2 インスタンスで検出された場合、数分後にアラートがポータルに表示されます。

マシンは、テストを実行する環境内の通常のLinux ホストであるかのように扱います。 特に、新しいプラグインを使用して悪意のある可能性のある動作を表示する機能に関するフィードバックをお寄せください。

#### 高度なハンティングを使用して WSL デバイスを調査する

Advanced Huntingの体験は、WSL 2とWSLコンテナワークロードで同一です。 既存のクエリは変更なしで動作し続けます。

Advanced Hunting スキーマの `DeviceInfo` テーブルの下に、WSL インスタンスを Windows ホスト デバイスにマップするために使用できる `HostDeviceId` という新しい属性があります。 いくつかのサンプル ハンティング クエリを次に示します。

##### 現在の組織/テナントのすべての WSL デバイス ID を取得する

テナント内のすべての WSL デバイス ID を一覧表示するには、次のクエリを使用します。

```kusto
//Get all WSL device ids for the current organization/tenant
let wsl_endpoints = DeviceInfo
| where OSPlatform == "Linux" and isnotempty(HostDeviceId)
| distinct DeviceId;
wsl_endpoints
```

##### WSL デバイス ID とそれに対応するホスト デバイス ID を取得する

次のクエリを使用して、各 WSL デバイス ID を対応する Windows ホスト デバイス ID にマップします。

```kusto
//Get WSL device ids and their corresponding host device ids
DeviceInfo
| where OSPlatform == "Linux" and isnotempty(HostDeviceId)
| distinct WSLDeviceId=DeviceId, HostDeviceId
```

##### curl または wget が実行された WSL デバイス ID の一覧を取得する

次のクエリを使用して、 `curl` または `wget` が実行された WSL デバイスを検索します。

```kusto
//Get a list of WSL device ids where curl or wget was run
let wsl_endpoints = DeviceInfo
| where OSPlatform == "Linux" and isnotempty(HostDeviceId)
| distinct DeviceId;
DeviceProcessEvents
| where FileName == "curl" or FileName == "wget"
| where DeviceId in (wsl_endpoints)
| sort by Timestamp desc
```

### WSL用Defender for Endpointプラグインを更新する

Linux 用 Windows サブシステム 2 (WSL2) 用の Microsoft Defender for Endpoint プラグインは、サブシステムに対するセキュリティの可視性を提供します。 このプラグインは、MSI パッケージとしてダウンロード提供されます。 インストール後、新しい機能をサポートするために、このプラグインを年に複数回更新する必要があります。

更新情報:

- **パッケージ情報**:パッケージサイズはおよそ100MBです
- **KB番号**: [5037621](https://www.catalog.update.microsoft.com/Search.aspx?q=5037621)
- **このアップデートの既知の問題**: 既知の問題と制限事項セクションを参照してください。
- **重要な更新情報**:バージョン 1.24.605.1 以降、Windows Update は手動介入なしでプラグイン更新プログラムを適用できるようになっています。
- **この更新プログラムの取得方法**: 更新プログラムは Windows Update で自動的に取得するか、[Microsoft Update カタログ](https://www.catalog.update.microsoft.com/Search.aspx?q=5037621)から MSI パッケージを手動でダウンロードすることで取得できます。
- **再起動要件**:このアップデートをインストールした後、システムを再起動する必要はありません。
- **このアップデートを削除またはロールバックする方法**: このパッケージはインストール済みアプリからアンインストールできます。
- **インストールされているバージョン番号を確認する方法**: `C:\Program Files\Microsoft Defender for Endpoint plug-in for WSL\tools`からターミナルを開き、`healthcheck.exe`を実行することで、インストールされているバージョン番号を確認できます。 出力には WSL 用 Defender for Endpoint プラグインのバージョンが表示されます。 詳細については、トラブルシューティングを参照してください。

注:

WSL 更新用の Defender for Endpoint プラグインは、同じ KB 番号(5037621)で定期的にリリースされます。

### トラブルシューティング

エンドポイント WSL プラグインのDefenderに関する一般的な問題を診断して解決するには、次のトラブルシューティング手順を使用します。

注:

WSL コンテナ(`wlsc.exe`)のトラブルシューティングについては、「 [WSL コンテナのトラブルシューティング」](https://learn.microsoft.com/ja-jp/windows/wsl/tutorials/wsl-containers#troubleshooting)を参照してください。

#### インストールエラー

`A fatal error was returned by plugin 'DefenderforEndpointPlug-in' Error code: Wsl/Service/CreateInstance/CreateVm/Plugin/ERROR_FILE_NOT_FOUND`など、WSL の起動時にエラーが発生した場合は、WSL インストール用の Defender for Endpoint プラグインに問題があります。 修復するには、次の手順に従います。

1. コントロール パネルで、[**プログラム**&gt;**プログラムと機能**] に移動します。
2. **WSL 用 Microsoft Defender for Endpoint プラグイン**を検索して選択します。 次に、[修復] を選択 **します**。 このアクションでは、適切なファイルを予期されるディレクトリに配置することで、問題を解決する必要があります。

    [Image: コントロール パネルの MDE プラグインの WSL 修復オプションを示すスクリーンショット。]

#### コマンド `healthcheck.exe` には、"'bash' コマンドを使用して WSL ディストリビューションを起動し、5 分で再試行する" という出力が表示されます。

このメッセージが表示された場合は、WSL ディストリビューションを開始し、正常性チェックを再実行する前に待機します。

[Image: PowerShell の出力を示すスクリーンショット。]

1. ターミナル インスタンスを開き、コマンド `wsl`を実行します。
2. 正常性チェックを再実行する前に、少なくとも 5 分間待ちます。

#### `healthcheck.exe` コマンドには、"テレメトリの待機中" という出力が表示される場合があります。 5 分後に再試行してください。

テレメトリの初期化中に、次のメッセージが表示される場合があります。

[Image: ヘルステレメトリーの状態を示すスクリーンショット。]

"テレメトリの待機中" メッセージが表示された場合は、5 分間待ってから `healthcheck.exe`再実行します。

#### Microsoft Defender ポータルにデバイスが表示されないか、タイムラインにイベントが表示されない

次のことを確認します。

- マシン オブジェクトが表示されない場合は、オンボードが完了するまでに十分な時間が経過していることを確認します (通常は最大 10 分)。
- 適切なフィルターを使用し、すべてのデバイス オブジェクトを表示するための適切なアクセス許可が割り当てられていることを確認します。 (たとえば、アカウント/グループは特定のグループに制限されていますか?
- 正常性チェックツールを使用して、プラグインの全体的な正常性の概要を提供します。 ターミナルを開き、`healthcheck.exe`から`%ProgramFiles%\Microsoft Defender for Endpoint plug-in for WSL\tools` ツールを実行します。

    [Image: PowerShell のステータスを示すスクリーンショット。]
- WSL で Defender for Endpoint 接続の接続テストとチェックを有効にします。 接続テストが失敗した場合は、正常性チェックツールの出力をサポート チームに提供します。

#### 接続テストがヘルス チェックで「無効」と報告される

接続テストで `invalid`報告される場合は、次のチェックを使用して問題を診断します。

- コンピューターにプロキシ セットアップがある場合は、コマンド `healthCheck --extendedProxy`を実行します。 これにより、コンピューターに設定されているプロキシと、これらの構成が WSL Defender に対して無効であるかどうかに関する情報が提供されます。

    [Image: healthCheck --extendedProxyコマンド出力のスクリーンショットで、マシン上でWSL Defenderプラグインのプロキシ構成が検出されたことを示しています。]
- `healthCheck --extendedProxy`実行しても接続テストの失敗が解決しない場合は、`.wslconfig`にある`%UserProfile%` ファイルに次の構成設定を含め、WSL を再起動します。 設定の詳細については、「 [WSL 設定」を参照してください](https://learn.microsoft.com/ja-jp/windows/wsl/wsl-config#main-wsl-settings)。

    **Windows 11において**

     ファイルに次の設定を追加して、DNS トンネリングとミラー化されたネットワークを有効にします。

    ```ini
    
    # Settings apply across all Linux distros running on WSL 2
    [wsl2]
    
    dnsTunneling=true
    
    networkingMode=mirrored
    ```

    **Windows 10 の場合**

    DNS プロキシを無効にするには、 `.wslconfig` ファイルに次の設定を追加します。

    ```ini
    # Settings apply across all Linux distros running on WSL 2
    [wsl2]
    
    dnsProxy=false
    ```

#### 接続の問題が解決しない

次の手順に従って、ネットワーク ログを収集します。

1. 管理者権限の PowerShell プロンプトを開きます。
2. ダウンロードして実行します。 `.\collect-networking-logs.ps1`

    ```powershell
    Invoke-WebRequest -UseBasicParsing "https://raw.githubusercontent.com/microsoft/WSL/master/diagnostics/collect-networking-logs.ps1" -OutFile collect-networking-logs.ps1
    Set-ExecutionPolicy Bypass -Scope Process -Force
    .\collect-networking-logs.ps1
    ```
3. 新しいコマンド プロンプトを開き、次のコマンドを実行します: `wsl`。
4. 管理者特権 (admin) コマンド プロンプトを開き、次のコマンドを実行します: `wsl --debug-shell`。
5. デバッグ シェルで、 `mdatp connectivity test`を実行します。
6. 接続テストの完了を許可します。
7. 手順 2 で実行した .ps1 スクリプトを停止します。
8. 生成された .zip ファイルを、`healthcheck.exe --supportBundle`から`%ProgramFiles%\Microsoft Defender for Endpoint plug-in for WSL\tools`実行して収集されたサポート バンドルと共に共有します。

#### サポート バンドルを収集する

サポートの診断情報を収集するには、次の手順を使用してサポート バンドルを生成します。

1. 他の課題や問題が発生した場合は、ターミナルを開きます。 まず、エンドポイント WSL プラグイン ツールのDefender ディレクトリに移動し、`healthcheck.exe` ツールを実行してサポート バンドルを生成します。

    ```powershell
    cd "%ProgramFiles%\Microsoft Defender for Endpoint plug-in for WSL\tools"
    ```

    次に、次のコマンドを実行して、トラブルシューティング用の診断情報を収集するサポート バンドルを生成します。

    ```powershell
    .\healthcheck.exe --supportBundle
    ```

    サポート バンドルは、前のコマンドによって提供されたパスにあります。

    [Image: PowerShell 出力のステータスを示すスクリーンショット。]

#### WSL1 と WSL2

WSL Microsoft Defender エンドポイント プラグインは、WSL 2 で実行されているLinuxディストリビューションをサポートします。 これらの Linux ディストリビューションが WSL 1 に関連付けられている場合は、問題が発生する可能性があります。 そのため、WSL 1 を無効にすることをお勧めします。 Intune ポリシーでこれを行うには、次の手順を実行します。

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

1. [Microsoft Intune管理センター](https://intune.microsoft.com)に移動します。
2. **[デバイス**&gt;**構成プロファイル**&gt;**作成**&gt;**新しいポリシー**] に移動します。
3. **[Windows 10 以降**&gt;**設定カタログ**] を選択します。
4. 新しいプロファイルの名前を作成し、**Linux 用 Windows サブシステム**を検索して、使用可能な設定の完全な一覧を表示して追加します。
5. WSL 2 ディストリビューションのみを使用できるようにするには、[ **WSL1 を許可する** ] 設定を **[無効]** に設定します。

    または、WSL 1 を引き続き使用する場合、または Intune ポリシーを使用しない場合は、PowerShell で次のコマンドを実行して、インストールされている特定のディストリビューションを WSL 1 から WSL 2 に選択的にアップグレードできます。

    ```powershell
    wsl --set-version <YourDistroName> 2
    ```

    今後のすべてのディストリビューションが WSL 2 で既定で作成されるようにするには、PowerShell で次のコマンドを実行して、WSL 2 を既定のバージョンとして設定します。

    ```powershell
    wsl --set-default-version 2
    ```

#### WSL プラグインのリリース リングをオーバーライドする

レジストリ設定を構成することで、プラグインの既定のリリース リングをオーバーライドできます。

- プラグインでは、既定で Windows EDR リングが使用されます。 以前のリングに切り替えたい場合は、レジストリの `OverrideReleaseRing`を以下のいずれかに設定し、WSLを再起動してください:
    - **名前**: `OverrideReleaseRing`
    - **種類**: `REG_SZ`
    - **値**: `Dogfood or External or InsiderFast or Production`
    - **パス**: `Computer\HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Microsoft Defender for Endpoint plug-in for WSL`
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mde-sap-custom-detection-rules"} -->
## 高度なハンティングを使用したカスタム検出ルール: SAP 外部 OS コマンドの保護 (SAPXPG) - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mde-sap-custom-detection-rules
- Summary: Defender for Endpoint で高度なハンティングを使用して、SAP システムで SAPXPG メカニズムを保護する方法について説明します。

SAP Systems では、 `SAPXPG – Transaction Code SM49/SM69`を使用して OS レベルのコマンドを実行できます。 この記事では、Microsoft Defender for Endpointで高度なハンティングを使用して、SAPXPG メカニズムを悪用されないように保護する方法について説明します。 この記事で示す例では、Linuxで実行されている SAP が機能します。ただし、Windows Serverで実行されている SAP の手順は似ています。

### 開始する前に

開始する前に、次の記事を必ずお読みください。

- [カスタム検出ルールを作成](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules)
- [SAP ドキュメント: 外部コマンドとプログラムの開始](https://help.sap.com/doc/saphelp_nw73ehp1/7.31.19/en-US/4b/2b2bed365474fee10000000a421937/frameset.htm)

SAP BASIS チームとセキュリティ チームは、ソリューションをコード開発する必要があります。 SAP BASIS チームは[、Microsoft Defender ポータル](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-security-center-mde)にアクセスできません。また、セキュリティ チームは SAP Batch ジョブと外部コマンドの詳細を把握していません。 両方のチームが連携する必要があります。

### 推奨される実装シーケンス

1. SAP BASIS チームは、すべての SAP 環境 (Dev、QA、PRD) で実行されている外部コマンドとスクリプトを識別して分類します。
2. セキュリティ チームと SAP BASIS チームは、Defender for Endpoint がすべての SAP サーバーに正しくデプロイされ、構成されていることを確認します。 デプロイ ガイダンスについては、次の記事を参照してください。

    - [SAP のLinuxに関するMicrosoft Defender for Endpointのデプロイ ガイダンス](https://aka.ms/mde4sap-linux)
    - [SAP でのWindows ServerでのMicrosoft Defender for Endpoint](https://aka.ms/mde4sap-windows)
3. セキュリティ チームは、すべての SAP サーバーを識別し、 `"InitiatingProcessName" == "sapxpg"`のクエリを実行し、どのサーバーが SAPXPG を開始しているかに関する説明を示します。

    SAPXPG を実行しているサーバーの数を最小限に制限し、ほとんどの SAP サーバーで SAPXPG を禁止することをお勧めします。 また、SAP BASIS チームとセキュリティ チームは、SAPXPG の承認オブジェクトとトランザクション コードへのアクセスを制限する必要があります。
4. SAP BASIS チームは、 `BRTOOLS` (Oracle のお客様向け)、 `AzCopy` (使用されている場合)、印刷またはアーカイブ用のその他の特定のユーティリティなど、"許可されている" ユーティリティについてセキュリティ チームに簡単に説明します。
5. セキュリティ チームは SAP BASIS チームと連携して、SAPXPG のコマンドとパラメーターに対してクエリを実行します。 (悪意のあるペイロードをダウンロードするために使用できる) `wget` を検出するクエリの例を次に示します。

    ```kusto
    
    DeviceProcessEvents
     | where Timestamp >= ago (1d)
     | where (InitiatingProcessFileName == "sapxpg" or  InitiatingProcessFileName =="sapxpg.exe")  and FileName == "wget"
    
    // Query shows SAPXPG commands that execute "wget"
    
    ```

    このクエリは、Linux (`sapxpg`) と Windows (`sapxpg.exe`) で動作するように設計されています。

    もう 1 つのクエリ/ルール設計ロジックは、指定された許可されたコマンド以外のコマンドの実行を SAPXPG でブロックすることです。 次のクエリでは、セットに含まれていないコマンド ("cp"、"ls"、"mkdir") をアラートまたはブロックできます。

    ```kusto
    
    DeviceProcessEvents
     | where Timestamp >= ago (1d)
     | where (InitiatingProcessFileName == "sapxpg" or  InitiatingProcessFileName =="sapxpg.exe")  and FileName !in ("cp", "ls", "mkdir")
    
    //Query shows SAPXPG commands that execute any command other than "cp" or "mv" or mkdir
    
    ```
6. セキュリティ チームは、疑わしいコマンド [を検出するカスタム検出ルールを作成](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules#2-create-new-rule-and-provide-alert-details) します。 疑わしいコマンドには、次のものが含まれます。

    - `ncat`
    - `netcat`
    - `socat`
    - `azcopy`
    - `wget`
    - `curl`
    - `echo`
    - `base64`
    - `/dev/tcp`
    - `pwd`
    - `whoami`
    - `chmod +x`
7. セキュリティ チームは、非運用環境にルールをデプロイします。 セキュリティ チームは検出を監視し、SAP BASIS チームはジョブ/インターフェイスでエラーを監視します。
8. セキュリティ チームは、運用環境にルールをデプロイします。 SAP BASIS チームはジョブとインターフェイスを監視し、セキュリティ チームは生成されたすべてのアラートを監視する必要があります。

### 追加情報

- `sapxpg_trace`を使用して SAPXPG をトレースするには、[SAP ドキュメント: 外部コマンドとプログラムに関する問題の分析に関するページ](https://help.sap.com/doc/saphelp_snc700_ehp01/7.0.1/en-US/4b/272d0ed1341780e10000000a42189c/content.htm?no_cache=true)を参照してください。
- 高度なハンティングの詳細については、「[Microsoft Defenderで高度なハンティングを使用して脅威を事前に検出](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)する」を参照してください。
- カスタム ルールの詳細については、「 [カスタム検出ルールを作成](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules#2-create-new-rule-and-provide-alert-details)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mde-sap-windows-server"} -->
## SAP 環境での Windows Server 上の Microsoft Defender Endpoint - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mde-sap-windows-server
- Summary: EDR やその他の高度なセキュリティ機能を使用したMicrosoft Defender for Endpointと SAP アプリケーションの対話方法について説明します。

organizationで SAP を使用する場合は、Microsoft Defender for Endpointと SAP アプリケーションの[ウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows-server-configure)と[エンドポイントの検出と応答 (EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) 機能の互換性とサポートを理解することが不可欠です。 この記事は、Defender for Endpoint などのエンドポイント保護セキュリティ ソリューションに対して SAP によって提供されるサポートと、それらが SAP アプリケーションとどのように対話するかを理解するのに役立ちます。

この記事では、NetWeaver や S4 Hana などの SAP アプリケーション、LiveCache などの SAP スタンドアロン エンジンと共に、Windows Serverで Defender for Endpoint を使用する方法について説明します。 この記事では、Defender for Endpoint のウイルス対策と EDR 機能について説明します。ただし、Defender for Endpoint には追加の機能が含まれています。 Defender for Endpoint のすべての機能の概要については、「[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)」を参照してください。

この記事では、SAPGUI などの SAP クライアント ソフトウェアや Windows クライアント デバイス上の Microsoft Defender ウイルス対策については説明しません。

### エンタープライズ セキュリティと SAP Basis チーム

エンタープライズ セキュリティは専門家の役割であり、この記事で説明されているアクティビティは、エンタープライズ セキュリティ チームと SAP Basis チームの共同アクティビティとして計画する必要があります。 エンタープライズ セキュリティ チームは、SAP Basis チームと連携し、Defender for Endpoint 構成を共同で設計し、除外を分析する必要があります。

#### Defender for Endpoint の概要を確認する

Defender for Endpoint は[Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/)のコンポーネントであり、SIEM/SOAR ソリューションと統合できます。

SAP を使用してWindows Serverに Defender for Endpoint を計画またはデプロイする前に、少し時間をかけて Defender for Endpoint の概要を確認してください。 次のビデオでは、概要について説明します。

Defender for Endpoint と Microsoft のセキュリティ オファリングの詳細については、次のリソースを参照してください。

- [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft セキュリティのドキュメントとトレーニング](https://learn.microsoft.com/ja-jp/security/)

Defender for Endpoint には、この記事の範囲外の機能が含まれています。 この記事では、次の 2 つの主な領域について説明します。

- **次世代保護** (ウイルス対策保護を含む)。 [次世代保護](https://learn.microsoft.com/ja-jp/defender-endpoint/next-generation-protection) は、Windows 環境向けの他のウイルス対策ソリューションのようなウイルス対策製品です。
- **EDR**。 [EDR 機能は](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) 、疑わしいアクティビティとシステム呼び出しを検出し、ウイルス対策保護をバイパスした脅威に対する保護の追加レイヤーを提供します。

Microsoft やその他のセキュリティ ソフトウェア ベンダーは、脅威を追跡し、傾向情報を提供します。 詳細については、「サイバー脅威[、ウイルス、マルウェア - Microsoft セキュリティ インテリジェンス](https://www.microsoft.com/en-us/wdsi/threats)」を参照してください。

注:

Linuxでの SAP のMicrosoft Defenderについては、「sap [のLinuxでのMicrosoft Defender for Endpointのデプロイ ガイダンス](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-deployment-on-sap)」を参照してください。 Linuxの Defender for Endpoint は、Windows バージョンとは大きく異なります。

### Defender for Endpoint およびその他のセキュリティ ソリューションに関する SAP サポート ステートメント

SAP には、従来のファイル スキャン ウイルス対策ソリューションに関する基本的なドキュメントが用意されています。 従来のファイル スキャン ウイルス対策ソリューションは、既知の脅威のデータベースとファイル署名を比較します。 感染したファイルが特定されると、ウイルス対策ソフトウェアは通常、ファイルを警告して検疫します。 ファイル スキャン ウイルス対策ソリューションのメカニズムと動作は、かなりよく知られており、予測可能です。そのため、SAP サポートは、ファイル スキャンウイルス対策ソフトウェアと対話する SAP アプリケーションの基本的なレベルのサポートを提供できます。

ファイルベースの脅威は、悪意のあるソフトウェアに対して考えられるベクトルの 1 つだけです。 国外に存在するファイルレス マルウェアや、従来のソリューションが対応できないほどの速さで変異する非常に多様な形態を持つ脅威、さらに、侵害されたデバイス上で敵対者が見つけた対象に適応する、人間が操作する攻撃が圧倒的となっています。 従来のウイルス対策セキュリティ ソリューションでは、このような攻撃を阻止するには十分ではありません。 行動ブロックや封じ込めなど、人工知能 (AI) と機械学習 (ML) に基づく機能が必要です。 Defender for Endpoint などのセキュリティ ソフトウェアには、最新の脅威を軽減するための高度な脅威保護機能があります。

Defender for Endpoint は、ファイルの読み取り、ファイル書き込み、ソケットの作成、その他のプロセス レベルの操作など、オペレーティング システムの呼び出しを継続的に監視しています。 Defender for Endpoint EDR センサーは、ローカル NTFS ファイル システムで日和見ロックを取得するため、アプリケーションに影響を与える可能性は低いです。 リモート ネットワーク ファイル システムでは、Opportunistic ロックを使用できません。 まれに、ロックによって、SAP アプリケーションで *Access Denied* などの一般的な非特定エラーが発生する可能性があります。

SAP では、[Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)や [Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) などの EDR/XDR ソフトウェアをサポートすることはできません。 このようなソリューションのメカニズムはアダプティブです。そのため、予測できません。 さらに、問題は再現できない可能性があります。 高度なセキュリティ ソリューションを実行しているシステムで問題が特定された場合、SAP では、セキュリティ ソフトウェアを無効にしてから、問題を再現することを推奨します。 その後、サポート ケースをセキュリティ ソフトウェア ベンダーと共に発生させることができます。

SAP サポート ポリシーの詳細については、「 [3356389 - ウイルス対策または SAP 操作に影響を与えるその他のセキュリティ ソフトウェア](https://me.sap.com/notes/3356389)」を参照してください。

### 推奨される SAP OSS ノート

必要に応じて使用できる SAP 記事の一覧を次に示します。

- [3356389 - SAP 操作に影響を与えるウイルス対策またはその他のセキュリティ ソフトウェア - SAP for Me](https://me.sap.com/notes/3356389)
- [106267 - Windows 上のウイルス スキャナー ソフトウェア - SAP for Me](https://me.sap.com/notes/106267)
- [690449 - トランスポート バッファー ロック ファイル (。LOB) は Windows でブロックされたまま - SAP for Me](https://me.sap.com/notes/690449)
- [2311946 - Windows 上のファイルシステム エラー - SAP for Me](https://me.sap.com/notes/2311946)
- [2496239 - Windows 上のランサムウェア/マルウェア - SAP for Me](https://me.sap.com/notes/2496239)
- [1497394 - Windows の SAP BusinessObjects Business Intelligence Platform 製品のウイルス対策スキャンから除外する必要があるファイルとディレクトリはどれですか? - SAPフォーミー](https://me.sap.com/notes/1497394/E)

注意

Microsoft Defender for Endpointには、[エンドポイント データ損失防止 (エンドポイント](https://learn.microsoft.com/ja-jp/purview/endpoint-dlp-learn-about) DLP) と呼ばれる機能が含まれています。 NetWeaver、S4、Adobe Document Server、アーカイブ サーバー、TREX、LiveCache、または Content Server を実行しているWindows Serverでは、エンドポイント DLP をアクティブ化しないでください。 さらに、エンドポイント DLP が有効になっているWindows 11を実行している Windows ノート PC などの Windows クライアントは、SAP アプリケーションで使用されるネットワーク共有にアクセスしないようにすることが重要です。 構成とポリシーに応じて、Windows クライアント PC がネットワーク共有に DLP 属性を書き込む可能性があります。

DLP が有効になっている SMB 共有やインターフェイス ファイル転送共有に多数のファイルを迅速に書き込む Adobe Document Servers または アーカイブ システムでは、ファイルの破損や "アクセス拒否" メッセージが発生する可能性があります。

SAP ファイル システムを外部の Windows クライアント PC に公開せず、SAP ソフトウェアを実行している Windows サーバーでエンドポイント DLP をアクティブ化しないでください。 Windows クライアントが SAP サーバー共有にアクセスすることを許可しません。 Robocopy または同様のツールを使用して、Adobe Document やその他のインターフェイス ファイルを企業 NAS ソリューションにコピーします。

### Windows Serverの SAP アプリケーション: 推奨事項トップ 10

1. **SAP サーバーへのアクセスを制限し、ネットワーク ポートをブロックし、他のすべての一般的なセキュリティ保護対策を講じるようにします**。 この最初の手順は不可欠です。 脅威の状況は、ファイルベースのウイルスから、ファイルレスの複雑で洗練された脅威へと進化してきました。 **ポートのブロックや VM へのログオン/アクセスの制限**などのアクションは、最新の脅威を完全に軽減するのに**十分とは見なされなくなりました**。
2. **運用システムに展開する前に、まず非運用システムに Defender for Endpoint を展開します**。 テストを行わずに Defender for Endpoint を運用システムに直接デプロイすることは非常にリスクが高く、ダウンタイムにつながる可能性があります。 運用システムへの Defender for Endpoint の展開を遅らせることができない場合は、 [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) と [リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-protection-features-microsoft-defender-antivirus)を一時的に無効にすることを検討してください。
3. **Windows Serverでは、リアルタイム保護が既定で有効になっていることに注意してください**。 Defender for Endpoint に関連する可能性のある問題が特定された場合は、[除外を構成](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-overview)するか、[Microsoft Defender ポータル](https://learn.microsoft.com/ja-jp/defender-endpoint/contact-support)から[サポート ケースを開](https://security.microsoft.com)くことをお勧めします。
4. **SAP Basis チームとセキュリティ チームが Defender for Endpoint デプロイで連携します**。 2 つのチームは、段階的なデプロイ、テスト、監視計画を共同で作成する必要があります。
5. **Defender for Endpoint を展開してアクティブ化する前に、PerfMon (Windows) などのツールを使用してパフォーマンス ベースラインを作成します**。 Defender for Endpoint をアクティブ化する前と後のパフォーマンス使用率を比較します。 詳細については、「 [perfmon](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/perfmon)」を参照してください。
6. **最新バージョンの Defender for Endpoint を展開し、Windows の最新リリースを使用**します(理想的には 2019 以降Windows Server)。 [「Microsoft Defender for Endpointの最小要件」を](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)参照してください。
7. **Microsoft Defenderウイルス対策の特定の除外を構成します**。 たとえば、次の環境です。:

    - バックアップ ファイルを含むディスクを含む DBMS データ ファイル、ログ ファイル、および一時ファイル
    - SAPMNT ディレクトリの内容全体
    - SAPLOC ディレクトリの内容全体
    - TRANS ディレクトリの内容全体
    - TREX などのスタンドアロン エンジンのディレクトリの内容全体

    上級ユーザーは、 [コンテキスト ファイルとフォルダーの除外の使用を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#contextual-exclusions)検討できます。

    DBMS の除外の詳細については、次のリソースを使用してください。

    - **SQL Server**: [SQL Serverで動作するようにウイルス対策ソフトウェアを構成する](https://learn.microsoft.com/ja-jp/troubleshoot/sql/database-engine/security/antivirus-and-sql-server)
    - **Oracle**: [Oracle データベース サーバーでウイルス対策を構成する方法 (Doc ID 782354.1)](https://support.oracle.com/knowledge/Oracle%20Database%20Products/782354_1.html)
    - **DB2**: [Linux のウイルス対策ソフトウェアから除外する DB2 ディレクトリ](https://www.ibm.com/support/pages/which-db2-directories-exclude-linux-anti-virus-software)（Windows Server でも同じコマンドを使用）
    - **SAP ASE: SAP** にお問い合わせください
    - **MaxDB**: SAP にお問い合わせください
8. **Defender for Endpoint の設定を確認します**。 Microsoft Defender SAP アプリケーションを使用したウイルス対策には、ほとんどの場合、次の設定が必要です。

    ```properties
    
    AntivirusEnabled                   : True
    AntivirusSignatureAge              : 0
    BehaviorMonitorEnabled             : True
    DefenderSignaturesOutOfDate        : False
    IsTamperProtected                  : True
    RealTimeProtectionEnabled          : True
    
    ```
9. **[Intune](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security)や [Defender for Endpoint セキュリティ設定管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)などのツールを使用して、Defender for Endpoint を設定します**。 このようなツールは、Defender for Endpoint が正しく構成され、均一に展開されていることを確認するのに役立ちます。 Defender for Endpoint セキュリティ設定管理を使用するには、次の手順に従います。

    注:

    IntuneはMicrosoft Defender for Endpointの一部ではない別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intuneをお持ちでない場合は、このステップで説明しているエンドポイントセキュリティ設定管理にはDefenderをご利用ください。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

    1. [Microsoft Defender ポータル](https://security.microsoft.com)で、[**エンドポイント**&gt;**構成管理**&gt;**Endpoint セキュリティ ポリシー**] に移動します。
    2. [ **新しいポリシーの作成] を**選択し、ガイダンスに従います。 詳細については、「[Microsoft Defender for Endpointでのエンドポイント セキュリティ ポリシーの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)」を参照してください。
10. **Defender for Endpoint の最新リリースを使用します**。 Windows 上の Defender for Endpoint にはいくつかの新機能が実装されており、これらの機能は SAP システムでテストされています。 これらの新機能により、ブロックが削減され、CPU 消費量が削減されます。 新機能の詳細については、「[Microsoft Defender for Endpointの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/whats-new-in-microsoft-defender-endpoint)」を参照してください。

### デプロイ方法

SAP と Microsoft はどちらも、すべての開発、QAS、運用システムに Defender for Endpoint を Windows に直接展開すること、および/または慎重なテストと監視を行わずに同時に展開することはお勧めしません。 適切なテストを行わずに制御できない方法で Defender for Endpoint やその他の同様のソフトウェアを展開したお客様は、結果としてシステムのダウンタイムが発生しました。

Windows 上の Defender for Endpoint とその他のソフトウェアまたは構成の変更は、まず開発システムに展開し、QAS で検証してから、運用環境にのみデプロイする必要があります。

[Defender for Endpoint セキュリティ設定管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)などのツールを使用して、テストを行わずに Defender for Endpoint を SAP ランドスケープ全体にデプロイすると、ダウンタイムが発生する可能性があります。

チェックする内容の一覧を次に示します。

1. **[改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)が有効になっている Defender for Endpoint を展開**します。 問題が発生した場合は、 [トラブルシューティング モードを](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable)有効にし、 [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)を無効にし、 [リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-protection-features-microsoft-defender-antivirus)を無効にして、 [スケジュールされたスキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans)を構成します。
2. DBMS ベンダーの推奨事項に従って、DBMS **ファイルと実行可能ファイルを除外**します。
3. **SAPMNT、SAP TRANS\_DIR、スプール、ジョブ ログの各ディレクトリを分析します**。 100,000 を超えるファイルがある場合は、ファイルの数を減らすためにアーカイブを検討してください。
4. **SAPMNT に使用される共有ファイル システムのパフォーマンス制限とクォータを確認します**。 SMB 共有ソースには、NetApp アプライアンス、Windows Server共有ディスク、または SMB Azure Filesがあります。
5. **共有ストレージ サーバーが過負荷になる可能性があるため、すべての SAP アプリケーション サーバーが SAPMNT 共有を同時にスキャンしないように除外を構成**します。
6. **一般に、ホスト インターフェイス ファイルは、SAP 以外の専用ファイル サーバー上にあります**。 インターフェイス ファイルは、攻撃ベクトルとして認識されます。 この専用ファイル サーバーでリアルタイム保護をアクティブにする必要があります。 SAP サーバーは、インターフェイス ファイルのファイル サーバーとして使用しないでください。

    注:

    一部の大規模な SAP システムには、それぞれ 20 を超える SAP アプリケーション サーバーがあり、同じ SAPMNT SMB 共有に接続されています。 同じ SMB サーバーを同時にスキャンするアプリケーション サーバーが 20 台の場合、SMB サーバーが過負荷になる可能性があります。 通常のスキャンから SAPMNT を除外することをお勧めします。

### SAP でのWindows Serverでの Defender for Endpoint の重要な構成設定

1. **[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)の概要を確認**します。 特に、 [次世代の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/next-generation-protection) と [EDR](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) に関する情報を確認してください。

    注:

    *Defender* という用語は、製品とソリューションのスイート全体を指すために使用される場合があります。 「[Microsoft Defender XDRとは」](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)を参照してください。 この記事では、Defender for Endpoint のウイルス対策と EDR 機能について説明します。
2. **Microsoft Defenderウイルス対策の状態を確認する**

    - **[Get-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mppreference)**: 次の PowerShell コマンドを実行します。

        ```powershell
        Get-MpPreference | Select-Object -Property DisableCpuThrottleOnIdleScans, DisableRealtimeMonitoring, DisableScanningMappedNetworkDrivesForFullScan , DisableScanningNetworkFiles, ExclusionPath, MAPSReporting 
        ```

        予期される出力:

        ```output
        
        DisableCpuThrottleOnIdleScans                 : True
        DisableRealtimeMonitoring                     : False
        DisableScanningMappedNetworkDrivesForFullScan : True
        DisableScanningNetworkFiles                   : False
        ExclusionPath                                 : <<configured exclusions show here>>
        MAPSReporting                                 : 2
        ```
    - **[Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus?view=windowsserver2022-ps&preserve-view=true)**: 次の PowerShell コマンドを実行します。

        ```powershell
        Get-MpComputerStatus |Select-Object -Property AMRunningMode, AntivirusEnabled, BehaviorMonitorEnabled, IsTamperProtected , OnAccessProtectionEnabled, RealTimeProtectionEnabled    
        ```

        予期される出力:

        ```output
        AMRunningMode             : Normal
        AntivirusEnabled          : True
        BehaviorMonitorEnabled    : True
        IsTamperProtected         : True
        OnAccessProtectionEnabled : True
        RealTimeProtectionEnabled : True
        ```
3. **EDR の状態を確認**します。次の PowerShell コマンドを実行してコマンド プロンプトを開き、次のコマンドを実行します。

    ```powershell
    Get-Service -Name sense | Format-List *
    ```

    出力は次の例のようになります。

    ```output
    Name        : sense
    RequiredServices  : {}
    CanPauseAndContinue : False
    CanShutdown     : False
    CanStop       : False
    DisplayName     : Windows Defender Advanced Threat Protection Service
    DependentServices  : {}
    MachineName     : .
    ServiceName     : sense
    ServicesDependedOn : {}
    ServiceHandle    :
    Status       : Running
    ServiceType     : Win32OwnProcess
    StartType      : Automatic
    Site        :
    Container      :
    ```

    表示する値は、 `Status: Running` と `StartType: Automatic`です。 詳細については、「[イベント ビューアーを使用してイベントとエラーを確認](https://learn.microsoft.com/ja-jp/defender-endpoint/event-error-codes)する」を参照してください。
4. **Microsoft Defenderウイルス対策が最新の状態であることを確認します**。 ウイルス対策保護を最新の状態に保つ最善の方法は、Windows Updateを使用する方法です。 問題が発生した場合やエラーが発生した場合は、セキュリティ チームにお問い合わせください。

    更新プログラムの詳細については、「[Microsoft Defenderウイルス対策セキュリティ インテリジェンスと製品の更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。
5. **[動作の監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavioral-blocking-containment)が有効になっていることを確認します**。 改ざん防止が有効になっている場合、動作の監視は既定でオンになります。 特定の問題が特定されない限り、改ざん防止が有効になっている、動作の監視が有効になっている、リアルタイム監視が有効になっているという既定の構成を使用します。

    詳細については、「 [組み込みの保護はランサムウェアからの保護に役立つ](https://learn.microsoft.com/ja-jp/defender-endpoint/built-in-protection)」を参照してください。
6. **[リアルタイム保護が有効](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus)になっていることを確認します**。 Windows 上の Defender for Endpoint の現在の推奨事項は、特定の問題が特定されない限り、改ざん防止を有効にし、動作監視を有効にし、リアルタイムの監視を有効にすることです。

    詳細については、「 [組み込みの保護はランサムウェアからの保護に役立つ](https://learn.microsoft.com/ja-jp/defender-endpoint/built-in-protection)」を参照してください。
7. **スキャンがネットワーク共有でどのように機能するかに注意してください**。 既定では、Windows 上の Microsoft Defender ウイルス対策コンポーネントは、これらのファイルがプロセスによってアクセスされるときに SMB 共有ネットワーク ファイル システム (Windows サーバー共有`\\server\smb-share`や NetApp 共有など) をスキャンします。

    Windows 上[の Defender for Endpoint の EDR](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) では、SMB 共有ネットワーク ファイル システムがスキャンされる場合があります。 EDR センサーは、ファイルの変更、削除、および移動操作中に EDR 分析に関心があると特定された特定のファイルをスキャンします。

    Linuxの Defender for Endpoint は、[スケジュールされたスキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scan-crontab)中に NFS ファイル システムをスキャンしません。
8. **センサーの正常性または信頼性に関する問題のトラブルシューティング**。 このような問題のトラブルシューティングを行うには、 [Defender for Endpoint クライアント アナライザー ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)を使用します。 Defender for Endpoint クライアント アナライザーは、オンボードされた Windows、Linux、または Mac デバイスでセンサーの正常性または信頼性の問題を診断するときに役立ちます。 最新バージョンの Defender for Endpoint クライアント アナライザーについては、 https://aka.ms/MDEClientAnalyzerを参照してください。
9. ヘルプ**が必要な場合は、サポート ケースを開きます**。 「[Microsoft Defender for Endpoint サポートに問い合わせる」を参照](https://learn.microsoft.com/ja-jp/defender-endpoint/contact-support)してください。
10. **[Microsoft Defender for Cloud](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-cloud-introduction) で運用環境の SAP VM を使用している場合は、Defender for Cloud によって Defender for Endpoint 拡張機能がすべての VM にデプロイされていることに注意してください**。 VM が Defender for Endpoint にオンボードされていない場合は、攻撃ベクトルとして使用できます。 運用環境に展開する前に Defender for Endpoint のテストにさらに時間が必要な場合は、 [サポートにお問い合わせください](https://learn.microsoft.com/ja-jp/defender-endpoint/contact-support)。

### 役立つコマンド: Windows Server 上の SAP 向け Microsoft Defender for Endpoint

このセクションには、PowerShell とコマンド プロンプトを使用して Defender for Endpoint 設定を確認または構成するコマンドが含まれています。

#### Microsoft Defenderウイルス対策の定義を手動で更新する

以下のいずれかの方法を実行します。

- Windows Update（ウィンドウズの更新機能）
- [MpCmdRun コマンド ライン ユーティリティ](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-network-connections-microsoft-defender-antivirus):

    管理者特権のコマンド プロンプト ([ **管理者として実行**] を選択して開いたコマンド プロンプト ウィンドウ) で、次のコマンドを実行します。

    ヒント

    最初のコマンドは、ディレクトリを &lt; の最新バージョンの &gt;antimalware プラットフォーム バージョン`%ProgramData%\Microsoft\Windows Defender\Platform\<antimalware platform version>`に変更します。 そのパスが存在しない場合は、 `%ProgramFiles%\Windows Defender`に移動します。

    ```dos
    (set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1
    
    MpCmdRun.exe -SignatureUpdate
    ```

    次のような出力が表示されます。

    ```console
    UpdateLogging: UpdateSessionGuid: 5A694F08-0962-4358-A370-95419D0A2EAE
    Signature update started . . .
    
    Service Version: 4.18.26010.5
    Engine Version: 1.1.26010.1
    AntiSpyware Signature Version: 1.445.727.0
    AntiVirus Signature Version: 1.445.727.0
    Signature update finished.
    ```
- [Update-MpSignature](https://learn.microsoft.com/ja-jp/powershell/module/defender/update-mpsignature):

    1. 管理者特権の PowerShell セッション ([ **管理者として実行**] を選択して開いた PowerShell ウィンドウ) を開きます。 例:

        1. **[スタート**] メニューを開き、「**powershell**」と入力します。
        2. **PowerShell 7 (x64)** または**結果Windows PowerShell**右クリックし、[**管理者として実行**] を選択します。
    2. 管理者特権の PowerShell セッションで、次のコマンドを実行します。

        ```powershell
        Update-MpSignature
        ```

#### ブロック モードの EDR がオンかどうかを判断する

[ブロック モードの EDR](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode) では、Microsoft Defenderウイルス対策がプライマリ ウイルス対策製品ではなく、パッシブ モードで実行されている場合に、悪意のあるアーティファクトからの保護が強化されます。 ブロック モードの EDR が有効かどうかを判断するには、次のコマンドを実行します。

```powershell
Get-MPComputerStatus|select AMRunningMode
```

*通常*モードと*パッシブ モード*の 2 つのモードがあります。 SAP システムをテストするときに `AMRunningMode = Normal` を使用しました。

このコマンドの詳細については、「 [Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus?view=windowsserver2022-ps&preserve-view=true)」を参照してください。

#### ウイルス対策の除外を構成する

除外を構成する前に、SAP Basis チームがセキュリティ チームと調整していることを確認してください。 除外は、VM レベルではなく一元的に構成する必要があります。 共有 SAPMNT ファイル システムの除外など、一部の除外は[、Microsoft Intune管理ポータル](https://intune.microsoft.com)でポリシーを使用して構成する必要があります。

除外を表示するには、次のコマンドを使用します。

```powershell

Get-MpPreference | Select-Object -Property ExclusionPath

```

このコマンドの詳細については、「 [Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus?view=windowsserver2022-ps&preserve-view=true)」を参照してください。

除外の詳細については、次のリソースを参照してください。

- [除外の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-overview)
- [Microsoft Defender ウイルス対策のカスタム除外を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)
- [コンテキスト ファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#contextual-exclusions)

#### EDR 除外を構成する

EDR からファイル、パス、またはプロセスを除外することはお勧めしません。このような除外は、最新の非ファイル ベースの脅威からの保護を侵害するためです。 必要に応じて、[Microsoft Defender ポータル](https://security.microsoft.com)でサポート ケースを開き、除外する実行可能ファイルやパスを指定します。 詳細については、「[Microsoft Defender for Endpoint サポートに問い合わせる](https://learn.microsoft.com/ja-jp/defender-endpoint/contact-support)」を参照してください。

#### テスト目的で Windows で Defender for Endpoint を無効にする

注意

問題を解決または分離するための他の代替手段がない限り、セキュリティ ソフトウェアを無効にすることはお勧めしません。

Defender for Endpoint は、 [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) を有効にして構成する必要があります。 Defender for Endpoint を一時的に無効にして問題を特定するには、 [トラブルシューティング モードを](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable)使用します。

Microsoft Defender ウイルス対策ソリューションのさまざまなサブコンポーネントをシャットダウンするには、次のコマンドを実行します。

```powershell

Set-MPPreference -DisableTamperProtection $true
Set-MpPreference -DisableRealtimeMonitoring $true
Set-MpPreference -DisableBehaviorMonitoring $true
Set-MpPreference -MAPSReporting Disabled
Set-MpPreference -DisableIOAVProtection $true
Set-MpPreference -EnableNetworkProtection Disabled

```

これらのコマンドの詳細については、「 [Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true)」を参照してください。

重要

デバイスで EDR サブコンポーネントをオフにすることはできません。 EDR をオフにする唯一の方法は、 [デバイスをオフボードすることです](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-script#offboard-devices-using-a-local-script)。

[クラウド提供の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus) (Microsoft Advanced Protection Service または MAPS とも呼ばれます) をオフにするには、次のコマンドを実行します。

```powershell

PowerShell Set-MpPreference -MAPSReporting 0
PowerShell Set-MpPreference -MAPSReporting Disabled

```

クラウドによる保護の詳細については、次のリソースを参照してください。

- [クラウド保護と Microsoft Defender ウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)
- [Microsoft Defender ウイルス対策でのクラウド保護とサンプルの送信](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-antivirus-sample-submission) (セキュリティ ポリシーで自動サンプル送信を使用するかどうかを検討している場合)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mde-sdp-strategy"} -->
## 安全なデプロイ プラクティスを使用して環境を保護する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mde-sdp-strategy
- Summary: 環境を保護および管理するための安全なデプロイ プラクティスを計画、実装、導入、管理する

Microsoft Defender for Endpointは、[Windows でセキュリティ ツールを管理するためのベスト プラクティス](https://www.microsoft.com/en-us/security/blog/2024/07/27/windows-security-best-practices-for-integrating-and-managing-security-tools/)に従って、回復性、パフォーマンス、互換性を最適化しながら、高度な敵対者から組織を保護するのに役立ちます。 Microsoft Defender for Endpointを最新の状態に保つことは、新しいマルウェアや攻撃手法から保護するために必要な最新のテクノロジと機能をデバイスに確実に備えるために不可欠です。

Microsoft は安全なデプロイ プラクティス (SDP) に従い、重要な新製品機能を提供すると同時に、エンドポイントのパフォーマンスと可用性に予期しない影響を与える更新プログラムのリスクを最小限に抑えます。 この記事では、SDP に対する Defender for Endpoint のアプローチと、顧客が独自のロールアウト プロセスを管理して、独自のビジネス、技術、およびセキュリティの要件を満たすために追加の制御レイヤーを追加する方法について説明します。

### アプローチと更新の種類

Microsoft Defender for Endpointは、内部デバイスの複数のイテレーションにわたってすべての認定テストと検証テストが完了した後にのみ、更新プログラムを外部に出荷します。

Defender for Endpoint は、次の 2 つの異なる更新メカニズムに SDP を適用します。

- 毎月更新され、カーネル モード コンポーネントを更新する可能性があるソフトウェアとドライバーの更新。
- セキュリティ インテリジェンスと検出ロジックの更新。1 日に複数回更新し、ユーザー モード コンポーネントにのみ適用できます。

### 毎月の SDP ソフトウェアとドライバーの更新

Defender for Endpoint は、新しい機能を追加し、既存の機能を改善し、バグを解決する毎月のソフトウェアとドライバーの更新プログラムをリリースします。

Defender for Endpoint のカーネル ドライバーは、プロセスの実行、ファイルの作成、ネットワーク アクティビティなどのシステム全体のシグナルをキャプチャします。 これらのドライバーは、安定化とテストに数週間を費やした後、段階的かつ段階的なデプロイ プロセスを通じて、Windows Updateを通じて更新されます。 デプロイ評価では、ハードウェアとソフトウェアの構成全体で、信頼性、パフォーマンス、バッテリー、アプリケーションの互換性などの主要なメトリックを監視します。

Defender for Endpoint のソフトウェア更新プログラムとドライバー更新プログラムをロールアウトするプロセスを次の図に示します。

[Image: Defender for Endpoint のソフトウェアとドライバーの更新プログラムをロールアウトするプロセスを示すスクリーンショット。]

#### 毎月の更新プログラム向け Microsoft SDP

すべてのコードとコンテンツの変更は、広範な検証と安定性テストと共に、エンジニアリング リリース ゲートを通過します。 認定と検証プロセスの後、Microsoft は、安定化リングと呼ばれる複数のデバイス グループを通じて更新プログラムを出荷します。 最初の安定化リングは、Microsoft の数十万人の従業員と数百万の内部デバイスを対象としています。 これにより、新たなマルウェアや攻撃手法から防御するために必要な最新のテクノロジと機能がデバイスに確実に装備されます。

Microsoft は、各リング内で、製品の動作やパフォーマンス、誤検知、機能と信頼性の問題などの品質信号を注意深く監視してから、より広範なデバイスセットに更新プログラムをロールアウトします。

内部テストが正常に完了すると、Microsoft は、安定性を確保するために、時間差しの方法で更新プログラムを外部にリリースします。 この間、Microsoft は継続的にロールアウトを監視し、更新プログラム パッケージを元に戻すか再発行することで、問題に対する迅速な対応とリモート解決を保証します。

#### 月次更新向け Customer SDP

Microsoft の安全な展開プラクティスに加えて、組織は、さまざまなコントロールを使用して、独自の安全な展開プラクティスを使用して毎月の更新プログラムを管理することもできます。

- [デバイスへのエージェント更新プログラムの配信を制御するために、Microsoft Defender 更新プログラム用のカスタム段階的ロールアウト プロセスを作成します](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-updates)。 お客様は、デバイス グループに割り当てられているリングと、各リングが更新プログラムを受け取るタイミングを制御できます。 たとえば、以前のリングに低い値の資産を配置し、後のリングに高い値の資産を配置します。
- パッチ管理ソフトウェアとセキュリティ コンポーネント更新プログラムのプラクティスを適用します。これは、毎月の最新の累積的なUpdates (LCU) の形式でも入手できます。
- [ロールバック コントロール](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates#how-to-roll-back-an-update)または自動ロールバック オプションを使用して、コンポーネントを最新の既知の良好な状態に戻すかリセットします。

注:

大規模なデバイス グループ間で更新プログラムをロールバックする場合は、注意が必要です。

### 毎日の SDP セキュリティ インテリジェンスと検出ロジックの更新

Microsoft は、デバイスにインストールされたセキュリティ インテリジェンス更新プログラムをリリースし、最新の既知のサイバー脅威を Defender for Endpoint が中和できるようにするリアルタイムのローカルおよびクラウドベースの機械学習モデル、動作分析、ヒューリスティックを補完します。

お客様を保護するためにこれらの更新プログラムを配信する必要がある頻度が高いため、同じデプロイ プロセスを通じて更新プログラムをデプロイすることはできません。 そのため、Defender for Endpoint には、インテリジェンス更新プログラムにカーネルの変更は含まれません。 代わりに、毎日の更新は、オペレーティング システムのユーザー モードで実行されるコンポーネントにのみ配信されます。 このアプローチは、これらのより頻繁な更新が広範なオペレーティング システムに影響を与えるリスクを軽減するのに役立ち、万が一エラーが発生した場合は、システムクラッシュなどの重大な悪影響のリスクを制限し、デバイスを自動的に回復できるようにします。

#### 日次更新用 Microsoft SDP

ソフトウェアとドライバーの更新のプロセスと同様に、Microsoft は広範なテストの後にセキュリティ インテリジェンス更新プログラムを出荷し、内部デバイスから開始し、顧客に早期アクセスし、制御された段階的な方法で外部にリリースします。 Microsoft はテレメトリを継続的に監視し、クラウドを通じて問題を数分で軽減できます。

#### 日次更新用顧客 SDP

お客様は、さまざまな手段を使用して、セキュリティ インテリジェンスの更新プログラムを独自の安全な展開ポリシーで管理することもできます。

- [企業ネットワーク](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment-group-policy-network-share#setting-up-the-pilot-environment)またはソフトウェア管理ソリューションを使用して更新プログラムをステージングします。
- 重要なシステムに対して、より低い頻度で更新プログラムを適用します。 毎日のリリースは、インフラストラクチャの実行に不可欠なサーバーなど、特定のデバイス グループに対してより低い頻度で適用できます。
- [ロールバック コントロールを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates#how-to-roll-back-an-update)使用して、コンポーネントを最新の既知の良好な状態に戻すかリセットします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mde-sec-ops-guide"} -->
## Defender for Endpoint のセキュリティ操作ガイド - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mde-sec-ops-guide
- Summary: SecOps 担当者がMicrosoft Defender for Endpointを管理するための規範的なプレイブック。

この記事では、organizationでMicrosoft Defender for Endpointを正常に運用するための要件とタスクの概要について説明します。 これらのタスクは、セキュリティ オペレーション センター (SOC) が検出されたセキュリティ脅威Microsoft Defender for Endpoint効果的に検出して対応するのに役立ちます。

この記事では、セキュリティ チームがorganizationに対して実行できる、毎日、毎週、毎月、アドホックなタスクについても説明します。

注:

これらは推奨される手順です。目的に合っていることを確認するために、独自のポリシーと環境に対してそれらをチェックします。

### 前提条件

Microsoft Defender エンドポイントは、通常のセキュリティ操作プロセスをサポートするように設定する必要があります。 このドキュメントでは取り上げませんが、次の記事では構成とセットアップに関する情報を提供します。

- [**Defender for Endpoint の一般的な設定を構成する**](https://learn.microsoft.com/ja-jp/defender-endpoint/preferences-setup)

    - 全般
    - アクセス許可
    - ルール
    - デバイス管理
    - Microsoft Defender セキュリティ センターのタイム ゾーン設定を構成する
- **Microsoft Defender XDR のインシデント通知を設定する**

    定義済みのMicrosoft Defender XDRインシデントに関する電子メール通知を取得するには、電子メール通知を構成することをお勧めします。 詳細については、「 [電子メールによるインシデント通知](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview#incident-notifications-by-email)」を参照してください。
- **SIEM に接続する (Sentinel)**

    既存のセキュリティ情報とイベント管理 (SIEM) ツールがある場合は、それらをMicrosoft Defender XDRと統合できます。 詳細については、「[SIEM ツールを Microsoft Defender XDR と統合する」および「Microsoft Sentinel](https://learn.microsoft.com/ja-jp/defender-xdr/configure-siem-defender)[との統合Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-365-defender-sentinel-integration)」を参照してください。
- **データ検出の構成を確認する**

    Microsoft Defender for Endpointデバイス検出の構成を確認して、必要に応じて構成されていることを確認します。 詳細については、「 [デバイス検出の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery)」を参照してください。

### 毎日のアクティビティ

#### 全般

- **アクションを確認する**

    アクション センターで、環境で実行されたアクション (自動と手動の両方) を確認します。 この情報は、自動調査と応答 (AIR) が期待どおりに実行されていることを検証し、レビューする必要がある手動アクションを特定するのに役立ちます。 詳細については、「 [アクション センターにアクセスして修復アクションを確認する」を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center)。

#### セキュリティ運用チーム

- **Microsoft Defender XDR インシデント キューを監視する**

    Microsoft Defender for Endpointが侵害のインジケーター (IOC) または攻撃のインジケーター (IOA) を識別し、アラートを生成すると、アラートはインシデントに含まれ、Microsoft Defender ポータル () の https://security.microsoft.com] キューに表示されます。

    これらのインシデントを確認して Microsoft Defender for Endpoint のアラートに対応し、インシデントの修復が完了したら解決してください。 詳細については、「[電子メールによるインシデント通知](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview#incident-notifications-by-email)」および「[Microsoft Defender for Endpoint インシデント キューの表示と整理」を](https://learn.microsoft.com/ja-jp/defender-endpoint/view-incidents-queue)参照してください。
- **誤検知と検知漏れを管理する**

    インシデント キューを確認し、誤検知と偽陰性の検出を特定し、レビューのために送信します。 これにより、環境内のアラートを効果的に管理し、アラートの効率を高めるのに役立ちます。 詳細については、「[Microsoft Defender for Endpoint での誤検知/検知漏れへの対処](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-false-positives-negatives)」を参照してください。
- **脅威分析の影響が大きい脅威を確認する**

    脅威分析を確認して、環境に影響を与えているキャンペーンを特定します。 「影響の大きい脅威」の表に、organizationに最も影響を与えた脅威の一覧を示します。 このセクションでは、アクティブなアラートを持つデバイスの数によって脅威をランク付けします。 詳細については、「 [脅威分析を通じて新たな脅威を追跡して対応する](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-analytics#view-the-threat-analytics-dashboard)」を参照してください。

#### セキュリティ管理チーム

- **正常性レポートを確認する**

    正常性レポートを確認して、対処する必要があるデバイスの正常性の傾向を特定します。 デバイス正常性レポートには、Microsoft Defender for Endpoint の AV シグネチャ、プラットフォームの正常性、および EDR の正常性が含まれます。 詳細については、「[Microsoft Defender for Endpointのデバイス正常性レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports)」を参照してください。
- **エンドポイントの検出と応答 (EDR) センサーの正常性を確認する**

    EDR 正常性は、EDR サービスへの接続を維持して、Defender for Endpoint が脆弱性を警告して特定するために必要なシグナルを受信していることを確認します。

    異常なデバイスを確認します。 詳細については、「 [デバイスの正常性、センサーの正常性 & OS レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-sensor-health-os)」を参照してください。
- **ウイルス対策の正常性Microsoft Defender確認する**

    Microsoft Defenderウイルス対策更新プログラムの状態を表示することは、環境内の Defender for Endpoint のパフォーマンスと最新の検出に不可欠です。 [デバイスの正常性] ページには、プラットフォーム、インテリジェンス、エンジンのバージョンの現在の状態が表示されます。 詳細については、「[デバイスの正常性」Microsoft Defenderウイルス対策の正常性レポートに関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health)参照してください。

### 毎週のアクティビティ

#### 全般

- **メッセージ センター**

    Microsoft Defenderでは、Microsoft 365 メッセージ センターを使用して、新機能や変更された機能、計画メンテナンス、その他の重要なお知らせなど、今後の変更について通知します。

    メッセージ センターのメッセージを確認して、環境に影響を与える今後の変更について理解します。

    これは、Microsoft 365 管理センターの [正常性] タブでアクセスできます。詳細については、「[Microsoft 365 サービス正常性をチェックする方法](https://learn.microsoft.com/ja-jp/Microsoft-365//enterprise/view-service-health)」を参照してください。

#### セキュリティ運用チーム

- **脅威レポートを確認する**

    正常性レポートを確認して、対処する必要があるデバイスの脅威の傾向を特定します。 詳細については、「 [脅威保護レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-protection-reports)」を参照してください。
- **脅威分析を確認する**

    脅威分析を確認して、環境に影響を与えるキャンペーンを特定します。 詳細については、「 [脅威分析を通じて新たな脅威を追跡して対応する](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-analytics)」を参照してください。

#### セキュリティ管理チーム

- **脅威と脆弱性 (TVM) の状態を確認する**

    TVM を確認して、アクションを必要とする新しい脆弱性と推奨事項を特定します。 詳細については、「[脆弱性管理ダッシュボード](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-dashboard-insights)」を参照してください。
- **攻撃面の縮小レポートを確認する**

    ASR レポートを確認して、環境に影響を与えるファイルを特定します。 詳細については、「 [攻撃面の縮小 (ASR) ルール レポート」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-report)を参照してください。
- **Web 保護イベントを確認する**

    Web 防御レポートを確認して、ブロックされている IP アドレスまたは URL を特定します。 詳細については、「 [Web 保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview)」を参照してください。

### 毎月のアクティビティ

#### 全般

最近リリースされた更新プログラムを理解するには、次の記事を参照してください。

- [Microsoft Defender for Endpoint の新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/whats-new-in-microsoft-defender-endpoint)
- [Microsoft Defender for Endpoint のバージョン](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases)

#### セキュリティ管理チーム

- **ポリシーから除外されたデバイスを確認する**

    デバイスが Defender for Endpoint ポリシーから除外されている場合は、デバイスをポリシーから除外する必要があるかどうかを確認して判断します。

    注:

    トラブルシューティングのためにトラブルシューティングモードを確認してください。 詳細については、[Microsoft Defender for Endpointの「トラブルシューティングモードの有効化および使用](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable)」をご覧ください。

### 定期的

これらのタスクは、セキュリティ体制のメンテナンスと見なされ、継続的な保護に不可欠です。 ただし、時間と労力がかかる場合があるため、これらのタスクを実行するために維持できる標準スケジュールを設定することをお勧めします。

- **除外を確認する**

    環境内で設定されている除外を確認して、除外する必要がなくなったものを除外することで保護ギャップが作成されていないことを確認します。
- **Defender ポリシーの構成を確認する**

    Defender 構成設定を定期的に確認して、必要に応じて設定されていることを確認します。
- **自動化レベルを確認する**

    自動調査と修復機能の自動化レベルを確認します。 詳細については、「 [自動調査と修復の自動化レベル](https://learn.microsoft.com/ja-jp/defender-endpoint/automation-levels)」を参照してください。
- **カスタム検出を確認する**

    作成されたカスタム検出がまだ有効で有効であるかどうかを定期的に確認します。 詳細については、「 [カスタム検出を確認](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules)する」を参照してください。
- **アラートの抑制を確認する**

    作成されたアラート抑制ルールを定期的に確認して、引き続き必要で有効であることを確認します。 詳細については、「 [アラートの抑制を確認する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#built-in-alert-tuning-rules)」を参照してください。

### トラブルシューティング

次の記事では、Microsoft Defender for Endpoint サービスを設定するときに発生する可能性があるエラーのトラブルシューティングと修正に関するガイダンスを提供します。

- [センサーの状態のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/check-sensor-status)
- [クライアント アナライザーを使用したセンサーの正常性の問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/fix-unhealthy-sensors)
- [ライブ応答に関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-live-response)
- [LiveAnalyzer を使用したサポート ログの収集](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-collect-support-log)
- [攻撃面の減少に関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-asr)
- [オンボーディングに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mde-side-by-side"} -->
## 他のセキュリティ ソリューションと併用する Microsoft Defender for Endpoint - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side
- Summary: 他のセキュリティ ソリューションと共に Defender for Endpoint を実行するための推奨事項を参照してください。

### コンカレント セキュリティ ソリューションに関する考慮事項

大規模な組織では、さまざまなセキュリティ ソリューションが使用されており、複数のセキュリティ ソリューションを同時に実行すると、パフォーマンスの問題や競合が発生する可能性があります。 相互運用性の問題を最小限に抑えるために、信頼できるセキュリティ ソリューションは、多くの場合、相互の競合を軽減するように構成できます。 組織は、情報に基づいた選択を行うために、潜在的な利点、リスク、軽減策の推奨事項を理解する必要があります。

1. **重複は避けてください**。 同じ機能を実行する複数のセキュリティ ソリューションを実行すると、パフォーマンスの問題や競合につながる可能性があります。 これにより、問題のある製品の相互作用の可能性が高まるため、冗長な機能を避けるのが一般的に推奨されます。

    Microsoft Defender for Endpointは、ブロック モードでのエンドポイントの検出と応答 (EDR)、自動調査 & 修復、望ましくない可能性のあるアプリケーションからの保護 (PUA 保護)、ネットワーク検出 & 応答、その他の機能を無効にするように構成できます。 これにより、Microsoft 以外のエンドポイント セキュリティ ソリューションによって提供される検出および応答関数との重複を減らすことができます。 これらの機能に対する責任は、それらの機能を実際に提供しているソリューションが負います。

    同様に、ウイルス対策Microsoft Defenderパッシブ モードに設定すると、別のマルウェア対策ソリューションが存在する場合、Microsoft Defenderウイルス対策はアクティブな保護、修復、またはマルウェアのブロックを実行しません。 マルウェア保護の責任は、アクティブなマルウェア対策ソリューションに移行します。
2. **相互除外を構成します**。 セキュリティの除外は、特定のエンティティがセキュリティ ソフトウェアによってスキャンまたはブロックされるのを防ぐために使用されます。 セキュリティ ソリューション間で相互に除外を作成すると、パフォーマンスの問題や互換性の問題を回避するのに役立ちます。 除外によって保護が低下する可能性があるため、自信を持って問題のないプロセスとパスのみを除外することが重要です。

    2 つのセキュリティ ソリューション間で相互に除外を作成する場合、組織はそれらのソリューションの保護をそれぞれのベンダーに延期しています。 たとえば、Microsoft 以外の EDR ソリューションが Defender for Endpoint バイナリを監視できない場合、Microsoft は独自のソリューションを保護するために信頼されています。 同様に、Defender for Endpoint が Microsoft 以外のソリューションを監視できない場合、そのベンダーは独自のソリューションを保護するために信頼されています。 これらの保護のギャップは、リスクを最小限に抑えるために、ソリューションの変化に応じて積極的に管理する必要があります。

    注:

    たとえば、Microsoft Windows のパフォーマンスについては、「[パフォーマンスの概要 - Windows クライアント |Microsoft Learn](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/performance/performance-overview) と[パフォーマンスの概要 - Windows Server |Microsoft Learn](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/performance/performance-overview)。
3. **システム構成を検討してください**。 サイド バイ サイドのシナリオでは、適切に構成されたセキュリティ ツールであっても、基になるシステムの制限によって影響を受ける可能性があります。 エンドポイントがハードウェア要件を満たしていることを確認し、リソースが多いタスクをずらす。 組み込みのテレメトリは、パフォーマンスを監視して、相互運用性の問題をシステムの制約から分離するのに役立ちます。 ソリューションとシナリオ ガイドを使用して、パフォーマンス関連の問題のトラブルシューティングと自己解決に役立つか、組織が利用可能なサポート リソースを活用できます。

セキュリティ機能の委任、除外の作成、設定の構成は、相互運用性の問題の可能性を減らすのに役立ちますが、完全には排除されない可能性があります。 許容されるリスクはorganizationごとに異なります。使いやすさを最適化するとリスクが増加する可能性があり、セキュリティの最適化は使いやすさに影響を与える可能性があります。 組織は、潜在的なリスクよりも相互運用性の利点を重視する必要があります。

### カスタマー サポート

商用上妥当なサポートは、Microsoft カスタマー サービス & サポートと Microsoft が管理するサポート オファリングを通じて提供されます。 パフォーマンス、信頼性、その他の問題のトラブルシューティングでは、問題の原因を特定するために、競合する可能性のあるソリューションを一時的に削除するように求められる場合があります。 問題によっては、Microsoft 以外のソリューションのベンダーとやり取りするように求められる場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-cloud-app-security-config"} -->
## Microsoft Defender for Cloud Apps を統合のために構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-cloud-app-security-config
- Summary: 設定を有効にして、Microsoft Defender for Cloud AppsとのMicrosoft Defender for Endpoint統合を有効にする方法について説明します。

Microsoft Defender for Cloud Apps統合を有効にして、エンドポイントのDefenderからのクラウド アプリ検出シグナルを使用します。

注:

この機能は、Windows 10とWindows 11を実行しているデバイス上の[Enterprise Mobility + Security](https://www.microsoft.com/en-us/security)の E5 ライセンスで利用できます。

ヒント

[Microsoft Defender for EndpointとMicrosoft Defender for Cloud Appsの詳細な統合](https://learn.microsoft.com/ja-jp/cloud-app-security/mde-integration)については、「Microsoft Defender for EndpointとMicrosoft Defender for Cloud Appsの統合」を参照してください。Microsoft Defender for Cloud Apps。

### Microsoft Defender for EndpointでMicrosoft Defender for Cloud Appsを有効にする

Microsoft Defender for Cloud Apps統合を有効にするには、次の手順に従います。

1. ナビゲーション ウィンドウで、[基本設定の**設定**] &gt; [**高度な機能**] を選択します。
2. **[Microsoft Defender for Cloud Apps] を**選択し、トグルを **[オン]** に切り替えます。
3. [ **Save preferences]\(設定の保存\) をクリックします**。

この統合を有効にすると、エンドポイントのDefenderは、検出シグナルをすぐにDefender for Cloud Appsに転送し始めます。

### 収集されたデータを表示する

Microsoft Defender for Cloud Apps で Microsoft Defender for Endpoint データを表示およびアクセスするには、[Defender for Cloud Apps でデバイスを調査する](https://learn.microsoft.com/ja-jp/cloud-app-security/mde-integration#investigate-devices-in-cloud-app-security)を参照してください。

クラウド検出の詳細については、「 [検出されたアプリの操作](https://learn.microsoft.com/ja-jp/cloud-app-security/discovered-apps)」を参照してください。

Microsoft Defender for Cloud Appsを試す場合は、「[Microsoft Defender for Cloud Apps試用版](https://signup.microsoft.com/Signup?OfferId=757c4c34-d589-46e4-9579-120bba5c92ed&amp;ali=1)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-cloud-app-security-integration"} -->
## Microsoft Defender for Cloud Apps 統合の概要 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-cloud-app-security-integration
- Summary: Microsoft Defender for Endpointは、すべてのクラウド アプリ ネットワーク アクティビティを転送することで、Defender for Cloud Appsと統合されます。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

Microsoft Defender for Cloud Appsは、クラウド アプリへのアクセスを制御および制限しながら、クラウドに格納されているデータにコンプライアンス要件を適用することで、クラウド アプリとサービスを可視化する包括的なソリューションです。 詳細については、「[Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/cloud-app-security/what-is-cloud-app-security)」を参照してください。

注:

この機能は、バージョン 1809 以降、またはWindows 11を実行しているデバイスで[Enterprise Mobility + Security](https://www.microsoft.com/en-us/security)の E5 ライセンスWindows 10使用できます。

### Microsoft Defender for EndpointとDefender for Cloud Appsの統合

Defender for Cloud Apps検出は、エンタープライズ ファイアウォールとプロキシ サーバーから転送されるクラウド トラフィック ログに依存します。 Microsoft Defender for Endpointは、すべてのクラウド アプリ ネットワーク アクティビティを収集して転送することで、Defender for Cloud Appsと統合され、クラウド アプリの使用状況を比類のない可視性で確認できます。 監視機能は、ネットワーク アクティビティの完全なカバレッジを提供するデバイスに組み込まれています。

統合により、既存のDefender for Cloud Apps検出に対して次の主な機能強化が提供されます。

- すべての場所で使用できる - ネットワーク アクティビティはエンドポイントから直接収集されるため、エンタープライズ ファイアウォールまたはプロキシ サーバーを介してルーティングされるトラフィックに依存しなくなったため、デバイスが企業ネットワークのオンとオフの任意の場所で使用できます。
- すぐに動作し、構成は不要 - クラウド トラフィック ログをDefender for Cloud Appsに転送するには、ファイアウォールとプロキシ サーバーの構成が必要です。 Defender for Endpoint と Defender for Cloud Apps 統合では、構成は必要ありません。 Defenderポータルの設定でオンにするだけで、問題ありません。
- デバイス コンテキスト - クラウド トラフィック ログにはデバイス コンテキストがありません。 Defender for Endpoint ネットワーク アクティビティは、デバイス コンテキスト (クラウド アプリにアクセスしたデバイス) と共に報告されるため、ネットワーク アクティビティが実行された場所 (デバイス) を正確に把握できます。また、ネットワーク アクティビティを実行したユーザーも正確に把握できます。

クラウド検出の詳細については、「 [検出されたアプリの操作](https://learn.microsoft.com/ja-jp/cloud-app-security/discovered-apps)」を参照してください。

### 関連トピック

- [Microsoft Defender for Cloud Apps を統合のために構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-cloud-app-security-config)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-compatibility"} -->
## Microsoft Defender ウイルス対策の他のセキュリティ製品との互換性 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility
- Summary: Microsoft Defender ウイルス対策が、アクティブ、パッシブ、無効のモードなど、Windows デバイス上の非Microsoftウイルス対策製品と共にどのように動作するか、およびMicrosoft Defender for Endpointへのオンボードが保護機能に与える影響について説明します。

この記事では、Windows エンドポイントで非Microsoftウイルス対策/マルウェア対策製品と共に実行するときに、Microsoft Defenderウイルス対策がどのように動作するかを説明します。 エンドポイントがMicrosoft Defender for Endpointにオンボードされているかどうか、および各モード Microsoft Defenderが使用可能な保護機能にどのように影響するかに応じて、ウイルス対策が使用するオペレーティング モード (アクティブ、パッシブ、または無効) について学習します。

### 前提条件

#### サポートされるオペレーティング システム

次のオペレーティング システムがサポートされています。

- Windows
- ウィンドウズ11
- ウィンドウズ10
- Windows Server 2016 以降
- Windows Serverバージョン 1803 以降
- Azure Stack HCI OS バージョン 23H2 以降

Microsoft Defenderウイルス対策は、特定の条件下で古いバージョンの Windows でも使用できます。

- Windows Server 2012 R2 では、[最新の統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用してオンボードすると、Microsoft Defenderウイルス対策が**アクティブ モード**でインストールされます。
- Windows 8.1では、[System Center Endpoint Protection](https://learn.microsoft.com/ja-jp/previous-versions/system-center/system-center-2012-R2/hh508760%28v=technet.10%29)では、エンタープライズ レベルのエンドポイントウイルス対策保護が提供され、Microsoft Configuration Managerを介して管理されます。
- [Windows 8.1のコンシューマー デバイス](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-8.1-and-8/dn344918%28v=ws.11%29#BKMK_WindowsDefender)では、Windows Defender を使用できます (ただし、エンタープライズ レベルの管理は提供されません)。

Microsoft 以外のウイルス対策/マルウェア対策ソフトウェアを使用している場合は、他のウイルス対策ソリューションと共Microsoft Defenderウイルス対策を実行できる可能性があります。 この記事では、Microsoft Defenderウイルス対策ソフトウェアと Microsoft 以外のウイルス対策/マルウェア対策ソフトウェアについて、[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)の有無にかかわらずどうなるかについて説明します。

### Defender for Endpoint を使用しないウイルス対策保護

このセクションでは、Defender for Endpoint にオンボードされていないエンドポイントで、microsoft 以外のウイルス対策/マルウェア対策製品と共に Microsoft Defender ウイルス対策を使用する場合の動作について説明します。

次の表に、期待する内容を示します:

| Windows バージョン | プライマリ ウイルス対策/マルウェア対策ソリューション | Microsoft Defender ウイルス対策の状態 |
| --- | --- | --- |
| Windows 10 ウィンドウズ11 | Microsoft Defender ウイルス対策 | アクティブ モード |
| Windows 10 ウィンドウズ11 | Microsoft 以外のウイルス対策/マルウェア対策ソリューション | 無効モード (自動的に発生)  Windows 11では、SmartAppControl が有効になっている場合は、Microsoft Defenderウイルス対策が無効モードのままではなくパッシブ モードになる可能性があることに注意してください。 ただし、SmartAppControl が原因でパッシブ モードに入るMicrosoft Defenderウイルス対策は、Microsoft Defender for Endpointにオンボードされているデバイスのパッシブ モードと同じではありません。 |
| Windows Server 2025Windows Server 2022Windows Server 2019Windows Server バージョン 1803 以降 Windows Server 2016Windows Server 2012 R2Azure Stack HCI OS バージョン 23H2 以降 | Microsoft Defender ウイルス対策 | アクティブ モード |
| Windows Server 2025Windows Server 2022Windows Server 2019Windows Server バージョン 1803 以降 Windows Server 2016Azure Stack HCI OS バージョン 23H2 以降 | Microsoft 以外のウイルス対策/マルウェア対策ソリューション | 無効(手動で設定します。この表に続くメモを参照してください) |

デバイスがMicrosoft Defender for Endpointにオンボードされている場合は、パッシブ モードで Microsoft Defender ウイルス対策を使用できます。 詳細については、「Microsoft Defender ウイルス対策をパッシブ モードで実行するための要件」を参照してください。

注:

Windows Server、Microsoft 以外のウイルス対策製品を実行している場合は、次の PowerShell コマンドレット (管理者として) を使用して、Microsoft Defenderウイルス対策をアンインストールできます。

- Windows Server 2019 以降:`Uninstall-WindowsFeature Windows-Defender`
- Windows Server 2016: `Uninstall-WindowsFeature Windows-Defender`と`Uninstall-WindowsFeature Windows-Defender-Gui`

Windows Server 2016 では、*Microsoft Defender ウイルス対策*ではなく *Windows Defender ウイルス対策*が表示される場合があります。

Microsoft Defender Antivirus の削除を完了するには、必ずサーバーを再起動してください。

Microsoft 以外のウイルス対策製品をアンインストールする場合は、Microsoft Defenderウイルス対策が再度有効になっていることを確認します。 [無効になっている場合は、「Windows ServerでMicrosoft Defenderウイルス対策を再度有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-update-mdav-to-latest-ws#re-enable-microsoft-defender-antivirus-on-windows-server-if-it-was-disabled)」を参照してください。

### Microsoft Defender ウイルス対策および Microsoft 以外のウイルス対策/マルウェア対策ソリューション

注:

一般に、Microsoft Defender ウイルス対策は、Defender for Endpoint にオンボードされているエンドポイントでのみパッシブ モードに設定できます。

Microsoft Defender ウイルス対策がアクティブ モード、パッシブ モード、または無効のどちらで実行されるかは、次のようないくつかの要因によって異なります:

- エンドポイントにインストールされている Windows のバージョン
- Microsoft Defender ウイルス対策がエンドポイントのプライマリ ウイルス対策/マルウェア対策ソリューションであるかどうか
- エンドポイントが Defender for Endpoint にオンボードされているかどうか
- スマートアプリコントロールが有効かどうか

次の表は、いくつかのシナリオでの Microsoft Defender ウイルス対策の状態をまとめたものです。

| ウイルス対策/マルウェア対策ソリューション | Defender for Endpoint にオンボードされましたか? | スマート アプリコントロールの状態 | Microsoft Defender ウイルス対策の状態 |
| --- | --- | --- | --- |
| Microsoft Defender ウイルス対策 | はい | オン、評価、またはオフ | アクティブ モード |
| Microsoft Defender ウイルス対策 | いいえ | オフまたは評価モード | アクティブ モード |
| Microsoft Defender ウイルス対策 | いいえ | On | ハイブリッド モード |
| Microsoft 以外のウイルス対策/マルウェア対策ソリューション | [はい] または [いいえ] | 評価またはオン | パッシブ モード |
| Microsoft 以外のウイルス対策/マルウェア対策ソリューション | いいえ | オフ | 無効 |

注:

スマートアプリコントロールはWindows 11の機能です。 悪意のあるアプリや信頼できないと判断されたアプリをブロックできます。 [スマート アプリ コントロールの詳細については、こちらをご覧ください](https://support.microsoft.com/Windows/Security/Threat-Malware-Protection/smart-app-control-frequently-asked-questions)。

### Windows Serverモードとパッシブ モード

ヒント

Windows サーバー Microsoft Defenderパッシブ モードでウイルス対策を維持する場合は、デバイスをMicrosoft Defender for Endpointにオンボードする前に、`ForceDefenderPassiveMode`設定を設定する必要があります。

Windows Server 2016 以降、Windows Server バージョン 1803 以降、Windows Server 2012 R2、および Azure Stack HCI OS バージョン 23H2 以降では、Microsoft 以外のウイルス対策製品をインストールしても、Microsoft Defender Antivirus は自動的にパッシブ モードに移行しません。 これらのオペレーティング システムでは、Microsoft Defenderウイルス対策をパッシブ モードに設定して、サーバーに複数のウイルス対策製品がインストールされていることが原因で発生する問題を防ぎます。 Microsoft Defenderウイルス対策をパッシブ モードに設定するには、レジストリ キーを使用します。

- パス: `HKLM\SOFTWARE\Policies\Microsoft\Windows 高度な脅威保護`
- 名前: `ForceDefenderPassiveMode`
- 種類: `REG_DWORD`
- 値: `1`

PowerShell で保護の状態を表示するには、 [Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus) コマンドを使用します。 `AMRunningMode`の値を確認します。 エンドポイントでウイルス対策が有効になっている場合は、**標準**、**パッシブ**、または **EDR ブロック モード**Microsoft Defender表示されます。

パッシブ モードが Windows Server 2016 および Windows Server 2012 R2 を実行しているエンドポイントで動作するには、Windows Server 2016[および Windows Server 2012 R2 用の最新の統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用して、これらのエンドポイントをオンボードする必要があります。

重要

[プラットフォーム バージョン 4.18.2208.0 以降](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support#september-2022-platform-41822097--engine-11197003)では、サーバーがMicrosoft Defender for Endpointにオンボードされている場合、[改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)によってアクティブ モードに切り替えることができますが、パッシブ モードには切り替えできません。

改ざん防止が有効な場合の`ForceDefenderPassiveMode`の変更されたロジックに注意してください。Microsoft Defenderウイルス対策がアクティブ モードに設定されている場合、改ざん防止では、`ForceDefenderPassiveMode`が `1` に設定されている場合でも、改ざん防止によってパッシブ モードに戻らないようにします。

Windows Server 2012 R2 以降、Windows Server バージョン 1803 以降、または Azure Stack HCI OS バージョン 23H2 以降では、Microsoft Defender for Endpoint に *オンボードされていない* エンドポイントで Microsoft 以外のウイルス対策製品を使用している場合は、サーバーに複数のウイルス対策製品がインストールされていることで発生する問題を防ぐため、Microsoft Defender Antivirus を手動で無効にするかアンインストールしてください。 ただし、Defender for Endpoint には、エンドポイントにインストールされているウイルス対策保護をさらに拡張する機能が含まれています。 Defender for Endpoint がある場合は、Microsoft Defenderウイルス対策を別のウイルス対策ソリューションと共に実行することでメリットを得ることができます。

たとえば、[ブロック モードのエンドポイント検出と応答 (EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode) では、Microsoft Defender Antivirus がプライマリのウイルス対策製品ではない場合でも、悪意のあるアーティファクトからの保護がさらに強化されます。 このような機能を使用するには、Microsoft Defender ウイルス対策をパッシブ モードまたはアクティブ モードでインストールして実行する必要があります。

ヒント

Windows Server 2016 では、*Microsoft Defender ウイルス対策*ではなく *Windows Defender ウイルス対策*が表示される場合があります。

### パッシブ モードで実行する Microsoft Defender ウイルス対策の要件

Microsoft Defender ウイルス対策をパッシブ モードで実行するには、エンドポイントが次の要件を満たしている必要があります:

- オペレーティング システム: Windows 10以降。Windows Server 2019 以降、Windows Server、バージョン 1803 以降、Azure Stack HCI OS、バージョン 23H2 以降 (Windows Server 2012 R2 とWindows Server 2016[最新の統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用してオンボードされている場合)。
- Microsoft Defenderウイルス対策がインストールされている必要があります。
- 別の Microsoft 以外のウイルス対策/マルウェア対策製品をインストールし、プライマリ ウイルス対策ソリューションとして使用する必要があります。 ([既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2)します)。
- エンドポイントは Defender for Endpoint にオンボードする必要があります。
- Windows セキュリティ Center Service を有効にする必要があります。

警告

Windows クライアントで **Windows セキュリティ Center Service** が*無効になっている*場合、Microsoft Defenderウイルス対策は Microsoft 以外のウイルス対策インストールを検出できないため、**アクティブ**な状態を維持します。 これにより、Microsoft Defender ウイルス対策と Microsoft 以外のウイルス対策の間で競合が発生する可能性があります。両方ともアクティブな保護を提供しようとします。 これはパフォーマンスに影響を与え、サポートされていません。

重要

- Microsoft Defenderウイルス対策は、Windows 10 および 11、Windows Server 2012 R2 以降、Windows Server、バージョン 1803 以降、および Azure Stack HCI OS バージョン 23H2 以降を実行しているデバイスでのみ使用できます。
- パッシブ モードは、Windows Server 2016および Windows Server 2012 R2 用の最新の統合ソリューションを使用してデバイスがオンボードされている場合、[Windows Server 2012 R2 および 2016](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2) でのみサポートされます。
- Windows 8.1では、エンタープライズ レベルのエンドポイントウイルス対策保護が[System Center Endpoint Protection](https://learn.microsoft.com/ja-jp/previous-versions/system-center/system-center-2012-R2/hh508760%28v=technet.10%29)として提供され、Microsoft Configuration Managerによって管理されます。
- Windows Defender は、[Windows 8.1 上のコンシューマー デバイス](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-8.1-and-8/dn344918%28v=ws.11%29#BKMK_WindowsDefender)にも提供されますが、Windows Defender ではエンタープライズ レベルの管理は提供されません。

### Microsoft Defender ウイルス対策が Defender for Endpoint 機能に影響を与えるしくみ

Defender for Endpoint は、Microsoft Defender ウイルス対策がパッシブ モードで実行できるかどうかに影響します。 また、Microsoft Defenderウイルス対策の状態は、Defender for Endpoint の特定の機能に影響する可能性があります。 たとえば、リアルタイム保護は、Microsoft Defender ウイルス対策がアクティブモードまたはパッシブ モードのときに機能しますが、Microsoft Defender ウイルス対策が無効またはアンインストールされている場合には機能しません。

重要

- 次の表は、Microsoft Defenderウイルス対策がアクティブ モード、パッシブ モード、無効/アンインストールのいずれであるかに応じて、アクティブに動作しているかどうかに応じた機能をまとめたものです。 このテーブルは情報提供のみを目的としています。
- パッシブ モードでMicrosoft Defender ウイルス対策を使用している場合、または**ブロック モードで EDR** を使用している場合は、リアルタイム保護、クラウドによる保護、制限付き定期的なスキャンなどの[機能をオフにしないでください](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode)。これは、侵害後に検出された悪意のある成果物を検出して修復するためにバックグラウンドで動作します。

| 保護 | Microsoft Defender ウイルス対策(*アクティブ モード*) | Microsoft Defender ウイルス対策(*パッシブ モード*) | Microsoft Defender ウイルス対策(*無効またはアンインストール済み*) |
| --- | --- | --- | --- |
| [リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus): | はい | 注 1 を参照してください | いいえ |
| [クラウドによる保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure) | はい | いいえ | いいえ |
| [ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection) | はい | いいえ | いいえ |
| [攻撃面の減少ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview) | はい | いいえ | いいえ |
| [ファイル スキャンと検出情報](https://learn.microsoft.com/ja-jp/defender-endpoint/review-scan-results-microsoft-defender-antivirus) | はい | はい 注 2: パッシブ モードでのスキャン スケジューリングを参照してください | いいえ |
| [脅威への対処](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-remediation-microsoft-defender-antivirus) | はい | 注 3: パッシブ モードでの脅威の修復に関するページを参照してください | いいえ |
| [セキュリティ インテリジェンスの更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates) | はい | はい 注 4: パッシブ モードのセキュリティ インテリジェンス更新プログラムを参照してください | いいえ |
| [データ損失防止](https://learn.microsoft.com/ja-jp/purview/endpoint-dlp-learn-about) | はい | はい | いいえ |
| [フォルダー アクセスの制御 (CFA)](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-overview) | はい | いいえ | いいえ |
| [Web コンテンツ フィルタリング](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering) | はい | 注 5: パッシブ モードでの Web コンテンツのフィルター処理を参照してください | いいえ |
| [デバイス コントロール](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-report) | はい | はい | いいえ |
| [PUA の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/detect-block-potentially-unwanted-apps-microsoft-defender-antivirus) | はい | いいえ | いいえ |

#### 保護の状態に関する注意事項

1. Microsoft Defenderウイルス対策がパッシブ モードの場合、リアルタイム保護は Microsoft Endpoint Data Loss Prevention (Endpoint DLP) で次のように動作します。

    | パッシブ モードでのMicrosoft Defenderウイルス対策 | リアルタイム保護の状態 | 動作の監視状態 |
    | --- | --- | --- |
    | エンドポイント DLP が無効になっている | 無効  ウイルス対策のリアルタイム保護のブロックまたは適用は提供されません。 | 無効  ウイルス対策の動作監視のブロックまたは適用は提供されません。 |
    | エンドポイント DLP が有効になっている | DLP 固有の機能に対して有効  ウイルス対策のリアルタイム保護のブロックまたは適用は提供されません。 Microsoft 以外のウイルス対策または EDR ソリューションの除外リストに、Microsoft Defenderウイルス対策とMicrosoft Defender for Endpointバイナリを追加してください。 | DLP 固有の機能に対して有効  ウイルス対策の動作監視のブロックまたは適用は提供されません。 |
2. Microsoft Defenderウイルス対策がパッシブ モードの場合、スキャンはスケジュールされません。 構成でスキャン *がスケジュールされている* 場合、スケジュールは無視されます。 ～しない限り：

    1. "コンピューターがオンになっているが使用中でない場合にのみスケジュールされたスキャンを開始する" が [未構成または有効] に設定されています。 [コンピューターがオンになっているが使用中でない場合にのみスケジュールされたスキャンを開始する] を無効にしない限り、Windows タスク スケジューラが作成されます。
    2. 「キャッチアップクイックスキャンをオンにする」は「有効」に設定されています。 [キャッチアップ クイック スキャンを有効にする] が無効に設定されていない限り、クイック キャッチアップ スキャンは 30 日 (既定の日数) ごとに引き続き実行されます。 Windows タスク スケジューラで設定されたスキャン タスクは、引き続きスケジュールに従って実行されます。 スケジュールされたタスクがある場合は、必要に応じてタスクを削除できます。
    3. "セキュリティ インテリジェンスの更新後にスキャンを有効にする" が [未構成または有効] に設定されています。 既定では、"セキュリティ インテリジェンスの更新後にスキャンを有効にする" を無効にしない限り、"セキュリティ インテリジェンス更新プログラム" の後にクイック スキャンが実行されます。
3. Microsoft Defenderウイルス対策がパッシブ モードの場合、脅威は修復されません。 ただし、 [ブロック モードのエンドポイント検出と応答 (EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode) は、脅威を修復できます。 ブロック モードの EDR が脅威を修復すると、Microsoft Defender ウイルス対策がパッシブ モードの場合でも、Microsoft Defender ウイルス対策がソースとして表示されるアラートが表示されることがあります。
4. セキュリティ インテリジェンスの更新間隔は、Windows Update設定によってのみ制御されます。 Defender 固有の更新スケジューラ (特定の時刻に毎日/毎週、間隔ベース) の設定は、Microsoft Defender ウイルス対策がアクティブ モードの場合にのみ機能します。 パッシブ モードでは無視されます。
5. Microsoft Defenderウイルス対策がパッシブ モードの場合、Web コンテンツのフィルター処理は Microsoft Edge ブラウザーでのみ機能します。

重要

- [Endpoint データ損失防止](https://learn.microsoft.com/ja-jp/purview/endpoint-dlp-learn-about) 保護は、Microsoft Defender ウイルス対策がアクティブ モードであってもパッシブ モードであっても、正常に動作し続けます。
- Microsoft Defenderウイルス対策、Defender for Endpoint、またはWindows セキュリティ アプリで使用される関連サービスを無効にしたり、停止したり、変更したりしないでください。 この推奨事項には、 `wscsvc`、 `SecurityHealthService`、 `MsSense`、 `Sense`、 `WinDefend`、または `MsMpEng` サービスとプロセスが含まれます。 これらのサービスを手動で変更すると、デバイスが深刻な不安定状態になり、ネットワークが脆弱になることがあります。 これらのサービスを無効、停止、または変更すると、Microsoft 以外のウイルス対策ソリューションを使用する場合に問題が発生したり、[Windows セキュリティ アプリ](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-security-center-antivirus) での情報の表示方法にも問題が発生したりすることがあります。
- Defender for Endpoint では、Microsoft Defenderウイルス対策が主要なウイルス対策ソリューションではない場合でも、EDR をブロック モードで有効にすることができます。 ブロック モードの EDR は、デバイスで検出された悪意のあるアイテムを検出して修復します (侵害後)。 詳細については、「[ブロック モードでの EDR](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode)」を参照してください。
- Defender for Endpoint では、EDR がブロック モードではない場合でも、EDR 応答アクションは常にパッシブ モードで動作します。

### Microsoft Defender ウイルス対策の状態を確認する方法

いくつかの方法のうち、いずれかを使用して Microsoft Defender Antivirus の状態を確認できます。 次の操作を行うことができます:

- Windows セキュリティ アプリを使用して、ウイルス対策アプリを識別します。
- タスク マネージャーを使用して、Microsoft Defenderウイルス対策が実行されていることを確認します。
- Windows PowerShellを使用して、Microsoft Defenderウイルス対策が実行されていることを確認します。
- Windows PowerShellを使用して、ウイルス対策保護が実行されていることを確認します。

重要

- [プラットフォーム バージョン 4.18.2208.0 以降](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#microsoft-defender-antivirus-releases): サーバーがMicrosoft Defender for Endpointにオンボードされている場合、"Windows Defender をオフにする" [グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp#update-endpoint-protection-configuration)設定によって、Windows Server 2012 R2 以降の Windows Defender ウイルス対策が完全に無効にされなくなります。 代わりに、Microsoft Defenderウイルス対策をパッシブ モードにします。 さらに、 [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) により、アクティブ モードに切り替えることができますが、パッシブ モードには切り替えできません。

    - Microsoft Defender for Endpointにオンボードする前に "Windows Defender をオフにする" が既に設定されている場合は、Microsoft Defenderウイルス対策は無効のままです。
    - Microsoft Defender Antivirus をパッシブ モードに切り替えるには、オンボード前に無効になっていた場合でも、値  で `1` を適用できます。 アクティブ モードにするには、代わりにこの値を `0` に切り替えます。
- 改ざん防止が有効になっている場合の`ForceDefenderPassiveMode`の変更されたロジック: Microsoft Defenderウイルス対策がアクティブ モードに切り替えると、`ForceDefenderPassiveMode`が `1` に設定されている場合でも、改ざん防止によってパッシブ モードに戻されなくなります。

#### Windows セキュリティ アプリを使用してウイルス対策アプリを識別する

デバイスでアクティブになっているウイルス対策アプリを特定するには、Windows セキュリティのセキュリティ プロバイダーを確認します。

1. Windows デバイスで、Windows セキュリティ アプリを開きます。
2. **[ウイルスと脅威の防止]** を選択します。
3. ［**私を保護しているのは誰ですか?**］で［**プロバイダーの管理**］を選択します。
4. [**セキュリティ プロバイダー**] ページの [**ウイルス対策**] に、[**ウイルス対策] がオンになっているMicrosoft Defender**が表示されます。

#### タスク マネージャーを使用して、Microsoft Defenderウイルス対策が実行されていることを確認する

Microsoft Defenderウイルス対策が実行されていることを確認するには、タスク マネージャーでそのプロセスを確認します。

1. Windows デバイスで、タスク マネージャー アプリを開きます。
2. [ **詳細** ] タブを選択します。
3. 一覧で `MsMpEng.exe` を探します。

#### Windows PowerShellを使用して、Microsoft Defenderウイルス対策が実行されていることを確認する

次の手順は、Microsoft Defenderウイルス対策がエンドポイントで実行されているかどうかを確認する場合にのみ使用します。

1. Windows デバイスで、Windows PowerShellを開きます。
2. 次の PowerShell コマンドレットを実行します: `Get-Process`。
3. 結果を確認します。 Microsoft Defender ウイルス対策が有効になっている場合 **MsMpEng.exe** が表示されます。

#### Windows PowerShellを使用してウイルス対策保護が実行されていることを確認する

次の手順は、エンドポイントでウイルス対策保護が有効になっているかどうかを確認する場合にのみ使用します。

1. Windows デバイスで、Windows PowerShellを開きます。
2. 次の PowerShell コマンドレットを実行します: `Get-MpComputerStatus | select AMRunningMode`。
3. 結果を確認します。 エンドポイントでウイルス対策保護が有効になっている場合は、 **標準**、 **パッシブ**、または **EDR ブロック モード** が表示されます。

### Microsoft Defenderウイルス対策保護の状態

Microsoft Defender ウイルス対策は、次の 3 つの状態のいずれかで動作します。

- **アクティブ モード**: Microsoft Defenderウイルス対策はプライマリ ウイルス対策アプリです。 ファイルがスキャンされ、脅威が修復され、検出が管理ツールに報告されます。
- **ブロック モードのパッシブ モードまたは EDR**: Microsoft Defender ウイルス対策はプライマリ ウイルス対策アプリではありません。 ファイルは EDR によってスキャンされ、ブロック モードの EDR は脅威を修復できますが、Microsoft Defenderウイルス対策自体は修復されません。
- **無効またはアンインストール済み**: Microsoft Defenderウイルス対策が実行されていません。 Filesはスキャンされず、脅威は修復されません。

#### アクティブ モード

アクティブ モードでは、Microsoft Defender ウイルス対策はマシン上のウイルス対策アプリとして使用されます。 Configuration Manager、グループ ポリシー、Microsoft Intune、またはその他の管理製品を使用して構成された設定が適用されます。 Filesがスキャンされ、脅威が修復され、検出情報が構成ツール (Microsoft Intune管理センターやエンドポイントのMicrosoft Defenderウイルス対策アプリなど) で報告されます。

#### パッシブ モードまたはブロック モードのEDR

パッシブ モードでは、Microsoft Defenderウイルス対策はウイルス対策アプリとして使用されず、Microsoft Defenderウイルス対策によって脅威が修復されることはありません。 ただし、 [ブロック モードのエンドポイント検出と応答 (EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode) は、脅威を修復できます。 ファイルは EDR によってスキャンされ、脅威の検出に関するレポートが提供され、Defender for Endpoint サービスと共有されます。 Microsoft Defender ウイルス対策がパッシブ モードの場合でも、ソースとして Microsoft Defender ウイルス対策を示すアラートが表示される場合があります。

Microsoft Defender ウイルス対策がパッシブ モードの場合でも、[Microsoft Defender ウイルス対策の更新プログラムの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)をすることができますが、デバイスに Microsoft 以外のウイルス対策製品があり、マルウェアからリアルタイムで保護されている場合、Microsoft Defender ウイルス対策をアクティブ モードにすることはできません。

**Microsoft Defenderウイルス対策がパッシブ モードで実行されている場合でも、ウイルス対策とマルウェア対策の更新プログラムを必ず入手してください**。 [Microsoft Defender ウイルス対策の更新の管理を行い、ベースラインを適用する方法](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)を参照してください。 パッシブ モードは、最新の[統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用してマシンがオンボードされている場合、Windows Server 2012 R2 & 2016 でのみサポートされます。

#### 無効またはアンインストール済み

無効またはアンインストールすると、Microsoft Defenderウイルス対策はウイルス対策アプリとして使用されません。 Filesはスキャンされず、脅威は修復されません。 Microsoft Defenderウイルス対策の無効化またはアンインストールは一般的には推奨されません。可能な場合は、Microsoft 以外のマルウェア対策/ウイルス対策ソリューションを使用している場合は、Microsoft Defenderウイルス対策をパッシブ モードのままにします。

Microsoft Defenderウイルス対策が自動的に無効になっている場合は、Microsoft 以外のウイルス対策/マルウェア対策製品が期限切れになった場合、アンインストールされた場合、またはウイルス、マルウェア、またはその他の脅威からのリアルタイム保護の提供を停止した場合は、自動的に再度有効にすることができます。 Microsoft Defender ウイルス対策の自動再有効化を使用すると、ウイルス対策保護をデバイス上で確実に維持することができます。

### Windows 以外のデバイスはどうですか?

Microsoft Defender for Endpointは、ウイルス対策とエンドポイント保護を macOS、Linux、Android、iOS に拡張します。 各プラットフォームには、独自の構成設定とポリシー設定があります。 プラットフォーム固有のガイダンスについては、次の記事を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune 向け Microsoft Defender ウイルス対策の macOS のウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux における Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-exclusions-configure"} -->
## Microsoft Defender ウイルス対策のカスタム除外を構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure
- Summary: Intune、MDM、グループ ポリシー、PowerShell、または WMI を使用して、Microsoft Defender ウイルス対策スキャンから特定のファイル、フォルダー、プロセスを除外する方法について説明します。

通常、Microsoft Defender ウイルス対策の除外を定義する必要はありません。 ただし、特定のプロセスによって開かれた特定のファイル、フォルダー、およびすべてのファイルを、Microsoft Defenderウイルス対策スキャンから除外できます。 これらの除外は *カスタム除外*と呼ばれ、次の種類があります。

- [ファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-and-folder-exclusions)
- [プロセスの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#process-exclusions)
- [コンテキストに基づく除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#contextual-exclusions)

この記事では、Windows で Microsoft Defender ウイルス対策のカスタム除外を構成する方法について説明します。

カスタム除外は、[定期スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans)、[オンデマンドスキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/run-scan-microsoft-defender-antivirus)、および [常時有効なリアルタイム保護と監視](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus)に適用されます。 プロセスの除外は例外であり、スケジュールされたスキャンやオンデマンド スキャンには適用されず、リアルタイムの保護と監視にのみ適用されます。

除外を定義する前に、[Microsoft Defender ウイルス対策の除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview)を確認して、除外の種類、ワイルドカード、およびシステム環境変数を理解します。

最適な結果を得るには、Microsoft IntuneやMicrosoft Configuration Managerなどのエンタープライズ レベルの管理ソリューションを使用して除外を管理します。 Intune またはConfiguration Managerからの除外設定は、起動時に競合するグループ ポリシーまたは PowerShell 設定を上書きします。

Tip

- Microsoft Defender ウイルス対策と Defender for Endpoint における抑止、提出、除外の詳細な概要については、[Microsoft Defender for Endpoint の除外とインジケーターの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-overview)を参照してください。
- デバイスで構成されている除外を保護するには、次の方法を使用できます。
    - [改ざん防止機能で Microsoft Defender ウイルス対策の除外設定を保護しましょう](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-antivirus-exclusions)。
    - [HideExclusionsFromLocalAdmins](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationhideexclusionsfromlocaladmins):
        - デバイスから既存の除外を削除しません。
        - [除外は、Get-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mppreference) またはレジストリ エディターには表示されません。
    - [HideExclusionsFromLocalUsers](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationhideexclusionsfromlocalusers): HideExclusionsFromLocalAdmins が有効になっている場合、暗黙的に有効になります。

### 前提条件

#### サポートされるオペレーティング システム

- Windows

### Microsoft Intune で Microsoft Defender ウイルス対策の除外を構成する

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Note

ウイルス対策の除外は、専用**のMicrosoft Defenderウイルス対策除外**プロファイル (このセクションで説明) で定義することも、**Microsoft Defenderウイルス対策**プロファイルで直接定義することもできます。 除外設定は両方とも同じであり、Intune では、割り当てられたすべてのポリシーからの除外が各デバイス上の 1 つのスーパーセットにマージされます。 他のウイルス対策設定とは別に除外を管理または対象にする場合は、専用の除外プロファイルを使用します。 詳細については、「[Intuneのエンドポイント セキュリティのウイルス対策ポリシー](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/antivirus#policy-merge-for-settings)」を参照してください。

Microsoft Intuneでウイルス対策の設定を行うには、エンドポイントセキュリティの**ウイルス対策**ポリシーをご利用ください。 詳細な手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-policy#create-endpoint-security-policies) 」または「 [既存ポリシーの変更](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#modify-existing-policies) 」(リンクはIntuneドキュメント内の新しいタブを開くリンク)をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:エンドポイントセキュリティの**管理**&gt;**アンチウイルス** **|[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)の概要**ページにアクセスし、**ポリシーを作成**。
- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**: **[Microsoft Defenderウイルス対策の除外]** を選択します。

ポリシーを作成または変更する際は、 **設定** タブの以下の特定設定をご利用ください:

- **除外された拡張子**: ファイルの種類の拡張子による除外。 除外は、場所に関係なく、その拡張子を持つすべてのファイルに適用されます。 詳細については、「 [ファイル拡張子の除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-extension-exclusions)を参照してください。
- **除外されたパス**: *ファイルとフォルダーの除外*とも呼ばれます。 詳細については、「 [ファイルとフォルダーの除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-and-folder-exclusions)を参照してください。

    コンテキストによる除外も利用できます。 詳細については、「 [コンテキストによる除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#contextual-exclusions)」を参照してください。
- **除外されたプロセス**: 指定されたプロセスによって開かれたファイルの除外。 プロセス自体は除外されません。 プロセスを除外するには、 **除外されたパス** の除外を使用します。 詳細については、「 [プロセスの除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#process-exclusions)を参照してください。

除外*されたパスと除外*されたプロセスの値では、*システム* (**ユーザー**ではない) 環境変数を含むワイルドカード**が**サポートされます。 詳細については、「[Microsoft Defender ウイルス対策除外のワイルドカード](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#wildcards-in-microsoft-defender-antivirus-exclusions)」を参照してください。

除外を追加するには、次のいずれかの方法を使用します。

- [ **追加]** を選択し、表示されるボックスに値を入力します。 必要な回数繰り返します。 除外または空のボックスを削除するには、エントリの横にある [チェック] ボックスを選択し、[削除] を選択**します**。
- [ **インポート]** を選択して、除外するファイルとフォルダーの名前を含む CSV ファイルをインポートします。 CSV ファイルでは、次の形式が使用されます (例では **、除外された拡張機能**を示しています)。

    ```text
    ExcludedExtensions
    "extension1"
    "extension2"
    ...
    ```

    Tip

    値の周りに二重引用符は任意で、含めても無視されます(値には使われていません)。 値の周囲に単一引用符を使用しないでください。

既存のポリシーの除外を後で変更するには、エンドポイント セキュリティでポリシーを選択します **。**[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/antivirus](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/antivirus)のMicrosoft Intune管理センターの [ウイルス対策] ページで、[**構成設定**] の横にある **[編集]** を選択して除外を追加または削除します。 現在の除外リストを .csv ファイルに保存するには、[ **エクスポート]** を選択します。

### Microsoft Defender ポータルで Microsoft Defender ウイルス対策の除外を構成する

[組織が Microsoft Defender ポータルでエンドポイント セキュリティ ポリシーを管理](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)している場合は、Intune で使用されるのと同じエンドポイント セキュリティ ポリシーを使用して、Microsoft Defenderウイルス対策の除外を構成できます。

詳細な手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy)」をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:https://security.microsoft.com/policy-inventoryMicrosoft Defenderポータルの**エンドポイントセキュリティポリシー**ページの**Windowsポリシー**タブで、**新しいポリシーを作成**。
- **[プラットフォーム**]: **[Windows**] を選択します。
- **テンプレート**:**Microsoft Defenderのウイルス対策除外事項**を選択します。

ポリシーを作成または修正する際は、「エンドポイントセキュリティポリシーを使ってIntuneでMicrosoft Defender Antivirusの除外を設定」で説明した**Microsoft Defender Antivirus**除外プロファイルと設定を同じようにしてください。

ポリシーを割り当てるときは、割り当てグループの制限が、セキュリティ設定管理によって管理されるデバイスに適用されることに注意してください。 詳細については、「 [割り当て」の手順を](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy)参照してください。

### ポリシー CSP を使用して MDM ソリューションで Microsoft Defender ウイルス対策の除外を構成する

ポリシー構成サービス プロバイダー (CSP) を使用すると、Microsoft Intuneだけでなく、任意のモバイル デバイス管理 (MDM) ソリューションを使用して、Windows デバイスでMicrosoft Defenderウイルス対策の除外を構成できます。 詳細については、「 [ポリシー CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-configuration-service-provider)」を参照してください。

除外を構成するには、次の CSP 設定を使用します。 リスト内の各値を縦棒 (`|`) で区切ります。

- **除外された拡張機能**: 次の設定で [ExcludedExtensions](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#excludedextensions) CSP を使用します。

    **OMA-URI パス**: `./Device/Vendor/MSFT/Policy/Config/Defender/ExcludedExtensions`**値**: `<Extension1>|<Extension2>|...<ExtensionN>`

    たとえば、「 `lib|obj` 」のように入力します。

    詳細については、「 [ファイルとフォルダーの除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-and-folder-exclusions)を参照してください。
- **除外されたパス**: 次の設定で [ExcludedPaths](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#excludedpaths) CSP を使用します。

    **OMA-URI パス**: `./Device/Vendor/MSFT/Policy/Config/Defender/ExcludedPaths`**値**: `<FileOrFolderExclusion1>|<FileOrFolderExclusion2>|...<FileOrFolderExclusionN>`

    値には、特定のファイル、フォルダー全体、またはワイルドカードを含むパスを指定できます。 たとえば、`C:\Example|C:\Example\sample.exe|C:\Example\*.test` では次のようにします。

    - `C:\Example` フォルダーの内容は除外されます。
    - 特定のファイル `C:\Example\sample.exe` は除外されます。
    - `.test`内のすべての`C:\Example` ファイルは除外されます。

    詳細については、「 [ファイルとフォルダーの除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-and-folder-exclusions)を参照してください。

    *除外されたパス*の値では、*システム* (**ユーザー**ではない) 環境変数を含むワイルドカードがサポートされています。 詳細については、「[Microsoft Defender ウイルス対策除外のワイルドカード](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#wildcards-in-microsoft-defender-antivirus-exclusions)」を参照してください。

    また、 `C:\Example\*.test\:{ScanTrigger:OnDemand}`など、オンデマンド スキャン時にのみそれらのファイルを除外するコンテキストの除外を値にすることもできます。

    詳細については、「 [コンテキストによる除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#contextual-exclusions)」を参照してください。
- **除外されたプロセス**: 次の設定で [ExcludedProcesses](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#excludedprocesses) CSP を使用します。

    **OMA-URI パス**: `./Device/Vendor/MSFT/Policy/Config/Defender/ExcludedProcesses`**値**: `<Process1>|<Process2>|...<ProcessN>`

    たとえば、 `C:\Example.exe|C:\Example1.exe` では、これらのプロセスによって開かれたファイルは除外されます。 ファイル自体を除外するには、プロセス実行可能ファイル自体の **除外パス** エントリが必要です。

    詳細については、「 [プロセスの除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#process-exclusions)を参照してください。

    *除外されたプロセス*値では、*システム* (**ユーザー**ではない) 環境変数を含むワイルドカードがサポートされます。 詳細については、「[Microsoft Defender ウイルス対策除外のワイルドカード](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#wildcards-in-microsoft-defender-antivirus-exclusions)」を参照してください。

### Microsoft Configuration Manager で Microsoft Defender ウイルス対策の除外を構成する

Microsoft Configuration Managerでファイル拡張子、フォルダー、プロセスの除外を構成するには、「[マルウェア対策ポリシーの作成方法と展開方法: 除外設定](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/endpoint-antimalware-policies#exclusion-settings)」を参照してください。

### グループ ポリシーで Microsoft Defender ウイルス対策の除外を構成する

Note

グループ ポリシーで行った除外の変更は、Windows セキュリティ アプリの除外に表示されます。

グループ ポリシーを使用して除外を構成するには、次の手順に従います。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループ ポリシー管理エディター**で、**コンピューターの構成**&gt;**管理者テンプレート**&gt;Windows**コンポーネント**&gt;&gt; に移動します。

    Note

    Windows 10 バージョン 2004（2020 年 5 月）より前のグループ ポリシー パスでは、*Windows* Defender Antivirus ではなく、*Microsoft* Defender Antivirus が使用される場合があります。 どちらの名前も同じポリシーの保存場所を指します。
5. **[除外**] の詳細ウィンドウで使用できる設定は次のとおりです。

    - 拡張機能の除外
    - パスの除外 (ファイルとフォルダーの除外)
    - プロセスの除外 (プロセスによって開かれたファイル)

    除外設定を開いて構成するには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。

Tip

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 次の同じパスに移動します: **コンピューターの構成**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**&gt;**除外**。

#### グループ ポリシーでファイルとフォルダーの除外を構成する

グループ ポリシーでファイルとフォルダーの除外を構成するには、次の手順に従います。

1. **[除外**] の詳細ウィンドウで、[パスの**除外**] 設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **パスの除外**: **[表示...**] を選択します。
3. 開いた [ **パスの除外** ] ダイアログで、次の設定を構成します。

    - **値の名前**: 各フォルダーを独自の行に入力します。 ファイルを指定する場合は、ドライブ文字、フォルダー パス、ファイル名、拡張子など、ファイルへの完全修飾パスを入力します。
    - **値**:「`0`」と入力します。

    必要な回数だけこの手順を繰り返します。 完了したら、[ **OK] を選択します**。

詳細については、「 [ファイルとフォルダーの除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-and-folder-exclusions)を参照してください。

*Path Exclusions* の値では、*システム* (**ユーザー**ではない) 環境変数を含むワイルドカードがサポートされています。 詳細については、「[Microsoft Defender ウイルス対策除外のワイルドカード](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#wildcards-in-microsoft-defender-antivirus-exclusions)」を参照してください。

コンテキストによる除外も利用できます。 詳細については、「 [コンテキストによる除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#contextual-exclusions)」を参照してください。

#### グループ ポリシーでファイル拡張子の除外を構成する

グループ ポリシーの除外設定でファイル拡張子の除外を構成するには、次 **の手順に** 従います。

1. **[除外**] の詳細ウィンドウで、[拡張機能の**除外**] 設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **拡張機能の除外**: **[表示...**] を選択します。
3. 表示された [ **拡張機能の除外** ] ダイアログで、次の設定を構成します。

    - **値の名前**: 各ファイル拡張子を独自の行に入力します。
    - **値**:「`0`」と入力します。

    必要な回数だけこの手順を繰り返します。 完了したら、[ **OK] を選択します**。

詳細については、「 [ファイル拡張子の除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-extension-exclusions)を参照してください。

#### グループ ポリシーでプロセスの除外を構成する

グループ ポリシーの除外設定でプロセスの除外を構成するには、次 **の手順に** 従います。

1. **[除外**] の詳細ウィンドウで、[プロセスの**除外**] 設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **プロセスの除外**: **[表示...**] を選択します。
3. 開いた **[プロセスの除外** ] ダイアログで、次の設定を構成します。

    - **値の名前**: 各プロセスを独自の行に入力します。
    - **値**:「`0`」と入力します。

    必要な回数だけこの手順を繰り返します。 完了したら、[ **OK] を選択します**。

詳細については、「 [プロセスの除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#process-exclusions)を参照してください。

*プロセス除外*の値では、*システム* (**ユーザー**ではない) 環境変数を含むワイルドカードがサポートされています。 詳細については、「[Microsoft Defender ウイルス対策除外のワイルドカード](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#wildcards-in-microsoft-defender-antivirus-exclusions)」を参照してください。

### PowerShell で Microsoft Defender ウイルス対策の除外を構成する

ターゲット デバイスで、管理者特権の PowerShell セッションで次の PowerShell コマンド構文を使用します ([ **管理者として実行**] を選択して開いた PowerShell ウィンドウ)。 この構文では、除外パラメーターとその値を指定して、1 つ以上の除外を追加、設定、または削除します。

```powershell
<Add-MpPreference | Set-MpPreference | Remove-MpPreference> [-ExclusionExtension "<Value1>","<Value2>",..."<ValueN>"] [-ExclusionPath "<Value1>","<Value2>",..."<ValueN>"] [-ExclusionProcess "<Value1>","<Value2>",..."<ValueN>"]
```

- **[Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference)** は、指定した型の既存の除外を、指定した値で*上書き*します。 デバイスで現在構成されている除外を表示するには、次のコマンドを実行します。

    ```powershell
    $p = Get-MpPreference; 'ExclusionExtension','ExclusionPath','ExclusionProcess' | ForEach-Object { $t = $_; $p.$t | ForEach-Object {[pscustomobject]@{Type=$t; Value=$_}} } | Format-Table -AutoSize
    ```

    既存の値に影響を与えずに新しい除外を追加するには、 **[Add-MpPreference コマンドレットを](https://learn.microsoft.com/ja-jp/powershell/module/defender/add-mppreference)** 使用します。 他の既存の値に影響を与えずに指定した除外を削除するには、 **[Remove-MpPreference コマンドレットを](https://learn.microsoft.com/ja-jp/powershell/module/defender/remove-mppreference)** 使用します。 コマンド構文は、3 つのコマンドレットで同じです。
- 除外の種類を指定するには、次のパラメーターのうち 1 つ以上を使用します。

    - *ExclusionExtension*: ファイルの種類の拡張子による除外。 除外は、場所に関係なく、その拡張子を持つすべてのファイルに適用されます。 詳細については、「 [ファイル拡張子の除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-extension-exclusions)を参照してください。
    - *ExclusionPath*: *ファイルとフォルダーの除外*とも呼ばれます。 詳細については、「 [ファイルとフォルダーの除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-and-folder-exclusions)を参照してください。

        コンテキストによる除外も利用できます。 詳細については、「 [コンテキストによる除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#contextual-exclusions)」を参照してください。
    - *ExclusionProcess*: 指定されたプロセスによって開かれたファイルの除外。 プロセス自体は除外されません。 プロセスを除外するには、 *ExclusionPath* を使用します。 詳細については、「 [プロセスの除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#process-exclusions)を参照してください。

次の例では、`.test` ファイル拡張子を除外リストに追加して、Microsoft Defenderウイルス対策がスキャン中にその拡張子を持つファイルをスキップします。

```powershell
Add-MpPreference -ExclusionExtension ".test"
```

次の例では、`c:\internal\test.exe`のプロセス除外を追加して、Microsoft Defenderウイルス対策がそのプロセスによって開かれたファイルのスキャンをスキップできるようにします。

```powershell
Add-MpPreference -ExclusionProcess "c:\internal\test.exe"
```

詳細については、「[PowerShell コマンドレットを使用してウイルス対策Microsoft Defender構成して実行する](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus)」を参照してください。

### WMI で Microsoft Defender ウイルス対策の除外設定を構成する

Windows Management Instrumentation (WMI) を使用して、次のプロパティの **MSFT\_MpPreference クラス**の **Set**、**Add**[、Remove メソッド](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/legacy/dn455323%28v=vs.85%29)を呼び出して除外を構成します。

- `ExclusionExtension`: ファイルの種類の拡張子による除外。 除外は、場所に関係なく、その拡張子を持つすべてのファイルに適用されます。 詳細については、「 [ファイル拡張子の除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-extension-exclusions)を参照してください。
- `ExclusionPath`: *ファイルとフォルダーの除外*とも呼ばれます。 詳細については、「 [ファイルとフォルダーの除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-and-folder-exclusions)を参照してください。

    コンテキストによる除外も利用できます。 詳細については、「 [コンテキストによる除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#contextual-exclusions)」を参照してください。
- `ExclusionProcess`: 指定されたプロセスによって開かれたファイルの除外。 プロセス自体は除外されません。 プロセスを除外するには、 *ExclusionPath* を使用します。 詳細については、「 [プロセスの除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#process-exclusions)を参照してください。

MSFT\_MpPreference クラスの **Set**、**Add**、**Remove** のメソッドは、「**PowerShell でウイルス対策の除外を Microsoft Defender構成**する」の説明に従って**、Set-MpPreference**、**Add-MpPreference**、Remove-MpPreference コマンドレットに似ています。

詳細については、「[WMI を使用して Microsoft Defender ウイルス対策 API と](https://learn.microsoft.com/ja-jp/defender-endpoint/use-wmi-microsoft-defender-antivirus)[WMIv2 API Windows Defender](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/windows-defender-wmiv2-apis-portal)構成および管理する」を参照してください。

### Windows セキュリティ アプリで Microsoft Defender ウイルス対策の除外を構成する

個々のデバイスで [Windows セキュリティ アプリ](https://support.microsoft.com/Windows/Security/Windows-Security/stay-protected-with-the-windows-security-app)を使用して除外を構成できます。 この方法は、テストや 1 つのデバイスの構成に役立ちます。 多くのデバイスで除外を構成するには、この記事で前述したエンタープライズ管理方法のいずれかを使用します。

手順については、「[Windows セキュリティ アプリで除外を追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-security-center-antivirus)」を参照してください。

Note

Windows セキュリティ アプリで行った除外の変更は、グループ ポリシーの除外には表示されません。

Windows セキュリティ アプリでは、[コンテキストの除外は](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#contextual-exclusions)サポートされていません。

### MpCmdRun を使用してファイルまたはフォルダーが除外されているかどうかを確認する

Microsoft Defender ウイルス対策バージョン 4.18.2111-5.0 (2021 年 12 月) 以降の [MpCmdRun.exe コマンドライン ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus)を使用して、管理者特権のコマンド プロンプト ([**管理者として実行**] を選択して開いたコマンド プロンプト ウィンドウ) で次のコマンドを実行して、特定のファイルまたはフォルダーがスキャンから除外されているかどうかを確認できます。

Tip

最初のコマンドは、ディレクトリを &lt; の最新バージョンの &gt;antimalware プラットフォーム バージョン`%ProgramData%\Microsoft\Windows Defender\Platform\<antimalware platform version>`に変更します。 そのパスが存在しない場合は、 `%ProgramFiles%\Windows Defender`に移動します。

```dos
(set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1

MpCmdRun.exe -CheckExclusion -Path <PathAndFile or Path>
```

たとえば、コマンド `MpCmdRun.exe -CheckExclusion -Path C:\Data\Test` は次の出力を返します。

- **除外されたパス**:

>
> C:\Data\Test [\Device\HarddiskVolume1\Data\Test] は除外されます。 終了コードは 0 です。
- **パスは除外されていません**:

>
> C:\Data\Test [\Device\HarddiskVolume1\Data\Test] は除外されません。 終了コードは 1 です。

Note

`is excluded`結果は、テストした正確なパスが除外リストに含まれているとは限りません。 フォルダーの除外は、そのフォルダー内のすべてのサブフォルダーとファイルにも適用されます。 たとえば、 `C:\Data\Test` が除外され、 `C:\Data\Test\Logs\app.log`をテストする場合、ファイルは上位フォルダーから除外を継承するため、結果は `is excluded` されます。 このコマンドでは、パスが除外されているかどうかのみが報告され、どの除外エントリが一致したかは報告されません。

### EICAR テスト ファイルを使用して Microsoft Defender Antivirus の除外をテストする

[EICAR テスト ファイル](https://www.eicar.org/download-anti-malware-testfile/)は、すべてのウイルス対策製品によってマルウェアとして認識される標準文字列を含む、無害な小さなテキスト ファイルです。 これは、実際のマルウェアを使用せずに、ウイルス対策保護が機能していることを安全に確認するための業界標準の方法です。 Microsoft Defenderウイルス対策は、ファイル名ではなく、そのコンテンツ (標準の EICAR 文字列) によってファイルを検出します。

Microsoft Defender ウイルス対策では常に EICAR テスト ファイルが検出されるため、その名前、拡張子、または場所が検証する除外と一致するようにファイルを作成することで、除外が機能していることを確認できます。

- 特定のフォルダー内で、任意のファイル名または特定のファイル名（場合によっては特定の拡張子）を使用して、[ファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-and-folder-exclusions)を検証します。
- [ファイル拡張子の除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-extension-exclusions)を検証するための、任意の場所にある特定の拡張子のファイル名

ファイルが検出されない場合は、除外が機能します。 ファイルが検出された場合、除外は機能しません。

このメソッドは、[プロセスの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#process-exclusions)を検証しません。これは、ファイル自体ではなく、そのファイルを開くプロセスに依存するためです。

次のいずれかの方法を使用して、除外に一致する EICAR テスト ファイルを作成します。

- **PowerShell**: 管理者特権の PowerShell セッションで次のコマンドを実行します ([ **管理者として実行**] を選択して開いた PowerShell ウィンドウ)。

    - **インターネット アクセスの場合**: 次の構文を使用します。

        ```powershell
        Invoke-WebRequest "https://secure.eicar.org/eicar.com.txt" -OutFile "<FileNameOrFileNameAndPath>"
        ```

        たとえば、デバイスには `.test` ファイルの拡張機能の除外があるため、ファイル名と場所は関係ありません。

        ```powershell
        Invoke-WebRequest "https://secure.eicar.org/eicar.com.txt" -OutFile "test.test"
        ```
    - **インターネット にアクセスしない**場合: 次の構文を使用します。

        ```powershell
        [io.file]::WriteAllText("<FileNameOrFileNameAndPath>",'X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*')
        ```

        たとえば、デバイスには `c:\test`のファイルとフォルダーの除外があるため、任意のファイル名または拡張子を持つファイルをそのフォルダーに作成します。

        ```powershell
        [io.file]::WriteAllText("c:\test\eicar.txt",'X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*')
        ```
- **インターネット アクセスを備えた .NET WebClient クラス**: 次の構文を使用します。

    ```powershell
    $client = new-object System.Net.WebClient
    
    $client.DownloadFile("http://www.eicar.org/download/eicar.com.txt","<FileNameOrFileNameAndPath>")
    ```

    たとえば、デバイスには `c:\test\*\*.doc`のファイルとフォルダーの除外があるため、ファイルを `c:\test\data\test.doc`にダウンロードします。

    ```powershell
    $client = new-object System.Net.WebClient
    
    $client.DownloadFile("http://www.eicar.org/download/eicar.com.txt","c:\test\data\test.doc")
    ```
- **メモ帳**: 次のテキスト文字列を空白のテキスト ファイルの最初の行にコピーし、ファイル名または拡張子を使用して適切な場所に保存します。

    ```text
    X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-exclusions-overview"} -->
## Microsoft Defender ウイルス対策の除外 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview
- Summary: 組み込みの除外、カスタム除外、除外の種類、ワイルドカード、システム環境変数など、Microsoft Defenderウイルス対策の除外の背後にある概念について説明します。

除外により、Microsoft Defenderウイルス対策は、スキャン時に特定のファイル、フォルダー、またはプロセスをスキップするように指示します。 すべての除外は防御を下げる保護ギャップであるため、除外は控えめに使用してください。 除外は、パフォーマンスやアプリの互換性の問題などの特定の問題を解決するためにのみ定義し、カスタム インジケーターなどの代替手段 [を](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview) 最初に検討してください。 後で問題になる可能性があるからといって、何かを除外しないでください。 除外してはいけないその他の項目については、「[Microsoft Defender ウイルス対策および Defender for Endpoint で避けるべき除外](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-common-mistakes)」を参照してください。 トレードオフの詳細については、[Microsoft Defender for Endpointの除外とインジケーターの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-overview)を参照してください。

Microsoft Defender ウイルス対策では、次の種類の除外がサポートされています。

- **組み込みの除外**: Microsoft Defender ウイルス対策がオペレーティング システム ファイルに対して自動的に適用する定義済みの除外であり、ユーザー側で構成する必要はありません。 詳細については、「 組み込みの除外」を参照してください。
- **カスタム除外**: 自分で定義した除外:
    - **ファイルとフォルダーの除外**: フォルダー内の特定のファイルまたはすべてを除外します。 *パスの除外*とも呼ばれます。
    - **ファイル拡張子の除外**: 場所に関係なく、特定の拡張子を持つファイルを除外します。
    - **プロセスの除外**: 特定のプロセスが開くすべてのファイルを除外します。
    - **コンテキストの除外**: パスの除外を絞り込み、特定のプロセスがファイルを開く場合のみなど、特定のコンテキストでのみ適用されるようにします。

カスタム除外の種類を構成するには、「[Microsoft Defender ウイルス対策のカスタム除外を構成](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)する」を参照してください。

### 除外に関する重要なポイント

除外を定義するときは、次の点に注意してください。

- 除外は、Microsoft Defenderウイルス対策によって、除外されたファイル、フォルダー、またはプロセスのイベントをブロック、修復、または検査するかどうかに直接影響する可能性があります。 また、マルウェア保護、 [ファイル侵害インジケーター (IOC)、証明書 IOC](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file) など、ウイルス対策エンジンに依存する機能にも影響 [します](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-certificates)。 また、任意のプラットフォームでプロセスを除外すると、 [ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection) と [攻撃面の減少 (ASR) ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview) によるトラフィックの検査や、除外されたプロセスの規則の適用も防止されます。
- 除外が構成されている場合でも、Microsoft Defenderウイルス対策は最小限の評価を実行して除外が適用されるかどうかを判断します。 この評価には、フル コンテンツ スキャンは含まれません。 除外条件が満たされると、Microsoft Defenderウイルス対策は、指定されたファイル、フォルダー、またはプロセスのスキャンをスキップします。
- Windows Serverでは、Microsoft Defender ウイルス対策では、インストールされているサーバーの役割とオペレーティング システム ファイルの組み込みの除外に対して、定義済みの自動除外も適用されます。 これらの定義済みの除外は、定義したカスタム除外とは別です。 詳細については、「[Windows Server 上の Microsoft Defender Antivirus の除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-windows-server)」を参照してください。
- 除外は、[スケジュールされたスキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans)、[オンデマンド スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/run-scan-microsoft-defender-antivirus)、[リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus)、および[望ましくない可能性のあるアプリ (PUA) 検出](https://learn.microsoft.com/ja-jp/defender-endpoint/detect-block-potentially-unwanted-apps-microsoft-defender-antivirus)には適用されますが、エンドポイント機能のすべてのDefenderには適用されません。 エンドポイントのすべてのDefenderのファイルを除外するには、[カスタム インジケーターを使用します](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)。
- Microsoft Defenderウイルス対策の除外は、一部の [ASR ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)に適用されます。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。
- 除外したファイルは引き続きエンドポイントの検出と応答 (EDR) アラートをトリガーできます。また、Microsoft Defender ポータルでウイルス対策の動作またはヒューリスティック検出を生成することもできます。 ファイルをより広範囲に除外するには、Microsoft Defender for Endpoint の [カスタム インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview) に追加してください。
- マップされたネットワーク ドライブを除外しないでください。 代わりに、実際のネットワーク パスを指定します。
- ワイルドカード (たとえば、 `*`) は、除外ルールの解釈方法を変更します。 詳細については、「Microsoft Defender ウイルス対策除外のワイルドカード」を参照してください。
- 既定では、管理者による除外に対するローカル変更 (PowerShell および Windows Management Instrumentation、WMI で行われた変更を含む) は、グループ ポリシー、Configuration Manager、またはMicrosoft Intuneによって展開された除外とマージされます。 グループ ポリシーによって展開された除外は、競合が発生した場合に優先され、[Windows セキュリティ アプリ](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-security-center-antivirus)に表示されます。 ローカルの変更がマネージド設定をオーバーライドできるようにするには、「 [ローカルおよびグローバルに定義された除外リストをマージする方法を構成](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus#merge-lists)する」を参照してください。
- 除外を定期的に確認して監査します。 レビューの一環として軽減策を再確認して再適用し、各除外が必要な理由のコンテキストを保持します。

### 組み込みの除外項目

Microsoft Defender ウイルス対策には、サポートされているすべての Windows クライアントおよびサーバー バージョンのオペレーティング システム ファイルに対する既定の除外が組み込まれています。 これらの除外は、脅威の状況の変化に応じて [セキュリティ インテリジェンスの更新によって](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates#security-intelligence-updates) 配信され、最新の状態に保たれるので、手動で構成しなくても適用されます。 [Windows セキュリティ アプリ](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-security-center-antivirus)の標準除外リストには表示されません。

Tip

この記事で説明する既定の場所は、デバイス上の場所とは異なる場合があります。

- **Windows の temp.edb ファイル**:

    - `%windir%\SoftwareDistribution\Datastore\*\tmp.edb`
    - `%ProgramData%\Microsoft\Search\Data\Applications\Windows\windows.edb`
- **Windows Update ファイルまたは自動更新ファイル**:

    - `%windir%\SoftwareDistribution\Datastore\Datastore.edb`
    - `%windir%\SoftwareDistribution\Datastore\*\edb.chk`
    - `%windir%\SoftwareDistribution\Datastore\*\edb\*.log`
    - `%windir%\SoftwareDistribution\Datastore\*\Edb\*.jrs`
    - `%windir%\SoftwareDistribution\Datastore\*\Res\*.log`
- **Windows セキュリティ ファイル**:

    - `%windir%\Security\database\*.chk`
    - `%windir%\Security\database\*.edb`
    - `%windir%\Security\database\*.jrs`
    - `%windir%\Security\database\*.log`
    - `%windir%\Security\database\*.sdb`
- **グループ ポリシー ファイル**:

    - `%allusersprofile%\NTUser.pol`
    - `%SystemRoot%\System32\GroupPolicy\Machine\registry.pol`
    - `%SystemRoot%\System32\GroupPolicy\User\registry.pol`

サポートされているバージョンのWindows Serverでは、Microsoft Defender ウイルス対策は、サーバー機能 (Windows インターネット ネーム サービスやファイル レプリケーション サービスなど) に対してより組み込みの除外と、インストールされているサーバーロールの自動除外を適用します。 詳細については、「[Windows Server 上の Microsoft Defender Antivirus の除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-windows-server)」を参照してください。

### ファイルとフォルダーの除外

ファイルとフォルダーの除外は、個々のファイルとフォルダー全体で使用でき、1 つのパスの除外リストにまとめられます。 ファイルとフォルダーの除外は常に特定の場所 (パス) に適用されます。 場所に関係なく特定の拡張子を持つすべてのファイルを除外するには、代わりに別の ファイル拡張子の除外 を使用します。

- **ファイル**: 次の種類の除外を使用できます。

    - `c:\sample\sample.test`など、完全修飾パスで指定された個々のファイル。 その場所のファイルのみが除外されます。
    - `c:\test\process.exe`など、完全修飾パスで指定された実行可能プログラム ファイル。 実行可能ファイルを除外すると、Microsoft Defender Antivirus は、その実行可能ファイル自体のスキャンを停止しますが、そのプログラムが開くファイルは除外されません。 プロセスが開くファイルをスキップするには、代わりに プロセスの除外 を使用します。

    Note

    `sample.test`のようなファイル名のみの値では、ファイルが確実に除外されません。 代わりに、ファイルの完全なパスを指定します。 ワイルドカードはそれぞれ1つのフォルダーに対応するため、`c:\*\sample.test` は `c:\` の1階層下のフォルダー内にあるファイルにのみ一致し、ルートやそれより深い階層のフォルダー内のファイルには一致しません。
- **フォルダー**: `c:\test\sample`のすべてのファイルやサブフォルダーなど、フォルダーの下にあるすべてのものを除外します。 次の条件が適用されます：

    - この除外は、 [再解析ポイント](https://learn.microsoft.com/ja-jp/windows/win32/fileio/reparse-points) サブフォルダーを除き、フォルダー内のすべてのファイルとサブフォルダーを対象とします。 除外する各再解析ポイント サブフォルダーに対して、個別のフォルダー除外エントリを追加してください。
    - Microsoft Defender ウイルス対策サービスの開始後に作成された再解析ポイント フォルダーは、Windowsを再起動するまで有効な除外ターゲットとして認識されません。

### ファイル拡張子の除外

ファイル拡張子の除外は、ファイルとフォルダーの除外とは別の別の拡張機能の除外リストに格納されます。 `test`のような値は、拡張子リスト内にあり、ファイルとフォルダーのパスリストには含まれていないため、拡張子としてのみ扱われます。

- `.test` (先頭のドットは省略可能) などの拡張機能の除外は、デバイス上の任意の場所で、その拡張子を持つ任意のファイルに適用されます。
- 拡張子を特定の場所に制限するには、代わりに ファイルとフォルダーの除外 をワイルドカード ( `c:\example\*.test` など) と共に使用します。

### プロセスの除外

プロセスの除外は、Microsoft Defenderウイルス対策に対して、プロセスが開くファイルをスキップするように指示します。 除外されたプロセスによって開かれたファイルの除外は、スケジュールされたスキャンと [常時オンのリアルタイム保護と監視に](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus)適用されます。

プロセスの実行可能ファイル自体を除外するには、別の ファイルとフォルダーの除外 を追加します。

プロセスを除外するには、次のメソッドを使用します。

- **イメージ名の除外**: パスのないプロセスのファイル名 ( `MyProcess.exe`など)。 リムーバブル メディアを含め、実行場所に関係なく、その名前のプロセスによって開かれたファイルを除外します。
- **完全パスの除外**: プロセスのファイル名とパス ( `C:\MyFolder\MyProcess.exe`など)。 その特定のプロセスによってのみ開かれたファイルを除外します。 可能であれば、常にフル パスを使用してください。

プロセス除外の例を次に示します。

- `test.exe`は、その名前を持つプロセスによって開かれたファイルを除外します。これには、次のプロセスによって開かれたファイルが含まれます。
    - `c:\sample\test.exe`
    - `d:\internal\files\test.exe`
- `c:\test\test.exe` は、そのプロセスが開いているファイルのみを除外します。
- `c:\test\sample\*`は、その特定のフォルダー パスの下にあるプロセスによって開かれたファイルを除外します。 例えば：
    - `c:\test\sample\test.exe`
    - `c:\test\sample\test2.exe`
    - `c:\test\sample\utility.exe`

### コンテキスト除外

コンテキストの除外では、ファイルとフォルダーの除外が絞り込まれるので、Microsoft Defenderウイルス対策は特定のコンテキストでのみファイルまたはフォルダーをスキップします。 たとえば、特定のプロセスまたはスキャンの種類によってファイルが開かれる場合にのみ、ファイルを除外できます。 すべての除外ではパフォーマンスが向上しますが、保護が低下するため、コンテキスト制限では除外が適用 *されるタイミング* を制御することでトレードオフが制限されます。

コンテキスト ファイルとフォルダーの除外には、Windows デバイス上のプライマリ ウイルス対策アプリとして Microsoft Defender ウイルス対策が必要です。

- プラットフォーム バージョン: **4.18.2205.7** (2022 年 5 月) 以降。
- エンジンのバージョン: **1.1.19300.2** (2022 年 5 月) 以降。

コンテキスト ファイルとフォルダーの除外は、Windows専用の機能です。 Linux または macOS デバイスでは使用できません。Microsoft Defender for Endpointにオンボードされているデバイスでも使用できません。

標準 のファイルとフォルダーの除外にコンテキスト制限を追加してコンテキストの除外を作成し、他の除外と同じ方法で適用します。 構成方法については、「[Microsoft Defender ウイルス対策のカスタム除外を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)」を参照してください。

Note

[Windows セキュリティ アプリ](https://support.microsoft.com/Windows/Security/Windows-Security/stay-protected-with-the-windows-security-app)では、コンテキストの除外はサポートされていません。

コンテキスト ファイルとフォルダーの除外では、次の構文を使用します。

`<RegularFileOrFolderExclusion>\:{ContextualRestrictionKeyword1:value1,ContextualRestrictionKeyword2:value2,...ContextualRestrictionKeywordN:valueN}`

`<RegularFileOrFolderExclusion>`部分は標準のファイルまたはフォルダーの除外であるため、同じワイルドカード (`*`、`?`、環境変数) をサポートし、同じパスマッチング規則に従います。 詳細については、「 ファイルとフォルダーの除外のワイルドカード」を参照してください。 コンテキスト除外では、`\` のように、パスと `:` 制限を区切るコロン (`{}`) の直前には、常にバックスラッシュ (`...\:{...}`) が必要です。

コンテキスト制限は、 `{}` 部分に追加します。 各コンテキスト制限には、次の表に示すように、キーワードと値があります。

| コンテキスト制限の種類 | キーワード | 価値 |
| --- | --- | --- |
| ファイルとフォルダーの制限 | `PathType` | `file``folder` |
| スキャンの種類の制限 | `ScanType` | `quick``full` |
| スキャン トリガーの制限 | `ScanTrigger` | `OnDemand``OnAccess``BM` (動作の監視) |
| プロセスの制限 | `Process` | `<path>` |

Important

コンテキスト キーワードの制限 (`PathType` など) とその値 (`file`、`OnAccess`、`BM` など) では、次の例に示すように大文字と小文字が区別されます。 ファイル、フォルダー、およびプロセスパスは通常のWindowsパスルールに従っており、大文字と小文字は区別されません。

Note

同じコンテキストの除外で複数の `ScanType`、 `ScanTrigger`、または `PathType` キーワードと値のペアでは、AND ロジックが使用されます。 たとえば、 `{ScanTrigger:OnAccess,ScanTrigger:OnDemand}` が true になることがなく、1 つのスキャン イベントにスキャン トリガーが 1 つしかないため、除外は適用されません。 複数の `ScanType`、 `ScanTrigger`、または `PathType` 値を除外するには、複数のコンテキストの除外を作成します。

同じコンテキストの除外内の複数の `Process` キーワードと値のペアは OR ロジックを使用するため、1 つの除外で複数の `Process` 値を除外できます。 詳細については、「 プロセスのコンテキスト制限」を参照してください。

次のサブセクションに示すように、1 つのコンテキストの除外で異なるキーワードの種類を組み合わせることができます。

コンテキストによる除外は、誤検知 (正当なファイルまたはプロセスが悪意のあるファイルとして誤って検出された) に対処するための信頼できる方法ではありません。 誤検知が発生した場合は、[Microsoft Security Intelligence](https://www.microsoft.com/wdsi/filesubmission) で分析のためにファイルをMicrosoftに送信できます。 Microsoft Defender for Endpoint Plan 2 または Microsoft Defender XDR では、代わりに [Microsoft Defender ポータルからファイルを送信](https://learn.microsoft.com/ja-jp/defender-endpoint/admin-submissions-mde)できます。 Microsoft Defender for Endpointがある場合は、一時的な抑制方法としてカスタム*許可*インジケーターを作成することもできます。 詳細については、「 [ファイルのインジケーターを作成する](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file)」を参照してください。

#### ファイルまたはフォルダー パスのコンテキスト制限

`PathType`コンテキスト制限キーワードを使用して、除外をファイルのみまたはフォルダーのみとして識別します。

- 除外するアイテムがファイルではなくフォルダーである場合にのみ、 `PathType:folder` を使用して除外を適用します。 例えば次が挙げられます。

    `C:\documents\*\:{PathType:folder}`
- 除外するアイテムがフォルダーではなくファイルである場合にのみ、 `PathType:file` を使用して除外を適用します。 例えば次が挙げられます。

    `C:\documents\*.mdb\:{PathType:file}`
- `PathType`制限が除外された項目の種類と一致しない場合、除外は適用されません。

    - コンテキスト制限によって除外がフォルダーとして識別されますが、スキャンされた項目はファイルです。
    - コンテキスト制限によって除外がファイルとして識別されますが、スキャンされたアイテムはフォルダーです。
- 次の例では、C: ドライブの第 1 レベル フォルダー内の `.docx` ファイルをオンデマンド スキャンから除外します。

    `c:\*\*.docx\:{PathType:file,ScanTrigger:OnDemand}`

    除外に `PathType:file` を含めない場合、同じ第 1 レベル *のフォルダー* で名前が `.docx` で終わるフォルダーも、オンデマンド スキャンから除外されます。

#### スキャンタイプのコンテキスト上の制限

`ScanType`コンテキスト制限キーワードを使用して、特定のスキャンの種類でのみ除外を適用します。

- **クイック スキャン** (`quick`): マルウェア、メモリ、および特定のレジストリ キーによって使用される一般的なスタートアップの場所。
- **フル スキャン** (`full`): クイック スキャンの場所と完全なファイル システム (すべてのファイルとフォルダー)。

各スキャンの種類の詳細については、「 [クイック スキャン、フル スキャン、およびカスタム スキャンの比較](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans#comparing-the-quick-scan-full-scan-and-custom-scan)」を参照してください。

次の例では、フル スキャン中にのみ指定したフォルダーを除外します。

`C:\documents\:{ScanType:full}`

この例では、クイック スキャン中にのみ、指定したファイルを除外します。

`C:\program.exe\:{ScanType:quick}`

除外がフォルダーではなくファイルにのみ適用されるようにするには (フォルダー`c:\program.exe` )、次の例に示すように `PathType` コンテキスト制限も使用します。

`C:\program.exe\:{ScanType:quick,PathType:file}`

#### スキャントリガーのコンテキスト制限

`ScanTrigger`コンテキスト制限キーワードを使用して、特定のイベントによってスキャンが開始された場合にのみ除外を適用します。

- `OnDemand`: コマンドまたは管理者のアクションによってトリガーされるスキャン。 スケジュールされたクイック スキャンとフル スキャンも、このカテゴリに分類されます。 詳細については、「[Microsoft Defender ウイルス対策でオンデマンド スキャンを実行およびカスタマイズ](https://learn.microsoft.com/ja-jp/defender-endpoint/run-scan-microsoft-defender-antivirus)する」を参照してください。
- `OnAccess`: ファイルまたはフォルダーが開かれ、書き込まれたり、読み取られたり、変更されたりします (通常は [リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus)と見なされます)。
- `BM`: 動作トリガーにより、 [動作の監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor) によって特定のファイルがスキャンされます。

この例では、指定したフォルダーがアクセス後にスキャンされた場合にのみ除外されます。

`c:\documents\:{ScanTrigger:OnAccess}`

次の使用例は、コマンドまたは管理者の操作によってスキャンされた場合にのみ、指定したファイル (フォルダーではなく) を除外します。

`c:\documents\design.docx\:{PathType:file,ScanTrigger:OnDemand}`

#### プロセスコンテキストの制限

`Process`コンテキスト制限キーワードを使用して、特定のプロセスがファイルまたはフォルダーにアクセスする場合にのみ除外を適用します。

- プロセス自体を除外しないでください。プロセスを除外すると、Microsoft Defenderウイルス対策はそのプロセスによって他のすべての操作を無視するためです。
- ワイルドカード は、プロセス名とパスでサポートされています。
- 次の構文を使用して、1 つのコンテキストの除外で複数のプロセスを一覧表示できます。

    `<RegularFileOrFolderExclusion>\:{Process1:value1,Process2:value2,...ProcessN:valueN}`

    他のコンテキスト制限の種類とは異なり、複数の `Process` 制限が OR ロジックと一致します。除外は、一覧に記載されているプロセスのいずれかがファイルまたはフォルダーにアクセスする場合に適用されます。
- デバイスで多くのプロセス制限を使用すると、パフォーマンスが低下する可能性があります。
- 除外が特定のプロセスに制限されている場合でも、他のアクティブなプロセス (インデックス作成、バックアップ、更新など) によってファイル スキャンがトリガーされる可能性があります。

次の使用例は、指定したプロセスがアクセスした場合にのみ、指定したファイルを除外します。

`c:\documents\design.docx\:{Process:"winword.exe"}`

次の使用例は、指定したプロセスがアクセスする場合にのみ、指定したファイル (フォルダーではなく) を除外します。

`c:\documents\design.docx\:{PathType:file,Process:"winword.exe",Process:"msaccess.exe",Process:"C:\Program Files*\Microsoft Office\root\Office??\winword.exe"}`

### Microsoft Defender ウイルス対策の除外設定におけるワイルドカード

アスタリスク `*`、疑問符 `?`、または環境変数は、ファイル、フォルダー、およびプロセスの除外でワイルドカードとして使用できます。 `*`、`?`、環境変数を 1 つの除外で混在させ、一致させることができます。

ウイルス対策Microsoft Defenderでワイルドカードを解釈する方法は、他のアプリや言語での通常の使用とは異なります。

- Microsoft Defenderウイルス対策サービスは、LocalSystem アカウントを使用してシステム コンテキストで実行されます。 サービスは、ユーザー環境変数ではなく **、システム** 環境変数から情報 **を**取得します。 次の種類の環境変数のみをワイルドカードとして使用します。
    - システム環境変数。
    - NT AUTHORITY\SYSTEM アカウントとして実行されているプロセスに適用される環境変数。
- エントリごとに最大 6 つのワイルドカードを使用できます。
- ドライブ レターの代わりにワイルドカードを使用できません。

#### ファイルとフォルダーの除外におけるワイルドカード

次の一覧では、ファイルとフォルダーの除外に対するワイルドカードの動作について説明します。 これらは除外エントリであるため、*excludes* は、エントリが一致した場合に一覧にある項目をスキップすることを意味します。

- **`*` (アスタリスク)**:
    - **ファイル名または拡張子**: 任意の数の文字に一致しますが、エントリ内の最後のフォルダー (サブフォルダーではなく) 内のファイルにのみ適用されます。 たとえば、 `C:\MyData\*.txt` は `C:\MyData\notes.txt`を除外します。
    - **フォルダー パス内**: 1 つのフォルダーに一致します。 入れ子になった名前のないフォルダーには、複数の `\*\`インスタンスを使用します。 名前付きフォルダーとワイルドカード フォルダーが一致すると、すべてのサブフォルダーも対象になります。 例えば：
        - `C:\somepath\*\Data` は、 `C:\somepath\Archives\Data` とそのサブフォルダー内のファイル、および `C:\somepath\Authorized\Data` とそのサブフォルダー内のすべてのファイルを除外します。
        - `C:\Serv\*\*\Backup` は、 `C:\Serv\Primary\Denied\Backup` とそのサブフォルダー内のファイル、および `C:\Serv\Secondary\Allowed\Backup` とそのサブフォルダー内のすべてのファイルを除外します。
- **`?` (疑問符)**:
    - **ファイル名または拡張子**: 1 文字に一致しますが、エントリ内の最後のフォルダー (サブフォルダーではなく) 内のファイルにのみ適用されます。 たとえば、 `C:\MyData\my?.zip` は `C:\MyData\my1.zip`を除外します。
    - **フォルダー パス**内: フォルダー名の 1 文字に一致します。 名前付きフォルダーとワイルドカード フォルダーが一致すると、すべてのサブフォルダーも対象になります。 たとえば、 `C:\somepath\?\Data` は `C:\somepath\P\Data` とそのサブフォルダー内のファイルを除外し、 `C:\somepath\test0?\Data` は `C:\somepath\test01\Data` とそのサブフォルダー内のすべてのファイルを除外します。
- **環境変数**: 除外が評価されるときにパスに展開されます。 たとえば、 `%ALLUSERSPROFILE%\CustomLogFiles` は `C:\ProgramData\CustomLogFiles\Folder1\file1.txt`を除外します。
- **混在と一致**: 環境変数、 `*`、 `?` を 1 つのエントリに結合します。 たとえば、 `%PROGRAMFILES%\Contoso*\v?\bin\contoso.exe` は `C:\Program Files\Contoso Labs\v1\bin\contoso.exe`を除外します。

Important

ファイルの除外とフォルダーの除外を混在させる場合、ルールは一致したフォルダー内のファイル除外の一致で停止し、サブフォルダー内のファイルの一致を検索しません。

たとえば、 `c:\data\*\marked\date*` では、フォルダーの `c:\data\final\marked` と `c:\data\review\marked`の "date" で始まるすべてのファイルは除外されますが、それらのフォルダーのサブフォルダーには含まれません。

#### プロセス除外のワイルドカード

ワイルドカードは プロセスの除外で使用できますが、使いやすさは若干異なります。

- **イメージ名の除外**: ワイルドカードは使用できません。
- **完全パスの除外**: ワイルドカードはサポートされており、 ファイルとフォルダーの除外のワイルドカードと同じ規則に従います。

完全パス プロセスの除外に対するワイルドカードの動作については、次の一覧で説明します。 これらは除外エントリであるため、*excludes* は、エントリが一致すると、リストにあるプロセスによって開かれたファイルをスキップすることを意味します。

- **`*` (アスタリスク):**任意の数の文字に一致します。 例えば：
    - `C:\MyFolder\*` は、 `C:\MyFolder\MyProcess.exe` または `C:\MyFolder\AnotherProcess.exe`によって開かれたファイルを除外します。
    - `C:\*\*\MyProcess.exe` は、 `C:\MyFolder1\MyFolder2\MyProcess.exe` または `C:\MyFolder3\MyFolder4\MyProcess.exe`によって開かれたファイルを除外します。
    - `C:\*\MyFolder\My*.exe` は、 `C:\MyOtherFolder\MyFolder\MyProcess.exe` または `C:\AnotherFolder\MyFolder\MyOtherProcess.exe`によって開かれたファイルを除外します。
- **`?` (疑問符)**: 1文字に一致します。 たとえば、 `C:\MyFolder\MyProcess??.exe` は、 `C:\MyFolder\MyProcess42.exe`、 `C:\MyFolder\MyProcessAA.exe`、または `C:\MyFolder\MyProcessF5.exe`によって開かれたすべてのファイルを除外します。
- **環境変数**: 除外が評価されるときにパスに展開されます。 たとえば、 `%ALLUSERSPROFILE%\MyFolder\MyProcess.exe` では、 `C:\ProgramData\MyFolder\MyProcess.exe`によって開かれたファイルは除外されます。

#### システム環境変数

Microsoft Defender ウイルス対策サービスは LocalSystem アカウントとして実行されるため、除外に指定された環境変数は **system** アカウントの場所を指すように解決されます。これは、多くの場合、想定している **user** アカウントの場所とは異なります。 次の表に、最も一般的に使用されるシステム環境変数と、解決先の既定の場所を示します。 **ユーザーの場所と同じですか？** 列は、変数が通常のユーザー コンテキストで同じパスを参照するかどうかを示します（**No** は、LocalSystem では別の場所に解決されることを意味します）。 Windows環境変数の一般的な情報については、「[認識された環境変数](https://learn.microsoft.com/ja-jp/windows/deployment/usmt/usmt-recognized-environment-variables)」を参照してください。

| システム変数 | 結果 | 同等なものユーザーの位置 | 例示 |
| --- | --- | --- | --- |
| `%ALLUSERSPROFILE%` | `C:\ProgramData` | はい | `%ALLUSERSPROFILE%\Microsoft\Windows\Start Menu\Programs``%ALLUSERSPROFILE%\Microsoft\Windows\DeviceMetadataStore``%ALLUSERSPROFILE%\Microsoft\Windows\Templates` |
| `%APPDATA%` | `C:\Windows\System32\config\systemprofile\AppData\Roaming` | いいえ | `%APPDATA%\Microsoft\Windows\Start Menu``%APPDATA%\Microsoft\Windows\Start Menu\Programs` |
| `%CommonProgramFiles%` | `C:\Program Files\Common Files` | はい |  |
| `%CommonProgramFiles(x86)%` | `C:\Program Files (x86)\Common Files` | はい |  |
| `%LOCALAPPDATA%` | `C:\Windows\System32\config\systemprofile\AppData\Local` | いいえ | `%LOCALAPPDATA%\Microsoft\Windows\History` |
| `%ProgramData%` | `C:\ProgramData` | はい |  |
| `%ProgramFiles%` | `C:\Program Files` | はい | `%ProgramFiles%\Common Files` |
| `%ProgramFiles(x86)%` | `C:\Program Files (x86)` | はい | `%ProgramFiles(x86)%\Common Files` |
| `%PUBLIC%` | `C:\Users\Public` | はい | `%PUBLIC%\Desktop``%PUBLIC%\Documents``%PUBLIC%\Pictures` |
| `%SystemDrive%` | `C:` | はい | `%SystemDrive%\Program Files``%SystemDrive%\Program Files (x86)``%SystemDrive%\Users` |
| `%SystemRoot%` | `C:\Windows` | はい |  |
| `%TEMP%` | `C:\Windows\TEMP` | いいえ |  |
| `%TMP%` | `C:\Windows\TEMP` | いいえ |  |
| `%USERPROFILE%` | `C:\Windows\System32\config\systemprofile` | いいえ | `%USERPROFILE%\AppData\Local``%USERPROFILE%\AppData\LocalLow``%USERPROFILE%\AppData\Roaming` |
| `%windir%` | `C:\Windows` | はい | `%windir%\Fonts``%windir%\System32``%windir%\Resources` |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-exclusions-windows-server"} -->
## Windows Server でのMicrosoft Defenderウイルス対策の除外 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-windows-server
- Summary: Windows Server で Microsoft Defender Antivirus がロールごとに適用する組み込みの除外および自動除外と、カスタム除外を追加する方法や自動除外を無効にする方法について説明します。

Windows Serverでは、Microsoft Defender ウイルス対策は、インストールされているサーバーの役割とオペレーティング システムにとって重要なファイルやプロセスをスキャンしないように、除外を自動的に適用します。 これらの定義済みの除外は、手動で構成しなくても、パフォーマンスまたは安定性の問題のリスクを軽減します。

Microsoft Defenderウイルス対策では、Windows Serverで次の種類の除外が自動的に構成されます。

- サポートされているすべてのバージョンのWindowsのオペレーティング システム ファイルの**組み込み除外**。
- Windows Server 2016以降のサーバー ロールの**自動除外**。

組み込みおよび自動除外は、 [セキュリティ インテリジェンス更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates#security-intelligence-updates)を通じて配信され、最新の状態に保たれるので、手動で構成しなくても適用されます。 [Windows セキュリティ アプリ](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-security-center-antivirus)の標準除外リストには表示されません。

組み込み除外と自動除外は、定義したカスタム除外とは別です。 [カスタム除外が](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure) 優先されます。組み込みまたは自動除外を複製するパスにカスタム除外を設定すると、カスタム除外が常に適用されます。

さまざまな除外の種類のしくみについては、「[Microsoft Defender ウイルス対策の除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview)」を参照してください。

この記事では、Microsoft Defenderウイルス対策がWindows Serverに適用される組み込みおよび自動除外の一覧を示し、フル コントロールが必要な場合に自動除外を無効にする方法について説明します。

### 前提条件

#### サポートされるオペレーティング システム

Microsoft Defenderウイルス対策はWindows Server 2016以降に組み込まれており、HCI OS バージョン 23H2 以降Azure Stackされているため、この記事の組み込みおよび自動除外が既定で適用されます。

Windows Server 2012 R2 では、Microsoft Defender ウイルス対策は組み込まれません。 最新の[統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server)でMicrosoft Defender for Endpointするためにサーバーをオンボードするときにインストールされ、サーバーロールの自動除外は適用されません。

### 組み込みの除外項目

Microsoft Defenderウイルス対策は、サポートされているすべてのバージョンのWindowsでオペレーティング システム ファイルに組み込みの除外を適用します。 クライアントとサーバーのバージョンに同様に適用される除外 (Windows Update、Windows セキュリティ、グループ ポリシー ファイルなど) は[、組み込みの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#built-in-exclusions)に一覧表示されます。

このセクションでは、Windowsのクライアント バージョンに存在しないサーバー機能の組み込み除外の一覧を示します。

Tip

- この記事で説明する既定の場所は、サーバー上の場所とは異なる場合があります。
- Microsoft Defender ウイルス対策によって適用される組み込みの除外の一覧は、脅威の状況が変化すると更新されます。

#### Windows インターネット ネーム サービス (WINS) の除外

Windows インターネット ネーム サービス (WINS) サーバー機能がインストールされている場合は、次の除外が適用されます。

- `%systemroot%\System32\Wins\*\*.chk`
- `%systemroot%\System32\Wins\*\*.log`
- `%systemroot%\System32\Wins\*\*.mdb`
- `%systemroot%\System32\LogFiles\`
- `%systemroot%\SysWow64\LogFiles\`

#### ファイル レプリケーション サービス (FRS) の除外

次の FRS 除外が自動的に構成されます。

- **FRS 作業フォルダー内のFiles**: レジストリ キー `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NtFrs\Parameters\Working Directory`は場所を指定します。

    - `%windir%\Ntfrs\jet\sys\*\edb.chk`
    - `%windir%\Ntfrs\jet\*\Ntfrs.jdb`
    - `%windir%\Ntfrs\jet\log\*\*.log`
- **FRS データベース ログ ファイル**: レジストリ キー `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Ntfrs\Parameters\DB Log File Directory` 場所を指定します。

    - `%windir%\Ntfrs\*\Edb\*.log`
- **FRS ステージング フォルダー**: レジストリ キー `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NtFrs\Parameters\Replica Sets\GUID\Replica Set Stage` 場所を指定します。

    - `%systemroot%\Sysvol\*\Ntfrs_cmp*\`
- **FRS プレインストール フォルダー**: 非表示のプレインストール フォルダー `Replica_root\DO_NOT_REMOVE_NtFrs_PreInstall_Directory` は、このフォルダーを識別します。

    - `%systemroot%\SYSVOL\domain\DO_NOT_REMOVE_NtFrs_PreInstall_Directory\*\Ntfrs*\`
- **分散ファイル システム レプリケーション (DFSR) データベースと作業フォルダー**: レジストリ キー `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\DFSR\Parameters\Replication Groups\GUID\Replica Set Configuration File` は場所を指定します。

    - `%systemdrive%\System Volume Information\DFSR\$db_normal$`
    - `%systemdrive%\System Volume Information\DFSR\FileIDTable_*`
    - `%systemdrive%\System Volume Information\DFSR\SimilarityTable_*`
    - `%systemdrive%\System Volume Information\DFSR\*.XML`
    - `%systemdrive%\System Volume Information\DFSR\$db_dirty$`
    - `%systemdrive%\System Volume Information\DFSR\$db_clean$`
    - `%systemdrive%\System Volume Information\DFSR\$db_lostl$`
    - `%systemdrive%\System Volume Information\DFSR\Dfsr.db`
    - `%systemdrive%\System Volume Information\DFSR\*.frx`
    - `%systemdrive%\System Volume Information\DFSR\*.log`
    - `%systemdrive%\System Volume Information\DFSR\Fsr*.jrs`
    - `%systemdrive%\System Volume Information\DFSR\Tmp.edb`

    Note

    カスタムの場所については、「Windows Serverの自動除外を無効にする」セクションを参照してください。

#### 組み込みのオペレーティング システム ファイルのプロセス除外

- `%systemroot%\System32\dfsr.exe`
- `%systemroot%\System32\dfsrs.exe`

### サーバー ロールの自動除外

自動サーバー ロールの除外では、サーバーにインストールされているロールに基づいてパスとプロセスの除外が追加されます。

Windows Server 2016以降では、サーバー ロールの除外を定義する必要はありません。 ロールをインストールすると、Microsoft Defenderウイルス対策によって、インストール中に追加されたファイルを含め、ロールのファイルとプロセスが自動的に除外されます。

Windows Server 2012 R2 では、自動サーバー ロールの除外はサポートされていません。 これらのサーバーをエンドポイントのDefenderにオンボードする場合、オペレーティング システム ファイルの組み込みの除外のみが適用されます。 同等のカバレッジを得るには、ロールの除外を [カスタム除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure) として再作成してください。 詳細については、「[Windows サーバーを Microsoft Defender for Endpoint サービスにオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server)」を参照してください。

Note

- 自動除外は [、リアルタイム保護 (RTP)](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-protection-features-microsoft-defender-antivirus) にのみ適用されます。 その他のスキャン アクティビティ ( [ネットワーク検査](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection) や [動作監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor)など) は除外されません。 これらのスキャンの種類を除外するには、カスタム除外を使用します。
- [クイック スキャン、フル スキャン、またはカスタム スキャンでは、](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans#comparing-the-quick-scan-full-scan-and-custom-scan)自動除外は適用されません。 これらのスキャンからファイルを除外するには、カスタム除外を使用します。
- Microsoft Defenderウイルス対策では、展開イメージのサービスと管理 (DISM) ツールを使用して、コンピューターにインストールされている役割を決定します。
- この記事で説明する既定の場所は、サーバー上の場所とは異なる場合があります。
- Windows 機能またはサーバーロールとして含まれていないソフトウェアの除外を設定するには、ソフトウェアのドキュメントを参照してください。

#### Active Directory の除外

Active Directory Domain Services (AD DS) ロールをインストールすると、次の除外が自動的に構成されます。

- **NTDS データベース ファイル**: レジストリ キー `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NTDS\Parameters\DSA Database File`場所を指定します。
    - `%windir%\Ntds\ntds.dit`
    - `%windir%\Ntds\ntds.pat`
- **AD DS トランザクション ログ ファイル**: レジストリ キー `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NTDS\Parameters\Database Log Files Path`場所を指定します。
    - `%windir%\Ntds\EDB*.log`
    - `%windir%\Ntds\Res*.log`
    - `%windir%\Ntds\Edb*.jrs`
    - `%windir%\Ntds\Ntds*.pat`
    - `%windir%\Ntds\TEMP.edb`
- **NTDS 作業フォルダー**: レジストリ キー `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NTDS\Parameters\DSA Working Directory`場所を指定します。
    - `%windir%\Ntds\Temp.edb`
    - `%windir%\Ntds\Edb.chk`
- **AD DS および AD DS 関連のサポート ファイルのプロセス除外**:
    - `%systemroot%\System32\ntfrs.exe`
    - `%systemroot%\System32\lsass.exe`

#### DHCP サーバーの除外

DHCP サーバー ロールをインストールすると、次の除外が自動的に構成されます。

- `%systemroot%\System32\DHCP\*\*.mdb`
- `%systemroot%\System32\DHCP\*\*.pat`
- `%systemroot%\System32\DHCP\*\*.log`
- `%systemroot%\System32\DHCP\*\*.chk`
- `%systemroot%\System32\DHCP\*\*.edb`

次のレジストリ キーは、ファイルの場所を指定します。

- `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\DHCPServer\Parameters\DatabasePath`
- `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\DHCPServer\Parameters\DhcpLogFilePath`
- `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\DHCPServer\Parameters\BackupDatabasePath`

#### DNS サーバーの除外

DNS サーバーロールをインストールすると、次の除外が自動的に構成されます。

- **ファイルとフォルダー**:
    - `%systemroot%\System32\Dns\*\*.log`
    - `%systemroot%\System32\Dns\*\*.dns`
    - `%systemroot%\System32\Dns\*\*.scc`
    - `%systemroot%\System32\Dns\*\BOOT`
- **プロセス**:
    - `%systemroot%\System32\dns.exe`

#### ファイル サービスとストレージ サービスの除外

File and Storage Services ロールをインストールすると、次の除外が自動的に構成されます。

- `%SystemDrive%\ClusterStorage`
- `%clusterserviceaccount%\Local Settings\Temp`
- `%SystemDrive%\mscs`

Tip

上記のファイル サービスとストレージ サービスの除外には、クラスタリング ロールの除外は含まれません。

#### Hyper-V の除外

Hyper-V ロールをインストールすると、次の除外が自動的に構成されます。

- **Files**:
    - `*.avhd`
    - `*.avhdx`
    - `*.iso`
    - `*.rct`
    - `*.vhd`
    - `*.vhdx`
    - `*.vmcx`
    - `*.vmrs`
    - `*.vsv`
- **フォルダー**:
    - `%ProgramData%\Microsoft\Windows\Hyper-V`
    - `%ProgramFiles%\Hyper-V`
    - `%SystemDrive%\ProgramData\Microsoft\Windows\Hyper-V\Snapshots`
    - `%Public%\Documents\Hyper-V\Virtual Hard Disks`
- **プロセス**:
    - `%systemroot%\System32\Vmms.exe`
    - `%systemroot%\System32\Vmwp.exe`

#### プリント サーバーの除外

プリント サーバーロールをインストールすると、次の除外が自動的に構成されます。

- **ファイルの除外**:
    - `*.shd`
    - `*.spl`
- **フォルダーの除外**: レジストリ キー `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Print\Printers\DefaultSpoolDirectory`場所を指定します。
    - `%systemroot%\system32\spool\printers\*`
- **プロセスの除外**:
    - `spoolsv.exe`

#### SYSVOL フォルダーの除外

SYSVOL フォルダー内のファイルに対して、次の除外が自動的に構成されます。

- `%systemroot%\Sysvol\Domain\*.adm`
- `%systemroot%\Sysvol\Domain\*.admx`
- `%systemroot%\Sysvol\Domain\*.adml`
- `%systemroot%\Sysvol\Domain\Registry.pol`
- `%systemroot%\Sysvol\Domain\*.aas`
- `%systemroot%\Sysvol\Domain\*.inf`
- `%systemroot%\Sysvol\Domain\*Scripts.ini`
- `%systemroot%\Sysvol\Domain\*.ins`
- `%systemroot%\Sysvol\Domain\Oscfilter.ini`

##### Sysvol\Sysvol フォルダーまたは SYSVOL\_DFSR\Sysvol フォルダー内のファイルを手動で除外する

Note

`%SystemRoot%\SYSVOL` (DFSR 関連のパスを含む) の下にあるファイルとフォルダーを手動で除外するこのガイダンスは、次のシナリオでのみ関連します。

- 自動除外を明示的に無効にしました。
- パフォーマンスまたは安定性の問題のトラブルシューティングを行っており、ウイルス対策の相互作用を一時的に検証する必要があります。

`Sysvol\Sysvol` または `SYSVOL_DFSR\Sysvol` フォルダーとすべてのサブフォルダーは、レプリカ セット ルートのファイル システムの再解析ターゲットです。 既定では、これらのフォルダーは次の場所を使用します。

- `%systemroot%\Sysvol\Domain`
- `%systemroot%\Sysvol_DFSR\Domain`

NETLOGON 共有は、現在アクティブな `SYSVOL` の場所を参照します。 レジストリ キー `HKEY_LOCAL_MACHINE\SYSTEM\ControlSet001\Services\Netlogon\Parameters` の SysVol 値は、場所を識別します。 この場所とすべてのサブフォルダーで、次のファイルを除外します。

- `*.adm`
- `*.admx`
- `*.adml`
- `Registry.pol`
- `Registry.tmp`
- `*.aas`
- `*.inf`
- `Scripts.ini`
- `*.ins`
- `Oscfilter.ini`

これらの除外を追加する手順については、「[Microsoft Defender ウイルス対策のカスタム除外を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)」を参照してください。

除外が追加された後に構成されていることを確認するには、管理者特権の PowerShell セッション ([ **管理者として**実行] を選択して開いた PowerShell ウィンドウ) で次のコマンドを実行します。

```powershell
$p = Get-MpPreference; 'ExclusionExtension','ExclusionPath','ExclusionProcess' | ForEach-Object { $t = $_; $p.$t | ForEach-Object {[pscustomobject]@{Type=$t; Value=$_}} } | Format-Table -AutoSize
```

このコマンドでは [、Get-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mppreference) コマンドレットを使用して、拡張機能、パス、およびプロセスの種類別に構成された除外を表示します。

#### Web サーバーの除外

Web サーバー ロールをインストールすると、次の除外が自動的に構成されます。

- **フォルダーの除外**:
    - `%SystemRoot%\IIS Temporary Compressed Files`
    - `%SystemDrive%\inetpub\temp\IIS Temporary Compressed Files`
    - `%SystemDrive%\inetpub\temp\ASP Compiled Templates`
    - `%systemDrive%\inetpub\logs`
    - `%systemDrive%\inetpub\wwwroot`
- **プロセスの除外**:
    - `%SystemRoot%\system32\inetsrv\w3wp.exe`
    - `%SystemRoot%\SysWOW64\inetsrv\w3wp.exe`
    - `%SystemDrive%\PHP5433\php-cgi.exe`

#### Windows Server Update Services の除外項目

Windows Server Update Services (WSUS) ロールをインストールすると、次の除外が自動的に構成されます。

- `%systemroot%\WSUS\WSUSContent`
- `%systemroot%\WSUS\UpdateServicesDBFiles`
- `%systemroot%\SoftwareDistribution\Datastore`
- `%systemroot%\SoftwareDistribution\Download`

レジストリ キー `HKEY_LOCAL_MACHINE\Software\Microsoft\Update Services\Server\Setup` は、場所を指定します。

### Windows Serverで自動除外を無効にする

Windows Server 2016 以降および HCI OS バージョン 23H2 以降Azure Stack自動除外では、ロールまたは機能の既定のパスのみが使用されます。

既定のパスが環境と一致しない場合は、自動除外を無効にする必要がある場合があります。 たとえば、NTDS フォルダーと SYSVOL フォルダーをカスタム ドライブまたはカスタム パスに移動した場合、自動除外はそれらをカバーしなくなります。 このような場合は、自動除外を無効にし、[ 自動サーバー ロールの除外 ] セクションを確認してロールに必要な除外を特定し、同等の [カスタム除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)を追加します。

Warning

Windows Server 2016 以降および HCI OS バージョン 23H2 以降Azure Stackで自動除外を無効にすると、パフォーマンスが低下したり、データが破損したりする可能性があります。

次のサブセクションでは、自動除外を無効にする方法について説明します。

#### グループ ポリシーで自動除外を無効にする

グループ ポリシーを使用して自動除外リストを無効にするには、次の手順に従います。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループ ポリシー管理エディター**で、**コンピューターの構成**&gt;**管理者テンプレート**&gt;Windows**コンポーネント**&gt;&gt; に移動します。

    Note

    Windows 10 バージョン 2004（2020 年 5 月）より前のグループ ポリシー パスでは、*Windows* Defender Antivirus ではなく、*Microsoft* Defender Antivirus が使用される場合があります。 どちらの名前も同じポリシーの保存場所を指します。
5. **除外**の詳細ウィンドウで、[**自動除外をオフにする**] 設定を開きます。 設定を開くには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。
6. 開いた設定ウィンドウで、[ **有効]** を選択し、[ **OK]** を選択します。

Tip

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 次の同じパスに移動します: **コンピューターの構成**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**&gt;**除外**。

#### PowerShell で自動除外を無効にする

PowerShell を使用して自動除外を無効にするには、管理者特権の PowerShell セッション ([ **管理者として**実行] を選択して開いた PowerShell ウィンドウ) で次のコマンドを実行します。

```powershell
Set-MpPreference -DisableAutoExclusions $true
```

詳細については、以下の記事を参照してください。

- [PowerShell コマンドレットを使用して、ウイルス対策Microsoft Defender構成して実行します](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus)。
- [Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference)。

#### WMI で自動除外を無効にする

Windows Management Instrumentation (WMI) を使用して、MSFT\_MpPreference クラスの **Set** メソッドを呼び出して プロパティを構成することで、自動除外を無効にします。

詳細と許可されるパラメーターについては、[WMIv2 API のWindows Defenderに関するページを](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/windows-defender-wmiv2-apis-portal)参照してください。

### Exchange サーバー上の Microsoft Defender Antivirus の除外項目

Microsoft Exchange Server 2016 以降では、マルウェア対策スキャン インターフェイス (AMSI) との統合がサポートされています。 詳細については、「[Exchange Server AMSI 統合](https://learn.microsoft.com/ja-jp/exchange/antispam-and-antimalware/amsi-integration-with-exchange)」を参照してください。

多くの組織では、パフォーマンス上の理由からExchange Server フォルダーをウイルス対策スキャンから除外しています。 Microsoft では、Exchange サーバー Microsoft Defenderウイルス対策の除外を監査し、パフォーマンスに影響を与えずに除外を削除できるかどうかを評価することをお勧めします。 除外を追加、変更、または削除するには、「[Microsoft Defender ウイルス対策のカスタム除外を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)」を参照してください。

Exchange Serverで現在構成されている[拡張機能の除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-extension-exclusions)、[ファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-and-folder-exclusions)、[プロセスの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#process-exclusions)を一覧表示するには、管理者特権の PowerShell セッション ([**管理者として実行**] を選択して開いた PowerShell ウィンドウ) で次のコマンドを実行します。

```powershell
$p = Get-MpPreference; 'ExclusionExtension','ExclusionPath','ExclusionProcess' | ForEach-Object { $t = $_; $p.$t | ForEach-Object {[pscustomobject]@{Type=$t; Value=$_}} } | Format-Table -AutoSize
```

カスタム除外は、すべてのスキャンの種類で適用されます。 自動除外はリアルタイム保護にのみ適用され、クイック スキャン、フル スキャン、カスタム スキャン中は無視されるため、クイック スキャンでは自動除外の対象となるExchangeディレクトリがスキャンされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-pilot-ring-deployment-group-policy-wsus"} -->
## グループ ポリシーとWindows Server Update Servicesを使用したパイロット リングのデプロイ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-pilot-ring-deployment-group-policy-wsus
- Summary: Microsoft Defenderウイルス対策は、高度な永続的な脅威から防御するのに役立つエンタープライズ エンドポイント セキュリティ プラットフォームです。 この記事では、リング展開方法を使用して、グループ ポリシーとWindows Server Update Services (WSUS) を使用してMicrosoft Defenderウイルス対策パイロット クライアントを更新する方法について説明します。

EndPoint 向け Microsoft Defender は、エンタープライズネットワークによる高度な脅威の防止、検出、調査、および応答を支援するために設計されたエンタープライズエンドポイントセキュリティプラットフォームです。

ヒント

Microsoft Defender for Endpoint は、Defender for Endpoint プラン 1 とプラン 2 の 2 つのプランで利用できます。 プラン 2 で新しい Microsoft Defender 脆弱性の管理アドオンが利用可能になりました。

### 前提条件

#### サポートされるオペレーティング システム

- Windows
- Windows Server

#### リソース

次のリソースは、Windows Server Update Services (WSUS) の使用と管理に関する情報を提供します。

- [WSUS を使用して Windows Defender 定義の更新プログラムを展開する - Configuration Manager](https://learn.microsoft.com/ja-jp/troubleshoot/mem/configmgr/update-management/deploy-definition-updates-using-wsus)
- [Windows Server Update Services ヘルプ](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.11/dn343567%28v=ws.11%29?redirectedfrom=MSDN)

### パイロット環境の設定

このセクションでは、グループ ポリシーとWindows Server Update Services (WSUS) を使用してパイロット (UAT/Test/QA) 環境を設定する方法について説明します。

[Image: WSUS 環境でのグループ ポリシーのリング展開スケジュールの例を示すスクリーンショット。]

注:

セキュリティ インテリジェンス更新プログラム (SIU) は、定義更新プログラムと同じ署名更新プログラムと同じです。

約 10 から 500\* Windows および/または Windows Server システムでは、すべてのシステムの総数に応じて異なります。

注:

Citrix 環境がある場合は、少なくとも 1 つの Citrix VM (非永続的) または (永続的) を含めます。

1. **Windows Server Update Services構成ウィザード**を起動します。
2. [ **作業を開始する前** に] ページで、予備の情報を確認し、構成または資格情報に関する事項に参加し、[ **次へ**] を選択します。
3. **Microsoft Update Improvement Program** ページで、プログラムに参加する場合は、[**はい、Microsoft Update Improvement Program に参加します**] を選択します。 [**次へ**] を選択します。
4. [ **アップストリーム サーバーの選択]** ページで、[ **Microsoft Update から同期** ] を選択し、[ **次へ**] を選択します。
5. [ **プロキシ サーバーの指定]** ページで、[ **次へ**] を選択します。
6. [ **言語の選択]** ページで、[ **これらの言語でのみ更新プログラムをダウンロード**する] を選択します。 ダウンロードする更新プログラムの言語を選択し、[**次へ**] を選択します。
7. [**製品の選択**] ページで、[**Forefront**] まで下にスクロールし、[**Forefront クライアント セキュリティ**] を選択し**、[次**の図に示すSystem Center Endpoint Protectionします。

    [Image: WSUS 構成ウィザードの [製品の選択] ページの画面キャプチャを示すスクリーンショット。]

    [**製品の選択**] ページで、**Windows** まで下にスクロールし、[**ウイルス対策のMicrosoft Defender**] を選択します。
8. [**次へ**] を選択します。 [**分類の選択**] ページで、[**重要なUpdates**]、[**定義Updates**]、[**セキュリティ Updates**] の順に選択し、[**次へ**] を選択します。
9. [ **同期スケジュールの構成]** ページで、次の操作を行います。

    | インチ： | 変更： |
    | --- | --- |
    | **自動的に同期する** | select (有効) |
    | **最初の同期** | 時刻を*午前 5:00:00 に*設定する |
    | **1 日あたりの同期数** | *1* に設定する |
10. [**次へ**] を選択します。 [完了] ページ **で** 、[ **次へ**] を選択します。
11. [ **次の** 内容] ページで、[完了] を選択 **します**。

    Windows Server Update Services構成ウィザードが完了しました。
12. **Update Services** スナップイン コンソールを開き、**YR2K19** に移動します。 コンソールを次の図に示します。

    [Image: YR2K19 が表示された Update Services スナップイン コンソールの画面キャプチャを示すスクリーンショット。]
13. 同期が完了すると、過去 30 日間に追加された製品と分類の数を確認できます。 [ **最後の同期** 結果] の状態が *[成功]* であることを確認します。 **"WSUS サーバーは現在、更新プログラムを受信するためにコンピューターが登録されていないことを示す**" という警告が表示される場合があります。 この警告は、デプロイ構成プロセスのこの時点では正常です。

##### 更新プログラムの詳細を表示する

1. **Update Services** コンソールのナビゲーション ツリーで、&gt;**Update Services**&gt;**YR2K19**&gt;&gt;に移動します。
2. [ **アクション]** 列で、[ **検索**] を選択します。 **検索** が開きます。 [**テキスト] に***「defender*」と入力し、*Enter キー*を押します。 [ **タイトルの更新]** の下の結果フィールドには、タイトルに **Defender** という単語を含む更新プログラムが一覧表示されます。 たとえば、*プラットフォーム*、*エンジン*、*インテリジェンス*の *Windows Defender* および *Microsoft Defender ウイルス対策*の更新プログラムなどです。 結果の例を次の図に示します。

    「[Updatesの表示と管理」を](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-server-update-services/manage/viewing-and-managing-updates)参照してください。

    [Image: Update Services for Microsoft Defender ウイルス対策の画面キャプチャを示すスクリーンショット。]
3. [ **検索** ] ダイアログの [ **タイトルの更新**] で、表示されている KB 項目のいずれかをダブルクリックします。 次の 2 つのいずれかが発生します。

    - **Microsoft Report Viewer 2012 再頒布可能パッケージ**がインストールされていない場合は、次のエラー メッセージが表示されます。

        [Image: Microsoft Report Viewer 2012 再頒布可能パッケージがインストールされていないことを示すエラー メッセージの画面キャプチャを示すスクリーンショット。]

        エラー メッセージのリンクに従って、Microsoft Report Viewer 2012 再頒布可能パッケージをインストールしてから、この手順の次の番号付き手順に進みます。
    - **Microsoft Report Viewer 2012 再頒布可能パッケージ**がインストールされている場合、**YR2k19 の更新レポート**が開き、以前に選択した KB に関連する情報がレポートに表示されます。 レポートの例を次の図に示します。

        [Image: Yr2k19 の更新レポートで報告された KB 更新プログラムの詳細を示すスクリーン キャプチャを示すスクリーンショット。]

    さまざまなMicrosoft Defenderウイルス対策更新プログラム チャネルの詳細については、「Microsoft Defender[更新プログラムの段階的なロールアウト プロセスを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout)」を参照してください。

##### 現在のチャネル (Broad) のプラットフォーム更新プログラムのバージョンを確認するには

1. [Microsoft Update カタログ](https://www.catalog.update.microsoft.com/Search.aspx?q=KB4052623)に移動します。 (*このリンクは、KB4052623にフィルター処理された検索を自動的に読み込みます*)
2. 名前で KB を検索します。 たとえば、検索ボックスに「 *KB4052623*」と入力し、[ **検索**] を選択します。

    たとえば、2023 年 4 月 11 日の最新の運用環境バージョンは **4.18.2302.7** で、 **23** == *2023*、 **02** == *February*、 **.7** は *マイナー リビジョン*です。

    [Image: Microsoft Update Catalog のKB4052623検索の結果のスクリーン キャプチャを示すスクリーンショット。]

##### 更新プログラムが同期されているかどうかを判断するには

1. **Update Services** コンソールで、[&gt;&gt;Updates**&gt;**&gt;に移動します。
2. [ **承認**] で、[ **拒否を除く任意**] を選択し、[更新] を選択 **します**。

    **[すべてのUpdates**] ビューには、"プラットフォーム Updates" と "セキュリティ インテリジェンス Updates" (署名/定義とも呼ばれます) が一覧表示されます。 たとえば、プラットフォームの更新プログラムKB4052623。 プラットフォーム更新プログラムKB4052623次の図に示します。

    [Image: Microsoft Update Catalog 検索によるプラットフォーム更新プログラムの結果のスクリーン キャプチャKB4052623示すスクリーンショット。]
3. 同期 **状態KB4052623** 表示するには、バージョン **4.18.2302.7** を選択します。

    注:

    "セキュリティ インテリジェンス Updates" については、[付録 A](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment-group-policy-wsus-appendices) を参照してください。「エンジン Updates」については、「[付録 B](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment-group-policy-wsus-appendices)」を参照してください。"プラットフォーム Updates" については、[付録 C](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment-group-policy-wsus-appendices) を参照してください。

##### WSUS で更新プログラムを承認して展開する

1. **Update Services** コンソールで、**Update Services**&gt;**YR2K19**&gt;**Computers**&gt;**Options** に移動します。 [ **オプション]** ウィンドウが開きます。
2. [ **自動承認] を** 選択して、 **自動承認** 構成ウィザードを起動します。
3. [ **自動承認] ページの** [ **更新ルール** ] タブで、[ **OK] を選択します**。
4. [ **ルールの追加]** ページの **[手順 1**] で、[ **更新プログラムが特定の分類にある場合** ] と [更新 **プログラムが特定の製品にある場合**] を選択します。
5. [ **製品の選択]** で、[ **Forefront**] までスクロールし、[ **Forefront クライアント セキュリティ**] を選択します。 **[Windows**] までスクロールし、[**ウイルス対策のMicrosoft Defender**] を選択し、[**OK] を選択します**。 ワークフローから [ **ルールの追加]** ページに戻ります。
6. [ **規則の追加** ] ページの **[手順 1: プロパティの選択]** で、次の項目が選択されていることを確認します。

    - **更新プログラムが特定の分類に含まれる場合**
    - **更新プログラムが特定の製品に含まれる場合**
    - **承認の期限を設定する**

    **手順 2: プロパティを編集します。**

    - [**更新プログラムがインストールされている場合は**、**Forefront Client Security、System Center Endpoint Protection、Microsoft Defender ウイルス対策**] が一覧表示されていることを確認します。
    - [ **期限の設定**] で、[ **午前 5 時 00 分の承認と同じ日**] を選択します。

    **[手順 3: 名前を指定する] で**、ルールの名前を入力します。 たとえば、「*ウイルス対策の更新プログラムMicrosoft Defender*」と入力します。 これらの設定を次の図に示します。

    [Image: ルールの名前の例のスクリーン キャプチャを示すスクリーンショット。]
7. [**OK**] を選択します。 ワークフローが [ **ルールの更新]** ページに戻ります。 新しいルールを選択します。たとえば、[**ウイルス対策の更新プログラムMicrosoft Defender**選択します。
8. [ **ルールのプロパティ] で**、情報が正しいことを確認し、[ **OK] を選択します**。

##### セキュリティ インテリジェンス更新プログラムをダウンロードするためのソースの順序を定義する

1. グループ ポリシー管理コンピューターで、**グループ ポリシー管理コンソール**を開き、構成する*グループ ポリシー オブジェクト*を右クリックし、[編集] を選択**します**。
2. **グループ ポリシー管理エディター**で、[**コンピューターの構成**] に移動し、[**ポリシー**] を選択し、[**管理用テンプレート**] を選択します。
3. ツリーを **Windows コンポーネント**&gt;**Windows Defender**&gt;**Signature 更新プログラム**に展開します。

    - **[セキュリティ インテリジェンス更新プログラムをダウンロードするためのソースの順序を定義する]** 設定をダブルクリックし、オプションを **[有効]** に設定します。
    - **[オプション]** に*「InternalDefinitionUpdateServer*」と入力し、[**OK] を選択します**。 構成済みの **[セキュリティ インテリジェンス更新プログラムをダウンロードするためのソースの順序を定義する** ] ページを次の図に示します。

    [Image: セキュリティ インテリジェンス更新プログラムをダウンロードするためのソースの順序を定義する方法のスクリーン キャプチャを示すスクリーンショット。]

詳細については、「[Microsoft Defenderウイルス対策が更新プログラムを受信する方法と場所を管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-production-ring-deployment-group-policy-wsus"} -->
## グループ ポリシーとWindows Server Update Servicesを使用した運用リングのデプロイ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-production-ring-deployment-group-policy-wsus
- Summary: Microsoft Defenderウイルス対策は、高度な永続的な脅威から防御するのに役立つエンタープライズ エンドポイント セキュリティ プラットフォームです。 この記事では、リング展開方法を使用して、グループ ポリシーとWindows Server Update Services (WSUS) を使用して Microsoft Defender ウイルス対策運用クライアントを更新する方法について説明します。

EndPoint 向け Microsoft Defender は、エンタープライズネットワークによる高度な脅威の防止、検出、調査、および応答を支援するために設計されたエンタープライズエンドポイントセキュリティプラットフォームです。

ヒント

Microsoft Defender for Endpoint は、Defender for Endpoint プラン 1 とプラン 2 の 2 つのプランで利用できます。 プラン 2 で新しい Microsoft Defender 脆弱性の管理アドオンが利用可能になりました。

### 前提条件

#### サポートされるオペレーティング システム

- Windows
- Windows Server

### 開始する前に

この記事では、Windows Server Update Services (WSUS) の経験がある場合や、WSUS が既にインストールされていることを前提としています。 WSUS にまだ慣れていない場合は、次の記事を参照して、重要な構成の詳細を確認してください。

- [WSUS の構成](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-server-update-services/deploy/2-configure-wsus) - 適用対象: Windows Server 2012以降、およびスタック HCI OS バージョン 23H2 以降Azure。
- [Analytics Platform System でWindows Server Update Services (WSUS) を構成する][/sql/analytics-platform-system/configure-windows-server-update-services-wsus.md] - Analytics Platform System

### 運用環境の設定

このセクションでは、グループ ポリシーとWindows Server Update Services (WSUS) を使用して運用環境を設定する方法について説明します。

[Image: WSUS 環境でのグループ ポリシーのリング展開スケジュールの例を示すスクリーンショット。]

注:

セキュリティ インテリジェンス更新プログラム (SIU) は、定義更新プログラムと同じ署名更新プログラムと同じです。

1. **サーバー マネージャー**の左側のウィンドウで、**ダッシュボード**&gt;**Tools**&gt;**Windows Server Update Services**を選択します。

    注:

    [ **WSUS インストールの完了** ] ダイアログ ボックスが表示されたら、[ **実行**] を選択します。 [ **WSUS インストールの完了** ] ダイアログ ボックスで、 **インストールが正常に完了したら [閉じる**] を選択します。
2. **WSUS 構成ウィザード**が開きます。 [ **開始する前** に] ページで情報を確認し、[ **次へ**] を選択します。
3. **「Microsoft Update Improvement Program に参加する**」ページの手順をお読みください。 プログラムに参加する場合は既定の選択のままにするか、そうでない場合はチェック ボックスをオフにします。 [**次へ**] を選択します。
4. [**アップストリーム サーバーの選択]** ページで、**別のWindows Server Update Services サーバーから [同期**] を選択します。

    - [ **サーバー名] に**、サーバー名を入力します。 たとえば、「 *YR2K19*」と入力します。
    - [ **ポート番号** ] に、このサーバーがアップストリーム サーバーと通信するポートを入力します。 たとえば、「 *8530*」と入力します。

    これを次の図に示します。

    [Image: Update Services スナップイン コンソールの [アップストリーム サーバーの選択] ページの画面キャプチャを示すスクリーンショット。]
5. [**次へ**] を選択します。

    レプリカ サーバーのような自律ダウンストリーム サーバーでは、別の WSUS サーバーもマスター リポジトリとして使用されますが、マスターの承認とは異なる更新プログラムの個々の承認を許可します。 自律サーバー:

    - コンピューター グループの作成を柔軟に行うことができます
    - マスターと同じActive Directory フォレストにする必要はありません
6. (構成に応じて省略可能)[ **プロキシ サーバーの指定]** ページで、[ **同期時にプロキシ サーバーを使用する** ] チェック ボックスをオンにします。 次に、対応するボックスにプロキシ サーバー名とポート番号 (既定ではポート 80) を入力します。

    重要

    WSUS でインターネットにアクセスするためにプロキシ サーバーが必要であることを確認した場合は、この手順を完了する必要があります。

    - 特定のユーザー資格情報を使用してプロキシ サーバーに接続する場合は、[ **ユーザー資格情報を使用してプロキシ サーバーに接続する** ] チェック ボックスをオンにします。 次に、対応するボックスにユーザーのユーザー名、ドメイン、パスワードを入力します。
    - プロキシ サーバーに接続しているユーザーに対して基本認証を有効にする場合は、[ **基本認証を許可する (パスワードがクリアテキストで送信されます)]** チェック ボックスをオンにします。

    [**次へ**] を選択します。
7. [ **アップストリーム サーバーへの接続** ] ページで、[ **接続の開始**] を選択します。 WSUS がサーバーに接続したら、[ **次へ**] を選択します。
8. [ **言語の選択]** ページでは、WSUS が更新プログラムを受け取る言語 ( **すべての言語** または **言語のサブセット**) を選択できます。 言語のサブセットを選択するとディスク領域が節約されますが、すべてのクライアントがこの WSUS サーバーで必要なすべての言語を選択することが重要です。

    特定の言語のみの更新プログラムを取得する場合は、[ **これらの言語でのみ更新プログラムをダウンロード**する] を選択し、更新する言語を選択します。 それ以外の場合は、既定の選択のままにします。

    警告

    [ **これらの言語でのみ更新プログラムをダウンロード**する] オプションを選択し、サーバーにダウンストリーム WSUS サーバーが接続されている場合、このオプションを選択すると、ダウンストリーム サーバーも選択した言語のみを使用するように強制されます。

    デプロイの言語オプションを選択したら、[ **次へ**] を選択します。
9. [ **同期スケジュールの設定]** ページが開きます。 ( **[製品の選択]** ページと **[分類の選択]** ページは淡色表示され、構成できません)。

    - [ **自動的に同期する**] を選択すると、WSUS サーバーは設定された間隔で同期されます。
    - [ **最初の同期]** で、最初の同期の時刻を指定します。 たとえば、 *午後 5:00:00 を選択します。*
    - [ **1 日あたりの同期数]** で、同期を実行する回数を指定します。 たとえば、[ *1*] を選択し、[ **次へ**] を選択します。
10. [完了] ページ **で** 、[ **次へ**] を選択します。
11. [ **次の内容** ] ページで、[ **次へ** ] を選択して完了します。

##### セキュリティ インテリジェンス更新プログラムをダウンロードするためのソースの順序を定義する

1. グループ ポリシー管理コンピューターで、**グループ ポリシー管理コンソール**を開き、構成する*グループ ポリシー オブジェクト*を右クリックし、[編集] を選択**します**。
2. **グループ ポリシー管理エディター**で、[**コンピューターの構成**] に移動し、[**ポリシー**] を選択し、[**管理用テンプレート**] を選択します。
3. ツリーを **Windows コンポーネント**&gt;**Windows Defender**&gt;**Signature 更新プログラム**に展開します。

    - **[セキュリティ インテリジェンス更新プログラムをダウンロードするためのソースの順序を定義する]** 設定をダブルクリックし、オプションを **[有効]** に設定します。
    - **[オプション]** に*「InternalDefinitionUpdateServer*」と入力し、[**OK] を選択します**。 構成済みの **[セキュリティ インテリジェンス更新プログラムをダウンロードするためのソースの順序を定義する** ] ページを次の図に示します。

        [Image: Microsoft Update Catalog のKB4052623検索の結果のスクリーン キャプチャを示すスクリーンショット。]
4. [ **セキュリティ インテリジェンス更新プログラムをダウンロードするためのソースの順序を定義する**] で、[有効] を選択 **します**。 **[オプション]** で、セキュリティ インテリジェンス更新プログラムをダウンロードするためのソースの順序を入力します。 たとえば、「 *InternalDefinitionUpdateServer*」と入力します。

### 問題が発生した場合

デプロイで問題が発生した場合は、Microsoft Defenderウイルス対策ポリシーを作成または追加します。

1. [グループ ポリシー管理コンソール](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/dn265969%28v=ws.11%29) (GPMC、GPMC.msc) で、次の設定を使用して、Microsoft Defender ウイルス対策ポリシーを作成または追加します。

    **[コンピューターの構成**&gt;**Policies**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt; (管理者が定義した) &gt; に移動します。 たとえば、 *MDAV\_Settings\_Production*して右クリックし、[編集] を選択 **します**。 **MDAV\_Settings\_Production**の**編集**を次の図に示します。

    [Image: 管理者が定義した [ウイルス対策ポリシーの編集] オプションの画面キャプチャMicrosoft Defender示すスクリーンショット。]
2. [ **セキュリティ インテリジェンスの更新プログラムをダウンロードするためのソースの順序を定義する] を選択**します。
3. [有効] という名前のラジオ ボタンを **選択します**。
4. [ **オプション] で**、エントリを *FileShares* に変更し、[ **適用**] を選択し、[ **OK] を選択します**。 この変更を次の図に示します。

    [Image: [セキュリティ インテリジェンスの更新プログラムをダウンロードするためのソースの順序を定義する] ページの画面キャプチャを示すスクリーンショット。]
5. [ **セキュリティ インテリジェンスの更新プログラムをダウンロードするためのソースの順序を定義する] を選択**します。
6. [ **無効**] という名前のラジオ ボタンを選択し、[ **適用**] を選択し、[ **OK] を選択します**。 無効なオプションを次の図に示します。

    [Image: セキュリティ インテリジェンス更新プログラムが無効になっている [セキュリティ インテリジェンスの更新プログラムをダウンロードするためのソースの順序を定義する] ページの画面キャプチャを示すスクリーンショット。]
7. 変更は、グループ ポリシー更新時にアクティブになります。 グループ ポリシーを更新するには、次の 2 つの方法があります。

    - コマンド ラインから、グループ ポリシー update コマンドを実行します。 たとえば、 `gpupdate / force`を実行します。 詳細については、「[gpupdate](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/gpupdate)」を参照してください。
    - グループ ポリシーが自動的に更新されるまで待ちます。 グループ ポリシーは 90 分ごとに更新 +/- 30 分ごとに更新されます。

    複数のフォレスト/ドメインがある場合は、強制的にレプリケーションするか、10 分から 15 分待ちます。 次に、グループ ポリシー管理コンソールから グループ ポリシー Update を強制します。

    - マシン (デスクトップなど) を含む組織単位 (OU) を右クリックし、[**更新] グループ ポリシー**選択します。 この UI コマンドは、その OU 内のすべてのコンピューターで gpupdate.exe /force を実行するのと同じです。 グループ ポリシーを強制的に更新する機能を次の図に示します。

        [Image: 強制更新を開始するグループ ポリシー管理コンソールの画面キャプチャを示すスクリーンショット。]
8. 問題が解決したら、 **署名更新フォールバック順序** を元の設定に戻します。 `InternalDefinitionUpdateServer|MicrosoftUpdateServer|MMPC|FileShare`。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-ring-deployment"} -->
## Microsoft Defenderウイルス対策リング展開ガイドの概要 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment
- Summary: Microsoft Defenderウイルス対策は、高度な永続的な脅威から防御するのに役立つエンタープライズ エンドポイント セキュリティ プラットフォームです。 この記事では、リング展開方法を使用してMicrosoft Defenderウイルス対策クライアントを更新する方法の概要について説明します。

EndPoint 向け Microsoft Defender は、エンタープライズネットワークによる高度な脅威の防止、検出、調査、および応答を支援するために設計されたエンタープライズエンドポイントセキュリティプラットフォームです。

ヒント

Microsoft Defender for Endpoint は、Defender for Endpoint プラン 1 とプラン 2 の 2 つのプランで利用できます。 プラン 2 で新しい Microsoft Defender 脆弱性の管理アドオンが利用可能になりました。

Microsoft Defender for Endpointのデプロイは、リングベースのデプロイ アプローチを使用して行い、段階的なロールアウト プロセスを使用して更新できます。

### 前提条件

#### サポートされるオペレーティング システム

- Windows
- Windows Server

### リングデプロイの概要

重要な保護機能を提供し、攻撃を防ぐために、クライアント コンポーネントを最新の状態にすることが重要です。 機能は、いくつかのコンポーネントを通じて提供されます。

- [エンドポイント検出 & 応答](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response)
- [クラウドで提供される](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)保護を使用した[次世代](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)の保護
- [攻撃面の縮小](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview)

Updatesは、段階的なリリース プロセスを使用して毎月リリースされます。 このプロセスは、発生した固有の環境で問題のある結果を特定し、大規模なロールアウトの前に迅速に対処するために、早期障害検出を有効にするのに役立ちます。

注:

毎日のセキュリティ インテリジェンス更新プログラムを制御する方法の詳細については、「[Microsoft Defenderウイルス対策保護の更新プログラムをスケジュール](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-update-schedule-microsoft-defender-antivirus)する」を参照してください。 Updates、クラウド配信の保護がエンドポイントで使用できない場合でも、次世代の保護が新しい脅威から防御できることを確認します。

この記事では、段階的なロールアウト プロセスのためにリングにMicrosoft Defenderウイルス対策を展開する方法の概要について説明します。

### 管理ツール

毎日または毎月の更新プログラムに対して独自のカスタム 段階的ロールアウト プロセスを作成するには、ツールを使用する次の方法を使用できます。

- **Microsoft Intuneと Microsoft Update** microsoft-intune-and-microsoft-update - インターネットへの直接アクセスが必要です。 Microsoft Update (MU)、旧称 Windows Update (WU)
- **System Center Configuration Manager と Windows Server Update Services** - System Center Configuration Manager (SCCM) ソフトウェア更新ポイント (SUP) = SCCM +Windows Server Update Services (WSUS)
- **グループ ポリシーと Microsoft Update** - インターネットに直接アクセスする必要があります
- **グループ ポリシーとネットワーク共有** - UNC パス、SMB、CIFS など
- **グループ ポリシーと WSUS**

これらのツールの使用方法の詳細については、「[Microsoft Defender更新プログラムのカスタム 段階的ロールアウト プロセスを作成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-updates)」を参照してください。

セキュリティよりも可用性を優先するお客様は、クロール、ウォーク、実行のアプローチを取る必要があります。

### 展開シナリオ

- [Intuneと Microsoft Update を使用したリング展開](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment-intune-microsoft-update)
- [System Center Configuration Manager と Windows Server Update Services (WSUS) を使用したリング展開](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment-sscm-wsus)
- [グループ ポリシーと Microsoft Update を使用したリング展開](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment-group-policy-microsoft-update)
- [グループ ポリシーとネットワーク共有を使用したリングデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment-group-policy-network-share)
- グループ ポリシーとWindows Server Update Servicesを使用したリングデプロイ
    - [グループ ポリシーとWindows Server Update Servicesを使用したパイロット リングのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-pilot-ring-deployment-group-policy-wsus)
    - [グループ ポリシーとWindows Server Update Servicesを使用した運用リングのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-production-ring-deployment-group-policy-wsus)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-ring-deployment-group-policy-microsoft-update"} -->
## グループ ポリシーと Microsoft Update (MU) を使用した運用リングの展開 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment-group-policy-microsoft-update
- Summary: Microsoft Defenderウイルス対策は、高度な永続的な脅威から防御するのに役立つエンタープライズ エンドポイント セキュリティ プラットフォームです。 この記事では、リング展開方法を使用して、グループ ポリシーと Microsoft Update (MU) を使用して Microsoft Defender ウイルス対策クライアントを更新する方法について説明します。

EndPoint 向け Microsoft Defender は、エンタープライズネットワークによる高度な脅威の防止、検出、調査、および応答を支援するために設計されたエンタープライズエンドポイントセキュリティプラットフォームです。

ヒント

Microsoft Defender for Endpoint は、Defender for Endpoint プラン 1 とプラン 2 の 2 つのプランで利用できます。 プラン 2 で新しい Microsoft Defender 脆弱性の管理アドオンが利用可能になりました。

### 前提条件

*Readme* の[読み取り](https://github.com/microsoft/defender-updatecontrols/blob/main/README.md)記事を確認するhttps://github.com/microsoft/defender-updatecontrols/blob/main/README.md

最新の Windows Defender .admx と .adml をダウンロードする

- [WindowsDefender.admx](https://github.com/microsoft/defender-updatecontrols/blob/main/WindowsDefender.admx)
- [WindowsDefender.adml](https://github.com/microsoft/defender-updatecontrols/blob/main/WindowsDefender.adml)

ドメイン コントローラー [中央ストア](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/group-policy/create-and-manage-central-store#the-central-store)に最新の .admx と .adml をコピーします。

#### サポートされるオペレーティング システム

- Windows
- Windows Server

### パイロット (UAT/テスト/QA) 環境の設定

このセクションでは、パイロット UAT/テスト/QA 環境を設定するプロセスについて説明します。

[Image: グループ ポリシー および Microsoft Updates 環境でのMicrosoft Defenderウイルス対策リングの展開のスケジュールの例を示すスクリーンショット。]

注:

セキュリティ インテリジェンス更新プログラム (SIU) は、定義更新プログラムと同じ署名更新プログラムと同じです。

約 10 から 500 個の Windows および/または Windows Server システムで、すべてのシステムの合計数に応じて、次のタスクを実行します。

注:

Citrix 環境がある場合は、少なくとも 1 つの Citrix VM (非永続的) または (永続的) を含めます。

[グループ ポリシー管理コンソール](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/dn265969%28v=ws.11%29) (GPMC、GPMC.msc) で、Microsoft Defender ウイルス対策ポリシーを作成または追加します。

1. Microsoft Defenderウイルス対策ポリシーを編集します。 たとえば、MDAV\_Settings\_Pilotを編集 *します*。 **[コンピューターの構成**&gt;**Policies**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**] に移動します。 次の 3 つの関連オプションがあります。

    | 機能 | パイロット システムに関する推奨事項 |
    | --- | --- |
    | 毎日の**セキュリティ インテリジェンス更新プログラム**のチャネルMicrosoft Defender選択します | 現在のチャネル (ステージング済み) |
    | 毎月の**エンジン更新プログラム**をMicrosoft Defenderするチャネルを選択します | ベータ チャネル |
    | 毎月の**プラットフォーム更新プログラム**のチャネルMicrosoft Defender選択します | ベータ チャネル |

    次の図に、3 つのオプションを示します。

    [Image: Windows コンポーネント&gt; Microsoft Defenderウイルス対策更新チャネル&gt;管理用テンプレートのパイロット コンピューター構成&gt;ポリシー&gt;スクリーン キャプチャを示すスクリーンショット。]

    詳細については、「[Microsoft Defender更新プログラムの段階的なロールアウト プロセスを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout)」を参照してください。
2. **[コンピューターの構成**&gt;**Policies**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**] に移動します。
3. *インテリジェンス*更新プログラムの場合は、[**毎月のインテリジェンス更新プログラムのチャネルを選択Microsoft Defender**ダブルクリックします。

    [Image: [有効] と [現在のチャネル (段階的)] が選択されている [Microsoft Defender月次インテリジェンス更新プログラムのチャネルの選択] ページの画面キャプチャを示すスクリーンショット。]
4. [**毎月のインテリジェンス更新プログラムのチャネルMicrosoft Defender選択**] ページで、[**有効]** を選択し、[**オプション]** で [**現在のチャネル (ステージング)]** を選択します。
5. **[Apply]\(適用\)** を選択し、次に **[OK]** を選択します。
6. **[コンピューターの構成**&gt;**Policies**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**] に移動します。
7. *エンジン*の更新プログラムの場合は、[**毎月のエンジン更新プログラムのチャネルMicrosoft Defender選択**] をダブルクリックします。
8. [**毎月のプラットフォーム更新プログラムのチャネルMicrosoft Defender選択**] ページで、[**有効]** を選択し、[**オプション] で** [**ベータ チャネル**] を選択します。
9. **[Apply]\(適用\)** を選択し、次に **[OK]** を選択します。
10. *プラットフォーム*更新プログラムの場合は、[**毎月のプラットフォーム更新プログラムのチャネルを選択Microsoft Defender**ダブルクリックします。
11. [**毎月のプラットフォーム更新プログラムのチャネルMicrosoft Defender選択**] ページで、[**有効]** を選択し、[**オプション] で** [**ベータ チャネル**] を選択します。 これら 2 つの設定を次の図に示します。
12. **[Apply]\(適用\)** を選択し、次に **[OK]** を選択します。

#### 関連記事

- [ウイルス対策プロファイル - Microsoft Intuneによって管理されるデバイス](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-antivirus-policy#antivirus-profiles)
- [エンドポイント セキュリティウイルス対策ポリシーを使用してMicrosoft Defender更新動作を管理する (プレビュー)](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/whats-new#use-endpoint-security-antivirus-policy-to-manage-microsoft-defender-update-behavior-preview)
- [Microsoft Defender更新プログラムの段階的ロールアウト プロセスを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout#manage-the-gradual-rollout-process-for-microsoft-defender-updates)

### 運用環境の設定

1. [グループ ポリシー管理コンソール](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/dn265969%28v=ws.11%29) (GPMC、GPMC.msc) で、[**コンピューターの構成**&gt;**Policies**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**] に移動します。

    [Image: Windows コンポーネント&gt; Microsoft Defenderウイルス対策更新チャネル&gt;管理用テンプレートの運用コンピューター構成&gt;ポリシー&gt;画面キャプチャを示すスクリーンショット。]
2. 次のように 3 つのポリシーを設定します。

    | 機能 | 運用システムに関する推奨事項 | 注釈 |
    | --- | --- | --- |
    | 毎日の**セキュリティ インテリジェンス更新プログラム**のチャネルMicrosoft Defender選択します | 現在のチャネル (広範) | この設定では、FP を見つけ、運用システムが互換性のない署名更新プログラムを取得できないようにするために、3 時間の時間が提供されます。 |
    | 毎月の**エンジン更新プログラム**をMicrosoft Defenderするチャネルを選択します | 重要 – 時間遅延 | Updatesは 2 日遅れです。 |
    | 毎月の**プラットフォーム更新プログラム**のチャネルMicrosoft Defender選択します | 重要 – 時間遅延 | Updatesは 2 日遅れです。 |
3. *インテリジェンス*更新プログラムの場合は、[**毎月のインテリジェンス更新プログラムのチャネルを選択Microsoft Defender**ダブルクリックします。
4. [**毎月のインテリジェンス更新プログラムのチャネルを選択Microsoft Defender**] ページで、[**有効]** を選択し、[**オプション]** で [**現在のチャネル (広範)]** を選択します。

    [Image: [有効] と [現在のチャネル (段階的)] が選択されている [Microsoft Defender月次インテリジェンス更新プログラムのチャネルの選択] ページの画面キャプチャを示すスクリーンショット。]
5. **[Apply]\(適用\)** を選択し、次に **[OK]** を選択します。
6. *エンジン*の更新プログラムの場合は、[**毎月のエンジン更新プログラムのチャネルMicrosoft Defender選択**] をダブルクリックします。
7. [**毎月のプラットフォーム更新プログラムのチャネルMicrosoft Defender選択**] ページで、[**有効]** を選択し、[**オプション]** で [**重大 – 時間の遅延**] を選択します。
8. **[Apply]\(適用\)** を選択し、次に **[OK]** を選択します。
9. *プラットフォーム*更新プログラムの場合は、[**毎月のプラットフォーム更新プログラムのチャネルを選択Microsoft Defender**ダブルクリックします。
10. [**毎月のプラットフォーム更新プログラムのチャネルMicrosoft Defender選択**] ページで、[**有効]** を選択し、[**オプション]** で [**重大 – 時間の遅延**] を選択します。
11. **[Apply]\(適用\)** を選択し、次に **[OK]** を選択します。

### 問題が発生した場合

デプロイで問題が発生した場合は、Microsoft Defenderウイルス対策ポリシーを作成または追加します。

1. [グループ ポリシー管理コンソール](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/dn265969%28v=ws.11%29) (GPMC、GPMC.msc) で、次の設定を使用して、Microsoft Defender ウイルス対策ポリシーを作成または追加します。

    **[コンピューターの構成**&gt;**Policies**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt; (管理者が定義した) &gt; に移動します。 たとえば、 *MDAV\_Settings\_Production*して右クリックし、[編集] を選択 **します**。 **MDAV\_Settings\_Production**の**編集**を次の図に示します。

    [Image: 管理者が定義した [ウイルス対策ポリシーの編集] オプションの画面キャプチャMicrosoft Defender示すスクリーンショット。]
2. [ **セキュリティ インテリジェンスの更新プログラムをダウンロードするためのソースの順序を定義する] を選択**します。
3. [有効] という名前のラジオ ボタンを **選択します**。
4. [ **オプション:**] で、エントリを *FileShares* に変更し、[ **適用**] を選択し、[ **OK] を選択します**。 この変更を次の図に示します。

    [Image: [セキュリティ インテリジェンスの更新プログラムをダウンロードするためのソースの順序を定義する] ページの画面キャプチャを示すスクリーンショット。]
5. [ **セキュリティ インテリジェンスの更新プログラムをダウンロードするためのソースの順序を定義する] を選択**します。
6. [ **無効**] という名前のラジオ ボタンを選択し、[ **適用**] を選択し、[ **OK] を選択します**。 無効なオプションを次の図に示します。

    [Image: セキュリティ インテリジェンス更新プログラムが無効になっている [セキュリティ インテリジェンスの更新プログラムをダウンロードするためのソースの順序を定義する] ページの画面キャプチャを示すスクリーンショット。]
7. 変更は、グループ ポリシー更新時にアクティブになります。 グループ ポリシーを更新するには、次の 2 つの方法があります。

    - コマンド ラインから、グループ ポリシー update コマンドを実行します。 たとえば、 `gpupdate / force`を実行します。 詳細については、「[gpupdate](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/gpupdate)」を参照してください。
    - グループ ポリシーが自動的に更新されるまで待ちます。 グループ ポリシーは 90 分ごとに更新 +/- 30 分ごとに更新されます。

    複数のフォレスト/ドメインがある場合は、強制的にレプリケーションするか、10 分から 15 分待ちます。 次に、グループ ポリシー管理コンソールから グループ ポリシー Update を強制します。

    - マシン (デスクトップなど) を含む組織単位 (OU) を右クリックし、[**更新] グループ ポリシー**選択します。 この UI コマンドは、その OU 内のすべてのコンピューターで gpupdate.exe /force を実行するのと同じです。 グループ ポリシーを強制的に更新する機能を次の図に示します。

        [Image: 強制更新を開始するグループ ポリシー管理コンソールの画面キャプチャを示すスクリーンショット。]
8. 問題が解決したら、 **署名更新フォールバック順序** を元の設定に戻します。 `InternalDefinitionUpdateServder|MicrosoftUpdateServer|MMPC|FileShare`。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-ring-deployment-group-policy-network-share"} -->
## グループ ポリシーとネットワーク共有を使用した運用リングの展開 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment-group-policy-network-share
- Summary: Microsoft Defenderウイルス対策は、高度な永続的な脅威から防御するのに役立つエンタープライズ エンドポイント セキュリティ プラットフォームです。 この記事では、リング展開方法を使用して、ネットワーク共有経由でグループ ポリシーを使用してMicrosoft Defenderウイルス対策クライアントを更新する方法について説明します。

EndPoint 向け Microsoft Defender は、エンタープライズネットワークによる高度な脅威の防止、検出、調査、および応答を支援するために設計されたエンタープライズエンドポイントセキュリティプラットフォームです。

ヒント

プラン 2 で新しいMicrosoft Defender 脆弱性の管理 アドオンMicrosoft Defender for Endpoint使用できるようになりました。

この記事では、グループ ポリシーとネットワーク共有 (UNC パス、SMB、CIFS とも呼ばれます) を使用して、Microsoft Defenderウイルス対策をリングに展開する方法について説明します。

### 前提条件

*Readme* の[読み取り](https://github.com/microsoft/defender-updatecontrols/blob/main/README.md)記事を確認する

#### サポートされるオペレーティング システム

- Windows
- Windows Server

1. 最新の Windows Defender .admx と .adml をダウンロードします。

    - [WindowsDefender.admx](https://github.com/microsoft/defender-updatecontrols/blob/main/WindowsDefender.admx)
    - [WindowsDefender.adml](https://github.com/microsoft/defender-updatecontrols/blob/main/WindowsDefender.adml)
2. ドメイン [コントローラー中央ストア](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/group-policy/create-and-manage-central-store#the-central-store)に最新の .admx と .adml をコピーします。
3. [セキュリティ インテリジェンスとプラットフォーム更新プログラム用の UNC 共有を作成する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus#create-a-unc-share-for-security-intelligence)

### パイロット環境の設定

このセクションでは、パイロット UAT/テスト/QA 環境を設定するプロセスについて説明します。 約 10 から 500\* Windows および/または Windows Server システムでは、すべてのシステムの総数に応じて異なります。

[Image: グループ ポリシー環境とネットワーク共有環境Microsoft Defenderウイルス対策リングの展開スケジュールの例を示すスクリーンショット。]

注:

セキュリティ インテリジェンス更新プログラム (SIU) は、定義更新プログラムと同じ署名更新プログラムと同じです。

#### セキュリティ インテリジェンス用の UNC 共有を作成する

スケジュールされたタスクを使用して MMPC サイトからセキュリティ インテリジェンスをダウンロードするようにネットワーク ファイル共有 (UNC/マップされたドライブ) を設定します。

1. 共有をプロビジョニングして更新プログラムをダウンロードするシステムで、スクリプトを保存するフォルダーを作成します。

    ```console
    Start, CMD (Run as admin)
    MD C:\Tool\PS-Scripts\
    ```
2. 署名の更新を保存するフォルダーを作成します。

    ```console
    MD C:\Temp\TempSigs\x64
    MD C:\Temp\TempSigs\x86
    ```
3. PowerShell スクリプトを設定する `CopySignatures.ps1`

    Copy-Item -Path 「\SourceServer\Sourcefolder」 -Destination 「\TargetServer\Targetfolder」
4. コマンド ラインを使用して、スケジュールされたタスクを設定します。

    注:

    更新プログラムには、完全とデルタの 2 種類があります。

    - x64 デルタの場合:

        ```powershell
        Powershell (Run as admin)
        
        C:\Tool\PS-Scripts\
        
        ".\SignatureDownloadCustomTask.ps1 -action create -arch x64 -isDelta $true -destDir C:\Temp\TempSigs\x64 -scriptPath C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1 -daysInterval 1"
        ```
    - x64 完全の場合:

        ```powershell
        Powershell (Run as admin)
        
        C:\Tool\PS-Scripts\
        
        ".\SignatureDownloadCustomTask.ps1 -action create -arch x64 -isDelta $false -destDir C:\Temp\TempSigs\x64 -scriptPath C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1 -daysInterval 1"
        ```
    - x86 デルタの場合:

        ```powershell
        Powershell (Run as admin)
        
        C:\Tool\PS-Scripts\
        
        ".\SignatureDownloadCustomTask.ps1 -action create -arch x86 -isDelta $true -destDir C:\Temp\TempSigs\x86 -scriptPath C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1 -daysInterval 1"
        ```
    - x86 完全の場合:

        ```powershell
        Powershell (Run as admin)
        
        C:\Tool\PS-Scripts\
        
        ".\SignatureDownloadCustomTask.ps1 -action create -arch x86 -isDelta $false -destDir C:\Temp\TempSigs\x86 -scriptPath C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1 -daysInterval 1"
        ```

    注:

    スケジュールされたタスクが作成されると、タスク スケジューラの `Microsoft\Windows\Windows Defender` で確認できます。
5. 各タスクを手動で実行し、次のフォルダーにデータ (`mpam-d.exe`、`mpam-fe.exe`、`nis_full.exe`) が含まれていることを確認します (別の場所を選択した可能性があります)。

    - `C:\Temp\TempSigs\x86`
    - `C:\Temp\TempSigs\x64`

    スケジュールされたタスクが失敗した場合は、次のコマンドを実行します。

    ```console
    C:\windows\system32\windowspowershell\v1.0\powershell.exe -NoProfile -executionpolicy allsigned -command "&\"C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1\" -action run -arch x64 -isDelta $False -destDir C:\Temp\TempSigs\x64"
    
    C:\windows\system32\windowspowershell\v1.0\powershell.exe -NoProfile -executionpolicy allsigned -command "&\"C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1\" -action run -arch x64 -isDelta $True -destDir C:\Temp\TempSigs\x64"
    
    C:\windows\system32\windowspowershell\v1.0\powershell.exe -NoProfile -executionpolicy allsigned -command "&\"C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1\" -action run -arch x86 -isDelta $False -destDir C:\Temp\TempSigs\x86"
    
    C:\windows\system32\windowspowershell\v1.0\powershell.exe -NoProfile -executionpolicy allsigned -command "&\"C:\Tool\PS-Scripts\SignatureDownloadCustomTask.ps1\" -action run -arch x86 -isDelta $True -destDir C:\Temp\TempSigs\x86"
    ```

    注:

    問題は、実行ポリシーが原因である可能性があります。
6. `C:\Temp\TempSigs` を指す共有を作成します (例: `\\server\updates`)。

    注:

    少なくとも、認証されたユーザーには "読み取り" アクセス権が必要です。 この要件は、ドメイン コンピューター、共有、NTFS (セキュリティ) にも適用されます。
7. ポリシー内の共有場所を共有に設定します。

    注:

    パスに x64 (または x86) フォルダーを追加しないでください。 MpCmdRun.exe プロセスによって自動的に追加されます。

### パイロット (UAT/テスト/QA) 環境の設定

このセクションでは、すべてのシステムの総数に応じて、約 10 から 500 台の Windows および/または Windows Server システムでパイロット UAT/テスト/QA 環境を設定するプロセスについて説明します。

注:

Citrix 環境がある場合は、少なくとも 1 つの Citrix VM (非永続的) または (永続的) を含めます。

[グループ ポリシー管理コンソール](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/dn265969%28v=ws.11%29) (GPMC、GPMC.msc) で、Microsoft Defender ウイルス対策ポリシーを作成または追加します。

1. Microsoft Defenderウイルス対策ポリシーを編集します。 たとえば、MDAV\_Settings\_Pilotを編集 *します*。 **[コンピューターの構成**&gt;**Policies**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**] に移動します。 次の 3 つの関連オプションがあります。

    | 機能 | パイロット システムに関する推奨事項 |
    | --- | --- |
    | 毎日の**セキュリティ インテリジェンス更新プログラム**のチャネルMicrosoft Defender選択します | 現在のチャネル (ステージング済み) |
    | 毎月の**エンジン更新プログラム**をMicrosoft Defenderするチャネルを選択します | ベータ チャネル |
    | 毎月の**プラットフォーム更新プログラム**のチャネルMicrosoft Defender選択します | ベータ チャネル |

    次の図に、3 つのオプションを示します。

    [Image: Windows コンポーネント&gt; Microsoft Defenderウイルス対策更新チャネル&gt;管理用テンプレートのパイロット コンピューター構成&gt;ポリシー&gt;スクリーン キャプチャを示すスクリーンショット。]

    詳細については、「[Microsoft Defender更新プログラムの段階的なロールアウト プロセスを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout)」を参照してください。
2. **[コンピューターの構成**&gt;**Policies**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**] に移動します。
3. *インテリジェンス*更新プログラムの場合は、[**毎月のインテリジェンス更新プログラムのチャネルを選択Microsoft Defender**ダブルクリックします。

    [Image: [有効] と [現在のチャネル (段階的)] が選択されている [Microsoft Defender月次インテリジェンス更新プログラムのチャネルの選択] ページの画面キャプチャを示すスクリーンショット。]
4. [**毎月のインテリジェンス更新プログラムのチャネルMicrosoft Defender選択**] ページで、[**有効]** を選択し、[**オプション]** で [**現在のチャネル (ステージング)]** を選択します。
5. **[Apply]\(適用\)** を選択し、次に **[OK]** を選択します。
6. **[コンピューターの構成**&gt;**Policies**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**] に移動します。
7. *エンジン*の更新プログラムの場合は、[**毎月のエンジン更新プログラムのチャネルMicrosoft Defender選択**] をダブルクリックします。
8. [**毎月のプラットフォーム更新プログラムのチャネルMicrosoft Defender選択**] ページで、[**有効]** を選択し、[**オプション] で** [**ベータ チャネル**] を選択します。
9. **[Apply]\(適用\)** を選択し、次に **[OK]** を選択します。
10. *プラットフォーム*更新プログラムの場合は、[**毎月のプラットフォーム更新プログラムのチャネルを選択Microsoft Defender**ダブルクリックします。
11. [**毎月のプラットフォーム更新プログラムのチャネルMicrosoft Defender選択**] ページで、[**有効]** を選択し、[**オプション] で** [**ベータ チャネル**] を選択します。 これら 2 つの設定を次の図に示します。
12. **[Apply]\(適用\)** を選択し、次に **[OK]** を選択します。

#### 関連記事

- [ウイルス対策プロファイル - Microsoft Intuneによって管理されるデバイス](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-antivirus-policy#antivirus-profiles)
- [エンドポイント セキュリティウイルス対策ポリシーを使用してMicrosoft Defender更新動作を管理する (プレビュー)](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/whats-new#use-endpoint-security-antivirus-policy-to-manage-microsoft-defender-update-behavior-preview)
- [Microsoft Defender更新プログラムの段階的ロールアウト プロセスを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout)

### 運用環境の設定

1. [グループ ポリシー管理コンソール](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/dn265969%28v=ws.11%29) (GPMC、GPMC.msc) で、[**コンピューターの構成**&gt;**Policies**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**] に移動します。

    [Image: Windows コンポーネント&gt; Microsoft Defenderウイルス対策更新チャネル&gt;管理用テンプレートの運用コンピューター構成&gt;ポリシー&gt;画面キャプチャを示すスクリーンショット。]
2. 次のように 3 つのポリシーを設定します。

    | 機能 | 運用システムに関する推奨事項 | 注釈 |
    | --- | --- | --- |
    | 毎日の**セキュリティ インテリジェンス更新プログラム**のチャネルMicrosoft Defender選択します | 現在のチャネル (広範) | この設定では、FP を見つけ、運用システムが互換性のない署名更新プログラムを取得できないようにするために、3 時間の時間が提供されます。 |
    | 毎月の**エンジン更新プログラム**をMicrosoft Defenderするチャネルを選択します | 重要 – 時間遅延 | Updatesは 2 日遅れです。 |
    | 毎月の**プラットフォーム更新プログラム**のチャネルMicrosoft Defender選択します | 重要 – 時間遅延 | Updatesは 2 日遅れです。 |
3. *インテリジェンス*更新プログラムの場合は、[**毎月のインテリジェンス更新プログラムのチャネルを選択Microsoft Defender**ダブルクリックします。
4. [**毎月のインテリジェンス更新プログラムのチャネルを選択Microsoft Defender**] ページで、[**有効]** を選択し、[**オプション]** で [**現在のチャネル (広範)]** を選択します。

    [Image: [有効] と [現在のチャネル (段階的)] が選択されている [Microsoft Defender月次インテリジェンス更新プログラムのチャネルの選択] ページの画面キャプチャを示すスクリーンショット。]
5. **[Apply]\(適用\)** を選択し、次に **[OK]** を選択します。
6. *エンジン*の更新プログラムの場合は、[**毎月のエンジン更新プログラムのチャネルMicrosoft Defender選択**] をダブルクリックします。
7. [**毎月のプラットフォーム更新プログラムのチャネルMicrosoft Defender選択**] ページで、[**有効]** を選択し、[**オプション]** で [**重大 – 時間の遅延**] を選択します。
8. **[Apply]\(適用\)** を選択し、次に **[OK]** を選択します。
9. *プラットフォーム*更新プログラムの場合は、[**毎月のプラットフォーム更新プログラムのチャネルを選択Microsoft Defender**ダブルクリックします。
10. [**毎月のプラットフォーム更新プログラムのチャネルMicrosoft Defender選択**] ページで、[**有効]** を選択し、[**オプション]** で [**重大 – 時間の遅延**] を選択します。
11. **[Apply]\(適用\)** を選択し、次に **[OK]** を選択します。

### 問題が発生した場合

デプロイで問題が発生した場合は、Microsoft Defenderウイルス対策ポリシーを作成または追加します。

1. [グループ ポリシー管理コンソール](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/dn265969%28v=ws.11%29) (GPMC、GPMC.msc) で、次の設定を使用して、Microsoft Defender ウイルス対策ポリシーを作成または追加します。

    **[コンピューターの構成**&gt;**Policies**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt; (管理者が定義した) &gt; に移動します。 たとえば、 *MDAV\_Settings\_Production*して右クリックし、[編集] を選択 **します**。 **MDAV\_Settings\_Production**の**編集**を次の図に示します。

    [Image: 管理者が定義した [ウイルス対策ポリシーの編集] オプションの画面キャプチャMicrosoft Defender示すスクリーンショット。]
2. [ **セキュリティ インテリジェンスの更新プログラムをダウンロードするためのソースの順序を定義する] を選択**します。
3. [有効] という名前のラジオ ボタンを **選択します**。
4. [ **オプション:**] で、エントリを *FileShares* に変更し、[ **適用**] を選択し、[ **OK] を選択します**。 この変更を次の図に示します。

    [Image: [セキュリティ インテリジェンスの更新プログラムをダウンロードするためのソースの順序を定義する] ページの画面キャプチャを示すスクリーンショット。]
5. [ **セキュリティ インテリジェンスの更新プログラムをダウンロードするためのソースの順序を定義する] を選択**します。
6. [ **無効**] という名前のラジオ ボタンを選択し、[ **適用**] を選択し、[ **OK] を選択します**。 無効なオプションを次の図に示します。

    [Image: セキュリティ インテリジェンス更新プログラムが無効になっている [セキュリティ インテリジェンスの更新プログラムをダウンロードするためのソースの順序を定義する] ページの画面キャプチャを示すスクリーンショット。]
7. 変更は、グループ ポリシー更新時にアクティブになります。 グループ ポリシーを更新するには、次の 2 つの方法があります。

    - コマンド ラインから、グループ ポリシー update コマンドを実行します。 たとえば、 `gpupdate / force`を実行します。 詳細については、「[gpupdate](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/gpupdate)」を参照してください。
    - グループ ポリシーが自動的に更新されるまで待ちます。 グループ ポリシーは 90 分ごとに更新 +/- 30 分ごとに更新されます。

    複数のフォレスト/ドメインがある場合は、強制的にレプリケーションするか、10 分から 15 分待ちます。 次に、グループ ポリシー管理コンソールから グループ ポリシー Update を強制します。

    - マシン (デスクトップなど) を含む組織単位 (OU) を右クリックし、[**更新] グループ ポリシー**選択します。 この UI コマンドは、その OU 内のすべてのコンピューターで gpupdate.exe /force を実行するのと同じです。 グループ ポリシーを強制的に更新する機能を次の図に示します。

        [Image: 強制更新を開始するグループ ポリシー管理コンソールの画面キャプチャを示すスクリーンショット。]
8. 問題が解決したら、 **署名更新フォールバック順序** を元の設定に戻します。 `InternalDefinitionUpdateServder|MicrosoftUpdateServer|MMPC|FileShare`。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-ring-deployment-group-policy-wsus-appendices"} -->
## グループ ポリシーと WSUS のMicrosoft Defenderウイルス対策リング展開の付録 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment-group-policy-wsus-appendices
- Summary: Microsoft Defenderウイルス対策グループ ポリシーおよび WSUS リング展開のセキュリティ インテリジェンス、エンジン、プラットフォームの更新に関する補足情報。

この記事では、グループ ポリシーとWindows Server Update Services (WSUS) を使用したMicrosoft Defenderウイルス対策リング展開のセキュリティ インテリジェンス更新プログラム、エンジン更新プログラム、プラットフォーム更新プログラムに関する補足情報を提供します。

### 前提条件

#### サポートされるオペレーティング システム

- Windows
- Windows Server

### 付録 A - セキュリティ インテリジェンス Updates

Microsoft は、マルウェア対策製品のセキュリティ インテリジェンスを継続的に更新して、最新の脅威をカバーし、検出ロジックを常に微調整します。 この更新プログラムは、Microsoft Defenderウイルス対策やその他の Microsoft マルウェア対策ソリューションの機能を強化して、脅威を正確に識別します。 このセキュリティ インテリジェンスは、クラウドベースの保護と直接連携して、高速で強力な AI 強化次世代保護を実現します。

#### 関連情報

- [Microsoft Defender ウイルス対策とその他の Microsoft マルウェア対策のセキュリティ インテリジェンス更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)

### 付録 B - エンジン Updates

エンジンの更新プログラムは、セキュリティ インテリジェンスの更新プログラムによって使用されるスキャン エンジンの更新プログラムです。 スキャン エンジンは、2010 年 7 月 15 日に初めてリリースされました。

### 付録 C - プラットフォーム Updates

プラットフォームの更新プログラムは、Microsoft Defender ウイルス対策サービスの .exe、.dll、.sys ファイルです。

| チャネル | バージョン | Revision | 注釈 |
| --- | --- | --- | --- |
| **ベータ チャネル - プレリリース** | 4.18.2304.4 | '23 4 月、マイナー rev 4 | このチャネルは、アプリの互換性、信頼性、パフォーマンスをテストするチャネルです。 |
| **最新機能提供チャネル (プレビュー)** | 4.18.2303.8 | '23 3 月、マイナー rev 8 | *ベータ チャネル - プレリリース*の場合と同じです。 |
| **現在のチャネル (ステージング済み)** | 4.18.2303.7 | '23 年 3 月 マイナー rev 7 | *ベータ チャネル - プレリリース*の場合と同じです。 |
| **現在のチャネル (広範)** | 4.18.2302.7  注を参照してください | '23 年 2 月、マイナー rev 7 | このチャネルは、運用システムの 90% から 100% にプッシュアウトするチャネルです。 |

注:

**ここで、23** == *2023*、**02** == *February*、**.7** は*マイナー リビジョン*です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-ring-deployment-intune-microsoft-update"} -->
## リング内でMicrosoft Defenderのウイルス対策アップデートを展開する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment-intune-microsoft-update
- Summary: パイロットおよび本番リングでMicrosoft Defenderのウイルス対策アップデートを展開するために、Microsoft Intuneのウイルス対策ポリシーを変更する方法を学びましょう。

展開リングを使って、パイロットデバイス上でMicrosoft Defenderのアンチウイルスエンジン、プラットフォーム、セキュリティインテリジェンスのアップデートを検証し、より広範な本番展開に備えてください。 この手順は、Microsoft Updateから直接アップデートを受け取るデバイスに対して、Microsoft Intuneの既存のエンドポイントセキュリティ**防ウイルス**ポリシーを変更します。

手続きにはMicrosoft Intuneが必要です。 IntuneはMicrosoft Defender for Endpointの一部ではない別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intuneをお持ちでない場合は、他の管理方法については[Microsoft Defender Antivirus ringのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment)メントを参照してください。 ライセンスの詳細については、[Microsoft Intune ライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)をご覧ください。

### 前提条件

デプロイリングを設定する前に、環境が以下の要件を満たしているか確認してください:

- パイロットおよび本番デバイスグループ向けに**Windows**プラットフォームおよび**Microsoft Defender Antivirus**プロファイルを使用した既存のエンドポイントセキュリティ**アンチウイルス**ポリシー。
- Microsoft Updateに直接アクセスできるデバイス。
- 対応Windowsデバイス。 IntuneのアンチウイルスポリシーでWindows Serverデバイスを管理するには、[Defender for Endpointのセキュリティ設定管理](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/security-settings-management)をご利用ください。

### パイロット環境の設定

パイロット環境向けに代表的な試験装置の限定グループを使用しましょう。 本番環境で使用されるデバイスの種類やワークロードを含めてください。 Citrix環境がある場合は、パイロットグループに少なくとも1台の永続的または非永続的なCitrix VMを含めてください。

[Image: Microsoft Defender Antivirusリング展開スケジュールの例の図。]

Microsoft Intuneでパイロットエンドポイントセキュリティの**ウイルス対策**ポリシーを変更するには、「[既存ポリシーの変更](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#modify-existing-policies)」をご覧ください(Intuneドキュメントの新しいタブでリンクが開きます)。

1. **エンドポイントセキュリティ**の**管理**&gt;**ウイルス**対策ページに行き、[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)の概要ページからパイロットポリシー(例:*MDAV\_Settings\_Pilot*)を選択してください。
2. ポリシー詳細ページで「**設定**設定の**編集**」を選択し、以下の推奨設定を設定してください:

    - **エンジンアップデートチャンネル**: **ベータチャンネル**を選択してください。
    - **プラットフォームアップデートチャンネル**: **ベータチャンネル**を選択してください。
    - **セキュリティインテリジェンスアップデートチャンネル**: **現在のチャンネル(段階的**)を選択してください。

    注:

    セキュリティインテリジェンスの更新は、以前は署名更新または定義更新と呼ばれていました。

    [Image: Intuneのパイロットポリシーに関する推奨されるMicrosoft Defender Antivirus更新チャネル設定のスクリーンショットです。]
3. ポリシーの変更を保存します。

詳細については、[アンチウイルスポリシープロファイル](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/antivirus#antivirus-policy-profiles)、[Microsoft Defender Antivirusのアップデートチャネル設定](https://learn.microsoft.com/ja-jp/defender-endpoint/use-intune-config-manager-microsoft-defender-antivirus#engine-updates-channel)、および[Microsoft Defenderアップデートの段階的展開プロセスの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout)をご覧ください。

### 本番環境の設定

本番環境ポリシーを使って、検証済みのアップデートを広く展開したり、重要なデバイスに対して月次のエンジンやプラットフォームアップデートを遅らせたりしましょう。

Microsoft Intuneで本番エンドポイントセキュリティの**ウイルス対策**ポリシーを変更するには、「[既存ポリシーの変更](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#modify-existing-policies)」をご覧ください(リンクはIntuneドキュメントの新しいタブで開きます)。

1. エンドポイントセキュリティの**管理**&gt;**アンチウイルス** **|[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)の概要**ページにアクセスし、本番環境ポリシー(例:*MDAV\_Settings\_Production*)を選択します。
2. ポリシー詳細ページで「**設定**設定の**編集**」を選択し、以下の推奨設定を設定してください:

    - **エンジンアップデートチャンネル**: **クリティカル - タイムディレイ**を選択します。 このチャネルはエンジンのアップデートを48時間遅らせ、重要な環境向けに設計されています。
    - **プラットフォームアップデートチャンネル**: **クリティカル - タイムディレイ**を選択してください。 このチャネルはプラットフォームの更新を48時間遅らせ、重要な環境向けに設計されています。
    - **セキュリティインテリジェンスアップデートチャンネル**:**現在のチャンネルを選択してください(広範囲)。** この構成により、誤検知を特定し、互換性のないセキュリティインテリジェンスアップデートが本番機に届くのを防ぐための3時間の期間が確保されます。

    [Image: Intuneの本番ポリシーに関する推奨されるMicrosoft Defender Antivirus更新チャネル設定のスクリーンショットです。]
3. ポリシーの変更を保存します。

#### 問題が発生した場合

セキュリティインテリジェンスのアップデートが本番環境で問題を引き起こした場合、調査中に本番環境に割り当てられたデバイスが追加のセキュリティインテリジェンスアップデートをダウンロードするのを一時的に阻止できます。 **シグネチャ更新のフォールバックオーダー**を`FileShares`のみに設定し、シ**グネチャ更新ファイル共有ソース**を空にすると、アンチウイルスMicrosoft Defender利用可能な更新ソースがなくなります。

Microsoft Intuneで本番エンドポイントセキュリティの**ウイルス対策**ポリシーを変更するには、「[既存ポリシーの変更](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#modify-existing-policies)」をご覧ください(リンクはIntuneドキュメントの新しいタブで開きます)。

Important

デバイスはアップデートソースを復元するまで新しいセキュリティインテリジェンスアップデートを受け取りません。 問題が解決したらすぐに元の設定を復元してください。

1. エンドポイントセキュリティの**管理**&gt;**アンチウイルス** **|[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)の概要**ページにアクセスし、本番環境ポリシー(例:*MDAV\_Settings\_Production*)を選択します。
2. ポリシー詳細ページで、**設定設定**の横にある**「編集**」を選択してください。 現在の **署名更新フォールバックオーダー** の値を記録し、後で復元できるようにし、以下の設定を設定してください:

    - **署名更新のフォールバックオーダー**: `FileShares`を入力してください。
    - **署名更新ファイル共有ソース**:この設定は空のままにしてください。

    [Image: Intune の運用ポリシーにおける Microsoft Defender Antivirus のファイル共有フォールバック設定のスクリーンショット。]
3. ポリシーの変更を保存します。 Intuneはオンラインデバイスに同期通知を行います。通知は即座から数時間かかることがあり、オフラインデバイスは次に同期したときにポリシーを受け取ります。詳細については、 [ポリシー更新間隔](https://learn.microsoft.com/ja-jp/intune/device-configuration/troubleshoot-device-profiles#policy-refresh-intervals)を参照してください。
4. 問題を解決したら、ポリシーをもう一度編集し、**シグネチャ更新フォールバック順序** を、一時的な変更を行う前に記録しておいた値に戻してから、ポリシーを保存してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-ring-deployment-sscm-wsus"} -->
## System Center Configuration Manager と Windows Server Update Services を使用したリング展開 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-ring-deployment-sscm-wsus
- Summary: Microsoft Defenderウイルス対策は、高度な永続的な脅威から防御するのに役立つエンタープライズ エンドポイント セキュリティ プラットフォームです。 この記事では、リング展開方法を使用して、System Center Configuration Manager (SCCM) と Windows Server Update Services (WSUS) を使用してMicrosoft Defenderウイルス対策クライアントを更新する方法について説明します。

EndPoint 向け Microsoft Defender は、エンタープライズネットワークによる高度な脅威の防止、検出、調査、および応答を支援するために設計されたエンタープライズエンドポイントセキュリティプラットフォームです。

ヒント

Microsoft Defender for Endpoint は、Defender for Endpoint プラン 1 とプラン 2 の 2 つのプランで利用できます。 プラン 2 で新しい Microsoft Defender 脆弱性の管理アドオンが利用可能になりました。

### 前提条件

#### サポートされるオペレーティング システム

- Windows
- Windows Server

### パイロット環境の設定

このセクションでは、パイロット UAT/テスト/QA 環境を設定するプロセスについて説明します。

[Image: System Center Configuration Manager と Windows Server Update Services を使用したリング展開スケジュールMicrosoft Defender for Endpoint例を示します。]

注:

セキュリティ インテリジェンス更新プログラム (SIU) は、定義更新プログラムと同じ署名更新プログラムと同じです。

10 から 500 個の Windows および/または Windows Server システムでは、すべてのシステムの総数に応じて異なります。

注:

Citrix 環境がある場合は、少なくとも 1 つの Citrix VM (非永続的) または (永続的) を含めます。

1. **[System Center Configuration Manager**&gt;**自動展開規則ウィザードの作成**&gt;**全般**] ページの [**この自動展開規則の設定を指定**する] で、次の設定を行います。

    | インチ： | 変更： |
    | --- | --- |
    | **Name** | デプロイ 規則の名前を入力します。 たとえば、「*MDE-MDAV\_Security\_Intelligence\_Update\_Pilot*」と入力します。 |
    | **説明** | パイロットの簡単な説明を入力する |
    | **Template** | [**SCEP と Windows Defender ウイルス対策 Updates**] を選択します |
    | **コレクション** | **「Windows\_Security\_Intelligence\_Pilot**」と入力します |
    | **ルールが実行され、新しい更新プログラムが見つかるたびに**。 | [**新しいソフトウェア更新プログラム グループの作成]** を選択します |
    | **ルールが実行され、新しい更新プログラムが見つかるたびに** | **[このルールの実行後にデプロイを有効にする] を選択します** |
2. [**次へ**] を選択します。 [ **展開設定]** ページの [ **この自動展開規則の設定を指定**する] で、次の操作を行います。

    | インチ： | 変更： |
    | --- | --- |
    | **デプロイの種類** | **[必須] を選択します** |
    | **詳細レベル** | **[エラー メッセージのみ] を選択します** |
    | **一部のソフトウェア更新プログラムには、ライセンス契約が含まれます** | [ **この規則で検出されたすべてのソフトウェア更新プログラムを自動的に展開する] を選択し、ライセンス契約を承認します**。 |
3. [**次へ**] を選択します。 [**ソフトウェア Updates**] ページの [**プロパティ フィルターと検索条件の選択]** で、次の設定を行います。

    | インチ： | 変更： |
    | --- | --- |
    | **プロパティ フィルター** | [**アーティクル ID**] と [**リリース日] または [変更日]** を選択します |
    | **検索条件** | 次のように入力します。 **アーティクル ID** = **2267602** **リリース日または改訂日** = **過去 1 か月** **製品** = **Windows Defender** **置き換えられます** = **いいえ** **更新プログラムの分類** = **"重要なUpdates" または "定義Updates"** |

    これらの設定を次の図に示します。

    [Image: [ソフトウェア Updates] ページで推奨されるIntune Microsoft Defenderウイルス対策パイロット ポリシー設定を表示します。]

    ヒント

    [**プレビュー**] をクリックして、"Windows Defender ウイルス対策用セキュリティ インテリジェンス更新プログラム" が一覧表示されていることを確認します。 **KB2267602**が表示されます。

    注:

    **リリース日または改訂日: 過去 1 か月** - WSUS/SUP が正常な場合は、これを "過去 1 週間" に設定できます。

    **製品: "Windows Defender"** - ウイルス対策がMicrosoft Defenderされているオペレーティング システムのみを対象とするため、"System Center Endpoint Protection" を削除しています。

    **更新プログラムの分類**: "重要なUpdates" と "定義Updates"
4. [**次へ**] を選択します。 [ **評価スケジュール** ] ページの [ **このルールの定期的なスケジュールを指定する**] で、[ **スケジュールに従ってルールを実行**する] を選択し、[ **カスタマイズ**] を選択します。
5. [ **デプロイ スケジュール** ] ページの [ **このデプロイのスケジュールの詳細を構成する]** で、次の操作を行います。

    | インチ： | 変更： |
    | --- | --- |
    | **評価をスケジュールします**&gt;**に基づく時間** | **UTC を選択する** |
    | **ソフトウェアの使用可能時間** | **できるだけ早く**選択する |
    | **インストールの期限** | **できるだけ早く**選択する |
6. [**次へ**] を選択します。 [ **ユーザー エクスペリエンス** ] ページの [ **このデプロイのユーザー エクスペリエンスを指定する**] で、次の項目が選択されていることを確認します。

    | インチ： | 変更： |
    | --- | --- |
    | **ユーザー ビジュアル エクスペリエンス**&gt;**ユーザー通知** | **[ソフトウェア センターとすべての通知で非表示]** を選択します |
    | **期限の動作** | [**ソフトウェア更新プログラムのインストール]** を選択します |
    | **デバイス再起動の動作** | **サーバーの**選択 |
    | **Windows Embedded デバイスの書き込みフィルター処理** | [ **期限またはメンテナンス期間中に変更をコミットする] を選択します (再起動が必要)** |
7. [**次へ**] を選択します。 [アラート] ページ **の** [ **この展開のソフトウェア更新プログラムアラート オプションを指定**する] で、[ **このルールが失敗したときにアラートを生成**する] を選択し、[ **次へ**] を選択します。
8. 最上位の **[展開パッケージ]** ページの [ **この自動展開規則の展開パッケージの選択**] で、[ **新しいデプロイ パッケージの作成**] を選択し、次の操作を行います。

    | インチ： | 変更： |
    | --- | --- |
    | **Name** | 新しいデプロイ パッケージの名前を入力します。 たとえば、「*MDE-MDAV セキュリティ インテリジェンス更新プログラム」*と入力します。 |
    | **説明** | 新しいデプロイ パッケージの簡単な説明を入力します |
    | **パッケージ ソース (例): \*server\_name*\_folder path\_** | パッケージ ソースへのパスを入力します。 たとえば、「*\sccm\deployment\MDE-MDAV\_Security\_Intelligence\_Updates\_Pilot*」と入力します。  または、[ **参照** ] を選択して に移動し、[パッケージ ソース] を選択します。 |
    | **送信優先度:** | [**高]** を選択し、[**バイナリ差分レプリケーションを有効にする]** を選択します |
9. [**次へ**] を選択します。 [ **配布ポイント** ] ページの [ **コンテンツをホストする配布ポイントまたは配布ポイント グループを指定する**] で、[ **追加** ] を選択し、配布ポイントまたは配布ポイント グループを指定します。
10. [**次へ**] を選択します。 [ **配布場所** ] ページの [ **この自動展開規則のダウンロード場所を指定**する] で、[ **インターネットからソフトウェア更新プログラムをダウンロード**する] を選択し、[ **次へ**] を選択します。
11. [**配布場所**] ページの [**製品の更新言語を指定する**] の下の [**製品**] で、[**Windows Update**] を選択します。
12. [**次へ**] を選択します。 [ **ダウンロード設定]** ページの [ **低速サイト境界でのクライアントのソフトウェア更新プログラムのダウンロード動作を指定**する] で、次を選択します。

    | インチ： | 変更： |
    | --- | --- |
    | **Name** | [**展開オプション**] で、[**配布ポイントからソフトウェア更新プログラムをダウンロードしてインストール**する] を選択します |
    | **展開オプション** | **サイトの既定の境界グループの配布ポイントから [ソフトウェア更新プログラムのダウンロードとインストール**] を選択します |
    | **展開オプション** | **境界グループの設定で構成されている [オンプレミスのソースよりもクラウドベースのソースを優先する] を選択すると、Microsoft update が優先ソースになります。** |
13. [**次へ**] を選択します。 [ **概要** ] ページの [ **設定の確認**] で、設定を確認します。 設定例を次の図に示します。

    [Image: 新しく構成された自動展開規則の構成の詳細を表示します。]
14. [**次へ**] を選択します。 プロセスが完了し、[ **完了]** ページが開くまで待ちます。 [ **閉じる]** を選択してプロセスを完了します。 自動展開ルールが保存され、次の図に示す場所から管理できます。

    [Image: Configuration Manager ソフトウェア ライブラリと構成された自動展開規則を示します。]

### 運用環境の設定

1. [System Center Configuration Manager &gt;**自動展開規則ウィザードの作成**&gt;**全般**] ページの [**この自動展開規則の設定を指定**する] で、次の設定を行います。

    | インチ： | 変更： |
    | --- | --- |
    | **Name** | デプロイ 規則の名前を入力します。 たとえば、「*MDE-MDAV\_Security\_Intelligence\_Update\_Production*」と入力します。 |
    | **説明** | パイロットの簡単な説明を入力する |
    | **Template** | [**SCEP と Windows Defender ウイルス対策 Updates**] を選択します |
    | **コレクション** | **「Windows\_Security\_Intelligence\_Production**」と入力します |
    | **ルールが実行され、新しい更新プログラムが見つかるたびに**。 | [**既存のソフトウェア更新プログラム グループに追加する]** を選択します |
    | **ルールが実行され、新しい更新プログラムが見つかるたびに** | **[このルールの実行後にデプロイを有効にする] を選択します** |
2. [**次へ**] を選択します。 [ **展開設定]** ページの [ **この自動展開規則の設定を指定**する] で、次の操作を行います。

    | インチ： | 変更： |
    | --- | --- |
    | **デプロイの種類** | **[必須] を選択します** |
    | **詳細レベル** | **[エラー メッセージのみ] を選択します** |
    | **一部のソフトウェア更新プログラムには、ライセンス契約が含まれます** | [ **この規則で検出されたすべてのソフトウェア更新プログラムを自動的に展開する] を選択し、ライセンス契約を承認します**。 |
3. [**次へ**] を選択します。 [**ソフトウェア Updates**] ページの [**プロパティ フィルターと検索条件の選択]** で、次のように入力します。

    | インチ： | 変更： |
    | --- | --- |
    | **プロパティ フィルター** | **[製品**と**更新プログラムの分類]** を選択します |
    | **検索条件** | 次の製品と更新プログラムの分類を入力します。 **アーティクル ID** = *2267602***リリース日または改訂日** = *過去 1 か月***製品** = *Windows Defender***置き換えられます** = *いいえ***更新プログラムの分類** = *重要なUpdates* OR *定義Updates* |

    ヒント

    [**プレビュー**] をクリックして、"Windows Defender ウイルス対策用セキュリティ インテリジェンス更新プログラム" が一覧表示されていることを確認します。 **KB2267602**が表示されます。

    注:

    **リリース日または改訂日: 過去 1 か月** - WSUS/SUP が正常な場合は、これを **[過去 1 週間**] に設定できます。

    **製品: "Windows Defender"** - ウイルス対策がMicrosoft Defenderされているオペレーティング システムのみを対象とするため、"System Center Endpoint Protection" を削除しています。

    **更新プログラムの分類**: "重要なUpdates" と "定義Updates"
4. [**次へ**] を選択します。 [ **評価スケジュール** ] ページの [ **このルールの定期的なスケジュールを指定する**] で、[ **スケジュールに従ってルールを実行**する] を選択し、[ **カスタマイズ**] を選択します。
5. [ **デプロイ スケジュール** ] ページの [\*\*このデプロイのスケジュールの詳細を構成する] で、次の操作を行います。

    | インチ： | 変更： |
    | --- | --- |
    | **評価をスケジュールします**&gt;**に基づく時間** | **UTC を選択する** |
    | **ソフトウェアの使用可能時間** | **できるだけ早く**選択する |
    | **インストールの期限** | **できるだけ早く**選択する |
6. [**次へ**] を選択します。 [ **ユーザー エクスペリエンス** ] ページの [ **このデプロイのユーザー エクスペリエンスを指定する**] で、次の項目が選択されていることを確認します。

    | インチ： | 変更： |
    | --- | --- |
    | **ユーザー ビジュアル エクスペリエンス**&gt;**ユーザー通知** | **[ソフトウェア センターとすべての通知で非表示]** を選択します |
    | **期限の動作** | [**ソフトウェア更新プログラムのインストール]** を選択します |
    | **デバイス再起動の動作** | **サーバーの**選択 |
    | **Windows Embedded デバイスの書き込みフィルター処理** | [ **期限またはメンテナンス期間中に変更をコミットする] を選択します (再起動が必要)** |
7. [**次へ**] を選択します。 [ **アラート** ] ページの [ **この展開のソフトウェア更新プログラムアラート オプションの指定**] で、[ **このルールが失敗したときにアラートを生成**する] を選択し、[ **参照**] を選択し、移動して展開パッケージを選択し、[ **次へ**] を選択します。
8. 最上位の **[展開パッケージ]** ページの [ **この自動展開規則の展開パッケージの選択**] で、[ **展開パッケージの選択] を選択します**。
9. [ **ダウンロード場所] ページ**の [ **この自動展開規則のダウンロード場所を指定**する] で、[ **インターネットからソフトウェア更新プログラムをダウンロード**する] を選択し、[ **次へ**] を選択します。
10. [ **言語の選択** ] ページの [ **製品の更新言語を指定する**] の下の [ **製品**] で、必要な製品と更新プログラムの言語を指定します。
11. [**次へ**] を選択します。 [ **ダウンロード設定]** ページの [ **低速サイト境界でのクライアントのソフトウェア更新プログラムのダウンロード動作を指定**する] で、次を選択します。

    | インチ： | 変更： |
    | --- | --- |
    | **展開オプション** | **[配布ポイントからソフトウェア更新プログラムをダウンロードしてインストールする] を選択し、インストール**します |
    | **展開オプション** | **配布ポイント サイトの既定の境界グループから [ソフトウェア更新プログラムのダウンロードとインストール**] を選択します |
    | **展開オプション** | **境界グループの設定で構成されている [オンプレミスのソースよりもクラウドベースのソースを優先する] を選択すると、Microsoft update が優先ソースになります。** |
12. [**次へ**] を選択します。 [ **概要** ] ページの [ **設定の確認**] で、設定を確認します。 設定例を次の図に示します。

    [Image: 運用環境用に新しく構成された自動展開規則の構成の詳細の画面キャプチャとして表示されます。]
13. [**次へ**] を選択します。 プロセスが完了し、[ **完了]** ページが開くまで待ちます。 [ **閉じる]** を選択してプロセスを完了します。

#### 問題が発生した場合

1. **[ソフトウェア ライブラリ**] に移動します
2. [**ソフトウェア Updates**] で、[**自動展開規則**] を選択し、[**MDE-MDAV\_Security\_Intelligence\_Update\_Production**] を右クリックし、[**無効]** を選択します。 この設定を次の図に示します。

    [Image: エラーや問題が発生した場合に自動展開ルールを無効にする方法の画面キャプチャとしての方法。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-updates"} -->
## Microsoft Defenderウイルス対策セキュリティ インテリジェンスと製品の更新とサポート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates
- Summary: ロールバックとサポート オプションなど、Microsoft Defender ウイルス対策のセキュリティ インテリジェンス更新プログラム、プラットフォーム更新プログラム、エンジン更新プログラムについて説明します。

ウイルス対策Microsoft Defender最新の状態に保つことは、デバイスが新しいマルウェアや攻撃手法から保護されるようにするために重要です。 Microsoft Defenderウイルス対策が[パッシブ モード](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)で実行されている場合でも、ウイルス対策保護を更新します。 最新のエンジン、プラットフォーム、署名の日付については、「[Microsoft Defenderウイルス対策やその他の Microsoft マルウェア対策のセキュリティ インテリジェンス更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)」を参照してください。

この記事は **Windows** デバイスを対象としており、 セキュリティ インテリジェンスの更新プログラム と 製品更新プログラムに関する情報が含まれています。

最新の**セキュリティ インテリジェンスと製品バージョン**の一覧については、「[サポートされているリリースMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#microsoft-defender-antivirus-releases)」を参照してください。

### セキュリティ インテリジェンスの更新プログラム

Microsoft Defenderウイルス対策では、[クラウド提供の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus) (*Microsoft Advanced Protection Service* または *MAPS* とも呼ばれます) が使用されます。 Defender ウイルス対策は、動的セキュリティ [インテリジェンス更新プログラムを](https://www.microsoft.com/wdsi/defenderupdates)定期的にダウンロードします。 これらの更新プログラムは、通常のセキュリティ インテリジェンス更新プログラムに取って代わるわけではありません。 エンジンの更新プログラムはセキュリティ インテリジェンスの更新プログラムに含まれており、毎月リリースされます。

更新プログラムは、次の KB でリリースされます。

- Microsoft Defender ウイルス対策: KB2267602
- システムセンターエンドポイント保護:KB2461484

[クラウド提供の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus) は常にオンであり、インターネットへのアクティブな接続が必要です。 セキュリティ インテリジェンスの更新は、ポリシーを使用して構成できるスケジュールされた間隔で発生します。

### 製品の更新プログラム

Microsoft Defender ウイルス対策には、プラットフォーム更新プログラムと呼ばれる*月次更新プログラム (KB4052623)* が必要です。

更新プログラムの配布は、次のいずれかの方法で管理できます。

- [Windows Server Update Service(WSUS)](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus)
- [Microsoft Configuration Manager](https://learn.microsoft.com/ja-jp/intune/configmgr/sum/understand/software-updates-introduction)
- ネットワーク内のエンドポイントに Microsoft と Windows の更新プログラムを展開するために使用する通常の方法。
- UNC ファイル共有

詳細については、「[Microsoft Defender ウイルス対策保護更新プログラムのソースを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus)」を参照してください。

#### 製品の更新に関する重要なポイント

- 毎月の更新プログラムは段階的にリリースされ、[Windows Server Update Services](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus)に複数のパッケージが表示されます。
- 次のセクションでは、広範なリリース チャネルに含まれる変更の一覧を示します。 最新の [広範なチャネル リリース](https://definitionupdates.microsoft.com/packages?action=info)を参照してください。
- 段階的なロールアウト プロセスの詳細と次のリリースの詳細については、「[Microsoft Defender 更新プログラムの段階的なロールアウト プロセスを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout)」を参照してください。
- セキュリティ インテリジェンスの更新プログラムの詳細については、「[Microsoft Defenderウイルス対策およびその他の Microsoft マルウェア対策のセキュリティ インテリジェンス更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)」を参照してください。
- Microsoft Defenderプロセスの一覧を探している場合は、「[プロキシ サーバーのサービス URL へのアクセスを有効にする」で提供Microsoft Defender for Endpointスプレッドシートを](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment#enable-access-to-microsoft-defender-for-endpoint-service-urls-in-the-proxy-server)参照してください。 このシートには、ネットワークが接続できる必要があるサービスとその関連 URL も一覧表示されます。
- [エンドポイント DLP](https://learn.microsoft.com/ja-jp/purview/endpoint-dlp-getting-started) や[デバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-report)などの他の保護機能が実行中のプロセスをアクティブに監視している場合、プラットフォームの更新を一時的に延期できます。 プラットフォームの更新は、再起動後、または監視されているすべてのサービスが停止したときに再試行されます。
- **Microsoft Configuration Manager/Windows Server Update Services** (ConfigMgr/WSUS) カタログのカテゴリ **Microsoft Defender for Endpoint**には、`MSSense`の更新プログラムが含まれていますサービスを[KB5005292](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5005292)します。 KB5005292には、Microsoft Defender for Endpoint **エンドポイントの検出と応答** (EDR) センサーの更新と修正が含まれています。 詳細については、「[EDR センサーの更新プログラムMicrosoft Defender for Endpoint](https://support.microsoft.com/servicing/management-tools/microsoft-defender/update/microsoft-defender-for-endpoint-update-for-edr-sensor)」と[「Windows Microsoft Defender for Endpointの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#windows-releases)」を参照してください。

#### 以前のバージョンの更新プログラム: テクニカル アップグレード サポートのみ

新しいパッケージ バージョンがリリースされた後、以前の 2 つのバージョンのサポートはテクニカル アップグレードのサポートのみに削減されます。 以前のバージョンの詳細については、「[Microsoft Defenderウイルス対策更新プログラム: 技術アップグレード サポートの以前のバージョン](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support)」を参照してください。

### Microsoft Defenderウイルス対策プラットフォームとエンジンのサポート

プラットフォームとエンジンの更新プログラムは、毎月提供されます。 完全にサポートするには、最新のプラットフォームとエンジンの更新プログラムを最新の状態に保ちます。 サポート構造は動的であり、最新のプラットフォームとエンジン バージョンの可用性に基づいて 2 つのフェーズがあります。

- **セキュリティと重要なUpdatesサービス フェーズ** - 最新のプラットフォームとエンジンバージョンを実行する場合、マルウェア対策プラットフォームに対するセキュリティ更新プログラムと重大更新プログラムの両方を受け取る資格があります。
- **テクニカル アップグレード サポート (のみ) フェーズ** - 新しいプラットフォームとエンジンのバージョンがリリースされた後、古いバージョン (N-2) のサポートは [テクニカル アップグレード サポートのみに](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support)減ります。 N-2 より古いプラットフォームとエンジンのバージョンはサポートされなくなりました。 Windows 10 リリース バージョン (Windows 10 リリースに含まれるプラットフォーム バージョンを参照) から最新のプラットフォーム バージョンへのアップグレードについては、引き続きテクニカル アップグレード サポートが提供されます。

テクニカル アップグレード サポート (のみ) フェーズでは、商用上妥当なサポート インシデントは、Microsoft カスタマー サービス & サポートと Microsoft のマネージド サポート オファリング (Premier サポートなど) を通じて提供されます。 サポート インシデントでさらなるガイダンスのために開発へのエスカレーションが必要な場合、セキュリティ以外の更新プログラムが必要な場合、またはセキュリティ更新プログラムが必要な場合は、最新のプラットフォーム バージョンまたは中間更新プログラムにアップグレードするように求められます。

注:

ウイルス対策プラットフォーム更新プログラムMicrosoft Defender手動で展開する場合、またはスクリプトまたは Microsoft 以外の管理製品を使用してウイルス対策プラットフォーム更新プログラムMicrosoft Defender展開する場合は、最新バージョンのプラットフォーム更新プログラム (N-2) がインストールされる前に`4.18.2001.10`からバージョン がインストールされていることを確認してください。

### 更新プログラムをインストールする方法

最新のセキュリティ インテリジェンスとウイルス対策エンジンの更新プログラムをインストールするには、次のいずれかの方法を使用できます。

- Windows Update（ウィンドウズの更新機能）
- Windows Update サーバー (WSUS)
- ソフトウェア更新ポイント (SUP)
- [ファイル サーバー](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus)
- Windows セキュリティ アプリ: [Windows セキュリティ アプリのMicrosoft Defenderウイルス対策に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-security-center-antivirus)参照してください。
- [MpCmdRun コマンド ライン ユーティリティ](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus):

    1. 管理者特権のコマンド プロンプト ([ **管理者として実行**] を選択して開いたコマンド プロンプト ウィンドウ) で、次のコマンドを実行します。

        ヒント

        このコマンドは、ディレクトリを&lt;の&gt;antimalware プラットフォーム バージョン`%ProgramData%\Microsoft\Windows Defender\Platform\<antimalware platform version>`の最新バージョンに変更します。 そのパスが存在しない場合は、 `%ProgramFiles%\Windows Defender`に移動します。

        ```dos
        (set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1
        ```
    2. 次のいずれかのコマンドを実行します：

        ```dos
        MpCmdRun.exe -SignatureUpdate
        
        MpCmdRun.exe -SignatureUpdate -UNC \\FileServer\ShareName
        
        MpCmdRun.exe -SignatureUpdate -MMPC
        ```

    詳細については、「[Microsoft Defender ウイルス対策保護更新プログラムのソースを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus)」を参照してください。

最新のプラットフォーム更新プログラムを取得するには、次のいずれかの方法を使用できます。

- Windows Update（ウィンドウズの更新機能）
- Windows Update サーバー (WSUS)
- ソフトウェア更新ポイント (SUP)
- Windows セキュリティ アプリ: [Windows セキュリティ アプリのMicrosoft Defenderウイルス対策に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-security-center-antivirus)参照してください
- [Windows Update カタログ](https://www.catalog.update.microsoft.com/Search.aspx?q=KB4052623)

### 更新プログラムをロールバックする方法

更新後に問題が発生した場合は、以前のバージョンまたは受信トレイのバージョンにロールバックできます。

| シナリオ | command |
| --- | --- |
| セキュリティ インテリジェンスの更新を以前のバージョンまたは元の受信トレイ バージョンにロールバックする | `MpCmdRun.exe -RemoveDefinitions -All` |
| エンジンのバージョンを以前のバージョンにロールバックする | `MpCmdRun.exe -RemoveDefinitions -Engine` |
| 動的にダウンロードされたセキュリティ インテリジェンス更新プログラムのみを削除する | `MpCmdRun.exe -RemoveDefinitions -DynamicSignatures` |
| プラットフォームの更新プログラムを以前のバージョンにロールバックする | `MpCmdRun.exe -RevertPlatform` |
| オペレーティング システムに付属のバージョンに更新プログラムをロールバックする (`%ProgramFiles%\Windows Defender`) | `MpCmdRun.exe -ResetPlatform` |

詳細については、「[MpCmdRun コマンド ライン ツールを使用してMicrosoft Defenderウイルス対策を構成および管理する」を参照](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus)してください。

### Windows 10 リリースに含まれるプラットフォームのバージョン

次の表は、最新のWindows 10 リリースに付属しているMicrosoft Defenderウイルス対策プラットフォームとエンジンのバージョンを示しています。

| Windows 10 リリース | プラットフォームのバージョン | エンジンのバージョン | サポート フェーズ |
| --- | --- | --- | --- |
| 2004年(20H1/20H2) | `4.18.1909.6` | `1.1.17000.2` | テクニカル アップグレード サポート (のみ) |
| 1909年(19H2) | `4.18.1902.5` | `1.1.16700.3` | テクニカル アップグレード サポート (のみ) |
| 1903年(19H1) | `4.18.1902.5` | `1.1.15600.4` | テクニカル アップグレード サポート (のみ) |
| 1809年(RS5) | `4.18.1807.5` | `1.1.15000.2` | テクニカル アップグレード サポート (のみ) |
| 1803年(RS4) | `4.13.17134.1` | `1.1.14600.4` | テクニカル アップグレード サポート (のみ) |
| 1709年(RS3) | `4.12.16299.15` | `1.1.14104.0` | テクニカル アップグレード サポート (のみ) |
| 1703年(RS2) | `4.11.15603.2` | `1.1.13504.0` | テクニカル アップグレード サポート (のみ) |
| 1607年(RS1) | `4.10.14393.3683` | `1.1.12805.0` | テクニカル アップグレード サポート (のみ) |

Windows 10 リリース情報については、「[Windows ライフサイクル ファクト シート」](https://learn.microsoft.com/ja-jp/lifecycle/faq/windows)」を参照してください。

注:

- Windows Server 2016 RS1 と同じプラットフォーム バージョンが付属しており、同じサポート フェーズ (テクニカル アップグレード サポート (のみ) に該当します。
- Windows Server 2019 には、RS5 と同じプラットフォーム バージョンが付属しており、同じサポート フェーズ (技術アップグレード サポート (のみ) に該当します。

### 展開イメージのサービスと管理 (DISM) の更新

保護のギャップを回避するには、最新のウイルス対策とマルウェア対策の更新プログラムを使用して OS のインストール イメージを最新の状態に保ちます。 Updatesは次の目的で使用できます。

- Windows 10と 11 (Enterprise、Pro、Home の各エディション)
- Windows Server 2012 R2 以降
- Azure Stack HCI OS バージョン 23H2 以降
- WIM ファイルと VHD(x) ファイル

Updatesは、x86、x64、および Arm64 Windows アーキテクチャ向けにリリースされています。

詳細については、「[Windows オペレーティング システムのインストール イメージ用の Microsoft Defender 更新プログラム](https://support.microsoft.com/servicing/Management-Tools/microsoft-defender/update/microsoft-defender-update-for-windows-operating-system-installation-images)」を参照してください。

新しいパッケージ バージョンがリリースされると、以前の 2 つのバージョンのサポートはテクニカル サポートのみに縮小されます。 以前のバージョンの一覧を表示するには、「 [以前の DISM 更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support#previous-dism-updates-no-longer-supported)」を参照してください。

#### 1.431.97.0

- Defender バージョン: `1.431.97.0`
- セキュリティ インテリジェンスのバージョン: `1.431.97.0`
- プラットフォームのバージョン: `4.18.25050.5`
- エンジンのバージョン: `1.25050.6`

##### 1.431.97.0 の修正

- なし

##### 1.431.97.0 追加情報

- なし

#### 1.431.54.0

- Defender バージョン: `1.431.54.0`
- セキュリティ インテリジェンスのバージョン: `1.431.54.0`
- プラットフォームのバージョン: `4.18.25050.5`
- エンジンのバージョン: `1.25050.2`

##### 1.431.54.0 の修正

- なし

##### 1.431.54.0 追加情報

- なし

#### 1.429.122.0

- Defender バージョン: `1.429.122.0`
- セキュリティ インテリジェンスのバージョン: `1.429.122.0`
- プラットフォームのバージョン: `4.18.25040.2`
- エンジンのバージョン: `1.25040.1`

##### 1.429.122.0 の修正

- なし

##### 1.429.122.0 追加情報

- なし
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-using-powershell"} -->
## PowerShell を使用してMicrosoft Defenderウイルス対策を評価する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-using-powershell
- Summary: すべての規模の企業は、このガイドを使用して、PowerShell を使用して Windows の Microsoft Defender ウイルス対策によって提供される保護を評価およびテストできます。

Windows 10以降およびWindows Server 2016以降では、Microsoft Defenderウイルス対策とエクスプロイト保護の次世代保護機能を使用できます。

以降のセクションでは、Microsoft Defenderウイルス対策とエクスプロイト保護の主要な保護機能を有効にしてテストする方法について説明します。

評価 [版 PowerShell スクリプト](https://aka.ms/wdeppscript) を使用してこれらの機能を構成することをお勧めしますが、この記事で説明されているように、各機能を個別に有効にできます。

エンドポイント保護の製品とサービスの詳細については、次のリソースを参照してください。

- [次世代保護の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/next-generation-protection)
- [Windows の Microsoft Defender ウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)
- [Windows Server 上の Microsoft Defender ウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows-server-configure)
- [エクスプロイトからデバイスを保護する](https://learn.microsoft.com/ja-jp/defender-endpoint/exploit-protection)

Microsoft Defenderウイルス対策による検出に関する質問がある場合、または検出が見つからない場合は、ファイルを Microsoft に送信できます。 詳細については、「[分析のためにファイルを送信する](https://learn.microsoft.com/ja-jp/defender-xdr/submission-guide)」を参照してください。

### PowerShell を使用して機能を有効にする

このガイドでは、保護を評価するために使用する必要がある機能を構成する[Microsoft Defenderウイルス対策コマンドレット](https://learn.microsoft.com/ja-jp/powershell/module/defender/)について説明します。

管理者特権の PowerShell セッション ([ **管理者として実行**] を選択して開いた PowerShell ウィンドウ) でこれらのコマンドレットを使用します。

変更を加える前に、次の方法の 1 つまたは両方を使用して、すべての設定の現在の状態を表示して記録する必要があります。

- [Get-MpPreference コマンドレットを](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mppreference)使用します。
- PowerShell ギャラリーから [DefenderEval](https://www.powershellgallery.com/packages/DefenderEval/) モジュールをインストールし、**Get-DefenderEvaluationReport** コマンドレットを使用します。

Microsoft Defenderウイルス対策では、[検出に標準の Windows 通知が](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus)使用されます。 [Microsoft Defenderウイルス対策アプリで検出を確認](https://learn.microsoft.com/ja-jp/defender-endpoint/review-scan-results-microsoft-defender-antivirus)することもできます。

Windows イベント ログには、検出イベントとエンジン イベントも記録されます。 詳細については、「[イベント ログとエラー コードを確認して、Microsoft Defenderウイルス対策に関する問題のトラブルシューティングを行う](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus)」を参照してください。

### PowerShell を使用してクラウド保護機能を構成する

Standard定義の更新には、準備と配信に数時間かかることがあります。 クラウドで提供される保護サービスは、更新されたマルウェア保護を数秒で提供できます。 詳細については、「[クラウド保護とウイルス対策のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)」を参照してください。

- **ほぼ瞬時に保護し、保護を強化するために、Microsoft Defender クラウドを有効にします**。

    ```powershell
    Set-MpPreference -MAPSReporting Advanced
    ```
- **グループ保護を強化するためにサンプルを自動的に送信します**。

    ```powershell
    Set-MpPreference -SubmitSamplesConsent Always
    ```
- **クラウドを常に使用して、数秒以内に新しいマルウェアをブロックします**。

    ```powershell
    Set-MpPreference -DisableBlockAtFirstSeen 0
    ```
- **ダウンロードしたすべてのファイルと添付ファイルをスキャンします**。

    ```powershell
    Set-MpPreference -DisableIOAVProtection 0
    ```
- **クラウド ブロック レベルを [高] に設定**します。

    ```powershell
    Set-MpPreference -CloudBlockLevel High
    ```
- **クラウド ブロックのタイムアウトを 1 分に設定**します。

    ```powershell
    Set-MpPreference -CloudExtendedTimeout 50
    ```

### PowerShell を使用して常時接続保護を有効にする (リアルタイム スキャン)

Microsoft Defenderウイルス対策は、Windows がファイルを確認するときにファイルをスキャンし、実行中のプロセスで悪意のある動作 (既知または疑わしい) を監視します。 ウイルス対策エンジンが悪意のあるアクティビティを検出した場合、エンジンはプロセスまたはファイルの実行を直ちにブロックします。 動作、ヒューリスティック、リアルタイムの保護オプションの詳細については、「 [動作、ヒューリスティック、およびリアルタイム保護の構成](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-protection-features-microsoft-defender-antivirus)」を参照してください。

- **既知のマルウェア アクティビティのファイルとプロセスを常に監視します**。

    ```powershell
    Set-MpPreference -DisableRealtimeMonitoring 0
    ```
- \*\*脅威と見なされないファイルでも、実行中のプログラムでの既知のマルウェアの動作を常に監視します。

    ```powershell
    Set-MpPreference -DisableBehaviorMonitoring 0
    ```
- **スクリプトが表示または実行されたらすぐにスキャン**します。

    ```powershell
    Set-MpPreference -DisableScriptScanning 0
    ```
- **リムーバブル ドライブが挿入またはマウントされたらすぐにスキャン**します。

    ```powershell
    Set-MpPreference -DisableRemovableDriveScanning 0
    ```

### PowerShell を使用して望ましくない可能性のあるアプリケーション保護を有効にする

[望ましくない可能性のあるアプリケーション](https://learn.microsoft.com/ja-jp/defender-endpoint/detect-block-potentially-unwanted-apps-microsoft-defender-antivirus) は、従来は悪意のあるものとして分類されていないファイルやアプリです。 アプリの種類は次のとおりです。

- Microsoft 以外のインストーラー。
- 広告の挿入を行うアプリ。
- 一部の種類のブラウザー ツール バー。

**グレーウェア、アドウェア、およびその他の望ましくない可能性のあるアプリがインストールされないようにします**。

```powershell
Set-MpPreference -PUAProtection Enabled
```

### PowerShell を使用して電子メールとアーカイブのスキャンを構成する

Microsoft Defenderウイルス対策を設定すると、特定の種類の電子メール ファイルとアーカイブ ファイル (.zip ファイルなど) が Windows に表示されたときに自動的にスキャンされます。 詳細については、「[Microsoft Defenderでのマネージド メール スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus)」を参照してください。

**電子メール ファイルとアーカイブをスキャン**する:

```powershell
Set-MpPreference -DisableArchiveScanning 0 -DisableEmailScanning 0
```

### 製品と保護の更新プログラムを管理する

通常、Windows update から 1 日に 1 回Microsoft Defenderウイルス対策更新プログラムを取得します。 次のオプションを設定し、更新プログラムを[管理するMicrosoft Configuration Manager、グループ ポリシー、またはMicrosoft Intuneを確保することで、更新頻度を](https://learn.microsoft.com/ja-jp/defender-endpoint/deploy-manage-report-microsoft-defender-antivirus)増やすことができます。

- **毎日署名を更新する (既定値)**:

    ```powershell
    Set-MpPreference -SignatureUpdateInterval
    ```
- **スケジュールされたスキャンを実行する前に署名を更新**します。

    ```powershell
    Set-MpPreference -CheckForSignaturesBeforeRunningScan 1
    ```

### PowerShell を使用して高度な脅威軽減機能を構成する

Exploit Protection には、脆弱なテクノロジに対する既知の悪意のある動作や攻撃からデバイスを保護するのに役立つ機能が用意されています。 フォルダー アクセスの制御 (CFA) は、信頼されていないアプリがそれらの場所に書き込まれるのを防ぐことで、特定のフォルダー内の機密データを保護します。

- **悪意のある疑わしいアプリ (ランサムウェアなど) が、[フォルダー アクセス制御 (CFA](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-overview)) を使用して保護されたフォルダーに変更を加えないように**します。

    ```powershell
    Set-MpPreference -EnableControlledFolderAccess Enabled
    ```
- **[ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection)を使用して、既知の不適切な IP アドレスやその他のネットワーク接続への接続をブロック**します。

    ```powershell
    Set-MpPreference -EnableNetworkProtection Enabled
    ```
- **[Exploit Protection](https://learn.microsoft.com/ja-jp/defender-endpoint/exploit-protection) を使用して、標準的な軽減策のセットを適用します**。

    ```powershell
    Invoke-WebRequest https://demo.wd.microsoft.com/Content/ProcessMitigation.xml -OutFile ProcessMitigation.xml
    
    Set-ProcessMitigation -PolicyFilePath ProcessMitigation.xml
    ```
- **[攻撃面の縮小 (ASR) ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)を使用して、既知の悪意のある攻撃ベクトルをブロックします**。

    重要

    通常、テストを行わずに[ブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules) モードまたは**警告**モードで**標準の保護規則**を有効にすることができます。 監査 **モードで** 他の ASR ルールをテストしてから、[ **ブロック** ] または [ **警告** ] モードに切り替える必要があります。 詳細については、 [ASR ルールのデプロイ ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment)を参照してください。

    ```powershell
    Add-MpPreference -AttackSurfaceReductionRules_Ids 56a863a9-875e-4185-98a7-b882c64b5ce5,9e6c4e1f-7d60-472f-ba1a-a39ef669e4b2,e6db77e5-3df2-4cf1-b95a-636979351e5b -AttackSurfaceReductionRules_Actions Enabled,Enabled,Enabled
    
    Add-MpPreference -AttackSurfaceReductionRules_Ids 01443614-cd74-433a-b99e-2ecdc07bfc25,26190899-1602-49e8-8b27-eb1d0a1ce869 ,33ddedf1-c6e0-47cb-833e-de6133960387,3b576869-a4ec-4529-8536-b80a7769e899,5beb7efe-fd9a-4556-801d-275e5ffc04cc,75668c1f-73b5-4cf0-bb93-3ecf5cb7cc84,7674ba52-37eb-4a4f-a9a1-f0f9a1619a2c,92e97fa1-2edf-4476-bdd6-9dd0b4dddc7b,b2b3f03d-6a65-4f7b-a9c7-1c7ef74a9ba4,be9ba2d9-53ea-4cdc-84e5-9b1eeee46550,c1db55ab-c21a-4637-bb3f-a12568109d35,d1e49aac-8f56-4280-b9ba-993a6d77406c,d3e037e1-3eb8-44c8-a917-57927947596d,d4f940ab-401b-4efc-aadc-ad5f3c50688a,a8f5898e-1dc8-49a9-9878-85004b8a61e6,c0033c00-d16d-4114-a5a0-dc9b3a7d2ceb -AttackSurfaceReductionRules_Actions AuditMode,AuditMode,AuditMode,AuditMode,AuditMode,AuditMode,AuditMode,AuditMode,AuditMode,AuditMode,AuditMode,AuditMode,AuditMode,AuditMode,AuditMode,AuditMode
    ```

#### 改ざん防止を有効にする

改ざん防止は、セキュリティ設定に対する未承認の変更を防ぎます。 改ざん防止の構成の詳細については、「改ざん防止を [構成または管理する方法](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)」を参照してください。

##### Cloud Protection ネットワーク接続を確認する

Cloud Protection は、Microsoft Defender ウイルス対策のクラウド提供の保護サービスです。 次の手順を実行して、侵入テスト中に Cloud Protection ネットワーク接続が機能していることを確認することが重要です。

管理者特権のコマンド プロンプト ([ **管理者として実行**] を選択して開いたコマンド プロンプト ウィンドウ) で、次のコマンドを実行します。

ヒント

最初のコマンドは、ディレクトリを &lt; の最新バージョンの &gt;antimalware プラットフォーム バージョン`%ProgramData%\Microsoft\Windows Defender\Platform\<antimalware platform version>`に変更します。 そのパスが存在しない場合は、 `%ProgramFiles%\Windows Defender`に移動します。

```dos
(set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1

MpCmdRun.exe -ValidateMapsConnection
```

詳細については、「[MpCmdRun コマンド ライン ツールを使用してMicrosoft Defenderウイルス対策を構成および管理する」を参照](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus)してください。

### ワンクリックで実行できる Microsoft Defender オフライン スキャン

Microsoft Defenderオフライン スキャンは、通常のオペレーティング システム以外の専用環境にマシンを起動できる特殊なツールです。 これは、ルートキットなどの強力なマルウェアに対して特に有用です。

詳細については、「[オフラインMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-offline)」を参照してください。

**通知を使用して、特殊なマルウェア除去環境でデバイスを起動できることを確認**します。

```powershell
Set-MpPreference -UILockdown 0
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-windows"} -->
## Windows でのMicrosoft Defenderウイルス対策の概要 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows
- Summary: Microsoft Defenderウイルス対策、組み込みのマルウェア対策、ウイルス対策保護を管理、構成、および使用する方法について説明します。

Microsoft Defender ウイルス対策は、Windows 10 と Windows 11、および Windows Server のバージョンで利用できます。

Microsoft Defender ウイルス対策は、Microsoft Defender for Endpoint の次世代保護の主要コンポーネントです。 この保護は、機械学習、ビッグデータ分析、脅威耐性に関する詳細な調査、Microsoft のクラウド インフラストラクチャを組み合わせて、組織内のデバイス (または、エンドポイント) を保護します。 Windows Defender ウイルス対策は Windows に組み込まれており、Microsoft Defender for Endpoint と連携して、デバイスとクラウドを保護します。

ヒント

この記事と併せて「[セキュリティ アナライザーのセットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268522)」を参照して、ベスト プラクティスを確認し、防御を強化し、コンプライアンスを強化し、自信を持ってサイバーセキュリティ環境をナビゲートする方法について学習できます。 環境に基づいてカスタマイズされたエクスペリエンスを実現するには、Microsoft 365 管理センターの「[セキュリティ アナライザー自動セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268615)」にアクセスできます。

### 前提条件

#### サポートされるオペレーティング システム

- Windows

### Microsoft Defenderウイルス対策機能

Microsoft Defenderウイルス対策は、事前に定義されたパターンに適合しないマルウェアの保護レイヤーである異常検出を提供します。 異常検出は、インターネットからダウンロードされたプロセス作成イベントまたはファイルを監視します。 機械学習とクラウドによる保護を通じて、Microsoft Defenderウイルス対策は攻撃者の一歩先を行くことができます。 異常検出は既定でオンであり、[電子Windows アプリの 3CX セキュリティ アラート](https://www.3cx.com/blog/news/desktopapp-security-alert/)などの攻撃をブロックするのに役立ちます。 Microsoft Defenderウイルス対策は、攻撃が VirusTotal に登録される 4 日前に、このマルウェアのブロックを開始しました。

最新のマルウェアには最新のソリューションが必要です。 2015 年、Microsoft Defender ウイルス対策は、機械学習、応用科学、人工知能などの予測テクノロジを使用するモデルに静的な署名ベースのエンジンを使用しないように移行しました。この切り替えは、進化し続ける今日のマルウェア環境の複雑さから組織を安全に保つために必要なものです。

Microsoft Defenderウイルス対策は、ほぼ全てのマルウェアを一目で(ミリ秒単位で) ブロックできます。

オンラインとオフラインの両方のシナリオで動作するようにウイルス対策ソリューションを設計しました。 オフライン シナリオの場合、Intelligence Security Graph の最新の動的インテリジェンスは、1 日を通して定期的にエンドポイントにプロビジョニングされます。 クラウドに接続すると、リアルタイム インテリジェンスが [インテリジェント セキュリティ グラフ](https://www.microsoft.com/security/blog/2018/04/17/connect-to-the-intelligent-security-graph-using-a-new-api/)から提供されます。

Microsoft Defenderウイルス対策は、脅威が実行を開始した場合でも、その動作とプロセス ツリーに基づいて脅威を停止することもできます。 このような攻撃の一般的な例として、ファイルレス マルウェアがあります。 Microsoft の次世代保護機能は連携して、異常な動作に基づいてマルウェアを特定してブロックします。 詳細については、「 [動作のブロックと封じ込め](https://learn.microsoft.com/ja-jp/defender-endpoint/behavioral-blocking-containment)」を参照してください。

### 他のウイルス対策製品との互換性

デバイスで Microsoft 以外のウイルス対策/マルウェア対策製品を使用している場合は、Microsoft 以外のウイルス対策ソリューションと共にパッシブ モードでMicrosoft Defenderウイルス対策を実行できる場合があります。 使用するオペレーティング システムと、デバイスが Defender for Endpoint にオンボードされているかどうかによって異なります。 詳細については、「[Microsoft Defender ウイルス対策互換性](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)」を参照してください。

### Microsoft Defenderウイルス対策のプロセスとサービス

次の表は、ウイルス対策のプロセスとサービスMicrosoft Defenderまとめたものです。 Windows のタスク マネージャーで表示できます。

| プロセスまたはサービス | 状態を表示する場所 |
| --- | --- |
| **Microsoft Defender ウイルス対策コア サービス**(`MdCoreSvc`) | - **[プロセス** ] タブ: `Antimalware Core Service`<br>- **[詳細** ] タブ: `MpDefenderCoreService.exe`<br>- [**サービス**] タブ:`Microsoft Defender Core Service` |
| **Microsoft Defender ウイルス対策サービス**(`WinDefend`) | - **[プロセス** ] タブ: `Antimalware Service Executable`<br>- **[詳細** ] タブ: `MsMpEng.exe`<br>- [**サービス**] タブ:`Microsoft Defender Antivirus` |
| **Microsoft Defenderウイルス対策ネットワークリアルタイム検査サービス**(`WdNisSvc`) | - **[プロセス** ] タブ: `Microsoft Network Realtime Inspection Service`<br>- **[詳細** ] タブ: `NisSrv.exe`<br>- [**サービス**] タブ:`Microsoft Defender Antivirus Network Inspection Service` |
| **Microsoft Defenderクリップボード保護** | - **[プロセス** ] タブ: N/A<br>- **[詳細** ] タブ: `DefenderSessionHelper.exe`<br>- [**サービス**] タブ: N/A |
| **Microsoft Defender ウイルス対策コマンド ライン ユーティリティ** | - **[プロセス** ] タブ: N/A<br>- **[詳細** ] タブ: `MpCmdRun.exe`<br>- [**サービス**] タブ: N/A |
| **Microsoft セキュリティ クライアント ポリシー構成ツール** | - **[プロセス** ] タブ: N/A<br>- **[詳細** ] タブ: `ConfigSecurityPolicy.exe`<br>- [**サービス**] タブ: N/A |

Microsoft Defender Core サービスの詳細については、「[Microsoft Defender Core サービスの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-core-service-overview)」を参照してください。

[Microsoft Endpoint Data Loss Prevention](https://learn.microsoft.com/ja-jp/purview/endpoint-dlp-getting-started) (Endpoint DLP) の場合、次の表はプロセスとサービスをまとめたものです。 Windows のタスク マネージャーで表示できます。

| プロセスまたはサービス | 状態を表示する場所 |
| --- | --- |
| **Microsoft Endpoint DLP サービス**(`MDDlpSvc`) | - **[プロセス** ] タブ: `MpDlpService.exe`<br>- **[詳細** ] タブ: `MpDlpService.exe`<br>- [**サービス**] タブ:`Microsoft Data Loss Prevention Service` |
| **Microsoft Endpoint DLP コマンド ライン ユーティリティ** | - **[プロセス** ] タブ: N/A<br>- **[詳細** ] タブ: `MpDlpCmd.exe`<br>- [**サービス**] タブ: N/A |

### アクティブ モード、パッシブ モード、および無効モードの比較

次の表は、Microsoft Defender ウイルス対策がアクティブ モード、パッシブ モード、または無効である場合に期待される内容を示しています。

| モード | 何が起こるか |
| --- | --- |
| アクティブ モード | アクティブ モードでは、Microsoft Defender ウイルス対策はデバイス上の主要なウイルス対策アプリとして使用されます。 ファイルがスキャンされ、脅威が修正され、検出された脅威が組織のセキュリティ レポートと Windows セキュリティ アプリに一覧表示されます。 |
| パッシブ モード | パッシブ モードでは、Microsoft Defenderウイルス対策はデバイス上のプライマリ ウイルス対策アプリとして使用されません。 Filesがスキャンされ、検出された脅威が報告されますが、脅威はMicrosoft Defenderウイルス対策によって修復されません。 **重要**: Microsoft Defender ウイルス対策は、Microsoft Defender for Endpoint にオンボードされているエンドポイントでのみパッシブ モードで実行できます。 「[Microsoft Defender ウイルス対策をパッシブ モードで実行するための要件](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility#requirements-for-microsoft-defender-antivirus-to-run-in-passive-mode)」を参照してください。 |
| 無効またはアンインストール済み | 無効またはアンインストールした場合、Microsoft Defenderウイルス対策は使用されません。 Filesはスキャンされず、脅威は修復されません。 一般に、Microsoft Defenderウイルス対策を無効またはアンインストールすることはお勧めしません。 |

詳細については、「[Microsoft Defender ウイルス対策互換性](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)」を参照してください。

### デバイス上の Microsoft Defender ウイルス対策の状態を確認する

Windows セキュリティ アプリや Windows PowerShell などのいくつかの方法のいずれかを使用して、デバイス上の Microsoft Defender ウイルス対策の状態を確認できます。

重要

[プラットフォーム バージョン 4.18.2208.0 以降](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#microsoft-defender-antivirus-releases): サーバーがMicrosoft Defender for Endpointにオンボードされている場合、"Windows Defender をオフにする" [グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp#update-endpoint-protection-configuration)設定によって、Windows Server 2012 R2 以降の Windows Defender ウイルス対策が完全に無効にされなくなります。 代わりに、パッシブ モードに配置します。 さらに、 [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) 機能を使用すると、アクティブ モードに切り替えることができますが、パッシブ モードには切り替えできません。

- Microsoft Defender for Endpointにオンボードする前に "Windows Defender をオフにする" が既に設定されている場合、変更はなく、Defender ウイルス対策は無効のままです。
- Defender ウイルス対策をパッシブ モードに切り替えるには、オンボーディング前に無効になっていた場合でも、値  で `1` を適用できます。 アクティブ モードにするには、代わりにこの値を `0` に切り替えます。

改ざん防止が有効になっている場合の`ForceDefenderPassiveMode`の変更されたロジックを理解する: Microsoft Defenderウイルス対策がアクティブ モードに切り替えると、改ざん防止によって、`ForceDefenderPassiveMode`が `1` に設定されている場合でも、改ざん防止によってパッシブ モードに戻されなくなります。

#### Windows セキュリティ アプリを使用して、Microsoft Defender ウイルス対策の状態を確認する

1. Windows デバイスで、**[スタート]** メニューを選択し、`Security` の入力を開始します。 次に、結果で Windows セキュリティ アプリを開きます。
2. **[ウイルスと脅威の防止]** を選択します。
3. **[自分を保護している人]** の下の **[プロバイダーの管理]** を選択します。

[セキュリティ プロバイダー] ページに、ウイルス対策/マルウェア対策ソリューションの名前が表示されます。

#### PowerShell を使用して Microsoft Defender ウイルス対策の状態を確認する

1. **[スタート]** メニューを選択し、`PowerShell` の入力を開始します。 次に、結果で Windows PowerShell を開きます。
2. 「`Get-MpComputerStatus`」と入力します。
3. 結果のリストで、**AMRunningMode** 行を確認します。

    - **通常**は、Microsoft Defender ウイルス対策がアクティブ モードで実行されていることを意味します。
    - **パッシブ モード**は、Microsoft Defenderウイルス対策が実行されているが、デバイス上の主要なウイルス対策/マルウェア対策製品ではないことを意味します。 パッシブ モードは、Microsoft Defender for Endpoint にオンボードされており、特定の要件を満たすデバイスでのみ使用できます。 詳細については、「[Microsoft Defender ウイルス対策をパッシブ モードで実行するための要件](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility#requirements-for-microsoft-defender-antivirus-to-run-in-passive-mode)」を参照してください。
    - **EDR ブロック モード**は、Microsoft Defender ウイルス対策が実行されており、Microsoft Defender for Endpoint の機能である[ブロック モードでのエンドポイントの検知と応答 (EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode) が有効になっていることを意味します。 **ForceDefenderPassiveMode** レジストリ キーを確認します。 値が 0 の場合は、通常モードで実行されます。それ以外の場合は、パッシブ モードで実行されます。
    - **SxS パッシブ モード**は、Microsoft Defenderウイルス対策が別のウイルス対策/マルウェア対策製品と共に実行されていることを意味し、[限定的な定期的なスキャンが使用されます](https://learn.microsoft.com/ja-jp/defender-endpoint/limited-periodic-scanning-microsoft-defender-antivirus)。

ヒント

Get-MpComputerStatus PowerShell コマンドレットの詳細については、リファレンス記事 [Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus) を参照してください。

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

### ウイルス対策/マルウェア対策プラットフォームの更新プログラムを入手する

Microsoft Defenderウイルス対策 (またはウイルス対策/マルウェア対策ソリューション) を最新の状態に保つことが重要です。 Microsoft は定期的な更新プログラムをリリースして、デバイスが、新しいマルウェアや攻撃手法から保護する最新のテクノロジを備えていることを確認します。 詳細については、「[Microsoft Defender ウイルス対策の更新プログラムの管理とベースラインの適用](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。

ヒント

- 他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

    - [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
    - [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
    - [Intune 向け Microsoft Defender ウイルス対策の macOS のウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
    - [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
    - [Linux における Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
    - [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
    - [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
- 最新のMicrosoft Defenderウイルス対策プラットフォームまたはエンジンの更新プログラムをインストールした後、特定のレジストリ エントリが自動的に更新されないことがあります。 レジストリに現在のバージョンが確実に反映されるようにするには、管理者は、レジストリ **エディター (regedit)** またはサポートされているデプロイ スクリプトを使用して、関連するレジストリ キーを手動で確認して更新する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-antivirus-windows-server-configure"} -->
## Windows Server で Microsoft Defender ウイルス対策を構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows-server-configure
- Summary: Windows Server 2016 以降および HCI OS バージョン 23H2 以降Azure Stack Microsoft Defenderウイルス対策を有効にして構成する方法について説明します。

既定では、Microsoft Defender ウイルス対策がインストールされ、Windows Server 2016 以降で機能します。 Windows Server 2012 R2 の場合、Microsoft Defender ウイルス対策は、[最新の統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用してデバイスがMicrosoft Defender for Endpointにオンボードされた後にのみインストールされます。

この記事の手順を使用して、ユーザー インターフェイスの有効化、ウイルス対策Microsoft Defenderインストールまたは再インストール、Microsoft Defenderウイルス対策が実行されていることを確認し、マルウェア対策セキュリティ インテリジェンスを更新します。 Windows Serverで非Microsoftウイルス対策ソリューションを使用する場合は、Microsoft Defenderウイルス対策をパッシブ モードに設定することもできます。

### 前提条件

#### サポートされるオペレーティング システム

- Windows Server 2016 以降
- Windows Server 2012 R2 (Microsoft Defender for Endpoint が必要)
- Azure Stack HCI OS バージョン 23H2 以降

### Windows Server 2016で Microsoft Defender ウイルス対策ユーザー インターフェイスを有効にする

ユーザー インターフェイスは必要ありません。PowerShell、グループ ポリシー、またはその他の方法を使用して、Microsoft Defenderウイルス対策を管理できます。 Windows Server 2016、組織がユーザー インターフェイスを使用する場合は、次のいずれかの手順を使用して追加します。 ユーザー インターフェイスには、デスクトップ エクスペリエンスのインストール オプションが必要です。Server Core では使用できません。

Note

Windows Server 2019以降のデスクトップ エクスペリエンス インストール オプションでは、Windows セキュリティ アプリはオペレーティング システムの一部であり、オンまたはオフにできる別の機能としてインストールされません。

#### PowerShell を使用してユーザー インターフェイスを有効にする

Windows Server 2016に Microsoft Defender ウイルス対策ユーザー インターフェイスをインストールするには、管理者特権の PowerShell セッション ([**管理者として実行**] を選択して開いた PowerShell ウィンドウ) で次のコマンドを実行します。

```powershell
Install-WindowsFeature -Name Windows-Defender-GUI
```

#### 役割と機能の追加ウィザードを使用してユーザー インターフェイスを有効にする

Windows Server 2016では、「役割と機能をWindows Serverに追加する」の説明に従って、[役割と機能の追加ウィザードを使用して](https://learn.microsoft.com/ja-jp/windows-server/administration/server-manager/add-remove-roles-features?tabs=gui#add-roles-and-features-to-windows-server)ユーザー インターフェイスをインストールできます。

手順 7 の **[機能]** ステップで、**[Windows Defender の機能]** を展開してから、**[Windows Defender 用 GUI]** を選択します。

### Windows Server 上の Microsoft Defender ウイルス対策をインストールする

Microsoft Defenderウイルス対策は、Windows Server 2016以降に既定でインストールされ、有効になっています。 再インストールする必要がある場合は、次のいずれかの手順を使用します。

#### PowerShell を使用して Microsoft Defender ウイルス対策をインストールする

Windows Server 2016 以降に Microsoft Defender ウイルス対策をインストールまたは再インストールするには、管理者特権の PowerShell セッションで次のコマンドを実行します。

```powershell
Install-WindowsFeature -Name Windows-Defender
```

#### 役割と機能の追加ウィザードを使用して Windows Server 2016 に Microsoft Defender ウイルス対策をインストールする

Windows Server 2016では、「役割と機能をWindows Serverに追加する」の説明に従って、役割と機能の追加ウィザードを使用して[、Microsoft Defender](https://learn.microsoft.com/ja-jp/windows-server/administration/server-manager/add-remove-roles-features?tabs=gui#add-roles-and-features-to-windows-server)ウイルス対策をインストールできます。

[**機能**] ステップ (手順 7) で**、[Windows Defender機能**] を展開し、[**Windows Defender**] を選択します。

「Windows Server 2016で Microsoft Defender ウイルス対策ユーザー インターフェイスを有効にする」の説明に従って、**Windows Defenderの GUI** を選択してユーザー インターフェイスをインストールすることもできます。

### Microsoft Defender Antivirus が実行中であることを確認する

ウイルス対策Microsoft Defenderインストールした後、ウイルス対策が実行されていることを確認します。 PowerShell またはコマンド プロンプトを使用できます。

- **PowerShell**: 次のコマンドを実行します。

    ```powershell
    Get-Service -Name windefend
    ```
- **コマンド プロンプト**: 次のコマンドを実行します。

    ```cmd
    sc query Windefend
    ```

Note

Microsoft Defender ウイルス対策に含まれるマルウェア対策エンジンのイベント メッセージも、[Microsoft Defender ウイルス対策イベント](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus) で検出されることがあります。

### マルウェア対策セキュリティ インテリジェンスを更新する

Windows Serverで定期的なセキュリティ インテリジェンス更新プログラムを取得するには、Windows Update サービスが実行されている必要があります。 Windows Server Update Services (WSUS) などの更新管理サービスを使用する場合は、Microsoft Defenderウイルス対策セキュリティ インテリジェンスの更新プログラムが、管理するコンピューターに対して承認されていることを確認します。

既定では、Windows Updateは、Windows Server 2016 以降、または HCI OS バージョン 23H2 以降Azure Stack更新プログラムを自動的にダウンロードおよびインストールしません。 Windows Serverでは、次のいずれかの方法を使用してこの構成を変更できます。

- **コントロール パネルのWindows Update**:

    - **更新プログラムをインストール**すると、ウイルス対策セキュリティ インテリジェンスの更新プログラムMicrosoft Defender含め、すべての更新プログラムが自動的にインストールされます。
    - **更新プログラムをダウンロードしますが、インストールするかどうかを選択すると**、ウイルス対策Microsoft Defenderセキュリティ インテリジェンス更新プログラムを自動的にダウンロードしてインストールできますが、他の更新プログラムは自動的にインストールされません。
- **グループ ポリシー**: **コンピューターの構成\管理用テンプレート\Windows コンポーネント\Windows Update\**自動更新の構成で**自動更新**の構成ポリシーを有効にし、次のいずれかのオプションを選択します。

    - **4 - 自動ダウンロードしてインストールのスケジュールを**設定すると、ウイルス対策セキュリティ インテリジェンスの更新プログラムMicrosoft Defender含め、すべての更新プログラムが自動的にインストールされます。
    - **3 - 自動ダウンロードしてインストールを通知**すると、ウイルス対策Microsoft Defenderセキュリティ インテリジェンス更新プログラムを自動的にダウンロードしてインストールできますが、他の更新プログラムは自動的にインストールされません。
- **レジストリ**: `AUOptions`の`HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate\AU`値を次のいずれかの`REG_DWORD`値に設定して、セキュリティ インテリジェンス更新プログラムWindows Update自動的にダウンロードしてインストールできるようにします。

    - **4** (**更新プログラムを自動的にインストール**する) では、ウイルス対策セキュリティ インテリジェンスの更新プログラムMicrosoft Defender含め、すべての更新プログラムが自動的にインストールされます。
    - **3** (**更新プログラムをダウンロードしますが、インストールするかどうかを選択します**)、ウイルス対策Microsoft Defenderセキュリティ インテリジェンス更新プログラムを自動的にダウンロードしてインストールできますが、他の更新プログラムは自動的にインストールされません。

マルウェアからの保護を維持するには、次のMicrosoft Defenderウイルス対策サービスと依存サービスを実行したままにします。 これらのサービスのいずれかが停止している場合は、サービスを開始し、自動的に開始するように設定します。

- **Windows Defender サービス** (`WinDefend`): メインの Microsoft Defender ウイルス対策サービス。これは常に実行されている必要があります。 `C:\Program Files\Windows Defender\MsMpEng.exe`にあります。
- **Windows エラー 報告サービス** (`Wersvc`): エラー レポートをMicrosoftに送信します。 `svchost.exe -k WerSvcGroup`によってホストされます。
- **Windows ファイアウォール** (`MpsSvc`): このサービスを有効にしておくことをお勧めします。 `svchost.exe -k LocalServiceNoNetwork`によってホストされます。
- **Windows Update** (`Wuauserv`): セキュリティ インテリジェンスの更新プログラムとマルウェア対策エンジンの更新プログラムを取得するために必要です。 `svchost.exe -k netsvcs`によってホストされます。

### Windows Server での Microsoft Defender Antivirus のモード

Windows Serverでは、Microsoft Defenderウイルス対策はアクティブ モードまたはパッシブ モードで実行できます。動作は、サーバーがエンドポイントのDefenderにオンボードされているかどうかによって異なります。

プラットフォーム バージョン 4.18.2208.0 (2022 年 9 月) 以降では、サーバーがエンドポイントのDefenderにオンボードされている場合、**グループ ポリシー**の [\[Windows Defenderをオフにする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp#update-endpoint-protection-configuration)] 設定で、Windows Server 2012 R2 以降のMicrosoft Defenderウイルス対策が完全に無効にされなくなります。 代わりに、Microsoft Defenderウイルス対策をパッシブ モードにします。

デバイスをエンドポイントDefenderにオンボードする前に[**Windows Defenderをオフにする**]が既に設定されている場合、変更はなく、Microsoft Defenderウイルス対策は無効のままです。

ウイルス対策Microsoft Defenderパッシブ モードに切り替えるには、オンボード前に無効にされていた場合でも、の値を持つ `1`を適用します。 アクティブ モードにするには、代わりにこの値を `0` に設定します。

Important

改ざん防止を有効にすると、 `ForceDefenderPassiveMode` のロジックが変更されます。 Microsoft Defenderウイルス対策がアクティブ モードに切り替わったら、が `ForceDefenderPassiveMode` に設定されている場合でも、`1`によってパッシブ モードに移行できなくなります。

### Microsoft以外の製品をアンインストールした後Microsoft Defenderウイルス対策を再アクティブ化する

Microsoft以外のウイルス対策製品がWindows Serverにインストールされている場合、Microsoft Defenderウイルス対策はパッシブ モードに設定されている可能性があります。 Microsoft 以外のウイルス対策製品がアンインストールされると、Microsoft Defenderウイルス対策は自動的にアクティブ モードに切り替わります。 ただし、Microsoft Defender ウイルス対策がパッシブ モードのままになるか無効のままになる可能性があるWindows Server 2016など、特定のバージョンのWindows Serverでは、このスイッチが発生しない可能性があります。 次の手順に従って、Microsoft Defenderウイルス対策の状態をチェックし、必要に応じてアクティブ モードに設定します。

1. Microsoft Defenderウイルス対策の状態を確認するには、「ウイルス対策が実行されていることを確認Microsoft Defender」のガイダンスに従います (この記事を参照してください)。
2. 必要に応じて、次の手順に従って、Microsoft Defenderウイルス対策をアクティブ モードに手動で設定します。

    1. サーバーでメモ帳を開き、次のテキストをコピーします。

        ```text
        Windows Registry Editor Version 5.00
        
        [HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Advanced Threat Protection]
        "ForceDefenderPassiveMode"=dword:00000000
        ```
    2. `.reg`など、簡単に見つけることができる場所に`C:\Data\ForceDefenderActiveMode.reg`拡張子を付けてファイルを保存します。
    3. エクスプローラーで、 `.reg` ファイルを右クリックし、[ **マージ**] を選択し、レジストリにエントリを追加するプロンプトを確認します。 この変更を行うには、管理者権限が必要です。
    4. サーバーを再起動します。

Tip

それでもヘルプが必要な場合は、次のトラブルシューティング項目を参照してください。

- [Microsoft Defenderウイルス対策はパッシブ モードでスタックしているようです](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-troubleshooting#microsoft-defender-antivirus-seems-to-be-stuck-in-passive-mode)。
- [Windows Server 2016でMicrosoft Defenderウイルス対策を再度有効にする際に問題が発生](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-troubleshooting#im-having-trouble-re-enabling-microsoft-defender-antivirus-on-windows-server-2016)しています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-core-service-configurations-and-experimentation"} -->
## Microsoft Defender Core サービスの構成と実験 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-core-service-configurations-and-experimentation
- Summary: Microsoft Defender Core Service と実験および構成サービス (ECS) の間の相互作用について説明します。

この記事では、Microsoft Defender Core Service と Experimentation and Configuration Service (ECS) の間の相互作用について説明します。 Microsoft Defender Core Service は、Microsoft Defender ウイルス対策の一部であり、ECS と通信して、さまざまな種類のペイロードを要求および受信します。 これらのペイロードには、構成、機能のロールアウト、実験が含まれます。

注意

サービスとの通信を無効にすると、重大なバグにタイムリーに対応する Microsoft の機能に影響します。

重要

ペイロードを受信できるように、クライアントが次の URL にアクセスできることを確認します。

エンタープライズのお客様は、次の URL を許可する必要があります。

- `*.events.data.microsoft.com`
- `*.endpoint.security.microsoft.com`
- `*.ecs.office.com`

米国政府機関のお客様は、次の URL を許可する必要があります。

- `*.events.data.microsoft.com`
- `*.endpoint.security.microsoft.us (GCC-H & DoD)`
- `*.gccmod.ecs.office.com (GCC-M)`
- `*.config.ecs.gov.teams.microsoft.us (GCC-H)`
- `*.config.ecs.dod.teams.microsoft.us (DoD)`

注:

この記事の情報は、Microsoft Defenderウイルス対策プラットフォーム更新プログラムバージョン [4.18.24030](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates) 以降に適用されます。

### Configurations

構成は、製品の正常性、セキュリティ、プライバシーのコンプライアンスを確保するためのペイロードであり、(プラットフォームとチャネルに基づいて) すべてのユーザーに対して同じ値を持つよう意図されています。これは、ドメイン アクションの機能フラグを有効にし、バグが発生した場合に機能フラグを無効にすることもできます。

### 制御された機能のロールアウト

制御された機能のロールアウト (CFR) は、機能を受け取るユーザー グループのサイズをゆっくりと増やす手順です。 ユーザー作成のランダムに選択されたサブセットに新しい機能を配布することで、機能のない同じサイズのコントロール グループとユーザー フィードバックを比較して、機能の影響を測定できます。

### 試験的機能

現時点では、Microsoft Defender Core サービスでは実験的なテストは行われません。 開発は段階的 [ロールアウト プロセス](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout#microsoft-gradual-rollout-model)を介して実行されます。 この変更が行われると、お知らせが [メッセージ センター](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/message-center)に投稿されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-core-service-overview"} -->
## Microsoft Defender Core サービスの概要 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-core-service-overview
- Summary: Microsoft Defender Core サービスの概要を確認します。

エンドポイントのセキュリティ エクスペリエンスを強化するために、Microsoft は Microsoft Defender Core サービスをリリースし、Microsoft Defender ウイルス対策の安定性とパフォーマンスを向上させます。 Microsoft Defender Core サービスは Microsoft Defender ウイルス対策に含まれているため、Microsoft Defenderウイルス対策が含まれる場所であればどこでも使用できます。 例:

- Windows 10とWindows 11 Enterprise。
- Windows Server 2019 以降。
- Microsoft Defender for Endpoint の単体、または他のオファリングとのバンドル。 例:
    - Microsoft 365 A5/E5/G5
    - Microsoft 365 Defender スイート
    - Microsoft Defender for Business (スタンドアロンまたはMicrosoft 365 Business Premiumに含まれる)

### 前提条件

1. Microsoft Defender Core サービスは、[Microsoft Defender ウイルス対策プラットフォーム バージョン 4.18.23110.2009](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support#october-2023-platform-418231002009--engine-11231002009) でリリースされています。
2. ロールアウトは次のように開始する予定です。

    - 2023 年 11 月にプレリリースのお客様向けに。
    - 2024 年 4 月中旬、Windows クライアントを実行している Enterprise のお客様へ。
    - 2024 年 7 月初めから、Windows クライアントを実行している米国政府のお客様へ。

        Windows Serverの Microsoft Defender Core サービスは、[Microsoft Defender ウイルス対策プラットフォーム バージョン 4.18.25050.5 でリリースされています。](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)
    - 2025 年 7 月中旬より、Windows Server 2019 以降を実行しているエンタープライズのお客様向け。
    - 2025 年 9 月中旬より、Windows Server 2012 R2 または Windows Server 2016 向けの統合型 [Microsoft Defender for Endpoint クライアント](https://learn.microsoft.com/ja-jp/defender-endpoint/update-agent-mma-windows)を実行している Enterprise のお客様を対象とします。
3. Microsoft Defender for Endpoint**合理化された**デバイス接続エクスペリエンスを使用している場合は、他の URL を追加する必要はありません。
4. **Microsoft Defender for Endpoint標準**デバイス接続エクスペリエンスを使用している場合:

    エンタープライズのお客様は、次の URL を許可する必要があります。

    - `*.endpoint.security.microsoft.com`
    - `ecs.office.com/config/v1/MicrosoftWindowsDefenderClient`
    - `*.events.data.microsoft.com`

    `*.events.data.microsoft.com`にワイルドカードを使用しない場合は、次を使用できます。

    - `us-mobile.events.data.microsoft.com/OneCollector/1.0`
    - `eu-mobile.events.data.microsoft.com/OneCollector/1.0`
    - `uk-mobile.events.data.microsoft.com/OneCollector/1.0`
    - `au-mobile.events.data.microsoft.com/OneCollector/1.0`
    - `mobile.events.data.microsoft.com/OneCollector/1.0`

    米国政府機関のお客様は、次の URL を許可する必要があります。

    - `*.events.data.microsoft.com`
    - `*.endpoint.security.microsoft.us (GCC-H & DoD)`
    - `*.gccmod.ecs.office.com (GCC-M)`
    - `*.config.ecs.gov.teams.microsoft.us (GCC-H)`
    - `*.config.ecs.dod.teams.microsoft.us (DoD)`
5. [Windows 用アプリケーションコントロール](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/appcontrol)を使用している場合、または Microsoft 以外のウイルス対策またはエンドポイント検出および応答ソフトウェアを実行している場合は、前に説明したプロセスを許可リストに追加してください。
6. コンシューマーが準備を行う必要はありません。

### Microsoft Defenderウイルス対策のプロセスとサービス

次の表は、Windows デバイスMicrosoft Defender Task Manager を使用してウイルス対策プロセスとサービス (`MdCoreSvc`) を表示できる場所をまとめたものです。

| プロセスまたはサービス | 状態を表示する場所 |
| --- | --- |
| `Antimalware Core Service` | **[プロセス** ] タブ |
| `MpDefenderCoreService.exe` | **[詳細** ] タブ |
| `Microsoft Defender Core Service` | **[サービス** ] タブ |

Microsoft Defender Core サービス構成と実験 (ECS) の詳細については、「[Microsoft Defender Core サービスの構成と実験](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-core-service-configurations-and-experimentation)」を参照してください。

### よく寄せられる質問 (FAQ)

#### Microsoft Defender Core サービスの推奨事項は何ですか?

Microsoft Defender Core サービスの既定の設定を実行してレポートしておくことを強くお勧めします。

#### Microsoft Defender Core サービスはどのようなデータ ストレージとプライバシーに準拠していますか?

[Microsoft Defender for Endpoint のデータ ストレージとプライバシーを確認してください](https://learn.microsoft.com/ja-jp/defender-endpoint/data-storage-privacy)

#### Microsoft Defender Core サービスを管理者として実行したままにすることはできますか?

次のいずれかの管理ツールを使用して適用できます。

- Configuration Manager の共同管理
- グループ ポリシー
- PowerShell
- レジストリ

##### Configuration Manager共同管理 (ConfigMgr、旧称 MEMCM/SCCM) を使用して、Microsoft Defender Core サービスのポリシーを更新する

Microsoft [Configuration Manager](https://learn.microsoft.com/ja-jp/intune/configmgr/core/understand/introduction) には、PowerShell スクリプトを実行して、ネットワーク内のすべてのコンピューター Microsoft Defenderウイルス対策ポリシー設定を更新する統合機能があります。

1. Microsoft Configuration Manager コンソールを開きます。
2. [ **ソフトウェア ライブラリ] &gt; [スクリプト] &gt; [スクリプトの作成] を選択します**。
3. スクリプト**名** (例: Microsoft Defender Core サービスの適用と**説明**) を入力します(たとえば、Microsoft Defender Core サービス設定を有効にするデモ構成)。
4. **言語**を PowerShell に設定し、**タイムアウト秒**を 180 に設定します
5. テンプレートとして使用するには、次の "Microsoft Defender Core サービスの適用" スクリプトの例を貼り付けます。

```powershell
######
#ConfigMgr Management of Microsoft Defender Core service enforcement
#"Microsoft Defender Core service is a new service to help keep the reliability and performance of Microsoft Defender Antivirus.
#Check Log File for enforcement status - C:\Windows\temp\ConfigDefenderCoreService-<TimeStamp>.log
######

Function Set-RegistryKeyValue{
param (
$KeyPath,
$ValueName,
$Value,
$PropertyType,
$LogFile
)
Try {
    If (!(Test-path $KeyPath)) {
    $Path = ($KeyPath.Split(':'))[1].TrimStart("\")
    ([Microsoft.Win32.RegistryKey]::OpenRemoteBaseKey([Microsoft.Win32.RegistryHive]::LocalMachine,$env:COMPUTERNAME)).CreateSubKey($Path)
    New-ItemProperty -path $KeyPath -name $ValueName -value $Value -PropertyType $PropertyType -Force | Out-Null
    }
    Else {
    New-ItemProperty -path $KeyPath -name $ValueName -value $Value -PropertyType $PropertyType -Force | Out-Null
    }
    $TestValue = (Get-ItemProperty -Path $KeyPath)."$ValueName"
    If ($TestValue -eq $Value){ Add-Content -Path $LogFile -Value "$KeyPath,$ValueName,$Value,$PropertyType,$TestValue,Success" }
    Else { Add-Content -Path $LogFile -Value "$KeyPath,$ValueName,$Value,$PropertyType,$TestValue,Failure" }
    }
    Catch {
    $ExceptionMessage = $($PSItem.ToString()) -replace [Environment]::NewLine,"";
    Add-Content -Path $LogFile -Value "$KeyPath,$ValueName,$Value,$PropertyType,$TestValue,Failure - $ExceptionMessage"
    }
}
$ExecutionTime = Get-Date

$StartTime = Get-Date $ExecutionTime -Format yyyyMMdd-HHmmss

$LogFile = "C:\Windows\temp\ConfigDevDrive-$StartTime.log"

Add-Content -Path $LogFile -Value "------------------------------------V 1.0

$ExecutionTime - Execution Starts -------------------------------------------"

Add-Content -Path $LogFile -Value "RegistryKeyPath,ValueName,ExpectedValue,PropertyType,CurrentValue,ComparisonResult"

# Set up Microsoft Defender Core service

Set-RegistryKeyValue -KeyPath "HKLM:\Software\Policies\Microsoft\Windows Defender\Features\" -ValueName "DisableCoreService1DSTelemetry" -Value "0" -PropertyType "Dword" -LogFile $LogFile

Set-RegistryKeyValue -KeyPath "HKLM:\Software\Policies\Microsoft\Windows Defender\Features\" -ValueName "DisableCoreServiceECSIntegration" -Value "0" -PropertyType "Dword" -LogFile $LogFile

$ExecutionTime = Get-Date

Add-Content -Path $LogFile -Value "------------------------------------

$ExecutionTime - Execution Ends -------------------------------------------"
```

新しいスクリプトを追加するときは、それを選択して承認する必要があります。 承認の状態が [ *承認待ち]* から *[承認済み]* に変わります。 承認されたら、1 つのデバイスまたはデバイス コレクションを右クリックし、[スクリプトの **実行**] を選択します。

[スクリプトの実行] ウィザードの [スクリプト] ページで、一覧からスクリプトを選択します (この例では、Microsoft Defender Core service enforcement)。 承認済みのスクリプトのみが表示されます。 [次へ] を選択してウィザードを完了します。

##### グループ ポリシー エディターを使用して、Microsoft Defender Core サービスのグループ ポリシーを更新する

1. 最新のMicrosoft Defender グループ ポリシー管理用テンプレートはこちらからダウンロード[できます](https://github.com/YongRhee-MSFT/Microsoft-Defender-Antivirus-Group-Policy-Administrative-Templates)。
2. ドメイン コントローラー [の中央リポジトリ](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/group-policy/create-and-manage-central-store)を設定します。

    注:

    .admx をコピーし、.adml を En-US フォルダーに個別にコピーします。
3. スタート、GPMC.msc（たとえばドメイン コントローラー上で）または GPEdit.msc
4. **[コンピューターの構成]** -&gt;**[管理用テンプレート**] -&gt;**Windows コンポーネント** -&gt;**Microsoft Defender ウイルス対策**に移動します
5. Defender Core サービスの実験および構成サービス (ECS) 統合を有効にする

    - **未構成または有効 (既定値)**: Microsoft Defender コア サービスでは、ECS を使用して、Microsoft Defenderウイルス対策やその他の Defender ソフトウェアに関する重要な組織固有の修正プログラムを迅速に提供します。
    - **無効**: Microsoft Defender コア サービスでは、ECS を使用して、Microsoft Defenderウイルス対策やその他の Defender ソフトウェアの修正プログラムを提供しません。
        - 誤検知の場合、修正は "セキュリティ インテリジェンスの更新プログラム" を介して配信されます。
        - プラットフォームまたはエンジンの更新プログラムの場合、修正プログラムは Microsoft Update、Microsoft Update Catalog、または WSUS を通じて配信されます。
6. Defender Core サービスのテレメトリを有効にする

    - **未構成または有効 (既定値)**: Microsoft Defender Core サービスは、Microsoft Defender ウイルス対策やその他の Defender ソフトウェアからテレメトリを収集します。
    - **無効**: Microsoft Defender Core サービスは、Microsoft Defender ウイルス対策やその他の Defender ソフトウェアからテレメトリを収集しません。 この設定を無効にすると、パフォーマンスの低下や誤検知などの問題をすばやく認識して対処できる Microsoft の機能に影響する可能性があります。

##### PowerShell を使用して、Microsoft Defender Core サービスのポリシーを更新する

管理者特権の PowerShell ウィンドウ ([ **管理者として実行**] を選択して開いた PowerShell ウィンドウ) では、次の構文を使用します。

```powershell
Set-MpPreference -DisableCoreServiceECSIntegration <$true | $false> -DisableCoreServiceTelemetry <$true | $false>
```

- *DisableCoreServiceECSIntegration*:

    - `$false`(既定値): Microsoft Defender コア サービスでは、ECS を使用して、Microsoft Defenderウイルス対策やその他の Defender ソフトウェアに対して、組織固有の重要な修正プログラムを迅速に提供します。
    - `$true`: Microsoft Defender コア サービスでは、ECS を使用して、Microsoft Defenderウイルス対策やその他の Defender ソフトウェアの修正プログラムを提供しません。
        - 誤検知の場合、修正は "セキュリティ インテリジェンスの更新プログラム" を介して配信されます。
        - プラットフォームまたはエンジンの更新プログラムの場合、修正プログラムは Microsoft Update、Microsoft Update Catalog、または WSUS を通じて配信されます。
- *DisableCoreServiceTelemetry*:

    - `$false` (既定値): Microsoft Defender Core サービスは、Microsoft Defender Antivirus やその他の Defender ソフトウェアからテレメトリを収集します。
    - `$true`: Microsoft Defender Core サービスは、Microsoft Defender ウイルス対策やその他の Defender ソフトウェアからテレメトリを収集しません。 この設定を無効にすると、パフォーマンスの低下や誤検知などの問題をすばやく認識して対処できる Microsoft の機能に影響する可能性があります。

例:

```powershell
Set-MpPreference -DisableCoreServiceECSIntegration` $false -DisableCoreServiceTelemetry $true
```

構文とパラメーターの詳細については、「 [Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference)」を参照してください。

##### レジストリを使用して、Microsoft Defender Core サービスのポリシーを更新する

1. [ **スタート] を**選択し、管理者として Regedit.exe を開きます。
2. `HKLM\Software\Policies\Microsoft\Windows Defender\Features` に移動します。
3. 値を設定します。
    - `DisableCoreService1DSTelemetry`(dword) 0 (16進数)
        - `0` = 未構成、有効 (既定値)
        - `1` = 無効
    - `DisableCoreServiceECSIntegration`(dword) 0 (16 進数)
        - `0` = 未構成、有効 (既定値)
        - `1` = 無効
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-endpoint"} -->
## Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー） - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint
- Summary: 高度な永続的な脅威から防御するのに役立つエンタープライズ エンドポイント セキュリティ プラットフォームであるMicrosoft Defender for Endpointについて説明します。

Microsoft Defender for Endpointは、組織がエンドポイント上の高度な脅威を防止、検出、調査、対応できるように設計されたエンタープライズ エンドポイント セキュリティ プラットフォームです。 これらのエンドポイントには、ノート PC、電話、タブレット、PC、アクセス ポイント、ルーター、ファイアウォールが含まれます。

[Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/)のエンドポイント セキュリティの柱として、Defender for Endpoint は統合 Defender ポータルにエンドポイント信号を送信します。 ポータルでは、これらのシグナルを ID、電子メール、クラウドのワークロードからのアラートと関連付けて、完全なインシデント ビューを形成します。 セキュリティ チームは、フィッシングメールから侵害されたエンドポイントから横移動への攻撃を 1 か所で追跡できます。

エンドポイントのDefenderは、次のような広範なMicrosoftセキュリティ エコシステムとも統合されます。

- [Intune](https://learn.microsoft.com/ja-jp/intune/intune-service/)
- [Microsoft Defender for Cloud](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/)
- [Microsoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/)
- [Microsoft Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/)
- [Microsoft Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/)
- [Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)
- [Microsoft Sentinel](https://learn.microsoft.com/ja-jp/azure/sentinel/)
- [Microsoft脅威インテリジェンス](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-protection-integration)

### オペレーティング システム

Microsoft Defender for Endpointでは、Windows、macOS、Linux、Android、iOS の各オペレーティング システムがサポートされています。 各プラットフォームの機能の詳細については、次の記事を参照してください。

- [Windows でのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-windows)
- [Linux 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [macOS 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Android と iOS でのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mtd)

詳細なシステム要件とサポートされているバージョンについては、「[Microsoft Defender for Endpointの最小要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)」を参照してください。

### ライセンス

エンドポイントのDefenderには、エンドポイント プラン 1、プラン 2、Microsoft Defender for BusinessのDefenderなど、いくつかのライセンス オプションがあります。 Microsoft 365 E5とMicrosoft 365 E5 Securityには、エンドポイント プラン 2 のDefenderが含まれます。 ライセンス要件については、「[Microsoft Defender for Endpointの最小要件」を](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements#licensing-requirements)参照してください。 完全なプランの比較と価格については、「[プランと価格のMicrosoft Defender for Endpoint](https://www.microsoft.com/security/business/endpoint-security/microsoft-defender-endpoint#Licensing)」を参照してください。

ヒント

デプロイするMicrosoft Defenderワークロード (ID、電子メール、クラウド アプリ、エンドポイント) が多いほど、全体的な保護が強化されます。 各ワークロードは、統合 Defender ポータルで検出、相関関係、自動応答を強化するシグナルを提供します。

#### サーバー ライセンスと Defender for Servers

サーバー上のエンドポイントにDefenderを使用している場合は、サーバーのMicrosoft Defenderも使用している場合は、割引[の](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-servers-overview)対象になる可能性があります。 [エンドポイントのDefenderとサーバーのDefenderの両方がある場合に利用できるライセンス割引](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/faq-defender-for-servers#can-i-get-a-discount-if-i-already-have-a-microsoft-defender-for-endpoint-license-)について説明します。

### Defender for Endpoint 機能

Defender for Endpoint には、[エンドポイントの検出と対応](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response)、[自動攻撃の中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)と[予測シールド](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)による[自律保護](https://learn.microsoft.com/ja-jp/defender-xdr/shield-predict-threats)、ランサムウェア防止による[次世代保護](https://learn.microsoft.com/ja-jp/defender-endpoint/next-generation-protection)、[攻撃面の削減](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-attack-surface-reduction)、[脆弱性管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)、[エンドポイント攻撃通知](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-attack-notifications)、既存のワークフローとの統合[のための API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/management-apis) など、包括的な機能セットが用意されています。

環境内の Defender for Endpoint の計画とロールアウトに関するガイダンスについては、「 [Defender for Endpoint のデプロイを計画する](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-planning-guide)」を参照してください。 開始する前に、 [最小要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements) を確認して、環境の準備ができているかどうかを確認します。 新機能と今後の機能については、「[Microsoft Defender for Endpointの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/whats-new-in-microsoft-defender-endpoint)」を参照してください。 環境内のプレビュー機能を有効にするには、「[Microsoft Defender XDRのプレビュー機能](https://learn.microsoft.com/ja-jp/defender-xdr/preview)」を参照してください。

エンドポイントのオンボードやパイロット グループの検証など、運用環境での Defender for Endpoint のパイロットと展開の詳細なワークフローについては、「 [Defender for Endpoint のパイロットとデプロイ](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-endpoint)」を参照してください。

プラットフォーム固有の機能については、[Windows](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-windows)、[Linux](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)、[macOS](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)、[Android および iOS モバイル脅威防御](https://learn.microsoft.com/ja-jp/defender-endpoint/mtd)に関するドキュメントを参照してください。

#### API と統合

これらの機能を使用して、Microsoft Defender for Endpointを既存のセキュリティ ツールやワークフローと統合し、API を使用してタスクを自動化します。 [管理および自動化 API を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/management-apis) 使用すると、ワークフローを自動化し、Defender for Endpoint を既存のプロセスに統合できます。 [パートナー統合](https://learn.microsoft.com/ja-jp/defender-endpoint/partner-integration)を使用して、Microsoft および Microsoft 以外のセキュリティ ソリューションに接続することもできます。

### プライバシーとコンプライアンス

エンドポイントのDefenderは、プライバシー、データ保護、規制コンプライアンスを基本原則として構築されています。 エンドポイントのDefenderがデータを収集、格納、保護する方法の詳細については、「[データストレージとプライバシー](https://learn.microsoft.com/ja-jp/defender-endpoint/data-storage-privacy)」を参照してください。

エンドポイントのDefenderでは[、ゼロ トラスト](https://learn.microsoft.com/ja-jp/defender-endpoint/zero-trust-with-microsoft-defender-endpoint) セキュリティ モデルがサポートされており、アクセスを許可する前に ID とデバイスの正常性を確認するのに役立ちます。 Microsoftのデータ処理プラクティスとプライバシーコミットメントの詳細については、[MicrosoftのMicrosoft セキュリティ センター](https://www.microsoft.com/trust-center/privacy)と[プライバシーに関](https://privacy.microsoft.com/)するページを参照してください。 Microsoftがグローバル標準に準拠してデータのプライバシーと保護を管理する方法の概要については、「[プライバシーとデータ管理」](https://learn.microsoft.com/ja-jp/compliance/assurance/assurance-privacy)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-endpoint-antivirus-performance-mode"} -->
## パフォーマンス モードを使用して Dev Drive を保護する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-antivirus-performance-mode
- Summary: 開発者のワークロードに対する Dev Drive の保護に役立つMicrosoft Defenderウイルス対策パフォーマンス モードを構成および管理する方法について説明します。

### 概要

注:

Microsoft Defender XDR を体験してみませんか? [Microsoft Defender XDRをパイロットしてデプロイ](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-overview)する方法について詳しくは、こちらをご覧ください。

ヒント

この記事のコンパニオンとして、「[Microsoft Defender for Endpoint セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268087)」を参照してベスト プラクティスを確認し、攻撃面の減少や次世代保護などの重要なツールについて学習します。 環境に基づいてカスタマイズされたエクスペリエンスを実現するには、Microsoft 365 管理センターの「[セキュリティ アナライザー自動セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268088)」にアクセスできます。

### パフォーマンス モードとは

パフォーマンス モードは、新しいMicrosoft Defenderウイルス対策機能としてWindows 11で使用できるようになりました。 パフォーマンス モードを使用すると、指定された開発ドライブに保存されているファイルのMicrosoft Defenderウイルス対策スキャンのパフォーマンスへの影響が軽減されます。 パフォーマンス モードの目標は、Windows 11 デバイスを使用する開発者の機能パフォーマンスを向上することです。

パフォーマンス モードは Dev Drive でのみ実行できることに注意してください。 さらに、パフォーマンス モードを機能させるには、リアルタイム保護を有効にする必要があります。 Dev Drive でパフォーマンス モードを有効にしても、オペレーティング システムが含まれるボリュームや、`FAT32` または `NTFS` でフォーマットされた他のボリュームで実行される標準のリアルタイム保護には影響しません。

### 前提条件

#### サポートされるオペレーティング システム

パフォーマンス モードは、次のオペレーティング システムでサポートされています。

- ウィンドウズ11

#### Microsoft Defender パフォーマンス モードのウイルス対策の要件

パフォーマンス モードを有効にする前に、次のMicrosoft Defenderウイルス対策要件が満たされていることを確認します。

1. Dev Drive に固有の要件を確認します。 「[Windows 11での開発ドライブの設定](https://learn.microsoft.com/ja-jp/windows/dev-drive)」を参照してください。
2. ウイルス対策Microsoft Defender最新の状態であることを確認します。

    - Microsoft Defenderウイルス対策は、プライマリ ウイルス対策/マルウェア対策ソリューションである必要があります
    - リアルタイム保護が有効になっている
    - マルウェア対策プラットフォームのバージョン: `4.18.2303.8` (またはそれ以降)
    - マルウェア対策セキュリティ インテリジェンス のバージョン: `1.385.1455.0` (以降)

#### 開発用ドライブ

Dev Drive は、主要な開発者ワークロードのパフォーマンスを向上させるために使用できる新しい形式のストレージ ボリュームです。 これは、対象となるファイル システムの最適化を採用し、信頼の指定、ウイルス対策の構成、添付されるフィルターの管理制御など、ストレージ ボリュームの設定とセキュリティをより詳細に制御するために ReFS テクノロジに基づいています。

Dev Drive の詳細については、「[Windows 11での開発ドライブの設定](https://learn.microsoft.com/ja-jp/windows/dev-drive)」を参照してください。

#### リアルタイム保護と比較したパフォーマンス モード

パフォーマンスを最大限に高めるために、Dev Drive を作成すると、新しいボリュームに対する信頼が既定で自動的に付与されます。 信頼された Dev Drive ボリュームを使用すると、そのボリュームの特別な非同期パフォーマンス モードでリアルタイム保護が実行されます。 パフォーマンス モードを実行すると、脅威の保護とパフォーマンスのバランスが取られます。 脅威の保護とパフォーマンスのバランスは、ファイル操作の処理中にセキュリティ スキャンを同期的に実行するのではなく、開いているファイル操作が完了するまでセキュリティ スキャンを延期することで実現されます。 ファイルを開いた後までスキャンを延期すると、本質的にパフォーマンスが向上しますが、保護は少なくなります。 ただし、パフォーマンス モードを有効にすると、フォルダーの除外を使用するなど、セキュリティ スキャンを完全にブロックするなど、他のパフォーマンス チューニング方法よりも大幅に優れた保護が提供されます。

注:

パフォーマンス モードを使用しても、Microsoft Defender ウイルス対策サービス (`MsMpEng.exe`、`WinDefend`、マルウェア対策サービス実行可能ファイル) では、CPU 使用率が高いシナリオやメモリ使用量の多いシナリオには適用されません。 CPU 使用率の高いトラブルシューティングを行う場合は、代わりに Microsoft Defender ウイルス対策[パフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)を使用してホット プロセス/パスに絞り込んで除外に追加します。

ヒント

[コンテキストの除外を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#contextual-exclusions)使用して、リアルタイム保護 (RTP) を対象とします。 次の表は、パフォーマンス モードの同期および非同期スキャンの動作をまとめたものです。

| パフォーマンス モードの状態 | スキャンの種類 | 説明 | まとめ |
| --- | --- | --- | --- |
| 無効 (オフ) | **同期** (リアルタイム保護) | ファイルを開くと、リアルタイム保護スキャンが開始されます。 | 今すぐ開き、今すぐスキャンします。 |
| 有効 (オン) | **非同期** | ファイルを開く操作は非同期的にスキャンされます。 | 今すぐ開き、後でスキャンします。 |

信頼されていない開発ドライブには、信頼された Dev Drive と同じ利点はありません。 Dev Drive が信頼されていない場合、セキュリティは同期リアルタイム保護モードで実行されます。 リアルタイム保護スキャンは、パフォーマンスに影響を与える可能性があります。

### パフォーマンス モードの管理

パフォーマンス モードを管理するには、次のいずれかの方法を使用します。

>
> Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

- パフォーマンス モードは *、信頼された* 開発ドライブでのみ実行でき、新しい開発ドライブが作成されたときに既定で有効になります。 Dev Drive のセキュリティ リスクと信頼の詳細については、「Dev Drive に [関するセキュリティ リスクと信頼](https://learn.microsoft.com/ja-jp/windows/dev-drive#understanding-security-risks-and-trust-in-relation-to-dev-drive)について」を参照してください。
- Intune、グループ ポリシー、または PowerShell を使用して、Microsoft Defenderウイルス対策パフォーマンス モードを適用します。

#### Intune でパフォーマンス モードを管理する

次の表に示す OMA-URI 設定を使用して、パフォーマンス モードの状態を有効にします。

| 設定 | 値 |
| --- | --- |
| OMA-URI: | `./Device/Vendor/MSFT/Defender/Configuration/PerformanceModeStatus` |
| データ型 | 整数 |
| 値 | 0 |

`0` = `Enable` (デフォルト) `1` = `Disable`

#### グループ ポリシーを使用してパフォーマンス モードを管理する

注:

**リアルタイム保護**の下にある更新されたグループ ポリシー テンプレート **パフォーマンス モードの状態を構成する** は、[Windows 11 2024 Update (24H2) 用管理用テンプレート](https://www.microsoft.com/download/details.aspx?id=106254)をインストールした後にのみ利用できます。

1. グループ ポリシー管理コンソールまたは グループ ポリシー エディターを使用して、**コンピューターの構成**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;&gt; に移動します。
2. **[パフォーマンス モードの状態の構成**] をダブルクリックします。

    [Image: Defender Performance Mode 10のスクリーンショット。]
3. **[有効]** を選択します。

    [Image: Defender Performance Mode 11のスクリーンショット。]
4. [ **適用]** を選択し、[ **OK] を選択します**。

#### PowerShell を使用してパフォーマンス モードを管理する

PowerShell を使用して、デバイスでパフォーマンス モードを有効にします。

1. デバイスの管理者として PowerShell を開きます。
2. 「 `set-MpPreference -PerformanceModeStatus Enabled` 」と入力し、 **Enter** キーを押します。

    [Image: Defender Performance Mode 04 のスクリーンショット。]

### パフォーマンス モードが有効になっていることを確認する

Dev Drive と Defender パフォーマンス モードが有効になっていることを確認するには、次の手順に従います。

1. Windows セキュリティ アプリで、[**ウイルス & 脅威保護の設定**&gt;**管理の設定**] に移動し、Dev Drive の保護が有効になっていることを確認します。

    [Image: Defender Performance Mode 02 のスクリーンショット。]
2. [ **ボリュームの表示] を選択します**。

    [Image: Defender のパフォーマンス モード 03 のスクリーンショット。]

    | ドライブ | 状態 |
    | --- | --- |
    | `C:` | システム ドライブ (たとえば、C: または D:) ドライブは NTFS でフォーマットされているため、Defender パフォーマンス モードの対象になりません。 |
    | `D:` | Dev Drive は有効ですが、Defender パフォーマンス モードは有効になっていません。 |
    | `F:` | Dev Drive が有効になっており、Defender パフォーマンス モードが有効になっています。 |

注:

`Get-MpPreference` では、パフォーマンス モードが有効な場合は `PerformanceModeStatus` が `1` として、無効な場合は `0` として報告されます。これは Intune の値の逆です。 ボリュームのパフォーマンス モードが有効かどうかを確認するには、Windows セキュリティ アプリの「**ボリュームの参照** 」を使用してください。
<!-- /MSL-PAGE -->
