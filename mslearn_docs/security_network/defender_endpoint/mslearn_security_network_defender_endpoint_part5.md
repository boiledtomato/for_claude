# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Endpoint (part 5)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 53

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-custom-location-installation"} -->
## カスタムの場所へのLinuxのMicrosoft Defender for Endpointのデプロイを有効にする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-custom-location-installation
- Service: defender-endpoint / linux
- Article date: 2025-08-18
- Summary: 既定の場所ではなくカスタムの場所にLinuxにMicrosoft Defender for Endpointをデプロイする方法について説明します。

>
> Microsoft Defender for Endpoint を体験してみませんか? [無料試用版にサインアップしてください。](https://go.microsoft.com/fwlink/p/?linkid=2225630&amp;clcid=0x409&amp;culture=&amp;country=us)

### 概要

LinuxのMicrosoft Defender for Endpointでは、カスタムの場所へのインストールがサポートされており、組織は特定の要件に基づいてエージェントを非標準の場所に展開できます。 この機能は、次のような環境で役立ちます。

- カスタム ディレクトリ構造と組織ポリシー
- ルート ファイルシステムの制限付き領域
- アプリケーションの配置に関する特定のコンプライアンス要件

既定では、Defender for Endpoint はディレクトリ `/opt/microsoft/mdatp`にインストールされます。 カスタムの場所のインストールでは、初期セットアップ中に別のベース ディレクトリを選択できます。 Defender for Endpoint では、指定した場所で同じ内部フォルダー構造が使用されます。 インストール後、選択した場所は固定されたままになり、その後のアップグレードでは元のカスタムの場所が引き続き使用されます。 後でインストール場所を変更することはサポートされていません。 別の場所を使用する必要がある場合は、Defender for Endpoint をアンインストールしてから、新しい場所に再インストールする必要があります。

### 前提条件とシステム要件

Defender for Endpoint をカスタムの場所に展開する前に、次の要件が満たされていることを確認してください。

#### 前提条件

- カスタム インストール ディレクトリとそのツリー全体には、少なくとも `rwxr-xr-x` (755) のアクセス許可が必要です。
- ターゲットの場所には、十分なディスク領域が必要です (パフォーマンスの高いワークロードの場合は、2 GB 以上)。
- SELinux が有効になっている場合は、 `semanage` ツールをインストールして、カスタムの場所に適切なファイル コンテキストを設定する必要があります。
- セキュリティと信頼性の理由から、永続的で永続的にマウントされたローカル ファイルシステム上の場所にインストールすることを強くお勧めします。 リムーバブル メディア、ネットワーク マウント、またはシステム操作中にマウントを解除できるファイルシステムは使用しないでください。これは、Microsoft Defender for Endpointサービスエラーを引き起こし、セキュリティ リスクを引き起こす可能性があるためです。

#### サポートされているディストリビューションと機能の可用性

- カスタムの場所のインストールは、x64 アーキテクチャと ARM64 アーキテクチャの両方で[サポートされているすべてのLinuxディストリビューション](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites#supported-linux-distributions)でサポートされます。
- カスタムの場所機能は、バージョン **101.25062.0003** の Defender for Endpoint on Linuxから使用できます。

### カスタムの場所にインストールする手順

このセクションでは、サポートされているさまざまな方法を使用して Defender for Endpoint をカスタムの場所に展開するために必要な追加の手順について説明します。

- **インストーラー スクリプト**:

    推奨される方法は、インストール時に `mde_installer.sh` オプションを使用して`--install-path /your/custom/path` スクリプトを実行することです。 詳細については、 [インストーラー スクリプトのデプロイ ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-installer-script)を参照してください。
- **サード パーティの自動化ツール**:

    Ansible、Chef、Puppet、SaltStack などのソリューションでは、インストール時に `mde_installer.sh` オプションを使用して`--install-path /your/custom/path` スクリプトを実行することでデプロイを自動化できます。 詳細については、 [インストーラー スクリプトのデプロイ ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-installer-script)を参照してください。
- **手動インストール**:

    手動セットアップを使用する場合は、カスタムの場所を準備するために、追加のプレインストール手順を実行する必要があります。 詳細な手順については、 次のセクション を参照してください。

#### 手動インストール: プレインストールのセットアップ

[手動デプロイ手順](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-manually#manual-deployment-steps)では、カスタムの場所のインストールを有効にするために、追加のプレインストール設定を完了する必要があります。 [カスタムロケーションインストールのプレインストール設定](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-manually#preinstall-setup-for-custom-location-installation)の一部として、以下の手順に従います。

重要

カスタム インストール パスの新しい専用 (空) ディレクトリを選択することを強くお勧めします。 アンインストール/クリーンアップ中、プロセスはそのディレクトリとそのすべての内容を再帰的に削除しようとします。したがって、保持する必要がある他のデータを含む共有ディレクトリまたは既存のディレクトリを使用しないことが重要です。

1. **カスタム パス変数を設定します。**

    注:

    カスタム パスは絶対パスである必要があります (たとえば、 `/your/custom/path`)。 相対パスはサポートされていません。

    ```bash
    export CUSTOM_PATH="/your/custom/path"
    ```
2. **必要なディレクトリと構成ファイルを作成**します。

    ```bash
    sudo mkdir -p "${CUSTOM_PATH}"
    sudo mkdir -p /etc/opt/microsoft/mdatp
    echo '{"path": "'${CUSTOM_PATH}'"}' | sudo tee /etc/opt/microsoft/mdatp/mde_path.json
    ```
3. **アクセス許可の設定**:

    ```bash
    sudo chmod 755 "${CUSTOM_PATH}"
    sudo chmod 644 /etc/opt/microsoft/mdatp/mde_path.json
    ```
4. **symlink の作成**:

    ```bash
     sudo ln -sf "${CUSTOM_PATH}/opt/microsoft/mdatp" /opt/microsoft/mdatp
    ```

次に、ディストリビューションの標準インストール手順に進みます。

### アップグレードとメンテナンス

カスタムの場所にインストールされている Defender for Endpoint のアップグレードは、標準インストールと同じように機能します。インストーラーは、既存の場所と構成を自動的に保持します。

重要

アップグレード中のインストール パスの変更はサポートされていません。 インストール パスを変更する必要がある場合は、まず Defender for Endpoint をアンインストールしてから、新しい場所に再インストールする必要があります。

### よく寄せられる質問

**Defender for Endpoint を任意のディレクトリにインストールできますか?** はい。インストール場所へのパスが、少なくとも 755 のアクセス許可と十分な領域 (最小 2 GB) を持つ絶対パスである限り、

**インストール後に Defender for Endpoint のインストール場所を変更できますか?** いいえ。別の場所を使用するには、アンインストールして再インストールする必要があります。

**カスタムの場所で Defender for Endpoint をアップグレード操作方法?** 通常のアップグレード コマンドを実行します。 インストール場所は変更されません。

**アップグレード中にカスタムの場所を変更できますか?** いいえ。インストール場所の変更には、新しいインストールが必要です。

### トラブルシューティング

#### 1. インストール場所を確認する

- **実行中のプロセスを確認します。**

    実行: `ps aux | grep wdavdaemon`。 出力には、microsoft\_mdatpの wdavdaemon プロセス パスが含まれている必要があります。 例:

    ```
    root 747798 0.3 1.5 1037180 154336 ? Ssl 12:26 0:21 /var/tmp/TestInstall/microsoft_mdatp/opt/microsoft/mdatp/sbin/wdavdaemon
    root      747844  0.0  0.8 945692 79676 ?        Sl   12:26   0:04 /var/tmp/TestInstall/microsoft_mdatp/opt/microsoft/mdatp/sbin/wdavdaemon edr 16 15 --log_level info
    ```
- **サービスの状態を確認します。**

    次を実行します: `systemctl status mdatp`

    ```
    ● mdatp.service - Microsoft Defender
             Loaded: loaded (/lib/systemd/system/mdatp.service; enabled; vendor preset: enabled)
             Active: active (running) since ...
             Main PID: 747798 (wdavdaemon)
             ...
             CGroup: /system.slice/mdatp.service
                     ‣ 747798 /var/tmp/TestInstall/microsoft_mdatp/opt/microsoft/mdatp/sbin/wdavdaemon
    ```
- ***mde\_path.json* ファイルのカスタム インストール パスを確認します。**

    - プライマリ: `/etc/opt/microsoft/mdatp/mde_path.json`
        - 例: `{"path": "/var/tmp/TestInstall/microsoft_mdatp"}`
        - 存在しない場合や形式が不正な場合、Microsoft Defender for Endpoint はセカンダリ ファイルにフォールバックします。
    - セカンダリ： `<custom_installation_path>/opt/microsoft/mdatp/conf/mde_path.json`
        - プライマリ構成と一致する必要があります。
        - このファイルはインストール時に作成されます。
        - 不整合は、インストールの破損を示している可能性があります。
    - パスが絶対パスであることを確認します。

#### 2. カスタムの場所へのシンボリック リンクを確認する

実行: `ls -ltr /opt/microsoft/mdatp`。 出力には、カスタムの場所へのシンボリック リンクとして `/opt/microsoft/mdatp` が表示されます。 例:

```
lrwxrwxrwx 1 root root ... /opt/microsoft/mdatp -> /var/tmp/TestInstall/microsoft_mdatp/opt/microsoft/mdatp
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-deploy-defender-for-endpoint-using-golden-images"} -->
## ゴールデン イメージを使用してLinuxにMicrosoft Defender for Endpointをデプロイする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-deploy-defender-for-endpoint-using-golden-images
- Service: defender-endpoint / linux
- Article date: 2026-10-05
- Summary: 構成済みの仮想マシン テンプレート (ゴールデン イメージ) を使用して、Linuxでの迅速で一貫性のあるMicrosoft Defender for Endpointデプロイを行う方法について説明します。

ゴールデン イメージは、organization全体に複数の同一システムを迅速かつ一貫してデプロイするために使用される事前構成済みの仮想マシン テンプレートです。 LinuxのMicrosoft Defender for Endpointでは、クラウド環境とオンプレミス環境間でのゴールデン イメージのデプロイがサポートされ、マシン識別子とホスト名の処理が向上し、信頼性の高いテレメトリとデバイスの相関関係が確保されます。

このガイドでは、次の手順について説明します。

- ゴールデンイメージへの Microsoft Defender for Endpoint のデプロイ。
- 複製用のイメージの準備。
- 仮想マシン インスタンスごとに一意の識別子を確保する。
- クラウド環境とオンプレミス環境の特定の手順。

### 手順 1: ゴールデン イメージにMicrosoft Defender for Endpointをデプロイする

1. 基本仮想マシンを準備する

    - [サポートされている推奨されるLinuxディストリビューション](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites#supported-linux-distributions)をインストールし、必要なすべてのシステム更新プログラムを適用します。
2. ゴールデン イメージにMicrosoft Defender for Endpointをデプロイする

    LinuxにMicrosoft Defender for Endpointをデプロイするために使用できる方法とツールがいくつかあります (AMD64 および ARM64 Linux サーバーに適用できます)。

    - [インストーラー スクリプト ベースのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-installer-script)
    - [Ansible ベースの展開](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-ansible)
    - [Chef ベースのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-deploy-defender-for-endpoint-with-chef)
    - [Puppet ベースのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-puppet)
    - [SaltStack ベースのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-saltack)
    - [手動展開](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-manually)
    - [Defender for Cloud を使用した直接オンボード](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/onboard-machines-with-defender-for-endpoint)
    - [SAP を使用した Linux Server 上の Defender for Endpoint のガイダンス](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-deployment-on-sap)
3. デプロイを検証する

    次のコマンドを実行して、製品の正常性状態を確認します。 `true` の戻り値は、製品が期待どおりに機能していることを示します。

    ```bash
    mdatp health
    ```

注:

Defender がゴールデン イメージに正常にデプロイされたら、複製された各マシンに個別にインストールしてオンボードする必要はありません。

#### オンボーディングパッケージをゴールデンイメージに加える

テナント固有のオンボーディングパッケージをゴールデンイメージに組み込むことで、イメージから作成されたすべてのマシンがDefenderサービス開始時に自動的にMicrosoft Defender for Endpoint にオンボードされます。 各クローンは、別の展開や拡張機能の実行を待つことなく直接オンボーディングします。 このアプローチは短命またはオートスケーリングされた仮想マシンに有用です。

Important

オンボーディングファイルをゴールデンイメージにコピーするのは **、 `mdatp` サービスが停止している間のみ**です。 オンボーディング ファイルを追加した時点でサービスが稼働中であれば、ゴールデン イメージ仮想マシンは即座にオンボーディングし、デバイス ID の状態を作成します。 その状態は画像に記録され、すべてのクローンに引き継がれるため、複数のマシンがMicrosoft Defenderポータルで同じデバイスとして報告される可能性があります。

##### Prerequisites

- Microsoft Defender for Endpointは、ステップ1で説明されているようにゴールデンイメージ仮想マシンにインストールされています。 現在サポートされているバージョンのパッケージを使用してください。
- Microsoft Defenderポータルにアクセスし、オンボーディングパッケージをダウンロードする権限があります。

##### オンボーディング パッケージをダウンロードする

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、**[設定]**&gt;**[エンドポイント]**&gt;**[デバイス管理]**&gt;**[オンボーディング]** に移動します。
2. オペレーティング システムとして **[Linux サーバー] を選択します**。
3. **デプロイメント方法**では、**希望するLinux構成管理ツール**を選択してください。
4. **オンボーディングパッケージのダウンロード**を選択し、保存`WindowsDefenderATPOnboardingPackage.zip`。
5. パッケージを展開します。 そこには `mdatp_onboard.json` オンボーディングファイルが含まれています。

    ```bash
    unzip WindowsDefenderATPOnboardingPackage.zip
    ```

##### オンボーディングファイルをイメージに追加してください

ゴールデンイメージ仮想マシン上で以下の手順を実行します：

1. Defenderサービスを停止してください。

    ```bash
    sudo systemctl stop mdatp
    ```
2. サービスが停止されたことを確認してから続けてください。

    ```bash
    systemctl is-active mdatp
    ```

    コマンドは `inactive`を返さなければならない。 サービスが停止するまで続けないでください。
3. オンボーディングファイルを `/etc/opt/microsoft/mdatp/`にコピーし、所有権を `root:root`に設定し、root ユーザーのみが読み書きできるように制限します。

    ```bash
    sudo cp mdatp_onboard.json /etc/opt/microsoft/mdatp/mdatp_onboard.json
    sudo chown root:root /etc/opt/microsoft/mdatp/mdatp_onboard.json
    sudo chmod 600 /etc/opt/microsoft/mdatp/mdatp_onboard.json
    ```

注:

オンボーディングファイルはテナント固有です。 オンボーディングファイルを含むゴールデンイメージを安全に保存し、別のテナントにオンボーディングする必要がある場合はイメージを再構築してください。

### 手順 2: 複製用のゴールデン イメージを準備する

仮想マシンに Defender for Endpoint をデプロイする場合、システムによって報告されるハードウェア UUID (dmidecode からの system-uuid) を使用して、各インスタンスを一意に識別します。

仮想マシンのスナップショットを作成する前に、次のセクションで説明するように、各仮想マシン クローンが一意のハードウェア UUID を取得していることを確認します。

#### オンプレミス のマシン

オンプレミス環境の場合は、各クローンが基になるハイパーバイザーから一意のハードウェア UUID を受け取るように仮想化プラットフォームを構成します。 次のガイドラインに従います。

**KVM/libvirt**

- 仮想マシンのドメイン XML 内の `<uuid>` 要素をハードコーディングしないでください。省略すると、libvirt は定義時にランダムな要素を生成します。
- または、 `uuidgen`を使用して新しい UUID を明示的に作成します。
- 効率的な複製を行う場合は、一意の UUID を自動的に割り当てる `virt-clone` または `virt-manager`を使用します。

**Vmware**

- 複製中に、VMware は既存の UUID を保持するか、新しい UUID を作成するかを求めます。 必ず **Create** を選択するか、仮想マシンの `uuid.action = "create"` ファイルで  を構成します。
- VMware Cloud Director で、 `backend.cloneBiosUuidOnVmCopy = 0` を設定して、新しい UUID の作成を強制します。

**Hyper-V**

Hyper-V マネージャーまたは PowerShell ([New-VM](https://learn.microsoft.com/ja-jp/powershell/module/hyper-v/new-vm)) を使用して仮想マシンを作成すると、Hyper-V によって新しいハードウェア UUID が自動的に生成されます。

#### クラウド仮想マシン

クラウド プラットフォーム (たとえば、Azure、AWS、GCP) は、インスタンス メタデータ サービス (IMDS) を介して一意のメタデータと識別子を自動的に挿入します。 手動の手順は必要ありません。 Microsoft Defender for Endpointは、これらの値を自動的に検出して使用して、一意のマシン ID を生成します。

### クローンマシンでのホスト名変更の処理

Defender for Endpointは、`mdatp`サービス開始時にマシンのホスト名を読み取り、それをMicrosoft Defenderポータルでデバイスを表現するために使います。 サービス開始後にホスト名が変更された場合、Defender for Endpointはサービス再開まで一時的またはテンプレートのホスト名および対応するデバイスIDでマシンを報告し続けます。 `mdatp` サービスが再起動すると、Defender for Endpoint はマシンに新しいデバイス ID を割り当て、現在のホスト名でマシンを報告します。

ゴールデン イメージから作成されたマシンでは、最終ホスト名は、プロビジョニング サービス (`cloud-init` など)、クラウド プラットフォーム エージェント、またはカスタム起動スクリプトによる初回起動時に設定されることがよくあります。 これらのサービスは `mdatp` サービスと同時に実行可能です。 `mdatp`が先に始める場合、クローンの最終ホスト名ではなく、ゴールデンイメージからホスト名を取得します。

Important

ホスト名が `mdatp` サービスと同時に動作できるサービスによって設定されている場合、クローンマシンで `mdatp` サービスを開始する前にホスト名が安定していることを確認してください。

#### ホスト名が安定してからのみDefenderを起動してください

1. **ゴールデンイメージでは**、サービスを停止した後に無効にして、クローンが起動したときに自動的に起動しないようにしてください。

    ```bash
    sudo systemctl stop mdatp
    sudo systemctl disable mdatp
    ```
2. **各クローンマシンでは**、ホスト名を設定するサービスが終了し、最終値が確定するまで待ちます。
3. Defender サービスを有効にして開始してください。

    ```bash
    sudo systemctl enable --now mdatp
    ```

ホスト名を設定した後、既存のプロビジョニングやスタートアップ自動化から最後の2ステップを実行することができます。 例えば、`cloud-init` がホスト名を設定する場合:

```bash
#!/bin/bash
# Wait for cloud-init to finish provisioning, including setting the hostname.
cloud-init status --wait

# Optional: Confirm that the hostname is no longer the golden image hostname.
GOLDEN_IMAGE_HOSTNAME="<golden-image-hostname>"
until [ "$(hostname)" != "$GOLDEN_IMAGE_HOSTNAME" ]; do
  sleep 5
done

# Start Defender for Endpoint after the hostname is stable.
systemctl enable --now mdatp
```

待機条件を環境でホスト名を設定するサービスに合わせて調整してください。

#### クローンしたマシンを確認する

クローンマシンでサービス開始後、オンボーディングと正常性を確認してください:

```bash
mdatp health --field org_id
mdatp health --field healthy
mdatp health --field licensed
```

`org_id`にあなたの組織IDが表示されていること、`healthy`と`licensed`の両方が`true`を返していることを確認しましょう。 Microsoft Defenderポータルで、デバイスがクローンの最終ホスト名で表示されているか確認してください。

#### Defender の起動後にホスト名が変更された場合

Linuxサーバーのホスト名がDefender for Endpointの開始後に変更された場合、`mdatp`サービスを再起動して新しいホスト名を使用してください:

```bash
sudo systemctl restart mdatp
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-deploy-defender-for-endpoint-with-chef"} -->
## Chef を使用してLinuxに Defender for Endpoint を展開する方法 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-deploy-defender-for-endpoint-with-chef
- Service: defender-endpoint / linux
- Article date: 2026-05-21
- Summary: Chef を使用してLinuxに Defender for Endpoint をデプロイする方法について説明します。

重要

この記事には、サード パーティ製ツールに関する情報が含まれています。 これは統合シナリオの完了に役立ちますが、Microsoft ではサード パーティ製ツールのトラブルシューティング サポートを提供していません。  サポートについては、サード パーティベンダーにお問い合わせください。

### 概要

さまざまなツールと方法を使用して[、Linuxに Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux) を展開できます。 この記事では、次の 2 つの方法を使用して、Chef を使用してLinuxに Defender for Endpoint を大規模に展開する方法について説明します。

- インストーラー スクリプトを使用してインストールする
- デプロイをより詳細に制御するためにリポジトリを手動で構成する

別の方法を使用するには、「参照」セクション を参照 してください。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

### 前提条件

作業を開始する前に、前提条件とシステム要件の説明については、「[Linuxの Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites) の前提条件」を参照してください。

### オンボーディング パッケージをダウンロードする

警告

Defender for Endpoint インストール パッケージの再パッケージ化は、サポートされているシナリオではありません。 これにより、製品の整合性に悪影響を及ぼし、改ざんアラートや更新プログラムの適用に失敗したトリガーなど、悪影響を及ぼす可能性があります。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインし、[**System**&gt;**Settings**&gt;**Endpoints**&gt;**Device management**&gt;**Onboarding]** に移動します。
2. 最初のドロップダウン メニューで、オペレーティング システムとして **[Linux サーバー]** を選択します。 2 番目のドロップダウン メニューで、展開方法として [**お好みのLinux構成管理ツール**] を選択します。
3. [ **オンボード パッケージのダウンロード] を** 選択し、ファイルを `WindowsDefenderATPOnboardingPackage.zip`として保存します。
4. 次のコマンドを使用して、アーカイブの内容を抽出します。

    ```
    unzip WindowsDefenderATPOnboardingPackage.zip
    ```

    予想される出力は次のとおりです。

    ```
    Archive:  WindowsDefenderATPOnboardingPackage.zip
    inflating: mdatp_onboard.json
    ```

### ディレクトリ構造を作成する

開始する前に、Chef コンポーネントが既にインストールされていることを確認し、Chef が管理するLinux サーバー上の Defender for Endpoint へのデプロイに使用されるクックブックを格納するために、Chef リポジトリ (chef generate repo &lt;reponame&gt;) が存在することを確認します。

次のコマンドは、 **mdatp** という新しいクックブックの新しいフォルダー構造を作成します。 Defender for Endpoint デプロイの追加に使用するクックブックが既にある場合は、既存のクックブックを使用することもできます。

```bash
chef generate cookbook mdatp
```

クックブックが作成されたら、作成したクックブック フォルダー内にファイル フォルダーを作成します。

```bash
mkdir mdatp/files
```

`mdatp_onboard.json`を `/tmp` フォルダーにコピーします。

Chef Workstation で、クックブックの生成時に自動的に作成される **mdatp/recipes** フォルダーに移動します。 任意のテキスト エディター (vi や nano など) を使用して **、default.rb** ファイルの末尾に次の手順を追加し、ファイルを保存して閉じます: `include_recipe '::install_mdatp'`。

### クックブックを作成する

クックブックは、次のいずれかの方法で作成できます。

- [インストーラー スクリプトの使用](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-deploy-defender-for-endpoint-with-chef#create-a-cookbook-using-installer-script)
- [リポジトリを手動で構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-deploy-defender-for-endpoint-with-chef#create-a-cookbook-by-manually-configuring-repositories)

#### インストーラー スクリプトを使用してクックブックを作成する

1. インストーラー bash スクリプトをダウンロードします。 Microsoft GitHub リポジトリから [インストーラー bash スクリプト](https://github.com/microsoft/mdatp-xplat/blob/master/linux/installation/mde_installer.sh) をプルするか、次のコマンドを使用してダウンロードします。

    ```bash
    wget https://raw.githubusercontent.com/microsoft/mdatp-xplat/refs/heads/master/linux/installation/mde_installer.sh /tmp
    ```
2. レシピ フォルダー`~/cookbooks/mdatp/recipes/install_mdatp.rb` という名前の新しいレシピ ファイルを作成し、次のテキストをファイルに追加します。 [GitHub](https://github.com/microsoft/mdatp-xplat/blob/master/linux/installation/third_party_installation_playbooks/chef.install_mdatp_simplified.rb) から直接ファイルをダウンロードすることもできます。

    ```bash
    mdatp = "/etc/opt/microsoft/mdatp"
    
    #Download the onboarding json from tenant, keep the same at specific location
    onboarding_json = "/tmp/mdatp_onboard.json"
    
    #Download the installer script from: https://github.com/microsoft/mdatp-xplat/blob/master/linux/installation/mde_installer.sh
    #Place the same at specific location, edit this if needed
    mde_installer= "/tmp/mde_installer.sh"

    ## Invoke the mde-installer script 
    bash 'Installing mdatp using mde-installer' do
        code <<-EOS
        chmod +x #{mde_installer}
        #{mde_installer} --install --onboard #{onboarding_json}
        EOS
    end
    ```

注:

インストーラー スクリプトでは、チャネル、リアルタイム保護、バージョンなどの他のパラメーターもサポートされています。使用可能なオプションの一覧から選択するには、次のコマンドチェックヘルプを参照してください。`./mde_installer.sh --help`

#### リポジトリを手動で構成してクックブックを作成する

レシピ フォルダー`~/cookbooks/mdatp/recipes/install_mdatp.rb` という名前の新しいレシピ ファイルを作成し、次のテキストをファイルに追加します。 [Github](https://github.com/microsoft/mdatp-xplat/blob/master/linux/installation/third_party_installation_playbooks/chef.install_mdatp_manual.rb) から直接ファイルをダウンロードすることもできます。

```powershell
#Add Microsoft Defender
case node['platform_family']
when 'debian'
 apt_repository 'MDATPRepo' do
   arch               'amd64'
   cache_rebuild      true
   cookbook           false
   deb_src            false
   key                'BC528686B50D79E339D3721CEB3E94ADBE1229CF'
   keyserver          "keyserver.ubuntu.com"
   distribution       'jammy'
   repo_name          'microsoft-prod'
   components         ['main']
   uri                "https://packages.microsoft.com/ubuntu/22.04/prod"
 end
apt_package "mdatp"
when 'rhel'
 yum_repository 'microsoft-prod' do
   baseurl            "https://packages.microsoft.com/rhel/7/prod/"
   description        "Microsoft Defender for Endpoint"
   enabled            true
   gpgcheck           true
   gpgkey             "https://packages.microsoft.com/keys/microsoft.asc"
 end
 if node['platform_version'] <= 8 then
    yum_package "mdatp"
 else
    dnf_package "mdatp"
 end
end

#Create MDATP Directory
mdatp = "/etc/opt/microsoft/mdatp"
onboarding_json = "/tmp/mdatp_onboard.json"

directory "#{mdatp}" do
  owner 'root'
  group 'root'
  mode 0755
  recursive true
end

#Onboarding using tenant json 
file "#{mdatp}/mdatp_onboard.json" do
  content lazy { ::File.open(onboarding_json).read }
  owner 'root'
  group 'root'
  mode '0644'
  action :create_if_missing
end
```

注:

os ディストリビューション、配布バージョン番号、チャネル (prod/insider-fast、insiders-slow) とリポジトリ名を、デプロイ先のバージョンとデプロイ先のチャネルと一致するように変更できます。 `chef-client --local-mode --runlist  'recipe[mdatp]'`を実行して、Chef ワークステーションでクックブックをテストします。

### インストールに関する問題のトラブルシューティング

問題のトラブルシューティングを行うには:

1. インストール エラーが発生したときに自動的に生成されるログを検索する方法については、「 [ログのインストールの問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-resources#log-installation-issues)」を参照してください。
2. 一般的なインストールの問題については、「 [インストールの問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-install)」を参照してください。
3. デバイスの正常性が `false`されている場合は、「 [Defender for Endpoint エージェントの正常性の問題](https://learn.microsoft.com/ja-jp/defender-endpoint/health-status)」を参照してください。
4. 製品のパフォーマンスの問題については、「 [パフォーマンスの問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-perf)」を参照してください。
5. プロキシと接続の問題については、「 [クラウド接続の問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-connectivity)」を参照してください。 Microsoft からサポートを受けるために、サポート チケットを開き、 [クライアント アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)を使用して作成されたログ ファイルを指定します。

### LinuxでMicrosoft Defenderのポリシーを構成する方法

エンドポイントでウイルス対策または EDR 設定を構成するには、次のいずれかの方法を使用します。

- Linux[でのMicrosoft Defender for Endpointの設定に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)参照してください。
- Microsoft Defender ポータルで設定を構成するには、「[セキュリティ設定の管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)」を参照してください。

### MDATP クックブックをアンインストールする

Defender をアンインストールするには、次をクックブック `~/cookbooks/mdatp/recipes/uninstall_mdatp.rb`として保存します。

```powershell
#Uninstall the Defender package
case node['platform_family']
when 'debian'
 apt_package "mdatp" do
   action :remove
 end
when 'rhel'
 if node['platform_version'] <= 8
then
    yum_package "mdatp" do
      action :remove
    end
 else
    dnf_package "mdatp" do
      action :remove
    end
 end
end
```

この手順をレシピの一部として含める場合は、レシピ フォルダー内の`include_recipe ':: uninstall_mdatp` ファイルに`default.rb`を追加します。 `include_recipe '::install_mdatp'` ファイルから`default.rb`が削除されていることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-exclusions"} -->
## Microsoft Defender for Endpoint のLinuxの除外事項 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-exclusions
- Service: defender-endpoint / linux
- Article date: 2026-09-16
- Summary: Linux版のMicrosoft Defender for Endpointで、ファイル、フォルダ、プロセス、ファイル拡張子のアンチウイルスおよびグローバル除外の設定と検証方法を学びましょう。

除外設定を使って、Linux版のMicrosoft Defender for Endpointが信頼されたファイル、フォルダ、プロセス、ファイル拡張子をスキャンまたは監視するのを防ぎましょう。 除外項目は、組織固有のファイルやソフトウェアの誤検出を防ぐのに役立ちます。

Linux版Defender for Endpointは以下の除外範囲をサポートしています:

- **アンチウイルス** (範囲 `epp`):オンデマンドスキャン、リアルタイム保護(RTP)、挙動監視(BM)には除外が適用されますが、エンドポイントの検出・応答(EDR)可視性は保持されます。

    - アンチウイルススキャンから除外されたファイルは、EDRアラートやその他の検出を引き起こすことがあります。 EDRのみの除外を申請するには、[Microsoft サポートからMicrosoft 365 管理センターに連絡](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)してください。
- **グローバル** (範囲 `global`):除外はRTP、BM、EDRに適用され、関連するアンチウイルス検出、EDRアラート、除外品の可視性が停止されます。 グローバル除外はセンサーレベルで適用され、除外条件に合致するイベントは処理前にミュートされます。

    - Linuxバージョン`101.24092.0001`(2024年10月)以降のエンドポイントには、グローバル除外事項がDefenderで利用可能です。
    - グローバル除外はネットワーク保護には適用されません。 プロセス除外は、トラフィックの検査や除外されたプロセスのルールの強制を妨げ、ネットワーク保護に影響を与えることがあります。 詳細については、[Microsoft Defender for Endpointの除外事項および指標の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-overview#types-of-exclusions)をご覧ください。
    - グローバル除外は、Linux上のDefender for Endpointによるパフォーマンス問題を軽減するのに役立ちます。

警告

除外を定義すると、Linuxで Defender for Endpoint によって提供される保護が低下します。 除外の実装に関連するリスクを常に評価し、悪意のないと確信しているファイルのみを除外する必要があります。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

### サポートされている除外の種類

Linux版Defender for Endpointは以下の除外タイプをサポートしています:

- **ファイル拡張子**:デバイス上の任意の拡張子を持つすべてのファイル。

    - グローバル除外にはファイル拡張子の除外機能がありません。
    - **例**: `.test`
- **ファイル**:その完全なパスで識別される特定のファイル。

    - グローバル除外の場合は、除外を追加または削除する前にファイルパスが存在する必要があります。
    - **例**:
        - `/var/log/test.log`
        - `/var/log/*.log`
        - `/var/log/install.?.log`
- **フォルダ**:指定されたフォルダ内のすべてのファイルを再帰的に管理します。

    - **例**:
        - `/var/log/`
        - `/var/*/`
- **プロセス**:特定のプロセスで、その完全なパスまたはファイル名で識別され、プロセスによって開かれたすべてのファイルが識別されます。

    - ウイルス対策の除外については、パス全体かファイル名のいずれかを指定できます。 フル パスを使用することをお勧めします。
    - グローバル除外の場合は、システムの信頼性とセキュリティに必要なものだけを除外してください。 プロセスが既知かつ信頼されていることを確認し、その全パスを指定し、その信頼パスから一貫して始まっていることを確認します。
    - **例**:
        - `/bin/cat`
        - `cat`
        - `c?t`

重要

排除パスはシンボリックリンクではなく、ハードリンクでなければなりません。 パスがシンボリックリンクかどうかを確認するには、 `file <path-name>`を実行します。

#### ファイル、フォルダー、プロセスの除外に関するサポートワイルドカード

アンチウイルスファイル、フォルダ、プロセスの除外を定義する際に、以下のワイルドカードパターンを使用できます。 ワイルドカードはグローバル除外には対応していません。

- **アスタリスク (`*`)**: 0文字を含む任意の数の文字に一致します。 このワイルドカードがパスの最後に使われなければ、1つのフォルダだけを置き換えます。

    - アンチウイルス除外については、パスの最後に `*` ワイルドカードがあると、そのワイルドカードの親ファイルやサブディレクトリと一致します。
    - **例**:
        - `/var/*/tmp`:
            - **含まれる**もの: `/var/abc/tmp` および `/var/def/tmp` のファイルおよびそのサブフォルダ。
            - **含まれない**のは `/var/abc/log` や `/var/def/log`。
        - `/var/*/`:
            - **含まれる**もの:以下のようなサブディレクトリ内のファイル `/var/abc/`
            - **含まれません**: `/var` 直下のファイル。
- **クエスチョンマーク(`?`):**任意の単一文字に一致します。

    - **例**: `file?.log`
        - **含まれるもの**: `file1.log` と `file2.log`。
        - **含まれない**: `file123.log`。

### 除外を構成する

除外を設定するには、以下のいずれかの方法を用いてください。

#### 管理されたJSONを使って除外を設定

企業環境では、PuppetやAnsibleなどの構成管理ツールを使って、 `mdatp_managed.json` to `/etc/opt/microsoft/mdatp/managed/`という名前の構成プロファイルを展開します。 詳細については、「[Linuxでの Defender for Endpoint の基本設定の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)」を参照してください。

次の `mdatp_managed.json` 例は、ファイル、フォルダー、拡張機能、およびプロセスのウイルス対策とグローバル除外を構成する方法を示しています。

```JSON
{
   "exclusionSettings":{
     "exclusions":[
        {
           "$type":"excludedPath",
           "isDirectory":true,
           "path":"/home/*/git<EXAMPLE DO NOT USE>",
           "scopes": [
              "epp"
           ]
        },
        {
           "$type":"excludedPath",
           "isDirectory":true,
           "path":"/run<EXAMPLE DO NOT USE>",
           "scopes": [
              "global"
           ]
        },
        {
           "$type":"excludedPath",
           "isDirectory":false,
           "path":"/var/log/system.log<EXAMPLE DO NOT USE><EXCLUDED IN ALL SCENARIOS>",
           "scopes": [
              "epp", "global"
           ]
        },
        {
           "$type":"excludedFileExtension",
           "extension":".pdf<EXAMPLE DO NOT USE>",
           "scopes": [
              "epp"
           ]
        },
        {
           "$type":"excludedFileName",
           "name":"/bin/cat<EXAMPLE DO NOT USE><NO SCOPE PROVIDED - GLOBAL CONSIDERED>"
        }
     ],
     "mergePolicy":"admin_only"
   }
}
```

#### エンドポイント セキュリティ設定管理にDefenderを使用して除外を構成する

注:

始める前に、[Defender for Endpointのセキュリティ設定管理の前提](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/security-settings-management#prerequisites)条件を必ず確認してください。

Microsoft Intune管理センターやMicrosoft Defenderポータルを使って除外をエンドポイントのセキュリティポリシーとして管理し、Microsoft Entraグループにポリシーを割り当てることができます。 セキュリティ設定管理を初めて使う場合は、以下の手順を踏んでください:

##### ステップ1:Linuxのセキュリティ設定管理を有効にする

1. Microsoft Defenderポータルのhttps://security.microsoft.com/securitysettings/endpoints/configuration_managementにある**エンドポイント**&gt;**構成管理**&gt;**強制スコープ**ページにアクセスしてください。
2. **執行範囲**ページで、設定**管理を有効にする**セクションで以下の設定を確認してください:
    - **Linuxデバイス**を選択し、以下のいずれかの値を選択します。
        - 「 **タグ付けされたデバイス」** を選択して、選択したデバイスでセキュリティ設定の管理をテストします。 各テストデバイスに `MDE-Management` タグを追加します。 手順やその他のタグ付け方法については、「 [デバイスタグの作成および管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags#create-tags)」を参照してください。
        - すべての **デバイスを選択して、** 対象となるすべてのLinuxデバイスを登録してください。

ほとんどのデバイスは数分以内に割り当てられたポリシーを登録・適用しますが、一部のデバイスは最大24時間かかることもあります。

##### ステップ2:Microsoft Entraデバイスグループを作成する

Linuxオペレーティングシステムタイプに基づく動的なMicrosoft Entraデバイスグループを作成します。 動的メンバーシップは自動的にマッチングデバイスを追加するため、グループメンバーシップを手動で管理する必要はありません。 セキュリティ[設定管理については、「Microsoft Entraグループを作成する](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/security-settings-management#create-microsoft-entra-groups)」をご覧ください。

##### ステップ3:Linux除外ポリシーを作成する

詳細な手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy) 」(リンクが新しいタブで開きます)をご覧ください。

Defenderポータルの**エンドポイントセキュリティポリシー**ページの**Linuxポリシー**タブでポリシーを作成する際、以下の特定の設定をhttps://security.microsoft.com/policy-inventory?osPlatform=Linuxしてください:

- **プラットフォームを選択し**てください: **Linux**を選択します。
- **テンプレートを選択し**てください:
    - グローバルウイルス対策およびEDR除外については、**Microsoft Defender Global Exclusions (AV+EDR)**を選択してください。
    - ウイルス対策の除外設定については、**Microsoft Defender Antivirus の除外**を選択してください。

ポリシー作成ウィザードでは、以下の設定をご利用ください:

- **設定タブ** :このプロファイルで管理したい設定を設定してください。
- **割り当てタブ**:割り当てグループの制限は、Defender for Endpointのセキュリティ設定管理で管理されるデバイスに適用されます。 詳細については、「 [割り当て」の手順を](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy)参照してください。

#### コマンド ラインを使用して除外を構成する

利用可能なサブコマンドや除外管理のオプションを見るには、 `mdatp exclusion` コマンドを実行します:

```bash
mdatp exclusion
```

##### コマンドの構文

以下の構文は、利用可能な除外サブコマンド、オプション、値をまとめています。

```text
mdatp exclusion {extension {add|remove} --name <extension> | file {add|remove} --path <file-path> [--scope {epp|global}] | folder {add|remove} --path <folder-path> [--scope {epp|global}] | process {add|remove} {--path <process-path> [--scope {epp|global}] | --name <process-name> [--scope epp]} | list}
```

注:

除外を削除する際は、追加時に使ったのと同じ範囲を指定してください。

`--scope` オプションのデフォルト値は `epp` であるため、このオプションは `global` の除外に対してのみ指定してください。

`--scope`オプションが導入される前は、すべてのコマンドライン除外は`epp`スコープを使用していました。 既存の除外は引き続き `epp`を使っています。

除外値にワイルドカードが含まれている場合は、その値を二重引用符で囲みます。 この構文により、 `mdatp` 処理前にシェルがワイルドカードを展開するのを防ぎます。

##### ファイル拡張子の除外情報の追加または削除

ファイル拡張子の除外はアンチウイルス(`epp`)の範囲のみをサポートします。 以下のコマンドは `.txt` 拡張除外を追加および削除します:

```bash
mdatp exclusion extension add --name .txt

mdatp exclusion extension remove --name .txt
```

##### ファイルの除外追加または削除

`global`スコープで除外を追加または削除する前に、そのファイルが存在する必要があります。

以下のコマンドは、ウイルス対策(`epp`)ファイルの除外を追加または削除します。

```bash
mdatp exclusion file add --path /var/log/dummy.log

mdatp exclusion file remove --path /var/log/dummy.log
```

以下のコマンドは、グローバルファイルの除外を追加または削除します:

```bash
mdatp exclusion file add --path /var/log/dummy.log --scope global

mdatp exclusion file remove --path /var/log/dummy.log --scope global
```

##### フォルダ除外の追加または削除

以下のコマンドで、ウイルス対策(`epp`)フォルダの除外を追加・削除します。

```bash
mdatp exclusion folder add --path /var/log/

mdatp exclusion folder remove --path /var/log/
```

以下のコマンドは、グローバルフォルダの除外を追加または削除します:

```bash
mdatp exclusion folder add --path /var/log/ --scope global

mdatp exclusion folder remove --path /var/log/ --scope global
```

除外したいフォルダごとにコマンドを一度ずつ実行してください。 異なるフォルダに異なるスコープを割り当てることができます。

アンチウイルスフォルダの除外機能はワイルドカードをサポートしています。 以下のコマンドは `*/var/*/tmp/*`のパスを除外しますが、 `*/var/this-subfolder/log*`のような兄弟フォルダは除外しません。

```bash
mdatp exclusion folder add --path "/var/*/tmp"
```

`/var/`の下のすべてのパスを除外するには、以下のいずれかのコマンドを使用します。

```bash
mdatp exclusion folder add --path "/var/"

mdatp exclusion folder add --path "/var/*/"
```

##### プロセス除外の追加または削除

グローバルプロセス除外については、 `--path`を使ってプロセスパス全体を指定します。 以下のコマンドは、グローバルプロセスの除外を追加または削除します:

```bash
mdatp exclusion process add --path /usr/bin/cat --scope global

mdatp exclusion process remove --path /usr/bin/cat  --scope global
```

アンチウイルス(`epp`)プロセスの除外については、プロセス名やフルパスを指定することができます。 以下のコマンドは、名前でアンチウイルスプロセスの除外を追加・削除します。

```bash
mdatp exclusion process add --name cat

mdatp exclusion process remove --name cat
```

除外したい各プロセスごとにコマンドを1回ずつ実行します。 異なるプロセスに異なるスコープを割り当てることができます。

### 除外事項をEICARテストファイルで検証してください

[EICARテストファイル](https://www.eicar.org/download-anti-malware-testfile/)は、アンチウイルス製品によってマルウェアとして認識される標準的な文字列を含む小さく無害なテキストファイルです。 本物のマルウェアを使わずに除外が機能するかどうか安全に確認できます。 Linux版のDefender for Endpointはファイル名ではなく、その内容でファイルを検出します。

除外をテストする前に、リアルタイム保護が有効になっているかを確認してください。 以下のコマンドを実行し、`true` が返されることを確認します:

```bash
mdatp health --field real_time_protection_enabled
```

EICARテストファイルは、検証したい除外事項とファイル名、拡張子、場所が一致するように作成してください:

- 特定のファイル名を使うか、特定のフォルダにファイルを作成してファイルやフォルダの除外を検証してください。
- 除外された拡張子のファイル名を使って、その除外を検証してください。

もしDefender for Endpointがファイルを検出した場合、除外は機能しません。 ファイルが存在し、Defender for Endpointが検出しなければ除外は機能します。

これらのステップは、ファイル、フォルダ、ファイル拡張子の除外を検証するために設計されています。 ファイルの作成や開くプロセスによって異なるプロセス除外の一般的なテストは提供されていません。

除外事項に合致するEICARテストファイルを作成するには、以下のいずれかの方法を用いてください。

- **インターネット接続時**:テストファイルをダウンロードするには以下の `curl` 構文を使ってください。

    ```bash
    curl -o <file-name-or-path> https://secure.eicar.org/eicar.com.txt
    ```

    例えば、 `.testing` 拡張子を除外した場合、その拡張子でテストファイルをダウンロードしてください:

    ```bash
    curl -o test.testing https://secure.eicar.org/eicar.com.txt
    ```

    フォルダ除外をテストするには、そのフォルダ内のコマンドを実行してください。
- **インターネット接続がない場合**:EICARテストファイルをローカルで作成してください。 例えば、除外事項に合致するファイル名やパスに `test.txt` を変更するといった例です:

    ```bash
    echo 'X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*' > test.txt
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-install-manually"} -->
## Linux 用 Microsoft Defender for Endpoint を手動で展開する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-manually
- Service: defender-endpoint / linux
- Article date: 2026-03-20
- Summary: コマンド ラインから手動で Linux 用 Microsoft Defender for Endpoint を展開する方法について説明します。

さまざまなツールと方法を使用して[、Linuxに Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux) を展開できます。 この記事では、手動で Defender for Endpoint をLinuxに展開する方法について説明します。 別の方法を使用するには、「 関連コンテンツ」セクションを参照してください。

注:

[Defender 展開ツールの展開](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-defender-deployment-tool)方法を使用することを強くお勧めします。これは、オンボード プロセスを簡素化し、手動タスクを減らし、新しいインストール、アップグレード、アンインストールなど、幅広い展開シナリオをサポートするためです。 詳細については、ドキュメントを参照してください。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

### 手動デプロイ手順

展開を成功させるには、次のすべてのタスクを完了する必要があります。

- 前提条件とシステム要件
- Linux ソフトウェア リポジトリを構成する
    - RHEL とバリアント (CentOS、Fedora、Oracle Linux、Amazon Linux 2、ロッキー、アルマ)
    - SLES とバリエーション
    - Ubuntu および Debian システム
    - マリナー
- カスタム インストール先向けの事前設定
- アプリケーションのインストール
    - RHEL とバリアント (CentOS、Fedora、Oracle Linux、Amazon Linux 2、ロッキー、アルマ)
    - SLES とバリエーション
    - Ubuntu および Debian システム
    - マリナー
- オンボーディング パッケージをダウンロードする
- クライアント構成

### 前提条件とシステム要件

開始する前に、現在のソフトウェア バージョンの前提条件とシステム要件の説明については、「[Linuxの Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites) の前提条件」を参照してください。

警告

製品のインストール後にオペレーティング システムを新しいメジャー バージョンにアップグレードするには、製品を再インストールする必要があります。 この記事の手順に従って、Linux アプリケーション上の既存の Defender for Endpoint を[アンインストール](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-off-board-endpoints#uninstall-the-defender-application-from-a-linux-server)し、オペレーティング システムをアップグレードしてから、Linuxに Defender for Endpoint を再構成する必要があります。

### Linux ソフトウェア リポジトリを構成する

Linux上の Defender for Endpoint は、*insiders-fast*、*insiders-slow*、または のいずれかのチャネル (`prod`) から展開できます。 これらの各チャネルは、Linux ソフトウェア リポジトリに対応します。 この記事の手順では、これらのリポジトリのいずれかを使用するようにデバイスを構成する方法について説明します。

チャネルの選択により、デバイスに提供される更新プログラムの種類と頻度が決まります。 *insiders-fast* のデバイスは、更新プログラムと新機能を最初に受け取り、その後に *insiders-slow*、最後に `prod` が続きます。

新機能をプレビューし、早期フィードバックを提供するには、社内の一部のデバイスを *、Insider-fast* または *insider-slow* を使用するように構成することをお勧めします。

警告

初期インストール後にチャネルを切り替えるには、製品を再インストールする必要があります。 製品チャネルを切り替えるには:既存のパッケージをアンインストールし、新しいチャネルを使用するようにデバイスを再構成し、このドキュメントの手順に従って新しい場所からパッケージをインストールします。

#### RHEL とバリアント (CentOS、Fedora、Oracle Linux、Amazon Linux 2、ロッキー、アルマ)

`dnf`または`yum` パッケージ マネージャーを使用して、RHEL とそのバリアントのLinuxに Defender for Endpoint を展開できます。 次のセクションの手順には、両方のパッケージ マネージャーのコマンドが含まれています。関連するものだけを使用してください。

1. 使用する `dnf-plugins-core` または `yum-utils` がインストールされていない場合は、次のいずれかをインストールします。

    ```bash
    sudo dnf install dnf-plugins-core
    ```

    または

    ```bash
    sudo yum install yum-utils
    ```
2. ディストリビューションとバージョンに適したパッケージを見つけます。 次の表を使用して、パッケージを見つけるのに役立ててください。

    | ディストリビューションとバージョン | パッケージ |
    | --- | --- |
    | アルマ8.4以降 | https://packages.microsoft.com/config/alma/8/prod.repo |
    | アルマ9.2以降 | https://packages.microsoft.com/config/alma/9/prod.repo |
    | RHEL/Centos/Oracle 9.0-9.8 | https://packages.microsoft.com/config/rhel/9/prod.repo |
    | RHEL/Centos/Oracle 8.0-8.10 | https://packages.microsoft.com/config/rhel/8/prod.repo |
    | RHEL/Centos/Oracle 7.2-7.9 | https://packages.microsoft.com/config/rhel/7.2/prod.repo |
    | Amazon Linux 2 | https://packages.microsoft.com/config/amazonlinux/2/prod.repo |
    | Amazon Linux 2023 | https://packages.microsoft.com/config/amazonlinux/2023/prod.repo |
    | Fedora 33 | https://packages.microsoft.com/config/fedora/33/prod.repo |
    | Fedora 34 | https://packages.microsoft.com/config/fedora/34/prod.repo |
    | ロッキー 8.7 以上 | https://packages.microsoft.com/config/rocky/8/prod.repo |
    | ロッキー 9.2 以上 | https://packages.microsoft.com/config/rocky/9/prod.repo |

    注:

    お使いのディストリビューションとバージョンについて、`https://packages.microsoft.com/config/rhel/`の下でメジャー、次にマイナーの順に最も近いエントリを特定してください。

    ヒント

    Ksplice などのオンライン カーネル パッチ適用ツールは、Defender for Endpoint が実行されている場合、予期しない OS の安定性につながる可能性があります。 オンラインカーネルパッチ適用を実行する前に、Defender for Endpoint デーモンを一時的に停止することをお勧めします。 カーネルが更新されると、Linuxの Defender for Endpoint を安全に再起動できます。 このアクションは、Oracle Linuxを実行しているシステムで特に重要です。
3. 次のコマンドで、*[バージョン]* と *[チャネル]* を特定した情報に置き換えます。

    ```bash
    sudo dnf config-manager --add-repo https://packages.microsoft.com/config/rhel/[version]/[channel].repo
    ```

    または

    ```bash
    sudo yum-config-manager --add-repo=https://packages.microsoft.com/config/rhel/[version]/[channel].repo
    ```

    ヒント

    hostnamectl コマンドを使用して、リリース *[バージョン]* を含むシステム関連情報を識別します。

    たとえば、CentOS 8 を実行していて、`prod` チャネルからLinuxに Defender for Endpoint を展開する場合は、次のようになります。

    ```bash
    sudo dnf config-manager --add-repo https://packages.microsoft.com/config/rhel/8/prod.repo
    ```

    または

    ```bash
    sudo yum-config-manager --add-repo=https://packages.microsoft.com/config/rhel/8/prod.repo
    ```

    または、選択したデバイスの新機能を調べる場合は、Linuxに Defender for Endpoint を *insiders-fast* チャネルに展開することもできます。

    ```bash
    sudo dnf config-manager --add-repo https://packages.microsoft.com/config/rhel/8/insiders-fast.repo
    ```

    または

    ```bash
    sudo yum-config-manager --add-repo=https://packages.microsoft.com/config/rhel/8/insiders-fast.repo
    ```
4. Microsoft GPG 公開キーをインストールします。

    ```bash
    sudo rpm --import https://packages.microsoft.com/keys/microsoft.asc
    ```

#### SLES とバリエーション

注:

お使いのディストリビューションとバージョンについて、`https://packages.microsoft.com/config/sles/`の下でメジャー、次にマイナーの順に最も近いエントリを特定してください。

1. 次のコマンドで、*[ディストリビューション]* と *[バージョン]* を特定した情報に置き換えます。

    ```bash
    sudo zypper addrepo -c -f -n microsoft-[channel] https://packages.microsoft.com/config/[distro]/[version]/[channel].repo
    ```

    ヒント

    SPident コマンドを使用して、リリース *[バージョン]* を含むシステム関連情報を特定します。

    たとえば、SLES 12 を実行していて、`prod` チャネルからLinuxに Defender for Endpoint をデプロイする場合は、次のようになります。

    ```bash
    sudo zypper addrepo -c -f -n microsoft-prod https://packages.microsoft.com/config/sles/12/prod.repo
    ```
2. Microsoft GPG 公開キーをインストールします。

    ```bash
    sudo rpm --import https://packages.microsoft.com/keys/microsoft.asc
    ```

#### Ubuntu および Debian システム

1. まだインストールされていない場合は、`curl` をインストールします。

    ```bash
    sudo apt install curl
    ```
2. まだインストールされていない場合は、`libplist-utils` をインストールします。

    ```bash
    sudo apt install libplist-utils
    ```

    注:

    お使いのディストリビューションとバージョンについて、`https://packages.microsoft.com/config/[distro]/`の下でメジャー、次にマイナーの順に最も近いエントリを特定してください。
3. 次のコマンドで、[ *distro]* と *[version] を* 特定した情報に置き換えます。

    ```bash
    curl -o microsoft.list https://packages.microsoft.com/config/[distro]/[version]/[channel].list
    ```

    ヒント

    hostnamectl コマンドを使用して、リリース *[バージョン]* を含むシステム関連情報を識別します。

    たとえば、Ubuntu 18.04 を実行していて、`prod` チャネルからLinuxに Defender for Endpoint を展開する場合は、次のようになります。

    ```bash
    curl -o microsoft.list https://packages.microsoft.com/config/ubuntu/18.04/prod.list
    ```
4. リポジトリ構成をインストールします。

    ```bash
    sudo mv ./microsoft.list /etc/apt/sources.list.d/microsoft-[channel].list
    ```

    たとえば、チャネル `prod` 選択した場合は、次のようになります。

    ```bash
    sudo mv ./microsoft.list /etc/apt/sources.list.d/microsoft-prod.list
    ```
5. まだインストールされていない場合は、`gpg` パッケージをインストールします。

    ```bash
    sudo apt install gpg
    ```

    `gpg`が使用できない場合は、`gnupg`をインストールします。

    ```bash
    sudo apt install gnupg
    ```
6. Microsoft GPG 公開キーをインストールします。

    - Debian 11/Ubuntu 22.04 以前の場合は、次のコマンドを実行します。

        ```bash
        curl -sSL https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor | sudo tee /etc/apt/trusted.gpg.d/microsoft.gpg > /dev/null
        sudo chmod o+r /etc/apt/trusted.gpg.d/microsoft.gpg
        ```
    - Debian 12、Ubuntu 24.04 以降の場合は、次のコマンドを実行します。

        ```bash
        curl -sSL https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor | sudo tee /usr/share/keyrings/microsoft-prod.gpg > /dev/null
        sudo chmod o+r /usr/share/keyrings/microsoft-prod.gpg
        ```
    - Debian 13 以降の場合は、次のコマンドを実行します。

        ```bash
        curl -sSL https://packages.microsoft.com/keys/microsoft-2025.asc | gpg --dearmor | sudo tee /usr/share/keyrings/microsoft-prod.gpg > /dev/null
        sudo chmod o+r /usr/share/keyrings/microsoft-prod.gpg
        ```
7. まだインストールされていない場合は、HTTPS ドライバーをインストールします。

    ```bash
    sudo apt install apt-transport-https
    ```
8. リポジトリ メタデータを更新します。

    ```bash
    sudo apt update
    ```

#### マリナー

1. まだインストールされていない場合は、`dnf-plugins-core` をインストールします。

    ```bash
    sudo dnf install dnf-plugins-core
    ```
2. 必要なリポジトリを構成して有効にします。

    注:

    Mariner では、Insider Fast Channel は使用できません。

    `prod` チャネルからLinuxに Defender for Endpoint を展開する場合。 次のコマンドを使用します

    ```bash
    sudo dnf install mariner-repos-extras
    sudo dnf config-manager --enable mariner-official-extras
    ```

    または、選択したデバイスの新機能を調べる場合は、Linuxに Defender for Endpoint を *insiders-slow* チャネルに展開することもできます。 次のコマンドを使用します。

    ```bash
    sudo dnf install mariner-repos-extras-preview
    sudo dnf config-manager --enable mariner-official-extras-preview
    ```

### カスタムの場所にインストールするための事前設定

これらの手順は、Defender をカスタムの場所にインストールする場合にのみ適用されます。 カスタムの場所にMicrosoft Defender for Endpointをインストールする方法の詳細については、「[手動インストール: プレインストールのセットアップ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-custom-location-installation#manual-installation-preinstallation-setup)」を参照してください。

カスタムの場所へのインストールの詳細については、「カスタムの場所への[Linuxでの Defender for Endpoint の展開の有効化](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-custom-location-installation)」を参照してください。

### アプリケーションのインストール

次のセクションのコマンドを使用して、Linuxディストリビューションに Defender for Endpoint をインストールします。

#### RHEL とバリアント (CentOS、Fedora、Oracle Linux、Amazon Linux 2、ロッキー、アルマ)

```bash
sudo dnf install mdatp
```

または

```bash
sudo yum install mdatp
```

注:

デバイスに複数の Microsoft リポジトリが構成されている場合は、パッケージのインストール元のリポジトリを指定できます。 次の例は、このデバイスで `production` リポジトリ チャネルも構成されている場合に、`insiders-fast` チャネルからパッケージをインストールする方法を示しています。 この状況は、デバイスで複数の Microsoft 製品を使用している場合に発生する可能性があります。 サーバーのディストリビューションとバージョンによっては、リポジトリ エイリアスが次の例のものと異なる場合があります。

```bash
# list all repositories
sudo dnf repolist
```

または

```bash
# list all repositories
sudo yum repolist
```

```console
...
packages-microsoft-com-prod               packages-microsoft-com-prod        316
packages-microsoft-com-prod-insiders-fast packages-microsoft-com-prod-ins      2
...
```

たとえば、運用リポジトリからパッケージをインストールするには、次のようにします。

```bash
sudo dnf --enablerepo=packages-microsoft-com-prod install mdatp
```

または

```bash
sudo yum --enablerepo=packages-microsoft-com-prod install mdatp
```

#### SLES とバリエーション

```bash
sudo zypper install mdatp
```

注:

デバイスに複数の Microsoft リポジトリが構成されている場合は、パッケージのインストール元のリポジトリを指定できます。 次の例は、このデバイスで `production` リポジトリ チャネルも構成されている場合に、`insiders-fast` チャネルからパッケージをインストールする方法を示しています。 この状況は、デバイスで複数の Microsoft 製品を使用している場合に発生する可能性があります。

```bash
zypper repos
```

```console
...
#  | Alias | Name | ...
XX | packages-microsoft-com-insiders-fast | microsoft-insiders-fast | ...
XX | packages-microsoft-com-prod | microsoft-prod | ...
...
```

```bash
sudo zypper install packages-microsoft-com-prod:mdatp
```

#### Ubuntu および Debian システム

```bash
sudo apt install mdatp
```

注:

デバイスに複数の Microsoft リポジトリが構成されている場合は、パッケージのインストール元のリポジトリを指定できます。 次の例は、このデバイスで `production` リポジトリ チャネルも構成されている場合に、`insiders-fast` チャネルからパッケージをインストールする方法を示しています。 この状況は、デバイスで複数の Microsoft 製品を使用している場合に発生する可能性があります。

次のコード スニペットのバージョン番号とリリース コード名は例です。 bash コマンドが返す実際のリリース コード名を使用します。

```bash
cat /etc/apt/sources.list.d/*
```

```console
deb [arch=arm64,armhf,amd64] https://packages.microsoft.com/config/ubuntu/18.04/prod insiders-fast main
deb [arch=amd64] https://packages.microsoft.com/config/ubuntu/18.04/prod bionic main
```

```bash
sudo apt -t bionic install mdatp
```

注:

auditD を不変モードで実行している場合を除き、LinuxにMicrosoft Defender for Endpointをインストールまたは更新した後に再起動する必要はありません。

#### マリナー

```bash
sudo dnf install mdatp
```

注:

デバイスに複数の Microsoft リポジトリが構成されている場合は、パッケージのインストール元のリポジトリを指定できます。 次の例は、このデバイスで `production` リポジトリ チャネルも構成されている場合に、`insiders-slow` チャネルからパッケージをインストールする方法を示しています。 この状況は、デバイスで複数の Microsoft 製品を使用している場合に発生する可能性があります。

```bash
sudo dnf config-manager --disable mariner-official-extras-preview
sudo dnf config-manager --enable mariner-official-extras
```

### オンボーディング パッケージをダウンロードする

[Microsoft Defender ポータル](https://security.microsoft.com)からオンボード パッケージをダウンロードします。

警告

Defender for Endpoint インストール パッケージの再パッケージ化は、サポートされているシナリオではありません。 これにより、製品の完全性に悪影響を及ぼし、改ざんアラートのトリガーや更新プログラムの適用失敗などを含むが、これらに限定されない不具合が生じる可能性があります。

重要

この手順を実行しないと、実行されたすべてのコマンドに、製品がライセンスされていないことを示す警告メッセージが表示されます。 また、 `mdatp health` コマンドは `false` の値を返します。

1. Microsoft Defender ポータルで、**System**&gt;**Settings**&gt;**Endpoints**&gt;**Device Management**&gt;**Onboarding に移動します**。
2. 最初のドロップダウン メニューで、オペレーティング システムとして **[Linux サーバー]** を選択します。 2 番目のドロップダウン メニューで、展開方法として **[ローカル スクリプト]** を選択します。
3. **[オンボーディング パッケージをダウンロードする]** を選択します。 ファイルを `WindowsDefenderATPOnboardingPackage.zip`として保存します。
4. コマンド プロンプトから、ファイルがあることを確認し、アーカイブの内容を抽出します。

    ```bash
    ls -l
    ```

    ```console
    total 8
    -rw-r--r-- 1 test  staff  5752 Feb 18 11:22 WindowsDefenderATPOnboardingPackage.zip
    ```

    ```bash
    unzip WindowsDefenderATPOnboardingPackage.zip
    ```

    ```console
    Archive:  WindowsDefenderATPOnboardingPackage.zip
    inflating: MicrosoftDefenderATPOnboardingLinuxServer.py
    ```

### クライアントの構成

1. ターゲット デバイスに `MicrosoftDefenderATPOnboardingLinuxServer.py` をコピーします。

    注:

    最初に、クライアント デバイスはorganizationに関連付けられていないので、*orgId* 属性は空白です。

    ```bash
    mdatp health --field org_id
    ```
2. シナリオに応じて、次のいずれかのコマンドを実行します。

    注:

    このコマンドを実行するには、ディストリビューションとバージョンに応じて、デバイスに `python` または `python3` がインストールされている必要があります。 必要に応じて、「[Linuxに Python をインストールする手順」を](https://opensource.com/article/20/4/install-python-linux)参照してください。

    RHEL 8.x または Ubuntu 20.04 以降を実行している場合は、 `python3`を使用する必要があります。 次のコマンドを実行します。

    ```bash
    sudo python3 MicrosoftDefenderATPOnboardingLinuxServer.py
    ```

    その他のディストリビューションとバージョンの場合は、 `python`を使用する必要があります。 次のコマンドを実行します。

    ```bash
    sudo python MicrosoftDefenderATPOnboardingLinuxServer.py
    ```
3. デバイスが組織に関連付けられていることを確認し、有効な組織 ID を報告します。

    ```bash
    mdatp health --field org_id
    ```
4. 次のコマンドを実行して、製品の正常性状態を確認します。 `true` の戻り値は、製品が期待どおりに機能していることを示します。

    ```bash
    mdatp health --field healthy
    ```

    重要

    製品が初めて起動すると、最新のマルウェア対策定義がダウンロードされます。 このプロセスは、ネットワーク接続によっては数分かかる場合があります。 この間、前述のコマンドは `false` の値を返します。 次のコマンドを使用して、定義の更新の状態を確認できます。

    ```bash
    mdatp health --field definitions_status
    ```

    また、最初のインストールが完了した後にプロキシを構成する必要がある場合もあります。 「[静的プロキシ検出のための Linux 用 Defender for Endpoint の構成: インストール後の構成](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-static-proxy-configuration#post-installation-configuration)」を参照してください。
5. ウイルス対策検出テストを実行して、デバイスが適切にオンボードされ、サービスに報告されていることを確認します。 新しくオンボードされたデバイスで次の手順を実行します。

    1. リアルタイム保護が有効になっていることを確認します (`true` が次のコマンドを実行した結果として示されます)。

        ```bash
        mdatp health --field real_time_protection_enabled
        ```

        有効になっていない場合は、次のコマンドを実行します。

        ```bash
        mdatp config real-time-protection --value enabled
        ```
    2. 検出テストを実行するには、ターミナル ウィンドウを開き、次のコマンドを実行します。

        ```bash
        curl -o /tmp/eicar.com.txt https://secure.eicar.org/eicar.com.txt
        ```
    3. 次のいずれかのコマンドを使用して、zip ファイルでより多くの検出テストを実行できます。

        ```bash
        curl -o /tmp/eicar_com.zip https://secure.eicar.org/eicar_com.zip
        curl -o /tmp/eicarcom2.zip https://secure.eicar.org/eicarcom2.zip
        ```

        ファイルは、Linuxの Defender for Endpoint によって検疫する必要があります。
    4. 次のコマンドを使用して、検出されたすべての脅威を一覧表示します。

        ```bash
        mdatp threat list
        ```
6. EDR 検出テストを実行し、検出をシミュレートして、デバイスが適切にオンボードされ、サービスに報告されていることを確認します。 新しくオンボードされたデバイスで次の手順を実行します。

    1. オンボードされた Linux サーバーがDefender ポータルに表示されることを確認します。 これがマシンの最初のオンボーディングである場合、表示されるまで最大 20 分かかります。
    2. オンボードされたLinux サーバーに[スクリプト ファイル](https://aka.ms/MDE-Linux-EDR-DIY)をダウンロードして抽出し、次のコマンドを実行します。`./mde_linux_edr_diy.sh`

        数分後、Microsoft Defender XDRで検出を発生させる必要があります。
    3. アラートの詳細、マシンのタイムラインを確認し、一般的な調査手順を実行します。

### ソフトウェア要件

詳細については、「 [ソフトウェア要件](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites#software-requirements)」を参照してください。

### インストールに関する問題のトラブルシューティング

インストールの問題が発生した場合は、自己トラブルシューティングのために、次の手順に従います。

1. インストール エラーが発生したときに自動的に生成されるログを検索する方法については、「 [ログのインストールの問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-resources#log-installation-issues)」を参照してください。
2. 一般的なインストールの問題については、「 [インストールの問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-install)」を参照してください。
3. デバイスの正常性が `false` の場合は、[Defender for Endpoint エージェントの正常性の問題](https://learn.microsoft.com/ja-jp/defender-endpoint/health-status)を参照してください。
4. 製品のパフォーマンスの問題については、「 [パフォーマンスの問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-perf)」を参照してください。
5. プロキシと接続の問題については、「 [クラウド接続の問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-connectivity)」を参照してください。

Microsoft からサポートを受けるために、サポート チケットを開き、 [クライアント アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)を使用して作成されたログ ファイルを指定します。

### チャネルを切り替える方法

たとえば、チャネルを Insiders-Fast から運用環境に変更するには、次の操作を行います。

1. Linuxで`Insiders-Fast channel`バージョンの Defender for Endpoint をアンインストールします。

    ```bash
    sudo dnf remove mdatp
    ```

    または

    ```bash
    sudo yum remove mdatp
    ```
2. Linux Insiders-Fast チャネルで Defender for Endpoint を無効にする

    ```bash
    sudo dnf config-manager --disable packages-microsoft-com-fast-prod
    ```

    または

    ```bash
    sudo yum-config-manager --disable packages-microsoft-com-fast-prod
    ```
3. `Production channel`を使用してLinuxにMicrosoft Defender for Endpointを再インストールし、[Microsoft Defender ポータル](https://security.microsoft.com)でデバイスをオンボードします。

### Linuxで Defender for Endpoint のポリシーを構成する方法

ウイルス対策と EDR の設定を構成するには、次の記事を参照してください。

- [Defender for Endpoint セキュリティ設定管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)では、Microsoft Defender ポータルで設定を構成する方法について説明します。 (*このメソッドをお勧めします*)。
- [Linuxで Defender for Endpoint の基本設定を設定](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)すると、構成できる設定が説明されます。

### Linuxで Defender for Endpoint をアンインストールする

手動アンインストールの場合は、Linuxディストリビューションに対して次のコマンドを実行します。

- `sudo dnf remove mdatp`または、RHEL とバリアント (CentOS および Oracle Linux) の`sudo yum remove mdatp` (パッケージ マネージャーによって異なります)。
- `sudo zypper remove mdatp` SLES とバリアントの場合。
- `sudo apt purge mdatp` Ubuntu および Debian システムの場合。
- `sudo dnf remove mdatp` マリナー用
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-install-with-ansible"} -->
## Ansible を使用してLinuxにMicrosoft Defender for Endpointをデプロイする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-ansible
- Service: defender-endpoint / linux
- Article date: 2026-05-21
- Summary: Ansible を使用してLinuxにMicrosoft Defender for Endpointをデプロイする方法について説明します。

さまざまなツールと方法を使用して[、Linuxに Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux) を展開できます。 この記事では、Ansible を使用してLinuxに Defender for Endpoint を展開する方法について説明します。 別の方法を使用するには、「 関連コンテンツ」セクションを参照してください。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

展開を成功させるには、次のすべてのタスクを完了する必要があります。

- 前提条件とシステム要件
- オンボーディング パッケージをダウンロードする
- Ansible でmde_installer.shを使用してLinuxに Defender for Endpoint をデプロイする
- リポジトリを手動で構成して Ansible を使用してLinuxに Defender for Endpoint をデプロイする

重要

この記事には、サード パーティ製ツールに関する情報が含まれています。 これは統合シナリオの完了に役立ちますが、Microsoft ではサード パーティ製ツールのトラブルシューティング サポートを提供していません。  サポートについては、サード パーティベンダーにお問い合わせください。

### 概要

Ansible を使用してLinux サーバーにMicrosoft Defender for Endpointをデプロイし、大規模なマシンのデプロイ プロセスを自動化します。 自動化する 2 つの方法を次に示します。

- インストーラー スクリプトを使用します (推奨)。 この方法により、自動化プロセスが大幅に簡略化され、Defender for Endpoint エージェントをインストールし、異なるディストリビューションを個別に構成することなく、わずか数ステップでデバイスをMicrosoft Defender ポータルにオンボードできます。
- ディストリビューションごとにリポジトリを手動で構成します。 この方法では、リポジトリを手動で構成し、エージェントをインストールし、ディストリビューションごとにデバイスをオンボードすることで、デプロイ プロセスを自動化できます。 この方法では、デプロイ プロセスをより詳細に制御できます。

### 両方の方法に適用される前提条件とシステム要件

作業を開始する前に、前提条件とシステム要件の説明については、「[Linuxの Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites) の前提条件」を参照してください。

さらに、Ansible デプロイの場合は、Ansible 管理タスクに精通し、Ansible を構成し、プレイブックとタスクをデプロイする方法を理解する必要があります。 Ansible には、同じタスクを完了するための多くの方法があります。 これらの手順では、パッケージのデプロイに役立つ *apt* や *unarchive* など、サポートされている Ansible モジュールの可用性を前提としています。 organizationは別のワークフローを使用する場合があります。 詳細については、 [Ansible のドキュメントを参照してください](https://docs.ansible.com)。

- Ansible は少なくとも 1 台のコンピューターにインストールする必要があります (Ansible はこのコンピューターを制御ノードと呼びます)。
- 制御ノードとすべての管理対象ノード (Defender for Endpoint がインストールされているデバイス) の間の管理者アカウントに対して SSH を構成する必要があり、公開キー認証を使用して構成することをお勧めします。
- すべてのマネージド ノードに次のソフトウェアをインストールする必要があります。

    - curl
    - python-apt (パッケージ マネージャーとして apt を使用してディストリビューションにデプロイする場合)
- すべてのマネージド ノードは、 `/etc/ansible/hosts` または関連ファイルに次の形式で一覧表示する必要があります。

    ```bash
    [servers]
    host1 ansible_ssh_host=10.171.134.39
    host2 ansible_ssh_host=51.143.50.51
    ```
- Ping テスト:

    ```bash
    ansible -m ping all
    ```

### 両方の方法に適用可能なオンボード パッケージをダウンロードする

Microsoft Defender ポータルからオンボード パッケージをダウンロードします。

警告

Defender for Endpoint インストール パッケージの再パッケージ化は、サポートされているシナリオではありません。 これにより、製品の整合性に悪影響を及ぼし、改ざんアラートや更新プログラムの適用に失敗したトリガーなど、悪影響を及ぼす可能性があります。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインし、[**System**&gt;**Settings**&gt;**Endpoints**&gt;**Device management**&gt;**Onboarding]** に移動します。
2. 最初のドロップダウン メニューで、オペレーティング システムとして **[Linux サーバー]** を選択します。 2 番目のドロップダウン メニューで、展開方法として [**お好みのLinux構成管理ツール**] を選択します。
3. [ **オンボード パッケージのダウンロード] を** 選択し、ファイルを `WindowsDefenderATPOnboardingPackage.zip`として保存します。
4. 次のコマンドを使用して、アーカイブの内容を抽出します。

    ```
    unzip WindowsDefenderATPOnboardingPackage.zip
    ```

    予想される出力は次のとおりです。

    ```
    Archive:  WindowsDefenderATPOnboardingPackage.zip
    inflating: mdatp_onboard.json
    ```

### Ansible でmde\_installer.shを使用して Defender for Endpoint をデプロイする

開始する前に、オンボード パッケージをダウンロードし、インストーラー bash スクリプトを使用して Defender for Endpoint をLinuxに展開するための前提条件を満たしていることを確認してください。

#### インストーラー bash スクリプトをダウンロードする

Microsoft GitHub リポジトリから [インストーラー bash スクリプト](https://github.com/microsoft/mdatp-xplat/tree/master/linux/installation) をプルするか、次のコマンドを使用してダウンロードします。

```bash
  wget https://raw.githubusercontent.com/microsoft/mdatp-xplat/refs/heads/master/linux/installation/mde_installer.sh
```

#### Ansible YAML ファイルを作成する

インストール YAML ファイルを作成します。 [GitHub](https://github.com/microsoft/mdatp-xplat/blob/master/linux/installation/third_party_installation_playbooks/ansible.install_mdatp_simplified.yaml) から直接ファイルをダウンロードすることもできます。

```bash
- name: Install and Onboard MDE
  hosts: servers
  tasks:
   - name: Create a directory if it does not exist
     ansible.builtin.file:
       path: /tmp/mde_install
       state: directory
       mode: '0755'

   - name: Copy Onboarding script
     ansible.builtin.copy:
       src: "{{ onboarding_json }}"
       dest: /tmp/mde_install/mdatp_onboard.json
   - name: Install MDE on host
     ansible.builtin.script: "{{ mde_installer_script }} --install --channel {{ channel | default('insiders-fast') }} --onboard /tmp/mde_install/mdatp_onboard.json"
     register: script_output
     args:
       executable: sudo

   - name: Display the installation output
     debug:
       msg: "Return code [{{ script_output.rc }}] {{ script_output.stdout }}"

   - name: Display any installation errors
     debug:
       msg: "{{ script_output.stderr }}"
```

注:

インストーラー スクリプトでは、チャネル、リアルタイム保護、バージョン、カスタムの場所のインストールなど、他のパラメーターもサポートされています。使用可能なオプションの一覧から選択するには、次のコマンドチェックヘルプを参照してください。`./mde_installer.sh --help`

#### プレイブックを適用する

次のコマンドを使用してプレイブックを適用し、要件に従って対応するパスとチャネルを置き換えます。

```bash
ansible-playbook -i  /etc/ansible/hosts /etc/ansible/playbooks/install_mdatp.yml --extra-vars "onboarding_json=<path to mdatp_onboard.json > mde_installer_script=<path to mde_installer.sh> channel=<channel to deploy for: insiders-fast / insiders-slow / prod> "
```

#### デプロイが成功したかどうかを確認する

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、デバイス インベントリを開きます。 デバイスがポータルに表示されるまでに 5 ~ 20 分かかる場合があります。
2. 次のインストール後チェックを実行します。これには、Defender for Endpoint の正常な展開と動作を確認するために、正常性、接続、ウイルス対策、EDR 検出テストなどのチェックが含まれます。

```bash
- name: Run post-installation basic MDE test
  hosts: myhosts
  tasks:
    - name: Check health
      ansible.builtin.command: mdatp health --field healthy
      register: health_status

    - name: MDE health test failed
      fail: msg="MDE is not healthy. health status => \n{{ health_status.stdout       }}\nMDE deployment not complete"
      when: health_status.stdout != "true"

    - name: Run connectivity test
      ansible.builtin.command: mdatp connectivity test
      register: connectivity_status

    - name: Connectivity failed
      fail: msg="Connectivity failed. Connectivity result => \n{{ connectivity_status.stdout }}\n MDE deployment not complete"
      when: connectivity_status.rc != 0

    - name: Check RTP status
      ansible.builtin.command: mdatp health --field real_time_protection_enabled
      register: rtp_status

    - name: Enable RTP
      ansible.builtin.command: mdatp config real-time-protection --value enabled
      become: yes
      become_user: root
      when: rtp_status.stdout != "true"

    - name: Pause for 5 second to enable RTP
      ansible.builtin.pause:
        seconds: 5

    - name: Download EICAR
      ansible.builtin.get_url:
        url: https://secure.eicar.org/eicar.com.txt
        dest: /tmp/eicar.com.txt

    - name: Pause for 5 second to detect eicar 
      ansible.builtin.pause:
        seconds: 5

    - name: Check for EICAR file
      stat: path=/tmp/eicar.com.txt
      register: eicar_test

    - name: EICAR test failed
      fail: msg="EICAR file not deleted. MDE deployment not complete"
      when: eicar_test.stat.exists

    - name: MDE Deployed
      debug:
        msg: "MDE succesfully deployed"
```

#### Linux サーバーでMicrosoft Defender for Endpointをアンインストールする方法

まず、 `mde_installer.sh`を使用するアンインストール YAML ファイル (/etc/ansible/playbooks/uninstall\_mdatp.ymlなど) を作成します。 [GitHub](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-events) から直接ファイルをダウンロードすることもできます

```bash
- name: Uninstall MDE
  hosts: myhosts
  tasks:
   - name: Uninstall MDE
     ansible.builtin.script: "{{ mde_installer_script }} --remove"
     register: script_output
     args:
       executable: sudo

- name: Display the installation output
  debug:
    msg: "Return code [{{ script_output.rc }}] {{ script_output.stdout }}"

- name: Display any installation errors
  debug:
    msg: "{{ script_output.stderr }}"
```

次のコマンドを実行して、プレイブックを使用して Defender for Endpoint をアンインストールします。

```bash
ansible-playbook -i /etc/ansible/hosts /etc/ansible/playbooks/uninstall_mdatp.yml --extra-vars "mde_installer_script=<path to mde_installer.sh>"
```

### リポジトリを手動で構成して Ansible を使用して Defender for Endpoint をデプロイする

オンボード パッケージと会議の前提条件をダウンロードした後、このセクションの手順に従って、Linuxディストリビューションごとにリポジトリを手動で構成して Defender for Endpoint を展開します。

#### Ansible YAML ファイルを作成する

プレイブックまたはタスクに貢献するサブタスクまたはロール ファイルを作成します。

1. オンボード タスクを作成します。次の `onboarding_setup.yml`。

    ```bash
    - name: Create MDATP directories
      file:
        path: /etc/opt/microsoft/mdatp/
        recurse: true
        state: directory
        mode: 0755
        owner: root
        group: root
    
    - name: Register mdatp_onboard.json
      stat:
        path: /etc/opt/microsoft/mdatp/mdatp_onboard.json
      register: mdatp_onboard
    
    - name: Extract WindowsDefenderATPOnboardingPackage.zip into /etc/opt/microsoft/mdatp
      unarchive:
        src: WindowsDefenderATPOnboardingPackage.zip
        dest: /etc/opt/microsoft/mdatp
        mode: 0600
        owner: root
        group: root
      when: not mdatp_onboard.stat.exists
    ```
2. Defender for Endpoint リポジトリとキー ( `add_apt_repo.yml`) を追加します。 Linux上の Defender for Endpoint は、次のいずれかのチャネルから展開できます。

    - *insiders-fast*( `[channel]`*insiders-slow* として示され、 `[channel]`
    - バージョン名を使用してとして示される `[channel]` ([Microsoft 製品のソフトウェア リポジトリLinux](https://learn.microsoft.com/ja-jp/linux/packages)参照)

    各チャネルは、Linuxソフトウェア リポジトリに対応します。

    チャネルの選択により、デバイスに提供される更新プログラムの種類と頻度が決まります。 *insiders-fast* のデバイスは、更新プログラムと新機能を受け取る最初のデバイスであり、その後*、インサイダーが遅く*、最後に *prod が*続きます。

    新機能をプレビューし、早期フィードバックを提供するには、社内の一部のデバイスを *、Insider-fast* または *insider-slow* を使用するように構成することをお勧めします。

    警告

    初期インストール後にチャネルを切り替えるには、製品を再インストールする必要があります。 製品チャネルを切り替えるには: 既存のパッケージをアンインストールし、新しいチャネルを使用するようにデバイスを再構成し、このドキュメントの手順に従って新しい場所からパッケージをインストールします。
3. ディストリビューションとバージョンをメモし、 `https://packages.microsoft.com/config/[distro]/`で最も近いエントリを特定します。
4. 次のコマンドでは、[ *distro]* と *[version] を* 特定した情報に置き換えます。

    注:

    Oracle Linux と Amazon Linux 2 の場合は、[*distro] を* "rhel" に置き換えます。 Amazon Linux 2 の場合、[*version] を* "7" に置き換えます。 Oracle Linuxの場合、[*version] を* Oracle Linuxのバージョンに置き換えます。

    ```bash
    - name: Add Microsoft APT key
      apt_key:
        url: https://packages.microsoft.com/keys/microsoft.asc
        state: present
      when: ansible_os_family == "Debian"
    
    - name: Add Microsoft apt repository for MDATP
      apt_repository:
        repo: deb [arch=arm64,armhf,amd64] https://packages.microsoft.com/[distro]/[version]/prod [codename] main
        update_cache: yes
        state: present
        filename: microsoft-[channel]
      when: ansible_os_family == "Debian"
    
    - name: Add Microsoft DNF/YUM key
      rpm_key:
        state: present
        key: https://packages.microsoft.com/keys/microsoft.asc
      when: ansible_os_family == "RedHat"
    
    - name: Add  Microsoft yum repository for MDATP
      yum_repository:
        name: packages-microsoft-[channel]
        description: Microsoft Defender for Endpoint
        file: microsoft-[channel]
        baseurl: https://packages.microsoft.com/[distro]/[version]/[channel]/ 
        gpgcheck: yes
        enabled: Yes
      when: ansible_os_family == "RedHat"
    ```
5. Ansible を作成して YAML ファイルをインストールしてアンインストールします。

    - apt ベースのディストリビューションの場合は、次の YAML ファイルを使用します。

        ```bash
        cat install_mdatp.yml
        ```

        ```Output
        - hosts: servers
           tasks:
             - name: include onboarding tasks
               import_tasks:
                 file: ../roles/onboarding_setup.yml
             - name: add apt repository
               import_tasks:
                 file: ../roles/add_apt_repo.yml
             - name: Install MDATP
               apt:
                 name: mdatp
                 state: latest
                 update_cache: yes
        ```

        ```bash
        cat uninstall_mdatp.yml
        ```

        ```Output
        - hosts: servers
           tasks:
             - name: Uninstall MDATP
               apt:
                 name: mdatp
                 state: absent
        ```
    - dnf ベースのディストリビューションの場合は、次の YAML ファイルを使用します。

        ```bash
        cat install_mdatp_dnf.yml
        ```

        ```Output
        - hosts: servers
           tasks:
             - name: include onboarding tasks
               import_tasks:
                 file: ../roles/onboarding_setup.yml
             - name: add apt repository
               import_tasks:
                 file: ../roles/add_yum_repo.yml
             - name: Install MDATP
               dnf:
                 name: mdatp
                 state: latest
                 enablerepo: packages-microsoft-[channel]
        ```

        ```bash
        cat uninstall_mdatp_dnf.yml
        ```

        ```Output
        - hosts: servers
           tasks:
             - name: Uninstall MDATP
               dnf:
                 name: mdatp
                 state: absent
        ```

### プレイブックを適用する

この手順では、プレイブックを適用します。 `/etc/ansible/playbooks/`または関連するディレクトリでタスク ファイルを実行します。

1. インストール：

    ```bash
    ansible-playbook /etc/ansible/playbooks/install_mdatp.yml -i /etc/ansible/hosts
    ```

    重要

    製品が初めて起動すると、最新のウイルス対策定義がダウンロードされます。 インターネット接続によっては、これには数分かかる場合があります。
2. 検証/構成:

    ```bash
    ansible -m shell -a 'mdatp connectivity test' all
    ```

    ```bash
    ansible -m shell -a 'mdatp health' all
    ```
3. アンインストール：

    ```bash
    ansible-playbook /etc/ansible/playbooks/uninstall_mdatp.yml -i /etc/ansible/hosts
    ```

### インストールに関する問題のトラブルシューティング

インストールの問題が発生した場合は、自己トラブルシューティングのために、次の手順に従います。

1. インストール エラーが発生したときに自動的に生成されるログを検索する方法については、「 [ログのインストールの問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-resources#log-installation-issues)」を参照してください。
2. 一般的なインストールの問題については、「 [インストールの問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-install)」を参照してください。
3. デバイスの正常性が `false`されている場合は、「 [Defender for Endpoint エージェントの正常性に関する問題](https://learn.microsoft.com/ja-jp/defender-endpoint/health-status)」を参照してください。
4. 製品のパフォーマンスの問題については、「 [パフォーマンスの問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-perf)」を参照してください。
5. プロキシと接続の問題については、「 [クラウド接続の問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-connectivity)」を参照してください。

Microsoft からサポートを受けるために、サポート チケットを開き、 [クライアント アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)を使用して作成されたログ ファイルを指定します。

### LinuxでMicrosoft Defenderのポリシーを構成する方法

- [Defender for Endpoint セキュリティ設定管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)では、Microsoft Defender ポータルで設定を構成する方法について説明します。 (*このメソッドをお勧めします*)。
- [Linuxで Defender for Endpoint の基本設定を設定](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)すると、構成できる設定が説明されます。

### オペレーティング システムのアップグレード

オペレーティング システムを新しいメジャー バージョンにアップグレードするときは、最初に Linux 用 Defender for Endpoint をアンインストールし、アップグレードをインストールしてから、最後にデバイスの Linux 用 Defender for Endpoint を再構成する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-install-with-defender-deployment-tool"} -->
## Defender 展開ツールMicrosoft Defender使用してLinux デバイスにエンドポイント セキュリティを展開する (プレビュー) - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-defender-deployment-tool
- Service: defender-endpoint / linux
- Article date: 2026-09-03
- Summary: Defenderのデプロイメントツールを使ってLinuxデバイスにMicrosoft Defender for Endpointをインストールし、オンボーディングし、展開を確認する方法を学びましょう。

Defender デプロイ ツールを使用すると、Linux デバイス上のMicrosoft Defender for Endpointに対して効率的で使いやすいオンボード プロセスが提供されます。 これにより、ユーザーは、Microsoft Defender ポータルからダウンロードできる 1 つのパッケージを使用して、Microsoft Defender for Endpointをインストールしてオンボードできます。 これにより、インストーラー スクリプト/cli コマンドを使用して Defender をインストールし、ポータルからオンボード パッケージを使用してデバイスをオンボードする必要がなくなります。

defender-deployment ツールは、Chef、Ansible、Puppet、SaltStack などのサードパーティ製ツールを使用した手動オンボードと一括オンボードの両方をサポートします。 このツールでは、大規模なデプロイをカスタマイズするために使用できるいくつかのパラメーターがサポートされているため、さまざまな環境でカスタマイズされたインストールを行うことができます。

### 前提条件とシステム要件

作業を開始する前に、前提条件とシステム要件の説明については、「[LinuxのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites)の前提条件」を参照してください。 さらに、次の要件も満たす必要があります。

- ポート443から `msdefender.download.prss.microsoft.com`への送信HTTPSアクセス。 このデプロイツールのダウンロードエンドポイントは、[効率化された接続](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-commercial)性で使用されるコアのDefender for Endpointサービスエンドポイントに加えて必要です。 展開を始める前に、必要なURLがアクセス可能かどうかを確認する 接続テストを実行してください。
- エンドポイントには **、wget** または **curl** がインストールされている必要があります。

デプロイ ツールでは、次の一連の前提条件チェックが適用されます。これが満たされていない場合は、デプロイ プロセスが中止されます。

- デバイス メモリ: 1 GB を超える
- デバイスで使用可能なディスク領域: 2 GB を超える
- デバイス上の Glibc ライブラリバージョン: 2.17 より新しい
- Defender のビルド バージョン: サポートされており、サポート期限が切れていない必要があります。 製品の有効期限を確認するには、コマンド `-mdatp health`を実行します。

ヒント

展開ツールを実行して Defender をLinux サーバーにオンボードする前に、`--pre-req` オプションを使用してツールを実行して、デプロイに影響を与える可能性のある問題を特定して修正することをお勧めします。

### デプロイ: ステップ バイ ステップ ガイド

1. 次の手順に従って、Defender ポータルから Defender デプロイ ツールをダウンロードします。

    1. **Settings**&gt;**Endpoints**&gt;**Device management**&gt;**Onboarding** に移動します。
    2. [手順 1] ドロップダウン メニューで、オペレーティング システムとして **[Linux** ] を選択します。
    3. **オンボーディング パッケージまたはファイルのダウンロードと適用** で、**Defender 展開ツール**の下にある **パッケージのダウンロード** ボタンを選択します。

    注:

    このパッケージはエージェントをインストールしてオンボードするため、テナント固有のパッケージであり、テナント間で使用することはできません。

    [Image: [パッケージのダウンロード] ボタンを示すスクリーンショット。]
2. コマンド プロンプトから、アーカイブの内容を抽出します。

    ```bash
    unzip GatewayLinuxDefenderDeploymentTool.zip
    ```

    ```console
    Archive: GatewayLinuxDefenderDeploymentTool.zip
    inflating: defender_deployment_tool.sh
    ```
3. スクリプトに実行可能なアクセス許可を付与します。

    ```bash
    chmod +x defender_deployment_tool.sh
    ```
4. 次のコマンドを使用してスクリプトを実行し、エンドポイントにMicrosoft Defender for Endpointをインストールしてオンボードします。

    ```bash
    sudo bash defender_deployment_tool.sh
    ```

    このコマンドは、運用チャネルから最新のエージェント バージョンをインストールし、デバイスを Defender ポータルにオンボードします。 [デバイス インベントリ](https://security.microsoft.com/machines?category=all-devices)にデバイスが表示されるまでに 5 ~ 20 分かかる場合があります。

    注:

    Defender for Endpoint トラフィックをリダイレクトするようにシステム全体のプロキシを設定している場合は、Defender デプロイ ツールも使用してプロキシを構成してください。 使用可能なプロキシ オプションについては、コマンド ライン ヘルプ (--help) を参照してください。
5. 要件に基づいてツールにパラメーターを渡すことで、デプロイをさらにカスタマイズできます。 `--help`オプションを使用して、使用可能なすべてのオプションを表示します。

    ```bash
     ./defender_deployment_tool.sh --help
    ```

    [Image: ヘルプ コマンドの出力を示すスクリーンショット。]

    次の表に、便利なシナリオのコマンドの例を示します。

    | **シナリオ** | **コマンド** |
    | --- | --- |
    | 満たされていない前提条件を確認する | `sudo ./defender_deployment_tool.sh --pre-req` |
    | 接続テストを実行する | `sudo ./defender_deployment_tool.sh --connectivity-test` |
    | カスタムの場所にデプロイする | `sudo ./defender_deployment_tool.sh --install-path /usr/microsoft/` |
    | ローカルに構成されたパッケージ リポジトリからデプロイする | `sudo ./defender_deployment_tool.sh --use-local-repo`このオプションを `--channel` または `--clean`と組み合わせることはできません。 |
    | 特定のチャネルからデプロイする | `sudo ./defender_deployment_tool.sh --channel insiders-slow` |
    | プロキシを使用してデプロイする | `sudo ./defender_deployment_tool.sh --http-proxy <http://username:password@proxy_host:proxy_port>` |
    | 特定のエージェント バージョンをデプロイする | `sudo ./defender_deployment_tool.sh --mdatp 101.25042.0003 --channel prod` |
    | 特定のエージェント バージョンにアップグレードする | `sudo ./defender_deployment_tool.sh --upgrade --mdatp 101.24082.0004` |
    | 特定のエージェント バージョンへのダウングレード | `sudo ./defender_deployment_tool.sh --downgrade --mdatp 101.24082.0004` |
    | Defender をアンインストールする | `sudo ./defender_deployment_tool.sh --remove`詳細については、「[offboard or uninstall Microsoft Defender for Endpoint on Linux」](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-off-board-endpoints)を参照してください。 |
    | Defender が既にインストールされている場合にのみオンボードする | `sudo ./defender_deployment_tool.sh --only-onboard` |
    | オフボード ディフェンダー | `sudo ./defender_deployment_tool.sh --offboard MicrosoftDefenderATPOffboardingLinuxServer.py`*(注: --offboard オプションを使用する前に、Defender ポータルの [System] &gt; [Settings] &gt; [Endpoints] &gt; [Offboarding] から、最新のオフボード用スクリプトをまずダウンロードする必要があります。) その他のオフボード方法については、「Linux 上の Microsoft Defender for Endpoint をオフボードまたはアンインストールする」を参照してください。* |

### Microsoft Defender ポータルでデプロイの進行状況を監視する

Defenderデプロイ ツールが実行されると、各デプロイ 手順の開始時と終了時に、進行状況イベントが Defender ポータルに送信されます。 これらのイベントを使用すると、各デバイスにサインインせずにすべてのデバイスの展開状態を追跡し、失敗した展開が停止した手順を特定できます。

**デバイス インベントリ**のデバイスのオンボード状態を確認します。 フリート全体のオンボーディング状況を確認するには、高度なハンティング クエリを使用します。 段階的な進行状況を確認するには、デバイスのタイムラインを参照してください。 **[デバイス インベントリ**] に移動し、デバイスを選択して、[タイムライン] を選択**します**。

タイムラインのデプロイ イベントをフィルター処理するには、タイムラインの検索ボックスに「 `DefenderDeployment` 」と入力します。 各イベントは `Defender deployment tool: <step> succeeded` または `Defender deployment tool: <step> failed`を読み取り、そのステップのツールがレポートする追加の詳細が含まれます。 次のスクリーンショットは、正常にインストールが実行されたことを示しています。

[Image: Defender展開ツールイベントの成功を示すためにフィルター処理されたデバイス タイムラインのスクリーンショット。]

#### 展開タイムライン

インストールとオンボードの実行が成功すると、次の一連のイベントが生成されます。

| Order | ステップ (`ActionName`) | Description |
| --- | --- | --- |
| 1 | Start | デプロイ ツールが起動します。 イベントには、ツールのバージョンと操作 (インストール、アップグレード、ダウングレード、削除、オフボード) が含まれます。 |
| 2 | ダウンロード | ツールは、Microsoftからインストーラー スクリプトをダウンロードします。 `--script` オプションを使用して事前にステージングされたスクリプトを指定した場合、この手順はスキップされます。 |
| 3 | 前提条件のチェック | このツールは、メモリ、ディスク領域、glibc、カーネル機能などのシステム要件を検証します。 |
| 4 | Installation | ツールによって、Microsoft Defender for Endpoint パッケージがインストールされます。 イベントには、インストールされているエージェントのバージョンが含まれます。 |
| 5 | センサーの初期化 | エージェントのオンボードが完了し、センサーがライセンスされ、アクティブになります。 |
| 6 | シーケンスの完了 | 完全なデプロイ シーケンスが完了します。 このステップは、ランにおける常に最後のイベントです。 |

削除、アップグレード、またはオフボード実行には、それに適用される手順のみが含まれます。 ステップが失敗した場合、ツールは、そのステップのエラー イベントと、問題の原因を説明する終了コードとエラーの説明を送信します。

#### 高度なハンティングでデプロイの状態を確認する

特定のデバイスのイベントを検査するには、 [高度な検出](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)で次のクエリを実行します。 `<DeviceId>`をターゲット デバイス ID に置き換えます。 デバイス ID を見つけるには、[ **デバイス インベントリ**] に移動するか、デバイスで `mdatp health --field edr_device_id` を実行します。

```kusto
DeviceEvents
| where Timestamp > ago(1d)
| where ActionType == "DefenderDeploymentToolEvent"
| where DeviceId == "<DeviceId>"
| extend Details = parse_json(AdditionalFields)
| project
    Timestamp,
    DeviceName,
    Step = tostring(Details.ActionName),
    Succeeded = tobool(Details.IsSuccess),
    ExitCode = toint(Details.ExitCode),
    Data = tostring(Details.Data),
    ErrorDescription = tostring(Details.ErrorDescription)
| sort by Timestamp asc
```

すべてのデバイスの展開状態の概要を取得するには、次のクエリを実行します。 これは、各デバイスが過去 30 日間に報告した最新の手順を返し、各デバイスを **オンボード済み**、 **オンボード失敗**済み、またはまだオンボード済みとして分類します。

```kusto
DeviceEvents
| where Timestamp > ago(30d)
| where ActionType == "DefenderDeploymentToolEvent"
| extend Details = parse_json(AdditionalFields)
| extend Step = tostring(Details.ActionName), Succeeded = tobool(Details.IsSuccess)
| summarize arg_max(Timestamp, DeviceName, Step, Succeeded) by DeviceId
| extend Status = case(
    Step == "Sequence completion" and Succeeded, "Onboarded",
    Step == "Sequence completion" and not(Succeeded), "Onboarding Failed",
    not(Succeeded), strcat("Failed at: ", Step),
    "Onboarding")
| project DeviceId, DeviceName, LastEvent = Timestamp, LastStep = Step, Status
```

### AV/EDR が機能していることを確認する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)で、デバイス インベントリを開きます。 デバイスがポータルに表示されるまでに 5 ~ 20 分かかる場合があります。
2. ウイルス対策検出テストを実行して、デバイスが適切にオンボードされ、サービスに報告されていることを確認します。 新しくオンボードされたデバイスで次の手順を実行します。

    1. リアルタイム保護が有効になっていることを確認します (次のコマンドを実行した場合の true の結果で示されます)。

        ```bash
        mdatp health --field real_time_protection_enabled
        ```

        有効になっていない場合は、次のコマンドを実行します。

        ```bash
        mdatp config real-time-protection --value enabled
        ```
    2. ターミナル ウィンドウを開き、次のコマンドを実行して検出テストを実行します。

        ```bash
        curl -o /tmp/eicar.com.txt https://secure.eicar.org/eicar.com.txt
        ```
    3. 次のいずれかのコマンドを使用して、zip ファイルでより多くの検出テストを実行できます。

        ```bash
        curl -o /tmp/eicar_com.zip https://secure.eicar.org/eicar_com.zip
        curl -o /tmp/eicarcom2.zip https://secure.eicar.org/eicarcom2.zip
        ```
    4. ファイルは、Linuxの Defender for Endpoint によって検疫する必要があります。 次のコマンドを使用して、検出されたすべての脅威を一覧表示します。

        ```bash
        mdatp threat list
        ```
3. EDR 検出テストを実行し、検出をシミュレートして、デバイスが適切にオンボードされ、サービスに報告されていることを確認します。 新しくオンボードされたデバイスで次の手順を実行します。

    1. オンボードされたLinux サーバーに[スクリプト ファイル](https://aka.ms/MDE-Linux-EDR-DIY)をダウンロードして抽出します。
    2. スクリプトに実行可能なアクセス許可を付与します。

        ```bash
        chmod +x mde_linux_edr_diy.sh
        ```
    3. 次のコマンドを実行します。

        ```bash
        ./mde_linux_edr_diy.sh
        ```
    4. 数分後、Microsoft Defender XDRで検出を発生させる必要があります。
    5. アラートの詳細、コンピューターのタイムラインを確認し、一般的な調査手順を実行します。

### デプロイに関する問題のトラブルシューティング

1. デプロイ エラー ログを確認します。

    - `/tmp/defender_deployment_tool.log` は、デプロイ ツールのアクティビティを記録します。
    - `/tmp/defender_deployment_tool_telemetry.log`は、ツールがMicrosoft Defender ポータルに送信する進行状況イベントを記録します。
2. 接続の問題が発生している場合は、次のコマンドを実行して接続テストを実行します。

    ```bash
    sudo ./defender_deployment_tool.sh --connectivity-test
    ```

    Defenderで必要なすべての URL のチェックを実行し、問題がある場合は検出するため、実行に時間がかかる場合があります。
3. デバイスの 高度なハンティング クエリ を実行し、 `Succeeded` が `false`されている最新のイベントを探します。 `Step` フィールドは失敗したステップを識別し、`ErrorDescription`フィールドと `ExitCode` フィールドは理由を説明します。

    - **ダウンロード**手順でデプロイが失敗した場合、インストーラー スクリプトをダウンロードできませんでした。 デバイスに`curl`または`wget`がインストールされており、Microsoft のダウンロード エンドポイントへの HTTPS による送信接続が許可されていることを確認します。
    - **前提条件チェック**の手順でデプロイが失敗した場合、デバイスは最小システム要件を満たしていません。 [ `ErrorDescription` ] フィールドには、失敗したチェックが `|`で区切って一覧表示されます。 非ブロッキング エラーには `(non_blocking)` プレフィックスがあり、デプロイを停止しません。
    - **インストール**手順でデプロイが失敗した場合、パッケージ マネージャーはエージェントをインストールできませんでした。 一般的な原因には、正しく構成されていないパッケージ リポジトリ、不足している依存関係、または選択したチャネルで使用できない要求された `mdatp` バージョンが含まれます。
    - **センサーの初期化**手順でデプロイが失敗した場合、エージェントはインストールされましたが、予期した時間内にオンボードが完了しませんでした。 デバイスで `mdatp health` を実行し、 `licensed`、 `healthy`、および `org_id` フィールドを確認します。
    - デバイスのデプロイ イベントがポータルに表示されない場合は、そのデバイス `/tmp/defender_deployment_tool_telemetry.log` チェックして、ツールから送信されたかどうかを確認します。
4. それでも問題を解決できない場合は、次の手順を確認してみてください。

    - [ログ のインストールに関する問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-resources#log-installation-issues)。
    - [インストールの問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-install)。
    - [エンドポイント エージェントの正常性に関する問題の Defender](https://learn.microsoft.com/ja-jp/defender-endpoint/health-status)。
    - [パフォーマンスに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-perf)。
    - [クラウド接続の問題のトラブルシューティングを行います](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-connectivity)。

### チャネルからデプロイした後でチャネルを切り替える方法

Linux上の Defender for Endpoint は、次のいずれかのチャネルから展開できます。

- insiders-fast
- insiders-slow
- prod (運用環境)

これらの各チャネルは、Linux ソフトウェア リポジトリに対応します。 チャネルは、デバイスに提供される更新プログラムの種類と頻度を決定します。 insiders-fast のデバイスは、更新プログラムと新機能を最初に受け取り、その後に insiders-slow、最後に prod のデバイスが受け取ります。

既定では、デプロイ ツールは、prod チャネルを使用するようにデバイスを構成します。 このドキュメントで説明されている構成オプションを使用して、別のチャネルからデプロイできます。

新機能をプレビューし、早期フィードバックを提供するには、社内の一部のデバイスを、Insider-fast または insiders-slow を使用するように構成することをお勧めします。 チャネルからLinuxに Defender for Endpoint を既に展開しており、別のチャネル (たとえば、prod から insider-fast) に切り替える場合は、最初に現在のチャネルを削除してから、現在のチャネル リポジトリを削除してから、最後に新しいチャネルから Defender をインストールする必要があります。次の例に示すように、チャネルが insiders-fast から prod に変更されます。

1. Linux で Defender for Endpoint の insiders-fast チャネル バージョンを削除します。

    ```bash
    sudo ./defender_deployment_tool.sh --remove --channel insiders-fast
    ```
2. Linux insiders-fast リポジトリで Defender for Endpoint を削除します。

    ```bash
    sudo ./defender_deployment_tool.sh --clean --channel insiders-fast
    ```
3. 運用チャネルを使用してLinuxにMicrosoft Defender for Endpointをインストールします。

    ```bash
    sudo ./defender_deployment_tool.sh --channel prod
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-install-with-puppet"} -->
## Puppet を使用してLinuxにMicrosoft Defender for Endpointをデプロイする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-puppet
- Service: defender-endpoint / linux
- Article date: 2026-05-21
- Summary: Puppet を使用してLinuxにMicrosoft Defender for Endpointをデプロイする方法について説明します。

さまざまなツールと方法を使用して[、Linuxに Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux) を展開できます。 この記事では、Puppet を使用してLinuxに Defender for Endpoint を展開する方法について説明します。 別の方法を使用するには、「 関連コンテンツ」セクションを参照してください。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

重要

この記事には、サード パーティ製ツールに関する情報が含まれています。 これは統合シナリオの完了に役立ちますが、Microsoft ではサード パーティ製ツールのトラブルシューティング サポートを提供していません。  サポートについては、サード パーティベンダーにお問い合わせください。

### 前提条件とシステム要件

作業を開始する前に、前提条件とシステム要件の説明については、「[Linuxの Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites) の前提条件」を参照してください。

さらに、Puppet のデプロイでは、Puppet 管理タスクについて理解し、Puppet を構成し、パッケージをデプロイする方法を理解する必要があります。 Puppet には、同じタスクを完了するための多くの方法があります。 これらの手順では、パッケージのデプロイに役立つ *apt* など、サポートされている Puppet モジュールの可用性を前提としています。 organizationは別のワークフローを使用する場合があります。 詳細については、 [Puppet のドキュメントを参照してください](https://puppet.com/docs)。

### オンボーディング パッケージをダウンロードする

Microsoft Defender ポータルからオンボード パッケージをダウンロードします。

警告

Defender for Endpoint インストール パッケージの再パッケージ化は、サポートされているシナリオではありません。 これにより、製品の整合性に悪影響を及ぼし、改ざんアラートや更新プログラムの適用に失敗したトリガーなど、悪影響を及ぼす可能性があります。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインし、[**System**&gt;**Settings**&gt;**Endpoints**&gt;**Device management**&gt;**Onboarding]** に移動します。
2. 最初のドロップダウン メニューで、オペレーティング システムとして **[Linux サーバー]** を選択します。 2 番目のドロップダウン メニューで、展開方法として [**お好みのLinux構成管理ツール**] を選択します。
3. [ **オンボード パッケージのダウンロード] を** 選択し、ファイルを `WindowsDefenderATPOnboardingPackage.zip`として保存します。
4. 次のコマンドを使用して、アーカイブの内容を抽出します。

    ```
    unzip WindowsDefenderATPOnboardingPackage.zip
    ```

    予想される出力は次のとおりです。

    ```
    Archive:  WindowsDefenderATPOnboardingPackage.zip
    inflating: mdatp_onboard.json
    ```

### ディレクトリ構造を作成する

Puppet サーバーによって管理されるデバイスにLinuxに Defender for Endpoint を展開するためのディレクトリ構造を作成する必要があります。 この例では、`apt`から使用できる`yumrepo`モジュールと`puppetlabs` モジュールを使用し、モジュールが Puppet サーバーにインストールされていることを前提としています。

1. Puppet インストールの場合 **は、modules** フォルダーの下に `install_mdatp/files` フォルダーを作成し、 `install_mdatp/manifests`します。 **modules** フォルダーは通常、Puppet サーバーの`/etc/puppetlabs/code/environments/production/modules`にあります。
2. 先ほど作成した `mdatp_onboard.json` ファイルを `install_mdatp/files` フォルダーにコピーします。
3. デプロイ手順を含む `init.pp` ファイルを作成します。

    ```bash
    pwd
    ```

    ```console
    /etc/puppetlabs/code/environments/production/modules
    ```

    ```bash
    tree install_mdatp
    ```

    ```console
    install_mdatp
    ├── files
    │   └── mdatp_onboard.json
    └── manifests
        └── init.pp
    ```

### Puppet マニフェストを作成する

マニフェスト ファイルを作成するには、次の 2 つの方法があります。

- インストーラー スクリプトを使用します。または
- リポジトリを手動で構成します。

##### インストーラー スクリプトを使用して Defender for Endpoint を展開するマニフェストを作成する

1. インストーラー bash スクリプトをダウンロードします。 Microsoft GitHub リポジトリから [インストーラー bash スクリプト](https://github.com/microsoft/mdatp-xplat/blob/master/linux/installation/mde_installer.sh) をプルするか、次のコマンドを使用してダウンロードします。

```bash
wget https://raw.githubusercontent.com/microsoft/mdatp-xplat/refs/heads/master/linux/installation/mde_installer.sh /etc/puppetlabs/code/environments/production/modules/install_mdatp/files/
```

1. `install_mdatp/manifests/init.pp` ファイルに次の内容を追加します。 [GitHub](https://github.com/microsoft/mdatp-xplat/blob/master/linux/installation/third_party_installation_playbooks/puppet.install_mdatp_simplified.init.pp) から直接ファイルをダウンロードすることもできます

```bash

# Puppet manifest to install Microsoft Defender for Endpoint on Linux.
# @param channel The release channel based on your environment, insider-fast or prod.

class install_mdatp (
  $channel = 'prod',
) {
  # Ensure that the directory /tmp/mde_install exists
  file { '/tmp/mde_install':
    ensure => directory,
    mode   => '0755',
  }

  # Copy the installation script to the destination
  file { '/tmp/mde_install/mde_installer.sh':
    ensure => file,
    source => 'puppet:///modules/install_mdatp/mde_installer.sh',
    mode   => '0777',
  }

  # Copy the onboarding script to the destination
  file { '/tmp/mde_install/mdatp_onboard.json':
    ensure => file,
    source => 'puppet:///modules/install_mdatp/mdatp_onboard.json',
    mode   => '0777',
  }

  # Install MDE on the host using an external script
  exec { 'install_mde':
    command     => "/tmp/mde_install/mde_installer.sh --install --channel ${channel} --onboard /tmp/mde_install/mdatp_onboard.json",
    path        => '/bin:/usr/bin',
    user        => 'root',
    logoutput   => true,
    require     => File['/tmp/mde_install/mde_installer.sh', '/tmp/mde_install/mdatp_onboard.json'], # Ensure the script is copied before running the installer
  }

}
```

注:

インストーラー スクリプトでは、チャネル、リアルタイム保護、バージョン、カスタムの場所のインストールなど、他のパラメーターもサポートされています。使用可能なオプションの一覧から選択するには、ヘルプチェック。`./mde_installer.sh --help`

##### リポジトリを手動で構成して Defender for Endpoint をデプロイするマニフェストを作成する

`install_mdatp/manifests/init.pp` ファイルに次の内容を追加します。 [GitHub](https://github.com/microsoft/mdatp-xplat/blob/master/linux/installation/third_party_installation_playbooks/puppet.install_mdatp_manual.init.pp) からダウンロードすることもできます。

```bash
# Puppet manifest to install Microsoft Defender for Endpoint on Linux.
# @param channel The release channel based on your environment, insider-fast or prod.

class install_mdatp::configure_debian_repo (
  String $channel,
  String $distro,
  String $version ) {
  # Configure the APT repository for Debian-based systems

  $release = $channel ? {
    'prod'  => $facts['os']['distro']['codename'],
    default => $channel
    }
  
  apt::source { 'microsoftpackages':
    location => "https://packages.microsoft.com/${distro}/${version}/prod",
    release  => $release,
    repos    => 'main',
    key      => {
      'id'     => 'BC528686B50D79E339D3721CEB3E94ADBE1229CF',
      'server' => 'keyserver.ubuntu.com',
    },
  }
}

class install_mdatp::configure_redhat_repo (
  String $channel,
  String $distro,
  String $version) {
  # Configure the Yum repository for RedHat-based systems
  
  yumrepo { 'microsoftpackages':
    baseurl  => "https://packages.microsoft.com/rhel/${version}/prod",
    descr    => 'packages-microsoft-com-prod',
    enabled  => 1,
    gpgcheck => 1,
    gpgkey   => 'https://packages.microsoft.com/keys/microsoft.asc',
  }
}

class install_mdatp::install {
  # Common configurations for both Debian and RedHat
  
  file { ['/etc/opt', '/etc/opt/microsoft', '/etc/opt/microsoft/mdatp']:
    ensure  => directory,
    owner   => 'root',
    group   => 'root',
    mode    => '0755',
  }

  file { '/etc/opt/microsoft/mdatp/mdatp_onboard.json':
    source  => 'puppet:///modules/install_mdatp/mdatp_onboard.json',
    owner   => 'root',
    group   => 'root',
    mode    => '0600',
    require => File['/etc/opt/microsoft/mdatp'],
  }

  # Install mdatp package
  package { 'mdatp':
    ensure  => installed,
    require => [
      File['/etc/opt/microsoft/mdatp/mdatp_onboard.json'],
    ],
  }
}

class install_mdatp (
  $channel = 'prod'
) {
  # Include the appropriate class based on the OS family
  
  $distro = downcase($facts['os']['name'])
  $version = $facts['os']['release']['major']
  
  case $facts['os']['family'] {
    'Debian': {
      class { 'install_mdatp::configure_debian_repo':
        channel => 'prod',
        distro => $distro,
        version => $version
        } -> class { 'install_mdatp::install': }
    }
    'RedHat': {
      class { 'install_mdatp::configure_redhat_repo':
        channel => 'prod',
        distro => $distro,
        version => $version,
        } -> class { 'install_mdatp::install': }
    }
    default: { fail("${facts['os']['family']} is currently not supported.")}
  }
}

```

注:

Linux上の Defender for Endpoint は、**insiders-fast、insiders-slow、prod** のいずれかのチャネルからデプロイできます。各チャネルは、Linuxソフトウェア リポジトリに対応します。 チャネルの選択によって、デバイスに提供される更新プログラムの種類と頻度が決まります。 `insiders-fast`のデバイスは、プレビューで更新プログラムと新機能を受け取る最初のデバイスで、次に`insiders-slow`、最後に `prod`。 ディストリビューションとバージョンをメモし、 `https://packages.microsoft.com/config/[distro]/[version]`で最も近いエントリを特定します。

警告

初期インストール後にチャネルを切り替えるには、製品を再インストールする必要があります。 製品チャネルを切り替えるには: 既存のパッケージをアンインストールし、新しいチャネルを使用するようにデバイスを再構成し、このドキュメントの手順に従って新しい場所からパッケージをインストールします。

### site.pp ファイル内にマニフェストを含める

この記事で前述したマニフェストを `site.pp` ファイルに含めます。

```bash
cat /etc/puppetlabs/code/environments/production/manifests/site.pp
```

```console
node "default" {
    include install_mdatp
}
```

登録済みのエージェント デバイスは、Puppet Server を定期的にポーリングし、検出されるとすぐに新しい構成プロファイルとポリシーをインストールします。

### Puppet のデプロイを監視する

エージェント デバイスでは、次のコマンドを実行してデプロイ状態をチェックすることもできます。

```bash
mdatp health
```

```console
...
healthy                                 : true
health_issues                           : []
licensed                                : true
org_id                                  : "[your organization identifier]"
...
```

- `healthy`: Defender for Endpoint が正常にデプロイされ、動作していることを確認します。
- `health_issues`: 正常な状態が false になる原因となった問題を示します。
- `licensed`: デバイスがorganizationに関連付けられていることを確認します。
- `orgId`: Defender for Endpoint organization識別子。

### インストールに関する問題のトラブルシューティング

インストールの問題が発生した場合は、自己トラブルシューティングのために、次の手順に従います。

1. インストール エラーが発生したときに自動的に生成されるログを検索する方法については、「 [ログのインストールの問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-resources#log-installation-issues)」を参照してください。
2. 一般的なインストールの問題については、「 [インストールの問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-install)」を参照してください。
3. デバイスの正常性が `false`されている場合は、「 [Defender for Endpoint エージェントの正常性に関する問題](https://learn.microsoft.com/ja-jp/defender-endpoint/health-status)」を参照してください。
4. 製品のパフォーマンスの問題については、「 [パフォーマンスの問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-perf)」を参照してください。
5. プロキシと接続の問題については、「 [クラウド接続の問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-connectivity)」を参照してください。

Microsoft からサポートを受けるために、サポート チケットを開き、 [クライアント アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)を使用して作成されたログ ファイルを指定します。

### LinuxでMicrosoft Defenderのポリシーを構成する方法

ウイルス対策と EDR の設定を構成するには、次の記事を参照してください。

- [Defender for Endpoint セキュリティ設定管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)では、Microsoft Defender ポータルで設定を構成する方法について説明します。 (*このメソッドをお勧めします*)。
- [Linuxで Defender for Endpoint の基本設定を設定](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)すると、構成できる設定が説明されます。

### オペレーティング システムのアップグレード

オペレーティング システムを新しいメジャー バージョンにアップグレードするときは、まず、Linuxで Defender for Endpoint をアンインストールし、アップグレードをインストールしてから、デバイスのLinuxで Defender for Endpoint を再構成する必要があります。

### アンインストール

`remove_mdatp` ファイルに次の内容を含む、`install_mdatp`に似た`init.pp`モジュールを作成します。

```bash
class remove_mdatp {
    package { 'mdatp':
        ensure => 'purged',
    }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-install-with-saltack"} -->
## SaltStack を使用してLinuxにMicrosoft Defender for Endpointをデプロイする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-saltack
- Service: defender-endpoint / linux
- Article date: 2026-05-21
- Summary: SaltStack を使用してLinuxにMicrosoft Defender for Endpointをデプロイする方法について説明します。

さまざまなツールと方法を使用して[、Linuxに Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux) を展開できます。 この記事では、SaltStack を使用してLinuxに Defender for Endpoint をデプロイする方法について説明します。 デプロイが成功するには、この記事のすべての手順を完了する必要があります。 (別の方法を使用するには、「 関連コンテンツ」セクションを参照してください)。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

重要

この記事には、サード パーティ製ツールに関する情報が含まれています。 これは統合シナリオの完了に役立ちますが、Microsoft ではサード パーティ製ツールのトラブルシューティング サポートを提供していません。  サポートについては、サード パーティベンダーにお問い合わせください。

### 前提条件とシステム要件

作業を開始する前に、前提条件とシステム要件の説明については、「[Linuxの Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites) の前提条件」を参照してください。

さらに、SaltStack のデプロイでは、SaltStack 管理に精通し、SaltStack をインストールし、マスターとミニオンを構成し、状態を適用する方法を理解する必要があります。 SaltStack には、同じタスクを完了するためのさまざまな方法があります。 これらの手順では、パッケージのデプロイに役立つ *apt* や *unarchive* など、サポートされている SaltStack モジュールの可用性を前提としています。 organizationは別のワークフローを使用する場合があります。 詳細については、 [SaltStack のドキュメントを参照してください](https://docs.saltproject.io/)。

いくつかの重要なポイントを次に示します。

- SaltStack は、少なくとも 1 台のコンピューターにインストールされます (SaltStack はコンピューターをマスターとして呼び出します)。
- SaltStack マスターは、マネージド ノード (SaltStack はノードをミニオンとして呼び出します) 接続を受け入れた。
- SaltStack ミニオンは SaltStack マスターへの通信を解決できます (既定では、ミニオンは *salt* という名前のマシンと通信しようとします)。
- 次の ping テストを実行します。 `sudo salt '*' test.ping`
- SaltStack マスターには、Microsoft Defender for Endpoint ファイルを配布できるファイル サーバーの場所があります (既定では、SaltStack は既定の配布ポイントとして `/srv/salt` フォルダーを使用します)

### オンボーディング パッケージをダウンロードする

警告

Defender for Endpoint インストール パッケージの再パッケージ化は、サポートされているシナリオではありません。 これにより、製品の整合性に悪影響を及ぼし、改ざんアラートや更新プログラムの適用に失敗したトリガーなど、悪影響を及ぼす可能性があります。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインし、[**System**&gt;**Settings**&gt;**Endpoints**&gt;**Device management**&gt;**Onboarding]** に移動します。
2. 最初のドロップダウン メニューで、オペレーティング システムとして **[Linux サーバー]** を選択します。 2 番目のドロップダウン メニューで、展開方法として [**お好みのLinux構成管理ツール**] を選択します。
3. [ **オンボード パッケージのダウンロード] を** 選択し、ファイルを `WindowsDefenderATPOnboardingPackage.zip`として保存します。
4. 次のコマンドを使用して、アーカイブの内容を抽出します。

    ```
    unzip WindowsDefenderATPOnboardingPackage.zip
    ```

    予想される出力は次のとおりです。

    ```
    Archive:  WindowsDefenderATPOnboardingPackage.zip
    inflating: mdatp_onboard.json
    ```

### SaltStack 状態ファイルを作成する

SaltStack 状態ファイルを作成する方法は 2 つあります。

- **インストーラー スクリプトを使用します (推奨)。**この方法では、エージェントをインストールし、デバイスを[Microsoft Defender ポータル](https://security.microsoft.com)にオンボードし、Linuxディストリビューションと互換性のある適切なエージェントを選択するようにリポジトリを構成することで、デプロイが自動化されます。
- **リポジトリを手動で構成します。**この方法では、リポジトリを手動で構成し、Linuxディストリビューションと互換性のあるエージェントバージョンを選択する必要があります。 この方法を使用すると、デプロイ プロセスをより詳細に制御できます。

#### インストーラー スクリプトを使用して SaltStack 状態ファイルを作成する

1. Microsoft GitHub リポジトリから [インストーラー bash スクリプト](https://github.com/microsoft/mdatp-xplat/blob/master/linux/installation/mde_installer.sh) をプルするか、次のコマンドを使用してダウンロードします。

    ```bash
    wget https://raw.githubusercontent.com/microsoft/mdatp-xplat/refs/heads/master/linux/installation/mde_installer.sh /srv/salt/mde/
    ```
2. 次の内容を含む状態ファイル `/srv/salt/install_mdatp.sls` を作成します。 同じを [GitHub](https://github.com/microsoft/mdatp-xplat/blob/master/linux/installation/third_party_installation_playbooks/salt.install_mdatp_simplified.sls) からダウンロードできます

    ```bash
    #Download the mde_installer.sh: https://github.com/microsoft/mdatp-xplat/blob/master/linux/installation/mde_installer.sh
     install_mdatp_package:
       cmd.run:
         - name: /srv/salt/mde/mde_installer.sh --install --onboard /srv/salt/mde/mdatp_onboard.json
         - shell: /bin/bash
         - unless: 'pgrep -f mde_installer.sh'
    ```

注:

インストーラー スクリプトでは、チャネル (insiders-fast、insiders-slow、prod (既定値)、リアルタイム保護、バージョン、カスタムの場所のインストールなど、他のパラメーターもサポートされています。使用可能なオプションの一覧から選択するには、次のコマンドチェックヘルプを参照してください。`./mde_installer.sh --help`

#### リポジトリを手動で構成して SaltStack 状態ファイルを作成する

この手順では、構成リポジトリ (通常は `/srv/salt`) に SaltState 状態ファイルを作成し、Defender for Endpoint のデプロイとオンボードに必要な状態を適用します。 次に、Defender for Endpoint リポジトリとキー: `install_mdatp.sls`を追加します。

注:

Linux上の Defender for Endpoint は、次のいずれかのチャネルから展開できます。

- *insiders-fast*`[channel]`
- *insiders-slow*`[channel]`
- バージョン名を使用してとして示される `[channel]` ([Microsoft 製品のソフトウェア リポジトリLinux](https://learn.microsoft.com/ja-jp/linux/packages)参照)

各チャネルは、Linuxソフトウェア リポジトリに対応します。 チャネルの選択により、デバイスに提供される更新プログラムの種類と頻度が決まります。 *insiders-fast* のデバイスは、更新プログラムと新機能を受け取る最初のデバイスであり、その後*、インサイダーが遅く*、最後に *prod が*続きます。

新機能をプレビューし、早期フィードバックを提供するには、社内の一部のデバイスを *、Insider-fast* または *insider-slow* を使用するように構成することをお勧めします。

警告

初期インストール後にチャネルを切り替えるには、製品を再インストールする必要があります。 製品チャネルを切り替えるには:既存のパッケージをアンインストールし、新しいチャネルを使用するようにデバイスを再構成し、このドキュメントの手順に従って新しい場所からパッケージをインストールします。

1. ディストリビューションとバージョンをメモし、 `https://packages.microsoft.com/config/[distro]/`で最も近いエントリを特定します。
2. 次のコマンドでは、 `[distro]` と `[version]` を自分の情報に置き換えます。

    注:

    Oracle Linux と Amazon Linux 2 の場合は、`[distro]` を "rhel" に置き換えます。Amazon Linux 2 の場合は、`[version]` を "7" に置き換えます。 Oracle を利用する場合は、`[version]`を Oracle Linuxのバージョンに置き換えます。

    ```bash
    cat /srv/salt/install_mdatp.sls
    ```

    ```console
    add_ms_repo:
      pkgrepo.managed:
        - humanname: Microsoft Defender Repository
        {% if grains['os_family'] == 'Debian' %}
        - name: deb [arch=amd64,armhf,arm64] https://packages.microsoft.com/[distro]/[version]/[channel] [codename] main
        - dist: [codename]
        - file: /etc/apt/sources.list.d/microsoft-[channel].list
        - key_url: https://packages.microsoft.com/keys/microsoft.asc
        - refresh: true
        {% elif grains['os_family'] == 'RedHat' %}
        - name: packages-microsoft-[channel]
        - file: microsoft-[channel]
        - baseurl: https://packages.microsoft.com/[distro]/[version]/[channel]/
        - gpgkey: https://packages.microsoft.com/keys/microsoft.asc
        - gpgcheck: true
        {% endif %}
    ```
3. 以前に定義した`install_mdatp.sls`状態の後に、パッケージのインストール済み状態を`add_ms_repo`に追加します。

    ```console
    install_mdatp_package:
      pkg.installed:
        - name: mdatp
        - required: add_ms_repo
    ```
4. 前に定義した`install_mdatp.sls`の後に、オンボード ファイルのデプロイを`install_mdatp_package`に追加します。

    ```console
    copy_mde_onboarding_file:
      file.managed:
        - name: /etc/opt/microsoft/mdatp/mdatp_onboard.json
        - source: salt://mde/mdatp_onboard.json
        - required: install_mdatp_package
    ```

    完了したインストール状態ファイルは、次の出力のようになります。

    ```console
    add_ms_repo:
    pkgrepo.managed:
    - humanname: Microsoft Defender Repository
    {% if grains['os_family'] == 'Debian' %}
    - name: deb [arch=amd64,armhf,arm64] https://packages.microsoft.com/[distro]/[version]/prod [codename] main
    - dist: [codename]
    - file: /etc/apt/sources.list.d/microsoft-[channel].list
    - key_url: https://packages.microsoft.com/keys/microsoft.asc
    - refresh: true
    {% elif grains['os_family'] == 'RedHat' %}
    - name: packages-microsoft-[channel]
    - file: microsoft-[channel]
    - baseurl: https://packages.microsoft.com/[distro]/[version]/[channel]/
    - gpgkey: https://packages.microsoft.com/keys/microsoft.asc
    - gpgcheck: true
    {% endif %}
    
    install_mdatp_package:
    pkg.installed:
    - name: mdatp
    - required: add_ms_repo
    
    copy_mde_onboarding_file:
    file.managed:
    - name: /etc/opt/microsoft/mdatp/mdatp_onboard.json
    - source: salt://mde/mdatp_onboard.json
    - required: install_mdatp_package
    ```
5. 必要な状態をオフボードに適用し、Defender for Endpoint を削除する SaltState 状態ファイルを構成リポジトリ (通常は `/srv/salt`) に作成します。 オフボード状態ファイルを使用する前に、[Microsoft Defender ポータル](https://security.microsoft.com)からオフボード パッケージをダウンロードし、オンボード パッケージと同じ方法で抽出する必要があります。 ダウンロードしたオフボード パッケージは、一定期間のみ有効です。
6. [アンインストール状態ファイル] `uninstall_mdapt.sls` を作成し、状態を追加して `mdatp_onboard.json` ファイルを削除します。

    ```bash
    cat /srv/salt/uninstall_mdatp.sls
    ```

    ```console
    remove_mde_onboarding_file:
      file.absent:
        - name: /etc/opt/microsoft/mdatp/mdatp_onboard.json
    ```
7. 前のセクションで定義した`uninstall_mdatp.sls`状態の後に、オフボード ファイルの展開を `remove_mde_onboarding_file` ファイルに追加します。

    ```console
     offboard_mde:
      file.managed:
        - name: /etc/opt/microsoft/mdatp/mdatp_offboard.json
        - source: salt://mde/mdatp_offboard.json
    ```
8. 前のセクションで定義した`uninstall_mdatp.sls`状態の後に、MDATP パッケージの削除を `offboard_mde` ファイルに追加します。

    ```console
    remove_mde_packages:
      pkg.removed:
        - name: mdatp
    ```

    完全なアンインストール状態ファイルは、次の出力のようになります。

    ```console
    remove_mde_onboarding_file:
      file.absent:
        - name: /etc/opt/microsoft/mdatp/mdatp_onboard.json
    
    offboard_mde:
      file.managed:
        - name: /etc/opt/microsoft/mdatp/mdatp_offboard.json
        - source: salt://mde/offboard/mdatp_offboard.json
    
    remove_mde_packages:
       pkg.removed:
         - name: mdatp
    ```

### 前に作成した状態ファイルを使用して Defender on Endpoint をデプロイする

この手順は、インストーラー スクリプトまたは手動構成方法の両方に適用されます。 この手順では、ミニオンに状態を適用します。 次のコマンドは、 `mdetest`で始まる名前のマシンに状態を適用します。

1. インストール：

    ```bash
    salt 'mdetest*' state.apply install_mdatp
    ```

    重要

    製品が初めて起動すると、最新のマルウェア対策定義がダウンロードされます。 インターネット接続によっては、このプロセスに数分かかることがあります。
2. 検証/構成:

    ```bash
    salt 'mdetest*' cmd.run 'mdatp connectivity test'
    ```

    ```bash
    salt 'mdetest*' cmd.run 'mdatp health'
    ```
3. アンインストール：

    ```bash
    salt 'mdetest*' state.apply uninstall_mdatp
    ```

### インストールに関する問題のトラブルシューティング

問題のトラブルシューティングを行うには:

1. インストール エラーが発生したときに自動的に生成されるログを検索する方法については、「 [ログのインストールの問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-resources#log-installation-issues)」を参照してください。
2. 一般的なインストールの問題については、「 [インストールの問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-install)」を参照してください。
3. デバイスの正常性が `false`されている場合は、「 [Defender for Endpoint エージェントの正常性の問題](https://learn.microsoft.com/ja-jp/defender-endpoint/health-status)」を参照してください。
4. 製品のパフォーマンスの問題については、「 [パフォーマンスの問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-perf)」を参照してください。
5. プロキシと接続の問題については、「 [クラウド接続の問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-connectivity)」を参照してください。

Microsoft からサポートを受けるために、サポート チケットを開き、 [クライアント アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)を使用して作成されたログ ファイルを指定します。

### LinuxでMicrosoft Defenderのポリシーを構成する方法

エンドポイントでウイルス対策または EDR 設定を構成するには、次のいずれかの方法を使用します。

- Linux[でのMicrosoft Defender for Endpointの設定に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)参照してください。
- Microsoft Defender ポータルで設定を構成するには、「[セキュリティ設定の管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)」を参照してください。

### オペレーティング システムのアップグレード

オペレーティング システムを新しいメジャー バージョンにアップグレードするときは、まず、Linuxで Defender for Endpoint をアンインストールし、アップグレードをインストールし、最後にLinux デバイスで Defender for Endpoint を再構成する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-installer-script"} -->
## LinuxでのMicrosoft Defender for Endpointのインストーラー スクリプト ベースのデプロイ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-installer-script
- Service: defender-endpoint / linux
- Article date: 2026-03-24
- Summary: インストーラー スクリプトを使用してLinuxにMicrosoft Defender for Endpointをデプロイする方法について説明します。

### 概要

さまざまなツールと方法を使用して[、Linuxに Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux) を展開できます。 この記事では、インストーラー スクリプトを使用して、Linuxでの Defender for Endpoint のデプロイを自動化する方法について説明します。 このスクリプトは、ディストリビューションとバージョンを識別し、適切なリポジトリを選択し、最新のエージェント バージョンをプルするようにデバイスを設定し、オンボード パッケージを使用してデバイスを Defender for Endpoint にオンボードします。 この方法は、デプロイ プロセスを簡略化するために強くお勧めします。

別の方法を使用するには、「 関連コンテンツ」セクションを参照してください。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

### 前提条件とシステム要件

作業を開始する前に、前提条件とシステム要件の説明については、「[Linuxの Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites) の前提条件」を参照してください。

ヒント

インストーラー スクリプトを実行して Defender をLinux サーバーに展開する前に、`--pre-req` オプションを使用してスクリプトを実行し、展開前に最小システム要件 (メモリ、CPU、ディスク領域、サポートされている OS) をチェックすることをお勧めします。

### 展開プロセス

1. 次の手順に従って、Microsoft Defender ポータルからオンボード パッケージをダウンロードします。

    1. [Microsoft Defender portal](https://security.microsoft.com) で、[**System**] セクションを展開し、[**Settings**&gt;**Endpoints**&gt;**Device management**&gt;**Onboarding**] の順に選択します。
    2. 最初のドロップダウン メニューで、オペレーティング システムとして **[Linux サーバー]** を選択します。
    3. 2 番目のドロップダウン メニューで、展開方法として **[ローカル スクリプト]** を選択します。
    4. **[オンボーディング パッケージをダウンロードする]** を選択します。 ファイルを `WindowsDefenderATPOnboardingPackage.zip`として保存します。

        [Image: オンボード パッケージをダウンロードするために選択するオプションを示すスクリーンショット。]
    5. コマンド プロンプトから、アーカイブの内容を抽出します。

        ```bash
        unzip WindowsDefenderATPOnboardingPackage.zip
        ```

        ```console
        Archive:  WindowsDefenderATPOnboardingPackage.zip
        inflating: MicrosoftDefenderATPOnboardingLinuxServer.py
        ```

        警告

        Defender for Endpoint インストール パッケージの再パッケージ化は、サポートされているシナリオではありません。 これにより、製品の整合性に悪影響を及ぼし、改ざんアラートのトリガーや更新プログラムの適用に失敗するなど、悪影響を及ぼす可能性があります。

        重要

        この手順を実行しないと、実行されたすべてのコマンドに、製品がライセンスされていないことを示す警告メッセージが表示されます。 また、mdatp 正常性コマンドは false の値を返します。
2. パブリック [GitHub リポジトリ](https://github.com/microsoft/mdatp-xplat/blob/master/linux/installation/mde_installer.sh)に用意されている[インストーラー bash スクリプト](https://github.com/microsoft/mdatp-xplat/)をダウンロードします。
3. インストーラー スクリプトに実行可能なアクセス許可を付与します。

    ```bash
    chmod +x mde_installer.sh
    ```
4. インストーラー スクリプトを実行し、オンボード パッケージをパラメーターとして指定してエージェントをインストールし、デバイスを Defender ポータルにオンボードします。

    ```bash
    sudo ./mde_installer.sh --install --onboard ./MicrosoftDefenderATPOnboardingLinuxServer.py --channel prod --pre-req
    ```

    このコマンドは、最新のエージェント バージョンを運用チャネルにデプロイし、最小システム要件 (メモリ、CPU、ディスク領域、サポートされている OS) を確認し、デバイスを Defender Portal にオンボードします。

    さらに、インストールを変更するための要件に基づいて、より多くのパラメーターを渡すことができます。 使用可能なすべてのオプションのヘルプを確認します。

    ```bash
     ❯ ./mde_installer.sh --help
    mde_installer.sh v0.7.0
    usage: basename ./mde_installer.sh [OPTIONS]
    Options:
    -c|--channel              specify the channel (insiders-fast / insiders-slow / prod) from which to install. Default: prod
    -i|--install              install the product
    -r|--remove               uninstall the product
    -u|--upgrade              upgrade the existing product to a newer version if available
    -l|--downgrade            downgrade the existing product to an older version if available
    -o|--onboard <script>     onboard MDE with the specified onboarding script
    -f|--offboard <script>    offboard MDE with the specified offboarding script
    -p|--passive-mode         set real-time protection to passive mode
    -a|--rtp-mode             set real-time protection to active mode. Passive-mode and rtp-mode are mutually exclusive
    -t|--tag                  set a tag by declaring <name> and <value>, e.g.: -t GROUP Coders
    -q|--pre-req              check minimum system requirements for MDE (memory, CPU, disk space, supported OS) without installing
    -x|--skip_conflict        skip conflicting application verification
    -w|--clean                remove MDE repository from the package manager for the specified channel
    -y|--yes                  assume yes for all mid-process prompts (default, deprecated)
    -n|--no                   disable the default assume-yes behavior for prompts
    -s|--verbose              enable verbose output
    -v|--version              print the script version
    -d|--debug                enable debug mode
    --log-path <PATH>         also log output to PATH
    --http-proxy <URL>        set http proxy
    --https-proxy <URL>       set https proxy
    --ftp-proxy <URL>         set ftp proxy
    --mdatp <version>         install a specific version of MDE; uses the latest if not provided
    --use-local-repo          skip MDE repository setup and use the locally configured repository
    -b|--install-path <PATH>  specify the installation and configuration path for MDE. Default: /
    -h|--help                 display help
    ```

| シナリオ | コマンド |
| --- | --- |
| 指定したパスにインストール | `sudo ./mde_installer.sh --install --onboard ./MicrosoftDefenderATPOnboardingLinuxServer.py --channel prod --pre-req --install-path /custom/path/location` |
| 特定のエージェント バージョンをインストールする | `sudo ./mde_installer.sh --install --channel prod --onboard ./MicrosoftDefenderATPOnboardingLinuxServer.py --pre-req –-mdatp 101.24082.0004` |
| 最新のエージェント バージョンにアップグレードする | `sudo ./mde_installer.sh --upgrade` |
| 特定のエージェント バージョンにアップグレードする | `sudo ./mde_installer.sh --upgrade –-mdatp 101.24082.0004` |
| 特定のエージェント バージョンへのダウングレード | `sudo ./mde_installer.sh --downgrade –-mdatp 101.24082.0004` |
| エージェントのアンインストール | `sudo ./mde_installer.sh --remove` |
| pre-req チェックのみを実行する (インストールなし) | `sudo ./mde_installer.sh --pre-req` |

カスタム パスへのインストールの詳細については、「カスタム パスへの[Linuxに Defender for Endpoint をインストールする](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-custom-location-installation)」を参照してください。

注:

- 製品のインストール後にオペレーティング システムを新しいメジャー バージョンにアップグレードするには、製品を再インストールする必要があります。 Linuxで既存の Defender for Endpoint をアンインストールし、オペレーティング システムをアップグレードしてから、Linuxで Defender for Endpoint を再構成する必要があります。
- Defender for Endpoint のインストール後にインストール パスを変更することはできません。 別のパスを使用するには、新しい場所で製品をアンインストールして再インストールします。

### デプロイの状態を確認する

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、デバイス インベントリを開きます。 デバイスがポータルに表示されるまでに 5 ~ 20 分かかる場合があります。
2. ウイルス対策検出テストを実行して、デバイスが適切にオンボードされ、サービスに報告されていることを確認します。 新しくオンボードされたデバイスで次の手順を実行します。

    1. リアルタイム保護が有効になっていることを確認します (`true` が次のコマンドを実行した結果として示されます)。

        ```bash
        mdatp health --field real_time_protection_enabled
        ```

        有効になっていない場合は、次のコマンドを実行します。

        ```bash
        mdatp config real-time-protection --value enabled
        ```
    2. ターミナル ウィンドウを開き、次のコマンドを実行して検出テストを実行します。

        ```bash
        curl -o /tmp/eicar.com.txt https://secure.eicar.org/eicar.com.txt
        ```
    3. 次のいずれかのコマンドを使用して、zip ファイルでより多くの検出テストを実行できます。

        ```bash
        curl -o /tmp/eicar_com.zip https://secure.eicar.org/eicar_com.zip
        curl -o /tmp/eicarcom2.zip https://secure.eicar.org/eicarcom2.zip
        ```
    4. ファイルは、Linuxの Defender for Endpoint によって検疫する必要があります。 次のコマンドを使用して、検出されたすべての脅威を一覧表示します。

        ```bash
        mdatp threat list
        ```
3. EDR 検出テストを実行し、検出をシミュレートして、デバイスが適切にオンボードされ、サービスに報告されていることを確認します。 新しくオンボードされたデバイスで次の手順を実行します。

    1. オンボードされたLinux サーバーに[スクリプト ファイル](https://aka.ms/MDE-Linux-EDR-DIY)をダウンロードして抽出します。
    2. スクリプトに実行可能なアクセス許可を付与します。

        ```bash
        chmod +x mde_linux_edr_diy.sh
        ```
    3. 次のコマンドを実行します。

        ```bash
        ./mde_linux_edr_diy.sh
        ```
    4. 数分後、Defender ポータルで検出が発生します。
    5. アラートの詳細、コンピューターのタイムラインを確認し、一般的な調査手順を実行します。

### Microsoft Defender for Endpoint パッケージが依存する外部パッケージ

依存関係エラーが見つからないためにMicrosoft Defender for Endpointのインストールが失敗した場合は、必要な依存関係を手動でダウンロードできます。

`mdatp` パッケージには、次の外部パッケージの依存関係があります。

- `mdatp RPM` パッケージには - `glibc >= 2.17` が必要です。
- DEBIAN では、`mdatp` パッケージには `libc6 >= 2.23` が必要です
- Mariner の場合、 `mdatp` パッケージには、 `attr`、`diffutils`、 `libacl`、 `libattr`、`libselinux-utils`、 `selinux-policy`、 `policycoreutils`

注:

バージョン `101.24082.0004`以降、Linuxの Defender for Endpoint では、`Auditd` イベント プロバイダーはサポートされなくなりました。 私たちは、より効率的なeBPF技術に完全に移行しています。 コンピューターで`eBPF`がサポートされていない場合、または`Auditd`に残す特定の要件があり、コンピューターがバージョン `101.24072.0001` 以前に Defender for Endpoint Linux を使用している場合、監査対象パッケージに対するその他の依存関係が`mdatp`に存在します。 `101.25032.0000`より古いバージョンの場合:

- RPM パッケージのニーズ: `mde-netfilter`、 `pcre`
- DEBIAN パッケージのニーズ: `mde-netfilter`、 `libpcre3`
- `mde-netfilter` パッケージには、次のパッケージの依存関係もあります。 - DEBIAN の場合、mde-netfilter パッケージには`libnetfilter-queue1`と`libglib2.0-0`が必要です。RPM の場合、mde-netfilter パッケージには、`libmnl`、`libnfnetlink`、`libnetfilter_queue`、`glib2`バージョン `101.25042.0003`以降、uuid-runtime は外部依存関係として必要なくなりました。

### インストールに関する問題のトラブルシューティング

インストールの問題が発生した場合は、自己トラブルシューティングのために、次の手順に従います。

1. インストール エラーが発生したときに自動的に生成されるログを検索する方法については、「 [ログのインストールの問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-resources#log-installation-issues)」を参照してください。
2. 一般的なインストールの問題については、「 [インストールの問題](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-install)」を参照してください。
3. デバイスの状態が `false` の場合は、「[Defender for Endpoint エージェントの正常性に関する問題](https://learn.microsoft.com/ja-jp/defender-endpoint/health-status)」を参照してください。
4. 製品のパフォーマンスの問題については、「 [パフォーマンスの問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-perf)」を参照してください。
5. プロキシと接続の問題については、「 [クラウド接続の問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-connectivity)」を参照してください。

Microsoft からサポートを受けるために、サポート チケットを開き、 [クライアント アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)を使用して作成されたログ ファイルを指定します。

### チャネルを切り替える方法

たとえば、チャネルを Insiders-Fast から運用に変更するには、次の操作を行います。

1. Linuxで`Insiders-Fast channel`バージョンの Defender for Endpoint をアンインストールします。

    ```bash
    sudo yum remove mdatp
    ```
2. Linux Insiders-Fast リポジトリで Defender for Endpoint を無効にします。

    ```bash
    sudo yum repolist
    ```

    注:

    出力には `packages-microsoft-com-fast-prod`が表示されます。

    ```bash
    sudo yum-config-manager --disable packages-microsoft-com-fast-prod
    ```
3. 運用チャネルを使用してLinuxにMicrosoft Defender for Endpointを再デプロイします。

Linux上の Defender for Endpoint は、次のいずれかのチャネル ([チャネル] として示されます) から展開できます。

- `insiders-fast`
- `insiders-slow`
- `prod`

これらの各チャネルは、Linux ソフトウェア リポジトリに対応します。 この記事の手順では、これらのリポジトリのいずれかを使用するようにデバイスを構成する方法について説明します。

チャネルの選択により、デバイスに提供される更新プログラムの種類と頻度が決まります。 insiders-fast のデバイスが最初に更新プログラムと新機能を受け取り、その後に insiders-slow、最後に prod が続きます。

新しい機能をプレビューし、早期フィードバックを提供するには、 `insiders-fast` または `insiders-slow`を使用するように社内の一部のデバイスを構成することをお勧めします。

警告

初期インストール後にチャネルを切り替えるには、製品を再インストールする必要があります。 製品チャネルを切り替えるには:既存のパッケージをアンインストールし、新しいチャネルを使用するようにデバイスを再構成し、このドキュメントの手順に従って新しい場所からパッケージをインストールします。

### LinuxでMicrosoft Defenderのポリシーを構成する方法

ウイルス対策と EDR の設定を構成するには、次の記事を参照してください。

- [Defender for Endpoint セキュリティ設定管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)では、Microsoft Defender ポータルで設定を構成する方法について説明します。 (*このメソッドをお勧めします*)。
- [Linuxで Defender for Endpoint の基本設定を設定](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)すると、構成できる設定が説明されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-off-board-endpoints"} -->
## Linux 上の Microsoft Defender for Endpoint の登録解除 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-off-board-endpoints
- Service: defender-endpoint / linux
- Article date: 2026-08-11
- Summary: Microsoft Defender for EndpointからLinux サーバーをオフボードし、必要に応じてエージェントをアンインストールする方法について説明します。

この記事は、Linux サーバーからMicrosoft Defender for Endpointをオフボードまたはアンインストールする必要がある IT 管理者とセキュリティの専門家を対象としています。 オフボードとアンインストールの違いについて説明し、シナリオに適したオプションを決定するのに役立ち、各メソッドの詳細な手順を示します。 また、オフボードデバイスとアンインストールされたデバイスがMicrosoft Defenderポータルでどのように表示されるかについても説明します。

### 概要

Defender for Endpoint からデバイスをオフボードするか、Defender アプリケーションをアンインストールすると、新たな検出、脆弱性データ、またはセキュリティ データは Microsoft Defender ポータルに送信されません。 デバイスのオフボードから 7 日後に、センサーの正常性状態が [非アクティブ](https://learn.microsoft.com/ja-jp/defender-endpoint/fix-unhealthy-sensors#inactive-devices)に変わります。 オフボードまたはアンインストールされたデバイスのアラート、脆弱性、デバイス タイムラインなどの過去のデータは、[構成された保持期間](https://learn.microsoft.com/ja-jp/defender-endpoint/data-storage-privacy#data-retention)が切れるまで、Microsoft Defender ポータルに表示されます。 また、デバイス インベントリにデバイス プロファイル (データなし) が最大 180 日間表示されます。 過去 30 日以内にアクティブになっていないデバイスは、organizationの[露出スコア](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exposure-score)には考慮されません。

アクティブなデバイスのデータのみを表示するには、 [センサーの正常性状態](https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview#apply-filters)、 [デバイス タグ](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags)、 [デバイス グループ](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)などのフィルターを使用できます。

### オフボーディングとアンインストールの違いは何ですか?

オフボーディングとアンインストールの間には重要な違いがあります:

- オフボードすると、エージェントをインストールしたままデバイスが Defender サービスから切断され、セキュリティ データの送信が停止します。
- アンインストールすると、Defender for Endpoint のソフトウェアとサービスがデバイスから完全に削除され、セキュリティ データの送信が停止されます。

### オフボード化とアンインストールのどちらを選ぶべきか

- **オフボード** は、Defender アプリケーションを Linux サーバーにインストールしたまま、Defender サービスとの通信を一時的に停止したい場合に使用します。 このオプションは、後でエージェントを再インストールせずに Defender を再度有効にする場合に推奨されます。 たとえば、Defender アプリケーションに関する問題のトラブルシューティングを行う必要がある場合や、サーバーのメンテナンスの実行中に Defender を一時的に停止する場合は、オフボードにしたい場合があります。
- インストール リング (Prod/Insider Slow/Insider Fast) の変更時など、Linux サーバーから Defender アプリケーションを完全に削除する場合、またはデバイスでMicrosoft Defenderを使用する予定がなくなった場合は**アンインストール**します。

### オフボードデバイスとアンインストールされたデバイスはどのように動作しますか?

デバイスが正常にオフボードまたはアンインストールされると、Defender アプリケーションは次のように動作します。

- Microsoft Defender ポータルへのテレメトリ (アラートや脆弱性など) の送信を停止します。
- ライセンスが付与されておらず、機能しなくなります。
- Microsoft Defenderによって適用されたセキュリティ ポリシーは削除されます。

### Defender ポータルにオフボードデバイスとアンインストール済みデバイスを表示するにはどうすればよいですか?

- オフボード化された、またはアンインストールされたデバイスのセンサー正常性の状態は、テレメトリが7日間ない場合、*非アクティブ*に変わります。
- オフボードされ、アンインストールされたデバイスは、最大 180 日間表示されたままになります。 データ保持の詳細については、「Microsoft Defender for Endpoint[データ ストレージとプライバシー](https://learn.microsoft.com/ja-jp/defender-endpoint/data-storage-privacy)」を参照してください。
- 保有期間中、履歴データ (アラート、タイムライン、ソフトウェア インベントリ) には引き続きアクセスできます。
- ポータルに明示的な *Offboarded* または *Uninstalled* ラベルは表示されません。 オフボードまたはアンインストールされたデバイスと、単に切断または非アクティブなデバイスを区別するには、オフボードまたはアンインストールする前にタグをデバイスに追加することをお勧めします。 これにより、後でこれらのデバイスを識別してフィルター処理しやすくなります。

### デバイスの登録を解除する

Microsoft Defender for EndpointからLinuxサーバーをオフボードする方法は3つあります。

- スクリプトを使ってオフボードに出る。
- オフボーディング用の JSON ファイルを使用してオフボードします。
- APIを使ってオフボードで行います。

どの方法でも同じ結果が得られるので、自分の状況に最も合ったものを選べます。

#### スクリプトを使用してオフボードする

1. Microsoft Defender ポータル (https://security.microsoft.com) に移動し、サインインします。
2. ナビゲーション ウィンドウの [**システム**] で、[**設定]**&gt; [**Endpoints**] を選択し、[**デバイス管理**] で [**オフボード**] を選択します。
3. オペレーティング システムとして **[Linux サーバー**] を選択し、[**展開方法**] セクションで [**ローカル スクリプト**] を選択します。
4. [ **パッケージのダウンロード** ] を選択し、[ **ダウンロード**] を選択します。 ダウンロードされる zip 形式のフォルダーには *WindowsDefenderATPOffboardingPackage\_valid\_until\_YYYY-MM-DD.zip* という名前が付けられます (YYYY-MM-DD はパッケージの有効期限です)。
5. Linux サーバーで、ZIP ファイルの内容をローカル ディレクトリに抽出します。
6. ターミナルを開き、 *MicrosoftDefenderATPOffboardingLinuxServer\_valid\_until\_YYYY-MM-DD* ファイルがあるディレクトリに移動します。
7. ターミナルに「 `sudo python3 MicrosoftDefenderATPOffboardingLinuxServer_valid_until_YYYY-MM-DD.py` 」と入力します。 これにより、オフボード スクリプトが実行され、Microsoft Defender for Endpointからデバイスがオフボードされます。

#### オフボード用の JSON ファイルを使用してオフボードする

注:

この方法は、任意のLinux構成管理ツールを使用して、手動または自動で実行できます。

1. Microsoft Defender ポータル (https://security.microsoft.com) に移動し、サインインします。
2. ナビゲーション ウィンドウの [**システム**] で、[**設定]**&gt; [**Endpoints**] を選択し、[**デバイス管理**] で [**オフボード**] を選択します。
3. オペレーティング システムとして **[Linux サーバー] を**選択し、[**展開方法**] セクションで、お好みのLinux構成管理ツールを選択します。
4. [ **パッケージのダウンロード** ] を選択し、[ **ダウンロード**] を選択します。 zip 形式のフォルダーには *WindowsDefenderATPOffboardingPackage\_valid\_until\_YYYY-MM-DD.zip* という名前が付けられます (ここで、YYYY-MM-DD はパッケージの有効期限です)。
5. ZIP ファイルの内容を抽出し、 *mdatp\_offboard.json* ファイルを見つけます。
6. *Linux* サーバー上の次の場所にmdatp\_offboard.jsonをコピーします。`/etc/opt/microsoft/mdatp/mdatp_offboard.json`

#### APIを使ったオフボード

[Offboard machine API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/offboard-machine-api)を使って、Defender for EndpointからLinuxサーバーのオフボーディングを自動化できます。

### Linux サーバーから Defender アプリケーションをアンインストールする

Linux サーバーから Defender アプリケーションをアンインストールするには、Defender 展開ツールを使用したアンインストール (推奨) または手動アンインストールの 2 つの方法があります。 どちらの方法でも同じ結果が得られます。そのため、シナリオに最適なものを選択できます。

#### Defender 展開ツールを使用したアンインストール (推奨)

これは、1 つの手順で Defender アプリケーションをアンインストールできるため、推奨される方法です。

1. Microsoft Defender ポータル (https://security.microsoft.com) に移動し、サインインします。
2. ナビゲーション ウィンドウの **System** で、**Settings**&gt;**Endpoints** を選択し、次に **Device management** で **Onboarding** を選択します。
3. オペレーティング システムとして **[Linux サーバー] を選択します**。
4. 展開方法として Defender 展開ツールに移動し、[ **パッケージのダウンロード** ] を選択します (ZIP ファイルがダウンロードされます)。
5. パッケージを抽出し、次のコマンドを実行します。 これにより、Defender アプリケーションが削除され、リポジトリがクリーンアップされます。

    ```bash
    ./defender_deployment_tool.sh --remove --clean 
    ```

#### 手動アンインストール

Defender アプリケーションを手動で削除し、リポジトリをクリーンするには、次のいずれかのコマンドを実行します (Linuxディストリビューションに応じて適切なコマンドのいずれか)。

**Red Hat Enterprise Linux (RHEL) とバリアント (CentOS および Oracle Linux)**

```bash
sudo yum remove mdatp
```

または

```bash
sudo dnf remove mdatp
```

**SUSE Linux Enterprise Server (SLES) とバリアント**

```bash
sudo zypper remove mdatp
```

**Ubuntu と Debian**

```bash
sudo apt-get purge mdatp
```

**マリナー**

```bash
sudo dnf remove mdatp
```

### デバイスのオフボード状態を確認する方法

デバイスのオフボード状態を確認するには、次のコマンドを実行します。

```bash
mdatp health --field health_issues
```

予想される出力

```console
ATTENTION: No license found. Contact your administrator for help. ["missing license"]
```

Defender アプリケーションは、手動でアンインストールされない限り、デバイスにインストールされたままです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-preferences"} -->
## LinuxのMicrosoft Defender for Endpointでセキュリティ設定を構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences
- Service: defender-endpoint / linux
- Article date: 2026-07-02
- Summary: 企業のLinuxでMicrosoft Defender for Endpointを構成する方法について説明します。

LinuxのMicrosoft Defender for Endpointには、ウイルス対策、マルウェア対策保護、エンドポイント検出、応答機能が含まれます。 この記事では、構成するための重要なセキュリティ設定の概要と、他のリソースへのリンクが含まれています。

| 設定 | 説明 |
| --- | --- |
| 1. 静的プロキシ検出を構成します。 | 静的プロキシを構成すると、テレメトリが送信され、ネットワーク タイムアウトを回避するのに役立ちます。 Defender for Endpoint のインストール中とインストール後に、このタスクを実行します。  詳細については、「[静的プロキシ検出のLinuxでMicrosoft Defender for Endpointを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-static-proxy-configuration)」を参照してください。 |
| 2. ウイルス対策スキャンを構成します。 | 自動ウイルス対策スキャンは、組み込みのスケジュールされたスキャン設定を使用するか、Anacron または Crontab を使用してスケジュールできます。  詳細については、次の記事を参照してください。 <br>- [Linuxでウイルス対策スキャンをスケジュールする (プレビュー)](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans-linux)<br>- [Anacron を使用して、LinuxのMicrosoft Defender for Endpointでウイルス対策スキャンをスケジュールする](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scan-anacron)<br>- [crontab を使用して、LinuxのMicrosoft Defender for Endpointでウイルス対策スキャンをスケジュールする](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scan-crontab) |
| 3. セキュリティ設定とポリシーを構成します。 | Microsoft Defender ポータル (Defender for Endpoint Security Settings Management) または構成プロファイル (`.json` ファイル) を使用して、Linuxで Defender for Endpoint を構成できます。 または、コマンド ラインを使用して特定の設定を構成することもできます。  詳細については、次の記事を参照してください。 <br>- Microsoft Defender for Endpoint のセキュリティ設定管理<br>- 構成プロファイル<br>- [コマンド ライン](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-resources#configure-from-the-command-line) |
| 4. 除外の構成と検証 (必要に応じて) | 特定のファイル、フォルダー、プロセス、プロセスで開かれたファイルは、Linuxの Defender for Endpoint から除外できます。 グローバル除外は、リアルタイム保護 (RTP)、動作監視 (BM)、エンドポイント検出と応答 (EDR) に適用されるため、関連するすべてのウイルス対策検出、EDR アラート、除外された項目の可視性を停止します。  詳細については、「[Linux 用の Microsoft Defender for Endpoint の除外を構成および検証する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-exclusions)」 を参照してください。 |
| 5. eBPF ベースのセンサーを構成します。 | LinuxのMicrosoft Defender for Endpointに対する拡張されたバークレイ パケット フィルター (eBPF) は、エージェント バージョン `101.23082.0006` 以降の場合、既定ですべての顧客に対して自動的に有効になります。 Linuxオペレーティング システムの補足イベント データを提供し、アプリケーション間の競合の可能性を減らすのに役立ちます。  詳細については、「[LinuxでのMicrosoft Defender for Endpointに eBPF ベースのセンサーを使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-ebpf)」を参照してください。 |
| 6. オフライン セキュリティ インテリジェンス更新プログラムを構成する (必要に応じて) | オフライン セキュリティ インテリジェンス更新プログラムを使用すると、インターネットへのアクセスが制限されているか、まったく公開されていないLinux サーバーのセキュリティ インテリジェンス更新プログラムを構成できます。 Microsoft クラウドに接続して署名をダウンロードできるローカル ホスティング サーバー ("ミラー サーバー" を設定できます。 他のLinux エンドポイントでは、定義済みの間隔でミラー サーバーから更新プログラムをプルできます。  詳細については、「Linux[でのMicrosoft Defender for Endpointのオフライン セキュリティ インテリジェンス更新プログラムの構成](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-offline-security-intelligence-update)」を参照してください。 |
| 7. 更新プログラムをデプロイします。 | Microsoft では、パフォーマンス、セキュリティを向上させ、新機能を提供するためのソフトウェア更新プログラムを定期的に公開しています。  詳細については、「[LinuxでのMicrosoft Defender for Endpointの更新プログラムのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-updates)」を参照してください。 |
| 8. ネットワーク保護を構成する (プレビュー) | ネットワーク保護は、フィッシング詐欺、悪用、その他の悪意のあるコンテンツをインターネット上でホストする可能性のある危険なドメインにユーザーがアプリケーションを使用してアクセスできないようにするのに役立ちます。  詳細については、「[Linuxのネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-linux)」を参照してください。 |

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

### セキュリティ設定を構成するためのオプション

Linuxの Defender for Endpoint でセキュリティ設定を構成するには、次の 2 つの主なオプションがあります。

- Microsoft Defender ポータルを使用する (Defender for Endpoint Security Settings Management)

    または
- 構成プロファイルを使用する

コマンド ラインを使用して、特定の設定の構成、診断の収集、スキャンの実行などを行うことができます。 詳細については、「[Linux リソース: コマンド ラインを使用して構成する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-resources#configure-from-the-command-line)参照してください。

#### エンドポイント セキュリティ設定管理のDefenderを使用して設定を構成する

Defender for Endpoint のセキュリティ設定の管理を使用して、([Microsoft Defender portal](https://security.microsoft.com)) の Microsoft Defender ポータルで Linux 上の Defender for Endpoint を構成できます。 セキュリティ ポリシーを作成、編集、検証する方法など、詳細については、「[Microsoft Defender for Endpointセキュリティ設定管理を使用してMicrosoft Defenderウイルス対策を管理する](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)」を参照してください。

#### 構成プロファイルを使用してセキュリティ設定を管理する

`.json` ファイルを使用する構成プロファイルを使用して、Linuxの Defender for Endpoint で設定を構成できます。 プロファイルを設定したら、任意の管理ツールを使用して展開できます。 エンタープライズによって管理される基本設定は、デバイスでローカルに設定された基本設定よりも優先されます。

つまり、エンタープライズ内のユーザーは、この構成プロファイルを使用して設定された基本設定を変更できません。 マネージド構成プロファイルを通じて除外が追加された場合、除外はマネージド構成プロファイルを介してのみ削除できます。 コマンド ラインは、ローカルに追加された除外に対して機能します。

次の構成プロファイル ガイダンスでは、Endpoint on Linux 構成プロファイルのDefenderの構造、推奨されるスターター プロファイル、およびデプロイ方法について説明します。

##### 構成プロファイルの構造

構成プロファイルは、キーによって識別されるエントリ (基本設定の名前を示す) で構成される `.json` ファイルで、その後に値が続きます。これは、基本設定の性質に応じて異なります。 値は、単純 (数値など) または複合 (たとえば、入れ子になった基本設定の一覧) です。

通常、構成管理ツールを使用して、 `mdatp_managed.json` という名前のファイルを場所 `/etc/opt/microsoft/mdatp/managed/`にプッシュします。

構成プロファイルの最上位には、製品全体の基本設定と、 ウイルス対策エンジンの基本設定、 クラウドによる保護の基本設定、 高度なオプション機能、 ネットワーク保護の構成など、製品のサブエリアのエントリが含まれます。

##### 推奨される構成プロファイル

次の推奨される構成プロファイル ガイダンスには、2 つの構成プロファイルの例が含まれています。

- 推奨設定の使用を開始するのに役立つ**サンプル プロファイル**。
- セキュリティ設定をより詳細に制御する組織の**完全な構成プロファイルの例**。

まずは、お客様の組織向けの最初のサンプル プロファイルを使用することをお勧めします。 より詳細な制御を行うには、代わりに 完全な構成プロファイルの例 を使用できます。

###### サンプル プロファイル

次の構成プロファイルは、Linuxの Defender for Endpoint の重要な保護機能を利用するのに役立ちます。 プロファイルには、次の構成が含まれています。

- リアルタイム保護 (RTP) を有効にします。
- 次の脅威の種類の処理方法を指定します。
    - 望ましくない可能性のあるアプリケーション (PUA) がブロックされます。
    - アーカイブボム（圧縮率が高いファイル）は、製品ログに記録されます。
- セキュリティ インテリジェンスの自動更新を有効にします。
- クラウド提供の保護を有効にします。
- `safe` レベルで自動サンプル送信を有効にします。

```json
{
   "antivirusEngine":{
      "enforcementLevel":"real_time",
      "threatTypeSettings":[
         {
            "key":"potentially_unwanted_application",
            "value":"block"
         },
         {
            "key":"archive_bomb",
            "value":"audit"
         }
      ]
   },
   "cloudService":{
      "automaticDefinitionUpdateEnabled":true,
      "automaticSampleSubmissionConsent":"safe",
      "enabled":true,
      "proxy": "<EXAMPLE DO NOT USE> http://proxy.server:port/"
   }
}
```

###### 完全な構成プロファイルの例

次の完全な管理構成の例には、ウイルス対策エンジン、スケジュールされたスキャン、クラウド サービス、高度な機能、ネットワーク保護、EDR、除外設定など、この記事で説明されているすべての設定のエントリが含まれています。 このプロファイルは、各設定をきめ細かく制御する高度なシナリオに使用できます。

```json
{
"antivirusEngine":{
      "enforcementLevel":"passive",
      "behaviorMonitoring": "disabled",
      "scanAfterDefinitionUpdate":true,
      "scanArchives":true,
      "scanHistoryMaximumItems": 10000,
      "scanResultsRetentionDays": 90,
      "maximumOnDemandScanThreads":2,
      "exclusionsMergePolicy":"merge",
      "allowedThreats":[
         "<EXAMPLE DO NOT USE>EICAR-Test-File (not a virus)"
      ],
      "disallowedThreatActions":[
         "allow",
         "restore"
      ],
      "nonExecMountPolicy":"unmute",
      "unmonitoredFilesystems": ["nfs,fuse"],
      "enableFileHashComputation": false,
      "threatTypeSettingsMergePolicy":"merge",
      "threatTypeSettings":[
         {
            "key":"potentially_unwanted_application",
            "value":"block"
         },
         {
            "key":"archive_bomb",
            "value":"audit"
         }
      ],
      "scanFileModifyPermissions":true,
      "scanFileModifyOwnership":false,
      "scanNetworkSocketEvent":false,
      "offlineDefinitionUpdateUrl": "http://172.22.199.67:8000/linux/production/<EXAMPLE DO NOT USE>",
      "offlineDefinitionUpdateFallbackToCloud":false,
      "offlineDefinitionUpdate":"disabled",
      "scheduledScan": "enabled"
   },
   "scheduledScan":{
      "weeklyConfiguration":{
         "dayOfWeek": 7,
         "scanType": "full",
         "timeOfDay": 180
      },
      "dailyConfiguration":{
         "timeOfDay": 180
      },
      "runScanWhenIdle": true,
      "lowPriorityScheduledScan": true,
      "checkForDefinitionsUpdate": true,
      "ignoreExclusions": false,
      "randomizeScanStartTime": 3
   },
   "cloudService":{
      "enabled":true,
      "diagnosticLevel":"optional",
      "automaticSampleSubmissionConsent":"safe",
      "automaticDefinitionUpdateEnabled":true,
      "proxy": "<EXAMPLE DO NOT USE> http://proxy.server:port/",
      "definitionUpdatesInterval":28800
   },
   "features":{
      "moduleLoad":"disabled",
      "supplementarySensorConfigurations":{
        "enableFilePermissionEvents":"disabled",
        "enableFileOwnershipEvents":"disabled",
        "enableRawSocketEvent":"disabled",
        "enableBootLoaderCalls":"disabled",
        "enableProcessCalls":"disabled",
        "enablePseudofsCalls":"disabled",
        "enableEbpfModuleLoadEvents":"disabled",
        "sendLowfiEvents":"disabled"
      },
      "ebpfSupplementaryEventProvider":"enabled",
      "offlineDefinitionUpdateVerifySig": "disabled"
   },
   "networkProtection":{
      "enforcementLevel":"disabled",
      "disableIcmpInspection":true
   },
   "edr":{
      "groupIds":"GroupIdExample",
      "tags": [
         {
         "key": "GROUP",
         "value": "Tag"
         }
       ]
   },
"exclusionSettings":{
  "exclusions":[
     {
        "$type":"excludedPath",
        "isDirectory":true,
        "path":"/home/*/git<EXAMPLE DO NOT USE>",
        "scopes": [
              "epp"
        ]
     },
     {
        "$type":"excludedPath",
        "isDirectory":true,
        "path":"/run<EXAMPLE DO NOT USE>",
        "scopes": [
              "global"
        ]
     },
     {
        "$type":"excludedPath",
        "isDirectory":false,
        "path":"/var/log/system.log<EXAMPLE DO NOT USE><EXCLUDED IN ALL SCENARIOS>",
        "scopes": [
              "epp", "global"
        ]
     },
     {
        "$type":"excludedFileExtension",
        "extension":".pdf<EXAMPLE DO NOT USE>",
        "scopes": [
              "epp"
        ]
     },
     {
        "$type":"excludedFileName",
        "name":"/bin/cat<EXAMPLE DO NOT USE><NO SCOPE PROVIDED - GLOBAL CONSIDERED>"
     }
  ],
  "mergePolicy":"admin_only"
}
}
```

### Linuxの Defender for Endpoint のウイルス対策、マルウェア対策、EDR の設定

構成プロファイル (.json ファイル) またはMicrosoft Defender ポータル (セキュリティ設定管理) のどちらを使用する場合でも、Linuxの Defender for Endpoint でウイルス対策、マルウェア対策、EDR の設定を構成できます。 次のセクションでは、設定を構成する場所と方法について説明します。

#### ウイルス対策エンジンの基本設定

構成プロファイルの *antivirusEngine* セクションは、製品のウイルス対策コンポーネントの基本設定を管理します。

| 説明 | JSON 値 | Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enforcementLevel` | 実施レベル |
| **データ型** | 文字列 | ドロップダウン |
| **指定可能な値** | `real_time``audit``on_demand``passive` | 未構成リアルタイムAuditオンデマンドパッシブ |

ディクショナリの内容とポリシーのプロパティの説明については、Microsoft Defender Antivirus の適用レベル、スキャンの除外、脅威の種類の設定、および 除外のマージ ポリシー を参照してください。

##### Microsoft Defender ウイルス対策の適用レベル

ウイルス対策エンジンの適用設定を指定します。 執行レベルを設定するための4つの価値があります。

重要

デフォルトではMicrosoft Defenderウイルス対策は`passive`に設定されています。 ご要望に応じて執行レベルを変更することができます。

| 実施レベル | 説明 |
| --- | --- |
| **リアルタイム** | リアルタイムで脅威を積極的に監視、検出、解決します。 |
| **監査** | 脅威をリアルタイムで積極的に監視・検出し、自動的に修正することはありません。 |
| **オンデマンド** | 手動またはスケジュールされたスキャン時のみ、脅威を検出・修復します。 |
| **パッシブ** | リアルタイムの脅威検出は提供していません。 手動または予定されたスキャンでも脅威は検出可能です。 |

###### 執行レベルを確認してください

有効なアンチウイルスの適用レベルを確認するには、以下を実行します:

```bash
mdatp health --field antivirus_enforcement_level
```

コマンドは有効な執行レベル(`real_time`、 `audit`、 `on_demand`、または `passive`)を返します。

注:

- 監査モードはエンドポイントバージョン`101.26062.0007`以降でDefender利用可能です。
- リアルタイム保護を有効にする前に、既存の脅威を特定して修復するためのフルスキャンを行うことをお勧めします。 これにより、リアルタイムの監視と保護が有効になる前にデバイスがクリーンな状態であることを保証できます。 スキャンのスケジューリングに関する情報は [、「Linuxでのアンチウイルススキャンのスケジュール(プレビュー)](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans-linux)」をご覧ください。

##### 動作監視を有効または無効にする (RTP が有効になっている場合)

重要

この機能は、適用レベルが `real-time`されている場合にのみ機能します。

デバイスで動作の監視とブロック機能を有効または無効にするかどうかを指定します。

| 説明 | JSON 値 | Defender ポータルの値 |
| --- | --- | --- |
| **Key** | 動作監視 | 動作の監視を有効にする |
| **データ型** | 文字列 | ドロップダウン |
| **指定可能な値** | `disabled` (既定値) `enabled` | 未構成無効 (既定値)有効 |

注:

Defender for Endpoint バージョン `101.45.00` 以降で使用できます。

##### 定義の更新後にスキャンを実行する

重要

この機能は、適用レベルが `real-time` に設定されている場合にのみ機能します。

新しいセキュリティ インテリジェンス更新プログラムがデバイスにダウンロードされた後にプロセス スキャンを開始するかどうかを指定します。 この設定を有効にすると、デバイスの実行中のプロセスでウイルス対策スキャンがトリガーされます。

| 説明 | JSON 値 | Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `scanAfterDefinitionUpdate` | 定義の更新後にスキャンを有効にする |
| **データ型** | ブール値 | ドロップダウン |
| **指定可能な値** | `true` (既定値) `false` | `Not configured``Disabled``Enabled` (既定値) |

注:

Defender for Endpoint バージョン `101.45.00` 以降で使用できます。

##### スキャン アーカイブ (オンデマンドウイルス対策スキャンのみ)

**オンデマンドウイルス対策**スキャン中にアーカイブをスキャンするかどうかを指定します。

| 説明 | JSON 値 | Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `scanArchives` | アーカイブのスキャンを有効にする |
| **データ型** | ブール値 | ドロップダウン |
| **指定可能な値** | `true` (既定値) `false` | 未構成無効有効 (既定値) |

注:

- Microsoft Defender for Endpoint バージョン `101.45.00` 以降で使用できます。
- アーカイブファイルは RTP 中にスキャンされません。 アーカイブ内のFilesは、抽出後にスキャンされます。 *scanArchives* オプションは、オンデマンド スキャン時にのみアーカイブ スキャンを強制します。

##### オンデマンド スキャンの並列処理の程度

オンデマンド スキャンの並列処理の程度を指定します。 この設定は、スキャンによって使用されるプロセッサ スレッドの数に対応します。 この設定は、CPU 使用率とオンデマンド スキャンの期間に影響します。

| 説明 | JSON 値 | Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `maximumOnDemandScanThreads` | オンデマンド スキャン スレッドの最大数 |
| **データ型** | 整数 | トグルスイッチ & 整数 |
| **指定可能な値** | `2` (既定値)。 使用できる値は、 `1` と `64`の間の整数です。 | `Not Configured` (既定のトグルオフの既定値は `2`)`Configured` (トグルオン) と `1` と `64` の間の整数。 |

注:

Microsoft Defender for Endpoint バージョン `101.45.00` 以降で使用できます。

##### 除外マージポリシー

注:

exclusionSettings で除外とマージ ポリシーを構成することをお勧めします。 この方法では、1 つの`epp`で`global`と`mergePolicy`スコープの除外を構成できます。 このセクションの設定は、`epp` 除外にのみ適用されます。ただし、`exclusionSettings` のマージポリシーが `admin_only` である場合を**除き**ます。

デバイスでユーザー定義の除外を使用するかどうかを指定します。 有効な値は次のとおりです。

- `admin_only`: Defender for Endpoint ポリシーによって構成された管理者定義の除外のみを使用します。 ユーザーが独自の除外を定義できないようにするには、この値を使用します。
- `merge`: 管理者定義の除外とユーザー定義の除外の組み合わせを使用します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `exclusionsMergePolicy` | 除外のマージ |
| **データ型** | 文字列 | ドロップダウン |
| **指定可能な値** | `merge` (既定値)`admin_only` | `Not configured``merge` (既定値)`admin_only` |

注:

Defender for Endpoint バージョン `100.83.73` 以降で使用できます。

#### スキャンの除外を構成する

スキャンから除外されたエンティティ。 除外は、項目の配列として指定します。 管理者は、必要な数の要素を任意の順序で指定できます。 完全なパス、拡張子、またはファイル名を使用して除外を指定します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `exclusions` | 除外をスキャンする |
| **データ型** | 辞書 (入れ子の設定) | 動的プロパティリスト |

辞書の内容の説明については、「除外の種類、除外されたコンテンツへのパス、パスの種類 (ファイル/ディレクトリ)、スキャンから除外されたファイル拡張子、およびスキャンから除外されたプロセス」を参照してください。

##### 除外の種類

スキャンから除外するコンテンツの種類を指定します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `$type` | タイプ |
| **データ型** | 文字列 | ドロップダウン |
| **指定可能な値** | `excludedPath``excludedFileExtension``excludedFileName` | パスファイル拡張子プロセス名 |

##### 除外されたコンテンツへのパス

完全なファイル パスでスキャンからコンテンツを除外します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | パス | パス |
| **データ型** | 文字列 | 文字列 |
| **指定可能な値** | 有効なパス | 有効なパス |
| **コメント** | `$type`が`excludedPath`の場合にのみ適用されます | *インスタンスの編集*ポップアップでアクセス |

##### パスの種類 (ファイル/ディレクトリ)

*path* プロパティがファイルまたはディレクトリを参照するかどうかを指定します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `isDirectory` | ディレクトリである |
| **データ型** | ブール値 | ドロップダウン |
| **指定可能な値** | `false` (既定値) `true` | `Enabled``Disabled` |
| **コメント** | `$type`が`excludedPath`の場合にのみ適用されます | *インスタンスの編集*ポップアップでアクセス |

##### スキャンから除外されたファイル拡張子

ファイル拡張子でスキャンからコンテンツを除外します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | 拡張子 | ファイル拡張子 |
| **データ型** | 文字列 | 文字列 |
| **指定可能な値** | 有効なファイル拡張子 | 有効なファイル拡張子 |
| **コメント** | `$type`が`excludedFileExtension`の場合にのみ適用されます | *[インスタンスの構成]* ポップアップでアクセス |

##### スキャンから除外されたプロセス

すべてのファイル アクティビティをスキャンから除外するプロセスを指定します。 プロセスは、名前 ( `cat` など) または完全パス ( `/bin/cat` など) で指定できます。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | 名前 | ファイル名 |
| **データ型** | 文字列 | 文字列 |
| **指定可能な値** | 任意の文字列 | 任意の文字列 |
| **コメント** | `$type`が`excludedFileName`の場合にのみ適用されます | *[インスタンスの構成]* ポップアップでアクセス |

#### nonexec マウントの無効化

`noexec`としてマークされたマウント ポイントでの RTP の動作を指定します。 有効な値は次のとおりです。

- **ミュートなし** (`unmute`): すべてのマウント ポイントが RTP の一部としてスキャンされます。 この値が既定値です。
- **ミュート** (`mute`): `noexec`としてマークされたマウント ポイントは RTP の一部としてスキャンされません。
    - データベース サーバーはデータベース ファイルを保持できます。
    - ファイル サーバーは、データ ファイル マウント ポイントを保持できます。
    - バックアップでは、データ ファイルのマウント ポイントを保持できます。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `nonExecMountPolicy` | `non execute mount mute` |
| **データ型** | 文字列 | ドロップダウン |
| **指定可能な値** | `unmute` (既定値) `mute` | `Not configured``unmute` (既定値) `mute` |

注:

Defender for Endpoint バージョン `101.85.27` 以降で使用できます。

#### ファイルシステムの監視を解除する

RTP によって監視されない (除外される) ファイルシステムを指定します。 指定されたファイルシステムは、Microsoft Defenderウイルス対策でクイック スキャン、フル スキャン、カスタム スキャンによって引き続きスキャンされます。

監視されていないリストからファイルシステムを追加または削除すると、Microsoft は、RTP による監視 (リストから削除) または RTP による監視 (リストに追加) がないファイルシステムの適格性を検証します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `unmonitoredFilesystems` | 監視されていないファイルシステム |
| **データ型** | 文字列の配列 | 動的文字列リスト |

- 既定では、次のファイルシステムは RTP によって監視されます。

    - `btrfs`
    - `ecryptfs`
    - `ext2`
    - `ext3`
    - `ext4`
    - `fuseblk`
    - `jfs`
    - `overlay`
    - `ramfs`
    - `reiserfs`
    - `tmpfs`
    - `udf`
    - `vfat`
    - `xfs`
- 既定では、次のファイルシステムは RTP によって監視されません。

    - `cifs`^\*^
    - `fuse`
    - `nfs`
    - `nfs4`
    - `smb`^\*^

    これらのファイルシステムは、クイック スキャンとフル スキャンでは監視されませんが、カスタム スキャンではスキャン可能です。

    ^\*^ 現在、このファイルシステムの RTP 監視はプレビュー段階です。

`unmonitoredFilesystems`設定を構成するには、マネージド構成ファイルの `antivirusEngine` セクションに追加します。 このアレイに含まれるファイルシステムは、リアルタイム保護 (RTP) 監視から除外されます。 たとえば、検証後に RTP で監視されるように、監視されていないリストから `nfs` と `nfs4` を削除するには、次のエントリを使用してマネージド構成ファイルを更新します。

```json
{
   "antivirusEngine":{
      "unmonitoredFilesystems": ["cifs","fuse","smb"]
  }
}
```

RTP がサポートされているすべてのファイルシステムの種類を監視するように監視されていないファイルシステムの一覧をクリアするには、 `unmonitoredFilesystems` を空の配列に設定します。 この構成により、リアルタイムの保護監視からファイルシステムが除外されなくなります。

```json
{
   "antivirusEngine":{
      "unmonitoredFilesystems": []
  }
}
```

#### ファイル ハッシュ計算機能を構成する

Defender for Endpoint によってスキャンされたファイルのファイル ハッシュ計算を有効または無効にします。 この機能を有効にすると、デバイスのパフォーマンスに影響する可能性があります。 詳細については、「 [ファイルのインジケーターを作成する](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file)」を参照してください。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enableFileHashComputation` | ファイル ハッシュ計算を有効にする |
| **データ型** | ブール値 | ドロップダウン |
| **指定可能な値** | `false` (既定値) `true` | `Not configured``Disabled` (既定値)`Enabled` |

注:

Defender for Endpoint バージョン `101.85.27` 以降で使用できます。

#### 許可される脅威を構成する

Defender for Endpoint によってブロックされない脅威の名前を指定します。 代わりに、これらの脅威の実行が許可されます。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `allowedThreats` | 許可される脅威 |
| **データ型** | 文字列の配列 | 動的文字列リスト |

#### 許可されていない脅威アクションを構成する

脅威が検出されたときにデバイス ユーザーが許可するアクションを制限します。 この一覧に含まれるアクションは、ユーザー インターフェイスには表示されません。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `disallowedThreatActions` | 許可されていない脅威アクション |
| **データ型** | 文字列の配列 | 動的文字列リスト |
| **指定可能な値** | `allow` (ユーザーが脅威を許可できないように制限します) `restore` (ユーザーが検疫から脅威を復元できないように制限します) | `allow` (ユーザーが脅威を許可できないように制限します) `restore` (ユーザーが検疫から脅威を復元できないように制限します) |

注:

Defender for Endpoint バージョン `100.83.73` 以降で使用できます。

#### 脅威の種類の設定

特定の脅威の種類の処理方法を制御します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `threatTypeSettings` | 脅威の種類の設定 |
| **データ型** | 辞書 (入れ子の設定) | 動的プロパティリスト |

ディクショナリの内容の説明については、「 脅威の種類 と 実行するアクション」を参照してください。

##### 脅威の種類

脅威の種類を指定します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | キー | 脅威の種類 |
| **データ型** | 文字列 | ドロップダウン |
| **指定可能な値** | `potentially_unwanted_application``archive_bomb` | 望ましくない可能性があるアプリケーション アーカイブ爆弾 |

##### 実行する操作

以前に指定した脅威の種類が検出された場合のアクションを指定します。 有効な値は次のとおりです。

- **監査**: デバイスはこの種類の脅威から保護されていませんが、脅威に関するエントリがログに記録されます。 この値は既定値です。
- **ブロック**: デバイスはこの種類の脅威から保護され、Microsoft Defender ポータルで通知されます。
- **オフ**: デバイスはこの種類の脅威から保護されておらず、何もログに記録されません。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | 値 | 実行する操作 |
| **データ型** | 文字列 | ドロップダウン |
| **指定可能な値** | `audit` (既定値) `block``off` | `audit``block`オフ |

#### 脅威の種類設定のマージ ポリシー

デバイスでユーザー定義の脅威の種類の設定を使用するかどうかを指定します。 有効な値は次のとおりです。

- `admin_only`: 管理者が定義した脅威の種類の設定のみを使用します。 この値を使用して、ユーザーが独自の脅威の種類の設定を定義できないようにします。
- `merge`: 管理者定義とユーザー定義の脅威の種類の設定を組み合わせて使用します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `threatTypeSettingsMergePolicy` | 脅威タイプ設定の統合 |
| **データ型** | 文字列 | ドロップダウン |
| **指定可能な値** | `merge` (既定値) `admin_only` | `Not configured``merge` (既定値)`admin_only` |

注:

Defender for Endpoint バージョン `100.83.73` 以降で使用できます。

#### ウイルス対策スキャン履歴の保持期間 (日数)

デバイスのスキャン履歴に結果が保持される日数を指定します。 古いスキャン結果は履歴から削除されます。 古い検疫済みファイルもディスクから削除されます。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `scanResultsRetentionDays` | スキャン結果の保持 |
| **データ型** | 文字列 | 切り替えスイッチと整数 |
| **指定可能な値** | `90` (既定値)。 有効な値は 1 ~ 180 日です。 | `Not configured` (オフに切り替え、90 日間の既定値) `Configured`（オンに切り替え）で、有効な値は1～180日です。 |

注:

Defender for Endpoint バージョン `101.04.76` 以降で使用できます。

#### ウイルス対策スキャン履歴のアイテムの最大数

スキャン履歴に保持するエントリの最大数を指定します。 エントリには、すべてのオンデマンド スキャンとすべてのウイルス対策検出が含まれます。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `scanHistoryMaximumItems` | スキャン履歴のサイズ |
| **データ型** | 文字列 | トグルと整数 |
| **指定可能な値** | `10000` (既定値)。 使用できる値は、 `5000` 項目から `15000` 項目までです。 | 未構成 (トグルオフ - 10000 既定値)`Configured`（オン）、許容値は5000～15000項目です。 |

注:

Defender for Endpoint バージョン `101.04.76` 以降で使用できます。

#### 除外設定の基本設定

注:

グローバル除外は、Defender for Endpoint バージョン `101.24092.0001` 以降で使用できます。

構成プロファイルの`exclusionSettings`セクションでは、LinuxのMicrosoft Defender for Endpointのさまざまな除外を構成します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `exclusionSettings` |
| **データ型** | 辞書 (入れ子の設定) |

ディクショナリの内容の説明については、「 マージ ポリシー」、 「除外マージ ポリシー」、および 「除外」を参照してください。

注:

- マネージド JSON のウイルス対策エンジン セクションで以前に構成した ウイルス対策 の除外は引き続き機能します。
- ウイルス対策の除外は、このセクションまたは `antivirusEngine`) セクションで指定できます。 `exclusionSettings` セクションはすべての除外の種類を一元的にホストするように設計されているため、このセクションでは他のすべての除外の種類を追加する必要があります。

#### 除外設定のマージポリシー

次の設定では、管理者定義の除外とユーザー定義の除外の組み合わせ方法を制御します。

#### 除外マージポリシー

デバイスでユーザー定義の除外を使用するかどうかを指定します。 有効な値は次のとおりです。

- `admin_only`: Defender for Endpoint ポリシーによって構成された管理者定義の除外のみを使用します。 ユーザーが独自の除外を定義できないようにするには、この値を使用します。
- `merge`: 管理者定義の除外とユーザー定義の除外の組み合わせを使用します。

この設定は、すべてのスコープの除外に適用されます。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `mergePolicy` |
| **データ型** | 文字列 |
| **指定可能な値** | `merge` (既定値) `admin_only` |

注:

Defender for Endpoint の 2023 年 9 月以降のバージョンで利用できます。

#### 除外

スキャンから除外されたエンティティ。 除外は、項目の配列として指定します。 管理者は、必要な数の要素を任意の順序で指定できます。 完全なパス、拡張子、またはファイル名を使用して除外を指定します。 除外ごとに、スコープを指定できます。 既定のスコープは *グローバル*です。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `exclusions` |
| **データ型** | 辞書 (入れ子の設定) |

除外ディクショナリには、除外の種類、除外のスコープ、除外されたコンテンツへのパス、パスの種類 (ファイルまたはディレクトリ)、ファイル拡張子、プロセス名のエントリが含まれます。

##### 除外の種類

スキャンから除外するコンテンツの種類を指定します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `$type` |
| **データ型** | 文字列 |
| **指定可能な値** | `excludedPath``excludedFileExtension``excludedFileName` |

##### 除外範囲 (省略可能)

除外されたコンテンツの除外スコープを指定します。 有効な値は次のとおりです。

- `epp`
- `global`

マネージド構成で除外スコープを指定しない場合は、 `global` 値が使用されます。

注:

マネージド JSON の`antivirusEngine`で以前に構成されたウイルス対策除外は、`epp` セクションにあったため、スコープ `antivirusEngine`で引き続き機能します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | スコープ |
| **データ型** | 文字列の集合 |
| **指定可能な値** | `epp``global` |

注:

(`mdatp_managed.json`) または CLI によって以前に適用された除外は影響を受けません。 これらの除外のスコープは`epp`です。これらは`antivirusEngine`セクションにあったためです。

##### 除外されたコンテンツへのパス

完全なファイル パスでスキャンからコンテンツを除外します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | パス |
| **データ型** | 文字列 |
| **指定可能な値** | 有効なパス |
| **コメント** | *$type*が *excludedPath* の場合にのみ適用されます。*除外にグローバル スコープがある場合、ワイルドカードはサポートされません。* |

##### パスの種類 (ファイル/ディレクトリ)

*path* プロパティがファイルまたはディレクトリを参照するかどうかを指定します。

注:

`global` スコープでファイルの除外を追加する場合は、ファイル パスが既に存在している必要があります。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `isDirectory` |
| **データ型** | ブール値 |
| **指定可能な値** | `false` (既定値) `true` |
| **コメント** | *$type*が *excludedPath* の場合にのみ適用されます。*除外にグローバル スコープがある場合、ワイルドカードはサポートされません。* |

##### スキャンから除外されたファイル拡張子

ファイル拡張子別のスキャンからコンテンツを除外します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | 拡張子 |
| **データ型** | 文字列 |
| **指定可能な値** | 有効なファイル拡張子 |
| **コメント** | *$type*が *excludedFileExtension* の場合にのみ適用されます。*除外にグローバル スコープがある場合はサポートされません。* |

##### スキャンから除外されたプロセス

プロセスによるすべてのファイル アクティビティをスキャンから除外します。 有効な値は次のとおりです。

- プロセス名。 たとえば、「 `cat` 」のように入力します。
- 完全パス。 たとえば、「 `/bin/cat` 」のように入力します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | 名前 |
| **データ型** | 文字列 |
| **指定可能な値** | 任意の文字列 |
| **コメント** | *$type*が *excludedFileName* の場合にのみ適用されます。 * 除外にグローバル スコープがある場合、ワイルドカードとプロセス名はサポートされません。 完全なパスを指定する必要があります。* |

#### 高度なスキャン オプション

特定の高度なスキャン機能を有効にするには、次の設定を構成できます。

重要

これらの機能を有効にすると、デバイスのパフォーマンスに影響する可能性があります。 Microsoft サポートで特に推奨されない限り、既定値をお勧めします。

#### メモリスキャンスキャンの設定(プレビュー)

Microsoft Defender for Endpointが処理メモリをスキャンし、既知の悪意ある行動やメモリ常駐の脅威を探すかどうかを規定します。

注:

メモリスキャンによる保護レベルは、挙動監視およびアンチウイルス構成によって異なります。

- **保護:**行動監視有効+ウイルス対策レベルをリアルタイムに設定
- **検出(修復なし):**行動監視有効 + アンチウイルス強制レベルを監査に設定
- **EDR可視性(AVスキャンなし):**アンチウイルス強制レベルは、行動監視の状態に関係なくパッシブまたはオンデマンドに設定

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `MemoryScan` | メモリスキャン(詳細設定内) |
| **データ型** | ブール値 | ドロップダウン |
| **指定可能な値** | `Disabled` (既定値) `Enabled` | 未設定無効化(デフォルト)有効 |

注:

Insiders-slow チャネルの Defender for Endpoint バージョン`101.26071.0005`以降で利用可能です。

##### ファイル変更アクセス許可イベントのスキャンを構成する

実行されるビットを設定するためにアクセス許可が変更されたときに、Defender for Endpoint がファイルをスキャンするかどうかを指定します。 んんぐ

注:

この設定は、 `enableFilePermissionEvents` が有効になっている場合にのみ意味があります。 詳細については、「 ファイル変更アクセス許可イベントの監視を構成する」を参照してください。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `scanFileModifyPermissions` | 使用不可 |
| **データ型** | ブール値 | 該当なし |
| **指定可能な値** | `false` (既定値) `true` | 該当なし |

注:

Defender for Endpoint バージョン `101.23062.0010` 以降で使用できます。

##### ファイル変更所有権イベントのスキャンを構成する

Defender for Endpoint で所有権が変更されたファイルをスキャンするかどうかを指定します。

注:

この設定は、 `enableFileOwnershipEvents` が有効になっている場合にのみ意味があります。 詳細については、「 ファイル変更所有権イベントの監視の構成」を参照してください。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `scanFileModifyOwnership` | 使用不可 |
| **データ型** | ブール値 | 該当なし |
| **指定可能な値** | `false` (既定値) `true` | 該当なし |

注:

Defender for Endpoint バージョン `101.23062.0010` 以降で使用できます。

##### raw socket イベントのスキャンを設定する

Defender for Endpoint がネットワーク ソケット イベントをスキャンするかどうかを指定します。 例:

- 生ソケット/パケット ソケットの作成。
- ソケット オプションの設定。

注:

- この設定は、動作監視が有効になっている場合にのみ意味があります。
- この設定は、 `enableRawSocketEvent` が有効になっている場合にのみ意味があります。 詳細については、「 未加工のソケット イベントの監視を構成する」を参照してください。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `scanNetworkSocketEvent` | 使用不可 |
| **データ型** | ブール値 | 該当なし |
| **指定可能な値** | `false` (既定値) `true` | 該当なし |

注:

Defender for Endpoint バージョン `101.23062.0010` 以降で使用できます。

#### スケジュールされたスキャン設定 (プレビュー)

構成プロファイルの [ `scheduledScan` ] セクションでは、組み込みのスケジュールされたウイルス対策スキャンが構成されます。 スケジュールされたスキャンを有効にするには、 `antivirusEngine.scheduledScan` を [ `"enabled"`] に設定します。

注:

Defender for Endpoint バージョン `101.26032.0000` 以降で使用できます。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `scheduledScan` |
| **データ型** | 辞書 (入れ子の設定) |

スケジュールされたスキャン ディクショナリの内容の説明については、「 スケジュールされたスキャンの有効化、 週次スキャンの構成、 毎日のスキャンの構成、 スケジュールされたスキャンの詳細設定」を参照してください。

セキュリティ設定管理ポリシーとコマンド ラインの使用方法など、スケジュールされたスキャン構成の詳細については、「[Linux (プレビュー)でウイルス対策スキャンをスケジュールする](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans-linux)」を参照してください。

##### スケジュールされたスキャンを有効にする

スケジュールされたスキャンを有効にするかどうかを指定します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `antivirusEngine.scheduledScan` |
| **データ型** | 文字列 |
| **指定可能な値** | `disabled` (既定値) `enabled` |

##### 週単位のスキャン構成

特定の日、時刻、およびスキャンの種類で毎週のスキャンを構成します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `weeklyConfiguration` |
| **データ型** | 辞書 (入れ子の設定) |

###### 曜日

毎週のスキャンが実行される日を指定します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `dayOfWeek` |
| **データ型** | 整数 |
| **指定可能な値** | `0` (無効、既定値) `1`–`7` (日曜日~土曜日) `8` (毎日) |

###### スキャンの種類 (毎週)

毎週のスキャンのスキャンの種類を指定します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `scanType` |
| **データ型** | 文字列 |
| **指定可能な値** | `quick` (既定値) `full` |

###### 時間帯（毎週）

毎週のスキャンを実行するタイミングを指定します。 値は午前 0 時 (現地時間) から分単位です。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `timeOfDay` |
| **データ型** | 整数 |
| **指定可能な値** | `0`–`1440`。 既定値: `120` (午前 2:00) |

##### 毎日のスキャン構成

毎日のクイック スキャンを特定の時刻に構成します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `dailyConfiguration` |
| **データ型** | 辞書 (入れ子の設定) |

###### 時刻 (毎日)

毎日のクイック スキャンを実行するタイミングを指定します。 値は午前 0 時 (現地時間) から分単位です。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `timeOfDay` |
| **データ型** | 整数 |
| **指定可能な値** | `0`–`1440`。 既定: `0` |

###### 間隔

N 時間ごとにクイック スキャンを実行します (間隔ベースのスケジューリング)。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `interval` |
| **データ型** | 整数 |
| **指定可能な値** | 整数 (時間)。 `0` = 無効 (既定値) |

注:

`interval` と `timeOfDay` (毎日) は独立した設定です。 両方が構成されている場合、個別のクイック スキャン スケジュールが作成され、1 日に複数のスキャンが実行される可能性があります。

##### スケジュールされたスキャンの詳細設定

次の設定では、スケジュールされたスキャンの実行方法を微調整できます。

###### アイドル時にスキャンを実行する

システムがアイドル状態になるまでスキャンを遅延します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `runScanWhenIdle` |
| **データ型** | ブール値 |
| **指定可能な値** | `false` (既定値) `true` |

###### 低優先度のスケジュールされたスキャン

CPU の優先順位を下げ、スキャンを実行します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `lowPriorityScheduledScan` |
| **データ型** | ブール値 |
| **指定可能な値** | `false` (既定値) `true` |

###### 定義の更新を確認する

スキャンを開始する前に、最新のセキュリティ インテリジェンス更新プログラムを確認します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `checkForDefinitionsUpdate` |
| **データ型** | ブール値 |
| **指定可能な値** | `false` (既定値) `true` |

###### 除外を無視する

構成された除外を考慮せずにスキャンを実行します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `ignoreExclusions` |
| **データ型** | ブール値 |
| **指定可能な値** | `false` (既定値) `true` |

###### スキャン開始時刻をランダム化する

複数のデバイスでの同時スキャンを回避するために、定義された期間内 (時間単位) にスキャン開始時刻をランダム化します。

| 説明 | JSON 値 |
| --- | --- |
| **Key** | `randomizeScanStartTime` |
| **データ型** | 整数 |
| **指定可能な値** | `0`–`23`。 既定値: `0` (ランダム化なし) |

#### クラウドによる保護の基本設定を構成する

構成プロファイルの *cloudService* エントリによって、クラウド駆動型保護機能が構成されます。

注:

クラウド提供の保護は、適用レベルの設定 (`real_time`、 `on_demand`、または `passive`) に適用できます。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `cloudService` | クラウドで提供される保護の基本設定 |
| **データ型** | 辞書 (入れ子の設定) | 折りたたまれたセクション |

ディクショナリの内容とポリシー設定の説明については、次のサブセクションを参照してください。

#### クラウド配信保護を有効または無効にする

クラウド配信の保護をデバイスで有効にするかどうかを指定します。 セキュリティを強化するために、この機能をオンにしておくことをお勧めします。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enabled` | クラウド提供の保護を有効にする |
| **データ型** | ブール値 | ドロップダウン |
| **指定可能な値** | `true` (既定値) `false` | 未構成無効有効 (既定値) |

#### 診断収集のレベル

Microsoft に送信される診断情報のレベルを指定します。 詳細については、「[LinuxのMicrosoft Defender for Endpointのプライバシー](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-privacy)」を参照してください。

診断データは、Defender for Endpoint を安全かつ最新の状態に保ち、問題を検出、診断、修正し、製品を改善するために使用されます。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `diagnosticLevel` | 診断データ収集レベル |
| **データ型** | 文字列 | ドロップダウン |
| **指定可能な値** | `optional``required` (既定値) | `Not configured``optional` (既定値)`required` |

#### クラウド ブロック レベルを構成する

疑わしいファイルをブロックおよびスキャンする際の Defender for Endpoint の攻撃性を指定します。 有効な値は次のとおりです。

- **標準** (`normal`): 値が既定値です。
- **中程度** (`moderate`): 高信頼度の検出に対してのみ判定を配信します。
- **高** (`high`): パフォーマンスを最適化しながら、不明なファイルを積極的にブロックします。 この値は、非ハルフル ファイルをブロックする可能性が高くなります。
- **High Plus** (`high_plus`): 不明なファイルを積極的にブロックし、追加の保護対策を適用します。 この値は、クライアント デバイスのパフォーマンスに影響する可能性があります。
- **ゼロ 許容値** (`zero_tolerance`): 不明なプログラムをすべてブロックします。

この設定がオンの場合、Defender for Endpoint は、ブロックおよびスキャンする疑わしいファイルを特定するときに、より積極的になります。 そうでない場合は、動作がより穏やかになり、そのためブロックとスキャンの頻度が低くなります。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `cloudBlockLevel` | クラウド ブロック レベルを構成する |
| **データ型** | 文字列 | ドロップダウン |
| **指定可能な値** | `normal` (既定値) `moderate``high``high_plus``zero_tolerance` | `Not configured``Normal` (既定値) `Moderate``High``High_Plus``Zero_Tolerance` |

注:

Defender for Endpoint バージョン `101.56.62` 以降で使用できます。

#### サンプルの自動送信を有効または無効にする

疑わしいサンプル (脅威が含まれている可能性が高い) を Microsoft に送信するかどうかを指定します。 有効な値は次のとおりです。

- **なし**: 疑わしいサンプルは Microsoft に送信されません。
- **安全**: 個人情報を含まない疑わしいサンプルのみが自動的に送信されます。 この値が既定値です。
- **すべて**: 疑わしいサンプルはすべて Microsoft に送信されます。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `automaticSampleSubmissionConsent` | 自動サンプル送信を有効にする |
| **データ型** | 文字列 | ドロップダウン |
| **指定可能な値** | `none``safe` (既定値) `all` | `Not configured``None``Safe` (既定値)`All` |

#### セキュリティ インテリジェンスの自動更新を有効または無効にする

セキュリティ インテリジェンスの更新プログラムを自動的にインストールするかどうかを指定します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `automaticDefinitionUpdateEnabled` | セキュリティ インテリジェンスの自動更新 |
| **データ型** | ブール値 | ドロップダウン |
| **指定可能な値** | `true` (既定値) `false` | `Not configured``Disabled``Enabled` (既定値) |

適用レベルに応じて、セキュリティ インテリジェンスの自動更新が異なる方法でインストールされます。 RTP モードでは、更新プログラムが定期的にインストールされます。 パッシブ モードまたはオンデマンド モードでは、すべてのスキャンの前に更新プログラムがインストールされます。

#### 高度なオプション機能を構成する

特定の高度なオプション機能を有効にするには、次の設定を使用します。

重要

これらの機能を有効にすると、デバイスのパフォーマンスに影響する可能性があります。 Microsoft サポートで特に推奨されない限り、既定値をお勧めします。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | features | *利用不可* |
| **データ型** | 辞書 (入れ子の設定) | *該当なし* |

ディクショナリの内容の説明については、 モジュールの読み込み機能、 感染ファイルの修復機能、および 補助センサーの構成に関するページを参照してください。

#### モジュールの読み込み機能

モジュール読み込みイベント (共有ライブラリ上のファイル開いているイベント) を監視するかどうかを指定します。

注:

この設定は、動作監視が有効になっている場合にのみ意味があります。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `moduleLoad` | *利用不可* |
| **データ型** | 文字列 | *該当なし* |
| **指定可能な値** | `disabled` (既定値) `enabled` | *該当なし* |

注:

Defender for Endpoint バージョン `101.68.80` 以降で使用できます。

##### 感染ファイルの修復機能

感染したファイルを開いたり読み込んだりする感染したプロセスを RTP モードで修復するかどうかを指定します。

注:

これらのプロセスは悪意がないため、脅威の一覧には表示されません。 THe プロセスは、脅威ファイルをメモリに読み込んだためにのみ終了されます。

| 説明 | JSON 値 | Defender Portal の値 |
| --- | --- | --- |
| **Key** | 感染ファイルを修復 | *利用不可* |
| **データ型** | 文字列 | *該当なし* |
| **指定可能な値** | 無効 (既定値)  有効 | *該当なし* |

注:

Defender for Endpoint バージョン `101.24122.0001` 以降で使用できます。

#### 補助センサーの設定を構成する

次の設定を使用して、特定の高度な補助センサー機能を構成します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `supplementarySensorConfigurations` | *利用不可* |
| **データ型** | 辞書 (入れ子の設定) | *該当なし* |

ディクショナリの内容の説明については、「 ファイル変更アクセス許可イベントの監視の構成」、 ファイル変更所有権イベントの監視の構成、 未加工ソケット イベントの監視の構成、 および疑わしいウイルス対策イベントの EDR への報告を参照してください。

##### ファイル変更アクセス許可イベントの監視を構成する

ファイル変更アクセス許可イベント (`chmod`) を監視するかどうかを指定します。

注:

この機能を有効にすると、Defender for Endpoint は、実行されたファイルのビットに対する変更を監視しますが、これらのイベントはスキャンしません。 詳細については、「 高度なスキャン機能 」セクションを参照してください。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enableFilePermissionEvents` | *利用不可* |
| **データ型** | 文字列 | *該当なし* |
| **指定可能な値** | `disabled` (既定値) `enabled` | *該当なし* |

注:

Defender for Endpoint バージョン `101.23062.0010` 以降で使用できます。

##### ファイル変更所有権イベントの監視を構成する

ファイル変更所有権イベント (`chown`) を監視するかどうかを指定します。

注:

この機能を有効にすると、Defender for Endpoint はファイルの所有権に対する変更を監視しますが、これらのイベントはスキャンしません。 詳細については、「 高度なスキャン機能」を参照してください。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enableFileOwnershipEvents` | *利用不可* |
| **データ型** | 文字列 | *該当なし* |
| **指定可能な値** | `disabled` (既定値) `enabled` | *該当なし* |

注:

Defender for Endpoint バージョン `101.23062.0010` 以降で使用できます。

##### 生ソケットイベントの監視を設定する

生ソケット/パケット・ソケットの作成またはソケット・オプションの設定に関係するネットワーク・ソケット・イベントをモニターするかどうかを指定します。

注:

- この機能は、動作監視が有効になっている場合にのみ適用されます。
- この機能が有効になっている場合、Defender for Endpoint はこれらのネットワーク ソケット イベントを監視しますが、これらのイベントはスキャンしません。 詳細については、「 高度なスキャン機能 」セクションを参照してください。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enableRawSocketEvent` | *利用不可* |
| **データ型** | 文字列 | *該当なし* |
| **指定可能な値** | `disabled` (既定値) `enabled` | *該当なし* |

注:

Defender for Endpoint バージョン `101.23062.0010` 以降で使用できます。|

##### ブート ローダー イベントの監視を構成する

ブート ローダー イベントを監視およびスキャンするかどうかを指定します。

注:

この設定は、動作監視が有効になっている場合にのみ意味があります。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enableBootLoaderCalls` | *利用不可* |
| **データ型** | 文字列 | *該当なし* |
| **指定可能な値** | `disabled` (既定値) `enabled` | *該当なし* |

注:

Defender for Endpoint バージョン `101.68.80` 以降で使用できます。

##### ptrace イベントの監視を構成する

ptrace イベントを監視およびスキャンするかどうかを指定します。

注:

この機能は、動作監視が有効になっている場合にのみ適用されます。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enableProcessCalls` | *利用不可* |
| **データ型** | 文字列 | *該当なし* |
| **指定可能な値** | `disabled` (既定値) `enabled` | *該当なし* |

注:

Defender for Endpoint バージョン `101.68.80` 以降で使用できます。

##### 擬似ファイルシステムのイベント監視を設定する

疑似イベントを監視およびスキャンするかどうかを指定します。

注:

この機能は、動作監視が有効になっている場合にのみ適用されます。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enablePseudofsCalls` | *利用不可* |
| **データ型** | 文字列 | *該当なし* |
| **指定可能な値** | `disabled` (既定値) `enabled` | *該当なし* |

注:

Defender for Endpoint バージョン `101.68.80` 以降で使用できます。

##### eBPF を使用してモジュール・ロード・イベントのモニターを構成する

モジュール読み込みイベントを eBPF によって監視し、スキャンするかどうかを指定します。

注:

この機能は、動作監視が有効になっている場合にのみ適用されます。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enableEbpfModuleLoadEvents` | *利用不可* |
| **データ型** | 文字列 | *該当なし* |
| **指定可能な値** | `disabled` (既定値) `enabled` | *該当なし* |

注:

Defender for Endpoint バージョン `101.68.80` 以降で使用できます。

##### eBPF を使用して特定のファイルシステムからのオープン イベントの監視を構成する

procfs からのオープン・イベントを eBPF によってモニターするかどうかを指定します。

注:

この機能は、動作監視が有効になっている場合にのみ適用されます。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enableOtherFsOpenEvents` | *利用不可* |
| **データ型** | 文字列 | *該当なし* |
| **指定可能な値** | `disabled` (既定値) `enabled` | *該当なし* |

注:

Defender for Endpoint バージョン `101.24072.0001` 以降で使用できます。

##### eBPF を使用してイベントのソース エンリッチメントを構成する

eBPF のソースでイベントをメタデータでエンリッチするかどうかを指定します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enableEbpfSourceEnrichment` | *利用不可* |
| **データ型** | 文字列 | *該当なし* |
| **指定可能な値** | `disabled` (既定値) `enabled` | *該当なし* |

注:

Defender for Endpoint バージョン `101.24072.0001` 以降で使用できます。

##### ウイルス対策エンジン キャッシュを有効にする

ウイルス対策エンジンによってスキャンされたイベントのメタデータをキャッシュするかどうかを指定します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enableAntivirusEngineCache` | *利用不可* |
| **データ型** | 文字列 | *該当なし* |
| **指定可能な値** | `disabled` (既定値) `enabled` | *該当なし* |

注:

Defender for Endpoint バージョン `101.24072.0001` 以降で使用できます。

##### 疑わしいウイルス対策イベントを EDR に報告する

ウイルス対策からの疑わしいイベントを EDR に報告するかどうかを指定します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `sendLowfiEvents` | *利用不可* |
| **データ型** | 文字列 | *該当なし* |
| **指定可能な値** | `disabled` (既定値) `enabled` | *該当なし* |

注:

Defender for Endpoint バージョン `101.23062.0010` 以降で使用できます。

#### ネットワーク保護の設定を構成する

注:

- 現在、この機能はプレビュー段階です。
- これらの設定は、Network Protection がオンになっている場合にのみ意味があります。 詳細については、「[Linuxのネットワーク保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-linux)」を参照してください。

次の設定を使用して、Network Protection によって検査されるトラフィックを制御する高度なネットワーク保護検査機能を構成します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `networkProtection` | ネットワーク保護 |
| **データ型** | 辞書 (入れ子の設定) | 折りたたまれたセクション |

ディクショナリの内容の説明については、「 強制レベル 」および 「ICMP 検査の構成」を参照してください。

##### 適用レベル

この設定を使用して、デバイスにネットワーク保護を適用する方法を制御します。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `enforcementLevel` | 適用レベル |
| **データ型** | 文字列 | ドロップダウン |
| **指定可能な値** | `disabled` (既定値) `audit``block` | `Not configured``disabled` (既定値)`audit``block` |

##### ICMP 検査を構成する

ICMP イベントを監視およびスキャンするかどうかを指定します。

注:

この機能は、動作監視が有効になっている場合にのみ適用されます。

| 説明 | JSON 値 | Microsoft Defender ポータルの値 |
| --- | --- | --- |
| **Key** | `disableIcmpInspection` | *利用不可* |
| **データ型** | ブール値 | *該当なし* |
| **指定可能な値** | `true` (既定値) `false` | *該当なし* |

注:

Defender for Endpoint バージョン `101.23062.0010` 以降で使用できます。

### 構成プロファイルにタグまたはグループ ID を追加する

最初に `mdatp health` コマンドを実行すると、タグとグループ ID の値は空白になります。 `mdatp_managed.json` ファイルにタグまたはグループ ID を追加するには、次の手順に従います。

Caution

ファイルを編集する前に、 `cloudService` ブロックの末尾にある右中かっこの後にコンマを追加し、例に示す 2 つの右中かっこを保持してください。 タグでサポートされているキー名は `GROUP`のみです。 JSON の書式設定が無効な場合、構成が中断されます。

1. パス `/etc/opt/microsoft/mdatp/managed/mdatp_managed.json`から構成プロファイルを開きます。
2. ファイルの下部にある `cloudService` ブロックで、次の例に示すように、 `cloudService` ブロックの閉じ中かっこの末尾に必要なタグまたはグループ ID を追加します。

    ```json
    },
    "cloudService": {
     "enabled": true,
     "diagnosticLevel": "optional",
     "automaticSampleSubmissionConsent": "safe",
     "automaticDefinitionUpdateEnabled": true,
     "proxy": "http://proxy.server:port/"
    },
    "edr": {
    "groupIds":"GroupIdExample",
    "tags": [
             {
             "key": "GROUP",
             "value": "Tag"
             }
           ]
       }
    }
    ```

    注:

    - `cloudService` ブロックの末尾の中かっこの後にコンマを追加します。
    - 例に示すように、 `tags` または `groupIds` ブロックを追加した後、2 つの閉じる中かっこがあることを確認します。
    - 現在、サポートされているタグのキー名は `GROUP`のみです。

### 構成プロファイルの検証

構成プロファイルをデプロイする前に、マネージド JSON ファイルが正しく書式設定されていることを確認し、エンドポイントのDefenderが想定どおりに設定を適用することを確認します。

#### マネージド JSON ファイルを検証する

構成プロファイルは、有効な JSON 形式のファイルである必要があります。 プロファイルをデプロイする前に、JSON 構文が正しいこと、およびエラーなしでファイルを解析できることを確認します。 この検証には、多くのツールを使用できます。 たとえば、次のコマンドでは、Python `json.tool` モジュールを使用して、有効な JSON 構文のファイルを確認し、その内容を検査用にプリプリントします。 デバイスに `python` がインストールされている場合は、次のコマンドを実行します。

```bash
python -m json.tool mdatp_managed.json
```

ファイルの形式が正しい場合、コマンドは終了コード `0`を返します。 それ以外の場合はエラーが表示され、コマンドは終了コード `1`を返します。

### mdatp\_managed.json ファイルが期待どおりに動作していることを確認する

`/etc/opt/microsoft/mdatp/managed/mdatp_managed.json`が正常に動作していることを確認するには、次の設定の横に`[managed]`が表示されます。

- `cloud_enabled`
- `cloud_automatic_sample_submission_consent`
- `passive_mode_enabled`
- `real_time_protection_enabled`
- `automatic_definition_update_enabled`

ヒント

`mdatp_managed.json`のほとんどの構成では、mdatp デーモンを再起動する必要はありません。 次の構成では、デーモンの再起動を有効にする必要があります。

- `cloud-diagnostic`
- `log-rotation-parameters`

### 構成プロファイルの展開

organizationの構成プロファイルを作成したら、現在の管理ツールを使用して展開できます。 Linuxの Defender for Endpoint は、`/etc/opt/microsoft/mdatp/managed/mdatp_managed.json`からマネージド構成を読み取ります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-privacy"} -->
## Linux 用 Microsoft Defender for Endpoint のプライバシー - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-privacy
- Service: defender-endpoint / linux
- Article date: 2024-10-11
- Summary: プライバシー制御、プライバシーに影響を与えるポリシー設定を構成する方法、およびLinuxのMicrosoft Defender for Endpointで収集される診断データに関する情報。

Microsoft は、Linuxで Defender for Endpoint を使用している場合にデータを収集および使用する方法について選択するために必要な情報と制御を提供するよう努めます。

この記事では、製品内で使用できるプライバシーコントロール、ポリシー設定を使用してこれらのコントロールを管理する方法、収集されるデータ イベントの詳細について説明します。

### LinuxでのMicrosoft Defender for Endpointのプライバシー制御の概要

このセクションでは、Linuxで Defender for Endpoint によって収集されるさまざまな種類のデータのプライバシー制御について説明します。

#### 診断ログ

診断データは、Defender for Endpoint を安全かつ最新の状態に保ち、問題を検出、診断、修正し、製品を改善するために使用されます。

診断データには、必須のものとオプションのものがあります。 組織のポリシー設定などのプライバシー制御を使用して、必要な診断データまたはオプションの診断データを送信するかどうかを選択できます。

Defender for Endpoint クライアント ソフトウェアの診断データには、次の 2 つのレベルから選択できます。

- **必須**: Defender for Endpoint をセキュリティで保護し、最新の状態に保ち、インストールされているデバイスで期待どおりに実行するために必要な最小データ。
- **省略可能**: Microsoft が製品の改善に役立ち、問題の検出、診断、修復に役立つ強化された情報を提供するその他のデータ。

既定では、必要な診断データのみが Microsoft に送信されます。

#### クラウドで提供される保護データ

クラウド提供の保護は、クラウド内の最新の保護データにアクセスして、保護を強化し、より迅速に提供するために使用されます。

クラウド配信の保護サービスを有効にすることはオプションですが、エンドポイントやネットワーク全体でマルウェアに対する重要な保護を提供するため、強くお勧めします。

#### サンプル データ

サンプル データは、分析できるように Microsoft の不審なサンプルを送信することで、製品の保護機能を向上させるために使用されます。 自動サンプル送信の有効化は省略可能です。

サンプルの送信を制御するには、次の 3 つのレベルがあります。

- **なし**: 疑わしいサンプルは Microsoft に送信されません。
- **安全**: 個人を特定できる情報 (PII) が含まれていない疑わしいサンプルのみが自動的に送信されます。 これは既定の値です。
- **すべて**: すべての疑わしいサンプルが Microsoft に送信されます。

### ポリシーの設定でプライバシー コントロールを管理します

IT 管理者の場合は、これらのコントロールをエンタープライズ レベルで構成できます。

前のセクションで説明したさまざまな種類のデータのプライバシー制御については、「[Linuxで Defender for Endpoint の基本設定を設定](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)する」で詳しく説明します。

新しいポリシー設定と同様に、制限された制御された環境で慎重にテストし、構成した設定が目的の効果を得られるようにしてから、organizationでポリシー設定をより広く実装する必要があります。

### 診断データ イベント

このセクションでは、必要な診断データと見なされる内容と、オプションの診断データと見なされる内容と、収集されるイベントとフィールドの説明について説明します。

#### すべてのイベントに共通するデータ フィールド

カテゴリやデータ サブタイプに関係なく、すべてのイベントに共通するイベントに関する情報があります。

次のフィールドは、すべてのイベントに共通と見なされます。

| フィールド | 説明 |
| --- | --- |
| プラットフォーム | アプリが実行されているプラットフォームの広範な分類。 問題が発生している可能性のあるプラットフォームを Microsoft が特定して、問題を正しく優先順位付けできるようにします。 |
| machine\_guid | デバイスに関連付けられている一意の識別子。 Microsoft は、問題が一連のインストールに影響を与えているかどうか、および影響を受けるユーザーの数を特定できます。 |
| sense\_guid | デバイスに関連付けられている一意の識別子。 Microsoft は、問題が一連のインストールに影響を与えているかどうか、および影響を受けるユーザーの数を特定できます。 |
| org\_id | デバイスが属するエンタープライズに関連付けられている一意の識別子。 Microsoft は、問題が一連の企業に影響を与えているかどうか、および影響を受ける企業の数を特定できます。 |
| ホスト名 | ローカル デバイス名 (DNS サフィックスなし)。 Microsoft は、問題が一連のインストールに影響を与えているかどうか、および影響を受けるユーザーの数を特定できます。 |
| product\_guid | 製品の一意識別子。 Microsoft が製品のさまざまなフレーバーに影響を与える問題を区別できるようにします。 |
| app\_version | Linux アプリケーション上の Defender for Endpoint のバージョン。 Microsoft は、問題が表示されている製品のバージョンを特定して、正しく優先順位を付けることができます。 |
| sig\_version | セキュリティ インテリジェンス データベースのバージョン。 Microsoft が問題を示しているセキュリティ インテリジェンスのバージョンを特定して、正しく優先順位を付けることができます。 |
| supported\_compressions | アプリケーションでサポートされている圧縮アルゴリズムの一覧 (例: `['gzip']`)。 アプリケーションと通信するときに使用できる圧縮の種類を Microsoft が理解できるようにします。 |
| release\_ring | デバイスが関連付けられているリング (Insider Fast、Insider Slow、Production など)。 問題が発生している可能性のあるリリース リングを Microsoft が特定して、問題を正しく優先できるようにします。 |

#### 必須診断データ

**必要な診断データ** は、Defender for Endpoint をセキュリティで保護し、最新の状態に保ち、インストールされているデバイスで期待どおりに実行するために必要な最小限のデータです。

必要な診断データは、デバイスまたはソフトウェアの構成に関連する可能性があるMicrosoft Defender for Endpointに関する問題を特定するのに役立ちます。 たとえば、特定のオペレーティング システムバージョンで Defender for Endpoint 機能が頻繁にクラッシュするかどうか、新しく導入された機能、または特定の Defender for Endpoint 機能が無効になっているかどうかを判断するのに役立ちます。 必要な診断データは、Microsoft がこれらの問題をより迅速に検出、診断、修正し、ユーザーまたは組織への影響を軽減するのに役立ちます。

##### ソフトウェアのセットアップと在庫データ イベント

**インストール/アンインストールMicrosoft Defender for Endpoint**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| correlation\_id | インストールに関連付けられている一意の識別子。 |
| バージョン | パッケージのバージョン。 |
| severity | メッセージの重大度 (Informational など)。 |
| コード | 操作を記述するコード。 |
| SMS 送信 | 製品のインストールに関連する追加情報。 |

**Microsoft Defender for Endpoint構成**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| antivirus\_engine.enable\_real\_time\_protection | デバイスでリアルタイム保護が有効かどうか。 |
| antivirus\_engine.passive\_mode | デバイスでパッシブ モードが有効かどうか。 |
| cloud\_service.enabled | クラウド配信保護がデバイスで有効かどうか。 |
| cloud\_service.timeout | アプリケーションが Defender for Endpoint クラウドと通信するとタイムアウトします。 |
| cloud\_service.heartbeat\_interval | 製品によってクラウドに送信される連続するハートビート間の間隔。 |
| cloud\_service.service\_uri | クラウドとの通信に使用される URI。 |
| cloud\_service.diagnostic\_level | デバイスの診断レベル (必須、省略可能)。 |
| cloud\_service.automatic\_sample\_submission | デバイスの自動サンプル送信レベル (なし、安全、すべて)。 |
| cloud\_service.automatic\_definition\_update\_enabled | 定義の自動更新が有効になっているかどうか。 |
| edr.early\_preview | デバイスで EDR 早期プレビュー機能を実行するかどうか。 |
| edr.group\_id | 検出と応答コンポーネントによって使用されるグループ識別子。 |
| edr.tags | ユーザー定義タグ。 |
| 機能。[省略可能な機能名] | プレビュー機能の一覧と、有効かどうか。 |

##### 製品とサービスの利用状況データ イベント

**セキュリティ インテリジェンスの更新レポート**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| from\_version | 元のセキュリティ インテリジェンス バージョン。 |
| to\_version | 新しいセキュリティ インテリジェンス バージョン。 |
| 状態 | 成功または失敗を示す更新プログラムの状態。 |
| using\_proxy | 更新がプロキシ経由で行われたかどうか。 |
| エラー | 更新に失敗した場合のエラー コード。 |
| 理由 | 更新に失敗した場合のエラー メッセージ。 |

##### 必要な診断データの製品とサービスのパフォーマンス データ イベント

**カーネル拡張機能の統計**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| バージョン | Linuxの Defender for Endpoint のバージョン。 |
| instance\_id | カーネル拡張機能の起動時に生成される一意の識別子。 |
| trace\_level | カーネル拡張機能のトレース レベル。 |
| サブシステム | リアルタイム保護に使用される基になるサブシステム。 |
| ipc.connects | カーネル拡張機能によって受信された接続要求の数。 |
| ipc.rejects | カーネル拡張機能によって拒否された接続要求の数。 |
| ipc.connected | カーネル拡張機能へのアクティブな接続があるかどうか。 |

##### サポート データ

**診断ログ**:

診断ログは、フィードバック送信機能の一部としてユーザーの同意を得た場合にのみ収集されます。 次のファイルは、サポート ログの一部として収集されます。

- */var/log/microsoft/mdatp* のすべてのファイル
- */etc/opt/microsoft/mdatp* の下にある、Defender for Endpoint によって作成および使用されるファイルのサブセットLinux
- /var/log/microsoft/mdatp/\*.logの下の製品のインストールとアンインストールのログ

#### オプションの診断データ

**オプションの診断データ** は、Microsoft が製品を改善するのに役立つ追加データであり、問題の検出、診断、修正に役立つ強化された情報を提供します。

オプションの診断データを送信するよう選択した場合は、必須の診断データも含まれています。

オプションの診断データの例としては、Microsoft が製品構成に関して収集したデータ (デバイスに設定されている除外の数など) や製品のパフォーマンス (製品のコンポーネントのパフォーマンスに関する集計メジャー) などがあります。

##### オプションの診断データのソフトウェアセットアップとインベントリ データ イベント

**Microsoft Defender for Endpoint構成**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| connection\_retry\_timeout | クラウドとの通信時の接続再試行タイムアウト。 |
| file\_hash\_cache\_maximum | 製品キャッシュのサイズ。 |
| crash\_upload\_daily\_limit | 毎日アップロードされるクラッシュ ログの制限。 |
| antivirus\_engine.exclusions[].is\_directory | スキャンからの除外がディレクトリであるかどうか。 |
| antivirus\_engine.exclusions[].path | スキャンから除外されたパス。 |
| antivirus\_engine.exclusions[].extension | スキャンから除外された拡張機能。 |
| antivirus\_engine.exclusions[].name | スキャンから除外されたファイルの名前。 |
| antivirus\_engine.scan\_cache\_maximum | 製品キャッシュのサイズ。 |
| antivirus\_engine.maximum\_scan\_threads | スキャンに使用されるスレッドの最大数。 |
| antivirus\_engine.threat\_restoration\_exclusion\_time | 検疫から復元されたファイルを再度検出する前にタイムアウトします。 |
| antivirus\_engine.threat\_type\_settings | 製品によって異なる脅威の種類がどのように処理されるかの構成。 |
| filesystem\_scanner.full\_scan\_directory | フル スキャン ディレクトリ。 |
| filesystem\_scanner.quick\_scan\_directories | クイック スキャンで使用されるディレクトリの一覧。 |
| edr.latency\_mode | 検出と応答コンポーネントで使用される待機時間モード。 |
| edr.proxy\_address | 検出と応答コンポーネントによって使用されるプロキシ アドレス。 |

**Microsoft Auto-Update の構成**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| how\_to\_check | 製品更新プログラムのチェック方法を決定します (自動や手動など)。 |
| channel\_name | デバイスに関連付けられているチャネルを更新します。 |
| manifest\_server | 更新プログラムのダウンロードに使用されるサーバー。 |
| update\_cache | 更新プログラムの格納に使用されるキャッシュの場所。 |

#### 製品とサービスの使用

##### 診断ログのアップロード開始レポート

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| sha256 | サポート ログの SHA256 識別子。 |
| size | サポート ログのサイズ。 |
| original\_path | サポート ログへのパス (常に */var/opt/microsoft/mdatp/wdavdiag/*の下)。 |
| format | サポート ログの形式。 |

##### 診断ログのアップロード完了レポート

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| request\_id | サポート ログアップロード要求の関連付け ID。 |
| sha256 | サポート ログの SHA256 識別子。 |
| blob\_sas\_uri | アプリケーションがサポート ログをアップロードするために使用する URI。 |

##### 製品サービスと使用状況に関する製品とサービスのパフォーマンス データ イベント

**予期しないアプリケーションの終了 (クラッシュ)**:

原因不明のアプリケーションの終了とその発生時のアプリケーションの状態。

**カーネル拡張機能の統計**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| pkt\_ack\_timeout | 次のプロパティは、カーネル拡張機能の起動後に発生したイベントの数を表す、集計された数値です。 |
| pkt\_ack\_conn\_timeout |  |
| ipc.ack\_pkts |  |
| ipc.nack\_pkts |  |
| ipc.send.ack\_no\_conn |  |
| ipc.send.nack\_no\_conn |  |
| ipc.send.ack\_no\_qsq |  |
| ipc.send.nack\_no\_qsq |  |
| ipc.ack.no\_space |  |
| ipc.ack.timeout |  |
| ipc.ack.ackd\_fast |  |
| ipc.ack.ackd |  |
| ipc.recv.bad\_pkt\_len |  |
| ipc.recv.bad\_reply\_len |  |
| ipc.recv.no\_waiter |  |
| ipc.recv.copy\_failed |  |
| ipc.kauth.vnode.mask |  |
| ipc.kauth.vnode.read |  |
| ipc.kauth.vnode.write |  |
| ipc.kauth.vnode.exec |  |
| ipc.kauth.vnode.del |  |
| ipc.kauth.vnode.read\_attr |  |
| ipc.kauth.vnode.write\_attr |  |
| ipc.kauth.vnode.read\_ex\_attr |  |
| ipc.kauth.vnode.write\_ex\_attr |  |
| ipc.kauth.vnode.read\_sec |  |
| ipc.kauth.vnode.write\_sec |  |
| ipc.kauth.vnode.take\_own |  |
| ipc.kauth.vnode.link |  |
| ipc.kauth.vnode.create |  |
| ipc.kauth.vnode.move |  |
| ipc.kauth.vnode.mount |  |
| ipc.kauth.vnode.denied |  |
| ipc.kauth.vnode.ackd\_before\_deadline |  |
| ipc.kauth.vnode.missed\_deadline |  |
| ipc.kauth.file\_op.mask |  |
| ipc.kauth\_file\_op.open |  |
| ipc.kauth.file\_op.close |  |
| ipc.kauth.file\_op.close\_modified |  |
| ipc.kauth.file\_op.move |  |
| ipc.kauth.file\_op.link |  |
| ipc.kauth.file\_op.exec |  |
| ipc.kauth.file\_op.remove |  |
| ipc.kauth.file\_op.unmount |  |
| ipc.kauth.file\_op.fork |  |
| ipc.kauth.file\_op.create |  |

### リソース

- [Microsoft におけるプライバシー](https://privacy.microsoft.com/)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-pua"} -->
## LinuxでMicrosoft Defender for Endpointを使用して望ましくない可能性のあるアプリケーションを検出してブロックする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-pua
- Service: defender-endpoint / linux
- Article date: 2024-10-11
- Summary: LinuxのMicrosoft Defender for Endpointを使用して、望ましくない可能性のあるアプリケーション (PUA) を検出してブロックします。

Linux上の Defender for Endpoint の望ましくない可能性のあるアプリケーション (PUA) 保護機能は、ネットワーク内のエンドポイント上の PUA ファイルを検出してブロックできます。

これらのアプリケーションは、ウイルス、マルウェア、またはその他の種類の脅威とは見なされませんが、パフォーマンスや使用に悪影響を与えるエンドポイントでアクションを実行する可能性があります。 PUA は、評判が低いと見なされるアプリケーションを参照することもできます。

これらのアプリケーションは、ネットワークがマルウェアに感染するリスクを高め、マルウェア感染の識別が困難になり、アプリケーションをクリーンアップする IT リソースを無駄にすることができます。

### メカニズム

Linuxの Defender for Endpoint では、PUA ファイルを検出して報告できます。 ブロッキング モードで構成すると、PUA ファイルは検疫に移動されます。

エンドポイントで PUA が検出されると、Linuxの Defender for Endpoint は脅威履歴に感染の記録を保持します。 履歴は、Microsoft Defender ポータルまたは`mdatp` コマンド ライン ツールを使用して視覚化できます。 脅威名には"Application"という単語が含まれます。

### PUA 保護を構成する

Linuxの Defender for Endpoint の PUA 保護は、次のいずれかの方法で構成できます。

- **オフ**: PUA 保護が無効になっています。
- **監査**: PUA ファイルは製品ログに報告されますが、Defender ポータルでは報告されません。 感染の記録は脅威履歴に保存されておらず、製品によって何も行われません。
- **ブロック**: PUA ファイルは、製品ログとDefender ポータルで報告されます。 感染の記録は脅威履歴に保存され、製品によってアクションが実行されます。

警告

既定では、PUA 保護は **監査** モードで構成されます。

PUA ファイルの処理方法は、コマンド ラインまたは管理コンソールから構成できます。

#### コマンド ライン ツールを使用して PUA 保護を構成します。

ターミナルで、次のコマンドを実行して PUA 保護を構成します。

```bash
mdatp threat policy set --type potentially_unwanted_application --action [off|audit|block]
```

#### PUA 保護を構成するには、管理コンソールを使用します。

企業では、他の製品設定の構成方法と同様に、Puppet や Ansible などの管理コンソールから PUA 保護を構成できます。 詳細については、「[Linuxで Defender for Endpoint の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences#threat-type-settings)」の[「脅威の種類の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-resources"} -->
## Linux リソースのMicrosoft Defender for Endpoint - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-resources
- Service: defender-endpoint / linux
- Article date: 2026-04-16
- Summary: アンインストール方法、診断ログの収集方法、CLI コマンド、製品に関する既知の問題など、LinuxでのMicrosoft Defender for Endpointのリソースについて説明します。

この記事では、問題を解決したり、LinuxでMicrosoft Defender for Endpointを構成したりするためのリソースについて説明します。 この記事では、診断情報を収集し、インストールの問題をログに記録し、コマンド ラインを使用してLinuxに Defender for Endpoint を構成する方法について説明します。 この記事では、Linuxで Defender for Endpoint をアンインストールする方法についても説明します。

### 診断情報を収集する

ヒント

ライブ応答で [Defender for Endpoint クライアント アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-linux)を実行するか、デバイス上でローカルに実行して、Linuxの Defender for Endpoint から診断情報を収集します。

問題を再現できる場合は、まずログ レベルを上げ、しばらくシステムを実行してから、ログ レベルを既定に復元します。

1. ログ 記録レベルを上げる:

    ```bash
    mdatp log level set --level debug
    ```

    ```console
    Log level configured successfully
    ```
2. 問題を再現します。
3. 次のコマンドを実行して、Defender for Endpoint のログをバックアップします。 ファイルは、.zip アーカイブ内に格納されます。

    ```bash
    sudo mdatp diagnostic create
    ```

    このコマンドは、操作が成功した後もバックアップへのファイル パスを出力します。

    ```console
    Diagnostic file created: <path to file>
    ```
4. ログ レベルの復元:

    ```bash
    mdatp log level set --level info
    ```

    ```console
    Log level configured successfully
    ```

### インストールの問題をログする

インストール中にエラーが発生した場合、インストーラーは一般的なエラーのみを報告します。

詳細なログは、 `/var/log/microsoft/mdatp/install.log`に保存されます。 インストール中に問題が発生した場合は、このファイルを送信して原因の診断に役立ててください。

### コマンド ラインから構成する

製品設定の制御やオンデマンド スキャンのトリガーなどの重要なタスクは、コマンド ラインから実行できます。

#### グローバル オプション

既定では、コマンド ライン ツールは人間が判読できる形式で結果を出力します。 さらに、このツールでは、結果を JSON として出力することもサポートされています。これは自動化シナリオに役立ちます。 出力を JSON に変更するには、次のいずれかのコマンドに `--output json` を渡します。

#### サポート対象コマンド

次の表に、最も一般的なシナリオの一部のコマンドを示します。 ターミナルから `mdatp help` を実行して、サポートされているコマンドの完全な一覧を表示します。

| グループ | シナリオ | command |
| --- | --- | --- |
| 構成 | リアルタイム保護のオン/オフを切り替える | `mdatp config real-time-protection --value [enabled\|disabled]` |
| 構成 | 動作監視のオン/オフを切り替える | `mdatp config behavior-monitoring --value [enabled\|disabled]` |
| 構成 | クラウド保護のオン/オフを切り替える | `mdatp config cloud --value [enabled\|disabled]` |
| 構成 | 製品診断のオン/オフを切り替える | `mdatp config cloud-diagnostic --value [enabled\|disabled]` |
| 構成 | 自動サンプル送信のオン/オフを切り替える | `mdatp config cloud-automatic-sample-submission --value [enabled\|disabled]` |
| 構成 | ウイルス対策パッシブ モードのオン/オフを切り替える | `mdatp config passive-mode --value [enabled\|disabled]` |
| 構成 | ファイル拡張子のウイルス対策除外を追加/削除する | `mdatp exclusion extension [add\|remove] --name [extension]` |
| 構成 | ファイルのウイルス対策除外を追加/削除する | `mdatp exclusion file [add\|remove] --path [path-to-file]` |
| 構成 | ディレクトリのウイルス対策の除外を追加/削除する | `mdatp exclusion folder [add\|remove] --path [path-to-directory]` |
| 構成 | プロセスのウイルス対策除外を追加/削除する | `mdatp exclusion process [add\|remove] --path [path-to-process]`<br>`mdatp exclusion process [add\|remove] --name [process-name]` |
| 構成 | ファイルのグローバル除外を追加または削除する | `mdatp exclusion file [add\|remove] --path [path-to-file] --scope global` |
| 構成 | ディレクトリのグローバル除外を追加または削除する | `mdatp exclusion folder [add\|remove] --path [path-to-directory] --scope global` |
| 構成 | プロセスのグローバル除外を追加または削除する | `mdatp exclusion process [add\|remove] --path [path-to-process] --scope global` |
| 構成 | すべてのウイルス対策の除外を一覧表示する | `mdatp exclusion list` |
| 構成 | 許可リストに脅威名を追加する | `mdatp threat allowed add --name [threat-name]` |
| 構成 | 許可されたリストから脅威名を削除する | `mdatp threat allowed remove --name [threat-name]` |
| 構成 | 許可されているすべての脅威名を一覧表示する | `mdatp threat allowed list` |
| 構成 | PUA 保護を有効にする | `mdatp threat policy set --type potentially_unwanted_application --action block` |
| 構成 | PUA 保護をオフにする | `mdatp threat policy set --type potentially_unwanted_application --action off` |
| 構成 | PUA 保護の監査モードを有効にする | `mdatp threat policy set --type potentially_unwanted_application --action audit` |
| 構成 | オンデマンド スキャンの並列処理の程度を構成する | `mdatp config maximum-on-demand-scan-threads --value [numerical-value-between-1-and-64]` |
| 構成 | セキュリティ インテリジェンスの更新後にスキャンをオンまたはオフにする | `mdatp config scan-after-definition-update --value [enabled/disabled]` |
| 構成 | アーカイブ スキャンのオン/オフを切り替える (オンデマンド スキャンのみ) | `mdatp config scan-archives --value [enabled/disabled]` |
| 構成 | ファイル ハッシュ計算のオン/オフを切り替える | `mdatp config enable-file-hash-computation --value [enabled/disabled]` |
| 診断 | ログ レベルを変更する | `mdatp log level set --level verbose [error|warning|info|verbose]` |
| 診断 | 診断ログを生成する | `mdatp diagnostic create --path [directory]` |
| 診断 | 保持される製品ログのサイズ制限 | `mdatp config  log-rotation-parameters [max-current-size/max-rotated-size] --size [value in MB]` |
| 正常性 | 製品の正常性を確認する | `mdatp health` |
| 保護 | パスをスキャンする | `mdatp scan custom --path [path] [--ignore-exclusions]` |
| 保護 | クイック スキャンを実行する | `mdatp scan quick` |
| 保護 | フル スキャンを実行する | `mdatp scan full` |
| 保護 | 進行中のオンデマンド スキャンを取り消す | `mdatp scan cancel` |
| 保護 | セキュリティ インテリジェンスの更新プログラムを要求する | `mdatp definitions update` |
| 保護 | セキュリティ インテリジェンスを元の既定のセットにロールバックする | `mdatp definitions restore` |
| 保護の履歴 | 完全な保護履歴を印刷する | `mdatp threat list` |
| 保護の履歴 | 脅威の詳細を取得する | `mdatp threat get --id [threat-id]` |
| 検疫管理 | 検疫されたすべてのファイルを一覧表示する | `mdatp threat quarantine list` |
| 検疫管理 | 検疫からすべてのファイルを削除する | `mdatp threat quarantine remove-all` |
| 検疫管理 | 脅威として検出されたファイルを検疫に追加する | `mdatp threat quarantine add --id [threat-id]` |
| 検疫管理 | 脅威として検出されたファイルを検疫から削除する | `mdatp threat quarantine remove --id [threat-id]` |
| 検疫管理 | 検疫からファイルを復元します。 `101.23092.0012`より前のバージョンの Defender for Endpoint で使用できます。 | `mdatp threat quarantine restore --id [threat-id] --path [destination-folder]` |
| 検疫管理 | 脅威 ID を使用して検疫からファイルを復元します。 Defender for Endpoint バージョン `101.23092.0012` 以降で使用できます。 | `mdatp threat quarantine restore threat-id --id [threat-id] --destination-path [destination-folder]` |
| 検疫管理 | 脅威の元のパスを使用して検疫からファイルを復元します。 Defender for Endpoint バージョン `101.23092.0012` 以降で使用できます。 | `mdatp threat quarantine restore threat-path --path [threat-original-path] --destination-path [destination-folder]` |
| エンドポイントの検出と対応 | 早期プレビューを設定する | `mdatp edr early-preview [enabled\|disabled]` |
| エンドポイントの検出と対応 | group-id を設定する | `mdatp edr group-ids --group-id [group-id]` |
| エンドポイントの検出と対応 | タグの設定/削除(サポートされている `GROUP` のみ) | `mdatp edr tag set --name GROUP --value [tag]` |

### Defender for Endpoint Linuxの検疫ディレクトリ

MDATP によって検疫されたファイルの既定のディレクトリは `/var/opt/microsoft/mdatp/quarantine`。 最適な結果を得るには、検疫ディレクトリ内でファイルを直接移動または変更するのではなく、コマンド `MDATP threat quarantine` を使用して検疫されたファイルを管理します。 直接ファイル操作は推奨されません。安全でサポートされている検疫管理には、常に CLI を使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-static-proxy-configuration"} -->
## Linux でMicrosoft Defender for Endpointの静的プロキシ検出を構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-static-proxy-configuration
- Service: defender-endpoint / linux
- Article date: 2026-07-02
- Summary: インストール時およびデプロイ後にHTTPS_PROXY環境変数を使用して、linux 上のMicrosoft Defender for Endpointの静的プロキシ検出を構成します。

Microsoft Defender for Endpoint`HTTPS_PROXY`環境変数を使用してプロキシ サーバーを検出できます。 `HTTPS_PROXY`環境変数は、インストール時と製品のインストール後の**両方**で構成する必要があります。

### インストール時に静的プロキシ検出を構成する

インストール時に、`HTTPS_PROXY`環境変数を、エンドポイント パッケージのDefenderをインストールする Linux パッケージ マネージャー (APT、YUM、Zypper など) に渡す必要があります。 パッケージ マネージャーは、指定されたプロキシを介してパッケージをダウンロードできるように、この変数を読み取ります。 変数は、次のいずれかの方法で構成できます。

- `HTTPS_PROXY`変数は、次の行で`/etc/environment`で定義されます。 これにより、パッケージ マネージャーを含むすべてのプロセスが、指定したプロキシ サーバー経由でトラフィックをルーティングできるように、プロキシがグローバルに設定されます。

    ```bash
    HTTPS_PROXY="http://proxy.server:port/"
    ```
- `HTTPS_PROXY`変数は、パッケージ マネージャーのグローバル構成で定義されます。 この設定は、インストール時に指定された HTTPS プロキシを介してパッケージのダウンロードをルーティングします。 たとえば、Ubuntu 18.04 では、次の行を `/etc/apt/apt.conf.d/proxy.conf`に追加できます。

    ```bash
    Acquire::https::Proxy "http://proxy.server:port/";
    ```

注意

`HTTPS_PROXY`またはパッケージ・マネージャーのグローバル構成で`/etc/environment`を定義すると、システム上の他のアプリケーションのプロキシを定義できます。 プロキシ設定をグローバルにする場合にのみ、これらの方法を慎重に使用してください。
- `HTTPS_PROXY`変数は、インストールまたはアンインストール のコマンドの前に付加されます。 この方法では、他のアプリケーションに影響を与えずに、その 1 つのコマンド呼び出しに対してのみプロキシ設定が適用されます。 たとえば、APT パッケージ マネージャーを使用する場合、Microsoft Defender for Endpoint をインストールするときは、次のように変数を先頭に付けます。

    ```bash
    HTTPS_PROXY="http://proxy.server:port/" apt install mdatp
    ```

    注:

    環境変数定義と apt の間に sudo を追加しないでください。それ以外の場合、変数は伝達されません。

`HTTPS_PROXY`環境変数は、アンインストール時に同様に定義できます。

プロキシが必要であっても構成されていない場合、インストールとアンインストールは必ずしも失敗しません。 ただし、テレメトリは送信されません。また、ネットワークのタイムアウトにより、操作に時間がかかる可能性があります。

### インストール後に静的プロキシ検出を構成する

インストール後、静的プロキシを使用して Defender for Endpoint を構成します。 静的プロキシを使用してエンドポイントのDefenderを構成するには、次の 2 つの方法があります。

#### 方法 1: mdatp コマンド ライン ツールを使用して静的プロキシ検出を構成する

エンドポイントで次のコマンドを実行して、`mdatp` CLI を使用してエンドポイント ランタイム プロキシのDefenderを設定し、指定したプロキシ サーバー経由で継続的なクラウド接続を有効にします。

```bash
mdatp config proxy set --value http://address:port
```

#### 方法 2: マネージド構成を使用して静的プロキシ検出を構成する

`/etc/opt/microsoft/mdatp/managed/mdatp_managed.json`のマネージド構成でプロキシを設定します。 このアプローチは、管理ツールが構成ファイルを配布する、一元的に管理されたデプロイに適しています。 次の例は、クラウド サービス プロキシを設定するための JSON スキーマを示しています。

```json
{
  "cloudService":{
    "proxy": "http://proxy.server:port/"
  }
}
```

選択した管理ツールを使用して、マネージド構成を `/etc/opt/microsoft/mdatp/managed/mdatp_managed.json`にデプロイできます。 マネージド構成ファイルの形式とデプロイの詳細については、[Linux でのMicrosoft Defender for Endpointの設定に関するページ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-support-connectivity"} -->
## LinuxでのMicrosoft Defender for Endpointに関するクラウド接続の問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-connectivity
- Service: defender-endpoint / linux
- Article date: 2026-04-27
- Summary: LinuxでのMicrosoft Defender for Endpointに関するクラウド接続の問題のトラブルシューティング方法について説明します。

### 接続テストを実行する

LinuxのMicrosoft Defender for Endpointが現在のネットワーク設定を使用してクラウドと通信できるかどうかをテストするには、コマンド ラインから接続テストを実行します。

```bash
mdatp connectivity test
```

予期される出力:

```console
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

接続テストに失敗した場合は、デバイスにインターネット アクセスがあるかどうかをチェックします。 プロキシまたはファイアウォールがネットワーク接続をブロックするかどうかを確認するチェックもあります。 詳細については、「 [デバイスが Defender for Endpoint クラウド サービスに接続できることを確認する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites#verify-if-devices-can-connect-to-defender-for-endpoint-cloud-services)参照してください。

接続が SSL または HTTPS 検査の下にあるかどうかを確認します。 その場合は、許可リストにMicrosoft Defender for Endpointを追加します。

curl エラー 35 または 60 のエラーは、通常、TLS/SSL 検査による証明書のピン留め拒否を示します。 診断手順と解決策については、「 TLS/SSL 検査」を参照してください。

### TLS/SSL 検査

LinuxでのMicrosoft Defender for Endpointは、TLS/SSL 検査をサポートしていません。

| 症状またはエラー | それが示す内容 | 必要なアクション |
| --- | --- | --- |
| `curl error 60` | 証明書の検証エラー。 | TLS/SSL 検査がアクティブです。 バイパスを構成します。 |
| `CERTIFICATE_VERIFY_FAILED` | 証明書チェーンが置き換えられました。 | TLS/SSL 検査がアクティブです。 バイパスを構成します。 |
| `HTTP 502 Bad Gateway` | プロキシまたはファイアウォールによって TLS セッションが中断されました。 | TLS/SSL 検査がアクティブです。 バイパスを構成します。 |

TLS/SSL 検査が有効かどうかを確認するには、次のコマンドを実行します。

```bash
curl -v https://winatp-gw-weu.microsoft.com 2>&1 | grep "issuer"
curl -v https://packages.microsoft.com 2>&1 | grep "issuer"
```

出力で証明書発行者を確認します。 発行者は、プロキシ証明機関 (CA) ではなく Microsoft である必要があります。 organizationのプロキシまたはファイアウォール証明機関 (CA) が反映されている場合、TLS/SSL 検査はアクティブであり、Microsoft Defender for Endpoint接続が中断されます。

プロキシまたはファイアウォールで TLS/SSL 検査からすべてのMicrosoft Defender for Endpointサービス ドメインを除外してください。 変更を適用した後、次のコマンドを実行します。

```bash
sudo systemctl restart mdatp
mdatp connectivity test
```

### プロキシを使用しない環境、または透過的なプロキシを使用する環境のトラブルシューティング手順

プロキシがない環境または透過的なプロキシを使用して接続がブロックされていないことをテストするには、ターミナルで次のコマンドを実行します。

```bash
curl -w ' %{url_effective}\n' 'https://x.cp.wd.microsoft.com/api/report' 'https://cdn.x.cp.wd.microsoft.com/ping'
```

このコマンドの出力は次のようになります。

```console
OK https://x.cp.wd.microsoft.com/api/report
OK https://cdn.x.cp.wd.microsoft.com/ping
```

### 静的プロキシを使用した環境のトラブルシューティング手順

警告

PAC、WPAD、認証済みプロキシはサポートされていません。 静的プロキシまたは透過的プロキシのみを使用していることを確認します。

セキュリティ上の理由から、SSL 検査とプロキシの傍受はサポートされていません。 SSL 検査とプロキシ サーバーの例外を構成して、Linuxの Defender for Endpoint からインターセプトなしで関連する URL にデータを直接渡します。 インターセプト証明書をグローバル ストアに追加しても、インターセプトは許可されません。

静的プロキシが必要な場合は、プロキシ パラメーターを上記のコマンドに追加します。ここで、 `proxy_address:port` プロキシ アドレスとポートに対応します。

```bash
curl -x http://proxy_address:port -w ' %{url_effective}\n' 'https://x.cp.wd.microsoft.com/api/report' 'https://cdn.x.cp.wd.microsoft.com/ping'
```

`/lib/system/system/mdatp.service` ファイルで構成されているのと同じプロキシ アドレスとポートを使用します。 上記のコマンドのエラーが表示される場合は、プロキシの構成を確認します。

mdatp のプロキシを設定するには、次のコマンドを使用します。

```bash
mdatp config proxy set --value http://address:port 
```

コマンドが成功した場合は、コマンド ラインから別の接続テストを試してください。

```bash
mdatp connectivity test
```

問題が解決しない場合は、カスタマー サポートにお問い合わせください。

### リソース

静的プロキシを使用するように製品を構成する方法の詳細については、「静的プロキシ[検出用にMicrosoft Defender for Endpointを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-static-proxy-configuration)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-support-ebpf"} -->
## LinuxでのMicrosoft Defender for Endpointに eBPF ベースのセンサーを使用する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-ebpf
- Service: defender-endpoint / linux
- Article date: 2026-07-02
- Summary: linux 上の Microsoft Defender for Endpoint で eBPF ベースのセンサーを使用して補足イベント データを収集し、パフォーマンスとシステムの安定性を向上させる方法について説明します。

注:

バージョン `101.2408.0000` Linuxの Defender for Endpoint 以降、AuditD は補助イベント プロバイダーとしてサポートされなくなりました。 詳細については、「 FAQ - eBPF への移行」を参照してください。

LinuxのMicrosoft Defender for Endpoint用の拡張されたバークレイ パケット フィルター (eBPF) は、Linux オペレーティング システムの補足イベント データを提供します。 eBPF は、AuditD イベント プロバイダーで見られるいくつかの種類の問題に対処するのに役立ち、パフォーマンスとシステムの安定性の分野で有益です。

主な利点を以下に示します。

- システム全体の AuditD 関連のログ ノイズの削減
- 最適化されたシステム全体のイベント ルールが、それ以外の場合はアプリケーション間の競合を引き起こします
- ファイル イベント (ファイルの読み取り/開く) 監視のオーバーヘッドが削減されました
- イベント レートのスループットの向上とメモリ占有領域の削減
- 特定の構成のパフォーマンスの最適化

### eBPF のしくみ

eBPF では、AuditD イベント プロバイダーから以前に取得したイベントが eBPF センサーからフローするようになりました。 これにより、システムの安定性が向上し、CPU とメモリの使用率が向上し、ディスク使用量が削減されます。 eBPF は、カスタム規則が不要なアプリケーション間の競合の可能性を減らすのに役立ちます。 eBPF に関連するデータは、/var/log/microsoft/mdatp/microsoft\_defender\_core.log ファイルにログインします。

さらに、eBPF センサーは、システムの安定性を高めるのに役立つカーネル モジュールを使用することなく、Linux カーネルの機能を使用します。

### システムの前提条件

eBPF センサーには、バージョン `101.23082.0006` 以降の Linux 用 Defender for Endpoint エージェントが必要です。 続行する前に、エンドポイントがサポートされているエージェントのバージョンに更新されていることを確認します。

eBPF センサーは、次の最小ディストリビューションおよびカーネル バージョンでサポートされています。

| Linuxディストリビューション | 配布バージョン | カーネル バージョン |
| --- | --- | --- |
| Ubuntu | 16.04 | 4.15.0 |
| Fedora | 33 | 5.8.15 |
| CentOS | 7.6 | 3.10.0-957.10 |
| SLES | 15 | 5.3.18-18.47 |
| RHEL | 7.6 | 3.10.0-957.10 |
| Debian | 9.0 | 4.19.0 |
| Oracle Linux RHCK | 7.9 | 3.10.0-1160 |
| Oracle Linux UEK | 7.9 | 5.4 |
| Amazon Linux 2 | 2 | 5.4.261-174.360 |
| ロッキー Linux 8 | 8.7 | 4.18.0-425 |
| ロッキー Linux 9 | 9.2 | 5.14.0-284 |
| アルマLinux 8 | 8.4 | 4.18.0-305 |
| アルマLinux 9 | 9.2 | 5.14.0-284 |

注:

Oracle Linux 8.8 とカーネル バージョン 5.15.0-0.30.20.el8uek.x86\_64、5.15.0-0.30.20.1.el8uek.x86\_64 では、eBPF が補助サブシステム プロバイダーとして有効になっている場合にカーネルハングが発生します。 このカーネル バージョンは eBPF モードには使用しないでください。 軽減策の手順については、「 トラブルシューティングと診断」 セクションを参照してください。

### eBPF センサーを有効にして構成する

eBPF センサーは、 `101.23082.0006` 以降のエージェント バージョンに対して、既定ですべての顧客に対して自動的に有効になります。 この機能を利用するには、サポートされているバージョンに更新する必要があります。 エンドポイントで eBPF センサーが有効になっている場合、Linux 上の Defender for Endpoint は supplementary\_events\_subsystem を ebpf に更新します。

[Image: mdatp health コマンドでの eBPF サブシステムの強調表示]

eBPF 補助イベント・プロバイダーを有効または無効にするには、次のコマンドを実行します。

```bash
sudo mdatp config ebpf-supplementary-event-provider --value [enabled/disabled]
```

または、 `ebpfSupplementaryEventProvider` を mdatp\_managed.json ファイル内の `disabled` に設定して、eBPF 補助イベント・プロバイダーを使用不可にすることもできます。

```JSON
{
    "features": {
        "ebpfSupplementaryEventProvider": "disabled"
    }
}
```

JSON ファイルの詳細なサンプルについては、[Linux でのMicrosoft Defender for Endpointの設定に関するページ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)を参照してください。

重要

eBPF を無効にした場合、または特定のカーネルで eBPF がサポートされていない場合は、補助イベント プロバイダーが Netlink に切り替えられます。 すべてのプロセス操作は引き続きシームレスにフローしますが、eBPF がキャプチャする特定のファイルおよびソケット関連のイベントを見逃す可能性があります。

また、Microsoft Defender ポータルで高度なハンティングを使用して、linux エンドポイントで eBPF の状態 (有効または無効) をチェックすることもできます。 手順は次のとおりです。

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動し、サインインします。
2. ナビゲーション ウィンドウで、[ **ハンティング**&gt;**Advanced ハンティング]** に移動します。
3. **高度なハンティング** で、**Defender 脆弱性管理** に移動します。
4. 次のクエリを実行します: `DeviceTvmInfoGathering`。
5. 出力の [ **その他のフィールド** ] 列で [ **詳細を表示**] を選択し、 **EBPF STATUS: true** を探します。

### AuditD の不変モード

不変モードで AuditD を使用しているお客様の場合、Microsoft Defender for Endpointによって追加された監査規則をクリアするには、eBPF の有効化後に再起動が必要です。 この要件は、AuditD の不変モードの制限であり、ルール ファイルが固定され、編集/上書きが禁止されます。 再起動すると、auditd が不変モードのため削除できない Microsoft Defender for Endpoint の監査ルールがクリアされます。

再起動後、現在の AuditD 規則を一覧表示して、エンドポイント監査規則のDefenderが正常にクリアされたことを確認します。

```bash
% sudo auditctl -l
```

前のコマンドの出力には、ルールまたはユーザーが追加したルールは表示されません。 ルールが削除されなかった場合は、次の手順を実行して監査ルール ファイルをクリアします。

1. ebpf モードに切り替えます。
2. ファイル `/etc/audit/rules.d/mdatp.rules`を削除します。
3. マシンを再起動します。

#### トラブルシューティングと診断

`mdatp`正常性コマンドを実行して、エージェントの正常性状態をチェックできます。 カーネルのバージョンが システムの前提条件に記載されている eBPF センサーの要件を満たしていることを確認するには、次のコマンドを実行して、現在のカーネル のバージョンを確認します。

```bash
uname -a
```

##### 既知の問題

Linux で eBPF センサーを使用する場合は、次の既知の問題に注意してください。

1. **警告:** SAP を使用する RHEL 8.1 では、eBPF を有効にするとカーネル パニックが発生する可能性があります。 この構成で eBPF を有効にする前に、次のいずれかの軽減手順を実行します。

    - RHEL 8.1 より高いディストリビューション バージョンを使用します。
    - RHEL 8.1 バージョンを使用する必要がある場合は、AuditD モードに切り替えます。
2. カーネル バージョン **5.15.0-0.30.20.el8uek.x86\_64 で Oracle Linux 8.8 を使用すると、5.15.0-0.30.20.1.el8uek.x86\_64**カーネル パニックが発生する可能性があります。 この問題を軽減するには、次のいずれかの手順を実行します。

    - eBPF を補助サブシステム プロバイダーとして使用する場合は**、Oracle Linux 8.8 で 5.15.0-0.30.20.el8uek.x86\_64、5.15.0-0.30.20.1.el8uek.x86\_64** より高いまたはそれより低いカーネル バージョンを使用します。 Oracle Linux の最小カーネル バージョンは RHCK 3.10.0 で、Oracle Linux UEK は 5.4 です。
    - 同じカーネル バージョンを使用する必要がある場合は、AuditD モードに切り替えます

        ```bash
        sudo mdatp config  ebpf-supplementary-event-provider  --value disabled
        ```
    - 次の 2 つのデータ セットは、潜在的な問題を分析し、最も効果的な解決オプションを決定するのに役立ちます。

        1. 次の手順を使用して、クライアント アナライザー ツールから診断パッケージを収集します。[LinuxでのMicrosoft Defender for Endpointのパフォーマンスの問題のトラブルシューティングを行](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-perf)います。
        2. Defender for Endpoint が高いリソースを利用している場合は、次の手順を使用してデバッグ診断パッケージを収集します:[Linux リソースに対するMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-resources#collect-diagnostic-information)。
3. ksplice がライブ カーネルのパッチ適用に使用されている場合、Linuxの Defender を実行している Oracle Linux 7.9 でシステムがハングします。

    - ksplice のパッチを自動インストールすると、エンドポイントに cron ジョブが追加されます。
    - ハングの問題を軽減するために、最初に mdatp サービスを停止し、ksplice ベースのパッチ適用を適用してからサービスを開始する cron ジョブを作成できます。
    - カーネルパッチは数秒のアクティビティであるため、セキュリティの面では大きな露出はありません。

##### パフォーマンスの問題のトラブルシューティング

エンドポイントでMicrosoft Defenderによってリソース消費量が増加する場合は、CPU/メモリ使用率の大部分を引き起こしているプロセス/マウント ポイント/ファイルを特定することが重要です。 その後、必要な除外を適用できます。 可能なウイルス対策の除外を適用した後、 `wdavdaemon` (親プロセス) がまだリソースを使用している場合は、ebpf-statistics コマンドを使用して上位のシステム呼び出し数を取得します。

```bash
sudo mdatp diagnostic  ebpf-statistics
```

次の出力例は、上位のファイル パス、イニシエーター プロセス、システム呼び出し ID など、20 秒間の監視間隔で収集された eBPF 統計を示しています。

```console
Monitor 20 seconds
Top file paths:
/var/log/microsoft/mdatp/microsoft_defender.log : 10
/var/log/microsoft/mdatp/rotated/microsoft_defender.log00001 : 2
/var/log/microsoft/mdatp/rotated/microsoft_defender.log : 1
/home/gargank/tmp-stress-ng-rename-13550-31/stress-ng-rename-13550-31-374993 : 1
/home/gargank/tmp-stress-ng-rename-13550-31/stress-ng-rename-13550-31-374991 : 1
/home/gargank/tmp-stress-ng-rename-13550-31/stress-ng-rename-13550-31-374989 : 1
/home/gargank/tmp-stress-ng-rename-13550-31/stress-ng-rename-13550-31-374987 : 1
/home/gargank/tmp-stress-ng-rename-13550-31/stress-ng-rename-13550-31-374985 : 1
/home/gargank/tmp-stress-ng-rename-13550-31/stress-ng-rename-13550-31-374983 : 1
/home/gargank/tmp-stress-ng-rename-13550-31/stress-ng-rename-13550-31-374981 : 1

Top initiator paths:
/usr/bin/stress-ng : 50000
/opt/microsoft/mdatp/sbin/wdavdaemon : 13

Top syscall ids:
82 : 1699333
90 : 10
87 : 3
```

`mdatp diagnostic ebpf-statistics`出力では、stress-ng は多数のイベントを生成する最上位プロセスであり、パフォーマンスの問題が発生する可能性があります。 ほとんどの場合、stress-ng は ID 82 でシステム呼び出しを生成しています。 Microsoft でチケットを作成して、このプロセスを除外できます。

AuditD に適用された除外を eBPF に移行またはコピーすることはできません。 ノイズの多いログ、カーネル パニック、ノイズの多い syscall などの一般的な懸念事項は、eBPF によって内部的に既に処理されています。 さらに除外を追加する場合は、Microsoft に連絡して、必要な除外を適用します。

### FAQ - eBPF への移行

**1. eBPF への移行を検討する必要があるのはなぜですか?**

LinuxのMicrosoft Defender for Endpoint用に拡張されたバークレイ パケット フィルター (eBPF) は、AuditD の効率的な代替手段として機能し、AuditD イベント プロバイダーに関連するさまざまな課題に対処すると同時に、パフォーマンスとシステムの安定性の面で大きな利点を提供します。 主な利点の一部は次のとおりです。

- パフォーマンス: eBPF は、AuditD と比較してシステム リソースのオーバーヘッドを削減することで、パフォーマンスを大幅に向上させます。
- リソース効率: eBPF では使用するリソースが少ないため、負荷の高い条件下でもシステムの安定性を維持できます。
- スケーラビリティ: eBPF のアーキテクチャはスケーラビリティが高く、ワークロードが増加または複雑な環境に適しています。
- 最新のテクノロジ: eBPF は、将来のLinuxカーネル開発に合わせて最新の将来を見据えたテクノロジを表し、長期的なサポートを向上させます。

**2. AuditD を引き続き使用する方法**

AuditD を引き続き使用する場合:

- サポートされているバージョン: Linux バージョン 101.24072.0000 では Defender for Endpoint に残ることができます。これは、ビルドの有効期間中に AuditD をサポートします。これは約 9 か月です。 これにより、eBPF への移行を計画するのに十分な移行期間が提供されます。 有効期限は、Linux サーバーでコマンド `mdatp health`を実行することで確認できます。
- Long-Term 計画: `101.24072.0000` ビルドを維持することがオプションですが、最新のセキュリティとパフォーマンスの向上の恩恵を受け、継続的なサポートを受けるために、この期間内に eBPF への移行を計画することをお勧めします。

つまり、eBPF をプライマリ イベント プロバイダーとして使用する移行を計画することをお勧めします。

**3. 一部のシナリオで eBPF がサポートされていない場合はどうなりますか?**

eBPF がサポートされていない場合:

- Netlink フォールバック: システムは Netlink イベント プロバイダーの使用にフォールバックします。 Netlink は引き続きプロセス イベント ( `exec`、 `exit`、 `fork`、 `gid`、または `tid`) をキャプチャしますが、ファイル システム関連のイベント ( `rename`、 `unlink` など) やソケット イベントはサポートされません。
- 影響: ワークロードは中断されませんが、eBPF がキャプチャする特定のファイルおよびソケット関連のイベントを見逃す可能性があります。

**4. 更新されたバージョンで除外を管理するにはどうすればよいですか?**

AuditD の除外を配置する一般的な理由を次に示します。

- 一部の syscall またはプロセスが大量のノイズを生成している場合のパフォーマンス
- カーネルパニック、特にネットワーク/ファイルシステム呼び出しの多くがカーネルパニックを起こした場合があります。
- 監査ログがディスク領域を使い切っているノイズの多いログ。 お客様は、ログ サイズを小さくするために、ノイズの多いプロセスの除外を行いました。

**eBPF では、最初の 2 つのユース ケースが移行の候補です。 ログは eBPF の問題ではなくなりました。 最初の 2 つのユース ケースでは、次のオプションから選択できます。**

- サポートに問い合わせる: Microsoft に問い合わせて、バックエンドからの除外を適用します。
- グローバル除外: Linuxの Defender for Endpoint の更新されたバージョンでは、グローバル除外を使用して除外を管理できます。 グローバル除外はウイルス対策と EDR の両方に適用され、現在マネージド json を使用して構成できます。 詳細については、「[Linux 用の Microsoft Defender for Endpoint の除外を構成および検証する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-exclusions)」 を参照してください。

**5. 問題が発生した場合はどうすればよいですか?**

- サポートに問い合わせる: eBPF への移行中または移行後に問題が発生した場合は、テクニカル サポートにお問い合わせください。 Microsoft はスムーズな移行を確保することに取り組んでおり、お客様が直面する可能性のある課題の解決に役立ちます。
- サポート チャネル: Microsoft Defender ポータルからサポートにお問い合わせください。 さらに、サポート情報およびコミュニティ フォーラムは、一般的な問題のトラブルシューティングに役立つ貴重なリソースです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-support-install"} -->
## LinuxでのMicrosoft Defender for Endpointのインストールに関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-install
- Service: defender-endpoint / linux
- Article date: 2024-10-11
- Summary: LinuxでのMicrosoft Defender for Endpointのインストールに関する問題のトラブルシューティング。

### インストールが成功したことを確認する

インストール時にエラーが発生すると、パッケージ マネージャーによって意味のあるエラー メッセージが表示される場合もあれば、そうでない場合もあります。 インストールが成功したかどうかを確認するには、次を使用してインストール ログを取得してチェックします。

```bash
sudo journalctl --no-pager|grep 'microsoft-mdatp' > installation.log
```

```bash
grep 'postinstall end' installation.log
```

```console
microsoft-mdatp-installer[102243]: postinstall end [2020-03-26 07:04:43OURCE +0000] 102216
```

インストールの日時が正しい前のコマンドからの出力は、成功を示します。

また、[クライアント構成](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-manually#client-configuration)をチェックして製品の正常性を確認し、EICAR テキスト ファイルを検出します。

### 正しいパッケージがあることを確認します

インストールするパッケージがホストのディストリビューションとバージョンと一致することを確認します。

| パッケージ | 配布 |
| --- | --- |
| mdatp-rhel8。Linux.x86\_64.rpm | Oracle、RHEL、CentOS 8.x |
| mdatp-sles12。Linux.x86\_64.rpm | SUSE Linux Enterprise Server 12.x |
| mdatp-sles15.Linux.x86\_64.rpm | SUSE Linux Enterprise Server 15.x |
| mdatp。Linux.x86\_64.rpm | Oracle、RHEL、CentOS 7.x |
| mdatp。Linux.x86\_64.deb | Debian と Ubuntu 16.04、18.04、20.04 |
|  |  |

[手動デプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-manually)の場合は、適切なディストリビューションとバージョンが選択されていることを確認します。

注:

MDE Linux RHEL 6 のソリューションが出荷されなくなりました。

### 依存関係エラーが原因でインストールに失敗しました

依存関係エラーが見つからないためにMicrosoft Defender for Endpointのインストールが失敗した場合は、前提条件の依存関係を手動でダウンロードできます。

mdatp パッケージには、次の外部パッケージの依存関係があります。

- mdatp RPM パッケージには、 `glibc >= 2.17`
- DEBIAN の場合、mdatp パッケージには `libc6 >= 2.23`

>
> `101.25032.0000`より古いバージョンの場合:
>
> - RPM パッケージのニーズ: `mde-netfilter`、 `pcre`
> - DEBIAN パッケージのニーズ: `mde-netfilter`、 `libpcre3`
> - `mde-netfilter` パッケージには、次のパッケージの依存関係もあります。 - DEBIAN の場合、mde-netfilter パッケージには`libnetfilter-queue1`と`libglib2.0-0`が必要です。RPM の場合、mde-netfilter パッケージには、`libmnl`、`libnfnetlink`、`libnetfilter_queue`、`glib2`バージョン `101.25042.0003`以降、uuid-runtime は外部依存関係として必要なくなりました。
>

### インストールに失敗しました

Defender for Endpoint サービスが実行されているかどうかを確認します。

```bash
service mdatp status
```

```console
 ● mdatp.service - Microsoft Defender for Endpoint
   Loaded: loaded (/lib/systemd/system/mdatp.service; enabled; vendor preset: enabled)
   Active: active (running) since Thu 2020-03-26 10:37:30 IST; 23h ago
 Main PID: 1966 (wdavdaemon)
    Tasks: 105 (limit: 4915)
   CGroup: /system.slice/mdatp.service
           ├─1966 /opt/microsoft/mdatp/sbin/wdavdaemon
           ├─1967 /opt/microsoft/mdatp/sbin/wdavdaemon
           └─1968 /opt/microsoft/mdatp/sbin/wdavdaemon
```

### mdatp サービスが実行されていない場合のトラブルシューティング手順

1. ユーザーが存在するかどうかを確認 `mdatp` 。

    ```bash
    id "mdatp"
    ```

    出力がない場合は、

    ```bash
    sudo useradd --system --no-create-home --user-group --shell /usr/sbin/nologin mdatp
    ```
2. 次を使用して、サービスを有効にして再起動してみてください。

    ```bash
    sudo service mdatp start
    ```

    ```bash
    sudo service mdatp restart
    ```
3. 前のコマンドの実行時に mdatp.service が見つからない場合は、次を実行します。

    ```bash
    sudo cp /opt/microsoft/mdatp/conf/mdatp.service <systemd_path> 
    ```

    ここで、 `<systemd_path>` は Ubuntu ディストリビューションと Debian ディストリビューション用に `/lib/systemd/system` され、Rhel、CentOS、Oracle、SLES の場合は /usr/lib/systemd/system' です。 次に、手順 2 を再実行します。
4. 上記の手順が機能しない場合は、SELinux がインストールされていて、適用モードになっているかどうかをチェックします。 その場合は、許容モード (できれば) または無効モードに設定してみてください。 これは、パラメーター `SELINUX` を `permissive` または `disabled` ファイル内の`/etc/selinux/config`に設定し、再起動することで実行できます。 詳細については、selinux の man-page を確認してください。

    次に、手順 2 を使用して mdatp サービスを再起動してみてください。 構成の変更を試みて再起動した後、セキュリティ上の理由から、構成の変更を直ちに元に戻します。
5. ディレクトリ `/opt` シンボリック リンクの場合は、 `/opt/microsoft`のバインド マウントを作成します。
6. デーモンに実行可能アクセス許可があることを確認します。

    ```bash
    ls -l /opt/microsoft/mdatp/sbin/wdavdaemon
    ```

    ```console
    -rwxr-xr-x 2 root root 15502160 Mar  3 04:47 /opt/microsoft/mdatp/sbin/wdavdaemon
    ```

    デーモンに実行可能なアクセス許可がない場合は、次を使用して実行可能にします。

    ```bash
    sudo chmod 0755 /opt/microsoft/mdatp/sbin/wdavdaemon
    ```

    手順 2 を実行して再試行します。
7. wdavdaemon を含むファイル システムが `noexec`でマウントされていないことを確認します。

### Defender for Endpoint サービスが実行されているが、EICAR テキスト ファイルの検出が機能しない場合

1. 次を使用して、ファイル システムの種類を確認します。

    ```bash
    findmnt -T <path_of_EICAR_file>
    ```

    オンアクセス アクティビティで現在サポートされているファイル システムを次に示 [します](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites)。 これらのファイル システムの外部にあるファイルはスキャンされません。

### コマンド ライン ツール mdatp が機能しない

1. コマンド ライン ツール `mdatp` を実行するとエラー `command not found`が発生する場合は、次のコマンドを実行します。

    ```bash
    sudo ln -sf /opt/microsoft/mdatp/sbin/wdavdaemonclient /usr/bin/mdatp
    ```

    もう一度やり直してください。

    上記の手順で問題が解決しない場合は、診断ログを収集します。

    ```bash
    sudo mdatp diagnostic create
    ```

    ```console
    Diagnostic file created: <path to file>
    ```

    ログを含む zip ファイルへのパスが出力として表示されます。 これらのログを使用して、カスタマー サポートにお問い合わせください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-support-offline-security-intelligence-update"} -->
## LinuxでMicrosoft Defender for Endpointのオフライン セキュリティ インテリジェンス更新プログラムを構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-offline-security-intelligence-update
- Service: defender-endpoint / linux
- Article date: 2026-09-08
- Summary: インターネット接続が制限または全くないLinuxデバイス上で、Microsoft Defender for Endpointのオフラインセキュリティインテリジェンスアップデートを設定してください。

オフラインのセキュリティインテリジェンスアップデートにより、インターネット接続が制限されているか全くないLinuxデバイス上のMicrosoft Defender for Endpointは最新の状態に保たれます。 この記事では、ミラーサーバーを設定してMicrosoftからアップデートをダウンロードし、Linuxエンドポイントでアップデートを取り出すように設定し、デプロイメントを検証します。 始める前に、環境がその 前提条件を満たしているか確認してください。

### オフライン セキュリティ インテリジェンス更新プログラムのしくみ

オフラインのセキュリティインテリジェンス更新は、*ミラーサーバー*と呼ばれるローカルホスティングサーバーを用いて、Microsoftからセキュリティインテリジェンスの更新をダウンロードします。 Linuxデバイスは設定された間隔でミラーサーバーから更新を取得します。

オフラインの更新プロセスは以下の通りです:

- ローカルのウェブまたはネットワークファイルシステム(NFS)サーバーを構築し、Microsoftに接続してアップデートをダウンロードします。
- クロンジョブやスケジュールタスクを使ってミラーサーバー上でダウンローダースクリプトを実行します。
- Defender for Endpointを実行しているLinuxエンドポイントは、設定された間隔でミラーサーバーからダウンロードされたアップデートを取得します。
- Defender for Endpointは、アンチウイルスエンジンに読み込む前にダウンロードしたアップデートを検証します。
- Linuxエンドポイントのアップデートプロセスは、エンドポイントのセキュリティポリシーや管理されたJSONファイルを使って設定します。
- 更新状況は `mdatp` コマンドラインツールで確認できます。

[Image: ミラーサーバーがオフラインのセキュリティインテリジェンスアップデートをダウンロード・ホストしている様子を示す図。]

*図 1. ミラーサーバーはオフラインのセキュリティインテリジェンスアップデートをダウンロードしホストします。*

[Image: Linuxエンドポイントがミラーサーバーからオフラインのセキュリティインテリジェンスアップデートを取得する様子を示す図。]

*図 2. Linuxエンドポイントはミラーサーバーからオフラインのセキュリティインテリジェンス更新を取得します。*

ミラー サーバーは、次のいずれかのオペレーティング システムを実行できます。

- Linux
- Windows
- macOS

### オフライン セキュリティ インテリジェンス更新プログラムを使用する利点

主な利点を以下に示します。

- ミラーサーバーがどれくらいの頻度でアップデートをダウンロードし、エンドポイントがどれくらいの頻度でそれを取得するかを制御します。
- テストデバイスでダウンロードしたアップデートをテストしてから、組織全体に配布してください。
- Microsoftからアップデートをダウンロードするのはミラーサーバーだけなので、ネットワーク帯域幅を削減しましょう。
- Windows、macOS、Linuxのミラーサーバーを使い、Defender for Endpointをインストールしずに使ってください。
- 最新の対応アンチウイルスエンジンでセキュリティインテリジェンスのアップデートをダウンロードしてください。
- 前回のアップデートはバックアップフォルダに保管してください。 最新のアップデートに問題があれば、前のバージョンを配布することもできます。
- ミラーサーバーからのアップデートが失敗した場合、Microsoftからアップデートを取得するようにエンドポイントを設定しましょう。

### 前提条件

- LinuxエンドポイントにはEndpointバージョン`101.24022.0001`(2024年3月)以降のDefenderをインストールしてください。
- Linuxエンドポイントがミラーサーバーに接続できるか確認してください。
- [対応しているLinuxディストリビューション](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites#supported-linux-distributions)を使いましょう。
- ミラーサーバーをHTTPまたはHTTPSサーバー、NFSサーバー、または他のネットワーク共有として設定します。
- ミラーサーバーが以下のURLにアクセスできることを確認してください:

    - `https://github.com/microsoft/mdatp-xplat.git`
    - `https://go.microsoft.com/fwlink/?linkid=2144709`
    - `https://definitionupdates.microsoft.com`

    オフラインの更新ダウンロードダーは `go.microsoft.com` リンクを要求し、そのリダイレクトに従って `definitionupdates.microsoft.com` に誘導してマニフェストと更新パッケージを取得します。 ミラーサーバーのファイアウォールやプロキシを設定し、両方のエンドポイントへのアウトバウンドHTTPSアクセスを許可します。
- ミラーサーバーにBashかPowerShellをインストールしてください。 Bashのダウンロードツールスクリプトも `curl` と `jq`が必要です。
- ミラー サーバーには、次の最小システム仕様が必要です。

    | CPU コア数 | RAM | 空きディスク | スワップ |
    | --- | --- | --- | --- |
    | 2コア(4コア推奨) | 最低1 GB(望ましい4 GB) | 2 GB | システム依存 |

    注:

    この構成は、提供される要求の数と、各サーバーが処理する必要がある負荷によって異なる場合があります。

### ミラー サーバーを構成する

注:

- あなたの組織は、ミラーサーバーをプライベート環境で管理・所有しています。
- ミラーサーバーにDefender for Endpointをインストールする必要はありません。

#### オフライン セキュリティ インテリジェンス ダウンローダー スクリプトを取得する

Microsoftは、[microsoft/mdatp-xplat GitHub リポジトリ](https://github.com/microsoft/mdatp-xplat)でオフライン セキュリティ インテリジェンス ダウンローダー スクリプトをホストします。

以下のいずれかのオプションを使ってダウンローダースクリプトを取得してください。

##### オプション1:リポジトリのクローン(推奨)

リポジトリをクローンするには、以下の手順に従ってください:

1. ミラーサーバーに[Gitをインストールしてください](https://kinsta.com/knowledgebase/install-git/)。
2. リポジトリを複製するディレクトリに移動します。
3. リポジトリをクローンするには `git clone https://github.com/microsoft/mdatp-xplat.git`を実行してください。

##### オプション 2: zip 形式のファイルをダウンロードする

リポジトリを複製する代わりに zip パッケージを使用するには、次の手順に従います。

1. [zip 形式のファイルをダウンロードします](https://github.com/microsoft/mdatp-xplat/archive/refs/heads/master.zip)。
2. ダウンロードしたファイルを、スクリプトを保持するフォルダーにコピーします。
3. zip 形式のフォルダーを抽出します。
4. スケジュールされたタスクや [クローンジョブ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-update-mde-linux#to-set-the-cron-job) を使って、定期的に最新バージョンをダウンロードして抽出してください。

##### リポジトリを複製した後、または zip ファイルをダウンロードした後のローカル ディレクトリ構造

次のディレクトリ 一覧の例を使用して、ローカル コピーに想定される `linux/definition_downloader` 構造とスクリプトが含まれていることを確認します。

```console
user@vm:~/mdatp-xplat$ tree linux/definition_downloader/
linux/definition_downloader/
├── README.md
├── settings.json
├── settings.ps1
├── xplat_offline_updates_download.ps1
└── xplat_offline_updates_download.sh

0 directories, 5 files
```

注:

オフラインアップデートダウンローダースクリプトの使い方については、 `README.md` ファイルをよく確認してください。

`settings.json`でダウンローダースクリプトを制御するために以下のフィールドを設定してください:

| フィールド名 | 値 | 説明 |
| --- | --- | --- |
| `downloadFolder` | 文字列 | スクリプトがファイルをダウンロードするフォルダを指定します。 |
| `downloadLinuxUpdates` | bool | `true`に設定すると、Linux の更新プログラムが`downloadFolder`にダウンロードされます。 |
| `logFilePath` | 文字列 | 診断ログファイルを指定します。 スクリプトのトラブルシューティング時にこのファイルをMicrosoft サポートに共有できます。 |
| `downloadMacUpdates` | bool | `true`に設定すると、macOS のアップデートが`downloadFolder`にダウンロードされます。 |
| `downloadPreviewUpdates` | bool | `true`に設定すると、選択したOSのプレビューアップデートをダウンロードします。 |
| `backupPreviousUpdates` | bool | `true`に設定すると、前のアップデートを`_back`フォルダにコピーしてから新しいアップデートをダウンロードします。 |

#### オフライン セキュリティ インテリジェンス ダウンローダー スクリプトを実行する

最新のアップデートを手動でダウンロードするには、 `settings.json`を設定し、ミラーサーバーのシェルコマンドを使います:

- Bash: 構成済みのダウンロード フォルダーに最新のオフライン定義更新プログラムを取得するには、次のコマンドを実行します。

    ```bash
    ./xplat_offline_updates_download.sh
    ```
- PowerShell:ミラーサーバー上でPowerShellのdownloaderスクリプトを実行してください:

    ```powershell
    ./xplat_offline_updates_download.ps1
    ```

注:

スクリプトを定期的に実行させる [cronジョブ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-update-mde-linux#to-set-the-cron-job) やスケジュールタスクを設定し、ミラーサーバーに最新のセキュリティインテリジェンスアップデートを届けましょう。

#### ミラー サーバーでオフライン セキュリティ インテリジェンス更新プログラムをホストする

スクリプトが実行されると、 `updates.zip` や `manifest.json` がオペレーティングシステム、リリースリング、アーキテクチャごとに整理されたフォルダにダウンロードされます。 例えば、x86\_64デバイスのLinux本格アップデートは、設定されたダウンロードフォルダの `linux/production/arch_x86_64` の下に保存されています。

設定済みのダウンロードフォルダをHTTPまたはHTTPSサーバー、ネットワーク共有、またはLinuxエンドポイントがアクセスできるローカルまたはリモートマウントポイントにホストします。

URLまたは絶対ディレクトリパスはリリースリングフォルダにコピーしますが、 `arch_*` ディレクトリは含めないでください。

注:

例えば、ダウンロードツールが `downloadFolder=/tmp/wdav-update` を使い、 `updates.contoso.com:8000` ホストのHTTPサーバーが `/tmp/wdav-update`した場合、 `http://updates.contoso.com:8000/linux/production/`を使います。 この場所に `arch_*` ディレクトリが含まれているか確認してください。

ローカルやリモートのマウントポイントの絶対パスを使うこともできます。 例えば、スクリプトがファイルを `/tmp/wdav-update`にダウンロードする場合は `/tmp/wdav-update/linux/production`を使いましょう。

ミラーサーバーの設定後、そのURLやLinuxエンドポイントへのパスを `offlineDefinitionUpdateUrl` 値として展開してください。 「エンドポイントの構成」から方法のいずれかを選択します。

### Microsoft Intuneでエンドポイントを構成

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Intuneでオフラインのセキュリティインテリジェンスアップデートを設定するには、エンドポイントセキュリティの **アンチウイルス** ポリシーを使用します。 詳細な手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-policy#create-endpoint-security-policies) 」または「 [既存ポリシーの変更](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#modify-existing-policies) 」(リンクはIntuneドキュメント内の新しいタブを開くリンク)をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:エンドポイントセキュリティの**管理**&gt;**アンチウイルス** **|[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)の概要**ページにアクセスし、**ポリシーを作成**。
- **プラットフォーム**: **Linux**を選択します。
- **プロファイル**: **Microsoft Defender Antivirus** を選択します。

ポリシーを作成または修正する際は、 **設定** タブで以下の設定を設定してください:

- **クラウド提供の保護設定** セクション:

    - **自動セキュリティインテリジェンスの更新**:この設定が **有効**に設定されていることを確認してください。
    - **セキュリティインテリジェンスの更新時間間隔**:デフォルトでLinuxエンドポイントはミラーサーバーから8時間(`28800` 秒)ごとにセキュリティインテリジェンスの更新を取り込みます。 別の間隔を使うには、トグルを「**設定済み**」にスライドさせ、秒単位でその間隔を入力してください。
- **アンチウイルスエンジン** のセクション:

    - **オフラインセキュリティインテリジェンスアップデートを有効にする**:他のオフラインアップデート設定を利用可能にするには **「有効化**」を選択してください:
        - **オフラインのセキュリティインテリジェンスアップデートをクラウドにフォールバック**:この値を**True**に設定すると、ミラーサーバーから得られない場合、エンドポイントがMicrosoftクラウドからセキュリティインテリジェンスアップデートを受け取ろうと試みます。
        - **オフラインセキュリティインテリジェンスの更新URLまたはディレクトリ**:トグルを**Configuredに**スライドさせ、ミラーサーバーのURLまたはディレクトリパスを入力します。 HTTPまたはHTTPSサーバーの場合は、フォーマット `http://<mirror_server_address>/linux/production/`を使用します。 ネットワーク共有やローカル・リモートマウントポイントを指定することもできます。 詳細については、「 ミラーサーバー上でオフラインのセキュリティインテリジェンスアップデートをホストする」をご覧ください。

### Microsoft Defenderポータルでエンドポイントを設定する

もし組織[がMicrosoft Defenderポータルでエンドポイントセキュリティポリシーを管理している](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)なら、オフラインのセキュリティインテリジェンスアップデートをIntuneと同じエンドポイントセキュリティポリシーで設定できます。

詳細な手順については、「 [エンドポイントセキュリティポリシーを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy) 」または [「エンドポイントセキュリティポリシーを編集](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#edit-an-endpoint-security-policy) (リンクで新しいタブを開く)」をご覧ください。

Defenderポータルの**エンドポイントセキュリティポリシー**ページの**Linuxポリシー**タブでポリシーを作成する際、以下の特定の設定をhttps://security.microsoft.com/policy-inventory?osPlatform=Linuxしてください:

- **プラットフォームを選択し**てください: **Linux**を選択します。
- **[テンプレートの選択]: [** **Microsoft Defenderウイルス対策]** を選択します。

ポリシーを作成または修正する際は、**設定**ページの「Microsoft Intuneでエンドポイントを構成」に記載された設定をご利用ください。

ポリシーを割り当てると、Defender for Endpointのセキュリティ設定管理で管理されるデバイスには割り当てグループの制限が適用されます。 詳細については、「 [割り当て」の手順を](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy)参照してください。

### 管理されたJSONを使ってエンドポイントを設定する

`mdatp_managed.json` ファイルは、Linux 上の Defender for Endpoint が起動時に読み取ってポリシー設定を適用するための管理構成ファイルです。 この方法で設定は手動またはChefやAnsibleなどのサードパーティの管理ツールで設定できます。 以下のサンプルを環境に合わせて更新し、 `/etc/opt/microsoft/mdatp/managed/mdatp_managed.json`にデプロイしてください。

```json
{
  "cloudService": {
    "automaticDefinitionUpdateEnabled": true,
    "definitionUpdatesInterval": 1202
  },
  "antivirusEngine": {
    "offlineDefinitionUpdateUrl": "http://172.22.199.67:8000/linux/production/",
    "offlineDefinitionUpdateFallbackToCloud":false,
    "offlineDefinitionUpdate": "enabled"
  }
}
```

| フィールド名 | 値 | 説明 |
| --- | --- | --- |
| `automaticDefinitionUpdateEnabled` | `true` または `false` | Defender for Endpointがセキュリティインテリジェンスの更新を自動的にインストールしようとするかを制御します。 |
| `definitionUpdatesInterval` | 数値 | 自動セキュリティインテリジェンス更新の間隔を秒単位で指定します。 |
| `offlineDefinitionUpdateUrl` | 文字列 | ミラーサーバーのURLやローカルまたはリモートのマウントポイントへのパスを指定します。 パス要件については、「 ミラーサーバー上でオフラインのセキュリティインテリジェンス更新をホストする」を参照してください。 |
| `offlineDefinitionUpdate` | `enabled` または `disabled` | オフラインのセキュリティインテリジェンス更新を有効または無効にします。 |
| `offlineDefinitionUpdateFallbackToCloud` | `true` または `false` | ミラーサーバーからの更新が失敗した場合、Defender for EndpointがMicrosoftからの更新を試みるかどうかを制御します。 |

### エンジン署名の検証

リリース`101.26062.0005`(2026年8月)から、Linux版のEndpoint Defenderはアンチウイルスエンジンのデジタル署名を読み込む前に検証します。 このデフォルト動作は、改ざんや署名されていないエンジンファイルからデバイスを保護するのに役立ちます。

#### 知っておく必要があること

- 新規インストールやアップグレードでは自動的に署名検証が有効になります。 別途行動は必要ありません。
- エンジンファイルが署名検証に失敗すると、Defender for Endpointはそれを読み込みません。
- `offlineDefinitionUpdateVerifySig`設定は廃止され、効果もありません。 管理された構成がこの設定を使用している場合、エンジン署名検証がデフォルトで有効になっているため、交換作業は不要です。

署名検証の状態を見るには以下のコマンドを実行してください:

```bash
mdatp health --details definitions
mdatp health --details features
```

関連するフィールドは両方のコマンド出力に現れます:

```console
offline_definition_update_verify_sig : "DEPRECATED"
engine_signature_verification        : "enabled"
```

定義のバージョン、タイムスタンプ、更新元のURIなどの値はデバイスによって異なります。

### オフラインのセキュリティインテリジェンス更新を確認する

Linuxエンドポイントでの設定を確認するには、セキュリティインテリジェンスの更新設定とステータスを確認してください:

```bash
mdatp health --details definitions
```

次の出力例は、オフラインのセキュリティ インテリジェンス更新が構成された最新の状態のデバイスを示しています。

```console
user@vm:~$ mdatp health --details definitions
automatic_definition_update_enabled         : true [managed]
definitions_updated                         : Mar 14, 2024 at 12:13:17 PM
definitions_updated_minutes_ago             : 2
definitions_version                         : "1.407.417.0"
definitions_status                          : "up_to_date"
definitions_update_source_uri               : "https://go.microsoft.com/fwlink/?linkid=2144709"
definitions_update_fail_reason              : ""
offline_definition_url_configured           : "http://172.XX.XXX.XX:8000/linux/production/" [managed]
offline_definition_update                   : "enabled" [managed]
offline_definition_update_verify_sig        : "DEPRECATED"
engine_signature_verification               : "enabled"
offline_definition_update_fallback_to_cloud : false[managed]
```

### オフラインのセキュリティ インテリジェンスの更新を開始する

オフライン セキュリティ インテリジェンスの更新は、自動的または手動でトリガーできます。

#### 自動更新を構成する

Defender for Endpointは、以下の設定が設定された際に、設定された間隔でオフラインのセキュリティインテリジェンス更新を自動的に取得します。

- アン [チウイルスエンジンの強制レベル](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences#enforcement-level-for-microsoft-defender-antivirus) は `real_time`に設定されています。
- `automaticDefinitionUpdateEnabled` は `true` に設定されます。
- `offlineDefinitionUpdate` は `enabled` に設定されます。

デフォルトの更新間隔は8時間です。 `definitionUpdatesInterval`を使って秒単位で異なる間隔を指定します。

#### 手動アップデートを起動する

Linuxエンドポイントが設定済みソースから即時にセキュリティインテリジェンスアップデートを取得するには、以下のコマンドを実行します。

```bash
mdatp definitions update
```

#### 更新の状態を確認する

更新をトリガーした後、次のチェックを使用して成功を確認します。

1. `mdatp health --details definitions`を実行して更新状況を確認できます。
2. `definitions_status`が`up_to_date`で`definitions_update_fail_reason`が空であることを確認しましょう。 以下の例はこれらのフィールドを示しています。

```console
user@vm:~$ mdatp health --details definitions
...
definitions_status                          : "up_to_date"
...
definitions_update_fail_reason              : ""
...
```

### トラブルシューティングと診断

更新が失敗した場合、スタックしている場合、または開始しない場合は、次の手順に従ってトラブルシューティングを行います。

1. オフライン セキュリティ インテリジェンス更新プログラムの状態を確認します。 次のコマンドを使用して、現在の定義の状態と更新元を確認します。

    ```bash
    mdatp health --details definitions
    ```

    [ `definitions_update_fail_reason` ] セクションで情報を探します。
2. `offline_definition_update`と`engine_signature_verification`が有効になっていることを確認します。
3. `definitions_update_source_uri`を確認して、デバイスがアップデートを取得した場所を特定してください:

    - デバイスがミラーサーバーから更新を取得した場合、`definitions_update_source_uri``offline_definition_url_configured`一致するはずです。
    - Microsoft クラウドへのフォールバックが有効で、ミラー サーバーの更新に失敗した場合、`definitions_update_source_uri` は代わりに Microsoft ソースを表示できます。
4. 接続テストを実行して、エンドポイントがミラー サーバーと必要なDefender サービスに到達できることを確認します。

    ```bash
    mdatp connectivity test
    ```
5. 接続が成功した場合は、次のコマンドを使用して定義の更新を手動で再試行します。

    ```bash
    mdatp definitions update
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-support-perf"} -->
## LinuxでのMicrosoft Defender for Endpointのパフォーマンスに関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-perf
- Service: defender-endpoint / linux
- Article date: 2025-02-04
- Summary: LinuxでのMicrosoft Defender for Endpointのパフォーマンスの問題のトラブルシューティング。

この記事では、Linuxの Defender for Endpoint に関連するパフォーマンスの問題を絞り込む方法について説明します。 診断ツールは、パフォーマンスに影響を与える既存のリソース不足とプロセスを理解して軽減するのに役立ちます。 これらの診断ツールを使用して、Microsoft Defender ポータル内の可視性を高めることもできます。 1 つ以上のハードウェア サブシステムのボトルネックは、主にシステム上のリソース使用率のプロファイルに応じてパフォーマンスの問題を引き起こします。 場合によっては、アプリケーションがディスク I/O リソースに敏感であり、CPU 容量が増える必要がある場合や、一部の構成が持続可能でない場合や、新しいプロセスが多すぎるトリガーやファイル記述子のオープンが多すぎる場合があります。

実行中のアプリケーションとデバイスの特性によっては、Linuxで Defender for Endpoint を実行するときに最適でないパフォーマンスが発生する場合があります。 特に、CPU、ディスク、メモリなどの多くのリソースに短時間でアクセスするアプリケーションまたはシステム プロセスは、Linuxの Defender for Endpoint のパフォーマンスの問題につながる可能性があります。

警告

開始する前に、 **他のセキュリティ製品が現在デバイス上で実行されていないことを確認してください**。 複数のセキュリティ製品が競合し、ホストのパフォーマンスに影響を与える可能性があります。

LinuxのMicrosoft Defender for Endpointから診断ツールを使用して、ノイズの多いプロセスとディレクトリをトラブルシューティングするには、次の 3 つの異なる方法があります。

- リアルタイム保護統計の使用
- ホット イベント ソースの使用
- eBPF 統計の使用

### リアルタイム保護統計を使用したパフォーマンスの問題のトラブルシューティング

**適用対象:**

- ウイルス対策に関連するパフォーマンスの問題のみ

リアルタイム保護 (RTP) は、脅威からデバイスを継続的に監視および保護する、Linux上の Defender for Endpoint の機能です。 ファイルとプロセスの監視とその他のヒューリスティックで構成されます。

次の手順を使用して、これらの問題のトラブルシューティングと軽減を行うことができます。

1. 次のいずれかの方法を使用してリアルタイム保護を無効にし、パフォーマンスが向上するかどうかを確認します。 このアプローチは、Linuxの Defender for Endpoint がパフォーマンスの問題に貢献しているかどうかを絞り込むのに役立ちます。 デバイスがorganizationによって管理されていない場合は、コマンド ラインからリアルタイム保護を無効にすることができます。

    ```bash
    mdatp config real-time-protection --value disabled
    ```

    ```console
    Configuration property updated
    ```

    organizationがデバイスを管理している場合、管理者は「[Linuxで Defender for Endpoint の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)」の手順を使用して、リアルタイム保護を無効にすることができます。

    注:

    リアルタイム保護がオフになっている間にパフォーマンスの問題が解決しない場合、問題の原因はエンドポイント検出と応答 (EDR) コンポーネントである可能性があります。 この場合は、ウイルス対策と EDR からグローバル除外を追加する必要があります。 この場合は、「 ホット イベント ソースを使用したパフォーマンスの問題のトラブルシューティング」セクションの手順に従います。
2. 最も多くのスキャンをトリガーしているアプリケーションを見つけるには、Linuxで Defender for Endpoint によって収集されたリアルタイム統計を使用できます。

    注:

    この機能は、バージョン 100.90.70 以降で使用できます。

    この機能は、 `Dogfood` および `InsiderFast` チャネルで既定で有効になっています。 別の更新チャネルを使用している場合は、コマンド ラインからこの機能を有効にすることができます。

    ```bash
    mdatp config real-time-protection-statistics --value enabled
    ```

    この機能では、リアルタイム保護を有効にする必要があります。 リアルタイム保護の状態をチェックするには、次のコマンドを実行します。

    ```bash
    mdatp health --field real_time_protection_enabled
    ```

    `real_time_protection_enabled` エントリが`true`されていることを確認します。 それ以外の場合は、次のコマンドを実行して有効にします。

    ```bash
    mdatp config real-time-protection --value enabled
    ```

    ```console
    Configuration property updated
    ```

    現在の統計を収集するには、次を実行します。

    ```bash
    mdatp diagnostic real-time-protection-statistics --output json
    ```

    注:

    `--output json` (二重ダッシュに注意) を使用すると、出力形式を解析する準備が整います。

    このコマンドの出力には、すべてのプロセスとそれに関連するスキャン アクティビティが表示されます。
3. 次のコマンドを入力します。

    ```bash
    mdatp diagnostic real-time-protection-statistics --sort --top 4
    ```

    出力は、パフォーマンスの問題に対する上位 4 つの共同作成者の一覧です。 たとえば、コマンドの出力は次のようになります。

    ```console
    =====================================
    Process id: 560
    Name: NetworkManager
    Path: "/usr/sbin/NetworkManager"
    Total files scanned: 261
    Scan time (ns): "3070788919"
    Status: Active
    =====================================
    Process id: 1709561
    Name: snapd
    Path: "/snap/snapd/23545/usr/lib/snapd/snapd"
    Total files scanned: 247
    Scan time (ns): "19926516003"
    Status: Active
    =====================================
    Process id: 596
    Name: systemd-logind
    Path: "/usr/lib/systemd/systemd-logind"
    Total files scanned: 29
    Scan time (ns): "716836547"
    Status: Active
    =====================================
    Process id: 1977683
    Name: cupsd
    Path: "/usr/sbin/cupsd"
    Total files scanned: 20
    Scan time (ns): "985110892"
    Status: Active
    =====================================
    ```

    Linuxでの Defender for Endpoint のパフォーマンスを向上させるには、`Total files scanned`行の下に最も多い番号の Defender for Endpoint を見つけて、ウイルス対策の除外を追加します (除外しても安全かどうかを慎重に評価します)。 詳細については、「[Linuxでの Defender for Endpoint の除外の構成と検証](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-exclusions)」を参照してください。

    注:

    アプリケーションは、統計をメモリに格納し、ファイル アクティビティが開始され、リアルタイム保護が有効になってからのみ追跡します。 リアルタイム保護がオフだった前または期間中に起動されたプロセスはカウントされません。 さらに、スキャンをトリガーしたイベントのみがカウントされます。

### ホット イベント ソースを使用したパフォーマンスの問題のトラブルシューティング

**適用対象:**

- ファイルシステム全体でほとんどの CPU サイクルを消費しているファイルと実行可能ファイルのパフォーマンスの問題。

ホット イベント ソースは、お客様がリソース消費量が多いプロセスまたはディレクトリを特定できる機能です。 最もノイズが発生しているプロセス/実行可能ファイルを調査するには、次の手順に従います。

注:

これらのコマンドでは、ルートアクセス許可が必要です。 sudo を使用できることを確認します。

まず、コンピューターのログ レベルをチェックします。

```bash
mdatp health --field log_level
```

"デバッグ" にない場合は、ホット ファイル/実行可能ファイルに関する詳細なレポートのために変更する必要があります。

```bash
sudo mdatp log level set --level debug
```

```console
Log level configured successfully
```

現在の統計 (ファイルの場合) を収集するには、

```bash
sudo mdatp diagnostic hot-event-sources files
```

出力はコンソールの次のようになります (これは出力全体のスニペットにすぎません)。 ここでは、最初の行はカウント (出現頻度) を示し、2 番目の行はファイル パスを示します。

```console
Total Events: 11179 Time: 12s. Throughput: 75.3333 events/sec. 
=========== Top 684 Hot Event Sources ===========
count   file path
2832    /mnt/RamDisk/postgres_data/pg_wal/0000000100000014000000A5
632     /mnt/RamDisk/postgres_data/base/635594/2601
619     /mnt/RamDisk/postgres_data/base/635597/2601
618     /mnt/RamDisk/postgres_data/base/635596/2601
618     /mnt/RamDisk/postgres_data/base/635595/2601
616     /mnt/RamDisk/postgres_data/base/635597/635610
615     /mnt/RamDisk/postgres_data/base/635596/635602
614     /mnt/RamDisk/postgres_data/base/635595/635606
514     /mnt/RamDisk/postgres_data/base/635594/635598_fsm
496     /mnt/RamDisk/postgres_data/base/635597/635610_fsm
```

このコマンドは、さらに調査できるローカル フォルダーに保存されるホット イベント ソース レポートを生成します。 json ファイルの出力は次のようになります。

```console
{
    "startTime": "1729535104539160",
    "endTime": "1729535117570766",
    "totalEvent": "11373",
    "eventSource": [
        {
            "authCount": "2832",
            "csId": "",
            "notifyCount": "0",
            "path": "/mnt/RamDisk/postgres_data/pg_wal/0000000100000014000000A5",
            "pidCount": "1",
            "teamId": ""
        },
        {
            "authCount": "632",
            "csId": "",
            "notifyCount": "0",
            "path": "/mnt/RamDisk/postgres_data/base/635594/2601",
            "pidCount": "1",
            "teamId": ""
        }
    ]
}
```

この例では、ファイル /mnt/RamDisk/postgres\_data/pg\_wal/0000000100000014000000A5が最も多くのアクティビティを生成していることがわかります。 また、実行可能ファイルの場合も同様に、

```bash
sudo mdatp diagnostic hot-event-sources executables
```

出力は、コンソールの次のようになります。

```console
Total Events: 47382 Time: 18s. Throughput: 157 events/sec.
=========== Top 23 Hot Event Sources ===========
count    executable path
8216    /usr/lib/postgresql/12/bin/psql
5721    /usr/lib/postgresql/12/bin/postgres (deleted)
3557    /usr/bin/bash
378     /usr/bin/clamscan
88      /usr/bin/sudo
70      /usr/bin/dash
30      /usr/sbin/zabbix_agent2
10      /usr/bin/grep
8       /usr/bin/gawk
6       /opt/microsoft/mdatp/sbin/wdavdaemonclient
4       /usr/bin/sleep
```

これは、json のホット イベント ソース レポートに保存された出力です。

```console
{
    "startTime": "1729534260988396",
    "endTime": "1729534280026883",
    "totalEvent": "48165",
    "eventSource": [
        {
            "authCount": "8126",
            "csId": "",
            "notifyCount": "0",
            "path": "/usr/lib/postgresql/12/bin/psql",
            "pidCount": "2487",
            "teamId": ""
        },
        {
            "authCount": "5127",
            "csId": "",
            "notifyCount": "0",
            "path": "/usr/lib/postgresql/12/bin/postgres",
            "pidCount": "2144",
            "teamId": ""
        }
    ]
}
```

この例では、18 秒後に、 コマンドは実行可能ファイルを示しています。/usr/lib/postgresql/12/bin/psql と /usr/lib/postgresql/12/bin/postgres は最も多くのアクティビティを生成します。

調査が完了したら、ログ レベルを "info" に戻すことができます。

```bash
sudo mdatp log level set --level info
```

```console
Log level configured successfully
```

Linuxでの Defender for Endpoint のパフォーマンスを向上させるには、カウント行で最も多いパスを見つけ、グローバル プロセスの除外 (実行可能ファイルの場合) またはグローバル ファイル/フォルダーの除外 (ファイルの場合) を追加します (除外しても安全かどうかを慎重に評価します)。 詳細については、「[Linuxでの Defender for Endpoint の除外の構成と検証](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-exclusions)」を参照してください。

### eBPF 統計を使用したパフォーマンスの問題のトラブルシューティング

**適用対象:**

- システム呼び出しベースのパフォーマンスの問題を含むすべてのファイル/プロセス イベント。

eBPF (拡張バークレイ パケット フィルター) 統計コマンドは、最も多くのファイル イベントを生成している上位のイベント/プロセスとその syscall ID に関する分析情報を提供します。 システムからシステム呼び出しが行われると、システムに大量のワークロードが生成されます。 eBPF 統計を使用して、そのような問題を特定できます。

eBPF 統計を使用して現行統計を収集するには、以下を実行します。

```bash
mdatp diagnostic ebpf-statistics
```

出力はコンソールに直接表示され、次のようになります (これは出力全体のスニペットにすぎません)。

```console
Top initiator paths:
/usr/lib/postgresql/12/bin/psql : 902
/usr/bin/clamscan : 349
/usr/sbin/zabbix_agent2 : 27
/usr/lib/postgresql/12/bin/postgres : 10

Top syscall ids:
80 : 9034
57 : 8932
60 : 8929
59 : 4942
112 : 4898
90 : 179
87 : 170
119 : 32
288 : 19
41 : 15
```

このコマンドは、システムを 20 秒間監視し、結果を表示します。 最上位のイニシエーター パス (postgresql/12/bin/psql) には、ほとんどのシステム呼び出しを生成したプロセスのパスが示されています。

Linuxでの Defender for Endpoint のパフォーマンスを向上させるには、`count`行で`Top initiator path`が最も高いものを見つけて、グローバル プロセスの除外を追加します (除外しても安全かどうかを慎重に評価します)。 詳細については、「[Linuxでの Defender for Endpoint の除外の構成と検証](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-exclusions)」を参照してください。

### パフォーマンスを向上させるためにグローバル除外を構成する

パフォーマンスの問題に影響を与えるプロセスまたはディスクの場所を除外して、LinuxのMicrosoft Defender for Endpointを構成します。 詳細については、「[Linux 用の Microsoft Defender for Endpoint の除外を構成および検証する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-exclusions)」 を参照してください。 それでもパフォーマンスの問題が解決しない場合は、詳細な手順と軽減策についてサポートにお問い合わせください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-update-mde-linux"} -->
## LinuxでMicrosoft Defender for Endpointの更新プログラムをスケジュールする方法 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-update-mde-linux
- Service: defender-endpoint / linux
- Article date: 2026-07-02
- Summary: crontab を使用して、RHEL、SLES、Ubuntu、および構成管理ツールの例を使用して、Linux でMicrosoft Defender for Endpoint更新プログラムをスケジュールします。

LinuxのMicrosoft Defender for Endpointで更新プログラムを実行するには、「Linux[でのMicrosoft Defender for Endpointの更新プログラムの展開](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-updates)」を参照してください。

Linuxと Unix には、スケジュールされたタスクを実行するための **crontab** (タスク スケジューラと同様) というツールがあります。

### 前提条件

注:

すべてのタイム ゾーンの一覧を取得するには、次のコマンドを実行します。 `timedatectl list-timezones`

タイムゾーンの例:

- `America/Los_Angeles`
- `America/New_York`
- `America/Chicago`
- `America/Denver`

### cron ジョブを設定する

次のコマンドを使用します。

#### crontab エントリのバックアップ

変更を行う前に、次のコマンドを使用して現在の crontab エントリをバックアップします。

```bash
sudo crontab -l > /var/tmp/cron_backup_201118.dat
```

注:

この例では、 `201118` == `YYMMDD`。

ヒント

crontab エントリを編集または削除する前にバックアップします。

ルート ユーザーの crontab を編集し、新しいジョブを追加するには:

```bash
sudo crontab -e
```

注:

既定のエディターは VIM です。

次の情報が表示される場合があります。

```console
0 * * * * /etc/opt/microsoft/mdatp/logrorate.sh
```

そして

```console
0 2 * * sat /bin/mdatp scan quick>~/mdatp_cron_job.log
```

スケジュールされたウイルス対策スキャン ジョブを作成する手順については、「[Microsoft Defender for Endpointを使用したスキャンのスケジュール設定 (Linux)」](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scan-crontab)を参照してください。

"挿入" を押す

次のエントリを追加します。 スケジュールされた cron ジョブが目的のタイム ゾーンで実行されるようにするには、 `CRON_TZ` 設定を使用します。

```bash
CRON_TZ=America/Los_Angeles
```

>
> #!RHEL とバリアント (CentOS と Oracle Linux)
>
>
> ```bash
> 0 6 * * sun [ $(date +\%d) -le 15 ] && sudo yum update mdatp -y >> ~/mdatp_cron_job.log
> ```

>
> #!SLES とその派生製品
>
>
> ```bash
> 0 6 * * sun [ $(date +\%d) -le 15 ] && sudo zypper update mdatp >> ~/mdatp_cron_job.log
> ```

>
> #!Ubuntu および Debian システム
>
>
> ```bash
> 0 6 * * sun [ $(date +\%d) -le 15 ] && sudo apt-get install --only-upgrade mdatp >> ~/mdatp_cron_job.log
> ```

注:

RHEL、SLES、Ubuntu、および Debian cron エントリでは、 `0 6 * * sun` は 00 分、午前 6 時 (24 時間形式を使用する時間)、月の任意の日、任意の月、日曜日を指定します。 `[$(date +\%d) -le 15]` は、15 日目 (第 3 週) 以下でない限り実行されません。 完全な cron エントリは、ジョブが毎週日曜日の午前 6 時に実行されていることを意味しますが、月の日が 15 日以前の場合にのみ実行されます。

"Esc" を押す

二重引用符なしで「`:wq`」と入力します。

注:

w == 書き込み, q == 終了

cron ジョブを表示するには、次のように入力します。 `sudo crontab -l`

[Image: Linuxで Defender for Endpoint を更新します。]

Defender関連の cron ジョブが実行されたことを確認するには、cron ログで`mdatp`エントリを検索します。

```bash
sudo grep mdatp /var/log/cron
```

ログ ファイルを開き、スケジュールされたDefender更新タスクからの出力を確認するには:

```bash
sudo nano mdatp_cron_job.log
```

### Ansible、Chef、または Puppet でスケジュールされた更新プログラムを構成する

次のコマンドを使用します。

#### Ansible で cron ジョブを設定するには

Ansible の cron モジュールを使用して cron ジョブを管理します。

```text
cron - Manage cron.d and crontab entries
```

詳細については、「https://docs.ansible.com/ansible/latest」を参照してください。

#### Chef で crontabs を設定するには

Chef の cron リソースを使用して cron ジョブを管理します。

```text
cron resource
```

詳細については、「https://docs.chef.io/resources/cron/」を参照してください。

#### Puppet で cron ジョブを設定するには

リソースの種類: cron

詳細については、「https://puppet.com/docs/puppet/5.5/types/cron.html」を参照してください。

Puppetによる自動化: cronジョブとスケジュールタスク

詳細については、「https://puppet.com/blog/automating-puppet-cron-jobs-and-scheduled-tasks/」を参照してください。

### 一般的な crontab コマンドと例

次のコマンドでは、cron エントリの一覧表示、バックアップ、編集、削除などの一般的な crontab タスクについて説明します。

#### crontab に関するヘルプを表示するには

次のコマンドを実行して、crontab の手動ページを表示します。

```bash
man crontab
```

#### 現在のユーザーの crontab ファイルの一覧を取得するには

次のコマンドを実行して、現在のユーザーの crontab エントリを一覧表示します。

```bash
crontab -l
```

#### 別のユーザーの crontab ファイルの一覧を取得するには

次のコマンドを実行して、別のユーザーの crontab エントリを一覧表示します。

```bash
crontab -u username -l
```

#### crontab エントリをバックアップするには

現在の crontab エントリをバックアップするには、次のコマンドを使用します。

```bash
crontab -l > /var/tmp/cron_backup.dat
```

ヒント

編集または削除する前に、これを行います。

#### crontab エントリを復元するには

次のコマンドを実行して、バックアップ ファイルから crontab エントリを復元します。

```bash
crontab /var/tmp/cron_backup.dat
```

#### crontab を編集し、ルート ユーザーとして新しいジョブを追加するには

次のコマンドを使用して、ルート ユーザーの crontab を編集し、新しいジョブを追加します。

```bash
sudo crontab -e
```

#### crontab を編集して新しいジョブを追加するには

次のコマンドを実行して、現在のユーザーの crontab を編集し、新しいジョブを追加します。

```bash
crontab -e
```

#### 他のユーザーの crontab エントリを編集するには

次のコマンドを実行して、別のユーザーの crontab エントリを編集します。

```bash
crontab -u username -e
```

#### すべての crontab エントリを削除するには

Warning

このコマンドは、確認を求めることなく、現在のユーザーのすべての crontab エントリを削除します。 復元が必要な場合は、まず `crontab -l > /var/tmp/cron_backup.dat` で crontab をバックアップします。

現在のユーザーのすべての crontab エントリを削除するには、次のコマンドを使用します。

```bash
crontab -r
```

#### 他のユーザーの crontab エントリを削除するには

Warning

このコマンドは、確認を求めることなく、指定されたユーザーのすべての crontab エントリを完全に削除します。 このコマンドを実行する前に、ユーザーの crontab をバックアップします。

次のコマンドを使用して、そのユーザーの crontab エントリを削除して、特定のユーザーのスケジュールされたタスクをすべて削除します。

```bash
crontab -u username -r
```

#### Cron 式のフィールド リファレンス

次の図では、cron 式のフィールドについて説明します。

```

+—————- 分 (値: 0 - 59) (特殊文字: 、 - * /) 
|+————- 時間 (値: 0 - 23) (特殊文字: 、 - * /) 
| |+———-月の日 (値: 1 から 31) (特殊文字: 、 - * / L W C) 
| | |+——- 月 (値: 1 ~ 12) (特殊文字: ,- * / ) 
| | | |+—- 曜日 (値: 0 - 6) (Sunday=0 または 7) (特殊文字: , - * / L W C) 
| | | | |*****command to be executed
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/linux-updates"} -->
## Linux 用 Microsoft Defender for Endpoint の更新プログラムを展開する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/linux-updates
- Service: defender-endpoint / linux
- Article date: 2024-12-16
- Summary: エンタープライズ環境のLinuxにMicrosoft Defender for Endpointの更新プログラムを展開する方法について説明します。

Microsoft では、パフォーマンス、セキュリティを向上させ、新機能を提供するためのソフトウェア更新プログラムを定期的に公開しています。

警告

Linuxの Defender for Endpoint の各バージョンは、9 か月後に自動的に期限切れに設定されます。 期限切れのバージョンは引き続きセキュリティ インテリジェンス更新プログラムを受け取りますが、最新バージョンをインストールして、使用可能なすべての修正プログラムと拡張機能を取得します。 有効期限をチェックするには、次のコマンドを実行します。

```bash
mdatp health --field product_expiration
```

期限切れのクライアントは、次のコマンドを実行すると正常性の問題と警告メッセージを報告します。

```bash
mdatp health
```

期限切れのクライアントのインジケーターには、"**ATTENTION: ライセンスが見つかりません" というメッセージが含まれます。管理者に問い合わせてください**。次の属性を使用します。

```bash
ATTENTION: No license found. Contact your administrator for help.
healthy                                     : false
health_issues                               : ["missing license"]
licensed                                    : false
```

一般提供されている Defender for Endpoint 機能は、展開に使用される更新チャネル (ベータ (Insider)、プレビュー (外部)、現在 (運用環境)) に関係なく同等です。

Linuxで Defender for Endpoint を手動で更新するには、次のいずれかのコマンドを実行します。

### RHEL とバリエーション (CentOS および Oracle Linux)

```bash
sudo yum update mdatp
```

### SLES とバリエーション

```bash
sudo zypper update mdatp
```

### Ubuntu および Debian システム

```bash
sudo apt-get install --only-upgrade mdatp
```

重要

Defender for Cloud がサーバーにMicrosoft Defender for Endpoint エージェントをプロビジョニングLinux場合、クライアントは自動的に更新されます。

LinuxでMicrosoft Defender for Endpointの更新をスケジュールするには、「Linux[でMicrosoft Defender for Endpointの更新プログラムをスケジュールする](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-update-mde-linux)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/live-response"} -->
## Microsoft Defender for Endpoint でライブ応答を使用してデバイス上のエンティティを調査する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/live-response
- Service: defender-endpoint / edr
- Article date: 2026-07-28
- Summary: セキュリティで保護されたリモート シェル接続を使用してデバイスにアクセスし、調査作業を行い、デバイスに対してリアルタイムで即座に対応アクションを実行します。

ライブ応答により、セキュリティ運用チームはリモート シェル接続を使用してデバイス (マシンとも呼ばれます) に瞬時にアクセスできます。 ライブ応答を使用すると、詳細な調査作業を行い、即座に対応アクションを実行して、特定された脅威をリアルタイムで迅速に封じ込める機能が提供されます。

ライブ応答は、セキュリティ運用チームがフォレンジック データの収集、スクリプトの実行、分析のための疑わしいエンティティの送信、脅威の修復、新たな脅威の予防的な捜索を行えるようにして、調査を強化するように設計されています。

ライブ 応答を使用すると、アナリストは次のすべてのタスクを実行できます。

- 基本的なコマンドと高度なコマンドを実行して、デバイスで調査作業を行います。
- マルウェア サンプルや PowerShell スクリプトの結果などのファイルをダウンロードします。
- バックグラウンドでファイルをダウンロードします (new!)。
- PowerShell スクリプトまたは実行可能ファイルをライブラリにアップロードし、テナント レベルからデバイスで実行します。
- 修復アクションを実行または元に戻します。

ヒント

ライブ応答に使用されるファイルをアップロード、表示、管理するには、[ [ライブラリ管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-libraries-live-response) ] ページを参照してください。

### 前提条件

デバイスは、次のサポートされているオペレーティング システムとバージョンのいずれかを実行している必要があります

#### サポートされるオペレーティング システム

- **Windows 11**
- **Windows 10**:

    - [Windows 10バージョン 1909](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1909) 以降。
    - [Windows 10バージョン 1903](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1903) と [KB4515384](https://support.microsoft.com/servicing/os/windows-10/2019/09/september-10-2019-kb4515384-os-build-18362-356)。
    - [Windows 10バージョン 1809 (RS 5)](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1809)[Windows 10更新KB4537818](https://support.microsoft.com/servicing/os/windows-10/2020/02/february-25-2020-kb4537818-os-build-17763-1075)。
    - [Windows 10バージョン 1803 (RS 4)](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1803) と[Windows 10更新プログラムのKB4537795](https://support.microsoft.com/topic/february-25-2020-kb4537795-os-build-17134-1345-36b35e62-d897-2dc3-289c-44a1327c2d8e)。
    - [Windows 10バージョン 1709 (RS 3)](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1709) と[Windows 10更新プログラムのKB4537816](https://support.microsoft.com/servicing/os/windows-10/2020/02/february-25-2020-kb4537816-os-build-16299-1717)。
- **macOS**: バージョン `101.43.84` 以降。 Intel ベースおよび ARM ベースの macOS デバイスでサポートされます。
- **Linux**: バージョン `101.45.13` 以降。
- **Windows Server 2022** 以降。
- **Windows Server 2019:**

    - バージョン 1903 ([Windows 10更新プログラムのKB4515384](https://support.microsoft.com/servicing/os/windows-10/2019/09/september-10-2019-kb4515384-os-build-18362-356)) 以降。
    - バージョン 1809 ([Windows 10更新プログラムKB4537818](https://support.microsoft.com/servicing/os/windows-10/2020/02/february-25-2020-kb4537818-os-build-17763-1075)付き)。
- **Windows Server 2016 と Windows Server 2012 R2**:

    - [統合エージェントが](https://learn.microsoft.com/ja-jp/defender-endpoint/update-agent-mma-windows#update-mma-on-your-devices)必要です。
    - また、最新のセンサー バージョンの更新プログラム ([EDR センサー KB5005292のMicrosoft Defender for Endpoint更新プログラム](https://support.microsoft.com/servicing/Management-Tools/microsoft-defender/update/microsoft-defender-for-endpoint-update-for-edr-sensor)) もお勧めします。
    - 静的プロキシを使用する場合、合理化された方法を使用してオンボードされたオフラインのダウンレベル サーバーでは、ライブ応答は期待どおりに機能しません。 代わりにシステム プロキシを使用することを検討してください。
- **Azure スタック HCI OS**: バージョン 23H2 以降。

#### その他の要件

- **[詳細設定] ページからライブ応答を有効にする**: [ [高度な機能の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/advanced-features) ] ページでライブ応答機能を有効にする必要があります。

    注:

    ライブ応答を有効にできるのは、"ポータル設定の管理" アクセス許可を持つ管理者とユーザーのみです。
- **詳細設定ページ** (推奨) からサーバーのライブ応答を有効にします。

    注:

    ライブ応答を有効にできるのは、"ポータル設定の管理" アクセス許可を持つ管理者とユーザーのみです。
- **ライブ応答の署名されていないスクリプト実行** を有効にします (省略可能)。

    重要

    署名の検証は、PowerShell スクリプトにのみ適用されます。

    警告

    署名されていないスクリプトの使用を許可すると、脅威にさらされる可能性があります。 それらを使用する必要がある場合は、[ [高度な機能の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/advanced-features) ] ページで設定を有効にする必要があります。
- **適切なアクセス許可があることを確認します。セッションを**開始できるのは、適切なアクセス許可を持つプロビジョニングされたユーザーのみです。 ロールの割り当ての詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

    重要

    ライブ応答を使用してファイルをライブラリにアップロードするオプションは、"セキュリティ設定の管理" アクセス許可を持つユーザーのみが使用できます。 委任されたアクセス許可のみを持つユーザーの場合、ボタンは灰色表示されます。 このアクセス許可が不要なライブラリ [管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-libraries-live-response) ページからライブラリにファイルをアップロードすることもできます。

    付与されているロールに応じて、基本的なライブ応答コマンドまたは高度なライブ応答コマンドを実行できます。 ユーザーのアクセス許可は RBAC カスタム ロールによって制御されます。

### ライブ応答ダッシュボードの概要

デバイスでライブ応答セッションを開始すると、ダッシュボードが開きます。 ダッシュボードには、セッションに関する情報が表示されます。 例:

- セッションを作成したユーザー
- セッションが開始されたとき
- セッションの継続時間

ダッシュボードでは、セッションのアクションにもアクセスできます。 例:

- セッションを切断する
- ライブラリにファイルをアップロードする
- コマンドコンソール
- コマンドログ

### デバイスでライブ応答セッションを開始する

デバイスでライブ応答セッションを開始するには、次の手順を実行します。

注:

[デバイス] ページから開始されたライブ応答アクションは、MachineActions API では使用できません。

1. ポータルにサインイン[Microsoft Defender](https://security.microsoft.com)。
2. **Endpoints**&gt;**デバイス インベントリ** に移動し、調査するデバイスを選択します。 [デバイス] ページが開きます。
3. [**ライブ応答セッションの開始**]を選択して、ライブ応答セッションを起動します。 コマンド コンソールが表示されます。 セッションがデバイスに接続するまで待ちます。
4. 組み込みコマンドを使用して調査作業を行います。 詳細については、「ライブ応答コマンド」を参照してください。
5. 調査が完了したら、[**セッション切断**] を選択し、[**確認**]を選択します。

### ライブ応答コマンド

付与されているロールに応じて、基本的なライブ応答コマンドまたは高度なライブ応答コマンドを実行できます。 ユーザーのアクセス許可は RBAC カスタム ロールによって制御されます。 ロールの割り当ての詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

注:

ライブ応答はクラウドベースの対話型シェルです。そのため、エンド ユーザーとターゲット デバイス間のネットワーク品質とシステム負荷に応じて、特定のコマンド エクスペリエンスが応答時間で異なる場合があります。

#### 基本コマンド

次のコマンドは、**基本的な**ライブ応答コマンド実行する権限が付与されているユーザー ロールで使用できます。 ロールの割り当ての詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

| コマンド | 説明 | Windows および Windows Server | macOS | Linux |
| --- | --- | --- | --- | --- |
| `cd` | 現在のディレクトリを変更します。 | Y | Y | Y |
| `cls` | コンソール画面をクリアします。 | Y | Y | Y |
| `connect` | デバイスへのライブ応答セッションを開始します。 | Y | Y | Y |
| `connections` | すべてのアクティブな接続を表示します。 | Y | N | N |
| `dir` | ディレクトリ内のファイルとサブディレクトリの一覧を表示します。 | Y | Y | Y |
| `drivers` | デバイスにインストールされているすべてのドライバーが表示されます。 | Y | N | N |
| `fg <command ID>` | 指定したジョブをフォアグラウンドに移動し、現在のジョブに設定します。 `fg` は PID ではなく、ジョブから取得できる `command ID` を受け取ります。 | Y | Y | Y |
| `fileinfo` | ファイルに関する情報を取得します。 | Y | Y | Y |
| `findfile` | デバイス上の特定の名前でファイルを検索します。 | Y | Y | Y |
| `getfile <file_path>` | ファイルをダウンロードします。 | Y | Y | Y |
| `help` | ライブ応答コマンドのヘルプ情報を提供します。 | Y | Y | Y |
| `jobs` | 現在実行中のジョブ、その ID と状態を表示します。 | Y | Y | Y |
| `persistence` | デバイス上のすべての既知の永続化メソッドを表示します。 | Y | N | N |
| `processes` | デバイスで実行されているすべてのプロセスが表示されます。 | Y | Y | Y |
| `registry` | レジストリ値を表示します。 | Y | N | N |
| `scheduledtasks` | デバイス上のすべてのスケジュールされたタスクを表示します。 | Y | N | N |
| `services` | デバイス上のすべてのサービスを表示します。 | Y | N | N |
| `startupfolders` | デバイス上のスタートアップ フォルダー内のすべての既知のファイルを表示します。 | Y | N | N |
| `status` | 特定のコマンドの状態と出力を表示します。 | Y | Y | Y |
| `trace` | ターミナルのログ モードをデバッグに設定します。 | Y | Y | Y |

#### 高度なコマンド

次のコマンドは、**高度な**ライブ応答コマンド実行する権限が付与されているユーザー ロールで使用できます。 ロールの割り当ての詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

| コマンド | 説明 | Windows および Windows Server | macOS | Linux |
| --- | --- | --- | --- | --- |
| `analyze` | さまざまな解析エンジンを使用してエンティティを分析し、判定に達します。 | Y | N | N |
| `collect` | デバイスからフォレンジック パッケージを収集します。 | N | Y | Y |
| `isolate` | Defender for Endpoint サービスへの接続を維持しながら、デバイスをネットワークから切断します。 | N | Y | N |
| `release` | ネットワーク分離からデバイスを解放します。 | N | Y | N |
| `run` | デバイス上のライブラリから PowerShell スクリプトを実行します。 | Y | Y | Y |
| `library` | ライブ応答ライブラリにアップロードされたファイルを一覧表示します。 これらのファイルは、[ライブラリ管理] ページから表示および [管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-libraries-live-response) することもできます。 | Y | Y | Y |
| `putfile` | ライブラリからデバイスにファイルを書き込みます。 ファイルは作業フォルダーに保存され、デバイスが既定で再起動すると削除されます。 | Y | Y | Y |
| `remediate` | デバイス上のエンティティを修復します。 修復アクションは、エンティティの種類によって異なります。 <br>- **ファイル**: 削除<br>- **プロセス**: イメージ ファイルを停止、削除する<br>- **サービス**: イメージ ファイルを停止、削除する<br>- **レジストリ エントリ**: 削除<br>- **スケジュールされたタスク**: 削除<br>- **スタートアップ フォルダー項目**: ファイルを削除する<br><br> このコマンドには、前提条件のコマンドがあります。 `-auto` コマンドを修復と組み合わせて使用すると、前提条件のコマンドを自動的に実行できます。 | Y | Y | Y |
| `scan` | マルウェアの特定と修復に役立つクイック ウイルス対策スキャンを実行します。 | N | Y | Y |
| `undo` | 修復されたエンティティを復元します。 | Y | N | N |

注:

ライブ応答コマンドには、次のファイル サイズ制限 `putfile` 適用されます。

- Windows:300MB
- その他のプラットフォーム: 10 MB

### ライブ応答コマンドを使用する

コンソールで使用できるコマンドは、[Windows コマンド](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/windows-commands#BKMK_c)と同様原則に従います。

高度なライブ応答コマンドは、ファイルのダウンロードとアップロード、デバイスでのスクリプトの実行、エンティティに対する修復アクションの実行など、より強力なアクションを実行できる、より堅牢な一連のアクションを提供します。

ヒント

ライブ応答に使用されるファイルをアップロード、表示、管理するには、[ [ライブラリ管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-libraries-live-response) ] ページを参照してください。

#### デバイスからファイルを取得する

調査しているデバイスからファイルを取得するシナリオでは、 `getfile` コマンドを使用できます。 これにより、詳細な調査のためにデバイスからファイルを保存できます。

注:

次のファイル サイズ制限が適用されます。

- `getfile` 制限: 3 GB
- `fileinfo` 制限: 30 GB
- `library` 制限: 250 MB
- `library` 米国政府のクラウド環境での制限: 5 MB (既定)。 より高い制限を要求するには、サポート チケットを開きます。

#### バックグラウンドでファイルをダウンロードする

セキュリティ運用チームが影響を受けるデバイスの調査を続行できるように、ファイルをバックグラウンドでダウンロードできるようになりました。

- バックグラウンドでファイルをダウンロードするには、ライブ応答コマンド コンソールで、「`getfile <file_path> &`」と 入力します。
- ファイルがダウンロードされるのを待っている場合は、Ctrl + Z キーを押してバックグラウンドに移動できます。
- ファイルのダウンロードをフォアグラウンドにするには、ライブ応答コマンド コンソールで、「`fg <command_id>`」と 入力します。

次に、いくつかの例を示します:

| コマンド | 機能 |
| --- | --- |
| `getfile "C:\windows\some_file.exe" &` | *some\_file.exe*という名前のファイルのバックグラウンドでのダウンロードを開始します。 |
| `fg 1234` | コマンド ID *1234* のダウンロードをフォアグラウンドに返します。 |

#### ライブラリにファイルを配置する

ライブ応答には、ファイルを配置できるライブラリがあります。 ライブラリには、テナント レベルでライブ応答セッションで実行できるファイル (スクリプトなど) が格納されます。

ライブ応答を使用すると、PowerShell および Bash スクリプトを実行できます。ただし、スクリプトを実行するには、まずスクリプト ファイルをライブラリにアップロードする必要があります。

ライブ応答セッション中にデバイスで実行できる PowerShell および Bash スクリプトのコレクションを保持できます。

##### ライブラリにファイルをアップロードするには

ライブ応答セッション コンソールまたはライブラリ [管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-libraries-live-response) ページからライブラリにファイルをアップロードできます。

ライブ応答セッション コンソールからライブラリにファイルをアップロードするには:

注:

ライブラリにアップロードできる文字には制限があります。 英数字と一部の記号 (具体的には、 `-`、 `_`、または `.`) を使用します。

1. [ **ファイルをライブラリにアップロード] を選択します**。
2. **参照** を選択し、ファイルを選択します。
3. 簡単な説明を入力します。
4. 同じ名前のファイルを上書きするかどうかを指定します。
5. スクリプトに必要なパラメーターを知りたい場合は、[スクリプト パラメーター] チェックボックスを選択します。 テキスト フィールドに、例と説明を入力します。
6. **[確認]** を選択します。
7. (省略可能)ファイルがライブラリにアップロードされたことを確認するには、`library` コマンドを実行するか、[[ライブラリ管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-libraries-live-response)] ページをチェックします。

#### コマンドを取り消す

警告

Ctrl キーを押しながら C キーを押すと、Microsoft Defender ポータルのコマンドのみが取り消されます。 エージェント側のコマンドは停止しません。 "修復" などの操作の変更は、コマンドが取り消された場合でも続行される場合があります。

セッション中にポータルでコマンドを取り消すには、Ctrl キーを押しながら C キーを押します。

### スクリプトの実行

PowerShell/Bash スクリプトを実行する前に、まずライブラリにアップロードする必要があります。

スクリプトは、ライブ応答セッション コンソールまたはライブラリ管理ページから [ライブラリ](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-libraries-live-response) にアップロードできます。

セッションで署名されていない PowerShell スクリプトを使用する場合は、 [[高度な機能の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/advanced-features)] ページで設定を有効にする必要があります。

警告

署名されていないスクリプトの使用を許可すると、脅威にさらされる可能性があります。

スクリプトをライブラリにアップロードしたら、 `run` コマンドを使用してスクリプトを実行します。

### コマンド パラメーターを適用する

コマンド パラメーターを表示して適用するには、次の方法を使用します。

- 特定のコマンドの構文と使用可能なパラメーターを表示するには、組み込みのヘルプ コマンドを使用します。

    ```powershell
    help <command name>
    ```
- コマンドにパラメーターを適用する場合、パラメーターは固定順序に基づいて処理されることに注意してください。 次の例は、位置指定パラメーターを使用してコマンドを呼び出すための基本的な構文を示しています。

    ```powershell
    <command name> param1 param2
    ```
- 固定順序以外のパラメーターを指定する場合は、値を指定する前に、ハイフンでパラメーターの名前を指定します。 次の例は、名前付きパラメーターの使用法を示しています。

    ```powershell
    <command name> -param2_name param2
    ```
- 前提条件コマンドがあるコマンドを使用する場合は、フラグを使用できます。 次の例は、パスによってファイルをターゲットにし、前提条件コマンドを自動的に実行する方法を示しています。

    ```powershell
    <command name> -type file -id <file path> -auto
    ```

    または、検出されたファイルを自動的に修復するには、次のコマンドを実行します。

    ```powershell
    remediate file <file path> -auto
    ```

### サポートされている出力の種類

ライブ応答では、テーブルと JSON 形式の出力の種類がサポートされています。 コマンドごとに、既定の出力動作があります。 次のコマンドを使用して、好みの出力形式で出力を変更できます。

- `-output json`
- `-output table`

注:

スペースが限られているため、テーブル形式で表示されるフィールドが少なくなります。 出力の詳細を表示するには、JSON 出力コマンドを使用して詳細を表示できます。

### サポートされている出力パイプ

ライブ応答では、CLI とファイルへの出力パイプ処理がサポートされています。 CLI は既定の出力動作です。 出力をファイルにパイプ処理するには、次のコマンドを使用します: `[command] > [filename].txt`。

たとえば、プロセス リストを画面に表示する代わりにテキスト ファイルに保存するには、次に示すように出力をリダイレクトします。

```console
processes > output.txt
```

### コマンド ログを表示する

**コマンド ログ** タブを選択すると、セッション中にデバイスで使用されたコマンドが表示されます。 各コマンドは、次のような完全な詳細で追跡されます。

- ID
- コマンド ライン
- 期間
- 状態と入力または出力のサイド バー

### 制限事項

ライブ応答セッションとコマンドには、次の制限事項が適用されます。

- ライブ応答セッションは、一度に 50 のライブ応答セッションに制限されます。
- ライブ応答セッションの非アクティブタイムアウト値は 30 分です。
- 個々のライブ応答コマンドの時間制限は 10 分ですが、 `getfile`、 `findfile`、 `run`を除き、制限は 30 分です。
- ユーザーは、最大 5 つの同時セッションを開始できます。
- デバイスは一度に 1 つのセッションにのみ存在できます。
- 次のファイル サイズ制限が適用されます。

    - `getfile` 制限: 3 GB
    - `fileinfo` 制限: 30 GB
    - `library` 制限: 250 MB

    注:

    getfile 操作の正常な完了は、ファイル サイズと使用可能なネットワーク スループットの両方によって異なります。 低帯域幅環境では、ファイルがサポートされているサイズ制限内にある場合でも、コマンドタイムアウトに達する前にファイル転送が完了しない可能性があります。 必要に応じて、大きなファイルをより小さな部分に分割し、個別にダウンロードします。

### 関連記事

その他の例については、次の記事を参照してください。

- [ライブ応答コマンドの例](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response-command-examples)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/live-response-command-examples"} -->
## ライブ応答コマンドの例 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/live-response-command-examples
- Service: defender-endpoint / edr
- Article date: 2025-01-24
- Summary: Microsoft Defender for Endpointの基本的または高度なライブ応答コマンドを実行する方法と、その使用方法の例を参照してください。

ライブ応答で使用される一般的なコマンドについて説明し、通常の使用方法の例を参照してください。

持っているロールに応じて、基本または高度なライブ応答コマンドを実行できます。 基本的なコマンドと高度なコマンドの詳細については、「 [ライブ応答を使用してデバイス上のエンティティを調査する](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response)」を参照してください。

### `analyze`

```console
# Analyze the file malware.txt
analyze file c:\Users\user\Desktop\malware.txt
```

```console
# Analyze the process by PID
analyze process 1234
```

### `connections`

```console
# List active connections in json format using parameter name
connections -output json
```

```console
# List active connections in json format without parameter name
connections json
```

### `dir`

```console
# List files and sub-folders in the current folder (by default it will show relative paths [-relative_path])
dir
```

```console
# List files and sub-folders in the current folder, with their full path
dir -full_path
```

```console
# List files and sub-folders in a specific folder
dir C:\Users\user\Desktop\
```

```console
# List files and subfolders in the current folder in json format
dir -output json
```

### `fileinfo`

```console
# Display information about a file
fileinfo C:\Windows\notepad.exe
```

### `findfile`

```console
# Find file by name
findfile test.txt
```

### `get`

```console
# Download a file from a machine
get c:\Users\user\Desktop\work.txt
```

```console
# Download a file from a machine, automatically run prerequisite commands
get c:\Users\user\Desktop\work.txt -auto
```

注:

次のファイルの種類 *は、* ライブ応答内からこのコマンドを使用してダウンロードすることはできません。

- [ポイント ファイルを再解析する](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ifs/reparse-points)
- [スパース ファイル](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/fsutil-sparse)
- 空のファイル
- 仮想ファイル、またはローカルに完全に存在しないファイル

[PowerShell では](https://learn.microsoft.com/ja-jp/powershell/scripting/overview) 、これらのファイルの種類がサポートされています。

ライブ応答内からこのコマンドを使用して問題が発生した場合は、代わりに PowerShell を使用します。

### `library`

```console
# List files in the library
library
```

```console
# Delete a file from the library
library delete script.ps1
```

### `processes`

```console
# Show all processes
processes
```

```console
# Get process by pid
processes 123
```

```console
# Get process by pid with argument name
processes -pid 123
```

```console
# Get process by name
processes -name notepad.exe
```

### `putfile`

```console
# Upload file from library
putfile get-process-by-name.ps1
```

```console
# Upload file from library, overwrite file if it exists
putfile get-process-by-name.ps1 -overwrite
```

```console
# Upload file from library, keep it on the machine after a restart
putfile get-process-by-name.ps1 -keep
```

### `registry`

```console
# Show information about the values in a registry key
registry HKEY_CURRENT_USER\Console
```

```console
# Show information about a specific registry value (the double backslash \\ indicates a registry value versus key)
registry HKEY_CURRENT_USER\Console\\ScreenBufferSize
```

### `remediate`

```console
# Remediate file in specific path
remediate file c:\Users\user\Desktop\malware.exe
```

```console
# Remediate process with specific PID
remediate process 7960
```

```console
# See list of all remediated entities
remediate list
```

注:

現時点では、 `HKEY_USERS` reg hive は `remediate`ではサポートされていません。 これは既知の問題であり、調査中です。

### `run`

```console
# Run PowerShell script from the library without arguments
run script.ps1
```

```console
# Run PowerShell script from the library with arguments
run get-process-by-name.ps1 -parameters "-processName Registry"
```

注:

'**run**' や '**getfile**' などの実行時間の長いコマンドの場合は、コマンドの末尾にある '**&**' 記号を使用して、そのアクションをバックグラウンドで実行できます。 '**g**' 記号を使用する場合は、マシンの調査を続行し、'**fg**' 基本コマンドを使用して完了したときにバックグラウンド [コマンド](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response#basic-commands)に戻ることができます。

ライブ応答スクリプトにパラメーターを渡す場合、禁止されている文字 **';'、'** **&'**、**'|'**、**'!'**、'**$**' は含めないでください。

### `scheduledtask`

```console
# Get all scheduled tasks
scheduledtasks
```

```console
# Get specific scheduled task by location and name
scheduledtasks Microsoft\Windows\Subscription\LicenseAcquisition
```

```console
# Get specific scheduled task by location and name with spacing
scheduledtasks "Microsoft\Configuration Manager\Configuration Manager Health Evaluation"
```

### `undo`

```console
# Restore remediated registry
undo registry HKEY_CURRENT_USER\Console\ScreenBufferSize
```

```console
# Restore remediated scheduledtask
undo scheduledtask Microsoft\Windows\Subscription\LicenseAcquisition
```

```console
# Restore remediated file
undo file c:\Users\user\Desktop\malware.exe
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/live-response-library-methods"} -->
## ライブ応答ライブラリのメソッドとプロパティ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/live-response-library-methods
- Service: defender-endpoint / edr
- Article date: 2025-12-11
- Summary: ライブ応答ライブラリのメソッドとプロパティを使用する方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### プロパティ

| **プロパティ** | **型** | **説明** |
| --- | --- | --- |
| コマンド | Live Response コマンド コレクション | Command オブジェクトの配列。 [ライブ応答コマンド](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response#live-response-commands)を参照してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/local-agent-discovery-overview"} -->
## Microsoft Defender for EndpointによるローカルAIエージェント発見 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/local-agent-discovery-overview
- Service: defender-endpoint
- Article date: 2026-11-02
- Summary: Microsoft Defenderインベントリと調査機能を使用して、デバイスに構成されたローカル AI エージェントと MCP サーバーを検出する方法について説明します。

ローカル AI エージェントはユーザー レベルのアクセス許可で実行され、操作するデバイス上のファイル、ツール、サービスにアクセスできます。 どのエージェントが実行され、何に到達できるかを可視化しないと、セキュリティ チームは露出を評価したり、ガバナンスを適用したり、エージェント関連のインシデントに対応したりすることはできません。

Microsoft Defenderは、オンボード済みデバイス上でローカルAIエージェントとその設定されたMCPサーバーを検出します。 これらのエージェントは Microsoft Defender ポータルに表示されます。 これにより、セキュリティチームは組織内に存在するAIエージェントを一元的に把握できます。

[Image: 検出されたエージェントが一覧表示されたMicrosoft Defender ポータルのローカル AI エージェント インベントリを示すスクリーンショット。]

ローカルAIエージェントの検出方法を学び、エージェントとMCPサーバー構成のカバレッジを確認し、Microsoft Defenderポータルで発見されたエージェントを閲覧できます。

ヒント

Defender は、ローカル **エージェントの AI エージェント ランタイム保護** も提供します。 有効にすると、ランタイム保護はエージェントループ内のアクティビティを監視し、エージェントが操作する前に悪意のある命令をブロックします。 詳細については、「 [AI エージェントのランタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview)」を参照してください。

### エンドポイントでのローカル AI エージェントの検出

発見はエージェントの種類によります。 プロセスベースのディスカバリーでは、Defenderはエージェントのプロセスが実行されているのを観察することでエージェントを特定します。 ユーザーはエージェントのサービスを利用するためにプロンプトを提出したり、許可を得る必要はありません。 インベントリエントリーは、AIサービスの積極的な利用や成功したアクセスの証明にはなりません。

WindowsおよびmacOSでは、オンボーディングされたDefender for Endpointクライアントも定期的にエンドポイント上でインストールされたVS Code拡張機能データを収集します。 クライアントが実行中で、レポートを送信している必要があります。 この収集方法でエージェント インベントリを検出する場合、ウイルス対策のアクティブ モードも拡張機能の実行も必要ありません。 [サポートマトリックス](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-support-matrix#ai-agent-discovery-support)で、脚注1が付いたエントリーとそのプレビュー状況をご確認ください。

MCPサーバーの設定発見には依然としてアンチウイルスのアクティブモードとリアルタイム保護が必要です。 詳細および要件については、[ローカル AI エージェント探索の前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents#prerequisites)をご覧ください。

ローカルAIエージェントの発見はインストール済みソフトウェアの完全な在庫ではありません。 これは、Defender がエンドポイント上で監視するエージェントに対して、そのエージェントに関連付けられたデバイスとアカウントを含むセキュリティ コンテキストを提供します。 デバイスにインストールされている既知のソフトウェアを確認するには、[Microsoft Defender 脆弱性の管理のソフトウェアインベントリ](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-software-inventory)をご利用ください。

Defender がローカル AI エージェントを識別すると、そのエージェントは Microsoft Defender ポータル上で以下の情報を確認できる検出可能な資産として表示されます:

- **ローカル AI エージェント インベントリ**: デバイスとユーザーの関連付けと検出メタデータを含む、検出されたローカル AI エージェントの一元的なビュー。
- **露出マップ**: 潜在的な影響を評価するために、ローカル AI エージェント、デバイス、ID、およびそれらの ID がアクセスできるリソース間の視覚的な関係。
- **高度なハンティング**: Kusto 照会言語 (KQL) を使用して検出データを探索し、ローカル AI エージェントと、それらを実行しているユーザーのアクセス許可に基づいてアクセスできるリソースを調査します。

### サポートされているローカル AI エージェントと MCP サーバー構成

Defender は、ユーザー、デバイス、エージェントの種類の組み合わせとしてエージェントを定義します。 たとえば、Claudeコードが同じユーザーに対して同じデバイス上の 15 個の異なるプロジェクト フォルダーで実行されている場合、インベントリに 1 つのエージェント エントリとして表示されます。

DefenderはWindowsやmacOSのエンドポイントでローカルAIエージェントを発見します。 これには、コマンド ライン、デスクトップ アプリ、エージェント IDE、VS Code 拡張機能、およびクローベースのローカル エージェント実装から実行されるエージェントが含まれます。 Microsoft Defenderはこれらのエージェントに関連するローカルおよびリモートのMCPサーバー設定も検出できます。

エージェント、オペレーティングシステム、MCPサーバー構成ごとのカバレッジについては、[Microsoft Defender for Endpoint AIエージェントサポートマトリックス](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-support-matrix)を参照してください。

Defender は、エージェントに関連付けられた MCP サーバーの構成を検出します。 利用可能な設定の詳細には、サーバー名、タイプ、エンドポイント、ローカルMCPサーバー起動に使用されるコマンドなどが含まれます。 エージェントは複数の設定済みMCPサーバーを持つことができます。 これらの詳細を問い合わせるには、「 [ローカルAIエージェントが使用するMCPサーバーとツールのレビュー](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents#review-the-mcp-servers-and-tools-that-local-ai-agents-use)」をご覧ください。

ローカル AI エージェントを検出して表示する方法については、「ローカル AI エージェントの [検出](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents)」を参照してください。

### より広範な AI セキュリティ機能

Microsoft Defenderの検出機能は、包括的な AI セキュリティ アプローチの一部です。 Microsoft Defenderは、貴組織のAIエコシステムにおいて次のような機能も備えています：

- **クラウドおよびプラットフォーム エージェントの検出**: Microsoft Copilot Studio、Microsoft Foundry、Amazon Web Services (AWS) Bedrock、および Google Cloud Platform (GCP) Vertex AI を使用して構築されたエージェントを検索します。
- **脅威の検出と調査**:アラートを関連付け、セキュリティインフラにおける不審なエージェントの行動を調査します。

これらの機能とその適用方法の詳細については、「[Microsoft Defenderを使用して新たな脅威や脆弱性から AI 資産を保護する](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/defender-security-for-ai)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-device-control-configure"} -->
## macOSでMicrosoft Defender for Endpoint Device Controlを設定 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-configure
- Service: defender-endpoint / macos
- Article date: 2026-09-17
- Summary: Microsoft Intune、Jamf Pro、またはローカルテストポリシーを用いて、macOS上でMicrosoft Defender for Endpoint Device Controlポリシーを作成、検証、デプロイ、検証します。

デバイス制御ポリシーを作成・検証し、Microsoft IntuneまたはJamf Proを使ってmacOSデバイスに展開します。 また、管理型デバイスにデプロイする前に、テストMacにローカルでポリシーを適用することもできます。 デバイス制御の機能、ポリシー設定、要件については、[macOSのMicrosoft Defender for Endpoint Device Control](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-overview)をご覧ください。

### 前提条件

- [デバイス制御要件](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-overview#requirements)の完了および[エンドポイント準備](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-overview#prepare-your-endpoints)。
- [管理ツールに必要な権限](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-overview#permissions)を確認しましょう。
- 展開方法の要件:
    - **Microsoft Intune**:Intuneのサブスクリプションと[Defender for EndpointをIntuneでインストール・オンボーディング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune)します。

        Microsoft IntuneはDefender for Endpointの一部ではない別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。
    - **Jamf Pro**:Jamf Proのサブスクリプション、[Jamf Proを使用したDefender for Endpointのインストールとオンボーディング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-jamf)、[Jamf Proの使用でフルディスクアクセスが付与](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies#step-6-grant-full-disk-access-to-microsoft-defender-for-endpoint)されます。

        Jamf ProはDefender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていない別の製品です。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。

        Important

        Microsoftは統合シナリオをサポートするためにJamf Proに関する情報を提供していますが、このサードパーティ製品に対するトラブルシューティングサポートは提供していません。 Jamf Pro特有の問題については、Jamfサポートまでお問い合わせください。
    - **手動テスト**: モバイル デバイス管理 (MDM) で管理されるデバイス制御ポリシーがないテスト用 Mac に、Defender for Endpoint バージョン`101.23082.0018`以降を[手動でインストールおよびオンボードした](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-manually)場合。

### デバイス制御ポリシーの作成と検証

macOSのデバイス制御ポリシーは、設定、デバイスグループ、ルールを含む1つのJSONオブジェクトです。 ポリシープロパティの説明については、「 [デバイス制御ポリシーを理解する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-overview#understanding-policies)」を参照してください。

1. [Kingstonのサンプルを除くリムーバブルメディアの拒否](https://github.com/microsoft/mdatp-devicecontrol/blob/main/macOS/policy/samples/deny_removable_media_except_kingston.json)や、他の[Device Controlポリシーのサンプル](https://github.com/microsoft/mdatp-devicecontrol/tree/main/macOS/policy/samples)を出発点として使ってください。
2. ポリシー構造を [Device ControlポリシーのJSONスキーマ](https://github.com/microsoft/mdatp-devicecontrol/blob/main/macOS/policy/device_control_policy_schema.json)と照らして検証してください。
3. Defender for EndpointがインストールされているテストMacの`~/Downloads`フォルダにポリシーを`device-control-policy.json`として保存してください。
4. ターミナルで次のコマンドを実行します。

    ```bash
    mdatp device-control policy validate --path ~/Downloads/device-control-policy.json
    ```
5. ポリシーを展開または適用する前に、検証エラーを必ず解決してください。

### Microsoft Intuneを使ってポリシーを展開します

カスタムmacOS設定プロファイルを使ってIntuneを通じてポリシーを展開してください。

#### Appleの設定プロファイルを作成する

1. [デバイスコントロールのサンプル設定プロファイル](https://github.com/microsoft/mdatp-devicecontrol/blob/main/macOS/mobileconfig/demo.mobileconfig)をダウンロードしてください。
2. `deviceControl`辞書で、`policy`文字列のJSON値を検証済みのDevice Controlポリシーに置き換えてください。
3. `DC_in_dlp`機能を有効にする`dlp`設定はそのままにしてください。
4. このファイルを `device-control.mobileconfig` として保存します。

#### 構成プロファイルを展開します

IntuneでカスタムmacOS設定プロファイルを作成します。 詳細な手順については、[Microsoft Intuneの「Appleデバイスに追加カスタム設定](https://learn.microsoft.com/ja-jp/intune/device-configuration/templates/configure-custom-settings-apple)」をご覧ください(新しいタブでリンクが開きます)。

1. **デバイス|**の**ポリシー**タブでMicrosoft Intune管理センターの[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/~/configuration](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/%7E/configuration)設定ページで**作成**&gt;**新ポリシー**を選択します。
2. 次の設定を使用します。

    - **プラットフォーム**: **macOS** を選択します。
    - **プロファイルの種類**: **[テンプレート**] を選択します。
    - **テンプレート名**: **カスタム**を選択します。
3. **カスタム**ウィザードでは、**設定タブ**の以下の設定をご利用ください:

    - **構成プロファイル名**: `Microsoft Defender device control`などの記述名を入力します。
    - **展開チャネル**: **デバイスチャネル**を選択します。
    - **構成プロファイルファイル**:作成した `device-control.mobileconfig` ファイルを選択します。

### Jamf Proを使ってポリシーを展開してください

Defender for Endpointのプリファレンススキーマを使って、Jamf Proのコンピュータ設定プロファイルにデバイス制御ポリシーを追加してください。

1. 現在の[Defender for Endpointの優先順位スキーマ](https://github.com/microsoft/mdatp-xplat/blob/master/macos/schema/schema.json)をダウンロードしてください。
2. Jamfの指示に従って [カスタムコンピュータ構成プロファイルを展開](https://learn.jamf.com/r/technical-articles/Deploying_Custom_Computer_Configuration_Profiles_Using_the_Application_and_Custom_Settings_Payload)してください。
3. 以下のDefender専用設定をご利用ください:

    - **選好領域**: `com.microsoft.wdav`の登場。
    - **スキーマ**:ダウンロードした `schema.json` ファイルをアップロードします。
    - **プロパティ**: **デバイス制御**を追加し、次に **デバイス制御ポリシー**を追加します。
    - **値**:完全なDevice ControlポリシーのJSONを貼り付けます。
    - **スコープ**:対象となるmacOSデバイスを含むコンピュータグループを選択します。
4. 設定プロファイルを保存してデプロイしてください。

### ポリシーを手動でテストしてください

手動ポリシー展開は、本番環境でのみ使用してください。 本番環境では、Microsoft IntuneまたはJamf Proを使ってデバイス制御を展開します。

1. 検証済みポリシーをテストMacに適用します:

    ```bash
    mdatp config device-control policy set --path ~/Downloads/device-control-policy.json
    ```
2. ポリシー変更をテストするには、JSONファイルを編集し、検証し、更新されたポリシーを適用するコマンドを再度実行します。

### デバイス制御の検証

ポリシーを展開または適用した後、ターミナルで以下のコマンドを使ってターゲットMacのデバイス制御を確認してください。

1. デバイス制御の状態を確認:

    ```bash
    mdatp health --details device_control
    ```

    コマンドは以下の例のような出力を返します。

    ```console
    active                                      : ["v2"]
    v1_configured                               : false
    v1_enforcement_level                        : unavailable
    v2_configured                               : true
    v2_state                                    : "enabled"
    v2_sensor_connection                        : "created_ok"
    v2_full_disk_access                         : "approved"
    ```

    以下の値を確認してください:

    - `active`: 有効なポリシーバージョンを一覧:
        - `[]`: デバイスコントロールが設定されていません。
        - `["v1"]`:バージョン1が有効です。 バージョン1は時代遅れで、このドキュメントには含まれていません。
        - `["v2"]`: バージョン2が有効です。
        - `["v1", "v2"]`: 両方のバージョンが有効です。 バージョン1の設定を削除してください。
    - `v1_configured`バージョン1構成が適用されているかどうかを示します。
    - `v1_enforcement_level`バージョン1が有効になったときの強制レベルを表示します。
    - `v2_configured`バージョン2構成が適用されているかどうかを示します。 有効な構成では `true` と表示されます。
    - `v2_state`バージョン2の状態を示します。 有効な構成は `enabled` を示します。
    - `v2_sensor_connection`:システム拡張への接続を示します。 正常に動作している接続では、`created_ok` と報告されます。
    - `v2_full_disk_access`フルディスクアクセスが承認されているかどうかを示します。 値が `approved`でなければ、Device Controlは一部のまたはすべての操作を阻止しない場合もあります。
2. 効果的なデバイス制御の設定をご覧ください:

    ```bash
    mdatp device-control policy preferences list
    ```

    コマンドは以下の例のような出力を返します。

    ```console
    .Preferences
    |-o UX
    | |-o Navigation Target: "https://www.microsoft.com"
    |-o Features
    | |-o Removable Media
    |   |-o Disable: false
    |-o Global
      |-o Default Enforcement: "allow"
    ```

    出力の **デフォルト強制** 値を確認してください。
3. 展開されたルールをご覧ください:

    ```bash
    mdatp device-control policy rules list
    ```
4. ポリシーで言及されているグループをご覧ください:

    ```bash
    mdatp device-control policy groups list
    ```
5. ポリシーが許可する、拒否する、または監査する保護された操作を検証してください。

### 手動で適用したポリシーを削除してください

テスト終了後にテストMacからローカルポリシーを削除してください:

```bash
mdatp config device-control policy reset
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-device-control-overview"} -->
## Microsoft Defender for Endpoint の macOS 向けデバイス制御 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-overview
- Service: defender-endpoint / macos
- Article date: 2026-09-17
- Summary: Device Control for macOSが、要件、ポリシー、ステータス、レポート、制限など、リムーバブルストレージや周辺機器の管理方法について学びましょう。

macOS上のMicrosoft Defender for Endpointにおけるデバイス制御は、リムーバブルストレージや接続デバイスへのアクセスを管理することで組織データを保護します。 デバイスコントロールを使って以下にできます:

- 取り外し可能なストレージへのアクセスを監査、許可、または禁止します。
- iOSデバイス、ポータブルデバイス、Apple File System(APFS)暗号化デバイス、Bluetoothメディアへのアクセスを除外の有無にかかわらず管理できます。

### 要件

デバイス制御を設定する前に、以下の要件を満たしていることを確認してください。

- Defender for Endpoint Plan 1の機能を含むサブスクリプションです。 ライセンスの詳細については、以下をご覧ください:
    - [Microsoft 365 Enterpriseプラン比較](https://go.microsoft.com/fwlink/p/?LinkID=2139145&amp;clcid=0x409&amp;culture=&amp;country=us)
    - [ビジネス向け Microsoft 365 のサブスクリプションとライセンスについて](https://learn.microsoft.com/ja-jp/microsoft-365/commerce/licenses/subscriptions-and-licenses)
- macOSのサポートバージョンです。 詳細については、[macOSのシステム要件に関するMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites#system-requirements)をご覧ください。
- Defender for Endpoint バージョン `101.96.85` (2023 年 1 月) 以降。
- Defender for EndpointはターゲットmacOSデバイスにインストールされ、オンボーディングされました。

#### Permissions

デバイス制御ポリシーを展開するために必要な権限は、管理ツールによって異なります:

- **Microsoft Intune**:**ポリシーおよびプロファイルマネージャー**の役割を持ち、ポリシーを受け取るユーザーやデバイスに対してスコープを持つアカウントです。 詳細については、 [ポリシー権限およびプロファイルマネージャー](https://learn.microsoft.com/ja-jp/intune/fundamentals/role-based-access-control/ref-built-in-roles#policy-and-profile-manager)権限をご覧ください。
- **Jamf Pro**:コンピュータ設定プロファイルの更新と展開が可能なアカウントです。

### エンドポイントを準備する

デバイス制御ポリシーを展開する前に:

- `com.microsoft.dlp.daemon`にフルディスクアクセスを許可します。 現在の [Full Disk Access設定プロファイル](https://github.com/microsoft/mdatp-xplat/blob/master/macos/mobileconfig/profiles/fulldisk.mobileconfig) にはこの権限が含まれています。
- エンドポイントのDefender設定で、`DC_in_dlp`と名付けられたデータ損失防止(DLP)機能を有効にし、その状態を`enabled`に設定します。

Terminalで以下のコマンドを実行して、Defender for Endpointのバージョンを検証します:

```bash
mdatp version
```

### 展開方法を選択する

デバイス制御ポリシーを展開またはテストするには、以下のいずれかの方法を用いてください:

- **[Microsoft Intune](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-configure#deploy-the-policy-by-using-microsoft-intune)**:IntuneのカスタムmacOS設定プロファイルを使って管理デバイスにポリシーを展開します。

    Microsoft IntuneはDefender for Endpointの一部ではない別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。
- **[Jamf Pro](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-configure#deploy-the-policy-by-using-jamf-pro)**:Jamf Proのコンピュータ設定プロファイル内のDefender for Endpointのプリファレンススキーマを用いて、管理対象デバイスにポリシーを展開します。

    Jamf ProはDefender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていない別の製品です。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。
- **[手動テスト](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-configure#test-the-policy-manually)**:管理されたデバイスに展開する前に、テストMacの1台にローカルポリシーを適用してください。

### デバイス制御ポリシーについて

macOSのデバイス制御ポリシーは、3つの必須トップレベルプロパティを持つ1つのJSONオブジェクトで構成されています。

- `settings`: 有効化されたデバイスタイプ、デフォルトの強制、通知リンクを定義します。
- `groups`: デバイスファミリー、ベンダーID、製品ID、シリアル番号、暗号化状態などのプロパティに基づいてデバイスの集合を定義します。
- `rules`:1つ以上のデバイスグループのアクセス動作を定義します。

注:

[Device Controlポリシーのサンプル](https://github.com/microsoft/mdatp-devicecontrol/tree/main/macOS/policy/samples)を使ってポリシーのプロパティを理解しましょう。

また、[Device Controlポリシー変換スクリプト](https://github.com/microsoft/mdatp-devicecontrol/tree/main/python#readme)を使って、WindowsポリシーをmacOSに、macOSバージョン1のポリシーをバージョン2に変換することもできます。

macOS のデバイス制御に関する 既知の問題 があり、お客様がポリシーを作成するときに考慮する必要があります。

#### ベスト プラクティス

macOS版デバイスコントロールとWindows版デバイスコントロールは類似の機能を持っていますが、両OSはデバイス管理方法が異なります。

- macOSには集中型のデバイス マネージャーやデバイスビューはありません。 デバイスコントロールは、デバイスとやり取りするアプリケーションのアクセスを許可または拒否します。 その結果、macOSはより細かな アクセスタイプを提供します。 例えば、`portableDevice`ポリシーは`download_photos_from_device`を許可または拒否できます。
- 特定の操作を制御する必要がある場合は、 `generic_read`、 `generic_write`、 `generic_execute` を使いましょう。 汎用アクセスタイプを使用するポリシーは、後に追加されたより具体的なアクセスタイプを引き続きカバーしています。
- デバイスタイプのすべての操作をブロックするには、汎用アクセスタイプを使用する `deny` ポリシーを作成します。 一部の操作は、実行するアプリケーションがmacOSのDevice Controlでサポートされていない場合に残る場合があります。

### デバイス制御ポリシー リファレンス

以下のセクションを使って、デバイス制御ポリシー内の設定、グループ、クエリ、節、ルール、強制動作、アクセスタイプを定義します。

#### 設定

`settings`オブジェクトを使ってデバイスタイプを有効にし、デフォルトの強制設定を行い、通知へのリンクを追加してください。

| 財産 | 説明 | オプション |
| --- | --- | --- |
| `features` | 特定のデバイスタイプに対してデバイス制御を有効または無効化します。 | 各デバイスタイプについて、保護を有効にするには`disable``false`に設定し、無効化するには`true`を設定してください。 この記事では、 `removableMedia`、 `appleDevice`、 `portableDevice`、 `bluetoothDevice`について説明します。 既定値は `true` です。 |
| `global` | ルールが一致しなかった場合にアクションを使うように設定します。 | `defaultEnforcement`を`allow`(デフォルト)か`deny`に設定してください。 |
| `ux` | デバイス制御通知へのリンクを追加します。 | `navigationTarget``https://support.contoso.com`のようなURLに設定してください。 |

#### グループ

`groups`アレイには1つ以上のデバイスグループオブジェクトが含まれます。

| 財産 | 説明 | オプション |
| --- | --- | --- |
| `$type` | グループの種類を特定します。 | `device` を使用してください。 |
| `id` | グループの一意の識別子を指定します。 | ユニバーサル・ユニーク識別子(UUID)を使用してください。 [New-Guid](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.utility/new-guid)コマンドレットかmacOSの`uuidgen`コマンドを使って生成してください。 |
| `name` | グループに親しみやすい名前を指定します。 | 紐を使え。 |
| `query` | グループに含まれるデバイスを定義します。 | バイナリまたは単項クエリを使いましょう。 |

#### クエリ

Device Controlは、節を組み合わせた二進クエリと、別のクエリを否定する単項クエリをサポートしています。

| `$type`値 | 必須プロパティ | Behavior |
| --- | --- | --- |
| `all` または `and` | `clauses` | 装置はすべての条項に適合しなければなりません。 |
| `any` または `or` | `clauses` | 装置は少なくとも一つの条項に一致しなければなりません。 |
| `not` | `query` | 入れ子問いを無効にします。 |

クエリを入れ子にすることができます。 その他の例については、「 [サンプル ポリシー](https://github.com/microsoft/mdatp-devicecontrol/blob/ae2e00ee7f12e024f931357b6e5a22bf589c4053/macOS/policy/samples/deny_removable_media_sc_cards.json#L17-L43)」を参照してください。

#### 条項

各節には `$type` 性質と対応する `value`が必要です。

| 条項`$type` | 価値 | 説明 |
| --- | --- | --- |
| `primaryId` | `apple_devices`、`removable_media_devices`、`portable_devices`または`bluetooth_devices` | サポートされているデバイスファミリーにマッチしています。 |
| `vendorId` | 4桁の十六進文字列 | デバイスのベンダーIDと一致します。 |
| `productId` | 4桁の十六進文字列 | デバイスの製品IDと一致します。 |
| `serialNumber` | String | デバイスのシリアル番号と一致します。 この条項はシリアル番号のないデバイスには当てはまりません。 |
| `mediaSerialNumber` | Integer | セキュアデジタルカードのシリアル番号と一致します。 バージョン `101.26021` 以降で使用できます。 |
| `mediaProductName` | String | セキュアデジタルカードの製品名と一致します。 バージョン `101.26021` 以降で使用できます。 |
| `mediaApplicationId` | String | Secure DigitalカードのアプリケーションIDと一致します。 バージョン `101.26021` 以降で使用できます。 |
| `encryption` | `apfs` | APFS暗号化されたリムーバブルメディアデバイスと一致します。 |
| `groupId` | UUID 文字列 | 別のグループに属するデバイスと一致します。 ポリシーの前半で参照されたグループを定義してください。 |

`serialNumber`条項は接続されたデバイスに適用されます。 この条項は、 `mediaSerialNumber`条項、 `mediaProductName`条項、 `mediaApplicationId` 条項が、内蔵カードリーダー内のセキュアデジタルカードのようにデバイスに挿入されるメディアに適用されます。

#### アクセス ポリシールール

`rules`配列には1つ以上のアクセスポリシールールオブジェクトが含まれています。

| 財産 | 説明 | オプション |
| --- | --- | --- |
| `id` | ルールの一意の識別子を指定します。 | [New-Guid](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.utility/new-guid)や`uuidgen`で生成したUUIDを使いましょう。 |
| `name` | ルール名を指定します。 名前はユーザー通知に表示されることがあります。 | 紐を使え。 |
| `includeGroups` | このルールが適用されるためにデバイスが所属しなければならないグループを特定します。 省略された場合、このルールはすべてのデバイスに適用されます。 | グループ `id` 値を使いましょう。 複数のグループはANDロジックを使います。 |
| `excludeGroups` | ルールの適用を妨げるグループを特定します。 | グループ `id` 値を使いましょう。 複数のグループがORロジックを用いています。 |
| `entries` | 強制行動および管理されたアクセスタイプを定義します。 | 1つ以上のエントリオブジェクトを使いましょう。 |

各項目は以下の特性をサポートしています:

| 財産 | 必須 | 説明 |
| --- | --- | --- |
| `$type` | Yes | `removableMedia`、`appleDevice`、`portableDevice`、`bluetoothDevice`、または`generic`を指定します。 |
| `enforcement` | Yes | `allow`、`deny`、`auditAllow`、または`auditDeny`執行対象を指定します。 |
| `access` | Yes | 1つ以上のデバイス固有のまたは汎用アクセスタイプを指定します。 |
| `id` | No | エントリの任意のUUIDを指定します。 |

#### 施行

強制対象は、 `$type` 性質を必要とします。 一部の執行タイプは `options` 配列を支持または要求する場合もあります。

| 適用`$type` | サポートされている`options`値 | Behavior |
| --- | --- | --- |
| `allow` | `disable_audit_allow` | アクセスを許可します。 このオプションは、マッチする `auditAllow` エントリも設定されている場合のイベントを防ぎます。 |
| `deny` | `disable_audit_deny` | アクセスを拒否する。 このオプションは、マッチする `auditDeny` エントリが設定された際に通知やイベントが発生しないようにします。 |
| `auditAllow` | `send_event` | アクセス許可のイベントを送信します。 |
| `auditDeny` | `send_event` と `show_notification` | イベントを送信したり、アクセス拒否の通知を表示したりします。 |

#### アクセスの種類

サポートされるアクセスタイプはエントリーの入り `$type`によって異なります。

| エントリ`$type` | アクセス値 | 汎用アクセス | 説明 |
| --- | --- | --- | --- |
| `appleDevice` | `backup_device` | `generic_read` |  |
| `appleDevice` | `update_device` | `generic_write` |  |
| `appleDevice` | `download_photos_from_device` | `generic_read` | iOSデバイスからローカルデバイスに写真をダウンロードします。 |
| `appleDevice` | `download_files_from_device` | `generic_read` | iOSデバイスからローカルデバイスにファイルをダウンロードします。 |
| `appleDevice` | `sync_content_to_device` | `generic_write` | ローカルデバイスからiOSデバイスへのコンテンツを同期します。 |
| `portableDevice` | `download_files_from_device` | `generic_read` |  |
| `portableDevice` | `send_files_to_device` | `generic_write` |  |
| `portableDevice` | `download_photos_from_device` | `generic_read` |  |
| `portableDevice` | `debug` | `generic_execute` | Android Debug Bridge(ADB)へのアクセスを制御します。 |
| `removableMedia` | `read` | `generic_read` |  |
| `removableMedia` | `write` | `generic_write` |  |
| `removableMedia` | `execute` | `generic_execute` |  |
| `bluetoothDevice` | `download_files_from_device` | `generic_read` |  |
| `bluetoothDevice` | `send_files_to_device` | `generic_write` |  |
| `generic` | `generic_read` |  | ジェネリックリードにマッピングされたすべてのアクセスタイプに適用されます。 |
| `generic` | `generic_write` |  | GENERIC\_WRITE にマップされるすべてのアクセスの種類に適用されます。 |
| `generic` | `generic_execute` |  | ジェネリック実行にマッピングされたすべてのアクセスタイプに適用されます。 |

### エンドユーザーのエクスペリエンス

ポリシーが操作を拒否し、対応する `auditDeny` エントリに `show_notification`が含まれている場合、ユーザーは制限されたデバイスを特定するデバイス制御通知が表示されます。

ポリシーが `settings.ux.navigationTarget`を定義している場合、通知にはそのURLへのリンクが含まれています。

### デバイス制御の検証

ポリシーを展開した後、デバイス制御の状態を確認し、期待される設定、ルール、グループが有効かどうかを確認してください。 手順については「 [デバイス制御の検証](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-configure#verify-device-control)」を参照してください。

### デバイス制御レポートを見る

デバイス制御ポリシーイベントは、高度なハンティングおよびデバイス制御レポートで利用可能です。 詳細については、「 [デバイス制御イベントおよび情報の表示](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-report)」をご覧ください。

### ポリシーサンプルの使用

[デバイス制御ポリシーのサンプル](https://github.com/microsoft/mdatp-devicecontrol/tree/main/macOS/policy/samples)は、一般的なシナリオに対する完全なポリシーを提供しています。

#### 承認されたUSBデバイス以外のリムーバブルメディアは拒否

[キングストンサンプルを除く脱去メディアの拒否](https://github.com/microsoft/mdatp-devicecontrol/blob/main/macOS/policy/samples/deny_removable_media_except_kingston.json)は、以下の方法を示しています:

- リムーバブルメディア保護を有効にし、デフォルトの強制を `allow`に設定してください。
- すべてのリムーバブルメディア用に1つのグループ、承認されたデバイス用に別のグループを作成します。
- 承認されたグループ内のデバイス以外のリムーバブルメディアへのアクセスを読み書き、実行できません。
- 拒否された操作を監査したり、イベントを送信したり、ユーザー通知を表示したりします。

### 既知の問題

警告

macOS 27では、モバイルデバイス管理(MDM)プロファイルが`BluetoothAlways`権限を与えていても、ローカルユーザーはBluetooth Microsoft Defender for Endpointのアクセスを無効にできます`com.microsoft.dlp.agent`。 ユーザーがこの権限をオフにすると、Device ControlはBluetoothファイル転送を制限するポリシーを強制できませんが、MDMプロファイルは許可が許可されていると引き続き報告することがあります。

もしあなたの組織がDevice Controlを使ってBluetoothファイル転送を制限している場合:

- macOS 27を広く展開する前に、環境内でBluetoothポリシーの適用を検証してください。
- MDMプロファイルのインストール済みまたは許可状態だけをBluetooth強制が有効かどうかの確認として使わないでください。
- ユーザーに、システム設定 プライバシーとセキュリティ Bluetooth で Microsoft Defender の Bluetooth 権限を変更しないよう案内してください。

macOS 27 における関連するユーザー制御可能な権限、およびブラウザーと Web サイトのコンテキストでの保護オプションについては、[Microsoft Purview Endpoint DLP changes in macOS 27 overview (preview)](https://learn.microsoft.com/ja-jp/purview/endpoint-dlp-macos-27-changes) を参照してください。 Purviewのガイダンスで説明されている保護モードは、ユーザーがBluetooth権限を無効化することを妨げるものではありません。

警告

macOSのデバイス制御は、画像転送プロトコル(PTP)モードで接続されているAndroidデバイスのみを制限します。 デバイスコントロールはファイル転送、USBテザリング、MIDIモードを制限しません。

macOSのデバイス制御は、Xcodeで開発されたソフトウェアが外部デバイスに転送されることを防げません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-exclusions"} -->
## macOS でのMicrosoft Defender for Endpointの除外の構成と検証 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-exclusions
- Service: defender-endpoint / macos
- Article date: 2026-09-16
- Summary: macOS上のMicrosoft Defender for Endpointのファイル、フォルダ、プロセス、ファイル拡張子の除外設定と検証方法を学びましょう。

除外機能を使って、macOS上のMicrosoft Defender for Endpointが信頼されたファイル、フォルダ、プロセス、ファイル拡張子をスキャンするのを防ぎましょう。 除外はオンデマンドスキャン、リアルタイム保護(RTP)、行動監視(BM)に適用されますが、エンドポイントの検出および応答(EDR)の可視性は保持されます。

アンチウイルスの除外はアンチウイルス機能にのみ適用され、EDRには適用されません。 アンチウイルススキャンから除外されたファイルは、EDRアラートやその他の検出を引き起こすことがあります。

除外機能は、誤検出を回避したり、macOS上のDefender for Endpointによるパフォーマンス問題の軽減に役立ちます。 排除するプロセス、経路、または拡張を特定するには、 [リアルタイムの保護統計](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-perf)を使用します。

警告

除外を定義すると、macOS 上の Defender for Endpoint によって提供される保護が低下します。 除外を追加する前にリスクを評価したうえで、悪意がないと確信できるファイルのみを除外してください。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

### サポートされている除外の種類

macOS版Defender for Endpointは以下の除外タイプをサポートしています:

- **ファイル拡張子**:デバイス上の任意の拡張子を持つすべてのファイル。

    - **例**: `.test`
- **ファイル**:その完全なパスで識別される特定のファイル。

    - **例**:
        - `/var/log/test.log`
        - `/var/log/*.log`
        - `/var/log/install.?.log`
- **フォルダ**:指定されたフォルダ内のすべてのファイルを再帰的に管理します。

    - **例**:
        - `/var/log/`
        - `/var/*/`
- **プロセス**:特定のプロセスで、その完全なパスまたはファイル名で識別され、プロセスによって開かれたすべてのファイルが識別されます。 フル パスを使用することをお勧めします。

    - **例**:
        - `/bin/cat`
        - `cat`
        - `c?t`

重要

排除パスはシンボリックリンクではなく、ハードリンクでなければなりません。 パスがシンボリックリンクかどうかを確認するには、 `file <path-name>`を実行します。

#### ファイル、フォルダー、プロセスの除外に関するサポートワイルドカード

ファイル、フォルダ、プロセスの除外を定義する際には、以下のワイルドカードパターンを使用できます:

- **アスタリスク (`*`)**: 0文字を含む任意の数の文字に一致します。 このワイルドカードがパスの最後に使われなければ、1つのフォルダだけを置き換えます。

    - `*`ワイルドカードがパスの最後に現れると、そのワイルドカードの親ファイルとサブフォルダすべてが一致します。
    - **例**:
        - `/var/*/tmp`:
            - **含まれる**もの: `/var/abc/tmp` および `/var/def/tmp` のファイルおよびそれらのサブフォルダ。
            - **含まれない**のは `/var/abc/log` や `/var/def/log`。
        - `/var/*/`:
            - **含まれる**もの: `/var` およびそのサブフォルダ内のファイル。
- **クエスチョンマーク(`?`):**任意の単一文字に一致します。

    - **例**: `file?.log`
        - **含まれるもの**: `file1.log` と `file2.log`。
        - **含まれない**: `file123.log`。

注:

macOS 上のエンドポイントのDefenderは、除外を評価するときに、固定リンクの解決を試みます。 除外にワイルドカードが含まれている場合、またはターゲット ファイル ( `Data` ボリューム上) が存在しない場合、ファーム リンク解決は機能しません。

### アンチウイルス除外の追加に関するベストプラクティス

アンチウイルス除外のセキュリティ影響を制限するために、以下の方法を用いてください。

- 提出者、日付、申請、理由、除外の詳細をセキュリティ管理者のみがアクセスできる中央の場所に記録してください。
- 各除外事項に有効期限を設定しましょう。 独立系ソフトウェアベンダーが誤検出や高いCPU使用率を防ぐために調整できないと確認すれば、除外は有効期限を設けない場合があります。
- 他のアンチマルウェア製品から除外事項を自動的にコピーしないでください。 除外事項はmacOS版Defender for Endpointには適用されないかもしれません。
- 頻繁に変更されない既知のアプリケーションファイルについては、アンチウイルス除外の代わりに [ファイルハッシュ許可インジケー](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file) ターを検討してください。
- アンチウイルス除外が必要な場合は、できるだけ具体的に設定してください。 ファイルやフルプロセスパスが要件を満たす場合は、広範なフォルダ拡張子やファイル拡張子の除外は避けてください。

### 除外を構成する

除外を設定するには、以下のいずれかの方法を用いてください。

#### 設定プロファイルを使って除外を設定できます

除外事項を含む設定プロファイルを展開するために、Microsoft Intune、Jamf Pro、またはその他のモバイルデバイス管理ソリューションを使用してください。 プリファレンスキー、サポートされる値、設定プロファイルの例については、[macOSの「Set Preferences for Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)」をご覧ください。

#### エンドポイント セキュリティ設定管理にDefenderを使用して除外を構成する

注:

始める前に、[Defender for Endpointのセキュリティ設定管理の前提](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/security-settings-management#prerequisites)条件を必ず確認してください。

Microsoft Intune管理センターやMicrosoft Defenderポータルを使って除外をエンドポイントのセキュリティポリシーとして管理し、Microsoft Entraグループにポリシーを割り当てることができます。 セキュリティ設定管理を初めて使う場合は、以下の手順を踏んでください:

##### ステップ1:macOSのセキュリティ設定管理を有効にする

https://security.microsoft.com/securitysettings/endpoints/configuration_managementの Microsoft Defender ポータルの**執行範囲**ページで、「**設定管理を有効にする**」セクションで **macOS デバイス**を選択し、以下のいずれかの値を選択します。

- 「 **タグ付けされたデバイス」** を選択して、選択したデバイスでセキュリティ設定の管理をテストします。 各テストデバイスに `MDE-Management` タグを追加します。 手順やその他のタグ付け方法については、「 [デバイスタグの作成および管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags#create-tags)」を参照してください。
- すべての **デバイスを選択して、** 対象となるすべてのmacOSデバイスを登録してください。

ほとんどのデバイスは数分以内に割り当てられたポリシーを登録・適用しますが、一部のデバイスは最大24時間かかることもあります。

##### ステップ2:Microsoft Entraデバイスグループを作成する

macOSのオペレーティングシステムタイプに基づいた動的なMicrosoft Entraデバイスグループを作成します。 動的メンバーシップは自動的にマッチングデバイスを追加するため、グループメンバーシップを手動で管理する必要はありません。 セキュリティ[設定管理については、「Microsoft Entraグループを作成する](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/security-settings-management#create-microsoft-entra-groups)」をご覧ください。

##### ステップ3:macOS除外ポリシーを作成する

詳細な手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy) 」(リンクが新しいタブで開きます)をご覧ください。

https://security.microsoft.com/policy-inventory?osPlatform=MacのDefenderポータルの**エンドポイントセキュリティポリシー**ページの**macOSポリシー**タブでポリシーを作成する際は、以下の特定の設定をご利用ください:

- **プラットフォームを選択し**てください: **macOS**を選択します。
- **テンプレートを選択し**てください:**Microsoft Defender Antivirusの除外事項**を選択します。

ポリシー作成ウィザードでは、以下の設定をご利用ください:

- **設定タブ**:
    - **アンチウイルスエンジン**のセクションで**追加**」を選択します。
    - **タイプ** **ではパス、** **ファイル拡張子**、**ファイル名**を選択します。
    - **追加設定**では**「インスタンス構成**」を選択し、除外項目を追加します。
- **割り当てタブ**:割り当てグループの制限は、Defender for Endpointのセキュリティ設定管理で管理されるデバイスに適用されます。 詳細については、「 [割り当て」の手順を](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy)参照してください。

#### エンドポイント アプリのDefenderからの除外を構成する

管理者がユーザー定義の除外を許可している場合は、以下の手順でDefender for Endpointアプリ内で直接除外事項を追加してください:

1. Defender for Endpointアプリを開いてください。
2. 設定 **管理**で「 **除外を追加」または「削除**...」を選択します。

    [Image: Defender for Endpointアプリの「除外管理」ページのスクリーンショットです。]
3. 除外タイプを選択し、指示に従ってください。

管理者は `exclusionsMergePolicy` の優先設定を使ってユーザー定義の除外を許可または禁止できます。 詳細は「 [除外合併ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences#exclusion-merge-policy)」をご覧ください。

#### コマンド ラインを使用して除外を構成する

管理者がユーザー定義の除外を許可していれば、ターミナルから除外を管理できます。 利用可能なサブコマンドやオプションを見るには、 `mdatp exclusion` コマンドを実行してください:

```bash
mdatp exclusion
```

##### コマンドの構文

以下の構文は、利用可能な除外サブコマンド、オプション、値をまとめています。

```text
mdatp exclusion {extension {add|remove} --name <extension> | file {add|remove} --path <file-path> | folder {add|remove} --path <folder-path> | process {add|remove} {--path <process-path> | --name <process-name>} | list}
```

除外値にワイルドカードが含まれている場合は、その値を二重引用符で囲みます。 この構文により、 `mdatp` 処理前にシェルがワイルドカードを展開するのを防ぎます。

##### ファイル拡張子の除外情報の追加または削除

以下のコマンドは、 `.txt` ファイル拡張子の除外を追加および削除します:

```bash
mdatp exclusion extension add --name .txt

mdatp exclusion extension remove --name .txt
```

##### ファイルの除外追加または削除

以下のコマンドはファイルの除外を追加および削除します:

```bash
mdatp exclusion file add --path /var/log/dummy.log

mdatp exclusion file remove --path /var/log/dummy.log
```

##### フォルダ除外の追加または削除

以下のコマンドは、フォルダーの除外を追加または削除します:

```bash
mdatp exclusion folder add --path /var/log/

mdatp exclusion folder remove --path /var/log/
```

以下のコマンドはワイルドカードを使うフォルダ除外機能を追加します:

```bash
mdatp exclusion folder add --path "/var/*/tmp"
```

##### プロセス除外の追加または削除

プロセスはパス全体やファイル名で識別できます。 フルパスを使用することをお勧めします。 以下のコマンドは、フルパスによるプロセス除外の追加および削除を行います:

```bash
mdatp exclusion process add --path /bin/cat

mdatp exclusion process remove --path /bin/cat
```

完全なコマンド参照については、[macOSリソースのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-resources#configuring-from-the-command-line)をご覧ください。

### 除外事項をEICARテストファイルで検証してください

[EICARテストファイル](https://www.eicar.org/download-anti-malware-testfile/)は、アンチウイルス製品によってマルウェアとして認識される標準的な文字列を含む小さく無害なテキストファイルです。 本物のマルウェアを使わずに除外が機能するかどうか安全に確認できます。 macOS版Defender for Endpointはファイル名ではなく、その内容でファイルを検出します。

除外をテストする前に、リアルタイム保護が有効になっているかを確認してください。 以下のコマンドを実行し、`true` が返されることを確認します:

```bash
mdatp health --field real_time_protection_enabled
```

EICARテストファイルは、検証したい除外事項とファイル名、拡張子、場所が一致するように作成してください:

- 特定のファイル名を使うか、特定のフォルダにファイルを作成してファイルやフォルダの除外を検証してください。
- 除外された拡張子のファイル名を使って、その除外を検証してください。

もしDefender for Endpointがファイルを検出した場合、除外は機能しません。 ファイルが存在し、Defender for Endpointが検出しなければ除外は機能します。

これらのステップは、ファイル、フォルダ、ファイル拡張子の除外を検証するために設計されています。 ファイルの作成や開くプロセスによって異なるプロセス除外の一般的なテストは提供されていません。

除外事項に合致するEICARテストファイルを作成するには、以下のいずれかの方法を用いてください。

- **インターネットアクセスの場合**: `test.txt` を除外に合うファイル名またはパスに置き換え、次のコマンドを実行します:

    ```bash
    curl -o test.txt https://secure.eicar.org/eicar.com.txt
    ```
- **インターネット接続がない場合は**、除外 `test.txt` ファイル名またはパスに変更し、次のコマンドを実行します。

    ```bash
    echo 'X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*' > test.txt
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-health-status"} -->
## macOS 上の Defender for Endpoint でのエージェントの正常性の問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-health-status
- Service: defender-endpoint / macos
- Article date: 2025-06-06
- Summary: macOS Defender エージェントの正常性に関する問題を調査する

### Defender for Endpoint の正常性状態

次の表に、 `mdatp health` コマンドの実行時に返される値とそれに対応する説明を示します。

| 値 | 説明 |
| --- | --- |
| `app_version` | Microsoft Defender アプリケーションのバージョンを表示します。 |
| `automatic_definition_update_enabled` | `True` ウイルス対策定義の自動更新が有効になっている場合。それ以外の場合は、 `false`。 |
| `cloud_automatic_sample_submission_consent` | 現在のサンプル提出レベル。 次のいずれかの値を指定できます。  - **なし**: 疑わしいサンプルは Microsoft に送信されません。 - **safe**: 個人データを含まない不審なサンプルのみが自動的に送信されます。 この値は、この設定の既定値です。 - **すべて**: 疑わしいサンプルはすべて Microsoft に送信されます。 |
| `cloud_diagnostic_enabled` | `True` オプションの診断データ収集が有効になっている場合。それ以外の場合は、 `false`。 Defender for Endpoint および Microsoft Defender ウイルス対策や Windows などのその他の製品およびサービスに関連する詳細については、「[Microsoft プライバシーに](https://go.microsoft.com/fwlink/?linkid=827576)関する声明」を参照してください。 |
| `cloud_enabled` | `True` クラウド配信の保護が有効になっている場合。それ以外の場合は、 `false`。 |
| `cloud_pin_certificate_thumbs` | ピン留めされたクラウド証明書のフィンガープリント。 |
| `conflicting_applications` | Microsoft Defender for Endpointと競合している可能性があるアプリケーションの一覧。 この一覧には、互換性の問題を引き起こすことが知られている他のセキュリティ製品やその他のアプリケーションが含まれますが、これに限定されません。 |
| `data_loss_prevention_status` | データ損失防止の状態。 次のいずれかの値を指定できます。  - **未知** - **unsupported\_os** - **サポートされていない OS バージョン** - **無効** - **不健康** - **休眠** - **準備** - **アクティブ** |
| `definitions_status` | ウイルス対策定義の状態。 次のいずれかの値を指定できます。  - **最新** - **更新** - **使用不可** |
| `definitions_updated` | 最後のウイルス対策定義の更新日時。 |
| `definitions_updated_minutes_ago` | 前回のウイルス対策定義の更新後の分数。 |
| `definitions_version` | ウイルス対策定義のバージョン。 |
| `edr_client_version` | デバイスで実行されている EDR クライアントのバージョン。 |
| `device_control_enforcement_level` | デバイス制御の有効化状況。 |
| `edr_configuration_version` | EDR 構成バージョン。 |
| `edr_device_tags` | デバイスに関連付けられているタグの一覧。 |
| `edr_early_preview_enabled` | EDR 早期プレビューの設定。 次のいずれかの値を指定できます。  - **無効** - **有効** |
| `edr_group_ids` | デバイスが関連付けられているグループ ID。 |
| `edr_machine_id` | Microsoft Defender ポータルで使用されるデバイス識別子。 |
| `engine_load_status` | ウイルス対策エンジンが実行されているかどうかを判断する状態。 次のいずれかの値を指定できます。  - **エンジンが読み込まれていない** - ウイルス対策エンジン プロセスが停止しています - **エンジンの読み込みに成功しました** - ウイルス対策エンジン プロセスが稼働しています |
| `engine_version` | ウイルス対策エンジンのバージョン。 |
| `healthy` | `True` 製品が正常な場合;それ以外の場合は、 `false`。 |
| `health_issues` | 正常性の問題がある場合はリスト表示します。 |
| `licensed` | `True` デバイスがテナントにオンボードされている場合。それ以外の場合は、 `false`。 |
| `log_level` | 製品の現在のログ レベル。 次のいずれかの値を指定できます。  - **情報** - **デバッグ** |
| `machine_guid` | ウイルス対策コンポーネントによって使用される一意のマシン識別子。 |
| `network_protection_enforcement_level` | ネットワーク保護のモード。 次のいずれかの値を指定できます。  - **無効** - ネットワーク保護に関連付けられているすべてのコンポーネントが無効になっています - **ブロック** - ネットワーク保護により、悪意のある Web サイトへの接続が防止されます - **audit** - ブロックの発生方法を確認する |
| `network_protection_status` | ネットワーク保護コンポーネントの状態 (macOS のみ)。 次のいずれかの値を指定できます。  - **開始中** - ネットワーク保護が開始されています - **failed\_to\_start** - エラーが原因でネットワーク保護を開始できませんでした - **started** - デバイスでネットワーク保護が実行されている - **再起動** - ネットワーク保護が再起動中 - **停止中** - ネットワーク保護が停止しています - **停止 -** ネットワーク保護が実行されていません |
| `org_id` | デバイスがオンボードされている組織。 デバイスがまだorganizationにオンボードされていない場合は、`unavailable`として表示されます。 オンボーディングの詳細については、「[Microsoft Defender for Endpoint へのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)」を参照してください。 |
| `passive_mode_enabled` | `True` ウイルス対策コンポーネントがパッシブ モードで実行されるように設定されている場合。それ以外の場合は、 `false`。 |
| `product_expiration` | 現在の製品バージョンがサポート終了に達した日時。 |
| `real_time_protection_available` | `True` リアルタイム保護コンポーネントが正常な場合。それ以外の場合は、 `false`。 |
| `real_time_protection_enabled` | `True` リアルタイムウイルス対策保護が有効になっている場合。それ以外の場合は、 `false`。 |
| `real_time_protection_subsystem` | リアルタイム保護を提供するために使用されるサブシステム。 リアルタイム保護が想定どおりに動作していない場合は、 `unavailable`として表示されます。 |
| `release_ring` | リリース リング。 詳細については、「 [展開リング](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)」を参照してください。 |
| `tamper_protection` | 改ざん防止機能の状態。 次のいずれかの値を指定できます。  - **無効** - 改ざん防止はオフです。 - **audit** - 改ざん防止はオンですが、イベントはブロックされません。 - **ブロック** - 改ざん防止はイベントを監視し、必要に応じてブロックします。 |
| `troubleshooting_mode` | `True` Defender for Endpoint がトラブルシューティング モードの場合。それ以外の場合は、 `false`。 [「トラブルシューティング モード」を](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-troubleshoot-mode)参照してください。 |

### コンポーネント固有の正常性

`mdatp health --details <feature>` コマンドを使用して、Defender for Endpoint のさまざまな機能の詳細な正常性情報を取得できます。 次に、いくつかの例を示します:

```bash

mdatp health --details permissions

mdatp health --details system_extensions

mdatp health --details edr

mdatp health --details definitions

mdatp health --details features

mdatp health --details help

```

最近のバージョンで `mdatp health --help` を実行して、サポートされているすべての機能を一覧表示できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-install-manually"} -->
## macOS上でMicrosoft Defender for Endpointを手動でデプロイする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-manually
- Service: defender-endpoint / macos
- Article date: 2026-09-18
- Summary: MDMソリューションを使わずに、個別のMacにMicrosoft Defender for Endpointを手動でインストールし、評価やテストを行う方法を学びましょう。

>
> Defender for Endpoint を試す場合は、 [無料試用版にサインアップ](https://go.microsoft.com/fwlink/p/?linkid=2225630)します。

モバイルデバイス管理(MDM)を使わずに、個別の評価やテストMac上で手動デプロイを用いてMicrosoft Defender for Endpointをインストール・オンボードできます。 中央管理の本番環境デバイスについては、[macOSのDeploy Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac#deploy-defender-for-endpoint-on-macos)でMDM方式を選択してください。

次のタスクを実行します。

- インストール パッケージとオンボード パッケージをダウンロードする
- アプリケーションのインストール
- システム拡張とmacOS権限を承認してください
- デバイスをオンボードする
- [デプロイを検証する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac#verify-the-deployment)

### 前提条件

開始する前に、[macOS 向け Microsoft Defender for Endpoint の前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)を確認してください。 ローカル管理者権限と、ライセンス、システム、権限、ネットワーク要件を満たす対応Macが必要です。

重要

手動インストールにはmacOSのプライバシーおよびセキュリティ設定の変更が必要です。 Appleの指示については、 [Macのプライバシーとセキュリティ設定の変更](https://support.apple.com/guide/mac-help/change-privacy-security-settings-on-mac-mchl211c911f/mac)をご覧ください。

### インストール パッケージとオンボード パッケージをダウンロードする

Microsoft Defenderポータルからインストールおよびオンボーディングパッケージをダウンロードしてください:

警告

Defender for Endpoint インストール パッケージの再パッケージ化は、サポートされているシナリオではありません。 これにより、製品の完全性に悪影響を及ぼし、改ざんアラートがトリガーされたり、更新プログラムを適用できなくなったりするなどの問題を引き起こす可能性があります。

1. https://security.microsoft.com/securitysettings/endpoints/onboardingのMicrosoft DefenderポータルのMicrosoft Defenderポータルの**オンボーディング**ページで、以下のオプションを選択してください:

    - **ステップ1:展開を開始するオペレーティングシステムを選択し**てください: **macOS**を選択します。
    - **接続タイプ**: **ストリームラインを選択します**。
    - **デプロイ方法**: **ローカル スクリプト (最大 10 台のデバイス)** が選択されていることを確認します。
2. インストール **パッケージ**をダウンロードして保存するには、 `wdav.pkg` ファイルをダウンロードして保存してください。
3. 「 **ダウンロードオンボーディングパッケージ** 」を選択して、 `WindowsDefenderATPOnboardingPackage.zip` をダウンロードして同じフォルダに保存してください。
4. `WindowsDefenderATPOnboarding.mobileconfig`ファイルを取得するには`WindowsDefenderATPOnboardingPackage.zip`を抽出してください。
5. `wdav.pkg`と`WindowsDefenderATPOnboarding.mobileconfig`がMac上で、Endpoint用のDefenderをデプロイしたい場所で存在しているか確認してください。

### アプリケーションのインストール

Finderやターミナルを使ってインストール `wdav.pkg` 。

#### Finderを使ってインストール

グラフィカルインストーラーを使うには:

1. Finderで `wdav.pkg`を見つけて開きます。
2. **[続行]** を選択します。
3. **ソフトウェアライセンス契約**を確認し、続**行**を選択します。
4. 「ライセンス契約に **同意** する」を選択してください。
5. **「Destination Select**」ページでインストールディスクを選択し、「**Continue**」を選択します。
6. 別のディスクを使用するには、「 **インストール場所を変更する...**」を選択してください。
7. **[インストール]** を選択します。
8. 求められたらローカル管理者パスワードを入力してください。
9. [ **ソフトウェアのインストール]** を選択します。

#### ターミナルを使ってインストール

`wdav.pkg`が`/Users/admin/Downloads`にある場合は、以下のコマンドを実行してアプリケーションをインストールします:

```console
sudo installer -pkg /Users/admin/Downloads/wdav.pkg -target /
```

### システム拡張とmacOS権限を承認してください

インストール後、 [システム拡張機能を承認し、該当するmacOS権限を付与](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-sys-extensions-manual-deployment)します。 この手順はフルディスクアクセス、アクセシビリティ、通知をカバーします。 Microsoft Defenderでネットワークコンテンツのフィルタリングを許可するよう促されたら、「**許可**」を選択してください。

macOSがMicrosoft Defenderがバックグラウンドアイテムを追加したと通知したら、Microsoft DefenderとMicrosoft Corporationのアイテムを有効にしたままにしてください。 Bluetoothベースのデバイス制御ポリシーを使用している場合は、macOSがMicrosoft Defender Bluetoothアクセスを許可するよう促す際に**「許可**」を選択してください。

必要な拡張識別子および権限については、「 [システム拡張およびmacOS権限](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites#system-extensions-and-macos-permissions)」を参照してください。 拡張承認の問題を解決するには、「 [システム拡張問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-sys-ext)」をご覧ください。

### デバイスをオンボードする

オンボーディング設定プロファイルのインストール:

1. Finderで `WindowsDefenderATPOnboarding.mobileconfig`を開きます。
2. Macでは、Appleメニューを開き、**システム設定**を選択し、サイドバーで「**一般**」を選択し、「**デバイス管理**」を選択してください。
3. **ダウンロード**されたセクションで、オンボーディングプロフィールをダブルクリックしてください。
4. プロファイルを確認してから **、「続行** 」または **「インストール**」を選択します。 求められたらローカル管理者パスワードを入力してください。

設定プロファイルの手動インストールについての詳細は、「 [Macコンピュータで設定を標準化するための設定プロファイルの使用](https://support.apple.com/guide/mac-help/configuration-profiles-standardize-settings-mh35561/mac)」をご覧ください。

オンボーディング後、macOSのメニューバーにMicrosoft Defenderのアイコンが表示されます。

[Image: macOSメニューバーのMicrosoft Defenderアイコンのスクリーンショットです。]

共有 [展開検証手順](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac#verify-the-deployment) を使って組織識別子とサービス接続性を確認してください。 その後、 [アンチウイルス検出テスト](https://learn.microsoft.com/ja-jp/defender-endpoint/validate-antimalware) と [エンドポイント検出・応答(EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-detection)テストを実行します。

オンボーディングでライセンスが割り当てられなかったり、デバイスがサービスに接続されない場合は、「 [ライセンス問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-license) 」や [「クラウド接続の問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-cloud-connect-mdemac)」をご覧ください。

### インストールのトラブルシューティング

インストーラーは [インストールログ](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-resources#logging-installation-issues)に詳細なエラーを書き込みます。 手動展開のトラブルシューティングには以下のリソースをご利用ください:

- [macOS でのMicrosoft Defender for Endpointのシステム拡張機能に関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-sys-ext)
- [macOS でのMicrosoft Defender for Endpointのインストールに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-install)
- [macOS でのMicrosoft Defender for Endpointのライセンスに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-license)
- [macOS でのMicrosoft Defender for Endpointのクラウド接続に関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-cloud-connect-mdemac)
- [macOS でのMicrosoft Defender for Endpointのパフォーマンスに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-perf)

### Defender for Endpointをアンインストールしてください

[Defender for Endpointのアンインストール手順](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-resources#uninstalling)に従ってデバイスをオフボードし、アプリケーションを削除してください。

ヒント

製品のフィードバックを共有するには、MacでMicrosoft Defenderを開き、「**ヘルプ**&gt;**フィードバック送信**」を選択してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-install-with-intune"} -->
## IntuneでmacOS上でMicrosoft Defender for Endpointをデプロイ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune
- Service: defender-endpoint / macos
- Article date: 2026-09-17
- Summary: Microsoft Intuneを使ってmacOSデバイス上でMicrosoft Defender for Endpointの展開、設定、オンボーディング、検証方法を学びましょう。

Microsoft Intuneを使って、管理されたmacOSデバイスにMicrosoft Defender for Endpointを展開します。 必要な設定プロファイルを作成し、アプリとオンボーディングパッケージを展開し、デプロイを検証します。 始める前に、前提条件とシステム要件を確認しましょう。

この記事の手順にはMicrosoft Intuneが必要です。 IntuneはDefender for Endpointの一部ではない別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intuneを含むサブスクリプションが必要ですし、別途購入することもできます。 ライセンスの詳細については、[Microsoft Intune ライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)をご覧ください。 この方法を[Jamf Pro](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-jamf)([別のモバイルデバイス管理ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm))や[手動展開](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-manually)と比較するには、[macOSのDeploy Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac#deploy-defender-for-endpoint-on-macos)を参照してください。

### 前提条件とシステム要件

始める前に、[macOS版Defender for Endpointの要件](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)、製品、管理者、システム、権限、ネットワーク要件を必ず確認してください。 製品機能および共有展開検証については、[macOSのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)を参照してください。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

### 展開の概要

以下の表は、Intuneを搭載したmacOS上でDefender for Endpointを展開するために使用されたプロファイルとパッケージをまとめたものです。

| 手順 | サンプル ファイル名 | バンドル識別子 |
| --- | --- | --- |
| システム拡張を承認してください | 適用なし | `com.microsoft.wdav.epsext` と `com.microsoft.wdav.netext` |
| ネットワーク拡張機能ポリシー | `netfilter.mobileconfig` | `com.microsoft.wdav.netext` |
| フル ディスク アクセス | `fulldisk.mobileconfig` | `com.microsoft.wdav`、 `com.microsoft.wdav.epsext`、および `com.microsoft.dlp.daemon` |
| Defender for Endpoint の環境設定macOSでMicrosoft以外のアンチウイルス製品を実行する予定なら、設定プロファイルでパッシブモードを設定してください。 | `com.microsoft.wdav.xml` | `com.microsoft.wdav` |
| バックグラウンド サービス | `background_services.mobileconfig` | 適用なし |
| Notifications | `notif.mobileconfig` | `com.microsoft.wdav.tray` と `com.microsoft.autoupdate2` |
| アクセシビリティ設定 | `accessibility.mobileconfig` | `com.microsoft.dlp.daemon` |
| Bluetooth の許可 | `bluetooth.mobileconfig` | `com.microsoft.dlp.agent` |
| Microsoft AutoUpdate | `com.microsoft.autoupdate2.mobileconfig` | `com.microsoft.autoupdate2` |
| 導入パッケージ | `WindowsDefenderATPOnboarding.xml` | `com.microsoft.wdav.atp` |
| Defender for Endpoint アプリ | 適用なし | 適用なし |

### システム構成プロファイルを作成する

Microsoft Defender for Endpointに必要なシステム構成プロファイルを作成します。

このセクションのほとんどのステップはカスタムmacOS設定プロファイルを使用しています。 詳細な手順については、[Microsoft Intuneの「Appleデバイスに追加カスタム設定](https://learn.microsoft.com/ja-jp/intune/device-configuration/templates/configure-custom-settings-apple)」をご覧ください(新しいタブでリンクが開きます)。

ステップで**カスタム設定プロファイル**を作成するよう指示されたら、**Devices |Microsoft Intune**管理センターの設定ページにある[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/~/configuration](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/%7E/configuration)の「**Create**&gt;**New policy**」を選択して、以下の一般的な設定を使用します:

- **プラットフォーム**: **macOS** を選択します。
- **プロファイルの種類**: **[テンプレート**] を選択します。
- **テンプレート名**: **カスタム**を選択します。

**カスタム**ウィザードで以下の設定を設定してください:

- **設定タブ** :各該当ステップで説明されているプロファイル固有の設定を活用してください。
- **割り当て** タブ:プロファイルを受信すべきユーザーまたはデバイスグループに割り当てます。 また、スコープタグを追加したり、グループを割り当てから除外することもできます。

#### 手順 1: システム拡張機能を承認する

必要なシステム拡張を承認するにはIntuneの設定カタログをご利用ください。 詳細な手順については、「[Intune 設定カタログを使用して Microsoft Defender for Endpoint の macOS 拡張機能を承認する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-profiles-approve-sys-extensions-intune)」をご覧ください。

**プロファイル作成**ウィザードでは、**設定**タブで以下の設定を設定してください:

- **システム構成**&gt;**システム拡張&gt;** **許可されるシステム拡張**:
    - **許可されたシステム拡張**: `com.microsoft.wdav.epsext` と `com.microsoft.wdav.netext`を追加。
    - **チーム識別子**: 「 `UBF8T346G9`」と入力します。
- **システム構成**&gt;**システム拡張番号**&gt;**許可されるシステム拡張タイプ**:
    - **許可されたシステム拡張タイプ**: `Network` と `EndpointSecurity`を追加してください。
    - **チーム識別子**: 「 `UBF8T346G9`」と入力します。

#### 手順 2: ネットワーク フィルター

Defender for Endpointはネットワークコンテンツ検査にネットワーク拡張機能を使用しています。 ネットワークフィルタープロファイルにより、拡張はソケットトラフィックを検査できます。

[Defender for EndpointのmacOS設定プロファイルリポジトリ](https://github.com/microsoft/mdatp-xplat/tree/master/macos/mobileconfig/profiles)から[netfilter.mobileconfig](https://raw.githubusercontent.com/microsoft/mdatp-xplat/master/macos/mobileconfig/profiles/netfilter.mobileconfig)をダウンロードしてください。

重要

macOSはネットワークフィルター `.mobileconfig` ファイルが1つだけをサポートしています。 複数のネットワークフィルターを追加するとネットワーク接続の問題を引き起こすことがあります。 この制限はDefender for Endpointに特有のものではありません。

「システム構成プロファイルの作成」で説明されている一般的な設定を使って**カスタム構成プロファイル**を作成します。 以下のプロファイル固有の設定をご利用ください:

- **の [基本]**タブ:
    - **名前**: `macOS network filter`などのわかりやすい名前を入力します。
- **設定タブ**:
    - **設定プロファイル名**:プロファイルの説明名を入力します。
    - **展開チャネル**: **デバイスチャネル**を選択します。
    - **設定プロファイルファイル**:ダウンロードした `netfilter.mobileconfig` ファイルを選択します。

#### 手順 3: フル ディスク アクセス

注:

macOS Catalina 10.15以降は、機密ユーザーデータへのアクセスを保護するためにTransparency, Consent, and Control(TCC)を使用しています。 モバイルデバイス管理(MDM)を通じてFull Disk Accessプロファイルを展開することで、ローカルユーザーがDefender for Endpointに必要な権限を取り消すのを防ぎます。

このプロファイルはDefender for Endpointにフルディスクアクセス権を与えます。 もしIntune経由でこのプロファイルなしでDefender for Endpointを設定した場合は、デプロイメントを更新してこのプロファイルを含めてください。

[Defender for EndpointのmacOS設定プロファイルリポジトリ](https://github.com/microsoft/mdatp-xplat/tree/master/macos/mobileconfig/profiles)から[fulldisk.mobileconfig](https://raw.githubusercontent.com/microsoft/mdatp-xplat/master/macos/mobileconfig/profiles/fulldisk.mobileconfig)をダウンロードしてください。

「システム構成プロファイルの作成」で説明されている一般的な設定を使って**カスタム構成プロファイル**を作成します。 以下のプロファイル固有の設定をご利用ください:

- **の [基本]**タブ:
    - **名前**: `macOS full disk access`などのわかりやすい名前を入力します。
- **設定タブ**:
    - **設定プロファイル名**:プロファイルの説明名を入力します。
    - **展開チャネル**: **デバイスチャネル**を選択します。
    - **設定プロファイルファイル**:ダウンロードした `fulldisk.mobileconfig` ファイルを選択します。

注:

Apple MDMの設定プロファイルを通じて許可されたフルディスクアクセスは、 **システム設定**&gt;**プライバシー&セキュリティ**&gt;**フルディスクアクセス**には表示されません。

#### 手順 4: バックグラウンド サービス

注意

macOS 13(Ventura)以降、アプリはバックグラウンドで動作するには明示的な権限が必要です。 Defender for Endpointはバックグラウンドプロセスを実行しなければなりません。 このプロファイルは必要なバックグラウンドサービスの権限を与えます。 もしIntune経由でこのプロファイルなしでDefender for Endpointを設定した場合は、デプロイメントを更新してこのプロファイルを含めてください。

[Defender for EndpointのmacOS設定プロファイルリポジトリ](https://github.com/microsoft/mdatp-xplat/tree/master/macos/mobileconfig/profiles)から[background_services.mobileconfig](https://raw.githubusercontent.com/microsoft/mdatp-xplat/master/macos/mobileconfig/profiles/background_services.mobileconfig)をダウンロードしてください。

「システム構成プロファイルの作成」で説明されている一般的な設定を使って**カスタム構成プロファイル**を作成します。 以下のプロファイル固有の設定をご利用ください:

- **の [基本]**タブ:
    - **名前**: `macOS background services`などのわかりやすい名前を入力します。
- **設定タブ**:
    - **設定プロファイル名**:プロファイルの説明名を入力します。
    - **展開チャネル**: **デバイスチャネル**を選択します。
    - **設定プロファイルファイル**:ダウンロードした `background_services.mobileconfig` ファイルを選択します。

#### 手順 5: 通知

このプロファイルにより、Defender for EndpointおよびMicrosoft AutoUpdateが通知を表示できます。

[Defender for EndpointのmacOS設定プロファイルリポジトリ](https://github.com/microsoft/mdatp-xplat/tree/master/macos/mobileconfig/profiles)から[notif.mobileconfig](https://raw.githubusercontent.com/microsoft/mdatp-xplat/master/macos/mobileconfig/profiles/notif.mobileconfig)をダウンロードしてください。

通知をユーザーから隠すには、[notif.mobileconfig](https://raw.githubusercontent.com/microsoft/mdatp-xplat/master/macos/mobileconfig/profiles/notif.mobileconfig)で該当するアプリの`ShowInNotificationCenter`を`true`から`false`に変更してください。

[Image: ShowInNotificationCenterをtrueに設定したnotif.mobileconfigのスクリーンショットです。]

「システム構成プロファイルの作成」で説明されている一般的な設定を使って**カスタム構成プロファイル**を作成します。 以下のプロファイル固有の設定をご利用ください:

- **の [基本]**タブ:
    - **名前**: `macOS notifications consent`などのわかりやすい名前を入力します。
- **設定タブ**:
    - **設定プロファイル名**:プロファイルの説明名を入力します。
    - **展開チャネル**: **デバイスチャネル**を選択します。
    - **設定プロファイルファイル**:ダウンロードした `notif.mobileconfig` ファイルを選択します。

#### 手順 6: アクセシビリティ設定

このプロファイルは `com.microsoft.dlp.daemon` コンポーネントにアクセシビリティ権限を与えます。

[Defender for EndpointのmacOS設定プロファイルリポジトリ](https://github.com/microsoft/mdatp-xplat/tree/master/macos/mobileconfig/profiles)から[accessibility.mobileconfig](https://raw.githubusercontent.com/microsoft/mdatp-xplat/refs/heads/master/macos/mobileconfig/profiles/accessibility.mobileconfig)をダウンロードしてください。

「システム構成プロファイルの作成」で説明されている一般的な設定を使って**カスタム構成プロファイル**を作成します。 以下のプロファイル固有の設定をご利用ください:

- **の [基本]**タブ:
    - **名前**: `macOS accessibility settings`などのわかりやすい名前を入力します。
- **設定タブ**:
    - **設定プロファイル名**:プロファイルの説明名を入力します。
    - **展開チャネル**: **デバイスチャネル**を選択します。
    - **設定プロファイルファイル**:ダウンロードした `accessibility.mobileconfig` ファイルを選択します。

#### ステップ7:Bluetooth権限(任意)

注意

macOS 14(Sonoma)以降、アプリはBluetoothにアクセスするために明示的な許可が必要です。 デバイス制御のBluetoothポリシーを設定した場合は、このプロファイルを展開してください。

[GitHubリポジトリ](https://github.com/microsoft/mdatp-xplat/tree/master/macos/mobileconfig/profiles)から[bluetooth.mobileconfig](https://raw.githubusercontent.com/microsoft/mdatp-xplat/refs/heads/master/macos/mobileconfig/profiles/bluetooth.mobileconfig)をダウンロードしてください。

「システム構成プロファイルの作成」で説明されている一般的な設定を使って**カスタム構成プロファイル**を作成します。 以下のプロファイル固有の設定をご利用ください:

- **の [基本]**タブ:
    - **名前**: `macOS Bluetooth consent`などのわかりやすい名前を入力します。
- **設定タブ**:
    - **設定プロファイル名**:プロファイルの説明名を入力します。
    - **展開チャネル**: **デバイスチャネル**を選択します。
    - **設定プロファイルファイル**:ダウンロードした `bluetooth.mobileconfig` ファイルを選択します。

注:

Apple MDMの設定プロファイルを通じて付与されたBluetoothアクセスは、**システム設定**&gt;**プライバシー&セキュリティ** **&gt;Bluetooth**には表示されません。

#### 手順 8: Microsoft AutoUpdate

このプロファイルはMicrosoft AutoUpdateがDefender for Endpointを更新するように設定します。 以下の更新チャンネルのいずれかを選択してください:

- `Beta`
- `Preview`
- `Current`

詳細については、「[macOS でMicrosoft Defender for Endpointの更新プログラムをデプロイする](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-updates)」を参照してください。

[Microsoft AutoUpdate設定リポジトリ](https://github.com/microsoft/mdatp-xplat/tree/master/macos/settings/microsoft_auto_update)から[com.microsoft.autoupdate2.mobileconfig](https://raw.githubusercontent.com/microsoft/mdatp-xplat/refs/heads/master/macos/settings/microsoft_auto_update/com.microsoft.autoupdate2.mobileconfig)をダウンロードしてください。

注:

サンプル `com.microsoft.autoupdate2.mobileconfig` ファイルはCurrent Channel(Production)用に設定されています。

「システム構成プロファイルの作成」で説明されている一般的な設定を使って**カスタム構成プロファイル**を作成します。 以下のプロファイル固有の設定をご利用ください:

- **の [基本]**タブ:
    - **名前**: `macOS Microsoft AutoUpdate`などのわかりやすい名前を入力します。
- **設定タブ**:
    - **設定プロファイル名**:プロファイルの説明名を入力します。
    - **展開チャネル**: **デバイスチャネル**を選択します。
    - **設定プロファイルファイル**:ダウンロードした `com.microsoft.autoupdate2.mobileconfig` ファイルを選択します。

#### 手順 9: Microsoft Defender for Endpoint の構成設定

アンチマルウェアおよびEDRポリシーは、ステップ9aのMicrosoft Defenderポータル、ステップ9bのMicrosoft Intune管理センターのいずれかを使って設定してください。

注:

以下のいずれかのステップを完了してください:9aまたは9b。

##### 9a。 Microsoft Defender ポータルでポリシーを設定する

もし組織が[Microsoft Defenderポータルでエンドポイントセキュリティポリシーを管理している](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)なら、Intuneが使用するのと同じエンドポイントセキュリティポリシーでアンチウイルスおよびエンドポイント検出・応答(EDR)設定を設定できます。

詳細な手順については、「 [エンドポイントセキュリティポリシーを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy) 」または [「エンドポイントセキュリティポリシーを編集](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#edit-an-endpoint-security-policy) (新しいタブでリンクを開く)」をご覧ください。

ポリシーを作成する前に、[Microsoft Defender for EndpointとIntune間の接続を設定し](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/advanced-threat-protection-configure)てください。

https://security.microsoft.com/policy-inventory?osPlatform=MacのDefenderポータルの**エンドポイントセキュリティポリシー**ページの**macOSポリシー**タブでエンドポイントセキュリティ**アンチウイルス**ポリシーを作成する際は、以下の特定の設定をご利用ください:

- **プラットフォームを選択し**てください: **macOS**を選択します。
- **[テンプレートの選択]: [** **Microsoft Defenderウイルス対策]** を選択します。

組織で求められるウイルス対策設定を設定しましょう。 次に、以下の設定で別のポリシーを作成します。

- **プラットフォームを選択し**てください: **macOS**を選択します。
- **テンプレートを選択し**てください: **エンドポイント検出および対応**を選択します。

##### 9b。 Microsoft Intune でポリシーを設定する

このプロファイルを作成するには、[Intune推奨プロファイル (推奨](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences#intune-recommended-profile)) または[Intuneフル プロファイル](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences#intune-full-profile) (高度なシナリオの場合) のコードをコピーし、ファイルを`com.microsoft.wdav.xml`として保存します。

「 システム構成プロファイルの作成」で説明されている一般的な設定を使ってカスタム構成プロファイルを作成します。 以下のプロファイル固有の設定をご利用ください:

- **の [基本]**タブ:
    - **名前**: `macOS Microsoft Defender preferences`などのわかりやすい名前を入力します。
- **設定タブ**:
    - **設定プロファイル名**: `com.microsoft.wdav`を入力してください。
    - **展開チャネル**: **デバイスチャネル**を選択します。
    - **構成プロファイルファイル**:作成した `com.microsoft.wdav.xml` ファイルを選択します。

注意

**`com.microsoft.wdav`設定プロファイル名**を入力してください。 Defender for Endpointは、他の値を使うとその設定を認識しません。

詳細については、「[macOS でMicrosoft Defender for Endpointの基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)」を参照してください。

セキュリティ設定の管理の詳細については、次を参照してください。

- [Microsoft Intuneを使用してデバイスのMicrosoft Defender for Endpointを管理する](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration?pivots=mdssc-ga)
- [Defender for Endpoint で Windows、macOS、Linuxのセキュリティ設定をネイティブに管理する](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/manage-security-settings-for-windows-macos-and-linux-natively-in/ba-p/3870617)

#### 手順 10: macOS でのMicrosoft Defender for Endpointのネットワーク保護 (省略可能)

ネットワーク保護は、Microsoft Defenderのウイルス対策ポリシーまたはステップ9で作成したDefender for Endpointの設定プロファイルで設定してください。

要件、設定オプション、検証手順については、 [macOSのネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-macos)を参照してください。

#### 手順 11: macOS でのMicrosoft Defender for Endpointのデバイス制御 (省略可能)

デバイス制御は `com.microsoft.dlp.daemon` および別個のデバイス制御設定やポリシーのためにフルディスクアクセスが必要です。 ステップ3の `fulldisk.mobileconfig` プロファイルには必要なフルディスクアクセス権限が含まれています。

要件および設定手順については、 [macOSのデバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-overview)を参照してください。

重要

Defender for Endpointアプリとオンボーディングパッケージを展開する前に、必要な設定プロファイルを展開してください。

#### 手順 12: Microsoft Defender アプリケーションを発行する

重要

macOS版Microsoft Defenderアプリは、Defender for EndpointとMicrosoft Purview Endpoint Data Loss Preventionの両方をサポートしています。 もしmacOSデバイスをステップ18でMicrosoft Purviewオンボーディングする予定がある場合は、Purviewのオンボーディングプロセスの一環としてデバイス監視を有効にしてください。 https://purview.microsoft.comのMicrosoft Purview ポータルで**設定&gt;** **デバイスオンボーディング** **&gt;デバイス**を選択し、「**デバイス監視を有効にする**」を選択してください。

Intuneに登録されているデバイスにMicrosoft Defenderアプリを公開してください。 詳細な手順については、「[Microsoft Intune を使ったmacOSデバイスにAdd Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/intune/app-management/deployment/add-defender-macos)(新しいタブでリンクが開きます)」をご覧ください。

アプリ |Microsoft Intune管理センターの**[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/AppsMenu/~/allApps](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/AppsMenu/%7E/allApps)にある「すべてのアプリ**」ページで、**作成**を選択します。 「**アプリタイプ選択**」ペインの**Microsoft Defender for Endpoint** **でmacOS**を選択してください。

**アプリ追加**ウィザードで、以下の設定を設定してください:

- **アプリ情報** タブ:デフォルト値を保持してください。
- **割り当て** タブ:アプリを受信すべきユーザーまたはデバイスグループに割り当てます。

#### 手順 13: Microsoft Defender for Endpoint オンボード パッケージをダウンロードする

Microsoft Defender ポータルからオンボード パッケージをダウンロードするには:

1. https://security.microsoft.com/securitysettings/endpoints/onboardingの Microsoft Defender ポータルの**オンボーディング**ページで、以下の設定を設定してください:

    1. **オンボーディングプロセスを開始するためにオペレーティングシステムを選択し**てください: **macOS**を選択します。
    2. **接続タイプ**: **「Streamlined** 」を選択しています。
    3. **展開方法**:**Mobile デバイス管理 / Microsoft Intune**を選択します。

        [Image: macOS、Streamlined、Mobile デバイス管理、またはMicrosoft Intuneを選択してオンボーディングページのスクリーンショットです。]
2. **オンボーディングパッケージのダウンロード**を選択し、保存`GatewayWindowsDefenderATPOnboardingPackage.zip`。
3. ZIPファイルの内容を抽出して、Intune経由で `WindowsDefenderATPOnboarding.xml` を展開できるようにします:

    ```bash
    unzip GatewayWindowsDefenderATPOnboardingPackage.zip
    ```

    ```console
    Archive:  GatewayWindowsDefenderATPOnboardingPackage.zip
    warning:  GatewayWindowsDefenderATPOnboardingPackage.zip appears to use backslashes as path separators
     inflating: intune/kext.xml
     inflating: intune/WindowsDefenderATPOnboarding.xml
     inflating: jamf/WindowsDefenderATPOnboarding.plist
    ```

#### ステップ14:macOS向けのMicrosoft Defender for Endpointオンボーディングパッケージを展開する

このプロファイルには、Microsoft Defender for Endpointのライセンス情報が含まれています。

「システム構成プロファイルの作成」で説明されている一般的な設定を使って**カスタム構成プロファイル**を作成します。 以下のプロファイル固有の設定をご利用ください:

- **の [基本]**タブ:
    - **名前**: `Microsoft Defender for Endpoint onboarding for macOS`などのわかりやすい名前を入力します。
- **設定タブ**:
    - **設定プロファイル名**:プロファイルの説明名を入力します。
    - **展開チャネル**: **デバイスチャネル**を選択します。
    - **設定プロファイルファイル**:オンボーディングパッケージから抽出した `WindowsDefenderATPOnboarding.xml` ファイルを選択します。

#### ステップ15:デバイスと設定状況の確認

##### 手順 15a。 状態の表示

Intune管理センターのポリシーレポートを使って、デバイスおよびユーザーのチェックイン状況を確認してください:

1. **デバイス |Intune**管理センターの[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/~/configuration](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/%7E/configuration)設定ページで、ポリシーを選択してください。
2. **デバイスおよびユーザーのチェックインステータス**で、「**レポートの表示**」を選択してください。

##### 手順 15b。 クライアントデバイスの登録

ポータル サイトを使ってmacOSデバイスに登録してください:

1. 「[Enroll your Mac with Intune ポータル サイト](https://learn.microsoft.com/ja-jp/intune/user-help/enrollment/enroll-company-portal-macos)」の手順に従ってください。
2. 登録完了後、[https://intune.microsoft.com/#view/Microsoft_Intune_Devices/DevicesMenu/~/allDevices](https://intune.microsoft.com/#view/Microsoft_Intune_Devices/DevicesMenu/%7E/allDevices)のIntune管理センターの**「すべてのデバイス**」ページにデバイスが掲載されているか確認してください。

##### 手順 15c。 クライアント デバイスの状態を確認する

管理デバイス上でプロファイルとアプリを確認してください:

1. 設定プロファイルが展開された後、macOSデバイスで**システム設定**&gt;**General** **&gt;デバイス管理**を開きます。
2. デプロイメント用の設定プロファイルが存在し、インストールされているかを確認しましょう:

    - `accessibility.mobileconfig`、デプロイされている場合
    - `background_services.mobileconfig`
    - `bluetooth.mobileconfig`、デプロイされている場合
    - `com.microsoft.autoupdate2.mobileconfig`
    - `fulldisk.mobileconfig`
    - **管理プロファイル**(Intuneのシステムプロファイル)です。
    - `WindowsDefenderATPOnboarding.xml`これはDefender for Endpointのオンボーディングパッケージです。
    - `netfilter.mobileconfig`
    - `notif.mobileconfig`
3. メニューバーに**Microsoft Defender**のアイコンが表示されているか確認してください。

    [Image: macOSメニューバーのMicrosoft Defenderアイコンのスクリーンショットです。]

#### ステップ16:アンチマルウェア検出の検証

デバイスがオンボーディングされて正しく報告されているかを確認するために [、ウイルス検出テスト](https://learn.microsoft.com/ja-jp/defender-endpoint/validate-antimalware) を実行してください。

#### ステップ17:EDR検出の検証

[EDR検出テスト](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-detection)を実行し、エンドポイントの検出と応答が正しく動作し、正しく報告されているか確認してください。

#### ステップ18:macOS向けMicrosoft Purviewエンドポイントデータ損失防止(強く推奨)

デバイスをMicrosoft Purviewにオンボーディングし、エンドポイントデータ損失防止(DLP)を設定するには、「[エンドポイントDLPで始める」](https://learn.microsoft.com/ja-jp/purview/endpoint-dlp-getting-started)をご覧ください。

### トラブルシューティング

- **問題点**:Defender for Endpointはライセンスが見つからなかったと報告しています。
- **原因:**デバイスのオンボーディングが完了していない。
- **解決**:ステップ13で説明されたオンボーディングパッケージをダウンロードし、ステップ14で説明した通りに展開します。

### インストールの問題を記録する

エラーが発生した場合にインストーラーが自動的に作成するログについては [、「インストール問題のログ](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-resources#logging-installation-issues) 」を参照してください。

トラブルシューティング手順の詳細については、次を参照してください。

- [macOS でのMicrosoft Defender for Endpointのシステム拡張機能に関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-sys-ext)
- [macOS でのMicrosoft Defender for Endpointのインストールに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-install)
- [macOS でのMicrosoft Defender for Endpointのライセンスに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-license)
- [macOS でのMicrosoft Defender for Endpointのクラウド接続に関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-cloud-connect-mdemac)
- [macOS でのMicrosoft Defender for Endpointのパフォーマンスに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-perf)

### Defender for Endpointをアンインストールしてください

手順は[macOSの「Defender for Endpointのアンインストール](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-resources#uninstalling)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-install-with-jamf"} -->
## Jamf ProでmacOS上でMicrosoft Defender for Endpointをデプロイ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-jamf
- Service: defender-endpoint / macos
- Article date: 2026-09-17
- Summary: macOS上でMicrosoft Defender for EndpointをJamf Proで展開する方法、必要なプロファイルやポリシーの設定、デバイスの登録方法を学びましょう。

Jamf Proを使って、組織所有のmacOSデバイスにMicrosoft Defender for Endpointのインストールパッケージおよび必要な設定プロファイルを展開できます。

Jamf ProはDefender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていない別の製品です。 これらの手順を利用するには、組織が別のJamf Proサブスクリプションを必要とします。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。 この方法を、[別のモバイルデバイス管理(MDM)ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm)である[Microsoft Intune](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune)や[手動展開](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-manually)と比較するには、[macOSのDeploy Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac#deploy-defender-for-endpoint-on-macos)を参照してください。

重要

この記事には、サード パーティ製ツールに関する情報が含まれています。 これは統合シナリオの完了に役立ちますが、Microsoft ではサード パーティ製ツールのトラブルシューティング サポートを提供していません。  サポートについては、サード パーティベンダーにお問い合わせください。

### 前提条件

Jamf Proの展開を開始する前に、以下の要件を満たしていることを確認してください。

- [macOSの前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)(ライセンス、対応macOSバージョン、システム拡張や権限、ネットワーク接続など)についてEndpointのDefenderを確認してください。
- 御社のJamf Proサブスクリプションがあるか確認してください。
- Jamf Proアカウントがコンピュータグループ、設定プロファイル、ポリシー、パッケージ、スクリプト、登録管理を管理できるか確認してください。
- 御社のJamf Proインスタンスにサインインしてください。

### Jamf Proを使ってDefender for Endpointをデプロイする

展開記事は以下の順に完了します:

1. [Jamf ProでDefender for Endpoint用のデバイスグループを設定し](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-device-groups)てください。
2. [macOS上でJamf Proを使ってDefender for Endpointを展開・設定](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies)します。
3. macOS[デバイスをJamf ProでDefender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-enroll-devices)に登録してください。

警告

Defender for Endpoint インストール パッケージの再パッケージ化は、サポートされているシナリオではありません。 これにより、製品の完全性に悪影響を及ぼし、改ざんアラートがトリガーされたり、更新プログラムを適用できなくなったりするなどの問題を引き起こす可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-install-with-other-mdm"} -->
## macOS上で別のMDMソリューションでMicrosoft Defender for Endpointを展開する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm
- Service: defender-endpoint / macos
- Article date: 2026-09-18
- Summary: Microsoft IntuneやJamf Pro以外のMDMソリューションでmacOS上でMicrosoft Defender for Endpointを展開する方法を学びましょう。

この記事のガイダンスを活用して、Microsoft IntuneやJamf Pro以外のモバイルデバイス管理(MDM)ソリューション向けに、Microsoft Defender for Endpointのインストールパッケージ、オンボーディング情報、Appleの設定プロファイルを適応させることができます。 MDMプロバイダーの用語や手順は異なる場合があります。

この方法を[Microsoft Intune](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune)、[Jamf Pro](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-jamf)、[または手動展開](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-manually)と比較して、[macOSのDeploy Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac#deploy-defender-for-endpoint-on-macos)を参照してください。

Important

この記事には、サード パーティ製ツールに関する情報が含まれています。 これは統合シナリオの完了に役立ちますが、Microsoft ではサード パーティ製ツールのトラブルシューティング サポートを提供していません。  サポートについては、サード パーティベンダーにお問い合わせください。

### 前提条件

始める前に、[macOSのDefender for Endpointの前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)、特に[マネージドデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites#managed-deployment-requirements)メントの要件をよく確認してください。 以下も必要です。

- 署名付き `.pkg` ファイルやデバイスレベルのApple設定プロファイルの展開に関するMDMプロバイダーの指示。
- 管理されたMacデバイスにアプリやプロファイルを割り当てられるMDM管理者アカウント。

### 支持境界を理解する

Defender for EndpointはIntune特有やJamf Pro特有の機能に依存していません。 管理型デプロイメント要件を満たす別のMDMソリューションを使うこともできます。 MicrosoftはDefender for Endpoint、そのインストールパッケージ、ドキュメント化された設定をサポートしています。 MDMプロバイダーに連絡して、プロバイダーのデプロイワークフローや製品動作のサポートをご確認ください。

### Defender for Endpoint を展開する

これらのタスクは、MDMソリューション内の同等のパッケージおよびプロファイル展開機能を活用して完了してください。

#### デプロイメントパッケージをダウンロードしてください

Microsoft Defenderポータルからインストールおよびオンボーディングパッケージをダウンロードしてください:

1. https://security.microsoft.com/securitysettings/endpoints/onboardingの Microsoft Defender ポータルの**オンボーディング**ページで、以下の設定を設定してください:

    - **ステップ1:展開を開始するオペレーティングシステムを選択し**てください: **macOS**を選択します。
    - **接続タイプ**: **ストリームラインを選択します**。 続ける前に、デバイスやネットワークが [効率的な接続要件](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity#prerequisites)を満たしているかを確認してください。
    - **展開方法**:**Mobile デバイス管理 / Microsoft Intune**を選択します。
2. **オンボーディングパッケージのダウンロード**を選択し、保存`GatewayWindowsDefenderATPOnboardingPackage.zip`。
3. `GatewayWindowsDefenderATPOnboardingPackage.zip`を抽出します。 抽出されたパッケージには以下が含まれています:

    - `intune/WindowsDefenderATPOnboarding.xml`。
    - `jamf/WindowsDefenderATPOnboarding.plist`。
4. **インストール パッケージのダウンロード** を選択し、`wdav.pkg` を保存します。

#### システム構成プロファイルをデプロイする

macOS版に必要なAppleの設定プロファイルと有効化されたDefenderの機能プロファイルを、[Defender for EndpointのmacOS設定プロファイルリポジトリ](https://github.com/microsoft/mdatp-xplat/tree/master/macos/mobileconfig/profiles)からダウンロードしてください。

必要な `.mobileconfig` ファイルをMDMプロバイダーのカスタムプロファイルワークフローでインポートしてください。 デバイス、コンピュータ、またはシステムの範囲でプロファイルを展開し、該当するデバイスグループに割り当てます。 プロファイルはDefender for Endpointが必要とする[システム拡張とmacOS権限](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites#system-extensions-and-macos-permissions)を付与します。

Appleの設定プロファイルはプロパティリストXMLを使用しています。 [Apple Configurator](https://support.apple.com/apple-configurator)や[iMazing Profile Editor](https://imazing.com/profile-editor)などのツールを使ってプロファイルを検査・適応することはできますが、Microsoftの識別子、ペイロードタイプ、必要な値は変更しないでください。

[macOSのDefender for Endpointの新しい](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos-releases)情報を確認し、プロファイルの更新が必要な変更点を確認してください。

#### Defender for Endpoint の設定を展開する

管理されたDefender設定を展開するには、デバイスレベルのアプリケーション設定プロファイルを使用してください。 Defender for Endpointは以下の管理設定を読み込みます:

- `/Library/Managed Preferences/com.microsoft.wdav.plist`
- `/Library/Managed Preferences/com.microsoft.wdav.ext.plist`

設定によって `com.microsoft.wdav` または `com.microsoft.wdav.ext` を優先ドメインとして使いましょう。 サポートされている設定と必要なデータ構造については、[macOSのDefender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)の設定設定をご覧ください。

MDMソリューションがプロファイルを提供した後、対応する管理された設定ファイルが存在するか確認してください。 また、 `/Library/Managed Preferences/com.microsoft.wdav.plist` を検査し、展開したプロファイルと構造を比較することもできます。

```shell
plutil -p "/Library/Managed Preferences/com.microsoft.wdav.plist"
```

出力は次の例のようになります。

```console
{
  "antivirusEngine" => {
    "scanHistoryMaximumItems" => 10000
  }
  "edr" => {
    "groupIds" => "my_favorite_group"
    "tags" => [
      0 => {
        "key" => "GROUP"
        "value" => "my_favorite_tag"
      }
    ]
  }
  "tamperProtection" => {
    "enforcementLevel" => "audit"
    "exclusions" => [
      0 => {
        "args" => [
          0 => "/usr/local/bin/test.sh"
        ]
        "path" => "/bin/zsh"
        "signingId" => "com.apple.zsh"
        "teamId" => ""
      }
    ]
  }
}
```

名前の設定、ネスト、データ型は文書化された構造と一致しなければなりません。 Defenderは無効またはスペルミス設定を無視します。

#### オンボーディングプロファイルを展開する

もしMDMソリューションが任意のプロパティリストを受け入れている場合は、抽出した`GatewayWindowsDefenderATPOnboardingPackage.zip`ファイルから`jamf/WindowsDefenderATPOnboarding.plist`インポートしてください。

オンボーディングプロファイルをデバイスレベルのプロファイルとして設定してください。 MDMワークフローにアプリケーション識別子、プリファレンスドメイン、またはペイロードドメインが必要な場合は `com.microsoft.wdav.atp`を使用します。 プロフィールはオンボーディング情報を `/Library/Managed Preferences/com.microsoft.wdav.atp.plist`に届けなければなりません。

もしMDMソリューションが別の入力フォーマットを必要とする場合は、プロバイダーの指示に従って、オンボーディングプロパティリストをデータ構造を変えずに変換またはインポートしてください。

#### アプリケーションパッケージの展開

警告

Defender for Endpoint インストール パッケージの再パッケージ化は、サポートされているシナリオではありません。 これにより、製品の完全性に悪影響を及ぼし、改ざんアラートがトリガーされたり、更新プログラムを適用できなくなったりするなどの問題を引き起こす可能性があります。

MDMプロバイダーのアプリやパッケージ展開手順を使い、署名済み `wdav.pkg` インストールパッケージを変更なしでデプロイしてください。 パッケージを該当するデバイスグループに割り当てます。

### プロファイルの展開を確認

Macデバイスにインストールされたプロファイルに問題があるかどうかを [analyze_profiles.py](https://github.com/microsoft/mdatp-xplat/blob/master/macos/mdm/analyze_profiles.py) ダウンロードして実行してください。 スクリプトは診断の指針を提供し、意図的な設定選択を報告することがあります。 報告された各問題を、あなたの展開の文脈で調査してください。

### デプロイメントを確認する

共有された[Defender for Endpointの導入検証](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac#verify-the-deployment)を用いて、オンボーディング、接続性、ウイルス対策検出、EDR報告を確認しましょう。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-jamfpro-device-groups"} -->
## Jamf ProでMicrosoft Defender for Endpointのデバイスグループを設定してください - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-device-groups
- Service: defender-endpoint / macos
- Article date: 2026-09-17
- Summary: 特定のmacOSデバイス向けにMicrosoft Defender for EndpointのプロファイルやポリシーをターゲットにするJamf Proのコンピュータグループ作成方法を学びましょう。

Jamf Pro内の静的またはスマートコンピュータグループを使って、特定のmacOSデバイスに対してMicrosoft Defender for Endpointの設定プロファイルや展開ポリシーをターゲットにしてください。

Jamf ProはDefender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていない別の製品です。 これらの手順を利用するには、組織が別のJamf Proサブスクリプションを必要とします。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。 もしあなたの組織でJamf Proを使用していない場合は、Microsoft [IntuneでDefender for Endpointを展開](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune)するか、[別のMDMソリューションを使う](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm)ことができます。

Important

Microsoftは統合シナリオをサポートするためにJamf Proに関する情報を提供していますが、このサードパーティ製品に対するトラブルシューティングサポートは提供していません。 Jamf Pro特有の問題については、Jamfサポートまでお問い合わせください。

注:

これらの展開指示は、Defender for Endpoint Plan 1およびPlan 2にも適用されます。

### 前提条件

コンピュータグループを作成する前に、以下の要件を満たしていることを確認してください。

- 組織のJamf Proインスタンスにサインインできます。
- あなたのJamf Proアカウントには、コンピュータグループの作成および管理権限があります。
- Defender for Endpointの設定プロファイルとデプロイポリシーを受け取るべきmacOSデバイスを特定しましたね。

### Jamf Proでコンピュータグループを作成する

Defender for Endpointを展開する予定のmacOSデバイス用に、1つ以上のコンピュータグループを作成しましょう。 会員管理の方法に合ったグループタイプを選びましょう:

- **静的コンピュータグループ**:手動で固定されたコンピュータセットを割り当てます。 現在のJamf Proの手順については、「 [静的グループの作成](https://learn.jamf.com/r/jamf-pro-documentation-current/Creating_a_Static_Group)」を参照してください。
- **スマートコンピュータグループ**:Jamf Proがメンバーシップを決定する際に使用する基準を定義してください。 現在のJamf Proの手順については [、「スマートグループの作成](https://learn.jamf.com/r/jamf-pro-documentation-current/Creating_a_Smart_Group)」をご覧ください。

[macOSでJamf Proを使ってDefender for Endpointを展開・設定](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies)する際は、コンピュータグループをスコープとして使ってください。

初期展開時には、Defender for Endpointがインストールされているかどうかでスマートグループメンバーシップを決めないでください。 必要な構成プロファイルは、Defender for Endpointパッケージをインストールする前に提供されなければなりません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-jamfpro-enroll-devices"} -->
## macOS デバイスを Jamf Pro に登録して Microsoft Defender for Endpoint で管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-enroll-devices
- Service: defender-endpoint / macos
- Article date: 2026-09-17
- Summary: macOSデバイスをJamf Proに登録し、Microsoft Defender for Endpointのプロファイルや展開ポリシーを受け取る方法を学びましょう。

Jamf ProでmacOSデバイスを登録し、Jamf ProがMicrosoft Defender for Endpointで必要な設定プロファイルや展開ポリシーを提供できるようにします。 招待ベースのデバイス登録や自動デバイス登録をコンピュータPreStageで使うことができます。

Jamf ProはDefender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていない別の製品です。 これらの手順を利用するには、組織が別のJamf Proサブスクリプションを必要とします。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。 もしあなたの組織でJamf Proを使用していない場合は、Microsoft [IntuneでDefender for Endpointを展開](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune)するか、[別のMDMソリューションを使う](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm)ことができます。

Important

Microsoftは統合シナリオをサポートするためにJamf Proに関する情報を提供していますが、このサードパーティ製品に対するトラブルシューティングサポートは提供していません。 Jamf Pro特有の問題については、Jamfサポートまでお問い合わせください。

### 前提条件

macOSデバイスに登録する前に、以下の要件を満たしていることを確認してください:

- [macOSのPrerequisitesでDefender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)を確認してください。
- [Jamf Proでコンピュータグループを設定してください](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-device-groups)。
- [macOS上でJamf Proを使ってDefender for Endpointを展開・設定](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies)します。
- Jamf Proアカウントに、登録を設定し、コンピュータを適切なグループまたはPreStage 登録に割り当てる権限があることを確認してください。

### 登録方法を選択する

Jamf Proは複数の登録方法をサポートしています。 Defender for Endpointの展開シリーズでは、以下の2つの方法がカバーされています。

- ユーザー主導のデバイス登録のための登録招待。
- コンピュータPreStageを使った自動デバイス登録。

組織のデバイス所有権および展開要件に合った登録方法を選択してください。

### 登録招待を使ってデバイスを登録します

Jamf Proデバイス登録は、自動化デバイス登録の対象外の機関所有のMacコンピュータを対象としています。 登録招待はユーザーに登録ポータルへのメールアクセスを与え、有効期限、サインイン要件、招待回数などのオプションをコントロールできます。

現在のJamf Proドキュメントを使って、招待ベースの登録を設定し、完了してください:

- [コンピュータのデバイス登録](https://learn.jamf.com/r/jamf-pro-documentation-current/Device_Enrollment_for_Computers)を確認してください。
- [User-Initiated 登録設定](https://learn.jamf.com/r/jamf-pro-documentation-current/Configuring_the_User-Initiated_Enrollment_Settings)を設定してください。
- [メールでコンピュータ登録の招待を送信する](https://learn.jamf.com/r/jamf-pro-documentation-current/Sending_a_Computer_Enrollment_Invitation)に従ってください。
- ユーザーに [コンピュータのデバイス登録体験](https://learn.jamf.com/r/jamf-pro-documentation-current/User-Initiated_Enrollment_Experience_for_Computers)を提供します。

### 自動デバイス登録を使ってデバイスの登録を行います

自動デバイス登録は、組織所有のMacコンピュータに一般的に使われ、初期設定時に登録されます。 Jamf ProはコンピュータのPreStage登録を用いて登録体験と対象機器を定義します。

最新のJamf Proドキュメントを使って自動デバイス登録を設定してください:

- Apple Business ManagerやApple School Managerとの必要な統合を含む [、コンピュータの自動デバイス登録](https://learn.jamf.com/r/jamf-pro-documentation-current/Automated_Device_Enrollment_for_Computers)を確認してください。
- [コンピュータのプレステージ登録](https://learn.jamf.com/r/jamf-pro-documentation-current/Computer_PreStage_Enrollments)がどのように設定と範囲を定義しているかを確認しましょう。
- [コンピュータのPreStage登録を作成または編集する](https://learn.jamf.com/r/jamf-pro-documentation-current/Configuring_a_Computer_PreStage_Enrollment)に従ってください。

### デバイスの登録を確認する

登録画面や必要なユーザー操作はmacOSバージョンやJamf Proの登録設定によって異なります。 選択した登録方法については、固定された画面順序に頼るのではなく、現在のJamfドキュメントに従ってください。

登録完了後、Jamf Proで各Macが登録済み、指定されたコンピュータグループまたはPreStageに登録されていること、Defender for Endpointの設定プロファイルと展開ポリシーが届いていることを確認しましょう。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-jamfpro-policies"} -->
## macOSでJamf Proを使ってMicrosoft Defender for Endpointを設定 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies
- Service: defender-endpoint / macos
- Article date: 2026-09-17
- Summary: macOS上でMicrosoft Defender for EndpointをJamf Proでデプロイし、オンボーディング、セキュリティ設定、権限、アップデートの設定方法を学びましょう。

Appleデバイス向けのサードパーティ製モバイルデバイス管理(MDM)プラットフォームであるJamf Proを使い、組織所有のmacOSデバイス上でMicrosoft Defender for Endpointを展開・管理することができます。

Jamf ProはDefender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていない別の製品です。 これらの手順を利用するには、組織が別のJamf Proサブスクリプションを必要とします。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。 もしあなたの組織でJamf Proを使用していない場合は、Microsoft [IntuneでDefender for Endpointを展開](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune)するか、[別のMDMソリューションを使う](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm)ことができます。

手順では、オンボーディング、ウイルス対策およびエンドポイント検出・応答(EDR)設定、通知、Microsoft AutoUpdate、フルディスクアクセス、システム拡張、ネットワーク拡張、バックグラウンドサービス、Bluetooth権限、パッケージ展開の設定が含まれます。

重要

Microsoftは統合シナリオをサポートするためにJamf Proに関する情報を提供していますが、このサードパーティ製品に対するトラブルシューティングサポートは提供していません。 Jamf Pro特有の問題については、Jamfサポートまでお問い合わせください。

### 前提条件

Jamf ProでDefender for Endpointのポリシーを設定する前に、以下の要件を満たしていることを確認してください。

- [macOS 上の Microsoft Defender for Endpoint の前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)を、ライセンス、サポートされている macOS のバージョン、ネットワーク接続などを含めて確認してください。
- 組織がJamf Proのサブスクリプションを持っていること、設定プロファイル、ポリシー、パッケージ、スクリプト、スマートコンピュータグループの作成権限があるかを確認してください。
- [Jamf ProでmacOSのデバイスグループを設定してください](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-device-groups)。

### ステップ1:Defender for Endpointパッケージを入手する

重要

デバイスを表示、管理、オンボードするには、適切なロールが割り当てられている必要があります。 詳細については、「[Microsoft Entra のグローバル ロールを使用して Microsoft Defender XDR へのアクセスを管理する](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions#manage-access-to-microsoft-defender-xdr-with-microsoft-entra-global-roles)」を参照してください。

オンボーディングおよびインストールパッケージをダウンロードするには、以下の手順に従ってください:

1. https://security.microsoft.com/securitysettings/endpoints/onboardingの Microsoft Defender ポータルの**オンボーディング**ページで、以下の設定を設定してください:

    - **ステップ1:展開を開始するオペレーティングシステムを選択し**てください: **macOS**を選択します。
    - **接続タイプ**: **ストリームラインを選択します**。 進む前に、デバイスとネットワークが [効率的な接続要件](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity#prerequisites)を満たしているか確認してください。
    - **展開方法**:**Mobile デバイス管理 / Microsoft Intune**を選択します。
2. 「 **ダウンロードオンボーディングパッケージ**」を選択し、見つけやすい場所に保存 `GatewayWindowsDefenderATPOnboardingPackage.zip` 。
3. `GatewayWindowsDefenderATPOnboardingPackage.zip`の内容を抽出します。 抽出したパッケージ内で `jamf` フォルダを開きます。そこには `WindowsDefenderATPOnboarding.plist`が含まれています。
4. インストール**パッケージをダウンロード**を選択し、ステップ12:macOSでのMicrosoft Defender for Endpoint展開で使用するために保存`wdav.pkg`。

### 手順 2: オンボード パッケージを使用して Jamf Pro で構成プロファイルを作成する

Defender for Endpointのオンボーディング情報を含むJamf Pro構成プロファイルを作成・割り当てます。 現在のJamf Proの手順については、「 [アプリケーションおよびカスタム設定ペイロードを使ったカスタムコンピュータ構成プロファイルの展開](https://learn.jamf.com/r/technical-articles/Deploying_Custom_Computer_Configuration_Profiles_Using_the_Application_and_Custom_Settings_Payload)」をご覧ください。

以下のDefender固有の値をご利用ください:

- **設定ファイル**:抽出したオンボーディングパッケージで `jamf\WindowsDefenderATPOnboarding.plist`を使用します。
- **名前**: `MDE onboarding for macOS`などのわかりやすい名前を入力します。
- **説明**: `MDE EDR onboarding for macOS`などの説明を入力します。
- **カテゴリ**:組織が定義するカテゴリを選択するか、この値を `None`に設定したままにします。
- **配布方法**: `Install Automatically`を選択してください。
- **レベル**: `Computer Level`を選択します。
- **ペイロード**: **アプリケーション&カスタム設定**を選択し、プロパティリストをアップロードします。
- **選好領域**: `com.microsoft.wdav.atp`の登場。
- **スコープ**:対象となるmacOSデバイスを含むコンピュータグループを選択します。

### 手順 3: Microsoft Defender for Endpoint設定を構成する

Microsoft DefenderポータルかJamf Proでウイルス対策やEDR設定を設定してください。

重要

Defender for Endpointのセキュリティ設定管理ポリシーは、Jamf Proや他のサードパーティMDMソリューションで設定された矛盾する設定よりも優先されます。

#### Microsoft Defenderポータルでポリシーを設定する

開始する前に、「Intune でのMicrosoft Defender for Endpointの[構成](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/configure-integration)」で説明されているセットアップを完了します。

Microsoft Defender ポータルを使用して、macOS セキュリティ ポリシーを作成し、デバイスに割り当てます。

詳細な手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy) 」(リンクが新しいタブで開きます)をご覧ください。

https://security.microsoft.com/policy-inventory?osPlatform=MacのDefenderポータルの**エンドポイントセキュリティポリシー**ページの**macOSポリシー**タブでポリシーを作成する際は、以下の特定の設定をご利用ください:

- **プラットフォームを選択し**てください: **macOS**を選択します。
- **テンプレートを選択し**てください:設定したい設定に応じて、以下の数値のいずれかを選択してください:
    - **Microsoft Defender ウイルス対策**
    - **エンドポイントでの検出と対応**

ポリシー作成ウィザードでは、以下の設定をご利用ください:

- **設定タブ** :このプロファイルで管理したい設定を設定してください。
- **割り当てタブ**:割り当てグループの制限は、Defender for Endpointのセキュリティ設定管理で管理されるデバイスに適用されます。 詳細については、「 [割り当て」の手順を](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy)参照してください。

セキュリティ設定の管理の詳細については、次の記事を参照してください。

- [Microsoft Intuneを使用してデバイスのMicrosoft Defender for Endpointを管理する](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/security-settings-management)
- [Defender for Endpoint で Windows、macOS、Linuxのセキュリティ設定をネイティブに管理する](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/manage-security-settings-for-windows-macos-and-linux-natively-in/ba-p/3870617)

#### Jamf Proでポリシーを設定する

Jamf Proのグラフィカルユーザーインターフェース(GUI)を使って、Defender for Endpointの設定を個別に設定してください。 あるいは、レガシーメソッドを使ってテキストエディタでプロパティリスト(`.plist`)ファイルを作成し、Jamf Proにアップロードする方法もあります。

- `com.microsoft.wdav` として正確な値  を使用してください。 Defender for Endpointはこのドメインと`com.microsoft.wdav.ext`を使って管理設定を読み込みます。
- `com.microsoft.wdav.ext`はGUIメソッドを使い、スキーマにまだ設定されていない設定を設定する必要がある場合のみ使ってください。

#### Jamf Pro GUI を使用してDefender設定を構成する

このメソッドを使用して、Defenderの JSON スキーマを Jamf Pro にインポートし、GUI を使用して設定を構成します。

1. [Microsoft Defender for Endpoint GitHubリポジトリ](https://github.com/microsoft/mdatp-xplat/tree/master/macos/schema)からDefender for Endpointの`schema.json`ファイルをダウンロードしてください。 Jamf Proはこのスキーマを使ってGUI内の利用可能な設定を入力します:

    ```bash
    curl -o ~/Documents/schema.json https://raw.githubusercontent.com/microsoft/mdatp-xplat/master/macos/schema/schema.json
    ```
2. Jamfの指示に従って [カスタムコンピュータ構成プロファイルを展開](https://learn.jamf.com/r/technical-articles/Deploying_Custom_Computer_Configuration_Profiles_Using_the_Application_and_Custom_Settings_Payload)してください。 以下のDefender固有の値をご利用ください:

    - **名前**: `MDATP MDAV configuration settings`などのわかりやすい名前を入力します。
    - **カテゴリ**:組織が定義するカテゴリを選択するか、この値を `None`に設定したままにします。
    - **レベル**: `Computer Level`を選択します。
    - **配布方法**: `Install Automatically`を選択してください。
    - **ペイロード**: **「アプリケーション&カスタム設定**&gt;**外部アプリケーション**」を選択します。
    - **出典**: **カスタムスキーマ**を選択し、 `schema.json`をアップロードしてください。
    - **選好領域**: `com.microsoft.wdav`の登場。
    - **Preferences Domain Properties**:Jamf Proで管理したい設定を選択してください。 選択していない設定は、ユーザーがローカルで設定できるように引き続き利用可能です。
    - **スコープ**:対象となるmacOSデバイスを含むコンピュータグループを選択します。

Microsoft Defender for Endpointは、時間の経過に伴って新しい設定を追加します。 エンドポイント設定の新しいDefenderがスキーマに追加され、新しいバージョンがGitHubに発行されます。 更新プログラムを取得するには、更新されたスキーマをダウンロードし、既存の構成プロファイルを編集します。 [ **アプリケーション & カスタム設定** ] タブで、[ **スキーマの編集**] を選択します。

#### 従来の方法を使用してDefender設定を構成する

このレガシーメソッドを使って、テキストエディタで設定リストを手動で作成し、Jamf Proにアップロードしてください。

重要

Intuneのプロパティリストではなく、Jamf Proのプロパティリストをアップロードしてください。 Jamf ProはIntuneファイルをアップロードするとエラーを表示します。

1. プロパティリストに以下のDefender for Endpointの設定を含める:

    - `enableRealTimeProtection`
    - `passiveMode`(この設定はデフォルトでオフです。MacでMicrosoft以外のウイルスソフトを実行する予定がある場合は、`true`に設定してください。)
    - `exclusions`
    - `excludedPath`
    - `excludedFileExtension`
    - `excludedFileName`
    - `exclusionsMergePolicy`
    - `allowedThreats` (サンプルにはEICARが含まれています。特にEICARを使って保護を確認する予定がある場合は、概念実証のためにEICARのエントリーを削除してください。)
    - `disallowedThreatActions`
    - `potentially_unwanted_application`
    - `archive_bomb`
    - `cloudService`
    - `automaticSampleSubmission`
    - `tags`
    - `hideStatusMenuIcon`

    詳細については、「 [Jamf の完全な構成プロファイルのプロパティリスト](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences#property-list-for-jamf-full-configuration-profile)」を参照してください。

    ```XML
      <?xml version="1.0" encoding="UTF-8"?>
      <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
      <plist version="1.0">
      <dict>
          <key>antivirusEngine</key>
          <dict>
              <key>enableRealTimeProtection</key>
              <true/>
              <key>passiveMode</key>
              <false/>
              <key>exclusions</key>
              <array>
                  <dict>
                      <key>$type</key>
                      <string>excludedPath</string>
                      <key>isDirectory</key>
                      <false/>
                      <key>path</key>
                      <string>/var/log/system.log</string>
                  </dict>
                  <dict>
                      <key>$type</key>
                      <string>excludedPath</string>
                      <key>isDirectory</key>
                      <true/>
                      <key>path</key>
                      <string>/home</string>
                  </dict>
                  <dict>
                      <key>$type</key>
                      <string>excludedFileExtension</string>
                      <key>extension</key>
                      <string>pdf</string>
                  </dict>
                  <dict>
                      <key>$type</key>
                      <string>excludedFileName</string>
                      <key>name</key>
                      <string>cat</string>
                  </dict>
              </array>
              <key>exclusionsMergePolicy</key>
              <string>merge</string>
              <key>allowedThreats</key>
              <array>
                  <string>EICAR-Test-File (not a virus)</string>
              </array>
              <key>disallowedThreatActions</key>
              <array>
                  <string>allow</string>
                  <string>restore</string>
              </array>
              <key>threatTypeSettings</key>
              <array>
                  <dict>
                      <key>key</key>
                      <string>potentially_unwanted_application</string>
                      <key>value</key>
                      <string>block</string>
                  </dict>
                  <dict>
                      <key>key</key>
                      <string>archive_bomb</string>
                      <key>value</key>
                      <string>audit</string>
                  </dict>
              </array>
              <key>threatTypeSettingsMergePolicy</key>
              <string>merge</string>
          </dict>
          <key>cloudService</key>
          <dict>
              <key>enabled</key>
              <true/>
              <key>diagnosticLevel</key>
              <string>optional</string>
              <key>automaticSampleSubmission</key>
              <true/>
          </dict>
          <key>edr</key>
          <dict>
              <key>tags</key>
              <array>
                  <dict>
                      <key>key</key>
                      <string>GROUP</string>
                      <key>value</key>
                      <string>ExampleTag</string>
                  </dict>
              </array>
          </dict>
          <key>userInterface</key>
          <dict>
              <key>hideStatusMenuIcon</key>
              <false/>
          </dict>
      </dict>
      </plist>
    ```
2. ファイルを `MDATP_MDAV_configuration_settings.plist`として保存します。
3. Jamfの指示に従って [カスタムコンピュータ構成プロファイルを展開](https://learn.jamf.com/r/technical-articles/Deploying_Custom_Computer_Configuration_Profiles_Using_the_Application_and_Custom_Settings_Payload)してください。 以下のDefender固有の値をご利用ください:

    - **名前**: `MDATP MDAV configuration settings`などのわかりやすい名前を入力します。
    - **カテゴリ**:組織が定義するカテゴリを選択するか、この値を `None`に設定したままにします。
    - **配布方法**: `Install Automatically`を選択してください。
    - **レベル**: `Computer Level`を選択します。
    - **ペイロード**: **アプリケーション&カスタム設定**を選択し、 `MDATP_MDAV_configuration_settings.plist`をアップロードします。
    - **選好領域**: `com.microsoft.wdav`の登場。
    - **スコープ**:対象となるmacOSデバイスを含むコンピュータグループを選択します。

### ステップ4:通知設定の設定

注:

[対応しているmacOSのバージョン](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites#system-requirements)を使いましょう。 Defender for EndpointはmacOS 11(Big Sur)で導入されたmacOS通知設定を使用しています。

Defender for EndpointやMicrosoft AutoUpdateからの通知を受信できるJamf Proの設定プロファイルを作成します。

1. [notif.mobileconfig](https://raw.githubusercontent.com/microsoft/mdatp-xplat/master/macos/mobileconfig/profiles/notif.mobileconfig)をダウンロードしてください。
2. Jamfの指示に従って [設定プロファイルをアップロード](https://learn.jamf.com/r/jamf-pro-documentation-current/Uploading_a_Configuration_Profile_macOS)してください。
3. プロファイルを対象となるmacOSデバイスを含むコンピュータグループにスコープします。

このプロフィールはバナー、バッジ、サウンド、通知センターの通知を有効にします。 ロック画面の通知を隠し、以下のバンドルIDの重要なアラートを無効にします:

- `com.microsoft.wdav.tray`
- `com.microsoft.autoupdate2`

### 手順 5: Microsoft AutoUpdate (MAU) を構成する

Microsoft AutoUpdate (MAU) では、Microsoft Defender for Endpointを含め、Microsoftアプリケーションを macOS 上で最新の状態に保ちます。 更新プログラムをデバイスに配信する方法を管理するには、次の設定を構成します。

1. 次のMicrosoft Defender for Endpoint構成設定を使用します。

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
     <key>SendAllTelemetryEnabled</key>
     <true/>
    </dict>
    </plist>
    ```
2. 物件リストは `MDATP_MDAV_MAU_settings.plist`として保存してください。
3. Jamfの指示に従って [カスタムコンピュータ構成プロファイルを展開](https://learn.jamf.com/r/technical-articles/Deploying_Custom_Computer_Configuration_Profiles_Using_the_Application_and_Custom_Settings_Payload)してください。 以下のDefender固有の値をご利用ください:

    - **名前**: `MDATP MDAV MAU settings`などのわかりやすい名前を入力します。
    - **カテゴリ**:組織が定義するカテゴリを選択するか、この値を `None`に設定したままにします。
    - **配布方法**: `Install Automatically`を選択してください。
    - **レベル**: `Computer Level`を選択します。
    - **ペイロード**: **アプリケーション&カスタム設定**を選択し、 `MDATP_MDAV_MAU_settings.plist`をアップロードします。
    - **選好領域**: `com.microsoft.autoupdate2`の登場。
    - **スコープ**:対象となるmacOSデバイスを含むコンピュータグループを選択します。

利用可能な設定や対応する値の説明については、[Microsoft AutoUpdateの設定](https://learn.microsoft.com/ja-jp/microsoft-365-apps/mac/mau-preferences)を参照してください。

### ステップ6:Microsoft Defender for Endpointにフルディスクアクセスを付与する

Jamf Proの設定プロファイルを作成し、Defender for Endpointにフルディスクアクセスを許可します。

1. [fulldisk.mobileconfig](https://github.com/microsoft/mdatp-xplat/blob/master/macos/mobileconfig/profiles/fulldisk.mobileconfig)をダウンロードしてください。
2. Jamfの指示に従って [設定プロファイルをアップロード](https://learn.jamf.com/r/jamf-pro-documentation-current/Uploading_a_Configuration_Profile_macOS)してください。
3. プロファイルを対象となるmacOSデバイスを含むコンピュータグループにスコープします。

プロファイルは以下のバンドルIDへのアクセス `SystemPolicyAllFiles` 許可します:

- `com.microsoft.wdav`
- `com.microsoft.wdav.epsext`
- `com.microsoft.dlp.daemon`

注:

Apple MDMの設定プロファイルを通じて許可されたフルディスクアクセスは、macOSのシステム設定の **フルディスクアクセス** リストには表示されません。

### ステップ7:Microsoft Defender for Endpointのシステム拡張を承認する

Jamf Proの設定プロファイルを作成し、Defender for Endpointのシステム拡張を承認します。

1. [sysext.mobileconfig](https://github.com/microsoft/mdatp-xplat/blob/master/macos/mobileconfig/profiles/sysext.mobileconfig)をダウンロードしてください。
2. Jamfの指示に従って [設定プロファイルをアップロード](https://learn.jamf.com/r/jamf-pro-documentation-current/Uploading_a_Configuration_Profile_macOS)してください。
3. プロファイルを対象となるmacOSデバイスを含むコンピュータグループにスコープします。

プロファイルはMicrosoft Team ID `UBF8T346G9`を使ってこれらのシステム拡張を承認します:

- `com.microsoft.wdav.epsext`
- `com.microsoft.wdav.netext`

### ステップ8:ネットワーク拡張の設定

Defender for Endpointのネットワーク拡張は、ネットワーク保護、ウェブコンテンツフィルタリング、カスタムネットワークインジケーターをサポートするためにネットワークトラフィックを検査します。

注:

[対応しているmacOSのバージョン](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites#system-requirements)を使いましょう。 Defender for EndpointはmacOS 11(Big Sur)で導入されたシステム拡張フレームワークを使用しています。

1. [netfilter.mobileconfig](https://github.com/microsoft/mdatp-xplat/blob/master/macos/mobileconfig/profiles/netfilter.mobileconfig)をダウンロードしてください。
2. Jamfの指示に従って [設定プロファイルをアップロード](https://learn.jamf.com/r/jamf-pro-documentation-current/Uploading_a_Configuration_Profile_macOS)してください。
3. プロファイルを対象となるmacOSデバイスを含むコンピュータグループにスコープします。

プロファイルは以下のDefender固有の値を構成します:

- **フィルター名**: `Microsoft Defender Content Filter`
- **識別子**: `com.microsoft.wdav`
- **フィルターの順序**: `Inspector`
- **ソケットフィルター**: `com.microsoft.wdav.netext`
- **MicrosoftチームID**:`UBF8T346G9`

### ステップ9:バックグラウンドサービスの設定

重要

macOS 13(Ventura)では、バックグラウンドで動作するアプリに対してプライバシーコントロールが導入されました。 Defender for Endpointは、デーモンプロセスがバックグラウンドで動作することを求めています。

この構成プロファイルは必要なバックグラウンドサービス権限を付与します。 macOS 13以前にJamf Pro経由でDefender for Endpointを設定していた場合は、このプロファイルでデプロイメントを更新してください。

[Microsoft Defender for Endpoint macOS mobileconfig プロファイル リポジトリ](https://raw.githubusercontent.com/microsoft/mdatp-xplat/master/macos/mobileconfig/profiles/background_services.mobileconfig)から[background_services.mobileconfig](https://github.com/microsoft/mdatp-xplat/tree/master/macos/mobileconfig/profiles)をダウンロードします。

Jamfの指示に従って [設定プロファイルをアップロード](https://learn.jamf.com/r/jamf-pro-documentation-current/Uploading_a_Configuration_Profile_macOS)し、そのプロファイルを対象となるmacOSデバイスを含むコンピュータグループにスコープします。

### ステップ10:Bluetooth権限を付与する

重要

macOS 14(Sonoma)では、アプリがBluetoothにアクセスする前に明示的な同意が必要という要件が導入されました。 Defender for Endpointは、デバイス制御のためにBluetoothポリシーを設定する場合にのみこのアクセスを必要とします。

[Microsoft Defender for Endpoint macOS mobileconfig プロファイル リポジトリ](https://github.com/microsoft/mdatp-xplat/blob/master/macos/mobileconfig/profiles/bluetooth.mobileconfig)から [bluetooth.mobileconfig](https://github.com/microsoft/mdatp-xplat/tree/master/macos/mobileconfig/profiles) をダウンロードします。

重要

プロフィールをアップロードする前に、Jamf Pro版がBluetoothペイロードに対応しているか確認してください。 Jamf Proがサポートされていないペイロードを削除した場合は、まずダウンロードした設定プロファイルに署名し、Jamf Proがそれを封印済みとして扱い、変更しません。

macOSキーチェーンには少なくとも1つの署名証明書が必要です。 自己署名証明書で十分です。 証明書名を見つけるために利用可能なコード署名識別をリストアップします:

```bash
> /usr/bin/security find-identity -p codesigning -v

  1) 70E46A47F552EA8D58521DAC1E7F5144BA3012BC "DevCert"
  2) 67FC43F3FAB77662BB7688C114585BAA37CA8175 "Mac Developer: John Doe (1234XX234)"
  3) E142DFD879E5EB60FA249FB5B24CEAE3B370394A "Apple Development: Jane Doe 7XX7778888)"
  4) 21DE31645BBF1D9F5C46E82E87A6968111E41C75 "Apple Development: me@example.com (8745XX123)"
     4 valid identities found
```

記載されている署名識別子の中から1つを選び、引用された証明書名を `-N` パラメータとして指定します。 このコマンドはBluetooth設定プロファイルに署名し、Jamf Proがペイロードを改変しないようにします:

```bash
/usr/bin/security cms -S -N "DevCert" -i bluetooth.mobileconfig -o bluetooth-signed.mobileconfig
```

Jamfの指示に従って [設定プロファイルをアップロード](https://learn.jamf.com/r/jamf-pro-documentation-current/Uploading_a_Configuration_Profile_macOS)してください。 `bluetooth-signed.mobileconfig`アップロードし、ターゲットとなるmacOSデバイスを含むコンピュータグループにプロファイルをスコープします。

注:

Apple MDMの設定プロファイルから許可されたBluetoothアクセスは、macOSのシステム設定の **Bluetooth** リストには表示されません。

### 手順 11: macOS でMicrosoft Defender for Endpointを使用してスキャンをスケジュールする

定期的なクイックスキャンまたはフルスキャンの設定については、[macOSのMicrosoft Defender for Endpointでのスケジューリングスキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-schedule-scan)をご覧ください。

### 手順 12: macOS にMicrosoft Defender for Endpointをデプロイする

Microsoft Defender for Endpoint パッケージを Jamf Pro にアップロードし、展開ポリシーを作成して macOS デバイスに配布します。

現在のJamf Proの手順については、 [パッケージ展開](https://learn.jamf.com/r/jamf-pro-documentation-current/Package_Deployment)を参照してください。 以下のDefender固有の値をご利用ください:

- **パッケージ**:ステップ1でダウンロードした`wdav.pkg`ファイルをアップロードしてください。
- **表示名**: `Microsoft Defender for Endpoint`などの記述名を入力します。
- **マニフェストファイル**:この値は空欄のままにしてください。 Defender for Endpointはマニフェストファイルを必要としません。
- **オプション**と**制限**:Defender for Endpointは特定の値を要求しません。 これらの設定は、組織のパッケージ展開要件に基づいて設定してください。
- **ポリシートリガー**: **繰り返しチェックイン** を選択します。
- **パッケージのペイロード**:Defender for Endpointパッケージを追加し、インストールを設定する。
- **範囲**:Defenderプロファイルを持つデバイスのためにスマートコンピュータグループを作成する」で説明されているスマートコンピュータグループを選択します。
- **セルフサービス**:オプションでポリシーをセルフサービスでオンデマンドインストール可能にできます。

#### Defenderプロファイルを持つデバイス用にスマートコンピュータグループを作成する

登録済みデバイスには、Defender for Endpointパッケージをインストールする前に、必要な設定プロファイルをインストールしてください。 Jamf Proは通常、設定プロファイルを即座にプッシュしますが、デバイスがチェックインした際にポリシーが実行されます。 例えば、デバイスがロックされている場合、プロファイルの展開が遅れることがあります。

正しい展開順序を強制するために、Defender for Endpointの設定プロファイルを受けたデバイス向けにスマートコンピュータグループを作成しましょう。 パッケージポリシーをそのグループにスコープし、Jamf Proがプロファイルが存在した後にのみDefender for Endpointをインストールします。

現在のJamf Proの手順については [、「スマートグループの作成](https://learn.jamf.com/r/jamf-pro-documentation-current/Creating_a_Smart_Group)」をご覧ください。 以下のDefender専用設定をご利用ください:

- 必要なDefender for Endpointの設定プロファイルごとにプロファイル**名**の基準を追加してください。
- プロファイル条件を `AND` と組み合わせて、必要なプロファイルをすべて受け取ったデバイスだけをグループに含めます。
- このスマートコンピュータグループに対してDefender for Endpointパッケージポリシーを適用してください。

### すべてのDefender プロファイルの構成プロファイル スコープを確認する

Jamf Proは各構成プロファイルごとにスコープが必要です。 Defender for Endpointパッケージを受け取るすべてのデバイスが、すべての該当プロファイルも受け取っていることを確認してください:

- オンボーディング(ステップ2)
- Defender for Endpointの設定(ステップ3)
- 通知(ステップ4)
- Microsoft AutoUpdate(ステップ5)
- フルディスクアクセス(ステップ6)
- システム拡張(ステップ7)
- ネットワーク拡張(ステップ8)
- バックグラウンドサービス(ステップ9)
- Bluetooth権限(ステップ10)

重要

Jamf Proスマートコンピュータグループは、指定された条件に合致するデバイスを動的に含みます。 これらのグループを使って設定プロファイルやポリシーを展開できます。

Defender for Endpointの存在をスマートコンピュータグループの基準として使わないでください。 この依存関係は、診断が難しい展開問題を引き起こすことがあります。

Defender for Endpointはインストール時にすべての該当する設定プロファイルが必要です。

プロファイルのデプロイがすでにインストールされているDefender for Endpointに依存している場合、プロファイルは遅延します。 デバイスが異常な状態になったり、本来であればプロファイルによって自動的に承認される権限について、ユーザーに承認を求めるメッセージが表示されたりする場合があります。 Defender for Endpointパッケージは、必要な設定プロファイルがすべて揃った後にのみ展開してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-preferences"} -->
## macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences
- Service: defender-endpoint / macos
- Article date: 2026-09-18
- Summary: エンタープライズ組織の macOS でMicrosoft Defender for Endpointを構成します。

管理されたmacOSデバイス上で、Microsoft Defender for Endpointの設定設定プロファイルを使えば一貫して管理できます。 管理された設定は、デバイス上でローカル設定された設定よりも優先され、ローカルで変更するには管理者権限が必要です。

この記事は、Microsoft Intune、Jamf Pro、またはその他のモバイルデバイス管理(MDM)ソリューションを通じて設定プロファイルを展開するセキュリティ管理者のためのものです。 Defender Antivirusの設定、クラウド配信保護、ユーザーインターフェース、エンドポイント検出・応答(EDR)、改ざん防止のための参考情報とサンプルプロファイルを提供します。

設定を設定する前に、[macOS上のDefender for Endpointの前提](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)条件を確認してください。 完全な展開ワークフローについては、[macOSの「Deploy Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac#deploy-defender-for-endpoint-on-macos)」をご覧ください。 コマンドラインインターフェースからローカルで設定を設定するには、「 [コマンドラインから設定](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-resources#configuring-from-the-command-line)」をご覧ください。

### 構成プロファイルの構造

設定プロファイルは、キーと値のペアで構成されたAppleプロパティリストXMLを使用しています。 各キーは好みの名前です。 値は単純な数字から、入れ子リストの好みリストのような複雑なものまであります。 管理ツールで要求される形式でXMLを保存またはアップロードしてください。

重要

広く展開する前に、限られたデバイス群で設定プロファイルをテストしてください。 プロファイルのレイアウトは使用する管理コンソールによって異なります。 この記事では、Jamf ProおよびMicrosoft Intuneの例を含みます。

構成プロファイルの最上位には、Defender for Endpointの機能、ウイルス対策エンジン、クラウド配信の保護、ユーザーインターフェース、エンドポイント検出・応答(EDR)、改ざん防止のための製品全体の設定と辞書が含まれています。

#### 機能の好み

`features`辞書を使ってエンドポイント機能の個別Defenderを管理してください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `features` |
| **データ型** | 辞書 (入れ子の設定) |
| **コメント** | 辞書には行動監視などの機能設定が含まれています。 |

##### 行動監視の設定

デバイス上で行動監視とブロッキングが有効かどうかを指定してください。

注:

行動監視はリアルタイム保護が有効である場合にのみ適用されます。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `behaviorMonitoring` |
| **データ型** | 文字列 |
| **指定可能な値** | `disabled`<br>`enabled` (既定値) |
| **コメント** | Microsoft Defender for Endpoint バージョン101.24042.0002以降で利用可能。 |

#### ウイルス対策エンジンの基本設定

`antivirusEngine`辞書を使ってDefenderウイルス対策の設定を管理してください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `antivirusEngine` |
| **データ型** | 辞書 (入れ子の設定) |
| **コメント** | 辞書には、執行レベル、ファイルハッシュ計算、スキャン除外、許可された脅威、脅威タイプ設定、スキャン履歴保持の設定が含まれています。 |

##### ウイルス対策エンジンの適用レベル

アンチウイルスエンジンの強制レベルを指定する:

- `real_time` (デフォルト):リアルタイム保護を有効にし、アクセスされたファイルをスキャンする。
- `on_demand`:リアルタイム保護をオフにし、ファイルを必要に応じてスキャンしてください。
- `passive`: リアルタイム保護と自動脅威対策をオフにし、オンデマンドのスキャンやセキュリティインテリジェンスの更新を有効にし、ステータスメニューアイコンを非表示にします。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `enforcementLevel` |
| **データ型** | 文字列 |
| **指定可能な値** | `real_time` (既定値) <br>`on_demand`<br><br>`passive` |
| **コメント** | Microsoft Defender for Endpoint バージョン101.10.72以降で利用可能。 |

##### ファイル ハッシュ計算機能を構成する

Defender for Endpointがスキャンしたファイルのハッシュを計算するかどうかを指定してください。 ファイルハッシュ計算はファイルインジケータールールとのマッチングを改善しますが、デバイスの性能に影響を与える可能性があります。 macOSでは、この機能はエンジンバージョン1.1.20000.2以降のスクリプトおよび32ビットおよび64ビットの Mach-O ファイルをサポートします。 詳細については、「 [ファイルのインジケーターを作成する](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file)」を参照してください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `enableFileHashComputation` |
| **データ型** | ブール値 |
| **指定可能な値** | `false` (既定値) <br>`true` |
| **コメント** | Defender for Endpoint バージョン101.86.81以降で利用可能です。 |

##### 定義の更新後にスキャンを実行する

デバイスに新しいセキュリティインテリジェンスアップデートがダウンロードされた後にプロセススキャンを開始するかどうかを指定します。 この設定を有効にすると、デバイスの実行中のプロセスでウイルス対策スキャンがトリガーされます。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `scanAfterDefinitionUpdate` |
| **データ型** | ブール値 |
| **指定可能な値** | `true` (既定値) <br>`false` |
| **コメント** | Microsoft Defender for Endpoint バージョン101.41.10以降で利用可能。 |

##### スキャン アーカイブ (オンデマンドウイルス対策スキャンのみ)

オンデマンドのアンチウイルススキャン中にアーカイブをスキャンするかどうかを指定してください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `scanArchives` |
| **データ型** | ブール値 |
| **指定可能な値** | `true` (既定値) <br>`false` |
| **コメント** | Microsoft Defender for Endpoint バージョン101.41.10以降で利用可能。 |

##### オンデマンド スキャンの並列処理の程度

オンデマンドスキャンに使用されるスレッド数を指定します。 この値はCPU使用率やスキャン時間に影響を与えます。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `maximumOnDemandScanThreads` |
| **データ型** | 整数 |
| **指定可能な値** | `2` (既定値)。 `1`から`64`までの整数を使いましょう。 |
| **コメント** | Microsoft Defender for Endpoint バージョン101.41.10以降で利用可能。 |

##### 除外マージポリシー

管理者定義の除外とユーザー定義の除外を組み合わせるか、管理者定義の除外のみを使用するかを指定します。 ローカルユーザーが除外を定義するのを防ぐために `admin_only` を使いましょう。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `exclusionsMergePolicy` |
| **データ型** | 文字列 |
| **指定可能な値** | `merge` (既定値) <br>`admin_only` |
| **コメント** | Microsoft Defender for Endpoint バージョン100.83.73以降で利用可能です。 |

##### 除外をスキャンする

スキャンから除外するファイル、フォルダ、ファイル拡張子、またはプロセスを指定します。 `exclusions`配列は任意の順序で複数のエントリを含めることができます。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `exclusions` |
| **データ型** | 辞書の配列 |
| **コメント** | 各辞書は `$type` (除外タイプ)、 `path` (ファイルまたはフォルダパス)、 `isDirectory` (パスタイプ)、 `extension` (ファイル拡張子)、または `name` (プロセス名)を含めることができます。 |

###### 除外の種類

スキャン対象から除外されるコンテンツを種類別に指定します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `$type` |
| **データ型** | 文字列 |
| **指定可能な値** | `excludedPath`<br>`excludedFileExtension`<br><br>`excludedFileName` |

###### 除外されたコンテンツへのパス

完全なファイル パスでスキャンから除外されるコンテンツを指定します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `path` |
| **データ型** | 文字列 |
| **指定可能な値** | 有効なパス |
| **コメント** | `$type`が`excludedPath`されている場合にのみ適用されます。 |

##### サポートされている除外の種類

macOS版Defender for Endpointは以下のウイルススキャン除外タイプをサポートしています:

| 除外 | 定義 | 例 |
| --- | --- | --- |
| ファイル拡張子 | 拡張子を持つすべてのファイル(デバイス上の任意の場所) | `.test` |
| ファイル | 完全パスで識別される特定のファイル | `/var/log/test.log`<br>`/var/log/*.log`<br><br>`/var/log/install.?.log` |
| フォルダー | 指定したフォルダーの下にあるすべてのファイル (再帰的に) | `/var/log/`<br>`/var/*/` |
| プロセス | 特定のプロセス (完全なパスまたはファイル名で指定) と、そのプロセスによって開かれたすべてのファイル | `/bin/cat`<br>`cat`<br><br>`c?t` |

重要

排除パスはシンボリックリンクではなく、ハードリンクでなければなりません。 パスがシンボリックリンクかどうかを判別するには、 `file <path-name>`を実行します。

ファイル、フォルダー、およびプロセスの除外では、次のワイルドカードがサポートされています。

| ワイルドカード | 説明 | 例 | 次と一致する | 一致しない |
| --- | --- | --- | --- | --- |
| \* | none を含む任意の数の文字と一致します (パス内でこのワイルドカードを使用する場合は、1 つのフォルダーのみを置き換えます) | `/var/\*/\*.log` | `/var/log/system.log` | `/var/log/nested/system.log` |
| ? | 任意の 1 文字に一致します | `file?.log` | `file1.log`<br>`file2.log` | `file123.log` |

###### スキャン除外パスの種類 (ファイルまたはディレクトリ)

アンチウイルススキャン除外エントリでは、`path`値がファイルかディレクトリかを示すために`isDirectory`を使用します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `isDirectory` |
| **データ型** | ブール値 |
| **指定可能な値** | `false` (既定値) <br>`true` |
| **コメント** | `$type`が`excludedPath`されている場合にのみ適用されます。 |

###### スキャンの除外: ファイル拡張子

アンチウイルススキャンの除外エントリでは、 `extension` を使ってファイル拡張子ごとにファイルを除外します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `extension` |
| **データ型** | 文字列 |
| **指定可能な値** | 有効なファイル拡張子 |
| **コメント** | `$type`が`excludedFileExtension`されている場合にのみ適用されます。 |

###### スキャンの除外: プロセス名またはパス

アンチウイルススキャンの除外エントリでは、 `name` を使ってプロセスとそのプロセスによって開かれたすべてのファイルをスキャンから除外します。 プロセス名(例: `cat`)や、経路全体(例: `/bin/cat`)で指定します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `name` |
| **データ型** | 文字列 |
| **指定可能な値** | 任意の文字列 |
| **コメント** | `$type`が`excludedFileName`されている場合にのみ適用されます。 |

##### 許可される脅威

Defender for Endpointが実行可能な脅威を名前で指定してください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `allowedThreats` |
| **データ型** | 文字列の配列 |

##### 許可されていない脅威アクション

脅威が検出された場合に、ローカル ユーザーが実行できる操作を制限します。 このリストのアクションはユーザーインターフェースには表示されません。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `disallowedThreatActions` |
| **データ型** | 文字列の配列 |
| **指定可能な値** | `allow`（ユーザーが脅威を許可するのを防ぎます） <br>`restore` (ユーザーが隔離からの脅威を復元できない) |
| **コメント** | Microsoft Defender for Endpoint バージョン100.83.73以降で利用可能です。 |

##### 脅威の種類の設定

macOS 上のMicrosoft Defender for Endpointによって特定の脅威の種類がどのように処理されるかを指定します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `threatTypeSettings` |
| **データ型** | 辞書の配列 |
| **コメント** | 配列内の各エントリには、 `key` ( `potentially_unwanted_application` や `archive_bomb`などの脅威の種類) と `value` (実行するアクション: `audit`、 `block`、または `off`) が含まれます。 |

###### 脅威の種類

脅威の種類を指定します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `key` |
| **データ型** | 文字列 |
| **指定可能な値** | `potentially_unwanted_application`<br>`archive_bomb` |

###### 実行する操作

`key`設定で特定された種類の脅威が検出されたときに実行するアクションを指定します。 次のオプションから選択します。

- `audit`: デバイスはこの脅威タイプから保護されていませんが、Defender for Endpointは脅威を記録しています。
- `block`: Defender for Endpointは脅威をブロックし、ユーザーインターフェースおよびMicrosoft Defenderポータルで通知します。
- `off`このデバイスはこの脅威タイプから保護されておらず、Defender for Endpointは脅威を記録しません。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `value` |
| **データ型** | 文字列 |
| **指定可能な値** | `audit` (既定値) <br>`block`<br><br>`off` |

##### 脅威の種類設定のマージ ポリシー

管理者定義とユーザー定義の脅威タイプ設定を組み合わせるか、管理者定義の設定のみを使用するかを指定します。 `admin_only`を使って、ローカルユーザーが脅威タイプ設定を定義するのを防ぎましょう。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `threatTypeSettingsMergePolicy` |
| **データ型** | 文字列 |
| **指定可能な値** | `merge` (既定値) <br>`admin_only` |
| **コメント** | Microsoft Defender for Endpoint バージョン100.83.73以降で利用可能です。 |

##### ウイルス対策スキャン履歴の保持期間 (日数)

デバイスのスキャン履歴に、結果を何日保存するかを指定してください。 結果が期限切れになると、Defender for Endpointはスキャン結果を履歴から削除し、ディスクから隔離されたファイルも削除します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `scanResultsRetentionDays` |
| **データ型** | 整数 |
| **指定可能な値** | `90` (既定値)。 `1`から`180`までの整数を使いましょう。 |
| **コメント** | Microsoft Defender for Endpoint バージョン101.07.23以降で利用可能。 |

##### ウイルス対策スキャン履歴のアイテムの最大数

スキャン履歴に保持するエントリの最大数を指定します。 エントリには、過去に実行されたすべてのオンデマンド スキャンと、すべてのウイルス対策検出が含まれます。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `scanHistoryMaximumItems` |
| **データ型** | 整数 |
| **指定可能な値** | `10000` (既定値)。 `5000`から`15000`までの整数を使いましょう。 |
| **コメント** | Microsoft Defender for Endpoint バージョン101.07.23以降で利用可能。 |

#### クラウド配信の保護の基本設定

macOS上でMicrosoft Defender for Endpointのクラウド提供保護機能を設定してください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `cloudService` |
| **データ型** | 辞書 (入れ子の設定) |
| **コメント** | ディクショナリの内容には、クラウドによる保護、診断収集レベル、クラウド ブロック レベル、自動サンプル送信、セキュリティ インテリジェンスの更新、プロキシ構成の設定が含まれます。 |

##### クラウド配信保護の設定

デバイス上でクラウド配信保護を有効にするかどうかを指定してください。 この機能は有効にしておき、より良い保護を行ってください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `enabled` |
| **データ型** | ブール値 |
| **指定可能な値** | `true` (既定値) <br>`false` |

##### 診断収集のレベル

Defender for EndpointがMicrosoftに送信する診断データのレベルを指定します。 診断データは製品の安全性と最新性を維持し、問題の診断と修正、製品の改善に役立ちます。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `diagnosticLevel` |
| **データ型** | 文字列 |
| **指定可能な値** | `optional` (既定値) <br>`required` |

##### クラウド ブロック レベルを構成する

Defender for Endpointが疑わしいファイルをどれほど積極的にブロックしスキャンするかを具体的に示してください:

- `normal`:デフォルトのブロッキングレベルを使いましょう。
- `moderate`:高い信頼度の検出にのみ評決を下せ。
- `high`パフォーマンス最適化をしながら、未知のファイルを積極的にブロックする。 このレベルは、有害でないファイルをブロックする可能性を高めます。
- `high_plus`未知のファイルは積極的にブロックし、より強化された保護措置を適用してください。 このレベルはデバイスの性能に影響を与える可能性があります。
- `zero_tolerance`未知のプログラムをすべてブロックしろ。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `cloudBlockLevel` |
| **データ型** | 文字列 |
| **指定可能な値** | `normal` (既定値) <br>`moderate`<br><br>`high`<br><br>`high_plus`<br><br>`zero_tolerance` |
| **コメント** | Defender for Endpoint バージョン101.56.62以降で利用可能です。 |

##### 自動サンプル提出の設定

脅威を含む可能性のある疑わしいサンプルがMicrosoftに送られるかを指定します:

- `none`:疑わしいサンプルを自動的に提出しないでください。
- `safe`個人を特定できない不審なサンプルのみを自動的に提出してください。 この値が既定値です。
- `all`:疑わしいサンプルはすべて自動的に提出してください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `automaticSampleSubmissionConsent` |
| **データ型** | 文字列 |
| **指定可能な値** | `none`<br>`safe` (既定値) <br><br>`all` |

注:

macOSはまた、レガシーのブールキー `automaticSampleSubmission`もサポートしています。 プロファイルに両方のキーが含まれている場合、 `automaticSampleSubmissionConsent` が優先されます。

##### 自動セキュリティインテリジェンス更新の設定

セキュリティインテリジェンスのアップデートを自動的にインストールするかどうかを指定します。

| セクション | 値 |
| --- | --- |
| **Key** | `automaticDefinitionUpdateEnabled` |
| **データ型** | ブール値 |
| **指定可能な値** | `true` (既定値) <br>`false` |

##### セキュリティ インテリジェンス更新プログラムの期限 (日数) の期間

最後にインストールされたセキュリティインテリジェンスアップデートが古くなっている日数を指定してください。

| セクション | 値 |
| --- | --- |
| **Key** | `definitionUpdateDue` |
| **データ型** | 整数 |
| **指定可能な値** | `7` (既定値)。 `1`から`30`までの整数を使いましょう。 |

##### セキュリティ インテリジェンスの更新間隔 (秒単位)

Defender for Endpointがセキュリティインテリジェンスの更新を何秒単位でチェックするかを指定してください。

| セクション | 値 |
| --- | --- |
| **Key** | `definitionUpdatesInterval` |
| **データ型** | 整数 |
| **指定可能な値** | `28800` (デフォルトは8時間) `60`(1分)から`86400`(24時間)までの整数を使いましょう。 |
| **コメント** | 値を低く設定しすぎると、繰り返しまたは不要なセキュリティインテリジェンスの更新チェックが発生する可能性があります。 |

##### Defender for Endpoint 通信用のプロキシ

Defender for Endpointのクラウド通信用にプロキシを設定しましょう。 この設定を設定していない場合、Defender for Endpointはシステム全体のプロキシを使用しています。

| セクション | 値 |
| --- | --- |
| **Key** | `proxy` |
| **データ型** | 文字列 |
| **コメント** | フォーマットは `http://proxy.server:port` または `https://proxy.server:port`を使いましょう。 |

重要

誤ったプロキシ設定はDefender for Endpointの機能を妨げる可能性があります。 プロキシ設定を適用した後、デバイス上で `mdatp connectivity test` を実行して接続性をテストしてください。

#### ユーザー インターフェイスの基本設定

macOS 上のMicrosoft Defender for Endpointのユーザー インターフェイスの基本設定を管理します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `userInterface` |
| **データ型** | 辞書 (入れ子の設定) |
| **コメント** | ディクショナリの内容には、状態メニュー アイコンの表示設定、フィードバック オプション、コンシューマー バージョンのサインイン コントロールが含まれます。 |

##### ステータスメニューのアイコンを設定する

画面の右上隅にある状態メニュー アイコンを表示または非表示にするかどうかを指定します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `hideStatusMenuIcon` |
| **データ型** | ブール値 |
| **指定可能な値** | `false` (既定値) <br>`true` |

##### フィードバックオプションの設定

ユーザーがMicrosoftフィードバックを投稿できるかどうかは**、「ヘルプ**&gt;**フィードバック送信**」を選択して指定してください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `userInitiatedFeedback` |
| **データ型** | 文字列 |
| **指定可能な値** | `enabled` (既定値) <br>`disabled` |
| **コメント** | Microsoft Defender for Endpoint バージョン101.19.61以降で利用可能です。 |

##### コンシューマー バージョンのMicrosoft Defenderへのサインインを制御する

ユーザーがコンシューマー バージョンのMicrosoft Defenderにサインインできるかどうかを指定します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `consumerExperience` |
| **データ型** | 文字列 |
| **指定可能な値** | `enabled` (既定値) <br>`disabled` |
| **コメント** | Microsoft Defender for Endpoint バージョン101.60.18以降で利用可能です。 |

#### エンドポイントの検出と応答の基本設定

macOS上のMicrosoft Defender for Endpointのエンドポイント検出および応答(EDR)コンポーネントの設定を管理できます。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `edr` |
| **データ型** | 辞書 (入れ子の設定) |
| **コメント** | ディクショナリの内容には、デバイス タグとグループ識別子の設定が含まれます。 |

##### デバイス タグ

タグ名と値を指定してください。 `GROUP`タグはMicrosoft Defenderポータルのデバイスページに指定された値を追加し、そこでデバイスのフィルタリングやグループ化に使えます。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `tags` |
| **データ型** | 辞書の配列 |
| **コメント** | 配列内の各エントリには、 `key` ( `GROUP` などのタグの種類) と `value` (デバイスに割り当てられたタグ文字列) が含まれています。 |

###### タグの種類

タグの種類を指定してください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `key` |
| **データ型** | 文字列 |
| **指定可能な値** | `GROUP` |

###### タグの値

タグの値を指定してください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `value` |
| **データ型** | 文字列 |
| **指定可能な値** | 任意の文字列 |

重要

- タグタイプごとに1つの値だけを設定してください。
- 同じ設定プロファイル内でタグタイプを繰り返してはいけません。

##### グループ識別子

EDRグループ識別子を指定します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `groupIds` |
| **データ型** | 文字列 |
| **コメント** | デバイスに割り当てられたグループ識別子。 |

#### 改ざん防止

macOS上のMicrosoft Defender for Endpointの改ざん防止コンポーネントの設定を管理できます。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `tamperProtection` |
| **データ型** | 辞書 (入れ子の設定) |
| **コメント** | ディクショナリの内容には、適用レベルと除外の設定が含まれます。 |

##### 実施レベル

改ざん防止の執行レベルを指定してください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `enforcementLevel` |
| **データ型** | 文字列 |
| **指定可能な値** | `disabled`<br>`audit`<br><br>`block` (既定値) |

- `disabled`改ざん防止を解除してください。 Defender for Endpointは改ざんの試みをブロックしたり報告したりしません。
- `audit`改ざんの試みはクラウドに報告し、ブロックせずに報告してください。
- `block`:改ざんの試みをブロックし、クラウドに報告してください。

##### 除外

Microsoft Defenderの資産を改ざんとみなさずに変更できるプロセスを定義してください。 `path`、`teamId`、`signingId`、またはこれらの値の組み合わせを指定します。 また、許可されたプロセスをより正確に特定するために `args` を指定することもできます。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `exclusions` |
| **データ型** | 辞書の配列 |
| **コメント** | 各辞書にはパス、チームID、署名ID、プロセス引数を含めることができます。 |

###### パス

プロセス実行ファイルの正確な経路を指定します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `path` |
| **データ型** | 文字列 |
| **コメント** | シェルスクリプトの場合は、 `/bin/zsh`のようなインタプリタバイナリへの正確なパスを指定します。 ワイルドカードはサポートされていません。 |

###### チーム ID

ベンダーのAppleチームIDを指定してください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `teamId` |
| **データ型** | 文字列 |
| **コメント** | 例えば、MicrosoftチームIDは`UBF8T346G9`です。 |

###### 署名ID

パッケージのApple署名IDを指定してください。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `signingId` |
| **データ型** | 文字列 |
| **コメント** | 例えば、Rubyインタプリタの署名IDは `com.apple.ruby`です。 |

###### 引数を処理する

他の値と組み合わせてプロセスを識別する引数を指定します。

| セクション | 値 |
| --- | --- |
| **ドメイン** | `com.microsoft.wdav` |
| **Key** | `args` |
| **データ型** | 文字列の配列 |
| **コメント** | プロセス引数は、指定された引数と完全に一致している必要があり、大文字と小文字が区別されます。 |

### 推奨される構成プロファイル

推奨される構成プロファイルは、一般的に使われる保護設定の基準を提供します。 以下のセクションのJamf ProプロパティリストとIntune XMLプロファイルの両方がこれらの設定を適用しています。

この設定プロファイル(またはJamf Proの場合はカスタム設定にアップロードされたプロパティリスト)は、以下の設定を適用します:

- リアルタイム保護を有効にしてください。
- 次の脅威の種類の処理方法を指定します。
    - 望ましくない応募をブロックしましょう。
    - Defender for Endpoint のログで、高圧縮率のファイルであるアーカイブ爆弾を監査します。
- セキュリティ インテリジェンスの自動更新を有効にします。
- クラウド提供の保護を有効にします。
- 自動サンプル提出を有効にしてください。

#### Jamf Pro推奨構成プロファイルのプロパティリスト

推奨される構成プロファイルとして、Jamf Proの以下のプロパティリストをご利用ください:

```XML
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>antivirusEngine</key>
    <dict>
        <key>enforcementLevel</key>
        <string>real_time</string>
        <key>threatTypeSettings</key>
        <array>
            <dict>
                <key>key</key>
                <string>potentially_unwanted_application</string>
                <key>value</key>
                <string>block</string>
            </dict>
            <dict>
                <key>key</key>
                <string>archive_bomb</string>
                <key>value</key>
                <string>audit</string>
            </dict>
        </array>
    </dict>
    <key>cloudService</key>
    <dict>
        <key>enabled</key>
        <true/>
        <key>automaticSampleSubmission</key>
        <true/>
        <key>automaticDefinitionUpdateEnabled</key>
        <true/>
    </dict>
    <key>tamperProtection</key>
    <dict>
        <key>enforcementLevel</key>
        <string>block</string>
    </dict>
</dict>
</plist>
```

#### Intune の推奨プロファイル

推奨される Intune プロファイルには、次の XML を使用します。

```XML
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
        <string>C4E6A782-0C8D-44AB-A025-EB893987A295</string>
        <key>PayloadDisplayName</key>
        <string>Microsoft Defender for Endpoint settings</string>
        <key>PayloadDescription</key>
        <string>Microsoft Defender for Endpoint configuration settings</string>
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
                <string>99DBC2BC-3B3A-46A2-A413-C8F9BB9A7295</string>
                <key>PayloadDisplayName</key>
                <string>Microsoft Defender for Endpoint configuration settings</string>
                <key>PayloadDescription</key>
                <string/>
                <key>PayloadVersion</key>
                <integer>1</integer>
                <key>PayloadEnabled</key>
                <true/>
                <key>antivirusEngine</key>
                <dict>
                    <key>enforcementLevel</key>
                    <string>real_time</string>
                    <key>threatTypeSettings</key>
                    <array>
                        <dict>
                            <key>key</key>
                            <string>potentially_unwanted_application</string>
                            <key>value</key>
                            <string>block</string>
                        </dict>
                        <dict>
                            <key>key</key>
                            <string>archive_bomb</string>
                            <key>value</key>
                            <string>audit</string>
                        </dict>
                    </array>
                </dict>
                <key>cloudService</key>
                <dict>
                    <key>enabled</key>
                    <true/>
                    <key>automaticSampleSubmission</key>
                    <true/>
                    <key>automaticDefinitionUpdateEnabled</key>
                    <true/>
                    <key>definitionUpdateDue</key>
                    <integer>7</integer>
                </dict>
                <key>tamperProtection</key>
                <dict>
                    <key>enforcementLevel</key>
                    <string>block</string>
                </dict>
            </dict>
        </array>
    </dict>
</plist>
```

### 完全な構成プロファイルの例

以下のJamf ProおよびIntuneテンプレートは、拡張されたMicrosoft Defender for Endpointの設定セットを示しています。 それらを高度なシナリオの例として使い、組織で求められる設定のみを含めてください。

注意

テンプレートには除外、許可された脅威、タグ、グループ識別子、改ざん防止除外の例が含まれています。 これらの値を展開前に見直し、差し替えまたは削除してください。 特に、 `allowedThreats` エントリはEICARテストファイルの実行を可能にします。

#### Jamf Proフル構成プロファイルのプロパティリスト

以下のプロパティリストは、Jamf Pro向けの拡張されたDefender for Endpointの設定プロファイルを示しており、ウイルス対策エンジン、クラウドサービス、EDR、改ざん防止、ユーザーインターフェースの設定などが含まれています。

```XML
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>antivirusEngine</key>
    <dict>
        <key>enforcementLevel</key>
        <string>real_time</string>
        <key>scanAfterDefinitionUpdate</key>
        <true/>
        <key>scanArchives</key>
        <true/>
        <key>maximumOnDemandScanThreads</key>
        <integer>2</integer>
        <key>exclusions</key>
        <array>
            <dict>
                <key>$type</key>
                <string>excludedPath</string>
                <key>isDirectory</key>
                <false/>
                <key>path</key>
                <string>/var/log/system.log</string>
            </dict>
            <dict>
                <key>$type</key>
                <string>excludedPath</string>
                <key>isDirectory</key>
                <true/>
                <key>path</key>
                <string>/home</string>
            </dict>
            <dict>
                <key>$type</key>
                <string>excludedPath</string>
                <key>isDirectory</key>
                <true/>
                <key>path</key>
                <string>/Users/*/git</string>
            </dict>
            <dict>
                <key>$type</key>
                <string>excludedFileExtension</string>
                <key>extension</key>
                <string>pdf</string>
            </dict>
            <dict>
                <key>$type</key>
                <string>excludedFileName</string>
                <key>name</key>
                <string>cat</string>
            </dict>
        </array>
        <key>exclusionsMergePolicy</key>
        <string>merge</string>
        <key>allowedThreats</key>
        <array>
            <string>EICAR-Test-File (not a virus)</string>
        </array>
        <key>disallowedThreatActions</key>
        <array>
            <string>allow</string>
            <string>restore</string>
        </array>
        <key>threatTypeSettings</key>
        <array>
            <dict>
                <key>key</key>
                <string>potentially_unwanted_application</string>
                <key>value</key>
                <string>block</string>
            </dict>
            <dict>
                <key>key</key>
                <string>archive_bomb</string>
                <key>value</key>
                <string>audit</string>
            </dict>
        </array>
        <key>threatTypeSettingsMergePolicy</key>
        <string>merge</string>
    </dict>
    <key>cloudService</key>
    <dict>
        <key>enabled</key>
        <true/>
        <key>diagnosticLevel</key>
        <string>optional</string>
        <key>automaticSampleSubmission</key>
        <true/>
        <key>automaticDefinitionUpdateEnabled</key>
        <true/>
        <key>cloudBlockLevel</key>
        <string>normal</string>
        <key>definitionUpdateDue</key>
        <integer>7</integer>
    </dict>
    <key>edr</key>
    <dict>
        <key>tags</key>
        <array>
            <dict>
                <key>key</key>
                <string>GROUP</string>
                <key>value</key>
                <string>ExampleTag</string>
            </dict>
        </array>
    </dict>
    <key>tamperProtection</key>
    <dict>
        <key>enforcementLevel</key>
        <string>block</string>
        <key>exclusions</key>
        <array>
        <dict>
            <key>path</key>
            <string>/bin/zsh</string>
            <key>teamId</key>
            <string/>
            <key>signingId</key>
            <string>com.apple.zsh</string>
            <key>args</key>
            <array>
            <string>/usr/local/bin/test.sh</string>
            </array>
        </dict>
        <dict>
            <key>path</key>
            <string>/usr/local/jamf/bin/jamf</string>
            <key>teamId</key>
            <string>483DWKW443</string>
            <key>signingId</key>
            <string>com.jamfsoftware.jamf</string>
        </dict>
        </array>
    </dict>
    <key>userInterface</key>
    <dict>
        <key>hideStatusMenuIcon</key>
        <false/>
        <key>userInitiatedFeedback</key>
        <string>enabled</string>
    </dict>
</dict>
</plist>
```

#### Intune フル プロファイル

次のモバイル構成ペイロードは、エンドポイント macOS 設定で使用可能なすべてのDefenderを展開可能な Intune プロファイルにラップします。 これには、ウイルス対策エンジン、クラウド サービス、EDR、改ざん防止、ユーザー インターフェイスの基本設定が含まれます。

```XML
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
        <string>C4E6A782-0C8D-44AB-A025-EB893987A295</string>
        <key>PayloadDisplayName</key>
        <string>Microsoft Defender for Endpoint settings</string>
        <key>PayloadDescription</key>
        <string>Microsoft Defender for Endpoint configuration settings</string>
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
                <string>99DBC2BC-3B3A-46A2-A413-C8F9BB9A7295</string>
                <key>PayloadDisplayName</key>
                <string>Microsoft Defender for Endpoint configuration settings</string>
                <key>PayloadDescription</key>
                <string/>
                <key>PayloadVersion</key>
                <integer>1</integer>
                <key>PayloadEnabled</key>
                <true/>
                <key>antivirusEngine</key>
                <dict>
                    <key>enforcementLevel</key>
                    <string>real_time</string>
                    <key>behaviorMonitoring</key>
                    <string>enabled</string>
                    <key>scanAfterDefinitionUpdate</key>
                    <true/>
                    <key>scanArchives</key>
                    <true/>
                    <key>maximumOnDemandScanThreads</key>
                    <integer>1</integer>
                    <key>exclusions</key>
                    <array>
                        <dict>
                            <key>$type</key>
                            <string>excludedPath</string>
                            <key>isDirectory</key>
                            <false/>
                            <key>path</key>
                            <string>/var/log/system.log</string>
                        </dict>
                        <dict>
                            <key>$type</key>
                            <string>excludedPath</string>
                            <key>isDirectory</key>
                            <true/>
                            <key>path</key>
                            <string>/home</string>
                        </dict>
                        <dict>
                            <key>$type</key>
                            <string>excludedPath</string>
                            <key>isDirectory</key>
                            <true/>
                            <key>path</key>
                            <string>/Users/*/git</string>
                        </dict>
                        <dict>
                            <key>$type</key>
                            <string>excludedFileExtension</string>
                            <key>extension</key>
                            <string>pdf</string>
                        </dict>
                        <dict>
                            <key>$type</key>
                            <string>excludedFileName</string>
                            <key>name</key>
                            <string>cat</string>
                        </dict>
                    </array>
                    <key>exclusionsMergePolicy</key>
                    <string>merge</string>
                    <key>allowedThreats</key>
                    <array>
                        <string>EICAR-Test-File (not a virus)</string>
                    </array>
                    <key>disallowedThreatActions</key>
                    <array>
                        <string>allow</string>
                        <string>restore</string>
                    </array>
                    <key>threatTypeSettings</key>
                    <array>
                        <dict>
                            <key>key</key>
                            <string>potentially_unwanted_application</string>
                            <key>value</key>
                            <string>block</string>
                        </dict>
                        <dict>
                            <key>key</key>
                            <string>archive_bomb</string>
                            <key>value</key>
                            <string>audit</string>
                        </dict>
                    </array>
                    <key>threatTypeSettingsMergePolicy</key>
                    <string>merge</string>
                </dict>
                <key>cloudService</key>
                <dict>
                    <key>enabled</key>
                    <true/>
                    <key>diagnosticLevel</key>
                    <string>optional</string>
                    <key>automaticSampleSubmission</key>
                    <true/>
                    <key>automaticDefinitionUpdateEnabled</key>
                    <true/>
                    <key>cloudBlockLevel</key>
                    <string>normal</string>
                    <key>definitionUpdateDue</key>
                    <integer>7</integer>
                </dict>
                <key>edr</key>
                <dict>
                    <key>tags</key>
                    <array>
                        <dict>
                            <key>key</key>
                            <string>GROUP</string>
                            <key>value</key>
                            <string>ExampleTag</string>
                        </dict>
                    </array>
                </dict>
                <key>tamperProtection</key>
                <dict>
                    <key>enforcementLevel</key>
                    <string>block</string>
                    <key>exclusions</key>
                    <array>
                    <dict>
                        <key>path</key>
                        <string>/bin/zsh</string>
                        <key>teamId</key>
                        <string/>
                        <key>signingId</key>
                        <string>com.apple.zsh</string>
                        <key>args</key>
                        <array>
                        <string>/usr/local/bin/test.sh</string>
                        </array>
                    </dict>
                    <dict>
                        <key>path</key>
                        <string>/Library/Intune/Microsoft Intune Agent.app/Contents/MacOS/IntuneMdmDaemon</string>
                        <key>teamId</key>
                        <string>UBF8T346G9</string>
                        <key>signingId</key>
                        <string>IntuneMdmDaemon</string>
                    </dict>
                    </array>
                </dict>
                <key>userInterface</key>
                <dict>
                    <key>hideStatusMenuIcon</key>
                    <false/>
                    <key>userInitiatedFeedback</key>
                    <string>enabled</string>
                </dict>
            </dict>
        </array>
    </dict>
</plist>
```

### プロパティ リストの検証

プロパティリストは有効な `.plist` ファイルでなければなりません。 プロファイルをアップロードまたは展開する前に、以下のコマンドを実行して構文を検証してください:

```bash
plutil -lint com.microsoft.wdav.plist
```

プロパティリストが有効な場合、コマンドは終了コード `0` と出力を以下のようなもので返します。

```console
com.microsoft.wdav.plist: OK
```

プロパティリストが有効でない場合、コマンドは終了コード `1` 返し、問題を説明するエラーを表示します。

### 構成プロファイルの展開

構成プロファイルを作成・検証した後、管理ツールを使ってデプロイしてください。 `com.microsoft.wdav`をプリファレンスドメインまたはカスタム設定プロファイル名として使ってください。 Defender for Endpointは、他の値を使うとその設定を認識しません。

#### Jamf Proの展開

>
> Jamf Proは別のサードパーティ製品で、Defender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていません。 Jamf Proを使用するには、組織内で別のJamf Proサブスクリプションが必要です。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。 もし御社でJamf Proを使用していない場合は、この記事の別の設定方法を使ってください。

現在のJamf Proスキーマまたはレガシープロパティリスト方式を使って設定を展開するには、[Jamf Proの「Configure Defender settings](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies#configure-defender-settings-using-the-jamf-pro-gui)」をご覧ください。 Jamfに関する詳細は、「 [アプリケーションを使ったカスタムコンピュータ構成プロファイルのデプロイ」および「カスタム設定ペイロード](https://learn.jamf.com/r/technical-articles/Deploying_Custom_Computer_Configuration_Profiles_Using_the_Application_and_Custom_Settings_Payload)」をご覧ください。

#### Intune のデプロイ

>
> Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Intuneでカスタム設定プロファイルを作成・展開するには、「[Microsoft Intuneのポリシー設定](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune#9b-set-policies-using-microsoft-intune)」をご覧ください。

#### その他のMDMソリューション

別の MDM ソリューションを使用して構成プロファイルを配布するには、「[Defender for Endpoint の設定を展開する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm#deploy-defender-for-endpoint-settings)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-privacy"} -->
## macOS 用 Microsoft Defender for Endpoint のプライバシー - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-privacy
- Service: defender-endpoint / macos
- Article date: 2025-04-16
- Summary: プライバシーコントロール、macOS 上のMicrosoft Defender for Endpointで収集された診断データに関するプライバシーと情報に影響を与えるポリシー設定を構成する方法。

Microsoft は、macOS でMicrosoft Defender for Endpointを使用しているときにデータを収集および使用する方法について選択するために必要な情報とコントロールを提供することに取り組んでいます。

この記事では、製品内で使用できるプライバシーコントロール、ポリシー設定を使用してこれらのコントロールを管理する方法、および収集されるデータ イベントの詳細について説明します。

### macOS でのMicrosoft Defender for Endpointのプライバシー制御の概要

このセクションでは、macOS でMicrosoft Defender for Endpointによって収集されるさまざまな種類のデータのプライバシー制御について説明します。

#### 診断ログ

診断データは、Microsoft Defender for Endpoint安全で最新の状態を維持し、問題を検出、診断、修正し、製品を改善するために使用されます。

診断データには、必須のものとオプションのものがあります。 組織のポリシー設定などのプライバシー制御を使用して、必要な診断データまたはオプションの診断データを送信するかどうかを選択できます。

Microsoft Defender for Endpoint クライアント ソフトウェアの診断データには、次の 2 つのレベルから選択できます。

- **必須**: Microsoft Defender for Endpointをセキュリティで保護し、最新の状態に保ち、インストールされているデバイスで期待どおりに実行するために必要な最小限のデータ。
- **省略可能**: Microsoft が製品の改善に役立ち、問題の検出、診断、修復に役立つ強化された情報を提供する追加データ。

既定では、必要な診断データのみが Microsoft に送信されます。

#### クラウドで提供される保護データ

クラウド提供の保護は、クラウド内の最新の保護データにアクセスして、保護を強化し、より迅速に提供するために使用されます。

クラウド配信の保護サービスを有効にすることはオプションですが、エンドポイントやネットワーク全体でマルウェアに対する重要な保護を提供するため、強くお勧めします。

#### サンプル データ

サンプル データは、分析できるように Microsoft の不審なサンプルを送信することで、製品の保護機能を向上させるために使用されます。 自動サンプル送信の有効化は省略可能です。

この機能が有効になっていて、収集されたサンプルに個人情報が含まれている可能性がある場合、ユーザーは同意を求められます。

### ポリシーの設定でプライバシー コントロールを管理します

IT 管理者の場合は、これらのコントロールをエンタープライズ レベルで構成できます。

前のセクションで説明したさまざまな種類のデータのプライバシー制御については、「[macOS でMicrosoft Defender for Endpointの基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)」で詳しく説明します。

新しいポリシー設定と同様に、制限された制御された環境で慎重にテストし、構成した設定が目的の効果を得られるようにしてから、organizationでポリシー設定をより広く実装する必要があります。

### 診断データ イベント

このセクションでは、必要な診断データと見なされる内容と、オプションの診断データと見なされる内容と、収集されるイベントとフィールドの説明について説明します。

#### すべてのイベントに共通するデータ フィールド

カテゴリやデータ サブタイプに関係なく、すべてのイベントに共通するイベントに関する情報があります。

次のフィールドは、すべてのイベントに共通と見なされます。

| フィールド | 説明 |
| --- | --- |
| プラットフォーム | アプリが実行されているプラットフォームの広範な分類。 問題が発生している可能性のあるプラットフォームを Microsoft が特定して、問題を正しく優先順位付けできるようにします。 |
| machine\_guid | デバイスに関連付けられている一意の識別子。 Microsoft は、問題が一連のインストールに影響を与えているかどうか、および影響を受けるユーザーの数を特定できます。 |
| sense\_guid | デバイスに関連付けられている一意の識別子。 Microsoft は、問題が一連のインストールに影響を与えているかどうか、および影響を受けるユーザーの数を特定できます。 |
| org\_id | デバイスが属するエンタープライズに関連付けられている一意の識別子。 Microsoft は、問題が一連の企業に影響を与えているかどうか、および影響を受ける企業の数を特定できます。 |
| ホスト名 | ローカル デバイス名 (DNS サフィックスなし)。 Microsoft は、問題が一連のインストールに影響を与えているかどうか、および影響を受けるユーザーの数を特定できます。 |
| product\_guid | 製品の一意識別子。 Microsoft が製品のさまざまなフレーバーに影響を与える問題を区別できるようにします。 |
| app\_version | macOS アプリケーションのMicrosoft Defender for Endpointのバージョン。 Microsoft は、問題が表示されている製品のバージョンを特定して、正しく優先順位を付けることができます。 |
| sig\_version | セキュリティ インテリジェンス データベースのバージョン。 Microsoft が問題を示しているセキュリティ インテリジェンスのバージョンを特定して、正しく優先順位を付けることができます。 |
| supported\_compressions | アプリケーションでサポートされている圧縮アルゴリズムの一覧 (例: `['gzip']`)。 アプリケーションと通信するときに使用できる圧縮の種類を Microsoft が理解できるようにします。 |
| release\_ring | デバイスが関連付けられているリング (Insider Fast、Insider Slow、Production など)。 問題が発生している可能性のあるリリース リングを Microsoft が特定して、問題を正しく優先できるようにします。 |

#### 必須診断データ

**必要な診断データ**は、Microsoft Defender for Endpointをセキュリティで保護し、最新の状態に保ち、インストールされているデバイスで期待どおりに実行するために必要な最小限のデータです。

必要な診断データは、デバイスまたはソフトウェアの構成に関連する可能性があるMicrosoft Defender for Endpointに関する問題を特定するのに役立ちます。 たとえば、特定のオペレーティング システムのバージョンでMicrosoft Defender for Endpoint機能がクラッシュする頻度が高いかどうか、新しく導入された機能、または特定のMicrosoft Defender for Endpoint機能が無効になっているかどうかを判断するのに役立ちます。 必要な診断データは、Microsoft がこれらの問題をより迅速に検出、診断、修正し、ユーザーまたは組織への影響を軽減するのに役立ちます。

##### ソフトウェアのセットアップと在庫データ イベント

**インストール/アンインストールMicrosoft Defender for Endpoint**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| correlation\_id | インストールに関連付けられている一意の識別子。 |
| バージョン | パッケージのバージョン。 |
| severity | メッセージの重大度 (Informational など)。 |
| コード | 操作を記述するコード。 |
| SMS 送信 | 製品のインストールに関連する追加情報。 |

**Microsoft Defender for Endpoint構成**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| antivirus\_engine.enable\_real\_time\_protection | デバイスでリアルタイム保護が有効かどうか。 |
| antivirus\_engine.passive\_mode | デバイスでパッシブ モードが有効かどうか。 |
| cloud\_service.enabled | クラウド配信保護がデバイスで有効かどうか。 |
| cloud\_service.timeout | アプリケーションがMicrosoft Defender for Endpoint クラウドと通信するときにタイムアウトします。 |
| cloud\_service.heartbeat\_interval | 製品によってクラウドに送信される連続するハートビート間の間隔。 |
| cloud\_service.service\_uri | クラウドとの通信に使用される URI。 |
| cloud\_service.diagnostic\_level | デバイスの診断レベル (必須、省略可能)。 |
| cloud\_service.automatic\_sample\_submission | サンプルの自動送信が有効になっているかどうか。 |
| cloud\_service.automatic\_definition\_update\_enabled | 定義の自動更新が有効になっているかどうか。 |
| edr.early\_preview | デバイスで EDR 早期プレビュー機能を実行するかどうか。 |
| edr.group\_id | 検出と応答コンポーネントによって使用されるグループ識別子。 |
| edr.tags | ユーザー定義タグ。 |
| 機能。[省略可能な機能名] | プレビュー機能の一覧と、有効かどうか。 |

##### 製品とサービスの利用状況データ イベント

**セキュリティ インテリジェンスの更新レポート**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| from\_version | 元のセキュリティ インテリジェンス バージョン。 |
| to\_version | 新しいセキュリティ インテリジェンス バージョン。 |
| 状態 | 成功または失敗を示す更新プログラムの状態。 |
| using\_proxy | 更新がプロキシ経由で行われたかどうか。 |
| エラー | 更新に失敗した場合のエラー コード。 |
| 理由 | 更新されたファイルの場合は、エラー メッセージ。 |

##### 必要な診断データの製品とサービスのパフォーマンス データ イベント

**予期しないアプリケーションの終了 (クラッシュ)**:

アプリケーションが予期せず終了したときに、システム情報とアプリケーションの状態を収集します。

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| v1\_crash\_count | クライアント コンピューターで V1 エンジン プロセスが 1 時間ごとにクラッシュした回数 |
| v2\_crash\_count | クライアント マシンで V2 エンジン プロセスが 1 時間ごとにクラッシュした回数 |
| EDR\_crash\_count | クライアント コンピューターで EDR プロセスが 1 時間ごとにクラッシュした回数 |

**カーネル拡張機能の統計**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| バージョン | macOS 上のMicrosoft Defender for Endpointのバージョン。 |
| instance\_id | カーネル拡張機能の起動時に生成される一意の識別子。 |
| trace\_level | カーネル拡張機能のトレース レベル。 |
| サブシステム | リアルタイム保護に使用される基になるサブシステム。 |
| ipc.connects | カーネル拡張機能によって受信された接続要求の数。 |
| ipc.rejects | カーネル拡張機能によって拒否された接続要求の数。 |
| ipc.connected | カーネル拡張機能へのアクティブな接続があるかどうか。 |

##### サポート データ

**診断ログ**:

診断ログは、フィードバック送信機能の一部としてユーザーの同意を得た場合にのみ収集されます。 次のファイルは、サポート ログの一部として収集されます。

- */Library/Logs/Microsoft/mdatp/* のすべてのファイル
- /*Library/Application Support/Microsoft/Defender/* の下にある、macOS 上のMicrosoft Defender for Endpointによって作成および使用されるファイルのサブセット
- macOS 上のMicrosoft Defender for Endpointで使用される */Library/Managed Preferences* の下のファイルのサブセット
- /Library/Logs/Microsoft/autoupdate.log
- $HOME/Library/Preferences/com.microsoft.autoupdate2.plist

#### オプションの診断データ

**オプションの診断データ** は、Microsoft が製品を改善するのに役立つ追加データであり、問題の検出、診断、修正に役立つ強化された情報を提供します。

オプションの診断データを送信するよう選択した場合は、必須の診断データも含まれています。

オプションの診断データの例としては、Microsoft が製品構成に関して収集したデータ (デバイスに設定されている除外の数など) や製品のパフォーマンス (製品のコンポーネントのパフォーマンスに関する集計メジャー) などがあります。

##### オプションの診断データのソフトウェアセットアップとインベントリ データ イベント

**Microsoft Defender for Endpoint構成**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| connection\_retry\_timeout | クラウドとの通信時の接続再試行タイムアウト。 |
| file\_hash\_cache\_maximum | 製品キャッシュのサイズ。 |
| crash\_upload\_daily\_limit | 毎日アップロードされるクラッシュ ログの制限。 |
| antivirus\_engine.exclusions[].is\_directory | スキャンからの除外がディレクトリであるかどうか。 |
| antivirus\_engine.exclusions[].path | スキャンから除外されたパス。 |
| antivirus\_engine.exclusions[].extension | スキャンから除外された拡張機能。 |
| antivirus\_engine.exclusions[].name | スキャンから除外されたファイルの名前。 |
| antivirus\_engine.scan\_cache\_maximum | 製品キャッシュのサイズ。 |
| antivirus\_engine.maximum\_scan\_threads | スキャンに使用されるスレッドの最大数。 |
| antivirus\_engine.threat\_restoration\_exclusion\_time | 検疫から復元されたファイルを再度検出する前にタイムアウトします。 |
| antivirus\_engine.threat\_type\_settings | 製品によって異なる脅威の種類がどのように処理されるかの構成。 |
| filesystem\_scanner.full\_scan\_directory | フル スキャン ディレクトリ。 |
| filesystem\_scanner.quick\_scan\_directories | クイック スキャンで使用されるディレクトリの一覧。 |
| edr.latency\_mode | 検出と応答コンポーネントで使用される待機時間モード。 |
| edr.proxy\_address | 検出と応答コンポーネントによって使用されるプロキシ アドレス。 |

**Microsoft Auto-Update の構成**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| how\_to\_check | 製品更新プログラムのチェック方法を決定します (自動や手動など)。 |
| channel\_name | デバイスに関連付けられているチャネルを更新します。 |
| manifest\_server | 更新プログラムのダウンロードに使用されるサーバー。 |
| update\_cache | 更新プログラムの格納に使用されるキャッシュの場所。 |

#### 製品とサービスの使用

##### 診断ログのアップロード開始レポート

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| sha256 | サポート ログの SHA256 識別子。 |
| size | サポート ログのサイズ。 |
| original\_path | サポート ログへのパス (常に */Library/Application Support/Microsoft/Defender/wdavdiag/*) の下にあります。 |
| format | サポート ログの形式。 |
| メタデータ | サポート ログの内容に関する情報。 |

##### 診断ログのアップロード完了レポート

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| request\_id | サポート ログアップロード要求の関連付け ID。 |
| sha256 | サポート ログの SHA256 識別子。 |
| blob\_sas\_uri | アプリケーションがサポート ログをアップロードするために使用する URI。 |

##### 製品とサービスの使用状況に関する製品とサービスのパフォーマンス データ イベント

**予期しないアプリケーションの終了 (クラッシュ)**:

原因不明のアプリケーションの終了とその発生時のアプリケーションの状態。

**カーネル拡張機能の統計**:

収集されるフィールドは、次のとおりです。

| フィールド | 説明 |
| --- | --- |
| pkt\_ack\_timeout | 次のプロパティは、カーネル拡張機能の起動後に発生したイベントの数を表す、集計された数値です。 |
| pkt\_ack\_conn\_timeout |  |
| ipc.ack\_pkts |  |
| ipc.nack\_pkts |  |
| ipc.send.ack\_no\_conn |  |
| ipc.send.nack\_no\_conn |  |
| ipc.send.ack\_no\_qsq |  |
| ipc.send.nack\_no\_qsq |  |
| ipc.ack.no\_space |  |
| ipc.ack.timeout |  |
| ipc.ack.ackd\_fast |  |
| ipc.ack.ackd |  |
| ipc.recv.bad\_pkt\_len |  |
| ipc.recv.bad\_reply\_len |  |
| ipc.recv.no\_waiter |  |
| ipc.recv.copy\_failed |  |
| ipc.kauth.vnode.mask |  |
| ipc.kauth.vnode.read |  |
| ipc.kauth.vnode.write |  |
| ipc.kauth.vnode.exec |  |
| ipc.kauth.vnode.del |  |
| ipc.kauth.vnode.read\_attr |  |
| ipc.kauth.vnode.write\_attr |  |
| ipc.kauth.vnode.read\_ex\_attr |  |
| ipc.kauth.vnode.write\_ex\_attr |  |
| ipc.kauth.vnode.read\_sec |  |
| ipc.kauth.vnode.write\_sec |  |
| ipc.kauth.vnode.take\_own |  |
| ipc.kauth.vnode.link |  |
| ipc.kauth.vnode.create |  |
| ipc.kauth.vnode.move |  |
| ipc.kauth.vnode.mount |  |
| ipc.kauth.vnode.denied |  |
| ipc.kauth.vnode.ackd\_before\_deadline |  |
| ipc.kauth.vnode.missed\_deadline |  |
| ipc.kauth.file\_op.mask |  |
| ipc.kauth\_file\_op.open |  |
| ipc.kauth.file\_op.close |  |
| ipc.kauth.file\_op.close\_modified |  |
| ipc.kauth.file\_op.move |  |
| ipc.kauth.file\_op.link |  |
| ipc.kauth.file\_op.exec |  |
| ipc.kauth.file\_op.remove |  |
| ipc.kauth.file\_op.unmount |  |
| ipc.kauth.file\_op.fork |  |
| ipc.kauth.file\_op.create |  |

### リソース

- [Microsoft におけるプライバシー](https://privacy.microsoft.com/)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-pua"} -->
## macOS 上のMicrosoft Defender for Endpointを使用して望ましくない可能性のあるアプリケーションを検出してブロックする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-pua
- Service: defender-endpoint / macos
- Article date: 2025-04-16
- Summary: macOS 上のMicrosoft Defender for Endpointを使用して、望ましくない可能性のあるアプリケーション (PUA) を検出してブロックします。

macOS 上のMicrosoft Defender for Endpointの望ましくない可能性のあるアプリケーション (PUA) 保護機能は、ネットワーク内のエンドポイント上の PUA ファイルを検出してブロックできます。

これらのアプリケーションは、ウイルス、マルウェア、またはその他の種類の脅威とは見なされませんが、パフォーマンスや使用に悪影響を与えるエンドポイントに対してアクションを実行する可能性があります。 PUA は、評判が低いと見なされるアプリケーションを参照することもできます。

これらのアプリケーションは、ネットワークがマルウェアに感染するリスクを高め、マルウェア感染の識別が困難になり、アプリケーションをクリーンアップする IT リソースを無駄にすることができます。

### メカニズム

macOS 上のMicrosoft Defender for Endpointは、PUA ファイルを検出して報告できます。 ブロッキング モードで構成すると、PUA ファイルは検疫に移動されます。

エンドポイントで PUA が検出されると、macOS のMicrosoft Defender for Endpointは、通知が無効になっていない限り、ユーザーに通知を表示します。 脅威名には、"Application" という単語が含まれています。

### PUA 保護を構成する

macOS 上のMicrosoft Defender for Endpointの PUA 保護は、次のいずれかの方法で構成できます。

- **オフ**: PUA 保護が無効になっています。
- **監査**: PUA ファイルは製品ログで報告されますが、Microsoft Defenderポータルでは報告されません。 ユーザーに通知は表示されません。また、製品によってアクションは実行されません。
- **ブロック**: PUA ファイルは、製品ログとポータルMicrosoft Defenderで報告されます。 ユーザーに通知が表示され、製品によってアクションが実行されます。

警告

既定では、PUA 保護は **監査** モードで構成されます。

PUA ファイルの処理方法は、コマンド ラインまたは管理コンソールから構成できます。

#### コマンド ライン ツールを使用して PUA 保護を構成する

ターミナルで、次のコマンドを実行して PUA 保護を構成します。

```bash
mdatp threat policy set --type potentially_unwanted_application --action [off|audit|block]
```

#### PUA 保護を構成するには、管理コンソールを使用します。

企業では、他の製品設定の構成方法と同様に、JAMF や Intune などの管理コンソールから PUA 保護を構成できます。 詳細については、「[macOS でMicrosoft Defender for Endpointの基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences#threat-type-settings)」の「[脅威の種類の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)」セクションを参照してください。

#### PUA 保護をテストする

不要 [と思われるアプリケーション (PUA) のデモに進むことで、PUA 保護を](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-demonstration-potentially-unwanted-applications)テストできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-resources"} -->
## macOS 用 Microsoft Defender for Endpoint のリソース - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-resources
- Service: defender-endpoint / macos
- Article date: 2026-09-18
- Summary: macOSでMicrosoft Defender for Endpointコマンドの使い方、診断データの収集、隔離管理、自動補完の有効化、アプリのアンインストール方法を学びましょう。

`mdatp`コマンドラインツールを使って、Microsoft Defender for Endpointの設定、スキャンの実行、検出された脅威の管理、macOSデバイスでの製品健康状態の確認を行います。 診断情報の収集、コマンドの自動補完の有効化、隔離されたファイルの管理、Defender for Endpointのアンインストールも可能です。

製品要件および展開方法については、「[macOS上のMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)および[macOSの『Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)』のPrerequisitesを参照してください。

### 診断情報の収集

問題を再現できる場合は、ログ レベルを上げ、しばらくシステムを実行してから、ログ レベルを既定に復元します。

1. ログレベルを `debug`に設定します:

    ```bash
    mdatp log level set --level debug
    ```

    ```Output
    Log level configured successfully
    ```
2. 問題を再現します。
3. Defender for Endpoint の診断ログを含む`.zip`アーカイブを作成します。 コマンドは成功後にアーカイブパスを表示します:

    ヒント

    既定では、診断ログは `/Library/Application Support/Microsoft/Defender/wdavdiag/`に保存されます。 別のディレクトリを使う場合は、コマンドに `--path [directory]` を追加し、 `[directory]` を宛先に置き換えてください。

    ```bash
    sudo mdatp diagnostic create
    ```

    ```console
    Diagnostic file created: "/Library/Application Support/Microsoft/Defender/wdavdiag/932e68a8-8f2e-4ad0-a7f2-65eb97c0de01.zip"
    ```
4. ログレベルをデフォルトの値に戻す `info`:

    ```bash
    mdatp log level set --level info
    ```

    ```console
    Log level configured successfully
    ```

### インストールログの確認

インストールが失敗した場合、設置者は一般的な故障のみを報告することがあります。 詳細な情報は `/Library/Logs/Microsoft/mdatp/install.log`でご覧いただけます。 Microsoftのサポートケースを開く際には、このファイルを含めてください。

さらなるトラブルシューティングのガイダンスについては、「[macOS上のMicrosoft Defender for Endpointのインストール問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-install)」をご覧ください。

### コマンド ラインから構成する

#### 出力フォーマットの設定

コマンドラインツールはテーブル出力とJSON出力をサポートしています。 以下のいずれかのグローバルオプションをコマンドで使用してください:

- `--output json`
- `--output table`

#### サポートされているコマンド

以下の表は、一般的なシナリオに対するコマンドを示しています。 インストール済みの製品バージョンでサポートされているコマンドの完全なリストを見るには、ターミナルで `mdatp help` を実行してください。

| グループ | シナリオ | コマンド |
| --- | --- | --- |
| 構成 | パッシブモードのオンまたはオフを切り替えてください | `mdatp config passive-mode --value [enabled/disabled]` |
| 構成 | リアルタイム保護のオン・オフを切り替えてください | `mdatp config real-time-protection --value [enabled/disabled]` |
| 構成 | 行動モニタリングのオン・オフを切り替えてください | `mdatp config behavior-monitoring --value [enabled/disabled]` |
| 構成 | クラウドプロテクションのオン・オフを切り替えてください | `mdatp config cloud --value [enabled/disabled]` |
| 構成 | クラウド診断のオン・オフを切り替えてください | `mdatp config cloud-diagnostic --value [enabled/disabled]` |
| 構成 | 自動サンプル提出のオン・オフを切り替えてください | `mdatp config cloud-automatic-sample-submission --value [enabled/disabled]` |
| 構成 | 不要なアプリケーション保護をブロック、監査、またはオフにする | `mdatp threat policy set --type potentially_unwanted_application --action [block\|audit\|off]` |
| 構成 | プロセスに対してウイルス対策の除外を追加または削除する | `mdatp exclusion process [add\|remove] --path [path-to-process]`<br>`mdatp exclusion process [add\|remove] --name [process-name]` |
| 構成 | ファイルのアンチウイルス除外を追加または削除する | `mdatp exclusion file [add/remove] --path [path-to-file]` |
| 構成 | ディレクトリのアンチウイルス除外を追加または削除する | `mdatp exclusion folder [add/remove] --path [path-to-directory]` |
| 構成 | ファイル拡張子に対してアンチウイルス除外を追加または削除する | `mdatp exclusion extension [add/remove] --name [extension]` |
| 構成 | すべてのウイルス対策の除外を一覧表示する | `mdatp exclusion list` |
| 構成 | オンデマンド スキャンの並列処理の程度を構成する | `mdatp config maximum-on-demand-scan-threads --value [numerical-value-between-1-and-64]` |
| 構成 | セキュリティ情報の更新後にスキャンをオンまたはオフに切り替える | `mdatp config scan-after-definition-update --value [enabled/disabled]` |
| 構成 | オンデマンドスキャンのためにアーカイブスキャンをオンまたはオフにしてください | `mdatp config scan-archives --value [enabled/disabled]` |
| 構成 | ファイルのハッシュ計算をオンまたはオフに切り替える | `mdatp config enable-file-hash-computation --value [enabled/disabled]` |
| 保護 | パスをスキャンする | `mdatp scan custom --path [path] [--ignore-exclusions]` |
| 保護 | クイック スキャンを実行する | `mdatp scan quick` |
| 保護 | フル スキャンを実行する | `mdatp scan full` |
| 保護 | 進行中のオンデマンド スキャンを取り消す | `mdatp scan cancel` |
| 保護 | セキュリティ インテリジェンスの更新プログラムを要求する | `mdatp definitions update` |
| 構成 | 許可リストに脅威名を追加する | `mdatp threat allowed add --name [threat-name]` |
| 構成 | 許可されたリストから脅威名を削除する | `mdatp threat allowed remove --name [threat-name]` |
| 構成 | 許可されているすべての脅威名を一覧表示する | `mdatp threat allowed list` |
| 保護の履歴 | 完全な保護履歴を印刷する | `mdatp threat list` |
| 保護の履歴 | 脅威の詳細を取得する | `mdatp threat get --id [threat-id]` |
| 検疫管理 | 検疫されたすべてのファイルを一覧表示する | `mdatp threat quarantine list` |
| 検疫管理 | 検疫からすべてのファイルを削除する | `mdatp threat quarantine remove-all` |
| 検疫管理 | 脅威として検出されたファイルを検疫に追加する | `mdatp threat quarantine add --id [threat-id]` |
| 検疫管理 | 脅威として検出されたファイルを検疫から削除する | `mdatp threat quarantine remove --id [threat-id]` |
| 検疫管理 | 隔離からファイルを復元してください。 `101.23092.0012`年以前のエンドポイントバージョンでDefenderに提供されています。 | `mdatp threat quarantine restore --id [threat-id] --path [destination-folder]` |
| 検疫管理 | 脅威IDを使って隔離からファイルを復元します。 Defender for Endpoint バージョン `101.23092.0012` 以降で使用できます。 | `mdatp threat quarantine restore threat-id --id [threat-id] --destination-path [destination-folder]` |
| 検疫管理 | 元のパスを使って隔離からファイルを復元します。 Defender for Endpoint バージョン `101.23092.0012` 以降で使用できます。 | `mdatp threat quarantine restore threat-path --path [threat-original-path] --destination-path [destination-folder]` |
| ネットワーク保護構成 | ネットワーク保護の強制レベルを設定する | `mdatp config network-protection enforcement-level --value [block\|audit\|disabled]` |
| ネットワーク保護管理 | ネットワーク保護が正常に開始されたか確認してください | `mdatp health --field network_protection_status` |
| デバイス制御の管理 | デバイス制御が有効かどうか、およびデフォルトの強制レベルを確認してください | `mdatp device-control policy preferences list` |
| デバイス制御の管理 | アクティブデバイス制御ルールの表示 | `mdatp device-control policy rules list` |
| デバイス制御の管理 | デバイス制御ポリシーで参照されるグループを見る | `mdatp device-control policy groups list` |
| 構成 | データ損失防止のオンまたはオフを切り替えてください | `mdatp config data_loss_prevention --value [enabled/disabled]` |
| 診断 | ログ レベルを変更する | `mdatp log level set --level [error\|warning\|info\|debug]` |
| 診断 | 診断ログを生成する | `mdatp diagnostic create --path [directory]` |
| 健全性 | 製品の正常性を確認する | `mdatp health` |
| 健全性 | `healthy`、`licensed`、または`engine_version`などの特定の製品属性を確認します | `mdatp health --field [attribute]` |
| EDR | デバイスタグを設定してください。 `GROUP` のみがサポートされています。 | `mdatp edr tag set --name GROUP --value [name]` |
| EDR | デバイスからグループタグを削除してください | `mdatp edr tag remove --tag-name [name]` |
| EDR | グループIDを追加してください | `mdatp edr group-ids --group-id [group]` |

#### コマンドラインの自動補完を有効にする

Bashでオートコンプリートを有効にするには、Defender for Endpointの完了スクリプトをBashプロフィールに追加し、ターミナルセッションを再起動してください:

```bash
echo "source /Applications/Microsoft\ Defender.app/Contents/Resources/Tools/mdatp_completion.bash" >> ~/.bash_profile
```

Zシェル(zsh)でオートコンプリートを有効にするには、以下の手順に従ってください:

1. デバイスでオートコンプリートが有効になっているかどうかを確認します。

    ```zsh
    cat ~/.zshrc | grep autoload
    ```
2. コマンドで出力が出ない場合は、zshプロファイルでオートコンプリートを有効にしてください:

    ```zsh
    echo "autoload -Uz compinit && compinit" >> ~/.zshrc
    ```
3. 完了ディレクトリを作成し、Defender for Endpointの完了スクリプトをリンクします:

    ```zsh
    sudo mkdir -p /usr/local/share/zsh/site-functions
    
    sudo ln -svf "/Applications/Microsoft Defender.app/Contents/Resources/Tools/mdatp_completion.zsh" /usr/local/share/zsh/site-functions/_mdatp
    ```

### クライアント隔離ディレクトリの管理

Defender for Endpointは隔離されたファイルを`/Library/Application Support/Microsoft/Defender/quarantine/`に保存します。 ファイル名は脅威追跡IDを使用します。 現在の追跡IDを見るには `mdatp threat list`を実行してください。 ファイルを直接編集するのではなく、隔離されたファイルを管理するには `mdatp threat quarantine` コマンドを使うと良いでしょう。

### Defender for Endpointをアンインストールしてください

Defender for Endpointをアンインストールする前に、まずデバイスをオフボードし、管理ポリシーを削除または更新してください。 オプションのデバイスリタイアメントタグ、改ざん防止要件、オフボーディングパッケージ、システム拡張ポリシーのクリーンアップについては、 [Offboard Macデバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/offboard-machines#offboard-macos-devices)を参照してください。

アプリはインタラクティブにアンインストールすることも、コマンドラインからも可能です。 Jamf Proでデバイスを管理している場合は、アプリケーションを削除する前にオフボーディングプロファイルを展開してください。 現在、Microsoft Intuneでは中央管理アンインストール機能が利用できません。

#### インタラクティブなアンインストール

Finderで**アプリケーション**を開き、Controlで**Microsoft Defenderをクリックし**、「**Move to Trash**」を選択します。

#### コマンドラインからアンインストールする

ターミナルで `sudo '/Library/Application Support/Microsoft/Defender/uninstall/uninstall'` を実行してください。

#### アンインストールする前に、Jamf Proでオフボードします

>
> Jamf Proは別のサードパーティ製品で、Defender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていません。 Jamf Proを使用するには、組織内で別のJamf Proサブスクリプションが必要です。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。 もし御社でJamf Proを使用していない場合は、この記事の別の設定方法を使ってください。

アプリケーションを削除する前にJamf Pro経由でデバイスをオフボードするには、Jamfの指示に従って [設定プロファイルをアップロード](https://learn.jamf.com/r/jamf-pro-documentation-current/Uploading_a_Configuration_Profile_macOS)してください。 エンドポイントのオフボーディングプロファイルのDefenderを変更せずにアップロードし、**プリファレンスドメイン**を`com.microsoft.wdav.atp.offboarding`に設定してください。

注:

Defender for Endpointのアンインストールに問題があり、報告に*Microsoft Defender Endpoint Security Extension*の項目が含まれている場合は、以下の手順に従ってください。

1. Microsoft Defender アプリを再インストールします。
2. **Microsoft Defender.app** **をごみ箱**にドラッグします。
3. ターミナルで次のコマンドを実行します。

    ```bash
    sudo '/Library/Application Support/Microsoft/Defender/uninstall/install_helper' execute --path '/Library/Application Support/Microsoft/Defender/uninstall/uninstall' --args --post-uninstall-hook
    ```
4. デバイスを再起動します。

### Microsoft Defender ポータルを使用する

[Microsoft Defenderポータル](https://security.microsoft.com)を使って検出を確認し、デバイスに対して対応措置を取ることができます。 詳細については、次のリソースを参照してください。

- [エンドポイントでの検出と対応の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response)
- [Tech Community ブログ: macOS の EDR 機能が到着しました](https://techcommunity.microsoft.com/blog/microsoftdefenderatpblog/edr-capabilities-for-macos-have-now-arrived/1047801)
- [Microsoft Defender ポータルの概要](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender-portal)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-schedule-scan"} -->
## macOS でMicrosoft Defender for Endpointを使用してスキャンをスケジュールする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-schedule-scan
- Service: defender-endpoint / macos
- Article date: 2026-09-18
- Summary: プロファイルやコマンドラインを使って、macOS上で毎時、日次、週ごとのMicrosoft Defender for Endpointアンチウイルススキャンをスケジュールする方法を学びましょう。

スケジュールされたウイルス対策スキャンは、ユーザーがスキャンを開始するのを頼らずにmacOSデバイスが定期的にスキャンされることを保証します。 セキュリティ管理者は、1時間ごとまたは1日のクイックスキャン、週ごとのクイックスキャンやフルスキャンを設定でき、同じデバイス上で複数のスケジュールを利用できます。 このガイダンスを用いて、モバイルデバイス管理(MDM)プロファイルを通じてスキャンスケジュールを展開するか、 `mdatp` コマンドラインツールでローカル設定してください。

### 前提条件

- [macOS上のDefender for Endpointの共通の前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)を確認してください。
- エンドポイントプラットフォームのアップデートバージョン`101.23122.0005`以降のDefenderをインストールしてください。

### スケジュールされたスキャンの選択肢を理解する

オンデマンドでスキャンを開始することに加え、スキャンは定期的な間隔や特定の時間に実施されるようにスケジュールしてください。 例えば、各勤務日の初めにクイックスキャンを、週に一度フルスキャンをスケジュールします。

Defender for Endpointは、時間単位、日単位、週単位のスケジュールをサポートしています。 時間単位および日単位のスケジュールは素早くスキャンします。 週ごとのスケジュールはクイックスキャンからフルスキャンまで行えます。 3つのスケジュールタイプを同時に設定できます。 毎日および毎週のスキャンの例と、毎時、毎日、毎週のスキャンの例を参照してください。

### 構成プロファイルを用いたスケジュールスキャン

Defender for Endpointの設定プロファイル内の `features` 辞書と`scheduledScan`辞書を使って、スケジュールスキャンを作成します。

Microsoft IntuneおよびJamf Proの例はAppleプロパティリストのXMLを使用しています。 Intuneのプロファイルは `.xml` 拡張機能で保存し、Jamf Proのプロパティリストは `.plist` 拡張機能で保存してください。 XML形式の詳細については、 [Apple Information Property Listのファイル参照](https://developer.apple.com/library/archive/documentation/General/Reference/InfoPlistKeyReference/Articles/AboutInformationPropertyListFiles.html)を参照してください。

スキャンスケジュールを定義するには以下の設定を使用します:

ヒント

スケジュールは、デバイスのローカル タイム ゾーンに基づいています。

| Setting | Description | Values | デフォルト |
| --- | --- | --- | --- |
| `features.scheduledScan` | スケジュールされたスキャン機能のオン・オフを切り替えます。 | `enabled`、`disabled` | `disabled` 日次または週次構成が存在しない場合 |
| `dailyConfiguration.interval` | 指定された時間ごとに間隔ベースのクイックスキャンを実行します。 | `0`～`24`。 `0` 間隔ベースのスキャンを無効にします。 | `0` |
| `dailyConfiguration.timeOfDay` | 深夜0時過ぎの指定分で毎日クイックスキャンを行います。 | `0` から `1440` まで | `0` |
| `weeklyConfiguration.dayOfWeek` | 週次スキャンの実施時期を指定します。 | `0`:絶対に`1`:日曜日`2`:月曜日`3`:火曜日`4`:水曜日`5`:木曜日`6`:金曜日`7`:土曜日`8`毎日 | `0` |
| `weeklyConfiguration.timeOfDay` | 深夜0時以降指定された分数で週に一度スキャンを行います。 | `0` から `1440` まで | プロファイルスキーマ: `0``mdatp` コマンドラインインターフェース: `120` |
| `weeklyConfiguration.scanType` | 週次スキャンの種類を指定します。 | `quick`、`full` | `quick` |
| `ignoreExclusions` | スケジュールスキャンが設定済み除外事項を無視するかどうかを指定します。 | `true`、`false` | `false` |
| `lowPriorityScheduledScan` | CPU優先度を下げたスケジュールスキャンを実行します。 スキャン完了までに時間がかかるかもしれません。 | `true`、`false` | `false` |
| `checkForDefinitionsUpdate` | スケジュールされたスキャンを開始する前にセキュリティ情報の更新をチェックします。 | `true`、`false` | `false` |
| `randomizeScanStartTime` | 指定時間まで、日次および週次スキャン開始時間をランダム化します。 | `0` から `23` まで | `0` |
| `runScanWhenIdle` | デバイスがアイドル状態になるまで、週に一度のフルスキャンを遅らせます。 | `true`、`false` | `false` |

日々の `interval` と `timeOfDay` の設定により、独立したクイックスキャンスケジュールが作成されます。 両方の設定を設定すると、1日に複数回のクイックスキャンが実行されることがあります。

#### 例1:毎日のクイックスキャンと週ごとのフルスキャンをスケジュールします

以下のプロフィールは、毎日のクイックスキャンと水曜日の週ごとのフルスキャンを示しています。 両方のプロファイルは除外を無視し、低優先度のスケジューリングを使用しています。

スケジュールされたスキャン設定テーブルを使って、例の時刻を組織で求められる値に置き換えてください。

テキストエディタを開き、 Intune プロファイルまたは Jamf Proのプロパティリスト をガイドとして使ってください。

##### Microsoft Intune 向け

以下のサンプルは、毎日のクイックスキャンと週ごとのフルスキャンを可能にする完全なIntune設定プロファイルを定義しています。

```XML
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadUUID</key>
    <string>C4E6A782-0C8D-44AB-A025-EB893987A295</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadOrganization</key>
    <string>Microsoft</string>
    <key>PayloadIdentifier</key>
    <string>C4E6A782-0C8D-44AB-A025-EB893987A295</string>
    <key>PayloadDisplayName</key>
    <string>Microsoft Defender for Endpoint settings</string>
    <key>PayloadDescription</key>
    <string>Microsoft Defender for Endpoint configuration settings</string>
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
            <string>99DBC2BC-3B3A-46A2-A413-C8F9BB9A7295</string>
            <key>PayloadDisplayName</key>
            <string>Microsoft Defender for Endpoint configuration settings</string>
            <key>PayloadDescription</key>
            <string/>
            <key>PayloadVersion</key>
            <integer>1</integer>
            <key>PayloadEnabled</key>
            <true/>
            <key>features</key>
            <dict>
                <key>scheduledScan</key>
                <string>enabled</string>
            </dict>
            <key>scheduledScan</key>
            <dict>
                <key>ignoreExclusions</key>
                <true/>
                <key>lowPriorityScheduledScan</key>
                <true/>
                <key>dailyConfiguration</key>
                <dict>
                    <key>timeOfDay</key>
                    <integer>880</integer>
                </dict>
                <key>weeklyConfiguration</key>
                <dict>
                    <key>dayOfWeek</key>
                    <integer>4</integer>
                    <key>timeOfDay</key>
                    <integer>885</integer>
                    <key>scanType</key>
                    <string>full</string>
                </dict>
            </dict>
        </dict>
    </array>
</dict>
</plist>
```

ファイルを `com.microsoft.wdav.xml`として保存します。

##### Jamf Proおよび対応MDMソリューション用

以下の物件リストは、Jamf Proおよび物件リストを受け入れる他のMDMソリューションに対して、毎日のクイックスキャンと週ごとのフルスキャンを設定します。 内容を `com.microsoft.wdav.plist`として保存してください。

```XML
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>features</key>
    <dict>
        <key>scheduledScan</key>
        <string>enabled</string>
    </dict>
    <key>scheduledScan</key>
    <dict>
        <key>ignoreExclusions</key>
        <true/>
        <key>lowPriorityScheduledScan</key>
        <true/>
        <key>dailyConfiguration</key>
        <dict>
            <key>timeOfDay</key>
            <integer>885</integer>
        </dict>
        <key>weeklyConfiguration</key>
        <dict>
            <key>dayOfWeek</key>
            <integer>4</integer>
            <key>timeOfDay</key>
            <integer>880</integer>
            <key>scanType</key>
            <string>full</string>
        </dict>
    </dict>
</dict>
</plist>
```

ファイルを `com.microsoft.wdav.plist`として保存します。

プロファイルを展開した後、次のコマンドを実行してスケジュールされたスキャンが管理された優先設定になっているか確認してください:

```bash
mdatp health --details scheduled_scan
```

結果で、スケジュール済みのスキャンが `managed` と表示されることを確認してください。

#### 例2:間隔単位のクイックスキャンと毎日のクイックスキャン、そして週1回のフルスキャンをスケジュールする

以下のプロフィールは、間隔ベースのクイックスキャン、毎日のクイックスキャン、そして水曜日の週ごとのフルスキャンを示しています。

テキストエディタを開き、 Intune プロファイルまたは Jamf Proのプロパティリスト をガイドとして使ってください。

##### Microsoft Intune 向け

以下のサンプルは、スケジュールされたスキャン設定を完全なIntune構成プロファイルにまとめています。

```XML
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
     <key>PayloadUUID</key>
     <string>C4E6A782-0C8D-44AB-A025-EB893987A295</string>
     <key>PayloadType</key>
     <string>Configuration</string>
     <key>PayloadOrganization</key>
     <string>Microsoft</string>
     <key>PayloadIdentifier</key>
     <string>C4E6A782-0C8D-44AB-A025-EB893987A295</string>
     <key>PayloadDisplayName</key>
     <string>Microsoft Defender for Endpoint settings</string>
     <key>PayloadDescription</key>
     <string>Microsoft Defender for Endpoint configuration settings</string>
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
           <string>99DBC2BC-3B3A-46A2-A413-C8F9BB9A7295</string>
           <key>PayloadDisplayName</key>
           <string>Microsoft Defender for Endpoint configuration settings</string>
           <key>PayloadDescription</key>
           <string/>
           <key>PayloadVersion</key>
           <integer>1</integer>
           <key>PayloadEnabled</key>
           <true/>
    <key>features</key>
    <dict>
        <key>scheduledScan</key>
        <string>enabled</string>
    </dict>
<key>scheduledScan</key>
<dict>
    <key>ignoreExclusions</key>
    <true/>
    <key>lowPriorityScheduledScan</key>
    <true/>
    <key>dailyConfiguration</key>
    <dict>
        <key>timeOfDay</key>
        <integer>885</integer>
        <key>interval</key>
        <integer>1</integer>
    </dict>
    <key>weeklyConfiguration</key>
    <dict>
        <key>dayOfWeek</key>
        <integer>4</integer>
        <key>timeOfDay</key>
        <integer>880</integer>
        <key>scanType</key>
        <string>full</string>
        </dict>
        </dict>
    </dict>
</array>
</dict>
</plist>
```

ファイルを `com.microsoft.wdav.xml`として保存します。

##### Jamf Proおよび対応MDMソリューション用

以下のプロパティリストは、Jamf Proおよびプロパティリストを受け入れる他のMDMソリューションの間隔ベース、日次、週次スキャンを構成しています。 内容を `com.microsoft.wdav.plist`として保存してください。

```XML
<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
    <plist version="1.0">
    <dict>
        <key>features</key>
        <dict>
            <key>scheduledScan</key>
            <string>enabled</string>
        </dict>
    <key>scheduledScan</key>
    <dict>
        <key>ignoreExclusions</key>
        <true/>
        <key>lowPriorityScheduledScan</key>
        <true/>
        <key>dailyConfiguration</key>
        <dict>
            <key>timeOfDay</key>
            <integer>885</integer>
            <key>interval</key>
            <integer>1</integer>
        </dict>
        <key>weeklyConfiguration</key>
        <dict>
            <key>dayOfWeek</key>
            <integer>4</integer>
            <key>timeOfDay</key>
            <integer>880</integer>
            <key>scanType</key>
            <string>full</string>
            </dict>
            </dict>
        </dict>
    </plist>
```

ファイルを `com.microsoft.wdav.plist`として保存します。

#### 構成プロファイルを展開します

##### Microsoft Intune を使用して展開する

>
> Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Intuneでカスタム設定プロファイルを作成・展開するには、「[Microsoft Intuneのポリシー設定](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune#9b-set-policies-using-microsoft-intune)」をご覧ください。 `com.microsoft.wdav`を設定プロファイル名として使い、**デバイスチャネル**を選択し、`.xml`ファイルをアップロードします。

##### Jamf Proでの展開

>
> Jamf Proは別のサードパーティ製品で、Defender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていません。 Jamf Proを使用するには、組織内で別のJamf Proサブスクリプションが必要です。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。 もし御社でJamf Proを使用していない場合は、この記事の別の設定方法を使ってください。

維持されているDefender for Endpointのワークフローについては、「macOS[にJamf Proを搭載してMicrosoft Defender for Endpointをデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies)する」をご覧ください。

Jamfの指示に従って [カスタムコンピュータ構成プロファイルを展開](https://learn.jamf.com/r/technical-articles/Deploying_Custom_Computer_Configuration_Profiles_Using_the_Application_and_Custom_Settings_Payload)してください。 例1または例2のプロパティリストを使い、**プリファレンスドメイン**を`com.microsoft.wdav`に設定します。

プロパティリストペイロードをサポートするMDMソリューションの場合は、プロバイダーの指示とDeploy Microsoft Defender for Endpointのプロファイル展開ガイダンスに従い、[macOS上で別のMDMソリューションと連携](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm)してください。

Jamf Proがプロファイルを展開した後、以下のコマンドを実行してスケジュールされたスキャン設定を確認します:

```bash
mdatp health --details scheduled_scan
```

結果で、スケジュールされたスキャンが `managed` と報告されていることを確認してください。

### mdatp CLIでスケジュールスキャンを設定してください

ターミナルからローカルでスケジュールスキャンを設定するには、Microsoft Defender for Endpointコマンドラインツール(`mdatp`)を使いましょう。 コマンドライン構成はテストや個別デバイスに最も有効です。 マネージドデプロイメントにはMDMプロファイルを使用してください。

スケジュールスキャン機能を有効にする:

```bash
sudo mdatp config scheduled-scan settings feature --value enabled
```

間隔ベースのクイックスキャンを設定する:

```bash
sudo mdatp config scheduled-scan quick-scan hourly-interval --value <arg>
```

[Image: mdatpの時間間隔コマンドヘルプのスクリーンショットで、0から24時間までの値を表示しています。]

毎日のクイックスキャンを設定する:

```bash
sudo mdatp config scheduled-scan quick-scan time-of-day --value <arg>
```

[Image: 午前0時からの経過分数が0～1440であることを示す、mdatp の daily scan コマンドのヘルプのスクリーンショット。]

週次スキャンの設定:

```bash
sudo mdatp config scheduled-scan weekly-scan --day-of-week <arg> --time-of-day <arg> --scan-type <arg>
```

[Image: mdatp週間スキャンコマンドヘルプのスクリーンショットで、日付、時間、スキャンタイプのオプションが表示されます。]

また、セキュリティインテリジェンスの更新や低優先度の実行を設定することもできます:

- 定期的なスキャン前にセキュリティ情報の更新を確認するために:

    ```bash
    sudo mdatp config scheduled-scan settings check-for-definitions --value true
    ```
- スケジュールされたスキャンに優先度の低いスレッドを使用するには:

    ```bash
    sudo mdatp config scheduled-scan settings low-priority --value true
    ```

#### スケジュールされたスキャンが実行されているか確認してください

完了したスケジュールされたスキャンとその結果を一覧表示するには、 `mdatp scan list`を実行します。

[Image: ターミナルに入力したmdatpスキャンリストコマンドのスクリーンショットです。]

[Image: 完了したクイックスキャンのスクリーンショットで、成功した状態、所要時間、スキャンしたファイル、脅威の検出を示しています。]

重要

デバイスが予定された時間にスリープ状態にある場合、デバイスが再開した後にスキャンが実行されます。 機器が電源を切っている場合、スキャンは次の予定時刻に行われます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-support-configuration"} -->
## macOS でのMicrosoft Defender for Endpointの構成に関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-configuration
- Service: defender-endpoint / macos
- Article date: 2025-04-16
- Summary: macOS でのMicrosoft Defender for Endpointの構成に関する問題のトラブルシューティング。

### 構成が期待どおりに適用されない

必要な設定でMicrosoft Defenderを構成したが、その一部 (またはすべて) が適用されていない。 トラブルシューティングを行う方法

#### 構成のソース

Microsoft Defenderは、複数のソースから構成を収集します。

ほとんどの場合、構成を動的に変更でき、再起動は必要なく、すぐに適用されます。

ソースによって優先順位が異なります。 同じ設定が複数のソースから取得された場合、Microsoft Defenderは異なるソースの値をマージします。 ほとんどの場合、優先度が高い値が優先され、優先順位が低いソースは無視されることを意味します。 場合によっては (ウイルス [対策の除外](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences#exclusion-merge-policy)など)。 詳細については、構成ドキュメントを参照してください。

優先順位 ("1" が最も高い優先順位) の構成ソース:

1. MDE Attach、Intune ポータルで構成された Defender
2. [MDM ソフトウェア](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies)を使用して構成された MDM 構成プロファイル
3. [ローカル管理者](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-resources#supported-output-types)としてコマンド`mdatp config ...`使用するか、Microsoft Defenderのアプリケーションを使用して行ったローカル構成
4. 明示的な設定を指定しなかった場合に使用される既定の設定

#### MDE Attach と MDM 構成プロファイル

注意

MDEアタッチおよび MDM 構成プロファイルは相互に除外されます。 両方の構成*を*指定した場合は、MDE接続設定のみが使用され、*すべての* MDM 設定は無視されます。 それらを一緒に使用しないでください。

`mdatp health --field managed_by`を使用して、MDE Attachを使用しているかどうかを確認します。

1. "MDE" は MDE Attach を示します。 MDM 構成プロファイルで指定された構成はすべて無視されます。
2. "MEM" は MDM 構成プロファイル、またはローカル構成のみを示します

`mdatp health` を実行すると、Microsoft Defender で現在使用中の構成を取得できます。 値の横に "[managed]" と表示される場合、現在、MDM 構成プロファイルを使用して構成されています。 "[managed]" がない場合は、ローカルで、または MDE Attach 経由で構成されています。

#### MDE Attach と MDM構成のトラブルシューティング

次のファイルを確認します。

1. `/Library/Preferences/com.microsoft.mdeattach.plist`- Microsoft Defenderは、MDE Attach によって配信された設定に対してこのファイルを読み取ります。 何らかの設定が必要で、構成が表示されない場合は、その設定が存在することをチェックします
2. `/Library/Managed Preferences/com.microsoft.wdav.plist`と `/Library/Managed Preferences/com.microsoft.wdav.ext.plist` - Microsoft Defenderは、MDM によって配信される設定のためにこれらのファイルを読み取ります。

ファイル のパスと名前は、説明とまったく同じにする必要があります。 同様のファイル パスが少し異なる場合は、Microsoft Defenderが無視することを意味します。

一部の MDM 設定が必要で、これらのファイルが表示されない場合は、MDM がコンピューターに構成プロファイルを配信していないことを意味します。 プロファイルの配信のトラブルシューティングを行うには、MDM ソフトウェア (JAMF、Intuneなど) のリソースを参照してください。

いくつかの設定が必要で、これらのファイルが表示される場合は、そのコンテンツをチェックします。

```
> plutil -p '/Library/Managed Preferences/com.microsoft.wdav.plist
{
  "antivirusEngine" => {
    "enforcementLevel" => "real_time"
  }
}
```

これらの設定は、構成した設定と一致している必要があります。 名前、間接参照のレベル、型は [文書化](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)されているとおりである必要があります。

たとえば、`plist`で "antivirusEngine" が別のグループ内にあると通知された場合、Microsoft Defenderは "enforcementLevel" 設定を完全に*無視*すると確信できます。

```
# Bad configuration!
> plutil -p '/Library/Managed Preferences/com.microsoft.wdav.plist
{
  "Forced" => {
    "mcx_preference_settings" => {
      "antivirusEngine" => {
        "enforcementLevel" => "real_time"
      }
    }
  }
}
```

#### MDM 構成 - どこから来たのですか?

macOS は、MDM 経由で展開されたプロファイルに基づいて/Library/Managed Preferences/ ファイルを更新します。

想定される管理設定ファイルが表示されない場合、またはその内容が予期した内容と異なる場合は、 =&gt; システム設定 =&gt; プロファイルを開きます。

MDM 経由で展開されたすべてのプロファイルは、[デバイス (マネージド)] の下に表示されます。MICROSOFT DEFENDER構成用に MDM で構成したプロファイルを見つけます。 開いてコンテンツを調べることができます。 /Library/Managed Preferences/com.microsoft.wdav.plist の内容と、MDM で構成した内容と一致する必要があります。

com.microsoft.wdav の管理プロファイルが表示されない場合、MDM はそれを配信しませんでした。 トラブルシューティングについては、MDM ソフトウェアのドキュメントを参照してください。問題が発生した理由が複数ある場合があります。MDM のトラブルシューティングは、Microsoft Defenderドキュメントの範囲外です。

同じ com.microsoft.wdav に対して*複数*の構成プロファイルが表示される場合は、Microsoft Defenderの構成が予期されない理由である可能性があります。 macOS は、これらのプロファイルを 1 つの .plist にマージしますが、最上位レベルの構成のみを適切にマージできます。 つまり、異なる "ウイルス対策エンジン" 設定を 2 つの com.microsoft.wdav 構成プロファイルに分散することはできません。MDM では、そのうちの 1 つだけがランダムに使用され、残りの設定は無視されます。 2 つのプロファイルに設定を配置する必要がある場合は、追加の com.microsoft.wdav.ext プロファイルを使用できます (もう一度、com.microsoft.wdav.ext を使用した構成プロファイルも最大 1 つである必要があります)。

つまり、同じ識別子に対して複数の構成プロファイルを使用しないようにします。

#### MDE Attach Configuration - その取得元はどこですか?

MDM 経由では配信されません。 トラブルシューティングMDE方法については、「添付」のドキュメントを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-support-install"} -->
## macOS でのMicrosoft Defender for Endpointのインストールに関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-install
- Service: defender-endpoint / macos
- Article date: 2025-04-16
- Summary: macOS でのMicrosoft Defender for Endpointのインストールに関する問題のトラブルシューティング。

### インストールに失敗しました

手動インストールの場合、インストール ウィザードの [概要] ページに「インストール中にエラーが発生しました。 インストーラーでエラーが発生し、インストールに失敗しました。 ソフトウェア発行元に問い合わせてください。MDM 展開の場合は、一般的なインストール エラーとしても表示されます。

エンド ユーザーに正確なエラーは表示されませんが、インストールの進行状況を示すログ ファイルは `/Library/Logs/Microsoft/mdatp/install.log`に保持されます。 このログ ファイルには、各インストール セッションが追加されます。 `sed`を使用して、最後のインストール セッションのみを出力できます。

```bash
sed -n 'H; /^preinstall com.microsoft.wdav begin/h; ${g;p;}' /Library/Logs/Microsoft/mdatp/install.log
```

```Output
preinstall com.microsoft.wdav begin [2020-03-11 13:08:49 -0700] 804
INSTALLER_SECURE_TEMP=/Library/InstallerSandboxes/.PKInstallSandboxManager/CB509765-70FC-4679-866D-8A14AD3F13CC.activeSandbox/89FA879B-971B-42BF-B4EA-7F5BB7CB5695
correlation id=CB509765-70FC-4679-866D-8A14AD3F13CC
[ERROR] Downgrade from 100.88.54 to 100.87.80 is not permitted
preinstall com.microsoft.wdav end [2020-03-11 13:08:49 -0700] 804 => 1
```

この例では、実際の理由の前に `[ERROR]` が付いています。 これらのバージョン間のダウングレードはサポートされていないため、インストールに失敗しました。

### MDATP によってログがインストールされないか、更新されていない

まれに、インストールは MDATP の /Library/Logs/Microsoft/mdatp/install.log ファイルにトレースを残しません。 まず、インストールが発生したことを確認します。 次に、macOS ログにクエリを実行して、考えられるエラーを分析します。 クライアント UI がない場合は、MDM 展開でこれを行うと便利です。 膨大な情報が存在するため、狭い時間枠を使用してクエリを実行し、ログ プロセス名でフィルター処理することをお勧めします。

```bash
grep '^2020-03-11 13:08' /var/log/install.log
```

```Output
log show --start '2020-03-11 13:00:00' --end '2020-03-11 13:08:50' --info --debug --source --predicate 'processImagePath CONTAINS[C] "install"' --style syslog
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-support-license"} -->
## macOS でのMicrosoft Defender for Endpointのライセンスに関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-license
- Service: defender-endpoint / macos
- Article date: 2025-05-24
- Summary: macOS でのMicrosoft Defender for Endpointのライセンスに関する問題のトラブルシューティング。

### ライセンスが見つかりません

[macOS でMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)が展開されている場合は、macOS シールドのMicrosoft Defender for Endpointの上に **x** が表示されたエラー メッセージが表示されます。

**x** 記号を選択します。

[Image: macOS シールドのMicrosoft Defender for Endpointに x 記号が含まれているメニュー バーを示すスクリーンショット。]

#### メッセージ

**x** 記号を選択すると、次のスクリーンショットに示すようにオプションが表示されます。

[Image: x 記号の選択時に表示されるオプションを示すスクリーンショット。]

[ **必要なアクション**] を選択すると、次のスクリーンショットに示すようにエラー メッセージが表示されます。

[Image: [ライセンスが見つかりません] メッセージとその説明が表示されているページのスクリーンショット。]

このメッセージは別の方法で発生します。ターミナルを使用して二重引用符なしで **mdatp 正常性** を入力している場合は、次のスクリーンショットに示すようにメッセージが表示されます。

[Image: ライセンスが見つかりませんという警告メッセージが表示されている製品ページのスクリーンショット。]

#### 原因

- macOS パッケージにMicrosoft Defender for Endpointを展開またはインストールした場合、インストール [パッケージをダウンロード](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-manually#download-installation-and-onboarding-packages)しても、ライセンス設定を含む構成スクリプトを実行していない場合、エラーが発生する可能性があります。 [「手順 15: デバイスと構成の状態を確認する」を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune#step-15-check-device-and-configuration-status)。 このシナリオのトラブルシューティングについては、「 構成スクリプトを実行しなかった場合」を参照してください。
- macOS エージェントのMicrosoft Defender for Endpointが最新でないと、エラー メッセージが表示される場合があります。 このシナリオのトラブルシューティングについては、「macOS のMicrosoft Defender for Endpointが最新でない場合」を参照してください。
- macOS 上のMicrosoft Defender for Endpointから macOS デバイスをオフボードして再オンボードすると、エラー メッセージが表示される可能性があります。
- ライセンスがユーザーに割り当てられないと、エラー メッセージが表示される場合があります。 このシナリオのトラブルシューティングについては、「 ライセンスがユーザーに割り当てられない場合」を参照してください。

#### ソリューション

##### 構成スクリプトを実行しなかった場合

このセクションでは、エラー/警告メッセージが構成スクリプトの非実行によって引き起こされる場合のトラブルシューティング対策について説明します。 このスクリプトには、macOS パッケージのMicrosoft Defender for Endpointがインストールされ、展開されたときのライセンス設定が含まれます。

使用するデプロイ管理ツールに応じて、次の表に示すように、ツール固有の手順に従ってパッケージをオンボード (ライセンスの登録) します。

| 管理 | ライセンスのデプロイ手順 (オンボード手順) |
| --- | --- |
| Intune | [デバイスと構成の状態を確認する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune#step-15-check-device-and-configuration-status) |
| JamF | [Microsoft Defender for Endpoint オンボード パッケージを取得する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies#step-1-get-the-microsoft-defender-for-endpoint-onboarding-package) |
| その他の MDM | [ライセンス設定](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm#license-settings) |
| 手動インストール | [インストールとオンボード パッケージをダウンロードする](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-manually#download-installation-and-onboarding-packages)。 [オンボード パッケージ](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-manually#onboarding-package) |

注:

オンボード パッケージが正しく実行されている場合、ライセンス情報は `/Library/Application Support/Microsoft/Defender/com.microsoft.wdav.atp.plist`にあります。

##### macOS のMicrosoft Defender for Endpointが最新でない場合

macOS のMicrosoft Defender for Endpointが最新ではないシナリオでは、エージェントを[更新](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-updates)する必要があります。

##### macOS のMicrosoft Defender for Endpointがオフボードされている場合

macOS でオフボード スクリプトを実行すると、ファイルが `/Library/Application Support/Microsoft/Defender/` に保存され、 `com.microsoft.wdav.atp.offboarding.plist`という名前になります。

ファイルが存在する場合、macOS が再びオンボードされるのを防ぎます。 オンボード スクリプトをもう一度実行している **com.microsoft.wdav.atp.offboarding.plist** を削除します。

##### ライセンスがユーザーに割り当てられない場合

1. Microsoft Defender ポータル (security.microsoft.com) で**、[設定]** を選択し、[エンドポイント] を選択**します**。

    [Image: [エンドポイント] オプションが表示されている [設定] 画面のスクリーンショット。]
2. [ **ライセンス] を選択します**。

    [Image: [ライセンス] オプションを選択できる [エンドポイント] ページのスクリーンショット。]
3. **Microsoft 365 管理センターで [ライセンスの表示と購入] を選択します**。 Microsoft 365 管理センター ポータルに次の画面が表示されます。

    [Image: ライセンスを購入して割り当てることができるMicrosoft 365 管理センター ポータル ページのスクリーンショット。]
4. Microsoft から購入するライセンスのチェック ボックスをオンにして選択します。 選択したライセンスの詳細を表示する画面が表示されます。

    [Image: 購入したライセンスを割り当てるオプションを選択できる製品ページのスクリーンショット。]
5. [ **ライセンスの割り当て] リンクを** 選択します。

    [Image: [ライセンスの割り当て] リンクを選択できる製品ページのスクリーンショット。]

    次の画面が表示されます。

    [Image: [+ ライセンスの割り当て] オプションが含まれているページのスクリーンショット。]
6. [ **+ ライセンスの割り当て] を選択します**。
7. このライセンスを割り当てるユーザーの名前またはメール アドレスを入力します。 次の画面が表示され、選択したライセンス担当者の詳細とオプションの一覧が表示されます。

    [Image: 担当者の詳細とオプションの一覧を表示するページのスクリーンショット。]
8. **Microsoft 365 Advanced Auditing**、**Microsoft Defender XDR**、**Microsoft Defender for Endpoint**のチェックボックスをオンにします。 その後、**[保存]** を選択します。

これらのソリューション オプション (いずれか) の実装時に、ライセンスの問題が解決され、 **mdatp 正常性**を実行すると、次の結果が表示されます。

[Image: mdatp 正常性の実行後に表示される結果を含むページのスクリーンショット。]

### Microsoft アカウントでサインインする

[Image: ユーザーが開始するために Microsoft アカウントの資格情報でサインインする必要があるページのスクリーンショット。]

#### メッセージ

Microsoft アカウントでサインインして作業を開始します。

新しいアカウントを作成するか、エンタープライズ アプリに切り替えます。

#### 原因

以前にインストールしたMicrosoft Defender for Endpointの上[に、macOS で個人向けの](https://www.microsoft.com/en-us/microsoft-365/microsoft-defender-for-individuals)Microsoft Defenderをダウンロードしてインストールしました。

#### ソリューション

[ **エンタープライズ アプリに切り替える] を** 選択して、Enterprise エクスペリエンスに切り替えます。

また、Defender の設定に **userInterface**/**consumerExperience** を含めることで、MDM 登録済みマシンの個人のエクスペリエンスへの切り替えを抑制することもできます。

```xml
<key>userInterface</key>
<dict>
    <key>consumerExperience</key>
    <string>disabled</string>
</dict>
```

### 推奨されるコンテンツ

- [macOS でのMicrosoft Defender for Endpointの手動デプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-manually): コマンド ラインから macOS にMicrosoft Defender for Endpointを手動でインストールします。
- [Jamf Pro で macOS ポリシーにMicrosoft Defender for Endpointを設定する: Jamf Pro で](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies) macOS ポリシーでMicrosoft Defender for Endpointを設定する方法について説明します。
- [Mac でのMicrosoft Defender for Endpoint: Mac で](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)Microsoft Defender for Endpointをインストール、構成、更新、および使用する方法について説明します。
- [Jamf Pro を使用して macOS にMicrosoft Defender for Endpointをデプロイする: Jamf Pro](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-jamf) を使用して macOS にMicrosoft Defender for Endpointをデプロイする方法について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-support-offline-security-intelligence-update"} -->
## macOS でMicrosoft Defender for Endpoint用のオフライン セキュリティ インテリジェンス更新プログラムを構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-offline-security-intelligence-update
- Service: defender-endpoint / macos
- Article date: 2026-07-02
- Summary: macOS 上のMicrosoft Defender for Endpointでオフライン セキュリティ インテリジェンス更新プログラムを設定する方法について説明します。

### Overview

このドキュメントでは、macOS 上のMicrosoft Defender for Endpointのオフライン セキュリティ インテリジェンス更新機能について説明します。

この機能により、organizationはローカル ホスティング サーバー (このドキュメントでは*ミラー サーバー*と呼ばれます) を使用して、インターネットへの公開が制限されているか、まったく公開されていない macOS エンドポイントのセキュリティ インテリジェンス (このドキュメントでは*定義*または*署名*と呼ばれます) を更新できます。

ミラー サーバーは、Microsoft クラウドに接続して署名をダウンロードできる、お客様の環境内の任意のサーバーです。 他の macOS エンドポイントは、定義済みの間隔でミラー サーバーから署名をプルします。

開始する前に、エンドポイント バージョン 101.25012.0003 以降のDefenderが macOS エンドポイントにインストールされていること、エンドポイントがミラー サーバーに到達できること、およびミラー サーバーがインターネットにアクセスして署名をダウンロードできることを確認します。 完全な一覧については、この記事の後半の 「オフライン セキュリティ インテリジェンス更新プログラムの前提条件 」セクションを参照してください。

### 主な利点

- セキュリティ チームは、ローカル サーバーへの署名ダウンロードの頻度と、エンドポイントがローカル サーバーから署名をプルする頻度を制御および管理できます。
- ダウンロードした署名は、管理対象デバイス全体に展開される前にテストデバイスで検証できるため、保護と制御をさらに強化できます。
- 1 つのローカル サーバーのみが Microsoft クラウドをポーリングして、フリート全体に代わって最新の署名を取得するため、必要なネットワーク帯域幅は少なくなります。
- ミラー サーバーは Windows、Mac、またはLinuxを実行でき、そのサーバーに Defender for Endpoint をインストールする必要はありません。
- 署名は常に最新の互換性のあるウイルス対策エンジンと共にダウンロードされるため、最新のウイルス対策保護が得られます。
- 以前のバージョンの署名 (n-1) は、各イテレーションでミラー サーバー上のバックアップ フォルダーに移動されます。 最新の更新プログラムに問題がある場合は、バックアップ フォルダーからデバイスに n-1 署名バージョンをプルできます。
- オフライン更新が失敗するまれな場合は、フォールバック オプションを構成して、Microsoft クラウドからオンライン更新プログラムを取得できます。

### オフライン セキュリティ インテリジェンス更新プログラムのしくみ

組織は、Microsoft クラウドから到達可能なローカル Web/NFS サーバーであるミラー サーバーを設定する必要があります。

署名は、ローカル サーバーで cron ジョブ/タスク スケジューラを使用してスクリプトを実行することで、Microsoft クラウドからこのミラー サーバーにダウンロードされます。

Defender for Endpoint を実行している macOS エンドポイントは、このミラー サーバーからダウンロードした署名をユーザー定義の時間間隔でプルします。

ローカル サーバーから macOS エンドポイントにプルされた署名は、ウイルス対策エンジンに読み込まれる前に最初に検証されます。

更新プロセスをトリガーして構成するには、macOS エンドポイントでマネージド構成 json ファイルを更新します。

オフライン セキュリティ インテリジェンス更新プログラムの状態は、mdatp CLI で確認できます。

次の図は、セキュリティ インテリジェンス更新プログラムがMicrosoft クラウドからミラー サーバーにダウンロードされる方法を示しています。

[Image: セキュリティ インテリジェンス更新プログラムをダウンロードするためのミラー サーバー上のプロセス フロー図]

次の図は、macOS エンドポイントがミラー サーバーからセキュリティ インテリジェンス更新プログラムをプルして検証する方法を示しています。

[Image: セキュリティ インテリジェンス更新プログラムの macOS エンドポイント上のプロセス フロー図]

ミラー サーバーは、次のいずれかのオペレーティング システムを実行できます。

- Linux (任意のフレーバー)
- Windows (任意のバージョン)
- Mac (任意のバージョン)

### 前提条件

- Defender for Endpoint バージョン 101.25012.0003 以降は、macOS エンドポイントにインストールする必要があります。
- macOS エンドポイントには、ミラー サーバーへの接続が必要です。
- macOS エンドポイントは、Defender for Endpoint でサポートされているディストリビューションのいずれかを実行している必要があります。
- ミラー サーバーは、HTTP/HTTPS サーバーまたはネットワーク共有サーバー (NFS サーバーなど) のいずれかです。
- ミラー サーバーは、次の URL にアクセスできる必要があります。

    - `https://github.com/microsoft/mdatp-xplat.git`
    - `https://go.microsoft.com/fwlink/?linkid=2144709`
- ミラー サーバーは bash または PowerShell をサポートする必要があります。
- ミラー サーバーには、次の最小システム仕様が必要です。

    | **CPU コア** | **RAM** | **空きディスク** | **スワップ** |
    | --- | --- | --- | --- |
    | **2 コア (優先 4 コア)** | 最小 1 GB（推奨 4 GB） | 2 GB | システム依存 |

    注:

    この構成は、提供される要求の数と、各サーバーが処理する必要がある負荷によって異なる場合があります。

### ミラー サーバーを構成する

注:

ミラーサーバーは顧客のプライベート環境に配置されているため、その管理および所有権は顧客のみに帰属します。

任意の HTTP サーバーをミラー サーバーとして使用できます。 ミラー サーバーに Defender for Endpoint がインストールされている必要はありません。

ミラー サーバーの管理と所有権はお客様のみにありますが、次の 2 つのサンプル Bash スクリプトは、Python 3 と Caddy を使用して macOS 上に基本的な HTTP ファイル サーバーを設定する方法を示しています。 これらのスクリプトは、図のみを目的として提供され、独自のニーズと環境に合わせて調整する必要があります。

- HTTP サーバー スクリプトPythonサンプル (`python_http_server.sh`): Python 3 の組み込みの HTTP サーバー モジュールを使用して、指定したディレクトリのファイルを提供します。
- サンプル Caddy HTTP サーバー スクリプト (`caddy_http_server.sh`): 指定したディレクトリからファイルを提供するように Caddy Web サーバーをインストールして構成します。

HTTP ファイル サーバーが正しく設定されていることを確認するには、"https://localhost:8080" に移動します。

運用環境または高度なユース ケースについては、HTTP サーバーと Caddy の公式Pythonドキュメントを参照してください。

- [Python HTTP サーバーのドキュメント](https://docs.python.org/3/library/http.server.html)
- [Caddy ドキュメント](https://caddyserver.com/docs/)

環境とセキュリティの要件に合わせてスクリプトを常に確認して適応させます。

**サンプル スクリプト: Python 3 を使用して macOS で基本的な HTTP ファイル サーバーを設定する**

次のスクリプトは、指定したディレクトリからダウンロードしたオフライン更新ファイルをホストできる軽量Python 3 HTTP サーバーを起動します。

```bash
#!/bin/bash
# python_http_server.sh
# Starts a simple HTTP server using Python 3

# Check for Python 3
if ! command -v python3 &> /dev/null; then
  echo "Python 3 is not installed. Please install it first."
  exit 1
fi

PORT=8080
FOLDER="."

if [ ! -z "$1" ]; then
  PORT=$1
fi
if [ ! -z "$2" ]; then
  FOLDER=$2
fi

echo "Starting Python HTTP server on port $PORT (localhost only), serving folder: $FOLDER..."
python3 -m http.server "$PORT" --bind 127.0.0.1 --directory "$FOLDER"

```

**サンプル スクリプト: Caddy を使用して macOS で基本的な HTTP ファイル サーバーを設定する**

次のスクリプトは、ダウンロードしたオフライン更新ファイルをホストするように macOS 上の Caddy Web サーバーをインストールして構成します。

```bash
#!/bin/bash
# caddy_http_server.sh
# Installs and configures Caddy HTTP server on macOS

PORT=8080
FOLDER="."

if [ ! -z "$1" ]; then
  PORT=$1
fi
if [ ! -z "$2" ]; then
  FOLDER=$2
fi

check_homebrew() {
  if ! command -v brew &> /dev/null; then
    echo "Homebrew is required to install Caddy."
    read -p "Would you like to install Homebrew? (y/n): " install_brew
    if [[ "$install_brew" =~ ^[Yy]$ ]]; then
      echo "Installing Homebrew..."
      /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
      export PATH="/opt/homebrew/bin:$PATH"
    else
      echo "Please install Caddy manually and restart this script."
      exit 1
    fi
  fi
}

install_caddy() {
  if ! brew list caddy &> /dev/null; then
    echo "Installing Caddy via Homebrew..."
    brew install caddy
  else
    echo "Caddy is already installed."
  fi
}

# Check for Caddy
if ! command -v caddy &> /dev/null; then
  echo "Caddy is not installed."
  check_homebrew
  install_caddy
else
  echo "Caddy is already installed."
fi

# Create a simple Caddyfile
cat <<EOL > Caddyfile
localhost:${PORT} {
  root * ${FOLDER}
  file_server browse
}
EOL

echo "Caddyfile created. Starting Caddy server on port $PORT..."
caddy run --config ./Caddyfile

```

### オフライン セキュリティ インテリジェンス ダウンローダー スクリプトを取得する

Microsoft は、次の GitHub リポジトリでオフライン セキュリティ インテリジェンス ダウンローダー スクリプトをホストします: https://github.com/microsoft/mdatp-xplat。

ダウンローダー スクリプトを取得するには、次の手順を実行します。

#### オプション 1: リポジトリを複製する (推奨)

[Git をミラー サーバーにインストールします](https://kinsta.com/knowledgebase/install-git/)。

リポジトリを複製するディレクトリに移動します。

コマンドを実行します。 `git clone https://github.com/microsoft/mdatp-xplat.git`

#### オプション 2: zip ファイルをダウンロードする

リポジトリの zip ファイルをダウンロードします: https://github.com/microsoft/mdatp-xplat/archive/refs/heads/master.zip。

スクリプトを保持するフォルダーに zip ファイルをコピーします。

zip 形式のフォルダーを抽出します。

注:

**cron ジョブ**または**launchd ジョブ**を設定して、リポジトリまたはダウンロードした ZIP ファイルを定期的に最新バージョンに保てるようにします。

リポジトリを複製するか、zip ファイルをダウンロードした後、ローカル ディレクトリ構造は次の例と一致する必要があります。この例では、ダウンローダー スクリプトとその構成ファイルが表示されます。

```Console
user@vm:~/mdatp-xplat$ tree linux/definition_downloader/
linux/definition_downloader/
├── README.md
├── settings.json
├── settings.ps1
├── xplat_offline_updates_download.ps1
└── xplat_offline_updates_download.sh

0 directories, 5 files
```

注:

スクリプトの使用方法の詳細については、README.md ファイルを参照してください。

settings.json ファイルは、スクリプト実行の出力を決定するためにユーザーが構成できるいくつかの変数で構成されます。

| **フィールドの名前** | **値** | **説明** |
| --- | --- | --- |
| `downloadFolder` | 文字列 | スクリプトがファイルをダウンロードする場所にマップします。 |
| `downloadLinuxUpdates` | bool | `true`に設定すると、スクリプトは`downloadFolder`にLinux固有の更新プログラムをダウンロードします。 |
| `logFilePath` | 文字列 | 特定のフォルダーに診断ログを設定します。 このファイルは、問題がある場合にスクリプトをデバッグするために Microsoft と共有できます。 |
| `downloadMacUpdates` | bool | このスクリプトは、Mac 固有の更新プログラムを `downloadFolder`にダウンロードします。 |
| `downloadPreviewUpdates` | bool | 特定の OS で使用できる更新プログラムのプレビュー バージョンをダウンロードします。 |
| `backupPreviousUpdates` | bool | スクリプトで以前の更新プログラムを `_back` フォルダーにコピーすることができ、新しい更新プログラムが `downloadFolder`にダウンロードされます。 |

### オフライン セキュリティ インテリジェンス ダウンローダー スクリプトを実行する

ダウンローダー スクリプトを手動で実行するには、ダウンローダー スクリプトのフィールドの説明 settings.json フィールドの説明を使用して、settings.json ファイル (`downloadFolder`、`downloadMacUpdates`、`backupPreviousUpdates`など) のパラメーターを構成し、ミラー サーバーの OS に基づいて次のいずれかのコマンドを使用します。

Bash ベースのミラー サーバー (Linux または macOS) で、シェル スクリプトを実行して最新のオフライン定義パッケージをダウンロードします。

```bash
./xplat_offline_updates_download.sh
```

Windows ベースのミラー サーバーで、スクリプトの PowerShell バージョンを使用してオフライン定義パッケージをダウンロードします。

```powershell
./xplat_offline_updates_download.ps1
```

注:

**cron ジョブ**または**launchd ジョブ**をスケジュールして、このスクリプトを定期的に実行し、最新のセキュリティ インテリジェンス更新プログラムをミラーサーバーにダウンロードします。

### ミラー サーバーでオフライン セキュリティ インテリジェンス更新プログラムをホストする

スクリプトが実行されると、settings.json ファイル (updates.zip) で構成されたフォルダーに最新の署名がダウンロードされます。

署名 zip がダウンロードされると、ミラー サーバーを使用してホストできます。 ミラー サーバーは、HTTP/HTTPS/ネットワーク共有サーバーのいずれかを使用してホストできます。

ホストされたら、ホストされているサーバーの絶対パスをコピーします (arch\_\* ディレクトリは含まれません)。

たとえば、スクリプトが `downloadFolder=/tmp/wdav-update` で実行され、HTTP サーバー (`www.example.server.com:8000`) が /tmp/wdav-update パスをホストしている場合、対応する URI は `www.example.server.com:8000/mac/production/` です。

/tmp/wdav-update/mac/production などのディレクトリ (ローカル/リモート マウント ポイント) の絶対パスを使用することもできます。

ミラー サーバーがセットアップされたら、「`offlineDefinitionUpdateUrl`を構成する」の説明に従って、この URL をマネージド構成ファイル (mdatp\_managed.json) の値として設定して、Mac エンドポイントに伝達します。

### エンドポイントを構成する

Important

Defender for Endpoint は macOS エンドポイントに既にインストールされている必要があり、`/etc/opt/microsoft/mdatp/managed/`に書き込むには root または sudo のアクセス許可が必要です。

次のサンプル mdatp\_managed.json ファイルを使用し、構成に従ってパラメーターを更新してから、ファイルを場所 /etc/opt/microsoft/mdatp/managed/mdatp\_managed.json にコピーします。

```json
{
  "cloudService": {
    "automaticDefinitionUpdateEnabled": true,
    "definitionUpdatesInterval": 1202
  },
  "antivirusEngine": {
    "offlineDefinitionUpdateUrl": "http://172.22.199.67:8000/mac/production/",
    "offlineDefintionUpdateFallbackToCloud":false,
    "offlineDefinitionUpdate": "enabled"
  },
  "features": {
    "offlineDefinitionUpdateVerifySig": "enabled"
  }
}
```

| **フィールドの名前** | **値** | **コメント** |
| --- | --- | --- |
| `automaticDefinitionUpdateEnabled` | `true`/`false` | 更新を自動的に実行しようとする Defender for Endpoint の動作を決定します。それぞれオンまたはオフになっています。 |
| `definitionUpdatesInterval` | 数値 | 署名の自動更新の間隔 (秒単位)。 |
| `offlineDefinitionUpdateUrl` | 文字列 | ミラー サーバーセットアップの一部として生成される URL 値。 これは、リモート サーバー URL またはディレクトリ (ローカル/リモート マウント ポイント) の観点から指定できます。 |
| `offlineDefinitionUpdate` | `enabled`/`disabled` | `enabled`に設定すると、"オフライン セキュリティ インテリジェンス更新プログラム" 機能が有効になり、その逆も有効になります。 |
| `offlineDefinitionUpdateFallbackToCloud` | `true`/`false` | "オフライン ミラー サーバー" が更新要求の処理に失敗した場合に、Defender for Endpoint セキュリティ インテリジェンス更新プログラムのアプローチを決定します。 `true`に設定すると、"オフライン セキュリティ インテリジェンス更新プログラム" が失敗したときに Microsoft クラウド経由で更新が再試行されます。それ以外の場合は、その逆です。 |
| `offlineDefinitionUpdateVerifySig` | `enabled`/`disabled` | `enabled` に設定すると、ダウンロードした定義はエンドポイントで検証されます。そうでない場合はその逆です。 |

### 構成を確認する

macOS エンドポイントで設定が正しく適用されているかどうかをテストするには、次のコマンドを使用して、構成されているオフライン URL と更新ソースを含む定義の更新状態フィールドを表示します。

```bash
mdatp health --details definitions
```

サンプル出力は、次のコード スニペットのようになります。 `definitions_status``up_to_date`が表示され、`definitions_update_fail_reason`が空であることを確認します。これは、オフライン更新プログラムの構成が正しく動作していることを示します。

```Console
user@vm:~$ mdatp health --details definitions
automatic_definition_update_enabled         : true [managed]
definitions_updated                         : Mar 14, 2024 at 12:13:17 PM
definitions_updated_minutes_ago             : 2
definitions_version                         : "1.407.417.0"
definitions_status                          : "up_to_date"
definitions_update_source_uri               : "https://go.microsoft.com/fwlink/?linkid=2144709"
definitions_update_fail_reason              : ""
offline_definition_url_configured           : "http://172.XX.XXX.XX:8000/mac/production/" [managed]
offline_definition_update                   : "enabled" [managed]
offline_definition_update_verify_sig        : "enabled"
offline_definition_update_fallback_to_cloud : false[managed]
```

### オフライン セキュリティ インテリジェンス更新プログラムをトリガーする

- **自動更新**

    `automaticDefinitionUpdateEnabled` フィールド (エンドポイントのDefenderがマネージド JSON ファイルで構成されているとおりに定義の自動更新を試行するかどうかを制御します) と、マネージド JSON の`offline_definition_update` (`offlineDefinitionUpdate`マネージド構成フィールドの報告された状態名) が`true`に設定されている場合、"オフライン セキュリティ インテリジェンス更新プログラム" は定期的に自動的にトリガーされます。

    既定では、この定期的な間隔は **8 時間です**。 これは、マネージド json で `definitionUpdatesInterval` パラメーターを設定することで構成できます。
- **手動更新**

    "オフライン セキュリティ インテリジェンス更新" を手動でトリガーして、Mac エンドポイント上のミラー サーバーから署名をダウンロードするには、次のコマンドを実行します。

    ```bash
    mdatp definitions update
    ```

### 更新の状態を確認する

自動または手動のいずれかの方法で "オフライン セキュリティ インテリジェンス更新プログラム" をトリガーした後、 `mdatp health --details --definitions` コマンドを実行して更新が成功したことを確認します。

次の出力例は、キー定義のヘルス フィールドを示しています。 `definitions_status`が`up_to_date`され、`definitions_update_fail_reason`が空であることを確認します。

```Console
user@vm:~$ mdatp health --details definitions
...
definitions_status                          : "up_to_date"
...
definitions_update_fail_reason              : ""
...
```

### 一般的なトラブルシューティング手順

オフライン のセキュリティ インテリジェンス更新プログラムが期待どおりに動作しない場合は、次の手順を使用して問題を診断して解決します。

- 次のコマンドを使用して、"オフライン セキュリティ インテリジェンス更新プログラム" 機能の状態を確認します。

    ```bash
    mdatp health --details definitions
    ```

    このコマンドは、 **definitions\_update\_fail\_reason** セクションでわかりやすいメッセージを提供します。
- `offline_definition_update`と`offline_definition_update_verify_sig`が有効になっているかどうかを確認します。
- `definitions_update_source_uri`が`offline_definition_url_configured`と等しいかどうかを確認します。

    - `definitions_update_source_uri` は、署名がダウンロードされたソースです。
    - `offline_definition_url_configured` は、署名をダウンロードするソースであり、マネージド構成ファイルに記載されているソースです。
- 接続テストを実行して、エンドポイントが構成済みのミラー サーバーやその他の必要なサービスに到達できることを確認します。

    ```bash
    mdatp connectivity test
    ```
- 接続が成功しても定義がまだ古い場合は、定義の更新を手動で再試行してください。

    ```bash
    mdatp definitions update
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-support-perf"} -->
## macOS でのMicrosoft Defender for Endpointのパフォーマンスに関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-perf
- Service: defender-endpoint / macos
- Article date: 2025-06-20
- Summary: macOS でのMicrosoft Defender for Endpointでのパフォーマンスの問題のトラブルシューティング。

この記事では、macOS 上の Defender for Endpoint に関連するパフォーマンスの問題を絞り込むために使用できる一般的な手順について説明します。

実行しているアプリケーションとデバイスの特性によっては、macOS でMicrosoft Defender for Endpointを実行するときに最適でないパフォーマンスが発生する可能性があります。 特に、短時間にわたって多くのリソースにアクセスするアプリケーションまたはシステム プロセスは、macOS 上の Defender for Endpoint のパフォーマンスの問題につながる可能性があります。

警告

この記事で説明されている手順を実行する前に、他のセキュリティ製品がデバイスで現在実行されていないことを確認してください。 複数のセキュリティ製品が競合し、ホストのパフォーマンスに影響を与える可能性があります。

### リアルタイム保護統計を使用したパフォーマンスの問題のトラブルシューティング

**適用対象:**

- Microsoft Defenderウイルス対策 (`wdavdaemon_unprivileged`) に関連するパフォーマンスの問題のみ。

リアルタイム保護 (RTP) は、macOS 上の Defender for Endpoint の機能であり、脅威からデバイスを継続的に監視および保護します。 ファイルとプロセスの監視とその他のヒューリスティックで構成されます。

前提条件:

- Microsoft Defender for Endpoint バージョン (プラットフォーム更新プログラム) 100.90.70 以降
- ブロック モードで [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-macos-configure) を有効にしている場合は、 [トラブルシューティング モードを](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-troubleshoot-mode) 使用してリアルタイム保護統計をキャプチャします。 それ以外の場合は、null 結果が返されます。

ヒント

一般的なベスト プラクティスとして、[Microsoft Defender for Endpoint エージェントを最新の使用可能なバージョンに](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux-releases)更新し、さらに調査する前に問題が引き続き発生することを確認することをお勧めします。

パフォーマンスの問題のトラブルシューティングと軽減を行うには、次の手順に従います。

1. 次の表のいずれかの方法を使用してリアルタイム保護を無効にし、パフォーマンスが向上するかどうかを確認します。 この方法は、macOS 上のMicrosoft Defender for Endpointがパフォーマンスの問題に貢献しているかどうかを絞り込むのに役立ちます。

    | デバイス管理 | メソッド |
    | --- | --- |
    | デバイスは組織によって管理されていません | **ユーザー インターフェイス**: macOS でMicrosoft Defender for Endpointを開き、[**設定の管理**] に移動します。 |
    | デバイスは組織によって管理されていません | **ターミナル**: ターミナルで、次のコマンドを実行します。 `mdatp config real-time-protection --value disabled` |
    | デバイスは組織によって管理されます | [macOS でのMicrosoft Defender for Endpointの設定に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)参照してください。 |

    リアルタイム保護がオフになっている間にパフォーマンスの問題が解決しない場合、問題の原因はエンドポイント検出と応答コンポーネントである可能性があります。 この場合は、詳細な手順と軽減策についてカスタマー サポートにお問い合わせください。
2. Finder を開き、[ **アプリケーション**&gt;**ユーティリティ**] に移動します。 **アクティビティ モニター**を開き、システム上のリソースを使用しているアプリケーションを分析します。 一般的な例としては、ソフトウェア アップデーターとコンパイラがあります。
3. この機能では、リアルタイム保護を有効にする必要があります。 リアルタイム保護の状態をチェックするには、次のコマンドを実行します。

    ```bash
    mdatp health --field real_time_protection_enabled
    ```

    **real\_time\_protection\_enabled** エントリが true であることを確認*します*。 それ以外の場合は、次のコマンドを実行して有効にします。

    ```bash
    mdatp config real-time-protection --value enabled
    ```

    ```output
    Configuration property updated
    ```
4. ほとんどのスキャンをトリガーしているアプリケーションを見つけるには、macOS 上の Defender for Endpoint によって収集されたリアルタイム統計を使用できます。 次のコマンドを実行して有効にします。

    ```bash
    mdatp config real-time-protection-statistics --value enabled
    ```

    ヒント

    データのキャプチャに進む前に、トップを実行するか、 `activity monitor`を開くことによって、wdavdaemon\_unprivilegedで高い CPU 使用率が発生していることを確認します。
5. json ファイルに出力するには、次のコマンドを実行します。

    ```bash
    mdatp diagnostic real-time-protection-statistics --output json > real_time_protection.json
    ```

    注:

    `--output json` (二重ダッシュに注意) を使用すると、出力形式を解析する準備が整います。 このコマンドの出力には、すべてのプロセスとそれに関連するスキャン アクティビティが表示されます。
6. macOS システムで、 コマンドを使用してサンプル Python パーサー `high_cpu_parser.py` をダウンロードします。

    ```bash
    curl -O https://raw.githubusercontent.com/microsoft/mdatp-xplat/master/linux/diagnostic/high_cpu_parser.py
    ```

    このコマンドの出力は、次のようになります。

    ```Output
    --2020-11-14 11:27:27-- https://raw.githubusercontent.com/microsoft.
    mdatp-xplat/master/linus/diagnostic/high_cpu_parser.py
    Resolving raw.githubusercontent.com (raw.githubusercontent.com)... 151.101.xxx.xxx
    Connecting to raw.githubusercontent.com (raw.githubusercontent.com)| 151.101.xxx.xxx| :443... connected.
    HTTP request sent, awaiting response... 200 OK
    Length: 1020 [text/plain]
    Saving to: 'high_cpu_parser.py'
    100%[===========================================>] 1,020    --.-K/s   in
    0s
    ```
7. 次のコマンドを入力します。

    ```bash
    chmod +x high_cpu_parser.py
    ```

    ```bash
    cat real_time_protection.json | python high_cpu_parser.py  > real_time_protection.log
    ```

    出力は、パフォーマンスの問題の主な原因の一覧にする必要があります。 最初の列はプロセス識別子 (PID)、2 番目の列はプロセス名、最後の列はスキャンされたファイルの数で、影響で並べ替えられます。 次に例を示します:

    ```output
    ... > python ~/repo/mdatp-xplat/linux/diagnostic/high_cpu_parser.py <~Downloads/output.json | head -n 10
    27432 None 76703
    73467 actool     1249
    73914 xcodebuild 1081
    73873 bash 1050
    27475 None 836
    1    launchd    407
    73468 ibtool     344
    549  telemetryd_v1   325
    4764 None 228
    125  CrashPlanService 164
    ```
8. macOS 上の Defender for Endpoint のパフォーマンスを向上させるには、[ **スキャンされたファイルの合計数** ] 行の下に最も多い番号の 1 つを見つけて、除外を追加します。 詳細については、「 [macOS での Defender for Endpoint の除外の構成と検証](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-exclusions)」を参照してください。

    注:

    アプリケーションは、統計をメモリに格納し、ファイル アクティビティが開始され、リアルタイム保護が有効になってからのみ追跡します。 リアルタイム保護がオフだった前または期間中に起動されたプロセスはカウントされません。 さらに、スキャンをトリガーしたイベントのみがカウントされます。
9. パフォーマンスの問題に影響するプロセスまたはディスクの場所を除外して macOS のMicrosoft Defender for Endpointを構成し、リアルタイム保護を再度有効にします。

    [macOS でのMicrosoft Defender for Endpointの除外の構成と検証に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-exclusions)参照してください。

### 動作監視からのパフォーマンスの問題のトラブルシューティング

[動作監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor-macos)のサポート ページのガイドを参照してください。

### Microsoft Defender for Endpoint Client Analyzer を使用したパフォーマンスの問題のトラブルシューティング

Microsoft Defender for Endpoint クライアント アナライザー (MDECA) は、macOS 上の[オンボード デバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure)のパフォーマンスの問題をトラブルシューティングするために、トレース、ログ、診断情報を収集できます。

パフォーマンスの問題のトラブルシューティングのためにクライアント アナライザーを実行するには、「[macOS でクライアント アナライザーを実行する」および「Linux](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)」を参照してください。

注:

Microsoft Defender for Endpoint クライアント アナライザー ツールは、(ただしこれに限定されません) IP アドレス、Microsoft Defender for Endpointで発生する可能性がある問題のトラブルシューティングに役立つ PC 名などの情報を収集するために、Microsoft カスタマー サポート サービス (CSS) によって定期的に使用されます。 プライバシーに関する声明の詳細については、「 [Microsoft のプライバシーに](https://privacy.microsoft.com/privacystatement)関する声明」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-support-perf-overview"} -->
## macOS でのMicrosoft Defender for Endpointのパフォーマンスの問題をトラブルシューティングする方法の概要 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-perf-overview
- Service: defender-endpoint / macos
- Article date: 2025-04-16
- Summary: macOS でのMicrosoft Defender for Endpointのパフォーマンスに関する問題の概要のトラブルシューティング。

この記事では、macOS でのMicrosoft Defender for Endpointに関連するパフォーマンスの問題を特定するための一般的なガイドラインについて説明します。 詳細なガイダンスについては、「[macOS でのMicrosoft Defender for Endpointのパフォーマンスに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-perf)」を参照してください。

実行しているアプリケーションとデバイスの特性によっては、macOS でMicrosoft Defender for Endpointを実行するときに最適でないパフォーマンスが発生する可能性があります。 特に、短時間にわたって多くのリソースにアクセスするアプリケーションまたはシステム プロセスは、macOS のMicrosoft Defender for Endpointのパフォーマンスの問題につながる可能性があります。

ヒント

一般的なベスト プラクティスとして、[Microsoft Defender for Endpoint エージェントを利用可能な最新バージョンに更新](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-whatsnew)し、さらに調査する前に問題が引き続き発生することを確認することをお勧めします。

注意

macOS で他の Microsoft 以外のエンドポイント保護製品をMicrosoft Defender for Endpointと共に実行すると、パフォーマンスの問題や予期しない副作用につながる可能性があります。 Microsoft 以外のエンドポイント保護が環境内の絶対的な要件である場合は、**[パッシブ モード](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)**で実行するようにMicrosoft Defenderウイルス対策を構成できます。 パッシブ モードを構成したら、macOS EDR 機能で Defender for Endpoint を使用できます。

警告

開始する前に、他のセキュリティ製品がデバイスで現在実行されていないことを確認してください。 複数のセキュリティ製品が競合し、システムのパフォーマンスに影響を与える可能性があります。

ヒント

他の Microsoft 以外のセキュリティ製品を実行している場合は、macOS のプロセスとパスのMicrosoft Defender for Endpointが、その Microsoft 以外のセキュリティ製品から除外され、そのセキュリティ製品が macOS のMicrosoft Defender for Endpointから除外されていることを確認してください。 逆の場合も同様です。 macOS でのMicrosoft Defender for Endpointのパフォーマンスの問題のトラブルシューティングを行う場合は、**アクティビティ モニター**を確認するか**、トップ**を実行して、CPU 使用率が高い 3 つのプロセスのうちどれがリードされているかを確認する必要があります

| デーモン名 | コンポーネント | トラブルシューティング ガイド |
| --- | --- | --- |
| wdavdaemon | コア (特権) | [Microsoft サポート ケース](https://learn.microsoft.com/ja-jp/defender-endpoint/contact-support)を開きます。 |
| wdavdaemon\_unprivileged | マルウェア対策 (AV、EPP) | [macOS でのMicrosoft Defender for Endpointのパフォーマンスに関する問題のトラブルシューティングに関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-perf)参照してください。 |
| wdavdaemon\_enterprise | エンドポイントでの検出と応答 (EDR) | [Microsoft サポート ケース](https://learn.microsoft.com/ja-jp/defender-endpoint/contact-support)を開きます。 |

さらに、問題が発生している間に [Defender for Endpoint Client Analyzer](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer) ファイルを収集します。 これは、問題を調査するためにサポート チームによって使用されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-support-sys-ext"} -->
## Microsoft Defender for Endpoint macOS拡張のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-sys-ext
- Service: defender-endpoint / macos
- Article date: 2026-09-18
- Summary: macOSデバイスにおけるMicrosoft Defender for Endpointのシステム拡張承認、プロファイル展開、権限の問題を診断・解決します。

Microsoft Defender for Endpointは、macOSデバイスを保護するためにエンドポイントセキュリティおよびネットワークシステム拡張機能を使用します。 macOSが拡張機能を承認または開始しない場合、リアルタイム保護やネットワークイベント検査、関連機能が利用できなくなる可能性があります。

この記事の症状やコマンドを使って、拡張やプロファイルの問題を特定しましょう。 その後、デプロイメント固有のガイダンスを使って設定を修正してください。

### システム拡張症状の特定

macOS のメニューバーにある Microsoft Defender の盾アイコンには、Defender for Endpoint で対応が必要な場合、**x** バッジが表示されることがあります。

[Image: Microsoft Defender Shield上のmacOSメニューバーのスクリーンショットで、Xバッジが付いています。]

シールドを選択してDefenderメニューを開きます。 「**必要なアクション**」オプションは、Defenderが設定またはユーザー承認を必要としていることを示しています。

[Image: Microsoft Defenderのメニューのスクリーンショットで、「必要なアクション」オプションを選択しています。]

**ウイルスおよび脅威保護**ページを開くには**「必要なアクション**」を選択してください。 ページに**Microsoft Defender で注意が必要です**と**修復**ボタンが表示されることがあります。

[Image: Microsoft Defenderウイルスと脅威保護ページのスクリーンショットで修正ボタンがあります。]

Terminalで以下のコマンドを実行して、Defenderの全体的な健康状態を確認してください:

```bash
mdatp health
```

拡張機能や権限が準備できない場合、出力は不健康な状態、保護不可、またはフルディスクアクセスの欠如を報告することがあります:

```output
healthy                            : false
health_issues                    : ["no active event provider", "network event provider not running", "full disk access has not been granted"]
...
real_time_protection_enabled    : true
real_time_protection_available: false
...
full_disk_access_enabled        : false
```

以下のスクリーンショットは、保護サブシステムが利用できず、Full Disk Accessが無効化された状態で不健康な結果を示しています:

[Image: mdatpの健康出力のスクリーンショットで、保護サブシステムが利用不可で、フルディスクアクセスが無効になっています。]

ヘルスフィールドの説明については、「[macOSのDefender for Endpointのエージェント健康問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-health-status)」をご覧ください。

### システム拡張の診断

対応しているmacOSバージョンでは、システム拡張を実行させる前にモバイルデバイス管理(MDM)プロファイルまたはローカル管理者の承認が必要です。 Defender for EndpointはMicrosoftチームID`UBF8T346G9`と以下のシステム拡張機能を使用しています。

- エンドポイントセキュリティ拡張機能: `com.microsoft.wdav.epsext`。
- ネットワーク拡張: `com.microsoft.wdav.netext`。

拡張機能がインストールされ、承認され、実行されているかどうかを判断するために、以下のコマンドを使用します。

1. 登録されたシステム拡張番号をリストアップします:

    ```bash
    systemextensionsctl list
    ```

    [Image: systemextensionsctlの出力のスクリーンショットで、両方のDefender拡張機能がユーザー承認待ちの状態を示しています。]

    `[activated waiting for user]`の状態はmacOSが拡張機能をインストールしたものの、ローカル承認を待っていることを示しています。 正常に動作している拡張機能は `[activated enabled]` を報告します。
2. Defender専用のシステム拡張に関する健康情報を確認してください:

    ```bash
    mdatp health --details system_extensions
    ```

    拡張が設置されたものの承認または準備が整っていない場合、出力は以下の例のようになることがあります。

    ```output
    network_extension_enabled                 : false
    network_extension_installed                 : true
    endpoint_security_extension_ready           : false
    endpoint_security_extension_installed        : true
    ```

以下のスクリーンショットは両方の拡張機能がインストールされているものの、ネットワーク拡張機能が有効になっておらず、エンドポイントセキュリティ拡張機能も準備ができていない様子を示しています:

[Image: Defenderのシステム拡張機能の健康状態のスクリーンショットで、有効化されていない、または準備ができていない拡張機能が確認されています。]

拡張機能の健康診断結果には、必要なmacOS権限がすべて特定されていません。 例えば、フルディスクアクセスが許可されていないことを別途報告 `mdatp health` できます。 有効になっているDefenderおよびMicrosoft Purview機能に必要な[システム拡張機能とmacOS権限](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites#system-extensions-and-macos-permissions)を確認してください。

### 拡張および許可の問題を解決する

展開方法の手順を使って拡張機能を承認し、必要な権限を付与してください:

- **Microsoft Intune**: [Intune で Defender for Endpoint のシステム拡張機能を承認する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-profiles-approve-sys-extensions-intune). 新しいポリシーは設定カタログを使用しなければなりません。古い **macOS拡張機能** テンプレートは非推奨だからです。 一般的な設定カタログのガイダンスについては、「 [Intune設定カタログを使って設定を設定する」](https://learn.microsoft.com/ja-jp/intune/intune-service/configuration/settings-catalog)をご覧ください。 完全な展開手順については、「 [システム拡張の承認](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune)」を参照してください。
- **Jamf Pro**:[Jamf Proを使ってDefender for Endpointのシステム拡張を設定](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-sys-extensions-using-jamf)できます。
- **別のMDMソリューション**:[別のMDMソリューションでDefender for Endpointをデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm)する。
- **手動展開**: [システムの拡張や権限を手動で承認します](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-sys-extensions-manual-deployment)。

マネージド展開の場合は、Defenderアプリケーションパッケージの前にシステム設定プロファイルを展開してください。 このシーケンスにより、macOSはユーザーのプロンプトに頼らずに拡張機能や権限を承認できます。

### プロファイルの配信確認

個々のプロファイルのトラブルシューティングをする前に、[macOSで共有されているDefender for Endpointの前提](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)条件を確認してください。

#### MDMプロファイルの配信を確認

MDMソリューションを使って、必要なデバイスレベルのプロファイルが割り当てられ、影響を受けたMacデバイスに正常に届けられているか確認してください。 デバイス上で**「システム設定」**を開き、「**一般**」を選択し、「**デバイス管理**」を選択してインストール済みプロファイルを確認します。

Jamf Proを使うと、 `sudo jamf policy` 適用されるポリシーが発動します。 Jamfポリシーのトリガーおよび実行に関する情報については [、ポリシー管理](https://learn.jamf.com/r/jamf-pro-documentation-current/Policy_Management)を参照してください。

注:

Defenderの設定プロファイルには認識しやすい名前を使い、目的や展開リングを特定しましょう。 たとえば、 `FullDiskAccess (piloting) - macOS - Default - MDE`を使用します。

#### 必要なプロフィールを確認してください

手動でペイロードを再作成する代わりに、現在のMicrosoft管理プロファイルをダウンロードしてください。 この方法により、バンドル識別子、チームID、コード要件、ペイロード値の入力ミスを防ぎます。

プロファイルリストおよび各ペイロードの目的については、「維持されたDefenderプロファイルのレビュー」を参照してください。

ターミナルでは、以下の構文を使って現在のディレクトリにプロファイルをダウンロードします:

```bash
curl -O https://URL
```

例えば、維持されているシステム拡張機能プロファイルをダウンロードしてください:

```bash
curl -O https://raw.githubusercontent.com/microsoft/mdatp-xplat/master/macos/mobileconfig/profiles/sysext.mobileconfig
```

##### 保持されている Defender プロファイルを確認する

[Defender for EndpointのmacOSプロファイルリポジトリ](https://github.com/microsoft/mdatp-xplat/tree/master/macos/mobileconfig/profiles)には、以下の関連プロファイルが含まれています:

- **システム拡張機能の承認**: [`sysext.mobileconfig`](https://github.com/microsoft/mdatp-xplat/blob/master/macos/mobileconfig/profiles/sysext.mobileconfig) が Team ID `com.microsoft.wdav.netext` の `UBF8T346G9` と `com.microsoft.wdav.epsext` を承認します。
- **ネットワークフィルター**:[`netfilter.mobileconfig`](https://github.com/microsoft/mdatp-xplat/blob/master/macos/mobileconfig/profiles/netfilter.mobileconfig)ネットワーク拡張をMicrosoft Defenderコンテンツフィルターとして設定します。
- **フルディスクアクセス**:[`fulldisk.mobileconfig`](https://github.com/microsoft/mdatp-xplat/blob/master/macos/mobileconfig/profiles/fulldisk.mobileconfig)必要なDefenderコンポーネントへのアクセスを許可します。
- **バックグラウンドサービス**:[`background_services.mobileconfig`](https://github.com/microsoft/mdatp-xplat/blob/master/macos/mobileconfig/profiles/background_services.mobileconfig)Defenderサービスをバックグラウンドで実行できるようにします。
- **通知**:[`notif.mobileconfig`](https://github.com/microsoft/mdatp-xplat/blob/master/macos/mobileconfig/profiles/notif.mobileconfig)はDefenderとMicrosoft AutoUpdate通知の設定を行います。
- **アクセシビリティ**: [`accessibility.mobileconfig`](https://github.com/microsoft/mdatp-xplat/blob/master/macos/mobileconfig/profiles/accessibility.mobileconfig) は、その機能が使用される場合に、Microsoft Purview のデータ損失防止デーモンにアクセシビリティ アクセスを付与します。

`/Library/Managed Preferences`のファイルが存在することだけをAppleのペイロードのテストとして使わないでください。 MDMソリューションを通じてプロファイルの配信を確認し、インストール済みの設定プロファイルを確認し、Defenderの健康出力を確認します。

### インストール済みプロファイルの分析

Microsoft `analyze_profiles.py`スクリプトは、インストール済みの設定ペイロードと保守されたDefenderプロファイルテンプレートを比較します。 ペイロードの欠落、重複、または不一致を報告し、オンボーディングやDefenderの優先プロファイルのチェックを行います。

1. [Defender for EndpointのmacOS MDMツールディレクトリ](https://github.com/microsoft/mdatp-xplat/tree/master/macos/mdm)にあるスクリプトを確認してください。
2. Rawを選択してhttps://raw.githubusercontent.com/microsoft/mdatp-xplat/master/macos/mdm/analyze_profiles.pyを開きます。
3. 保存したいディレクトリから、ターミナルで以下のコマンドを実行してスクリプトをダウンロード `analyze_profiles.py`:

    ```bash
    curl -O https://raw.githubusercontent.com/microsoft/mdatp-xplat/master/macos/mdm/analyze_profiles.py
    ```
4. 以下のいずれかの方法を使って、権限を昇格したままスクリプトを実行します:

    - ダウンロードしたスクリプトを実行してください:

        ```bash
        cd ~/Downloads
        
        sudo python3 analyze_profiles.py
        ```

        または
    - ウェブから直接スクリプトを実行する:

        ```bash
        curl -sS https://raw.githubusercontent.com/microsoft/mdatp-xplat/master/macos/mdm/analyze_profiles.py | sudo python3 -
        ```

展開の文脈で報告されたすべての問題を必ず見直してください。 スクリプトは変更を必要としない意図的なプロファイル選択を報告するかもしれません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-troubleshoot-mode"} -->
## macOS でのMicrosoft Defender for Endpointのトラブルシューティング モード - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-troubleshoot-mode
- Service: defender-endpoint / macos
- Article date: 2026-07-28
- Summary: この記事では、macOS でMicrosoft Defender for Endpointでトラブルシューティング モードを有効にする方法について説明します。

この記事では、macOS のMicrosoft Defender for Endpointでトラブルシューティング モードを有効にして、組織のポリシーがデバイスを管理している場合でも、管理者がさまざまなMicrosoft Defenderウイルス対策機能を一時的にトラブルシューティングできるようにする方法について説明します。

たとえば、改ざん防止が有効になっている場合、特定の設定を変更またはオフにすることはできませんが、デバイスでトラブルシューティング モードを使用して一時的に設定を編集できます。

トラブルシューティング モードは既定で無効になっており、デバイス (またはデバイスのグループ) に対して一定期間有効にする必要があります。 トラブルシューティング モードはエンタープライズ専用の機能であり、[ポータルMicrosoft Defender](https://security.microsoft.com/)アクセスする必要があります。

### 開始する前に知っておくべきこと

トラブルシューティング モードでは、次の操作を実行できます。

- macOS 機能トラブルシューティング/アプリケーション互換性 (誤検知) でMicrosoft Defender for Endpointを使用します。
- 適切なアクセス許可を持つローカル管理者は、個々のエンドポイントで次のポリシーロック構成を変更できます。

    | 設定 | 有効にする | 無効化/削除 |
    | --- | --- | --- |
    | リアルタイム保護/ パッシブ モード / オンデマンド | `mdatp config real-time-protection --value enabled` | `mdatp config real-time-protection --value disabled` |
    | ネットワーク保護 | `mdatp config network-protection enforcement-level --value block` | `mdatp config network-protection enforcement-level --value disabled` |
    | リアルタイム保護の統計 | `mdatp config real-time-protection-statistics --value enabled` | `mdatp config real-time-protection-statistics --value disabled` |
    | タグ | `mdatp edr tag set --name GROUP --value [name]` | `mdatp edr tag remove --tag-name [name]` |
    | groupIds | `mdatp edr group-ids --group-id [group]` |  |
    | エンドポイント DLP | `mdatp config data_loss_prevention --value enabled` | `mdatp config data_loss_prevention --value disabled` |

トラブルシューティング モードでは、次の操作を実行できません。

- macOS でMicrosoft Defender for Endpointの改ざん防止を無効にします。
- macOS でMicrosoft Defender for Endpointをアンインストールします。

#### 前提条件

- Microsoft Defender for Endpointでサポートされている macOS のバージョン。
- Microsoft Defender for Endpointは、テナントに登録され、デバイス上でアクティブである必要があります。
- Microsoft Defender for Endpointの "Security Center でセキュリティ設定を管理する" のアクセス許可。
- プラットフォーム更新プログラムのバージョン: 101.23122.0005 以降。

### macOS でトラブルシューティング モードを有効にする

1. [Microsoft Defender ポータル](https://security.microsoft.com/)に移動し、サインインします。
2. トラブルシューティング モードを有効にするデバイス ページに移動します。 次に、省略記号 (...) を選択し、[ **トラブルシューティング モードを有効にする**] を選択します。

    [Image: mac のトラブルシューティング モードのスクリーンショットを表示するスクリーンショット。]

    注:

    [ **トラブルシューティング モードを有効にする** ] オプションは、デバイスがトラブルシューティング モードの前提条件を満たしていない場合でも、すべてのデバイスで使用できます。 詳細については、この記事の後半の 「トラブルシューティング モードに関する問題 」セクションを参照してください。
3. ウィンドウに表示される情報を読み取り、準備ができたら、[ **送信]** を選択して、そのデバイスのトラブルシューティング モードを有効にすることを確認します。
4. *変更が反映されるまで数分かかる場合があります*というテキストが表示されます。 この間は、省略記号をもう一度選択すると、**「トラブルシューティング モードを有効にする」は保留中です** オプションがグレーアウト表示されます。
5. 完了すると、デバイス ページに、デバイスがトラブルシューティング モードになったことが表示されます。

    エンド ユーザーが macOS デバイスにログインしている場合、次のテキストが表示されます。

    *トラブルシューティング モードが開始されました。 このモードでは、管理者が管理する設定を一時的に変更できます。 YEAR-MM-DDTHH:MM:SSZ で有効期限が切れます。*

    [**OK**] を選択します。
6. 有効にすると、トラブルシューティング モード (TS モード) で切り替えられるさまざまなコマンド ライン オプションをテストできます。

    たとえば、 `mdatp config real-time-protection --value disabled` コマンドを使用してリアルタイム保護を無効にすると、パスワードの入力を求めるメッセージが表示されます。 パスワードを入力した後、[ **OK] を選択します** 。

    [Image: リアルタイム保護が無効になっているスクリーンショットを表示しているスクリーンショット。]

    `real_time_protection_enabled` が "false"、`tamper_protection` が "block" の状態で mdatp health を実行すると、次のスクリーンショットのような出力レポートが表示されます。

    [Image: mdatp health の実行結果の出力レポートを示すスクリーンショット。]

### 検出のための高度なハンティング クエリ

事前構築済みの高度なハンティング クエリがいくつか用意されており、環境内で発生しているトラブルシューティング イベントを把握できます。 これらのクエリを使用して、デバイスがトラブルシューティング モードのときにアラートを生成する [検出ルールを作成](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules) できます。

#### 特定のデバイスのトラブルシューティング イベントを取得する

次のクエリを使用して、それぞれの行をコメントアウトして `deviceId` または `deviceName` で検索できます。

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

現在トラブルシューティング モードになっているデバイスは、次のクエリを使用して見つけることができます。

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

次のクエリを使用して、デバイスのトラブルシューティング モード インスタンスの数を確認できます。

```kusto
DeviceEvents
| where ActionType == "AntivirusTroubleshootModeEvent"
| extend _tsmodeproperties = parse_json(AdditionalFields)
| where Timestamp > ago(30d)  // choose the date range you want
| where _tsmodeproperties.TroubleshootingStateChangeReason contains "started"
| summarize (Timestamp, ReportId)=arg_max(Timestamp, ReportId), count() by DeviceId
| sort by count_
```

#### 総件数

次のクエリを使用して、トラブルシューティング モード インスタンスの合計数を把握できます。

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

### トラブルシューティング モードに関する問題

トラブルシューティング モードを有効にできない場合は、ターゲット Mac で次のトラブルシューティング手順を実行します。

- 次のコマンドを実行して、アプリのバージョンを確認します。

    ```terminal
    mdatp health --field app_version
    ```

    前述のように、プラットフォーム更新プログラムのバージョンが 101.23122.0005 以降である必要があります。
- 次のコマンドを実行して、デバイスが登録され、アクティブであることを確認します。

    ```terminal
    mdatp health --field edr_machine_id
    
    mdatp connectivity test
    ```

    すべてのエンドポイントに **[OK] が**表示されます。
- 次のコマンドを実行して、構成ソースを確認します。

    ```terminal
    mdatp health --field managed_by
    ```

    **MDE** は Microsoft Defender for Endpoint アタッチを示し、優先されます。 **MEM** は、Microsoft Intuneまたは Apple Jamf を示します。
- 必要なプロファイル パスを検証します。

    - /Library/Preferences/com.microsoft.mdeattach.plist
    - /Library/Managed Preferences/com.microsoft.wdav\*.plist

ログ記録を昇格して診断を収集するには、次のコマンドを実行し、トラブルシューティング モードをもう一度有効にしてみてください。

```terminal

sudo mdatp log level set --level debug

sudo mdatp diagnostic create

sudo mdatp log level set --level info
```

### 推奨されるコンテンツ

- [Mac 向け Microsoft Defender XDR for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Microsoft Defender XDR for Endpoint と Microsoft Defender XDR for Cloud Apps の統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)
- [Microsoft Edge の革新的な機能について知る](https://www.microsoft.com/edge/features?form=MW00UY)
- [ネットワークを保護する](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection)
- [ネットワーク保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)
- [Web 保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview)
- [インジケーターの作成](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)
- [Web コンテンツ フィルタリング](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-troubleshoot-netext-mde"} -->
## macOS上のMicrosoft Defender for Endpoint NetExtのトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-troubleshoot-netext-mde
- Service: defender-endpoint / macos
- Article date: 2026-09-18
- Summary: macOSデバイスのネットワーク遅延を調査するために、Microsoft Defender for Endpointのネットワーク拡張機能を一時的に無効化・復元してください。

Microsoft Defender for Endpointネットワーク拡張(NetExt)は、ネットワーク保護、ウェブコンテンツフィルタリング、カスタムインジケーター、ネットワークイベント、Microsoft Defender for Cloud Appsの統合を調査します。 ネットワーク遅延に寄与しているかどうかを確認するために、少数のテストデバイスでNetExtを一時的に無効化します。

NetExtを無効にすると、これらの機能が提供するネットワーク検査や強制がなくなります。 テスト後すぐにネットワーク拡張を復元してください。 影響を受ける機能の詳細については、 [macOSのネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-macos)をご覧ください。

### ネットワークレイテンシの症状を特定する

macOSデバイスが予期せぬネットワーク遅延が発生する場合は、以下のような作業中にこのトラブルシューティングプロセスをご利用ください。

- ウェブサイトを閲覧すること。
- ネットワーク経由でファイルをコピーすること。
- チャット、通話、ミーティングのアプリケーションを使います。

NetExtを無効にする前に、デバイスが[macOSのDefender for Endpointの前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)を満たし、対応済みの製品バージョンを使用していることを確認してください。 仮想プライベートネットワーク(VPN)、プロキシ、ファイアウォール、コンテンツフィルタリングソフトウェアなど、パフォーマンスに影響を与える可能性のある他のネットワークコンポーネントも調査してください。

### ネットワーク拡張を一時的に無効にしてください

ネットワークフィルタープロファイルの管理方法に合った方法を選択してください:

- Microsoft Intune。
- Jamf Proです。
- 手動設定。

Important

この試験は対象機器に限定し、実技試験期間は最短にしてください。 `netfilter.mobileconfig`を展開するネットワークフィルタープロファイルや、`com.microsoft.wdav.netext`用の同等の`com.apple.webcontent-filter`ペイロードのみを除外してください。 システム拡張承認、フルディスクアクセス、オンボーディング、ウイルス対策、その他のDefenderプロファイルを除外しないでください。

### Microsoft IntuneでNetExtを一時的に無効化する

>
> Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

この手続きはhttps://intune.microsoft.comのMicrosoft Intune管理センターを利用します。

一時的なデバイスグループを作成し、そのグループをDefenderのネットワークフィルタープロファイルから除外します:

#### 一時デバイスグループを作成する

1. 「[グループ追加」に従って、Microsoft Intuneのユーザーやデバイスを整理](https://learn.microsoft.com/ja-jp/intune/fundamentals/tenant-administration/add-groups)し、`Devices with NetExt disabled`という名前の割り当てられたセキュリティグループを作成します。
2. グループには影響を受けたmacOSデバイスのみを追加してください。

#### ネットワークフィルタープロファイルからグループを除外する

1. **デバイス |**Microsoft Intune管理センターの設定ページで[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/~/configuration](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/%7E/configuration)、Defenderネットワークフィルターを展開するプロファイルを選択してください。 プロフィールは `NetFilter-prod-macOS-Default-MDE`と名付けられるかもしれません。
2. **プロパティを開き**、割り当てを**編集します。**
3. **除外グループ**の下に`Devices with NetExt disabled`を追加してください。
4. [ **確認と保存]** を選択し、[保存] を選択 **します**。

プロファイル除外の詳細については、「[Microsoft Intuneのデバイスプロファイルを割り当て](https://learn.microsoft.com/ja-jp/intune/device-configuration/assign-device-profile)る」をご覧ください。

#### デバイスの同期とテスト

影響を受けたデバイスが更新されたプロファイル割り当てを受け取るのを待ちましょう。 ネットワークフィルタープロファイルがインストールされていないことを確認し、その後レイテンシーを再現しようとします。

### Jamf ProでNetExtを一時的に無効にする

>
> Jamf Proは別のサードパーティ製品で、Defender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていません。 Jamf Proを使用するには、組織内で別のJamf Proサブスクリプションが必要です。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。 もし御社でJamf Proを使用していない場合は、この記事の別の設定方法を使ってください。

現在のJamf Proの指示を使って [、静的グループを作成し](https://learn.jamf.com/r/jamf-pro-documentation-current/Creating_a_Static_Group) 、 [コンピュータ構成プロファイルのスコープを編集](https://learn.jamf.com/r/jamf-pro-documentation-current/Editing_the_Settings_or_Scope_of_a_Configuration_Profile_macOS)してください:

1. `Devices with NetExt disabled`という静的コンピュータグループを作成し、NetExtを一時的に無効にしたいデバイスを追加します。
2. Defenderネットワークフィルターを展開する設定プロファイルの範囲を編集してください。
3. `Devices with NetExt disabled`を除外されたコンピュータグループとして追加してください。

Jamf Proが更新されたプロファイルスコープを展開した後、問題を再現しようと試みてください。

### NetExtを一時的に手動で無効にしてください

この方法は、管理されていないテストデバイスや、MDMソリューションがローカル変更を防止できない場合にのみ使用してください。

1. macOSデバイスでは「 **システム設定」**を開きます。
2. **「一般**」を選択し、「**ログイン項目と内線」**を選択し、「**ネットワーク内線**」を開きます。 製品やmacOSバージョンによって、リストには以下が含まれます:

    - **Microsoft Defender**
    - **Microsoft Defender ネットワーク拡張**
3. **Microsoft Defender Network Extension**をオフにしてください。
4. macOSが求めたら管理者として認証し **、OK**を選択してください。
5. macOSに以下のメッセージが表示された場合、 **OK**を選択してください:

    ```console
    Note: Disabling the system extension will make sure that it will not be launched after reboot, but it does not guarantee that it will be terminated immediately.
    ```
6. **「完了」**を選択し、問題を再現しようとします。

### ネットワーク拡張を復元してください

テスト終了後、無効化によって遅延が変わるかどうかに関わらず、すぐにNetExtを復元してください:

- **Microsoft Intune**:デバイスを`Devices with NetExt disabled`から削除するか、ネットワークフィルタープロファイルの除外からグループを削除します。 プロファイルがデバイスに割り当てられているか確認し、その後デバイスを同期させます。
- **Jamf Pro**:デバイスを一時的な静的グループから削除するか、ネットワークフィルタープロファイルの除外からグループを削除します。 Jamf Proのチェックインをトリガーしてプロファイルを再度展開します。
- **手動設定**:**macOSのシステム設定**で**ネットワーク拡張**に戻り、**Microsoft Defenderネットワーク拡張**をオンにしてください。

ネットワーク拡張機能がインストールされ有効になっているか確認してください:

```bash
mdatp health --details system_extensions
```

ネットワーク保護が有効であれば、その状態が `started`であることを確認してください:

```bash
mdatp health --field network_protection_status
```

ネットワーク拡張が健康状態に戻らない場合は、「[macOSのMicrosoft Defender for Endpointシステム拡張のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-sys-ext)」を参照してください。

### フィードバックを送信

NetExtを無効にすることで遅延が解決または変化する場合は、拡張を復元する前に診断データを収集してください。 Defenderアプリからフィードバックを送信するには、「**ヘルプ」**を開き、「**フィードバックを送信**」を選択してください。

https://security.microsoft.comのMicrosoft Defenderポータルで「**フィードバックを贈る**」を選択してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mac-updates"} -->
## macOS でMicrosoft Defender for Endpointの更新プログラムをデプロイする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mac-updates
- Service: defender-endpoint / macos
- Article date: 2026-09-18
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
