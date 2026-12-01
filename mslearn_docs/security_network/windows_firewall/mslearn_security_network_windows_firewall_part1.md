# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Windows ファイアウォール・ネットワークセキュリティ (part 1)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 33

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/5g-and-esim"} -->
## 5G と eSIM

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/5g-and-esim
- Service: windows-client / itpro-security
- Article date: 2026-11-03
- Summary: 5G と eSIM

### 5G と eSIM の概要

5G ネットワークは、前世代のセルラー プロトコルと比較して、より強力な暗号化と優れたネットワーク セグメンテーションを使用します。 Wi-Fiとは異なり、5Gアクセスは常に相互認証を使用します。 このデバイスには、アクセス資格情報を保存するEAL4認定のeSIMが物理的に埋め込まれているため、攻撃者による改ざんがはるかに困難になります。 5G と eSIM を組み合わせることで、セキュリティの強力な基盤が提供されます。

#### 詳細情報

- [ダウンロード サーバーの eSIM 構成](https://learn.microsoft.com/ja-jp/mem/intune/configuration/esim-device-configuration-download-server)
- [ダウンロード サーバーの eSIM 構成](https://learn.microsoft.com/ja-jp/intune/intune-service/configuration/esim-device-configuration-download-server)
- [eUICCs CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/euiccs-csp)
- [携帯データネットワーク接続に eSIM を使用する](https://support.microsoft.com/help/4020763/windows-10-use-esim-for-cellular-data)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/bluetooth-protection"} -->
## Bluetooth保護

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/bluetooth-protection
- Service: windows-client / itpro-security
- Article date: 2026-11-03
- Summary: Windows 11 に接続されている Bluetooth デバイスの数は増加し続けています。

### Bluetooth保護の概要

Windows 11 に接続されている Bluetooth デバイスの数は増加し続けています。 Windows ユーザーは、Bluetooth ヘッドセット、マウス、キーボード、その他のアクセサリを接続して、ストリーミング、生産性、ゲームを楽しむことで、毎日の PC エクスペリエンスを向上させます。 Windows では、クラシック接続と LE セキュア接続、セキュア シンプル ペアリング、クラシックと LE レガシー ペアリングなど、すべての標準の Bluetooth ペアリング プロトコルがサポートされています。 Windows では、ホスト ベースの LE プライバシーも実装されます。 Windows Update は、Bluetooth Special Interest Group (SIG) および Standard Vulnerability Reports に準拠した OS とドライバーのセキュリティ機能を最新の状態に保ち、Bluetooth コア業界標準で要求される問題を超える問題をユーザーに提供するのに役立ちます。 マイクロソフトは、Bluetooth アクセサリのファームウェアとソフトウェアを最新の状態に保つことを強くお勧めします。

IT マネージド環境には、構成サービス プロバイダー、グループ ポリシー、PowerShell を介して使用できる多くのポリシー設定があります。 これらの設定は、Microsoft Intune^[\[3\]](https://learn.microsoft.com/ja-jp/windows/security/overview#references)^ などのデバイス管理ソリューションを使用して管理できます。 organization のセキュリティ ニーズをサポートしながら、Bluetooth テクノロジを使用するように Windows を構成できます。 たとえば、ファイル転送をブロックしながら入力とオーディオを許可したり、暗号化標準を強制したり、Windows の検出可能性を制限したり、最も機密性の高い環境で Bluetooth を完全に無効にしたりすることもできます。

- [ポリシー CSP - Bluetooth](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-bluetooth)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/dns-security"} -->
## ドメイン ネーム システム (DNS) のセキュリティ

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/dns-security
- Service: windows-client / itpro-security
- Article date: 2026-11-03
- Summary: Windows 11 では、Windows DNS クライアントは、2 つの暗号化された DNS プロトコルである DNS over HTTPS と DNS over TLS をサポートしています。

### ドメイン ネーム システム (DNS) セキュリティの概要

Windows 11 では、Windows DNS クライアントは、2 つの暗号化された DNS プロトコルである DNS [over HTTPS](https://techcommunity.microsoft.com/blog/networkingblog/windows-insiders-gain-new-dns-over-https-controls/2494644) と [DNS over TLS](https://techcommunity.microsoft.com/blog/networkingblog/dns-over-tls-available-to-windows-insiders/3565859) をサポートします。 これにより、管理者は、閲覧行動をログする受動的な監視者であろうと、クライアントを悪意のあるサイトにリダイレクトしようとする積極的な攻撃者であろうと、パス上の攻撃者から名前クエリを確実に保護できます。 ネットワーク境界に信頼が設定されていないゼロ トラスト モデルでは、信頼できる名前リゾルバーへのセキュリティで保護された接続が必要です。

Windows 11 には、DNS over HTTPS の動作を構成するためのグループ ポリシーとプログラムによる制御が用意されています。 その結果、IT 管理者は既存のセキュリティを拡張して、ゼロ トラストなどの新しいモデルを採用できます。 IT 管理者は、DNS over HTTPS プロトコルを強制的に適用して、安全でない DNS を使用するデバイスがネットワーク リソースに接続できないようにすることができます。 IT 管理者は、ネットワーク エッジ アプライアンスがプレーンテキストの DNS トラフィックを検査するために信頼されているレガシ展開で、DNS over HTTPS または DNS over TLS を使用しないオプションもあります。 既定では、Windows 11 は、リゾルバーが暗号化された DNS を使用するローカル管理者に従います。

DNS 暗号化のサポートは、名前解決ポリシー テーブル (NRPT)、システム Hosts ファイル、ネットワーク アダプターまたはネットワーク プロファイルごとに指定されたリゾルバーなどの既存の Windows DNS 構成と統合されます。 この統合により、Windows 11 は強化された DNS セキュリティの利点が既存の DNS 制御メカニズムを低下させないようにすることができます。

#### 詳細情報

- [ゼロ トラスト DNS](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/zero-trust-dns/)
- [HTTPS 経由のセキュリティで保護された DNS クライアント](https://learn.microsoft.com/ja-jp/windows-server/networking/dns/doh-client-support)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/smb-file-services"} -->
## サーバー メッセージ ブロック (SMB) ファイル サービス

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/smb-file-services
- Service: windows-client / itpro-security
- Article date: 2026-11-03
- Summary: サーバー メッセージ ブロック (SMB) とファイル サービスは、商用および公共部門のエコシステムで最も一般的な Windows ワークロードです。

### サーバー メッセージ ブロック (SMB) ファイル サービスの概要

サーバー メッセージ ブロック (SMB) とファイル サービスは、商用および公共部門のエコシステムで最も一般的な Windows ワークロードです。 ユーザーとアプリケーションは、あらゆる規模の組織を実行するファイルにアクセスするために SMB に依存しています。

Windows 11 には、AES-256 SMB 暗号化、高速 SMB 署名、リモート ディレクトリ メモリ アクセス (RDMA) ネットワーク暗号化、信頼されていないネットワーク用の SMB over QUIC など、今日の脅威に対応するための重要なセキュリティ更新プログラムが導入されています。

最近のセキュリティ オプションには、既定での必須 SMB 署名、NTLM ブロック、認証レート制限、およびその他のいくつかの機能強化があります。

#### 詳細情報

- [Windows および Windows Server の SMB 機能](https://learn.microsoft.com/ja-jp/windows-server/storage/file-server/smb-feature-descriptions)
- [Windows 11 バージョン 24H2 でのサーバー メッセージ ブロック (SMB) プロトコルの変更](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-11-version-24h2#server-message-block-smb-protocol-changes)
- [SMB 3 プロトコルを使用したファイル共有](https://learn.microsoft.com/ja-jp/windows-server/storage/file-server/file-server-smb-overview)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/transport-layer-security"} -->
## トランスポート層セキュリティ (TLS)

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/transport-layer-security
- Service: windows-client / itpro-security
- Article date: 2026-11-03
- Summary: トランスポート層セキュリティ (TLS) は、転送中のデータを暗号化するセキュリティ プロトコルです。

### トランスポート層セキュリティ (TLS) の概要

トランスポート層セキュリティ (TLS) は、転送中のデータを暗号化するセキュリティ プロトコルです。 2 つのエンドポイント間にセキュリティで保護された通信チャネルを提供するのに役立ちます。 Windows では、最新のプロトコル バージョンと強力な暗号スイートが既定で有効になります。 サーバー セキュリティを強化するためのクライアント認証やアプリケーションのパフォーマンスを向上させるためのセッションの再開など、拡張機能の完全なスイートを提供します。 TLS 1.3 はプロトコルの最新バージョンであり、Windows では既定で有効になっています。 このバージョンでは、古い暗号化アルゴリズムが削除され、古いバージョンよりもセキュリティが強化され、TLS ハンドシェイクを可能な限り暗号化することを目的としています。 ハンドシェイクは、接続あたりのラウンド トリップが平均 1 回減り、パフォーマンスが向上します。 完全な前方機密性を提供し、運用上のリスクを軽減する強力な暗号スイートのみをサポートします。 TLS 1.3 を使用すると、暗号化されたオンライン接続のプライバシーが向上し、待機時間が短縮されます。 接続のいずれかの側にあるクライアントまたはサーバー アプリケーションが TLS 1.3 をサポートしていない場合、接続は TLS 1.2 にフォールバックします。 Windows は、UDP 通信に最新のデータグラム トランスポート層セキュリティ (DTLS) 1.2 を使用します。

#### 詳細情報

- [TLS/SSL の概要 (Schannel SSP)](https://learn.microsoft.com/ja-jp/windows-server/security/tls/tls-ssl-schannel-ssp-overview)
- [TLS 1.0 と TLS 1.1 が Windows で間もなく無効になります](https://techcommunity.microsoft.com/blog/windows-itpro-blog/tls-1-0-and-tls-1-1-soon-to-be-disabled-in-windows/3887947)
- [TLS/SSL (Schannel SSP) のプロトコル](https://learn.microsoft.com/ja-jp/windows/win32/secauthn/protocols-in-tls-ssl--schannel-ssp-)
- [Windows での TLS 1.0 および TLS 1.1 の非推奨](https://learn.microsoft.com/ja-jp/windows/win32/secauthn/tls-10-11-deprecation-in-windows)
- [Windows 11 バージョン 24H2、Windows Server 2025 以降 - Win32 アプリでサポートされている TLS グループ](https://learn.microsoft.com/ja-jp/windows/win32/secauthn/tls-supported-groups-in-windows-11-24h2-and-later)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/vpn/how-to-configure-diffie-hellman-protocol-over-ikev2-vpn-connections"} -->
## IKEv2 VPN 接続の暗号化設定を構成する方法

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/how-to-configure-diffie-hellman-protocol-over-ikev2-vpn-connections
- Service: windows-client / itpro-security
- Article date: 2025-01-27
- Summary: VPN コマンドレットを実行して接続をセキュリティで保護することで、VPN サーバーとクライアントの IKEv2 暗号化設定を更新する方法について説明します。

IKEv2 VPN 接続では、IKEv2 暗号化設定の既定の設定は次のとおりです。

- 暗号化アルゴリズム: DES3
- 整合性、ハッシュ アルゴリズム: SHA1
- Diffie Hellman グループ (キー サイズ): DH2

これらの設定は、IKE 交換ではセキュリティで保護されません。

この接続をセキュリティで保護するには、VPN コマンドレットを実行して、VPN サーバーとクライアントの構成を更新します。

### VPN サーバー

Windows Server 2012 R2 以降を実行する VPN サーバーの場合、[Set-VpnServerConfiguration](https://learn.microsoft.com/ja-jp/powershell/module/remoteaccess/set-vpnserverconfiguration?view=win10-ps&preserve-view=true) を実行してトンネルの種類を構成します。 これらの設定は、すべての IKEv2 VPN 接続に対して有効です。

```powershell
Set-VpnServerConfiguration -TunnelType IKEv2 -CustomPolicy
```

以前のバージョンの Windows Server で、 [Set-VpnServerIPsecConfiguration](https://learn.microsoft.com/ja-jp/previous-versions/windows/powershell-scripting/hh918373%28v=wps.620%29) を実行します。 がありませんの`Set-VpnServerIPsecConfiguration``-TunnelType`で、構成はサーバー上のすべてのトンネルの種類に適用されます。

```powershell
Set-VpnServerIPsecConfiguration -CustomPolicy
```

### VPN クライアント

VPN クライアントでは、各 VPN 接続を構成する必要があります。 たとえば、[Set-VpnConnectionIPsecConfiguration (バージョン 4.0)](https://learn.microsoft.com/ja-jp/powershell/module/vpnclient/set-vpnconnectionipsecconfiguration?view=win10-ps&preserve-view=true) を実行し、接続の名前を指定します。

```powershell
Set-VpnConnectionIPsecConfiguration -ConnectionName <String>
```

### IKEv2 暗号化設定の例

次のコマンドは、IKEv2 暗号化設定を 次のように構成します。

- 暗号化アルゴリズム: AES128
- 整合性、ハッシュ アルゴリズム: SHA256
- Diffie Hellman グループ (キー サイズ): DH14

#### IKEv2 VPN Server

```powershell
Set-VpnServerConfiguration -TunnelType IKEv2 -CustomPolicy -AuthenticationTransformConstants SHA256128 -CipherTransformConstants AES128 -DHGroup Group14 -EncryptionMethod AES128 -IntegrityCheckMethod SHA256 -PFSgroup PFS2048 -SALifeTimeSeconds 28800 -MMSALifeTimeSeconds 86400 -SADataSizeForRenegotiationKilobytes 1024000
restart-service RemoteAccess -PassThru
```

既定の IKEv2 設定に戻す必要がある場合は、次のコマンドを使用します。

```powershell
Set-VpnServerConfiguration -TunnelType IKEv2 -RevertToDefault
restart-service RemoteAccess -PassThru
```

#### IKEv2 VPN クライアント

```powershell
Set-VpnConnectionIPsecConfiguration -ConnectionName <String - your VPN connection name> -AuthenticationTransformConstants SHA256128 -CipherTransformConstants AES128 -DHGroup Group14 -EncryptionMethod AES128 -IntegrityCheckMethod SHA256 -PfsGroup PFS2048 -Force
```

既定の IKEv2 設定に戻す必要がある場合は、次のコマンドを使用します。

```powershell
Set-VpnConnectionIPsecConfiguration -ConnectionName <String - your VPN connection name> -RevertToDefault -Force
```

ヒント

すべてのユーザー VPN 接続または Device Tunnel を構成する場合は、コマンドで `Set-VpnConnectionIPsecConfiguration` パラメーターを`-AllUserConnection`使用する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/vpn/how-to-use-single-sign-on-sso-over-vpn-and-wi-fi-connections"} -->
## VPN と Wi-Fi 接続でシングル サインオン (SSO) を使用する方法

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/how-to-use-single-sign-on-sso-over-vpn-and-wi-fi-connections
- Service: windows-client / itpro-security
- Article date: 2025-01-27
- Summary: WiFi または VPN 接続経由でオンプレミス ドメイン リソースへのシングル サインオン (SSO) を有効にする要件について説明します。

この記事では、Wi-Fi または VPN 接続を介してオンプレミス ドメイン リソースへのシングル サインオン (SSO) を有効にする要件について説明します。 通常、次のシナリオが使用されます。

- Wi-Fi または VPN を使用してネットワークに接続する
- Wi-Fi 認証または VPN 認証に資格情報を使用して、ドメインの資格情報の入力を求めることなく、ドメイン リソースへのアクセス要求も認証します

たとえば、企業ネットワークに接続し、Windows 統合認証を必要とする内部 Web サイトにアクセスします。

接続認証に使用される資格情報は、**ログオン セッション**の既定の資格情報として *Credential Manager* に配置されます。 Credential Manager には、特定のドメイン リソースに使用できる資格情報が格納されます。 これらは、リソースのターゲット名に基づいています。

- VPN の場合、VPN スタックは資格情報をセッションの**既定値**として保存します
- Wi-Fi の場合、拡張認証プロトコル (EAP) はサポートを提供します

資格情報は、 *セッション*資格情報として Credential Manager に配置されます。

- *セッション資格情報*は、現在のユーザー セッションに対して有効であることを意味します
- Wi-Fi または VPN 接続が切断されると、資格情報がクリーンアップされます

注

バージョン 21H2 以降のWindows 10では、*セッション資格情報*は Credential Manager に表示されません。

たとえば、Microsoft Edge を使用しているユーザーがドメイン リソースにアクセスしようとすると、Microsoft Edge には適切なエンタープライズ認証機能があります。 これにより、 [WinInet](https://learn.microsoft.com/ja-jp/windows/win32/wininet/wininet-reference) は資格情報マネージャーから取得した資格情報を、要求している SSP に解放できます。 エンタープライズ認証機能の詳細については、「アプリ機能の [宣言](https://learn.microsoft.com/ja-jp/windows/uwp/packaging/app-capability-declarations)」を参照してください。

ローカル セキュリティ機関は、デバイス アプリケーションを調べて、適切な機能があるかどうかを判断します。 これには、ユニバーサル Windows プラットフォーム (UWP) アプリケーションなどの項目が含まれます。 アプリが UWP でない場合は関係ありません。 ただし、アプリケーションが UWP アプリの場合は、エンタープライズ認証のデバイス機能で評価されます。 その機能があり、アクセスしようとしているリソースがインターネット オプション (ZoneMap) のイントラネット ゾーンにある場合は、資格情報が解放されます。 この動作は、信頼されていないサード パーティによって資格情報が誤用されるのを防ぐのに役立ちます。

### イントラネット ゾーン

イントラネット ゾーンの場合、既定では、 などの `http://finance`単一ラベル名のみが許可されます。 アクセスする必要があるリソースに複数のドメイン ラベルがある場合の回避策は、 [Registry CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/registry-csp) を使用することです。

#### ZoneMap の設定

ZoneMap は、MDM を使用して設定できるレジストリを使用して制御されます。 既定では、 などの `http://finance` 単一ラベル名は既にイントラネット ゾーンに存在します。 などの `http://finance.net`複数ラベル名の場合は、ZoneMap を更新する必要があります。

### MDM ポリシー

OMA URI の例:

`./Vendor/MSFT/Registry/HKU/S-1-5-21-2702878673-795188819-444038987-2781/Software/Microsoft/Windows/CurrentVersion/Internet%20Settings/ZoneMap/Domains/<domain name>` は、 `Integer` デバイスから SSO を開始するドメインごとに の値 `1` として指定します。 これにより、指定したドメインが Microsoft Edge ブラウザーのイントラネット ゾーンに追加されます。

### 資格情報の要件

VPN の場合、認証後に次の種類の資格情報が資格情報マネージャーに追加されます。

- ユーザー名とパスワード
- 証明書ベースの認証:
    - TPM キー ストレージ プロバイダー (KSP) 証明書
    - ソフトウェア キー ストレージ プロバイダー (KSP) 証明書
    - スマート カード証明書
    - 証明書のWindows Hello for Business

ユーザー名には、接続 (VPN または WiFi) 経由で到達できるドメインも含める必要があります。

### ユーザー証明書テンプレート

資格情報が証明書ベースの場合は、次の表の要素を証明書テンプレート用に構成して、Kerberos クライアント認証にも使用できるようにする必要があります。

| Template 要素 | 構成 |
| --- | --- |
| SubjectName | SubjectAlternativeName にドメイン コントローラーを見つけるために必要な完全修飾 UPN がない場合に、識別名のドメイン コンポーネントが内部 DNS 名前空間を反映するユーザーの識別名 (DN)。 この要件は、ドメイン コントローラーを確実に配置できるため、マルチフォレスト環境に関連します。 |
| SubjectAlternativeName | ユーザーの UPN のドメイン名コンポーネントが組織の内部ドメインの DNS 名前空間と一致するユーザーの完全修飾 UPN。 この要件は、ドメイン コントローラーを見つけるために SubjectName に DN が必要ない場合にドメイン コントローラーを配置できるため、マルチフォレスト環境に関連します。 |
| キー ストレージ プロバイダー (KSP) | デバイスがMicrosoft Entra IDに参加している場合は、個別の SSO 証明書が使用されます。 |
| EnhancedKeyUsage | 次の 1 つ以上の EKU が必要です。 <br>- クライアント認証 (VPN の場合)<br>- EAP フィルタリング OID (Windows Hello for Business用)<br>- SmartCardLogon (Microsoft Entra参加済みデバイスの場合)<br><br>ドメイン コントローラーでスマート カード EKU が必要な場合は、次のいずれかを実行します。<br>- SmartCardLogon<br>- id-pkinit-KPClientAuth (1.3.6.1.5.2.3.4)<br><br>または次の手順を実行してください。<br>- TLS/SSL クライアント認証 (1.3.6.1.5.5.7.3.2) |

### NDES サーバーの構成

受信 SCEP 要求を使用する正しいテンプレートにマップできるように、NDES サーバーを構成する必要があります。 詳細については、「 [SCEP の証明書インフラストラクチャを構成する](https://learn.microsoft.com/ja-jp/mem/intune/protect/certificates-scep-configure)」を参照してください。

### Active Directory の要件

認証を成功させるためには、ネットワーク インターフェイス経由で DNS サーバーとドメイン コントローラーへの IP 接続が必要です。

ドメイン コントローラーには、クライアントがドメイン コントローラーとして信頼するための適切な KDC 証明書が必要です。 電話はドメインに参加していないため、KDC の証明書のルート CA はサード パーティのルート CA またはスマート カード信頼されたルート ストアに存在する必要があります。

ドメイン コントローラーは、更新された *KDC 証明書テンプレート* Kerberos 認証に基づいて証明書を使用している必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/vpn/vpn-authentication"} -->
## VPN 認証オプション

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-authentication
- Service: windows-client / itpro-security
- Article date: 2025-01-27
- Summary: ユーザー名/パスワードと証明書ベースの方法を使用してセキュリティで保護された認証を提供するために、WINDOWS が VPN でサポートする EAP 認証方法について説明します。

安全性が低い以前のパスワード ベースの認証方法 (使用しないことをお勧めします) に加えて、組み込みの VPN ソリューションでは、拡張認証プロトコル (EAP) を利用することで、ユーザー名とパスワード、および証明書ベースの方法を使用した、安全な認証が実現されます。 組み込みの VPN の種類 (IKEv2、L2TP、PPTP、自動) を選んでいる場合は、EAP ベースの認証を構成するだけです。

Windows では、さまざまな EAP 認証方法サポートされています。

- EAP-Microsoft チャレンジ ハンドシェイク認証プロトコル バージョン 2 (EAP-MSCHAPv2):

    - ユーザー名とパスワードの認証
    - Winlogon 資格情報 - コンピューター サインイン資格情報を使用した認証を指定できます
- EAP-Transport 層セキュリティ (EAP-TLS):

    - 次の種類の証明書認証をサポートします。

        - ソフトウェア キー記憶域プロバイダー (KSP) 内のキーを含む証明書
        - トラステッド プラットフォーム モジュール (TPM) KSP 内のキーを含む証明書
        - スマート カード証明書
        - Windows Hello for Business 証明書
    - 証明書のフィルター処理:

        - 証明書のフィルター処理を有効にして、認証に使用する特定の証明書を検索できます
        - フィルター処理には、発行者ベースまたは拡張キー使用量 (EKU) ベースを使用できます
    - サーバー検証 - TLS を使用して、サーバー検証をオンまたはオフに切り替えることができます。

        - サーバー名 - 検証するサーバーを指定します
        - サーバー証明書 - サーバーを検証するための信頼されたルート証明書です
        - 通知 - サーバーに対する信頼の可否を問い合わせる通知をユーザーに表示する必要があるかどうかを指定します
- [保護された拡張認証プロトコル (PEAP)](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc754179%28v=ws.11%29):

    - サーバー検証 - PEAP を使用すると、サーバーの検証をオンまたはオフに切り替えることができます。

        - サーバー名 - 検証するサーバーを指定します
        - サーバー証明書 - サーバーを検証するための信頼されたルート証明書です
        - 通知 - サーバーに対する信頼の可否を問い合わせる通知をユーザーに表示する必要があるかどうかを指定します
    - 内部メソッド - 外部メソッドは内部にセキュリティで保護されたトンネルを作成し、内部メソッドを使用して認証を完了します。

        - EAP-MSCHAPv2
        - EAP-TLS
    - 高速再接続: クライアントによる認証要求と、ネットワーク ポリシー サーバー (NPS) または他のリモート認証ダイヤルイン ユーザー サービス (RADIUS) サーバーからの応答との間の間隔が短くなります。 これにより、クライアントとサーバーの両方で必要となるリソースが減少し、ユーザーに対して資格情報を要求する回数が最小限に抑えられます。
    - [暗号化バインド](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-peap/757a16c7-0826-4ba9-bb71-8c3f1339e937): PEAP フェーズ 1 キー マテリアル (**トンネル キー**) と PEAP フェーズ 2 の内部 EAP メソッド キー マテリアル (**内部セッション キー**) から値を派生および交換することで、2 つの認証が同じ 2 つのエンティティ (PEAP ピアと PEAP サーバー) で終了することを証明できます。 このプロセスは "暗号化バインド" と呼ばれ、PEAP ネゴシエーションを "Man in the Middle" 攻撃から保護するために使用されます。
- トンネリングされたトランスポート層セキュリティ (TTLS)

    - 内部メソッド
        - 非 EAP
            - パスワード認証プロトコル (PAP)
            - CHAP
            - MSCHAP
            - MSCHAPv2
        - EAP
            - MSCHAPv2
            - TLS
    - サーバー検証: TTLS では、サーバーを検証する必要があります。 以下を構成できます。
        - サーバー名
        - サーバー証明書用の信頼されたルート証明書
        - サーバー検証の通知を使用するかどうか

UWP VPN プラグインでは、アプリ ベンダーが、使用される認証方法を制御します。 次の種類の資格情報を使用できます。

- スマート カード
- 証明書
- Windows Hello for Business
- ユーザー名とパスワード
- ワンタイム パスワード
- カスタムの資格情報の種類

### 認証設定の構成

EAP XML 構成のネットワーク アクセスについては、 [EAP 構成](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/eap-configuration) と [拡張認証プロトコル (EAP)](https://learn.microsoft.com/ja-jp/windows-server/networking/technologies/extensible-authentication-protocol/network-access) に関するページを参照してください。

注

Windows Hello for Business の認証を構成するには、「[EAP 構成](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/eap-configuration)」の手順に従って、スマート カード証明書を作成してください。 [詳細については、「Windows Hello for Business」を参照してください](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/)。

次の図は、Microsoft Intune VPN プロファイルでの EAP XML のフィールドを示しています。 EAP XML フィールドは、組み込みの接続の種類 (自動、IKEv2、L2TP、PPTP) を選んだ場合にのみ表示されます。

[Image: Intune プロファイルでの EAP XML 構成を示すスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/vpn/vpn-auto-trigger-profile"} -->
## VPN 自動トリガー プロファイル オプション

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-auto-trigger-profile
- Service: windows-client / itpro-security
- Article date: 2025-01-27
- Summary: 自動トリガーされた VPN プロファイル オプションを使用すると、WINDOWS は IT 管理者が定義した規則に基づいて VPN 接続を自動的に確立できます。 VPN 接続用に作成できる自動トリガー規則の種類について説明します。

Windows では、さまざまな機能を使用して VPN を自動トリガーできるため、必要なリソースにアクセスするために VPN が必要な場合にユーザーが手動で接続することを回避できます。 自動トリガーの規則には、次の 3 つの種類があります。

- アプリケーション トリガー
- 名前ベースのトリガー
- 常にオン

注

**AppData** の**フォルダー リダイレクト**が有効になっている場合、自動トリガー VPN 接続は機能しません。 AppData のフォルダー リダイレクトを無効にするか、自動トリガーされた VPN プロファイルを SYSTEM コンテキストに展開する必要があります。これにより、 *rasphone.pbk* ファイルが格納されている場所へのパスが変更されます。

### アプリケーション トリガー

VPN プロファイルは、特定のアプリケーションの実行時に自動的に接続するように構成できます。

- VPN 接続をトリガーするようにデスクトップ アプリまたは ユニバーサル Windows プラットフォーム (UWP) アプリを構成できます
- アプリごとの VPN を構成し、各アプリのトラフィック 規則を指定できます

注

デスクトップ アプリのアプリ ID は、ファイル パスです。 UWP アプリのアプリ ID は、パッケージ ファミリ名です。

[アプリごとの VPN 構成用にパッケージ ファミリー名 (PFN) を検索する](https://learn.microsoft.com/ja-jp/mem/configmgr/protect/deploy-use/find-a-pfn-for-per-app-vpn)

詳細については、「 [トラフィック フィルター](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-security-features#traffic-filters)」を参照してください。

### 名前ベースのトリガー

特定のドメイン名によって VPN 接続がトリガーされるように、ドメイン名ベースの規則を構成することができます。 名前ベースの自動トリガーは、[VPNv2 構成サービス プロバイダー (CSP)](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp) の`VPNv2/<ProfileName>/DomainNameInformationList/dniRowId/AutoTrigger`設定を使用して構成できます。

名前ベースのトリガーには次の 4 種類があります。

- 短い名前: たとえば、 *HRweb* がトリガーとして構成されていて、スタックに *HRweb* の DNS 解決要求が表示された場合、VPN トリガーは
- 完全修飾ドメイン名 (FQDN): たとえば、 *HRweb.corp.contoso.com* がトリガーとして構成されていて、スタックに HRweb.corp.contoso.com の DNS 解決要求 *が*表示された場合、VPN トリガー
- サフィックス: たとえば、 *.corp.contoso.com* がトリガーとして構成されていて、スタックに一致するサフィックス ( *HRweb.corp.contoso.com* など) を持つ DNS 解決要求が表示された場合、VPN トリガーがトリガーされます。 短い名前解決では、VPN トリガーと DNS サーバーが*&lt;ShortName&gt;.corp.contoso.com* に対してクエリされます。
- すべて: 使用すると、すべての DNS 解決によって VPN がトリガーされます

### 常にオン

Always Onは、アクティブな VPN プロファイルが次のトリガーで自動的に接続できるようにする Windows 機能です。

- ユーザー サインイン
- ネットワークの変更
- デバイスの画面がオン

トリガーが発生すると、VPN は接続を試行します。 エラーが発生した場合、またはユーザー入力が必要な場合は、より多くの操作のためにトースト通知が表示されます。

デバイスにAlways Onトリガーを持つ複数のプロファイルがある場合、ユーザーは**[設定] &gt; [ネットワーク & インターネット &gt; VPN &gt;&lt;VPN プロファイル**] でアクティブなプロファイルを指定できます&gt;**[アプリがこの VPN 接続を自動的に使用できるようにする**] チェック ボックスをオンにします。 既定では、MDM で構成された最初のプロファイルが **[アクティブ]** とマークされます。 複数のユーザーが同じ制限を持つデバイス: 1 つのプロファイルのみ、したがって 1 人のユーザーのみがAlways Onトリガーを使用できます。

### ユーザーのAlways On設定を保持する

もう 1 つの Windows 機能は、ユーザーのAlways On設定を保持することです。 ユーザーが手動で [ **自動的に接続** ] チェック ボックスをオフにすると、レジストリ値 *AutoTriggerDisabledProfilesList* にプロファイル名を追加することで、プロファイル名のユーザー設定が記憶されます。

管理ツールが同じプロファイル名を削除または追加し、**AlwaysOn** を **true** に設定した場合、ユーザー設定を維持するために、プロファイル名が次のレジストリ値に存在する場合、Windows はボックスをチェックしません。

**鍵：**`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\RasMan\Config`**価値：**`AutoTriggerDisabledProfilesList`**種類：**`REG_MULTI_SZ`

### 信頼されたネットワークの検出

**信頼されたネットワーク検出**機能は、デバイスが信頼されたネットワーク上にあるときに接続がトリガーされないように VPN を構成します。 信頼されたネットワーク検出を構成するには、DNS サフィックスの一覧を指定する必要があります。 VPN スタックは、物理インターフェイス接続プロファイルのネットワーク名を検証します。一覧で構成されているサフィックスのいずれかに一致し、ネットワークが MDM によってプライベートまたはプロビジョニングされている場合、VPN はトリガーされません。

信頼されたネットワーク検出は、[VPNv2 CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp) の`VPNv2/<ProfileName>/TrustedNetworkDetection`設定を使用して構成できます。

### アプリ トリガー VPN の構成

XML 構成については、「[VPN プロファイル オプション](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-profile-options)」と「[VPNv2 CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp)」をご覧ください。

次の図は、Microsoft Intuneを使用して VPN プロファイル構成ポリシーでアプリを VPN 接続に関連付ける方法を示しています。

[Image: Intuneでの VPN プロファイルの作成: アプリケーション関連付けオプション。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/vpn/vpn-conditional-access"} -->
## VPN および条件付きアクセス

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-conditional-access
- Service: windows-client / itpro-security
- Article date: 2025-01-27
- Summary: VPN クライアントを条件付きアクセス プラットフォームと統合する方法と、接続されているアプリのアクセス規則Microsoft Entra作成する方法について説明します。

VPN クライアントは、クラウド ベースの条件付きアクセス プラットフォームと統合して、リモート クライアント用のデバイス コンプライアンス オプションを提供することができるようになりました。 条件付きアクセスはポリシー ベースの評価エンジンであり、接続されているアプリケーションMicrosoft Entraアクセス規則を作成できます。

注

条件付きアクセスは、P1 または P2 のMicrosoft Entra ID機能です。

デバイス コンプライアンスのために使用される条件付きアクセス プラットフォームのコンポーネントには、次のクラウド ベースのサービスが含まれます。

- [条件付きアクセス フレームワーク](https://learn.microsoft.com/ja-jp/archive/blogs/tip_of_the_day/tip-of-the-day-the-conditional-access-framework-and-device-compliance-for-vpn)
- [接続の正常性Microsoft Entra](https://learn.microsoft.com/ja-jp/azure/active-directory/connect-health/active-directory-aadconnect-health)
- [Windows 正常性構成証明サービス](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/system-security/protect-high-value-assets-by-controlling-the-health-of-windows-10-based-devices) (オプション)
- 証明機関Microsoft Entra - クラウドベースのデバイス コンプライアンス ソリューションに使用されるクライアント証明書は、Microsoft Entra ID ベースの証明機関 (CA) によって発行される必要があります。 Microsoft Entra CA は、基本的に Azure のミニ CA クラウド テナントです。 Microsoft Entra CA は、オンプレミスのエンタープライズ CA の一部として構成できません。 [Windows ServerとWindows 10については、「ALWAYS ON VPN デプロイ](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/always-on-vpn-deploy)」も参照してください。
- Microsoft Entra ID発行された有効期間の短い証明書 - VPN 接続の試行が行われると、ローカル デバイス上のMicrosoft Entra トークン ブローカーがMicrosoft Entra IDと通信し、コンプライアンス 規則に基づいて正常性をチェックします。 準拠している場合、Microsoft Entra IDは、VPN の認証に使用される有効期間の短い証明書を返します。 EAP-TLS などの証明書認証方法を使用できます。 クライアントが再接続し、証明書の有効期限が切れていると判断すると、クライアントは、新しい証明書が発行される前に、正常性検証のためにMicrosoft Entra IDを使用して再びチェックします。
- [Microsoft Intuneデバイス コンプライアンス ポリシー](https://learn.microsoft.com/ja-jp/mem/intune/protect/device-compliance-get-started): クラウドベースのデバイス コンプライアンスでは、Microsoft Intuneコンプライアンス ポリシーが使用されます。このポリシーでは、デバイスの状態を照会し、次のようなコンプライアンス規則を定義できます。
    - ウイルス対策の状態
    - 自動更新の状態および更新プログラムの準拠
    - パスワード ポリシーの準拠
    - 暗号化の準拠
    - デバイスの正常性構成証明の状態 (クエリの実行後に構成証明サービスに対して検証されます)

次のクライアント側のコンポーネントも必要です。

- [正常性構成証明の構成サービス プロバイダー (CSP)](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/healthattestation-csp)
- [VPNv2 CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp) の DeviceCompliance ノードの設定
- トラステッド プラットフォーム モジュール (TPM)

### VPN デバイス コンプライアンス

現時点では、ユーザーに発行されたMicrosoft Entra証明書には CRL 配布ポイント (CDP) が含まれていないので、キー配布センター (KDC) が Kerberos トークンを発行するのに適していません。 ユーザーがネットワーク共有上のファイルなどのオンプレミス リソースにアクセスできるようにするには、クライアント認証証明書をユーザーの Windows プロファイルに展開し、VPNv2 プロファイルに `<SSO>` セクションを含める必要があります。

VPN デバイス コンプライアンスをサポートするためのサーバー側のインフラストラクチャ要件は次のとおりです。

- VPN サーバーは、証明書認証用に構成する必要があります。
- VPN サーバーは、テナント固有のMicrosoft Entra CA を信頼する必要があります。
- Kerberos/NTLM を使用したクライアント アクセスの場合、ドメイン信頼証明書がクライアント デバイスに展開され、シングル サインオン (SSO) に使用するように構成されます。

サーバー側のセットアップが終了したら、VPN 管理者は、VPNv2 の DeviceCompliance ノードを使用して、条件付きアクセス用のポリシー設定を VPN プロファイルに追加できます。

クライアント側の 2 つの構成サービス プロバイダーは、VPN デバイス コンプライアンス用に利用されます。

- VPNv2 CSP DeviceCompliance 設定:
    - **Enabled**: クライアントからのデバイス コンプライアンスのフローを有効にします。 **true** とマークされている場合、VPN クライアントは認証に使用する証明書を取得するためにMicrosoft Entra IDと通信しようとします。 VPN は証明書認証を使用するように設定する必要があり、VPN サーバーはMicrosoft Entra IDによって返されたサーバーを信頼する必要があります。
    - **Sso**: SSO の下のエントリを使用して、Kerberos 認証を必要とするリソースにアクセスするときに VPN 認証証明書以外の証明書を使用するように VPN クライアントに指示する必要があります。
    - **Sso/Enabled**: このフィールドが **true** に設定されている場合、VPN クライアントは Kerberos 認証用の別の証明書を探します。
    - **Sso/IssuerHash**: VPN クライアントが Kerberos 認証用の適切な証明書を検索するためのハッシュです。
    - **Sso/Eku**: VPN クライアントが Kerberos 認証用の正しい証明書を検索するための拡張キー使用法 (EKU) 拡張機能のコンマ区切りの一覧。
- HealthAttestation CSP (必須ではありません) - HealthAttestation CSP で実行される機能です。次のような機能があります。
    - 正常性の状態を確認するために使用する TPM データを収集します。
    - そのデータを正常性構成証明サービス (HAS) に転送します。
    - HAS サービスから受け取った正常性構成証明の証明書をプロビジョニングします。
    - 要求に応じて、正常性構成証明証明書 (HAS から受信) と関連するランタイム情報を MDM サーバーに転送して検証します

注

オンプレミスの CA から Kerberos チケットを取得するために使用される証明書を発行し、その SSO をユーザーの VPN プロファイルで有効にする必要があります。 これにより、ユーザーはオンプレミスのリソースにアクセスできます。 Microsoft Entra参加済みデバイス (ハイブリッド参加済みデバイスではない) の場合、オンプレミス CA によって発行されたユーザー証明書に Subject と SAN (サブジェクト代替名) のMicrosoft Entraからのユーザー UPN がある場合は、VPN 認証に使用される資格情報がクライアントにキャッシュされないように VPN プロファイルを変更する必要があります。 これを行うには、VPN プロファイルをクライアントに展開した後、**UseRasCredentials** のエントリを 1 (既定値) から 0 (ゼロ) に変更して、クライアントの *Rasphone.pbk* を変更します。

### クライアント接続フロー

VPN クライアント側の接続フローは次のように動作します。

[Image: VPN クライアントが接続を試みた場合のデバイス コンプライアンス ワークフロー。]

VPNv2 プロファイルが &lt;DeviceCompliance&gt;&lt;Enabled&gt;true&lt;/Enabled で構成されている場合&gt; VPN クライアントはこの接続フローを使用します。

1. VPN クライアントは、Windows 10またはトークン ブローカー Windows 11 Microsoft Entra呼び出し、VPN クライアントとして自身を識別します。
2. Microsoft Entra トークン ブローカーは、Microsoft Entra IDに対して認証を行い、接続しようとしているデバイスに関する情報を提供します。 Microsoft Entra サーバーは、デバイスがポリシーに準拠しているかどうかを確認します。
3. 準拠している場合、Microsoft Entra IDは有効期間の短い証明書を要求します。
4. Microsoft Entra IDトークン ブローカーを使用して、有効期間の短い証明書を証明書ストアにプッシュダウンします。 その後、トークン ブローカーは VPN クライアントに制御を戻し、さらに接続処理を行います。
5. VPN クライアントは、Microsoft Entra ID発行された証明書を使用して VPN サーバーで認証します。

### 条件付きのアクセスの構成

XML 構成については、「[VPN プロファイル オプション](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-profile-options)」と「[VPNv2 CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp)」をご覧ください。

### 条件付きアクセスとMicrosoft Entra正常性の詳細

- [条件付きアクセスのMicrosoft Entra](https://learn.microsoft.com/ja-jp/azure/active-directory/conditional-access/overview)
- [Microsoft Entra条件付きアクセスの概要](https://learn.microsoft.com/ja-jp/azure/active-directory/authentication/tutorial-enable-azure-mfa)
- [Windows デバイスの正常性を制御する](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/system-security/protect-high-value-assets-by-controlling-the-health-of-windows-10-based-devices)
- [ヒント: VPN の条件付き Access フレームワークとデバイスのポリシー準拠 (パート 1)](https://learn.microsoft.com/ja-jp/archive/blogs/tip_of_the_day/tip-of-the-day-the-conditional-access-framework-and-device-compliance-for-vpn)
- [ヒント: VPN の条件付き Access フレームワークとデバイスのポリシー準拠 (パート 2)](https://learn.microsoft.com/ja-jp/archive/blogs/tip_of_the_day/tip-of-the-day-the-conditional-access-framework-and-device-compliance-for-vpn-part-2)
- [ヒント: VPN の条件付き Access フレームワークとデバイスのポリシー準拠 (パート 3)](https://learn.microsoft.com/ja-jp/archive/blogs/tip_of_the_day/tip-of-the-day-the-conditional-access-framework-and-device-compliance-for-vpn-part-3)
- [ヒント: VPN の条件付き Access フレームワークとデバイスのポリシー準拠 (パート 4)](https://learn.microsoft.com/ja-jp/archive/blogs/tip_of_the_day/tip-of-the-day-the-conditional-access-framework-and-device-compliance-for-vpn-part-4)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/vpn/vpn-connection-type"} -->
## VPN 接続の種類

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-connection-type
- Service: windows-client / itpro-security
- Article date: 2025-01-27
- Summary: Windows VPN プラットフォーム クライアントと、構成できる VPN 接続の種類の機能について説明します。

VPN は、インターネットなどのプライベート ネットワークまたはパブリック ネットワーク経由のポイントツーポイント接続です。 VPN クライアントは、*トンネリング プロトコル*と呼ばれる特殊な TCP/IP または UDP ベースのプロトコルを使用して、VPN サーバー上にある仮想ポートの仮想呼び出しを行います。 一般的な VPN 展開では、クライアントがインターネットを介したリモート アクセス サーバーへの仮想ポイント ツー ポイント接続を開始します。 リモート アクセス サーバーは、呼び出しに応答し、呼び出し元を認証し、VPN クライアントとorganizationのプライベート ネットワークの間でデータを転送します。

VPN クライアント用のオプションは多数あります。 Windows では、組み込みのプラグインとユニバーサル Windows プラットフォーム (UWP) VPN プラグイン プラットフォームは、Windows VPN プラットフォームの上に構築されます。 この記事では、Windows VPN プラットフォーム クライアントと構成できる機能について説明します。

[Image: VPN 接続の種類。]

### 組み込みの VPN クライアント

トンネリング プロトコル:

- [インターネット キー Exchange バージョン 2 (IKEv2)](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/ff687731%28v=ws.10%29): [VPNv2 構成サービス プロバイダー (CSP)](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp) の **[Encryptiony Suite**] 設定を使用して、IPsec/IKE トンネル暗号化プロパティを構成します。
- [L2TP](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/ff687761%28v=ws.10%29): 事前共有キー (PSK) 認証を持つ L2TP は、[VPNv2 CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp) の **L2tpPsk** 設定を使用して構成できます。
- [PPTP](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/ff687676%28v=ws.10%29)
- [SSTP](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/ff687819%28v=ws.10%29): SSTP は MDM を使用して構成できませんが、[ **自動** ] オプションで試行されたプロトコルの 1 つです

    注

    VPN プラグインを使用すると、使用される VPN プロトコルがプラグインのプロトコルであっても、アダプターは SSTP アダプターとして一覧表示されます。
- 自動: **[自動]** オプションは、デバイスが成功するまで、組み込みのトンネリング プロトコルのそれぞれを試行することを意味します。 最も安全なものから最小限のセキュリティ保護を試みます。 **自動**オプションは、「[VPNv2 CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp)」に示されている **NativeProtocolType** 設定を使用して構成します。

### ユニバーサル Windows プラットフォーム VPN プラグイン

UWP プラットフォームを使用すると、Microsoft 以外の VPN プロバイダーは、WinRT API を使用してアプリコンテナー化プラグインを作成できるため、システム レベルのドライバーへの書き込みに関連する複雑さと問題を排除できます。

Pulse Secure、Cisco AnyConnect、F5 Access、SonicWall Mobile Connect、Check Point Capsule など、多くのユニバーサル Windows プラットフォーム VPN アプリケーションがあります。 UWP VPN プラグインを使用する場合、VPN ソリューションの構成で必要となるすべてのカスタム設定については、ベンダーに問い合わせください。

### 接続の種類の構成

XML 構成については、「[VPN プロファイル オプション](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-profile-options)」と「[VPNv2 CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp)」をご覧ください。

次の図は、Microsoft Intuneを使用した VPN プロファイル構成ポリシーの接続オプションを示しています。

[Image: 使用可能な接続の種類。]

Intuneでは、Microsoft 以外のプラグイン プロファイル用のカスタム XML を含めることもできます。

[Image: カスタム XML。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/vpn/vpn-guide"} -->
## 仮想プライベート ネットワーク (VPN)

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-guide
- Service: windows-client / itpro-security
- Article date: 2026-11-03
- Summary: organization's VPN ソリューション用に Windows デバイスを計画および構成する方法について説明します。

### 仮想プライベート ネットワーク (VPN) の概要

組織は、信頼性が高く、安全で、管理しやすい仮想プライベート ネットワーク (VPN) ソリューションを提供するために Windows に依存しています。 Windows VPN クライアント プラットフォームには、組み込みの VPN プロトコル、構成サポート、共通の VPN ユーザー インターフェイス、カスタム VPN プロトコルのプログラミング サポートが含まれています。 Microsoft Store では、エンタープライズ VPN とコンシューマー VPN の両方に対応する VPN アプリを見つけることができます。これには、最も人気のあるエンタープライズ VPN ゲートウェイ用のアプリが含まれます。

Windows 11 では、最も一般的に使用される VPN コントロールを Windows 11 のクイック アクション ウィンドウに統合しました。 ユーザーはクイック アクション ウィンドウから、VPN の状態を確認したり、接続を開始および停止したり、設定を簡単に開いてその他のコントロールを行ったりできます。

Windows VPN プラットフォームは、Microsoft Entra ID を介した多要素認証 (MFA) を含むシングル サインオンのために、Microsoft Entra ID^[\[3\]](https://learn.microsoft.com/ja-jp/windows/security/overview#references)^ と条件付きアクセスに接続します。 VPN プラットフォームでは、従来のドメイン参加認証もサポートされています。 Microsoft Intune^[\3\]](https://learn.microsoft.com/ja-jp/windows/security/overview#references)^ およびその他のデバイス管理ソリューションでサポートされています。 柔軟な VPN プロファイルは、組み込みプロトコルとカスタム プロトコルの両方をサポートします。 複数の認証方法を構成でき、必要に応じて自動的に起動することも、エンド ユーザーが手動で起動することもできます。 また、信頼できる外部サイトを除き、スプリット トンネル VPN と排他的 VPN もサポートします。

ユニバーサル Windows プラットフォーム (UWP) VPN アプリを使用すると、エンド ユーザーが古いバージョンの VPN クライアントで行き詰ることはありません。 ストアは必要に応じて VPN アプリを自動的に更新します。 当然、IT 管理者が更新プログラムを制御します。

Windows VPN プラットフォームは、Azure VPN などのクラウドベースの VPN プロバイダー向けに調整および強化されています。 Microsoft Entra ID 認証、Windows ユーザー インターフェイスの統合、給排水、IKE トラフィック セレクター、サーバー サポートなどの機能はすべて、Windows VPN プラットフォームに組み込まれています。 Windows VPN プラットフォームへの統合により、IT 管理者エクスペリエンスがより簡単になります。 ユーザー認証の一貫性が向上し、ユーザーは自分の VPN を簡単に見つけて制御できます。

**詳細情報:**

- [Windows VPN テクニカル ガイド](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-guide)

### 仮想プライベート ネットワーク (VPN) に関する詳細

このガイドでは、organization's VPN ソリューションで Windows クライアントに対して行う決定と、デバイスを構成する方法について説明します。 このガイドでは、[VPNv2 構成サービス プロバイダー (CSP)](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp) を参照し、Microsoft Intune を使用したモバイル デバイス管理 (MDM) の構成手順について説明します。

Windows VPN デバイス構成プロファイルを作成するには、次を参照してください: [Intune を使用して VPN 接続を追加するには、Windows デバイスの設定](https://learn.microsoft.com/ja-jp/mem/intune/configuration/vpn-settings-windows-10)を参照してください。

注

このガイドでは、サーバーの展開については説明していません。

### Windows エディションとライセンスに関する要件

次の表は、仮想プライベート ネットワーク (VPN) をサポートする Windows エディションの一覧です。

| Windows Pro | Windows Enterprise | Windows Pro Education/SE | Windows Education |
| --- | --- | --- | --- |
| はい | はい | はい | はい |

仮想プライベート ネットワーク (VPN) ライセンスの権利は、次のライセンスによって付与されます。

| Windows Pro/Pro Education/SE | Windows Enterprise E3 | Windows Enterprise E5 | Windows Education A3 | Windows Education A5 |
| --- | --- | --- | --- | --- |
| はい | はい | はい | はい | はい |

Windows ライセンスの詳細については、「[Windows ライセンスの概要](https://learn.microsoft.com/ja-jp/windows/whats-new/windows-licensing)」を参照してください。

### このガイドについて

| 記事 | 説明 |
| --- | --- |
| [VPN 接続の種類](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-connection-type) | VPN クライアントとトンネリング プロトコルを選びます。 |
| [VPN ルーティングの決定](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-routing) | 分割トンネル構成または強制トンネル構成のどちらか選びます。 |
| [VPN 認証オプション](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-authentication) | 拡張認証プロトコル (EAP) 認証の方法を選びます。 |
| [VPN および条件付きアクセス](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-conditional-access) | Microsoft Entra ポリシー評価を使用して、VPN 接続のアクセス ポリシーを設定します。 |
| [VPN の名前解決](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-name-resolution) | 名前解決の動作を決定します。 |
| [VPN 自動トリガー プロファイル オプション](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-auto-trigger-profile) | VPN プロファイルを設定します (アプリや名前を使用した自動接続の設定、"常時接続" のための設定、および信頼されたネットワークで VPN がトリガーされないようにする設定)。 |
| [VPN セキュリティ機能](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-security-features) | トラフィック フィルターの構成、VPN プロファイルの Windows Information Protection (WIP) への接続などを行います |
| [VPN プロファイル オプション](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-profile-options) | XML を使用して、設定を単一の VPN プロファイルに結合します。 |

### 詳細情報

- [Intune で VPN サーバーに接続するための VPN プロファイルを作成する](https://learn.microsoft.com/ja-jp/mem/intune/configuration/vpn-settings-configure)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/vpn/vpn-name-resolution"} -->
## VPN の名前解決

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-name-resolution
- Service: windows-client / itpro-security
- Article date: 2025-01-27
- Summary: VPN 接続を使用する場合の名前解決のしくみについて説明します。

VPN クライアントは、接続を確立すると、IP アドレスと、必要に応じて 1 つ以上の DNS サーバーの IP アドレスを受け取ります。

VPN プロファイルの名前解決設定によって、VPN 接続が確立されたときのシステムでの名前解決のしくみが決まります。

1. ネットワーク スタックは、名前解決ポリシー テーブル (NRPT) で一致するものを調び、一致するものが見つかった場合に解決を試みます
2. 一致するものが見つからない場合は、インターフェイス メトリックに基づいて最も優先されるインターフェイスの DNS サフィックスが名前に追加されます (短い名前が使用されている場合)。 DNS クエリが優先インターフェイスに送信される
3. クエリがタイムアウトすると、DNS サフィックス検索リストが順番に使用され、すべてのインターフェイスで DNS クエリが送信されます

### 名前解決ポリシー テーブル (NRPT)

NRPT は、名前解決クエリを発行し、応答を処理するときの DNS クライアントの動作を決定する名前空間のテーブルです。 これは、スタックが DNSCache の後を見る最初の場所です。

NRPT に設定できる名前の一致には、次の 3 種類があります。

- 完全修飾ドメイン名 (FQDN)。名前と直接照合する場合に使用できます。
- サフィックスの一致は、サフィックスの比較 (FQDN 解決の場合) またはサフィックスの追加 (短い名前を使用する場合) のいずれかになります
- すべての名前解決で、該当するエントリに対して最初にプロキシ サーバー/DNS サーバーを使用して解決を試行する方法。

NRPT は、[VPNv2 CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp) の`VPNv2/<ProfileName>/DomainNameInformationList` ノードを使用して設定されます。 同じノードを使用して、Web プロキシ サーバーまたは DNS を構成できます。

NRPT の詳細については、「 [NRPT の概要](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/ee649207%28v=ws.10%29)」を参照してください。

### DNS サフィックス

DNS サフィックス設定は、VPN インターフェイスのプライマリ DNS サフィックスと、VPN 接続が確立された後のサフィックス検索リストを構成するために使用されます。

プライマリ DNS サフィックスは、 `VPNv2/<ProfileName>/DnsSuffix` ノードを使用して設定されます。

[プライマリ DNS サフィックスについて詳しくは、こちらをご覧ください](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-2000-server/cc959611%28v=technet.10%29)

### 永続的な名前解決規則

*永続的な*名前解決規則を構成できます。 指定した項目の名前解決は、VPN 経由で行われます。

永続的な名前解決は、 `VPNv2/<ProfileName>/DomainNameInformationList/<dniRowId>/Persistent` ノードを使用して設定されます。

### 名前解決の構成

XML 構成については、「[VPN プロファイル オプション](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-profile-options)」と「[VPNv2 CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp)」をご覧ください。

次の図は、Microsoft Intune を使用した VPN プロファイル構成ポリシーでの名前解決オプションを示しています。

[Image: Intuneでの VPN プロファイルの作成: DNS オプション。]

Intune プロファイルの **[DNS ルールの追加または編集]** に表示される各フィールドは、次の表に示す XML の設定に対応します。

| フィールド | XML |
| --- | --- |
| **名前** | **VPNv2/*ProfileName*/DomainNameInformationList/*dniRowId*/DomainName** |
| **サーバー (コンマ区切り)** | **VPNv2/*ProfileName*/DomainNameInformationList/*dniRowId*/DnsServers** |
| **プロキシ サーバー** | **VPNv2/*ProfileName*/DomainNameInformationList/*dniRowId*/WebServers** |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/vpn/vpn-office-365-optimization"} -->
## Windows VPN クライアントを使用してリモート ワーカー用に Microsoft 365 トラフィックを最適化する

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-office-365-optimization
- Service: windows-client / itpro-security
- Article date: 2025-01-27
- Summary: Windows VPN クライアントを使用してリモート ワーカー用に Microsoft 365 トラフィックを最適化する方法について説明します

この記事では、Windows VPN クライアント用 [の Microsoft 365 の VPN 分割トンネリングに関する](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/microsoft-365-vpn-split-tunnel) 記事の推奨事項を構成する方法について説明します。 このガイダンスを使用すると、VPN 管理者は、他のすべてのトラフィックが VPN 接続を経由し、既存のセキュリティ ゲートウェイまたはツールを経由するようにしながら、Microsoft 365 の使用を最適化できます。

この推奨事項は、 *強制トンネリングと除外* のアプローチを使用して組み込みの Windows VPN クライアントに実装できます。 *強制トンネリング*を使用する場合でも IP ベースの除外を定義します。 特定のトラフィックを *分割* して物理インターフェイスを使用しながら、VPN インターフェイスを介して他のすべてのトラフィックを強制することができます。 定義された宛先にアドレス指定されたトラフィック (Microsoft 365 最適化カテゴリに記載されているものなど) は、より直接的で効率的なパスに従います。VPN トンネルを介してスキャンしたり*ヘアピン*を通過したり、organizationのネットワークから戻ったりする必要はありません。 Microsoft 365 のようなクラウド サービスの場合、これはリモート ユーザーのパフォーマンスと使いやすさに大きな違いがあります。

注

*除外を使用した強制トンネリング*という用語は、他のベンダーや一部のオンライン ドキュメントでは、*スプリット トンネル*と呼ばれる場合があります。 Windows VPN の場合、VPN [ルーティングの決定](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-routing#split-tunnel-configuration)に関する記事で説明されているように、*分割トンネリング*という用語は異なる方法で定義されます。

### ソリューションの概要

このソリューションは、VPN Configuration Service Provider Reference プロファイル ([VPNv2 CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp)) と埋め込み [ProfileXML](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-profile-xsd) の使用に基づいています。 これらは、デバイス上の VPN プロファイルを構成するために使用されます。 手順 6 の記事で説明されているように、さまざまなプロビジョニング方法を使用して VPN プロファイルを作成およびデプロイできます[。クライアントAlways On VPN 接続Windows 10構成](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/vpn-deploy-client-vpn-connections#create-the-profilexml-configuration-files)します。

通常、これらの VPN プロファイルは、「VPN [プロファイル オプション](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-profile-options#apply-profilexml-using-intune)」および「Intuneを[使用して VPN クライアントを構成する](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/vpn-deploy-client-vpn-connections#configure-the-vpn-client-by-using-intune)」で説明されているように、Intuneなどのモバイル デバイス管理 ソリューションを使用して配布されます。

Windows 10またはWINDOWS 11 VPN で強制トンネリングを使用できるようにするには、通常、セクションの下にある次のエントリを使用して、`<RoutingPolicyType>`既存のプロファイル XML (またはスクリプト) で *ForceTunnel* の値を使用して設定を`<NativeProfile></NativeProfile>`構成します。

```xml
<RoutingPolicyType>ForceTunnel</RoutingPolicyType>
```

特定の強制トンネルの除外を定義するには、必要な除外ごとに既存のプロファイル XML (またはスクリプト) に次の行を追加し、次のようにセクションの外部に配置する `<NativeProfile></NativeProfile>` 必要があります。

```xml
<Route>
 <Address>[IP addresses or subnet]</Address>
 <PrefixSize>[IP Prefix]</PrefixSize>
 <ExclusionRoute>true</ExclusionRoute>
</Route>
```

その結果、 および `[IP Prefix]` 参照によって定義された`[IP Addresses or Subnet]`エントリは、VPN インターフェイスを使用するのではなく、インターネット接続インターフェイスを既定のゲートウェイとして使用する*より具体的なルート エントリ*としてルーティング テーブルに追加されます。 必要な除外ごとに、一意かつ個別 `<Route></Route>` のセクションを定義する必要があります。

除外を含む強制トンネルの正しく書式設定されたプロファイル XML 構成の例を次に示します。

```xml
<VPNProfile>
 <NativeProfile>
  <RoutingPolicyType>ForceTunnel</RoutingPolicyType>
 </NativeProfile>
 <Route>
  <Address>203.0.113.0</Address>
  <PrefixSize>24</PrefixSize>
  <ExclusionRoute>true</ExclusionRoute>
 </Route>
 <Route>
  <Address>198.51.100.0</Address>
  <PrefixSize>22</PrefixSize>
  <ExclusionRoute>true</ExclusionRoute>
 </Route>
</VPNProfile>
```

注

この例の IP アドレスとプレフィックス サイズの値は、純粋に例としてのみ使用され、使用しないでください。

### ソリューションのデプロイ

そのため、Microsoft 365 の場合は、「OFFICE 365 [URL と IP アドレス範囲](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/urls-and-ip-address-ranges)」で説明されている最適化カテゴリに記載されているすべての IP アドレスの除外を追加して、VPN 強制トンネリングから除外する必要があります。

これは、 *最適化* カテゴリ エントリ内で定義されている IP アドレスを既存のプロファイル XML (またはスクリプト) ファイルに追加することによって手動で実現できます。また、REST ベースの Web サービスに直接クエリを実行して、適切な IP アドレス範囲が常に使用されるようにするために、既存の PowerShell スクリプトまたは XML ファイルに必要なエントリを動的に追加する次のスクリプトを使用することもできます。

Microsoft 365 の除外を使用して強制トンネル VPN 接続を更新するために使用できる PowerShell スクリプトの例を次に示します。

```powershell
# Copyright (c) Microsoft Corporation.  All rights reserved.
#
# THIS SAMPLE CODE AND INFORMATION IS PROVIDED "AS IS" WITHOUT WARRANTY OF ANY KIND,
# WHETHER EXPRESSED OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE IMPLIED
# WARRANTIES OF MERCHANTABILITY AND/OR FITNESS FOR A PARTICULAR PURPOSE.
# IF THIS CODE AND INFORMATION IS MODIFIED, THE ENTIRE RISK OF USE OR RESULTS IN
# CONNECTION WITH THE USE OF THIS CODE AND INFORMATION REMAINS WITH THE USER.

<#
.SYNOPSIS
    Applies or updates recommended Microsoft 365 optimize IP address exclusions to an existing force tunnel Windows 10 and Windows 11 VPN profile
.DESCRIPTION
    Connects to the Microsoft 365 worldwide commercial service instance endpoints to obtain the latest published IP address ranges
    Compares the optimized IP addresses with those contained in the supplied VPN Profile (PowerShell or XML file)
    Adds or updates IP addresses as necessary and saves the resultant file with "-NEW" appended to the file name
.PARAMETERS
    Filename and path for a supplied Windows 10 or Windows 11 VPN profile file in either PowerShell or XML format
.NOTES
    Requires at least Windows 10 Version 1803 with KB4493437, 1809 with KB4490481, or later
.VERSION
    1.0
#>

param (
    [string]$VPNprofilefile
)

$usage=@"

This script uses the following parameters:

VPNprofilefile - The full path and name of the VPN profile PowerShell script or XML file

EXAMPLES

To check a VPN profile PowerShell script file:

Update-VPN-Profile-Office365-Exclusion-Routes.ps1 -VPNprofilefile [FULLPATH AND NAME OF POWERSHELL SCRIPT FILE]

To check a VPN profile XML file:

Update-VPN-Profile-Office365-Exclusion-Routes.ps1 -VPNprofilefile [FULLPATH AND NAME OF XML FILE]

"@

# Check if filename has been provided #
if ($VPNprofilefile -eq "")
{
   Write-Host "`nWARNING: You must specify either a PowerShell script or XML filename!" -ForegroundColor Red

    $usage
    exit
}

$FileExtension = [System.IO.Path]::GetExtension($VPNprofilefile)

# Check if XML file exists and is a valid XML file #
if ( $VPNprofilefile -ne "" -and $FileExtension -eq ".xml")
{
    if ( Test-Path $VPNprofilefile )
    {
        $xml = New-Object System.Xml.XmlDocument
        try
        {
            $xml.Load((Get-ChildItem -Path $VPNprofilefile).FullName)

        }
        catch [System.Xml.XmlException]
        {
            Write-Verbose "$VPNprofilefile : $($_.toString())"
            Write-Host "`nWARNING: The VPN profile XML file is not a valid xml file or incorrectly formatted!" -ForegroundColor Red
            $usage
            exit
        }
    }else
    {
        Write-Host "`nWARNING: VPN profile XML file does not exist or cannot be found!" -ForegroundColor Red
        $usage
        exit
    }
}

# Check if VPN profile PowerShell script file exists and contains a VPNPROFILE XML section #
if ( $VPNprofilefile -ne "" -and $FileExtension -eq ".ps1")
{
    if ( (Test-Path $VPNprofilefile) )
    {
        if (-Not $(Select-String -Path $VPNprofilefile -Pattern "<VPNPROFILE>") )
        {
            Write-Host "`nWARNING: PowerShell script file does not contain a valid VPN profile XML section or is incorrectly formatted!" -ForegroundColor Red
            $usage
            exit
        }
    }else
    {
        Write-Host "`nWARNING: PowerShell script file does not exist or cannot be found!"-ForegroundColor Red
        $usage
        exit
    }
}

# Define Microsoft 365 endpoints and service URLs #
$ws = "https://endpoints.office.com"
$baseServiceUrl = "https://endpoints.office.com"

# Path where client ID and latest version number will be stored #
$datapath = $Env:TEMP + "\endpoints_clientid_latestversion.txt"

# Fetch client ID and version if data file exists; otherwise create new file #
if (Test-Path $datapath)
{
    $content = Get-Content $datapath
    $clientRequestId = $content[0]
    $lastVersion = $content[1]

}else
{
    $clientRequestId = [GUID]::NewGuid().Guid
    $lastVersion = "0000000000"
    @($clientRequestId, $lastVersion) | Out-File $datapath
}

# Call version method to check the latest version, and pull new data if version number is different #
$version = Invoke-RestMethod -Uri ($ws + "/version?clientRequestId=" + $clientRequestId)

if ($version[0].latest -gt $lastVersion)
{

    Write-Host
    Write-Host "A new version of Microsoft 365 worldwide commercial service instance endpoints has been detected!" -ForegroundColor Cyan

    # Write the new version number to the data file #
    @($clientRequestId, $version[0].latest) | Out-File $datapath
}

# Invoke endpoints method to get the new data #
$uri = "$baseServiceUrl" + "/endpoints/worldwide?clientRequestId=$clientRequestId"

# Invoke endpoints method to get the data for the VPN profile comparison #
$endpointSets = Invoke-RestMethod -Uri ($uri)
$Optimize = $endpointSets | Where-Object { $_.category -eq "Optimize" }
$optimizeIpsv4 = $Optimize.ips | Where-Object { ($_).contains(".") } | Sort-Object -Unique

# Temporarily include additional IP address until Teams client update is released
$optimizeIpsv4 += "13.107.60.1/32"

# Process PowerShell script file start #
if ($VPNprofilefile -ne "" -and $FileExtension -eq ".ps1")
{
    Write-host "`nStarting PowerShell script exclusion route check...`n" -ForegroundColor Cyan

    # Clear Variables to allow re-run testing #

    $ARRVPN=$null              # Array to hold VPN addresses from VPN profile PowerShell file #
    $In_Opt_Only=$null         # Variable to hold IP addresses that only appear in the optimize list #
    $In_VPN_Only=$null         # Variable to hold IP addresses that only appear in the VPN profile PowerShell file #

    # Extract the Profile XML from the ps1 file #

    $regex = '(?sm).*^*.<VPNProfile>\r?\n(.*?)\r?\n</VPNProfile>.*'

    # Create xml format variable to compare with the optimize list #

    $xmlbody=(Get-Content -Raw $VPNprofilefile) -replace $regex, '$1'
    [xml]$VPNprofilexml="<VPNProfile>"+$xmlbody+"</VPNProfile>"

        # Loop through each address found in VPNPROFILE XML section #
        foreach ($Route in $VPNprofilexml.VPNProfile.Route)
        {
        $VPNIP=$Route.Address+"/"+$Route.PrefixSize
        [array]$ARRVPN=$ARRVPN+$VPNIP
        }

    # In optimize address list only #
    $In_Opt_Only= $optimizeIpsv4 | Where {$ARRVPN -NotContains $_}

    # In VPN list only #
    $In_VPN_only =$ARRVPN | Where {$optimizeIpsv4 -NotContains $_}
    [array]$Inpfile = get-content $VPNprofilefile

    if ($In_Opt_Only.Count -gt 0 )
    {
        Write-Host "Exclusion route IP addresses are unknown, missing, or need to be updated in the VPN profile`n" -ForegroundColor Red

         [int32]$insline=0

            for ($i=0; $i -lt $Inpfile.count; $i++)
            {
                if ($Inpfile[$i] -match "</NativeProfile>")
                {
                $insline += $i # Record the position of the line after the NativeProfile section ends #
                }
            }
            $OFS = "`r`n"
                foreach ($NewIP in $In_Opt_Only)
                {
                    # Add the missing IP address(es) #
                    $IPInfo=$NewIP.Split("/")
                    $InpFile[$insline] += $OFS+"    <Route>"
                    $InpFile[$insline] += $OFS+"      <Address>"+$IPInfo[0].Trim()+"</Address>"
                    $InpFile[$insline] += $OFS+"      <PrefixSize>"+$IPInfo[1].Trim()+"</PrefixSize>"
                    $InpFile[$insline] += $OFS+"      <ExclusionRoute>true</ExclusionRoute>"
                    $InpFile[$insline] += $OFS+"    </Route>"
                }
             # Update fileName and write new PowerShell file #
             $NewFileName=(Get-Item $VPNprofilefile).Basename + "-NEW.ps1"
             $OutFile=$(Split-Path $VPNprofilefile -Parent)+"\"+$NewFileName
             $InpFile | Set-Content $OutFile
             Write-Host "Exclusion routes have been added to VPN profile and output to a separate PowerShell script file; the original file has not been modified`n" -ForegroundColor Green
    }else
    {
        Write-Host "Exclusion route IP addresses are correct and up to date in the VPN profile`n" -ForegroundColor Green
        $OutFile=$VPNprofilefile
    }

if ( $In_VPN_Only.Count -gt 0 )
{
    Write-Host "Unknown exclusion route IP addresses have been found in the VPN profile`n" -ForegroundColor Yellow

        foreach ($OldIP in $In_VPN_Only)
        {
            [array]$Inpfile = get-content $Outfile
            $IPInfo=$OldIP.Split("/")
            Write-Host "Unknown exclusion route IP address"$IPInfo[0]"has been found in the VPN profile - Do you wish to remove it? (Y/N)`n" -ForegroundColor Yellow
            $matchstr="<Address>"+$IPInfo[0].Trim()+"</Address>"
            $DelAns=Read-host
                if ($DelAns.ToUpper() -eq "Y")
                {
                    [int32]$insline=0
                        for ($i=0; $i -lt $Inpfile.count; $i++)
                        {
                            if ($Inpfile[$i] -match $matchstr)
                            {
                                $insline += $i # Record the position of the line for the string match #
                            }
                        }
                        # Remove entries from XML #
                        $InpFile[$insline-1]="REMOVETHISLINE"
                        $InpFile[$insline]="REMOVETHISLINE"
                        $InpFile[$insline+1]="REMOVETHISLINE"
                        $InpFile[$insline+2]="REMOVETHISLINE"
                        $InpFile[$insline+3]="REMOVETHISLINE"
                        $InpFile=$InpFile | Where-Object {$_ -ne "REMOVETHISLINE"}

                        # Update filename and write new PowerShell file #
                        $NewFileName=(Get-Item $VPNprofilefile).Basename + "-NEW.xml"
                        $OutFile=$(Split-Path $VPNprofilefile -Parent)+"\"+$NewFileName
                        $Inpfile | Set-content $OutFile
                        Write-Host "`nAddress"$IPInfo[0]"exclusion route has been removed from the VPN profile and output to a separate PowerShell script file; the original file has not been modified`n" -ForegroundColor Green

                }else
                {
                    Write-Host "`nExclusion route IP address has *NOT* been removed from the VPN profile`n" -ForegroundColor Green
                }
        }
 }
}

# Process XML file start #
if ($VPNprofilefile -ne "" -and $FileExtension -eq ".xml")
{
    Write-host "`nStarting XML file exclusion route check...`n" -ForegroundColor Cyan

    # Clear variables to allow re-run testing #
    $ARRVPN=$null              # Array to hold VPN addresses from the XML file #
    $In_Opt_Only=$null         # Variable to hold IP Addresses that only appear in optimize list #
    $In_VPN_Only=$null         # Variable to hold IP Addresses that only appear in the VPN profile XML file #

    # Extract the Profile XML from the XML file #
    $regex = '(?sm).*^*.<VPNProfile>\r?\n(.*?)\r?\n</VPNProfile>.*'

    # Create xml format variable to compare with optimize list #
    $xmlbody=(Get-Content -Raw $VPNprofilefile) -replace $regex, '$1'
    [xml]$VPNRulesxml="$xmlbody"

        # Loop through each address found in VPNPROFILE file #
        foreach ($Route in $VPNRulesxml.VPNProfile.Route)
        {
            $VPNIP=$Route.Address+"/"+$Route.PrefixSize
            [array]$ARRVPN=$ARRVPN+$VPNIP
        }

    # In optimize address list only #
    $In_Opt_Only= $optimizeIpsv4 | Where {$ARRVPN -NotContains $_}

    # In VPN list only #
    $In_VPN_only =$ARRVPN | Where {$optimizeIpsv4 -NotContains $_}
    [System.Collections.ArrayList]$Inpfile = get-content $VPNprofilefile

        if ($In_Opt_Only.Count -gt 0 )
        {
            Write-Host "Exclusion route IP addresses are unknown, missing, or need to be updated in the VPN profile`n" -ForegroundColor Red

                foreach ($NewIP in $In_Opt_Only)
                {
                    # Add the missing IP address(es) #
                    $IPInfo=$NewIP.Split("/")
                    $routes += "<Route>`n"+"`t<Address>"+$IPInfo[0].Trim()+"</Address>`n"+"`t<PrefixSize>"+$IPInfo[1].Trim()+"</PrefixSize>`n"+"`t<ExclusionRoute>true</ExclusionRoute>`n"+"</Route>`n"
                }
            $inspoint = $Inpfile.IndexOf("</VPNProfile>")
            $Inpfile.Insert($inspoint,$routes)

            # Update filename and write new XML file #
            $NewFileName=(Get-Item $VPNprofilefile).Basename + "-NEW.xml"
            $OutFile=$(Split-Path $VPNprofilefile -Parent)+"\"+$NewFileName
            $InpFile | Set-Content $OutFile
            Write-Host "Exclusion routes have been added to VPN profile and output to a separate XML file; the original file has not been modified`n`n" -ForegroundColor Green

        }else
        {
            Write-Host "Exclusion route IP addresses are correct and up to date in the VPN profile`n" -ForegroundColor Green
            $OutFile=$VPNprofilefile
        }

        if ( $In_VPN_Only.Count -gt 0 )
        {
            Write-Host "Unknown exclusion route IP addresses found in the VPN profile`n" -ForegroundColor Yellow

            foreach ($OldIP in $In_VPN_Only)
            {
                [array]$Inpfile = get-content $OutFile
                $IPInfo=$OldIP.Split("/")
                Write-Host "Unknown exclusion route IP address"$IPInfo[0]"has been found in the VPN profile - Do you wish to remove it? (Y/N)`n" -ForegroundColor Yellow
                $matchstr="<Route>"+"<Address>"+$IPInfo[0].Trim()+"</Address>"+"<PrefixSize>"+$IPInfo[1].Trim()+"</PrefixSize>"+"<ExclusionRoute>true</ExclusionRoute>"+"</Route>"
                $DelAns=Read-host
                    if ($DelAns.ToUpper() -eq "Y")
                    {
                        # Remove unknown IP address(es) #
                        $inspoint = $Inpfile[0].IndexOf($matchstr)
                        $Inpfile[0] = $Inpfile[0].Replace($matchstr,"")

                        # Update filename and write new XML file #
                        $NewFileName=(Get-Item $VPNprofilefile).Basename + "-NEW.xml"
                        $OutFile=$(Split-Path $VPNprofilefile -Parent)+"\"+$NewFileName
                        $Inpfile | Set-content $OutFile
                        Write-Host "`nAddress"$IPInfo[0]"exclusion route has been removed from the VPN profile and output to a separate XML file; the original file has not been modified`n" -ForegroundColor Green

                    }else
                    {
                        Write-Host "`nExclusion route IP address has *NOT* been removed from the VPN profile`n" -ForegroundColor Green
                    }
            }
        }
}
```

### その他の考慮事項

また、既知または静的 IP アドレスによって定義できる他のクラウド サービスに必要な除外を含むように、このアプローチを適応させる必要もあります。 [Cisco WebEx](https://help.webex.com/WBX000028782/Network-Requirements-for-Webex-Teams-Services) または [Zoom](https://support.zoom.us/hc/en-us/articles/201362683) に必要な除外が適切な例です。

### 例

Microsoft 365 の除外を使用して強制トンネル VPN 接続を作成するために使用できる PowerShell スクリプトの例を以下に示します。または、「 [ProfileXML 構成ファイルを作成する」](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/vpn-deploy-client-vpn-connections#create-the-profilexml-configuration-files) のガイダンスを参照して、最初の PowerShell スクリプトを作成します。

```powershell
# Copyright (c) Microsoft Corporation.  All rights reserved.
#
# THIS SAMPLE CODE AND INFORMATION IS PROVIDED "AS IS" WITHOUT WARRANTY OF ANY KIND,
# WHETHER EXPRESSED OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE IMPLIED
# WARRANTIES OF MERCHANTABILITY AND/OR FITNESS FOR A PARTICULAR PURPOSE.
# IF THIS CODE AND INFORMATION IS MODIFIED, THE ENTIRE RISK OF USE OR RESULTS IN
# CONNECTION WITH THE USE OF THIS CODE AND INFORMATION REMAINS WITH THE USER.

<#
.SYNOPSIS
    Configures an AlwaysOn IKEv2 VPN Connection using a basic script
.DESCRIPTION
    Configures an AlwaysOn IKEv2 VPN Connection with proxy PAC information and force tunneling
.PARAMETERS
    Parameters are defined in a ProfileXML object within the script itself
.NOTES
    Requires at least Windows 10 Version 1803 with KB4493437, 1809 with KB4490481, or later
.VERSION
    1.0
#>

<#-- Define Key VPN Profile Parameters --#>
$ProfileName = 'Contoso VPN with Microsoft 365 Exclusions'
$ProfileNameEscaped = $ProfileName -replace ' ', '%20'

<#-- Define VPN ProfileXML --#>
$ProfileXML = '<VPNProfile>
      <RememberCredentials>true</RememberCredentials>
    <DnsSuffix>corp.contoso.com</DnsSuffix>
    <AlwaysOn>true</AlwaysOn>
    <TrustedNetworkDetection>corp.contoso.com</TrustedNetworkDetection>
<NativeProfile>
        <Servers>edge1.contoso.com</Servers>
        <RoutingPolicyType>ForceTunnel</RoutingPolicyType>
        <NativeProtocolType>IKEv2</NativeProtocolType>
        <Authentication>
            <MachineMethod>Certificate</MachineMethod>
        </Authentication>
    </NativeProfile>
    <Route>
      <Address>13.107.6.152</Address>
      <PrefixSize>31</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>13.107.18.10</Address>
      <PrefixSize>31</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>13.107.128.0</Address>
      <PrefixSize>22</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>23.103.160.0</Address>
      <PrefixSize>20</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>40.96.0.0</Address>
      <PrefixSize>13</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>40.104.0.0</Address>
      <PrefixSize>15</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>52.96.0.0</Address>
      <PrefixSize>14</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>131.253.33.215</Address>
      <PrefixSize>32</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>132.245.0.0</Address>
      <PrefixSize>16</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>150.171.32.0</Address>
      <PrefixSize>22</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>191.234.140.0</Address>
      <PrefixSize>22</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>204.79.197.215</Address>
      <PrefixSize>32</PrefixSize>
    <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>13.107.136.0</Address>
      <PrefixSize>22</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>40.108.128.0</Address>
      <PrefixSize>17</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>52.104.0.0</Address>
      <PrefixSize>14</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>104.146.128.0</Address>
      <PrefixSize>17</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>150.171.40.0</Address>
      <PrefixSize>22</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>13.107.60.1</Address>
      <PrefixSize>32</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>13.107.64.0</Address>
     <PrefixSize>18</PrefixSize>
    <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>52.112.0.0</Address>
      <PrefixSize>14</PrefixSize>
      <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Route>
      <Address>52.120.0.0</Address>
      <PrefixSize>14</PrefixSize>
    <ExclusionRoute>true</ExclusionRoute>
    </Route>
    <Proxy>
            <AutoConfigUrl>http://webproxy.corp.contoso.com/proxy.pac</AutoConfigUrl>
      </Proxy>
</VPNProfile>'

<#-- Convert ProfileXML to Escaped Format --#>
$ProfileXML = $ProfileXML -replace '<', '&lt;'
$ProfileXML = $ProfileXML -replace '>', '&gt;'
$ProfileXML = $ProfileXML -replace '"', '&quot;'

<#-- Define WMI-to-CSP Bridge Properties --#>
$nodeCSPURI = './Vendor/MSFT/VPNv2'
$namespaceName = "root\cimv2\mdm\dmmap"
$className = "MDM_VPNv2_01"

<#-- Define WMI Session --#>
$session = New-CimSession

<#-- Detect and Delete Previous VPN Profile --#>
try
{
    $deleteInstances = $session.EnumerateInstances($namespaceName, $className, $options)
    foreach ($deleteInstance in $deleteInstances)
    {
        $InstanceId = $deleteInstance.InstanceID
        if ("$InstanceId" -eq "$ProfileNameEscaped")
        {
            $session.DeleteInstance($namespaceName, $deleteInstance, $options)
            $Message = "Removed $ProfileName profile $InstanceId"
            Write-Host "$Message"
        } else {
            $Message = "Ignoring existing VPN profile $InstanceId"
            Write-Host "$Message"
        }
    }
}
catch [Exception]
{
    $Message = "Unable to remove existing outdated instance(s) of $ProfileName profile: $_"
    Write-Host "$Message"
    exit
}

<#-- Create VPN Profile --#>
try
{
    $newInstance = New-Object Microsoft.Management.Infrastructure.CimInstance $className, $namespaceName
    $property = [Microsoft.Management.Infrastructure.CimProperty]::Create("ParentID", "$nodeCSPURI", 'String', 'Key')
    $newInstance.CimInstanceProperties.Add($property)
    $property = [Microsoft.Management.Infrastructure.CimProperty]::Create("InstanceID", "$ProfileNameEscaped", 'String', 'Key')
    $newInstance.CimInstanceProperties.Add($property)
    $property = [Microsoft.Management.Infrastructure.CimProperty]::Create("ProfileXML", "$ProfileXML", 'String', 'Property')
    $newInstance.CimInstanceProperties.Add($property)

    $session.CreateInstance($namespaceName, $newInstance, $options)
    $Message = "Created $ProfileName profile."
    Write-Host "$Message"
    Write-Host "$ProfileName profile summary:"
    $session.EnumerateInstances($namespaceName, $className, $options)
}
catch [Exception]
{
    $Message = "Unable to create $ProfileName profile: $_"
    Write-Host "$Message"
    exit
}

$Message = "Script Complete"
Write-Host "$Message"

```

Microsoft 365 の除外を使用して強制トンネル VPN 接続を作成するために使用できる[Intune対応 XML ファイル](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-profile-options#apply-profilexml-using-intune)の例を以下に示します。または、「[ProfileXML 構成ファイルを作成する」](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/vpn-deploy-client-vpn-connections#create-the-profilexml-configuration-files)のガイダンスを参照して初期 XML ファイルを作成します。

注

この XML は、Intuneで使用するために書式設定されており、キャリッジ リターンや空白文字を含めることはできません。

```xml
<VPNProfile><RememberCredentials>true</RememberCredentials><DnsSuffix>corp.contoso.com</DnsSuffix><AlwaysOn>true</AlwaysOn><TrustedNetworkDetection>corp.contoso.com</TrustedNetworkDetection><NativeProfile><Servers>edge1.contoso.com</Servers><RoutingPolicyType>ForceTunnel</RoutingPolicyType><NativeProtocolType>IKEv2</NativeProtocolType><Authentication><MachineMethod>Certificate</MachineMethod></Authentication></NativeProfile><Route><Address>13.107.6.152</Address><PrefixSize>31</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>13.107.18.10</Address><PrefixSize>31</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>13.107.128.0</Address><PrefixSize>22</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>23.103.160.0</Address><PrefixSize>20</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>40.96.0.0</Address><PrefixSize>13</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>40.104.0.0</Address><PrefixSize>15</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>52.96.0.0</Address><PrefixSize>14</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>131.253.33.215</Address><PrefixSize>32</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>132.245.0.0</Address><PrefixSize>16</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>150.171.32.0</Address><PrefixSize>22</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>191.234.140.0</Address><PrefixSize>22</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>204.79.197.215</Address><PrefixSize>32</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>13.107.136.0</Address><PrefixSize>22</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>40.108.128.0</Address><PrefixSize>17</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>52.104.0.0</Address><PrefixSize>14</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>104.146.128.0</Address><PrefixSize>17</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>150.171.40.0</Address><PrefixSize>22</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>13.107.60.1</Address><PrefixSize>32</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>13.107.64.0</Address><PrefixSize>18</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>52.112.0.0</Address><PrefixSize>14</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Route><Address>52.120.0.0</Address><PrefixSize>14</PrefixSize><ExclusionRoute>true</ExclusionRoute></Route><Proxy><AutoConfigUrl>http://webproxy.corp.contoso.com/proxy.pac</AutoConfigUrl></Proxy></VPNProfile>
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/vpn/vpn-profile-options"} -->
## VPN プロファイル オプション

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-profile-options
- Service: windows-client / itpro-security
- Article date: 2025-01-27
- Summary: Windows では、ユーザーの接続方法の管理に役立つ仮想プライベート ネットワーク (VPN) プロファイル オプションが追加されます。 VPN を使用すると、ユーザーは会社のネットワークに安全なリモート アクセスを提供できます。

Windows の VPN 設定のほとんどは、Microsoft IntuneまたはMicrosoft Configuration Managerを使用して VPN プロファイルで構成できます。 VPN 設定は、[VPNv2 構成サービス プロバイダー (CSP)](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp) の **ProfileXML** ノードを使用して構成できます。

注

CSP について詳しくない場合は、「[構成サービス プロバイダー (CSP) の概要](https://learn.microsoft.com/ja-jp/windows/configuration/provisioning-packages/how-it-pros-can-use-configuration-service-providers)」をご覧ください。

次の表に VPN の設定を示します。また、設定は Intune や Configuration Manager で構成できるかどうか、または設定を構成できるのは **ProfileXML** を使用した場合のみであるのかについても示します。

| プロファイルの設定 | Intune や Configuration Manager で構成できるか |
| --- | --- |
| 接続の種類 | はい |
| ルーティング: 分割トンネル ルート | はい(除外ルートを除く) |
| ルーティング: 強制トンネル | はい |
| 認証 (EAP) | はい(接続の種類が組み込まれている場合) |
| 条件付きアクセス | はい |
| 名前解決: NRPT | はい |
| 名前解決: DNS サフィックス | なし |
| 名前解決: 永続的 | なし |
| 自動トリガー: アプリ トリガー | はい |
| 自動トリガー: 名前トリガー | はい |
| 自動トリガー: 常にオン | はい |
| 自動トリガー: 信頼されたネットワークの検出 | なし |
| LockDown | なし |
| Windows 情報保護 (WIP) | はい |
| トラフィック フィルター | はい |
| プロキシの設定 | はい(PAC/WPAD ファイルまたはサーバーとポート別) |

注

VPN プロキシ設定は、Force Tunnel Connectionsでのみ使用されます。 スプリット トンネル Connectionsでは、一般的なプロキシ設定が使用されます。

ユーザーが VPN プロファイルを単一の blob として展開できるようにするために、ProfileXML ノードが VPNv2 CSP に追加されました。 このノードは、MDM でまだサポートされていない機能を持つプロファイルをデプロイする場合に役立ちます。 その他の例については、 [ProfileXML XSD](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-profile-xsd) に関する記事を参照してください。

### サンプルのネイティブ VPN プロファイル

次の例は、ネイティブ VPN プロファイルのサンプルです。 この blob は ProfileXML ノードに分類されます。

```xml
<VPNProfile>
  <ProfileName>TestVpnProfile</ProfileName>
  <NativeProfile>
    <Servers>testServer.VPN.com</Servers>
    <NativeProtocolType>IKEv2</NativeProtocolType>

    <!--Sample EAP profile (PEAP)-->
    <Authentication>
      <UserMethod>Eap</UserMethod>
      <Eap>
       <Configuration>
          <EapHostConfig xmlns="http://www.microsoft.com/provisioning/EapHostConfig">
            <EapMethod>
              <Type xmlns="http://www.microsoft.com/provisioning/EapCommon">25</Type>
              <VendorId xmlns="http://www.microsoft.com/provisioning/EapCommon">0</VendorId>
              <VendorType xmlns="http://www.microsoft.com/provisioning/EapCommon">0</VendorType>
              <AuthorId xmlns="http://www.microsoft.com/provisioning/EapCommon">0</AuthorId>
            </EapMethod>
            <Config xmlns="http://www.microsoft.com/provisioning/EapHostConfig">
              <Eap xmlns="http://www.microsoft.com/provisioning/BaseEapConnectionPropertiesV1">
                <Type>25</Type>
                <EapType xmlns="http://www.microsoft.com/provisioning/MsPeapConnectionPropertiesV1">
                  <ServerValidation>
                    <DisableUserPromptForServerValidation>true</DisableUserPromptForServerValidation>
                    <ServerNames></ServerNames>
                    <TrustedRootCA>d2 d3 8e ba 60 ca a1 c1 20 55 a2 e1 c8 3b 15 ad 45 01 10 c2 </TrustedRootCA>
                    <TrustedRootCA>d1 76 97 cc 20 6e d2 6e 1a 51 f5 bb 96 e9 35 6d 6d 61 0b 74 </TrustedRootCA>
                  </ServerValidation>
                  <FastReconnect>true</FastReconnect>
                  <InnerEapOptional>false</InnerEapOptional>
                  <Eap xmlns="http://www.microsoft.com/provisioning/BaseEapConnectionPropertiesV1">
                    <Type>13</Type>
                    <EapType xmlns="http://www.microsoft.com/provisioning/EapTlsConnectionPropertiesV1">
                      <CredentialsSource>
                        <CertificateStore>
                          <SimpleCertSelection>true</SimpleCertSelection>
                        </CertificateStore>
                      </CredentialsSource>
                      <ServerValidation>
                        <DisableUserPromptForServerValidation>true</DisableUserPromptForServerValidation>
                        <ServerNames></ServerNames>
                        <TrustedRootCA>d2 d3 8e ba 60 ca a1 c1 20 55 a2 e1 c8 3b 15 ad 45 01 10 c2 </TrustedRootCA>
                        <TrustedRootCA>d1 76 97 cc 20 6e d2 6e 1a 51 f5 bb 96 e9 35 6d 6d 61 0b 74 </TrustedRootCA>
                      </ServerValidation>
                      <DifferentUsername>false</DifferentUsername>
                      <PerformServerValidation xmlns="http://www.microsoft.com/provisioning/EapTlsConnectionPropertiesV2">true</PerformServerValidation>
                      <AcceptServerName xmlns="http://www.microsoft.com/provisioning/EapTlsConnectionPropertiesV2">false</AcceptServerName>
                      <TLSExtensions xmlns="http://www.microsoft.com/provisioning/EapTlsConnectionPropertiesV2">
                        <FilteringInfo xmlns="http://www.microsoft.com/provisioning/EapTlsConnectionPropertiesV3">
                          <EKUMapping>
                            <EKUMap>
                              <EKUName>AAD Conditional Access</EKUName>
                              <EKUOID>1.3.6.1.4.1.311.87</EKUOID>
                            </EKUMap>
                          </EKUMapping>
                          <ClientAuthEKUList Enabled="true">
                            <EKUMapInList>
                              <EKUName>AAD Conditional Access</EKUName>
                            </EKUMapInList>
                          </ClientAuthEKUList>
                        </FilteringInfo>
                      </TLSExtensions>
                    </EapType>
                  </Eap>
                  <EnableQuarantineChecks>false</EnableQuarantineChecks>
                  <RequireCryptoBinding>true</RequireCryptoBinding>
                  <PeapExtensions>
                    <PerformServerValidation xmlns="http://www.microsoft.com/provisioning/MsPeapConnectionPropertiesV2">true</PerformServerValidation>
                    <AcceptServerName xmlns="http://www.microsoft.com/provisioning/MsPeapConnectionPropertiesV2">false</AcceptServerName>
                  </PeapExtensions>
                </EapType>
              </Eap>
            </Config>
          </EapHostConfig>
        </Configuration>
      </Eap>
    </Authentication>

    <!--Sample routing policy: in this case, this is a split tunnel configuration with two routes configured-->
    <RoutingPolicyType>SplitTunnel</RoutingPolicyType>
    <DisableClassBasedDefaultRoute>true</DisableClassBasedDefaultRoute>
  </NativeProfile>
    <Route>
    <Address>192.168.0.0</Address>
    <PrefixSize>24</PrefixSize>
  </Route>
  <Route>
    <Address>10.10.0.0</Address>
    <PrefixSize>16</PrefixSize>
  </Route>

  <!--VPN will be triggered for the two apps specified here-->
  <AppTrigger>
    <App>
      <Id>Microsoft.MicrosoftEdge_8wekyb3d8bbwe</Id>
    </App>
  </AppTrigger>
  <AppTrigger>
    <App>
      <Id>C:\windows\system32\ping.exe</Id>
    </App>
  </AppTrigger>

  <!--Example of per-app VPN. This configures traffic filtering rules for two apps. Internet Explorer is configured for force tunnel, meaning that all traffic allowed through this app must go over VPN. Microsoft Edge is configured as split tunnel, so whether data goes over VPN or the physical interface is dictated by the routing configuration.-->
  <TrafficFilter>
    <App>
      <Id>%ProgramFiles%\Internet Explorer\iexplore.exe</Id>
    </App>
    <Protocol>6</Protocol>
    <LocalPortRanges>10,20-50,100-200</LocalPortRanges>
    <RemotePortRanges>20-50,100-200,300</RemotePortRanges>
    <RemoteAddressRanges>30.30.0.0/16,10.10.10.10-20.20.20.20</RemoteAddressRanges>
    <RoutingPolicyType>ForceTunnel</RoutingPolicyType>
  </TrafficFilter>
  <TrafficFilter>
    <App>
      <Id>Microsoft.MicrosoftEdge_8wekyb3d8bbwe</Id>
    </App>
    <LocalAddressRanges>3.3.3.3/32,1.1.1.1-2.2.2.2</LocalAddressRanges>
  </TrafficFilter>

  <!--Name resolution configuration. The AutoTrigger node configures name-based triggering. In this profile, the domain "hrsite.corporate.contoso.com" triggers VPN.-->
  <DomainNameInformation>
    <DomainName>hrsite.corporate.contoso.com</DomainName>
    <DnsServers>1.2.3.4,5.6.7.8</DnsServers>
    <WebProxyServers>5.5.5.5</WebProxyServers>
    <AutoTrigger>true</AutoTrigger>
  </DomainNameInformation>
  <DomainNameInformation>
    <DomainName>.corp.contoso.com</DomainName>
    <DnsServers>10.10.10.10,20.20.20.20</DnsServers>
    <WebProxyServers>100.100.100.100</WebProxyServers>
  </DomainNameInformation>

  <!--EDPMode is turned on for the enterprise ID "corp.contoso.com". When a user accesses an app with that ID, VPN will be triggered.-->
  <EdpModeId>corp.contoso.com</EdpModeId>
  <RememberCredentials>true</RememberCredentials>

  <!--Always On is turned off, and triggering VPN for the apps and domain name specified earlier in the profile will not occur if the user is connected to the trusted network "contoso.com".-->
  <AlwaysOn>false</AlwaysOn>
  <DnsSuffix>corp.contoso.com</DnsSuffix>
  <TrustedNetworkDetection>contoso.com</TrustedNetworkDetection>
  <Proxy>
    <Manual>
      <Server>HelloServer</Server>
    </Manual>
    <AutoConfigUrl>Helloworld.Com</AutoConfigUrl>
  </Proxy>

  <!--Device compliance is enabled and an alternate certificate is specified for domain resource authentication.-->
  <DeviceCompliance>
        <Enabled>true</Enabled>
        <Sso>
            <Enabled>true</Enabled>
            <Eku>This is my Eku</Eku>
            <IssuerHash>This is my issuer hash</IssuerHash>
        </Sso>
    </DeviceCompliance>
</VPNProfile>
```

### サンプルのプラグイン VPN プロファイル

次の例は、プラグイン VPN プロファイルのサンプルです。 この blob は ProfileXML ノードに分類されます。

```xml
<VPNProfile>
    <ProfileName>TestVpnProfile</ProfileName>
    <PluginProfile>
        <ServerUrlList>testserver1.contoso.com;testserver2.contoso..com</ServerUrlList>
        <PluginPackageFamilyName>JuniperNetworks.JunosPulseVpn_cw5n1h2txyewy</PluginPackageFamilyName>
        <CustomConfiguration>&lt;pulse-schema&gt;&lt;isSingleSignOnCredential&gt;true&lt;/isSingleSignOnCredential&gt;&lt;/pulse-schema&gt;</CustomConfiguration>
    </PluginProfile>
    <Route>
        <Address>192.168.0.0</Address>
        <PrefixSize>24</PrefixSize>
    </Route>
    <Route>
        <Address>10.10.0.0</Address>
        <PrefixSize>16</PrefixSize>
    </Route>
    <AppTrigger>
        <App>
            <Id>Microsoft.MicrosoftEdge_8wekyb3d8bbwe</Id>
        </App>
    </AppTrigger>
    <AppTrigger>
        <App>
            <Id>%ProgramFiles%\Internet Explorer\iexplore.exe</Id>
        </App>
    </AppTrigger>
    <TrafficFilter>
        <App>
            <Id>%ProgramFiles%\Internet Explorer\iexplore.exe</Id>
        </App>
        <Protocol>6</Protocol>
        <LocalPortRanges>10,20-50,100-200</LocalPortRanges>
        <RemotePortRanges>20-50,100-200,300</RemotePortRanges>
        <RemoteAddressRanges>30.30.0.0/16,10.10.10.10-20.20.20.20</RemoteAddressRanges>
        <!--<RoutingPolicyType>ForceTunnel</RoutingPolicyType>-->
    </TrafficFilter>
    <TrafficFilter>
        <App>
            <Id>Microsoft.MicrosoftEdge_8wekyb3d8bbwe</Id>
        </App>
        <LocalAddressRanges>3.3.3.3/32,1.1.1.1-2.2.2.2</LocalAddressRanges>
    </TrafficFilter>
    <TrafficFilter>
        <App>
            <Id>Microsoft.MicrosoftEdge_8wekyb3d8bbwe</Id>
        </App>
        <Claims>O:SYG:SYD:(A;;CC;;;AU)</Claims>
        <!--<RoutingPolicyType>SplitTunnel</RoutingPolicyType>-->
    </TrafficFilter>
    <DomainNameInformation>
        <DomainName>corp.contoso.com</DomainName>
        <DnsServers>1.2.3.4,5.6.7.8</DnsServers>
        <WebProxyServers>5.5.5.5</WebProxyServers>
        <AutoTrigger>false</AutoTrigger>
    </DomainNameInformation>
    <DomainNameInformation>
        <DomainName>corp.contoso.com</DomainName>
        <DnsServers>10.10.10.10,20.20.20.20</DnsServers>
        <WebProxyServers>100.100.100.100</WebProxyServers>
    </DomainNameInformation>
    <!--<EdpModeId>corp.contoso.com</EdpModeId>-->
    <RememberCredentials>true</RememberCredentials>
    <AlwaysOn>false</AlwaysOn>
    <DnsSuffix>corp.contoso.com</DnsSuffix>
    <TrustedNetworkDetection>contoso.com,test.corp.contoso.com</TrustedNetworkDetection>
    <Proxy>
        <Manual>
            <Server>HelloServer</Server>
        </Manual>
        <AutoConfigUrl>Helloworld.Com</AutoConfigUrl>
    </Proxy>
</VPNProfile>
```

### Intune を使用した ProfileXML の適用

ProfileXML を使用して設定を構成した後、[Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)でカスタム プロファイルを作成できます。 作成した後、このプロファイルをデバイスに展開します。

1. [Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)にサインインします。
2. **[デバイス]**&gt;**[構成プロファイル]**&gt;**[プロファイルの作成]** を選択します。
3. 次のプロパティを入力します:

    - **プラットフォーム**: **[Windows 10 以降**] を選択します
    - **[プロファイル]**: **[テンプレート]**&gt;**[カスタム]**を選択します。
4. **[作成]** を選択します。
5. **[基本]**では、次のプロパティを入力します:

    - **[名前]**: プロファイルのために、説明的な名前を入力します。 プロファイルに名前を付けることで、後で簡単に識別できます。
    - **[説明]**: プロファイルの説明を入力します。 この設定は省略可能ですが、推奨されます。
6. **[次へ]** を選択します。
7. [ **構成設定]** で、次のプロパティを入力します。

    - **[OMA-URI]**: `./user/vendor/MSFT/VPNv2/Your_VPN profile name_/ProfileXML` を入力します。
    - **データ型**: [ `String (XML file)`] を選択します。
    - **値**: XML ファイルを参照して選択します。

    これらの設定の詳細については、「[Intuneで Windows デバイスのカスタム設定を使用する](https://learn.microsoft.com/ja-jp/mem/intune/configuration/custom-settings-windows-10)」を参照してください。
8. [ **次へ**] を選択し、ポリシーの構成を続行します。 具体的な手順と推奨事項については、「[Intuneでカスタム設定を使用してプロファイルを作成](https://learn.microsoft.com/ja-jp/mem/intune/configuration/custom-settings-configure)する」を参照してください。

### 詳細情報

- [Intuneで VPN サーバーに接続する VPN プロファイルを作成する](https://learn.microsoft.com/ja-jp/mem/intune/configuration/vpn-settings-configure)
- [VPNv2 構成サービス プロバイダー (CSP) リファレンス](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp)
- [VPN プロファイルを構成マネージャーで作成する方法](https://learn.microsoft.com/ja-jp/previous-versions/system-center/system-center-2012-R2/dn261200%28v=technet.10%29)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/vpn/vpn-routing"} -->
## VPN ルーティングの決定

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-routing
- Service: windows-client / itpro-security
- Article date: 2025-01-27
- Summary: VPN を介してすべてのデータを送信するか、選択したデータのみを送信する方法について説明します。 選択するものは、容量計画とセキュリティの期待に影響します。

ネットワーク ルートは、送信トラフィックに使用するインターフェイスをスタックで判断する際に必要となります。 VPN 構成に関する最も重要な決定事項の 1 つは、すべてのデータを VPN 経由で送信するか (*強制トンネル*)、または一部のデータのみを VPN 経由で送信するか (*分割トンネル*) という点です。 この決定は、接続からの構成、容量計画、およびセキュリティの期待に影響します。

### 分割トンネル構成

分割トンネル構成では、VPN を経由するようにルートを指定することができ、他のすべてのトラフィックは物理インターフェイスを経由します。

ルートは、[VPNv2 構成サービス プロバイダー (CSP)](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp) の`VPNv2/<ProfileName>/RouteList`設定を使用して構成できます。

一覧の各ルート 項目に対して、次のオプションを構成できます。

- **アドレス**: `VPNv2/<ProfileName>/RouteList/<routeRowId>/Address`
- **プレフィックス サイズ**: `VPNv2/<ProfileName>/RouteList/<routeRowId>/Prefix`
- **除外ルート**: V`VPNv2/<ProfileName>/RouteList/<routeRowId>/ExclusionRoute`

Windows VPN では、物理インターフェイスを経由してはならない除外ルートを指定できます。

ルートは、UWP VPN アプリ用のサーバーを介して接続するときに追加することもできます。

### 強制トンネル構成

強制トンネル構成では、すべてのトラフィックが VPN を経由します。 強制トンネルは既定の構成であり、ルートが指定されていない場合に有効になります。

フォース トンネルの唯一の影響は、ルーティング エントリの操作です。VPN V4 と V6 の既定のルート ( *0.0.0.0/0* など) は、他のインターフェイスのメトリックよりも低いメトリックでルーティング テーブルに追加されます。 この構成は、物理インターフェイスに特定のルートがない限り、VPN 経由でトラフィックを送信します。

- 組み込みの VPN の場合、MDM 設定を使用して決定が制御されます `VPNv2/ProfileName/NativeProfile/RoutingPolicyType`
- UWP VPN プラグインの場合、アプリは プロパティを制御します。 VPN プラグインが IPv4 と IPv6 の既定のルートを唯一の 2 つの包含ルートとして示している場合、VPN プラットフォームは接続を強制的にトンネリング済みとしてマークします

### ルーティングの構成

XML 構成については、「[VPN プロファイル オプション](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-profile-options)」と「[VPNv2 CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp)」をご覧ください。

Microsoft Intuneで VPN プロファイルを構成する場合は、スプリット トンネル構成を有効にすることができます。

[Image: 分割トンネル。]

有効にすると、VPN 接続を使用する必要があるルートを追加できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/vpn/vpn-security-features"} -->
## VPN セキュリティ機能

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-security-features
- Service: windows-client / itpro-security
- Article date: 2025-01-27
- Summary: LockDown VPN やトラフィック フィルターなど、VPN のセキュリティ機能について説明します。

### Hyper-V ベースのコンテナーと VPN

Windows では、Microsoft Defender Application GuardやWindows サンドボックスなど、さまざまな種類の Hyper-V ベースのコンテナーがサポートされています。 Microsoft 以外の VPN ソリューションを使用する場合、Hyper-V ベースのコンテナーがインターネットにシームレスに接続できない場合があり、接続の問題を解決するために構成の変更が必要になる場合があります。

たとえば、Cisco AnyConnect VPN: [Cisco AnyConnect Secure Mobility Client Administrator Guide: VM ベースのサブシステムに関する接続の問題](https://www.cisco.com/c/en/us/td/docs/security/vpn_client/anyconnect/anyconnect410/administration/guide/b-anyconnect-admin-guide-4-10/troubleshoot-anyconnect.html#Cisco_Task_in_List_GUI.dita_3a9a8101-f034-4e9b-b24a-486ee47b5e9f)に関する回避策について説明します。

### トラフィック フィルター

トラフィック フィルターを使用すると、組織はポリシーに基づいて企業ネットワークに許可されるトラフィックを決定できます。 IT 管理者は、トラフィック フィルターを使用して、インターフェイス固有のファイアウォール規則を VPN インターフェイスに適用できます。

トラフィック フィルター ルールには、次の 2 種類があります。

- **アプリベースのルール** は、アプリから VPN インターフェイスへのトラフィックのみを許可するようにマークできるアプリケーションの一覧で構成されます
- **トラフィック ベースの規則** は、5 タプル ポリシー (ポート、アドレス、プロトコル) で構成され、ルールに一致するトラフィックのみが VPN インターフェイスを通過できるように指定できます

*OR* によってリンクされるルールのセットを指定できます。 各セット内には、アプリベースのルールとトラフィックベースのルールがあります。 セット内のすべてのプロパティは *AND* によってリンクされます。 ルールは、アプリごとのレベルまたはデバイスごとのレベルで適用できます。

たとえば、IT 管理者は、次を指定する規則を定義できます。

- *HR アプリ*は VPN を経由し、ポート *4545* にのみアクセスできます
- *Finance アプリ*は VPN 経由で許可され、ポート *5889* で *10.10.0.40 から 10.10.0.201* のリモート IP 範囲にのみアクセスできます。
- デバイス上の他のすべてのアプリは、ポート *80* または *443* にのみアクセスできます

### トラフィック フィルターの構成

XML 構成については、「[VPN プロファイル オプション](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/vpn/vpn-profile-options)」と「[VPNv2 CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/vpnv2-csp)」をご覧ください。

次の図は、Microsoft Intuneを使用して VPN プロファイル構成ポリシーでトラフィック ルールを構成するインターフェイスを示しています。

[Image: 管理センターからの VPN プロファイルの作成Microsoft Intune。]

### ロックダウン VPN

ロックダウンで構成された VPN プロファイルでデバイスが保護されている場合、許可されるのは、VPN インターフェイスのネットワーク トラフィックのみです。 この API には次の機能があります。

- システムは常に VPN の接続を維持しようとします
- ユーザーが VPN 接続を切断できない
- ユーザーが VPN プロファイルを削除または変更できない
- VPN LockDown プロファイルでは、強制トンネル接続が使用されます
- VPN 接続が使用できない場合、送信ネットワーク トラフィックはブロックされます
- デバイスで許可される VPN LockDown プロファイルは 1 つだけです

注

組み込みの VPN の場合、LockDown VPN はインターネット キー Exchange バージョン 2 (IKEv2) 接続の種類でのみ使用できます。

注意

LockDown VPN をデプロイする場合は、結果として得られる接続で VPN 接続が確立されていないネットワーク トラフィックを送受信できないため、注意してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/wi-fi-protection"} -->
## Wi-Fi 保護 (WPA3、OWE、Wi-Fi 7)

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/wi-fi-protection
- Service: windows-client / itpro-security
- Article date: 2026-11-03
- Summary: Windows Wi-Fi は、Wi-Fi ネットワークに接続するときに、業界標準の認証と暗号化の方法をサポートします。

### 接続 Wi-Fi の概要

Windows Wi-Fi は、Wi-Fi ネットワークに接続するときに、業界標準の認証と暗号化の方法をサポートします。 Wi-Fi Protected Access (WPA) は、高度なデータ暗号化と優れたユーザー認証を提供するために Wi-Fi Alliance (WFA) によって定義されたセキュリティ標準です。

Wi-Fi 認証の現在のセキュリティ標準は WPA3 であり、WPA2 以前のセキュリティ プロトコルと比較して、より安全で信頼性の高い接続方法を提供します。 Windows では、WPA3 Personal、WPA3 Enterprise、WPA3 Enterprise 192 ビット Suite B の 3 つの WPA3 モードがサポートされています。

Windows 11 には、新しい H2E プロトコルを使用した WPA3 Personal と WPA3 Enterprise 192 ビット スイート B が含まれています。Windows 11 では、強化されたサーバー証明書検証と、EAP-TLS 認証を使用した認証用の TLS 1.3 を含む WPA3 Enterprise もサポートされています。

また、ワイヤレス デバイスがパブリック Wi-Fi ホットスポットへの暗号化された接続を確立できるようにするテクノロジである Opportunistic Wireless Encryption (OWE) も含まれています。

###  Wi-Fi 7: 企業向け Game-Changer

2025 年 9 月以降、Windows 11 (バージョン 24H2 以降) では、Wi-Fi 7 のサポートによるワイヤレス ネットワークの大幅な進歩が導入されています。 組織は、Wi-Fi 7 アクセス ポイントを備えた最新のエンタープライズ環境に最適な、より高速な速度、より高いスループット、向上した信頼性、強化されたセキュリティを活用できるようになりました。

Wi-Fi 7 for enterprise は、高密度、高スループットのシナリオで信頼性の高い接続をサポートするとともに、進化するセキュリティ ニーズに対応するように設計されています。

**なぜ Wi-Fi 7 が企業にとって重要なのか**

- 必須の WPA3-Enterprise 認証によるセキュリティの強化
- シームレス ローミングとエンタープライズ接続の機能強化
- マルチリンク操作(MLO)によるパフォーマンスと信頼性の向上

セキュリティは共通の責任です。 ハードウェアとソフトウェアのエコシステム間でのコラボレーションを通じて、Windows からクラウドに至るまで、より堅牢性の高いシステムを構築することで、設計上および既定でセキュリティで保護され、デジタル エクスペリエンスのすべてのレイヤーで信頼を実現できます。

Wi-Fi 7 for enterprise は、エンタープライズ ネットワークに接続するすべてのデバイスで、より強力な暗号化プロトコル、ブルートフォース攻撃への耐性、転送中の機密データの強化された保護の恩恵を受けられるようにします。 WPA3-Enterprise を強制することで、Wi-Fi 7 は従来の脆弱性を排除し、最新のエンタープライズ環境で安全で高性能な接続のための新しいベースラインを設定するのに役立ちます。 [Microsoft Intune で Windows デバイスの Wi-Fi 設定をインポート](https://learn.microsoft.com/ja-jp/intune/intune-service/configuration/wi-fi-settings-import-windows-8-1#import-the-wi-fi-settings-into-intune)する方法について説明します。

**組織 Wi-Fi 7 つの利点を解き放つ**

Windows でのエンタープライズ接続向け Wi-Fi 7 は、エコシステム全体の緊密なコラボレーションの成果です。 Wi-Fi シリコンベンダーと Wi-Fi エンタープライズアクセスポイントメーカーが協力して、Wi-Fi 7が実際のエンタープライズ展開に備えられるように支援します。

Wi-Fi 7 を有効にするための前提条件:

- **Wi-Fi 7 対応 Windows リリース:**デバイスは、Windows 11 バージョン 24H2 で、2025 年 9 月のプレビューのセキュリティ以外の更新プログラム以降で更新されている必要があります。
- **Wi-Fi 7 対応 Windows Enterprise ノート PC** デバイスには、Wi-Fi 7 対応チップセットが搭載されている必要があります。
- 認定 **Windows Wi-Fi 7 ドライバーのサポート:**エンタープライズ Wi-Fi ドライバーを更新し、Windows の Wi-Fi 7 エンタープライズ機能について検証します。 Wi-Fi 7 ドライバーは、デバイスの相手先ブランド供給 (OEM) または独立系ハードウェア ベンダ (IHV) から入手できます。 具体的なリリース日については、OEM/Wi-Fi チップの製造元に直接お問い合わせください。
- **Wi-Fi 7 Enterprise アクセス ポイント:**organizationに Wi-Fi 7 個のエンタープライズ グレードのアクセス ポイントを展開します。 これらのコンポーネントを配置することで、企業環境全体で次世代のワイヤレス接続を有効にする準備が整います。 そこで、ユーザーとワークロードに強化されたパフォーマンス、セキュリティ、接続性を提供するのを今すぐ始めましょう。

#### 詳細情報

- [Wi-Fi 7とは何ですか? |Microsoft Surface](https://www.microsoft.com/surface/do-more-with-surface/what-is-wi-fi-7?msockid=2e2db92eb35264542b1eac7eb27f659f)
- [エンタープライズ接続のための Wi-Fi 7 のご紹介](https://techcommunity.microsoft.com/blog/windows-itpro-blog/introducing-wi-fi-7-for-enterprise-connectivity/4456751)
- [Microsoft Intune で Windows デバイスの Wi-Fi 設定をインポートする](https://learn.microsoft.com/ja-jp/intune/intune-service/configuration/wi-fi-settings-import-windows-8-1)
- [Windows でのより高速で安全な Wi-Fi](https://support.microsoft.com/windows/faster-and-more-secure-wi-fi-in-windows-26177a28-38ed-1a8e-7eca-66f24dc63f09)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/windows-firewall"} -->
## Windows ファイアウォール

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall
- Service: windows-client / itpro-security
- Article date: 2026-11-03
- Summary: Windows ファイアウォールのセキュリティ機能の概要について説明します。

### Windows ファイアウォールの概要

Windows ファイアウォールは、多層セキュリティ モデルの重要な部分です。 ホストベースの双方向ネットワーク トラフィック フィルタリングを提供し、デバイスが接続するネットワークの種類に基づいて、ローカル デバイスに出入りする承認されていないトラフィックをブロックします。

Windows ファイアウォールには、次の利点があります。

- **ネットワーク セキュリティの脅威のリスクを軽減し**ます。Windows ファイアウォールは、IP アドレス、ポート、プログラム パスなど、多くのプロパティによるトラフィックを制限または許可するルールを持つデバイスの攻撃対象領域を減らします。 この機能により、管理性が向上し、攻撃が成功する可能性が低くなります。
- **機密データと知的財産の保護**: インターネット プロトコル セキュリティ (IPSec) と統合することにより、Windows ファイアウォールは、認証されたエンドツーエンドのネットワーク通信を適用する簡単な方法を提供します。 信頼できるネットワーク リソースへのスケーラブルで階層化されたアクセスを提供し、データの整合性を強制し、必要に応じてデータの機密性を保護します。
- **既存の投資の価値を拡張**: Windows ファイアウォールはオペレーティング システムに含まれるホスト ベースのファイアウォールであるため、追加のハードウェアやソフトウェアは必要ありません。 Windows ファイアウォールは、文書化されたアプリケーション プログラミング インターフェイス (API) を通じて既存の Microsoft 以外のネットワーク セキュリティ ソリューションを補完するようにも設計されています。

Windows 11 では、Windows ファイアウォールの分析とデバッグが容易になります。 IPSec の動作は、Windows 用のインボックス、クロス コンポーネント ネットワーク診断ツールである Packet Monitor と統合されています。 さらに、Windows ファイアウォール イベント ログが強化され、監査で特定のイベントを担当した特定のフィルターを特定できます。 この機能により、サードパーティ製ツールに依存することなく、ファイアウォールの動作とリッチ パケット キャプチャの分析が可能になります。

管理者は、Microsoft Intune^[\[3\]](https://learn.microsoft.com/ja-jp/windows/security/overview#references)^ のエンドポイント セキュリティ ノードにあるファイアウォールおよびファイアウォール規則ポリシー テンプレートを使用して、その他の設定を構成できます。このテンプレートは、ファイアウォール構成サービス プロバイダー (CSP) からのプラットフォーム サポートを使用し、これらの設定を Windows エンドポイントに適用します。

Windows のファイアウォール構成サービス プロバイダー (CSP) では、各アトミック ブロック内でファイアウォール規則を適用するために、オールオアナッシングのアプローチが適用されます。 以前は、CSP がブロック内のいずれかのルールで問題が発生した場合、そのルールの処理を停止し、後続のルールの処理を停止したため、部分的に展開されたルール ブロックにセキュリティ ギャップが残る可能性があります。 これで、ブロックのいずれかのルールを正常に適用できない場合、CSP は後続のルールの処理を停止し、そのアトミック ブロックからすべてのルールをロールバックし、部分的に展開されたルール ブロックのあいまいさを排除します。

**詳細情報:**

- [Windows ファイアウォールの概要](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall)
- [Firewall CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp)

### Windows ファイアウォールの詳細

Windows ファイアウォールは、デバイスに出入りするネットワーク トラフィックをフィルター処理してデバイスの保護に役立つセキュリティ機能です。 このトラフィックは、送信元と宛先の IP アドレス、IP プロトコル、送信元と宛先のポート番号など、いくつかの条件に基づいてフィルター処理できます。 Windows ファイアウォールは、デバイスにインストールされているサービスとアプリケーションに基づいてネットワーク トラフィックをブロックまたは許可するように構成できます。 これにより、ネットワーク トラフィックを、ネットワーク上の通信が明示的に許可されているアプリケーションとサービスのみに制限できます。

Windows ファイアウォールはホスト ベースのファイアウォールであり、オペレーティング システムに含まれており、すべての Windows エディションで既定で有効になっています。

Windows ファイアウォールでは、インターネット プロトコル セキュリティ (IPsec) がサポートされています。これを使用して、デバイスと通信しようとしているすべてのデバイスに認証を要求することができます。 認証が必要な場合、 *信頼できるデバイス* として認証できないデバイスは、デバイスと通信できません。 IPsec を使用すると、悪意のあるユーザーがネットワークに接続しているネットワーク パケット アナライザによってトラフィックが読み取られないように、特定のネットワーク トラフィックを暗号化する必要があります。

Windows ファイアウォールは、 [ネットワーク ロケーション認識](https://learn.microsoft.com/ja-jp/windows/win32/winsock/network-location-awareness-service-provider-nla--2) とも連携するため、デバイスが接続されているネットワークの種類に適したセキュリティ設定を適用できます。 たとえば、Windows ファイアウォールでは、デバイスがコーヒー ショップの Wi-Fi に接続されている場合は *パブリック ネットワーク* プロファイルを適用し、デバイスがホーム ネットワークに接続されている場合は *プライベート ネットワーク* プロファイルを適用できます。 これにより、パブリック ネットワークに対してより制限の厳しい設定を適用して、デバイスのセキュリティを高めることができます。

[Image: Windows セキュリティ アプリを示すスクリーンショット。]

### 実際の適用例

Windows ファイアウォールには、organization のネットワーク セキュリティの課題に対処するためのいくつかの利点があります。

- ネットワーク セキュリティの脅威のリスクの軽減: デバイスの攻撃対象領域を減らすことで、Windows ファイアウォールは多層防御モデルに追加の防御レイヤーを提供します。 これにより、管理性が向上し、攻撃が成功する可能性が低くなります
- 機密データと知的財産の保護: Windows ファイアウォールは IPsec と統合され、認証されたエンドツーエンドのネットワーク通信を適用する簡単な方法を提供します。 これにより、信頼できるネットワーク リソースへのスケーラブルで階層化されたアクセスが可能になり、データの整合性を強化し、必要に応じてデータの機密性を保護できます
- 既存の投資の拡張価値: Windows ファイアウォールは、オペレーティング システムに含まれるホスト ベースのファイアウォールなので、追加のハードウェアやソフトウェアは必要ありません。 また、文書化された API を通じて既存の Microsoft 以外のネットワーク セキュリティ ソリューションを補完するように設計されています

### Windows エディションとライセンスに関する要件

次の表は、Windows ファイアウォールをサポートする Windows エディションの一覧です。

| Windows Pro | Windows Enterprise | Windows Pro Education/SE | Windows Education |
| --- | --- | --- | --- |
| はい | はい | はい | はい |

Windows ファイアウォールのライセンス資格は、次のライセンスによって付与されます。

| Windows Pro/Pro Education/SE | Windows Enterprise E3 | Windows Enterprise E5 | Windows Education A3 | Windows Education A5 |
| --- | --- | --- | --- | --- |
| はい | はい | はい | はい | はい |

Windows ライセンスの詳細については、「[Windows ライセンスの概要](https://learn.microsoft.com/ja-jp/windows/whats-new/windows-licensing)」を参照してください。

### 概念

Windows ファイアウォールの既定の動作は次のとおりです。

- 要求または*規則*に一致しない限り、すべての着信トラフィックをブロックする
- *規則*に一致しない限り、すべての送信トラフィックを許可する

#### ファイアウォール規則

*ファイアウォール規則は* 、許可またはブロックされたネットワーク トラフィック、およびこれが発生する条件を識別します。 このルールは、トラフィックを識別するための次のような条件の広範な選択肢を提供します:

- アプリケーション、サービス、またはプログラム名
- 送信元と宛先の IP アドレス
- 既定のゲートウェイ、DHCP サーバー、DNS サーバー、ローカル サブネットなどの動的な値を使用可能
- プロトコル名または種類。 トランスポート層プロトコル、TCP および UDP の場合は、ポートまたはポート範囲を指定できます。 カスタム プロトコルの場合、IP プロトコルを表す 0 から 255 までの数値を使用できます
- インターフェイスの種類
- ICMP/ICMPv6 トラフィックの種類とコード

#### ファイアウォール プロファイル

Windows ファイアウォールには、ドメイン、プライベート、パブリックの 3 つのネットワーク プロファイルが用意されています。 ネットワーク プロファイルは、ルールの割り当てに使用されます。 たとえば、特定のアプリケーションがプライベート ネットワーク上で通信することを許可し、パブリック ネットワーク上では通信を許可しないようにすることができます。

#####  ドメイン ネットワーク

ドメイン *ネットワーク* プロファイルは、ドメイン コントローラーの可用性を検出すると、Active Directory ドメインに参加しているデバイスに自動的に適用されます。 このネットワーク プロファイルを手動で設定することはできません。

ヒント

*ドメイン ネットワーク*を検出するもう 1 つのオプションは、[NetworkListManager ポリシー CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-networklistmanager) でポリシー設定を構成することです。これは、Microsoft Entra に参加しているデバイスにも適用されます。

#####  プライベート ネットワーク

*プライベート ネットワーク* プロファイルは、ホーム ネットワークなどのプライベート ネットワーク用に設計されています。 管理者がネットワーク インターフェイスで手動で設定できます。

#####  パブリック ネットワーク

*パブリック ネットワーク* プロファイルは、Wi-Fi ホットスポット、コーヒー ショップ、空港、ホテルなどのパブリック ネットワークに対するより高いセキュリティを念頭に置いて設計されています。これは、未識別ネットワークの既定のプロファイルです。

ヒント

PowerShell コマンドレット `Get-NetConnectionProfile` を使用して、アクティブ ネットワーク カテゴリ (`NetworkCategory`) を取得します。 PowerShell コマンドレット `Set-NetConnectionProfile` を使用して、 *プライベート* と *パブリック*の間でカテゴリを切り替えます。

### Windows ファイアウォールを無効にする

インターネット プロトコル セキュリティ (IPsec) 接続セキュリティ規則を使用する機能、ネットワーク フィンガープリントを使用する攻撃からのネットワーク保護、Windows サービスのセキュリティ強化機能、 [起動時フィルター](https://learn.microsoft.com/ja-jp/windows/win32/fwp/basic-operation)など、他の利点が失われることを理由に、Windows ファイアウォールを無効にしないことをお勧めします。 Microsoft 以外のファイアウォール ソフトウェアでは、互換性のために無効にする必要がある Windows ファイアウォールの [ルールの種類](https://learn.microsoft.com/ja-jp/windows/win32/api/icftypes/ne-icftypes-net_fw_rule_category) のみをプログラムで無効にできます。 この目的のために、自分でファイアウォールを無効にしないでください。 Windows ファイアウォールを無効にする必要がある場合は、Windows ファイアウォール サービスを停止して無効にしないでください (サービス スナップインでは、表示名は Windows Defender ファイアウォールで、サービス名は MpsSvc です)。 Windows ファイアウォール サービスの停止はマイクロソフトではサポートされておらず、次のような問題が発生する可能性があります。

- スタート メニューが動作しなくなることがある
- 最新のアプリケーションのインストールまたは更新に失敗する可能性があります
- 電話による Windows のライセンス認証が失敗する
- Windows ファイアウォールに依存するアプリケーションまたは OS の非互換性

Windows ファイアウォールを無効にする適切な方法は、Windows ファイアウォール プロファイルを無効にして、サービスを実行したままにすることです。 詳細な手順については、「 [コマンド ラインを使用した Windows ファイアウォールの管理](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/configure-with-command-line) 」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/windows-firewall/configure"} -->
## グループ ポリシーを使用してファイアウォール規則を構成する

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/configure
- Service: windows-client / itpro-security
- Article date: 2026-04-23
- Summary: セキュリティが強化された Windows ファイアウォール コンソールを使用して、グループ ポリシーを使用してファイアウォール規則を構成する方法について説明します。

この記事では、セキュリティが強化された Windows ファイアウォール コンソールを使用して *Windows ファイアウォール* 規則を構成する方法の例について説明します。

### 高度なセキュリティ コンソールを使用して Windows ファイアウォールにアクセスする

Active Directory ドメインに参加しているデバイスを構成する場合は、これらの手順を完了するには、ドメイン管理者グループのメンバーであるか、ドメイン内の GPO を変更するための委任されたアクセス許可が必要です。 *セキュリティが強化された Windows ファイアウォール* コンソールにアクセスするには、グループ ポリシー オブジェクト (GPO) を[作成または編集](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc754740%28v=ws.11%29)し、**コンピューターの構成**&gt;**Policies**&gt;**Windows 設定**&gt;**セキュリティ設定**&gt;**セキュリティが強化された Windows ファイアウォール**のノードを展開します。 グループ ポリシーを使用する場合は、[グループ ポリシーの処理に関する考慮事項](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/tools#group-policy-processing-considerations)に注意してください。

1 つのデバイスを構成する場合は、デバイスの管理者権限が必要です。 その場合、セキュリティ強化コンソール *を使用して Windows ファイアウォールに* アクセスするには、[ スタート] を選択し、「 `wf.msc`」と入力して Enter キーを押 します。

### 受信 ICMP 規則を作成する

この種類の規則を使用すると、ICMP 要求と応答をネットワーク上のデバイスで受信できます。 受信 ICMP 規則を作成するには:

1. セキュリティが *強化された Windows ファイアウォール コンソールを* 開く
2. ナビゲーション ウィンドウで、[**受信規則**] を選択します
3. [**アクション] を**選択し、[**新しいルール**] を選択します
4. 新しい受信規則ウィザードの [**規則の種類**] ページで、[**カスタム**] を選択し、[**次へ**] を選択します。
5. [**プログラム**] ページで、[**すべてのプログラム**] を選択し、[**次へ**] を選択します。
6. [**プロトコルとポート]** ページで、[**プロトコルの種類**] の一覧から **[ICMPv4**] または **[ICMPv6**] を選択します。 ネットワークで IPv4 と IPv6 の両方を使用する場合は、それぞれに個別の ICMP 規則を作成する必要があります。
7. [**カスタマイズ]** を選択します
8. [ **ICMP 設定のカスタマイズ]**ダイアログ ボックスで、次のいずれかの操作を行います。
    - すべての ICMP ネットワーク トラフィックを許可するには、[ **すべての ICMP の種類**] を選択し、[ **OK] を選択します**
    - 定義済みの ICMP の種類のいずれかを選択するには、[特定の **ICMP の種類**] を選択し、許可する一覧の各種類を選択します。 [ **OK] を選択します**
    - 一覧に表示されない ICMP の種類を選択するには、[特定の **ICMP の種類**] を選択し、一覧から **[種類** ] 番号を選択し、一覧から **[コード** 番号] を選択し、[ **追加**] を選択し、一覧から新しく作成したエントリを選択します。 [ **OK] を選択します**
9. [**次へ**] を選択します
10. [ **スコープ** ] ページで、このページで入力した IP アドレスとの間のネットワーク トラフィックにのみルールを適用するように指定できます。 設計に適した構成を行い、[**次へ**] を選択します
11. [**アクション**] ページで、[**接続を許可する**] を選択し、[**次へ**] を選択します。
12. [**プロファイル**] ページで、このルールが適用されるネットワークの場所の種類を選択し、[**次へ**] を選択します。
13. [**名前**] ページで、ルールの名前と説明を入力し、[完了] を選択**します**。

### 受信ポートの規則を作成する

この種類の規則を使用すると、指定した TCP または UDP ポートでリッスンするすべてのプログラムが、そのポートに送信されたネットワーク トラフィックを受信できます。 受信ポート規則を作成するには:

1. セキュリティが *強化された Windows ファイアウォール コンソールを* 開く
2. ナビゲーション ウィンドウで、[**受信規則**] を選択します
3. [**アクション] を**選択し、[**新しいルール**] を選択します
4. 新しい受信規則ウィザードの [**規則の種類**] ページで、[**カスタム**] を選択し、[**次へ**] を選択します。
    注

    [ **プログラム** ] または [ **ポート**] を選択してルールを作成できますが、これらの選択によってウィザードによって表示されるページ数が制限されます。 **[カスタム**] を選択すると、すべてのページが表示され、ルールを作成する際に最も柔軟性が高まります。
5. [**プログラム**] ページで、[**すべてのプログラム**] を選択し、[**次へ**] を選択します。
    注

    この種類の規則は、多くの場合、プログラムまたはサービスルールと組み合わされます。 規則の種類を組み合わせると、指定したポートにトラフィックを制限し、指定したプログラムが実行されている場合にのみトラフィックを許可するファイアウォール規則を取得します。 指定されたプログラムは、他のポートでネットワーク トラフィックを受信できず、他のプログラムは、指定したポートでネットワーク トラフィックを受信できません。 これを行う場合は、この手順の手順に加えて、「 受信プログラムまたはサービス ルールの作成 」の手順に従って、プログラムとポートの両方の条件を使用してネットワーク トラフィックをフィルター処理する 1 つのルールを作成します。
6. [ **プロトコルとポート]** ページで、許可するプロトコルの種類を選択します。 規則を指定したポート番号に制限するには、 **TCP** または **UDP** のいずれかを選択する必要があります。 これは受信規則であるため、通常はローカル ポート番号のみを構成します。別のプロトコルを選択した場合、IP ヘッダーのプロトコル フィールドがこの規則と一致するパケットのみがファイアウォール経由で許可されます。 プロトコルを番号で選択するには、一覧から [ **カスタム** ] を選択し、[ **プロトコル番号** ] ボックスに番号を入力します。 プロトコルとポートを構成したら、[ **次へ**] を選択します。
7. [ **スコープ** ] ページで、このページで入力した IP アドレスとの間のネットワーク トラフィックにのみルールを適用するように指定できます。 設計に適した構成を行い、[**次へ**] を選択します
8. [**アクション**] ページで、[**接続を許可する**] を選択し、[**次へ**] を選択します。
9. [**プロファイル**] ページで、このルールが適用されるネットワークの場所の種類を選択し、[**次へ**] を選択します。
    注

    この GPO が、移動しない 2008 Windows Server実行されているサーバー コンピューターを対象とする場合は、すべてのネットワークの場所の種類のプロファイルに適用するように規則を変更することを検討してください。 これにより、新しいネットワーク カードのインストールまたは既存のネットワーク カードのケーブルの切断によってネットワークの場所の種類が変更された場合に、適用される規則の予期しない変更が回避されます。 切断されたネットワーク カードは、パブリック ネットワークの場所の種類に自動的に割り当てられます。
10. [**名前**] ページで、ルールの名前と説明を入力し、[完了] を選択**します**。

### 送信ポートの規則を作成する

既定では、Windows ファイアウォールは、トラフィックを禁止する規則と一致しない限り、すべての送信ネットワーク トラフィックを許可します。 この種類の規則は、指定された TCP または UDP ポート番号に一致する送信ネットワーク トラフィックをブロックします。 送信ポート規則を作成するには:

1. セキュリティが *強化された Windows ファイアウォール コンソールを* 開く
2. ナビゲーション ウィンドウで、[**送信規則**] を選択します
3. [**アクション] を**選択し、[**新しいルール**] を選択します
4. 新しい送信規則ウィザードの [**規則の種類]** ページで、[**カスタム**] を選択し、[**次へ**] を選択します。
    注

    [ **プログラム** ] または [ **ポート**] を選択してルールを作成できますが、これらの選択によってウィザードによって表示されるページ数が制限されます。 **[カスタム**] を選択すると、すべてのページが表示され、ルールを作成する際に最も柔軟性が高まります。
5. [**プログラム**] ページで、[**すべてのプログラム**] を選択し、[**次へ**] を選択します。
6. [ **プロトコルとポート]** ページで、ブロックするプロトコルの種類を選択します。 規則を指定したポート番号に制限するには、 **TCP** または **UDP** のいずれかを選択する必要があります。 この規則は送信規則であるため、通常はリモート ポート番号のみを構成します。別のプロトコルを選択した場合、IP ヘッダーのプロトコル フィールドがこの規則と一致するパケットのみが Windows Defender ファイアウォールによってブロックされます。 プロトコルのネットワーク トラフィックは、一致する他のルールでブロックされない限り許可されます。 プロトコルを番号で選択するには、一覧から [ **カスタム** ] を選択し、[ **プロトコル番号** ] ボックスに番号を入力します。 プロトコルとポートを構成したら、[**次へ**] を選択します
7. [ **スコープ** ] ページで、このページで入力した IP アドレスとの間のネットワーク トラフィックにのみルールを適用するように指定できます。 設計に適した構成を行い、[**次へ**] を選択します
8. [**アクション**] ページで、[**接続のブロック**] を選択し、[**次へ**] を選択します。
9. [**プロファイル**] ページで、このルールが適用されるネットワークの場所の種類を選択し、[**次へ**] を選択します。
10. [**名前**] ページで、ルールの名前と説明を入力し、[完了] を選択**します**。

### 受信プログラムまたは受信サービスの規則を作成する

この種類の規則により、プログラムは任意のポートで受信ネットワーク トラフィックをリッスンおよび受信できます。

注

この種類の規則は、多くの場合、プログラムまたはサービスルールと組み合わされます。 規則の種類を組み合わせると、指定したポートにトラフィックを制限し、指定したプログラムが実行されている場合にのみトラフィックを許可するファイアウォール規則を取得します。 プログラムは他のポートでネットワーク トラフィックを受信できず、他のプログラムは指定されたポートでネットワーク トラフィックを受信できません。 プログラム規則とポート規則の種類を 1 つの規則に結合するには、この手順の手順に加えて、「 受信ポート規則の作成」 の手順に従います。

プログラムまたはサービスの受信ファイアウォール規則を作成するには:

1. セキュリティが *強化された Windows ファイアウォール コンソールを* 開く
2. ナビゲーション ウィンドウで、[**受信規則**] を選択します
3. [**アクション] を**選択し、[**新しいルール**] を選択します
4. 新しい受信規則ウィザードの [**規則の種類**] ページで、[**カスタム**] を選択し、[**次へ**] を選択します。

    注

    skimming でもユーザーが確認する必要がある情報 **プログラム** または **ポート**を選択してルールを作成できる限り、これらの選択肢によってウィザードによって表示されるページ数が制限されます。 **[カスタム**] を選択すると、すべてのページが表示され、ルールを作成する際に最も柔軟性が高まります。
5. [**プログラム**] ページで、[**このプログラム パス**] を選択します
6. テキスト ボックスにプログラムへのパスを入力します。 環境変数 (該当する場合) を使用して、異なるコンピューター上の別の場所にインストールされているプログラムが正しく動作することを確認します。
7. 次のいずれかの操作を行います。

    - 実行可能ファイルに 1 つのプログラムが含まれている場合は、[**次へ**] を選択します。
    - 実行可能ファイルが、受信ネットワーク トラフィックの受信を許可する必要がある複数のサービスのコンテナーである場合は、[**カスタマイズ**] を選択し、[**サービスにのみ適用**] を選択し、[**OK] を**選択して、[**次へ**] を選択します。
    - 実行可能ファイルが 1 つのサービスのコンテナーであるか、複数のサービスが含まれているが、ルールがいずれかのみ適用される場合は、[ **カスタマイズ**] を選択し、[ **このサービスに適用**] を選択し、一覧からサービスを選択します。 サービスが一覧に表示されない場合は、 **このサービスの短い名前で [サービスに適用**] を選択し、テキスト ボックスにサービスの短い名前を入力します。 [**OK] を**選択し、[**次へ**] を選択します。

    重要

    **このサービスに適用する**オプションまたは**このサービスに適用する短い名前**のオプションを使用するには、制限**付**きまたは**無制限**の種類のセキュリティ識別子 (SID) でサービスを構成する必要があります。 サービスの SID の種類をチェックするには、次のコマンドを実行します。`sc qsidtype <ServiceName>`

    結果が `NONE`された場合、そのサービスにファイアウォール規則を適用することはできません。

    サービスで SID の種類を設定するには、次のコマンドを実行します。 `sc sidtype <ServiceName> <Type>`

    上記のコマンドでは、 `<Type>` の値を `UNRESTRICTED` または `RESTRICTED`できます。 コマンドでは `NONE`の値も許可されますが、この設定は、ここで説明するようにサービスをファイアウォール規則で使用できないことを意味します。 既定では、Windows のほとんどのサービスは `UNRESTRICTED`として構成されます。 SID の種類を `RESTRICTED` に変更すると、サービスの起動に失敗する可能性があります。 SID の種類は、ファイアウォール規則で使用するサービスでのみ変更し、SID の種類を `UNRESTRICTED` に変更することをお勧めします。
8. プログラムのファイアウォール規則を、動作する必要があるポートのみに制限することをお勧めします。 [ **プロトコルとポート]** ページで、許可されるトラフィックのポート番号を指定できます。 プログラムがここで指定したポートとは異なるポートでリッスンしようとすると、ブロックされます。 プロトコルとポートのオプションの詳細については、「 受信ポート規則の作成」を参照してください。 プロトコルとポートのオプションを構成したら、[**次へ**] を選択します。
9. [ **スコープ** ] ページで、このページで入力した IP アドレスとの間のネットワーク トラフィックにのみルールを適用するように指定できます。 設計に適した構成を行い、[**次へ**] を選択します
10. [**アクション**] ページで、[**接続を許可する**] を選択し、[**次へ**] を選択します。
11. [**プロファイル**] ページで、このルールが適用されるネットワークの場所の種類を選択し、[**次へ**] を選択します。
12. [**名前**] ページで、ルールの名前と説明を入力し、[完了] を選択**します**。

### 送信プログラムまたは送信サービスの規則を作成する

既定では、Windows Defender ファイアウォールは、トラフィックを禁止する規則と一致しない限り、すべての送信ネットワーク トラフィックを許可します。 この種類の規則により、プログラムが任意のポートで送信ネットワーク トラフィックを送信できなくなります。 プログラムまたはサービスの送信ファイアウォール規則を作成するには:

1. セキュリティが *強化された Windows ファイアウォール コンソールを* 開く
2. ナビゲーション ウィンドウで、[**送信規則**] を選択します
3. [**アクション] を**選択し、[**新しいルール**] を選択します
4. 新しい送信規則ウィザードの [**規則の種類**] ページで、[**カスタム**] を選択し、[**次へ**] を選択します。
    注

    [ **プログラム** ] または [ **ポート**] を選択することで多数のルールを作成できますが、これらの選択によってウィザードによって表示されるページ数が制限されます。 **[カスタム**] を選択すると、すべてのページが表示され、ルールを作成する際に最も柔軟性が高まります。
5. [**プログラム**] ページで、[**このプログラム パス**] を選択します
6. テキスト ボックスにプログラムへのパスを入力します。 必要に応じて環境変数を使用して、異なるコンピューター上の別の場所にインストールされたプログラムが正しく動作することを確認します
7. 次のいずれかの操作を行います。
    - 実行可能ファイルに 1 つのプログラムが含まれている場合は、[**次へ**] を選択します。
    - 実行可能ファイルが、送信ネットワーク トラフィックの送信をブロックする必要がある複数のサービスのコンテナーである場合は、[**カスタマイズ**] を選択し、[**サービスにのみ適用**] を選択し、[**OK] を**選択して、[**次へ**] を選択します。
    - 実行可能ファイルが 1 つのサービスのコンテナーであるか、複数のサービスが含まれているが、ルールがいずれかのみ適用される場合は、[ **カスタマイズ**] を選択し、[ **このサービスに適用**] を選択し、一覧からサービスを選択します。 サービスが一覧に表示されない場合は、 **このサービスの短い名前で [サービスに適用**] を選択し、テキスト ボックスにサービスの短い名前を入力します。 [**OK] を**選択し、[**次へ**] を選択します。
8. プログラムを一部のポートで送信することを許可するが、他のポートでの送信をブロックする場合は、指定したポートまたはプロトコルのみをブロックするようにファイアウォール規則を制限できます。 [ **プロトコルとポート]** ページで、ブロックされたトラフィックのポート番号またはプロトコル番号を指定できます。 プログラムがここで指定したポート番号とは異なるポート番号との間で送受信を試みる場合、またはここで指定したプロトコル番号とは異なるプロトコル番号を使用しようとすると、既定の送信ファイアウォール動作によってトラフィックが許可されます。 プロトコルとポートのオプションの詳細については、「 送信ポート規則の作成」を参照してください。 プロトコルとポートのオプションを構成したら、[**次へ**] を選択します。
9. [ **スコープ** ] ページで、このページで入力した IP アドレスとの間のネットワーク トラフィックにのみルールを適用するように指定できます。 設計に適した構成を行い、[**次へ**] を選択します
10. [**アクション**] ページで、[**接続のブロック**] を選択し、[**次へ**] を選択します。
11. [**プロファイル**] ページで、このルールが適用されるネットワークの場所の種類を選択し、[**次へ**] を選択します。
12. [**名前**] ページで、ルールの名前と説明を入力し、[完了] を選択**します**。

### RPC をサポートする受信の規則を作成する

受信リモート プロシージャ コール (RPC) ネットワーク トラフィックを許可するには、次の 2 つのファイアウォール規則を作成する必要があります。

- 最初の規則では、TCP ポート 135 の受信ネットワーク パケットを RPC エンドポイント マッパー サービスに許可します。 受信トラフィックは、指定されたネットワーク サービスと通信するための要求で構成されます。 RPC エンドポイント マッパーは、クライアントがサービスとの通信に使用する必要がある動的に割り当てられたポート番号で応答します
- 2 番目の規則では、動的に割り当てられたポート番号に送信されるネットワーク トラフィックを許可します

このトピックで説明するように構成された 2 つの規則を使用すると、RPC 動的ポート リダイレクトを受け取ったデバイスからのみネットワーク トラフィックを許可し、RPC エンドポイント マッパーによって割り当てられた TCP ポート番号のみにネットワーク トラフィックを許可することで、デバイスを保護できます。

#### RPC エンドポイント マッパー サービス

1. セキュリティが *強化された Windows ファイアウォール コンソールを* 開く
2. ナビゲーション ウィンドウで、[**受信規則**] を選択します
3. [**アクション] を**選択し、[**新しいルール**] を選択します
4. 新しい受信規則ウィザードの [**規則の種類**] ページで、[**カスタム**] を選択し、[**次へ**] を選択します。
5. [ **プログラム** ] ページで、[ **このプログラム パス**] を選択し、「」と入力します。 `%systemroot%\system32\svchost.exe`
6. [ **カスタマイズ] を選択します**。
7. [**サービス設定のカスタマイズ]** ダイアログ ボックスで、[**このサービスに適用する**] を選択し、**RpcSs** の短い名前の**リモート プロシージャ コール (RPC)** を選択し、[**OK] を**選択し、[**次へ**] を選択します。
8. Windows サービスの強化規則に関する警告で、[**はい**] を選択します
9. [**プロトコルとポート**] ダイアログ ボックスの [**プロトコルの種類**] で、[**TCP**] を選択します
10. **[ローカル ポート**] で [**RPC エンドポイント マッパー**] を選択し、[**次へ**] を選択します。
11. [ **スコープ** ] ページで、このページで入力した IP アドレスとの間のネットワーク トラフィックにのみルールを適用するように指定できます。 設計に適した構成を行い、[**次へ**] を選択します
12. [**アクション**] ページで、[**接続を許可する**] を選択し、[**次へ**] を選択します。
13. [**プロファイル**] ページで、このルールが適用されるネットワークの場所の種類を選択し、[**次へ**] を選択します。
14. [**名前**] ページで、ルールの名前と説明を入力し、[完了] を選択**します**。

#### RPC 対応ネットワーク サービス

1. 前の手順で編集したのと同じ GPO で、[**アクション**] を選択し、[**新しい規則**] を選択します。
2. 新しい受信規則ウィザードの [**規則の種類**] ページで、[**カスタム**] を選択し、[**次へ**] を選択します。
3. [ **プログラム** ] ページで、[ **このプログラム パス**] を選択し、ネットワーク サービスをホストする実行可能ファイルへのパスを入力します。 [**カスタマイズ]** を選択します
4. [ **サービス設定のカスタマイズ]** ダイアログ ボックスで、[ **このサービスに適用**] を選択し、許可するサービスを選択します。 サービスが一覧に表示されない場合は、 **このサービスの短い名前で [サービスに適用**] を選択し、テキスト ボックスにサービスの短い名前を入力します
5. [**OK] を**選択し、[**次へ**] を選択します。
6. [**プロトコルとポート**] ダイアログ ボックスの [**プロトコルの種類**] で、[**TCP**] を選択します
7. **[ローカル ポート**] で [**RPC 動的ポート**] を選択し、[**次へ**] を選択します。
8. [ **スコープ** ] ページで、このページで入力した IP アドレスとの間のネットワーク トラフィックにのみルールを適用するように指定できます。 設計に適した構成を行い、[**次へ**] を選択します
9. [**アクション**] ページで、[**接続を許可する**] を選択し、[**次へ**] を選択します。
10. [**プロファイル**] ページで、このルールが適用されるネットワークの場所の種類を選択し、[**次へ**] を選択します。
11. [**名前**] ページで、ルールの名前と説明を入力し、[完了] を選択**します**。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/windows-firewall/configure-logging"} -->
## Windows ファイアウォールのログ記録を構成する

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/configure-logging
- Service: windows-client / itpro-security
- Article date: 2025-04-07
- Summary: CSP とグループ ポリシーを使用して、ドロップされたパケットまたは正常な接続をログに記録するように Windows ファイアウォールを構成する方法について説明します。

破棄されたパケットまたは正常な接続をログに記録するように Windows ファイアウォールを構成するには、次を使用できます。

- Microsoft Intune などの MDM ソリューションを使用した構成サービス プロバイダー (CSP)
- グループ ポリシー (GPO)

次の手順では、デバイスを構成する方法の詳細を示します。 ニーズに最適なオプションを選択します。

## [Intune/CSP](#tab/intune)
1. [Microsoft Intune 管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)にサインインする
2. **[Endpoint security**&gt;**Firewall**&gt;**Create policy**&gt;**Windows 10、Windows 11、Windows Server**&gt;**Windows Firewall**&gt;**Create** に移動します。
3. 名前を入力し、必要に応じて説明を入力 &gt;**次へ**
4. [ **構成設定]** で、ネットワークの場所の種類 (*ドメイン*、 *プライベート*、 *パブリック*) ごとに、次の構成を行います。
    - **ログ ファイルのパス**
    - **ログドロップされたパケットを有効にする**
    - **ログの成功接続を有効にする**
    - **ログの最大ファイル サイズ**
5. [**次へ**&gt;**次へ**] を選択します
6. &gt;構成するデバイスまたはユーザーをメンバーとして含むグループにポリシーを割り当てる**次**&gt;**Create**

ヒント

必要に応じて [、設定カタログ ポリシー](https://learn.microsoft.com/ja-jp/mem/intune/configuration/settings-catalog) を使用して Windows ファイアウォールログを構成することもできます。

または、[ファイアウォール CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp) で[カスタム ポリシー](https://learn.microsoft.com/ja-jp/mem/intune/configuration/custom-settings-windows-10)を使用してデバイスを構成することもできます。

| ネットワーク プロファイル | 設定 |
| --- | --- |
| *ドメイン* | 設定名: [EnableLogDroppedPackets](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstoredomainprofileenablelogdroppedpackets)OMA-URI: `./Vendor/MSFT/Firewall/MdmStore/DomainProfile/EnableLogDroppedPackets` |
| *ドメイン* | 設定名: [LogFilePath](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstoredomainprofilelogfilepath)OMA-URI: `./Vendor/MSFT/Firewall/MdmStore/DomainProfile/LogFilePath` |
| *ドメイン* | 設定名: [EnableLogSuccessConnections](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstoredomainprofileenablelogsuccessconnections)OMA-URI: `./Vendor/MSFT/Firewall/MdmStore/DomainProfile/EnableLogSuccessConnections` |
| *ドメイン* | 設定名: [LogMaxFileSize](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstoredomainprofilelogmaxfilesize)OMA-URI: `./Vendor/MSFT/Firewall/MdmStore/DomainProfile/LogMaxFileSize` |
| *Private* | 設定名: [EnableLogDroppedPackets](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstoreprivateprofileenablelogdroppedpackets)OMA-URI: `./Vendor/MSFT/Firewall/MdmStore/PrivateProfile/EnableLogDroppedPackets` |
| *Private* | 設定名: [LogFilePath](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstoreprivateprofilelogfilepath)OMA-URI: `./Vendor/MSFT/Firewall/MdmStore/PrivateProfile/LogFilePath` |
| *Private* | 設定名: [EnableLogSuccessConnections](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstoreprivateprofileenablelogsuccessconnections)OMA-URI: `./Vendor/MSFT/Firewall/MdmStore/PrivateProfile/EnableLogSuccessConnections` |
| *Private* | 設定名: [LogMaxFileSize](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstoreprivateprofilelogmaxfilesize)OMA-URI: `./Vendor/MSFT/Firewall/MdmStore/PrivateProfile/LogMaxFileSize` |
| *[Public]* | 設定名: [EnableLogDroppedPackets](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstorepublicprofileenablelogdroppedpackets)OMA-URI: `./Vendor/MSFT/Firewall/MdmStore/PublicProfile/EnableLogDroppedPackets` |
| *[Public]* | 設定名: [LogFilePath](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstorepublicprofilelogfilepath)OMA-URI: `./Vendor/MSFT/Firewall/MdmStore/PublicProfile/LogFilePath` |
| *[Public]* | 設定名: [EnableLogSuccessConnections](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstorepublicprofileenablelogsuccessconnections)OMA-URI: `./Vendor/MSFT/Firewall/MdmStore/PublicProfile/EnableLogSuccessConnections` |
| *[Public]* | 設定名: [LogMaxFileSize](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstorepublicprofilelogmaxfilesize)OMA-URI: `./Vendor/MSFT/Firewall/MdmStore/PublicProfile/LogMaxFileSize` |

## [GPO](#tab/gpo)
グループ ポリシーを使用してデバイスを構成するには、 [ローカル グループ ポリシー エディター](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc731745%28v=ws.10%29)を使用します。 Active Directory に参加している複数のデバイスを構成するには、グループ ポリシー オブジェクト (GPO) を [作成または編集](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc754740%28v=ws.11%29) し、次の設定を使用します。

1. コンピューターの**構成**&gt;**Policies**&gt;**Windows 設定**&gt;**セキュリティ設定**&gt;**セキュリティが強化された Windows ファイアウォールのノードを**展開します。
2. 詳細ウィンドウの [**概要**] セクションで、[**Windows Defender ファイアウォールのプロパティ**] を選択します。
3. ネットワークの場所の種類 (*ドメイン*、 *プライベート*、 *パブリック*) ごとに、次の手順を実行します。
    1. ネットワークの場所の種類に対応するタブを選択します
    2. [ **ログ記録**] で、[カスタマイズ] を選択 **します**
    3. ログの既定のパスは `%windir%\system32\logfiles\firewall\pfirewall.log`。 このパスを変更する場合は、[ **未構成** ] チェック ボックスをオフにして新しい場所へのパスを入力するか、[ **参照** ] を選択してファイルの場所を選択します
4. ログの既定の最大ファイル サイズは 4,096 KB です。 このサイズを変更する場合 **は、[未構成** ] チェック ボックスをオフにし、新しいサイズを KB で入力するか、上矢印と下矢印を使用してサイズを選択します。 ファイルはこのサイズを超えて拡張されません。制限に達すると、古いログ エントリが削除され、新しく作成されたログ エントリの空き容量が作成されます。
5. 次の 2 つのオプションのいずれかを設定するまで、ログ記録は行われません。
    - Windows Defender ファイアウォールが受信ネットワーク パケットをドロップしたときにログ エントリを作成するには、[**ログドロップされたパケット]** を **[はい**] に変更します
    - Windows Defender ファイアウォールで受信接続が許可されたときにログ エントリを作成するには、[**成功した接続のログ]** を **[はい**] に変更します
6. [ **OK] を** 2 回選択します

グループ ポリシーは、ドメインまたは組織単位に [リンク](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc732979%28v=ws.10%29) したり、 [セキュリティ グループを使用してフィルター処理](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc752992%28v=ws.10%29)したり、 [WMI フィルターを使用してフィルター処理](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/jj717288%28v=ws.11%29)したりできます。

---

重要

指定する場所には、Windows ファイアウォール サービスによるログ ファイルへの書き込みを許可するアクセス許可が割り当てられている必要があります。

### 推奨事項

Windows ファイアウォールのログ記録を構成するための推奨事項を次に示します。

- ログ ファイルがいっぱいにならないよう、ログ サイズを少なくとも **20,480 KB (20 MB)** に変更します。 ログの最大サイズは 32,767 KB (32 MB) です
- プロファイル (ドメイン、プライベート、パブリック) ごとに、既定のログ ファイル名を `%windir%\system32\logfiles\firewall\pfirewall.log`から 次のように変更します。
    - `%windir%\system32\logfiles\firewall\pfirewall_Domain.log`
    - `%windir%\system32\logfiles\firewall\pfirewall_Private.log`
    - `%windir%\system32\logfiles\firewall\pfirewall_Public.log`
- 破棄されたパケットを **[はい**] にログに記録する
- 成功した接続を **[はい**] にログに記録する

1 つのシステムでは、次のコマンドを使用してログ記録を構成できます。

```cmd
netsh advfirewall>set allprofiles logging allowedconnections enable
netsh advfirewall>set allprofiles logging droppedconnections enable
```

### 解析メソッド

Windows ファイアウォール ログ ファイルを解析するには、いくつかの方法があります。 以下に例を示します。

- *Windows イベント コレクター* (WEC) への *Windows イベント*転送 (WEF) を有効にします。 詳細については、「[Windows イベント転送を使用して侵入検出を支援する](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/use-windows-event-forwarding-to-assist-in-intrusion-detection)」を参照してください。
- Azure Sentinel などの SIEM 製品にログを転送します。 詳細については、「[Microsoft Sentinel 用 Windows ファイアウォール コネクタ](https://learn.microsoft.com/ja-jp/azure/sentinel/data-connectors/windows-firewall)」を参照してください。
- ログを Azure Monitor に転送し、KQL を使用してデータを解析します。 詳細については、「[Windows クライアント デバイス上の Azure Monitor エージェント](https://learn.microsoft.com/ja-jp/azure/azure-monitor/agents/azure-monitor-agent-windows-client)」を参照してください。

ヒント

SIEM ソリューションにログが表示されるのが遅い場合は、ログ ファイルのサイズを小さくできます。 ダウンサイズすると、ログのローテーションが増加するため、リソースの使用量が増えるのに注意してください。

### ログ ファイルが作成または変更されていない場合のトラブルシューティング

Windows ファイアウォールのログ ファイルが作成されない場合や、イベントがログ ファイルに書き込まれない場合があります。 この条件が発生する可能性がある例を次に示します。

- フォルダーまたはログ ファイルに *対する Windows Defender ファイアウォール サービス* (`mpssvc`) のアクセス許可がありません
- ログ ファイルを別のフォルダーに格納し、アクセス許可が見つからないか、自動的に設定されない
- ファイアウォールのログ記録がポリシー設定を使用して構成されている場合は、その問題が発生する可能性があります。
    - 既定の場所 `%windir%\System32\LogFiles\firewall` に存在しないログ フォルダー
    - カスタム パス内のログ フォルダーが存在しない

どちらの場合も、手動またはスクリプトを使用してフォルダーを作成し、 `mpssvc`のアクセス許可を追加する必要があります。

```PowerShell
New-Item -ItemType Directory -Path $env:windir\System32\LogFiles\Firewall
```

フォルダーとファイル `mpssvc`*FullControl* があるかどうかを確認します。 管理者特権の PowerShell セッションから、次のコマンドを使用して、正しいパスを使用するようにします。

```PowerShell
$LogPath = Join-Path -path $env:windir -ChildPath "System32\LogFiles\Firewall"
(Get-ACL -Path $LogPath).Access | Format-Table IdentityReference,FileSystemRights,AccessControlType,IsInherited,InheritanceFlags -AutoSize
```

*出力には、FullControl* を持つ`NT SERVICE\mpssvc`が表示されます。

```PowerShell
IdentityReference      FileSystemRights AccessControlType IsInherited InheritanceFlags
-----------------      ---------------- ----------------- ----------- ----------------
NT AUTHORITY\SYSTEM         FullControl             Allow       False    ObjectInherit
BUILTIN\Administrators      FullControl             Allow       False    ObjectInherit
NT SERVICE\mpssvc           FullControl             Allow       False    ObjectInherit
```

そうでない場合は、フォルダー、サブフォルダー、ファイルに`mpssvc`の *FullControl* アクセス許可を追加します。 正しいパスを使用してください。

```PowerShell
$LogPath = Join-Path -path $env:windir -ChildPath "System32\LogFiles\Firewall"
$NewAcl = Get-Acl -Path $LogPath

$identity = "NT SERVICE\mpssvc"
$fileSystemRights = "FullControl"
$inheritanceFlags = "ContainerInherit,ObjectInherit"
$propagationFlags = "None"
$type = "Allow"

$fileSystemAccessRuleArgumentList = $identity, $fileSystemRights, $inheritanceFlags, $propagationFlags, $type
$fileSystemAccessRule = New-Object -TypeName System.Security.AccessControl.FileSystemAccessRule -ArgumentList $fileSystemAccessRuleArgumentList

$NewAcl.SetAccessRule($fileSystemAccessRule)
Set-Acl -Path $LogPath -AclObject $NewAcl
```

デバイスを再起動して *Windows Defender ファイアウォール* サービスを再起動します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/windows-firewall/configure-with-command-line"} -->
## コマンド ラインを使用して Windows ファイアウォールを管理する

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/configure-with-command-line
- Service: windows-client / itpro-security
- Article date: 2026-05-14
- Summary: コマンド ラインから Windows ファイアウォールを管理する方法について説明します。 このガイドでは、PowerShell と Netsh を使用して Windows ファイアウォールを管理する方法の例を示します。

この記事では、PowerShell と `netsh.exe` を使用して Windows ファイアウォールを管理する方法の例を示します。これは、Windows ファイアウォールの管理を自動化するために使用できます。

### プロファイルのグローバル既定値を設定する

グローバル既定値は、プロファイルごとにデバイスの動作を設定します。 Windows ファイアウォールでは、ドメイン、プライベート、およびパブリック プロファイルがサポートされています。

Windows ファイアウォールは、許可された未承諾のトラフィックに対応しないトラフィック、またはデバイスによる要求に応答して送信されるトラフィックを削除します。 作成したルールが適用されていない場合は、Windows ファイアウォールを有効にする必要がある場合があります。 ローカル デバイスで Windows ファイアウォールを有効にする方法を次に示します。

## [PowerShell](#tab/powershell)
```powershell
Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled True
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh.exe advfirewall set allprofiles state on
```

---

#### Windows ファイアウォールの動作を制御する

グローバル既定の設定は、コマンド ライン インターフェイスを使用して定義できます。 これらの変更は、Windows ファイアウォール コンソールでも使用できます。 次のスクリプトレットは、既定の受信アクションと送信アクションを設定し、保護されたネットワーク接続を指定し、プログラムが受信接続の受信をブロックされたときにユーザーに通知を表示できないようにします。 マルチキャストまたはブロードキャスト ネットワーク トラフィックへのユニキャスト応答を許可し、トラブルシューティング用のログ設定を指定します。

## [PowerShell](#tab/powershell)
```powershell
Set-NetFirewallProfile -DefaultInboundAction Block -DefaultOutboundAction Allow -NotifyOnListen False -AllowUnicastResponseToMulticast True -LogFileName %SystemRoot%\System32\LogFiles\Firewall\pfirewall.log
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall set allprofiles firewallpolicy blockinbound,allowoutbound
netsh advfirewall set allprofiles settings inboundusernotification disable
netsh advfirewall set allprofiles settings unicastresponsetomulticast enable
netsh advfirewall set allprofiles logging filename %SystemRoot%\System32\LogFiles\Firewall\pfirewall.log
```

---

#### Windows ファイアウォールを無効にする

インターネット プロトコル セキュリティ (IPsec) 接続セキュリティ規則を使用する機能、ネットワークフィンガープリントを使用する攻撃からのネットワーク保護、Windows サービスのセキュリティ強化、 [ブート時間フィルター](https://learn.microsoft.com/ja-jp/windows/win32/fwp/basic-operation)など、他の利点を失うため、Windows ファイアウォールを無効にしないことをお勧めします。 Microsoft 以外のファイアウォール ソフトウェアは、互換性のために無効にする必要がある Windows ファイアウォールの [規則の種類](https://learn.microsoft.com/ja-jp/windows/win32/api/icftypes/ne-icftypes-net_fw_rule_category) のみをプログラムで無効にすることができます。 この目的のためにファイアウォールを自分で無効にしないでください。 Windows ファイアウォールを無効にする必要がある場合は、Windows ファイアウォール サービスを停止して無効にしないでください (サービス スナップインでは、表示名は Windows Defender ファイアウォール、サービス名は MpsSvc)。 Windows ファイアウォール サービスの停止は Microsoft ではサポートされていないため、次のような問題が発生する可能性があります。

- スタート メニューは動作を停止できます
- 最新のアプリケーションのインストールまたは更新に失敗する可能性がある
- 電話による Windows のライセンス認証が失敗する
- Windows ファイアウォールに依存するアプリケーションまたは OS の非互換性

Windows ファイアウォールを無効にする適切な方法は、Windows ファイアウォール プロファイルを無効にし、サービスを実行したままにすることです。 次の手順に従ってファイアウォールをオフにするか、グループ ポリシー設定 **[コンピューターの構成|管理用テンプレート|ネットワーク|ネットワーク接続|Windows ファイアウォール|ドメイン プロファイル|Windows ファイアウォール:すべてのネットワーク接続を保護**します。 詳細については、「 [Windows ファイアウォールの展開ガイド](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/windows-firewall-with-advanced-security-deployment-guide)」を参照してください。 次の例では、すべてのプロファイルで Windows ファイアウォールを無効にします。

## [PowerShell](#tab/powershell)
```powershell
Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled False
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh.exe advfirewall set allprofiles state off
```

---

### 基本的なファイアウォール規則をデプロイする

このセクションでは、ファイアウォール規則を作成、変更、削除するためのスクリプトレットの例を示します。

#### ファイアウォール規則を作成する

Windows PowerShellにファイアウォール規則を追加すると、Netsh で行ったように見えますが、パラメーターと値の指定方法は異なります。 Telnet アプリケーションがネットワーク上でリッスンできるようにする方法の例を次に示します。 このファイアウォール規則のスコープは、IP アドレスではなくキーワード (keyword)を使用してローカル サブネットに設定されます。 Netsh と同様に、ルールはローカル デバイスに作成され、すぐに有効になります。

## [PowerShell](#tab/powershell)
```powershell
New-NetFirewallRule -DisplayName "Allow Inbound Telnet" -Direction Inbound -Program %SystemRoot%\System32\tlntsvr.exe -RemoteAddress LocalSubnet -Action Allow
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall firewall add rule name="Allow Inbound Telnet" dir=in program= %SystemRoot%\System32\tlntsvr.exe remoteip=localsubnet action=allow
```

---

次のスクリプトレットは、特定のアプリケーションとローカル ポートからの送信トラフィックを Active Directory の グループ ポリシー オブジェクト (GPO) にブロックする基本的なファイアウォール規則を追加する方法を示しています。 Windows PowerShellでは、ポリシー ストアは **New-NetFirewall** コマンドレット内のパラメーターとして指定されます。 Netsh では、まず、Netsh セッションのコマンドで変更する GPO を指定する必要があります。 入力したコマンドは GPO の内容に対して実行され、Netsh セッションが終了するか、別の set store コマンドが実行されるまで、実行は有効なままになります。 ここでは、**domain.contoso.com** はActive Directory Domain Services (AD DS) の名前で、**gpo\_name**は変更する GPO の名前です。 GPO 名にスペースがある場合は、引用符が必要です。

## [PowerShell](#tab/powershell)
```powershell
New-NetFirewallRule -DisplayName "Block Outbound Telnet" -Direction Outbound -Program %SystemRoot%\System32\tlntsvr.exe -Protocol TCP -LocalPort 23 -Action Block -PolicyStore domain.contoso.com\gpo_name
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall set store gpo=domain.contoso.com\gpo_name
netsh advfirewall firewall add rule name="Block Outbound Telnet" dir=out program=%SystemRoot%\System32\telnet.exe protocol=tcp localport=23 action=block
```

---

#### GPO キャッシュ

ビジー状態のドメイン コントローラーの負荷を軽減するために、Windows PowerShellを使用すると、GPO をローカル セッションに読み込み、そのセッション内のすべての変更を行い、一度に保存することができます。 次のコマンドは、前の例と同じ操作を実行します (GPO に Telnet 規則を追加します)。ただし、PowerShell で GPO キャッシュを適用します。 ローカル セッションに読み込み、 *-GPOSession* パラメーターを使用して GPO を変更することは、Netsh ではサポートされていません

```powershell
$gpo = Open-NetGPO -PolicyStore domain.contoso.com\gpo_name
New-NetFirewallRule -DisplayName "Block Outbound Telnet" -Direction Outbound -Program %SystemRoot%\System32\telnet.exe -Protocol TCP -LocalPort 23 -Action Block -GPOSession $gpo
Save-NetGPO -GPOSession $gpo
```

このコマンドは、個々の変更をバッチ処理せず、GPO 全体を一度に読み込んで保存します。 そのため、他の管理者または別のWindows PowerShellウィンドウで他の変更が行われた場合、GPO を保存すると、それらの変更が上書きされます。

#### 既存のファイアウォール規則を変更する

ルールが作成されると、Netsh と Windows PowerShellではルールのプロパティと影響を変更できますが、ルールは一意の識別子を保持します (Windows PowerShellでは、この識別子は *-Name* パラメーターで指定されます)。 たとえば、受信要求されていないトラフィックに対して TCP ポート 80 を有効にする規則 **Allow Web** 80 を作成できます。 ルールの人間が判読できるローカライズされた名前を指定することで、トラフィックが許可される Web サーバーの別のリモート IP アドレスと一致するようにルールを変更できます。

## [PowerShell](#tab/powershell)
```powershell
Set-NetFirewallRule -DisplayName "Allow Web 80" -RemoteAddress 192.168.0.2
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall firewall set rule name="Allow Web 80" new remoteip=192.168.0.2
```

---

Netsh では、変更する規則の名前を指定する必要があり、ファイアウォール規則を取得する別の方法はありません。 Windows PowerShellでは、既知のプロパティを使用してルールのクエリを実行できます。 `Get-NetFirewallRule`を実行すると、アドレスやポートなどの一般的な条件が表示されないことがあります。 これらの条件は、Filters と呼ばれる個別のオブジェクトで表されます。 前に示したように、New-NetFirewallRule と Set-NetFirewallRule ですべての条件を設定できます。 これらのフィールド (ポート、アドレス、セキュリティ、インターフェイス、サービス) に基づいてファイアウォール規則を照会する場合は、フィルター オブジェクト自体を取得する必要があります。 フィルター オブジェクトを使用して、 **Web 80 を許可** する規則のリモート エンドポイントを変更できます (前に行いました)。 Windows PowerShellを使用して、ポート フィルターを使用してポートでクエリを実行し、ローカル ポートに影響を与える他のルールが存在すると仮定して、目的のルールが取得されるまでさらにクエリを作成します。 次の例では、クエリが単一のファイアウォール規則を返し、その後、Windows PowerShellの入力をパイプライン化する機能を利用して`Set-NetFirewallRule` コマンドレットにパイプ処理することを前提としています。

```powershell
Get-NetFirewallPortFilter | ?{$_.LocalPort -eq 80} | Get-NetFirewallRule | ?{ $_.Direction -eq "Inbound" -and $_.Action -eq "Allow"} | Set-NetFirewallRule -RemoteAddress 192.168.0.2
```

ワイルドカード文字を使用してルールのクエリを実行することもできます。 次の例では、特定のプログラムに関連付けられているファイアウォール規則の配列を返します。 配列の要素は、後続の `Set-NetFirewallRule` コマンドレットで変更できます。

```powershell
Get-NetFirewallApplicationFilter -Program "*svchost*" | Get-NetFirewallRule
```

Set コマンドで関連付けられているグループ名を指定すると、グループ内の複数のルールを同時に変更できます。 同じ影響を共有する複数のルールを管理するために、指定した管理グループにファイアウォール規則を追加できます。 次の例では、グループ **Telnet Management** に受信と送信の両方の Telnet ファイアウォール規則を追加します。 Windows PowerShellでは、ルールが最初に作成されるときにグループ メンバーシップが指定されるため、前のルールの例を再作成します。 Netsh では、カスタム ルール グループにルールを追加することはできません。

```powershell
New-NetFirewallRule -DisplayName "Allow Inbound Telnet" -Direction Inbound -Program %SystemRoot%\System32\tlntsvr.exe -RemoteAddress LocalSubnet -Action Allow -Group "Telnet Management"
New-NetFirewallRule -DisplayName "Block Outbound Telnet" -Direction Outbound -Program %SystemRoot%\System32\tlntsvr.exe -RemoteAddress LocalSubnet -Action Allow -Group "Telnet Management"
```

ルールの作成時にグループが指定されていない場合は、Windows PowerShellのドット表記を使用してルールをルール グループに追加できます。 コマンドではルール グループによるクエリが許可されるため、 `Set-NetFirewallRule` を使用してグループを指定することはできません。

```powershell
$rule = Get-NetFirewallRule -DisplayName "Allow Inbound Telnet"
$rule.Group = "Telnet Management"
$rule | Set-NetFirewallRule
```

`Set` コマンドの助けを借りて、ルール グループ名が指定されている場合、グループ メンバーシップは変更されませんが、グループのすべてのルールは、指定されたパラメーターによって示されたのと同じ変更を受け取ります。 次のスクリプトレットでは、ファイアウォール規則に影響を与えるリモート管理を含む定義済みグループ内のすべてのルールを有効にします。

## [PowerShell](#tab/powershell)
```powershell
Set-NetFirewallRule -DisplayGroup "Windows Firewall Remote Management" -Enabled True
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall firewall set rule group="Windows Firewall remote management" new enable=yes
```

---

また、グループまたはルールの他のプロパティによってルールを有効にするための個別の `Enable-NetFirewallRule` コマンドレットもあります。

```powershell
Enable-NetFirewallRule -DisplayGroup "Windows Firewall Remote Management" -Verbose
```

#### ファイアウォール規則を削除する

ルール オブジェクトは、アクティブでなくなっているように無効にすることができます。 Windows PowerShellでは、**Disable-NetFirewallRule** コマンドレットはルールをシステムに残しますが、ルールが適用されなくなり、トラフィックに影響を与えるように無効な状態にします。 無効になっているファイアウォール規則は、 **Enable-NetFirewallRule** で再度有効にすることができます。 このコマンドレットは、デバイスからルール定義を完全に削除する **Remove-NetFirewallRule** とは異なります。 次のコマンドレットは、指定した既存のファイアウォール規則をローカル ポリシー ストアから削除します。

## [PowerShell](#tab/powershell)
```powershell
Remove-NetFirewallRule -DisplayName "Allow Web 80"
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall firewall delete rule name="Allow Web 80"
```

---

他のコマンドレットと同様に、削除するルールを照会することもできます。 ここでは、すべてのブロックファイアウォール規則がデバイスから削除されます。

```powershell
Remove-NetFirewallRule -Action Block
```

**Get** コマンドを使用してルールにクエリを実行し、変数に保存し、影響を受けるルールを確認してから、**Set** コマンドと同様に **Remove** コマンドにパイプ処理する方が安全な場合があります。 次の例では、ブロックされているすべてのファイアウォール規則を表示し、最初の 4 つの規則を削除する方法を示します。

```powershell
$x = Get-NetFirewallRule -Action Block
$x
$x[0-3] | Remove-NetFirewallRule
```

### リモートで管理する

WinRM を使用したリモート管理は、既定で有効になっています。 *CimSession* パラメーターをサポートするコマンドレットは WinRM を使用し、既定でリモートで管理できます。 次の例では、 **RemoteDevice** という名前のデバイス上の永続ストアのすべてのファイアウォール規則を返します。

```powershell
Get-NetFirewallRule -CimSession RemoteDevice
```

*-CimSession* パラメーターを使用して、リモート デバイスで任意の変更やルールの表示を実行できます。 ここでは、リモート デバイスから特定のファイアウォール規則を削除します。

```powershell
$RemoteSession = New-CimSession -ComputerName RemoteDevice
Remove-NetFirewallRule -DisplayName "AllowWeb80" -CimSession $RemoteSession -Confirm
```

### 基本的な IPsec ルール設定を展開する

インターネット プロトコル セキュリティ (IPsec) ポリシーは、IPsec の動作を決定する規則で構成されます。 IPsec では、ネットワーク レベルのピア認証、データ配信元認証、データ整合性、データ機密性 (暗号化)、再生保護がサポートされています。 Windows PowerShellでは、Netsh や Windows ファイアウォール コンソールなどの強力で複雑な IPsec ポリシーを作成できます。 ただし、Windows PowerShellは文字列トークンベースではなくオブジェクトベースであるため、Windows PowerShellの構成により制御と柔軟性が向上します。 Netsh では、認証セットと暗号化セットが、特定の形式のコンマ区切りトークンの一覧として指定されました。 Windows PowerShellでは、既定の設定を使用するのではなく、最初に目的の認証または暗号化提案オブジェクトを作成し、好みの順序でリストにバンドルします。 次に、これらのセットを参照する 1 つ以上の IPsec 規則を作成します。 このモデルの利点は、ルール内の情報へのプログラムによるアクセスがはるかに簡単であるということです。 例を明確にするため、次のセクションを参照してください。 [Image: 1 つの ipsec 規則を作成するためのオブジェクト モデル。]

#### IPsec ルールを作成する

次のコマンドレットは、グループ ポリシー オブジェクトに基本的な IPsec トランスポート モード 規則を作成します。 IPsec 規則は簡単に作成できます。必要なのは表示名で、残りのプロパティは既定値を使用します。 受信トラフィックは認証され、既定のクイック モードとメイン モード設定を使用して整合性がチェックされます。 これらの既定の設定は、コンソールの [IPsec の既定値のカスタマイズ] の下にあります。

## [PowerShell](#tab/powershell)
```powershell
New-NetIPsecRule -DisplayName "Require Inbound Authentication" -PolicyStore domain.contoso.com\gpo_name
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall set store gpo=domain.contoso.com\gpo_name
netsh advfirewall consec add rule name="Require Inbound Authentication" endpoint1=any endpoint2=any action=requireinrequestout
```

---

#### IPsec 規則にカスタム認証方法を追加する

IPsec ルール オブジェクトに AH と ESP の両方を含むクイック モード提案のカスタム セットを作成する場合は、関連付けられたオブジェクトを個別に作成し、関連付けをリンクします。 認証方法の詳細については、「 [IPsec プロトコルの選択](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc757847%28v=ws.10%29)」を参照してください。 その後、IPsec ルールを作成するときに、新しく作成されたカスタム クイック モード ポリシーを使用できます。 暗号化セット オブジェクトは、IPsec ルール オブジェクトにリンクされます。 [Image: crypto set オブジェクト。] この例では、カスタムクイックモード暗号セットを指定して、前に作成した IPsec 規則を基に構築します。 最終的な IPsec 規則では、指定した暗号化方法によって送信トラフィックを認証する必要があります。

## [PowerShell](#tab/powershell)
```powershell
$AHandESPQM = New-NetIPsecQuickModeCryptoProposal -Encapsulation AH,ESP -AHHash SHA1 -ESPHash SHA1 -Encryption DES3
$QMCryptoSet = New-NetIPsecQuickModeCryptoSet -DisplayName "ah:sha1+esp:sha1-des3" -Proposal $AHandESPQM -PolicyStore domain.contoso.com\gpo_name
New-NetIPsecRule -DisplayName "Require Inbound Authentication" -InboundSecurity Require -OutboundSecurity Request -QuickModeCryptoSet $QMCryptoSet.Name -PolicyStore domain.contoso.com\gpo_name
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall set store gpo=domain.contoso.com\gpo_name
netsh advfirewall consec add rule name="Require Outbound Authentication" endpoint1=any endpoint2=any action=requireinrequestout qmsecmethods=ah:sha1+esp:sha1-3des
```

---

#### IKEv2 IPsec トランスポート ルール

企業ネットワークは、別の機関との通信をセキュリティで保護する必要がある場合があります。 ただし、機関は Windows 以外のオペレーティング システムを実行しており、インターネット キー Exchange バージョン 2 (IKEv2) 標準を使用する必要があります。 WINDOWS SERVER 2012で IKEv2 機能を適用するには、IPsec 規則のキー モジュールとして IKEv2 を指定します。 この機能仕様は、コンピューター証明書認証を使用してのみ実行でき、フェーズ 2 認証では使用できません。

```powershell
New-NetIPsecRule -DisplayName "Require Inbound Authentication" -InboundSecurity Require -OutboundSecurity Request -Phase1AuthSet MyCertAuthSet -KeyModule IKEv2 -RemoteAddress $nonWindowsGateway
```

シナリオを含む IKEv2 の詳細については、「 [IKEv2 を使用したエンドツーエンド IPsec 接続のセキュリティ保護](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/securing-end-to-end-ipsec-connections-by-using-ikev2)」を参照してください。

#### あるポリシーから別のポリシーに IPsec 規則をコピーする

同じ規則プロパティを持つファイアウォール規則と IPsec 規則を複製して、異なるポリシー ストア内で再作成するタスクを簡略化できます。 以前に作成したルールをあるポリシー ストアから別のポリシー ストアにコピーするには、関連付けられているオブジェクトも個別にコピーする必要があります。 関連付けられているファイアウォール フィルターをコピーする必要はありません。 他のコマンドレットと同じ方法でコピーするルールをクエリできます。 個々のルールをコピーすることは、Netsh インターフェイスでは不可能なタスクです。 Windows PowerShellを使用してこれを実現する方法を次に示します。

```powershell
$Rule = Get-NetIPsecRule -DisplayName "Require Inbound Authentication"
$Rule | Copy-NetIPsecRule -NewPolicyStore domain.contoso.com\new_gpo_name
$Rule | Copy-NetPhase1AuthSet -NewPolicyStore domain.costoso.com\new_gpo_name
```

#### Windows PowerShellエラーの処理

Windows PowerShell スクリプトのエラーを処理するには、*-ErrorAction* パラメーターを使用します。 このパラメーターは **、Remove** コマンドレットで特に便利です。 特定のルールを削除する場合、ルールが見つからない場合は失敗することがわかります。 ルールが削除されている場合、ルールがまだ存在しない場合は、そのエラーを無視してもかまいません。 この場合は、次の操作を実行して、削除操作中に "ルールが見つかりません" エラーを抑制できます。

```powershell
Remove-NetFirewallRule -DisplayName "Contoso Messenger 98" -ErrorAction SilentlyContinue
```

ワイルドカードを使用するとエラーを抑制することもできますが、削除する予定がなかったルールと一致する可能性があります。 これらのワイルドカードは便利なショートカットですが、誤って削除される余分なルールがないことがわかっている場合にのみ使用してください。 そのため、次のコマンドレットではルールも削除され、"見つかりません" エラーが抑制されます。

```powershell
Remove-NetFirewallRule -DisplayName "Contoso Messenger 98*"
```

ワイルドカードを使用する場合、一致する規則のセットをダブルチェックする場合は、*-WhatIf* パラメーターを使用できます。

```powershell
Remove-NetFirewallRule -DisplayName "Contoso Messenger 98*" -WhatIf
```

一致するルールの一部のみを削除する場合は、 *-Confirm* パラメーターを使用してルールごとの確認プロンプトを取得できます。

```powershell
Remove-NetFirewallRule -DisplayName "Contoso Messenger 98*" -Confirm
```

また、操作全体を実行するだけで、操作の実行時に各ルールの名前を表示することもできます。

```powershell
Remove-NetFirewallRule -DisplayName "Contoso Messenger 98*" -Verbose
```

#### 監視

次のWindows PowerShell コマンドは、デプロイ フェーズの更新サイクルで役立ちます。 特定のストア内のすべての IPsec 規則を表示できるようにするには、次のコマンドを使用します。 Netsh では、このコマンドでは、profile=domain、public または profile=domain、private というルールは表示されません。 ルールに含まれる単一のエントリ ドメインを持つルールのみが表示されます。 次のコマンド例では、すべてのプロファイルの IPsec 規則を示します。

## [PowerShell](#tab/powershell)
```powershell
Show-NetIPsecRule -PolicyStore ActiveStore
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall consec show rule name=all
```

---

現在デバイスに接続されているピアや、セキュリティ アソシエーションの形成に使用されている保護スイートなどの情報については、メイン モードのセキュリティ アソシエーションを監視できます。 次のコマンドレットを使用して、既存のメイン モードルールとそのセキュリティアソシエーションを表示します。

## [PowerShell](#tab/powershell)
```powershell
Get-NetIPsecMainModeSA
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall monitor show mmsa all
```

---

#### ルールのソース GPO を検索する

特定のルールまたはルールのグループのプロパティを表示するには、ルールのクエリを実行します。 クエリが **NotConfigured** として指定されたフィールドを返す場合は、ルールの生成元のポリシー ストアを決定できます。 GPO から取得したオブジェクトの場合 (*-PolicyStoreSourceType* パラメーターは **Show** コマンドで **GroupPolicy** として指定されます)、*-TracePolicyStore* が渡されると、GPO の名前が見つかり、**PolicyStoreSource** フィールドに返されます。

```powershell
Get-NetIPsecRule -DisplayName "Require Inbound Authentication" -TracePolicyStore
```

公開されたソースにはドメイン名が含まれていないことに注意してください。

#### 基本的なドメイン分離ポリシーをデプロイする

IPsec を使用して、ドメイン メンバーを非ドメイン メンバーから分離できます。 ドメイン分離では、IPsec 認証を使用して、ドメインに参加しているデバイスが、organizationのセキュリティを向上させるために通信デバイスの ID を肯定的に確立することを要求します。 IPsec の 1 つ以上の機能を使用して、IPsec ルール オブジェクトを使用してトラフィックをセキュリティで保護できます。 ネットワークにドメイン分離を実装するために、ドメイン内のデバイスは、IPsec によって保護されていない未承諾の受信ネットワーク トラフィックをブロックする IPsec 規則を受け取ります。 ここでは、ドメイン メンバーによる認証を必要とする IPsec 規則を作成します。 この認証により、ドメインに参加しているデバイスを、ドメインに参加していないデバイスから分離できます。 次の例では、受信トラフィックに Kerberos 認証が必要であり、送信トラフィックに対して要求されます。

## [PowerShell](#tab/powershell)
```powershell
$kerbprop = New-NetIPsecAuthProposal -Machine -Kerberos
$Phase1AuthSet = New-NetIPsecPhase1AuthSet -DisplayName "Kerberos Auth Phase1" -Proposal $kerbprop -PolicyStore domain.contoso.com\domain_isolation
New-NetIPsecRule -DisplayName "Basic Domain Isolation Policy" -Profile Domain -Phase1AuthSet $Phase1AuthSet.Name -InboundSecurity Require -OutboundSecurity Request -PolicyStore domain.contoso.com\domain_isolation
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall set store gpo=domain.contoso.com\domain_isolation
netsh advfirewall consec add rule name="Basic Domain Isolation Policy" profile=domain endpoint1="any" endpoint2="any" action=requireinrequestout auth1="computerkerb"
```

---

#### IPsec トンネル モードを構成する

次のコマンドは、ローカル デバイス (1.1.1.1.1) のインターフェイスを介してプライベート ネットワーク (192.168.0.0/16) からのトラフィックをルーティングする IPsec トンネルを作成します 1) パブリック インターフェイス (2.2.2.2) を介して別のプライベート ネットワーク (192.157.0.0/16) にパブリック ネットワークに接続されます。 トンネルを通過するすべてのトラフィックは、ESP/SHA1 を使用して整合性をチェックされ、ESP/DES3 を使用して暗号化されます。

## [PowerShell](#tab/powershell)
```powershell
$QMProposal = New-NetIPsecQuickModeCryptoProposal -Encapsulation ESP -ESPHash SHA1 -Encryption DES3
$QMCryptoSet = New-NetIPsecQuickModeCryptoSet -DisplayName "esp:sha1-des3" -Proposal $QMProposal
New-NetIPSecRule -DisplayName "Tunnel from HQ to Dallas Branch" -Mode Tunnel -LocalAddress 192.168.0.0/16 -RemoteAddress 192.157.0.0/16 -LocalTunnelEndpoint 1.1.1.1 -RemoteTunnelEndpoint 2.2.2.2 -InboundSecurity Require -OutboundSecurity Require -QuickModeCryptoSet $QMCryptoSet.Name
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall consec add rule name="Tunnel from 192.168.0.0/16 to 192.157.0.0/16" mode=tunnel endpoint1=192.168.0.0/16 endpoint2=192.157.0.0/16 localtunnelendpoint=1.1.1.1 remotetunnelendpoint=2.2.2.2 action=requireinrequireout qmsecmethods=esp:sha1-3des
```

---

### IPsec を使用してセキュリティで保護されたファイアウォール規則を展開する

セキュリティで保護されたトラフィックのみを Windows ファイアウォール経由で許可できる状況では、手動で構成されたファイアウォールと IPsec 規則の組み合わせが必要です。 ファイアウォール規則によって、許可されるパケットのセキュリティ レベルが決定され、基になる IPsec 規則によってトラフィックがセキュリティで保護されます。 シナリオは、Windows PowerShellと Netsh で実現でき、デプロイには多くの類似点があります。

#### セキュリティで保護されたファイアウォール規則を作成する (セキュリティで保護されている場合は許可する)

セキュリティで保護されている場合に接続を許可するようにファイアウォール規則を構成するには、対応するトラフィックを認証して整合性を保護し、必要に応じて IPsec によって暗号化する必要があります。 次の例では、トラフィックを認証する必要があるファイアウォール規則を作成します。 コマンドは、リモート デバイスからの接続が別の IPsec 規則を使用して認証されている場合にのみ、受信 Telnet ネットワーク トラフィックを許可します。

## [PowerShell](#tab/powershell)
```powershell
New-NetFirewallRule -DisplayName "Allow Authenticated Telnet" -Direction Inbound -Program %SystemRoot%\System32\tlntsvr.exe -Authentication Required -Action Allow
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall firewall add rule name="Allow Authenticated Telnet" dir=in program=%SystemRoot%\System32\tlntsvr.exe security=authenticate action=allow
```

---

次のコマンドは、最初の (コンピューター) 認証を必要とし、次にオプションの 2 番目の (ユーザー) 認証を試みる IPsec 規則を作成します。 このルールを作成すると、メッセンジャー プログラムのファイアウォール規則の要件を通過するトラフィックがセキュリティで保護され、許可されます。

## [PowerShell](#tab/powershell)
```powershell
$mkerbauthprop = New-NetIPsecAuthProposal -Machine -Kerberos
$mntlmauthprop = New-NetIPsecAuthProposal -Machine -NTLM
$P1Auth = New-NetIPsecPhase1AuthSet -DisplayName "Machine Auth" -Proposal $mkerbauthprop,$mntlmauthprop
$ukerbauthprop = New-NetIPsecAuthProposal -User -Kerberos
$unentlmauthprop = New-NetIPsecAuthProposal -User -NTLM
$anonyauthprop = New-NetIPsecAuthProposal -Anonymous
$P2Auth = New-NetIPsecPhase2AuthSet -DisplayName "User Auth" -Proposal $ukerbauthprop,$unentlmauthprop,$anonyauthprop
New-NetIPSecRule -DisplayName "Authenticate Both Computer and User" -InboundSecurity Require -OutboundSecurity Require -Phase1AuthSet $P1Auth.Name -Phase2AuthSet $P2Auth.Name
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall consec add rule name="Authenticate Both Computer and User" endpoint1=any endpoint2=any action=requireinrequireout auth1=computerkerb,computerntlm auth2=userkerb,userntlm,anonymous
```

---

#### 暗号化とグループ メンバーシップを要求してサーバーを分離する

organization内のデバイスのセキュリティを強化するために、ドメイン メンバーが制限されているドメイン分離を展開できます。 相互通信時に認証が必要であり、認証されていない受信接続を拒否します。 機密データを使用してサーバーのセキュリティを強化するには、エンタープライズ ドメイン内のデバイスのサブセットへのアクセスのみを許可することで、このデータを保護する必要があります。 IPsec は、サーバーを分離することで、この追加の保護層を提供できます。 サーバーの分離では、機密データアクセスは正当なビジネス ニーズを持つユーザーとデバイスに制限され、盗聴を防ぐためにデータがさらに暗号化されます。

#### グループ メンバーシップと暗号化を必要とするファイアウォール規則を作成する

サーバーの分離を展開するために、認証を適用する IPsec 規則上の承認されたユーザーまたはデバイスにトラフィックを制限するファイアウォール規則をレイヤー化します。 次のファイアウォール規則では、"アクセス サーバーに対して承認されました" というカスタム グループのメンバーであるユーザー アカウントからの Telnet トラフィックを許可します。このアクセスは、制限パラメーターを指定することで、デバイス、ユーザー、またはその両方に基づいてさらに制限できます。 セキュリティ記述子定義言語 (SDDL) 文字列は、ユーザーまたはグループのセキュリティ識別子 (SID) を拡張することによって作成されます。 グループの SID の検索の詳細については、「グループ [アカウントの SID の検索](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc753463%28v=ws.10%29#bkmk_FINDSID)」を参照してください。 グループへのアクセスを制限すると、管理者は Windows ファイアウォールまたは IPsec ポリシーを使用して強力な認証サポートを拡張できます。 次の例では、セキュリティ グループを表す SDDL 文字列を作成する方法を示します。

```powershell
$user = new-object System.Security.Principal.NTAccount ("corp.contoso.com\Administrators")
$SIDofSecureUserGroup = $user.Translate([System.Security.Principal.SecurityIdentifier]).Value
$secureUserGroup = "D:(A;;CC;;;$SIDofSecureUserGroup)"
```

前のスクリプトレットを使用すると、次に示すように、セキュリティで保護されたコンピューター グループの SDDL 文字列を取得することもできます。

```powershell
$secureMachineGroup = "D:(A;;CC;;;$SIDofSecureMachineGroup)"
```

セキュリティ グループを作成する方法、または SDDL 文字列を決定する方法の詳細については、「 [SID の操作](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-powershell-1.0/ff730940%28v=technet.10%29)」を参照してください。 Telnet は、暗号化を提供しないアプリケーションです。 このアプリケーションは、名前やパスワードなどのデータをネットワーク経由で送信できます。 このデータは、悪意のあるユーザーによって傍受される可能性があります。 管理者が Telnet の使用を許可し、トラフィックを保護する場合は、IPsec 暗号化を必要とするファイアウォール規則を作成できます。 このファイアウォール規則は、管理者がこのアプリケーションを使用するときに、このポートによって送受信されるすべてのトラフィックが暗号化されていることを確認するために必要です。 IPsec が接続の承認に失敗した場合、このアプリケーションからのトラフィックは許可されません。 この例では、次のファイアウォール規則を作成することで、指定されたセキュリティで保護されたユーザー グループからの認証済みおよび暗号化された受信 Telnet トラフィックのみを許可します。

## [PowerShell](#tab/powershell)
```powershell
New-NetFirewallRule -DisplayName "Allow Encrypted Inbound Telnet to Group Members Only" -Program %SystemRoot%\System32\tlntsvr.exe -Protocol TCP -Direction Inbound -Action Allow -LocalPort 23 -Authentication Required -Encryption Required -RemoteUser $secureUserGroup -PolicyStore domain.contoso.com\Server_Isolation
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall set store gpo=domain.contoso.com\Server_Isolation
netsh advfirewall firewall add rule name="Allow Encrypted Inbound Telnet to Group Members Only" program=%SystemRoot%\System32\tlntsvr.exe protocol=TCP dir=in action=allow localport=23 security=authenc rmtusrgrp ="D:(A;;CC;;; S-1-5-21-2329867823-2610410949-1491576313-1735)"
```

---

#### エンドポイント セキュリティの適用

前の例では、特定のアプリケーションのエンドツーエンドのセキュリティを示しました。 多くのアプリケーションでエンドポイント セキュリティが必要な状況では、アプリケーションごとにファイアウォール規則を使用すると、面倒で管理が困難になる可能性があります。 承認はルールごとの基準をオーバーライドし、IPsec レイヤーで実行できます。 この例では、次のコマンドレットを使用して、承認されたユーザー グループからのトランスポート モード トラフィックのみを許可するようにグローバル IPsec 設定を設定します。 セキュリティ グループの操作については、前の例を参照してください。

```powershell
Set-NetFirewallSetting -RemoteMachineTransportAuthorizationList $secureMachineGroup
```

#### IPsec で保護されたネットワーク トラフィックを許可するファイアウォール規則を作成する (認証済みバイパス)

認証済みバイパスを使用すると、指定した信頼されたデバイスまたはユーザーからのトラフィックがファイアウォール ブロック規則をオーバーライドできます。 このオーバーライドは、管理者がスキャン サーバーを使用して、ポート レベルの例外を使用せずにデバイスを監視および更新する場合に役立ちます。 詳細については、「 [認証されたファイアウォール バイパスを有効にする方法](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc753463%28v=ws.10%29)」を参照してください。 この例では、ブロックするファイアウォール規則が存在することを前提としています。 この例では、指定したデバイスまたはユーザー セキュリティ グループのメンバーであるデバイスまたはユーザー アカウントからのトラフィックとして認証されている場合に、任意の IP アドレスから任意のポート上のネットワーク トラフィックがブロック 規則をオーバーライドすることを許可します。

## [PowerShell](#tab/powershell)
```powershell
New-NetFirewallRule -DisplayName "Inbound Secure Bypass Rule" -Direction Inbound -Authentication Required -OverrideBlockRules $true -RemoteMachine $secureMachineGroup -RemoteUser $secureUserGroup -PolicyStore domain.contoso.com\domain_isolation
```

## [コマンド プロンプト](#tab/cmd)
```cmd
netsh advfirewall set store gpo=domain.contoso.com\domain_isolation
netsh advfirewall firewall add rule name="Inbound Secure Bypass Rule" dir=in security=authenticate action="bypass" rmtcomputergrp="D:(A;;CC;;;S-1-5-21-2329867823-2610410949-1491576313-1114)" rmtusrgrp="D:(A;;CC;;; S-1-5-21-2329867823-2610410949-1491576313-1735)"
```

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/windows-firewall/dynamic-keywords"} -->
## Windows ファイアウォールの動的キーワード

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/dynamic-keywords
- Service: windows-client / itpro-security
- Article date: 2025-04-07
- Summary: Windows ファイアウォールの動的キーワードと、Windows PowerShellを使用して構成する方法について説明します。

Windows ファイアウォールには、Windows ファイアウォールの構成と管理を簡略化する *動的キーワード*と呼ばれる機能が含まれています。

動的キーワードを使用すると、一連の IP アドレス範囲、完全修飾ドメイン名 (FQDN)、および 1 つ以上のファイアウォール規則が参照できる **自動解決** オプションを定義できます。

### 動的キーワードを構成する

動的キーワードを構成するには、次を使用できます。

- [ファイアウォール CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp)。Microsoft Intune などのモバイル デバイス管理 (MDM) ソリューションで使用できます。
- Windows PowerShell

ヒント

Microsoft Intuneは、*再利用可能な設定グループ*と呼ばれる簡略化された管理エクスペリエンスを提供します。 詳細については、「 [ファイアウォール規則のプロファイルに再利用可能な設定グループを追加する](https://learn.microsoft.com/ja-jp/mem/intune/protect/endpoint-security-firewall-policy#add-reusable-settings-groups-to-profiles-for-firewall-rules)」を参照してください。

この記事では、Windows PowerShellを使用して動的キーワードを構成する方法について説明します。

### 動的キーワードと完全修飾ドメイン名 (FQDN)

動的キーワードは、IP アドレス範囲または FQDN のセットを定義することによって構成できます。 FQDN を使用する場合に考慮すべき重要な事項を次に示します。

- FQDN のサポートは、IP アドレスが動的で頻繁に変更される IP ルールを管理するオーバーヘッドを減らすためのサポートです
- FQDN は、すべてのシナリオで IP アドレスに代わるわけではありません。 セキュリティとパフォーマンス上の理由から、可能な限り IP アドレスを使用する必要があります
    - FQDN ルールは、DNS 待機時間やその他の要因が原因で、エンドポイントのパフォーマンスに影響を与える可能性があります
    - FQDN はセキュリティで保護された DNS サービスではありません。 FQDN 解決では、エンドポイントの既定の DNS 構成が使用されます
- FQDN ルールでは、その FQDN を IP アドレスに解決するために DNS クエリを実行する必要があります。 IP アドレスへのトラフィックは、FQDN ルールの DNS クエリを生成する必要があります
    - 制限事項: プロキシ経由でアクセスされる Web サイト、セキュリティで保護された DNS サービス、特定の VPN トンネル構成、エンドポイント上のキャッシュされた IP
- 部分修飾ドメイン名 (PQDN) は許可されますが、FQDN を使用することをお勧めします。 ホストでサポートされているワイルドカード `*` など `*.contoso.com`

FQDN 規則の 2 つの例を次に示します。

- 既定ですべての送信と受信をブロックし、特定の送信トラフィックを許可する
- 既定ですべての受信をブロックし、特定の送信トラフィックをブロックする

注

受信 FQDN 規則はネイティブにサポートされていません。 ただし、 *事前ハイドレート* スクリプトを使用して、ルールの受信 IP エントリを生成できます。

注意

*送信規則のブロックの*既定の構成は、セキュリティが高い特定の環境で考慮できます。 ただし、既定でトラフィックを許可する方法で *受信* 規則の構成を変更しないでください。

高セキュリティ環境では、すべてのアプリのインベントリを維持する必要があります。 レコードには、アプリにネットワーク接続が必要かどうかを含める必要があります。 管理者は、ネットワーク接続を必要とする各アプリに固有の新しいルールを作成し、デバイス管理ソリューションを使用してそれらのルールを一元的にプッシュする必要があります。

#### 関数と既知の制限事項

Windows ファイアウォール FQDN 機能では、Network Protection 外部コールアウト ドライバーを使用して、DNS クエリが FQDN 規則と一致する DNS 応答を検査します。 この機能の重要な機能と制限事項は次のとおりです。

- Network Protection コンポーネントは、DNS クエリを定期的に実行しません。 アプリケーションで DNS クエリを実行する必要がある
- Windows ファイアウォールは、デバイスの再起動時に保存されているすべての解決済み IP アドレスをフラッシュします
- ネットワーク保護は、検査中に UDP パケットを保持しないため、DNS 応答を同期的に検査しません。 その結果、DNS 応答を受信した後にアプリケーションが接続を試みますが、ファイアウォール規則の更新よりも速い場合はブロックされる可能性があります
    - 一般に、アプリケーションには、最初に失敗した接続の再試行ロジックがあり、その結果、問題はエンド ユーザーに対して透過的です
    - 場合によっては、コンポーネントが初期接続の失敗時に再試行ロジックを持っていない可能性があります。 これは、次の 2 つの方法で解決されます。
        - ユーザーは、使用しているアプリケーションで *更新* をヒットすることができ、正常に接続する必要があります
        - 管理者は、この条件が環境内で発生している *事前ハイドレート* スクリプトを巧みに使用できます。

#### FQDN 機能の要件

FQDN 機能の要件を次に示します。

- Microsoft Defenderウイルス対策を有効にし、プラットフォーム バージョン `4.18.2209.7`以降を実行する必要があります。
    - 確認するには、[Windows セキュリティ](windowsdefender://)を開き**、[設定&gt;** **About**] を選択します。
- ネットワーク保護は *、ブロック* モードまたは *監査* モードである必要があります。 詳細については、「 [ネットワーク保護が有効になっているかどうかを確認](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/enable-network-protection#check-if-network-protection-is-enabled)する」を参照してください。
- HTTPS 経由の DNS (DoH) を無効にする必要があります。 お好みのブラウザーを構成するには、次の設定を使用できます。
    - [Microsoft Edge](https://learn.microsoft.com/ja-jp/deployedge/microsoft-edge-policies#control-the-mode-of-dns-over-https)
    - [クロム](https://chromeenterprise.google/policies?policy=DnsOverHttpsMode)
    - [Firefox](https://support.mozilla.org/kb/firefox-dns-over-https)
- デバイスの既定の DNS 解決設定が適用されます。 この機能では、DNS のセキュリティや機能の変更は提供されません
    ヒント

    また、そこから ADMX ファイルをダウンロードし、指示に従い、gpedit.msc を使用してローカル テスト用に構成することもできます。

### Windows PowerShellを使用して動的キーワードを管理する

このセクションでは、Windows PowerShellを使用して動的キーワードを管理する方法の例をいくつか示します。 動的キーワードを使用する場合に考慮すべき重要な点は次のとおりです。

- すべての動的キーワード (keyword) オブジェクトは、それらを表す一意識別子 (GUID) を持っている必要があります
- ファイアウォール規則では、条件に対して IP アドレスを明示的に定義するのではなく、動的キーワードを使用できます
- ファイアウォール規則では、動的キーワードと静的に定義されたアドレス範囲の両方を使用できます
- 動的キーワード (keyword) オブジェクトは、複数のファイアウォール規則間で再利用できます
- ファイアウォール規則にリモート アドレスが構成されていない場合、規則は適用されません。 たとえば、まだ解決されていない `AutoResolve` オブジェクトのみを使用してルールが構成されている場合
- ルールで複数の動的キーワードを使用する場合、 *現在* 解決されているすべてのアドレスにルールが適用されます。 ルールは、未解決のオブジェクトがある場合でも適用されます。 動的キーワード (keyword) アドレスが更新されると、関連付けられているすべてのルール オブジェクトにリモート アドレスが更新されます
- Windows では、ルールと動的キーワード (keyword) アドレス間の依存関係は適用されません。どちらのオブジェクトも最初に作成できます。 ルールは、まだ存在しない動的キーワード (keyword) ID を参照できます。この場合、ルールは適用されません
- 動的キーワード (keyword)アドレスは、ファイアウォール規則によって使用されている場合でも削除できます

#### 送信を許可する

PowerShell から FQDN を許可するスクリプトの例を次に示します。 `$fqdn`変数の値をブロックする FQDN (行 #1) に置き換えます。

```PowerShell
$fqdn = 'contoso.com'
$id = '{' + (new-guid).ToString() + '}'
New-NetFirewallDynamicKeywordAddress -id $id -Keyword $fqdn -AutoResolve $true
New-NetFirewallRule -DisplayName "allow $fqdn" -Action Allow -Direction Outbound -RemoteDynamicKeywordAddresses $id
```

動的キーワード (keyword)アドレスは、`AutoResolve` パラメーターを `$true` または `$false` に設定して作成できます。 `AutoResolve`が `$true` に設定されている場合、Windows はキーワード (KEYWORD)を IP アドレスに解決しようとします。

#### 送信をブロックする

PowerShell から FQDN をブロックするスクリプトの例を次に示します。 `$fqdn`変数の値をブロックする FQDN (行 #1) に置き換えます。

```PowerShell
$fqdn = 'contoso.com'
$id = '{' + (new-guid).ToString() + '}'
New-NetFirewallDynamicKeywordAddress -id $id -Keyword $fqdn -AutoResolve $true
New-NetFirewallRule -DisplayName "block $fqdn" -Action Block -Direction Outbound -RemoteDynamicKeywordAddresses $id
```

#### 自動解決ルールと関連付けられた解決済み IP アドレスを表示する

この例では、`AutoResolve` パラメーターが `$true` に設定され、関連する解決済み IP アドレスを持つすべての動的キーワード (keyword) アドレスを表示する方法を示します。

```PowerShell
Get-NetFirewallDynamicKeywordAddress -AllAutoResolve
```

注

DNS クエリが観察されるまで、IP アドレスは設定されません。

#### FQDN ルールをハイドレートする

次のサンプル スクリプトでは、現在の Windows ファイアウォール構成を読み取り、FQDN ベースの規則を抽出し、各ドメインで DNS 解決を実行します。 その結果、これらのルールの IP アドレスは "事前ハイドレート" されます。

```PowerShell
Get-NetFirewallDynamicKeywordAddress -AllAutoResolve |`
ForEach-Object {
  if(!$_.Keyword.Contains("*")) {
    Write-Host "Getting" $_.Keyword
    resolve-dnsname -Name $_.Keyword -DNSOnly | out-null
  }
}
```

同様のスクリプトを使用して、 `nslookup.exe`を使用して DNS 解決を実行できます。

```PowerShell
Get-NetFirewallDynamicKeywordAddress -AllAutoResolve |`
ForEach-Object {
  if(!$_.Keyword.Contains("*")) {
    Write-Host "Getting" $_.Keyword
    nslookup $_.Keyword
  }
}
```

`nslookup.exe`を使用する場合は、すべての送信ポスチャをブロックする際に*送信*ファイアウォール規則を作成する必要があります。 `nslookup.exe`の送信規則を作成するコマンドを次に示します。

```PowerShell
$appName = 'nslookup'
$appPath = 'C:\Windows\System32\nslookup.exe'
New-NetFirewallRule -DisplayName "allow $appName" -Program $appPath -Action Allow -Direction Outbound -Protocol UDP -RemotePort 53
```

#### すべての送信をブロックし、一部の FQDN を許可する

次の例では、FQDN 評価のためにアプリケーションの一覧が解析されます。 スクリプトに一覧表示されている FQDN は、Microsoft Edge の初回起動時にトラフィックを検査するときに観察されました。

重要

これは完全なリストでも推奨事項でもありません。 これは、適切な接続と機能を確保するためにアプリケーションを評価する方法の例です。

インターネット接続の Microsoft Edge 要件の詳細については、「 [Microsoft Edge エンドポイントの許可リスト](https://learn.microsoft.com/ja-jp/deployedge/microsoft-edge-security-endpoints)」を参照してください。

```PowerShell
$domains = @(
    '*.microsoft.com',
    '*.msftconnecttest.com',
    'assets.msn.com',
    'client.wns.windows.com',
    'config.edge.skype.com',
    'ctldl.windowsupdate.com',
    'dns.msftncsi.com',
    'login.live.com',
    'ntp.msn.com'
)

foreach ($domain in $domains) {
    $id = '{' + (New-Guid).ToString() + '}'
    New-NetFirewallDynamicKeywordAddress -Id $id -Keyword $domain -AutoResolve $true
    New-NetFirewallRule -DisplayName "allow $domain" -Action Allow -Direction Outbound -RemoteDynamicKeywordAddresses $id
}
```

動的キーワードの管理に使用される PowerShell コマンドレットの詳細については、次を参照してください。

- [Get-NetFirewallDynamicKeywordAddress](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/get-netfirewalldynamickeywordaddress)
- [New-NetFirewallDynamicKeywordAddress](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/new-netfirewalldynamickeywordaddress)
- [Remove-NetFirewallDynamicKeywordAddress](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/remove-netfirewalldynamickeywordaddress)
- [Update-NetFirewallDynamicKeywordAddress](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/update-netfirewalldynamickeywordaddress)

API 構造の詳細については、「 [ファイアウォール動的キーワード](https://learn.microsoft.com/ja-jp/windows/win32/ics/firewall-dynamic-keywords)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/windows-firewall/filter-origin-documentation"} -->
## 配信元の監査ログをフィルター処理する

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/filter-origin-documentation
- Service: windows-client / itpro-security
- Article date: 2025-04-07
- Summary: Windows ファイアウォールとフィルター配信元監査ログについて説明し、パケットドロップのトラブルシューティングを行います。

パケット ドロップ イベントを調査するときは、Windows フィルタリング プラットフォーム (WFP) の `Filter Run-Time ID` フィールドを使用して、 `5157` または `5152`を監査できます。

[Image: イベント プロパティ。]

*フィルター ID* は、パケットドロップの原因となったフィルターを一意に識別します。 フィルター ID は、WFP 状態ダンプ出力で検索して、フィルターの送信元であるファイアウォール規則にトレースバックできます。 ただし、フィルター ID はフィルターまたはルールに戻ってトレースするための信頼できるソースではありません。フィルター ID は、ルールがまったく変更されていないにもかかわらず、さまざまな理由で変更される可能性があります。 ID の変更により、診断プロセスのエラーが発生しやすく、困難になります。

パケット ドロップ イベントを正しく効率的にデバッグするには、ブロック フィルターに関するコンテキスト (配信元など) が必要です。 ブロック フィルターは、次のフィルターの配信元の下に分類できます。

1. ファイアウォール規則
2. ファイアウォールの既定のブロック フィルター
    1. AppContainer ループバック
    2. ブート時間の既定値
    3. 検疫の既定値
    4. クエリ ユーザーの既定値
    5. ステルス
    6. ユニバーサル Windows プラットフォーム (UWP) の既定値
    7. Windows サービスのセキュリティ強化 (WSH) の既定値

次のセクションでは、Windows 11 および Windows Server 2022 の`5157`と`5152`を監査するための機能強化と、これらのイベントでのフィルターの配信元の使用方法について説明します。

### ファイアウォール監査の強化

Windows 11 および Windows Server 2022 以降、監査`5157`および`5152` イベントに追加された 2 つの新しいフィールドは*、フィルターの配信元*と*インターフェイス インデックス*です。

- *[フィルターの配信元*] フィールドは、ドロップの原因を特定するのに役立ちます。 ファイアウォールからのパケット ドロップは、Windows ファイアウォール サービスによって作成された既定のブロック フィルターまたはユーザー、ポリシー、サービス、アプリによって作成される可能性があるファイアウォール規則によって明示的に削除されます。フィルター配信元' は、 *ルール ID* (ファイアウォール規則の一意の識別子) または既定のブロック フィルターの名前のいずれかを指定します
- *[インターフェイス インデックス*] フィールドは、パケットがドロップされたネットワーク インターフェイスを指定します。 このフィールドは、*フィルターの配信元*が検疫の*既定値*である場合に、検疫されたインターフェイスを識別するのに役立ちます

特定の監査イベントを有効にするには、管理者コマンド プロンプトで対応するコマンドを実行します。

| 監査# | Enable コマンド | Link |
| --- | --- | --- |
| 5157 | `Auditpol /set /category:"System" /SubCategory:"Filtering Platform Connection" /success:enable /failure:enable` | [5157(F): Windows フィルタリング プラットフォームが接続をブロックしました。](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/event-5157) |
| 5152 | `Auditpol /set /category:"System" /SubCategory:"Filtering Platform Packet Drop" /success:enable /failure:enable` | [5152(F): Windows フィルタリング プラットフォームがパケットをブロックしました。](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/event-5152) |

### フィルター配信元を使用したパケット ドロップのデバッグ フローの例

監査によって *[フィルターの配信元* ] と *[インターフェイス インデックス] が*表示されるため、ネットワーク管理者は、ネットワーク パケットドロップの根本原因と、それが発生したインターフェイスを特定できます。

[Image: イベント監査。]

次のセクションは *フィルターの配信元* の種類で割られます。値はルール名か、既定のブロック フィルターの 1 つの名前です。 フィルターの配信元が既定のブロック フィルターの 1 つである場合は、「ファイアウォールの 既定のブロック フィルター」セクションに進みます。

### ファイアウォール規則

次の PowerShell コマンドを実行して、 `Filter Origin`を使用してルール情報を生成します。

```Powershell
Get-NetFirewallRule -Name "<Filter Origin>"
Get-NetFirewallRule -Name " {A549B7CF-0542-4B67-93F9-EEBCDD584377} "
```

[Image: ファイアウォール規則。]

削除の原因となったルールを特定した後、ネットワーク管理者は、使用可能な [ツール](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/tools)の 1 つを介して必要なトラフィックを許可するようにルールを変更または無効にすることができます。 ネットワーク管理者は、ルールの *DisplayName* を使用して UI でルールを見つけることができます。

注

Windows ファイアウォール UI を使用して、Mobile デバイス管理 (MDM) ストアからのファイアウォール規則を検索することはできません。 さらに、上記の方法は、 *フィルターの配信元* が既定のブロック フィルターの 1 つである場合、ファイアウォール規則に対応していないため機能しません。

### ファイアウォールの既定のブロック フィルター

#### AppContainer ループバック

AppContainer ループバック ブロック フィルターの配信元からのネットワーク ドロップ イベントは、ユニバーサル Windows プラットフォーム (UWP) アプリで localhost ループバックが正しく有効になっていない場合に発生します。

- ローカル デバッグ環境で localhost ループバックを有効にするには、「[localhost との通信](https://learn.microsoft.com/ja-jp/windows/iot-core/develop-your-app/loopback)」を参照してください。
- 別の UWP またはパッケージ化された Win32 アプリと通信するためにループバック アクセスを必要とする発行済みアプリに対して localhost ループバックを有効にするには、「[uap4:LoopbackAccessRules](https://learn.microsoft.com/ja-jp/uwp/schemas/appxpackage/uapmanifestschema/element-uap4-loopbackaccessrules)」を参照してください。

#### ブート時間の既定値

ブート時の既定のブロック フィルター配信元からのネットワーク ドロップ イベントは、コンピューターが起動中で、ファイアウォール サービスがまだ実行されていない場合に発生します。 サービスでは、トラフィックを許可するブート時間許可フィルターを作成する必要があります。 ファイアウォール規則を使用してブート時間フィルターを追加することはできません。

#### 検疫の既定値

検疫の既定の *ブロック フィルター* からのネットワークドロップは、インターフェイスがファイアウォール サービスによって一時的に検疫されるときに発生します。 ファイアウォール サービスは、ネットワーク上の変更を検出するとインターフェイスを検疫し、その他のいくつかの要因に基づいて、ファイアウォール サービスによってインターフェイスがセーフガードとして検疫される可能性があります。 インターフェイスが検疫されると、検疫の既定の *ブロック フィルター* によって、新しいループバック以外の受信接続がブロックされます。

次の PowerShell コマンドを実行して、インターフェイスに関する詳細情報を生成します。

```Powershell
Get-NetIPInterface -InterfaceIndex <Interface Index>
```

検疫機能の詳細については、「検疫の [動作](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/quarantine)」を参照してください。

注

検疫関連のパケット ドロップは一時的な場合が多く、インターフェイスのネットワーク変更以外の何も意味しません。

#### クエリ ユーザーの既定値

クエリ ユーザーの既定のブロック フィルターからのネットワーク パケットドロップは、パケットの受信接続を許可する明示的な規則が作成されていない場合に発生します。 アプリケーションがソケットにバインドするが、そのポートでパケットを許可するための対応する受信規則がない場合、Windows は、使用可能なネットワーク カテゴリでアプリがパケットを受信することを許可または拒否するためのポップアップを生成します。 ユーザーがポップアップで接続を拒否することを選択した場合、アプリへの後続の受信パケットは削除されます。 ドロップを解決するには:

1. このアプリケーションのパケットを許可する受信ファイアウォール規則を作成します。 ルールを使用すると、パケットはクエリ ユーザーの既定のブロック フィルターをバイパスできます
2. ファイアウォール サービスによって自動生成された可能性があるブロック クエリ ユーザー ルールを削除する

すべてのクエリ ユーザー ブロック 規則の一覧を生成するには、次の PowerShell コマンドを実行します。

```Powershell
Get-NetFirewallRule | Where {$_.Name -like "*Query User*"}
```

クエリ ユーザーのポップアップ機能は、既定で有効になっています。 クエリ ユーザーのポップアップを無効にするには、管理コマンド プロンプトで次のコマンドを実行します。

```cmd
Netsh set allprofiles inboundusernotification disable
```

または、PowerShell で次の手順を実行します。

```Powershell
Set-NetFirewallProfile -NotifyOnListen False
```

#### ステルス

通常、ポート スキャンを防ぐために、ステルス フィルターからのネットワーク ドロップが行われます。

ステルス モードを無効にするには、「 [Windows でステルス モードを無効にする](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/disable-stealth-mode)」を参照してください。

#### UWP の既定値

ユニバーサル Windows プラットフォーム (UWP) の既定の受信/送信ブロック フィルターからのネットワークドロップは、多くの場合、UWP アプリが正しく構成されていない (つまり、UWP アプリに正しい機能トークンがないか、ループバックが有効になっていない) か、プライベート範囲が正しく構成されていないことが原因です。

UWP の既定のブロック フィルターによって引き起こされるドロップをデバッグする方法の詳細については、「 [UWP アプリ接続の問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/troubleshooting-uwp-firewall)」を参照してください。

#### WSH の既定値

Windows Service Hardening (WSH) の既定のフィルターからのネットワークの削除は、保護されたサービスのネットワーク トラフィックを許可する明示的な Windows サービスセキュリティ強化許可ルールがなかったことを示します。 ブロックが予期されない場合は、サービス所有者がサービスの *許可規則* を構成する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/windows-firewall/hyper-v-firewall"} -->
## Hyper-V ファイアウォール

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/hyper-v-firewall
- Service: windows-client / itpro-security
- Article date: 2025-04-07
- Summary: PowerShell または構成サービス プロバイダー (CSP) を使用して Hyper-V ファイアウォール規則と設定を構成する方法について説明します。

バージョン 22H2 Windows 11以降、Hyper-V ファイアウォールは、windows でホストされているコンテナー (Linux 用 Windows サブシステム (WSL) を含む) との間の受信および送信トラフィックのフィルター処理を可能にするネットワーク ファイアウォール ソリューションです。 この記事では、PowerShell または構成サービス プロバイダー (CSP) を使用して Hyper-V ファイアウォール規則と設定を構成する方法について説明します。

重要

Hyper-V ファイアウォールの構成は、グループ ポリシー (GPO) では使用できません。 WINDOWS ファイアウォール設定が GPO 経由で構成され、Hyper-V ファイアウォール設定が CSP 経由で構成されていない場合、該当する規則と設定は GPO 構成から自動的にミラーリングされます。

### PowerShell を使用して Hyper-V ファイアウォールを構成する

このセクションでは、PowerShell を使用して Hyper-V ファイアウォールを管理する手順について説明します。

#### WSL GUID を取得する

Hyper-V ファイアウォール規則は、 *VMCreatorId* ごとに有効になります。 VMCreatorId を取得するには、次のコマンドレットを使用します。

```powershell
Get-NetFirewallHyperVVMCreator
```

出力には、一意の識別子 `VMCreatorId` プロパティと `friendly name` プロパティを持つ VmCreator オブジェクト型が含まれています。 たとえば、次の出力は WSL のプロパティを示しています。

```powershell
PS C:\> Get-NetFirewallHyperVVMCreator
VMCreatorId : {40E0AC32-46A5-438A-A0B2-2B479E8F2E90}
FriendlyName : WSL
```

注

WSL VMCreatorId が `{40E0AC32-46A5-438A-A0B2-2B479E8F2E90}`。

#### Hyper-V ファイアウォールの設定を確認する

Hyper-V ファイアウォールには、一般的に VMCreatorId に適用される設定があります。 [Get-NetFirewallHyperVVMSetting](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/get-netfirewallhypervvmsetting) コマンドレットを使用して、設定をチェックします。 たとえば、WSL に適用されるポリシーは、次のコマンドを使用して取得できます。

```powershell
Get-NetFirewallHyperVVMSetting -PolicyStore ActiveStore -Name '{40E0AC32-46A5-438A-A0B2-2B479E8F2E90}'
```

注

`-PolicyStore ActiveStore` は *適用された設定* を返します。

出力には、次の値が含まれています。

| 値 | 説明 |
| --- | --- |
| `Enabled` (True/False) | True を指定すると、WSL VM に対して Hyper-V ファイアウォールが有効になります。 |
| `DefaultInboundAction`, `DefaultOutboundAction` | これらは、WSL コンテナーに出入りするパケットに適用される既定のルール ポリシーです。 ルール ポリシーは、この記事の説明に従って変更できます。 |
| `LoopbackEnabled` | Hyper-V ファイアウォール規則を必要とせずに、ホストとコンテナー間のループバック トラフィックが許可されているかどうかを追跡します。 WSL では、既定でこれを有効にして、Windows ホストが WSL と通信し、WSL が Windows ホストと通信できるようにします。 |
| `AllowHostPolicyMerge` | Windows Host Firewall Enterprise Settings (GPO)、Hyper-V Firewall Enterprise Settings (CSP)、Windows Host Firewall Enterprise Settings (CSP)、ローカル Hyper-V ファイアウォール設定、ローカル ホスト ファイアウォール設定の対話方法を決定します。この設定の詳細については、 [Set-NetFirewallHyperVVMSetting コマンドレットを参照](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/set-netfirewallhypervvmsetting) してください。 |

#### Hyper-V ファイアウォール設定を構成する

Hyper-V ファイアウォールを構成するには、 [Set-NetFirewallHyperVVMSetting コマンドを](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/set-netfirewallhypervvmsetting) 使用します。 たとえば、次のコマンドは、既定の受信接続を *許可*に設定します。

```powershell
Set-NetFirewallHyperVVMSetting -Name '{40E0AC32-46A5-438A-A0B2-2B479E8F2E90}' -DefaultInboundAction Allow
```

#### ファイアウォール規則

Hyper-V ファイアウォール規則は、PowerShell から列挙して作成できます。 ルールを表示するには、 [Get-NetFirewallHyperVRule コマンドレットを](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/get-netfirewallhypervrule) 使用します。 たとえば、WSL にのみ関連するファイアウォール規則を表示するには、次のコマンドを使用します。

```powershell
Get-NetFirewallHyperVRule -VMCreatorId '{40E0AC32-46A5-438A-A0B2-2B479E8F2E90}'
```

特定の規則を構成するには、 [Set-NetFirewallHyperVRule コマンドレットを](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/set-netfirewallhypervrule) 使用します。

たとえば、ポート 80 で WSL への TCP トラフィックを許可する受信規則を作成するには、次のコマンドを使用します。

```powershell
New-NetFirewallHyperVRule -Name MyWebServer -DisplayName "My Web Server" -Direction Inbound -VMCreatorId '{40E0AC32-46A5-438A-A0B2-2B479E8F2E90}' -Protocol TCP -LocalPorts 80
```

#### 特定のプロファイルへの Hyper-V ファイアウォール規則と設定をターゲットにする

Hyper-V ファイアウォール規則と設定は、デバイスが接続されているネットワークの種類に基づく *ファイアウォール プロファイル*を対象にすることができます。

- パブリック プロファイル
- プライベート プロファイル
- ドメイン プロファイル

ポリシー オプションは既に説明したオプションと似ていますが、接続されている Windows ホスト ネットワーク アダプターの特定のプロファイルに適用されます。

プロファイルごとの設定を表示するには、次のコマンドを使用します。

```powershell
Get-NetFirewallHyperVProfile -PolicyStore ActiveStore
```

注

`-PolicyStore ActiveStore` は *適用された設定* を返します。

出力には、前のセクションで説明した値と比較して余分な値が含まれています。

| 値 | 説明 |
| --- | --- |
| `AllowLocalFirewallRules` (True/False) | この設定は、エンタープライズ Hyper-V ファイアウォール規則 (CSP または GPO) がローカルに定義された Hyper-V ファイアウォール規則と対話する方法を決定します。- 値が *True の*場合、エンタープライズ Hyper-V ファイアウォール規則とローカルで定義された規則の両方が適用されます- 値が *False の*場合、ローカルで定義された Hyper-V ファイアウォール規則は適用されず、エンタープライズ 規則のみが適用されます。 |

注

プロファイルごとにこれらの **設定** を構成するには、 [Set-NetFirewallHyperVProfile コマンドレットを](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/set-netfirewallhypervprofile) 使用します。

[Set-NetFirewallHyperVRule](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/set-netfirewallhypervrule) コマンドレットを使用してプロファイルごとにこれらの**規則**を構成するには、`-Profile` オプションを使用します。

### CSP を使用して Hyper-V ファイアウォールを構成する

たとえば、Microsoft Intune などの MDM ソリューションを使用して、[ファイアウォール CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp) を使用して Hyper-V ファイアウォールを構成できます。

CSP オプションの詳細については、次のリンクを参照してください。

- [Hyper-V ファイアウォール設定を構成](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstorehypervvmsettings)する: Hyper-V ファイアウォール設定を構成する
- [Hyper-V ファイアウォール規則の構成: Hyper-V ファイアウォール](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstorehypervfirewallrules)を介してトラフィックを制御する規則の一覧を構成する

Microsoft Intuneを使用してファイアウォールを構成する方法については、「[エンドポイント セキュリティのファイアウォール ポリシー](https://learn.microsoft.com/ja-jp/mem/intune/protect/endpoint-security-firewall-policy)」を参照してください。

####  フィードバックを提供する

Hyper-V ファイアウォールに関するフィードバックを提供するには、[**フィードバック ハブ**](feedback-hub://?tabid=2&amp;newFeedback=true&amp;feedbackType=1)を開き、[**セキュリティとプライバシー] &gt; Microsoft Defender [ファイアウォールとネットワーク保護]** カテゴリを使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/windows-firewall/quarantine"} -->
## 検疫の動作

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/quarantine
- Service: windows-client / itpro-security
- Article date: 2025-04-07
- Summary: Windows ファイアウォールと検疫機能の動作について説明します。

ネットワーク管理者が直面するセキュリティ上の課題の 1 つは、ネットワーク変更後にデバイスを適切に構成することです。

ネットワークの変更は頻繁に発生する可能性があります。 変更後にネットワークを再割り当てし、デバイスに正しいセキュリティ ポリシーを適用するために必要な操作は、不利益であり、かなりの CPU 時間が必要になる場合があります。 操作によるこの要件は、ドメインの一部であるデバイスに特に当てはまります。 ネットワークの再分類中にセキュリティ ポリシーを適用する遅延が脆弱性のために悪用される可能性があります。

悪用の可能性に対抗するために、Windows ファイアウォールは、システムがネットワークを正常に再暗号化するまでインターフェイスを検疫し、Windows フィルター プラットフォーム (WFP) に更新されたインターフェイス構成に適切なフィルターが適用されます。 検疫中、例外のない新しい受信接続はすべてブロックされます。

このドキュメントでは、検疫機能について説明し、アプリケーション トラフィックが検疫によってブロックされる理由について説明します。

### 検疫フィルター

検疫機能は、次の 3 つのカテゴリに分割できるフィルターを作成します。

- 既定の受信ブロック フィルターを検疫する
- 検疫の既定の例外フィルター
- インターフェイスのアンクォンチン フィルター

これらのフィルターは、 `FWPM_SUBLAYER_MPSSVC_QUARANTINE` サブレイヤーに追加され、これらのレイヤーは次のとおりです。

1. `FWPM_LAYER_ALE_AUTH_CONNECT_V4`
2. `FWPM_LAYER_ALE_AUTH_CONNECT_V6`
3. `FWPM_LAYER_ALE_AUTH_RECV_ACCEPT_V4`
4. `FWPM_LAYER_ALE_AUTH_RECV_ACCEPT_V6`

注

ポリシー設定によって追加されたファイアウォール規則は、検疫サブレイヤーのフィルターには影響しません。 ファイアウォール規則からのフィルターは、 `FWPM_SUBLAYER_MPSSVC_WF` サブレイヤーに追加されます。 つまり、独自の例外フィルターを追加して、パケットが検疫フィルターによって評価されないようにすることはできません。

WFP レイヤーとサブレイヤーの詳細については、「 [WFP 操作](https://learn.microsoft.com/ja-jp/windows/win32/fwp/basic-operation)」を参照してください。

#### 既定の受信ブロック フィルターを検疫する

*検疫の既定の受信ブロック フィルター*は、パケットが検疫サブレイヤー内の別のフィルターによって明示的に許可されていない限り、新しい非ループバック受信接続をブロックします。

#### 検疫の既定の例外フィルター

インターフェイスが検疫状態の場合、検疫の既定の例外フィルターは、例外フィルターの条件を満たしていることを考えると、新しい受信接続を許可します。 例外フィルターの 1 つの例として、検疫の既定の受信ループバック例外フィルターがあります。 この例外フィルターは、インターフェイスが検疫状態にある場合にすべてのループバック パケットを許可します。

#### インターフェイスのアンクォンチン フィルター

インターフェイスが正常に分類された場合、インターフェイスアンクォンチン フィルターを使用すると、すべての非ループバック パケットが許可されます。

### 検疫フロー

次のイベントでは、検疫の一般的なフローについて説明します。

1. 現在のネットワーク インターフェイスに若干の変更があります
2. インターフェイスのアン検疫フィルターでは、新しい受信接続は許可されません。 インターフェイスが検疫状態になりました
3. すべての非ループバック受信接続は、検疫の既定の例外フィルターによって許可されるか、検疫の既定の受信ブロック フィルターによって削除されます
4. 古いインターフェイス状態に適用できる WFP フィルターは削除されます
5. 新しいインターフェイス状態に適用できる WFP フィルターが追加されます。これには、このインターフェイスの非検疫フィルターが含まれます。 これらのフィルターは、インターフェイスの現在の状態に合わせて更新されます
6. インターフェイスの非検疫フィルターで新しい非ループバック パケットが許可されるため、インターフェイスは検疫状態を終了しました

### 検疫診断

検疫の既定の受信ブロック フィルターからパケット ドロップを識別する方法は 2 つあります。

ネットワーク接続の問題が再現可能であることを考えると、管理コマンド プロンプトで次を実行して診断トレースを収集できます。

```cmd
Netsh wfp cap start
<Reproduce network connectivity issue>
Netsh wfp cap stop
```

これらのコマンドは、wfpdiag.cab を生成します。 .cab 内には wfpdiag.xml が存在し、その再生中に存在したドロップ `netEvents` とフィルターが含まれています。

wfpdiag.xml 内で、`netEvent`の種類として`FWPM_NET_EVENT_TYPE_CLASSIFY_DROP`されている`netEvents`を検索します。 関連するドロップ イベントを見つけるには、宛先 IP アドレス、パッケージ SID、またはアプリケーション ID 名が一致するドロップ イベントを検索します。

アプリケーション ID 名の文字はピリオドで区切られます。

```XML
 <asString>         \\.d.e.v.i.c.e.\\.h.a.r.d.d.i.s.k.v.o.l.u.m.e.1.\\.w.i.n.d.o.w.s.\\.s.y.s.t.e.m.3.2.\\.s.v.c.h.o.s.t...e.x.e... </asString>
```

`netEvent`には、ドロップされたパケットに関する詳細情報 (その機能、パケットをドロップしたフィルターなど) が含まれています。

そのパケットをドロップしたフィルターが検疫の既定の受信ブロック フィルターによって行われた場合、ドロップ `netEvent`には`Quarantine Default`として`filterOrigin`が含まれます。

次のコードは、`Quarantine Default`としての`filterOrigin`を含むサンプル `netEvent`です。

```XML
<netEvent>
    <header>
        <timeStamp>2020-10-07T01:03:56.281Z</timeStamp>
        <flags numItems="9">
            <item>FWPM_NET_EVENT_FLAG_IP_PROTOCOL_SET</item>
            <item>FWPM_NET_EVENT_FLAG_LOCAL_ADDR_SET</item>
            <item>FWPM_NET_EVENT_FLAG_REMOTE_ADDR_SET</item>
            <item>FWPM_NET_EVENT_FLAG_LOCAL_PORT_SET</item>
            <item>FWPM_NET_EVENT_FLAG_REMOTE_PORT_SET</item>
            <item>FWPM_NET_EVENT_FLAG_APP_ID_SET</item>
            <item>FWPM_NET_EVENT_FLAG_USER_ID_SET</item>
            <item>FWPM_NET_EVENT_FLAG_IP_VERSION_SET</item>
            <item>FWPM_NET_EVENT_FLAG_PACKAGE_ID_SET</item>
        </flags>
        <ipVersion>FWP_IP_VERSION_V4</ipVersion>
        <ipProtocol>17</ipProtocol>
        <localAddrV4>255.255.255.255</localAddrV4>
        <remoteAddrV4>10.195.33.252</remoteAddrV4>
        <localPort>21</localPort>
        <remotePort>61706</remotePort>
        <scopeId>0</scopeId>
        <appId>
            <data>5c00640065006d00330032005c0073007600630068006f00730074002e006500780065000000</data>
            <asString>\.d.e.v.i.c.e.\.h.a.r.d.d.i.s.k.v.o.l.u.m.e.1.\.w.i.n.d.o.w.s.\.s.y.s.t.e.m.3.2.\.s.v.c.h.o.s.t...e.x.e...</asString>
        </appId>
        <userId>S-1-5-19</userId>
        <addressFamily>FWP_AF_INET</addressFamily>
        <packageSid>S-1-0-0</packageSid>
        <enterpriseId/>
        <policyFlags>0</policyFlags>
        <effectiveName/>
    </header>
    <type>FWPM_NET_EVENT_TYPE_CLASSIFY_DROP</type>
    <classifyDrop>
        <filterId>66241</filterId>
        <layerId>44</layerId>
        <reauthReason>0</reauthReason>
        <originalProfile>0</originalProfile>
        <currentProfile>0</currentProfile>
        <msFwpDirection>MS_FWP_DIRECTION_OUT</msFwpDirection>
        <isLoopback>false</isLoopback>
        <vSwitchId/>
        <vSwitchSourcePort>0</vSwitchSourcePort>
        <vSwitchDestinationPort>0</vSwitchDestinationPort>
    </classifyDrop>
    <internalFields>
        <internalFlags numItems="1">
            <item>FWPM_NET_EVENT_INTERNAL_FLAG_FILTER_ORIGIN_SET</item>
        </internalFlags>
        <capabilities/>
        <fqbnVersion>0</fqbnVersion>
        <fqbnName/>
        <terminatingFiltersInfo numItems="3">
            <item>
                <filterId>66241</filterId>
                <subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_QUARANTINE</subLayer>
                <actionType>FWP_ACTION_BLOCK</actionType>
            </item>
            <item>
                <filterId>74045</filterId>
                <subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WSH</subLayer>
                <actionType>FWP_ACTION_BLOCK</actionType>
            </item>
            <item>
                <filterId>73602</filterId>
                <subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WF</subLayer>
                <actionType>FWP_ACTION_BLOCK</actionType>
            </item>
        </terminatingFiltersInfo>
        <filterOrigin>Quarantine Default</filterOrigin>
         <interfaceIndex>5</interfaceIndex>
    </internalFields>
</netEvent>
```

または、フィルター 処理プラットフォーム接続の失敗の監査が有効になっている場合、ドロップ イベントは Windows イベント ビューアーに記録されます。

プラットフォーム接続のフィルター監査を有効にするには、管理コマンド プロンプトで次のコマンドを実行します。

```cmd
Auditpol /set /category:"System" /SubCategory:"Filtering Platform Connection" /success:enable /failure:enable
```

`Quarantine Default`としての`filterOrigin`を使用したサンプル ドロップ監査。

[Image: 検疫の既定値。]

ドロップのフィルターの配信元が検疫の既定の受信ブロック フィルターとして識別されたら、インターフェイスをさらに調査する必要があります。 関連するインターフェイスを見つけるには、次の PowerShell コマンドの`netEvent`またはイベント監査の`InterfaceIndex`値を使用して、インターフェイスに関する詳細情報を生成します。

```Powershell
Get-NetIPInterface -InterfaceIndex <Interface Index>
Get-NetIPInterface -InterfaceIndex 5
```

インターフェイス名の助けを借りて、イベント ビューアーは、インターフェイスに関連する変更を検索できます。

より多くのネットワーク監査イベントを有効にするには、「 [IPsec および Windows ファイアウォール監査イベントを有効にする](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc754714%28v=ws.10%29)」を参照してください。

検疫の既定の受信ブロック フィルターからのパケット ドロップは一時的なものであることが多く、インターフェイスのネットワーク変更以外の何も意味しません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/windows-firewall/rules"} -->
## Windows ファイアウォール規則

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/rules
- Service: windows-client / itpro-security
- Article date: 2025-06-06
- Summary: Windows ファイアウォール規則と設計に関する推奨事項について説明します。

多くの場合、管理者の最初の手順は、 *ファイアウォール規則*を使用してファイアウォール プロファイルをカスタマイズして、アプリケーションやその他の種類のソフトウェアと連携できるようにすることです。 たとえば、管理者またはユーザーは、プログラムに対応するルールを追加するか、ポートまたはプロトコルを開くか、定義済みの種類のトラフィックを許可することを選択できます。

この記事では、ファイアウォール規則を作成および管理するための概念と推奨事項について説明します。

### 受信規則と送信規則の規則の優先順位

多くの場合、アプリケーションがネットワークで機能するためには、特定の種類の受信トラフィックを許可する必要があります。 管理者は、受信例外を構成するときに、次の規則の優先順位の動作に留意する必要があります。

1. 明示的に定義された許可規則は、既定のブロック設定よりも優先されます。
2. 明示的なブロック規則は、競合する許可規則よりも優先されます。
3. 2 で説明したように明示的なブロック規則がある場合を除き、より具体的なルールが、より具体的なルールよりも優先されます。 たとえば、規則 1 のパラメーターに IP アドレス範囲が含まれている場合、規則 2 のパラメーターに 1 つの IP ホスト アドレスが含まれている場合、規則 2 が優先されます。

1 と 2 のため、一連のポリシーを設計するときは、誤って重複する可能性がある他の明示的なブロック ルールがないことを確認する必要があるため、許可するトラフィック フローが妨げられます。

送信規則は、同じ優先順位の動作に従います。

注

Windows ファイアウォールでは、重み付けされた管理者割り当てルールの順序はサポートされていません。 予想される動作を持つ有効なポリシー セットは、説明に従って、いくつかの一貫性のある論理ルールの動作を念頭に置いて作成できます。

### アプリケーションルール

最初にインストールすると、ネットワーク アプリケーションとサービスは、適切に機能するために必要なプロトコル/ポート情報を指定する *リッスン呼び出し* を発行します。 Windows ファイアウォールには既定の *ブロック* アクションがあるため、トラフィックを許可する受信例外ルールを作成する必要があります。 アプリまたはアプリ インストーラー自体が、このファイアウォール規則を追加するのが一般的です。 それ以外の場合は、ユーザー (またはユーザーの代わりにファイアウォール管理者) が手動でルールを作成する必要があります。

アクティブなアプリケーションまたは管理者が定義した許可規則がない場合は、アプリの初回起動時またはネットワーク内での通信を試行するときに、アプリケーションのパケットを許可またはブロックするようにユーザーに求めるダイアログ ボックスが表示されます。

- ユーザーに管理者権限がある場合は、メッセージが表示されます。 *[いいえ]* と応答するか、プロンプトを取り消すと、ブロック ルールが作成されます。 通常、2 つのルールが作成され、それぞれ TCP トラフィックと UDP トラフィックに対して 1 つ作成されます。
- ユーザーがローカル管理者ではなく、ユーザーにプロンプトが表示された場合は、ブロック ルールが作成されます。 選択されているオプションは関係ありません。

通知プロンプトを無効にするには、 [コマンド ライン](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/configure-with-command-line) または **Windows ファイアウォールと Advanced Security** コンソールを使用できます。

[Image: Microsoft Teamsを許可するユーザー アカウント制御 (UAC) プロンプトを示すスクリーンショット。]

これらのシナリオでは、ルールが追加されたら、プロンプトを再度生成するために削除する必要があります。 そうでない場合、トラフィックは引き続きブロックされます。

注

ファイアウォールの既定の設定は、セキュリティ用に設計されています。 既定ですべての受信接続を許可すると、さまざまな脅威にネットワークが導入されます。 そのため、Microsoft 以外のソフトウェアからの受信接続に対する例外の作成は、信頼されたアプリ開発者、ユーザー、または管理者がユーザーに代わって決定する必要があります。

注

`C:\*\teams.exe`などのワイルドカード パターンの使用は、アプリケーション ルールではサポートされていません。 ルールは、アプリケーションへの完全なパスを使用してのみ作成できます。

#### アプリコントロールのタグ付けポリシー

Windows ファイアウォールでは、ファイアウォール規則での App Control for Business Application ID (AppID) タグの使用がサポートされています。 この機能を使用すると、絶対パスを使用したりセキュリティを損なったりすることなく、プロセス タグを参照することで、Windows ファイアウォール規則をアプリケーションまたはアプリケーションのグループにスコープを設定できます。 この構成には、次の 2 つの手順があります。

1. *App Control AppId タグ付けポリシーの*展開: App Control for Business ポリシーを展開する必要があります。これは、個々のアプリケーションまたはアプリケーションのグループを指定して*、PolicyAppId タグ*をプロセス トークンに適用することを指定します。 次に、管理者は、一致する *PolicyAppId* でタグ付けされたすべてのプロセスにスコープを設定するファイアウォール規則を定義できます。 詳細については、「 [App Control AppId タグ付けガイド](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/appidtagging/appcontrol-appid-tagging-guide) 」を参照して、AppID ポリシーを作成、デプロイ、テストしてアプリケーションにタグを付けます。
2. 次の 2 つの方法のいずれかを使用して *、PolicyAppId タグ*を使用してファイアウォール規則を構成します。
    - Microsoft Intuneなどの MDM ソリューションで[ファイアウォール CSP の PolicyAppId ノード](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstorefirewallrulesfirewallrulenamepolicyappid)を使用する。 Microsoft Intuneを使用する場合は、パス **Endpoint security**&gt;**Firewall**&gt;**Create policy**&gt;Windows 10、**Windows 11、Windows Serverの下Microsoft Intune 管理センターからルールをデプロイできます。**&gt;**Windows ファイアウォール規則**。 ルールを作成するときは、[**ポリシー アプリ ID**] 設定で *AppId タグ*を指定します。
    - PowerShell を使用してローカル ファイアウォール規則を作成する: [`New-NetFirewallRule`](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/new-netfirewallrule) コマンドレットを使用し、 `-PolicyAppId` パラメーターを指定します。 ファイアウォール規則の作成時に、一度に 1 つのタグを指定できます。 複数のユーザー ID がサポートされています。

### ローカル ポリシーのマージとアプリケーション ルール

*ルールのマージ ポリシー設定は、* さまざまなポリシー ソースのルールを組み合わせる方法を制御します。 管理者は、 *ドメイン*、 *プライベート*、 *およびパブリック プロファイル*に対してさまざまなマージ動作を構成できます。

ルールマージ ポリシー設定では、CSP または GPO から取得したルールに加えて、ローカル管理者が独自のファイアウォール規則を作成することを許可または禁止します。

| - | パス |
| --- | --- |
| **CSP** | ドメイン プロファイル: `./Vendor/MSFT/Firewall/MdmStore/DomainProfile/`[AllowLocalPolicyMerge](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstoredomainprofileallowlocalpolicymerge) プライベート プロファイル`./Vendor/MSFT/Firewall/MdmStore/PrivateProfile/`[AllowLocalPolicyMerge](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstoreprivateprofileallowlocalpolicymerge) パブリック プロファイル `./Vendor/MSFT/Firewall/MdmStore/PublicProfile/`[AllowLocalPolicyMerge](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp#mdmstorepublicprofileallowlocalipsecpolicymerge) |
| **GPO** | **コンピューターの構成**&gt;**Windows 設定&gt;** **セキュリティ設定&gt;** **セキュリティが強化された Windows Defender ファイアウォール** |

管理者は、セキュリティの高い環境で *LocalPolicyMerge を* 無効にして、エンドポイントをより厳密に制御できます。 この設定は、インストール時にローカル ファイアウォール ポリシーを自動的に生成する一部のアプリケーションとサービスに影響を与える可能性があります。

重要

ローカル ポリシーのマージが無効になっている場合は、受信接続を必要とするすべてのアプリにルールの一元的なデプロイが必要です。

通信に使用されるネットワーク ポートなど、このようなアプリの一覧を作成して管理することが重要です。 通常、アプリの Web サイトでは、特定のサービスに対して開く必要があるポートを確認できます。 より複雑なデプロイでは、ネットワーク パケット キャプチャ ツールを使用して徹底的な分析が必要になる場合があります。

一般に、最大限のセキュリティを維持するために、管理者は正当な目的を果たすと判断されたアプリとサービスのファイアウォール例外のみをデプロイする必要があります。

注

MDM またはグループ ポリシーを使用して規則のマージが無効になっている場合でも、ローカル グループ ポリシーファイアウォールの規則と設定が適用されます。 ローカル グループ ポリシーは、**secpol.msc** (ローカル セキュリティ ポリシー) または **gpedit.msc** (グループ ポリシー エディター) を使用して構成されます。これは、クライアント デバイスでローカルに実行する必要があります。 これらのツールにアクセスできるのは、ローカル管理者特権を持つユーザーのみです。 ローカル グループ ポリシーを使用して構成された設定は、グループ ポリシーを介して一元的に管理されるものと同じ場所に格納されます。

### ファイアウォール規則に関する推奨事項

ファイアウォール規則を設計するときの推奨事項の一覧を次に示します。

- 可能な限り、既定の Windows ファイアウォール設定を維持します。 この設定は、ほとんどのネットワーク シナリオで使用できるようにデバイスをセキュリティで保護するように設計されています。 1 つの重要な例は、受信接続の既定の *ブロック動作* です。
- 3 つのプロファイルすべてにルールを作成しますが、シナリオに合ったプロファイルでのみファイアウォール規則グループを有効にします。 たとえば、プライベート ネットワークでのみ使用される共有アプリケーションをインストールする場合は、3 つのプロファイルすべてにファイアウォール規則を作成することをお勧めしますが、プライベート プロファイルでルールを含むファイアウォール規則グループのみを有効にすることをお勧めします。
- ルールが適用されるプロファイルに応じて、ファイアウォール規則に対する制限を構成します。 自宅または小規模のビジネス ネットワーク内のデバイスのみがアクセスするように設計されたアプリケーションとサービスの場合は、リモート アドレス制限を変更して *ローカル サブネット* のみを指定することをお勧めします。 エンタープライズ環境で使用する場合、同じアプリケーションまたはサービスにこの制限はありません。 これを行うには、プライベート プロファイルとパブリック プロファイルに追加されるルールにリモート アドレス制限を追加し、ドメイン プロファイルに無制限のままにします。 このリモート アドレス制限は、グローバル インターネット接続を必要とするアプリケーションまたはサービスには適用されません。
- 受信規則を作成する際に推奨される一般的なセキュリティプラクティスは、可能な限り具体的にすることです。 ただし、ポートまたは IP アドレスを使用する新しいルールを作成する必要がある場合は、可能な場合は、個々のアドレスまたはポートではなく、連続する範囲またはサブネットを使用することを検討してください。 この方法では、内部で複数のフィルターを作成することを回避し、複雑さを軽減し、パフォーマンスの低下を回避するのに役立ちます。
- 受信または送信ルールを作成するときは、アプリ自体、使用されるポート範囲、作成日などの重要なメモに関する詳細を指定する必要があります。 ルールは、ユーザーと他の管理者の両方が簡単に確認できるように、十分に文書化されている必要があります。
- 最大限のセキュリティを維持するために、管理者は正当な目的を果たすと判断されたアプリとサービスのファイアウォール例外のみをデプロイする必要があります。

#### ルールの自動作成に関する既知の問題

ネットワークのファイアウォール ポリシーのセットを設計する場合は、ホストに展開されているネットワークアプリケーションの *許可規則* を構成することをお勧めします。 ユーザーが最初にアプリケーションを起動する前にルールを設定しておくと、シームレスなエクスペリエンスを確保するのに役立ちます。

これらの段階的なルールが存在しないということは、必ずしも最終的にアプリケーションがネットワーク上で通信できないことを意味するものではありません。 ただし、実行時のアプリケーション ルールの自動作成に関連する動作には、ユーザー操作と管理特権が必要です。

管理者以外のユーザーがデバイスを使用することが予想される場合は、ベスト プラクティスと次の手順に従う必要があります。

- 予期しないネットワークの問題を回避するために、アプリケーションの最初の起動前にこれらのルールを指定します。
- すべてのプロファイルで受信通知を無効にします。 これにより、ファイアウォール規則の自動作成が無効になります。

一部のアプリケーションがネットワーク内での通信をブロックされる理由を判断するには、次のインスタンスについてチェックします。

1. 十分な特権を持つユーザーは、アプリケーションがファイアウォール ポリシーを変更する必要があることを通知するクエリ通知を受け取ります。 プロンプトが完全に理解されていないと、ユーザーはプロンプトを取り消すか無視します。 ブロック ルールが作成されます。
2. 通知が無効になっているため、十分な特権を持つユーザーにメッセージが表示 **されません** 。 許可ルールは作成されません。トラフィックは既定のブロック 規則によってブロックされます。
3. ユーザーには十分な権限がなく、アプリケーションが適切なポリシー変更を行えるように求められます。 何をクリックしても、アプリケーションに対してブロック ルールが作成されます。
4. ユーザーには十分な特権がなく、通知が無効になっているため、メッセージが表示 **されません** 。 許可ルールは作成されません。トラフィックは既定のブロック 規則によってブロックされます。
5. ローカル ポリシーのマージ が無効になっていると、アプリケーションまたはネットワーク サービスでローカル ルールが作成されなくなります。

#### 送信規則に関する考慮事項

送信規則を構成するための一般的なガイドラインをいくつか次に示します。

- 送信規則を *ブロック* に変更することは、セキュリティの高い特定の環境で考慮できます。 ただし、既定ですべてのトラフィックを許可する方法で受信規則の構成を変更しないでください。
- organizationが使いやすさよりも厳しいセキュリティ制御を好む場合を除き、アプリのデプロイを簡略化するために、ほとんどのデプロイで既定で*送信を許可*することをお勧めします。
- 高セキュリティ環境では、すべてのアプリのインベントリをログに記録して管理する必要があります。 レコードには、使用するアプリにネットワーク接続が必要かどうかを含める必要があります。 管理者は、ネットワーク接続を必要とする各アプリに固有の新しいルールを作成し、GPO または CSP を使用してそれらのルールを一元的にプッシュする必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/windows-firewall/tools"} -->
## Windows ファイアウォール ツール

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/tools
- Service: windows-client / itpro-security
- Article date: 2025-04-07
- Summary: Windows ファイアウォールとファイアウォール規則を構成するために使用できるツールについて説明します。

Windows には、状態を表示し、Windows ファイアウォールを構成するためのさまざまなツールが用意されています。 すべてのツールは、同じ基になるサービスと対話しますが、これらのサービスに対してさまざまなレベルの制御を提供します。

- Windows セキュリティ
- コントロール パネル
- セキュリティが強化された Windows Defender ファイアウォール (WFAS)
- 構成サービス プロバイダー (CSP)
- コマンド ライン ツール

注

デバイス上の Windows ファイアウォールの構成を変更するには、管理者権限が必要です。

##### Windows セキュリティ

*Windows セキュリティ* アプリを使用して、Windows ファイアウォールの状態を表示し、高度なツールにアクセスして構成できます。 [ START] を選択し、「 `Windows Security`」と入力し、 Enter キーを押します。 Windows セキュリティが開いたら、[**ファイアウォール & ネットワーク保護**] タブを選択します。 または、次のショートカットを使用します。

[Image: Windows セキュリティ アプリを示すスクリーンショット。]

##### コントロール パネル

*Windows Defender ファイアウォール* コントロール パネル アプレットには、Windows ファイアウォールを構成するための基本的な機能が用意されています。 [ START] を選択し、「 `firewall.cpl`」と入力し、 Enter キーを押します。

[Image: Windows Defender ファイアウォールコントロール パネル アプレットを示すスクリーンショット。]

##### セキュリティが強化された Windows Defender ファイアウォール

*セキュリティが強化された Windows Defender ファイアウォール* (WFAS) は、高度な構成機能を提供する Microsoft 管理コンソール (MMC) スナップインです。 ローカルおよびグループ ポリシー (GPO) の実装で使用できます。

- 1 つのデバイスを構成する場合は、[スタート] を選択し、「`wf.msc`」と入力し、Enter キーを押します
- Active Directory ドメインに参加しているデバイスを構成する場合は、グループ ポリシー オブジェクト (GPO) を[作成または編集](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc754740%28v=ws.11%29)し、**コンピューターの構成**&gt;**ポリシー**&gt;**Windows 設定**&gt;**セキュリティ設定**&gt;**セキュリティが強化された Windows ファイアウォールのノードを**展開します。

[Image: セキュリティが強化された Windows Defender ファイアウォール MMC スナップインのスクリーンショット。]

##### 構成サービス プロバイダー (CSP)

[ファイアウォール CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/firewall-csp) には、Windows ファイアウォールの状態を構成してクエリを実行するためのインターフェイスが用意されています。これは、Microsoft Intuneなどのモバイル デバイス管理 (MDM) ソリューションで使用できます。

##### コマンド ライン ツール

`NetSecurity` PowerShell モジュールと`Network Command Shell (netsh.exe)`は、状態の照会と Windows ファイアウォールの構成に使用できるコマンド ライン ユーティリティです。

### グループ ポリシー処理に関する考慮事項

Windows ファイアウォール ポリシー設定はレジストリに格納されます。 既定では、グループ ポリシーはバックグラウンドで 90 分ごとに更新され、ランダムなオフセットは 0 ~ 30 分です。

Windows ファイアウォールはレジストリの変更を監視し、何かがレジストリに書き込まれた場合は、次のアクションを実行する *Windows フィルター プラットフォーム (WFP)* に通知します。

1. すべてのファイアウォール規則と設定を読み取ります
2. 新しいフィルターを適用します
3. 古いフィルターを削除します

注

アクションは、何かが書き込まれたり、レジストリの場所から削除されたりするたびにトリガーされます。実際に構成が変更されているかどうかに関係なく、GPO 設定が格納されます。 プロセス中、IPsec 接続は切断されます。

多くのポリシー実装では、変更されたときにのみ更新されるように指定されています。 ただし、ユーザーがポリシー設定を変更した場合に備えて、必要なポリシー設定を再適用するなど、変更されていないポリシーを更新したい場合があります。 レジストリ グループ ポリシー処理の動作を制御するには、**ポリシーコンピューターの構成**&gt;**管理用テンプレート**&gt;**System**&gt;**グループ ポリシー&gt;** **レジストリ ポリシー処理の構成**を使用します。 **グループ ポリシー オブジェクトが変更されていない場合でも、プロセス**は更新され、ポリシーが変更されていなくてもポリシーが再び適用されます。 このオプションは、既定では無効になっています。

**グループ ポリシー オブジェクトが変更されていない場合でも、[プロセス**] オプションを有効にすると、バックグラウンド更新**のたびに** WFP フィルターが再適用されます。 グループ ポリシーが 10 個ある場合、WFP フィルターは更新間隔中に 10 回再適用されます。 ポリシー処理中にエラーが発生した場合、適用された設定が不完全であり、次のような問題が発生する可能性があります。

- Windows ファイアウォールは、グループ ポリシーによって許可される受信または送信トラフィックをブロックします
- グループ ポリシー設定の代わりにローカル ファイアウォール設定が適用される
- IPsec 接続を確立できない

一時的な解決策は、ドメイン コントローラーへの接続が必要なコマンド `gpupdate.exe /force`を使用して、グループ ポリシー設定を更新することです。

この問題を回避するには、[ **レジストリ ポリシー処理の構成]** ポリシーを既定値の **[未構成]** のままにするか、既に構成されている場合は無効に構成 **します**。

重要

**グループ ポリシー オブジェクトが変更されていない場合でも、[プロセス]** の横にあるチェック ボックスをオフにする必要があります。 オフのままにすると、構成が変更された場合にのみ WFP フィルターが書き込まれます。

レジストリの削除と書き換えを強制する必要がある場合は、[定期的なバックグラウンド処理中に適用しない] の横にあるチェック ボックスをオンにして **、バックグラウンド処理**を無効にします。

### アクティブな攻撃の*シールド アップ* モード

アクティブな攻撃中の損傷を軽減するために使用できる重要な Windows ファイアウォール機能は、 *シールドアップ* モードです。 これは、ファイアウォール管理者がアクティブな攻撃に直面して一時的にセキュリティを強化するために使用できる簡単な方法を指す非公式の用語です。

[すべての受信接続をブロックする] をオンにすることで、シールドを実現できます。これには、Windows 設定アプリまたはコントロール パネルで見つかった**許可されたアプリ設定の一覧に含まれる接続が含まれます**。

[Image: 受信接続を示すWindows セキュリティ アプリのスクリーンショット。]

[Image: コントロール パネル ファイアウォール アプレットのスクリーンショット。]

既定では、例外ルールが作成されていない限り、Windows ファイアウォールはすべてブロックされます。 *シールドアップ* オプションは、例外をオーバーライドします。 たとえば、リモート デスクトップ機能を有効にすると、ファイアウォール規則が自動的に作成されます。 ただし、ホスト上の複数のポートとサービスを使用するアクティブな悪用がある場合は、個々のルールを無効にする代わりに、シールドアップ モードを使用してすべての受信接続をブロックし、リモート デスクトップのルールを含む以前の例外をオーバーライドできます。 リモート デスクトップルールはそのまま残りますが、シールドがアクティブである限り、リモート アクセスは機能しません。

緊急が終了したら、設定をオフにして、通常のネットワーク トラフィックを復元します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/windows-firewall/troubleshooting-uwp-firewall"} -->
## Windows ファイアウォールでの UWP アプリの接続に関する問題のトラブルシューティング

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/troubleshooting-uwp-firewall
- Service: windows-client / itpro-security
- Article date: 2025-04-07
- Summary: Windows ファイアウォールでの UWP アプリの接続に関する問題のトラブルシューティング

このドキュメントは、ネットワーク管理者、サポート エンジニア、開発者が UWP アプリのネットワーク接続の問題を調査するのに役立つものです。

このドキュメントでは、実用的な例を提供することで、ユニバーサル Windows プラットフォーム (UWP) アプリネットワーク接続の問題をデバッグする手順について説明します。

### 接続の問題の一般的な原因

UWP アプリのネットワーク接続の問題は、通常、次の原因で発生します。

1. ループバック トラフィックの受信が許可されていない UWP アプリケーション。 このアクセス許可は構成する必要があります。 既定では、UWP アプリケーションはループバック トラフィックを受信できません
2. UWP アプリに適切な機能トークンがありません
3. プライベート範囲が正しく構成されていません。 たとえば、GP/MDM ポリシーなどを使用してプライベート範囲が正しく設定されていません。

これらの原因をより徹底的に理解するために、いくつかの概念を確認する必要があります。

Windows でのネットワーク パケットのトラフィック (許可されるトラフィックと許可されていないトラフィック) は、Windows フィルタリング プラットフォーム (WFP) によって決定されます。 UWP アプリまたはプライベート範囲が正しく構成されていない場合、UWP アプリのネットワーク トラフィックが WFP によって処理される方法に影響します。

WFP によってパケットが処理される場合、そのパケットの特性は、許可されるか、ターゲット アドレスにドロップされるようにフィルターのすべての条件を明示的に一致させる必要があります。 接続の問題は、通常、パケットがフィルター条件のいずれにも一致せず、パケットが既定のブロック フィルターによって破棄される場合に発生します。 既定のブロック フィルターが存在すると、UWP アプリケーションのネットワーク分離が確保されます。 具体的には、到達しようとしているリソースに対して適切な機能がないパケットのネットワーク ドロップが保証されます。 このようなパケット ドロップにより、各リソースの種類に対するアプリケーションのきめ細かいアクセスが保証され、アプリケーションがその環境から逃れるのを防ぐことができます。

フィルターアービト アルゴリズムとネットワーク分離の詳細については、「 [フィルターの判定](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-arbitration) と [分離](https://learn.microsoft.com/ja-jp/windows/win32/secauthz/appcontainer-isolation)」を参照してください。

次のセクションでは、ループバックとループバック以外の UWP アプリネットワーク接続の問題のデバッグケースの例について説明します。

注

Windows フィルター プラットフォームでのデバッグと診断の機能強化が行われると、このドキュメントのトレースの例は、以前のリリースの Windows で収集されたトレースと完全には一致しない場合があります。

### UWP アプリ ループバック シナリオのデバッグ

1 つが UWP アプリである同じホスト上の 2 つのプロセス間で TCP/IP 接続を確立する必要がある場合は、ループバックを有効にする必要があります。

クライアント送信接続のループバックを有効にするには、コマンド プロンプトで次のコマンドを実行します。

```cmd
CheckNetIsolation.exe LoopbackExempt -a -n=<AppContainer or Package Family>
```

サーバー受信接続のループバックを有効にするには、コマンド プロンプトで次のコマンドを実行します。

```cmd
CheckNetIsolation.exe LoopbackExempt -is -n=<AppContainer or Package Family>
```

送信者と受信側の両方の appx マニフェストを確認することで、ループバックが有効になっていることを確認できます。

ループバック シナリオの詳細については、「 [localhost (ループバック)との通信](https://learn.microsoft.com/ja-jp/windows/iot-core/develop-your-app/loopback)」を参照してください。

注

UWA アプリケーションの開発途中でループバックをテストする場合は、ネットワーク機能が何らかの理由で変更された場合は、UWA アプリをアンインストールして再インストールしてください。

また、「[ループバックを有効にし、ネットワーク分離 (Windows ランタイム アプリ) をトラブルシューティングする方法](https://learn.microsoft.com/ja-jp/previous-versions/windows/apps/hh780593%28v=win.10%29)」も参照してください。

### ライブ ドロップのデバッグ

問題が最近発生したが、問題を再現できない場合は、適切なトレース コマンドの [過去のドロップのデバッグ] に移動します。

問題を一貫して再現できる場合は、管理者コマンド プロンプトで次のコマンドを実行して、新しいトレースを収集できます。

```console
Netsh wfp capture start keywords=19
<Run UWP app>
Netsh wfp capture stop
```

これらのコマンドは、wfpdiag.cab を生成します。 .cab 内には、そのリプロ中に存在していた許可または削除 netEvents とフィルターが含まれる wfpdiag.xml が存在します。 "keywords=19" がない場合、トレースはドロップ netEvents のみを収集します。

wfpdiag.xml 内で、netEvent 型としてFWPM\_NET\_EVENT\_TYPE\_CLASSIFY\_DROPを持つ netEvent を検索します。 関連するドロップ イベントを見つけるには、宛先 IP アドレス、パッケージ SID、またはアプリケーション ID 名が一致するドロップ イベントを検索します。 アプリケーション ID 名の文字はピリオドで区切られます。

```XML
(ex)

<asString>
\\.d.e.v.i.c.e.\\.h.a.r.d.d.i.s.k.v.o.l.u.m.e.1.\\.w.i.n.d.o.w.s.\\.s.y.s.t.e.m.3.2.\\.s.v.c.h.o.s.t...e.x.e...

</asString>
```

netEvent には、その機能に関する情報、パケットを削除したフィルターなど、削除されたパケットに関する詳細情報が含まれます。

### ケース 1: UWP アプリがすべての機能を使用してインターネット ターゲット アドレスに接続する

この例では、UWP アプリは bing.com [2620:1ec:c11::200] に正常に接続します。

UWP アプリからのパケットには、到達しようとしているリソースの適切なネットワーク機能トークンが必要です。

このシナリオでは、アプリはインターネット機能トークンを持っていたため、インターネット ターゲットにパケットを正常に送信できます。

次のコードは、ターゲット IP に接続するアプリの allow netEvent を示しています。 netEvent には、ローカル アドレス、リモート アドレス、機能など、パケットに関する情報が含まれています。

#### 許可 netEvent の分類, `Wfpdiag-Case-1.xml`

```xml
<netEvent>
    <header>
    <timeStamp>2020-05-21T17:25:59.070Z</timeStamp>
    <flags numItems="9">
        <item>FWPM_NET_EVENT_FLAG_IP_PROTOCOL_SET</item>
        <item>FWPM_NET_EVENT_FLAG_LOCAL_ADDR_SET</item>
        <item>FWPM_NET_EVENT_FLAG_REMOTE_ADDR_SET</item>
        <item>FWPM_NET_EVENT_FLAG_LOCAL_PORT_SET</item>
        <item>FWPM_NET_EVENT_FLAG_REMOTE_PORT_SET</item>
        <item>FWPM_NET_EVENT_FLAG_APP_ID_SET</item>
        <item>FWPM_NET_EVENT_FLAG_USER_ID_SET</item>
        <item>FWPM_NET_EVENT_FLAG_IP_VERSION_SET</item>
        <item>FWPM_NET_EVENT_FLAG_PACKAGE_ID_SET</item>
    </flags>
    <ipVersion>FWP_IP_VERSION_V6</ipVersion>
    <ipProtocol>6</ipProtocol>
    <localAddrV6.byteArray16>2001:4898:30:3:256c:e5ba:12f3:beb1</localAddrV6.byteArray16>
    <remoteAddrV6.byteArray16>2620:1ec:c11::200</remoteAddrV6.byteArray16>
<localPort>52127</localPort>
<remotePort>443</remotePort>
<scopeId>0</scopeId>
<appId>
    <data>5c006400650076006900630065005c0068006100720064006400690073006b0076006f006c0075006d00650031005c00700072006f006700720061006d002000660069006c00650073005c00770069006e0064006f007700730061007000700073005c00610066003600390032006200660066002d0036003700370039002d0034003200340066002d0038003700300065002d006600360065003500390063003500300032003300340039005f0031002e0031002e00310030002e0030005f007800360034005f005f00350063003000330037006a0061007200350038003300390072005c0075007700700073006f0063006b006500740063006c00690065006e0074002e006500780065000000</data>
    <asString>\\.d.e.v.i.c.e.\\.h.a.r.d.d.i.s.k.v.o.l.u.m.e.1.\\.p.r.o.g.r.a.m.
       .f.i.l.e.s.\\.w.i.n.d.o.w.s.a.p.p.s.\\.a.f.6.9.2.b.f.f.-.6.7.7.9.-.4.2.4.f.-.8.7.0.e.-.f.6.e.5.9.c.5.0.2.3.4.9._.1...1...1.0...0._.x.6.4._._.5.c.0.3.7.j.a.r.5.8.3.9.r.\\.u.w.p.s.o.c.k.e.t.c.l.i.e.n.t...e.x.e...</asString>
</appId>
<userId>S-1-5-21-2993214446-1947230185-131795049-1000</userId>
<addressFamily>FWP_AF_INET6</addressFamily>
<packageSid>S-1-15-2-4163697451-3176919390-1155390458-2883473650-3020241727-522149888-4067122936</packageSid>
<enterpriseId/>
<policyFlags>0</policyFlags>
<effectiveName/>
</header>
<type>FWPM_NET_EVENT_TYPE_CLASSIFY_ALLOW</type>
<classifyAllow>
    <filterId>125918</filterId>
    <layerId>50</layerId>
    <reauthReason>0</reauthReason>
    <originalProfile>1</originalProfile>
    <currentProfile>1</currentProfile>
</classifyAllow>
<internalFields>
<internalFlags/>
<remoteAddrBitmap>0000000000000000</remoteAddrBitmap>
<capabilities numItems="3">
    <item>FWP_CAPABILITIES_FLAG_INTERNET_CLIENT</item>
    <item>FWP_CAPABILITIES_FLAG_INTERNET_CLIENT_SERVER</item>
    <item>FWP_CAPABILITIES_FLAG_PRIVATE_NETWORK</item>
</capabilities>
<fqbnVersion>0</fqbnVersion>
<fqbnName/>
<terminatingFiltersInfo numItems="2">
    <item>
        <filterId>125918</filterId>
        <subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WSH</subLayer>
        <actionType>FWP_ACTION_PERMIT</actionType>
    </item>
    <item>
        <filterId>121167</filterId>
        <subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WF</subLayer>
        <actionType>FWP_ACTION_PERMIT</actionType>
    </item>
</terminatingFiltersInfo>
</internalFields>
</netEvent>
```

**netEvent** の **terminatingFiltersInfo** に従って、パケットをターゲット アドレスに送信することを許可したフィルターを次に示します。 このパケットは、InternetClient の既定の規則から Filter #125918 によって許可されました。

#### InternetClient の既定の規則フィルター #125918、 `Wfpdiag-Case-1.xml`

```xml
<item>
    <filterKey>{3389708e-f7ae-4ebc-a61a-f659065ab24e}</filterKey>
    <displayData>
    <name>InternetClient Default Rule</name>
    <description>InternetClient Default Rule</description>
    </displayData>
    <flags/>
    <providerKey>FWPM_PROVIDER_MPSSVC_WSH</providerKey>
    <providerData>
    <data>ad2b000000000000</data>
    <asString>.+......</asString>
    </providerData>
    <layerKey>FWPM_LAYER_ALE_AUTH_CONNECT_V6</layerKey>
    <subLayerKey>FWPM_SUBLAYER_MPSSVC_WSH</subLayerKey
    <weight>
    <type>FWP_EMPTY</type>
    </weight>
    <filterCondition numItems="5">
    <item>
    <fieldKey>FWPM_CONDITION_ALE_PACKAGE_ID</fieldKey>
    <matchType>FWP_MATCH_NOT_EQUAL</matchType>
    <conditionValue>
    <type>FWP_SID</type>
    <sid>S-1-0-0</sid>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_IP_REMOTE_ADDRESS</fieldKey>
     <matchType>FWP_MATCH_RANGE</matchType>
      <conditionValue>
      <type>FWP_RANGE_TYPE</type>
      <rangeValue>
     <valueLow>
    <type>FWP_BYTE_ARRAY16_TYPE</type>
    <byteArray16>::</byteArray16>
    </valueLow>
    <valueHigh>
    <type>FWP_BYTE_ARRAY16_TYPE</type>
    <byteArray16>ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff</byteArray16>
    </valueHigh>
    </rangeValue>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_ORIGINAL_PROFILE_ID<fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_UINT32</type>
    <uint32>1</uint32>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_CURRENT_PROFILE_ID<fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_UINT32</type>
    <uint32>1</uint32>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_ALE_USER_ID</fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_SECURITY_DESCRIPTOR_TYPE</type>
    <sd>O:LSD:(A;;CC;;;S-1-15-3-1)(A;;CC;;;WD)(A;;CC;;;AN)</sd>
    </conditionValue>
    </item>
    </filterCondition>
    <action>
    <type>FWP_ACTION_PERMIT</type>
    <filterType/>
    </action>
    <rawContext>0</rawContext>
    <reserved/>
    <filterId>125918</filterId>
    <effectiveWeight>
    <type>FWP_UINT64</type>
    <uint64>103079219136</uint64>
    </effectiveWeight>
</item>
```

#### フィルター #125918 の機能条件、 `Wfpdiag-Case-1.xml`

```xml
<item>
    <fieldKey>FWPM_CONDITION_ALE_USER_ID</fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_SECURITY_DESCRIPTOR_TYPE</type>
    <sd>O:LSD:(A;;CC;;;S-1-15-3-1)(A;;CC;;;WD)(A;;CC;;;AN)</sd>
    </conditionValue>
</item>
```

この条件により、このフィルターのチェック機能が有効になります。

この条件の重要な部分は **、S-1-15-3-1** です。これは、 **INTERNET\_CLIENT** 特権の機能 SID です。

netEvent 機能セクションから、 **netEvent** の機能、Wfpdiag-Case-1.xml。

```xml
<capabilities numItems="3">
    <item>FWP_CAPABILITIES_FLAG_INTERNET_CLIENT</item>
    <item>FWP_CAPABILITIES_FLAG_INTERNET_CLIENT_SERVER</item>
    <item>FWP_CAPABILITIES_FLAG_PRIVATE_NETWORK</item>
</capabilities>
```

これらの機能は、フィルターの機能 SID と一致するインターネット クライアント トークン (**FWP\_CAPABILITIES\_FLAG\_INTERNET\_CLIENT**) を持つアプリからのパケットを示します。 他のすべての条件もフィルターに対して満たされるため、パケットは許可されます。 注意すべき点は、パケットが bing.com に到達するために必要な唯一の機能トークンは、この例ではすべての機能を持つパケットを示しているにもかかわらず、インターネット クライアント トークンだったということです。

### ケース 2: UWP アプリがインターネット ターゲット アドレスに到達できない、機能がない

この例では、UWP アプリは bing.com [2620:1ec:c11::200] に接続できません。

次の例は、トレースでキャプチャされた drop netEvent の例です。

#### Drop netEvent を分類する `Wfpdiag-Case-2.xml`

```xml
<netEvent>
<header>
<timeStamp>2020-03-30T23:53:09.720Z</timeStamp>
<flags numItems="9">
    <item>FWPM_NET_EVENT_FLAG_IP_PROTOCOL_SET</item>
    <item>FWPM_NET_EVENT_FLAG_LOCAL_ADDR_SET</item>
    <item>FWPM_NET_EVENT_FLAG_REMOTE_ADDR_SET</item>
    <item>FWPM_NET_EVENT_FLAG_LOCAL_PORT_SET</item>
    <item>FWPM_NET_EVENT_FLAG_REMOTE_PORT_SET</item>
    <item>FWPM_NET_EVENT_FLAG_APP_ID_SET</item>
    <item>FWPM_NET_EVENT_FLAG_USER_ID_SET</item>
    <item>FWPM_NET_EVENT_FLAG_IP_VERSION_SET</item>
    <item>FWPM_NET_EVENT_FLAG_PACKAGE_ID_SET</item>
</flags>
<ipVersion>FWP_IP_VERSION_V6</ipVersion>
<ipProtocol>6</ipProtocol>
<localAddrV6.byteArray16>2001:4898:1a:1045:8469:3351:e6e2:543</localAddrV6.byteArray16>
<remoteAddrV6.byteArray16>2620:1ec:c11::200</remoteAddrV6.byteArray16>
<localPort>63187</localPort>
<remotePort>443</remotePort>
<scopeId>0</scopeId>
<appId>
<data>5c006400650076006900630065005c0068006100720064006400690073006b0076006f006c0075006d00650031005c00700072006f006700720061006d002000660069006c00650073005c00770069006e0064006f007700730061007000700073005c00610066003600390032006200660066002d0036003700370039002d0034003200340066002d0038003700300065002d006600360065003500390063003500300032003300340039005f0031002e0031002e0034002e0030005f007800360034005f005f00350063003000330037006a0061007200350038003300390072005c0075007700700073006f0063006b006500740063006c00690065006e0074002e006500780065000000</data>
<asString>\\.d.e.v.i.c.e.\\.h.a.r.d.d.i.s.k.v.o.l.u.m.e.1.\\.p.r.o.g.r.a.m.
.f.i.l.e.s.\\.w.i.n.d.o.w.s.a.p.p.s.\\.a.f.6.9.2.b.f.f.-.6.7.7.9.-.4.2.4.f.-.8.7.0.e.-.f.6.e.5.9.c.5.0.2.3.4.9._.1...1...4...0._.x.6.4._._.5.c.0.3.7.j.a.r.5.8.3.9.r.\\.u.w.p.s.o.c.k.e.t.c.l.i.e.n.t...e.x.e...</asString>
</appId>
<userId>S-1-5-21-2788718703-1626973220-3690764900-1000</userId>
<addressFamily>FWP_AF_INET6</addressFamily>
<packageSid>S-1-15-2-4163697451-3176919390-1155390458-2883473650-3020241727-522149888-4067122936</packageSid>
<enterpriseId/>
<policyFlags>0</policyFlags>
<effectiveName/>
</header>
<type>FWPM_NET_EVENT_TYPE_CLASSIFY_DROP</type>
<classifyDrop>
<filterId>68893</filterId>
<layerId>50</layerId>
<reauthReason>0</reauthReason>
<originalProfile>1</originalProfile>
<currentProfile>1</currentProfile>
<msFwpDirection>MS_FWP_DIRECTION_OUT</msFwpDirection>
<isLoopback>false</isLoopback>
<vSwitchId/>
<vSwitchSourcePort>0</vSwitchSourcePort>
<vSwitchDestinationPort>0</vSwitchDestinationPort>
</classifyDrop>
<internalFields>
<internalFlags/>
<remoteAddrBitmap>0000000000000000</remoteAddrBitmap>
<capabilities/>
<fqbnVersion>0</fqbnVersion>
<fqbnName/>
<terminatingFiltersInfo numItems="2">
<item>
<filterId>68893</filterId>
<subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WSH</subLayer>
<actionType>FWP_ACTION_BLOCK</actionType>
</item>
<item>
<filterId>68879</filterId>
<subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WF</subLayer>
<actionType>FWP_ACTION_PERMIT</actionType>
</item>
</terminatingFiltersInfo>
</internalFields>
</netEvent>
```

**netEvent** で最初にチェックする必要があるのは、機能フィールドです。 この例では、機能フィールドが空で、UWP アプリがネットワークへの接続を許可する機能トークンで構成されていなかったことを示します。

#### netEvent の内部フィールド、 `Wfpdiag-Case-2.xml`

```xml
<internalFields>
<internalFlags/>
<remoteAddrBitmap>0000000000000000</remoteAddrBitmap>
<capabilities/>
<fqbnVersion>0</fqbnVersion>
<fqbnName/>
<terminatingFiltersInfo numItems="2">
<item>
<filterId>68893</filterId>
<subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WSH</subLayer>
<actionType>FWP_ACTION_BLOCK</actionType>
</item>
<item>
<filterId>68879</filterId>
<subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WF</subLayer>
<actionType>FWP_ACTION_PERMIT</actionType>
</item>
</terminatingFiltersInfo>
</internalFields>
```

**netEvent** には、このパケットを明示的に削除したフィルターに関する情報も表示されます (**FilterId** など)。

#### netEvent からのドロップを分類する, `Wfpdiag-Case-2.xml`

```xml
<classifyDrop>
<filterId>68893</filterId>
<layerId>50</layerId>
<reauthReason>0</reauthReason>
<originalProfile>1</originalProfile>
<currentProfile>1</currentProfile>
<msFwpDirection>MS_FWP_DIRECTION_OUT</msFwpDirection>
<isLoopback>false</isLoopback>
<vSwitchId/>
<vSwitchSourcePort>0</vSwitchSourcePort>
<vSwitchDestinationPort>0</vSwitchDestinationPort>
</classifyDrop>
```

Wfpdiag-Case2.xml でフィルター #68893 を検索すると、パケットが [送信の既定の規則のブロック] フィルターによって破棄されたことがわかります。

#### 送信の既定の規則フィルターをブロックする #68893, `Wfpdiag-Case-2.xml`

```xml
<item>
    <filterKey>{6d51582f-bcf8-42c4-afc9-e2ce7155c11b}</filterKey>
/t<displayData>
    <name>**Block Outbound Default Rule**</name>
    <description>Block Outbound Default Rule</description>
    </displayData>
    <flags/>
    <providerKey>{4b153735-1049-4480-aab4-d1b9bdc03710}</providerKey>
    <providerData>
    <data>b001000000000000</data>
    <asString>........</asString>
    </providerData>
    <layerKey>FWPM_LAYER_ALE_AUTH_CONNECT_V6</layerKey>
    <subLayerKey>{b3cdd441-af90-41ba-a745-7c6008ff2300}</subLayerKey>
    <weight>
    <type>FWP_EMPTY</type>
    </weight>
    <filterCondition numItems="1">
    <item>
    <fieldKey>FWPM_CONDITION_ALE_PACKAGE_ID</fieldKey>
    <matchType>FWP_MATCH_NOT_EQUAL</matchType>
    <conditionValue>
    <type>FWP_SID</type>
    <sid>S-1-0-0</sid>
    </conditionValue>
    </item>
    </filterCondition>
    <action>
    <type>FWP_ACTION_BLOCK</type>
    <filterType/>
    </action>
    <rawContext>0</rawContext>
    <reserved/>
    <filterId>68893</filterId>
    <effectiveWeight>
    <type>FWP_UINT64</type>
    <uint64>68719476736</uint64>
    </effectiveWeight>
</item>
```

パケットが他のフィルターの条件のいずれにも一致せず、同じサブレイヤー内の他のフィルターで許可されていない場合、パケットは既定のブロック フィルターに到達します。

パケットに正しい機能トークン **FWP\_CAPABILITIES\_FLAG\_INTERNET\_CLIENT**がある場合は、既定以外のブロック フィルターの条件と一致し、bing.com に到達することが許可されている可能性があります。 正しい機能トークンがないと、パケットは既定のブロック送信フィルターによって明示的に削除されます。

### ケース 3: インターネット クライアント機能がないと、UWP アプリがインターネット ターゲット アドレスに到達できない

この例では、アプリは bing.com [2620:1ec:c11::200] に接続できません。

このシナリオのアプリには、プライベート ネットワーク機能 (クライアントとサーバー) のみが含まれます。 アプリはインターネット リソース (bing.com) に接続しようとしていますが、プライベート ネットワーク トークンのみを持っています。 したがって、パケットは破棄されます。

#### Drop netEvent を分類する `Wfpdiag-Case-3.xml`

```xml
<netEvent>
<header>
<timeStamp>2020-03-31T16:57:18.570Z</timeStamp>
<flags numItems="9">
<item>FWPM_NET_EVENT_FLAG_IP_PROTOCOL_SET</item>
<item>FWPM_NET_EVENT_FLAG_LOCAL_ADDR_SET</item>
<item>FWPM_NET_EVENT_FLAG_REMOTE_ADDR_SET</item>
<item>FWPM_NET_EVENT_FLAG_LOCAL_PORT_SET</item>
<item>FWPM_NET_EVENT_FLAG_REMOTE_PORT_SET</item>
<item>FWPM_NET_EVENT_FLAG_APP_ID_SET</item>
<item>FWPM_NET_EVENT_FLAG_USER_ID_SET</item>
<item>FWPM_NET_EVENT_FLAG_IP_VERSION_SET</item>
<item>FWPM_NET_EVENT_FLAG_PACKAGE_ID_SET</item>
</flags>
<ipVersion>FWP_IP_VERSION_V6</ipVersion>
<ipProtocol>6</ipProtocol>
<localAddrV6.byteArray16>2001:4898:1a:1045:9c65:7805:dd4a:cc4b</localAddrV6.byteArray16>
<remoteAddrV6.byteArray16>2620:1ec:c11::200</remoteAddrV6.byteArray16>
<localPort>64086</localPort>
<remotePort>443</remotePort>
<scopeId>0</scopeId>
<appId>
<data>5c006400650076006900630065005c0068006100720064006400690073006b0076006f006c0075006d00650031005c00700072006f006700720061006d002000660069006c00650073005c00770069006e0064006f007700730061007000700073005c00610066003600390032006200660066002d0036003700370039002d0034003200340066002d0038003700300065002d006600360065003500390063003500300032003300340039005f0031002e0031002e0035002e0030005f007800360034005f005f00350063003000330037006a0061007200350038003300390072005c0075007700700073006f0063006b006500740063006c00690065006e0074002e006500780065000000</data>
<asString>\\.d.e.v.i.c.e.\\.h.a.r.d.d.i.s.k.v.o.l.u.m.e.1.\\.p.r.o.g.r.a.m.
.f.i.l.e.s.\\.w.i.n.d.o.w.s.a.p.p.s.\\.a.f.6.9.2.b.f.f.-.6.7.7.9.-.4.2.4.f.-.8.7.0.e.-.f.6.e.5.9.c.5.0.2.3.4.9._.1...1...5...0._.x.6.4._._.5.c.0.3.7.j.a.r.5.8.3.9.r.\\.u.w.p.s.o.c.k.e.t.c.l.i.e.n.t...e.x.e...</asString>
</appId>
<userId>S-1-5-21-2788718703-1626973220-3690764900-1000</userId>
<addressFamily>FWP_AF_INET6</addressFamily>
<packageSid>S-1-15-2-4163697451-3176919390-1155390458-2883473650-3020241727-522149888-4067122936</packageSid>
<enterpriseId/>
<policyFlags>0</policyFlags>
<effectiveName/>
</header>
<type>FWPM_NET_EVENT_TYPE_CLASSIFY_DROP</type>
<classifyDrop>
<filterId>68893</filterId>
<layerId>50</layerId>
<reauthReason>0</reauthReason>
<originalProfile>1</originalProfile>
<currentProfile>1</currentProfile>
<msFwpDirection>MS_FWP_DIRECTION_OUT</msFwpDirection>
<isLoopback>false</isLoopback>
<vSwitchId/>
<vSwitchSourcePort>0</vSwitchSourcePort>
<vSwitchDestinationPort>0</vSwitchDestinationPort>
</classifyDrop>
<internalFields>
<internalFlags/>
<remoteAddrBitmap>0000000000000000</remoteAddrBitmap>
**<capabilities numItems="1">**
**<item>FWP_CAPABILITIES_FLAG_PRIVATE_NETWORK</item>**
**</capabilities>**
<fqbnVersion>0</fqbnVersion>
<fqbnName/>
<terminatingFiltersInfo numItems="2">
<item>
<filterId>68893</filterId>
<subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WSH</subLayer>
<actionType>FWP_ACTION_BLOCK</actionType>
</item>
<item>
<filterId>68879</filterId>
<subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WF</subLayer>
<actionType>FWP_ACTION_PERMIT</actionType>
</item>
</terminatingFiltersInfo>
</internalFields>
</netEvent>
```

### ケース 4: プライベート ネットワーク機能がないと、UWP アプリがイントラネット ターゲット アドレスに到達できない

この例では、UWP アプリにはプライベート ネットワーク機能がないため、イントラネット ターゲット アドレス 10.50.50.50 に到達できません。

#### Drop netEvent を分類する `Wfpdiag-Case-4.xml`

```xml
<netEvent>
<header>
    <timeStamp>2020-05-22T21:29:28.601Z</timeStamp>
    <flags numItems="9">
    <item>FWPM_NET_EVENT_FLAG_IP_PROTOCOL_SET</item>
    <item>FWPM_NET_EVENT_FLAG_LOCAL_ADDR_SET</item>
    <item>FWPM_NET_EVENT_FLAG_REMOTE_ADDR_SET</item>
    <item>FWPM_NET_EVENT_FLAG_LOCAL_PORT_SET</item>
    <item>FWPM_NET_EVENT_FLAG_REMOTE_PORT_SET</item>
    <item>FWPM_NET_EVENT_FLAG_APP_ID_SET</item>
    <item>FWPM_NET_EVENT_FLAG_USER_ID_SET</item>
    <item>FWPM_NET_EVENT_FLAG_IP_VERSION_SET</item>
    <item>FWPM_NET_EVENT_FLAG_PACKAGE_ID_SET</item>
    </flags>
    <ipVersion>FWP_IP_VERSION_V4</ipVersion>
    <ipProtocol>6</ipProtocol>
    <localAddrV4>10.216.117.17</localAddrV4>
    <remoteAddrV4>10.50.50.50</remoteAddrV4>
    <localPort>52998</localPort>
    <remotePort>53</remotePort>
    <scopeId>0</scopeId>
    <appId>
    <data>5c006400650076006900630065005c0068006100720064006400690073006b0076006f006c0075006d00650031005c00700072006f006700720061006d002000660069006c00650073005c00770069006e0064006f007700730061007000700073005c00610066003600390032006200660066002d0036003700370039002d0034003200340066002d0038003700300065002d006600360065003500390063003500300032003300340039005f0031002e0031002e00310031002e0030005f007800360034005f005f00350063003000330037006a0061007200350038003300390072005c0075007700700073006f0063006b006500740063006c00690065006e0074002e006500780065000000</data>
    <asString>\\.d.e.v.i.c.e.\\.h.a.r.d.d.i.s.k.v.o.l.u.m.e.1.\\.p.r.o.g.r.a.m.
    .f.i.l.e.s.\\.w.i.n.d.o.w.s.a.p.p.s.\\.a.f.6.9.2.b.f.f.-.6.7.7.9.-.4.2.4.f.-.8.7.0.e.-.f.6.e.5.9.c.5.0.2.3.4.9._.1...1...1.1...0._.x.6.4._._.5.c.0.3.7.j.a.r.5.8.3.9.r.\\.u.w.p.s.o.c.k.e.t.c.l.i.e.n.t...e.x.e...</asString>
    </appId>
    <userId>S-1-5-21-2993214446-1947230185-131795049-1000</userId>
    <addressFamily>FWP_AF_INET</addressFamily>
    <packageSid>S-1-15-2-4163697451-3176919390-1155390458-2883473650-3020241727-522149888-4067122936</packageSid>
    <enterpriseId/>
    <policyFlags>0</policyFlags>
    <effectiveName/>
</header>
    <type>FWPM_NET_EVENT_TYPE_CLASSIFY_DROP</type>
    <classifyDrop>
    <filterId>121180</filterId>
    <layerId>48</layerId>
    <reauthReason>0</reauthReason>
    <originalProfile>1</originalProfile>
    <currentProfile>1</currentProfile>
    <msFwpDirection>MS_FWP_DIRECTION_OUT</msFwpDirection>
    <isLoopback>false</isLoopback>
    <vSwitchId/>
    <vSwitchSourcePort>0</vSwitchSourcePort>
    <vSwitchDestinationPort>0</vSwitchDestinationPort>
</classifyDrop>
<internalFields>
    <internalFlags/>
    <remoteAddrBitmap>0000000000000000</remoteAddrBitmap>
    <capabilities numItems="2">
    <item>FWP_CAPABILITIES_FLAG_INTERNET_CLIENT</item>
    <item>FWP_CAPABILITIES_FLAG_INTERNET_CLIENT_SERVER</item>
    </capabilities>
    <fqbnVersion>0</fqbnVersion>
    <fqbnName/>
    <terminatingFiltersInfo numItems="2">
    <item>
    <filterId>121180</filterId>
    <subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WSH</subLayer>
    <actionType>FWP_ACTION_BLOCK</actionType>
    </item>
    <item>
    <filterId>121165</filterId>
    <subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WF</subLayer>
    <actionType>FWP_ACTION_PERMIT</actionType>
    </item>
    </terminatingFiltersInfo>
</internalFields>
</netEvent>
```

### ケース 5: プライベート ネットワーク機能を使用して UWP アプリが "イントラネット" ターゲット アドレスに到達できない

この例では、プライベート ネットワーク機能トークンがある場合でも、UWP アプリはイントラネット ターゲット アドレス 10.1.1.1 に到達できません。

#### Drop netEvent を分類する `Wfpdiag-Case-5.xml`

```xml
<netEvent>
    <header>
    <timeStamp>2020-05-22T20:54:53.499Z</timeStamp>
    <flags numItems="9">
    <item>FWPM_NET_EVENT_FLAG_IP_PROTOCOL_SET</item>
    <item>FWPM_NET_EVENT_FLAG_LOCAL_ADDR_SET</item>
    <item>FWPM_NET_EVENT_FLAG_REMOTE_ADDR_SET</item>
    <item>FWPM_NET_EVENT_FLAG_LOCAL_PORT_SET</item>
    <item>FWPM_NET_EVENT_FLAG_REMOTE_PORT_SET</item>
    <item>FWPM_NET_EVENT_FLAG_APP_ID_SET</item>
    <item>FWPM_NET_EVENT_FLAG_USER_ID_SET</item>
    <item>FWPM_NET_EVENT_FLAG_IP_VERSION_SET</item>
    <item>FWPM_NET_EVENT_FLAG_PACKAGE_ID_SET</item>
    </flags>
    <ipVersion>FWP_IP_VERSION_V4</ipVersion>
    <ipProtocol>6</ipProtocol>
    <localAddrV4>10.216.117.17</localAddrV4>
    <remoteAddrV4>10.1.1.1</remoteAddrV4>
    <localPort>52956</localPort>
    <remotePort>53</remotePort>
    <scopeId>0</scopeId>
    <appId>
    <data>5c006400650076006900630065005c0068006100720064006400690073006b0076006f006c0075006d00650031005c00700072006f006700720061006d002000660069006c00650073005c00770069006e0064006f007700730061007000700073005c00610066003600390032006200660066002d0036003700370039002d0034003200340066002d0038003700300065002d006600360065003500390063003500300032003300340039005f0031002e0031002e00310033002e0030005f007800360034005f005f00350063003000330037006a0061007200350038003300390072005c0075007700700073006f0063006b006500740063006c00690065006e0074002e006500780065000000</data>
    <asString>\\.d.e.v.i.c.e.\\.h.a.r.d.d.i.s.k.v.o.l.u.m.e.1.\\.p.r.o.g.r.a.m.
    .f.i.l.e.s.\\.w.i.n.d.o.w.s.a.p.p.s.\\.a.f.6.9.2.b.f.f.-.6.7.7.9.-.4.2.4.f.-.8.7.0.e.-.f.6.e.5.9.c.5.0.2.3.4.9._.1...1...1.3...0._.x.6.4._._.5.c.0.3.7.j.a.r.5.8.3.9.r.\\.u.w.p.s.o.c.k.e.t.c.l.i.e.n.t...e.x.e...</asString>
    </appId>
    <userId>S-1-5-21-2993214446-1947230185-131795049-1000</userId>
    <addressFamily>FWP_AF_INET</addressFamily>
    <packageSid>S-1-15-2-4163697451-3176919390-1155390458-2883473650-3020241727-522149888-4067122936</packageSid>
    <enterpriseId/>
    <policyFlags>0</policyFlags>
    <effectiveName/>
</header>
    <type>FWPM_NET_EVENT_TYPE_CLASSIFY_DROP</type>
    <classifyDrop>
    <filterId>121180</filterId>
    <layerId>48</layerId>
    <reauthReason>0</reauthReason>
    <originalProfile>1</originalProfile>
    <currentProfile>1</currentProfile>
    <msFwpDirection>MS_FWP_DIRECTION_OUT</msFwpDirection>
    <isLoopback>false</isLoopback>
    <vSwitchId/>
    <vSwitchSourcePort>0</vSwitchSourcePort>
    <vSwitchDestinationPort>0</vSwitchDestinationPort>
    </classifyDrop>
    <internalFields>
    <internalFlags/>
    <remoteAddrBitmap>0000000000000000</remoteAddrBitmap>
    <capabilities numItems="1">
    <item>FWP_CAPABILITIES_FLAG_PRIVATE_NETWORK</item>
    </capabilities>
    <fqbnVersion>0</fqbnVersion>
    <fqbnName/>
    <terminatingFiltersInfo numItems="2">
    <item>
    <filterId>121180</filterId>
    <subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WSH</subLayer>
    <actionType>FWP_ACTION_BLOCK</actionType>
    </item>
    <item>
    <filterId>121165</filterId>
    <subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WF</subLayer>
    <actionType>FWP_ACTION_PERMIT</actionType>
    </item>
    </terminatingFiltersInfo>
    </internalFields>
</netEvent>
```

イベントをブロックしたフィルターを次に示します。

#### [送信の既定の規則フィルターをブロックする] #121180, `Wfpdiag-Case-5.xml`

```xml
<item>
    <filterKey>{e62a1a22-c80a-4518-a7f8-e7d1ef3a9ff6}</filterKey>
    <displayData>
    <name>Block Outbound Default Rule</name>
    <description>Block Outbound Default Rule</description>
    </displayData>
    <flags/>
    <providerKey>FWPM_PROVIDER_MPSSVC_WSH</providerKey>
    <providerData>
    <data>c029000000000000</data>
    <asString>.)......</asString>
    </providerData>
    <layerKey>FWPM_LAYER_ALE_AUTH_CONNECT_V4</layerKey>
    <subLayerKey>FWPM_SUBLAYER_MPSSVC_WSH</subLayerKey>
    <weight>
    <type>FWP_EMPTY</type>
    </weight>
    <filterCondition numItems="1">
    <item>
    <fieldKey>FWPM_CONDITION_ALE_PACKAGE_ID</fieldKey>
    <matchType>FWP_MATCH_NOT_EQUAL</matchType>
    <conditionValue>
    <type>FWP_SID</type>
    <sid>S-1-0-0</sid>
    </conditionValue>
    </item>
    </filterCondition>
    <action>
    <type>FWP_ACTION_BLOCK</type>
    <filterType/>
    </action>
    <rawContext>0</rawContext>
    <reserved/>
    <filterId>121180</filterId>
    <effectiveWeight>
    <type>FWP_UINT64</type>
    <uint64>274877906944</uint64>
    </effectiveWeight>
</item>
```

ターゲットがプライベート範囲内にある場合は、PrivateNetwork 送信の既定の規則フィルターによって許可されている必要があります。

次の PrivateNetwork 送信既定ルール フィルターには、イントラネット IP アドレスを一致するための条件があります。 予想されるイントラネット ターゲット アドレス 10.1.1.1 はこれらのフィルターに含まれていないため、アドレスがプライベート範囲に含まれていないことが明らかになります。 デバイスでプライベート範囲を構成するポリシー (MDM、グループ ポリシーなど) を確認し、到達するプライベート ターゲット アドレスが含まれていることを確認します。

#### PrivateNetwork 送信の既定の規則フィルター、 `Wfpdiag-Case-5.xml`

```xml
<item>
    <filterKey>{fd65507b-e356-4e2f-966f-0c9f9c1c6e78}</filterKey>
    <displayData>
    <name>PrivateNetwork Outbound Default Rule</name>
    <description>PrivateNetwork Outbound Default Rule</description>
    </displayData>
    <flags/>
    <providerKey>FWPM_PROVIDER_MPSSVC_WSH</providerKey>
    <providerData>
    <data>f22d000000000000</data>
    <asString>.-......</asString>
    </providerData>
    <layerKey>FWPM_LAYER_ALE_AUTH_CONNECT_V4</layerKey>
    <subLayerKey>FWPM_SUBLAYER_MPSSVC_WSH</subLayerKey>
    <weight>
    <type>FWP_EMPTY</type>
    </weight>
    <filterCondition numItems="5">
    <item>
    <fieldKey>FWPM_CONDITION_ALE_PACKAGE_ID</fieldKey>
    <matchType>FWP_MATCH_NOT_EQUAL</matchType>
    <conditionValue>
    <type>FWP_SID</type>
    <sid>S-1-0-0</sid>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_IP_REMOTE_ADDRESS</fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_UINT32</type>
    <uint32>1.1.1.1</uint32>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_ORIGINAL_PROFILE_ID</fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_UINT32</type>
    <uint32>1</uint32>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_CURRENT_PROFILE_ID</fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_UINT32</type>
    <uint32>1</uint32>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_ALE_USER_ID</fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_SECURITY_DESCRIPTOR_TYPE</type>
    <sd>O:LSD:(A;;CC;;;S-1-15-3-3)(A;;CC;;;WD)(A;;CC;;;AN)</sd>
    </conditionValue>
    </item>
    </filterCondition>
    <action>
    <type>FWP_ACTION_PERMIT</type>
    <filterType/>
    </action>
    <rawContext>0</rawContext>
    <reserved/>
    <filterId>129656</filterId>
    <effectiveWeight>
    <type>FWP_UINT64</type>
    <uint64>144115600392724416</uint64>
    </effectiveWeight>
    </item>
    <item>
    <filterKey>{b11b4f8a-222e-49d6-8d69-02728681d8bc}</filterKey>
    <displayData>
    <name>PrivateNetwork Outbound Default Rule</name>
    <description>PrivateNetwork Outbound Default Rule</description>
    </displayData>
    <flags/>
    <providerKey>FWPM_PROVIDER_MPSSVC_WSH</providerKey>
    <providerData>
    <data>f22d000000000000</data>
    <asString>.-......</asString>
    </providerData>
    <layerKey>FWPM_LAYER_ALE_AUTH_CONNECT_V4</layerKey>
    <subLayerKey>FWPM_SUBLAYER_MPSSVC_WSH</subLayerKey>
    <weight>
    <type>FWP_EMPTY</type>
    </weight>
    <filterCondition numItems="5">
    <item>
    <fieldKey>FWPM_CONDITION_ALE_PACKAGE_ID</fieldKey>
    <matchType>FWP_MATCH_NOT_EQUAL</matchType>
    <conditionValue>
    <type>FWP_SID</type>
    <sid>S-1-0-0</sid>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_IP_REMOTE_ADDRESS</fieldKey>
    <matchType>FWP_MATCH_RANGE</matchType>
    <conditionValue>
    <type>FWP_RANGE_TYPE</type>
    <rangeValue>
    <valueLow>
    <type>FWP_UINT32</type>
    <uint32>172.16.0.0</uint32>
    </valueLow>
    <valueHigh>
    <type>FWP_UINT32</type>
    <uint32>172.31.255.255</uint32>
    </valueHigh>
    </rangeValue>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_ORIGINAL_PROFILE_ID</fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_UINT32</type>
    <uint32>1</uint32>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_CURRENT_PROFILE_ID</fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_UINT32</type>
    <uint32>1</uint32>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_ALE_USER_ID</fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_SECURITY_DESCRIPTOR_TYPE</type>
    <sd>O:LSD:(A;;CC;;;S-1-15-3-3)(A;;CC;;;WD)(A;;CC;;;AN)</sd>
    </conditionValue>
    </item>
    </filterCondition>
    <action>
    <type>FWP_ACTION_PERMIT</type>
    <filterType/>
    </action>
    <rawContext>0</rawContext>
    <reserved/>
    <filterId>129657</filterId>
    <effectiveWeight>
    <type>FWP_UINT64</type>
    <uint64>36029209335832512</uint64>
    </effectiveWeight>
</item>
<item>
    <filterKey>{21cd82bc-6077-4069-94bf-750e5a43ca23}</filterKey>
    <displayData>
    <name>PrivateNetwork Outbound Default Rule</name>
    <description>PrivateNetwork Outbound Default Rule</description>
    </displayData>
    <flags/>
    <providerKey>FWPM_PROVIDER_MPSSVC_WSH</providerKey>
    <providerData>
    <data>f22d000000000000</data>
    <asString>.-......</asString>
    </providerData>
    <layerKey>FWPM_LAYER_ALE_AUTH_CONNECT_V4</layerKey>
    <subLayerKey>FWPM_SUBLAYER_MPSSVC_WSH</subLayerKey>
    <weight>
    <type>FWP_EMPTY</type>
    </weight>
    <filterCondition numItems="5">
    <item>
    <fieldKey>FWPM_CONDITION_ALE_PACKAGE_ID</fieldKey>
    <matchType>FWP_MATCH_NOT_EQUAL</matchType>
    <conditionValue>
    <type>FWP_SID</type>
    <sid>S-1-0-0</sid>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_IP_REMOTE_ADDRESS</fieldKey>
    <matchType>FWP_MATCH_RANGE</matchType>
    <conditionValue>
    <type>FWP_RANGE_TYPE</type>
    <rangeValue>
    <valueLow>
    <type>FWP_UINT32</type>
    <uint32>192.168.0.0</uint32>
    </valueLow>
    <valueHigh>
    <type>FWP_UINT32</type>
    <uint32>192.168.255.255</uint32>
    </valueHigh>
    </rangeValue>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_ORIGINAL_PROFILE_ID</fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_UINT32</type>
    <uint32>1</uint32>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_CURRENT_PROFILE_ID</fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_UINT32</type>
    <uint32>1</uint32>
    </conditionValue>
    </item>
    <item>
    <fieldKey>FWPM_CONDITION_ALE_USER_ID</fieldKey>
    <matchType>FWP_MATCH_EQUAL</matchType>
    <conditionValue>
    <type>FWP_SECURITY_DESCRIPTOR_TYPE</type>
    <sd>O:LSD:(A;;CC;;;S-1-15-3-3)(A;;CC;;;WD)(A;;CC;;;AN)</sd>
    </conditionValue>
    </item>
    </filterCondition>
    <action>
    <type>FWP_ACTION_PERMIT</type>
    <filterType/>
    </action>
    <rawContext>0</rawContext>
    <reserved/>
    <filterId>129658</filterId>
    <effectiveWeight>
    <type>FWP_UINT64</type>
    <uint64>36029209335832512</uint64>
    </effectiveWeight>
</item>
```

### 過去のドロップのデバッグ

過去またはリモート コンピューターからのネットワーク ドロップをデバッグしている場合は、nettrace.etl や wfpstate.xml などのフィードバック Hub からトレースが既に収集されている可能性があります。 nettrace.etl が変換されると、nettrace.txt は再現されたイベントの netEvents を持ち、wfpstate.xml にはマシンに存在していたフィルターが含まれます。

ライブ リプロまたはトレースがまだ収集されていない場合でも、管理者コマンド プロンプトで次のコマンドを実行することで、UWP ネットワーク接続の問題が発生した後もトレースを収集できます。

```xml
    <Run UWP app>
    Netsh wfp show netevents
    Netsh wfp show state
```

`Netsh wfp show netevents` は、過去のネット イベントを含む を作成 `netevents.xml`します。 `Netsh wfp show state` は、マシンに存在する現在のフィルターを含む wfpstate.xml を作成します。

残念ながら、UWP ネットワーク接続の問題の後にトレースを収集することは、常に信頼できるとは限りません。

デバイス上の NetEvents はバッファーに格納されます。 そのバッファーが最大容量に達すると、バッファーは古いネット イベントを上書きします。 バッファーの上書きにより、収集された netevents.xml に UWP ネットワーク接続の問題に関連付けられているネット イベントが含まれない可能性があります。 上書きされている可能性があります。 さらに、デバイス上のその他のイベントが原因で、デバイス上のフィルターが削除され、異なる filterId で再追加される可能性があります。 これらの影響により、**netsh wfp show netevents** の **filterId は**、**netsh wfp show 状態**のフィルターと必ずしも一致しない場合があります。これは**、その filterId** が古くなっている可能性があるためです。

UWP ネットワーク接続の問題を一貫して再現できる場合は、代わりにデバッグ ライブ ドロップのコマンドを使用することをお勧めします。

さらに、ライブ リプロがない場合でも、このセクションのトレース コマンドを使用して、ライブ ドロップのデバッグ セクションの例に従うこともできます。 **netEvents** とフィルターは、次のデバッグの過去のドロップの例の 2 つの個別のファイルではなく、ライブ ドロップのデバッグで 1 つのファイルに格納されます。

### ケース 7: 過去のドロップのデバッグ - UWP アプリがインターネット ターゲット アドレスに到達できない、機能がない

この例では、UWP アプリは bing.com に接続できません。

#### Drop Net イベントの分類, `NetEvents-Case-7.xml`

```xml
<item>
<header>
<timeStamp>2020-05-04T22:04:07.039Z</timeStamp>
<flags numItems="9">
<item>FWPM_NET_EVENT_FLAG_IP_PROTOCOL_SET</item>
<item>FWPM_NET_EVENT_FLAG_LOCAL_ADDR_SET</item>
<item>FWPM_NET_EVENT_FLAG_REMOTE_ADDR_SET</item>
<item>FWPM_NET_EVENT_FLAG_LOCAL_PORT_SET</item>
<item>FWPM_NET_EVENT_FLAG_REMOTE_PORT_SET</item>
<item>FWPM_NET_EVENT_FLAG_APP_ID_SET</item>
<item>FWPM_NET_EVENT_FLAG_USER_ID_SET</item>
<item>FWPM_NET_EVENT_FLAG_IP_VERSION_SET</item>
<item>FWPM_NET_EVENT_FLAG_PACKAGE_ID_SET</item>
</flags>
<ipVersion>FWP_IP_VERSION_V4</ipVersion>
<ipProtocol>6</ipProtocol>
<localAddrV4>10.195.36.30</localAddrV4>
<remoteAddrV4>204.79.197.200</remoteAddrV4>
<localPort>57062</localPort>
<remotePort>443</remotePort>
<scopeId>0</scopeId>
<appId>
<data>5c006400650076006900630065005c0068006100720064006400690073006b0076006f006c0075006d00650031005c00700072006f006700720061006d002000660069006c00650073005c00770069006e0064006f007700730061007000700073005c00610066003600390032006200660066002d0036003700370039002d0034003200340066002d0038003700300065002d006600360065003500390063003500300032003300340039005f0031002e0031002e00310032002e0030005f007800360034005f005f00350063003000330037006a0061007200350038003300390072005c0075007700700073006f0063006b006500740063006c00690065006e0074002e006500780065000000</data>
<asString>\\.d.e.v.i.c.e.\\.h.a.r.d.d.i.s.k.v.o.l.u.m.e.1.\\.p.r.o.g.r.a.m.
.f.i.l.e.s.\\.w.i.n.d.o.w.s.a.p.p.s.\\.a.f.6.9.2.b.f.f.-.6.7.7.9.-.4.2.4.f.-.8.7.0.e.-.f.6.e.5.9.c.5.0.2.3.4.9._.1...1...1.2...0._.x.6.4._._.5.c.0.3.7.j.a.r.5.8.3.9.r.\\.u.w.p.s.o.c.k.e.t.c.l.i.e.n.t...e.x.e...</asString>
</appId>
<userId>S-1-5-21-1578316205-4060061518-881547182-1000</userId>
<addressFamily>FWP_AF_INET</addressFamily>
<packageSid>S-1-15-2-4163697451-3176919390-1155390458-2883473650-3020241727-522149888-4067122936</packageSid>
<enterpriseId/>
<policyFlags>0</policyFlags>
<effectiveName/>
</header>
<type>FWPM_NET_EVENT_TYPE_CLASSIFY_DROP</type>
<classifyDrop>
<filterId>206064</filterId>
<layerId>48</layerId>
<reauthReason>0</reauthReason>
<originalProfile>1</originalProfile>
<currentProfile>1</currentProfile>
<msFwpDirection>MS_FWP_DIRECTION_OUT</msFwpDirection>
<isLoopback>false</isLoopback>
<vSwitchId/>
<vSwitchSourcePort>0</vSwitchSourcePort>
<vSwitchDestinationPort>0</vSwitchDestinationPort>
</classifyDrop>
<internalFields>
<internalFlags/>
<remoteAddrBitmap>0000000000000000</remoteAddrBitmap>
<capabilities/>
<fqbnVersion>0</fqbnVersion>
<fqbnName/>
<terminatingFiltersInfo numItems="2">
<item>
<filterId>206064</filterId>
<subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WSH</subLayer>
<actionType>FWP_ACTION_BLOCK</actionType>
</item>
<item>
<filterId>206049</filterId>
<subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WF</subLayer>
<actionType>FWP_ACTION_PERMIT</actionType>
</item>
</terminatingFiltersInfo>
</internalFields>
</item>
```

[内部フィールド] にはアクティブな機能が一覧表示されておらず、パケットは nfilter 206064で破棄されます。

このフィルターは既定のブロック ルール フィルターです。つまり、許可できるすべてのフィルターを通過したパケットですが、これらのフィルターのいずれにも条件が一致しないため、パケットは、セキュリティ記述子が一致しないパケットをブロックするフィルターに落ちました。

#### [送信の既定の規則フィルターをブロックする] #206064、 `FilterState-Case-7.xml`

```xml
<item>
<filterKey>{f138d1ad-9293-478f-8519-c3368e796711}</filterKey>
<displayData>
<name>Block Outbound Default Rule</name>
<description>Block Outbound Default Rule</description>
</displayData>
<flags/>
<providerKey>FWPM_PROVIDER_MPSSVC_WSH</providerKey>
<providerData>
<data>2e65000000000000</data>
<asString>.e......</asString>
</providerData>
<layerKey>FWPM_LAYER_ALE_AUTH_CONNECT_V4</layerKey>
<subLayerKey>FWPM_SUBLAYER_MPSSVC_WSH</subLayerKey>
<weight>
<type>FWP_EMPTY</type>
</weight>
<filterCondition numItems="1">
<item>
<fieldKey>FWPM_CONDITION_ALE_PACKAGE_ID</fieldKey>
<matchType>FWP_MATCH_NOT_EQUAL</matchType>
<conditionValue>
<type>FWP_SID</type>
<sid>S-1-0-0</sid>
</conditionValue>
</item>
</filterCondition>
<action>
<type>FWP_ACTION_BLOCK</type>
<filterType/>
</action>
<rawContext>0</rawContext>
<reserved/>
<filterId>206064</filterId>
<effectiveWeight>
<type>FWP_UINT64</type>
<uint64>274877906944</uint64>
</effectiveWeight>
</item>
```

### ケース 8: 過去のドロップのデバッグ - UWP アプリがすべての機能を使用してインターネット ターゲット アドレスに接続する

この例では、UWP アプリは bing.com [204.79.197.200] に正常に接続します。

#### 許可ネット イベントの分類, `NetEvents-Case-8.xml`

```xml
<item>
    <header>
    <timeStamp>2020-05-04T18:49:55.101Z</timeStamp>
    <flags numItems="9">
    <item>FWPM_NET_EVENT_FLAG_IP_PROTOCOL_SET</item>
    <item>FWPM_NET_EVENT_FLAG_LOCAL_ADDR_SET</item>
    <item>FWPM_NET_EVENT_FLAG_REMOTE_ADDR_SET</item>
    <item>FWPM_NET_EVENT_FLAG_LOCAL_PORT_SET</item>
    <item>FWPM_NET_EVENT_FLAG_REMOTE_PORT_SET</item>
    <item>FWPM_NET_EVENT_FLAG_APP_ID_SET</item>
    <item>FWPM_NET_EVENT_FLAG_USER_ID_SET</item>
    <item>FWPM_NET_EVENT_FLAG_IP_VERSION_SET</item>
    <item>FWPM_NET_EVENT_FLAG_PACKAGE_ID_SET</item>
    </flags>
    <ipVersion>FWP_IP_VERSION_V4</ipVersion>
    <ipProtocol>6</ipProtocol>
    <localAddrV4>10.195.36.30</localAddrV4>
    <remoteAddrV4>204.79.197.200</remoteAddrV4>
    <localPort>61673</localPort>
    <remotePort>443</remotePort>
    <scopeId>0</scopeId>
    <appId>
    <data>5c006400650076006900630065005c0068006100720064006400690073006b0076006f006c0075006d00650031005c00700072006f006700720061006d002000660069006c00650073005c00770069006e0064006f007700730061007000700073005c00610066003600390032006200660066002d0036003700370039002d0034003200340066002d0038003700300065002d006600360065003500390063003500300032003300340039005f0031002e0031002e00310030002e0030005f007800360034005f005f00350063003000330037006a0061007200350038003300390072005c0075007700700073006f0063006b006500740063006c00690065006e0074002e006500780065000000</data>
    <asString>\\.d.e.v.i.c.e.\\.h.a.r.d.d.i.s.k.v.o.l.u.m.e.1.\\.p.r.o.g.r.a.m.
    .f.i.l.e.s.\\.w.i.n.d.o.w.s.a.p.p.s.\\.a.f.6.9.2.b.f.f.-.6.7.7.9.-.4.2.4.f.-.8.7.0.e.-.f.6.e.5.9.c.5.0.2.3.4.9._.1...1...1.0...0._.x.6.4._._.5.c.0.3.7.j.a.r.5.8.3.9.r.\\.u.w.p.s.o.c.k.e.t.c.l.i.e.n.t...e.x.e...</asString>
    </appId>
    <userId>S-1-5-21-1578316205-4060061518-881547182-1000</userId>
    <addressFamily>FWP_AF_INET</addressFamily>
    <packageSid>S-1-15-2-4163697451-3176919390-1155390458-2883473650-3020241727-522149888-4067122936</packageSid>
    <enterpriseId/>
    <policyFlags>0</policyFlags>
    <effectiveName/>
    </header>
    <type>FWPM_NET_EVENT_TYPE_CLASSIFY_ALLOW</type>
    <classifyAllow>
    <filterId>208757</filterId>
    <layerId>48</layerId>
    <reauthReason>0</reauthReason>
    <originalProfile>1</originalProfile>
    <currentProfile>1</currentProfile>
    </classifyAllow>
    <internalFields>
    <internalFlags/>
    <remoteAddrBitmap>0000000000000000</remoteAddrBitmap>
    <capabilities numItems="3">
    <item>FWP_CAPABILITIES_FLAG_INTERNET_CLIENT</item>
    <item>FWP_CAPABILITIES_FLAG_INTERNET_CLIENT_SERVER</item>
    <item>FWP_CAPABILITIES_FLAG_PRIVATE_NETWORK</item>
    </capabilities>
    <fqbnVersion>0</fqbnVersion>
    <fqbnName/>
    <terminatingFiltersInfo numItems="2">
    <item>
    <filterId>208757</filterId>
    <subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WSH</subLayer>
    <actionType>FWP_ACTION_PERMIT</actionType>
    </item>
    <item>
    <filterId>206049</filterId>
    <subLayer>FWPP_SUBLAYER_INTERNAL_FIREWALL_WF</subLayer>
    <actionType>FWP_ACTION_PERMIT</actionType>
    </item>
    </terminatingFiltersInfo>
    </internalFields>
</item>
```

すべての機能が有効になり、パケットのフローを決定する結果のフィルターが208757。

アクション許可で上記のフィルターを次に示します。

#### InternetClient の既定の規則フィルター #208757、 `FilterState-Case-8.xml`

```xml
<item>
    <filterKey>{e0f6f24e-1f0a-4f1a-bdd8-b9277c144fb5}</filterKey>
    <displayData>
    <name>InternetClient Default Rule</name>
        <description>InternetClient Default Rule</description>
                    </displayData>
                    <flags/>
                    <providerKey>FWPM_PROVIDER_MPSSVC_WSH</providerKey>
                    <providerData>
                        <data>e167000000000000</data>
                        <asString>.g......</asString>
                    </providerData>
                    <layerKey>FWPM_LAYER_ALE_AUTH_CONNECT_V4</layerKey>
                    <subLayerKey>FWPM_SUBLAYER_MPSSVC_WSH</subLayerKey>
                    <weight>
                        <type>FWP_EMPTY</type>
                    </weight>
                    <filterCondition numItems="5">
                        <item>
                            <fieldKey>FWPM_CONDITION_ALE_PACKAGE_ID</fieldKey>
                            <matchType>FWP_MATCH_NOT_EQUAL</matchType>
                            <conditionValue>
                                <type>FWP_SID</type>
                                <sid>S-1-0-0</sid>
                            </conditionValue>
                        </item>
                        <item>
                            <fieldKey>FWPM_CONDITION_IP_REMOTE_ADDRESS</fieldKey>
                            <matchType>FWP_MATCH_RANGE</matchType>
                            <conditionValue>
                                <type>FWP_RANGE_TYPE</type>
                                <rangeValue>
                                    <valueLow>
                                        <type>FWP_UINT32</type>
                                        <uint32>0.0.0.0</uint32>
                                    </valueLow>
                                    <valueHigh>
                                        <type>FWP_UINT32</type>
                                        <uint32>255.255.255.255</uint32>
                                    </valueHigh>
                                </rangeValue>
                            </conditionValue>
                        </item>
                        <item>
                            <fieldKey>FWPM_CONDITION_ORIGINAL_PROFILE_ID</fieldKey>
                            <matchType>FWP_MATCH_EQUAL</matchType>
                            <conditionValue>
                                <type>FWP_UINT32</type>
                                <uint32>1</uint32>
                            </conditionValue>
                        </item>
                        <item>
                            <fieldKey>FWPM_CONDITION_CURRENT_PROFILE_ID</fieldKey>
                            <matchType>FWP_MATCH_EQUAL</matchType>
                            <conditionValue>
                                <type>FWP_UINT32</type>
                                <uint32>1</uint32>
                            </conditionValue>
                        </item>
                        <item>
                            <fieldKey>FWPM_CONDITION_ALE_USER_ID</fieldKey>
                            <matchType>FWP_MATCH_EQUAL</matchType>
                            <conditionValue>
                                <type>FWP_SECURITY_DESCRIPTOR_TYPE</type>
                                <sd>O:LSD:(A;;CC;;;S-1-15-3-1)(A;;CC;;;WD)(A;;CC;;;AN)</sd>
                            </conditionValue>
                        </item>
                    </filterCondition>
                    <action>
                        <type>FWP_ACTION_PERMIT</type>
                        <filterType/>
                    </action>
                    <rawContext>0</rawContext>
                    <reserved/>
                    <filterId>208757</filterId>
                    <effectiveWeight>
                        <type>FWP_UINT64</type>
                        <uint64>412316868544</uint64>
                    </effectiveWeight>
                </item>
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/zero-trust-dns"} -->
## ゼロ トラスト DNS

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/zero-trust-dns
- Service: windows-client / itpro-security
- Article date: 2025-10-30
- Summary: organization's Windows デバイスの ゼロ トラスト DNS を計画および構成する方法について説明します。

### ゼロ トラスト DNS (ZTDNS) の概要

ゼロ トラスト DNS (ZTDNS) は、エンドポイントでドメイン ベースのネットワーク アクセス制御を適用する Windows 11 セキュリティ機能です。 ゼロ トラスト原則を DNS 解決に適用し、デバイスが信頼できる DNS サーバーを通じて検証された宛先にのみ接続するようにします。 これにより、DNS ハイジャック、マルウェア攻撃、データ流出などのリスクが軽減されます。

**主な機能**

- **暗号化された DNS の適用**: DNS-over-HTTPS (DoH) と DNS-over-TLS (DoT) をサポートし、DNS クエリを傍受や改ざんから保護します。
- **Policy-based Access Control**: 宛先が管理者承認の DNS サーバーによって解決されるか、ポリシーによって明示的に許可されていない限り、送信 IP トラフィックをブロックします。
- **ゼロ トラスト アライメント**: DNS レイヤーに「決して信頼せず、常に検証する」を実装し、より広範なゼロ トラスト ネットワーキング戦略を補完します。

**メリット**

- 暗号化された DNS トラフィックを壊すことなく、DNS ベースの攻撃からの保護を強化します。
- 組織が暗号化された DNS と保護的な DNS の適用に関する大統領令 14028 や OMB M-22-09 などのコンプライアンス義務を満たすのに役立ちます。
- エンタープライズ環境の DNS 解決の一元的な制御と監査を提供します。

#### 詳細情報

- [ゼロ トラスト DNS (ZTDNS) の概要](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/zero-trust-dns)

### ゼロ トラスト DNS (ZTDNS) の詳細

ゼロ トラスト DNS (ZTDNS) は、企業の IT 管理者が Windows エンドポイントにドメイン名ベースのネットワーク アクセス制御をネイティブに適用できるようにするセキュリティ機能です。 これにより、エンタープライズ Windows デバイスが信頼できるネットワークの宛先とのみ通信できるようにし、マルウェア通信からデータ流出まで、さまざまなネットワーク攻撃のリスクを低減するという重要なニーズに対処します。

ZTDNS は Windows DNS クライアントの拡張機能であり、Windows デバイスからのすべての送信 IP トラフィックを既定でブロックし、信頼された DNS サーバーによって解決されたか、エンタープライズ IT 管理者によって明示的に承認された宛先への IP トラフィックのみを許可します。 ポリシー対応の保護DNS(PDNS)サーバーと組み合わせると、ZTDNSはWindowsデバイス上のポリシー適用ポイントとして機能します。 この方法により、送信トラフィックに関連付けられたドメイン名を特定しようとするときに、ディープ パケット検査の必要性や、プレーンテキスト DNS やサーバー名表示 (SNI) などの安全でないシグナルへの依存を減らすことができます。 ゼロ トラストの原則に沿って、ZTDNS は「デフォルトで拒否し、限られた時間だけ例外で許可する」アプローチに従います。

### ゼロ トラスト DNS のしくみ

ZTDNS は、Windows DNS クライアントを Windows フィルタリング プラットフォーム (WFP) と統合し、ドメイン名ベースのネットワーク ロックダウンを有効にすることで動作します。 DNS over HTTPS(DoH)または DNS over TLS(DoT)をサポートする PDNS サーバーを使用するように Windows デバイスで ZTDNS を構成すると、システムは次のことを保証します。

- **暗号化された DNS の適用**: Windows DNS クライアントは、暗号化された DNS の使用を強制し、構成された PDNS サーバーにのみクエリを送信します
- **承認されたトラフィックのみ**: 送信トラフィックは、これらの信頼された PDNS サーバーによって解決された IP アドレス、またはエンタープライズ IT 管理者によって構成された手動例外を除く IP 範囲に対してのみ許可されます
- **既定の拒否**: 他のすべての IPv4 および IPv6 送信トラフィックは、ゼロ トラストの "既定で拒否" の原則に従って既定でブロックされます
- **接続ログ:** デバイスは、監視とトラブルシューティングのために、試行された送信接続の包括的なログを保持します

#### Windows デバイスで ZTDNS が構成されている場合のトラフィック フロー プロセス

1. **初期ロックダウン**: Windows は、構成済みの保護 DNS サーバーへの接続、明示的に許可されている IP 範囲、および重要なネットワーク探索トラフィック (DHCP、DHCPv6、NDP) を除く、すべての送信 IPv4 および IPv6 トラフィックをブロックします
2. **DNS の解決**: アプリケーションが宛先に接続する必要がある場合、暗号化されたチャネル (DoH または DoT) を介して信頼できる PDNS サーバーにクエリを実行します
3. **動的許可リスト**: IP アドレス解決を含む PDNS サーバーからの DNS 応答は、指定された時間の間、それらの特定の IP アドレスに対する送信許可の例外をトリガーします
4. **トラフィックの強制**: アプリケーションは解決された IP アドレスに接続できますが、手動の例外リストに含まれていない限り、他の IP アドレスへの接続はブロックされます

### セキュリティ上のメリット

ZTDNSは、さまざまなネットワークベースの脅威に対処することで、セキュリティ上の大きな利点を提供します。

#### DNS ハイジャック保護

ZTDNSは、信頼できるPDNSサーバーからのDNS解決のみが使用されることを保証することで、悪意のある人物がDNSハイジャック攻撃を通じてトラフィックを悪意のあるサイトにリダイレクトするのを防ぐのに役立ちます。

#### 悪意のある通信の防止

信頼できる DNS クエリによって解決された IP アドレスへの送信接続のみを許可すると、フィッシングの試みを阻止し、管理以外のマルウェア ステージャーやビーコンがコマンド アンド コントロール サーバーと通信するのを防ぐことができます。

#### データ流出の軽減策

アウトバウンド トラフィックを承認されたドメインに制限することで、ドメイン名解決パターンの分析を必要とせずに、機密データが未承認の宛先に送信されるリスクが軽減されます。

#### エンドツーエンドの暗号化をサポート

プレーンテキスト信号やディープパケットインスペクションに依存する従来のネットワークフィルタリングとは異なり、ZTDNSはDNSトラフィックとSNIが暗号化されている場合でも有効であり、将来性のあるセキュリティ制御を提供します。

### Windows エディションとライセンスに関する要件

次の表に、ゼロ トラスト DNS (ZTDNS) をサポートする Windows エディションを示します。

| Windows 11 Home | Windows 11 Pro | Windows 11 Enterprise | Windows 11 Education |
| --- | --- | --- | --- |
| なし | なし | はい | はい |

ゼロ トラスト DNS (ZTDNS) ライセンスの権利は、次のライセンスによって付与されます。

| Windows Enterprise E3 | Windows Enterprise E5 | Windows Education A3 | Windows Education A5 |
| --- | --- | --- | --- |
| はい | はい | はい | はい |

Windows ライセンスの詳細については、「[Windows ライセンスの概要](https://learn.microsoft.com/ja-jp/windows/whats-new/windows-licensing)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/zero-trust-dns/considerations-zero-trust-dns"} -->
## Zero Trust DNSの実行に関する考慮事項

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/zero-trust-dns/considerations-zero-trust-dns
- Service: windows-client / itpro-security
- Article date: 2025-10-30
- Summary: この記事では、Zero Trust DNS (ZTDNS) がエンタープライズ環境にデプロイされたときに影響を受ける可能性がある主なテクノロジとソリューションと、推奨される軽減策と回避策について説明します。

この記事では、Zero Trust DNS (ZTDNS) がエンタープライズ環境にデプロイされたときに影響を受ける可能性がある主なテクノロジとソリューションと、推奨される軽減策と回避策について説明します。

### 概要

Zero Trust DNSは、管理者が保護 DNS サーバーによって解決されたエンドポイントへの送信 IP ベースのトラフィックをロックダウンできるようにする強力な Windows 機能です。 ただし、ZTDNS は、信頼された DNS サーバーによって解決されたドメイン名に関連付けることができないすべての送信トラフィックをブロックしているため、特定のネットワーク機能とプロトコルを設計上中断します。

### ZTDNS デプロイの影響を受けたテクノロジ

#### 印刷サービス

**影響**: ZTDNS は、マルチキャスト DNS (mDNS) を使用する従来のネットワーク プリンター検出をブロックします。

**軽減策**:

- セキュリティで保護されたプリンター管理には [、Microsoft ユニバーサル 印刷](https://www.microsoft.com/en-us/microsoft-365/windows/universal-print) を使用します。
- Universal Print は、mDNS を使用して検出されるのではなく、ZTDNS を介してエンドポイントを解決します。 詳細については、「 [ユニバーサル印刷エンドポイント](https://learn.microsoft.com/ja-jp/universal-print/fundamentals/universal-print-faqs#what-are-the-set-of-endpoints-that-universal-print-uses-)」を参照してください。

#### ファイルの共有

**影響**:

- ZTDNS は、ローカル ネットワーク経由のファイル共有の検出をブロックする可能性があります。

**軽減策**:

- 内部ファイル共有のローカル ネットワーク DNS サーバーとしても機能するように保護 DNS サーバーを構成します。
- ファイル共有ソリューションで DNS 検出可能なエンドポイントが使用されていることを確認します。
- [SharePoint](https://www.microsoft.com/microsoft-365/sharepoint/collaboration/)、[OneDrive for Business](https://www.microsoft.com/microsoft-365/onedrive/onedrive-for-business)、[Azure Files](https://azure.microsoft.com/products/storage/files/)などのクラウドベースのファイル ホスティング ソリューションに移行します。

#### ピアツーピア共有とWindows Update

**影響**:

- デバイス間のローカル ネットワーク ピアツーピア共有をブロックします。
- 同じネットワーク上のデバイス間でダウンロードされた更新プログラムのピアツーピア共有をブロックするため、Windows Update サービスへのトラフィックが増加します。

**軽減策**:

- 企業または[Windows Server Update Services (WSUS](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus)) 用[に Microsoft Connected Cache (MCC)](https://learn.microsoft.com/ja-jp/windows/deployment/do/mcc-ent-edu-overview) を展開して、Windows Update サービスへのトラフィックを減らします。

#### メディア ストリーミングとキャスト

**影響**:

- ストリーミングとキャストのローカル ネットワーク メディア検出をブロックします。

**軽減策**:

- 可能な場合は、クラウドベースのメディア サービスに移行します。
- ワイヤレス キャストではなく、物理ディスプレイ接続を検討してください。

#### 電話会議とビデオ通信

**影響**:

- WebRTC トラフィックをブロックします。 Teams などの電話会議アプリケーションでは、DNS をバイパスして STUN と TURN を介して IP アドレスを検出する WebRTC が使用されます。

**軽減策**:

- ベンダーが文書化した IP 範囲の IP アドレス例外を構成します。

    `netsh ztdns add exception name=AppWebRTC description="App WebRTC ranges" subnets=<vendor-provided-ranges>`
- Teams を含む [Microsoft 365 サービス](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/urls-and-ip-address-ranges?view=o365-worldwide&preserve-view=true) に関するドキュメントに記載されている IP 範囲の例外を追加します。

#### ハードコーディングされた IP アドレスを持つアプリケーション

**影響**:

- このポリシーは、ハードコーディングされた IP アドレスまたは DNS 以外の検出メカニズムを使用するアプリケーションをブロックします。

**軽減策**:

- まず監査モードを使用して、影響を受けるアプリケーションを特定します。
- 必要な場合にのみ、ターゲット IP 例外を作成します。
- アプリケーション ベンダーと協力して、DNS ベースの検出をサポートします。
- 可能な場合は、アプリケーションの最新化または置換を検討してください。

#### キャプティブ ポータルを介したネットワーク アクセス

**影響**:

- ユーザーは、キャプティブ ポータルのゲートネットワークにアクセスできません。

**推論**:

- 現在、ZTDNS はこのシナリオをサポートしていません。
- キャプティブ ポータルは、プレーンテキスト DNS クエリインターセプトに依存して、クライアントをキャプティブ ポータル ページにリダイレクトします。 ZTDNS が有効になっている場合、プレーンテキスト DNS トラフィックは生成されません。

#### ブラウザー DNS クライアント

**影響**:

- Edge や Chrome などの組み込みの暗号化された DNS クライアントを持つブラウザーでは、名前を解決したり、トラフィックを送信したりできない場合があります。

**軽減策**:

- 組み込みの DNS クライアントをオフにするようにブラウザー管理ポリシーを設定します。
    - [Microsoft Edge BuiltInDnsClientEnabled ポリシー](https://learn.microsoft.com/ja-jp/deployedge/microsoft-edge-policies#builtindnsclientenabled)
    - [Chrome BuiltInDnsClientEnabled ポリシー](https://chromeenterprise.google/policies/#BuiltInDnsClientEnabled)
- ブラウザーやその他のカスタム アプリケーションで Windows システム DNS リゾルバーが使用されていることを確認します。

### ZTDNS をバイパスできるテクノロジ

#### VPN と SASE/SSE トンネル

**動作**:

- VPN および SASE/SSE ソリューションは、ゲートウェイが信頼された DNS サーバーによって解決されたとき、または IP が手動で許可されている場合に機能します。
- トンネル化されたすべてのトラフィックは、実際の宛先ではなく、ゲートウェイのドメイン名または例外に関連付けられているように見えます。

**考慮事項**:

- トンネル出口ノードでドメイン名監査を維持します。
- トンネル エンドポイントで同様のロックダウン機能を実装します。
- トンネル ゲートウェイが ZTDNS 例外で正しく構成されていることを確認します。

#### 仮想化とスタック バイパス テクノロジ

**動作**:

- 独自のネットワーク スタックを持つ仮想マシンは、トラフィックがホスト TCP/IP スタック経由でルーティングされないため、ZTDNS をバイパスします。
- Express Data Path (XDP) やデータ プレーン開発キット (DPDK) などの Windows フィルタリング プラットフォームをバイパスするテクノロジも、ZTDNS の適用をバイパスします。

**考慮事項**:

- 仮想化環境の個別のネットワーク セキュリティ制御を計画します。
- スタック バイパス テクノロジを使用してアプリケーションをインベントリし、これらのアプリケーションの代替セキュリティ制御を実装します。

### まとめ

ZTDNS は、ゼロ トラスト原則に沿った強力なセキュリティ機能を提供しますが、デプロイを成功させるには、環境内のテクノロジを慎重に計画し、考慮する必要があります。 監査モードを広範に使用し、適切な軽減策を計画し、安全でないネットワーク プロトコルに依存するアプリケーションを最新化して、ZTDNS デプロイのセキュリティ上の利点を最大化することを検討します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/zero-trust-dns/deploying-zero-trust-dns"} -->
## Zero Trust DNSのデプロイ

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/zero-trust-dns/deploying-zero-trust-dns
- Service: windows-client / itpro-security
- Article date: 2025-10-30
- Summary: この記事では、必須の手順、構成オプション、デプロイに関する考慮事項など、Windows 11 Enterprise環境にZero Trust DNS (ZTDNS) をデプロイするための包括的なガイダンスを提供します。

この記事では、必須の手順、構成オプション、デプロイに関する考慮事項など、Windows 11 Enterprise環境にZero Trust DNS (ZTDNS) をデプロイするための包括的なガイダンスを提供します。

### 前提条件

ZTDNS をデプロイする前に、環境が次の要件を満たしていることを確認してください。

#### システム要件

- **Windows 11ビルド**: デバイスは、Windows 11 EnterpriseまたはWindows 11 Educationの最新のビルドを実行する必要があります。
- **管理者特権**: すべての ZTDNS 構成コマンドには、管理者レベルのアクセスが必要です。
- **到達可能な暗号化された DNS サーバー**: 暗号化された DNS サーバーは、デバイスから到達可能である必要があります。

#### 保護 DNS サーバーの要件

DNS サーバーが ZTDNS と互換性を持つには、次の要件を満たす必要があります。

- **暗号化された DNS サポート**: HTTPS 経由の DNS (DoH) または DNS over TLS (DoT) プロトコルをサポートする必要があります。
- **ポリシーの適用**: 組織のポリシーに基づいて許可されるドメイン名のみを解決する必要があります。
- **mTLS を使用したクライアント認証 (省略可能):** クライアント証明書を使用したクライアントごとの解決ポリシーに対して相互 TLS (mTLS) をサポートする必要があります。

#### 手動例外

DNS を使用してエンドポイントを検出しない特定のアプリケーションとサービスでは、ZTDNS が有効になった後も必要な IP アドレス範囲の例外を手動で許可する必要があります。 Exchange、SharePoint、Teams、Office などの Microsoft 365 アプリケーションでは、ここに記載されている IP アドレス範囲の手動例外が必要 [です](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/urls-and-ip-address-ranges?view=o365-worldwide&preserve-view=true)。

### デプロイ モード

ZTDNS では、次の 2 つの操作モードがサポートされています。

- **監査モード**: 送信トラフィックを実際にブロックすることなく、予期されるすべての ZTDNS 動作をログに記録します。 このモードは、管理者が完全に適用される前にトラフィック パターンを理解するのに役立ちます。 初期テストと検証**に強くお勧めします**。ネットワーク接続を中断することなく、潜在的なブロッキング シナリオを可視化します。
- **適用モード**: 包括的なログ記録を維持しながら、信頼されていないトラフィックをアクティブにブロックします。 監査モードを徹底的にテストし、必要なすべての例外が構成されていることを確認した後にのみ、強制モードを有効にします。

### netsh を使用した ZTDNS のデプロイ

ZTDNS をデプロイするには、次の手順に従います。

#### 手順 1: アプリケーション DNS 設定を構成する

カスタム DNS 実装の代わりに、すべてのアプリケーションで Windows DNS クライアントが使用されていることを確認します。

- **Microsoft Edge**: カスタム DNS クライアントを無効にするように [BuiltInDnsClientEnabled](https://learn.microsoft.com/ja-jp/deployedge/microsoft-edge-policies#use-built-in-dns-client) ポリシーを構成する
- **Google Chrome**: カスタム DNS クライアントを無効にするように [BuiltInDnsClientEnabled](https://chromeenterprise.google/policies/#BuiltInDnsClientEnabled) ポリシーを構成する
- **その他のアプリケーション**: カスタム DNS クライアントを使用して、他のブラウザーとアプリケーションの同様の設定を確認して構成する

#### 手順 2: 手動による例外の許可を追加する

ZTDNS を有効にする前に、直接 IP 接続を必要とするアプリケーションの例外を構成します。

##### Microsoft 365 サービス

接続を維持するために例外を手動で許可する必要がある [Microsoft 365 サービス](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/urls-and-ip-address-ranges?view=o365-worldwide&preserve-view=true) の例外を追加します。

`netsh ztdns add exception name=M365Services description="Microsoft 365 IP ranges" subnets=192.0.2.128/25,198.51.100.0/24,3fff::/48,3fff:123::/38`

##### 電話会議アプリケーション

Teams などの電話会議アプリケーションでは WebRTC が使用されます。これは、TLS トンネル内のピアの IP アドレスをネゴシエートし、DNS の可視性を持たないものです。 これらの IP サブネットも一般に文書化されており、アプリケーションが ZTDNS で動作するための例外を手動で許可する必要があります。

`netsh ztdns add exception name=TeamsWebRTC description="Teams WebRTC IP ranges" subnets=3fff::/48,3fff:123::/38`

##### カスタム アプリケーションの例外

DNS を介してエンドポイントを検出しない、またはハードコーディングされた IP アドレスを使用しない従業員の生産性に不可欠なカスタム アプリケーションとサービスでは、ZTDNS が有効になった後に例外が正常に機能することを手動で許可する必要があります。

`netsh ztdns add exception name=AppName description="Description of AppName" subnets=192.0.2.128/25,198.51.100.0/24,3fff::/48,3fff:123::/38`

#### 省略可能な手順: mTLS を使用したクライアント認証

信頼された DNS サーバーが相互 TLS (mTLS) を使用してクライアント認証をサポートしている場合:

##### 信頼された証明機関を構成する

DNS サーバーの証明書を検証するための信頼された CA 証明書ハッシュを設定します。

`netsh ztdns set trustedca certhashes=00112233445566778899aabbccddeeff00112233445566778899aabbccddeeff,11112233445566778899aabbccddeeff00112233445566778899aabbccddeeff`

##### クライアント証明書を構成する

クライアント証明書ハッシュと拡張キー使用法 (EKU) OID を設定します。

`netsh ztdns set clientcert certhashes=00112233445566778899aabbccddeeff00112233445566778899aabbccddeeff,00112233445566778899aabbccddeeff00112233 ekus=1.3.6.1.4.1.311.64.256,1.3.6.1.4.1.311.64.255`

#### 手順 3: 信頼された DNS サーバーを構成する

DoH または DoT をサポートする 1 つ以上の保護 DNS サーバーを追加します。

##### HTTPS 経由の DNS (DoH) サーバー

`netsh ztdns add server type=doh address=203.0.113.0 template=https://doh.resolver.example/dns-query priority=0`

##### DNS over TLS (DoT) サーバー

`netsh ztdns add server type=dot address=2001:db8::1 hostname=dot.resolver.example priority=1`

#### 手順 4: 監査モードで ZTDNS を有効にする

**重要**: 強制を有効にする前に、常に監査モードから開始して構成を検証します。

`netsh ztdns set state enable=yes audit=yes`

このコマンドを使用すると、トラフィックをブロックせずに ZTDNS ログを有効にして、次のことが可能になります。

- 例外が必要になる可能性があるアプリケーションを特定する
- DNS サーバーの構成を検証する
- 適用前にトラフィック パターンを監視する

#### 手順 5: 監視と検証

監査モードを有効にした後:

1. ブロックされたトラフィック パターンの ZTDNS ログを監視する
2. 必要に応じて例外を追加する
3. すべての重要なアプリケーションが正しく機能するかどうかを確認する
4. 信頼された DNS サーバーの名前解決ポリシーを確認して調整する

#### 手順 6: 強制モードを有効にする

監査モードで徹底的にテストした後、適用を有効にします。

`netsh ztdns set state enable=yes audit=no`

#### 手順 7: 再起動 (推奨)

ZTDNS 機能を有効にするには再起動は必要ありませんが、ZTDNS を有効にした後にデバイスを再起動して、ZTDNS が認識していないキャッシュされた IP アドレスをアプリケーションが引き続き使用しないようにするか、ポリシーによって承認されなかった既存の接続を終了することをお勧めします。

### JSON を使用した ZTDNS のデプロイ

ZTDNS 構成の管理を効率化するには、必要なすべての構成を含む JSON ファイルを使用して ZTDNS をデプロイすることを検討してください。

#### 現在の設定を JSON 形式で表示する

`netsh ztdns show settings`

#### 構成を JSON ファイルに保存する (PowerShell を使用して実行)

`netsh ztdns show settings | Out-File ztdns_config.json`

#### JSON ファイルを使用して構成する

`netsh ztdns set settings json=ztdns_config.json`

#### JSON を使用して ZTDNS サービスの状態を変更する

`netsh ztdns set state json=state_config.json`

#### JSON 構成のサンプル

次の例は、完全なサンプル JSON 構成ファイルを示しています。

```json
{
  "config": {
    "flags": 511,
    "enableZtdns": "whenready",
    "auditMode": false,
    "blockLocalIps": false,
    "allowHostsFile": false,
    "enableForwarder": false,
    "maxRecordAge": 86400,
    "allowICSDHCPserver": false,
    "serviceNameRefreshTimeout": 1800
  },
  "rules": {
    "app_name": {
      "description": "Exception for app_name",
      "flags": 0,
      "subnets": ["192.0.2.1", "2001:db8::/64"]
    },
    "app_name2": {
      "description": "Exception for app_name2",
      "flags": 0,
      "subnets": ["192.0.2.1", "2001:db8::/64"]
    }
  },
  "clientCerts": {
    "flags": 0,
    "hashes": ["00112233445566778899aabbccddeeff00112233445566778899aabbccddeeff", "00112233445566778899aabbccddeeff00112233"],
    "ekus": ["1.3.6.1.4.1.311.64.256", "1.3.6.1.4.1.311.64.255"]
  },
  "trustedCas": {
    "flags": 0,
    "hashes": ["00112233445566778899aabbccddeeff00112233445566778899aabbccddeeff", "11112233445566778899aabbccddeeff00112233445566778899aabbccddeeff"]
  },
  "servers": {
    "1.1.1.1": {
      "flags": 0,
      "priority": 0,
      "dot": {
        "hostname": null,
        "port": 853
      }
    },
    "8.8.8.8": {
      "flags": 0,
      "priority": 0,
      "doh": {
        "template": "https://test.com/dns-query",
        "port": 443
      }
    }
  },
  "message": "The operation completed successfully.",
  "status": 0
}
```

#### JSON 構成パラメーター

- **enableZtdns**: `yes`、 `no`、または `whenready` に設定します (前提条件が満たされたときに有効になります)
- **auditMode**: 監査モードのブール値 (true = audit、false = enforcement)
- **blockLocalIps**: ローカル コンピューター アドレスへのトラフィックを制御します
- **allowHostsFile**: Windows ホスト ファイル内のエントリへのトラフィックを許可します
- **enableForwarder**: localhost がアプリケーション DNS クライアントによって行われた DNS クエリを受信し、ZTDNS を介して信頼された DNS サーバーに転送できるようにします
- **maxRecordAge**: DNS 解決後に IP アドレスが許可リストに保持される最大時間 (秒単位)
- **serviceNameRefreshTimeout**: サービス名取得更新の間隔

#### 再起動 (推奨)

ZTDNS 機能を有効にするには再起動は必要ありませんが、ZTDNS を有効にした後にデバイスを再起動して、ZTDNS が認識していないキャッシュされた IP アドレスをアプリケーションが引き続き使用しないようにするか、ポリシーによって承認されなかった既存の接続を終了することをお勧めします。

### ZTDNS の無効化

ZTDNS のデプロイ中に予期しない接続の問題が発生した場合:

`netsh ztdns set state enable=no audit=no`

このコマンドは、ZTDNS の適用を直ちに無効にし、通常のネットワーク接続を復元します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/security/operating-system-security/network-security/zero-trust-dns/zero-trust-dns-commands"} -->
## Zero Trust DNS コマンド

- Source: https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/zero-trust-dns/zero-trust-dns-commands
- Service: windows-client / itpro-security
- Article date: 2025-10-30
- Summary: この記事では、Zero Trust DNS (ZTDNS) の構成と管理に使用できるすべてのコマンドの一覧を示します。

この記事では、Zero Trust DNS (ZTDNS) の構成と管理に使用できるすべてのコマンドの一覧を示します。

### netsh ztdns add exception

ZTDNS の IP アドレスまたは範囲例外を追加します。

**構文：**

```syntax
netsh ztdns add exception [name=]<string> [[description=]<string>] [subnets=]<subnets> [[json=]<filename>]
```

**形容：** 指定した IP アドレスまたは範囲を ZTDNS 許可リストに追加します。 このアクションにより、ZTDNS が有効になっているときに、すべての送信 IP ベースのパケットをこの IP アドレスまたは範囲に送信できます。 JSON を使用すると、"status" JSON キーは Win32 エラー コードを返す代わりに出力します。

**例:**`C:\> netsh ztdns add exception name=app_exception description="Exception for app_name" subnets=192.0.2.1,2001:DB8::/64`

**パラメーター：**

- **name** - IP アドレスまたは範囲例外グループの名前。
- **description** - IP アドレスまたは範囲例外グループの省略可能な説明。
- **subnets** - ZTDNS の適用から除外する IP アドレスまたはサブネット。
- **json** - 追加する一連の例外を含む JSON ファイルへのパス。 存在する場合、このパラメーターは唯一のパラメーターである必要があります。

### netsh ztdns add server

ZTDNS の信頼された DNS サーバーを追加します。

**構文：**

```syntax
netsh ztdns add server [type=](doh|dot) [address=]<address> [[port=]<string>] [[template=]<string>] [[hostname=]<string>] [[priority=]<priority>] [[json=]<filename>]
```

**形容：** ZTDNS の信頼された DNS サーバーを追加します。 この DNS サーバーは、DNS-over-HTTPS または DNS-over-TLS を使用して、特定のWindows 11 デバイスから暗号化された DNS クエリを受信して応答できる必要があります。 理想的には、この DNS サーバーはドメイン名の許可リストとブロックリストを持つ保護 DNS サーバーであり、クライアント デバイスから受信 DNS クエリを受信するときにこれらのポリシーを適用できます。 JSON を使用すると、"status" JSON キーは Win32 エラー コードを返す代わりに出力します。

**例：** 例 1: DoH サーバーを ZTDNS の信頼された DNS サーバーとして設定する`C:\> netsh ztdns add server type=doh address=203.0.113.0 port=123 template=https://doh.resolver.example/dns-query priority=0`

例 2: プライマリに到達できない場合や応答しない場合に備えて、DoT サーバーを ZTDNS のバックアップ信頼済み DNS サーバーとして設定する`C:\> netsh ztdns add server type=dot address=2001:db8::1 port=1234 hostname=dot.resolver.example priority=1`

**パラメーター：**

- **type** – 信頼された DNS サーバーとの通信に使用する暗号化された DNS プロトコルを指定します。 受け入れられる値は "doh" または "dot" です。
- **address** - 信頼された DNS サーバーの IP アドレス。
- **port** - 信頼された DNS サーバーに使用するポート。 省略可能です。定義されていない場合は、指定した暗号化された DNS プロトコルの既定のポートを使用します。
- **template** – 信頼された DNS サーバーの DoH テンプレート。DoH にのみ使用されます。
- **hostname** - DoT にのみ使用される信頼された DNS サーバーのホスト名。
- **priority** - 信頼された DNS サーバーの優先順位。 優先順位の高いサーバーが最初に照会されます。
- **json** - 追加するサーバーのセットを含む JSON ファイルへのパス。 存在する場合、これは唯一のパラメーターである必要があります。

### netsh ztdns delete clientcert

ZTDNS クライアント証明書の構成を削除します

**構文：**

```syntax
netsh ztdns delete clientcert
```

**形容：** 信頼された DNS サーバーで認証するために ZTDNS クライアント用に構成されたクライアント証明書を削除します。

**例:**

`C:\> netsh ztdns delete clientcert`

**パラメーター：** N/A

### netsh ztdns delete 例外

ZTDNS の IP アドレスまたは範囲例外を削除します

**構文：**

```syntax
netsh ztdns delete exception [[name=]<string>] [[json=]<filename>]
```

**形容：** ZTDNS 許可リストから IP アドレスまたはサブネットの例外を直ちに削除します。 JSON を使用すると、"status" JSON キーは Win32 エラー コードを返す代わりに出力します。

**例:**

`C:\> netsh ztdns delete exception name=app_exception`

**パラメーター：**

- **name** - IP アドレスまたは範囲例外グループの名前。
- **json** - 削除する一連の例外を含む JSON ファイルへのパス 。前の呼び出しから "例外の表示" まで。 コマンドは、一致する名前の例外を削除します。 存在する場合、このパラメーターは唯一のパラメーターである必要があります。

### netsh ztdns delete server

ZTDNS のすべての信頼された DNS サーバーを削除します

**構文：**

```syntax
netsh ztdns delete server
```

**形容：** ZTDNS 用に構成されたすべての信頼された DNS サーバーを削除します。 デバイスで ZTDNS を有効にする場合は、このコマンドを実行するときは注意してください。 ZTDNS を無効にするまで、このコマンドの後、デバイスはどの DNS サーバーにも DNS クエリを送信できません。

**例:**

`C:\> netsh ztdns delete server`

**パラメーター：** N/A

### netsh ztdns delete trustedca

ZTDNS のすべての信頼された証明機関を削除します

**構文：**

```syntax
netsh ztdns delete trustedca
```

**形容：** ZTDNS 用に構成された信頼された証明機関のすべての証明書ハッシュを削除します。

**例:**

`C:\> netsh ztdns delete trustedca`

**パラメーター：** N/A

### netsh ztdns set clientcert

ZTDNS のクライアント証明書を構成します

**構文：**

```syntax
netsh ztdns set clientcert [certhashes=]<A list of comma-separated hashes> [ekus=]<A list of comma-separated EKU OIDs> [[json=]<filename>]
```

**形容：** 信頼された DNS サーバーで認証するように ZTDNS クライアントのクライアント証明書を構成します。

**例:**

`C:\> netsh ztdns set clientcert certhashes=00112233445566778899aabbccddeeff00112233445566778899aabbccddeeff,00112233445566778899aabbccddeeff00112233 ekus=1.3.6.1.4.1.311.64.256,1.3.6.1.4.1.311.64.255`

**パラメーター：**

- **certhashes** - 小文字の 16 進形式の証明書発行者ハッシュ (SHA1 または SHA256) のコンマ区切りのリスト。
- **ekus** - EKU OID のコンマ区切りリスト。
- **json** - 追加するクライアント証明書のセットを含む JSON ファイルへのパス。 存在する場合、このパラメーターは唯一のパラメーターである必要があります。

### netsh ztdns set settings

JSON を使用して ZTDNS を構成する

**構文：**

```syntax
netsh ztdns set settings [[json=]<filename>]
```

**形容：** 信頼された DNS サーバーの追加、IP アドレスまたは範囲の例外の追加、クライアント証明書の設定、信頼された CA の設定、JSON ファイルに必要なすべてのキー値のペアがある限り、JSON ファイルを使用して ZTDNS を有効にするなど、ZTDNS の構成を完了します。

**例:**

`C:\> netsh ztdns set settings json=ztdns_config.json`

**パラメーター：**

- **json** - すべての構成情報を含む JSON ファイルへのパス。

### netsh ztdns set state

ZTDNS サービスの状態を構成します。

**構文：**

```syntax
netsh ztdns set state [[enable=](yes|no|whenready)] [[audit=](yes|no)] [[localips=](allow|block)] [[hostsfile=](allow|block)] [[forwarder=](yes|no)] [[maxrecordage=]<integer>] [[svcnamerefreshtimeout=]<integer>] [[json=]<filename>]
```

**形容：** デバイス上の ZTDNS サービスの状態を構成します。

**例:**

`C:\> netsh ztdns set state enable=yes audit=no`

**パラメーター：**

- **enable** - ZTDNS を介した送信トラフィック フィルタリングを有効にします。 このパラメーターを `whenready` に設定すると、構成された証明書の正常なインストールなど、すべての前提条件が満たされると ZTDNS が有効になります。
- **audit** – ZTDNS で監査モードを有効にします。ログは送信トラフィックをブロックせずにフィルター処理されます。 既定値は、`no` です。
- **localips** – ローカル コンピューター アドレスへのトラフィックを許可します。 既定値は、`block` です。
- **hostsfile** - hosts ファイルで構成されたエントリを受け入れ、それらの宛先への送信トラフィックを許可します。 既定値は、`block` です。
- **フォワーダー** - **手記：** これはテスト パラメーターであり、機能はまだ使用する準備ができていません。 そのような情報を使用してはいけません。 準備ができたら、localhost はアプリケーション DNS クライアントによって行われた DNS クエリを受信し、ZTDNS を介して信頼された DNS サーバーに転送できるようにします。 既定値は、`no` です。
- **maxrecordage** - 信頼された DNS サーバーからの解決が成功した後、IP アドレスが許可リストに保持される最大時間 (秒単位)。 既定値は、`86400` です。
- **svcnamerefreshtimeout** - サービス名取得の各更新までの時間 (秒単位)。
- **json** - 構成を含む JSON ファイルへのパス。 存在する場合、このパラメーターは唯一のパラメーターである必要があります。

### netsh ztdns set trustedca

ZTDNS の信頼された証明機関を構成します

**構文：**

```syntax
netsh ztdns set trustedca [certhashes=]<A list of comma-separated hex strings> [[json=]<filename>]
```

**形容：** 証明書ハッシュを使用して、ZTDNS の信頼された証明機関を構成します。

**例:**

`C:\> netsh ztdns set trustedca certhashes=00112233445566778899aabbccddeeff00112233445566778899aabbccddeeff,11112233445566778899aabbccddeeff00112233445566778899aabbccddeeff`

**パラメーター：**

- **certhashes** - 小文字の 16 進形式の証明書発行者ハッシュ (SHA1 または SHA256) のコンマ区切りのリスト。
- **json** - 信頼できる CA の証明書ハッシュの一覧を含む JSON ファイルへのパス。 存在する場合、このパラメーターは唯一のパラメーターである必要があります。

### netsh ztdns show clientcert

ZTDNS のクライアント証明書の構成を表示します

**構文：**

```syntax
netsh ztdns show clientcert
```

**形容：** 信頼された DNS サーバーで認証するために ZTDNS クライアントによって使用されるクライアント証明書を表示します。

**例:**

`C:\> netsh ztdns show clientcert`

**パラメーター：** N/A

### netsh ztdns show exception

ZTDNS 用に構成された IP アドレスまたは範囲の例外を表示します。

**構文：**

```syntax
netsh ztdns show exception [[name=]<string>]
```

**形容：** ZTDNS 許可リストに追加された IP アドレスまたは範囲の例外を表示します。 ZTDNS は、信頼された DNS サーバーが解決しない場合でも、この IP アドレスまたは範囲への送信 IP ベースのパケットを許可します。

**例：** 例 1: 特定の IP アドレスまたは範囲例外の構成を表示する

`C:\> netsh ztdns show exception name=app_exception`

例 2: すべての IP アドレスまたは範囲例外の構成を表示する

`C:\> netsh ztdns show exception`

**パラメーター：**

- **name** - IP アドレスまたは範囲例外グループの名前。

### netsh ztdns show server

ZTDNS 用に構成されたすべての信頼済み DNS サーバーを表示します。

**構文：**

```syntax
netsh ztdns show server [[address=]<address>]
```

**形容：** ZTDNS 用に構成されたすべての信頼済み DNS サーバーと、使用されている暗号化された DNS プロトコル、ポート番号、DoH テンプレートまたはホスト名、優先順位などの構成情報を表示します。

**例：** 例 1: 特定の信頼された DNS サーバーの構成を表示する

`C:\> netsh ztdns show server address=192.0.2.1`

例 2: すべての信頼された DNS サーバーの構成を表示する

`C:\> netsh ztdns show server`

**パラメーター：**

- **address** – オプションで、特定の信頼された DNS サーバーの IP アドレスで構成を確認できます。

### netsh ztdns show settings

すべての ZTDNS 構成を JSON 形式で表示します。

**構文：**

```syntax
netsh ztdns show settings
```

**形容：** ZTDNS サービスの状態、クライアント証明書、信頼された CA、IP アドレスまたは範囲の例外、信頼された DNS サーバーなど、ZTDNS のすべての構成を JSON 形式で表示します。

**例:**

`C:\> netsh ztdns show settings`

**パラメーター：** N/A

### netsh ztdns show state

ZTDNS サービスの状態を表示します。

**構文：**

```syntax
netsh ztdns show state
```

**形容：** デバイス上の ZTDNS サービスの状態を表示します。

**例:**

`C:\> netsh ztdns show state`

**パラメーター：** N/A

### netsh ztdns show trustedca

ZTDNS 用に構成された信頼された証明機関を表示します。

**構文：**

```syntax
netsh ztdns show trustedca
```

**形容：** ZTDNS 用に構成された信頼された証明機関の SHA1 および SHA256 証明書ハッシュを表示します。

**例:**

`C:\> netsh ztdns show trustedca`

**パラメーター：** N/A

### netsh ztdns ヘルプ

ZTDNS コマンドのヘルプ ドキュメントを提供します。

**構文：**

```syntax
netsh ztdns <command> help
netsh ztdns <command> ?
```

**形容：** 特定の netsh ZTDNS コマンドの構文、パラメーター、または例に関する情報を取得するには、コマンド プロンプトにコマンドを入力し、 `help` または `?`します。

**例：** 例 1: netsh ztdns set state コマンドのヘルプ

`C:\> netsh ztdns set state help`

例 2: さまざまな netsh ztdns show コマンドに関するヘルプ

`C:\> netsh ztdns show ?`

**パラメーター：** N/A
<!-- /MSL-PAGE -->
