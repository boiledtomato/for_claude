# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 4)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 49

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-client-applications"} -->
## パブリックおよび機密のクライアント アプリ (MSAL) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications
- Summary: Microsoft Authentication Library (MSAL) でのパブリック クライアント アプリケーションと機密クライアント アプリケーションについて説明します。

Microsoft Authentication Library (MSAL) には、パブリック クライアントと機密クライアントの 2 種類のクライアントが定義されています。 クライアントは、ID プロバイダーによって割り当てられた一意識別子を持つソフトウェア エンティティです。 クライアントの種類は、承認サーバーで安全に認証する機能と、ID を提供する機密情報を保持して、アクセスのスコープ内でその情報がユーザーにアクセスされたり知られたりできないようにする機能によって区別されます。

| パブリック クライアント アプリ | 機密クライアント アプリ |
| --- | --- |
| [Image: デスクトップ アプリ] デスクトップ アプリ | [Image: Web アプリ] Web アプリ |
| [Image: ブラウザーレス API] ブラウザーレス API | [Image: ウェブAPI] ウェブAPI |
| [Image: モバイル アプリ] モバイル アプリ | [Image: デーモン/サービス] サービス/デーモン |

### パブリック クライアントと機密クライアントの認可

特定のクライアントの性質がパブリックであるか機密であるかを調べる場合、そのクライアントが認証サーバーに自身の ID を証明できるかどうかを評価します。 承認サーバーがアクセス トークンを発行するには、クライアントの ID を信頼できる必要があるため、これは重要です。

- **パブリック クライアント アプリケーション**はデスクトップなどのデバイス上で実行され、ブラウザーレス API、モバイル アプリ、クライアント側のブラウザー アプリなどがあります。 これらは、ユーザーに代わって Web API にアクセスできるだけであり、アプリケーション シークレットが安全に保持されるかどうかは信頼できません。 特定のアプリのソースまたはコンパイル済みバイトコードが、信頼されていないパーティによる読み取り、逆アセンブル、またはその他の方法での検査が可能な場所にいつでも送信される場合、それはパブリック クライアントです。 また、パブリック クライアントは、パブリック クライアント フローのみをサポートし、構成時のシークレットを保持できないため、クライアント シークレットを持つことはできません。
- **機密クライアント アプリケーション**はサーバー上で実行され、Web アプリ、Web API アプリ、サービス/デーモン アプリなどがあります。 これらはユーザーや攻撃者によるアクセスが難しいと考えられており、そのため、構成時のシークレットを適切に保持して、その ID の証拠をアサートすることができます。 クライアント ID は Web ブラウザーを介して公開されますが、シークレットはバック チャネルでのみ渡され、直接公開されることはありません。

### アプリの登録でパブリック クライアント フローを有効にする必要があるのはいつですか?

ビルドするクライアント アプリケーションの種類を決定すると、アプリの登録でパブリック クライアント フローを有効にするかどうかを決定できます。 既定では、ユーザーまたは開発者がパブリック クライアント アプリケーションをビルドし、次の OAuth 認可プロトコルまたは機能を使用していない限り、アプリの登録でパブリック クライアント フローを許可することを無効にする必要があります。

| OAuth 認可プロトコル/機能 | パブリック クライアント アプリケーションの種類 | 例/メモ |
| --- | --- | --- |
| [ネイティブ認証](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-native-authentication) | Microsoft Entra 外部 ID アプリケーションは、デザイン要素、ロゴの配置、レイアウトなど、ユーザー インターフェイスの完全なカスタマイズが必要で、一貫性のあるブランド化された外観が得られます。 | **注:** ネイティブ認証は、Microsoft Entra 外部 ID テナントでのアプリ登録でのみ使用できます。 [詳しくはこちらをご覧ください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-native-authentication) |
| [デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-device-code) | スマート テレビ、IoT デバイス、プリンターなど、入力に制約のあるデバイスで実行されるアプリケーション |  |
| [リソース所有者のパスワード資格情報のフロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc) | ユーザーを Entra でホストされているログイン Web サイトにリダイレクトし、Entra に安全な方法でユーザー パスワードを処理させる代わりに、ユーザーが直接入力するパスワードを処理するアプリケーション。 | **ROPC フローは使用しないことをお勧めします**。 ほとんどのシナリオでは、承認コード フローなどのより安全な代替手段が使用でき、推奨されます。 |
| [Windows 統合認証フロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/integrated-windows-authentication) | Web アカウント マネージャーではなく Windows 統合認証フローを使用して、Windows 上、または Windows ドメイン (Microsoft Entra ID または Microsoft Entra ID 参加済み) に接続されているコンピューター上で実行されている、デスクトップ アプリケーションまたはモバイル アプリケーション | ユーザーが Microsoft Entra 資格情報を使用して Windows PC システムにサインインした後は、自動的にサインインするようになっているデスクトップ アプリケーションまたはモバイル アプリケーション |

#### ID を証明する上でのシークレットとその重要性

以下に、クライアントが承認サーバーに対して自身の ID を証明する方法の例をいくつか示します。

- **Azure リソースのマネージド ID** - アプリのみの認証シナリオの場合、Azure 上に構築するアプリケーションおよびサービスの開発者には、シークレットの管理、ローテーション、保護をプラットフォーム自体にオフロードするオプションがあります。 マネージド ID を使用すると、ID は Azure リソースと共に提供および削除され、[全体管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)を含め誰も、基になる資格情報にアクセスすることはできません。 マネージド ID を使用すると、機密漏洩のリスクを防ぎ、プロバイダーにセキュリティへの対処を任せることができます。
- **クライアント ID とシークレット** - このパターンでは、クライアントの登録時に承認サーバーによって値のペアが生成されます。 クライアント ID はアプリケーションを識別するパブリック値であり、クライアント シークレットはアプリケーションの ID を証明するために使用される機密値です。
- **証明書の所有の証明** - [X.509](https://learn.microsoft.com/ja-jp/azure/iot-hub/reference-x509-certificates) などの標準を含む公開キー基盤 (PKI) は、インターネット上での安全な通信を可能にし、インターネット プライバシーのバックボーンを形成する基本的なテクノロジです。 PKI は、オンライン通信に関与するパーティの ID を確認するデジタル証明書を発行するために使用され、Web トラフィックのセキュリティ保護に広く使用されている HTTPS などのプロトコルを強化するための基盤となるテクノロジです。 同様に、証明書を使用すると、サービス間の相互認証を有効にして、Azure でのサービス間 (S2S) 通信をセキュリティで保護できます。 このためには、各サービスがその ID を証明する手段として証明書を他のサービスに提示する必要があります。
- **署名付きアサーションの提示** - 署名付きアサーションをワークロード ID フェデレーションで使用すると、信頼されたサード パーティの ID プロバイダー トークンを Microsoft ID プラットフォームと交換して、Microsoft Entra で保護されたリソースを呼び出すためのアクセス トークンを取得できます。 ワークロード ID フェデレーションを使用すると、Azure Kubernetes Service、アマゾン ウェブ サービス EKS、GitHub Actions など、さまざまなフェデレーション シナリオを有効にすることができます。

### クライアントの ID を証明することが重要な場合

機密データやリソースへのアクセスを許可する前に、クライアント アプリケーションの信頼性と承認の両方を検証する必要がある場合、クライアント ID を証明することが重要になります。 次に例をいくつか示します。

- **API アクセスの制御** - 測定される (たとえば、従量制課金など) API がある場合、または機密データやリソースを公開する場合、アクセスを許可する前にクライアントの ID を確認します。 たとえば、これは、確実に承認されたアプリケーションのみが API にアクセスできるようにする場合、および従量制課金 API の使用に対して適切な顧客に確実に課金されるようにする場合に重要です。
- **アプリの偽装からのユーザー保護** - サービスにデプロイされ、機密データやサービスにアクセスするユーザー向けアプリケーション (バックエンド駆動型 Web アプリなど) がある場合、クライアント シークレットを使用して、そのアプリケーションで使用されるリソースを保護すると、不正なアクターが正規のクライアントを偽装してユーザーをフィッシングしたり、データや不正アクセスを流出させたりするのを防ぐことができます。
- **S2S 通信** - 相互に通信する必要がある複数のバックエンド サービス (ダウンストリーム API など) がある場合は、各サービスの ID を確認して、その機能を実行するために必要なリソースに対してのみアクセスが許可されていることを確認できます。

一般に、ユーザーとは関係なく、またはユーザーに加えて、クライアントを認証および承認する必要がある場合、クライアント ID を証明することが重要になります。

### 機密クライアント: シークレットを管理するためのベスト プラクティス

**マネージド ID を使用してデプロイとセキュリティを簡略化する** - [マネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) を使用すると、Microsoft Entra 認証をサポートするリソースに接続するときにアプリケーションで使用される Microsoft Entra ID のマネージド ID が自動的に提供されます。 アプリケーションでは、マネージド ID を使用して Microsoft Entra ID アプリ専用トークンを取得でき、資格情報を管理する必要はありません。 これにより、セキュリティと回復性を高めながら、シークレット管理に伴う複雑さの多くを取り除くことができます。 マネージド ID を使用している場合は、次のベスト プラクティスのすべてではないとしてもほとんどが、既に対応されています。

**セキュリティで保護されたストレージを使用する** - [Key Vault](https://azure.microsoft.com/products/key-vault/) や[暗号化された構成ファイル](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/process/set-secret-variables)など、セキュリティで保護された場所にクライアント シークレットを格納します。 クライアント シークレットをプレーンテキストで格納したり、バージョン管理システムにチェックイン済みファイルとして格納したりしないようにしてください。

**アクセスを制限する** - クライアント シークレットへのアクセスを、承認された担当者のみに制限します。 クライアント シークレットへのアクセスを、運用業務を履行するために必要とするユーザーのみに制限するには、[ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/overview)を使用します。

**クライアント シークレットをローテーションする** - 必要に応じて、またはスケジュールに基づいて[クライアント シークレットをローテーションする](https://learn.microsoft.com/ja-jp/azure/key-vault/keys/how-to-configure-key-rotation)と、不正アクセスを取得するために侵害されたシークレットが使用されるリスクを最小限に抑えることができます。 適用する場合、提案されるキーの使用継続期間は、使用される暗号アルゴリズムの強度、または標準への準拠や規制コンプライアンス プラクティスによる影響を受けます。

**長いシークレットと強力な暗号化を使用する** - 前のポイントと密接に関連しますが、転送中 (ネットワーク上) と保存時 (ディスク上) の両方のデータに強力な暗号化アルゴリズムを使用すると、エントロピーの高いシークレットがブルート フォース攻撃を受ける可能性が確実に低くなります。 AES-128 (以上) などのアルゴリズムは保存データの保護に役立ち、RSA-2048 (以上) は転送中のデータの効率的な保護に役立ちます。 サイバーセキュリティは進化し続ける性質があるため、セキュリティの専門家に相談し、アルゴリズムの選択を定期的に見直すことが常にベスト プラクティスです。

**シークレットのハードコーディングを回避する** - クライアント シークレットをソース コードにハードコーディングしないでください。 シークレットをソース コードに含めないようにすると、不正なアクターがソース コードにアクセスする価値を最小限に抑えることができます。 また、このようなシークレットが、安全ではないリポジトリに誤ってプッシュされたり、ソースにアクセスできるがシークレットにはアクセスできないプロジェクトの共同作成者が使用できるようになったりするのを防ぐこともできます。

**リポジトリでシークレットの漏えいを監視する** - 残念ながら、ソース コードを扱うときに不正なチェックインが発生するのは事実です。 Git の事前コミット フックは、誤ったチェックインを防ぐための推奨される方法ですが、監視の代わりにもなる方法ではありません。 リポジトリの自動監視を使用すると、漏洩したシークレットを特定でき、侵害された資格情報をローテーションする計画があれば、セキュリティ インシデントの削減に役立ちます。

**不審なアクティビティを監視する** - クライアント シークレット関連の不審なアクティビティに関する [Monitor](https://learn.microsoft.com/ja-jp/azure/azure-monitor) ログと監査証跡。 可能な場合、自動化されたアラートと応答プロセスを使用して担当者に通知し、クライアント シークレットに関連する異常なアクティビティに対するコンティンジェンシーを定義します。

**クライアントの秘密を念頭に置いてアプリケーションを設計する** - セキュリティ モデルの強度は、チェーン内の最も弱いリンクと同じくらいです。 クライアント シークレット データがパブリック クライアントに移動されると、機密クライアントの偽装が可能になるおそれがあるため、[セキュリティ資格情報またはセキュリティ トークンを機密クライアントからパブリック クライアントに転送しないでください](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow#protocol-diagram)。

**信頼できるソースの最新のライブラリと SDK を使用する** - Microsoft ID プラットフォームは、アプリケーションの安全性を維持しながら生産性を向上するように設計されたさまざまなクライアント SDK、サーバー SDK、ミドルウェアを提供します。 [Microsoft.Identity.Web](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/microsoft-identity-web) を使用すると、Microsoft ID プラットフォーム上の Web アプリと API に対する認証と承認の追加が簡略化されます。 依存関係を常に最新の状態に保つと、アプリケーションとサービスがセキュリティに関する最新のイノベーションと更新の恩恵を受けることができます。

### クライアントの種類と機能の比較

パブリック クライアント アプリと機密クライアント アプリの共通点および相違点をいくつか以下に示します。

- どちらの種類のアプリもユーザー トークン キャッシュを保持し、トークンをサイレントに取得できます (トークンがキャッシュに存在する場合)。 機密クライアント アプリには、アプリ自体によって取得されたトークン用のアプリ トークン キャッシュもあります。
- どちらの種類のアプリでも、ユーザー アカウントの管理、ユーザー トークン キャッシュからのアカウントの取得、識別子からのアカウントの取得、またはアカウントの削除を行うことができます。
- MSAL では、パグリック クライアント アプリには、個別の認証フローを通じてトークンを取得するための 4 つの方法があります。 機密クライアント アプリには、トークンを取得する方法は 3 つのみで、ID プロバイダーの承認エンドポイントの URL を計算するための方法が 1 つあります。 "クライアント ID" は、アプリケーションの構築時に 1 回渡され、アプリでトークンを取得するときに再度渡す必要はありません。 詳細については、[トークンの取得](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-acquire-cache-tokens)に関するページを参照してください。

パブリック クライアントは、保護されたリソースへのユーザー委任アクセスを有効にするのに役立ちますが、独自のアプリケーション ID を証明することはできません。 一方、機密クライアントはユーザーとアプリケーションの両方の認証と承認を実行でき、シークレットがパブリック クライアントや他のサード パーティと共有されないようにセキュリティを念頭に置いてビルドする必要があります。

S2S 通信などの場合、マネージド ID などのインフラストラクチャは、サービスの開発とデプロイを簡略化し、シークレット管理に通常伴う複雑さの多くを取り除くのに大いに役立ちます。 マネージド ID を使用できない場合は、シークレットをセキュリティで保護し、シークレット関連のセキュリティ インシデントに対応するためのポリシー、予防措置、コンティンジェンシーを設定することが重要です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-compare-msal-js-and-adal-js"} -->
## JavaScript アプリケーションを ADAL.js から MSAL.js に移行する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-compare-msal-js-and-adal-js
- Summary: Active Directory認証ライブラリ (ADAL) ではなく、認証と承認に Microsoft Authentication Library (MSAL) を使用するように既存の JavaScript アプリケーションを更新する方法。

[Microsoft Authentication Library for JavaScript](https://github.com/AzureAD/microsoft-authentication-library-for-js) (MSAL.js, `msal-browser`) 2.x は、Microsoft ID プラットフォーム上の JavaScript アプリケーションで使用することをお勧めする認証ライブラリです。 この記事では、ADAL.js を使用しているアプリを MSAL.js 2.x に移行するために必要な変更について説明します。

注記

MSAL.js 1.x ではなく MSAL.js 2.x を強くお勧めします。 認証コードの付与フローがより安全になり、サードパーティーの Cookie をブロックするために Safari などのブラウザーに実装されているプライバシー対策に関係なく、シングルページ アプリケーションが良好なユーザー エクスペリエンスを維持できるなどの利点があります。

### 前提条件

- アプリ登録ポータルで **Platform** / **Reply URL Type** を **シングルページ アプリケーション** に設定する必要があります ( **Web** など、アプリ登録に他のプラットフォームが追加されている場合は、リダイレクト URI が重複しないようにする必要があります。参照: [リダイレクト URI の制限](https://learn.microsoft.com/ja-jp/entra/identity-platform/reply-url))
- ES6 機能 (例えば、promises) に対して [polyfills](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-use-ie-browser) を指定し、**Internet Explorer** でアプリを実行する必要があります。MSAL.js がこれらの機能に依存しているためです。
- Microsoft Entra アプリを [v2 エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-overview) に移行していない場合は>

### MSAL をインストールしてインポートする

MSAL.js 2.x のライブラリをインストールするには 2 つの方法があります。

#### npm経由

```console
npm install @azure/msal-browser
```

この場合、お使いのモジュール システムに応じて、次のようにインポートします。

```javascript
import * as msal from "@azure/msal-browser"; // ESM

const msal = require('@azure/msal-browser'); // CommonJS
```

#### CDN 経由:

HTML ドキュメントのヘッダー セクションにスクリプトを読み込みます。

```html
<!DOCTYPE html>
<html>
  <head>
    <script type="text/javascript" src="https://alcdn.msauth.net/browser/2.14.2/js/msal-browser.min.js"></script>
  </head>
</html>
```

CDN を使用する場合の代替 CDN リンクとベスト プラクティスについては、「[CDN の使用状況](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/cdn-usage.md)」を参照してください。

### MSAL の初期化

ADAL.jsでは、 [AuthenticationContext](https://github.com/AzureAD/azure-activedirectory-library-for-js/wiki/Config-authentication-context#authenticationcontext) クラスをインスタンス化し、認証を実現するために使用できるメソッド (`login`、 `acquireTokenPopup` など) を公開します。 このオブジェクトは、アプリケーションから承認サーバーや ID プロバイダーへの接続を表すものです。 初期化時に必須のパラメーターは **clientId** のみです。

```javascript
window.config = {
  clientId: "YOUR_CLIENT_ID"
};

var authContext = new AuthenticationContext(config);
```

MSAL.jsでは、代わりに [PublicClientApplication](https://azuread.github.io/microsoft-authentication-library-for-js/ref/classes/_azure_msal_node.PublicClientApplication.html) クラスをインスタンス化します。 ADAL.jsと同様に、コンストラクターは少なくとも  パラメーターを含む`clientId`を受け取ります。 詳細については、「[MSAL.jsを初期化する](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/initialization.md)」を参照してください。

```javascript
const msalConfig = {
  auth: {
      clientId: 'YOUR_CLIENT_ID'
  }
};

const msalInstance = new msal.PublicClientApplication(msalConfig);
```

ADAL.js と MSAL.jsの両方で、指定しない場合、機関 URI は既定で `https://login.microsoftonline.com/common` されます。

注記

v2.0 で `https://login.microsoftonline.com/common` 機関を使用する場合、ユーザーは任意のMicrosoft Entra組織または個人の Microsoft アカウント (MSA) でサインインできるようになります。 MSAL.jsでは、ログインを任意のMicrosoft Entra アカウント (ADAL.jsと同じ動作) に制限する場合は、代わりに `https://login.microsoftonline.com/organizations` を使用します。

### MSAL を構成する

[AuthenticationContext](https://github.com/AzureAD/azure-activedirectory-library-for-js/wiki/Config-authentication-context) の初期化時に使用される [ADAL.jsの構成オプション](https://github.com/AzureAD/azure-activedirectory-library-for-js/wiki/Config-authentication-context#authenticationcontext)の一部は、MSAL.jsでは非推奨ですが、いくつかの新しいオプションが導入されています。 [使用可能なオプションの完全な一覧を](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/configuration.md)参照してください。 重要なのは、 `clientId`を除くこれらのオプションの多くは、トークンの取得中にオーバーライドできるため、 *要求ごとに* 設定できます。 たとえば、トークンの取得時に初期化時に設定した機関 URI とは異なる **機関 URI** または **リダイレクト URI を** 使用できます。

さらに、構成オプションでログイン エクスペリエンス (ポップアップ ウィンドウを使用するか、ページをリダイレクトするかなど) を指定する必要もなくなりました。 代わりに、`MSAL.js`は、`loginPopup` インスタンスを介して`loginRedirect`メソッドと`PublicClientApplication` メソッドを公開します。

### ログの有効化

ADAL.js の場合、コード内の任意の場所でログを別途構成します。

```javascript
window.config = {
  clientId: "YOUR_CLIENT_ID"
};

var authContext = new AuthenticationContext(config);

var Logging = {
  level: 3,
  log: function (message) {
      console.log(message);
  },
  piiLoggingEnabled: false
};

authContext.log(Logging)
```

MSAL.jsでは、ログは構成オプションの一部であり、 `PublicClientApplication`の初期化中に作成されます。

```javascript
const msalConfig = {
  auth: {
      // authentication related parameters
  },
  cache: {
      // cache related parameters
  },
  system: {
      loggerOptions: {
          loggerCallback(loglevel, message, containsPii) {
              console.log(message);
          },
          piiLoggingEnabled: false,
          logLevel: msal.LogLevel.Verbose,
      }
  }
}

const msalInstance = new msal.PublicClientApplication(msalConfig);
```

### MSAL API に切り替える

ADAL.js の一部のパブリック メソッドには、MSAL.js に同等のものがあります。

| ADAL | MSAL | メモ |
| --- | --- | --- |
| `acquireToken` | `acquireTokenSilent` | 名前が変更され、 [アカウント](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_common.html#accountinfo) オブジェクトが必要になりました |
| `acquireTokenPopup` | `acquireTokenPopup` | 非同期になり、Promise が返されるようになりました |
| `acquireTokenRedirect` | `acquireTokenRedirect` | 非同期になり、Promise が返されるようになりました |
| `handleWindowCallback` | `handleRedirectPromise` | リダイレクト機能を使用する場合に必要です |
| `getCachedUser` | `getAllAccounts` | 名前が変更され、アカウントの配列が返されるようになりました。 |

その他のものは非推奨になりましたが、MSAL.js に新しいメソッドが用意されています。

| ADAL | MSAL | メモ |
| --- | --- | --- |
| `login` | 該当なし | 非推奨になりました。 `loginPopup`または`loginRedirect`を使用する |
| `logOut` | 該当なし | 非推奨になりました。 `logoutPopup`または`logoutRedirect`を使用する |
| 該当なし | `loginPopup` |  |
| 該当なし | `loginRedirect` |  |
| 該当なし | `logoutPopup` |  |
| 該当なし | `logoutRedirect` |  |
| 該当なし | `getAccountByHomeId` | ホーム ID (oid + テナント ID) を使用してアカウントをフィルター処理します |
| 該当なし | `getAccountLocalId` | ローカル ID を使用してアカウントをフィルター処理します (ADFS に役立ちます) |
| 該当なし | `getAccountUsername` | ユーザー名を使用してアカウントをフィルター処理します (存在する場合) |

さらに、MSAL.js は ADAL.js とは異なり、TypeScript で実装されているため、プロジェクトで使用できるさまざまな型とインターフェイスが公開されています。 詳細については、 [MSAL.js API リファレンス](https://azuread.github.io/microsoft-authentication-library-for-js/ref/) を参照してください。

### リソースの代わりにスコープを使用する

Azure Active Directory v1.0 と 2.0 エンドポイントの重要な違いは、リソースへのアクセス方法です。 **v1.0** エンドポイントで ADAL.js を使用する場合は、まずアプリ登録ポータルにアクセス許可を登録し、次に示すようにリソース (Microsoft Graph など) のアクセス トークンを要求します。

```javascript
authContext.acquireTokenRedirect("https://graph.microsoft.com", function (error, token) {
  // do something with the access token
});
```

MSAL.js では **、v2.0** エンドポイントのみがサポートされます。 **v2.0** エンドポイントでは、*スコープ中心の*モデルを使用してリソースにアクセスします。 したがって、リソースのアクセス トークンを要求するときは、そのリソースのスコープも指定する必要があります。

```javascript
msalInstance.acquireTokenRedirect({
  scopes: ["https://graph.microsoft.com/User.Read"]
});
```

スコープ中心モデルの利点の 1 つは、動的スコープを使用 *できることです*。 v1.0 エンドポイントを使用してアプリケーションをビルドする場合、ユーザーがログイン時に同意するためにアプリケーションに必要なアクセス許可の完全なセット ( *静的スコープ*と呼ばれます) を登録する必要があります。 v2.0 では、スコープ パラメーターを使用して、必要な時点でアクセス許可を要求できます (そのため、 *動的スコープ*)。 これにより、ユーザーはスコープに **増分同意** を提供できます。 最初ユーザーにはアプリケーションへのサインインだけを行わせ、どのような種類のアクセスも必要としない場合、そうすることができます。 その後、ユーザーの予定表を読み取る機能が必要になった場合は、acquireToken メソッドで予定表のスコープを要求してユーザーの同意を得ることができます。 詳細については、「[リソースとスコープ](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/resources-and-scopes.md)」を参照してください。

### コールバックの代わりに promise を使用する

ADAL.js では、認証が成功し、応答が取得された後に、すべての操作にコールバックが使用されます。

```javascript
authContext.acquireTokenPopup(resource, extraQueryParameter, claims, function (error, token) {
  // do something with the access token
});
```

MSAL.js では、Promise が代わりに使用されます。

```javascript
msalInstance.acquireTokenPopup({
      scopes: ["User.Read"] // shorthand for https://graph.microsoft.com/User.Read
  }).then((response) => {
      // do something with the auth response
  }).catch((error) => {
      // handle errors
  });
```

ES8 に付属する **async/await** 構文を使用することもできます。

```javascript
const getAccessToken = async() => {
  try {
      const authResponse = await msalInstance.acquireTokenPopup({
          scopes: ["User.Read"]
      });
  } catch (error) {
      // handle errors
  }
}
```

### トークンのキャッシュと取得

ADAL.jsと同様に、MSAL.js は [、Web Storage API](https://developer.mozilla.org/docs/Web/API/Web_Storage_API) を使用して、トークンやその他の認証成果物をブラウザー ストレージにキャッシュします。 `sessionStorage` オプション (構成を参照) を使用することをお勧めします。ユーザーが取得したトークンを格納する方が安全ですが、`localStorage`ではタブとユーザー セッション間で[シングル サインオン](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-sso)が提供されるためです。

重要な点は、キャッシュに直接アクセスすることは想定されていないということです。 その代わり、適切な MSAL.js の API を使用して、アクセス トークンやユーザー アカウントなどの認証成果物を取得する必要があります。

### 更新トークンを使用してトークンを更新する

ADAL.js は、セキュリティ上の理由から更新トークンを返さない [OAuth 2.0 暗黙的フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow)を使用します (更新トークンの有効期間はアクセス トークンよりも長いため、悪意のあるアクターの手では危険です)。 そのため、ADAL.js の場合、ユーザーが何度も認証を求められないように、トークンの更新に非表示のフレームが使用されています。

PKCE をサポートする認証コード フローの場合、MSAL.js 2.x を使用するアプリは、ID トークンとアクセス トークンと共に更新トークンを受け取ります。更新にこれを使用することができます。 更新トークンの使用方法は抽象化されており、開発者がそれに関するロジックを構築することは想定されていません。 その代わり、更新トークンを使用したトークンの更新は、MSAL によって自動的に管理されます。 ADAL.js を使用した以前のトークン キャッシュは MSAL.js に転送できません。これは、トークン キャッシュのスキーマが変更され、ADAL.js で使用されているスキーマとは互換性がないためです。

### エラーと例外を処理する

MSAL.jsを使用する場合、発生する可能性がある最も一般的なエラーの種類は、 `interaction_in_progress` エラーです。 このエラーは、別の対話型 API が呼び出し中であるときに、対話型 API (`loginPopup`、`loginRedirect`、`acquireTokenPopup`、`acquireTokenRedirect`) を呼び出そうとするとスローされます。 `login*` API と `acquireToken*` API は*非同期*であるため、別の約束を呼び出す前に、結果として得られる約束が解決されていることを確認する必要があります。

もう 1 つの一般的なエラーは `interaction_required`です。 多くの場合、このエラーは対話型トークン取得のプロンプトを開始するだけで解決されます。 たとえば、アクセスしようとしている Web API に [条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview) ポリシーが設定されている場合、ユーザーは [多要素認証 (MFA)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks) を実行する必要があります。 その場合、`interaction_required`または`acquireTokenPopup`をトリガーして`acquireTokenRedirect`エラーを処理すると、ユーザーに MFA の入力を求められます。これにより、ユーザーはそのエラーをフルフィルできるようになります。

さらに、発生する可能性があるもう 1 つの一般的なエラーは `consent_required`です。これは、保護されたリソースのアクセス トークンを取得するために必要なアクセス許可がユーザーによって同意されていない場合に発生します。 `interaction_required`と同様に、`consent_required` エラーの解決策は、多くの場合、`acquireTokenPopup`または`acquireTokenRedirect`を使用して、対話型のトークン取得プロンプトを開始します。

詳細については、以下を参照してください。 [一般的な MSAL.js エラーとその処理方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-error-handling-js)

### イベント API を使用する

MSAL.js (&gt;=v2.4) には、アプリで使用できるイベント API が導入されています。 これらのイベントは、認証プロセスと、その時点で MSAL によって実行されていることに関連しており、UI の更新、エラー メッセージの表示、何らかの対話が進行中かどうかの確認などに使用できます。 たとえば、次のイベント コールバックは、何らかの理由でログイン処理が失敗したときに呼び出されます。

```javascript
const callbackId = msalInstance.addEventCallback((message) => {
  // Update UI or interact with EventMessage here
  if (message.eventType === EventType.LOGIN_FAILURE) {
      if (message.error instanceof AuthError) {
          // Do something with the error
      }
    }
});
```

パフォーマンスのためには、イベント コールバックが不要になったら登録を解除することが重要です。 詳細については、「 [MSAL.js イベント API](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/events.md)」を参照してください。

### 複数のアカウントを処理する

ADAL.js には、現在認証されているエンティティを表す *ユーザー* の概念があります。 MSAL.jsは、ユーザーに複数のアカウントが関連付けられる可能性があることから、「ユーザー」を「アカウント」に置き換えています。 これは、複数のアカウントを管理し、適切なアカウントを選択する必要があることも意味します。 次のスニペットは、このプロセスを表しています。

```javascript
let homeAccountId = null; // Initialize global accountId (can also be localAccountId or username) used for account lookup later, ideally stored in app state

// This callback is passed into `acquireTokenPopup` and `acquireTokenRedirect` to handle the interactive auth response
function handleResponse(resp) {
  if (resp !== null) {
      homeAccountId = resp.account.homeAccountId; // alternatively: resp.account.homeAccountId or resp.account.username
  } else {
      const currentAccounts = myMSALObj.getAllAccounts();
      if (currentAccounts.length < 1) { // No cached accounts
          return;
      } else if (currentAccounts.length > 1) { // Multiple account scenario
          // Add account selection logic here
      } else if (currentAccounts.length === 1) {
          homeAccountId = currentAccounts[0].homeAccountId; // Single account scenario
      }
  }
}
```

詳細については、「[MSAL.jsのアカウント](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/accounts.md)」を参照してください。

### ラッパー ライブラリを使用する

Angular フレームワークと React フレームワーク用に開発している場合は、 [それぞれ MSAL Angular v2](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-angular) と [MSAL React](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-react) を使用できます。 これらのラッパーにより、MSAL.js と同じパブリック API が公開されています。さらに、フレームワーク固有のメソッドやコンポーネントが用意されているので、認証とトークンの取得プロセスを効率化することができます。

### アプリを実行する

変更が完了したら、アプリを実行し、認証シナリオをテストします。

```console
npm start
```

### 例: ADAL.js と MSAL.js の対比を使用した SPA のセキュリティ保護

次のスニペットは、Microsoft Identity プラットフォームを使用してユーザーを認証し、Microsoft Graph のアクセス トークンを取得するシングルページアプリケーションに必要な最小限のコードを示しており、まず ADAL.js を使用し、次に MSAL.js に移行する方法を示しています。

| ADAL.js の使用 | MSAL.js の使用 |
| --- | --- |
| ```html<br><br><head><br>    <meta charset="UTF-8"><br>    <meta http-equiv="X-UA-Compatible" content="IE=edge"><br>    <meta name="viewport" content="width=device-width, initial-scale=1.0"><br>    <script type="text/javascript" src="https://alcdn.msauth.net/lib/1.0.18/js/adal.min.js"></script><br></head><br><br><body><br>    <div><br>        <p id="welcomeMessage" style="visibility: hidden;"></p><br>        <button id="loginButton">Login</button><br>        <button id="logoutButton" style="visibility: hidden;">Logout</button><br>        <button id="tokenButton" style="visibility: hidden;">Get Token</button><br>    </div><br>    <script><br>        // DOM elements to work with<br>        var welcomeMessage = document.getElementById("welcomeMessage");<br>        var loginButton = document.getElementById("loginButton");<br>        var logoutButton = document.getElementById("logoutButton");<br>        var tokenButton = document.getElementById("tokenButton");<br><br>        // if user is logged in, update the UI<br>        function updateUI(user) {<br>            if (!user) {<br>                return;<br>            }<br><br>            welcomeMessage.innerHTML = 'Hello ' + user.profile.upn + '!';<br>            welcomeMessage.style.visibility = "visible";<br>            logoutButton.style.visibility = "visible";<br>            tokenButton.style.visibility = "visible";<br>            loginButton.style.visibility = "hidden";<br>        };<br><br>        // attach logger configuration to window<br>        window.Logging = {<br>            piiLoggingEnabled: false,<br>            level: 3,<br>            log: function (message) {<br>                console.log(message);<br>            }<br>        };<br><br>        // ADAL configuration<br>        var adalConfig = {<br>            instance: 'https://login.microsoftonline.com/',<br>            clientId: "ENTER_CLIENT_ID_HERE",<br>            tenant: "ENTER_TENANT_ID_HERE",<br>            redirectUri: "ENTER_REDIRECT_URI_HERE",<br>            cacheLocation: "sessionStorage",<br>            popUp: true,<br>            callback: function (errorDesc, token, error, tokenType) {<br>                if (error) {<br>                    console.log(error, errorDesc);<br>                } else {<br>                    updateUI(authContext.getCachedUser());<br>                }<br>            }<br>        };<br><br>        // instantiate ADAL client object<br>        var authContext = new AuthenticationContext(adalConfig);<br><br>        // handle redirect response or check for cached user<br>        if (authContext.isCallback(window.location.hash)) {<br>            authContext.handleWindowCallback();<br>        } else {<br>            updateUI(authContext.getCachedUser());<br>        }<br><br>        // attach event handlers to button clicks<br>        loginButton.addEventListener('click', function () {<br>            authContext.login();<br>        });<br><br>        logoutButton.addEventListener('click', function () {<br>            authContext.logOut();<br>        });<br><br>        tokenButton.addEventListener('click', () => {<br>            authContext.acquireToken(<br>                "https://graph.microsoft.com",<br>                function (errorDesc, token, error) {<br>                    if (error) {<br>                        console.log(error, errorDesc);<br><br>                        authContext.acquireTokenPopup(<br>                            "https://graph.microsoft.com",<br>                            null, // extraQueryParameters<br>                            null, // claims<br>                            function (errorDesc, token, error) {<br>                                if (error) {<br>                                    console.log(error, errorDesc);<br>                                } else {<br>                                    console.log(token);<br>                                }<br>                            }<br>                        );<br>                    } else {<br>                        console.log(token);<br>                    }<br>                }<br>            );<br>        });<br>    </script><br></body><br><br></html><br><br>``` | ```html<br><br><head><br>    <meta charset="UTF-8"><br>    <meta http-equiv="X-UA-Compatible" content="IE=edge"><br>    <meta name="viewport" content="width=device-width, initial-scale=1.0"><br>    <script type="text/javascript" src="https://alcdn.msauth.net/browser/2.34.0/js/msal-browser.min.js"></script><br></head><br><br><body><br>    <div><br>        <p id="welcomeMessage" style="visibility: hidden;"></p><br>        <button id="loginButton">Login</button><br>        <button id="logoutButton" style="visibility: hidden;">Logout</button><br>        <button id="tokenButton" style="visibility: hidden;">Get Token</button><br>    </div><br>    <script><br>        // DOM elements to work with<br>        const welcomeMessage = document.getElementById("welcomeMessage");<br>        const loginButton = document.getElementById("loginButton");<br>        const logoutButton = document.getElementById("logoutButton");<br>        const tokenButton = document.getElementById("tokenButton");<br><br>        // if user is logged in, update the UI<br>        const updateUI = (account) => {<br>            if (!account) {<br>                return;<br>            }<br><br>            welcomeMessage.innerHTML = `Hello ${account.username}!`;<br>            welcomeMessage.style.visibility = "visible";<br>            logoutButton.style.visibility = "visible";<br>            tokenButton.style.visibility = "visible";<br>            loginButton.style.visibility = "hidden";<br>        };<br><br>        // MSAL configuration<br>        const msalConfig = {<br>            auth: {<br>                clientId: "ENTER_CLIENT_ID_HERE",<br>                authority: "https://login.microsoftonline.com/ENTER_TENANT_ID_HERE",<br>                redirectUri: "ENTER_REDIRECT_URI_HERE",<br>            },<br>            cache: {<br>                cacheLocation: "sessionStorage"<br>            },<br>            system: {<br>                loggerOptions: {<br>                    loggerCallback(loglevel, message, containsPii) {<br>                        console.log(message);<br>                    },<br>                    piiLoggingEnabled: false,<br>                    logLevel: msal.LogLevel.Verbose,<br>                }<br>            }<br>        };<br><br>        // instantiate MSAL client object<br>        const pca = new msal.PublicClientApplication(msalConfig);<br><br>        // handle redirect response or check for cached user<br>        pca.handleRedirectPromise().then((response) => {<br>            if (response) {<br>                pca.setActiveAccount(response.account);<br>                updateUI(response.account);<br>            } else {<br>                const account = pca.getAllAccounts()[0];<br>                updateUI(account);<br>            }<br>        }).catch((error) => {<br>            console.log(error);<br>        });<br><br>        // attach event handlers to button clicks<br>        loginButton.addEventListener('click', () => {<br>            pca.loginPopup().then((response) => {<br>                pca.setActiveAccount(response.account);<br>                updateUI(response.account);<br>            })<br>        });<br><br>        logoutButton.addEventListener('click', () => {<br>            pca.logoutPopup().then((response) => {<br>                window.location.reload();<br>            });<br>        });<br><br>        tokenButton.addEventListener('click', () => {<br>            const account = pca.getActiveAccount();<br><br>            pca.acquireTokenSilent({<br>                account: account,<br>                scopes: ["User.Read"]<br>            }).then((response) => {<br>                console.log(response);<br>            }).catch((error) => {<br>                if (error instanceof msal.InteractionRequiredAuthError) {<br>                    pca.acquireTokenPopup({<br>                        scopes: ["User.Read"]<br>                    }).then((response) => {<br>                        console.log(response);<br>                    });<br>                }<br><br>                console.log(error);<br>            });<br>        });<br>    </script><br></body><br><br></html><br><br>``` |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-error-handling-js"} -->
## MSAL.js におけるエラーと例外の処理 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-error-handling-js
- Summary: MSAL.js アプリケーションで、エラーと例外、条件付きアクセス、クレーム チャレンジ、再試行を処理する方法について説明します。

この記事では、さまざまな種類のエラーの概要と、一般的なサインイン エラーを処理するための推奨事項を提供します。

### MSAL のエラー処理の基本

Microsoft Authentication Library (MSAL) での例外は、エンド ユーザーに表示するためのものではなく、アプリ開発者がトラブルシューティングに使うことが意図されています。 例外のメッセージはローカライズされていません。

例外やエラーを処理するときは、例外の種類自体とエラー コードを使って、例外を区別できます。 エラー コードの一覧については、「[Microsoft Entra 認証と認可のエラー コード](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes)」をご覧ください。

サインイン中に、同意、条件付きアクセス (MFA、デバイス管理、場所に基づく制限)、トークンの発行と引き換え、ユーザー プロパティに関するエラーが発生することがあります。

次のセクションでは、アプリのエラー処理の詳細について詳しく説明します。

### MSAL.js でのエラー処理

MSAL.js には、さまざまな種類の一般的エラーを抽象化して分類するエラー オブジェクトが用意されています。 エラーを適切に処理するために、エラー メッセージなど、エラーの特定の詳細にアクセスするためのインターフェイスも提供されています。

#### エラー オブジェクト

```javascript
export class AuthError extends Error {
    // This is a short code describing the error
    errorCode: string;
    // This is a descriptive string of the error,
    // and may also contain the mitigation strategy
    errorMessage: string;
    // Name of the error class
    this.name = "AuthError";
}
```

エラー クラスを拡張することで、次のプロパティにアクセスできます。

- `AuthError.message`: `errorMessage` と同一です。
- `AuthError.stack`:スローされたエラーのスタック トレースです。

#### エラーの種類

次のエラーの種類を使用できます。

- `AuthError`:MSAL.js ライブラリの基本エラー クラス、予期しないエラーにも使用されます。
- `ClientAuthError`: クライアント認証の問題を示すエラー クラス。 ライブラリから発生するほとんどのエラーは ClientAuthError です。 これらのエラーは、ログインが既に進行中のときにログイン メソッドを呼び出した場合、ユーザーがログインをキャンセルした場合などに発生します。
- `ClientConfigurationError`: `ClientAuthError` を拡張するエラー クラス。 これは、指定されたユーザー設定パラメーターの形式が不正であるか欠落している場合、リクエストが行われる前にスローされます。
- `ServerError`:認証サーバーによって送信されるエラー文字列を表すエラー クラス。 これらは、無効な要求形式やパラメーターなどのエラー、またはサーバーがユーザーを認証または承認できない他のエラーです。
- `InteractionRequiredAuthError`:対話型の呼び出しを必要とするサーバー エラーを表す、`ServerError` を拡張するエラー クラス。 このエラーは、認証/承認に対する資格情報または同意を提供するためにユーザーがサーバーと対話する必要がある場合に、`acquireTokenSilent` によってスローされます。 エラーコードには、`"interaction_required"`、`"login_required"`、`"consent_required"` が含まれます。

リダイレクト メソッド (`loginRedirect`、`acquireTokenRedirect`) での認証フローにおけるエラー処理の場合、次のように、`handleRedirectPromise()` メソッドを使用するリダイレクトの後に成功または失敗で呼び出されるリダイレクト Promise を処理する必要があります。

```javascript
const msal = require('@azure/msal-browser');
const myMSALObj = new msal.PublicClientApplication(msalConfig);

// Register Callbacks for redirect flow
myMSALObj.handleRedirectPromise()
    .then(function (response) {
        //success response
    })
    .catch((error) => {
        console.log(error);
    })
myMSALObj.acquireTokenRedirect(request);
```

ポップアップ エクスペリエンスのメソッド (`loginPopup`、`acquireTokenPopup`) から Promise が返されるので、Promise パターン (`.then` と `.catch`) を使用して、次のように処理できます。

```javascript
myMSALObj.acquireTokenPopup(request).then(
    function (response) {
        // success response
    }).catch(function (error) {
        console.log(error);
    });
```

#### 対話を必要とするエラー

`acquireTokenSilent` などのトークンを取得する非対話型メソッドを使用しようとしましたが、MSAL ではそれをサイレントで行うことができないとき、エラーが返されます。

次のような原因が考えられます。

- サインインする必要がある
- 同意する必要がある
- 多要素認証エクスペリエンスを経由する必要がある。

修復するには、`acquireTokenPopup` や `acquireTokenRedirect` などの対話型メソッドを呼び出します。

```javascript
// Request for Access Token
myMSALObj.acquireTokenSilent(request).then(function (response) {
    // call API
}).catch( function (error) {
    // call acquireTokenPopup in case of acquireTokenSilent failure
    // due to interaction required
    if (error instanceof InteractionRequiredAuthError) {
        myMSALObj.acquireTokenPopup(request).then(
            function (response) {
                // call API
            }).catch(function (error) {
                console.log(error);
            });
    }
});
```

### 条件付きアクセスとクレーム チャレンジ

トークンをサイレントで取得するとき、アクセスしようとしている API で MFA ポリシーなどの[条件付きアクセス クレーム チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-conditional-access-dev-guide)が必要な場合、ご利用のアプリケーションはエラーを受け取ることがあります。

このエラーを処理するパターンは、MSAL を使用して対話形式でトークンを取得することです。 これによりユーザーにメッセージが表示され、ユーザーは必要な条件付きアクセス ポリシーを満たす機会を与えられます。

条件付きアクセスを必要とする API を呼び出す特定のケースでは、API からのエラーでクレーム チャレンジを受け取ることがあります。 たとえば、条件付きアクセス ポリシーがマネージド デバイス (Intune) を使用するものである場合、エラーは [AADSTS53000: Your device is required to be managed to access this resource](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes) (このリソースにアクセスするには、デバイスがマネージドである必要があります) のようなものになります。 この場合、トークン取得呼び出しでクレームを渡して、適切なポリシーを満たすようユーザーに求めることができます。

MSAL.js を使用してトークンをサイレントに (`acquireTokenSilent` を使用して) 取得する場合、アクセスしようとしている API に MFA ポリシーなどの[条件付きアクセス クレーム チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-conditional-access-dev-guide)が必要な場合、アプリケーションでエラーが発生する可能性があります。

このエラーを処理するパターンは、次の例のように、`acquireTokenPopup` や `acquireTokenRedirect` など、MSAL.js でトークンを取得する対話型の呼び出しを行うことです。

```javascript
myMSALObj.acquireTokenSilent(accessTokenRequest).then(function(accessTokenResponse) {
    // call API
}).catch(function(error) {
    if (error instanceof InteractionRequiredAuthError) {
    
        // extract, if exists, claims from the error object
        if (error.claims) {
            accessTokenRequest.claims = error.claims,
        
        // call acquireTokenPopup in case of InteractionRequiredAuthError failure
        myMSALObj.acquireTokenPopup(accessTokenRequest).then(function(accessTokenResponse) {
            // call API
        }).catch(function(error) {
            console.log(error);
        });
    }
});
```

対話形式でトークンを取得すると、ユーザーにメッセージが表示され、ユーザーは必要な条件付きアクセス ポリシーを満たす機会を与えられます。

条件付きアクセスを必要とする API を呼び出すと、API からのエラーでクレーム チャレンジを受け取ることがあります。 この場合、エラーで返されたクレームを`claims`の  パラメーターに渡すと、該当するポリシーを満たすことができます。

詳細については、「[継続的アクセス評価が有効になった API をアプリケーションで使用する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-resilience-continuous-access-evaluation)」をご覧ください。

#### 他のフレームワークの使用

登録されたシングル ページ アプリケーション (SPA) に Tauri などのツールキットを ID プラットフォームと共に使用した場合、運用アプリでは認識されません。 SPA は、本番アプリでは `https` で始まる URL、ローカル開発では `http://localhost` で始まる URL のみをサポートします。 `tauri://localhost` のようなプレフィックスは、ブラウザー アプリには使用できません。 この形式は、ブラウザー アプリとは異なり機密コンポーネントがあるため、モバイル アプリまたは Web アプリのみでサポートできます。

### エラーおよび例外の後の再試行

MSAL を呼び出すときには、独自の再試行ポリシーを実装することが求められます。 MSAL では Microsoft Entra サービスに対して HTTP 呼び出しが行われ、場合によってはエラーが発生することがあります。 たとえば、ネットワークがダウンしたり、サーバーが過負荷になったりする可能性があります。

#### HTTP 429

サービス トークン サーバー (STS) が過剰な要求で過負荷になると、HTTP エラー 429 が返され、`Retry-After` 応答フィールドで再試行できるまでの期間に関するヒントが示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-js-avoid-page-reloads"} -->
## ページのリロードを回避する (MSAL.js) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-avoid-page-reloads
- Summary: JavaScript (MSAL.js) 用 Microsoft 認証ライブラリを使用してトークンを自動的に取得、更新するときにページのリロードを回避する方法を説明します。

JavaScript (MSAL.js) 用 Microsoft Authentication Library では非表示の `iframe` 要素を使用して、バックグラウンドでトークンが自動的に取得、更新されます。 Microsoft Entra ID によって、トークン要求で指定された登録済み `redirect_uri` にトークンが戻されます (既定では、これはアプリのルート ページです)。 応答は 302 なので、結果は `redirect_uri` にロードされる `iframe` に対応する HTML になります。 通常、アプリの `redirect_uri` はルート ページで、これにより、リロードされます。

他のケースでは、アプリのルートページへの移動に認証が必要な場合、入れ子状の`iframe`要素や`X-Frame-Options: deny`エラーが発生することがあります。

MSAL.js は Microsoft Entra ID によって発行された 302 を無視できず、返されたトークンを処理する必要があるため、 `redirect_uri` が `iframe`に読み込まれないようにすることはできません。

アプリ全体のリロードやこれにより発生するその他のエラーを回避するには、次の回避策に従ってください。

### iframe に別の HTML を指定する

config の `redirect_uri` プロパティを、認証を必要としない単純なページに設定します。 Microsoft Entra 管理センターに登録されている `redirect_uri` と一致していることを確認する必要があります。 ユーザーがログイン プロセスを開始し、ログインが完了した後に正確な場所にリダイレクトされるときに、MSAL によってスタート ページが保存されるため、これはユーザーのログイン エクスペリエンスには影響しません。

### メインのアプリケーションファイルで初期化を行う

アプリの初期化、ルーティングなどを定義する中央の単一 JavaScript ファイルが存在するようにアプリが構成されている場合、アプリが `iframe` に読み込まれるかどうかに基づいてアプリ モジュールを条件付きで読み込むことができます。 例えば次が挙げられます。

AngularJS: app.js の場合

```javascript
// Check that the window is an iframe and not popup
if (window !== window.parent && !window.opener) {
angular.module('todoApp', ['ui.router', 'MsalAngular'])
    .config(['$httpProvider', 'msalAuthenticationServiceProvider','$locationProvider', function ($httpProvider, msalProvider,$locationProvider) {
        msalProvider.init(
            // msal configuration
        );

        $locationProvider.html5Mode(false).hashPrefix('');
    }]);
}
else {
    angular.module('todoApp', ['ui.router', 'MsalAngular'])
        .config(['$stateProvider', '$httpProvider', 'msalAuthenticationServiceProvider', '$locationProvider', function ($stateProvider, $httpProvider, msalProvider, $locationProvider) {
            $stateProvider.state("Home", {
                url: '/Home',
                controller: "homeCtrl",
                templateUrl: "/App/Views/Home.html",
            }).state("TodoList", {
                url: '/TodoList',
                controller: "todoListCtrl",
                templateUrl: "/App/Views/TodoList.html",
                requireLogin: true
            })

            $locationProvider.html5Mode(false).hashPrefix('');

            msalProvider.init(
                // msal configuration
            );
        }]);
}
```

Angular で: app.module.ts

```javascript
// Imports...
@NgModule({
  declarations: [
    AppComponent,
    MsalComponent,
    MainMenuComponent,
    AccountMenuComponent,
    OsNavComponent
  ],
  imports: [
    BrowserModule,
    AppRoutingModule,
    HttpClientModule,
    ServiceWorkerModule.register('ngsw-worker.js', { enabled: environment.production }),
    MsalModule.forRoot(environment.MsalConfig),
    SuiModule,
    PagesModule
  ],
  providers: [
    HttpServiceHelper,
    {provide: HTTP_INTERCEPTORS, useClass: MsalInterceptor, multi: true},
    AuthService
  ],
  entryComponents: [
    AppComponent,
    MsalComponent
  ]
})
export class AppModule {
  constructor() {
    console.log('APP Module Constructor!');
  }

  ngDoBootstrap(ref: ApplicationRef) {
    if (window !== window.parent && !window.opener)
    {
      console.log("Bootstrap: MSAL");
      ref.bootstrap(MsalComponent);
    }
    else
    {
    //this.router.resetConfig(RouterModule);
      console.log("Bootstrap: App");
      ref.bootstrap(AppComponent);
    }
  }
}
```

MsalComponent です。

```javascript
import { Component} from '@angular/core';
import { MsalService } from '@azure/msal-angular';

// This component is used only to avoid Angular reload
// when doing acquireTokenSilent()

@Component({
  selector: 'app-root',
  template: '',
})
export class MsalComponent {
  constructor(private Msal: MsalService) {
  }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-js-initializing-client-applications"} -->
## MSAL.js クライアント アプリを初期化する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-initializing-client-applications
- Summary: JavaScript 用 Microsoft Authentication Library (MSAL.js) を使用することによるクライアント アプリケーションの初期化について説明します。

この記事では、ユーザー エージェント アプリケーションのインスタンスを使用して JavaScript 用 Microsoft Authentication Library (MSAL.js) を初期化する方法について説明します。

ユーザー エージェント アプリケーションは、Web ブラウザーなどのユーザー エージェントでクライアント コードが実行されるパブリック クライアント アプリケーションの一種です。 ブラウザー コンテキストがオープンにアクセスできるため、このようなクライアントでは、シークレットは保存されません。

クライアント アプリケーションの種類とアプリケーションの構成オプションの詳細については、[MSAL のパブリック クライアント アプリケーションと機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications)に関するページを参照してください。

### 前提条件

アプリケーションを初期化する前に、まず、その[アプリケーションを Microsoft Entra 管理センターに登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-app-configuration)して、アプリケーションと Microsoft ID プラットフォーム間で信頼関係を確立する必要があります。

アプリの登録後、Microsoft Entra 管理センターで確認できる次の値の一部またはすべてが必要になります。

| 価値 | 必須 | 説明 |
| --- | --- | --- |
| アプリケーション (クライアント) ID | 必須 | Microsoft ID プラットフォーム内でアプリケーションを一意に識別する GUID。 |
| 権威 | 任意 | ID プロバイダーの URL (*インスタンス*) とアプリケーションの*サインイン対象ユーザー*。 インスタンスとサインイン対象ユーザーが連結されると、*Authority* が構成されます。 |
| ディレクトリ (テナント) ID | 任意 | 組織専用の基幹業務アプリケーション (*シングルテナント アプリケーション*とも呼ばれる) をビルドしている場合は、ディレクトリ(テナント)IDを指定します。 |
| リダイレクト URI | 任意 | Web アプリを構築している場合、`redirectUri` では、ID プロバイダー (Microsoft ID プラットフォーム) が発行済みのセキュリティ トークンを返す場所を指定します。 |

### MSAL.js 2.x アプリの初期化

[Configuration][msal-js-configuration] オブジェクトを使用して [PublicClientApplication][msal-js-publicclientapplication] をインスタンス化して、MSAL.js 認証コンテキストを初期化します。 最低限必要な構成プロパティは、アプリケーションの `clientID` です。これは、Microsoft Entra 管理センターのアプリ登録の **[概要]** ページに**アプリケーション (クライアント) ID** として表示されます。

次に、構成オブジェクトと `PublicClientApplication` のインスタンス化の例を示します。

```javascript
const msalConfig = {
  auth: {
    clientId: "Enter_the_Application_Id_Here",
    authority: "https://login.microsoftonline.com/Enter_the_Tenant_Info_Here",
    knownAuthorities: [],
    redirectUri: "https://localhost:{port}/redirect",
    postLogoutRedirectUri: "https://localhost:{port}/redirect",
    navigateToLoginRequestUrl: true,
  },
  cache: {
    cacheLocation: "sessionStorage",
    storeAuthStateInCookie: false,
  },
  system: {
    loggerOptions: {
      loggerCallback: (
        level: LogLevel,
        message: string,
        containsPii: boolean
      ): void => {
        if (containsPii) {
          return;
        }
        switch (level) {
          case LogLevel.Error:
            console.error(message);
            return;
          case LogLevel.Info:
            console.info(message);
            return;
          case LogLevel.Verbose:
            console.debug(message);
            return;
          case LogLevel.Warning:
            console.warn(message);
            return;
        }
      },
      piiLoggingEnabled: false,
    },
    windowHashTimeout: 60000,
    iframeHashTimeout: 6000,
    loadFrameTimeout: 0,
  },
};

// Create an instance of PublicClientApplication
const msalInstance = new PublicClientApplication(msalConfig);

// Handle the redirect flows
msalInstance
  .handleRedirectPromise()
  .then((tokenResponse) => {
    // Handle redirect response
  })
  .catch((error) => {
    // Handle redirect error
  });
```

#### `handleRedirectPromise`

アプリケーションでリダイレクト フローが使用されている場合は、[handleRedirectPromise][msal-js-handleredirectpromise] を呼び出します。 リダイレクト フローを使用する場合は、すべてのページ読み込みで `handleRedirectPromise` を実行する必要があります。

Promise から次の 3 つの結果が得られます。

- `.then` が呼び出され、`tokenResponse` が truthy である: アプリケーションは成功したリダイレクト操作から戻っています。
- `.then` が呼び出され、`tokenResponse` が 偽物 (`null`) である: リダイレクト操作では、アプリケーションに戻りません。
- `.catch` が呼び出される: リダイレクト操作によりアプリケーションに戻りますが、エラーが発生しています。

### MSAL.js 1.x アプリの初期化

構成オブジェクトを使用して UserAgentApplication をインスタンス化することで、MSAL 1.x 認証コンテキストを初期化します。 最低限必要な構成プロパティは、お使いのアプリケーションの `clientID` です。これは、Microsoft Entra 管理センターのアプリ登録の **[概要]** ページに**アプリケーション (クライアント) ID** として表示されます。

MSAL.js 1.2.x 以前のリダイレクト フロー (loginRedirect と acquireTokenRedirect) を使用した認証メソッドの場合、`handleRedirectCallback()` メソッドを介して成功またはエラーに対するコールバックを明示的に登録する必要があります。 MSAL.js 1.2. x以前ではコールバックを明示的にレジスタする必要がある。これは、リダイレクトフローが、ポップアップエクスペリエンスを持つメソッドと同様に promise を返さないためです。 バージョン 1.3.x 以降の MSAL.js では、コールバックの登録は*省略可能*です。

```javascript
// Configuration object constructed
const msalConfig = {
  auth: {
    clientId: "Enter_the_Application_Id_Here",
  },
};

// Create UserAgentApplication instance
const msalInstance = new UserAgentApplication(msalConfig);

function authCallback(error, response) {
  // Handle redirect response
}

// Register a redirect callback for Success or Error (when using redirect methods)
// **REQUIRED** in MSAL.js 1.2.x and earlier
// **OPTIONAL** in MSAL.js 1.3.x and later
msalInstance.handleRedirectCallback(authCallback);
```

### 単一インスタンスと構成

MSAL.js 1.x および 2.x では、`UserAgentApplication` または`PublicClientApplication` の 1 つのインスタンスと構成によって、それぞれが 1 つの認証コンテキストを表すように設計されています。

`UserAgentApplication` または `PublicClientApplication` の複数のインスタンスは、ブラウザーでキャッシュ エントリと動作の競合を引き起こす可能性があるため、お勧めしません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-js-known-issues-ie-edge-browsers"} -->
## Internet Explorer および Microsoft Edge での問題 (MSAL.js) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-known-issues-ie-edge-browsers
- Summary: JavaScript 用 Microsoft Authentication Library (MSAL.js) を Internet Explorer および Microsoft Edge ブラウザーで使用するときの既知の問題について説明します。

### セキュリティ ゾーンに起因する問題

IE と Microsoft Edge での認証に関する問題が複数報告されています (*Microsoft Edge ブラウザー バージョン 40.15063.0.0* へのアップデート以来)。 Microsoft はこれらの問題を追跡中で、Microsoft Edge チームに通知済みです。 Microsoft Edge については解決に向けて取り組んでいますが、以下では、頻繁に発生する問題と、考えられる実装可能な回避策について説明します。

#### 原因

これらのほとんどの問題の原因は次のとおりです。 Microsoft Edge ブラウザーでは、セッション ストレージとローカル ストレージはセキュリティ ゾーンによって分割されています。 この特定のバージョンの Microsoft Edge では、アプリケーションがゾーンをまたいでリダイレクトされたときに、セッション ストレージとローカル ストレージがクリアされます。 具体的には、セッション ストレージは通常のブラウザー ナビゲーションでクリアされ、セッション ストレージとローカル ストレージの両方がブラウザーの InPrivate モードでクリアされます。 MSAL.js は特定の状態をセッション ストレージに保存し、認証フロー中にこの状態のチェックに依存します。 セッション ストレージがクリアされると、この状態が失われるためエクスペリエンスが途切れることになります。

#### 問題

- **認証時に無限のリダイレクト ループとページの再読み込みが発生する**。 ユーザーが Microsoft Edge でアプリケーションにサインインすると、Microsoft Entra のログイン ページからリダイレクトされて戻され、無限のリダイレクト ループに陥って、ページの再読み込みが繰り返し発生します。 これは通常、セッション ストレージの `invalid_state` エラーを伴います。
- **トークンの取得の無限ループと AADSTS50058 エラー**。 Microsoft Edge で実行されているアプリケーションがリソースのトークンを取得しようとすると、アプリケーションはトークン取得呼び出しの無限ループに陥ります。 ネットワーク トレースで、Microsoft Entra ID から次のエラーが返されます。

    `Error :login_required; Error description:AADSTS50058: A silent sign-in request was sent but no user is signed in. The cookies used to represent the user's session were not sent in the request to Azure AD. This can happen if the user is using Internet Explorer or Edge, and the web app sending the silent sign-in request is in different IE security zone than the Azure AD endpoint (login.microsoftonline.com)`
- **ポップアップ ウィンドウ経由のログインを使用して認証するとき、ポップアップ ウィンドウが閉じない、または動作が停止する**。 Microsoft Edge または Internet Explorer (InPrivate) でポップアップ ウィンドウを使用して認証するとき、資格情報を入力してサインインした後、セキュリティ ゾーンをまたぐ複数のドメインがナビゲーションに関係している場合、`MSAL.js` がポップアップ ウィンドウのハンドルを失うためポップアップ ウィンドウが閉じなくなります。
- **プレフィックス tauri が付いたリダイレクト URL を使用するとログインできない**。 リダイレクト URI でサポートされているスキームは、運用アプリの場合は `https:`、ローカル開発の場合は `http://localhost` のみです。 モバイルまたはデスクトップ アプリケーションに `tauri://localhost` などの別のスキームを使用しようとすると、次のエラー メッセージが表示されます。 このエラーは、SPA のバックエンドの設計方法の結果として発生します。

    `AADSTS90023: Cross-origin token redemption is permitted only for the 'Single-Page Application' client-type or 'Native' client-type with origin registered in AllowedOriginForNativeAppCorsRequestInOAuthToken allow list.`

#### 更新: MSAL.js 0.2.3 に修正が利用可能

認証のリダイレクト ループの問題に対する修正プログラムが [MSAL.js 0.2.3](https://github.com/AzureAD/microsoft-authentication-library-for-js/releases) でリリースされました。 この修正プログラムを利用するには、MSAL.js 構成ファイルのフラグ `storeAuthStateInCookie` を有効にします。 既定では、このフラグは false に設定されています。

`storeAuthStateInCookie` フラグが有効になると、MSAL.js では、ブラウザーの Cookie を使用して、認証フローを検証するために必要な要求の状態が格納されます。

注

`msal-angular` と `msal-angularjs` のラッパーについては、この修正プログラムはまだ利用できません。 この修正プログラムは、ポップアップ ウィンドウの問題には対処していません。

##### その他の回避策

これらの回避策を採用する前に、この問題が Microsoft Edge ブラウザーの特定のバージョンでのみ発生していて、その他のブラウザーは動作することをテストしてください。

1. これらの問題を回避する最初の手順として、アプリケーション ドメインと、認証フローのリダイレクトに関与するその他のすべてのサイトが、ブラウザーのセキュリティ設定の信頼済みサイトとして追加されてることを確認します。 これにより、リダイレクトが同じセキュリティ ゾーンに属していることが保証されます。 これを行うには、次のステップに従います。

    - **Internet Explorer** を開き、右上隅にある **[設定]** (歯車アイコン) をクリックします。
    - **[インターネット オプション]** を選択します
    - **[セキュリティ]** タブを選択します
    - **[信頼済みサイト]** オプションで、 **[サイト]** ボタンをクリックし、表示されたダイアログ ボックスに URL を追加します。
2. 前述した通り、通常のナビゲーション中にセッション ストレージのみがクリアされるため、代わりにローカル ストレージを使用するように MSAL.js を構成できます。 これは MSAL の初期化中に `cacheLocation` 構成パラメーターとして設定できます。

この回避策ではセッションとローカルの両方のストレージがクリアされるため、InPrivate での参照の問題は解決されないことに注意してください。

### ポップアップ ブロック機能に起因する問題

たとえば、[多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks)中に 2 つ目のポップアップが開いたときに、IE や Microsoft Edge でポップアップがブロックされることがあります。 ポップアップ ウィンドウを許可するのを 1 回のみにするか、常時にするかについてブラウザーでアラートが表示されます。 許可することを選択した場合、ブラウザーにより自動的にポップアップ ウィンドウが開かれ、`null` ハンドルが返されます。 その結果、ライブラリにウィンドウのハンドルがないため、ポップアップ ウィンドウを閉じる方法がなくなります。 Chrome では、ポップアップ ウィンドウが自動的に開かれないため、ポップアップ ウィンドウを許可するプロンプトを表示するときに同じ問題は発生しません。

**回避策**として、開発者は、アプリの使用を開始する前に IE と Microsoft Edge でポップアップを許可して、この問題を回避する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-js-pass-custom-state-authentication-request"} -->
## 認証要求でカスタム状態を渡す (MSAL.js) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-pass-custom-state-authentication-request
- Summary: Microsoft Authentication Library for JavaScript (MSAL.js) を使用して、認証要求でカスタム状態パラメーター値を渡す方法について説明します。

OAuth 2.0 で定義されている *状態* パラメーターは認証要求に含まれており、クロスサイト要求フォージェリ攻撃を防ぐためにトークン応答にも返されます。 既定では、JavaScript 用 Microsoft Authentication Library (MSAL.js) は、ランダムに生成された一意の *状態* 認証要求のパラメーター値を渡します。

状態パラメーターを使用して、リダイレクト前にアプリの状態の情報をエンコードすることもできます。 このパラメーターへの入力として、アプリ内のユーザーの状態 (オンだったページやビューなど) を渡すことができます。 MSAL.js ライブラリを使用すると、[Request](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#redirectrequest) オブジェクトの状態パラメーターとしてカスタム状態を渡すことができます。 例えば：

セキュリティとプライバシーのために、状態パラメーターに URL やその他の機密データを直接配置しないでください。 代わりに、localStorage や sessionStorage などのブラウザー ストレージに格納されているデータに対応するキーまたは識別子を使用します。 この方法により、アプリは認証後に必要なデータを安全に参照できます。

```javascript
import {PublicClientApplication} from "@azure/msal-browser";

const myMsalObj = new PublicClientApplication({
    clientId: "ENTER_CLIENT_ID_HERE"
});

let loginRequest = {
    scopes: ["user.read"],
    state: "page_url"
}

myMSALObj.loginRedirect(loginRequest);
```

渡された状態は、要求の送信時に MSAL.js によって設定された一意の GUID に追加されます。 応答が返されると、MSAL.js 状態の一致を確認し、[Response](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_common.html#authenticationresult) オブジェクトで渡されたカスタムを `state`として返します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-js-prompt-behavior"} -->
## MSAL.js でのプロンプトの動作 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-prompt-behavior
- Summary: JavaScript 用 Microsoft Authentication Library (MSAL.js) を使用して、プロンプトの動作をカスタマイズする方法について説明します。

MSAL.js では、ログインまたはトークン要求のメソッドの一部としてプロンプト値を渡すことができます。 アプリケーションのシナリオに基づいて、**要求オブジェクト**の [prompt](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_common.html#commonauthorizationurlrequest) パラメーターを設定することで、要求に対する Microsoft Entra プロンプトの動作をカスタマイズできます:

```javascript
import { PublicClientApplication } from "@azure/msal-browser";

const pca = new PublicClientApplication({
    auth: {
        clientId: "YOUR_CLIENT_ID"
    }
});

const loginRequest = {
    scopes: ["user.read"],
    prompt: 'select_account',
}

pca.loginPopup(loginRequest)
    .then(response => {
        // do something with the response
    })
    .catch(error => {
        // handle errors
    });
```

### サポートされているプロンプト値

Microsoft ID プラットフォームで認証を行うときは、次のプロンプト値を使用できます。

| パラメーター | 行動 |
| --- | --- |
| `login` | その要求でユーザーに資格情報の入力を強制させ、シングル サインオンを無効にします。 |
| `none` | ユーザーに対話形式のプロンプトが表示されないようにします。 シングル サインオンを使ってサイレントに要求を完了できない場合は、Microsoft ID プラットフォームから *login\_required* または *interaction\_required* エラーが返されます。 |
| `consent` | ユーザーがサインインした後で OAuth 同意ダイアログをトリガーし、アプリへのアクセス許可の付与をユーザーに求めます。 |
| `select_account` | セッション内の全アカウントを一覧表示するアカウント選択エクスペリエンス、またはまったく別のアカウントを選択するためのオプションを提供することで、シングル サインオンを中断します。 |
| `create` | 外部ユーザーがアカウントを作成できるようにするサインアップ ダイアログをトリガーします。 詳しくは、「[セルフサービス サインアップ](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-overview)」をご覧ください |

サポートされていないプロンプト値の場合、MSAL.js は `invalid_prompt` エラーをスローします。

```console
invalid_prompt_value: Supported prompt values are 'login', 'select_account', 'consent', 'create' and 'none'. Please see here for valid configuration options: https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_common.html#commonauthorizationurlrequest Given value: my_custom_prompt
```

### 既定のプロンプト値

MSAL.js が使う既定のプロンプト値を次に示します。

| MSAL.js のメソッド | 既定のプロンプト | 許可されるプロンプト |
| --- | --- | --- |
| `loginPopup` | なし | [任意] |
| `loginRedirect` | なし | [任意] |
| `ssoSilent` | `none` | 該当なし (無視) |
| `acquireTokenPopup` | なし | [任意] |
| `acquireTokenRedirect` | なし | [任意] |
| `acquireTokenSilent` | `none` | 該当なし (無視) |

注

**prompt** はプロトコル レベルのパラメーターであり、必要な認証動作を ID プロバイダーに通知することに注意してください。 MSAL.js の動作には影響を与えず、MSAL.js はサービスが最終的に要求を処理する方法を制御できません。 ほとんどの場合、Microsoft Entra は要求を尊重しようとします。 これが不可能な場合は、エラー応答を返すか、指定されたプロンプト値を完全に無視する可能性があります。

### prompt=none を使用した対話型要求

通常、サイレントで要求を行う必要がある場合は、サイレントの MSAL.js メソッド (`ssoSilent`、`acquireTokenSilent`) を使い、*login\_required* または *interaction\_required* エラーは対話型メソッド (`loginPopup`、`loginRedirect`、`acquireTokenPopup`、`acquireTokenRedirect`) で処理します。

ただし、プロンプト値 `none` を対話型の MSAL.js メソッドと共に使って、サイレント認証を実現できる場合もあります。 たとえば、一部のブラウザーでは、サードパーティの Cookie の制限のため、Microsoft Entra ID とのアクティブなユーザー セッションがあっても、`ssoSilent` 要求は失敗します。 これを解決するには、プロンプト値 `none` を `loginPopup` などの対話型要求に渡すことができます。 その後、MSAL.js は Microsoft Entra ID に対してポップアップ ウィンドウを開き、Microsoft Entra ID は既存のセッション Cookie を使うことでプロンプト値を尊重します。 この場合、ユーザーには簡単なポップアップ ウィンドウが表示されますが、資格情報の入力を求めるメッセージは表示されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-js-sso"} -->
## シングル サインオン (MSAL.js) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-sso
- Summary: JavaScript 用 Microsoft Authentication Library (MSAL.js) を使用したシングル サインオン エクスペリエンスのビルドについて説明します。

シングル サインオン (SSO) を使用すると、ユーザーが資格情報の入力を求められる回数が減り、よりシームレスなエクスペリエンスが提供されます。 ユーザーが資格情報を 1 回入力すると、それ以上プロンプトは表示されず、確立されたセッションを同じデバイス上の他のアプリケーションで再利用できます。

Microsoft Entra ID では、ユーザーが初めて認証を行ったときに、セッション Cookie を設定することで SSO が有効になります。 また、MSAL.js では、アプリケーション ドメインごとに、ユーザーの ID トークンとアクセス トークンがブラウザーのストレージにキャッシュされます。 2 つのメカニズム (Microsoft Entra セッション Cookie と Microsoft Authentication Library (MSAL) キャッシュ) は相互に独立していますが、連携して SSO の動作を提供します。

### 同じアプリのブラウザー タブ間の SSO

ユーザーが複数のタブでアプリケーションを開き、そのうちの 1 つにサインインすると、他のタブで開かれている同じアプリにも、プロンプトなしでサインインできます。 これを行うには、次の例で示すように、MSAL.js 構成オブジェクトの *cacheLocation* を `localStorage` に設定する必要があります:

```javascript
const config = {
  auth: {
    clientId: "1111-2222-3333-4444-55555555",
  },
  cache: {
    cacheLocation: "localStorage",
  },
};

const msalInstance = new msal.PublicClientApplication(config);
```

この場合、異なるブラウザー タブのアプリケーション インスタンスが同じ MSAL キャッシュを使うため、それらの間で認証状態が共有されます。 MSAL イベントを使って、ユーザーが別のブラウザー タブまたはウィンドウからログインしたときに、アプリケーション インスタンスを更新することもできます。 詳しくは、「[タブ間およびウィンドウ間でのログイン状態の同期](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/events.md#syncing-logged-in-state-across-tabs-and-windows)」をご覧ください

### 異なるアプリ間の SSO

ユーザーが認証を行うと、ブラウザーの Microsoft Entra ドメインでセッション Cookie が設定されます。 MSAL.js では、このセッション Cookie に依存して、ユーザーに異なるアプリケーション間の SSO が提供されます。 具体的には、MSAL.js では、対話なしでのユーザーのサインインとトークンの取得のための `ssoSilent` メソッドが提供されています。 ただし、ユーザーが Microsoft Entra とのセッションに複数のユーザー アカウントを持っている場合は、サインインするアカウントの選択を求められます。 そのため、`ssoSilent` メソッドを使用して SSO を行うには 2 つの方法があります。

#### ユーザーヒントと共に

パフォーマンスを向上させ、承認サーバーが正しいアカウント セッションを探すようにするには、`ssoSilent` メソッドの要求オブジェクトで次のいずれかのオプションを渡して、トークンをサイレントで取得できます。

- `login_hint` は `account` オブジェクトのユーザー名プロパティまたは ID トークンの `upn` 要求から取得できます。 アプリが B2C でユーザー認証を行っている場合、「[ID トークンでユーザー名を放出するために B2C ユーザー フローを構成する](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/FAQ.md#why-is-getaccountbyusername-returning-null-even-though-im-signed-in)」を参照してください
- セッション ID `sid` は `idTokenClaims` オブジェクトの `account` から取得できます。
- `account` は [アカウント メソッド](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/login-user.md#account-apis) を 1 つ使用して取得できます

サイレントと対話型の要求の最も信頼性の高いアカウント ヒントであるため、`login_hint` として  に提供される `ssoSilent``loginHint`を使うことをお勧めします。

##### ログイン ヒントの使用

オプションの要求 `login_hint` は、サインインを試みるユーザー アカウントに関するヒントを Microsoft Entra ID に提供します。 対話型認証要求時に通常表示されるアカウント選択プロンプトをバイパスするには、次のように `loginHint` を指定します:

```javascript
const silentRequest = {
    scopes: ["User.Read", "Mail.Read"],
    loginHint: "user@contoso.com"
};

try {
    const loginResponse = await msalInstance.ssoSilent(silentRequest);
} catch (err) {
    if (err instanceof InteractionRequiredAuthError) {
        const loginResponse = await msalInstance.loginPopup(silentRequest).catch(error => {
            // handle error
        });
    } else {
        // handle error
    }
}
```

この例では、`loginHint` には、対話型トークン要求時にヒントとして使用されるユーザーの電子メールまたは UPN が含まれています。 アプリケーション間でヒントを渡して、サイレント SSO を容易にできます。アプリケーション A は、ユーザーをサインインさせ、`loginHint` を読み取り、アプリケーション B に要求と現在のテナント コンテキストを送信できます。Microsoft Entra ID は、サインイン フォームの事前入力またはアカウント選択プロンプトのバイパスを試み、指定されたユーザーの認証プロセスを直接続行します。

`login_hint` 要求内の情報が既存のユーザーと一致しない場合は、アカウントの選択など、標準のサインイン エクスペリエンスを行うようにリダイレクトされます。

##### セッション ID の使用

セッション ID を使用するには、`sid`として  をアプリの ID トークンに追加します。 `sid` 要求により、アプリケーションは、ユーザーのアカウント名やユーザー名とは関係なく、ユーザーの Microsoft Entra セッションを識別できます。 `sid` のようなオプションの要求を追加する方法については、「[アプリにオプションの要求を設定する](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)」をご覧ください。 MSAL.js で `ssoSilent` を使って行うサイレント認証要求で、セッション ID (SID) を使用します。

```javascript
const request = {
  scopes: ["user.read"],
  sid: sid,
};

 try {
    const loginResponse = await msalInstance.ssoSilent(request);
} catch (err) {
    if (err instanceof InteractionRequiredAuthError) {
        const loginResponse = await msalInstance.loginPopup(request).catch(error => {
            // handle error
        });
    } else {
        // handle error
    }
}
```

##### アカウント オブジェクトの使用

ユーザー アカウント情報を把握している場合は、次の `getAccountByUsername()` または `getAccountByHomeId()` メソッドを使用してユーザー アカウントを取得することもできます。

```javascript
const username = "test@contoso.com";
const myAccount  = msalInstance.getAccountByUsername(username);

const request = {
    scopes: ["User.Read"],
    account: myAccount
};

try {
    const loginResponse = await msalInstance.ssoSilent(request);
} catch (err) {
    if (err instanceof InteractionRequiredAuthError) {
        const loginResponse = await msalInstance.loginPopup(request).catch(error => {
            // handle error
        });
    } else {
        // handle error
    }
}
```

#### ユーザーのヒントを使わない

以下のコードに示すように、`ssoSilent`、`account`、または `sid` を渡さずに、`login_hint` メソッドの使用を試みることができます。

```javascript
const request = {
    scopes: ["User.Read"]
};

try {
    const loginResponse = await msalInstance.ssoSilent(request);
} catch (err) {
    if (err instanceof InteractionRequiredAuthError) {
        const loginResponse = await msalInstance.loginPopup(request).catch(error => {
            // handle error
        });
    } else {
        // handle error
    }
}
```

ただし、アプリケーションの 1 つのブラウザー セッションに複数のユーザーがいる場合、またはユーザーがその 1 つのブラウザー セッションに対して複数のアカウントを持っている場合は、サイレント サインイン エラーが発生する可能性があります。 複数のアカウントが使用可能な場合は、次のエラーが表示されることがあります。

```txt
InteractionRequiredAuthError: interaction_required: AADSTS16000: Either multiple user identities are available for the current request or selected account is not supported for the scenario.
```

このエラーは、どのアカウントにサインインするかをサーバーが判断できなかったことを示しており、アカウントを選択するには、前の例のパラメーター (`account`、`login_hint`、`sid`) のいずれか、または対話型サインインが必要になります。

### `ssoSilent` を使用する場合の考慮事項

#### リダイレクト URI (応答 URL)

パフォーマンスを向上させ、問題を回避するには、空白ページ、または MSAL を使用しない他のページに `redirectUri` を設定します。

- アプリケーションでポップアップ メソッドとサイレント メソッドのみを使用する場合は、`redirectUri` 構成オブジェクトに `PublicClientApplication` を設定します。
- アプリケーションでリダイレクト メソッドも使用する場合は、要求ごとに `redirectUri` を設定します。

#### サード パーティの Cookie

`ssoSilent` は、非表示の iframe を開き、Microsoft Entra ID との既存のセッションを再利用しようとします。 これは、Safari などのサードパーティの Cookie をブロックするブラウザーでは機能せず、対話エラーが発生します。

```txt
InteractionRequiredAuthError: login_required: AADSTS50058: A silent sign-in request was sent but no user is signed in. The cookies used to represent the user's session were not sent in the request to Azure AD
```

このエラーを解決するために、ユーザーは `loginPopup()` または `loginRedirect()` を使用して対話型認証要求を作成する必要があります。 場合によっては、プロンプト値 **none** を対話型の MSAL.js メソッドと共に使って、SSO を実現できます。 詳しくは、「[prompt=none の対話型要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-prompt-behavior#interactive-requests-with-promptnone)」をご覧ください。 ユーザーのサインイン情報が既にある場合は、`loginHint` または `sid` のどちらかの省略可能なパラメーターを渡して、特定のアカウントにサインインすることができます。

### prompt=login での SSO の否定

認可サーバーとのアクティブなセッションがあるにもかかわらず、Microsoft Entra ID でユーザーに資格情報の入力を求めたい場合は、MSAL.js の要求で **login** プロンプト パラメーターを使用できます。 詳しくは、[MSAL.js プロンプトの動作](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-prompt-behavior)に関する記事をご覧ください。

### ADAL.js と MSAL.js の間での認証状態の共有

MSAL.js には、Microsoft Entra ID の認証シナリオに対する ADAL.js での機能パリティがあります。 ADAL.js から MSAL.js への移行を容易にし、アプリ間で認証状態を共有するために、ライブラリは、ADAL.js キャッシュ内のユーザーのセッションを表す ID トークンを読み取ります。 ADAL.js から移行するときにこれを利用するには、ライブラリでトークンのキャッシュに `localStorage` を使っていることを確認する必要があります。 次のように、初期化時に、MSAL.js と ADAL.js 両方の構成で、`cacheLocation` を `localStorage` に設定します。

```javascript

// In ADAL.js
window.config = {
  clientId: "1111-2222-3333-4444-55555555",
  cacheLocation: "localStorage",
};

var authContext = new AuthenticationContext(config);

// In latest MSAL.js version
const config = {
  auth: {
    clientId: "1111-2222-3333-4444-55555555",
  },
  cache: {
    cacheLocation: "localStorage",
  },
};

const msalInstance = new msal.PublicClientApplication(config);
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-js-use-ie-browser"} -->
## Internet Explorer の問題 (MSAL.js) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-use-ie-browser
- Summary: Internet Explorer ブラウザーで JavaScript 用 Microsoft Authentication Library (MSAL.js) を使用します。

Internet Explorer との互換性を高めるために、Microsoft Authentication Library for JavaScript (MSAL.js) for [JavaScript ES5](https://262.ecma-international.org/5.1/) が生成されますが、アプリケーションの開発時に考慮すべき点は他にもあります。

### Internet Explorer でアプリを実行する

Internet Explorer には、MSAL.jsで必要な JavaScript Promise のネイティブ サポートがありません。

Internet Explorer アプリで JavaScript Promise をサポートするには、MSAL.jsを参照する前に Promise ポリフィルを参照してください。

```html
<script
  src="https://cdnjs.cloudflare.com/ajax/libs/bluebird/3.3.4/bluebird.min.js"
  class="pre"
></script>
```

### Internet Explorer で実行されているアプリケーションのデバッグ

#### 運用環境での実行

エンド ユーザーがポップアップを受け入れた場合、運用環境 (Azure Web アプリなど) へのアプリケーションのデプロイは通常正常に動作します。 Internet Explorer 11 でテストしました。

#### ローカルでの実行

アプリケーションをローカルでデバッグするには、デバッグ セッション中に Internet Explorer の *保護モード* を一時的に無効にします。

1. Internet Explorer で、[**ツール**&gt;&gt;] タブ &gt; ゾーンを選択します。
2. [ **保護モードを有効にする (Internet Explorer の再起動が必要)]** チェック ボックスをオフにします。
3. [ **OK] を** 選択して Internet Explorer を再起動します。

デバッグが完了したら、前の手順に従い、保護 **モードを有効にする (Internet Explorer を再起動する必要があります** ) チェック ボックスをオンにします (オフではなく)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-logging-js"} -->
## MSAL.js でのエラーと例外のログ記録 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-logging-js
- Summary: MSAL.js でエラーと例外をログに記録する方法について説明します

Microsoft Authentication Library (MSAL) アプリは、問題の診断に役立つログ メッセージを生成します。 アプリでは、数行のコードでログ記録を構成し、詳細レベルと個人データと組織データをログに記録するかどうかをカスタム制御できます。 MSAL ログの実装を作成し、ユーザーが認証の問題がある場合にログを送信する方法を提供することをお勧めします。

### ログ記録のレベル

MSAL には、いくつかのレベルのログの詳細が用意されています。

- LogAlways: このログ レベルでは、レベル のフィルター処理は行われません。 すべてのレベルのログ メッセージがログに記録されます。
- 重大: 回復不能なアプリケーションまたはシステムのクラッシュ、または直ちに注意が必要な致命的な障害を記述するログ。
- エラー: 問題が発生し、エラーが生成されたことを示します。 問題のデバッグと特定に使用されます。
- Warning: 必ずしもエラーや障害が発生したわけではありませんが、診断や問題の特定が想定されています。
- 情報: MSAL は、必ずしもデバッグを目的としていない情報提供目的のイベントをログに記録します。
- Verbose (既定値): MSAL は、ライブラリの動作の完全な詳細をログします。

注

すべての MSAL SDK のすべてのログ レベルが使用できるわけではありません

### 個人データと組織データ

既定では、MSAL ロガーは機密性の高い個人データや組織データをキャプチャしません。 ライブラリには、個人データと組織データのログ記録を有効にするオプションが用意されています (これを行う場合)。

次のセクションでは、アプリケーションの MSAL エラー ログの詳細について説明します。

### MSAL.js でログ記録を構成する

`PublicClientApplication` インスタンスを作成するための構成中に loggerOptions オブジェクトを渡して、MSAL.js (JavaScript) のログ記録を有効にします。 必要な構成パラメーターは、アプリケーションのクライアント ID のみです。 それ以外はすべて省略可能ですが、テナントとアプリケーション モデルによっては必要になる場合があります。

loggerOptions オブジェクトには、次のプロパティがあります。

- `loggerCallback`: カスタムの方法で MSAL ステートメントのログ記録を処理するために開発者が提供できるコールバック関数。 ログのリダイレクト方法に応じて、 `loggerCallback` 関数を実装します。 loggerCallback 関数の形式は次のとおりです。 `(level: LogLevel, message: string, containsPii: boolean): void`
    - サポートされているログ レベルは、 `Error`、 `Warning`、 `Info`、および `Verbose`です。 既定値は `Info`です。
- `piiLoggingEnabled` (省略可能): true に設定すると、個人データと組織データがログに記録されます。 アプリケーションが個人データをログに記録しないように、既定ではこれは false です。 個人データ ログは、コンソール、Logcat、NSLog などの既定の出力に書き込まれることはありません。

```javascript
import msal from "@azure/msal-browser"

const msalConfig = {
    auth: {
        clientId: "enter_client_id_here",
        authority: "https://login.microsoftonline.com/common",
        knownAuthorities: [],
        cloudDiscoveryMetadata: "",
        redirectUri: "enter_redirect_uri_here",
        postLogoutRedirectUri: "enter_postlogout_uri_here",
        navigateToLoginRequestUrl: true,
        clientCapabilities: ["CP1"]
    },
    cache: {
        cacheLocation: "sessionStorage",
        storeAuthStateInCookie: false,
        secureCookies: false
    },
    system: {
        loggerOptions: {
            logLevel: msal.LogLevel.Verbose,
            loggerCallback: (level, message, containsPii) => {
                if (containsPii) {
                    return;
                }
                switch (level) {
                    case msal.LogLevel.Error:
                        console.error(message);
                        return;
                    case msal.LogLevel.Info:
                        console.info(message);
                        return;
                    case msal.LogLevel.Verbose:
                        console.debug(message);
                        return;
                    case msal.LogLevel.Warning:
                        console.warn(message);
                        return;
                }
            },
            piiLoggingEnabled: false
        },
    },
};
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-migration"} -->
## Microsoft Authentication Library (MSAL) への移行 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-migration
- Summary: Microsoft Authentication Library (MSAL) と Azure AD Authentication Library (ADAL) の違いと、MSAL への移行方法について説明します。

お使いのアプリケーションで認証と承認の機能に Azure Active Directory 認証ライブラリ (ADAL) を使用している場合は、[Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/msal) に移行する時期です。

- セキュリティ修正プログラムを含め、ADAL についてのすべての Microsoft のサポートと開発は、2023 年 6 月 30 日に終了しました。
- 廃止日より前に、ADAL 機能リリースまたは新しいプラットフォーム バージョンのリリースが計画されていませんでした。
- 2020 年 6 月 30 日以降、ADAL に新しい機能は追加されていません。

警告

Azure Active Directory 認証ライブラリ (ADAL) は非推奨です。 ADAL を使用している既存のアプリは引き続き機能しますが、Microsoft は今後 ADAL のセキュリティ修正プログラムをリリースしません。 [Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/msal/) を使用して、アプリのセキュリティを危険にさらさないようにする必要があります。

### MSAL に切り替える理由

Azure AD (v1.0) エンドポイントを使用してアプリを開発したことがある場合は、ADAL を使用している可能性が高くなります。 Microsoft ID プラットフォーム (v2.0) エンドポイントが大幅に変更されたため、新しいエンドポイント用にまったく新しいライブラリ (MSAL) が構築されました。

MSAL は、開発者が実装の詳細について心配することなく、セキュリティで保護されたソリューションを実現できるように設計されています。 これにより、トークンの取得、管理、キャッシュ、および更新が簡素化されて管理され、回復性のためのベスト プラクティスが使用されます。 MSAL を使用して、[開発するクライアント アプリケーションでの認証と承認の回復性を向上させる](https://learn.microsoft.com/ja-jp/entra/architecture/resilience-client-app?tabs=csharp#use-the-microsoft-authentication-library-msal)ことをお勧めします。

MSAL には、次の機能を含め、ADAL と比較して複数の利点があります。

| 機能 | MSAL | ADALの |
| --- | --- | --- |
| **セキュリティ** |  |  |
| 2023 年 6 月以降のセキュリティ修正プログラム | [Image: 2023 年 6 月以降のセキュリティ修正プログラム: MSAL ではこの機能が提供されます] | [Image: 2023 年 6 月以降のセキュリティ修正プログラム: ADAL ではこの機能が提供されません] |
| [継続的アクセス評価 (CAE)](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-resilience-continuous-access-evaluation) をサポートする Microsoft Graph およびその他の API のポリシーまたは重要なイベントに基づいてトークンを事前に更新および取り消す。 | [Image: 継続的アクセス評価 (CAE) をサポートする Microsoft Graph およびその他の API のポリシーまたは重要なイベントに基づいてトークンを事前に更新および取り消す: MSAL ではこの機能が提供されます] | [Image: 継続的アクセス評価 (CAE) をサポートする Microsoft Graph およびその他の API のポリシーまたは重要なイベントに基づいてトークンを事前に更新および取り消す: ADAL ではこの機能が提供されません] |
| OAuth v2.0 および OpenID Connect (OIDC) の標準への準拠 | [Image: OAuth v2.0 および OpenID Connect (OIDC) の標準への準拠: MSAL ではこの機能が提供されます] | [Image: OAuth v2.0 および OpenID Connect (OIDC) の標準への準拠: ADAL ではこの機能が提供されません] |
| **ユーザー アカウントとエクスペリエンス** |  |  |
| Microsoft Entra アカウント | [Image: Microsoft Entra アカウント - MSAL で提供される機能] | [Image: Microsoft Entra アカウント - ADAL で提供される機能] |
| Microsoft アカウント (MSA) | [Image: Microsoft アカウント (MSA): MSAL ではこの機能が提供されます] | [Image: Microsoft アカウント (MSA): ADAL ではこの機能が提供されません] |
| Azure AD B2C アカウント | [Image: Azure AD B2Cアカウント: MSAL ではこの機能が提供されます] | [Image: Azure AD B2Cアカウント: ADAL ではこの機能が提供されません] |
| 最適なシングル サインオン エクスペリエンス | [Image: 最適なシングル サインオン エクスペリエンス: MSAL ではこの機能が提供されます] | [Image: 最適なシングル サインオン エクスペリエンス: ADAL ではこの機能が提供されません] |
| **認証エクスペリエンス** |  |  |
| 事前のトークン更新による継続的アクセス評価 | [Image: トークンの事前更新: MSAL ではこの機能が提供されます] | [Image: トークンの事前更新: ADAL ではこの機能が提供されません] |
| スロットリング | [Image: 調整: MSAL ではこの機能が提供されます] | [Image: 調整: ADAL ではこの機能が提供されません] |
| 認証ブローカーのサポート | [Image: デバイスベースの条件付きアクセス ポリシー - MSAL に組み込まれている機能] | [Image: デバイスベースの条件付きアクセス ポリシー - ADAL で提供されない機能] |
| トークン保護 | [Image: トークン保護 - MSAL で提供される機能] | [Image: トークン保護 - ADAL で提供されない機能] |

### ADAL を介した MSAL の追加機能

- 所有証明トークン
- モバイルでの Microsoft Entra 証明書ベースの認証 (CBA)
- モバイル デバイス上のシステム ブラウザー
- ADAL に認証コンテキスト クラスのみが含まれている場合、MSAL はクライアント アプリ (パブリック クライアントと機密クライアント) のコレクションの概念を公開します。

### MSAL での Active Directory フェデレーション サービス (AD FS) のサポート

MSAL.NET、MSAL Java、MSAL.js、MSAL Python を使用して、Active Directory フェデレーション サービス (AD FS) (AD FS) 2019 以降からトークンを取得できます。 AD FS 2016 を含め、以前のバージョンの AD FS は MSAL ではサポートされていません。

AD FS を引き続き使用する必要がある場合は、ADAL から MSAL にアプリケーションを更新する前に、AD FS 2019 以降にアップグレードする必要があります。

### MSAL への移行方法

移行を開始する前に、認証に ADAL を使用しているアプリを特定する必要があります。 こちらの記事の手順に従って、Azure portal を使用して一覧を取得してください。

- [方法: テナントで ADAL を使用しているアプリの一覧を取得する](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-get-list-of-all-auth-library-apps)

ADAL を使用しているアプリケーションを特定した後、アプリの種類に応じて MSAL に移行します。

**シングルページ アプリ (SPA)**

- [ADAL.js から MSAL.js へ](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-compare-msal-js-and-adal-js)

**Web アプリ**

- [ADAL ノードから MSAL ノードへ](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-node-migration)
- [ADAL.NET から MSAL.NET へ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/msal-net-migration)

**ウェブAPI**

- [ADAL Java から MSAL Java へ](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/migrate-adal-msal-java)
- [ADAL Python から MSAL Python へ](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/migrate-python-adal-msal)
- [ADAL.NET から MSAL.NET へ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/msal-net-migration)

**デスクトップ アプリ**

- [ADAL Java から MSAL Java へ](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/migrate-adal-msal-java)
- [ADAL Python から MSAL Python へ](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/migrate-python-adal-msal)
- [ADAL.NET から MSAL.NET へ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/msal-net-migration)

**モバイル アプリ**

- [ADAL.Android から MSAL.Android へ](https://learn.microsoft.com/ja-jp/entra/identity-platform/migrate-android-adal-msal)
- [ADAL.iOS から MSAL.iOS へ](https://learn.microsoft.com/ja-jp/entra/msal/objc/migrate-objc-adal-msal)

**サービス/デーモン アプリ**

- [ADAL Python から MSAL Python へ](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/migrate-python-adal-msal)
- [ADAL.NET から MSAL.NET へ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/msal-net-migration)
- [ADAL ノードから MSAL ノードへ](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-node-migration)
- [ADAL Java から MSAL Java へ](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/migrate-adal-msal-java)

MSAL は、さまざまなアプリケーションの種類とシナリオをサポートします。 [いくつかのアプリケーションの種類に対する Microsoft 認証ライブラリのサポート](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries#single-page-application-spa)に関する記事を参照してください。

次のリンクからさまざまなプラットフォームの ADAL から MSAL への移行ガイドを入手できます。

- [MSAL iOS と macOS への移行](https://learn.microsoft.com/ja-jp/entra/msal/objc/migrate-objc-adal-msal)
- [MSAL Java への移行](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/migrate-adal-msal-java)
- [MSAL.js への移行](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-compare-msal-js-and-adal-js)
- [MSAL .NET への移行](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/msal-net-migration)
- [MSAL Node への移行](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-node-migration)
- [MSAL Python への移行](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/migrate-python-adal-msal)

### 移行のヘルプ

ADAL から MSAL へのアプリの移行について質問がある場合、こちらにいくつかのオプションを示しています。

- [Microsoft Q&A](https://learn.microsoft.com/ja-jp/answers/topics/azure-ad-adal-deprecation.html) で、タグ `[azure-ad-adal-deprecation]` を使用して質問を投稿する。
- ライブラリの GitHub リポジトリでイシューを開く。 各ライブラリのリポジトリへのリンクについては、MSAL の概要に関する記事の「[言語とフレームワーク](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview#msal-languages-and-frameworks)」セクションを参照してください。

アプリケーションの開発で独立系ソフトウェア ベンダー (ISV) と提携している場合は、MSAL への移行手順を把握するために、先方に直接連絡することをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-national-cloud"} -->
## 国内クラウド アプリで MSAL を使用する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-national-cloud
- Summary: Microsoft Authentication Library (MSAL) を使用すると、アプリケーション開発者はセキュリティで保護された Web API を呼び出すためにトークンを取得できます。 これらの Web API には、Microsoft Graph、他の Microsoft API、パートナー Web API、または独自の Web API を使用できます。 MSAL は、複数のアプリケーション アーキテクチャとプラットフォームをサポートします。

[国内クラウド](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud) (ソブリン クラウドとも呼ばれます) は、Azure の物理的に分離されたインスタンスです。 これらの Azure リージョンは、データ所在地、主権、コンプライアンスの要件が地理的な境界内で確実に遵守されるようにするのに役立ちます。

Microsoft の世界規模のクラウドに加えて、Microsoft Authentication Library (MSAL) を使用すると、各国のクラウドのアプリケーション開発者は、セキュリティで保護された Web API を認証して呼び出すためにトークンを取得できます。 これらの Web API には、Microsoft Graph または他の Microsoft API を使用できます。

グローバル Azure クラウドを含め、Microsoft Entra ID は次の国内クラウドにデプロイされます。

- Azure Government（アジュール・ガバメント）
- 21Vianet によって運営される Microsoft Azure
- Azure Germany ([2021 年 10 月 29 日終了](https://www.microsoft.com/cloud-platform/germany-cloud-regions))

このガイドでは、職場と学校のアカウントにサインインし、アクセス トークンを取得し、 [Azure Government クラウド](https://azure.microsoft.com/global-infrastructure/government/) 環境で Microsoft Graph API を呼び出す方法について説明します。

### Azure Germany (Microsoft Cloud Deutschland)

Warnung

Azure Germany (Microsoft Cloud Deutschland) は [、2021 年 10 月 29 日に閉鎖](https://www.microsoft.com/cloud-platform/germany-cloud-regions)されます。 その日付より前にグローバル Azure のリージョンに移行 *しないことを* 選択したサービスとアプリケーションはアクセスできなくなります。

Azure Germany からアプリケーションを移行していない場合は、 [Microsoft Entra の情報に従って Azure Germany からの移行](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/ms-cloud-germany-transition-azure-ad) を開始します。

### [前提条件]

開始する前に、これらの前提条件を満たしていることを確認してください。

#### 適切な ID を選択する

[Azure Government](https://learn.microsoft.com/ja-jp/azure/azure-government/) アプリケーションでは、Microsoft Entra Government ID と Microsoft Entra パブリック ID を使用してユーザーを認証できます。 これらの ID のいずれかを使用できるため、シナリオに対して選択する機関エンドポイントを決定します。

- Microsoft Entra Public: 組織に Microsoft 365 (パブリックまたは GCC) または別のアプリケーションをサポートする Microsoft Entra パブリック テナントが既にある場合に一般的に使用されます。
- Microsoft Entra Government: 組織に Office 365 (GCC High または DoD) をサポートする Microsoft Entra Government テナントが既にある場合、または Microsoft Entra Government で新しいテナントを作成している場合に一般的に使用されます。

決定した後は、アプリの登録を実行する場所が特別な考慮事項になります。 Azure Government アプリケーションの Microsoft Entra パブリック ID を選択した場合は、アプリケーションを Microsoft Entra パブリック テナントに登録する必要があります。

#### Azure Government サブスクリプションを取得する

Azure Government サブスクリプションを取得するには、「Azure [Government でのサブスクリプションの管理と接続](https://learn.microsoft.com/ja-jp/azure/azure-government/compare-azure-government-global-azure)」を参照してください。

Azure Government サブスクリプションをお持ちでない場合は、開始する前に [無料アカウント](https://azure.microsoft.com/global-infrastructure/government/request/) を作成してください。

特定のプログラミング言語で各国のクラウドを使用する方法の詳細については、言語に一致するタブを選択します。

## [.NET](#tab/dotnet)
MSAL.NET を使用して、ユーザーのサインイン、トークンの取得、国内クラウドでの Microsoft Graph API の呼び出しを行うことができます。

次のチュートリアルでは、ASP.NET Core Web アプリを構築する方法を示します。 このアプリでは、OpenID Connect を使用して、国内クラウドに属する組織の職場および学校アカウントでユーザーをサインインさせます。

- ユーザーをサインインさせ、トークンを取得するには、次のチュートリアルに従います。 [Microsoft ID プラットフォームを使用してソブリン クラウド内の ASP.NET Core Web アプリのサインイン ユーザーを構築します](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/tree/master/1-WebApp-OIDC/1-4-Sovereign#build-an-aspnet-core-web-app-signing-in-users-in-sovereign-clouds-with-the-microsoft-identity-platform)。
- Microsoft Graph API を呼び出すには、次のチュートリアルに従います。 [Microsoft Id プラットフォームを使用して、Microsoft National Cloud の職場および学校アカウントを使用してユーザーのサインインに代わって、ASP.NET Core Web アプリから Microsoft Graph API を呼び出](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/tree/master/2-WebApp-graph-user/2-4-Sovereign-Call-MSGraph#using-the-microsoft-identity-platform-to-call-the-microsoft-graph-api-from-an-an-aspnet-core-2x-web-app-on-behalf-of-a-user-signing-in-using-their-work-and-school-account-in-microsoft-national-cloud)します。

## [JavaScript](#tab/javascript)
ソブリンクラウドに対して MSAL.js アプリケーションを有効化するには:

- クラウドに応じて、特定のポータルにアプリケーションを登録します。 ポータルを選択する方法の詳細については、「[アプリ登録エンドポイント」](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud#app-registration-endpoints)を参照してください
- 次に説明するクラウドに応じて、構成にいくつかの変更を加えて、リポジトリの [サンプル](https://github.com/Azure-Samples/ms-identity-javascript-tutorial) のいずれかを使用します。
- アプリケーションを登録したクラウドに応じて、特定の機関を使用します。 さまざまなクラウドの機関の詳細については、 [Microsoft Entra 認証エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud#azure-ad-authentication-endpoints)を参照してください。
- Microsoft Graph API を呼び出すには、使用しているクラウドに固有のエンドポイント URL が必要です。 すべての国内クラウドの Microsoft Graph エンドポイントを検索するには、 [Microsoft Graph と Graph Explorer サービスのルート エンドポイント](https://learn.microsoft.com/ja-jp/graph/deployments#microsoft-graph-and-graph-explorer-service-root-endpoints)を参照してください。

権限の例を次に示します。

```json
"authority": "https://login.microsoftonline.us/Enter_the_Tenant_Info_Here"
```

スコープを持つ Microsoft Graph エンドポイントの例を次に示します。

```json
"endpoint" : "https://graph.microsoft.us/v1.0/me"
"scope": "User.Read"
```

ソブリン クラウドを使用してユーザーを認証し、Microsoft Graph を呼び出すための最小限のコードを次に示します。

```javascript
const msalConfig = {
    auth: {
        clientId: "Enter_the_Application_Id_Here",
        authority: "https://login.microsoftonline.us/Enter_the_Tenant_Info_Here",
        redirectUri: "/",
    }
};

// Initialize MSAL
const msalObj = new PublicClientApplication(msalConfig);

// Get token using popup experience
try {
    const graphToken = await msalObj.acquireTokenPopup({
        scopes: ["User.Read"]
    });
} catch(error) {
    console.log(error)
}

// Call the Graph API
const headers = new Headers();
const bearer = `Bearer ${graphToken}`;

headers.append("Authorization", bearer);

fetch("https://graph.microsoft.us/v1.0/me", {
    method: "GET",
    headers: headers
})
```

## [Python](#tab/python)
ソブリン クラウドに対して MSAL Python アプリケーションを有効にするには:

- クラウドに応じて、特定のポータルにアプリケーションを登録します。 ポータルを選択する方法の詳細については、「[アプリ登録エンドポイント」](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud#app-registration-endpoints)を参照してください
- 次に説明するクラウドに応じて、構成にいくつかの変更を加えて、リポジトリの [サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-python/tree/dev/sample) のいずれかを使用します。
- アプリケーションを登録したクラウドに応じて、特定の機関を使用します。 さまざまなクラウドの機関の詳細については、 [Microsoft Entra 認証エンドポイントを](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud#azure-ad-authentication-endpoints)参照してください。

    権限の例を次に示します。

    ```json
    "authority": "https://login.microsoftonline.us/Enter_the_Tenant_Info_Here"
    ```
- Microsoft Graph API を呼び出すには、使用しているクラウドに固有のエンドポイント URL が必要です。 すべての国内クラウドの Microsoft Graph エンドポイントを検索するには、 [Microsoft Graph と Graph Explorer サービスのルート エンドポイント](https://learn.microsoft.com/ja-jp/graph/deployments#microsoft-graph-and-graph-explorer-service-root-endpoints)を参照してください。

    スコープを持つ Microsoft Graph エンドポイントの例を次に示します。

    ```json
    "endpoint" : "https://graph.microsoft.us/v1.0/me"
    "scope": "User.Read"
    ```

## [ジャワ](#tab/java)
ソブリン クラウドに対して MSAL for Java アプリケーションを有効にするには:

- クラウドに応じて、特定のポータルにアプリケーションを登録します。 ポータルを選択する方法の詳細については、「[アプリ登録エンドポイント」](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud#app-registration-endpoints)を参照してください
- 次に説明するクラウドに応じて、構成にいくつかの変更を加えて、リポジトリの [サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-java/tree/dev/msal4j-sdk/src/samples) のいずれかを使用します。
- アプリケーションを登録したクラウドに応じて、特定の機関を使用します。 さまざまなクラウドの機関の詳細については、 [Microsoft Entra 認証エンドポイントを](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud#azure-ad-authentication-endpoints)参照してください。

権限の例を次に示します。

```json
"authority": "https://login.microsoftonline.us/Enter_the_Tenant_Info_Here"
```

- Microsoft Graph API を呼び出すには、使用しているクラウドに固有のエンドポイント URL が必要です。 すべての国内クラウドの Microsoft Graph エンドポイントを検索するには、 [Microsoft Graph と Graph Explorer サービスのルート エンドポイント](https://learn.microsoft.com/ja-jp/graph/deployments#microsoft-graph-and-graph-explorer-service-root-endpoints)を参照してください。

スコープを持つグラフ エンドポイントの例を次に示します。

```json
"endpoint" : "https://graph.microsoft.us/v1.0/me"
"scope": "User.Read"
```

## [Objective-C](#tab/objc)
iOS および macOS 用の MSAL を使用して各国のクラウドでトークンを取得できますが、 `MSALPublicClientApplication`の作成時に追加の構成が必要です。

たとえば、アプリケーションを国内クラウド (米国政府) のマルチテナント アプリケーションにする場合は、次のように記述できます。

```objc
MSALAADAuthority *aadAuthority =
                [[MSALAADAuthority alloc] initWithCloudInstance:MSALAzureUsGovernmentCloudInstance
                                                   audienceType:MSALAzureADMultipleOrgsAudience
                                                      rawTenant:nil
                                                          error:nil];

MSALPublicClientApplicationConfig *config =
                [[MSALPublicClientApplicationConfig alloc] initWithClientId:@"<your-client-id-here>"
                                                                redirectUri:@"<your-redirect-uri-here>"
                                                                  authority:aadAuthority];

NSError *applicationError = nil;
MSALPublicClientApplication *application =
                [[MSALPublicClientApplication alloc] initWithConfiguration:config error:&applicationError];
```

## [速い](#tab/swift)
iOS および macOS 用の MSAL を使用して各国のクラウドでトークンを取得できますが、 `MSALPublicClientApplication`の作成時に追加の構成が必要です。

たとえば、アプリケーションを国内クラウド (米国政府) のマルチテナント アプリケーションにする場合は、次のように記述できます。

```swift
let authority = try? MSALAADAuthority(cloudInstance: .usGovernmentCloudInstance, audienceType: .azureADMultipleOrgsAudience, rawTenant: nil)

let config = MSALPublicClientApplicationConfig(clientId: "<your-client-id-here>", redirectUri: "<your-redirect-uri-here>", authority: authority)
if let application = try? MSALPublicClientApplication(configuration: config) { /* Use application */}
```

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-net-system-browser-android-considerations"} -->
## Xamarin Android のシステム ブラウザーに関する考慮事項 (MSAL.NET) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-net-system-browser-android-considerations
- Summary: Microsoft Authentication Library for .NET (MSAL.NET) で Xamarin Android 上のシステム ブラウザーを使用する場合の考慮事項について説明します。

この記事では、Microsoft Authentication Library for .NET (MSAL.NET) で Xamarin Android 上のシステム ブラウザーを使用する場合に考慮すべきことについて説明します。

注

MSAL.NET バージョン 4.61.0 以降では、ユニバーサル Windows プラットフォーム (UWP)、Xamarin Android、Xamarin iOS はサポートされていません。 Xamarin アプリケーションを MAUI などの最新のフレームワークに移行することをお勧めします。 この非推奨化の詳細については、「[Xamarin および UWP 用 MSAL.NET で予定されている廃止のお知らせ](https://devblogs.microsoft.com/identity/uwp-xamarin-msal-net-deprecation/)」をお読みください。

MSAL.NET 2.4.0 Preview 以降では、MSAL.NET は Chrome 以外のブラウザーをサポートしています。 認証のために、Android デバイスに Chrome をインストールする必要がなくなりました。

カスタム タブをサポートするブラウザーを使用することをお勧めします。 これらのブラウザーの例をいくつか次に示します。

| カスタム タブをサポートするブラウザー | パッケージ名 |
| --- | --- |
| クロム | com.android.chrome |
| Microsoft Edge | com.microsoft.emmx |
| Firefox | org.mozilla.firefox の |
| エコシア | com.ecosia.android |
| キーウィ | com.kiwibrowser.browser |
| 勇ましい | com.brave.browser (英語) |

Microsoft のテストでは、カスタム タブをサポートするブラウザーが特定されただけでなく、カスタム タブをサポートしていないいくつかのブラウザーも認証用に使用できることが示されました。 これらのブラウザーには、Opera、Opera Mini、InBrowser、Maxthon などがあります。

### テストしたデバイスとブラウザー

次の表に、認証の互換性をテストしたブラウザーとデバイスの一覧を示します。

| デバイス | ブラウザー | 結果 |
| --- | --- | --- |
| ファーウェイ/One+ | クロム\* | 合格 |
| ファーウェイ/One+ | 端\* | 合格 |
| ファーウェイ/One+ | Firefoxの | 合格 |
| ファーウェイ/One+ | 勇ましい\* | 合格 |
| ワン+ | エコシア\* | 合格 |
| ワン+ | キーウィ\* | 合格 |
| ファーウェイ/One+ | オペラ | 合格 |
| ファーウェイ | オペラミニ | 合格 |
| ファーウェイ/One+ | インブラウザ | 合格 |
| ワン+ | マクソン | 合格 |
| ファーウェイ/One+ | ダックダックゴー | ユーザーによって認証が取り消された |
| ファーウェイ/One+ | UC ブラウザー | ユーザーによって認証が取り消された |
| ワン+ | イルカ | ユーザーによって認証が取り消された |
| ワン+ | CM ブラウザー | ユーザーによって認証が取り消された |
| ファーウェイ/One+ | 何もインストールされていない | AndroidActivityNotFound 例外 |

\* カスタム タブをサポートする

### 既知の問題

ユーザーのデバイス上に有効になっているブラウザーがない場合、MSAL.NET は `AndroidActivityNotFound` 例外をスローします。

- **対応策**:ユーザーに自分のデバイスのブラウザーを有効にするように依頼します。 カスタム タブをサポートするブラウザーを推奨します。

認証が失敗した場合 (たとえば、認証が DuckDuckGo で起動する場合)、MSAL.NET は `AuthenticationCanceled MsalClientException` を返します。

- **根本原因**:カスタム タブをサポートするブラウザーがデバイスで有効になっていません。 認証を完了できないブラウザーで認証が開始されました。
- **対応策**:ユーザーに自分のデバイスのブラウザーを有効にするように依頼します。 カスタム タブをサポートするブラウザーを推奨します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-node-extensions"} -->
## Microsoft Authentication Extensions for Node に関する詳細 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-node-extensions
- Summary: Microsoft Authentication Extensions for Node を使用すると、アプリケーション開発者はクロスプラットフォーム トークン キャッシュのシリアル化と永続化を実行できます。 これにより、Node 用の Microsoft Authentication Library (MSAL Node) が追加でサポートされます。

Microsoft Authentication Extensions for Node を使用すると、開発者はクロスプラットフォーム トークン キャッシュのシリアル化とディスクへの永続化を実行できます。 これにより、Node 用の Microsoft Authentication Library (MSAL) が追加でサポートされます。

[Node 用 MSAL](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-nodejs-webapp-msal) では、既定でメモリ内キャッシュがサポートされ、キャッシュのシリアル化を実行するための ICachePlugin インターフェイスが提供されますが、トークン キャッシュをディスクに格納する既定の方法は提供されません。 Microsoft Authentication Extensions for Node は、異なるプラットフォームにまたがるディスクにキャッシュを永続化するための既定の実装です。

Microsoft Authentication Extensions for Node では、次のプラットフォームがサポートされています。

- Windows - データ保護 API (DPAPI) が保護に使用されます。
- Mac - Mac のキーチェーンが使用されます。
- Linux - "Secret Service" への格納に LibSecret が使用されます。

### インストール

`msal-node-extensions` パッケージは、Node パッケージ マネージャー (NPM) で使用できます。

```bash
npm i @azure/msal-node-extensions --save
```

### トークン キャッシュを構成する

Microsoft Authentication Extensions for Node を使用してトークン キャッシュを構成するコードの例を次に示します。

```javascript
const {
  DataProtectionScope,
  Environment,
  PersistenceCreator,
  PersistenceCachePlugin,
} = require("@azure/msal-node-extensions");

// You can use the helper functions provided through the Environment class to construct your cache path
// The helper functions provide consistent implementations across Windows, Mac and Linux.
const cachePath = path.join(Environment.getUserRootDirectory(), "./cache.json");

const persistenceConfiguration = {
  cachePath,
  dataProtectionScope: DataProtectionScope.CurrentUser,
  serviceName: "<SERVICE-NAME>",
  accountName: "<ACCOUNT-NAME>",
  usePlaintextFileOnLinux: false,
};

// The PersistenceCreator obfuscates a lot of the complexity by doing the following actions for you :-
// 1. Detects the environment the application is running on and initializes the right persistence instance for the environment.
// 2. Performs persistence validation for you.
// 3. Performs any fallbacks if necessary.
PersistenceCreator.createPersistence(persistenceConfiguration).then(
  async (persistence) => {
    const publicClientConfig = {
      auth: {
        clientId: "<CLIENT-ID>",
        authority: "<AUTHORITY>",
      },

      // This hooks up the cross-platform cache into MSAL
      cache: {
        cachePlugin: new PersistenceCachePlugin(persistence),
      },
    };

    const pca = new msal.PublicClientApplication(publicClientConfig);

    // Use the public client application as required...
  }
);
```

次の表には、永続化構成のすべての引数についての説明が記載されています。

| フィールド名 | 説明 | 次の場合は必須 |
| --- | --- | --- |
| cachePath | ライブラリで読み取りと書き込みの同期に使用するロック ファイルへのパス | Windows、Mac、Linux |
| dataProtectionScope | Windows でのデータ保護範囲を指定します (現在のユーザーまたはローカル コンピューター)。 | Windows |
| serviceName | Mac または Linux (あるいはその両方) で使用されるサービス名を指定します | Mac と Linux |
| accountName | Mac または Linux (あるいはその両方) で使用されるアカウント名を指定します | Mac と Linux |
| usePlaintextFileOnLinux | LibSecret が失敗した場合に、Linux でプレーンテキストに既定で設定されるフラグ。 既定値は `false` です | Linux |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-node-migration"} -->
## Node.js アプリケーションを ADAL から MSAL に移行する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-node-migration
- Summary: Active Directory認証ライブラリ (ADAL) ではなく、認証と承認に Microsoft Authentication Library (MSAL) を使用するように既存の Node.js アプリケーションを更新する方法。

[Microsoft Authentication Library for Node](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) (MSAL ノード) が、Microsoft ID プラットフォームに登録されているアプリケーションの認証と承認を有効にするために推奨される SDK になりました。 この記事では、アプリを Active Directory Authentication Library for Node (ADAL Node) から MSAL Node に移行するために必要な重要な手順について説明します。

### 前提条件

- Node バージョン 10、12、14、16、または 18。 [バージョンのサポートに関する注意事項を](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node#node-version-support)参照してください

### アプリの登録設定を更新する

ADAL ノードを使用する場合、**Azure AD v1.0 エンドポイント**を使用していた可能性があります。 ADAL から MSAL に移行するアプリは、**Azure AD v2.0 エンドポイント**に切り替える必要があります。

### MSAL をインストールしてインポートする

1. npm を使用して MSAL Node パッケージをインストールします。

```console
  npm install @azure/msal-node
```

1. その後、ご利用のコードに MSAL Node をインポートします。

```javascript
  const msal = require('@azure/msal-node');
```

1. 最後に、ADAL Node パッケージをアンインストールし、コード内のすべての参照を削除します。

```console
  npm uninstall adal-node
```

### MSAL の初期化

ADAL ノードでは、 `AuthenticationContext` オブジェクトを初期化し、さまざまな認証フローで使用できるメソッド (Web アプリの `acquireTokenWithAuthorizationCode` など) を公開します。 初期化時に必須のパラメーターは、 **機関 URI** のみです。

```javascript
var adal = require('adal-node');

var authorityURI = "https://login.microsoftonline.com/common";
var authenticationContext = new adal.AuthenticationContext(authorityURI);
```

MSAL Node には、代わりに 2 つの代替手段があります。モバイル アプリまたはデスクトップ アプリをビルドする場合は、 `PublicClientApplication` オブジェクトをインスタンス化します。 コンストラクターは、少なくとも  パラメーターを含む`clientId`を受け取ります。 指定しない場合、MSAL は既定で機関 URI を `https://login.microsoftonline.com/common` します。

```javascript
const msal = require('@azure/msal-node');

const pca = new msal.PublicClientApplication({
        auth: {
            clientId: "YOUR_CLIENT_ID"
        }
    });
```

注

v2.0 で `https://login.microsoftonline.com/common` 機関を使用する場合、ユーザーは任意のMicrosoft Entra組織または個人の Microsoft アカウント (MSA) でサインインできるようになります。 MSAL ノードで、ログインを任意のMicrosoft Entra アカウント (ADAL ノードと同じ動作) に制限する場合は、代わりに `https://login.microsoftonline.com/organizations` を使用します。

一方、Web アプリまたはデーモン アプリを構築する場合は、 `ConfidentialClientApplication` オブジェクトをインスタンス化します。 このようなアプリでは、クライアント シークレットや証明書などの *クライアント資格情報*も指定する必要があります。

```javascript
const msal = require('@azure/msal-node');

const cca = new msal.ConfidentialClientApplication({
        auth: {
            clientId: "YOUR_CLIENT_ID",
            clientSecret: "YOUR_CLIENT_SECRET"
        }
    });
```

ADAL の`PublicClientApplication`とは異なり、`ConfidentialClientApplication`と`AuthenticationContext`の両方がクライアント ID にバインドされます。 これは、アプリケーションで使用したいさまざまなクライアント ID がある場合、それぞれに対して新しい MSAL インスタンスを作成する必要があることを意味します。 詳細については、[MSAL ノードの初期化を](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/initialize-confidential-client-application.md)参照してください。

### MSAL を構成する

Microsoft ID プラットフォームでアプリを作成する場合、アプリには認証に関連する多くのパラメーターが含まれることになります。 ADAL ノードでは、 `AuthenticationContext` オブジェクトにはインスタンス化できる構成パラメーターの数が限られていますが、残りのパラメーターはコード ( *clientSecret* など) で自由にハングします。

```javascript
var adal = require('adal-node');

var authority = "https://login.microsoftonline.com/YOUR_TENANT_ID"
var validateAuthority = true,
var cache = null;

var authenticationContext = new adal.AuthenticationContext(authority, validateAuthority, cache);
```

- `authority`: トークン機関を識別する URL
- `validateAuthority`: コードが悪意のある可能性のある機関にトークンを要求できないようにする機能
- `cache`: この AuthenticationContext インスタンスで使用されるトークン キャッシュを設定します。 このパラメーターが設定されていない場合は、既定値のインメモリ キャッシュが使用されます

一方、MSAL ノードは [Configuration 型の](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_node.html#configuration)構成オブジェクトを使用します。 これには、次のプロパティが含まれます。

```javascript
const msal = require('@azure/msal-node');

const msalConfig = {
    auth: {
        clientId: "YOUR_CLIENT_ID",
        authority: "https://login.microsoftonline.com/YOUR_TENANT_ID",
        clientSecret: "YOUR_CLIENT_SECRET",
        knownAuthorities: [],
    },
    cache: {
        // your implementation of caching
    },
    system: {
        loggerOptions: { /** logging related options */ }
    }
}

const cca = new msal.ConfidentialClientApplication(msalConfig);
```

重要な違いとして、MSAL には、機関の検証を無効にするフラグがなく、機関は必ず既定で検証されます。 要求した機関は、MSAL によって、Microsoft が認識している機関の一覧、または構成で指定した機関の一覧と比較されます。 詳細については、「[構成オプション」](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/configuration.md)を参照してください。

### MSAL API に切り替える

ADAL Node のパブリック メソッドのほとんどには、MSAL Node に同等のものがあります。

| ADAL | MSAL | メモ |
| --- | --- | --- |
| `acquireToken` | `acquireTokenSilent` | 名前が変更され、 [アカウント](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_common.html#accountinfo) オブジェクトが必要になりました |
| `acquireTokenWithAuthorizationCode` | `acquireTokenByCode` |  |
| `acquireTokenWithClientCredentials` | `acquireTokenByClientCredential` |  |
| `acquireTokenWithRefreshToken` | `acquireTokenByRefreshToken` | 有効な更新トークンの移行に役立ちます |
| `acquireTokenWithDeviceCode` | `acquireTokenByDeviceCode` | ユーザー コードの取得を抽象化するようになりました (下記参照) |
| `acquireTokenWithUsernamePassword` | `acquireTokenByUsernamePassword` |  |

ただし、ADAL Node の一部のメソッドは非推奨とされ、その一方、MSAL Node には新しいメソッドが用意されています。

| ADAL | MSAL | メモ |
| --- | --- | --- |
| `acquireUserCode` | 該当なし | `acquireTokeByDeviceCode`とマージされました (上記を参照してください) |
| 該当なし | `acquireTokenOnBehalfOf` | [OBO フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow)を抽象化する新しいメソッド |
| `acquireTokenWithClientCertificate` | 該当なし | 初期化中に証明書が割り当てられるので不要になりました ( 構成オプションを参照) |
| 該当なし | `getAuthCodeUrl` | [承認エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols#endpoints) URL の構築を抽象化する新しいメソッド |

### リソースの代わりにスコープを使用する

v1.0 と v2.0 のエンドポイントの重要な違いは、リソースへのアクセス方法に関するものです。 ADAL ノードでは、まずアプリ登録ポータルにアクセス許可を登録し、次に示すようにリソース (Microsoft Graph など) のアクセス トークンを要求します。

```javascript
authenticationContext.acquireTokenWithAuthorizationCode(
    req.query.code,
    redirectUri,
    resource, // e.g. 'https://graph.microsoft.com'
    clientId,
    clientSecret,
    function (err, response) {
        // do something with the authentication response
    }
);
```

MSAL ノードでは、 **v2.0** エンドポイントのみがサポートされます。 v2.0 エンドポイントでは、 *スコープ中心の* モデルを使用してリソースにアクセスします。 したがって、リソースのアクセス トークンを要求するときは、そのリソースのスコープも指定する必要があります。

```javascript
const tokenRequest = {
    code: req.query.code,
    scopes: ["https://graph.microsoft.com/User.Read"],
    redirectUri: REDIRECT_URI,
};

pca.acquireTokenByCode(tokenRequest).then((response) => {
    // do something with the authentication response
}).catch((error) => {
    console.log(error);
});
```

スコープ中心モデルの利点の 1 つは、動的スコープを使用 *できることです*。 v1.0 を使用してアプリケーションをビルドする場合、ユーザーがログイン時に同意するためにアプリケーションに必要なアクセス許可の完全なセット ( *静的スコープ*と呼ばれます) を登録する必要があります。 v2.0 では、スコープ パラメーターを使用して、必要な時点でアクセス許可を要求できます (そのため、 *動的スコープ*)。 これにより、ユーザーはスコープに **増分同意** を提供できます。 最初ユーザーにはアプリケーションへのサインインだけを行わせ、どのような種類のアクセスも必要としない場合、そうすることができます。 その後、ユーザーの予定表を読み取る機能が必要になった場合は、acquireToken メソッドで予定表のスコープを要求してユーザーの同意を得ることができます。 詳細については、「[リソースとスコープ](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/resources-and-scopes.md)」を参照してください。

### コールバックの代わりに Promise を使用する

ADAL Node では、認証が成功し、応答が取得された後に、すべての操作にコールバックが使用されます。

```javascript
var context = new AuthenticationContext(authorityUrl, validateAuthority);

context.acquireTokenWithClientCredentials(resource, clientId, clientSecret, function(err, response) {
    if (err) {
        console.log(err);
    } else {
        // do something with the authentication response
    }
});
```

MSAL Node では、Promise が代わりに使用されます。

```javascript
    const cca = new msal.ConfidentialClientApplication(msalConfig);

    cca.acquireTokenByClientCredential(tokenRequest).then((response) => {
        // do something with the authentication response
    }).catch((error) => {
        console.log(error);
    });
```

ES8 に付属する **async/await** 構文を使用することもできます。

```javascript
    try {
        const authResponse = await cca.acquireTokenByCode(tokenRequest);
    } catch (error) {
        console.log(error);
    }
```

### ログの有効化

ADAL Node では、コード内の任意の場所でログを別途構成します。

```javascript
var adal = require('adal-node');

//PII or OII logging disabled. Default Logger does not capture any PII or OII.
adal.logging.setLoggingOptions({
  log: function (level, message, error) {
    console.log(message);

    if (error) {
        console.log(error);
    }
  },
  level: logging.LOGGING_LEVEL.VERBOSE, // provide the logging level
  loggingWithPII: false  // Determine if you want to log personal identification information. The default value is false.
});
```

MSAL Node では、ログは構成オプションの一部であり、MSAL Node インスタンスの初期化で作成されます。

```javascript
const msal = require('@azure/msal-node');

const msalConfig = {
    auth: {
        // authentication related parameters
    },
    cache: {
        // cache related parameters
    },
    system: {
        loggerOptions: {
            loggerCallback(loglevel, message, containsPii) {
                console.log(message);
            },
            piiLoggingEnabled: false,
            logLevel: msal.LogLevel.Verbose,
        }
    }
}

const cca = new msal.ConfidentialClientApplication(msalConfig);
```

### トークンのキャッシュの有効化

ADAL Node では、インメモリ トークン キャッシュをインポートするオプションがありました。 トークン キャッシュは、 `AuthenticationContext` オブジェクトを初期化するときにパラメーターとして使用されます。

```javascript
var MemoryCache = require('adal-node/lib/memory-cache');

var cache = new MemoryCache();
var authorityURI = "https://login.microsoftonline.com/common";

var context = new AuthenticationContext(authorityURI, true, cache);
```

MSAL Node は、既定ではインメモリ トークン キャッシュを使用します。 明示的にインポートする必要はありません。メモリ内トークン キャッシュは、 `ConfidentialClientApplication` クラスと `PublicClientApplication` クラスの一部として公開されます。

```javascript
const msalTokenCache = publicClientApplication.getTokenCache();
```

重要なことは、ADAL Node を使用した以前のトークン キャッシュは、キャッシュ スキーマに互換性がないため、MSAL Node に転送できないということです。 ただし、MSAL Node で ADAL Node を使用して以前にアプリで取得した有効な更新トークンを使用することができます。 詳細については、 更新トークン に関するセクションを参照してください。

独自のキャッシュ **プラグイン**を提供することで、キャッシュをディスクに書き込むこともできます。 キャッシュ プラグインは、インターフェイス `ICachePlugin`を実装する必要があります。 ログと同様に、キャッシュは構成オプションの一部であり、MSAL Node インスタンスの初期化で作成されます。

```javascript
const msal = require('@azure/msal-node');

const msalConfig = {
    auth: {
        // authentication related parameters
    },
    cache: {
        cachePlugin // your implementation of cache plugin
    },
    system: {
        // logging related options
    }
}

const msalInstance = new ConfidentialClientApplication(msalConfig);
```

キャッシュ プラグインの例は、下のように実装できます。

```javascript
const fs = require('fs');

// Call back APIs which automatically write and read into a .json file - example implementation
const beforeCacheAccess = async (cacheContext) => {
    cacheContext.tokenCache.deserialize(await fs.readFile(cachePath, "utf-8"));
};

const afterCacheAccess = async (cacheContext) => {
    if(cacheContext.cacheHasChanged) {
        await fs.writeFile(cachePath, cacheContext.tokenCache.serialize());
    }
};

// Cache Plugin
const cachePlugin = {
    beforeCacheAccess,
    afterCacheAccess
};
```

デスクトップ [アプリなどのパブリック クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications) を開発している場合、 [Microsoft Authentication Extensions for Node](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/extensions/msal-node-extensions) には、クライアント アプリケーションがクロスプラットフォーム トークン キャッシュのシリアル化と永続化を実行するための安全なメカニズムが用意されています。 サポートされているプラットフォームは、Windows、Mac、Linux です。

注

[Microsoft Authentication Extensions for Node](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/extensions/msal-node-extensions) は、スケーリングとパフォーマンスの問題につながる可能性があるため、Web アプリケーションには推奨 **されません** 。 代わりに、Web アプリではセッションでキャッシュを永続化することをお勧めします。

### 更新トークンに関するロジックを削除する

ADAL ノードでは、更新トークン (RT) が公開されています。これにより、トークンをキャッシュし、 `acquireTokenWithRefreshToken` メソッドを使用して、これらのトークンの使用に関するソリューションを開発できます。 RT が特に関連する一般的なシナリオは次のとおりです。

- ユーザーが接続されなくなったダッシュボードの更新などのアクションをユーザーの代わりに行う実行時間の長いサービス。
- クライアントが RT を Web サービスに渡せるようにする WebFarm シナリオ (キャッシュはサーバー側ではなく、クライアント側で行われます (暗号化された Cookie))。

MSAL Node とその他の MSAL は、セキュリティ上の理由により、更新トークンは公開されません。 代わりに、MSAL がトークンの更新を処理します。 そのため、これに関するロジックを構築する必要がなくなりました。 ただし、ADAL ノードのキャッシュから以前に取得した (有効な) 更新トークンを使用して、MSAL ノードで新しいトークンセットを取得 **できます** 。 これを行うために、MSAL Node は ADAL ノードの`acquireTokenByRefreshToken`メソッドと同等の`acquireTokenWithRefreshToken`を提供します。

```javascript
var msal = require('@azure/msal-node');

const config = {
    auth: {
        clientId: "ENTER_CLIENT_ID",
        authority: "https://login.microsoftonline.com/ENTER_TENANT_ID",
        clientSecret: "ENTER_CLIENT_SECRET"
    }
};

const cca = new msal.ConfidentialClientApplication(config);

const refreshTokenRequest = {
    refreshToken: "", // your previous refresh token here
    scopes: ["https://graph.microsoft.com/.default"],
    forceCache: true,
};

cca.acquireTokenByRefreshToken(refreshTokenRequest).then((response) => {
    console.log(response);
}).catch((error) => {
    console.log(error);
});
```

詳細については、 [MSAL ノードのサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples)を参照してください。

注

上記のように MSAL ノードの `acquireTokenByRefreshToken` メソッドを使用して、まだ有効な更新トークンを使用して新しいトークンセットを取得したら、古い ADAL ノード トークン キャッシュを破棄することをお勧めします。

### エラーと例外を処理する

MSAL ノードを使用する場合、発生する可能性がある最も一般的なエラーの種類は、 `interaction_required` エラーです。 多くの場合、このエラーは対話型トークン取得のプロンプトを開始するだけで解決されます。 たとえば、 `acquireTokenSilent`を使用する場合、キャッシュされた更新トークンがない場合、MSAL Node はアクセス トークンをサイレント モードで取得できません。 同様に、アクセスしようとしている Web API には [条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview) ポリシーが設定されている可能性があり、ユーザーは [多要素認証 (MFA)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks) を実行する必要があります。 このような場合は、`acquireTokenByCode`をトリガーして`interaction_required`エラーを処理することで、ユーザーにMFAの入力を求め、解決できるようになります。

さらに、発生する可能性があるもう 1 つの一般的なエラーは `consent_required`です。これは、保護されたリソースのアクセス トークンを取得するために必要なアクセス許可がユーザーによって同意されていない場合に発生します。 `interaction_required`と同様に、`consent_required` エラーの解決策は、多くの場合、`acquireTokenByCode` メソッドを使用して対話型のトークン取得プロンプトを開始します。

### アプリを実行する

変更が完了したら、アプリを実行し、認証シナリオをテストします。

```console
npm start
```

### 例: ADAL Node または MSAL Node を使用したトークンの取得

下のスニペットは、Express.js フレームワークの機密クライアント Web アプリを示しています。 ユーザーが認証ルート `/auth` にヒットし、`/redirect` ルートを介してMicrosoft Graphのアクセス トークンを取得し、そのトークンの内容を表示するときにサインインを実行します。

| ADAL Node を使用する場合 | MSAL Node を使用する場合 |
| --- | --- |
| ```javascript<br>// Import dependencies<br>var express = require('express');<br>var crypto = require('crypto');<br>var adal = require('adal-node');<br><br>// Authentication parameters<br>var clientId = 'Enter_the_Application_Id_Here';<br>var clientSecret = 'Enter_the_Client_Secret_Here';<br>var tenant = 'Enter_the_Tenant_Info_Here';<br>var authorityUrl = 'https://login.microsoftonline.com/' + tenant;<br>var redirectUri = 'http://localhost:3000/redirect';<br>var resource = 'https://graph.microsoft.com';<br><br>// Configure logging<br>adal.Logging.setLoggingOptions({<br>    log: function (level, message, error) {<br>        console.log(message);<br>    },<br>    level: adal.Logging.LOGGING_LEVEL.VERBOSE,<br>    loggingWithPII: false<br>});<br><br>// Auth code request URL template<br>var templateAuthzUrl = 'https://login.microsoftonline.com/'<br>    + tenant + '/oauth2/authorize?response_type=code&client_id='<br>    + clientId + '&redirect_uri=' + redirectUri<br>    + '&state=<state>&resource=' + resource;<br><br>// Initialize express<br>var app = express();<br><br>// State variable persists throughout the app lifetime<br>app.locals.state = "";<br><br>app.get('/auth', function(req, res) {<br><br>    // Create a random string to use against XSRF<br>    crypto.randomBytes(48, function(ex, buf) {<br>        app.locals.state = buf.toString('base64')<br>            .replace(/\//g, '_')<br>            .replace(/\+/g, '-');<br><br>        // Construct auth code request URL<br>        var authorizationUrl = templateAuthzUrl<br>            .replace('<state>', app.locals.state);<br><br>        res.redirect(authorizationUrl);<br>    });<br>});<br><br>app.get('/redirect', function(req, res) {<br>    // Compare state parameter against XSRF<br>    if (app.locals.state !== req.query.state) {<br>        res.send('error: state does not match');<br>    }<br><br>    // Initialize an AuthenticationContext object<br>    var authenticationContext =<br>        new adal.AuthenticationContext(authorityUrl);<br><br>    // Exchange auth code for tokens<br>    authenticationContext.acquireTokenWithAuthorizationCode(<br>        req.query.code,<br>        redirectUri,<br>        resource,<br>        clientId,<br>        clientSecret,<br>        function(err, response) {<br>            res.send(response);<br>        }<br>    );<br>});<br><br>app.listen(3000, function() {<br>    console.log(`listening on port 3000!`);<br>});<br>``` | ```javascript<br>// Import dependencies<br>const express = require("express");<br>const msal = require('@azure/msal-node');<br><br>// Authentication parameters<br>const config = {<br>    auth: {<br>        clientId: "Enter_the_Application_Id_Here",<br>        authority: "https://login.microsoftonline.com/Enter_the_Tenant_Info_Here",<br>        clientSecret: "Enter_the_Client_Secret_Here"<br>    },<br>    system: {<br>        loggerOptions: {<br>            loggerCallback(loglevel, message, containsPii) {<br>                console.log(message);<br>            },<br>            piiLoggingEnabled: false,<br>            logLevel: msal.LogLevel.Verbose,<br>        }<br>    }<br>};<br><br>const REDIRECT_URI = "http://localhost:3000/redirect";<br><br>// Initialize MSAL Node object using authentication parameters<br>const cca = new msal.ConfidentialClientApplication(config);<br><br>// Initialize express<br>const app = express();<br><br>app.get('/auth', (req, res) => {<br><br>    // Construct a request object for auth code<br>    const authCodeUrlParameters = {<br>        scopes: ["user.read"],<br>        redirectUri: REDIRECT_URI,<br>    };<br><br>    // Request auth code, then redirect<br>    cca.getAuthCodeUrl(authCodeUrlParameters)<br>        .then((response) => {<br>            res.redirect(response);<br>        }).catch((error) => res.send(error));<br>});<br><br>app.get('/redirect', (req, res) => {<br><br>    // Use the auth code in redirect request to construct<br>    // a token request object<br>    const tokenRequest = {<br>        code: req.query.code,<br>        scopes: ["user.read"],<br>        redirectUri: REDIRECT_URI,<br>    };<br><br>    // Exchange the auth code for tokens<br>    cca.acquireTokenByCode(tokenRequest)<br>        .then((response) => {<br>            res.send(response);<br>        }).catch((error) => res.status(500).send(error));<br>});<br><br>app.listen(3000, () =><br>    console.log(`listening on port 3000!`));<br>``` |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-overview"} -->
## Microsoft Authentication Library (MSAL) の概要 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview
- Summary: Microsoft Authentication Library (MSAL) を使用すると、アプリケーション開発者はセキュリティで保護された Web API を呼び出すためにトークンを取得できます。 これらの Web API には、Microsoft Graph、その他の Microsoft API、サード パーティの Web API、または、独自の Web API が含まれます。 MSAL は、複数のアプリケーション アーキテクチャとプラットフォームをサポートします。

Microsoft Authentication Library (MSAL) を使用すると、ユーザーを認証し、セキュリティで保護された Web API にアクセスするため、開発者は Microsoft ID プラットフォームから[セキュリティ トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary#security-token)を取得できます。 これは、Microsoft Graph、その他の Microsoft API、サード パーティの Web API、または、独自の Web API へのセキュリティで保護されたアクセスを提供するために使用できます。 MSAL は、.NET、JavaScript、Java、Python、Android、iOS などの、さまざまなアプリケーション アーキテクチャとプラットフォームをサポートします。

MSAL では、セキュリティ トークンを取得する複数の方法が、多くのプラットフォームで一貫した API を使って提供されています。 MSAL の使用には次のような利点があります。

- アプリケーションでプロトコルに対して OAuth ライブラリまたはコードを直接使用する必要はありません。
- ユーザーやアプリケーション (プラットフォームに適用できるとき) の代わりにトークンを取得できます。
- 自動的にトークン キャッシュを維持し、有効期限が近づいたトークンの更新を処理します。
- どの対象ユーザーがアプリケーションにサインインするかを指定するのに役立ちます。 サインイン対象ユーザーには、個人の Microsoft アカウント、Microsoft Entra 外部 ID を持つソーシャル ID、職場、学校、ソブリン クラウドや国内クラウドのユーザーを含めることができます。
- 構成ファイルからアプリケーションを設定する作業を支援します。
- アクション可能な例外、ログ記録、テレメトリを公開することでアプリの問題解決を支援します。

| アプリケーションの種類とシナリオ | チュートリアル |
| --- | --- |
| シングル ページ アプリ (JavaScript) | [チュートリアル: React シングルページ アプリケーション (SPA) にユーザーをサインインさせる](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-react-prepare-app) |
| Web アプリケーション | [チュートリアル: ASP.NET Core Web アプリケーションにユーザーをサインインさせる](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-dotnet-prepare-app) |
| Web API | [チュートリアル: ASP.NET Core API に保護されたエンドポイントを実装する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-api-dotnet-register-app) |
| モバイルおよびネイティブ アプリケーション | [モバイル アプリケーションが、対話形式でサインインしたユーザーの代わりに Web API を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-mobile-app-configuration) |
| デーモンとサーバー側アプリケーション | [デスクトップ/サービス デーモン アプリケーションがそれ自体の代理として Web API を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-app-configuration) |

### MSAL 言語とフレームワーク

次のドキュメントを参照し、さまざまな MSAL ライブラリについてさらに学習できます。

| MSAL のドキュメント | MSAL ライブラリ | サポートされているプラットフォームとフレームワーク |
| --- | --- | --- |
| [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/) | [MSAL.NET](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet) | .NET Framework、.NET、.NET MAUI、WINUI |
| [MSAL for ANDROID](https://github.com/AzureAD/microsoft-authentication-library-for-android/tree/dev/docs) | [MSAL for ANDROID](https://github.com/AzureAD/microsoft-authentication-library-for-android) | Android |
| [MSAL アンギュラー](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-angular/) | [MSAL アンギュラー](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-angular) | Angular と Angular.js のフレームワークを使用したシングルページ アプリ |
| [iOS および macOS 用の MSAL](https://github.com/AzureAD/microsoft-authentication-library-for-objc/tree/dev/docs) | [iOS および macOS 用の MSAL](https://github.com/AzureAD/microsoft-authentication-library-for-objc) | iOS と macOS |
| [MSAL Java](https://learn.microsoft.com/ja-jp/entra/msal/java/) | [MSAL Java](https://github.com/AzureAD/microsoft-authentication-library-for-java) | Windows、macOS、Linux |
| [MSAL.js](https://learn.microsoft.com/ja-jp/javascript/api/overview/msal-overview) | [MSAL.js](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-browser) | Vue.js、Ember.js、Durandal.js など、JavaScript と TypeScript のフレームワーク |
| [MSAL ノード](https://learn.microsoft.com/ja-jp/javascript/api/%40azure/msal-node/) | [MSAL ノード](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) | Express を使用した Web アプリ、Electron を使用したデスクトップ アプリ、クロスプラットフォーム コンソール アプリ |
| [MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python/) | [MSAL Python](https://github.com/AzureAD/microsoft-authentication-library-for-python) | Windows、macOS、Linux |
| [MSAL React](https://learn.microsoft.com/ja-jp/javascript/api/%40azure/msal-react/) | [MSAL React](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-react) | React と React ベースのライブラリ (Next.js、Gatsby.js) を使用したシングルページ アプリ |
| [MSAL Go (プレビュー)](https://learn.microsoft.com/ja-jp/entra/msal/go/) | [MSAL Go (プレビュー)](https://github.com/AzureAD/microsoft-authentication-library-for-go) | Windows、macOS、Linux |

重要

Active Directory 認証ライブラリ (ADAL) のサポートは終了しました。 お客様は、アプリケーションが MSAL に移行されていることを確認する必要があります。 MSAL は、Microsoft の個人用アカウントと職場アカウントを 1 つの認証システムに一体化したものである Microsoft ID プラットフォーム (v2.0) エンドポイントと統合します。 ADAL は、個人用アカウントをサポートしていない v1.0 エンドポイントと統合します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-shared-devices"} -->
## 共有デバイス モードの概要 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-shared-devices
- Summary: Microsoft Entra ID の共有デバイス モード機能を使用して、現場担当者のデバイス共有を有効にする方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

共有デバイス モード (SDM) は、組織が iOS、iPadOS、または Android デバイスを複数の従業員の間で共有して使えるように構成できる Microsoft Entra ID 機能です。これは、現場作業者の環境で一般的なプラクティスです。 SDM を使用すると、従業員は 1 回サインインすれば、他の従業員のデータにアクセスすることなく、サポート対象のすべてのアプリケーションのデータにアクセスできます。 シフトまたはタスクの完了後に従業員がサインアウトすると、デバイスとサポートされているすべてのアプリケーションから自動的にサインアウトされ、デバイスは次のユーザーに対応できるようになります。

### 共有デバイスモードを使用する理由

従業員が共有のデバイス間で組織のアプリを使用できるようにするには、開発者は、合理化され、セキュリティで保護されたユーザー エクスペリエンスを促進する必要があります。 従業員が共有プールからデバイスを選択し、1 つのジェスチャでサインインして、シフト中にそのデバイスを "自分のデバイス" にできるようにする必要があります。 従業員はシフトの終了時に、別のジェスチャを実行して、デバイスを共有デバイス プールに返す前に、デバイスからグローバルにサインアウトすることができます。 共有デバイス モードを有効にすると、次のような利点があります。

- **シングル サインオン:** 共有デバイス モードをサポートするいずれかのアプリにユーザーがサインインし、資格情報を再入力することなく、SDM でサポートされている他のすべてのアプリ間でシームレスな認証を取得できるようにします。 共有デバイス上の初回実行エクスペリエンス (FRE) 画面からユーザーを除外します。
- **シングル サインアウト:** SDM でサポートされている各アプリケーションから個別にサインアウトする必要なく、ユーザーがデバイスからサインアウトできるようにします。 サインアウトすると、提供されたアプリでキャッシュされたユーザー データが確実にクリーンアップされるので、ユーザーは自分のデータが次のデバイス ユーザーに表示されることはないことを確信できます。
- **条件付きアクセス ポリシーによるセキュリティのサポート:** 共有デバイスで特定の条件付きアクセス ポリシーをターゲットにする機能を管理者に提供し、共有デバイスが内部コンプライアンス標準を満たしている場合にのみ従業員が会社のデータにアクセスできるようにします。

### サポートされているシナリオとサポートされていないシナリオ

共有デバイス モード機能では、次のシナリオがサポートされます。

- ユーザーは、Microsoft Entra ID 資格情報を使用して Android または iOS/iPadOS デバイス上の共有デバイス モードでサポートされているアプリケーション (基幹業務アプリ、サード パーティのランチャー アプリ、または Microsoft アプリ) にサインインし、デバイス上のすべての共有デバイス モードでサポートされているアプリに自動的にサインオンします。
- ユーザーは、Android または iOS/iPadOS デバイス上の共有デバイス モードでサポートされているアプリケーション (基幹業務、サード パーティのランチャー アプリ、または Microsoft アプリ) からサインアウトし、デバイス上のサポートされているすべての SDM からログアウトします。
- 管理者が、デバイスをモバイル デバイス管理 (MDM) に登録し、準拠する必要がある許可を使用して条件付きアクセス ポリシーを設定した場合、ユーザーは、そのデバイスが準拠している場合にのみ SDM でサポートされるアプリケーションにサインインできます。

注記

ユーザーが共有デバイス モードをサポートしていないアプリケーションにサインインした場合は、シングル サインオンとシングル サインアウトの利点は得られません。

### 共有デバイス モードの実装における管理者と開発者の役割

共有デバイス モード機能を活用するには、クラウド デバイス管理者とアプリケーション開発者が協力して作業します。

**デバイス管理者**は、手動でデバイスを共有デバイス モードに設定するか、Microsoft Intune のようなモバイル デバイス管理 (MDM) プロバイダーを使用して、デバイスの共有を準備します。 推奨されるオプションは、MDM を使用することです。これにより、ゼロタッチ プロビジョニングを使用して共有デバイス モードで大規模にデバイスをセットアップできます。 MDM は、共有デバイス モードが有効になっているデバイスに Microsoft Authenticator アプリをプッシュするように構成されています。 iOS デバイスでは、MDM では、共有デバイス モードに必要な Microsoft Enterprise シングル サインオン (SSO) プラグインも有効になります。

次のガイドでは、Intune を使用して共有デバイス モードでデバイスを設定する方法について詳しく説明しています。

- [Android Enterprise 専用デバイスの Intune 登録を設定する](https://learn.microsoft.com/ja-jp/mem/intune/enrollment/android-kiosk-enroll)
- [共有デバイス モードで iOS デバイスと iPadOS デバイスの登録を設定する](https://learn.microsoft.com/ja-jp/mem/intune/enrollment/automated-device-enrollment-shared-device-mode)。

サポートされているサード パーティの MDM を使用して、共有デバイス モードでデバイスを設定することもできます。 Android で共有デバイス モードをサポートするサード パーティ製 MDM の一覧については、「[共有デバイス モードをサポートするサード パーティ製 MDM](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-android-shared-devices#third-party-mdms-that-support-shared-device-mode)」を参照してください。

手動セットアップは、パイロット プログラムや小規模なデプロイに便利なツールです。 クラウド デバイス管理者のアクセス権が必要で、各デバイスで実行する必要があります。

**アプリケーション開発者**は、Microsoft 認証ライブラリ (MSAL) を使用して、[単一アカウントのパブリック クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-multi-account#single-account-public-client-application)に共有デバイス モードのサポートを追加します。 MSAL を使用すると、デバイスの状態とデバイス上のユーザーのシグナルに基づいてアプリの動作を変更できます。 たとえば、アプリケーションは、アプリケーションが使用されるたびにデバイス上のユーザーの状態を確認し、ユーザーが変更された場合は前のユーザーのデータをクリアします。 ユーザーの変更時に、前のユーザーのデータがクリアされ、アプリケーションで表示されているキャッシュされたデータがすべて削除されるようにする必要があります。

開発者は、すべてのデータ損失防止シナリオをサポートするために、[Intune App SDK](https://learn.microsoft.com/ja-jp/mem/intune/developer/app-sdk) と統合することも強くお勧めします。 Intune App SDK を使用すると、開発者はアプリケーションで [Intune App Protection ポリシー](https://learn.microsoft.com/ja-jp/mem/intune/apps/app-protection-policy)をサポートできます。 Microsoft は、Intune の [選択的ワイプ](https://learn.microsoft.com/ja-jp/mem/intune/developer/app-sdk-android-phase5#selective-wipe)機能と統合し、サインアウト時に [iOS でユーザー登録を解除する](https://learn.microsoft.com/ja-jp/mem/intune/developer/app-sdk-ios-phase1#deregister-user-accounts)ことを推奨します。

共有デバイス モードのサポートは、アプリケーションの機能のアップグレードとして考える必要があります。また、同じデバイスを複数のユーザー間で使用する環境への導入を拡大できます。

注記

共有デバイス モードをサポートする Microsoft アプリケーションの場合、共有デバイス モードが有効なデバイスにインストールする以外、他に変更を加える必要はありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/multi-service-web-app-access-microsoft-graph-as-app"} -->
## チュートリアル - Web アプリからアプリとして Microsoft Graph にアクセスする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-access-microsoft-graph-as-app
- Summary: このチュートリアルでは、マネージド ID を使って、Azure App Service で実行されている Web アプリから Microsoft Graph のデータにアクセスする方法について説明します。

Azure App Service で実行されている Web アプリから Microsoft Graph にアクセスする方法について説明します。

[Image: Microsoft Graph へのアクセスを示す図]

Web アプリに代わって Microsoft Graph を呼び出すとします。 Web アプリにデータへのアクセスを提供するより安全な方法は、[システム割り当てマネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) を使用することです。 Microsoft Entra ID のマネージド ID を使用すると、App Service は、アプリの資格情報を必要とせずに、ロールベースのアクセス制御 (RBAC) を使用してリソースにアクセスできます。 マネージド ID を対象の Web アプリに割り当てると、Azure では証明書の作成と配布が行われます。 シークレットまたはアプリの資格情報の管理について心配する必要はありません。

このチュートリアルでは、次の操作を行います。

- Web アプリ上でシステム割り当てマネージド ID を作成する。
- Microsoft Graph API のアクセス許可をマネージド ID に追加する。
- マネージド ID を使用して Web アプリから Microsoft Graph を呼び出す。

[Azure サブスクリプション](https://learn.microsoft.com/ja-jp/azure/guides/developer/azure-developer-guide#understanding-accounts-subscriptions-and-billing)をお持ちでない場合は、開始する前に [Azure 無料アカウント](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)を作成してください。

### 前提条件

- [App Service の認証および承認モジュールが有効になっている](https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-authentication-app-service) Azure App Service で実行されている Web アプリケーション。

### アプリのマネージド ID を有効にする

Visual Studio を使用して Web アプリを作成して発行すると、アプリでマネージド ID が有効になります。 App Service で、左ペインの **[ID]** を選択し、 **[システム割り当て済み]** を選択します。 **[状態]** が **[オン]** に設定されていることを確認します。 そうでない場合は、 **[保存]** を選択し、 **[はい]** を選択して、システム割り当てマネージド ID を有効にします。 マネージド ID が有効になると、状態が **[オン]** に設定され、オブジェクト ID が使用可能になります。

**[オブジェクト ID]** の値をメモしておきます。これは、次の手順で必要になります。

[Image: システム割り当て ID を示すスクリーンショット。]

### Microsoft Graph へのアクセス権を付与する

Microsoft Graph にアクセスする場合、実行する操作に対する適切なアクセス許可がマネージド ID に与えられている必要があります。 現時点では、Microsoft Entra 管理センターを通してこのようなアクセス許可を割り当てるオプションはありません。 次のスクリプトを使用すると、要求された Microsoft Graph API のアクセス許可をマネージド ID サービス プリンシパル オブジェクトに追加できます。

## [PowerShellの](#tab/azure-powershell)
```powershell
# Install the module.
# Install-Module Microsoft.Graph -Scope CurrentUser

# The tenant ID
$TenantId = "aaaabbbb-0000-cccc-1111-dddd2222eeee"

# The name of your web app, which has a managed identity.
$webAppName = "SecureWebApp-20201106120003" 
$resourceGroupName = "SecureWebApp-20201106120003ResourceGroup"

# The name of the app role that the managed identity should be assigned to.
$appRoleName = "User.Read.All"

# Get the web app's managed identity's object ID.
Connect-AzAccount -Tenant $TenantId
$managedIdentityObjectId = (Get-AzWebApp -ResourceGroupName $resourceGroupName -Name $webAppName).identity.principalid

Connect-MgGraph -TenantId $TenantId -Scopes 'Application.Read.All','AppRoleAssignment.ReadWrite.All'

# Get Microsoft Graph app's service principal and app role.
$serverApplicationName = "Microsoft Graph"
$serverServicePrincipal = (Get-MgServicePrincipal -Filter "DisplayName eq '$serverApplicationName'")
$serverServicePrincipalObjectId = $serverServicePrincipal.Id

$appRoleId = ($serverServicePrincipal.AppRoles | Where-Object {$_.Value -eq $appRoleName }).Id

# Assign the managed identity access to the app role.
New-MgServicePrincipalAppRoleAssignment `
    -ServicePrincipalId $managedIdentityObjectId `
    -PrincipalId $managedIdentityObjectId `
    -ResourceId $serverServicePrincipalObjectId `
    -AppRoleId $appRoleId
```

## [Azure CLI](#tab/azure-cli)
```azurecli
az login

webAppName="SecureWebApp-20201106120003"

spId=$(az resource list -n $webAppName --query [*].identity.principalId --out tsv)

graphResourceId=$(az ad sp list --display-name "Microsoft Graph" --query [0].id --out tsv)

appRoleId=$(az ad sp list --display-name "Microsoft Graph" --query "[0].appRoles[?value=='User.Read.All' && contains(allowedMemberTypes, 'Application')].id" --output tsv)

uri=https://graph.microsoft.com/v1.0/servicePrincipals/$spId/appRoleAssignments

body="{'principalId':'$spId','resourceId':'$graphResourceId','appRoleId':'$appRoleId'}"

az rest --method post --uri $uri --body $body --headers "Content-Type=application/json"
```

---

スクリプトを実行した後、[Microsoft Entra 管理センター](https://entra.microsoft.com)で、要求された API のアクセス許可がマネージド ID に割り当てられていることを確認できます。

**[アプリケーション]** に移動してから、**[エンタープライズ アプリケーション]** を選択します。 このペインには、テナント内のすべてのサービス プリンシパルが表示されます。 "アプリケーションの種類 == マネージド ID" の**フィルターを追加**し、マネージド ID のサービス プリンシパルを選択します。

このチュートリアルに従っている場合は、同じ表示名 (例: SecureWebApp2020094113531) の 2 つのサービス プリンシパルがあります。 "**ホームページ URL**" を持つサービス プリンシパルは、対象のテナント内の Web アプリを表します。 **[マネージド ID]** に表示されるサービス プリンシパルには、一覧に*ホームページ URL* を含める必要は "ありません"。また、**オブジェクト ID** は、**前の手順**のマネージド ID のオブジェクト ID の値に一致する必要があります。

マネージド ID のサービス プリンシパルを選択します。

[Image: [すべてのアプリケーション] オプションを示すスクリーンショット。]

**[概要]** で **[アクセス許可]** を選択すると、Microsoft Graph に対する追加のアクセス許可が表示されます。

[Image: [アクセス許可] ペインを示すスクリーンショット。]

### Microsoft Graph の呼び出し

## [C#](#tab/programming-language-csharp)
[ChainedTokenCredential](https://learn.microsoft.com/ja-jp/dotnet/api/azure.identity.chainedtokencredential) クラス、[ManagedIdentityCredential](https://learn.microsoft.com/ja-jp/dotnet/api/azure.identity.managedidentitycredential) クラス、および [EnvironmentCredential](https://learn.microsoft.com/ja-jp/dotnet/api/azure.identity.environmentcredential) クラスは、Microsoft Graph に対する要求をコードで承認するためにトークン資格情報を取得する際に使用されます。 [ChainedTokenCredential](https://learn.microsoft.com/ja-jp/dotnet/api/azure.identity.chainedtokencredential) クラスのインスタンスを作成します。これにより、トークンを取得するために App Service 環境でのマネージド ID、または開発環境変数が使用され、そのトークンがサービス クライアントにアタッチされます。 次のコード例では、認証済みのトークン資格情報を取得し、それを使用して、グループ内のユーザーを取得するサービス クライアント オブジェクトを作成します。

このコードをサンプル アプリケーションの一部として見る場合は、[GitHub 上のサンプル](https://github.com/Azure-Samples/ms-identity-easyauth-dotnet-storage-graphapi/tree/main/3-WebApp-graphapi-managed-identity)を参照してください。

#### Microsoft.Identity.Web.GraphServiceClient クライアント ライブラリ パッケージをインストールする

.NET コマンド ライン インターフェイス (CLI) または Visual Studio のパッケージ マネージャー コンソールを使って、[Microsoft.Graph](https://www.nuget.org/packages/Microsoft.Graph/) と [Microsoft.Identity.Web.GraphServiceClient NuGet](https://www.nuget.org/packages/Microsoft.Identity.Web.GraphServiceClient) パッケージをプロジェクトにインストールします。

##### .NET コマンドライン インターフェイス (CLI)

コマンド ラインを開き、プロジェクト ファイルが含まれているディレクトリに切り替えます。

インストール コマンドを実行します。

```dotnetcli
dotnet add package Microsoft.Identity.Web.GraphServiceClient
dotnet add package Microsoft.Graph
```

##### パッケージ マネージャー コンソール

Visual Studio でプロジェクトまたはソリューションを開き、 **[ツール]**&gt;**[NuGet パッケージ マネージャー]**&gt;**[パッケージ マネージャー コンソール]** コマンドを使用してコンソールを開きます。

インストール コマンドを実行します。

```powershell
Install-Package Microsoft.Identity.Web.GraphServiceClient
Install-Package Microsoft.Graph
```

#### 例

```csharp
using System;
using System.Collections.Generic;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc.RazorPages;
using Microsoft.Extensions.Logging;
using Microsoft.Graph;
using Azure.Identity;

...

public IList<MSGraphUser> Users { get; set; }

public async Task OnGetAsync()
{
    // Create the Graph service client with a ChainedTokenCredential which gets an access
    // token using the available Managed Identity or environment variables if running
    // in development.
    var credential = new ChainedTokenCredential(
        new ManagedIdentityCredential(),
        new EnvironmentCredential());

    string[] scopes = new[] { "https://graph.microsoft.com/.default" };

    var graphServiceClient = new GraphServiceClient(
        credential, scopes);

    List<MSGraphUser> msGraphUsers = new List<MSGraphUser>();
    try
    {
        //var users = await graphServiceClient.Users.Request().GetAsync();
        var users = await graphServiceClient.Users.GetAsync();
        foreach (var u in users.Value)
        {
            MSGraphUser user = new MSGraphUser();
            user.userPrincipalName = u.UserPrincipalName;
            user.displayName = u.DisplayName;
            user.mail = u.Mail;
            user.jobTitle = u.JobTitle;

            msGraphUsers.Add(user);
        }
    }
    catch (Exception ex)
    {
        string msg = ex.Message;
    }

    Users = msGraphUsers;
}
```

## [Node.js](#tab/programming-language-nodejs)
@azure/identity パッケージの `DefaultAzureCredential` クラスは、Azure Storage に対する要求をコードで承認するために使用するトークン資格情報を取得する際に使用されます。 `DefaultAzureCredential` クラスのインスタンスを作成します。これは、マネージド ID を使用し、トークンを取得してサービス クライアントにアタッチします。 次のコード例では、認証済みのトークン資格情報を取得し、それを使用して、グループ内のユーザーを取得するサービス クライアント オブジェクトを作成します。

#### 例

```nodejs
const graphHelper = require('../utils/graphHelper');
const { DefaultAzureCredential } = require("@azure/identity");

exports.getUsersPage = async(req, res, next) => {

    const defaultAzureCredential = new DefaultAzureCredential();
    
    try {
        const tokenResponse = await defaultAzureCredential.getToken("https://graph.microsoft.com/.default");

        const graphClient = graphHelper.getAuthenticatedClient(tokenResponse.token);

        const users = await graphClient
            .api('/users')
            .get();

        res.render('users', { user: req.session.user, users: users });   
    } catch (error) {
        next(error);
    }
}
```

Microsoft Graph に対してクエリを実行するために、このサンプルでは [Microsoft Graph JavaScript SDK](https://github.com/microsoftgraph/msgraph-sdk-javascript) を使用します。

```nodejs
getAuthenticatedClient = (accessToken) => {
    // Initialize Graph client
    const client = graph.Client.init({
        // Use the provided access token to authenticate requests
        authProvider: (done) => {
            done(null, accessToken);
        }
    });

    return client;
}
```

---

### リソースをクリーンアップする

このチュートリアルを完了し、Web アプリや関連するリソースが不要になった場合は、[作成したリソースをクリーンアップ](https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-clean-up-resources)します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/multi-service-web-app-access-microsoft-graph-as-user"} -->
## チュートリアル - Web アプリからユーザーとして Microsoft Graph にアクセスする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-access-microsoft-graph-as-user
- Summary: このチュートリアルでは、サインインしているユーザーに代わって Web アプリから Microsoft Graph のデータにアクセスする方法について説明します。

Azure App Service で実行されている Web アプリから Microsoft Graph にアクセスする方法について説明します。

[Image: Microsoft Graph へのアクセスを示す図。]

Web アプリから Microsoft Graph へのアクセスを追加し、サインインしているユーザーとしてなんらかのアクションを実行するとします。 このセクションでは、委任されたアクセス許可を Web アプリに付与し、サインインしているユーザーのプロファイル情報を Microsoft Entra ID から取得する方法について説明します。

このチュートリアルでは、次の操作を行います。

- 委任されたアクセス許可を Web アプリに付与する。
- サインインしているユーザーに代わって Web アプリから Microsoft Graph を呼び出す。

[Azure サブスクリプション](https://learn.microsoft.com/ja-jp/azure/guides/developer/azure-developer-guide#understanding-accounts-subscriptions-and-billing)をお持ちでない場合は、開始する前に [Azure 無料アカウント](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)を作成してください。

### 前提条件

- [App Service 認証/承認モジュールが有効になっている Azure App Service](https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-authentication-app-service) で実行されている Web アプリケーション。

### Microsoft Graph を呼び出すためのアクセスをフロントエンドに許可する

Web アプリで認証と承認を有効にしたので、その Web アプリは Microsoft ID プラットフォームに登録され、Microsoft Entra アプリケーションでサポートされます。 この手順では、ユーザーに代わって Microsoft Graph にアクセスするためのアクセス許可を Web アプリに付与します (技術的には、ユーザーに代わって Microsoft Graph の Microsoft Entra アプリケーションにアクセスするためのアクセス許可を Web アプリの Microsoft Entra アプリケーションに付与します。)

[Microsoft Entra 管理センター](https://entra.microsoft.com) メニューで、[アプリケーション] を選択**します**。

[ **アプリの登録**&gt;**所有者アプリケーション**&gt;**このディレクトリ内のすべてのアプリケーションを表示**するを選択します。 Web アプリ名を選択し、[ **API のアクセス許可**] を選択します。

[ **アクセス許可の追加]** を選択し、Microsoft API と Microsoft Graph を選択します。

[ **委任されたアクセス許可**] を選択し、一覧から **[User.Read** ] を選択します。 [ **アクセス許可の追加] を選択します**。

### 使用可能なアクセス トークンを返すように App Service を構成する

これで、サインインしているユーザーとして Microsoft Graph にアクセスするために必要なアクセス許可が Web アプリに付与されました。 この手順では、Microsoft Graph にアクセスする場合に使用可能なアクセス トークンが提供されるように、App Service の認証および承認を構成します。 この手順では、ダウンストリーム サービス (Microsoft Graph) の User.Read スコープを追加する必要があります: `https://graph.microsoft.com/User.Read`。

重要

使用可能なアクセス トークンを返すように App Service を構成していない場合、コードで Microsoft Graph API を呼び出したときに `CompactToken parsing failed with error code: 80049217` エラーが発生します。

## [Azure リソース エクスプローラー](#tab/azure-resource-explorer)
[Azure リソース エクスプローラー](https://resources.azure.com/)に移動し、リソース ツリーを使用して、Web アプリを見つけます。 リソース URL は、`https://resources.azure.com/subscriptions/subscriptionId/resourceGroups/SecureWebApp/providers/Microsoft.Web/sites/SecureWebApp20200915115914` のようになります。

リソース ツリーで対象の Web アプリが選択された状態で、Azure Resource Explorer が開きます。 ページの上部にある **[読み取り/書き込み** ] を選択して、Azure リソースの編集を有効にします。

左側のブラウザーで、 **config**&gt;**authsettingsV2** にドリルダウンします。

**authsettingsV2** ビューで、[**編集]** を選択します。 **identityProviders**&gt; の**ログイン** セクションを見つけて、**loginParameters** 設定を追加します:`"loginParameters":[ "response_type=code id_token","scope=openid offline_access profile https://graph.microsoft.com/User.Read" ]`。

```json
"identityProviders": {
    "azureActiveDirectory": {
      "enabled": true,
      "login": {
        "loginParameters":[
          "response_type=code id_token",
          "scope=openid offline_access profile https://graph.microsoft.com/User.Read"
        ]
      }
    }
  }
},
```

**PUT** を選択して設定を保存します。 この設定が有効になるまでに数分かかる場合があります。 これで、適切なアクセス トークンを使用して Microsoft Graph にアクセスするように Web アプリが構成されました。 これを行わないと、Microsoft Graph から、コンパクトなトークンの形式が正しくないことを示すエラーが返されます。

## [Azure CLI](#tab/azure-cli)
Azure CLI を使用して App Service Web App REST API を呼び出し、Web アプリが Microsoft Graph を呼び出すことができるように認証構成設定を [取得](https://learn.microsoft.com/ja-jp/rest/api/appservice/web-apps/get-auth-settings) および [更新](https://learn.microsoft.com/ja-jp/rest/api/appservice/web-apps/update-auth-settings) します。 コマンド ウィンドウを開き、Azure CLI にログインします。

```azurecli
az login
```

既存の 'config/authsettingsv2' 設定を取得し、ローカル *authsettings.json* ファイルに保存します。

```azurecli
az rest --method GET --url '/subscriptions/{SUBSCRIPTION_ID}/resourceGroups/{RESOURCE_GROUP}/providers/Microsoft.Web/sites/{WEBAPP_NAME}/config/authsettingsv2/list?api-version=2020-06-01' > authsettings.json
```

好みのテキスト エディターを使用して、authsettings.json ファイルを開きます。 **identityProviders**&gt; の**ログイン** セクションを見つけて、**loginParameters** 設定を追加します:`"loginParameters":[ "response_type=code id_token","scope=openid offline_access profile https://graph.microsoft.com/User.Read" ]`。

```json
"identityProviders": {
    "azureActiveDirectory": {
      "enabled": true,
      "login": {
        "loginParameters":[
          "response_type=code id_token",
          "scope=openid offline_access profile https://graph.microsoft.com/User.Read"
        ]
      }
    }
  }
},
```

*authsettings.json* ファイルに変更を保存し、ローカル設定を Web アプリにアップロードします。

```azurecli
az rest --method PUT --url '/subscriptions/{SUBSCRIPTION_ID}/resourceGroups/{RESOURCE_GROUP}/providers/Microsoft.Web/sites/{WEBAPP_NAME}/config/authsettingsv2?api-version=2020-06-01' --body @./authsettings.json
```

---

### Microsoft Graph の呼び出し

Web アプリに必要なアクセス許可が付与され、さらに Microsoft Graph のクライアント ID がログイン パラメーターに追加されました。

## [C#](#tab/programming-language-csharp)
[Microsoft.Identity.Web ライブラリ](https://github.com/AzureAD/microsoft-identity-web/)を使用して、Web アプリは Microsoft Graph での認証用のアクセス トークンを取得します。 バージョン 1.2.0 以降の Microsoft.Identity.Web ライブラリは、App Service 認証および承認モジュールと統合され、一緒に実行できます。 Microsoft.Identity.Web は、この Web アプリが App Service でホストされていることを検出すると、App Service の認証および承認モジュールからアクセス トークンを取得します。 その後、このアクセス トークンは、Microsoft Graph API を使用して、認証された要求に渡されます。

サンプル アプリケーションの一部としてこのコードを確認するには、 [GitHub のサンプルを](https://github.com/Azure-Samples/ms-identity-easyauth-dotnet-storage-graphapi/tree/main/2-WebApp-graphapi-on-behalf)参照してください。

注

Web アプリで基本認証および承認を使用する場合、または Microsoft Graph を使用して要求を認証する場合には、Microsoft.Identity.Web ライブラリは不要です。 App Service の認証/承認モジュールのみを有効 [にして、ダウンストリーム API を安全に呼び出](https://learn.microsoft.com/ja-jp/azure/app-service/tutorial-auth-aad#call-api-securely-from-server-code) すこともできます。

ただし、App Service の認証および承認は、さらに多くの基本認証シナリオ向けに設計されています。 より複雑なシナリオ (カスタム要求の処理など) には、Microsoft.Identity.Web ライブラリまたは [Microsoft Authentication Library が必要です](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview)。 最初は設定および構成作業がもう少しありますが、Microsoft.Identity.Web ライブラリは App Service の認証および承認モジュールと並行して実行できます。 後で Web アプリでより複雑なシナリオへの対応が必要になったときに、App Service の認証および承認モジュールを無効にすることができ、Microsoft.Identity.Web は既にアプリの一部になっています。

#### クライアント ライブラリ パッケージをインストールする

.NET コマンド ライン インターフェイス (CLI) または Visual Studio のパッケージ マネージャー コンソールを使用して、 [Microsoft.Identity.Web](https://www.nuget.org/packages/Microsoft.Identity.Web/) パッケージと [Microsoft.Identity.Web.GraphServiceClient](https://www.nuget.org/packages/Microsoft.Identity.Web.GraphServiceClient) NuGet パッケージをプロジェクトにインストールします。

##### .NET コマンドライン インターフェイス (CLI)

コマンド ラインを開き、プロジェクト ファイルが含まれているディレクトリに切り替えます。

インストール コマンドを実行します。

```dotnetcli
dotnet add package Microsoft.Identity.Web.GraphServiceClient

dotnet add package Microsoft.Identity.Web
```

##### パッケージ マネージャー コンソール

Visual Studio でプロジェクト/ソリューションを開き、 **Tools**&gt;**NuGet パッケージ マネージャー**&gt;**Package Manager コンソール** コマンドを使用してコンソールを開きます。

インストール コマンドを実行します。

```powershell
Install-Package Microsoft.Identity.Web.GraphServiceClient

Install-Package Microsoft.Identity.Web
```

#### Startup.cs

*Startup.cs* ファイルでは、`AddMicrosoftIdentityWebApp` メソッドによって Microsoft.Identity.Web が Web アプリに追加されます。 `AddMicrosoftGraph` メソッドにより、Microsoft Graph のサポートが追加されます。

```csharp
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Hosting;
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Identity.Web;
using Microsoft.AspNetCore.Authentication.OpenIdConnect;

// Some code omitted for brevity.
public class Startup
{
    // This method gets called by the runtime. Use this method to add services to the container.
    public void ConfigureServices(IServiceCollection services)
    {
      services.AddOptions();
      string[] initialScopes = Configuration.GetValue<string>("DownstreamApi:Scopes")?.Split(' ');

      services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
              .AddMicrosoftIdentityWebApp(Configuration.GetSection("AzureAd"))
              .EnableTokenAcquisitionToCallDownstreamApi(initialScopes)
                      .AddMicrosoftGraph(Configuration.GetSection("DownstreamApi"))
                      .AddInMemoryTokenCaches(); 

      services.AddAuthorization(options =>
      {
          // By default, all incoming requests will be authorized according to the default policy
          options.FallbackPolicy = options.DefaultPolicy;
      });
      services.AddRazorPages()
          .AddMvcOptions(options => {})                
          .AddMicrosoftIdentityUI();

      services.AddControllersWithViews()
              .AddMicrosoftIdentityUI();
    }
}

```

#### appsettings.json

*Microsoft Entra ID* は、Microsoft.Identity.Web ライブラリの構成を指定します。 [Microsoft Entra 管理センター](https://entra.microsoft.com)で、ポータル メニューから **[アプリケーション**] を選択し、[**アプリの登録**] を選択します。 App Service の認証および承認モジュールを有効にしたときに作成されたアプリの登録を選択します (アプリの登録には、Web アプリと同じ名前が付けられています)。テナント ID とクライアント ID は、アプリの登録の概要ページで確認できます。 ドメイン名は、テナントの Microsoft Entra の概要ページで確認できます。

*Graph* では、Microsoft Graph エンドポイントと、アプリで必要な初期スコープを指定します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "Domain": "[Enter the domain of your tenant, e.g. contoso.onmicrosoft.com]",
    "TenantId": "[Enter 'common', or 'organizations' or the Tenant Id (Obtained from the Entra admin center. Select 'Endpoints' from the 'App registrations' blade and use the GUID in any of the URLs), e.g. aaaabbbb-0000-cccc-1111-dddd2222eeee]",
    "ClientId": "[Enter the Client Id (Application ID obtained from the Microsoft Entra admin center), e.g. 00001111-aaaa-2222-bbbb-3333cccc4444]",
    "ClientSecret": "[Copy the client secret added to the app from the Microsoft Entra admin center]",
    "ClientCertificates": [
    ],
    // the following is required to handle Continuous Access Evaluation challenges
    "ClientCapabilities": [ "cp1" ],
    "CallbackPath": "/signin-oidc"
  },
  "DownstreamApis": {
    "MicrosoftGraph": {
      // Specify BaseUrl if you want to use Microsoft graph in a national cloud.
      // See https://learn.microsoft.com/graph/deployments#microsoft-graph-and-graph-explorer-service-root-endpoints
      // "BaseUrl": "https://graph.microsoft.com/v1.0",

      // Set RequestAppToken this to "true" if you want to request an application token (to call graph on 
      // behalf of the application). The scopes will then automatically
      // be ['https://graph.microsoft.com/.default'].
      // "RequestAppToken": false

      // Set Scopes to request (unless you request an app token).
      "Scopes": [ "User.Read" ]

      // See https://aka.ms/ms-id-web/downstreamApiOptions for all the properties you can set.
    }
  },
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft": "Warning",
      "Microsoft.Hosting.Lifetime": "Information"
    }
  },
  "AllowedHosts": "*"
}
```

#### Index.cshtml.cs

次の例は、サインインしているユーザーとして Microsoft Graph を呼び出し、ユーザー情報を取得する方法を示しています。 `GraphServiceClient` オブジェクトがコントローラーに挿入され、Microsoft.Identity.Web ライブラリによって認証が構成されています。

```csharp
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc.RazorPages;
using Microsoft.Graph;
using System.IO;
using Microsoft.Identity.Web;
using Microsoft.Extensions.Logging;

// Some code omitted for brevity.

[AuthorizeForScopes(Scopes = new[] { "User.Read" })]
public class IndexModel : PageModel
{
    private readonly ILogger<IndexModel> _logger;
    private readonly GraphServiceClient _graphServiceClient;

    public IndexModel(ILogger<IndexModel> logger, GraphServiceClient graphServiceClient)
    {
        _logger = logger;
        _graphServiceClient = graphServiceClient;
    }

    public async Task OnGetAsync()
    {
        try
        {
            var user = await _graphServiceClient.Me.GetAsync();
            ViewData["Me"] = user;
            ViewData["name"] = user.DisplayName;

            using (var photoStream = await _graphServiceClient.Me.Photo.Content.GetAsync())
            {
                byte[] photoByte = ((MemoryStream)photoStream).ToArray();
                ViewData["photo"] = Convert.ToBase64String(photoByte);
            }
        }
        catch (Exception ex)
        {
            ViewData["photo"] = null;
        }
    }
}
```

## [Node.js](#tab/programming-language-nodejs)
認証ロジックをカプセル化するカスタム **AuthProvider** クラスを使用して、Web アプリは受信要求ヘッダーからユーザーのアクセス トークンを取得します。 **AuthProvider** インスタンスは、Web アプリが App Service でホストされていることを検出し、App Service 認証/承認モジュールからアクセス トークンを取得します。 続いてアクセス トークンは、認証された要求を `/me` エンドポイントに対して行うため、Microsoft Graph SDK クライアントに渡されます。

注

App Service の認証/承認は、さらに多くの基本認証シナリオ向けに設計されています。 後で、Web アプリがより複雑なシナリオを処理する必要がある場合は、App Service の認証/承認モジュールを無効にできます。サンプルの **AuthProvider** インスタンスは [MSAL ノード](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node)を使用するようにフォールバックします。これは、Node.js アプリケーションに認証/承認を追加するための推奨ライブラリです。

```nodejs
const graphHelper = require('../utils/graphHelper');

// Some code omitted for brevity.

exports.getProfilePage = async(req, res, next) => {

    try {
        const graphClient = graphHelper.getAuthenticatedClient(req.session.protectedResources["graphAPI"].accessToken);

        const profile = await graphClient
            .api('/me')
            .get();

        res.render('profile', { isAuthenticated: req.session.isAuthenticated, profile: profile, appServiceName: appServiceName });   
    } catch (error) {
        next(error);
    }
}
```

Microsoft Graph に対してクエリを実行するには、 [Microsoft Graph JavaScript SDK を使用します](https://github.com/microsoftgraph/msgraph-sdk-javascript)。

```nodejs
const graph = require('@microsoft/microsoft-graph-client');

// Some code omitted for brevity.

getAuthenticatedClient = (accessToken) => {
    // Initialize Graph client
    const client = graph.Client.init({
        // Use the provided access token to authenticate requests
        authProvider: (done) => {
            done(null, accessToken);
        }
    });

    return client;
}
```

---

### リソースをクリーンアップする

このチュートリアルが終了し、Web アプリや関連リソースが不要になった場合は、 [作成したリソースをクリーンアップします](https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-clean-up-resources)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/multi-service-web-app-access-storage"} -->
## チュートリアル - マネージド ID を使用して Web アプリからストレージにアクセスする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-access-storage
- Summary: マネージド ID を使用して Azure App Service の Web アプリから Azure Storage にアクセスする方法について説明します。 セキュリティを簡素化し、シークレットの管理を回避します。

マネージド ID を使用して、Azure App Service で実行されている Web アプリ (サインインユーザーではない) から Azure Storage にアクセスする方法について説明します。 セキュリティを簡素化し、シークレットの管理を回避します。

[Image: Web アプリがマネージド ID を使用して Azure Storage にアクセスする方法を示す図のスクリーンショット。]

Web アプリから Azure データ プレーン (Azure Storage、Azure SQL Database、Azure Key Vault、またはその他のサービス) へのアクセスを追加するとします。 共有キーを使用することもできますが、その場合、シークレットを作成、デプロイ、および管理できるユーザーの運用上のセキュリティについて配慮する必要があります。 また、キーが GitHub にチェックインされる可能性もあります。ハッカーはそのスキャン方法を知っています。 Web アプリにデータへのアクセスを許可するより安全な方法では、[マネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) を使用します。

Microsoft Entra ID のマネージド ID を使用すると、App Service は、アプリの資格情報を必要とせずに、ロールベースのアクセス制御 (RBAC) を使用してリソースにアクセスできます。 マネージド ID を対象の Web アプリに割り当てると、Azure では証明書の作成と配布が行われます。 シークレットまたはアプリの資格情報の管理について心配する必要はありません。

このチュートリアルでは、次の操作を行います。

- Web アプリ上でシステム割り当てマネージド ID を作成する。
- ストレージ アカウントと Azure Blob Storage コンテナーを作成する。
- マネージド ID を使用して Web アプリからストレージにアクセスする。

[Azure サブスクリプション](https://learn.microsoft.com/ja-jp/azure/guides/developer/azure-developer-guide#understanding-accounts-subscriptions-and-billing)をお持ちでない場合は、開始する前に [Azure 無料アカウント](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)を作成してください。

### 前提条件

- [App Service の認証および承認モジュールが有効になっている](https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-authentication-app-service) Azure App Service で実行されている Web アプリケーション。

### アプリでマネージド ID を有効にする

Visual Studio を使用して Web アプリを作成して発行すると、アプリでマネージド ID が有効になります。 App Service で、左ペインの **[ID]** を選択し、 **[システム割り当て済み]** を選択します。 **[Status](https://learn.microsoft.com/ja-jp/entra/identity-platform/状態)** が **[オン]** に設定されていることを確認します。 そうでない場合は、 **[保存]** を選択し、 **[はい]** を選択して、システム割り当てマネージド ID を有効にします。 マネージド ID が有効になると、状態が **[オン]** に設定され、オブジェクト ID が使用可能になります。

[Image: [システム割り当て済み] ID オプションを示すスクリーンショット。]

この手順により、 **[認証/承認]** ペインで作成されたアプリ ID とは異なる新しいオブジェクト ID が作成されます。 システム割り当てマネージド ID のオブジェクト ID をコピーしておきます。 この情報は後で必要になります。

### ストレージ アカウントと Blob Storage コンテナーを作成する

これで、ストレージ アカウントと Blob Storage コンテナーを作成する準備が整いました。

すべてのストレージ アカウントは、Azure リソース グループに属している必要があります。 リソース グループは、Azure サービスをグループ化するための論理コンテナーです。 ストレージ アカウントを作成するときに、新しいリソース グループを作成するか、既存のリソース グループを使用するかを選択できます。 この記事では、新しいリソース グループを作成する方法を示します。

汎用 v2 ストレージ アカウントでは、すべての Azure Storage サービス (BLOB、ファイル、キュー、テーブル、ディスク) へのアクセスが提供されます。 ここで説明する手順では汎用 v2 ストレージ アカウントを作成しますが、作成手順はどの種類のストレージ アカウントでも似ています。

Azure Storage 内の BLOB はコンテナーにまとめられます。 このチュートリアルの後半で BLOB をアップロードする前に、まずコンテナーを作成する必要があります。

## [ポータル](#tab/azure-portal)
Azure portal で汎用 v2 ストレージ アカウントを作成するには、次の手順に従います。

1. Azure portal のメニューで、**[すべてのサービス]** を選択します。 リソースの一覧で、「**Storage Accounts**」と入力します。 入力を始めると、入力内容に基づいて、一覧がフィルター処理されます。 **[ストレージ アカウント]** を選択します。
2. 表示される **[ストレージ アカウント]** ウィンドウで、**[作成]** を選択します。
3. ストレージ アカウントを作成するサブスクリプションを選択します。
4. **[リソース グループ]** フィールドで、ドロップダウン メニューから、対象の Web アプリが含まれているリソース グループを選択します。
5. 次に、ストレージ アカウントの名前を入力します。 選択する名前は Azure 全体で一意である必要があります。 また、名前の長さは 3 から 24 文字とし、数字と小文字のみを使用できます。
6. ストレージ アカウントの場所を選択するか、または既定の場所を使います。
7. **[パフォーマンス]** には、**[Standard]** オプションを選択します。
8. **[冗長性]** には、ドロップダウンから **[ローカル冗長ストレージ (LRS)]** オプションを選択します。
9. **[確認]** を選択して、ストレージ アカウントの設定を確認し、アカウントを作成します。
10. **［作成］** を選択します

Azure Storage で Blob Storage コンテナーを作成するには、次の手順に従います。

1. Azure portal で新しいストレージ アカウントに移動します。
2. ストレージ アカウントの左側のメニューで、**[データ ストレージ]** セクションまでスクロールし、**[コンテナー]** を選択します。
3. **[+ コンテナー]** ボタンを選択します。
4. 新しいコンテナーの名前を入力します。 コンテナー名は小文字である必要があり、英文字または数字で始まる必要があり、英文字、数字、ダッシュ (-) 文字のみを含めることができます。
5. コンテナーにパブリック アクセスのレベルを設定します。 既定のレベルは **[ プライベート (匿名アクセスなし)]** です。
6. **[作成]** を選択して、コンテナーを作成します。

## [PowerShellの](#tab/azure-powershell)
汎用 v2 ストレージ アカウントと Blob Storage コンテナーを作成するには、次のスクリプトを実行します。 対象の Web アプリが含まれているリソース グループの名前を指定します。 ストレージ アカウントの名前を入力します。 選択する名前は Azure 全体で一意である必要があります。 また、名前の長さは 3 から 24 文字とし、数字と小文字のみを使用できます。

対象のストレージ アカウントの場所を指定します。 対象のサブスクリプションに有効な場所のリストを表示するには、`Get-AzLocation | select Location` を実行します。 コンテナー名は小文字である必要があり、英文字または数字で始まる必要があり、英文字、数字、ダッシュ (-) 文字のみを含めることができます。

山かっこ内のプレースホルダーの値は、忘れずに実際の値に置き換えてください。

```powershell
Connect-AzAccount

$resourceGroup = "securewebappresourcegroup"
$location = "<location>"
$storageName="securewebappstorage"
$containerName = "securewebappblobcontainer"

$storageAccount = New-AzStorageAccount -ResourceGroupName $resourceGroup `
  -Name $storageName `
  -Location $location `
  -SkuName Standard_RAGRS `
  -Kind StorageV2

$ctx = $storageAccount.Context

New-AzStorageContainer -Name $containerName -Context $ctx -Permission blob
```

## [Azure CLI](#tab/azure-cli)
汎用 v2 ストレージ アカウントと Blob Storage コンテナーを作成するには、次のスクリプトを実行します。 対象の Web アプリが含まれているリソース グループの名前を指定します。 ストレージ アカウントの名前を入力します。 選択する名前は Azure 全体で一意である必要があります。 また、名前の長さは 3 から 24 文字とし、数字と小文字のみを使用できます。

対象のストレージ アカウントの場所を指定します。 コンテナー名は小文字である必要があり、英文字または数字で始まる必要があり、英文字、数字、ダッシュ (-) 文字のみを含めることができます。

次の例では、Microsoft Entra アカウントを使用して、コンテナーの作成操作を承認します。 コンテナーを作成する前に、ストレージ BLOB データ共同作成者ロールを自分に割り当てます。 自分がアカウント オーナーである場合でも、ストレージ アカウントに対してデータ操作を実行するための明示的なアクセス許可が必要となります。

山かっこ内のプレースホルダーの値は、忘れずに実際の値に置き換えてください。

```azurecli
az login

az storage account create \
    --name securewebappstorage \
    --resource-group securewebappresourcegroup \
    --location <location> \
    --sku Standard_ZRS \
    --encryption-services blob

storageId=$(az storage account show -n securewebappstorage -g securewebappresourcegroup --query id --out tsv)

az ad signed-in-user show --query objectId -o tsv | az role assignment create \
    --role "Storage Blob Data Contributor" \
    --assignee @- \
    --scope $storageId

az storage container create \
    --account-name securewebappstorage \
    --name securewebappblobcontainer \
    --auth-mode login
```

---

### ストレージ アカウントへのアクセスを許可する

BLOB の作成、読み取り、または削除を行う前に、ストレージ アカウントへのアクセスを Web アプリに許可する必要があります。 前の手順では、App Service で実行されている Web アプリをマネージド ID を使用して構成しました。 Azure RBAC を使用すると、セキュリティ プリンシパルと同様に、別のリソースへのアクセス権をマネージド ID に付与できます。 ストレージ BLOB データ共同作成者ロールにより、(システム割り当てマネージド ID で表される) Web アプリに、BLOB コンテナーとデータへの読み取り、書き込み、削除アクセス権が付与されます。

注意

プライベート BLOB コンテナーに対する一部の操作 (BLOB の表示やアカウント間での BLOB のコピーなど) は、Azure RBAC ではサポートされていません。 プライベート アクセス レベルの BLOB コンテナーでは、Azure RBAC によって認可されていないすべての操作に SAS トークンが必要です。 詳細については、「[Shared Access Signature を使用するタイミング](https://learn.microsoft.com/ja-jp/azure/storage/common/storage-sas-overview#when-to-use-a-shared-access-signature)」を参照してください。

## [ポータル](#tab/azure-portal)
[Azure portal](https://portal.azure.com) で、Web アプリにアクセスを許可するストレージ アカウントに移動します。 左ペインで **[アクセス制御 (IAM)]** を選択し、 **[ロールの割り当て]** を選択します。 ストレージ アカウントへのアクセス権を持つユーザーのリストが表示されます。 ここで、ストレージ アカウントへのアクセスを必要とするアプリ サービスであるロボットに、ロールの割り当てを追加します。 **[追加]**&gt;**[ロールの割り当ての追加]** を選択して、**[ロールの割り当ての追加]** ページを開きます。

1. **[割り当ての種類]** タブで、**[ジョブ関数の種類]** を選択し、**[次へ]** を選択します。
2. **[ロール]** タブで、ドロップダウンから **[ストレージ BLOB データ共同作成者]** ロールを選択し、**[次へ]** を選択します。
3. [ **メンバー** ] タブで、[ **アクセス権の割り当て**&gt;**管理 ID** ] を選択し、[ **メンバー**&gt;**メンバーの選択**] を選択します。 **[マネージド ID の選択]** ウィンドウの **[マネージド ID]** ドロップダウンで、お使いの App Service 用に作成されたマネージド ID を見つけて選択します。 **[選択]** ボタンを選択します。
4. **[確認と割り当て]** を選択し、もう一度 **[確認と割り当て]** を選択します。

詳細な手順については、「[Azure portal を使用して Azure ロールを割り当てる](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/role-assignments-portal)」を参照してください。

これで、Web アプリからストレージ アカウントにアクセスできるようになりました。

## [PowerShellの](#tab/azure-powershell)
次のスクリプトを実行して、(システム割り当てマネージド ID で表される) Web アプリに、ストレージ アカウントのストレージ BLOB データ共同作成者ロールを割り当てます。

```powershell
$resourceGroup = "securewebappresourcegroup"
$webAppName="SecureWebApp20201102125811"
$storageName="securewebappstorage"

$spID = (Get-AzWebApp -ResourceGroupName $resourceGroup -Name $webAppName).identity.principalid
$storageId= (Get-AzStorageAccount -ResourceGroupName $resourceGroup -Name $storageName).Id
New-AzRoleAssignment -ObjectId $spID -RoleDefinitionName "Storage Blob Data Contributor" -Scope $storageId
```

## [Azure CLI](#tab/azure-cli)
次のスクリプトを実行して、(システム割り当てマネージド ID で表される) Web アプリに、ストレージ アカウントのストレージ BLOB データ共同作成者ロールを割り当てます。

```azurecli
spID=$(az resource list -n SecureWebApp20201102125811 --query [*].identity.principalId --out tsv)

storageId=$(az storage account show -n securewebappstorage -g securewebappresourcegroup --query id --out tsv)

az role assignment create --assignee $spID --role 'Storage Blob Data Contributor' --scope $storageId
```

---

### Blob Storage にアクセスする

## [C#](#tab/programming-language-csharp)
[DefaultAzureCredential](https://learn.microsoft.com/ja-jp/dotnet/api/azure.identity.defaultazurecredential) クラスは、Azure Storage に対する要求をコードで承認するためにトークン資格情報を取得する際に使用されます。 [DefaultAzureCredential](https://learn.microsoft.com/ja-jp/dotnet/api/azure.identity.defaultazurecredential) クラスのインスタンスを作成します。これは、マネージド ID を使用し、トークンを取得してサービス クライアントにアタッチします。 次のコード例では、認証済みのトークン資格情報を取得し、それを使用して、新しい BLOB をアップロードするサービス クライアント オブジェクトを作成します。

このコードをサンプル アプリケーションの一部として見る場合は、[GitHub 上のサンプル](https://github.com/Azure-Samples/ms-identity-easyauth-dotnet-storage-graphapi/tree/main/1-WebApp-storage-managed-identity)を参照してください。

#### クライアント ライブラリ パッケージをインストールする

Blob Storage を使用するための [Blob Storage NuGet パッケージ](https://www.nuget.org/packages/Azure.Storage.Blobs/)と、Microsoft Entra の資格情報で認証するための [.NET 用 Azure Identity クライアント ライブラリ NuGet パッケージ](https://www.nuget.org/packages/Azure.Identity/)をインストールします。 クライアント ライブラリは、.NET コマンドライン インターフェイス (CLI) または Visual Studio のパッケージ マネージャー コンソールを使用してインストールします。

##### .NET コマンドライン インターフェイス (CLI)

コマンド ラインを開き、プロジェクト ファイルが含まれているディレクトリに切り替えます。

インストール コマンドを実行します。

```dotnetcli
dotnet add package Azure.Storage.Blobs

dotnet add package Azure.Identity
```

##### パッケージ マネージャー コンソール

Visual Studio でプロジェクトまたはソリューションを開き、 **[ツール]**&gt;**[NuGet パッケージ マネージャー]**&gt;**[パッケージ マネージャー コンソール]** コマンドを使用してコンソールを開きます。

インストール コマンドを実行します。

```powershell
Install-Package Azure.Storage.Blobs

Install-Package Azure.Identity
```

#### 例

```csharp
using System;
using Azure.Storage.Blobs;
using Azure.Storage.Blobs.Models;
using System.Collections.Generic;
using System.Threading.Tasks;
using System.Text;
using System.IO;
using Azure.Identity;

// Some code omitted for brevity.

static public async Task UploadBlob(string accountName, string containerName, string blobName, string blobContents)
{
    // Construct the blob container endpoint from the arguments.
    string containerEndpoint = string.Format("https://{0}.blob.core.windows.net/{1}",
                                                accountName,
                                                containerName);

    // Get a credential and create a client object for the blob container.
    BlobContainerClient containerClient = new BlobContainerClient(new Uri(containerEndpoint),
                                                                    new DefaultAzureCredential());

    try
    {
        // Create the container if it does not exist.
        await containerClient.CreateIfNotExistsAsync();

        // Upload text to a new block blob.
        byte[] byteArray = Encoding.ASCII.GetBytes(blobContents);

        using (MemoryStream stream = new MemoryStream(byteArray))
        {
            await containerClient.UploadBlobAsync(blobName, stream);
        }
    }
    catch (Exception e)
    {
        throw e;
    }
}
```

## [Node.js](#tab/programming-language-nodejs)
`DefaultAzureCredential` パッケージの  クラスは、Azure Storage に対する要求をコードで承認するためのトークン資格情報を取得するために使用されます。 `BlobServiceClient` クラスは、[@azure/storage-blob](https://github.com/Azure/azure-sdk-for-js/tree/main/sdk/storage/storage-blob) パッケージから新しい BLOB をストレージにアップロードするために使用されます。 `DefaultAzureCredential` クラスのインスタンスを作成します。これは、マネージド ID を使用し、トークンを取得して BLOB サービス クライアントにアタッチします。 次のコード例では、認証済みのトークン資格情報を取得し、それを使用して、新しい BLOB をアップロードするサービス クライアント オブジェクトを作成します。

#### 例

```nodejs
const { DefaultAzureCredential } = require("@azure/identity");
const { BlobServiceClient } = require("@azure/storage-blob");
const defaultAzureCredential = new DefaultAzureCredential();

// Some code omitted for brevity.

async function uploadBlob(accountName, containerName, blobName, blobContents) {
    const blobServiceClient = new BlobServiceClient(
        `https://${accountName}.blob.core.windows.net`,
        defaultAzureCredential
    );

    const containerClient = blobServiceClient.getContainerClient(containerName);

    try {
        await containerClient.createIfNotExists();
        const blockBlobClient = containerClient.getBlockBlobClient(blobName);
        const uploadBlobResponse = await blockBlobClient.upload(blobContents, blobContents.length);
        console.log(`Upload block blob ${blobName} successfully`, uploadBlobResponse.requestId);
    } catch (error) {
        console.log(error);
    }
}
```

---

### リソースをクリーンアップする

このチュートリアルを完了し、Web アプリや関連するリソースが不要になった場合は、[作成したリソースをクリーンアップ](https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-clean-up-resources)します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/multi-service-web-app-authentication-app-service"} -->
## チュートリアル - Azure App Service に認証を追加する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-authentication-app-service
- Summary: このチュートリアルでは、Azure App Service で実行されている Web アプリの認証を有効にする方法について説明します。 Web アプリへのアクセスを組織内のユーザーに制限します。

Azure App Service で実行されている Web アプリの認証を有効にし、アクセスを組織内のユーザーに制限する方法について説明します。

[Image: ユーザーのサインインを示す図。]

App Service では組み込みの認証がサポートされているので、Web アプリで最小限のコードを記述するだけで、またはコードをまったく記述せずに、ユーザーをサインインし、データにアクセスできます。 App Service の認証モジュールの使用は必須ではありませんが、アプリの認証の簡素化に役立ちます。 この記事では、Microsoft Entra ID を ID プロバイダーとして使って、App Service 認証モジュールで Web アプリを保護する方法について説明します。

認証モジュールは、Azure portal とアプリの設定を通じて有効化および構成されます。 SDK、特定の言語、またはアプリケーション コードの変更は必要ありません。さまざまな ID プロバイダーがサポートされています。これには、Microsoft Entra ID、Microsoft アカウント、Facebook、Google、X が含まれます。 認証モジュールが有効になっている場合、すべての受信 HTTP 要求は、アプリ コードによって処理される前に、それを通過します。詳細については、 [Azure App Service での認証と承認に関するページを](https://learn.microsoft.com/ja-jp/azure/app-service/overview-authentication-authorization)参照してください。

このチュートリアルでは、次の操作を行います。

- Web アプリの認証を構成する。
- Web アプリへのアクセスを組織内のユーザーに制限する。

### 前提条件

[Azure サブスクリプション](https://learn.microsoft.com/ja-jp/azure/guides/developer/azure-developer-guide#understanding-accounts-subscriptions-and-billing)をお持ちでない場合は、開始する前に [Azure 無料アカウント](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)を作成してください。

### App Service で Web アプリを作成して公開する

このチュートリアルでは、App Service にデプロイされた Web アプリが必要です。 既存の Web アプリを使用することも、 [ASP.NET Core](https://learn.microsoft.com/ja-jp/azure/app-service/quickstart-dotnetcore)、 [Node.js](https://learn.microsoft.com/ja-jp/azure/app-service/quickstart-nodejs)、 [Python](https://learn.microsoft.com/ja-jp/azure/app-service/quickstart-python)、または [Java](https://learn.microsoft.com/ja-jp/azure/app-service/quickstart-java) のクイックスタートのいずれかに従って、新しい Web アプリを作成して App Service に発行することもできます。

既存の Web アプリを使用するか新しい Web アプリを作成するかにかかわらず、次のものをメモしてください。

- Web アプリの名前
- Web アプリのデプロイ先のリソース グループ名

これらの名前は、このチュートリアル全体を通して必要になります。

### 認証を構成する

これで、App Service で実行されている Web アプリを用意できました。 次に、Web アプリの認証を有効にします。 ID プロバイダーとして Microsoft Entra ID を使用します。 詳細については、「 [App Service アプリケーションの Microsoft Entra 認証を構成する」を参照してください](https://learn.microsoft.com/ja-jp/azure/app-service/configure-authentication-provider-aad)。

[Azure portal](https://portal.azure.com) のメニューで、[**リソース グループ**] を選択するか、任意のページから**リソース グループ**を検索して選択します。

**[リソース グループ]** で、リソース グループを見つけて選択します。 [ **概要**] で、アプリの管理ページを選択します。

[Image: アプリの管理ページの選択を示すスクリーンショット。]

アプリの左側のメニューで、[ **認証**] を選択し、[ **ID プロバイダーの追加**] をクリックします。

[ **ID プロバイダーの追加** ] ページで、 **Microsoft と Microsoft** Entra の ID にサインインする **ID プロバイダー** として Microsoft を選択します。

**[テナントの種類] で**、[**ワークフォース**] を選択します。

**[アプリの登録**&gt;**アプリの登録の種類]** で、[**新しいアプリ登録の作成**] を選択します。

**アプリの登録**&gt;**サポートされているアカウントの種類**で、**現在のテナントシングル テナント**を選択します。

**[App Service の認証設定**] セクションで、[**認証**] を **[認証を要求する]** に設定し、[**認証されていない要求**] を **[HTTP 302 Found リダイレクト: Web サイトに推奨]** に設定したままにします。

[ **ID プロバイダーの追加** ] ページの下部にある [ **追加** ] をクリックして、Web アプリの認証を有効にします。

[Image: 認証の構成を示すスクリーンショット。]

これで、App Service の認証によってアプリが保護されるようになりました。

注

他のテナントからのアカウントを許可するには、[認証] ブレードから [ID プロバイダー] を編集し、[発行者の URL] を [https://login.microsoftonline.com/common/v2.0 ] に変更します。

### Web アプリへの制限付きアクセスを確認する

App Service の認証モジュールを有効にしたときに、Microsoft Entra テナントにアプリの登録が作成されました。 アプリの登録には、Web アプリと同じ表示名が付けられています。 設定を確認するには、少なくとも[アプリケーション開発者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)にサインインし、**Entra ID**&gt;**App 登録**を参照します。 作成されたアプリの登録を選択します。 概要で、[ **サポートされているアカウントの種類** ] が [ **組織のみ**] に設定されていることを確認します。

[Image: アクセスの確認を示すスクリーンショット。]

対象のアプリへのアクセスが組織内のユーザーに制限されていることを確認するには、シークレット モードまたはプライベート モードでブラウザーを起動し、`https://<app-name>.azurewebsites.net` に移動します。 セキュリティで保護されたサインイン ページが表示されるので、認証されていないユーザーにはサイトへのアクセスが許可されないことを確認できます。 サイトにアクセスするために、組織内のユーザーとしてサインインします。 新しいブラウザーを起動し、個人用アカウントを使用してサインインしてみることで、組織外のユーザーにはアクセス権がないことを確認することもできます。

### リソースをクリーンアップする

このチュートリアルが終了し、Web アプリや関連リソースが不要になった場合は、 [作成したリソースをクリーンアップします](https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-clean-up-resources)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/multi-service-web-app-clean-up-resources"} -->
## チュートリアル: リソースをクリーンアップする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-clean-up-resources
- Summary: このチュートリアルでは、Web アプリの作成時に割り当てられた Azure リソースをクリーンアップする方法について説明します。

この複数のパートで構成されるチュートリアルのすべての手順を完了している場合、アプリ サービス、アプリ サービス ホスティング プラン、ストレージ アカウントがリソース グループに作成されています。 また、Microsoft Entra ID にアプリの登録も作成されています。 これらのリソースとアプリの登録が不要になったら、引き続き料金が発生することのないように、これらを削除します。

このチュートリアルでは、次の操作を行います。

- チュートリアルに従って、作成した Azure リソースを削除する。

### リソース グループを削除します

[Azure portal](https://portal.azure.com) で、ポータル メニューから **[リソース グループ**] を選択し、App Service と App Service プランを含むリソース グループを選択します。

[ **リソース グループの削除]** を選択して、リソース グループとすべてのリソースを削除します。

[Image: リソース グループの削除を示すスクリーンショット。]

このコマンドの実行には数分かかることがあります。

### アプリの登録を削除する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[アプリケーション開発者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)としてサインインします。
2. **Entra ID**&gt;**アプリケーション登録を参照します**。
3. 作成したアプリケーションを選択します。
4. アプリ登録の概要で、[削除] を選択 **します**。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/multi-service-web-app-overview"} -->
## チュートリアル - Azure App Service でセキュリティで保護された Web アプリを構築する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-overview
- Summary: このチュートリアルでは、Azure App Service を使用して Web アプリを構築する方法、ユーザーを Web アプリにサインインさせる方法、Azure Storage を呼び出す方法、Microsoft Graph を呼び出す方法について説明します。

このチュートリアルでは、一般的なアプリケーション シナリオである社内の従業員ダッシュボード Web アプリケーションについて説明します。 Web アプリは Azure App Service でホストされており、ダッシュボードで視覚化するデータを取得するには、Microsoft Graph と Azure Storage に接続する必要があります。 場合によっては、Web アプリで、サインインしているユーザーのみがアクセスできるデータを取得する必要があります。 それ以外の場合、Web アプリは、サインインしているユーザーではなく、アプリ自体の ID の下のデータにアクセスする必要があります。 Web アプリケーションへのアクセスは、組織内のユーザーに制限する必要があります。

このチュートリアルの目的は、ダッシュボード自体を構築する方法やデータを視覚化する方法を示 *すことではありません* 。 むしろ、このチュートリアルでは、説明されているシナリオの ID 関連の側面に焦点を当てています。 具体的には、次の方法を学習します。

- [Web アプリの認証を構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-authentication-app-service) し、組織内のユーザーへのアクセスを制限します。 図の A を参照してください。
- マネージド ID を使用して、Web アプリケーションから [Azure Storage に安全にアクセス](https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-access-storage)します。 図の B を参照してください。
- Web アプリケーションから Microsoft Graph のデータにアクセスします (図の C を参照)。
    - [サインインしているユーザーとして](https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-access-microsoft-graph-as-user)
    - マネージド ID を使用する [Web アプリケーションとして](https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-access-microsoft-graph-as-app)
- このチュートリアル[用に作成したリソースをクリーンアップ](https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-clean-up-resources)します。

[Image: Microsoft ID プラットフォームのアプリケーション シナリオを示す図。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/oauth-oidc-protocol-versions"} -->
## OAuth および OIDC プロトコルのバージョンと標準のサポート - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/oauth-oidc-protocol-versions
- Summary: Microsoft ID プラットフォーム OAuth 2.0 エンドポイントと OAuth 2.1 プロファイル (2026-08) を比較し、使用するエンドポイントと検証規則を学習します。

Microsoft ID プラットフォームには、OAuth および OpenID Connect (OIDC) サインイン エンドポイントの 3 つのバージョン (**v1.0**、**v2.0**、および **v2.0 モデルを拡張する OAuth 2.1 プロファイル (2026-08))** が用意されています。

2026-08 プロファイルでは、アクセス トークンを変更したり、既存のアプリを中断したりすることなく、最新のクライアント (モデル コンテキスト プロトコル (MCP) クライアントや AI エージェントなど) が期待する検出メタデータとセキュリティの既定値が追加されます。

### どのバージョンを使用する必要がありますか?

- **MSAL を使用していますか?**[Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) を使用し続けます。 MSAL は適切なエンドポイントを選択し、検証を処理します。
- **新しいアプリ、MCP クライアント、または MCP サーバーをビルドしますか?** **OAuth 2.1 プロファイル (2026-08)** を使用します。 その検出メタデータには、最新のクライアントに必要な PKCE と発行者検証が示されています。
- **既存の v1.0 または v2.0 アプリを実行していますか?** すぐに移行する必要はありませんが、OAuth 2.1 にアップグレードすると、アプリのセキュリティの既定値が強化されます。
- **Web API または MCP サーバーでのアクセス トークンの検証** 検証コードは同じままです。 アクセス トークンでは、[アプリ マニフェスト](https://learn.microsoft.com/ja-jp/graph/api/resources/apiapplication) (`requestedAccessTokenVersion`) で設定されたバージョンが引き続き使用されます。

| Version | Guidance | エンドポイント パス |
| --- | --- | --- |
| v1.0 | 既存のアプリでサポートされています。 OAuth 2.1 に移行すると、より強力なセキュリティと最新の標準のサポートが提供されます。 | `/oauth2/authorize` |
| v2.0 | 暗黙的またはパスワード (ROPC) フローを含む既存のアプリでサポートされます。 OAuth 2.1 に移行すると、セキュリティの既定値が強化されます。 | `/oauth2/v2.0/authorize` |
| 2026-08 | 新しいアプリ、MCP クライアントとサーバー、および OAuth 2.1 にアップグレードする既存のアプリに推奨されます。 | `/oauth21/2026-08/authorize` |

### 日付付きプロファイルの変更のしくみ

- **URL によるオプトイン:** プロファイルを使用するには、 `/oauth21/2026-08/` エンドポイントを呼び出します。 新しいエンドポイントを使用しないアプリには変更はありません。
- **日付の変更:**`2026-08`は、OAuth 仕様バージョンやトークン バージョンではなく、Microsoft ID プラットフォームリビジョンを識別します。 今後の破壊的変更では、新しい日付パスが使用されるため、自分のスケジュールに従ってアップグレードできます。
- **クライアント サインインのみ:** ディスカバリー、サインイン エンドポイント、および ID トークン`iss` はまとめて変更されます。 アクセス トークンは変更されません。
- **バージョン間トークンのサポート:** あるバージョンで発行された承認コードと更新トークンは別のバージョンで動作するため、切り替えではユーザーはサインアウトしません。

### 2026-08 プロファイルのエンドポイント

グローバル Azure クラウドの場合は、次のベース URL を使用します (ソブリン クラウドの場合は、[各国のクラウド](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud)を参照してください)。

```
https://login.microsoftonline.com/{tenant}/oauth21/2026-08
```

`{tenant}`をテナント ID、検証済みドメイン名、`common`、`organizations`、または`consumers`に置き換え、探索メタデータ ドキュメントからエンドポイント URL (承認、トークン、署名キー、サインアウト、デバイス承認) を読み取ります。

検出メタデータは、まったく同じ JSON ドキュメントを返す次の 3 つの URL で利用できます。

```
https://login.microsoftonline.com/{tenant}/oauth21/2026-08/.well-known/openid-configuration
https://login.microsoftonline.com/.well-known/openid-configuration/{tenant}/oauth21/2026-08
https://login.microsoftonline.com/.well-known/oauth-authorization-server/{tenant}/oauth21/2026-08
```

#### 外部テナント

Microsoft Entra 外部 IDの外部テナントの場合、プロファイルはテナントの`ciamlogin.com` ホスト上で、次の発行者を使用して実行されます。

```
https://{tenant-id}.ciamlogin.com/{tenant-id}/oauth21/2026-08
```

クライアントがメタデータ `issuer`が呼び出したベース URL と一致することを確認する場合は、`{subdomain}.ciamlogin.com`の代わりに`{tenant-id}.ciamlogin.com`を使用します。

### v2.0 からの変更点

| Area | v2.0 | 2026-08 |
| --- | --- | --- |
| PKCE | ほとんどのアプリでは省略可能です。 | `response_type`に`code`が含まれる場合は常に必須です。 `S256`（メタデータにも`plain`が一覧表示されます）を使用します。 |
| 暗黙的フロー (`response_type` 内の`token`) | 有効な場合はサポートされます。 | 削除。 PKCE で [承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) を使用します。 |
| ハイブリッドフロー (`code id_token`) | ID トークンが有効になっている場合にサポートされます。 | 変更なし。 |
| [パスワード サインイン (ROPC)](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc) (`grant_type=password`) | Supported. | 削除。 |
| サインインの応答 `iss` | 返されなかった。 | 返されます。 メタデータ `issuer`と一致します。 |
| サインイン応答 `session_state` | 返されました。 | 削除。 代わりに ID トークンの `sid` 要求を使用します (既定で含まれます)。 |
| リダイレクト URI の一致 | エンコードされたバリアントを受け入れます。 | エンコードされた文字を含む完全一致。 たとえば、`.../callback%2Fadmin` は `.../callback/admin` と一致しません。 |
| メタデータ `issuer` (`common` または `organizations`) | `{tenantid}`を含むプレースホルダー。 | 実際のベースURL（`.../common/oauth21/2026-08`など）。 |
| ID トークン `iss` | `/v2.0`で終了します。 | `/oauth21/2026-08`で終了します（`ver`は`2.0`のまま）。 |
| アクセス トークン | [アプリ マニフェストから書式を設定します](https://learn.microsoft.com/ja-jp/graph/api/resources/apiapplication)。 | 変更なし。 |

[OAuth 2.1 ドラフト](https://www.ietf.org/archive/id/draft-ietf-oauth-v2-1-15.html#section-10.2)では、サインイン要求で PKCE が使用され、登録済みのリダイレクト URI と完全に一致する場合は、トークン要求の`redirect_uri`を省略できます。

#### クライアント アサーションの audience

署名された JWT クライアント アサーション (`private_key_jwt`) を使用してアプリが認証される場合は、 `aud` 要求を認証サーバーの発行者 URL ( `https://login.microsoftonline.com/{tenant-id}/oauth21/2026-08` など) に設定します。クエリ文字列やフラグメントは設定されません。

- **登録済みアプリ**は、互換性維持のため、`login.microsoftonline.com`（またはテナントの `ciamlogin.com` ホスト）上の 2026-08 トークン エンドポイント URL を引き続き使用できます。
- 2026-08 で**[クライアント ID メタデータ ドキュメント (CIMD)](https://learn.microsoft.com/ja-jp/entra/agent-id/client-id-metadata-documents) を使用するアプリ**では、発行者 URL を使用する必要があります。

### 検出メタデータの新機能

v2.0 と比較して、2026-08 検出ドキュメントでは、次のキー フィールドが追加または更新されます。

| フィールド | 共同作業の重要性 |
| --- | --- |
| `issuer` | クライアントが検出ドキュメントとサインイン応答を確認できるようにします。 |
| `authorization_response_iss_parameter_supported` | クライアントがサインイン コールバックで発行者パラメーターを確認するように true に設定します。 |
| `code_challenge_methods_supported` | サインイン前に MCP クライアントが確認する PKCE サポート (プレーンと S256) をアドバタイズします。 |
| `response_types_supported` | code、id\_token、および code id\_token が一覧表示されます（暗黙的トークン応答は削除されます）。 |
| `client_id_metadata_document_supported` | [クライアント ID メタデータ ドキュメント (CIMD)](https://learn.microsoft.com/ja-jp/entra/agent-id/client-id-metadata-documents) のサポートを示します。 |

`common`の完全なライブ JSON ドキュメントを表示するには、ブラウザーまたは HTTP クライアントで`https://login.microsoftonline.com/common/oauth21/2026-08/.well-known/openid-configuration`を開きます。

### テナントの種類別の発行者の値

ベース URL の `{tenant}` 値によって、各手順で返される発行者が決まります。

| `{tenant}`ベース URL 内 | メタデータ`issuer` | サインイン応答`iss` | ID トークン`iss` |
| --- | --- | --- | --- |
| テナント ID | テナント ID を使用します。 | メタデータと同じです。 | メタデータと同じです。 |
| ドメイン名または `consumers` | テナント ID を使用します。 | メタデータと同じです。 | メタデータと同じです。 |
| `common` または `organizations` | `.../common/oauth21/2026-08`など、要求の値を使用します。 | メタデータと同じです。 | サインインしているユーザーのテナント ID を使用します。 |

個人用Microsoft アカウント (`consumers`) の場合、テナント ID は`9188040d-6c67-4c5b-b112-36a304b66dad`。

#### 発行者を検証する方法

1. **検出メタデータ:** ベース URL でテナント ID、 `common`、または `organizations` を使用して、メタデータ `issuer` が呼び出した URL と一致するようにします。 個人アカウントの場合は、テナント ID として `9188040d-6c67-4c5b-b112-36a304b66dad` を使用します。
2. **サインイン応答:**`iss`がメタデータ `issuer` (または構成された発行者) と一致することを確認し、一致しない場合は拒否します。 これにより、複数の ID プロバイダーと通信するクライアントは、サインイン応答の送信元を確認できます。
3. **ID トークン:** 1 つのテナントの場合、 `iss` はメタデータ `issuer`と一致する必要があります。 `common`または`organizations`については、「[マルチテナント アプリケーションの発行者を検証する](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens#multitenant-applications)」を参照してください。

### 対応規格

`2026-08` プロファイルでは、次の標準がサポートされています。

| Standard | それがあなたに与えるもの |
| --- | --- |
| [OAuth 2.1 (ドラフト 15)](https://www.ietf.org/archive/id/draft-ietf-oauth-v2-1-15.html) | サインインは OAuth 2.1 の規則に従います。すべての認可コードを使ったサインインでの PKCE、正確なリダイレクト URI の照合、暗黙的フローやパスワードフローは使用しません。 |
| [RFC 8414: 承認サーバー メタデータ](https://www.rfc-editor.org/rfc/rfc8414.html) | 呼び出した URL と一致する `issuer` を伴う標準的なディスカバリー。 |
| [RFC 9207: 発行者の識別](https://www.rfc-editor.org/rfc/rfc9207.html) | すべてのサインイン応答の `iss` 値。アプリは、誰が送信したかを確認できます。 |
| [OpenID Connect Discovery 1.0](https://openid.net/specs/openid-connect-discovery-1_0.html) | テナント ID、 `common`、および `organizations`の標準検出。 |
| [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) | 標準 ID トークン。 `iss`を確認するには、「発行者を検証する方法」を参照してください。 |
| [MCP 認可 (2025-11-25)](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization) | PKCE のサポートを含む、サインイン前にMCP クライアントが確認する検出メタデータ |
| [クライアント ID メタデータ ドキュメント](https://learn.microsoft.com/ja-jp/entra/agent-id/client-id-metadata-documents) | クライアントが最初に登録するのではなく、URL を使用して自身を識別できるようにします。 |

v1.0 と v2.0 のエンドポイントは変更されません。

### チェックリスト: アプリを 2026-08 プロファイルに移動する

1. **ベース URL を `https://login.microsoftonline.com/{tenant}/oauth21/2026-08` に更新**するか、MSAL を最新バージョンに更新します。
2. コードを返すすべてのサインイン要求で **PKCE (`S256`) を送信**します。
3. **暗黙的フローとパスワード サインイン (ROPC) 呼び出しを削除** し、PKCE (またはサポートされている別の許可) で承認コード フローを使用します。
4. 検出メタデータ、サインイン応答 ()、ID トークンで`iss`します。
5. `sid`
6. エンコードされた文字を含め、アプリの登録に一致する**正確なリダイレクト URI を使用**します。
7. **不明なメタデータ フィールドを無視** して、今後の追加によって検出が中断されないようにします。
8. アクセス トークンではアプリ マニフェストで構成されたバージョンが引き続き使用されるため、**Web API は変更しません**。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/optional-claims"} -->
## オプションのクレームを構成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims
- Summary: Microsoft ID プラットフォームによって発行されたアクセス トークンで省略可能な要求と属性を構成する方法について説明します。省略可能な要求は、アプリに役立つユーザー情報を追加できます。

Microsoft Entra によって返されるトークンは、それを要求するクライアントが最適なパフォーマンスを実現できるように、小さく抑えられます。 その結果、一部の要求が規定ではトークンに存在しなくなり、アプリケーションごとに特定して要求する必要があります。

Microsoft Entra 管理センターのアプリケーション UI またはマニフェストを使用して、アプリケーションの省略可能な要求を構成できます。

### 前提条件

- アクティブなサブスクリプションが含まれる Azure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- [クイック スタートの完了: アプリケーションを登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)

### アプリケーションで省略可能な要求を構成する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. **Entra ID**&gt;**アプリ登録**に移動します。
3. シナリオと目的の結果に基づいて、オプションの要求を構成するアプリケーションを選択します。

## [アプリ UI で続行](#tab/appui)
1. [ **管理**] で、[ **トークンの構成**] を選択します。
2. [ **省略可能な要求の追加]** を選択します。
3. 構成するトークンの種類 ([アクセス] など) を選択します。
4. 追加する省略可能な要求を選択します。
5. **追加**を選択します。

## [マニフェストの処理を続行する](#tab/manifest)
1. [ **管理**] で、[マニフェスト] を選択 **します**。 Web ベースのマニフェスト エディターが開き、マニフェストを編集できます。 必要に応じて、[ **ダウンロード** ] を選択してマニフェストをローカルで編集し、[ **アップロード]** を使用してアプリケーションに再適用できます。 ファイルに `optionalClaims` プロパティが含まれていない場合は、追加できます。

    次のアプリケーション マニフェストのエントリにより、`auth_time`、`ipaddr`、`upn` の省略可能な要求が、ID、アクセス、および SAML トークンに追加されます。

    ```json
    "optionalClaims": {
        "idToken": [
            {
                "name": "auth_time",
                "essential": false
            }
        ],
        "accessToken": [
            {
                "name": "ipaddr",
                "essential": false
            }
        ],
        "saml2Token": [
            {
                "name": "upn",
                "essential": false
            },
            {
                "name": "extension_ab603c56068041afb2f6832e2a17e237_skypeId",
                "source": "user",
                "essential": false
            }
        ]
    }
    ```
2. 完了したら、[ **保存]** を選択します。 これで、指定されたオプションの要求がアプリケーションのトークンに含まれるようになります。

---

`optionalClaims` オブジェクトは、アプリケーションから要求されるオプションの要求を宣言します。 アプリケーションは、ID トークン、アクセス トークン、SAML 2 トークンで返される、オプションの要求を構成できます。 アプリケーションは、トークンの種類ごとに返される異なる省略可能な要求セットを構成できます。

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| `idToken` | コレクション | JWT ID トークンで返されるオプションのクレーム。 |
| `accessToken` | コレクション | JWT アクセス トークンで返される省略可能な要求。 |
| `saml2Token` | コレクション | SAML トークンで返される省略可能なクレーム。 |

特定の要求でサポートされている場合は、"`additionalProperties`" フィールドを使用してオプションの要求の動作を変更することもできます。

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| `name` | Edm.String | オプションのクレームの名前。 |
| `source` | Edm.String | 要求のソース (ディレクトリ オブジェクト)。 定義済みの要求と、拡張プロパティのユーザー定義の要求があります。 ソース値が null の場合、この要求は定義済みの省略可能な要求です。 ソース値が user の場合、name プロパティの値はユーザー オブジェクトの拡張プロパティです。 |
| `essential` | Edm.Boolean (英語) | 値が true の場合、エンド ユーザーから要求された特定のタスクの承認エクスペリエンスを円滑にするために、クライアントに指定された要求が必要です。 既定値は false です。 |
| `additionalProperties` | コレクション (Edm.String) | 要求のその他プロパティ。 このコレクションにプロパティが存在する場合、name プロパティに指定された省略可能な要求の動作が変更されます。 |

### ディレクトリ拡張機能のオプションの要求を構成する

標準の省略可能な要求セットに加え、Microsoft Graph 拡張機能を含むようにトークンを構成することもできます。 詳細については、「拡張機能を [使用してリソースにカスタム データを追加する](https://learn.microsoft.com/ja-jp/graph/extensibility-overview)」を参照してください。

重要

アクセス トークンは **常に** 、クライアントではなくリソースのマニフェストを使用して生成されます。 `...scope=https://graph.microsoft.com/user.read...` の要求では、リソースは Microsoft Graph API です。 アクセス トークンは、クライアントのマニフェストではなく、Microsoft Graph API マニフェストを使用して作成されます。 アプリケーションのマニフェストを変更しても、Microsoft Graph API のトークンは変更されません。 `accessToken` の変更が反映されたことを検証するには、他のアプリではなく、自分のアプリケーションにトークンを要求します。

オプションの要求では、拡張機能の属性と、ディレクトリ拡張機能がサポートされます。 この機能は、アプリで使用できるユーザー情報をさらに加える場合に便利です。 たとえば、ユーザーが設定したその他の識別子や、重要な構成オプションなどです。 アプリケーション マニフェストがカスタム拡張機能を要求し、MSA ユーザーがアプリにログインした場合、これらの拡張機能は返されません。

#### ディレクトリ拡張の形式

アプリケーション マニフェストを使用してディレクトリ拡張機能の省略可能な要求を構成する場合は、拡張機能の完全な名前 (形式: `extension_<appid>_<attributename>`) を使用します。 `<appid>` は、この要求を必須とするアプリケーションの appId (またはクライアント ID) が削除されたバージョンです。

JWT 内では、このような要求は `extn.<attributename>` という形式の名前で発行されます。 SAML トークン内では、このような要求は `http://schemas.microsoft.com/identity/claims/extn.<attributename>` という形式の URI で発行されます。

### グループのオプションの要求を構成する

このセクションでは、グループ要求で使用されるグループ属性を、既定のグループ objectID からオンプレミス Windows Active Directory から同期される属性へ変更するための、省略可能な要求の構成オプションについて説明します。 Azure portal またはアプリケーション マニフェストを使用して、アプリケーション用にグループのオプションの要求を構成できます。 グループのオプション クレームは、ユーザー プリンシパルに対してのみ JWT に出力されます。 サービス プリンシパルは、JWT で出力されるグループのオプションの要求には含まれません。

重要

トークンで出力されるグループの数は、SAML アサーションの場合は 150、JWT の場合は 200 (入れ子になったグループを含む) に制限されます。 グループの制限と、オンプレミス属性からのグループ要求に関する重要な注意事項の詳細については、「 [アプリケーションのグループ要求を構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-group-claims)する」を参照してください。

Azure portal を使用してグループのオプションの要求を構成するには、次の手順を実行します。

1. オプションの要求を構成するアプリケーションを選択します。
2. [ **管理**] で、[ **トークンの構成**] を選択します。
3. [ **グループ要求の追加] を選択します**。
4. 返すグループの種類 (**セキュリティ グループ**、 **ディレクトリ ロール**、 **すべてのグループ**、 **またはアプリケーションに割り当てられたグループ) を**選択します。
    - **[アプリケーションに割り当てられたグループ]** オプションには、アプリケーションに割り当てられたグループのみが含まれます。 **アプリケーションに割り当てられたグループ** オプションは、トークンのグループ数の制限のため、大規模な組織に推奨されます。 アプリケーションに割り当てられているグループを変更するには、エンタープライズ アプリケーションの一覧から **アプリケーションを** 選択します。 [ **ユーザーとグループ** ] を選択し、[ **ユーザー/グループの追加]** を選択します。 アプリケーションに追加するグループを [ **ユーザーとグループ**] から選択します。
    - **[すべてのグループ]** オプションには **SecurityGroup**、**DirectoryRole**、**DistributionList** が含まれますが、**アプリケーションに割り当てられたグループは含**まれません。
5. 省略可能: 特定のトークンの種類のプロパティを選択して、オンプレミスのグループ属性を含めるようにグループの要求値を変更したり、要求の種類をロールに変更したりします。
6. **[保存] を選択します**。

アプリケーション マニフェストを使用してグループのオプションの要求を構成するには、次の手順を実行します。

1. オプションの要求を構成するアプリケーションを選択します。
2. [ **管理**] で、[マニフェスト] を選択 **します**。
3. マニフェスト エディターを使用して、次のエントリを追加します。

    有効な値は次のとおりです。

    - "All" (このオプションには [SecurityGroup]、[DirectoryRole]、および [DistributionList] が含まれます)
    - セキュリティグループ
    - "DirectoryRole"
    - "ApplicationGroup " (このオプションには、アプリケーションに割り当てられているグループのみが含まれます)

    次に例を示します。

    ```json
    "groupMembershipClaims": "SecurityGroup"
    ```

    既定では、グループ オブジェクト ID はグループ クレーム値に出力されます。 オンプレミス グループ属性を含むように要求の値を変更する、または要求の種類をロールに変更するには、次のように `optionalClaims` 構成を使用します。
4. グループ名の設定をオプションの要求に設定します。

    トークン内のグループに、[オプションの要求] セクションのオンプレミス グループ属性を含める場合は、オプションの要求を適用する必要があるトークンの種類を指定します。 また、要求されるオプションの要求の名前と、必要なその他プロパティも指定します。

    次に示す複数のトークンの種類が、一覧に表示される可能性があります。

    - `idToken` (OIDC ID トークンの場合)
    - `accessToken` OAuth アクセス トークンの場合
    - `Saml2Token` は SAML トークン用です。

    `Saml2Token` の種類は、SAML 1.1と SAML 2.0 の両方の形式のトークンに適用されます。

    関連する各トークンの種類に対して、マニフェストの `optionalClaims` セクションを使用するようにグループ要求を変更します。 `optionalClaims` スキーマは次のとおりです。

    ```json
    {
        "name": "groups",
        "source": null,
        "essential": false,
        "additionalProperties": []
    }
    ```

    | 省略可能な要求のスキーマ | 値 |
    | --- | --- |
    | `name` | `groups` である必要があります。 |
    | `source` | 使用されていません。 省略するか、null 値を指定します。 |
    | `essential` | 使用されていません。 省略するか、false を指定します。 |
    | `additionalProperties` | その他プロパティの一覧。 有効なオプションは`sam_account_name`、`dns_domain_and_sam_account_name`、`netbios_domain_and_sam_account_name`、`emit_as_roles`、`cloud_displayname`です。 |

    `additionalProperties` では、`sam_account_name`、`dns_domain_and_sam_account_name`、`netbios_domain_and_sam_account_name` のいずれか 1 つのみが必須です。 複数ある場合、最初の 1 つが使用され、それ以外は無視されます。 また、`cloud_displayname` を追加して、クラウド グループの表示名を出力することもできます。 このオプションは `groupMembershipClaims` が `ApplicationGroup` に設定されている場合にのみ機能します。

    アプリケーションによっては、ロール要求内にユーザーに関するグループ情報が必要になります。 要求の種類をグループ要求からロール要求に変更するには、`emit_as_roles` を `additionalProperties` に追加します。 グループの値が、ロール要求内に出力されます。

    `emit_as_roles` が使用された場合、ユーザー (またはリソース アプリケーション) が割り当て済みとして構成されているアプリケーション ロールは、ロール要求に含まれません。

次の例は、グループ要求のマニフェスト構成を示しています。

`dnsDomainName\sAMAccountName` の形式で、OAuth アクセス トークンのグループ名としてグループを出力します。

```json
"optionalClaims": {
    "accessToken": [
        {
            "name": "groups",
            "additionalProperties": [
                "dns_domain_and_sam_account_name"
            ]
        }
    ]
}
```

SAML および OIDC ID のトークンでロール要求として `netbiosDomain\sAMAccountName` 形式で返されるグループ名を出力します。

```json
"optionalClaims": {
    "saml2Token": [
        {
            "name": "groups",
            "additionalProperties": [
                "netbios_domain_and_sam_account_name",
                "emit_as_roles"
            ]
        }
    ],
    "idToken": [
        {
            "name": "groups",
            "additionalProperties": [
                "netbios_domain_and_sam_account_name",
                "emit_as_roles"
            ]
        }
    ]
}
```

オンプレミス同期グループの `sam_account_name` 形式のグループ名、SAML クラウド グループの `cloud_display` 名、アプリケーションに割り当てられたグループの OIDC ID トークンを出力します。

```json
"groupMembershipClaims": "ApplicationGroup",
"optionalClaims": {
    "saml2Token": [
        {
            "name": "groups",
            "additionalProperties": [
                "sam_account_name",
                "cloud_displayname"
            ]
        }
    ],
    "idToken": [
        {
            "name": "groups",
            "additionalProperties": [
                "sam_account_name",
                "cloud_displayname"
            ]
        }
    ]
}
```

### 省略可能な要求の例

アプリケーションの ID 構成に関するプロパティを更新し、省略可能な要求を有効にして構成するには、複数のオプションがあります。

- Azure portal で実行できます
- マニフェストを使用できます。
- [Microsoft Graph API](https://learn.microsoft.com/ja-jp/graph/use-the-api) を使用してアプリケーションを更新するアプリケーションを記述することもできます。 Microsoft Graph API リファレンス ガイドの [OptionalClaims](https://learn.microsoft.com/ja-jp/graph/api/resources/optionalclaims) 型は、省略可能な要求の構成に役立ちます。

次の例では、Azure portal とマニフェストを使用して、アプリケーション用のアクセス、ID、SAML トークンにオプションの要求を追加します。 アプリケーションが受け取ることができるトークンの型ごとに、さまざまなオプションの要求が追加されます。

- ID トークンには、完全な形式 (`<upn>_<homedomain>#EXT#@<resourcedomain>`) でフェデレーション ユーザーの UPN が含まれます。
- 他のクライアントがこのアプリケーションに要求するアクセス トークンには、`auth_time` 要求が含まれます。
- SAML トークンには `skypeId` ディレクトリ スキーマ拡張機能が含まれます (この例では、このアプリの ID は `ab603c56068041afb2f6832e2a17e237` です)。 SAML トークンは Skype ID を `extension_ab603c56068041afb2f6832e2a17e237_skypeId` として公開します。

Azure portal で要求を構成します。

1. オプションの要求を構成するアプリケーションを選択します。
2. [ **管理**] で、[ **トークンの構成**] を選択します。
3. [ **省略可能な要求の追加]** を選択し、 **ID** トークンの種類を選択し、要求の一覧から **upn** を選択して、[ **追加**] を選択します。
4. [ **省略可能な要求の追加]** を選択し、[ **アクセス** トークンの種類] を選択し、要求の一覧から **auth\_time** を選択してから、[ **追加]** を選択します。
5. [トークン構成の概要] 画面で、 **upn** の横にある鉛筆アイコンを選択し、[ **外部認証** ] トグルを選択して、[保存] を選択 **します**。
6. [ **省略可能な要求の追加]** を選択し、 **SAML** トークンの種類を選択し、要求の一覧から **extn.skypeID** を選択し (skypeID という Microsoft Entra ユーザー オブジェクトを作成した場合にのみ適用されます)、[ **追加**] を選択します。

マニフェストで要求を構成します。

1. オプションの要求を構成するアプリケーションを選択します。
2. [ **管理**] で [ **マニフェスト** ] を選択し、インライン マニフェスト エディターを開きます。
3. このエディターを使用して、マニフェストを直接編集できます。 マニフェストは [Application エンティティ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest)のスキーマに従い、保存されるとマニフェストを自動的に書式設定します。 新しい要素が `optionalClaims` プロパティに追加されます。

    ```json
    "optionalClaims": {
        "idToken": [
            {
                "name": "upn",
                "essential": false,
                "additionalProperties": [
                    "include_externally_authenticated_upn"
                ]
            }
        ],
        "accessToken": [
            {
                "name": "auth_time",
                "essential": false
            }
        ],
        "saml2Token": [
            {
                "name": "extension_ab603c56068041afb2f6832e2a17e237_skypeId",
                "source": "user",
                "essential": true
            }
        ]
    }
    ```
4. マニフェストの更新が完了したら、[ **保存]** を選択してマニフェストを保存します。

### AMR 要求

`amr` (認証方法参照) 要求は、ユーザーの認証方法を識別します。 `multipleauthn`と`mfa`の値は、ユーザーが MFA を完了したときにのみ出力されます。

Microsoft Entra IDには、Salesforce および Salesforce サンドボックス ギャラリー アプリの SAML アサーションを発行するときに、詳細な認証情報が自動的に含まれます。 その他の Salesforce 統合の場合、識別子が HTTPS を使用し、ホスト名が `.my.salesforce.com` で終わる場合 (例: )、Microsoft Entra ID は `https://contoso.my.salesforce.com` によってアプリを認識することもできます。 Microsoft Entra IDでは、このチェックに**応答 URL (Assertion Consumer Service URL)** または**サインオン URL は**使用されません。

SAML 統合でこの情報が自動的に受信されない場合は、アプリ登録用のアプリケーション マニフェストを開きます。 `optionalClaims.saml2Token`で、`amr`要求を追加または更新し、要求の`additionalProperties`配列に`include_granular_amr`を含めます。 既存のオプションのクレームを保持します。 マニフェストの例については、「 SAML アプリケーションの詳細な AMR 値を構成する」を参照してください。

#### SAML アプリケーションの詳細な AMR 値を構成する

Microsoft Entra 管理センターでは現在、`include_granular_amr`の UI オプションは提供されていません。 アプリケーション マニフェストで、またはMicrosoft Graphを使用して、このプロパティを構成します。 `include_granular_amr` プロパティは、SAML トークンで詳細な認証方法の値を出力するように `amr` クレームを変更します。

アプリケーション マニフェストを構成するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)で、**Entra ID**&gt;**App の登録**に移動します。
2. アプリの登録を選択します。
3. [ **管理**] で、[マニフェスト] を選択 **します**。
4. 次の構成で、 `optionalClaims` プロパティを追加または更新します。 アプリケーションに必要な既存の省略可能なクレームを保持します。

    ```json
    "optionalClaims": {
        "saml2Token": [
            {
                "name": "amr",
                "essential": false,
                "additionalProperties": [
                    "include_granular_amr"
                ]
            }
        ]
    }
    ```
5. **[保存] を選択します**。

または、Microsoft Graph [Update アプリケーション](https://learn.microsoft.com/ja-jp/graph/api/application-update) API を使用します。 `{applicationObjectId}`をアプリケーション登録のオブジェクト ID に置き換えます。 要求本文には、保持を行う既存のオプションのクレーム構成をすべて含めてください。

```http
PATCH https://graph.microsoft.com/v1.0/applications/{applicationObjectId}
Content-Type: application/json

{
    "optionalClaims": {
        "saml2Token": [
            {
                "name": "amr",
                "essential": false,
                "additionalProperties": [
                    "include_granular_amr"
                ]
            }
        ]
    }
}
```

SAML クレームの詳細については、[authnmethodreferences](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-sign-on-saml-protocol#authnmethodreferences) を参照してください。

#### OIDC アプリケーションの AMR クレームを構成する

OpenID Connect (OIDC) v2.0 アプリケーションの場合、アプリケーションで必要なトークン タイプに、`amr` というオプションのクレームを追加します。 `include_granular_amr` プロパティは SAML アプリケーションにのみ適用され、OIDC アプリケーションには必要ありません。 次のアプリケーション マニフェストは、ID トークンとアクセス トークンの両方で `amr` クレームを要求します。

```json
"optionalClaims": {
    "idToken": [
        {
            "name": "amr",
            "essential": false
        }
    ],
    "accessToken": [
        {
            "name": "amr",
            "essential": false
        }
    ]
}
```

### 制限事項

アプリケーションは、省略可能な要求として最大 10 個の拡張属性を発行できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/optional-claims-reference"} -->
## 省略可能な要求参照 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims-reference
- Summary: Microsoft ID プラットフォームのトークンに含めることができる省略可能な要求の詳細を含む要求参照。

省略可能な要求を使用すると、次のことができます。

- アプリケーションのトークンに含める要求を選択します。
- Microsoft ID プラットフォームがトークンで返す特定の要求の動作を変更します。
- アプリケーションのカスタム要求を追加してアクセスします。

オプションの要求は、v1.0 形式のトークンと v2.0 形式のトークンと SAML トークンの両方でサポートされますが、v1.0 から v2.0 への移行時にほとんどの値が提供されます。 Microsoft ID プラットフォームでは、クライアントによる最適なパフォーマンスを確保するために、より小さいトークン サイズが使用されます。 その結果、以前はアクセス トークンと ID トークンに含まれていたクレームがいくつか v2.0 トークンに存在しなくなり、特にアプリケーションごとに要求する必要があります。

| アカウントの種類 | v1.0 トークン | v2.0 トークン |
| --- | --- | --- |
| 個人用Microsoft アカウント | なし | サポート |
| Microsoft Entra アカウント | サポート | サポート |

### v1.0 と v2.0 の省略可能な要求セット

アプリケーションが使用するために既定で使用できる省略可能な要求のセットを次の表に示します。 拡張属性とディレクトリ拡張機能でカスタム データを使用して、アプリケーションの省略可能な要求を追加できます。 アクセス トークンに要求を追加すると、要求は、アプリケーション によって要求された要求 ではなく、アプリケーション (Web API) 要求されたアクセス トークンに適用されます。 クライアントが API にアクセスする方法に関係なく、API に対する認証に使用されるアクセス トークンに適切なデータが存在します。

手記

これらの要求の大部分は、v1.0 および v2.0 トークンの JWT に含めることができますが、[トークンの種類] 列に記載されている場合を除き、SAML トークンには含まれません。 コンシューマー アカウントは、[ユーザーの種類] 列にマークされた、これらの要求のサブセットをサポートします。 一覧表示されている要求の多くはコンシューマー ユーザーには適用されません (テナントがないため、`tenant_ctry` には値がありません)。

次の表に、v1.0 と v2.0 の省略可能な要求セットを示します。

| 名前 | 形容 | トークンの種類 | ユーザーの種類 | 筆記 |
| --- | --- | --- | --- | --- |
| `acct` | テナントのユーザー アカウントの状態 | JWT、SAML |  | ユーザーがテナントのメンバーである場合、値は `0`。 ゲストの場合、値は `1`です。 |
| `acrs` | 認証コンテキスト ID | JWT | Microsoft Entra ID | ベアラーが実行できる操作の認証コンテキスト ID を示します。 認証コンテキスト ID を使用して、アプリケーションとサービス内からステップアップ認証の要求をトリガーできます。 多くの場合、`xms_cc` 要求と共に使用されます。 |
| `auth_time` | ユーザーが最後に認証された時刻。 | JWT |  |  |
| `ctry` | ユーザーの国/地域 | JWT |  | この要求が存在し、フィールドの値が標準の 2 文字の国/地域コード (FR、JP、SZ など) である場合に返されます。 |
| `email` | このユーザーの報告された電子メール アドレス | JWT、SAML | MSA、Microsoft Entra ID | ユーザーがテナントのゲストである場合、この値は既定で含まれます。 マネージド ユーザー (テナント内のユーザー) の場合は、この省略可能な要求を通じて要求するか、v2.0 でのみ OpenID スコープで要求する必要があります。 この値は正しいことは保証されておらず、時間の経過と同時に変更可能です。承認やユーザーのデータの保存には使用しないでください。 詳細については、「[このデータ](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)にアクセスする権限をユーザーが持っているかどうかを検証する」を参照してください。 アプリでアドレス指定可能なメール アドレスが必要な場合は、この要求を提案または UX の事前入力として使用して、ユーザーに直接このデータを要求します。 |
| `fwd` | IP アドレス | JWT |  | 要求元のクライアントの元のアドレスを追加します (VNET 内の場合)。 |
| `groups` | グループ要求のオプションの書式設定 | JWT、SAML |  | `groups` 要求は、[アプリケーション マニフェスト](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest)の GroupMembershipClaims 設定と共に使用されます。この設定も必要です。 |
| `idtyp` | トークンの種類 | JWT アクセス トークン | 特殊: アプリ専用アクセス トークン内のみ | トークンがアプリ専用トークンの場合、値は `app` されます。 この要求は、API がトークンがアプリ トークンかアプリ +ユーザー トークンかを判断するための最も正確な方法です。 |
| `login_hint` | ログイン ヒント | JWT | MSA、Microsoft Entra ID | base 64 でエンコードされた不透明で信頼性の高いログイン ヒント要求。 この値は変更しないでください。 この要求は、SSO を取得するためにすべてのフローで `login_hint` OAuth パラメーターに使用するのに最適な値です。 アプリケーション間で渡して、アプリケーション間でサイレント SSO を支援することもできます。アプリケーション A は、ユーザーのサインイン、`login_hint` 要求の読み取り、アプリケーション B へのリンクをユーザーが選択したときにクエリ文字列またはフラグメント内のアプリケーション B に要求と現在のテナント コンテキストを送信できます。競合状態と信頼性の問題を回避するために、`login_hint` 要求 *には、ユーザーの現在のテナントが含まれていない*、既定ではユーザーのホーム テナントが使用されます。 ユーザーが別のテナントから来たゲスト シナリオでは、サインイン要求でテナント識別子を指定する必要があります。 を使用して、パートナーのアプリに同じ情報を渡します。 この要求は、SDK の既存の `login_hint` 機能で使用することを目的としていますが、公開されています。 |
| `tenant_ctry` | リソース テナントの国/リージョン | JWT |  | 管理者がテナント レベルで設定する場合を除き、`ctry` と同じです。また、標準の 2 文字の値にする必要があります。 |
| `tenant_region_scope` | リソース テナントのリージョン | JWT |  |  |
| `upn` | ユーザープリンシパルネーム | JWT、SAML |  | `username_hint` パラメーターで使用できるユーザーの識別子。 ユーザーの永続的な識別子ではなく、承認やユーザー情報を一意に識別するために使用しないでください (データベース キーなど)。 代わりに、データベース キーとしてユーザー オブジェクト ID (`oid`) を使用します。 詳細については、「[要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-validation)を検証してアプリケーションと API をセキュリティで保護する」を参照してください。 [代替ログイン ID](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-use-email-signin) を使用してサインインするユーザーには、ユーザー プリンシパル名 (UPN) を表示しないでください。 代わりに、ユーザーにサインイン状態を表示するには、次の ID トークン要求を使用します。v1 トークンの場合は `preferred_username` または `unique_name`、v2 トークンの場合は `preferred_username`。 この要求は自動的に含まれますが、ゲスト ユーザー の場合の動作を変更するために他のプロパティをアタッチするオプションの要求として指定できます。 `login_hint` 使用には、`login_hint` 要求を使用する必要があります。UPN などの人間が判読できる識別子は信頼できません。 |
| `verified_primary_email` | ユーザーの PrimaryAuthoritativeEmail から提供される | JWT |  |  |
| `verified_secondary_email` | ユーザーの SecondaryAuthoritativeEmail からソース | JWT |  |  |
| `vnet` | VNET 指定子情報。 | JWT |  |  |
| `xms_cc` | クライアント機能 | JWT | Microsoft Entra ID | トークンを取得したクライアント アプリケーションがクレーム チャレンジを処理できるかどうかを示します。 クレーム `acrs`と共によく使用されます。 この要求は、条件付きアクセスと継続的アクセス評価のシナリオでよく使用されます。 トークンが発行されるリソース サーバーまたはサービス アプリケーションは、トークン内にこの要求が存在することを制御します。 アクセス トークンの `cp1` 値は、クライアント アプリケーションが要求チャレンジを処理できることを識別する権限のある方法です。 詳細については、「[要求チャレンジ、要求要求、およびクライアント機能](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge?tabs=dotnet)を参照してください。 |
| `xms_edov` | ユーザーのメール ドメイン所有者が確認済みかどうかを示すブール値。 | JWT |  | ユーザー アカウントが存在し、テナント管理者がドメインの検証を行ったテナントに属している場合、電子メールはドメイン検証済みと見なされます。 また、電子メールは、Microsoft アカウント (MSA)、Google アカウント、またはワンタイム パスコード (OTP) フローを使用した認証に使用する必要があります。 Facebook アカウントと SAML/WS-Fed アカウント **、検証済みドメイン** はありません。 この要求をトークンで返すには、`email` 要求が存在する必要があります。 |
| `xms_pdl` | 優先されるデータの場所 | JWT |  | 複数地域テナントの場合、優先されるデータの場所は、ユーザーが存在する地理的リージョンを示す 3 文字のコードです。 詳細については、[Microsoft Entra Connect の推奨されるデータの場所に関するドキュメント](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-preferreddatalocation)を参照してください。 |
| `xms_pl` | ユーザー優先言語 | JWT |  | ユーザーの優先言語 (設定されている場合)。 ゲスト アクセス シナリオで、ホーム テナントから提供されます。 書式設定された LL-CC ("en-us")。 |
| `xms_tpl` | テナント優先言語 | JWT |  | リソース テナントの優先言語 (設定されている場合)。 書式設定された LL ("en")。 |
| `ztdid` | ゼロタッチ展開 ID | JWT |  | `Windows AutoPilot` に使用されるデバイス ID。 |

警告

`email` または `upn` 要求値を使用して、アクセス トークン内のユーザーがデータにアクセスできるようにする必要があるかどうかを格納または判断しないでください。 このような変更可能な要求値は時間の経過と同時に変化し、承認に対して安全で信頼性が低い可能性があります。

### v2.0 固有の省略可能な要求セット

これらの要求は常に v1.0 トークンに含まれますが、要求されない限り v2.0 トークンには含まれません。 これらの要求は、JWT (ID トークンとアクセス トークン) にのみ適用されます。

| JWT 要求 | 名前 | 形容 | 筆記 |
| --- | --- | --- | --- |
| `ipaddr` | IPアドレス | クライアントがログインした IP アドレス。 |  |
| `onprem_sid` | オンプレミスのセキュリティ識別子 |  |  |
| `pwd_exp` | パスワードの有効期限 | パスワードの有効期限が切れる `iat` 要求の時刻から経過した秒数。 この要求は、パスワードの有効期限が近づいている場合にのみ含まれます (パスワード ポリシーの "通知日" で定義)。 |  |
| `pwd_url` | パスワードの URL を変更する | ユーザーが自分のパスワードを変更するためにアクセスできる URL。 この要求は、パスワードの有効期限が近づいている場合にのみ含まれます (パスワード ポリシーの "通知日" で定義)。 |  |
| `in_corp` | 企業ネットワーク内 | クライアントが企業ネットワークからログインしているかどうかを通知します。 そうでない場合、要求は含まれません。 | MFA の [信頼できる IP](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-mfasettings#trusted-ips) 設定に基づきます。 |
| `family_name` | 名字 | ユーザー オブジェクトで定義されているユーザーの姓、姓、またはファミリ名を提供します。 たとえば、`"family_name":"Miller"`します。 | MSA およびMicrosoft Entra IDでサポートされます。 `profile` スコープが必要です。 |
| `given_name` | 名前 | ユーザー オブジェクトに設定された、ユーザーの最初の名前または "指定された" 名前を提供します。 たとえば、`"given_name": "Frank"`します。 | MSA およびMicrosoft Entra IDでサポートされます。 `profile` スコープが必要です。 |
| `upn` | ユーザー プリンシパル名 | `username_hint` パラメーターで使用できるユーザーの識別子。 ユーザーの永続的な識別子ではなく、承認やユーザー情報を一意に識別するために使用しないでください (データベース キーなど)。 詳細については、「[要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-validation)を検証してアプリケーションと API をセキュリティで保護する」を参照してください。 代わりに、データベース キーとしてユーザー オブジェクト ID (`oid`) を使用します。 [代替ログイン ID](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-use-email-signin) を使用してサインインするユーザーには、ユーザー プリンシパル名 (UPN) を表示しないでください。 代わりに、次の `preferred_username` 要求を使用して、ユーザーにサインイン状態を表示します。 | `profile` スコープが必要です。 |
| `amr` | 認証方法リファレンス | トークンのサブジェクトが認証された方法を識別します。 認証方法ごとに出力Microsoft Entra ID値については、Microsoft Entra認証方法の AMR 値を参照してください。 |  |

### v1.0 固有の省略可能な要求セット

v2 トークン形式の機能強化の一部は、セキュリティと信頼性の向上に役立つため、v1 トークン形式を使用するアプリで利用できます。 これらの機能強化は、SAML トークンではなく JWT にのみ適用されます。

| JWT 要求 | 名前 | 形容 | 筆記 |
| --- | --- | --- | --- |
| `aud` | 聴衆 | JWT には常に存在しますが、v1 アクセス トークンでは、さまざまな方法で出力できます。つまり、appID URI、末尾のスラッシュの有無、リソースのクライアント ID などです。 このランダム化は、トークン検証の実行時にコーディングが困難になる場合があります。 この要求の `additionalProperties` を使用して、v1 アクセス トークン内のリソースのクライアント ID が常に設定されていることを確認します。 | v1 JWT アクセス トークンのみ |
| `preferred_username` | 優先ユーザー名 | v1 トークン内の優先ユーザー名要求を提供します。 この要求により、トークンの種類に関係なく、アプリでユーザー名ヒントを提供し、人間が判読できる表示名を簡単に表示できるようになります。 使用、`upn`、または `unique_name`ではなく、この省略可能な要求を使用することをお勧めします。 | v1 ID トークンとアクセス トークン |

#### 省略可能な要求の `additionalProperties`

一部の省略可能な要求は、要求の返し方を変更するように構成できます。 これらの `additionalProperties` は、データの期待が異なるオンプレミス アプリケーションの移行を支援するために主に使用されます。 たとえば、`include_externally_authenticated_upn_without_hash` は、UPN でハッシュ マーク (`#`) を処理できないクライアントに役立ちます。

| プロパティ名 | `additionalProperty`名 | 形容 |
| --- | --- | --- |
| `upn` |  | SAML 応答と JWT 応答の両方、および v1.0 トークンと v2.0 トークンの両方に使用できます。 |
|  | `include_externally_authenticated_upn` | リソース テナントに格納されているゲスト UPN が含まれます。 たとえば、`foo_hometenant.com#EXT#@resourcetenant.com`します。 |
|  | `include_externally_authenticated_upn_without_hash` | 前に示したのと同じですが、ハッシュ マーク (`#`) がアンダースコア (`_`) に置き換えられる点が異なります (例: `foo_hometenant.com_EXT_@resourcetenant.com`)。 |
| `aud` |  | v1 アクセス トークンでは、この要求は、`aud` 要求の形式を変更するために使用されます。 この要求は、v2 トークンまたはバージョンの ID トークンには影響しません。ここで、`aud` 要求は常にクライアント ID です。 この構成を使用して、API が対象ユーザーの検証をより簡単に実行できるようにします。 アクセス トークンに影響を与えるすべての省略可能な要求と同様に、リソースはアクセス トークンを所有しているため、要求内のリソースはこの省略可能な要求を設定する必要があります。 |
|  | `use_guid` | リソース (API) のクライアント ID を GUID 形式で出力します。これは、実行時に依存するのではなく、常に `aud` 要求として出力されます。 たとえば、リソースがこのフラグを設定し、そのクライアント ID が `00001111-aaaa-2222-bbbb-3333cccc4444`されている場合、そのリソースのアクセス トークンを要求するすべてのアプリは、`aud` : `00001111-aaaa-2222-bbbb-3333cccc4444`を持つアクセス トークンを受け取ります。 この要求が設定されていない場合、API は、`aud`、`api://MyApi.com`、`api://MyApi.com/`、またはその API のアプリ ID URI として設定されたその他の値、およびリソースのクライアント ID の `api://myapi.com/AdditionalRegisteredField` 要求を持つトークンを取得できます。 |
| `idtyp` |  | この要求は、トークンの種類 (アプリ、ユーザー、デバイス) を取得するために使用されます。 既定では、アプリ専用トークンに対してのみ出力されます。 アクセス トークンに影響を与えるすべての省略可能な要求と同様に、リソースはアクセス トークンを所有しているため、要求内のリソースはこの省略可能な要求を設定する必要があります。 |
|  | `include_user_token` | ユーザー トークンの `idtyp` 要求を出力します。 idtyp 要求セットにこの省略可能な追加プロパティがない場合、API はアプリ トークンの要求のみを取得します。 |

##### `additionalProperties` の例

```json
"optionalClaims": {
    "idToken": [
        {
            "name": "upn",
            "essential": false,
            "additionalProperties": [
                "include_externally_authenticated_upn"
            ]
        }
    ]
}
```

この `optionalClaims` オブジェクトにより、クライアントに返された ID トークンに、もう一方のホーム テナントとリソース テナントの情報を含む `upn` 要求が含まれます。 `upn` 要求は、ユーザーがテナント内のゲスト (認証に別の IDP を使用する) の場合にのみ、トークンで変更されます。

### Microsoft Entra認証方法の AMR 値

`amr` (認証方法参照) 要求は、ユーザーの認証方法を識別します。 `amr`要求は Salesforce アプリケーションに対して既定で送信されるため、これらのアプリの構成変更は必要ありません。 他のすべての SAML アプリケーションの場合、アプリケーション管理者は、AMR 要求を要求するために、オプションの `amr` 要求と `include_granular_amr` 追加プロパティをアプリ登録に追加する必要があります。 `multipleauthn`と`mfa`の値は、ユーザーが MFA を完了したときにのみ出力されます。

SAML の詳細については、 [authnmethodreferences](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-sign-on-saml-protocol#authnmethodreferences) を参照してください。

OIDC については、次の表を参照してください。各認証方法で送信Microsoft Entra ID`authnmethodsreferences`値の一覧を示します。

| Microsoft Entra の認証方法 | OIDC v2.0 トークン要求 |
| --- | --- |
| パスワード | `pwd` |
| Authenticator プッシュ | `rsa`、`ngcmfa`、`mfa` |
| Authenticator TOTP | `totp`、`mfa` |
| ハードウェア OATH トークン | `hotp`、`mfa` |
| 電話によるサインイン (パスワードレス認証アプリ) | `swk`、`rsa`、`mfa` |
| SMS | `sms`、`mfa` |
| 通話 | `tel`、`mfa` |
| Email | `emailotp`、`mfa` |
| FIDO2 セキュリティ キー (PRMFA) | `fido`、`mfa` |
| Passkey (デバイス バインド) (PRMFA) | `fido`、`mfa` |
| Passkey (synced) (PRMFA) | `fido`、`mfa` |
| Windows Hello for Business (PRMFA) | `hwk`、`mfa`、`ngcmfa` |
| 証明書ベースの認証 (多要素 CBA の PRMFA) | `hwk` (多要素 CBA) または `x509` (単一因子 CBA)、 `mfa`、 `rsa` |
| 一時アクセス パス (TAP) | `otp`、`mfa` |
| Windows統合認証 (Kerberos) | `wia` |
| デバイス ベースの X509 認証 | `x509` |

Microsoftには、単一要素 Certificate-Based 認証 (CBA) とデバイス ベースの X.509 認証の両方の`amr`要求に`x509`が含まれています。 ただし、x509 だけが存在しても、フィッシングに強い MFA (PRMFA) とは見なされません。 PRMFA 要件を満たすために、ユーザーは追加の MFA 要素を完了する必要もあります。これは、認証コンテキストの他の認証方法インジケーターによって反映されます。 Microsoft Entra IDは、外部 MFA プロバイダーから送信された`amr`値と、Microsoft Entra IDで実行される認証方法の`amr`値を転送します。 詳細については、「 [サポートされている AMR 要求](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-external-method-provider#supported-amr-claims)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/permissions-consent-overview"} -->
## Microsoft ID プラットフォームでのアクセス許可と同意の概要 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview
- Summary: Microsoft ID プラットフォームでの同意とアクセス許可に関する基本的な概念とシナリオについて説明します

Microsoft ID プラットフォームでは、保護されたリソースへのアクセスを必要とするセキュリティで保護されたアプリケーションを開発するために、アクセス許可と同意を理解することが重要です。 この記事では、アクセス許可と同意に関連する基本的な概念とシナリオの概要について説明し、アプリケーション開発者がユーザーと管理者に必要な承認を要求するのに役立ちます。 これらの概念を理解することで、アプリケーションが必要とするアクセスのみを要求し、信頼とセキュリティを確保できます。

電子メールや予定表データなどの保護されたリソースにアクセスするには、アプリケーションでリソース所有者の承認が必要です。 リソース所有者は、アプリの要求に同意または拒否できます。 これらの基本的な概念を理解すると、ユーザーと管理者から必要なアクセスのみを要求する、より安全で信頼できるアプリケーションを構築するのに役立ちます。

### アクセスのシナリオ

アプリケーション開発者は、アプリケーションがデータにアクセスする方法を特定する必要があります。 アプリケーションでは、サインイン ユーザーの代わりに動作する委任アクセス、またはアプリケーションの専用 ID としてのみ動作するアプリ専用のアクセスを使用できます。

[Image: アクセス シナリオの図を示す画像。]

#### 委任アクセス (ユーザーの代わりにアクセス)

このアクセス シナリオでは、ユーザーはクライアント アプリケーションにサインインしています。 クライアント アプリケーションは、ユーザーの代わりにリソースにアクセスします。 委任アクセスでは、委任されたアクセス許可が必要です。 クライアントとユーザーの両方に、要求を行うための許可を個別に付与する必要があります。 委任アクセスのシナリオの詳細については、[委任アクセスのシナリオ](https://learn.microsoft.com/ja-jp/entra/identity-platform/delegated-access-primer)に関する記事を参照してください。

クライアント アプリの場合、適切な委任されたアクセス許可を付与する必要があります。 委任されたアクセス許可は、スコープとも呼ばれます。 スコープは、クライアント アプリケーションでユーザーの代わりにアクセスできる対象を表す、特定のリソースのアクセス許可です。 スコープについて詳しくは、「[スコープとアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc)」を参照してください。

ユーザーの場合、承認は、ユーザーがリソースにアクセスするために付与される特権に依存します。 たとえば、[Microsoft Entra のロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/custom-overview) によって、ディレクトリ リソースにアクセスするための許可をユーザーに付与でき、また Exchange Online の RBAC によって、メールと予定表のリソースにアクセスするための許可をユーザーに付与できます。 アプリケーションの RBAC の詳細については、「アプリケーションの [RBAC」](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-rbac-for-developers)を参照してください。

#### アプリ専用のアクセス (ユーザーが関与しないアクセス)

このアクセス シナリオでは、ユーザーがサインインしていない状態でアプリケーションが単独で動作します。 アプリケーション アクセスは、自動化やバックアップなどのシナリオで使用されます。 このシナリオには、バックグラウンド サービスやデーモンとして実行されるアプリが含まれます。 特定のユーザーをサインインさせたくない場合や、複数のユーザーに対してデータが必要になる場合に適しています。 アプリ専用アクセス シナリオの詳細については、「 [アプリ専用アクセス](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-only-access-primer)」を参照してください。

アプリ専用のアクセスでは、委任されたスコープではなくアプリ ロールが使用されます。 同意によって付与されたアプリ ロールは、アプリケーションのアクセス許可とも呼ばれます。 クライアント アプリには、呼び出し先となるリソース アプリの適切なアプリケーション アクセス許可を付与する必要があります。 付与後、クライアント アプリでは、要求されたデータにアクセスできます。 クライアント アプリケーションへのアプリ ロールの割り当てについて詳しくは、「[アプリケーションへのアプリ ロールの割り当て](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps#assign-app-roles-to-applications)」を参照してください。

### アクセス許可の種類

**委任されたアクセス許可**は、委任アクセス シナリオで使用されます。 これらは、ユーザーの代わりにアプリケーションが動作できるようにするアクセス許可です。 アプリケーションは、サインインしているユーザーがアクセスできなかったものにアクセスできません。

たとえば、ユーザーに代わって委任されたアクセス許可 `Files.Read.All` 付与されたアプリケーションを取得します。 アプリケーションは、ユーザーが個人的にアクセスできるファイルのみを読み取ることができます。

**アプリケーションのアクセス許可** (アプリ ロールとも呼ばれる) は、サインイン ユーザーが関与しないアプリ専用のアクセスのシナリオで使用されます。 アプリケーションは、アクセス許可が関連付けられているすべてのデータにアクセスできます。

たとえば、Microsoft Graph API のアプリケーションアクセス許可 `Files.Read.All` 付与されたアプリケーションは、Microsoft Graph を使用してテナント内の任意のファイルを読み取ることができるとします。 一般的に、ある API のサービス プリンシパルの管理者または所有者のみが、その API によって公開されるアプリケーションのアクセス許可に同意できます。

#### 委任されたアクセス許可とアプリケーションのアクセス許可の比較

| アクセス許可の種類 | 委任されたアクセス許可 | アプリケーションのアクセス許可 |
| --- | --- | --- |
| アプリの種類 | Web/モバイル/シングルページ アプリ (SPA) | Web/デーモン |
| アクセスのコンテキスト | ユーザーの代理でアクセスを取得する | ユーザーなしでアクセスを取得する |
| 同意できるユーザー | - ユーザーは自分のデータに同意できます  - 管理者はすべてのユーザーに同意できます | 管理者のみが同意できます |
| 同意の方法 | - 静的: アプリ登録時に構成されたリスト  - 動的: サインイン時に個々のアクセス許可を要求する | - 静的のみ: アプリ登録時に構成されたリスト |
| その他の名前 | - スコープ  - OAuth2 アクセス許可のスコープ | - アプリ ロール  - アプリ専用のアクセス許可 |
| 同意の結果 (Microsoft Graph に固有) | [OAuth2PermissionGrant](https://learn.microsoft.com/ja-jp/graph/api/resources/oauth2permissiongrant) | [appRoleAssignment](https://learn.microsoft.com/ja-jp/graph/api/resources/approleassignment) |

### 同意

アプリケーションにアクセス許可を付与する方法の 1 つは、同意による方法です。 同意とは、アプリケーションが保護されたリソースにアクセスすることを、ユーザーまたは管理者が承認するプロセスです。 たとえば、ユーザーが初めてアプリケーションにサインインしようとしたとき、そのアプリケーションで、ユーザーのプロファイルを表示し、ユーザーのメールボックスの内容を読み取るためのアクセス許可を要求できます。 ユーザーには、同意プロンプトを通じて、アプリが要求しているアクセス許可の一覧が表示されます。 同意プロンプトがユーザーに表示されるその他のシナリオは次のとおりです。

- 以前に許可された同意が取り消されたとき。
- サインイン中に特に同意を求めるようにアプリケーションがコーディングされているとき。
- アプリケーションが動的な同意を使って、実行時に必要に応じて新しいアクセス許可を要求する場合。

同意プロンプトの主要な詳細情報は、アプリケーションが必要とするアクセス許可の一覧とパブリッシャー情報です。 管理者とエンド ユーザーの両方の同意プロンプトと同意エクスペリエンスの詳細については、 [アプリケーションの同意エクスペリエンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/application-consent-experience)に関するページを参照してください。

#### ユーザーの同意

ユーザーの同意は、ユーザーがアプリケーションにサインインしようとしたときに行われます。 ユーザーはサインイン資格情報を提供します。この資格情報は、同意が既に付与されているかどうかを判断するためにチェックされます。 必要なアクセス許可へのユーザーまたは管理者の同意を示すレコードがない場合、ユーザーには同意プロンプトが表示され、要求されたアクセス許可をアプリケーションに付与するように求められます。 管理者は、ユーザーに代わって同意を付与する必要がある場合があります。

#### 管理者の同意

必要なアクセス許可によっては、一部のアプリケーションでは、管理者が同意を付与することが必要になる場合があります。 たとえば、アプリケーションのアクセス許可と多くの強い権限の委任されたアクセス許可には、管理者のみが同意できます。

管理者は、自分自身または組織全体のために同意を行うことができます。 ユーザーと管理者の同意について詳しくは、[ユーザーと管理者の同意の概要](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/user-admin-consent-overview)に関するページを参照してください。

認証要求では、同意が付与されていない場合、およびこれらの高い権限のアクセス許可のいずれかが要求された場合、管理者の同意を求められます。

カスタム アプリケーション スコープを含むアクセス許可要求は高い特権とは見なされないため、管理者の同意は必要ありません。

#### 事前承認

事前認証を使用すると、リソース アプリケーションの所有者は、事前認証された一連のアクセス許可に対する同意プロンプトをユーザーに表示しなくても、クライアント アプリにアクセス許可を付与できます。 事前認証の詳細については、「 [スコープとアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc#preauthorization)」を参照してください。

### その他の認可システム

同意フレームワークは、アプリケーションまたはユーザーが保護されたリソースにアクセスすることを認可する方法の 1 つにすぎません。 管理者は、機密情報へのアクセスを許可している他の認可システムを把握しておく必要があります。 Microsoft のさまざまな承認システムの例としては、 [Microsoft Entra 組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)、 [Azure RBAC](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/overview)、 [Exchange RBAC](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/application-rbac)、 [Teams リソース固有の同意](https://learn.microsoft.com/ja-jp/microsoftteams/platform/graph-api/rsc/resource-specific-consent)などがあります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/publisher-verification-overview"} -->
## 発行者の確認の概要 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/publisher-verification-overview
- Summary: Microsoft ID プラットフォームの発行者の確認プログラムで、特典、プログラムの要件、よく寄せられる質問について説明します。

発行者の確認により、アプリ ユーザーと組織の管理者は、Microsoft ID プラットフォームと統合されたアプリを発行する開発者の組織の信頼性に関する情報を得られます。

確認済み発行者のアプリである場合は、そのアプリを公開する Organization が信頼できることを、Microsoft が確認済みということになります。 アプリの確認には、[確認済み](https://learn.microsoft.com/ja-jp/partner-center/verification-responses)の Microsoft AI Cloud Partner Program (CPP) (旧称 Microsoft Partner Network (MPN)) アカウントの使用、および確認済みの PartnerID とアプリ登録の関連付けが含まれます。

アプリの発行者が確認されると、アプリの Microsoft Entra 同意プロンプトや他の Web ページに青い "*確認済み*" バッジが表示されます。

[Image: Microsoft アプリの同意プロンプトの例を示すスクリーンショット。]

次のビデオは、このプロセスの説明です。

発行者の確認は主に、[OAuth 2.0 と OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols) を使用するマルチテナント アプリを [Microsoft ID プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-overview)で構築する開発者向けです。 このような種類のアプリでは、OpenID Connect を使用してユーザーをサインインさせたり、OAuth 2.0 と [Microsoft Graph](https://developer.microsoft.com/graph/) などの API を使用してデータへのアクセスを要求したりできます。

### メリット

アプリの発行者の確認には、次の利点があります。

- **顧客に対する透明性の向上とリスクの軽減**。 発行者の確認は、顧客が信頼する開発者によって公開されたアプリを特定し、組織内のリスクを軽減するのに役立ちます。
- **ブランド化の向上**。 Microsoft Entra アプリの*同意プロンプト*、エンタープライズ アプリ ページ、およびユーザーと管理者に表示されるその他のアプリ要素に、青い "[確認済み](https://learn.microsoft.com/ja-jp/entra/identity-platform/application-consent-experience)" バッジが表示されます。
- **よりスムーズなエンタープライズ導入**。 組織の管理者は、主要なポリシー条件として発行者確認の状態が含まれた[ユーザー同意ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-user-consent)を構成できます。

注意

2020 年 11 月以降、[リスクに基づくステップアップ同意](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-risk-based-step-up-consent)が有効になっている場合、ユーザーは発行者が確認 "*されていない*"、新しく登録されたマルチテナント アプリに同意できません。 このポリシーは、2020 年 11 月 8 日以降に登録されたアプリに適用されます。これらのアプリでは、OAuth 2.0 を使用して、基本的なサインインと読み取りユーザー プロファイルを超えるアクセス許可を要求し、アプリが登録されているテナントではないテナント内のユーザーに同意を要求します。 このシナリオでは、同意画面に警告が表示されます。 この警告は、未確認の発行者によってアプリが作成されたことと、アプリがダウンロードまたはインストールされるリスクがあることをユーザーに通知します。

### 必要条件

アプリ開発者は、発行者の確認プロセスを完了するためにいくつかの要件を満たす必要があります。 多くの Microsoft パートナーは、これらの要件を既に満たしています。

- 開発者は、[確認](https://partner.microsoft.com/membership)プロセスが完了している有効な [Microsoft AI Cloud Partner Program](https://learn.microsoft.com/ja-jp/partner-center/verification-responses) アカウントの Partner One ID を持っている必要があります。 この CPP アカウントは、開発者の Organization の[パートナー グローバル アカウント (PGA)](https://learn.microsoft.com/ja-jp/partner-center/account-structure#the-top-level-is-the-partner-global-account-pga) である必要があります。

    注意

    発行者の確認に使用する CPP アカウントは、パートナーの場所 Partner One ID にすることはできません。 現時点では、発行者の確認プロセスでは場所 Partner OneID はサポートされていません。
- 発行者確認済みのアプリは、Microsoft Entra の職場または学校アカウントを使用して登録する必要があります。 Microsoft アカウントを使用して登録されたアプリは、発行者を確認できません。
- アプリが登録される Microsoft Entra テナントは、PGA に関連付けられている必要があります。 アプリが登録されているテナントが PGA に関連付けられているプライマリ テナントでない場合は、[マルチテナント アカウントとして CPP PGA を設定し、Microsoft Entra テナントを関連付け](https://learn.microsoft.com/ja-jp/partner-center/multi-tenant-account#add-an-azure-ad-tenant-to-your-account)ます。
- アプリは Microsoft Entra テナントに登録され、[発行元ドメイン](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-configure-publisher-domain)が設定されている必要があります。 この機能は、Azure AD B2C テナントではサポートされていません。
- CPP アカウント確認時に使用される電子メール アドレスのドメインは、アプリに対して設定されている発行元ドメインに一致するか、Microsoft Entra テナントに追加された、DNS で検証済みの[カスタム ドメイン](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain)である必要があります。 (**注**\_\_: アプリの発行元ドメインが \*.onmicrosoft.com である場合、発行元確認済みにはなりません)
- 確認を開始するユーザーは、Microsoft Entra ID でのアプリの登録とパートナー センターでの CPP アカウントの両方を変更することが許可されている必要があります。 検証を開始するユーザーは、Microsoft Entra ID とパートナー センターの両方で必要なロールのいずれかを持っている必要があります。

    - Microsoft Entra ID では、このユーザーは、アプリケーション管理者またはクラウド アプリケーション管理者のいずれかの[ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)のメンバーである必要があります。
    - パートナー センターでは、このユーザーは、CPP パートナー管理者またはアカウント管理者のいずれかの[ロール](https://learn.microsoft.com/ja-jp/partner-center/permissions-overview)を持っている必要があります。
- 検証を開始するユーザーは、[Microsoft Entra 多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-getstarted)を使用してサインインする必要があります。
- 発行者は、[開発者用の Microsoft ID プラットフォームの利用規約](https://learn.microsoft.com/ja-jp/legal/microsoft-identity-platform/terms-of-use)に同意する必要があります。

これらの要件を既に満たしている開発者は、数分で確認を受けることができます。 発行者の確認では、前提条件の完了に関連する料金はありません。

### 各国のクラウドでの発行者の確認

発行者確認は、各国のクラウドではサポートされていません。 各国のクラウド テナントに登録されているアプリは、現時点では発行者確認できません。

### よく寄せられる質問

発行者の確認プログラムについてよく寄せられる質問を確認します。 要件とプロセスに関する一般的な質問については、[発行者確認済みとしてのアプリのマーク](https://learn.microsoft.com/ja-jp/entra/identity-platform/mark-app-as-publisher-verified)に関するページを参照してください。

- **発行者の確認では、アプリまたはその発行者について何が通知 "*されない*" のですか。** 青色の "*確認済み*" バッジは、アプリで検索する可能性のある品質基準を意味したり示したりしません。 たとえば、アプリまたはその発行者が特定の認定を受けているのか、業界標準に準拠しているか、ベスト プラクティスに従っているかを知りたい場合があります。 発行者の確認では、この情報は提供されません。 この情報は、[Microsoft 365 アプリ認定](https://learn.microsoft.com/ja-jp/microsoft-365-app-certification/overview)などの他の Microsoft プログラムによって提供されます。 確認済み発行者の状態は、アプリのセキュリティと [OAuth 同意要求](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/manage-consent-requests)を評価するときに考慮すべきいくつかの条件の 1 つに過ぎません。
- **アプリ開発者の発行者確認コストはどれくらいですか。 ライセンスは必要ですか。** Microsoft では、発行者の確認に対して開発者に料金を請求しません。 確認済みの発行者になるためにライセンスは必要ありません。
- **発行者の確認は、Microsoft 365 の発行者の構成証明や Microsoft 365 のアプリ認定とどのように関連していますか。**[Microsoft 365 の発行者の構成証明](https://learn.microsoft.com/ja-jp/microsoft-365-app-certification/docs/attestation)と [Microsoft 365 のアプリ認定](https://learn.microsoft.com/ja-jp/microsoft-365-app-certification/docs/certification)は、開発者が、顧客が自信を持って採用できる信頼できるアプリを公開するのに役立つ補完的なプログラムです。 発行者の確認は、このプロセスの最初の手順です。 Microsoft 365 の発行者の構成証明または Microsoft 365 のアプリ認定を完了するための条件を満たすアプリを作成するすべての開発者は、発行者の確認を完了する必要があります。 組み合わされたプログラムにより、アプリを Microsoft 365 と統合する開発者は、さらに多くの利点を得ることができます。
- **発行者の確認は Microsoft Entra アプリケーション ギャラリーと同じですか?** 不正解です。 発行者の確認は [Microsoft Entra アプリケーション ギャラリー](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/v2-howto-app-gallery-listing)を補完するものですが、別のプログラムです。 発行者の確認基準に適合する開発者は、Microsoft Entra アプリケーション ギャラリーまたはその他のプログラムに参加するのとは別に、発行者の確認を完了する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-cli-app-node-sign-in-users"} -->
## クイック スタート - CLI アプリ Node.js サンプルでユーザーをサインインする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-cli-app-node-sign-in-users
- Summary: 外部テナントのコマンド ライン インターフェイス (CLI) アプリケーション Node.js サンプルでユーザーを認証する方法について説明します

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このクイック スタートでは、サンプルの Node Command Line Interface (CLI) アプリケーションを使用して、外部テナントのユーザーをサインインさせます。 サンプル アプリケーションでは、[Microsoft Authentication Library for Node](https://learn.microsoft.com/ja-jp/javascript/api/%40azure/msal-node/) (MSAL Node) を使用して認証を処理します。

### 前提条件

- [Visual Studio Code](https://code.visualstudio.com/download) または別のコードエディター。
- [Node.js](https://nodejs.org)。
- 外部テナント。 作成するには、次の方法から選択します。
    - (推奨)[Microsoft Entra External ID 拡張機能](https://aka.ms/ciamvscode/samples/marketplace) を使用して、Visual Studio Code で外部テナントを直接設定します。
    - [Microsoft Entra 管理センターで新しい外部テナント](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal) を作成します。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **モバイル アプリケーションとデスクトップ アプリケーション**のプラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **カスタム リダイレクト URI**: `http://localhost`
- Microsoft Entra 管理センターでアプリをユーザー フローに関連付けます。 このユーザー フローは、複数のアプリケーションで使用できます。 詳細については、「 [外部テナント内のアプリのセルフサービス サインアップ ユーザー フローを作成する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers) 」および「 [ユーザー フローにアプリケーションを追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)」を参照してください。

### パブリック クライアント フローを有効にする

アプリをパブリック クライアントとして識別するには、次の手順に従います。

1. **[管理]** で、 **[認証]** を選択します。
2. **[詳細設定]** で、**[パブリック クライアント フローを許可する]** に対して **[はい]** を選択します。
3. **[保存]** を選択して変更を保存します。

### サンプル Node.js CLI アプリケーションを複製またはダウンロードする

サンプル アプリケーションを取得するには、GitHub から複製するか、.zip ファイルとしてダウンロードします。

- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial.git
    ```
- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

### サンプル Node.js CLI アプリケーションを構成する

クライアント アプリケーション (Node.js CLI アプリ) が Microsoft Entra アプリ登録の詳細を使用するように構成するには、IDE でプロジェクトを開き、次の手順に従います。

1. *App\authConfig.js* ファイルを開きます。
2. プレースホルダーを見つけてください。

    - `Enter_the_Application_Id_Here` の既存の値を Microsoft Entra 管理センターからコピーした `node-cli-app` アプリケーションのアプリケーション ID (clientId) で置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名が分からない場合は、[テナントの詳細を読み取る](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)方法を確認してください

### サンプル Node.js CLI アプリケーションを実行してテストする

これでサンプル Node.js CLI アプリケーションをテストできるようになりました。

1. ご利用のターミナルで、次のコマンドを実行します。

    ```console
    cd 1-Authentication\6-sign-in-node-cli-app\App
    npm start
    ```
2. ブラウザーが自動的に開き、次のようなページが表示されるはずです。

    [Image: Node CLI アプリケーションのサインイン ページのスクリーンショット。]
3. サインイン ページで、**[メール アドレス]** を入力します。 アカウントをお持ちでない場合は、**[アカウントをお持ちではない場合、作成できます]** を選択します。これで、サインアップ フローが開始されます。
4. サインアップ オプションを選択した場合は、メール、ワンタイム パスコード、新しいパスワード、その他のアカウントの詳細を入力した後、サインアップ フロー全体を完了します。 サインアップ フローを完了してサインインすると、次のスクリーンショットのようなページが表示されます。

    [Image: Node CLI アプリケーションのサインイン済みユーザーを示すスクリーンショット。]
5. ターミナルに戻り、ID トークン要求を含む認証情報を確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-configure-app-access-web-apis"} -->
## Web API アプリの登録と API のアクセス許可 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-access-web-apis
- Summary: このクイック スタートでは、Web API のアプリ登録と API アクセス許可を構成する方法と、これらのアクセス許可に管理者の同意を付与する方法について説明します。

このハウツー ガイドでは、Microsoft ID プラットフォームに登録されているクライアント アプリに、独自の Web API へのスコープ付きアクセス許可ベースのアクセスを提供します。 また、クライアント アプリに Microsoft Graph へのアクセスを提供します。

クライアント アプリの登録時に Web API のスコープを指定することにより、それらのスコープを含むアクセス トークンを Microsoft ID プラットフォームからクライアント アプリに取得できます。 次にそのコード内で、Web API により、アクセス トークンにあるスコープに基づいて、リソースに対するアクセス許可ベースのアクセスを提供できます。

### 前提条件

- アクティブなサブスクリプションが含まれる Azure アカウント。 [アカウントを無料で作成します](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- [クイック スタートの完了: アプリケーションを登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)
- [クイック スタートの完了: Web API を公開するようにアプリケーションを構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-expose-web-apis)する

### Web API にアクセスするためのアクセス許可を追加する

クライアント アプリケーションが Web API にアクセスできるようにするには、Web API にアクセスするためのアクセス許可をクライアント アプリケーションに追加する必要があります。 同様に、Web API で、クライアント アプリケーションのアクセス スコープとロールを構成する必要があります。

クライアント アプリケーションに独自の Web API へのアクセスを許可するには、次の 2 つのアプリ登録が必要です。

- [クライアント アプリの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app#register-an-application)
- 公開されたスコープを使用した [Web API の登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-expose-web-apis)

この図は、2 つのアプリ登録が相互にどのように関連しているかを示しています。クライアント アプリのアクセス許可の種類が異なり、Web API では、クライアント アプリケーションがアクセスできるスコープが異なります。 このセクションでは、クライアント アプリの登録にアクセス許可を追加します。

[Image: 右側にスコープが公開されている Web API と左側にクライアント アプリがあり、それらのスコープがアクセス許可として選択されていることを示す線図]

クライアント アプリと Web API の両方を登録し、スコープを作成して API を公開したら、次の手順に従って、API に対するクライアントのアクセス許可を構成できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使用して、[ **ディレクトリとサブスクリプション** ] メニューからアプリの登録を含むテナントに切り替えます。
3. **Entra ID**&gt;**App 登録**に移動し、(Web API *ではなく*) クライアント アプリケーションを選択します。
4. **[API のアクセス許可**]、[**アクセス許可の追加]** の順に選択し、サイドバーで **[マイ API**] を選択します。

    [Image: [アプリの登録]、[API のアクセス許可]、[アクセス許可の追加] と [マイ API] のボタンが強調表示されているスクリーンショット。ユーザーが API アクセス許可を要求できるようにします。]
5. 前提条件の一部として登録した Web API を選択し、[ **委任されたアクセス許可**] を選択します。

    - **委任されたアクセス許可** は、サインインしているユーザーとして Web API にアクセスし、次の手順で選択したアクセス許可にアクセスを制限する必要があるクライアント アプリに適しています。 この例 **では、[委任されたアクセス許可** ] を選択したままにします。
    - **アプリケーションのアクセス許可** は、サインインまたは同意のためにユーザーが操作することなく、Web API に自身でアクセスする必要があるサービスタイプまたはデーモンタイプのアプリケーション用です。 Web API のアプリケーション ロールを定義していない限り、このオプションは無効になります。
6. [ **アクセス許可の選択**] で、Web API に対して定義したスコープを持つリソースを展開し、サインインしているユーザーに代わってクライアント アプリが持つ必要があるアクセス許可を選択します。

    - [前のクイック スタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-expose-web-apis)で指定したスコープ名の例を使用した場合は、**Employees.Read.All** と `Employees.Write.All` が表示されます。
7. 前提条件の作業の完了時に作成したアクセス許可を選択します (例: `Employees.Read.All`)。
8. [ **アクセス許可の追加]** を選択してプロセスを完了します。

API にアクセス許可を追加すると、選択したアクセス許可が **[構成されたアクセス許可**] の下に表示されます。 次の図は、クライアント アプリの登録に追加された *Employees.Read.All* の委任されたアクセス許可の例を示しています。

[Image: 新しく追加されたアクセス許可が表示されている Azure portal の [構成済みのアクセス許可] ウィンドウ]

Microsoft Graph API の *User.Read* アクセス許可にも気付く場合があります。 このアクセス許可は、Azure portal にアプリを登録すると自動的に追加されます。

### Microsoft Graph にアクセスするためのアクセス許可を追加する

アプリケーションでは、サインインしたユーザーの代わりに独自の Web API にアクセスすることに加えて、Microsoft Graph に格納されているユーザーの (またはその他の) データにアクセスしたり、そのデータを変更したりすることが必要な場合があります。 または、サービスまたはデーモン アプリがそれ自体として Microsoft Graph にアクセスし、ユーザーによる操作なしで操作を実行することが必要な場合があります。

#### Microsoft Graph への委任されたアクセス許可

Microsoft Graph に対する委任されたアクセス許可を構成することで、クライアント アプリケーションがログインしたユーザーの代わりに操作を実行できるようになり、たとえば、電子メールを読んだり、プロファイルを変更したりできます。 既定では、クライアント アプリのユーザーは、構成済みの委任されたアクセス許可への同意をログイン時に求められます。

1. クライアント アプリケーションの **[概要**] ページで、[**API のアクセス許可**] を選択します&gt;**アクセス許可の追加**&gt;**Microsoft Graph**
2. [ **委任されたアクセス許可]** を選択します。 Microsoft Graph には多くのアクセス許可が公開されており、最もよく使用されるものが一覧の一番上に表示されます。
3. [ **アクセス許可の選択**] で、次のアクセス許可を選択します。

    | 権限 | 説明 |
    | --- | --- |
    | `email` | ユーザーの電子メール アドレスの表示 |
    | `offline_access` | アクセス権を付与したデータへのアクセスの管理 |
    | `openid` | ユーザーをログインさせる |
    | `profile` | ユーザーの基本プロファイルの表示 |
4. [ **アクセス許可の追加]** を選択してプロセスを完了します。

アクセス許可を構成すると常に、アプリのユーザーは、アプリが彼らに代わってリソース API にアクセスできるようにするための同意をサインイン時に求められます。

管理者は、 *すべての* ユーザーに代わって同意を付与して、ユーザーに同意を求めないようにすることもできます。 管理者の同意については、この記事の「 API のアクセス許可と管理者の同意の詳細 」セクションで後述します。

#### Microsoft Graph へのアプリケーションのアクセス許可

ユーザーによる操作や同意なしにそれ自体として認証される必要があるアプリケーション用に、アプリケーションのアクセス許可を構成します。 アプリケーションのアクセス許可は、通常、API に "ヘッドレス" 方式でアクセスするバックグラウンド サービスやデーモン アプリ、および別の (ダウンストリーム) API にアクセスする Web API によって使用されます。

次の手順では、例として Microsoft Graph の *Files.Read.All* アクセス許可にアクセス許可を付与します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使用して、[ **ディレクトリとサブスクリプション** ] メニューからアプリの登録を含むテナントに切り替えます。
3. **Entra ID**&gt;**App 登録**に移動し、クライアント アプリケーションを選択します。
4. **API のアクセス許可**&gt;**アクセス許可の追加**&gt;**Microsoft Graph**&gt;**アプリケーションのアクセス許可**。
5. Microsoft Graph によって公開されるすべてのアクセス許可は、[ **アクセス許可の選択]** の下に表示されます。
6. アプリケーションに付与する 1 つ以上のアクセス許可を選択します。 たとえば、組織内のファイルをスキャンし、特定のファイルの種類または名前について警告するデーモン アプリがあるとします。 [ **アクセス許可の選択**] で [ **ファイル**] を展開し、 `Files.Read.All` アクセス許可を選択します。
7. [ **アクセス許可の追加] を選択します**。
8. Microsoft Graph の *Files.Read.All* アクセス許可など、一部のアクセス許可には管理者の同意が必要です。 管理者の同意を付与するには、[ **管理者の同意の付与** ] ボタンを選択します。このボタンについては、後の「 管理者の同意」セクション で説明します。

#### クライアントの資格情報を構成する

アプリケーションのアクセス許可を使用するアプリは、独自の資格情報を使用してそれ自体として認証を行い、ユーザーによる操作を必要としません。 アプリケーション (または API) がアプリケーションのアクセス許可を使用して、Microsoft Graph、独自の Web API、または別の API にアクセスできるようにするには、そのクライアント アプリの資格情報を構成する必要があります。

アプリの資格情報の構成の詳細については、「[クイック スタート: Microsoft ID プラットフォームにアプリケーションを登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials)する」の[「資格情報の追加](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)」セクションを参照してください。

### API のアクセス許可と管理者の同意に関する詳細

アプリ登録の **[API アクセス許可** ] ウィンドウには、[ 構成済みのアクセス許可 ] テーブルと [管理者の同意] ボタンが含まれています。このボタンについては、次のセクションで説明します。

#### 構成されたアクセス許可

**[API のアクセス許可**] ウィンドウの **[構成済みのアクセス許可**] テーブルには、アプリケーションが基本的な操作に必要なアクセス許可の一覧 *(必要なリソース アクセス (RRA)* の一覧) が表示されます。 ユーザーまたは管理者は、アプリを使用する前に、これらのアクセス許可に同意する必要があります。 その他のオプションのアクセス許可は、後から (動的な同意を使用して) 実行時に要求できます。

これは、ユーザーがアプリに関して同意する必要がある最小限のアクセス許可の一覧です。 他にもある可能性がありますが、これらは常に必要です。 セキュリティのため、およびユーザーと管理者がアプリをより快適に使用できるようにするため、必要のないことは要求しないでください。

このテーブルに表示されるアクセス許可を追加または削除するには、前述の手順を使用します。 管理者は、テーブルに表示される API のアクセス許可の完全なセットに対して管理者の同意を付与し、個々のアクセス許可の同意を取り消すことができます。

#### 管理者の同意のボタン

**[{your tenant} に管理者の同意を付与**する] ボタンを使用すると、管理者はアプリケーション用に構成されたアクセス許可に管理者の同意を付与できます。 このボタンを選択すると、同意アクションの確認を求めるダイアログが表示されます。

[Image: Azure portal の [構成済みのアクセス許可] ウィンドウで強調表示されている [管理者の同意の付与] ボタン]

同意を付与すると、管理者の同意が必要なアクセス許可が、同意付与済みとして表示されます。

[Image: Files.Read.All アクセス許可に対して付与された管理者の同意を示すアクセス許可テーブルを Azure portal で構成する]

管理者でない場合、またはアプリケーションに対してアクセス許可が構成されていない場合は、[管理者の **同意の付与** ] ボタンが *無効になります* 。 アクセス許可が付与されていてもまだ構成されていない場合、管理者の同意ボタンをクリックすると、これらのアクセス許可を処理するように求められます。 構成されたアクセス許可にそれらを追加するか、それらを削除することができます。

#### アプリケーションのアクセス許可を削除する

アプリケーションに必要以上に多くのアクセス許可を付与しないことが重要です。 アプリケーションでアクセス許可に対する管理者の同意を取り消すには、次のようにします。

1. アプリケーションに移動し、 **API のアクセス許可**を選択します。
2. [ **構成済みのアクセス許可**] で、削除するアクセス許可の横にある 3 つのドットを選択し、[ **管理者の同意の取り消**し] を選択します。
3. 表示されるポップアップで、[ **はい、削除** ] を選択して、アクセス許可の管理者の同意を取り消します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-configure-app-expose-web-apis"} -->
## Web API を公開するようにアプリケーションを構成する方法 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-expose-web-apis
- Summary: このハウツー ガイドでは、Web API を Microsoft ID プラットフォームに登録し、そのスコープを構成し、API のリソースへのアクセス許可ベースのアクセス許可をクライアントに公開します。

このハウツー ガイドでは、Web API を Microsoft ID プラットフォームに登録し、スコープを追加してクライアント アプリに公開します。 Web API を登録し、スコープを介して公開し、所有者とアプリ ロールを割り当てると、API にアクセスする承認済みのユーザーおよびクライアント アプリに、リソースに対するアクセス許可ベースのアクセス権を付与できます。

### 前提条件

- アクティブなサブスクリプションを持つ Azure アカウント。 お持ちでない場合は、[無料のアカウントを作成してください](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- [Microsoft Entra 管理センター](https://entra.microsoft.com/)に登録されているアプリケーション。 まだ登録していない場合は、今すぐ[登録してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app#register-an-application)。

### Web API を登録する

API へのアクセスには、アクセス スコープとロールの構成が必要です。 リソース アプリケーション Web API をクライアント アプリケーションに公開する場合は、API のアクセス スコープとアクセス ロールを構成します。 クライアント アプリケーションから Web API にアクセスする場合は、アプリの登録で API にアクセスするためのアクセス許可を構成します。 Web API 内のリソースへのスコープ付きアクセス権を付与するには、まず API を Microsoft ID プラットフォームに登録する必要があります。

1. [クラウド アプリケーション管理者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)にサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使用し、**[ディレクトリとサブスクリプション]** メニューからアプリケーション登録が含まれるテナントに切り替えます。
3. [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app#register-an-application)の手順を実行し、**[リダイレクト URI (省略可能)]** セクションをスキップします。 ユーザーは対話的にログインしないため、Web API のリダイレクト URI を構成する必要はありません。

### アプリケーションの所有者を割り当てる

1. [アプリの登録] の **[管理]** で、**[所有者]**、**[所有者の追加]** の順に選びます。
2. 新しいウィンドウで、アプリケーションに割り当てる所有者を見つけて選びます。 選択した所有者が右側のパネルに表示されます。 完了したら、**[選択]** で確定します。 これで、アプリ所有者が所有者の一覧に表示されます。

注記

API アプリケーションとアクセス許可を追加するアプリケーションの両方に所有者が割り当てられていることを確認します。そうしないと、API のアクセス許可を要求するときに API は一覧表示されません。

### アプリ ロールを割り当てる

1. [アプリの登録] の **[管理]** で、**[アプリ ロール]**、**[アプリ ロールの作成]** の順に選びます。
2. 次に、**[アプリ ロールの作成]** ペインでアプリ ロールの属性を指定します。 このチュートリアルでは、例の値を使用するか、独自の値を指定できます。

    | フィールド | 説明 | 例 |
    | --- | --- | --- |
    | **表示名** | アプリ ロールの名前 | "従業員レコード" |
    | **Allowed member types (許可されるメンバーの種類)** | アプリ ロールを、ユーザー/グループまたはアプリケーションのどちらに割り当てることができるかを指定します | *アプリケーション* |
    | **価値** | トークンの "ロール" 要求に表示される値 | `Employee.Records` |
    | **説明** | アプリ ロールの詳しい説明 | "アプリケーションは、従業員レコードにアクセスできる" |
3. アプリ ロールを有効にするチェックボックスをオンにし、**[適用]** を選択します。

### スコープを追加する

Web API を登録し、アプリ ロールと所有者を割り当てると、API のコードにスコープを追加して、コンシューマーに詳細なアクセス許可を付与できます。

クライアント アプリケーションのコードによって、保護されたリソース (Web API) への要求と共にアクセス トークンを渡すことにより、Web API で定義された操作を実行するアクセス許可が要求されます。 Web API では、操作に必要なスコープが受け取ったアクセス トークンに含まれている場合にのみ、要求された操作が実行されます。

#### 管理者とユーザーの同意が必要なスコープを追加する

まず、次の手順で `Employees.Read.All` という名前のスコープの例を作成します。

1. **API を公開する** を選択します。
2. ページの上部で、**アプリケーション ID URI** の横にある **[追加]** を選択します。 既定値は `api://<application-client-id>` です。 アプリ ID URI は、API のコードで参照するスコープのプレフィックスとして機能し、グローバルに一意である必要があります。 **[保存]** を選択します。
3. **[Add a scope] (スコープの追加)** を選択します。

    [Image: Azure portal のアプリ登録の [API の公開] ペイン]
4. 次に、 **[スコープの追加]** ペインでスコープの属性を指定します。 このチュートリアルでは、例の値を使用するか、独自の値を指定できます。

    | フィールド | 説明 | 例 |
    | --- | --- | --- |
    | **スコープ名** | スコープの名前。 一般的なスコープの名前付け規則は `resource.operation.constraint` です。 | `Employees.Read.All` |
    | **同意できるユーザー** | このスコープにユーザーが同意できるかどうかと、管理者の同意が必要かどうか。 **[管理者のみ]** は、より高い特権のアクセス許可にするために使用する必要があります。 | **管理者とユーザー** |
    | **管理者の同意の表示名** | 管理者のみに表示される、スコープの目的についての簡単な説明。 | *従業員レコードへの読み取り専用アクセス* |
    | **管理者の同意の説明** | 管理者のみに表示される、スコープによって付与されるアクセス許可の詳細な説明。 | *すべての従業員データへの読み取り専用アクセスをアプリケーションに許可します。* |
    | **ユーザーの同意の表示名** | スコープの目的に関する簡単な説明。 **[同意できるユーザー]** を **[管理者とユーザー]** に設定した場合にのみユーザーに表示されます。 | *従業員レコードへの読み取り専用アクセス* |
    | **ユーザーの同意の説明** | スコープによって付与されるアクセス許可の詳細な説明。 **[同意できるユーザー]** を **[管理者とユーザー]** に設定した場合にのみユーザーに表示されます。 | *従業員データへの読み取り専用アクセスをアプリケーションに許可します。* |
    | **状態** | スコープが有効になっているか、無効になっているか。 | **有効** |
5. **[スコープの追加]** を選択します。
6. (省略可能) 定義されているスコープに対してアプリのユーザーによる同意を求めるメッセージを表示しないようにするには、クライアント アプリケーションによる Web API へのアクセスを "*事前承認*" することができます。 ユーザーには同意を拒否する機会がないため、信頼できるクライアント アプリケーション "*だけ*" を事前承認します。

    1. [ **承認されたクライアント アプリケーション**] で、[ **クライアント アプリケーションの追加]** を選択します。
    2. 事前承認するクライアント アプリケーションの **[アプリケーション (クライアント) ID]** を入力します。 たとえば、以前に登録した Web アプリケーションのそれです。
    3. **[承認済みのスコープ]** で、同意を求めるメッセージを表示しないスコープを選択し、 **[アプリケーションの追加]** を選択します。

    この省略可能な手順を行った場合、クライアント アプリは承認済みのクライアント アプリ (PCA) になり、ユーザーはアプリにサインインするときに同意を求められません。

#### 管理者の同意が必要なスコープを追加する

次に、管理者だけが同意できる `Employees.Write.All` という名前の別のスコープの例を追加します。 通常、管理者の同意が必要なスコープは、より高い特権の操作に対するアクセス権を付与するために使用され、多くの場合、ユーザーが対話的にサインインしないバックエンド サービスまたはデーモンとして実行されるクライアント アプリケーションに使用されます。

`Employees.Write.All` のスコープの例を追加するには、「スコープの追加」セクションの手順を行い、**[スコープの追加]** ペインでこれらの値を指定します。 終了したら **[スコープの追加]** を選択します。

| フィールド | 値の例 |
| --- | --- |
| **スコープ名** | `Employees.Write.All` |
| **同意できるユーザー** | **管理者のみ** |
| **管理者の同意の表示名** | *従業員レコードへの書き込みアクセス* |
| **管理者の同意の説明** | *すべての従業員データへの書き込みアクセスをアプリケーションに許可します。* |
| **ユーザーの同意の表示名** | *なし (空のまま)* |
| **ユーザーの同意の説明** | *なし (空のまま)* |
| **状態** | **有効** |

#### 公開されたスコープを確認する

前のセクションで説明した両スコープ例を追加すると、次の画像のように、それらが Web API のアプリ登録の **[API の公開]** ペインに表示されます。

[Image: 2 つの公開されたスコープを示す [API の公開] ペインのスクリーンショット。]

スコープの完全な文字列は、Web API の **[アプリケーション ID URI]** とスコープの **[スコープ名]** を連結したものです。 たとえば、Web API のアプリケーション ID URI が `https://contoso.com/api` で、スコープ名が `Employees.Read.All` である場合、完全なスコープは次のようになります。

`https://contoso.com/api/Employees.Read.All`

### 公開されたスコープを使用する

このシリーズの次の記事では、この記事の手順で定義した Web API へのアクセスとスコープを使用して、クライアント アプリの登録を構成します。

クライアント アプリの登録に Web API へのアクセス許可が付与されると、ID プラットフォームはクライアントに OAuth 2.0 アクセス トークンを発行します。 クライアントから Web API を呼び出すと、アクセス トークンが表示されます。そのスコープ (`scp`) 要求は、クライアントのアプリ登録で指定したアクセス許可に設定されています。

公開するスコープは、必要に応じて後から追加することもできます。 Web API を使用すると、複数の操作に関連付けられた複数のスコープを公開できることを考慮してください。 リソースは、受け取った OAuth 2.0 アクセス トークンのスコープ (`scp`) 要求を評価することによって、実行時に Web API へのアクセスを制御します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-create-new-tenant"} -->
## Microsoft Entra テナントを作成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant
- Summary: このクイックスタートでは、認証と認可に Microsoft ID プラットフォームを利用するアプリケーションの開発に使用する Microsoft Entra テナントを作成する方法について学習します。

ID とアクセスの管理に Microsoft ID プラットフォームを使用するアプリを構築するには、Microsoft Entra "テナント" にアクセスする必要があります。 アプリの登録と管理、Microsoft 365 や他の Web API のデータへのアクセスの構成、条件付きアクセスなどの機能の有効化は、Microsoft Entra テナント内で行います。

テナントは組織を表します。 これは、組織やアプリ開発者が Microsoft との関係を築いたときに受け取る Microsoft Entra ID の専用インスタンスです。 この関係は、たとえば、Azure、Microsoft Intune、または Microsoft 365 へのサインアップから始めることができます。

各 Microsoft Entra テナントは、他の Microsoft Entra テナントとは異なり、区別されています。 テナントには、職場および学校の ID、コンシューマー ID (Azure AD B2C テナントの場合)、アプリの登録の独自の表現があります。 テナント内のアプリの登録では、自分のテナント内のみまたはすべてのテナント内のアカウントからの認証を許可できます。

### 前提条件

アクティブなサブスクリプションが含まれる Azure アカウント。 [アカウントを無料で作成します](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。

### アプリを作成する対象のユーザーの種類を決定する

従業員と顧客の 2 つの異なる構成でテナントを作成できます。 環境は、アプリが認証するユーザーの種類だけで決まります。

このクイックスタートは、構築するアプリの種類に応じて、次の 2 つのシナリオに対応しています。

- 職場および学校のアカウント (Microsoft Entra ID) または Microsoft アカウント (Outlook.com や Live.com など) の従業員向けアプリおよびサービス
- ソーシャル アカウントとローカル アカウント用の顧客向けアプリとサービス

### 職場や学校のアカウント、または個人用 Microsoft アカウント

職場および学校アカウントまたは個人用 Microsoft アカウント (MSA) 用の環境を構築するために、既存の Microsoft Entra テナントを使用するか、新しいものを作成できます。

#### 既存の Microsoft Entra テナントを使用する

多くの開発者は、Microsoft Entra テナントに関連付けられたサービスまたはサブスクリプション (Microsoft 365 や Azure サブスクリプションなど) を通じてテナントを既に持っています。

テナントを確認するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[テナント作成者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#tenant-creator)としてサインインします。
2. 右上隅を確認します。 テナントがある場合は、自動的にサインインされます。 テナント名は、アカウント名のすぐ下に表示されます。
    - アカウント名をポイントすると、名前、メール アドレス、ディレクトリまたはテナント ID (GUID)、ドメインが表示されます。
    - アカウントが複数のテナントに関連付けられている場合は、アカウント名を選択してメニューを開き、そこでテナントを切り替えることができます。 各テナントには独自の ID があります。

ヒント

テナント ID を確認するには、次の操作を行います。

- アカウント名にマウスを重ねて、ディレクトリまたはテナント ID を表示します。
- **Entra ID**&gt;**Overview**&gt;**Properties** に移動し、**テナント ID を**探します。

アカウントにテナントが関連付けられていない場合は、アカウント名の下に GUID が表示されます。 Microsoft Entra テナントを作成するまで、アプリの登録などの操作は実行できません。

#### 新しい Microsoft Entra テナントを作成する

Microsoft Entra テナントがまだない場合、または開発用に新しいテナントを作成する場合は、「 [Microsoft Entra ID で新しいテナントを作成](https://learn.microsoft.com/ja-jp/entra/fundamentals/create-new-tenant)する」を参照してください。 アプリ テスト用のテナントを作成する場合は、 [テスト環境の構築に関するページを](https://learn.microsoft.com/ja-jp/entra/identity-platform/test-setup-environment)参照してください。

新しいテナントを作成するには、次の情報を入力します。

- **テナントの種類** - Microsoft Entra テナントと Azure AD B2C テナントのどちらかを選択する
- **組織名**
- **初期ドメイン** - 初期ドメイン `<domainname>.onmicrosoft.com` は編集または削除できません。 後からカスタマイズしたドメイン名を追加することができます。
- **国または地域**

メモ

テナントに名前を付けるときは、英数字を使用してください。 特殊文字は使用できません。 名前は 256 文字を超えてはいけません。

### ソーシャル アカウントとローカル アカウント

ソーシャルおよびローカル アカウントにサインインする、外部に公開されるアプリケーションのビルドを開始するには、外部構成を使用してテナントを作成します。 最初に、 [外部構成を使用したテナントの作成に関するページを](https://learn.microsoft.com/ja-jp/entra/external-id/customers/quickstart-tenant-setup)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-daemon-app-call-api"} -->
## クイック スタート - サンプル デーモン アプリで Web API を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-app-call-api
- Summary: Microsoft ID プラットフォームを使用して保護された Web API を呼び出すアクセス トークンを取得する方法を示すデーモン アプリ のコード サンプル クイック スタート

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このクイックスタートでは、サンプル デーモン アプリケーションを使用してアクセス トークンを取得し、 [Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) を使用して保護された Web API を呼び出します。

開始する前に、このページの上部にある **[テナントの種類** の選択] セレクターを使用して、テナントの種類を選択します。 Microsoft Entra ID には、 [従業員](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#workforce-tenants) と [外部](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#external-tenants)の 2 つのテナント構成が用意されています。 従業員テナントの構成は、従業員、内部アプリ、およびその他の組織リソースを対象としています。 外部テナントは、顧客向けのアプリ用です。

::: zone pivot="workforce"

このクイック スタートで使用するサンプル アプリは、Microsoft Graph API を呼び出すアクセス トークンを取得します。

### [前提条件]

- アクティブなサブスクリプションを持つ Azure アカウント。 アカウントをまだお持ちでない場合は、 [無料でアカウントを作成してください](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 次の Microsoft Entra ロールには、必要なアクセス許可が含まれます。
    - アプリケーション管理者
    - アプリケーション開発者
    - クラウド アプリケーション管理者
- 従業員テナント。 既定のディレクトリを使用するか、 [新しいテナントを設定](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)できます。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- アプリの登録にクライアント シークレットを追加します。 運用アプリではクライアント シークレットを使用**しないでください**。 代わりに、証明書またはフェデレーション資格情報を使用してください。 詳細については、「 [アプリケーションに資格情報を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials?tabs=client-secret)。

## [.NET](#tab/asp-dot-net-core-workforce)
- [.NET 6.0 SDK](https://dotnet.microsoft.com/download/dotnet) の最小要件。
- [Visual Studio 2022](https://visualstudio.microsoft.com/vs/) または [Visual Studio Code](https://code.visualstudio.com/)。

## [ノード](#tab/node-workforce)
- [Node.js](https://nodejs.org/en/download/package-manager).
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター。

## [Python](#tab/python-workforce)
- [Python 3 以降](https://www.python.org/downloads/release/python-364/)。
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター。

## [ジャワ](#tab/java-workforce)
- [Java Development Kit (JDK)](https://openjdk.java.net/) 8 以降。
- [Maven](https://maven.apache.org/)。
- 適切なコード エディター。

---

### デーモン アプリに API アクセス許可を付与する

デーモン アプリが Microsoft Graph API のデータにアクセスするには、必要なアクセス許可を付与します。 デーモン アプリには、アプリケーションの種類のアクセス許可が必要です。 ユーザーはデーモン アプリケーションと対話できないため、テナント管理者はこれらのアクセス許可に同意する必要があります。 アクセス許可を付与して同意するには、次の手順を使用します。

## [.NET](#tab/asp-dot-net-core-workforce)
.NET デーモン アプリの場合、アクセス許可を付与して同意する必要はありません。 このデーモン アプリは、独自のアプリ登録情報を読み取るので、アプリケーションのアクセス許可を与えられていない状態で読み取ることができます。

## [ノード](#tab/node-workforce)
1. [ **アプリの登録** ] ページで、作成したアプリケーション ( *ciam-client-app* など) を選択します。
2. **[管理]** の下にある **[API のアクセス許可]** を選択します。
3. [ **構成されたアクセス許可**] で、[ **アクセス許可の追加]** を選択します。
4. [ **Microsoft API** ] タブで、[ **Microsoft Graph &gt;&gt; アプリケーションのアクセス許可**] を選択します。 アプリがそれ自体としてサインインする場合は [ **アプリケーションのアクセス許可** ] オプションを選択しますが、ユーザーの代わりにはサインインしません。
5. [ **アクセス許可の選択** ] ボックスの一覧で、 **User.Read.All** を検索して選択します。 アプリが必要とするすべてのユーザーの完全なプロファイルを読み取ることができるように、このアクセス許可を付与します。
6. [ **アクセス許可の追加]** ボタンを選択します。
7. この時点で、アクセス許可が正しく割り当てられます。 ただし、デーモン アプリではユーザーが操作できないため、ユーザー自身がこれらのアクセス許可に同意することはできません。 テナント管理者は、テナント内のすべてのユーザーに代わって、次のアクセス許可に同意する必要があります。

    1. [&lt; を選択し&gt;、[**はい**] を選択します。
    2. [**最新の情報に更新**] を選択し、両方**のアクセス許可の [状態&lt;テナント名&gt;**が表示されることを確認します。

## [Python](#tab/python-workforce)
1. [ **アプリの登録** ] ページで、作成したアプリケーション ( *ciam-client-app* など) を選択します。
2. **[管理]** の下にある **[API のアクセス許可]** を選択します。
3. [ **構成されたアクセス許可**] で、[ **アクセス許可の追加]** を選択します。
4. [ **Microsoft API** ] タブで、[ **Microsoft Graph &gt;&gt; アプリケーションのアクセス許可**] を選択します。 アプリがそれ自体としてサインインする場合は [ **アプリケーションのアクセス許可** ] オプションを選択しますが、ユーザーの代わりにはサインインしません。
5. [ **アクセス許可の選択** ] ボックスの一覧で、 **User.Read.All** を検索して選択します。 アプリが必要とするすべてのユーザーの完全なプロファイルを読み取ることができるように、このアクセス許可を付与します。
6. [ **アクセス許可の追加]** ボタンを選択します。
7. この時点で、アクセス許可が正しく割り当てられます。 ただし、デーモン アプリではユーザーが操作できないため、ユーザー自身がこれらのアクセス許可に同意することはできません。 テナント管理者は、テナント内のすべてのユーザーに代わって、次のアクセス許可に同意する必要があります。

    1. [&lt; を選択し&gt;、[**はい**] を選択します。
    2. [**最新の情報に更新**] を選択し、両方**のアクセス許可の [状態&lt;テナント名&gt;**が表示されることを確認します。

## [ジャワ](#tab/java-workforce)
1. [ **アプリの登録** ] ページで、作成したアプリケーション ( *ciam-client-app* など) を選択します。
2. **[管理]** の下にある **[API のアクセス許可]** を選択します。
3. [ **構成されたアクセス許可**] で、[ **アクセス許可の追加]** を選択します。
4. [ **Microsoft API** ] タブで、[ **Microsoft Graph &gt;&gt; アプリケーションのアクセス許可**] を選択します。 アプリがそれ自体としてサインインする場合は [ **アプリケーションのアクセス許可** ] オプションを選択しますが、ユーザーの代わりにはサインインしません。
5. [ **アクセス許可の選択** ] ボックスの一覧で、 **User.Read.All** を検索して選択します。 アプリが必要とするすべてのユーザーの完全なプロファイルを読み取ることができるように、このアクセス許可を付与します。
6. [ **アクセス許可の追加]** ボタンを選択します。
7. この時点で、アクセス許可が正しく割り当てられます。 ただし、デーモン アプリではユーザーが操作できないため、ユーザー自身がこれらのアクセス許可に同意することはできません。 テナント管理者は、テナント内のすべてのユーザーに代わって、次のアクセス許可に同意する必要があります。

    1. [&lt; を選択し&gt;、[**はい**] を選択します。
    2. [**最新の情報に更新**] を選択し、両方**のアクセス許可の [状態&lt;テナント名&gt;**が表示されることを確認します。

---

### サンプル アプリケーションを複製またはダウンロードする

サンプル アプリケーションを取得するには、GitHub から複製するか、 *.zip* ファイルとしてダウンロードします。

- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

## [.NET](#tab/asp-dot-net-core-workforce)
```console
git clone https://github.com/Azure-Samples/ms-identity-docs-code-dotnet.git
```

- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-docs-code-dotnet/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

## [ノード](#tab/node-workforce)
```console
git clone https://github.com/azure-samples/ms-identity-javascript-nodejs-console.git 
```

- [.zip ファイルをダウンロードします](https://github.com/azure-samples/ms-identity-javascript-nodejs-console/archive/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

## [Python](#tab/python-workforce)
```console
git clone https://github.com/Azure-Samples/ms-identity-python-daemon.git 
```

- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-python-daemon/archive/master.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

## [ジャワ](#tab/java-workforce)
```console
git clone https://github.com/Azure-Samples/ms-identity-java-daemon.git
```

- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-java-daemon/archive/master.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

---

### プロジェクトを構成する

クライアント デーモン アプリ サンプルでアプリ登録の詳細を使用するには、次の手順に従います。

## [.NET](#tab/asp-dot-net-core-workforce)
1. コンソール ウィンドウを開き、 *ms-identity-docs-code-dotnet/console-daemon* ディレクトリに移動します。

    ```console
    cd ms-identity-docs-code-dotnet/console-daemon
    ```
2. *Program.cs*を開き、ファイルの内容を次のスニペットに置き換えます。

    ```csharp
     // Full directory URL, in the form of https://login.microsoftonline.com/<tenant_id>
     Authority = " https://login.microsoftonline.com/Enter_the_tenant_ID_obtained_from_the_Microsoft_Entra_admin_center",
     // 'Enter the client ID obtained from the Microsoft Entra admin center
     ClientId = "Enter the client ID obtained from the Microsoft Entra admin center",
     // Client secret 'Value' (not its ID) from 'Client secrets' in the Microsoft Entra admin center
     ClientSecret = "Enter the client secret value obtained from the Microsoft Entra admin center",
     // Client 'Object ID' of app registration in Microsoft Entra admin center - this value is a GUID
     ClientObjectId = "Enter the client Object ID obtained from the Microsoft Entra admin center"
    ```

    - `Authority` - 機関は、MSAL がトークンを要求できるディレクトリを示す URL です。 *Enter\_the\_tenant\_ID\_obtained\_from\_the\_Microsoft\_Entra\_admin\_center*を、先ほど記録した**ディレクトリ (テナント) ID** の値に置き換えます。
    - `ClientId` - アプリケーションの識別子 。クライアントとも呼ばれます。 引用符で囲まれたテキストを、登録済みアプリケーションの概要ページから前に記録した `Application (client) ID` 値に置き換えます。
    - `ClientSecret` - Microsoft Entra 管理センターでアプリケーション用に作成されたクライアント シークレット。 クライアント シークレットの **値** を入力します。
    - `ClientObjectId` - クライアント アプリケーションのオブジェクト ID。 引用符で囲まれたテキストを、登録済みアプリケーションの概要ページから前に記録した `Object ID` 値に置き換えます。

## [ノード](#tab/node-workforce)
エディターで *.env* ファイルを開き、プレースホルダーを置き換えます。

- `Enter_the_Application_Id_Here` は、先ほど登録したアプリケーションのアプリケーション (クライアント) ID で指定します。
- `Enter_the_Tenant_Id_Here` ワークフォース テナントのテナント ID を使用します。
- `Enter_the_Client_Secret_Here` 前に作成したクライアント シークレットを使用します。
- `Enter_the_Cloud_Instance_Id_Here` と `https://login.microsoftonline.com`。
- `Enter_the_Graph_Endpoint_Here` と `https://graph.microsoft.com/`。

## [Python](#tab/python-workforce)
1. *1-Call-MsGraph-WithSecret* ディレクトリに移動します。
2. エディターで、 **parameters.json** ファイルを開き、プレースホルダーを置き換えます。

    - `Enter_the_Application_Id_Here` は、先ほど登録したアプリケーションのアプリケーション (クライアント) ID で指定します。
    - `Enter_the_Tenant_Id_Here` ワークフォース テナントのテナント ID を使用します。
    - `Enter_the_Client_Secret_Here` 前に作成したクライアント シークレットを使用します。

## [ジャワ](#tab/java-workforce)
1. `msal-client-credential-secret` ディレクトリに移動します。
2. エディターで、 `src\main\resources\application.properties` ファイルを開き、プレースホルダーを置き換えます。

    - `Enter_the_Application_Id_Here` は、先ほど登録したアプリケーションのアプリケーション (クライアント) ID で指定します。
    - `Enter_the_Tenant_Id_Here` ワークフォース テナントのテナント ID を使用します。
    - `Enter_the_Client_Secret_Here` 前に作成したクライアント シークレットを使用します。

---

### アプリケーションを実行してテストする

サンプル アプリを構成しました。 実行とテストに進むことができます。

## [.NET](#tab/asp-dot-net-core-workforce)
コンソール ウィンドウから次のコマンドを実行して、アプリケーションをビルドして実行します。

```console
dotnet run
```

アプリケーションが正常に実行されると、次のスニペットのような応答が表示されます (簡潔にするために短縮されます)。

```console
{
"@odata.context": "https://graph.microsoft.com/v1.0/$metadata#applications/$entity",
"id": "00001111-aaaa-2222-bbbb-3333cccc4444",
"deletedDateTime": null,
"appId": "00001111-aaaa-2222-bbbb-3333cccc4444",
"applicationTemplateId": null,
"disabledByMicrosoftStatus": null,
"createdDateTime": "2021-01-17T15:30:55Z",
"displayName": "identity-dotnet-console-app",
"description": null,
"groupMembershipClaims": null,
...
}
```

#### 動作方法

デーモン アプリケーションは、(ユーザーの代わりにではなく) それ自体に代わってトークンを取得します。 ユーザーは独自の ID を必要とするため、デーモン アプリケーションと対話できません。 この種類のアプリケーションは、アプリケーション ID、資格情報 (シークレットまたは証明書)、およびアプリケーション ID URI を提示することで、アプリケーション ID を使用してアクセス トークンを要求します。 デーモン アプリケーションは、標準の [OAuth 2.0 クライアント資格情報付与フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow) を使用してアクセス トークンを取得します。

アプリは、Microsoft ID プラットフォームからアクセス トークンを取得します。 アクセス トークンのスコープは、Microsoft Graph API です。 その後、アプリはアクセス トークンを使用して、Microsoft Graph API から独自のアプリケーション登録の詳細を要求します。 アクセス トークンに適切なアクセス許可がある限り、アプリは Microsoft Graph API から任意のリソースを要求できます。

このサンプルでは、ユーザーの ID ではなく、無人ジョブまたは Windows サービスをアプリケーション ID で実行する方法を示します。

## [ノード](#tab/node-workforce)
1. 依存関係をインストールするには、次のコマンドを実行します。

    ```console
    npm install
    ```
2. アプリケーションを実行するには、次のコマンドを使用します。

    ```console
    node . --op getUsers
    ```

アプリが正常に実行されると、従業員テナントのすべてのユーザーの一覧を表す JSON 形式の出力が表示されます。 次のスニペットのようになります。

```json
{
  '@odata.context': 'https://graph.microsoft.com/v1.0/$metadata#users',
  value: [
    {
      businessPhones: [],
      displayName: 'Casey Jensen',
      givenName: 'Jense',
      jobTitle: null,
      mail: null,
      mobilePhone: null,
      officeLocation: null,
      preferredLanguage: null,
      surname: 'Casey',
      userPrincipalName: 'jensen@contoso.onmicrosoft.com',
      id: 'aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb'
    },
    ...
  ]
}

```

#### 動作方法

デーモン アプリケーションは、(ユーザーの代わりにではなく) それ自体に代わってトークンを取得します。 ユーザーは独自の ID を必要とするため、デーモン アプリケーションと対話できません。 この種類のアプリケーションは、アプリケーション ID、資格情報 (シークレットまたは証明書)、およびアプリケーション ID URI を提示することで、アプリケーション ID を使用してアクセス トークンを要求します。 デーモン アプリケーションは、標準の [OAuth 2.0 クライアント資格情報付与フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow) を使用してアクセス トークンを取得します。

アプリは、Microsoft ID プラットフォームからアクセス トークンを取得します。 アクセス トークンのスコープは、Microsoft Graph API です。 その後、アプリはアクセス トークンを使用して、Microsoft Graph API からテナント内のすべてのユーザーを読み取る。 アクセス トークンに適切なアクセス許可がある限り、アプリは Microsoft Graph API から任意のリソースを要求できます。 この場合、すべてのユーザーの完全なプロファイルを **読み取ることができるように、アプリ User.Read.All** アプリのアクセス許可を付与しました。

このサンプルでは、ユーザーの ID ではなく、無人ジョブまたは Windows サービスをアプリケーション ID で実行する方法を示します。

## [Python](#tab/python-workforce)
1. 依存関係をインストールするには、次のコマンドを実行します。

    ```console
    pip install -r requirements.txt
    ```
2. アプリケーションを実行するには、次のコマンドを使用します。

    ```console
    python confidential_client_secret_sample.py parameters.json
    ```

アプリが正常に実行されると、従業員テナントのすべてのユーザーの一覧を表す JSON 形式の出力が表示されます。 次のスニペットのようになります。

```json
{
  '@odata.context': 'https://graph.microsoft.com/v1.0/$metadata#users',
  value: [
    {
      businessPhones: [],
      displayName: 'Casey Jensen',
      givenName: 'Jense',
      jobTitle: null,
      mail: null,
      mobilePhone: null,
      officeLocation: null,
      preferredLanguage: null,
      surname: 'Casey',
      userPrincipalName: 'jensen@contoso.onmicrosoft.com',
      id: 'aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb'
    },
    ...
  ]
}

```

#### 動作方法

デーモン アプリケーションは、(ユーザーの代わりにではなく) それ自体に代わってトークンを取得します。 ユーザーは独自の ID を必要とするため、デーモン アプリケーションと対話できません。 この種類のアプリケーションは、アプリケーション ID、資格情報 (シークレットまたは証明書)、およびアプリケーション ID URI を提示することで、アプリケーション ID を使用してアクセス トークンを要求します。 デーモン アプリケーションは、標準の [OAuth 2.0 クライアント資格情報付与フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow) を使用してアクセス トークンを取得します。

アプリは、Microsoft ID プラットフォームからアクセス トークンを取得します。 アクセス トークンのスコープは、Microsoft Graph API です。 その後、アプリはアクセス トークンを使用して、Microsoft Graph API からテナント内のすべてのユーザーを読み取る。 アクセス トークンに適切なアクセス許可がある限り、アプリは Microsoft Graph API から任意のリソースを要求できます。 この場合、すべてのユーザーの完全なプロファイルを **読み取ることができるように、アプリ User.Read.All** アプリのアクセス許可を付与しました。

このサンプルでは、ユーザーの ID ではなく、無人ジョブまたは Windows サービスをアプリケーション ID で実行する方法を示します。

## [ジャワ](#tab/java-workforce)
IDE または から *ClientCredentialGrant.java* のメイン メソッドを実行して、サンプル アプリをテストできます。

1. 本体から、次のコマンドを実行します。

    ```
    $ mvn clean compile assembly:single
    ```

    このコマンドは、*/targets* ディレクトリに*msal-client-credential-secret-1.0.0.jar* ファイルを生成します。
2. */targets* ディレクトリに移動し、次のコマンドを使用して Java 実行可能ファイルを実行します。

    ```
    $ java -jar msal-client-credential-secret-1.0.0.jar
    ```

アプリが正常に実行されると、従業員テナントのすべてのユーザーの一覧を表す JSON 形式の出力が表示されます。 次のスニペットのようになります。

```json
{
  '@odata.context': 'https://graph.microsoft.com/v1.0/$metadata#users',
  value: [
    {
      businessPhones: [],
      displayName: 'Casey Jensen',
      givenName: 'Jense',
      jobTitle: null,
      mail: null,
      mobilePhone: null,
      officeLocation: null,
      preferredLanguage: null,
      surname: 'Casey',
      userPrincipalName: 'jensen@contoso.onmicrosoft.com',
      id: 'aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb'
    },
    ...
  ]
}

```

#### 動作方法

デーモン アプリケーションは、(ユーザーの代わりにではなく) それ自体に代わってトークンを取得します。 ユーザーは独自の ID を必要とするため、デーモン アプリケーションと対話できません。 この種類のアプリケーションは、アプリケーション ID、資格情報 (シークレットまたは証明書)、およびアプリケーション ID URI を提示することで、アプリケーション ID を使用してアクセス トークンを要求します。 デーモン アプリケーションは、標準の [OAuth 2.0 クライアント資格情報付与フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow) を使用してアクセス トークンを取得します。

アプリは、Microsoft ID プラットフォームからアクセス トークンを取得します。 アクセス トークンのスコープは、Microsoft Graph API です。 その後、アプリはアクセス トークンを使用して、Microsoft Graph API からテナント内のすべてのユーザーを読み取る。 アクセス トークンに適切なアクセス許可がある限り、アプリは Microsoft Graph API から任意のリソースを要求できます。 この場合、すべてのユーザーの完全なプロファイルを **読み取ることができるように、アプリ User.Read.All** アプリのアクセス許可を付与しました。

このサンプルでは、ユーザーの ID ではなく、無人ジョブまたは Windows サービスをアプリケーション ID で実行する方法を示します。

---

::: zone-end

::: zone pivot="external"

### [前提条件]

- アクティブなサブスクリプションを持つ Azure アカウント。 アカウントをまだお持ちでない場合は、 [無料でアカウントを作成してください](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 次の Microsoft Entra ロールには、必要なアクセス許可が含まれます。
    - アプリケーション管理者
    - アプリケーション開発者
    - クラウド アプリケーション管理者
- 外部テナント。 作成するには、次の方法から選択します。
    - (推奨) [Microsoft Entra 外部 ID 拡張機能](https://aka.ms/ciamvscode/samples/marketplace) を使用して、Visual Studio Code で外部テナントを直接設定します。
    - Microsoft Entra 管理センターで[新しい外部テナントを作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal)します。
- 次の構成で [、Microsoft Entra 管理センター](https://entra.microsoft.com) に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)参照してください。
    - **名前**: *ciam-daemon-app*
    - **サポートされているアカウントの種類**: *この組織のディレクトリ内のアカウントのみ (シングル テナント)*
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター。
- [.NET 7.0](https://dotnet.microsoft.com/learn/dotnet/hello-world-tutorial/install) 以降。
- [Node.js](https://nodejs.org) (ノード実装のみ)

### クライアント シークレットを作成する

登録済みアプリケーションのクライアント シークレットを作成します。 アプリケーションは、トークンの要求時にクライアント シークレットを使用して ID を証明します。

1. [ **アプリの登録** ] ページで、作成したアプリケーション ( *Web アプリ クライアント シークレット*など) を選択して **[概要** ] ページを開きます。
2. [ **管理**] で、 **証明書とシークレット**&gt;**クライアント シークレット**&gt;**新しいクライアント シークレット**の順に選択します。
3. [ **説明** ] ボックスに、クライアント シークレットの説明 ( *Web アプリ クライアント シークレット*など) を入力します。
4. [ **有効期限]** で、(組織のセキュリティ規則に従って) シークレットが有効な期間を選択し、[ **追加**] を選択します。
5. シークレットの値を記録 **します**。 この値は、後の手順で構成に使用します。 **証明書とシークレット**から移動した後、シークレット値は再び表示されず、取得できません。 必ず記録してください。

機密クライアント アプリケーションの資格情報を作成する場合:

- アプリケーションを運用環境に移行する前に、クライアント シークレットの代わりに証明書を使用することをお勧めします。 証明書の使用方法の詳細については、 [Microsoft ID プラットフォーム アプリケーション認証証明書の資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials)の手順を参照してください。
- テスト目的で、自己署名証明書を作成し、それに対して認証するようにアプリを構成できます。 ただし、 **運用環境では**、既知の証明機関によって署名された証明書を購入し、 [Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/general/overview) を使用して証明書のアクセスと有効期間を管理する必要があります。

### デーモン アプリに API アクセス許可を付与する

1. [ **アプリの登録** ] ページで、作成したアプリケーション ( *ciam-client-app* など) を選択します。
2. **[管理]** の下にある **[API のアクセス許可]** を選択します。
3. [ **構成されたアクセス許可**] で、[ **アクセス許可の追加]** を選択します。
4. 組織で **使用している API** タブを選択します。
5. API の一覧で、 *ciam-ToDoList-api などの API* を選択します。
6. [ **アプリケーションのアクセス許可]** オプションを選択します。 このオプションは、アプリ自体としてサインインする場合に選択しますが、ユーザーの代わりには選択しません。
7. アクセス許可の一覧から、 **TodoList.Read.All、ToDoList.ReadWrite.All** を選択します (必要に応じて検索ボックスを使用します)。
8. [ **アクセス許可の追加]** ボタンを選択します。
9. この時点で、アクセス許可が正しく割り当てられます。 ただし、デーモン アプリではユーザーが操作できないため、ユーザー自身がこれらのアクセス許可に同意することはできません。 この問題に対処するには、管理者がテナント内のすべてのユーザーに代わってこれらのアクセス許可に同意する必要があります。

    1. [&lt; を選択し&gt;、[**はい**] を選択します。
    2. [**最新の情報に更新**] を選択し、両方**のアクセス許可の [状態&lt;テナント名&gt;**が表示されることを確認します。

### アプリ ロールを構成する

API は、クライアント アプリがアクセス トークンをそれ自体として取得するために、アプリケーションに対して少なくとも 1 つのアプリ ロール ( [アプリケーションアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)とも呼ばれます) を発行する必要があります。 アプリケーションのアクセス許可は、クライアント アプリケーションが自身として正常に認証できるようにし、ユーザーをサインインさせる必要がない場合に API が発行する必要があるアクセス許可の種類です。 アプリケーションのアクセス許可を発行するには、次の手順に従います。

1. [ **アプリの登録** ] ページで、作成したアプリケーション ( *ciam-ToDoList-api* など) を選択して **[概要** ] ページを開きます。
2. [ **管理**] で、[ **アプリ ロール**] を選択します。
3. [ **アプリ ロールの作成**] を選択し、次の値を入力し、[ **適用** ] を選択して変更を保存します。

    | プロパティ | 価値 |
    | --- | --- |
    | [表示名] | *ToDoList.Read.All* |
    | 許可されるメンバー型 | **アプリケーション** |
    | 価値 | *ToDoList.Read.All* |
    | Description | *アプリが 'TodoListApi' を使用してすべてのユーザーの ToDo リストを読み取れるようにする* |
    | このアプリ ロールを有効にしますか? | チェックしたままにする |
4. [ **アプリ ロールの作成** ] をもう一度選択し、2 つ目のアプリ ロールに次の値を入力し、[ **適用** ] を選択して変更を保存します。

    | プロパティ | 価値 |
    | --- | --- |
    | [表示名] | *ToDoList.ReadWrite.All* |
    | 許可されるメンバー型 | **アプリケーション** |
    | 価値 | *ToDoList.ReadWrite.All* |
    | Description | *アプリで 'ToDoListApi' を使用して、すべてのユーザーの ToDo リストの読み取りと書き込みを許可する* |
    | このアプリ ロールを有効にしますか? | チェックしたままにする |

### オプションクレームの設定

**idtyp** の省略可能な要求を追加して、Web API がトークンがアプリ トークンか**アプリ** **+ ユーザー** トークンかを判断するのに役立ちます。 **scp** と**ロール**要求の組み合わせを同じ目的で使用できますが、**idtyp** 要求を使用すると、アプリ トークンとアプリ + ユーザー トークンを区別する最も簡単な方法です。 たとえば、トークンが *アプリ* 専用トークンの場合、この要求の値は app です。

### サンプル デーモン アプリケーションと Web API を複製またはダウンロードする

サンプル アプリケーションを取得するには、GitHub から複製するか、.zip ファイルとしてダウンロードします。

## [ノード](#tab/node-external)
- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial.git
    ```
- または、 [ファイル .zip サンプルをダウンロード](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/archive/refs/heads/main.zip)し、名前の長さが 260 文字未満のファイル パスに抽出します。

#### プロジェクトの依存関係をインストールする

1. コンソール ウィンドウを開き、Node.js サンプル アプリを含むディレクトリに移動します。

    ```console
    cd 2-Authorization\3-call-api-node-daemon\App
    ```
2. 次のコマンドを実行して、アプリの依存関係をインストールします。

    ```console
    npm install && npm update
    ```

## [.NET](#tab/asp-dot-net-core-external)
- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial.git
    ```
- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

---

### サンプル デーモン アプリと API を構成する

クライアント Web アプリ サンプルでアプリ登録の詳細を使用するには、次の手順に従います。

## [ノード](#tab/node-external)
1. コード エディターで、ファイル `App\authConfig.js` 開きます。
2. プレースホルダーを見つけます。

    - `Enter_the_Application_Id_Here` を選択し、先ほど登録したデーモン アプリのアプリケーション (クライアント) ID に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com`されている場合は、 `contoso`を使用します。 テナント名がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。
    - `Enter_the_Client_Secret_Here` を選択し、前にコピーしたデーモン アプリ シークレット値に置き換えます。
    - `Enter_the_Web_Api_Application_Id_Here` を選択し、先ほどコピーした Web API のアプリケーション (クライアント) ID に置き換えます。

Web API サンプルでアプリの登録を使用するには:

1. コード エディターで、ファイル `API\ToDoListAPI\appsettings.json` 開きます。
2. プレースホルダーを見つけます。

    - `Enter_the_Application_Id_Here` を選択し、コピーした Web API のアプリケーション (クライアント) ID に置き換えます。
    - `Enter_the_Tenant_Id_Here` を選択し、先ほどコピーしたディレクトリ (テナント) ID に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com`されている場合は、 `contoso`を使用します。 テナント名がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。

## [.NET](#tab/asp-dot-net-core-external)
1. コード エディター *で、ms-identity-ciam-dotnet-tutorial/2-Authorization/3-call-own-api-dotnet-core-daemon/ToDoListClient/appsettings.json* ファイルを開きます。
2. プレースホルダーを見つけます。

    - `Enter_the_Application_Id_Here` を選択し、先ほど登録したデーモン アプリケーションのアプリケーション (クライアント) ID に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com`されている場合は、 `contoso`を使用します。 テナント名がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。
    - `Enter_the_Client_Secret_Here` を選択し、前にコピーしたデーモン アプリケーション シークレット値に置き換えます。
    - `Enter_the_Web_Api_Application_Id_Here` を選択し、先ほどコピーした Web API のアプリケーション (クライアント) ID に置き換えます。

Web API サンプルでアプリの登録を使用するには:

1. コード エディター *で、ms-identity-ciam-dotnet-tutorial/2-Authorization/3-call-own-api-dotnet-core-daemon/ToDoListAPI/appsettings.json* ファイルを開きます。
2. プレースホルダーを見つけます。

    - `Enter_the_Application_Id_Here` を選択し、コピーした Web API のアプリケーション (クライアント) ID に置き換えます。
    - `Enter_the_Tenant_Id_Here` を選択し、先ほどコピーしたディレクトリ (テナント) ID に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com`されている場合は、 `contoso`を使用します。 テナント名がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。

---

### サンプル デーモン アプリと API の実行とテスト

サンプル アプリを構成しました。 実行とテストに進むことができます。

## [ノード](#tab/node-external)
1. コンソール ウィンドウを開き、次のコマンドを使用して Web API を実行します。

    ```console
    cd 2-Authorization\3-call-api-node-daemon\API\ToDoListAPI
    dotnet run
    ```
2. 次のコマンドを使用して、Web アプリ クライアントを実行します。

    ```console
    2-Authorization\3-call-api-node-daemon\App
    node . --op getToDos
    ```

デーモン アプリと Web API が正常に実行されると、コンソール ウィンドウに次の JSON 配列のようなものが表示されます

```json
{
    "id": 1,
    "owner": "3e8....-db63-43a2-a767-5d7db...",
    "description": "Pick up grocery"
},
{
    "id": 2,
    "owner": "c3cc....-c4ec-4531-a197-cb919ed.....",
    "description": "Finish invoice report"
},
{
    "id": 3,
    "owner": "a35e....-3b8a-4632-8c4f-ffb840d.....",
    "description": "Water plants"
}
```

#### 動作方法

Node.js アプリは [、OAuth 2.0 クライアント資格情報付与フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow) を使用して、ユーザーではなく、それ自体のアクセス トークンを取得します。 アプリが要求するアクセス トークンには、ロールとして表されるアクセス許可が含まれます。 クライアント資格情報フローでは、アプリケーション トークンのユーザー スコープの代わりに、この一連のアクセス許可が使用されます。 前に Web API で これらのアプリケーションのアクセス許可を公開 し、 デーモン アプリに付与しました。

API 側のサンプル .NET Web API では、API はアクセス トークンに必要なアクセス許可 (アプリケーションのアクセス許可) があることを確認する必要があります。 Web API は、必要なアクセス許可を持たないアクセス トークンを受け入れることはできません。

#### データへのアクセス

Web API エンドポイントは、ユーザーとアプリケーションの両方からの呼び出しを受け入れるように準備する必要があります。 したがって、それに応じて各要求に応答する方法が必要です。 たとえば、委任されたアクセス許可/スコープを介したユーザーからの呼び出しは、ユーザーのデータ to-do リストを受け取ります。 一方、アプリケーションのアクセス許可/ロールを介したアプリケーションからの呼び出しは、to-do リスト全体を受け取る場合があります。 ただし、この記事ではアプリケーション呼び出しのみを行っているので、委任されたアクセス許可/スコープを構成する必要はありませんでした。

## [.NET](#tab/asp-dot-net-core-external)
1. コンソール ウィンドウを開き、次のコマンドを使用して Web API を実行します。

    ```console
    cd 2-Authorization\3-call-own-api-dotnet-core-daemon\ToDoListAPI
    dotnet run
    ```
2. 次のコマンドを使用してデーモン クライアントを実行します。

    ```console
    cd 2-Authorization\3-call-own-api-dotnet-core-daemon\ToDoListClient
    dotnet run
    ```

    デーモン アプリケーションと Web API が正常に実行されると、コンソール ウィンドウに次の JSON 配列のようなものが表示されます。

    ```bash
    Posting a to-do...
    Retrieving to-do's from server...
    To-do data:
    ID: 1
    User ID: 00aa00aa-bb11-cc22-dd33-44ee44ee44ee
    Message: Bake bread
    Posting a second to-do...
    Retrieving to-do's from server...
    To-do data:
    ID: 1
    User ID: 00aa00aa-bb11-cc22-dd33-44ee44ee44ee
    Message: Bake bread
    ID: 2
    User ID: 00aa00aa-bb11-cc22-dd33-44ee44ee44ee
    Message: Butter bread
    Deleting a to-do...
    Retrieving to-do's from server...
    To-do data:
    ID: 2
    User ID: 00aa00aa-bb11-cc22-dd33-44ee44ee44ee
    Message: Butter bread
    Editing a to-do...
    Retrieving to-do's from server...
    To-do data:
    ID: 2
    User ID: 00aa00aa-bb11-cc22-dd33-44ee44ee44ee
    Message: Eat bread
    Deleting remaining to-do...
    Retrieving to-do's from server...
    There are no to-do's in server
    ```

### 動作方法

デーモン アプリケーションは [、OAuth 2.0 クライアント資格情報付与フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow) を使用して、ユーザーではなく、それ自体のアクセス トークンを取得します。 アプリが要求するアクセス トークンには、ロールとして表されるアクセス許可が含まれます。 クライアント資格情報フローでは、アプリケーション トークンのユーザー スコープの代わりに、この一連のアクセス許可が使用されます。 前に Web API で これらのアプリケーションのアクセス許可を公開 し、 デーモン アプリに付与しました。 この記事のデーモン アプリでは [、Microsoft Authentication Library for .NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/) を使用して、トークンを取得するプロセスを簡略化します。

API 側のサンプル .NET Web API では、API はアクセス トークンに必要なアクセス許可 (アプリケーションのアクセス許可) があることを確認する必要があります。 Web API は、必要なアクセス許可を持たないアクセス トークンを拒否します。

---

### 関連コンテンツ

## [ノード](#tab/node-external)
- [アクセス トークンを取得し、独自の Node.js デーモン アプリで Web API を呼び出](https://learn.microsoft.com/ja-jp/entra/external-id/customers/tutorial-daemon-node-call-api-prepare-tenant)します。
- [Node.js 機密アプリで認証にシークレットの代わりにクライアント証明書を使用します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-web-app-node-use-certificate)。

## [.NET](#tab/asp-dot-net-core-external)
- [この .NET デーモン アプリを最初からビルドするには、マルチパートチュートリアル シリーズを使用します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/tutorial-daemon-dotnet-call-api-prepare-tenant)

---

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-desktop-app-sign-in"} -->
## クイック スタート - サンプル デスクトップ アプリでユーザーをサインインする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-desktop-app-sign-in
- Summary: Microsoft ID プラットフォームを使用して従業員または顧客にサインインするようにサンプル デスクトップ アプリを構成するためのクイック スタート。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このクイック スタートでは、サンプル アプリケーションを使用して、デスクトップ アプリケーションに認証を追加する方法について説明します。 サンプル アプリケーションを使用すると、ユーザーはサインインしてサインアウトし、Microsoft Authentication Library (MSAL) を使用して認証を処理できます。

開始する前に、このページの上部にある **[テナントの種類** の選択] セレクターを使用して、テナントの種類を選択します。 Microsoft Entra ID には、 [従業員](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#workforce-tenants) と [外部](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#external-tenants)の 2 つのテナント構成が用意されています。 従業員テナントの構成は、従業員、内部アプリ、およびその他の組織リソースを対象としています。 外部テナントは、顧客向けのアプリ用です。

::: zone pivot="workforce"

### 前提条件

- アクティブなサブスクリプションを持つ Azure アカウント。 アカウントをまだお持ちでない場合は、[無料](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)アカウントを作成します。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 以下のいずれの Microsoft Entra ロールにも、必要なアクセス許可が含まれています。
    - アプリケーション管理者
    - アプリケーション開発者
- 従業員テナント。 既定のディレクトリを使用するか、 [新しいテナントを設定](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)できます。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID

## [Node.js Electron](#tab/node-js-workforce)
- **モバイル アプリケーションとデスクトップ アプリケーション**のプラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost`
- [Node.js](https://nodejs.org/en/download/package-manager)
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター

## [Windows Presentation Foundation (WPF)](#tab/wpf-workforce)
- **モバイル アプリケーションとデスクトップ アプリケーション**のプラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `https://login.microsoftonline.com/common/oauth2/nativeclient`
    - **カスタム リダイレクト URI**: {client\_id} がアプリケーションのアプリケーション (クライアント) ID である `ms-appx-web://microsoft.aad.brokerplugin/{client_id}` 。
- [ユニバーサル Windows プラットフォーム開発](https://visualstudio.microsoft.com/vs/)ワークロードがインストールされている [Visual Studio](https://learn.microsoft.com/ja-jp/windows/apps/windows-app-sdk/set-up-your-development-environment)

---

### サンプル プロジェクトのダウンロード

## [Node.js Electron](#tab/node-js-workforce)
注

このチュートリアルで提供される Electron サンプルは、MSAL ノードで動作するように特別に設計されています。 MSAL-browser は、Electron アプリケーションではサポートされていません。 プロジェクトを正しく設定するには、次の手順を実行してください。

- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-javascript-nodejs-desktop.git
    ```
- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-desktop/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

## [Windows Presentation Foundation (WPF)](#tab/wpf-workforce)
- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/active-directory-dotnet-desktop-msgraph-v2.git
    ```
- [.zip ファイルをダウンロードする](https://github.com/Azure-Samples/active-directory-dotnet-desktop-msgraph-v2/archive/refs/heads/msal3x.zip)

---

### プロジェクトを構成する

## [Node.js Electron](#tab/node-js-workforce)
コード エディター *で、ms-identity-javascript-nodejs-desktop-main/App/authConfig.js* ファイルを開きます。 値を次のように置き換えます。

| 変数 | 説明 | 例 |
| --- | --- | --- |
| `Enter_the_Cloud_Instance_Id_Here` | アプリケーションが登録されている Azure クラウド インスタンス | `https://login.microsoftonline.com/` (末尾のスラッシュを含む) |
| `Enter_the_Tenant_Info_Here` | テナント ID またはプライマリ ドメイン | `contoso.microsoft.com` または `aaaabbbb-0000-cccc-1111-dddd2222eeee` |
| `Enter_the_Application_Id_Here` | 登録したアプリケーションのクライアント ID | `00001111-aaaa-2222-bbbb-3333cccc4444` |
| `Enter_the_Graph_Endpoint_Here` | アプリが呼び出す Microsoft Graph API クラウド インスタンス | `https://graph.microsoft.com/` (末尾のスラッシュを含む) |

ファイルは次のようになります。

```javascript
const AAD_ENDPOINT_HOST = "https://login.microsoftonline.com/"; // include the trailing slash

const msalConfig = {
    auth: {
        clientId: "00001111-aaaa-2222-bbbb-3333cccc4444",
        authority: `${AAD_ENDPOINT_HOST}/aaaabbbb-0000-cccc-1111-dddd2222eeee`,
    },
    system: {
        loggerOptions: {
            loggerCallback(loglevel, message, containsPii) {
                 console.log(message);
             },
             piiLoggingEnabled: false,
             logLevel: LogLevel.Verbose,
        }
    }
}

const GRAPH_ENDPOINT_HOST = "https://graph.microsoft.com/"; // include the trailing slash

const protectedResources = {
     graphMe: {
         endpoint: `${GRAPH_ENDPOINT_HOST}v1.0/me`,
         scopes: ["User.Read"],
     }
};

module.exports = {
     msalConfig: msalConfig,
     protectedResources: protectedResources,
 };

```

## [Windows Presentation Foundation (WPF)](#tab/wpf-workforce)
1. ディスクのルートに近いローカル フォルダー (例: **C:\Azure-Samples**) に zip ファイルを展開します。
2. Visual Studio でプロジェクトを開きます。
3. **active-directory-wpf-msgraph-v2/App.xaml.cs** を編集し、`ClientId`および`Tenant`フィールドの値を次のコードに置き換えます。

    ```csharp
    private static string ClientId = "Enter_the_Application_Id_here";
    private static string Tenant = "Enter_the_Tenant_Info_Here";
    ```

どこ：

- `Enter_the_Application_Id_here` - 登録したアプリケーションの**アプリケーション (クライアント) ID**。

    **アプリケーション (クライアント) ID** の値を見つけるには、Microsoft Entra 管理センターのアプリの **[概要**] ページに移動します。
- `Enter_the_Tenant_Info_Here` - 次のいずれかのオプションに設定します。

    - アプリケーション **でこの組織ディレクトリのアカウント**がサポートされている場合は、この値 **をテナント ID** または **テナント名** (たとえば、contoso.microsoft.com) に置き換えます。
    - アプリケーションが**任意の組織ディレクトリ内のアカウントを**サポートする場合には、この値を`organizations`と置き換えてください。
    - アプリケーションで **組織のディレクトリ内のアカウントと個人用の Microsoft アカウント**がサポートされている場合は、この値を `common`に置き換えます。

        **ディレクトリ (テナント) ID** と**サポートされているアカウントの種類**の値を見つけるには、Microsoft Entra 管理センターのアプリの **[概要**] ページに移動します。

---

### アプリケーションを実行する

## [Node.js Electron](#tab/node-js-workforce)
1. このサンプルの依存関係を 1 回インストールする必要があります。

    ```console
    cd ms-identity-javascript-nodejs-desktop-main
    npm install
    ```
2. 次に、コマンド プロンプトまたはコンソールを使用して、アプリケーションを実行します。

    ```console
    npm start
    ```
3. **サインイン**を選択して、サインイン プロセスを開始します。

    初めてサインインするときには、アプリケーションがサインインしてプロファイルにアクセスすることを許可することに同意するように求められます。 正常にサインインすると、アプリケーションにリダイレクトされます。

## [Windows Presentation Foundation (WPF)](#tab/wpf-workforce)
Visual Studio でサンプル アプリケーションをビルドして実行するには、次の手順に従います。

1. [**デバッグ] メニュー**を選択&gt;**デバッグを開始**するか、F5 キーを押します。 アプリケーションの **MainWindow** が表示されます。
2. [ **Microsoft Graph API の呼び出し** ] ボタンを選択します。
3. Microsoft Entra アカウント (職場または学校アカウント) または Microsoft アカウント (live.com、outlook.com) の資格情報を使用してサインインします。
4. アプリケーションを初めて実行する場合は、アプリケーションがユーザー プロファイルにアクセスしてサインインすることを許可する同意を求められます。 要求されたアクセス許可に同意すると、正常にログインしたことがアプリケーションに表示されます。

Microsoft Graph API の呼び出しから取得した基本的なトークン情報とユーザー データが表示されます。

---

::: zone-end

::: zone pivot="external"

### 前提条件

- アクティブなサブスクリプションを持つ Azure アカウント。 アカウントをまだお持ちでない場合は、[無料](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)アカウントを作成します。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 以下のいずれの Microsoft Entra ロールにも、必要なアクセス許可が含まれています。
    - アプリケーション管理者
    - アプリケーション開発者
    - クラウド アプリケーション管理者
- 外部テナント。 作成するには、次の方法から選択します。
    - (推奨) [Microsoft Entra External ID 拡張機能](https://aka.ms/ciamvscode/samples/marketplace) を使用して、Visual Studio Code で外部テナントを直接設定する
    - Microsoft Entra 管理センターで[新しい外部テナントを作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal)する
- ユーザーの流れ。 詳細については、 [外部テナント内のアプリのセルフサービス サインアップ ユーザー フローを作成する方法](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)に関するページを参照してください。 このユーザー フローは、複数のアプリケーションに使用できます。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- [アプリケーションをユーザー フローに追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)

## [Node.js Electron](#tab/node-js-external)
- **モバイル アプリケーションとデスクトップ アプリケーション**のプラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost`
- [Node.js](https://nodejs.org)
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター\*

## [.NET (MAUI)](#tab/wpfdotnet-maui-external)
- **モバイル アプリケーションとデスクトップ アプリケーション**のプラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: {client\_id} がアプリケーションのアプリケーション (クライアント) ID である `msal{client_id}://auth` 。
- [.NET 7.0 SDK](https://dotnet.microsoft.com/download/dotnet/7.0) 以降
- MAUI ワークロードがインストールされている [Visual Studio 2022](https://aka.ms/vsdownloads):
    - [Windows 向けのステップ](https://learn.microsoft.com/ja-jp/dotnet/maui/get-started/installation?tabs=vswin)
    - [macOS 向けの手順](https://learn.microsoft.com/ja-jp/dotnet/maui/get-started/installation?tabs=vsmac)
- [アプリケーションをユーザー フローに追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)

## [.NET (MAUI) WPF](#tab/wpfdotnet-wpf-external)
- **モバイル アプリケーションとデスクトップ アプリケーション**のプラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **カスタム リダイレクト URI**: `https://login.microsoftonline.com/common/oauth2/nativeclient`。 これは手動で入力する必要があります。
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター
- [.NET 7.0](https://dotnet.microsoft.com/download/dotnet/7.0) 以降
- [アプリケーションをユーザー フローに追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)

---

### サンプル プロジェクトのダウンロード

## [Node.js Electron](#tab/node-js-external)
注

このチュートリアルで提供される Electron サンプルは、MSAL ノードで動作するように特別に設計されています。 MSAL-browser は、Electron アプリケーションではサポートされていません。 プロジェクトを正しく設定するには、次の手順を実行してください。

デスクトップ アプリのサンプル コードを取得するには、[.zip ファイルをダウンロードする](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/archive/refs/heads/main.zip)か、次のコマンドを実行して、GitHub からサンプル Web アプリケーションを複製します。

```powershell
git clone https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial.git
```

`.zip` ファイルをダウンロードする場合は、パスの全長が 260 文字以下のフォルダーにサンプル アプリ ファイルを抽出します。

#### プロジェクトの依存関係をインストールする

1. コンソール ウィンドウを開き、Electron サンプル アプリが含まれるディレクトリに移動します。

    ```powershell
    cd 1-Authentication\3-sign-in-electron\App
    ```
2. 次のコマンドを実行してアプリの依存関係をインストールします。

    ```powershell
    npm install && npm update
    ```

## [.NET (MAUI)](#tab/wpfdotnet-maui-external)
.NET MAUI デスクトップ アプリケーションのサンプル コードを取得するには、次のコマンドを実行して、[.zip ファイルをダウンロード](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/archive/refs/heads/main.zip)するか、GitHub からサンプルの .NET MAUI デスクトップ アプリケーションを複製します。

```bash
git clone https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial.git
```

## [.NET (MAUI) WPF](#tab/wpfdotnet-wpf-external)
サンプル アプリケーションを取得するには、GitHub から複製するか、.zip ファイルとしてダウンロードします。

- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial.git
    ```
- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

---

### サンプル Web アプリを構成する

## [Node.js Electron](#tab/node-js-external)
1. コード エディターで、`App\authConfig.js` ファイルを開きます。
2. プレースホルダーを見つけてください。

    1. `Enter_the_Application_Id_Here` を、前に登録したアプリのアプリケーション (クライアント) ID に置き換えます。
    2. `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。

## [.NET (MAUI)](#tab/wpfdotnet-maui-external)
1. Visual Studio で *ms-identity-ciam-dotnet-tutorial-main/1-Authentication/2-sign-in-maui/appsettings.json* ファイルを開きます。
2. プレースホルダーを見つける。
    1. `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。
    2. `Enter_the_Application_Id_Here` を、前に登録したアプリのアプリケーション (クライアント) ID に置き換えます。

## [.NET (MAUI) WPF](#tab/wpfdotnet-wpf-external)
1. IDE (Visual Studio や Visual Studio Code など) でプロジェクトを開き、コードを構成します。
2. コード エディターで、*ms-identity-ciam-dotnet-tutorial*&gt;&gt; フォルダーの **appsettings.json** ファイルを開きます。
3. `Enter_the_Application_Id_Here` を、前に登録したアプリのアプリケーション (クライアント) ID に置き換えます。
4. `Enter_the_Tenant_Subdomain_Here` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* である場合は、`Enter_the_Tenant_Subdomain_Here` を *contoso* に置き換えます。 プライマリ ドメインがない場合は、[テナントの詳細を読み取る](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)方法を確認してください。

---

### サンプル Web アプリを実行してテストする

## [Node.js Electron](#tab/node-js-external)
これで、サンプルの Electron デスクトップ アプリをテストできます。 アプリを実行すると、デスクトップ アプリ ウィンドウが自動的に表示されます。

1. ご利用のターミナルで、次のコマンドを実行します。

    ```powershell
    npm start
    ```

    [Image: Electron デスクトップ アプリへのサインインのスクリーンショット。]
2. 表示されたデスクトップ ウィンドウで、**[サインイン]** または **[サインアップ]** ボタンを選択します。 ブラウザー ウィンドウが開き、サインインが求められます。
3. ブラウザーのサインイン ページで、**[メール アドレス]** を入力して **[次へ]** を選択し、**[パスワード]** を入力してから **[サインイン]** を選択します。 アカウントをお持ちでない場合は、**[アカウントをお持ちではない場合、作成できます]** リンクを選択します。これで、サインアップ フローが開始されます。
4. サインアップ オプションを選択した場合は、メール、ワンタイム パスコード、新しいパスワード、その他のアカウントの詳細を入力すると、サインアップ フロー全体が完了します。 以下のスクリーンショットのようなページが表示されます。 サインイン オプションを選択すると、同様のページが表示されます。 このページには、トークン ID 要求が表示されます。

    [Image: Electron デスクトップ アプリでのトークン要求の表示のスクリーンショット。]

## [.NET (MAUI)](#tab/wpfdotnet-maui-external)
.NET MAUI アプリは、複数のオペレーティング システムとデバイス上で実行できるように設計されています。 どのターゲットでアプリをテストしてデバッグしたいかを選択する必要があります。

Visual Studio ツール バーの **[デバッグ ターゲット]** を、デバッグしてテストしたいデバイスに設定します。 次の手順は、**[デバッグ ターゲット]** を *Windows* に設定する方法を示しています。

1. **[デバッグ ターゲット]** ドロップダウンを選択します。
2. **フレームワーク**を選択します
3. **[net7.0-windows...]** を選択します

*F5* キーを押すか、Visual Studio の上部にある "再生ボタン" を選択してアプリを実行します。

1. これでサンプルの .NET MAUI デスクトップ アプリケーションをテストできるようになりました。 アプリケーションを実行すると、デスクトップ アプリケーション ウィンドウが自動的に表示されます。

    [Image: デスクトップ アプリケーションの [サインイン] ボタンのスクリーンショット]
2. 表示されたデスクトップ ウィンドウで、**[サインイン]** ボタンを選択します。 ブラウザー ウィンドウが開き、サインインが求められます。

    [Image: デスクトップ アプリケーションで資格情報を入力するためのユーザー プロンプトのスクリーンショット。]

    サインイン プロセス中に、さまざまなアクセス許可を付与するように求められます (アプリケーションがデータにアクセスできるようにします)。 サインインと同意が成功すると、アプリケーション画面にメイン ページが表示されます。

    [Image: サインインした後に表示されるデスクトップ アプリケーションのメイン ページのスクリーンショット。]

## [.NET (MAUI) WPF](#tab/wpfdotnet-wpf-external)
1. コンソール ウィンドウを開き、次の WPF デスクトップ サンプル アプリが含まれるディレクトリに変更します。

    ```console
    cd 1-Authentication\5-sign-in-dotnet-wpf
    ```
2. ターミナルで、次のコマンドを実行してアプリを実行します。

    ```console
    dotnet run
    ```
3. サンプルを起動すると、**サインイン** ボタンを含むウィンドウが表示されます。 **[サインイン]** ボタンを選択します。

    [Image: WPF デスクトップ アプリケーションのサインイン画面のスクリーンショット。]
4. サインイン ページで、アカウントのメール アドレスを入力します。 アカウントをお持ちでない場合は、**[アカウントをお持ちではない場合、作成できます]** を選択します。これで、サインアップ フローが開始されます。 このフローに従って、新しいアカウントを作成してサインインします。
5. サインインすると、正常なサインインと、取得したトークンに保存されているユーザー アカウントに関する基本情報を表示する画面が表示されます。 サインイン画面の *[トークン情報* ] セクションに基本情報が表示されます

---

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-desktop-app-uwp-sign-in"} -->
## クイック スタート: ユニバーサル Windows プラットフォーム アプリでユーザーのサインインと Microsoft Graph の呼び出しを行う - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-desktop-app-uwp-sign-in
- Summary: このクイックスタートでは、ユニバーサル Windows プラットフォーム (UWP) アプリケーションでアクセス トークンを取得し、Microsoft ID プラットフォームで保護されている API を呼び出す方法について説明します。

このクイックスタートでは、ユニバーサル Windows プラットフォーム (UWP) アプリケーションでユーザーをサインインし、アクセス トークンを取得して Microsoft Graph API を呼び出す方法を示すコード サンプルをダウンロードして実行します。

図については、「このサンプルのしくみ」を参照してください。

### 前提条件

- アクティブなサブスクリプションが含まれる Azure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- [Visual Studio](https://visualstudio.microsoft.com/vs/)

注

MSAL.NET バージョン 4.61.0 以降では、ユニバーサル Windows プラットフォーム (UWP)、Xamarin Android、Xamarin iOS はサポートされていません。 UWP アプリケーションを WINUI などの最新のフレームワークに移行することをお勧めします。 この非推奨化については、「[Announcing the Upcoming Deprecation of MSAL.NET for Xamarin and UWP](https://devblogs.microsoft.com/identity/uwp-xamarin-msal-net-deprecation/)」で詳しく説明しています。

### クイック スタート アプリを登録してダウンロードする

クイック スタート アプリケーションを開始する方法としては、次の 2 つの選択肢があります。

- [簡易] 選択肢 1: アプリを登録して自動構成を行った後、コード サンプルをダウンロードする
- [手動] 選択肢 2: アプリケーションを登録し、コード サンプルを手動で構成する

#### オプション 1: アプリを登録して自動構成を行った後、コード サンプルをダウンロードする

1. [Microsoft Entra 管理センターの \[アプリの登録\]](https://entra.microsoft.com/#blade/Microsoft_AAD_RegisteredApps/applicationsListBlade/quickStartType/UwpQuickstartPage/sourceType/docs) クイックスタート エクスペリエンスに移動します。
2. アプリケーションの名前を入力し、 **[登録]** を選択します。
3. 指示に従って新しいアプリケーションをダウンロードし、自動構成します。

#### オプション 2:アプリケーションを登録し、アプリケーションとコード サンプルを手動で構成する

##### 手順 1:アプリケーションの登録

アプリケーションを登録し、その登録情報をソリューションに追加するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使い、**[ディレクトリとサブスクリプション]** メニューからアプリケーションを登録するテナントに切り替えます。
3. **Entra ID**&gt;**App registrations** に移動し、[**新規登録**] を選択します。
4. アプリケーションの**名前**を入力します (例: `UWP-App-calling-MsGraph`)。 この名前は、アプリのユーザーに表示される場合があります。また、後で変更することができます。
5. **[サポートされているアカウントの種類]** セクションで、 **[Accounts in any organizational directory and personal Microsoft accounts (for example, Skype, Xbox, Outlook.com)](任意の組織のディレクトリ内のアカウントと個人用の Microsoft アカウント (例: Skype、Xbox、Outlook.com))** を選択します。
6. **[登録]** を選択してアプリケーションを作成し、後の手順で使用する**アプリケーション (クライアント) ID** を記録します。
7. **[管理]** で、 **[認証]** を選択します。
8. **[プラットフォームを追加]**&gt;**[モバイル アプリケーションとデスクトップ アプリケーション]** を選択します。
9. **[リダイレクト URI]** で `https://login.microsoftonline.com/common/oauth2/nativeclient` を選択します。
10. **[構成]** をクリックします。

##### 手順 2:プロジェクトのダウンロード

[UWP サンプル アプリケーションのダウンロード](https://github.com/Azure-Samples/active-directory-dotnet-native-uwp-v2/archive/msal3x.zip)

ヒント

Windows におけるパスの長さの制限に起因したエラーを防ぐため、ドライブのルートに近いディレクトリをアーカイブの展開先またはリポジトリのクローン先とすることをお勧めします。

##### 手順 3: プロジェクトを構成する

1. .zip アーカイブを、ドライブのルートに近いローカル フォルダーに抽出します。 たとえば、**C:\Azure-Samples** にします。
2. Visual Studio でプロジェクトを開きます。 **[ユニバーサル Windows プラットフォーム開発]** ワークロードをインストールします。また、SDK コンポーネントのインストールを求められた場合は、個々のコンポーネントをインストールします。
3. *MainPage.Xaml.cs* で、`ClientId` 変数の値を、先ほど登録したアプリケーションの**アプリケーション (クライアント) ID** に変更します。

    ```csharp
    private const string ClientId = "Enter_the_Application_Id_here";
    ```

    **アプリケーション (クライアント) ID** は、Microsoft Entra 管理センター (**Entra ID**&gt;&gt;) のアプリの *[概要*] ウィンドウにあります。
4. パッケージに使用する新しい自己署名テスト証明書を作成して選択します。

    1. **ソリューション エクスプローラー**で、*Package.appxmanifest* ファイルをダブルクリックします。
    2. **[パッケージ]**&gt;**[証明書の選択]**&gt;**[作成]** を選択します。
    3. パスワードを入力し、 **[OK]** を選択します。 *Native\_UWP\_V2\_TemporaryKey.pfx* という名前の証明書が作成されます。
    4. **[OK]** を選択して **[証明書の選択]** ダイアログを閉じ、ソリューション エクスプローラーに *Native\_UWP\_V2\_TemporaryKey.pfx* が表示されることを確認します。
    5. **[ソリューション エクスプローラー]** で、 **[Native\_UWP\_V2]** プロジェクトを右クリックし、 **[プロパティ]** を選択します。
    6. **[署名]** を選択し、 **[厳密な名前のキー ファイルを選択してください]** ボックスの一覧から、作成した .pfx を選択します。

##### 手順 4:アプリケーションの実行

ローカル コンピューターでサンプル アプリケーションを実行するには、次の手順に従います。

1. Visual Studio ツールバーで、適切なプラットフォーム (おそらく ARM ではなく、**x64** または **x86**) を選択します。 ターゲット デバイスが *[デバイス]* から *[ローカル コンピューター]* に変わります。
2. **[デバッグ]**&gt;**[デバッグなしで開始]** を選択します。

    **開発者モード**を有効にするよう求められた場合は、まず開発者モードを有効にしたうえで、 **[デバッグなしで開始]** を再度選択し、アプリを起動してください。

アプリのウィンドウが表示されたら、 **[Call Microsoft Graph API](Microsoft Graph API を呼び出す)** ボタンを選択し、資格情報を入力して、アプリケーションから要求されたアクセス許可に同意してください。 成功した場合、Microsoft Graph API を呼び出すことによって取得したデータとトークン情報が表示されます。

### このサンプルのしくみ

[Image: このクイックスタートで生成されたサンプル アプリの動作を示す図。]

#### MSAL.NET

MSAL ([Microsoft.Identity.Client](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client)) は、ユーザーをサインインし、セキュリティ トークンを要求するために使用されるライブラリです。 セキュリティ トークンは、Microsoft ID プラットフォームによって保護されている API にアクセスするために使用されます。 MSAL は、Visual Studio の "*パッケージ マネージャー コンソール*" で次のコマンドを実行してインストールできます。

```powershell
Install-Package Microsoft.Identity.Client
```

#### MSAL の初期化

MSAL への参照を追加するには、次のコードを追加します。

```csharp
using Microsoft.Identity.Client;
```

その後、MSAL は次のコードを使用して初期化されます。

```csharp
public static IPublicClientApplication PublicClientApp;
PublicClientApp = PublicClientApplicationBuilder.Create(ClientId)
                                                .WithRedirectUri("https://login.microsoftonline.com/common/oauth2/nativeclient")
                                                    .Build();
```

`ClientId` の値は、Microsoft Entra 管理センターに登録されているアプリの **アプリケーション (クライアント) ID**です。 この値は、Microsoft Entra 管理センターのアプリの **[概要]** ページで確認できます。

#### トークンの要求

MSAL には、UWP アプリでトークンを取得するための 2 つのメソッド [`AcquireTokenInteractive`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokeninteractiveparameterbuilder) および [`AcquireTokenSilent`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokensilentparameterbuilder) があります。

##### ユーザー トークンを対話形式で取得する

ユーザーは Microsoft ID プラットフォームの操作を強制される場合があります。その場合、各自の資格情報の検証または同意を行うポップアップ ウィンドウが表示されます。 次に例をいくつか示します。

- ユーザーが初めてアプリケーションにサインインした場合
- パスワードの有効期限が切れているため、ユーザーが資格情報を再入力する必要がある場合
- ご使用のアプリケーションが、ユーザーによる同意が必要なリソースへのアクセスを要求している場合
- 2 要素認証が必須である場合

```csharp
authResult = await PublicClientApp.AcquireTokenInteractive(scopes)
                      .ExecuteAsync();
```

`scopes` パラメーターには、要求するスコープが格納されます (Microsoft Graph の `{ "user.read" }`、カスタム Web API の `{ "api://<Application ID>/access_as_user" }` など)。

##### ユーザートークンを静かに取得する

最初の `AcquireTokenSilent` メソッドを呼び出した後、`AcquireTokenInteractive` メソッドを使用して、保護されたリソースにアクセスするためのトークンを取得します。 リソースへのアクセスを必要とするたびに自分の資格情報を確認するようユーザーに要求したくありません。 ほとんどの場合は、ユーザーの操作なしにトークンの取得や更新を求めます。

```csharp
var accounts = await PublicClientApp.GetAccountsAsync();
var firstAccount = accounts.FirstOrDefault();
authResult = await PublicClientApp.AcquireTokenSilent(scopes, firstAccount)
                                      .ExecuteAsync();
```

- `scopes` には、要求するスコープが格納されます (Microsoft Graph の `{ "user.read" }`、カスタム Web API の `{ "api://<Application ID>/access_as_user" }` など)。
- `firstAccount` は、キャッシュ内の最初のユーザー アカウントを指定します (MSAL は、1 つのアプリで複数のユーザーをサポート)。

### ヘルプとサポート

サポートが必要な場合、問題をレポートする場合、またはサポート オプションについて知りたい場合は、[開発者向けのヘルプとサポート](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-support-help-options)に関するページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-mobile-app-call-api"} -->
## クイック スタート - サンプル アプリでユーザーをサインインさせ、Web API を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-mobile-app-call-api
- Summary: ユーザーをサインインさせ、Microsoft ID プラットフォームを使用して Web API を呼び出すようにサンプル モバイル アプリを構成するためのクイック スタート。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

開始する前に、このページの上部にある **[テナントの種類** の選択] セレクターを使用して、テナントの種類を選択します。 Microsoft Entra ID には、 [従業員](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#workforce-tenants) と [外部](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#external-tenants)の 2 つのテナント構成が用意されています。 従業員テナントの構成は、従業員、内部アプリ、およびその他の組織リソースを対象としています。 外部テナントは、顧客向けのアプリ用です。

このガイドでは、ユーザーをサインインさせ、ASP.NET Core Web API を呼び出すようにサンプル モバイル アプリケーションを構成する方法について説明します。

## [Android](#tab/android-external)
この記事では、次のタスクを実行します。

- Web アプリケーションにプラットフォーム リダイレクト URL を追加します。
- パブリック クライアント フローを有効にします。
- 顧客テナントの詳細に独自の Microsoft Entra 外部 ID を使用するように Android 構成コードサンプル ファイルを更新します。
- サンプルの Android モバイル アプリケーションを実行してテストします。
- 保護された Web API を呼び出します。

## [iOS/macOS](#tab/ios-macos-external)
この記事では、次のタスクを実行します。

- Web アプリケーションにプラットフォーム リダイレクト URL を追加します。
- アプリケーションへのパブリック クライアント フローを有効にします。
- 顧客テナントの詳細に独自の Microsoft Entra 外部 ID を使用するように、iOS 構成コードサンプル ファイルを更新します。
- サンプルの iOS モバイル アプリケーションを実行してテストします。

---

### [前提条件]

## [Android](#tab/android-external)
- [Android Studio](https://developer.android.com/studio)。
- 外部テナント。 まだお持ちでない場合は、 [無料試用版にサインアップ](https://aka.ms/ciam-free-trial?wt.mc_id=ciamcustomertenantfreetrial_linkclick_content_cnl)してください。
- Microsoft [Entra 管理センター](https://entra.microsoft.com)に新しいクライアント Web アプリを登録します。 *これは、組織のディレクトリと個人用の Microsoft アカウントのアカウント*用に構成されています。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要** ] ページから次の値を記録します。

    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- 少なくとも 1 つのスコープ (委任されたアクセス許可) と、 *ToDoList.Read* などの 1 つのアプリ ロール (アプリケーションアクセス許可) を公開する Web API 登録。 まだ行っていない場合は、[ASP.NET Core Web API のクイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-api-dotnet-protect-app?tabs=aspnet-core)に従って、機能的に保護された ASP.NET Core Web API を作成してください。 次の手順を完了していることを確認します。

    - API スコープを構成する
    - アプリ ロールを構成する
    - オプションクレームの設定
    - サンプル Web API を複製またはダウンロードする
    - サンプル Web API の構成と実行

## [iOS/macOS](#tab/ios-macos-external)
- [Xcode](https://developer.apple.com/xcode/resources/)。
- 外部テナント。 まだお持ちでない場合は、 [無料試用版にサインアップ](https://aka.ms/ciam-free-trial?wt.mc_id=ciamcustomertenantfreetrial_linkclick_content_cnl)してください。
- Microsoft [Entra 管理センター](https://entra.microsoft.com)に新しいクライアント Web アプリを登録します。 *これは、組織のディレクトリと個人用の Microsoft アカウントのアカウント*用に構成されています。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要** ] ページから次の値を記録します。

    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID\*
- 少なくとも 1 つのスコープ (委任されたアクセス許可) と、 *ToDoList.Read* などの 1 つのアプリ ロール (アプリケーションアクセス許可) を公開する API 登録。 まだ行っていない場合は、[ASP.NET Core Web API のクイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-api-dotnet-protect-app?tabs=aspnet-core)に従って、機能的に保護された ASP.NET Core Web API を作成してください。 次の手順を完了していることを確認します。

    - API スコープを構成します。
    - アプリ ロールを構成します。
    - 省略可能な要求を構成します。
    - サンプル Web API を複製またはダウンロードします。
    - サンプル Web API を構成して実行します。

---

### プラットフォーム リダイレクト URL を追加する

## [Android](#tab/android-external)
アプリの登録にアプリの種類を指定するには、次の手順に従います。

1. [**管理**] で、[**認証**] を選択します。
2. [ **プラットフォームの構成** ] ページで、[ **プラットフォームの追加**] を選択し、[ **Android** ] オプションを選択します。
3. プロジェクトのパッケージ名を入力します。 [サンプル コード](https://github.com/Azure-Samples/ms-identity-ciam-browser-delegated-android-sample)をダウンロードした場合、この値は`com.azuresamples.msaldelegatedandroidkotlinsampleapp`。
4. [**Android アプリの構成**] ウィンドウの [**署名ハッシュ**] セクションで、[**開発署名ハッシュの生成] を選択します。これは開発環境ごとに変更されます。**ターミナルでオペレーティング システムの KeyTool コマンドをコピーして実行します。
5. KeyTool によって生成された **署名ハッシュ** を入力します。
6. **設定**を選択します。
7. **Android** **の構成ウィンドウから MSAL 構成**をコピーし、後でアプリを構成するために保存します。
8. **完了**を選択します。

## [iOS/macOS](#tab/ios-macos-external)
アプリの登録にアプリの種類を指定するには、次の手順に従います。

1. [**管理**] で、[**認証**] を選択します。
2. [ **プラットフォームの構成** ] ページで、[ **プラットフォームの追加**] を選択し、[ **iOS/ macOS** ] オプションを選択します。
3. プロジェクトのバンドル ID を入力します。 [サンプル コード](https://github.com/Azure-Samples/ms-identity-ciam-browser-delegated-ios-sample.git)をダウンロードした場合、この値は`com.microsoft.identitysample.ciam.MSALiOS`。
4. 後でアプリを**構成**するときに入力できるように、**iOS/macOS 構成**ウィンドウに表示される [構成] を選択して **MSAL** 構成を保存します。
5. **完了**を選択します。

---

### パブリック クライアント フローを有効にする

アプリをパブリック クライアントとして識別するには、次の手順に従います。

1. [**管理**] で、[**認証**] を選択します。
2. [ **詳細設定]** の [ **パブリック クライアント フローを許可**する] で、[ **はい**] を選択します。
3. **[保存]** を選択して変更を保存します。

### サンプル アプリに Web API のアクセス許可を付与する

クライアント アプリと Web API の両方を登録し、スコープを作成して API を公開したら、次の手順に従って API に対するクライアントのアクセス許可を構成できます。

1. [ **アプリの登録** ] ページで、作成したアプリケーション ( *ciam-client-app* など) を選択して **[概要]** ページを開きます。
2. **[管理]** の下にある **[API のアクセス許可]** を選択します。
3. [ **構成されたアクセス許可**] で、[ **アクセス許可の追加]** を選択します。
4. 組織で **使用している API** タブを選択します。
5. API の一覧で、 *ciam-ToDoList-api などの API* を選択します。
6. [ **委任されたアクセス許可** ] オプションを選択します。
7. アクセス許可の一覧から **ToDoList.Read、ToDoList.ReadWrite** を選択します (必要に応じて検索ボックスを使用します)。
8. [ **アクセス許可の追加]** ボタンを選択します。
9. この時点で、アクセス許可が正しく割り当てられました。 ただし、テナントは顧客のテナントであるため、コンシューマー ユーザー自身はこれらのアクセス許可に同意できません。 これに対処するには、管理者がテナント内のすべてのユーザーに代わってこれらのアクセス許可に同意する必要があります。

    1. テナント名の管理者同意を付与する を選択し、その後、[はい] を選択します。
    2. **[最新の情報に更新]** を選択し、両方のアクセス許可の **[状態]** に、**Granted for &lt;your tenant name&gt;** (「あなたのテナント名」に付与されました) と表示されていることを確認し
10. **[構成済みのアクセス許可**] ボックスの一覧で、**ToDoList.Read** および **ToDoList.ReadWrite** のアクセス許可を一度に 1 つずつ選択し、後で使用できるようにアクセス許可の完全な URI をコピーします。 完全なアクセス許可 URI は、 `api://{clientId}/{ToDoList.Read}` または `api://{clientId}/{ToDoList.ReadWrite}`のようになります。

### サンプル モバイル アプリケーションを複製する

## [Android](#tab/android-external)
サンプル アプリケーションを取得するには、GitHub から複製するか、.zip ファイルとしてダウンロードします。

- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-browser-delegated-android-sample
    ```

## [iOS/macOS](#tab/ios-macos-external)
サンプル アプリケーションを取得するには、GitHub から複製するか、.zip ファイルとしてダウンロードします。

- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-browser-delegated-ios-sample.git
    ```

---

### サンプル Android モバイル アプリケーションを構成する

## [Android](#tab/android-external)
認証と Web API リソースへのアクセスを有効にするには、次の手順に従ってサンプルを構成します。

1. Android Studio で、複製したプロジェクトを開きます。
2. */app/src/main/res/raw/auth\_config\_ciam.json* ファイルを開きます。
3. プレースホルダーを見つけます。

    - `Enter_the_Application_Id_Here`、先ほど登録したアプリの**アプリケーション (クライアント) ID** に置き換えて、
    - `Enter_the_Redirect_Uri_Here`プラットフォーム リダイレクト URL を追加したときに前にダウンロードしたMicrosoft Authentication Library (MSAL) 構成ファイルの*redirect\_uri*の値に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com`されている場合は、 `contoso`を使用します。 テナント サブドメインがわからない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-customer-tenant-portal#get-the-customer-tenant-details)る方法について説明します。
4. */app/src/main/AndroidManifest.xml* ファイルを開きます。
5. プレースホルダーを見つけます。

    - `ENTER_YOUR_SIGNATURE_HASH_HERE` プラットフォームのリダイレクト URL を追加したときに生成した **署名ハッシュ** に置き換えます。
6. */app/src/main/java/com/azuresamples/msaldelegatedandroidkotlinsampleapp/MainActivity.kt* ファイルを開きます。
7. `WEB_API_BASE_URL`という名前のプロパティを検索し、URL を Web API に設定します。
8. `scopes`という名前のプロパティを検索し、「Web API のアクセス許可を Android サンプル アプリに付与する」に記録されているスコープを設定します。

    ```kotlin
    private const val scopes = "" // Developers should set the respective scopes of their web API here. For example, private const val scopes = "api://{clientId}/{ToDoList.Read} api://{clientId}/{ToDoList.ReadWrite}"
    ```

アプリを構成し、実行する準備ができました。

## [iOS/macOS](#tab/ios-macos-external)
認証と Web API リソースへのアクセスを有効にするには、次の手順に従ってサンプルを構成します。

1. Xcode で、複製したプロジェクトを開きます。
2. */MSALiOS/Configuration.swift ファイルを*開きます。
3. プレースホルダーを見つけます。

    - `Enter_the_Application_Id_Here` を、先ほど登録したアプリの **アプリケーション (クライアント) ID** に置き換えます。
    - `Enter_the_Redirect_URI_Here`プラットフォーム リダイレクト URL を追加したときに前にダウンロードしたMicrosoft Authentication Library (MSAL) 構成ファイルの *kRedirectUri* の値に置き換えます。
    - `Enter_the_Protected_API_Full_URL_Here` Web API の URL に置き換えます。 *Enter\_the\_Protected\_API\_Full\_URL\_Here*には、ASP.NET Web API のベース URL (デプロイされた Web API URL) とエンドポイント (/api/todolist) を含める必要があります。
    - `Enter_the_Protected_API_Scopes_Here`iOS サンプル アプリに Web API のアクセス許可を付与するに記録されているスコープに置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com`されている場合は、 `contoso`を使用します。 テナント サブドメインがわからない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-customer-tenant-portal#get-the-customer-tenant-details)る方法について説明します。

アプリを構成し、実行する準備ができました。

---

### サンプル アプリを実行して Web API を呼び出す

## [Android](#tab/android-external)
アプリをビルドして実行するには、次の手順に従います。

1. ツール バーの [実行構成] メニューからアプリを選択します。
2. ターゲット デバイス メニューで、アプリを実行するデバイスを選択します。

    デバイスが構成されていない場合は、Android Emulator を使用する Android 仮想デバイスを作成するか、物理 Android デバイスを接続する必要があります。
3. [ **実行** ] ボタンを選択します。
4. アクセス トークンを要求するには、[ **対話形式でトークンを取得** する] を選択します。
5. **[API - Get を実行**] を選択して、以前に設定した ASP.NET Core Web API を呼び出します。 Web API の呼び出しが成功すると HTTP 200 が返され、HTTP 403 は未承認のアクセスを意味します。

## [iOS/macOS](#tab/ios-macos-external)
アプリをビルドして実行するには、次の手順に従います。

1. コードをビルドして実行するには、Xcode の **[製品**] メニューから [**実行**] を選択します。 ビルドが成功すると、Xcode はシミュレーターでサンプル アプリを起動します。
2. アクセス トークンを要求するには、[ **対話形式でトークンを取得** する] を選択します。
3. **[API - Get を実行**] を選択して、以前に設定した ASP.NET Core Web API を呼び出します。 Web API の呼び出しが成功すると HTTP `200`が返され、HTTP `403` は未承認のアクセスを示します。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-mobile-app-sign-in"} -->
## クイック スタート - サンプル モバイル アプリでユーザーをサインインする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-mobile-app-sign-in
- Summary: Microsoft ID プラットフォームを使用して従業員または顧客にサインインするようにサンプル モバイル アプリを構成するためのクイック スタート。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

開始する前に、このページの上部にある **[テナントの種類** の選択] セレクターを使用して、テナントの種類を選択します。 Microsoft Entra ID には、 [従業員](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#workforce-tenants) と [外部](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#external-tenants)の 2 つのテナント構成が用意されています。 従業員テナントの構成は、従業員、内部アプリ、およびその他の組織リソースを対象としています。 外部テナントは、顧客向けのアプリ用です。

::: zone pivot="workforce"

## [Android](#tab/android-workforce)
このクイック スタートでは、Android アプリケーションがユーザーをサインインさせ、Microsoft Graph API を呼び出すアクセス トークンを取得する方法を示すコード サンプルをダウンロードして実行します。

アプリケーションは、Microsoft ID プラットフォームがアプリケーションにトークンを提供できるように、Microsoft Entra ID のアプリ オブジェクトによって表される必要があります。

## [iOS/macOS](#tab/ios-macos-workforce)
このクイック スタートでは、ネイティブ iOS または macOS アプリケーションがユーザーをサインインさせ、Microsoft Graph API を呼び出すアクセス トークンを取得する方法を示すコード サンプルをダウンロードして実行します。

このクイック スタートは、iOS アプリと macOS アプリの両方に適用されます。 一部の手順は iOS アプリにのみ必要であり、そのように示されます。

---

### [前提条件]

- アクティブなサブスクリプションを持つ Azure アカウント。 アカウントをまだお持ちでない場合は、 [無料でアカウントを作成してください](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 次の Microsoft Entra ロールには、必要なアクセス許可が含まれます。
    - アプリケーション管理者
    - アプリケーション開発者
- 従業員テナント。 既定のディレクトリを使用するか、 [新しいテナントを設定](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)できます。

## [Android](#tab/android-workforce)
- [組織のディレクトリと個人用](https://entra.microsoft.com)の Microsoft アカウントのアカウント用に構成された Microsoft *Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- Android Studio
- Android 16 以降

## [iOS/macOS](#tab/ios-macos-workforce)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- XCode 10 以降
- iOS 10 以降
- macOS 10.12 以降

---

### リダイレクト URI を追加する

ダウンロードしたコード サンプルとの互換性を確保するには、アプリ登録で特定のリダイレクト URI を構成する必要があります。 これらの URI は、ユーザーが正常にサインインした後にアプリにリダイレクトするために不可欠です。

## [Android](#tab/android-workforce)
1. [**管理**] で、**認証**&gt;**プラットフォームの追加**&gt;Android を選択**します**。
2. 上記でダウンロードしたサンプルの種類に基づいて、プロジェクトのパッケージ名を入力します。

    - Java サンプル - `com.azuresamples.msalandroidapp`
    - Kotlin サンプル - `com.azuresamples.msalandroidkotlinapp`
3. [**Android アプリの構成**] ウィンドウの [**署名ハッシュ**] セクションで、[**開発署名ハッシュの生成**] を選択し、KeyTool コマンドをコマンド ラインにコピーします。

    - KeyTool.exe は、Java Development Kit (JDK) の一部としてインストールされます。 また、KeyTool コマンドを実行するには、OpenSSL ツールをインストールする必要があります。 詳細については、 [キーの生成に関する Android ドキュメントを](https://developer.android.com/studio/publish/app-signing#generate-key) 参照してください。
4. KeyTool によって生成された **署名ハッシュ** を入力します。
5. **後で**アプリを構成するときに入力できるように、[構成] を選択し、[**Android 構成**] ウィンドウに表示される **MSAL** 構成を保存します。
6. **完了**を選択します。

## [iOS/macOS](#tab/ios-macos-workforce)
1. [ **管理**] で、 **認証**&gt;**プラットフォームの追加**&gt;**iOS** を選択します。
2. アプリケーションの **バンドル識別子** を入力します。 バンドル識別子は、 `com.<yourname>.identitysample.MSALMacOS`など、アプリケーションを一意に識別する一意の文字列です。 使用する値を書き留めます。 iOS 構成は macOS アプリケーションにも適用されることに注意してください。
3. このクイック スタートの後半で、[ **構成]** を選択し **、MSAL 構成** の詳細を保存します。
4. **完了**を選択します。

---

### サンプル アプリをダウンロードする

## [Android](#tab/android-workforce)
- Java: [コードをダウンロードします](https://github.com/Azure-Samples/ms-identity-android-java/archive/master.zip)。
- Kotlin: [コードをダウンロードします](https://github.com/Azure-Samples/ms-identity-android-kotlin/archive/master.zip)。

## [iOS/macOS](#tab/ios-macos-workforce)
サンプル プロジェクトをダウンロードする

- [iOS 用のコード サンプルをダウンロードする](https://github.com/Azure-Samples/active-directory-ios-swift-native-v2/archive/master.zip)
- [macOS 用のコード サンプルをダウンロードする](https://github.com/Azure-Samples/active-directory-macOS-swift-native-v2/archive/master.zip)

#### 依存関係のインストール

1. zip ファイルを抽出します。
2. ターミナル ウィンドウで、ダウンロードしたコード サンプルを含むフォルダーに移動し、 `pod install` 実行して最新の MSAL ライブラリをインストールします。

---

### サンプル アプリケーションを構成する

## [Android](#tab/android-workforce)
1. Android Studio のプロジェクト ウィンドウで、 **app\src\main\res** に移動します。
2. **res** を右クリックし、[**新規**&gt;Directory] を選択**します**。 新しいディレクトリ名として「 `raw` 」と入力し、[ **OK] を選択します**。
3. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**raw** で、`auth_config_single_account.json`という名前の JSON ファイルに移動し、前に保存した MSAL 構成を貼り付けます。

    リダイレクト URI の下に、次のように貼り付けます。

    ```json
      "account_mode" : "SINGLE",
    ```

    構成ファイルは次の例のようになります。

    ```json
    {
      "client_id": "00001111-aaaa-bbbb-3333-cccc4444",
      "authorization_user_agent": "WEBVIEW",
      "redirect_uri": "msauth://com.azuresamples.msalandroidapp/00001111%cccc4444%3D",
      "broker_redirect_uri_registered": false,
      "account_mode": "SINGLE",
      "authorities": [
        {
          "type": "AAD",
          "audience": {
            "type": "AzureADandPersonalMicrosoftAccount",
            "tenant_id": "common"
          }
        }
      ]
    }
    ```
4. */app/src/main/AndroidManifest.xml* ファイルを開きます。
5. プレースホルダーを見つけます。

    - `enter_the_signature_hash` プラットフォームのリダイレクト URL を追加したときに生成した **署名ハッシュ** に置き換えます。

    このチュートリアルでは、単一アカウント モードでアプリを構成する方法のみを示しています。詳細については、 [単一アカウント モードと複数アカウント モード](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-multi-account) の構成に関 [するページを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-configuration) 。

### サンプル アプリを実行する

Android Studio の **使用可能な** デバイス ドロップダウンからエミュレーターまたは物理デバイスを選択し、アプリを実行します。

サンプル アプリは **、シングル アカウント モード** 画面で起動します。 既定のスコープ **user.read** は既定で提供されます。これは、Microsoft Graph API 呼び出し中に独自のプロファイル データを読み取るときに使用されます。 既定では、Microsoft Graph API 呼び出しの URL が提供されます。 必要に応じて、これらの両方を変更できます。

[Image: 1 つのアカウントと複数のアカウントの使用状況を示す MSAL サンプル アプリのスクリーンショット。]

アプリ メニューを使用して、1 つのアカウント モードと複数のアカウント モードを変更します。

シングル アカウント モードでは、職場または自宅のアカウントを使用してサインインします。

1. [ **グラフ データを対話的に取得** する] を選択して、ユーザーに資格情報の入力を求めます。 Microsoft Graph API の呼び出しからの出力が画面の下部に表示されます。
2. サインインしたら、[ **グラフ データを自動的に取得** する] を選択して、ユーザーに資格情報の入力を求めずに Microsoft Graph API を呼び出します。 Microsoft Graph API の呼び出しからの出力が画面の下部に表示されます。

複数アカウント モードでは、同じ手順を繰り返すことができます。 さらに、サインインしているアカウントを削除できます。これにより、そのアカウントのキャッシュされたトークンも削除されます。

## [iOS/macOS](#tab/ios-macos-workforce)
上記のオプション 1 を選択した場合は、これらの手順をスキップできます。

1. XCode でプロジェクトを開きます。
2. **ViewController.swift を**編集し、'let kClientID' で始まる行を次のコード スニペットに置き換えます。 このクイック スタートでアプリを登録したときに保存した clientID を使用して、 `kClientID` の値を必ず更新してください。

    ```swift
    let kClientID = "Enter_the_Application_Id_Here"
    ```
3. [Microsoft Entra National クラウド](https://learn.microsoft.com/ja-jp/graph/deployments#app-registration-and-token-service-root-endpoints)用のアプリを構築する場合は、'let kGraphEndpoint' と 'let kAuthority' で始まる行を正しいエンドポイントに置き換えます。 グローバル アクセスの場合は、既定値を使用します。

    ```swift
    let kGraphEndpoint = "https://graph.microsoft.com/"
    let kAuthority = "https://login.microsoftonline.com/common"
    ```
4. その他のエンドポイントについては、 [こちらをご覧ください](https://learn.microsoft.com/ja-jp/graph/deployments#app-registration-and-token-service-root-endpoints)。 たとえば、Microsoft Entra Germany でクイック スタートを実行するには、次のコマンドを使用します。

    ```swift
    let kGraphEndpoint = "https://graph.microsoft.de/"
    let kAuthority = "https://login.microsoftonline.de/common"
    ```
5. プロジェクト設定を開きます。 [ID] セクション **で** 、[ **バンドル識別子**] を入力します。
6. **Info.plist** を右クリックし、[Open **As**&gt;**Source Code**] を選択します。
7. dict ルート ノードで、 `Enter_the_bundle_Id_Here` をポータルで使用した ***バンドル ID*** に置き換えます。 文字列内の `msauth.` プレフィックスに注目してください。

    ```xml
    <key>CFBundleURLTypes</key>
    <array>
       <dict>
          <key>CFBundleURLSchemes</key>
          <array>
             <string>msauth.Enter_the_Bundle_Id_Here</string>
          </array>
       </dict>
    </array>
    ```
8. アプリをビルドして実行します。

---

### サンプルのしくみ

## [Android](#tab/android-workforce)
[Image: このクイック スタートで生成されたサンプル アプリの動作を示す図。]

このコードは、1 つのアカウントと複数のアカウント MSAL アプリを記述する方法を示すフラグメントに編成されています。 コード ファイルは次のように編成されています。

| File | 対象 |
| --- | --- |
| MainActivity | UI を管理します |
| MSGraphRequestWrapper | MSAL によって提供されるトークンを使用して Microsoft Graph API を呼び出します |
| MultipleAccountModeFragment | マルチアカウント アプリケーションを初期化し、ユーザー アカウントを読み込み、Microsoft Graph API を呼び出すトークンを取得します |
| SingleAccountModeFragment | 単一アカウント アプリケーションを初期化し、ユーザー アカウントを読み込み、Microsoft Graph API を呼び出すトークンを取得します |
| res/auth\_config\_multiple\_account.json | 複数アカウント構成ファイル |
| res/auth\_config\_single\_account.json | 単一アカウント構成ファイル |
| Gradleスクリプト/build.grade (モジュール:app) | MSAL ライブラリの依存関係がここに追加されます |

次に、これらのファイルについて詳しく説明し、各ファイルで MSAL 固有のコードを呼び出します。

## [iOS/macOS](#tab/ios-macos-workforce)
[Image: このクイック スタートで生成されたサンプル アプリの動作を示す図。]

---

::: zone-end

::: zone pivot="external"

このクイック スタートでは、アプリケーションの登録、リダイレクト URL の設定、構成の更新、アプリのテストを行って、ユーザーをサインインさせるサンプル Android、.NET MAUI Android、iOS/macOS アプリを構成する方法について説明します。

### [前提条件]

- アクティブなサブスクリプションを持つ Azure アカウント。 アカウントをまだお持ちでない場合は、 [無料でアカウントを作成してください](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 次の Microsoft Entra ロールには、必要なアクセス許可が含まれます。
    - アプリケーション管理者
    - アプリケーション開発者
- 外部テナント。 作成するには、次の方法から選択します。
    - [Microsoft Entra 外部 ID 拡張機能](https://aka.ms/ciamvscode/samples/marketplace)を使用して、Visual Studio Code で外部テナントを直接設定します。 *(おすすめ)*
    - Microsoft Entra 管理センターで[新しい外部テナントを作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal)します。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID

## [Android](#tab/android-external)
- [Android Studio](https://developer.android.com/studio)。

## [Android(.NET MAUI)](#tab/android-netmaui-external)
- ユーザー フロー。 詳細については、 [外部テナント内のアプリのセルフサービス サインアップ ユーザー フローを作成する方法](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)に関するページを参照してください。 このユーザー フローは、複数のアプリケーションに使用できます。
- [アプリケーションをユーザー フローに追加](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)します。
- [.NET 7.0 SDK (英語)](https://dotnet.microsoft.com/download/dotnet/7.0)
- MAUI ワークロードがインストールされている [Visual Studio 2022](https://aka.ms/vsdownloads):
    - [Windows の手順](https://learn.microsoft.com/ja-jp/dotnet/maui/get-started/installation?tabs=vswin)
    - [macOS の手順](https://learn.microsoft.com/ja-jp/dotnet/maui/get-started/installation?tabs=vsmac)

## [iOS/macOS](#tab/ios-macos-external)
- [Xcode](https://developer.apple.com/xcode/resources/)。

---

### プラットフォーム リダイレクト URL を追加する

ダウンロードしたコード サンプルとの互換性を確保するには、アプリ登録で特定のリダイレクト URI を構成する必要があります。 これらの URI は、ユーザーが正常にサインインした後にアプリにリダイレクトするために不可欠です。

## [Android](#tab/android-external)
アプリの登録にアプリの種類を指定するには、次の手順に従います。

1. [**管理**] で、[**認証**] を選択します。
2. [ **プラットフォームの構成** ] ページで、[ **プラットフォームの追加**] を選択し、[ **Android** ] オプションを選択します。
3. プロジェクトのパッケージ名を入力します。 [サンプル コード](https://github.com/Azure-Samples/ms-identity-ciam-browser-delegated-android-sample)をダウンロードした場合、この値は`com.azuresamples.msaldelegatedandroidkotlinsampleapp`。
4. [**Android アプリの構成**] ウィンドウの [**署名ハッシュ**] セクションで、[**開発署名ハッシュの生成] を選択します。これは開発環境ごとに変更されます。**ターミナルでオペレーティング システムの KeyTool コマンドをコピーして実行します。
5. KeyTool によって生成された **署名ハッシュ** を入力します。
6. **設定**を選択します。
7. **Android** **の構成ウィンドウから MSAL 構成**をコピーし、後でアプリを構成するために保存します。
8. **完了**を選択します。

### パブリック クライアント フローを有効にする

アプリをパブリック クライアントとして識別するには、次の手順に従います。

1. [**管理**] で、[**認証**] を選択します。
2. [ **詳細設定]** の [ **パブリック クライアント フローを許可**する] で、[ **はい**] を選択します。
3. **[保存]** を選択して変更を保存します。

## [Android(.NET MAUI)](#tab/android-netmaui-external)
アプリの登録にアプリの種類を指定するには、次の手順に従います。

1. [**管理**] で、[**認証**] を選択します。
2. [ **プラットフォームの構成** ] ページで、[ **プラットフォームの追加**] を選択し、[ **モバイル アプリケーションとデスクトップ アプリケーション** ] オプションを選択します。
3. **[リダイレクト URI] に**「`msal{client_id}://auth`」と入力します。 `{client_id}`がアプリ登録の値と一致していることを確認します。 **設定**を選択します。
4. **[保存]** を選択して変更を保存します。

## [iOS/macOS](#tab/ios-macos-external)
アプリの登録にアプリの種類を指定するには、次の手順に従います。

1. [**管理**] で、[**認証**] を選択します。
2. [ **プラットフォームの構成** ] ページで、[ **プラットフォームの追加**] を選択し、[ **iOS/ macOS** ] オプションを選択します。
3. プロジェクトのバンドル ID を入力します。 [サンプル コード](https://github.com/Azure-Samples/ms-identity-ciam-browser-delegated-ios-sample.git)をダウンロードした場合、この値は`com.microsoft.identitysample.ciam.MSALiOS`。
4. 後でアプリを**構成**するときに入力できるように、**iOS/macOS 構成**ウィンドウに表示される [構成] を選択して **MSAL** 構成を保存します。
5. **完了**を選択します。

### パブリック クライアント フローを有効にする

アプリをパブリック クライアントとして識別するには、次の手順に従います。

1. [**管理**] で、[**認証**] を選択します。
2. [ **詳細設定]** の [ **パブリック クライアント フローを許可**する] で、[ **はい**] を選択します。
3. **[保存]** を選択して変更を保存します。

---

### サンプル アプリケーションの複製

## [Android](#tab/android-external)
サンプル アプリケーションを取得するには、GitHub から複製するか、 [.zip ファイルとしてダウンロード](https://github.com/Azure-Samples/ms-identity-ciam-browser-delegated-android-sample/archive/refs/heads/main.zip)します。

- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-browser-delegated-android-sample
    ```

## [Android(.NET MAUI)](#tab/android-netmaui-external)
.NET MAUI Android アプリケーションのサンプル コードを取得するには、次のコマンドを実行して [、.zip ファイルをダウンロード](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/archive/refs/heads/main.zip) するか、GitHub からサンプルの .NET MAUI Android アプリケーションを複製します。

```bash
git clone https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial.git
```

## [iOS/macOS](#tab/ios-macos-external)
サンプル アプリケーションを取得するには、GitHub から複製するか、.zip ファイルとしてダウンロードします。

- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-browser-delegated-ios-sample.git
    ```

---

### サンプル アプリケーションを構成する

## [Android](#tab/android-external)
認証と Microsoft Graph リソースへのアクセスを有効にするには、次の手順に従ってサンプルを構成します。

1. Android Studio で、複製したプロジェクトを開きます。
2. */app/src/main/res/raw/auth\_config\_ciam.json* ファイルを開きます。
3. プレースホルダーを見つけます。

    - `Enter_the_Application_Id_Here` をクリックし、先ほど登録したアプリの **アプリケーション (クライアント) ID** に置き換えます。
    - `Enter_the_Redirect_Uri_Here` プラットフォーム リダイレクト URL を追加したときに前にダウンロードした Microsoft Authentication Library (MSAL) 構成ファイルの *redirect\_uri* の値に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com`されている場合は、 `contoso`を使用します。 テナント サブドメインがわからない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-customer-tenant-portal#get-the-customer-tenant-details)る方法について説明します。
4. */app/src/main/AndroidManifest.xml* ファイルを開きます。
5. プレースホルダーを見つけます。

    - `ENTER_YOUR_SIGNATURE_HASH_HERE` プラットフォームのリダイレクト URL を追加したときに生成した **署名ハッシュ** に置き換えます。
6. */app/src/main/java/com/azuresamples/msaldelegatedandroidkotlinsampleapp/MainActivity.kt* ファイルを開きます。
7. `scopes`という名前のプロパティを検索し、[[管理者の同意の付与](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app#grant-admin-consent-external-tenants-only)] に記録されているスコープを設定します。 スコープを記録していない場合は、このスコープ リストを空のままにすることができます。

    ```kotlin
    private const val scopes = "" // Developers should set the respective scopes of their Microsoft Graph resources here. For example, private const val scopes = "api://{clientId}/{ToDoList.Read} api://{clientId}/{ToDoList.ReadWrite}"
    ```

アプリを構成し、実行する準備ができました。

## [Android(.NET MAUI)](#tab/android-netmaui-external)
1. Visual Studio で、 *ms-identity-ciam-dotnet-tutorial-main/1-Authentication/2-sign-in-maui/appsettings.json* ファイルを開きます。
2. プレースホルダーを見つけます。
    1. `Enter_the_Tenant_Subdomain_Here` ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com`されている場合は、 `contoso`を使用します。 テナント名がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。
    2. `Enter_the_Application_Id_Here` をクリックし、先ほど登録したアプリの **アプリケーション (クライアント) ID** に置き換えます。
3. Visual Studio で、 *ms-identity-ciam-dotnet-tutorial-main/1-Authentication/2-sign-in-maui/Platforms/Android/AndroidManifest.xml* ファイルを開きます。
4. プレースホルダーを見つけます。
    1. `Enter_the_Application_Id_Here` をクリックし、先ほど登録したアプリの **アプリケーション (クライアント) ID** に置き換えます。

## [iOS/macOS](#tab/ios-macos-external)
認証と Microsoft Graph リソースへのアクセスを有効にするには、次の手順に従ってサンプルを構成します。

1. Xcode で、複製したプロジェクトを開きます。
2. */MSALiOS/Configuration.swift ファイルを*開きます。
3. プレースホルダーを見つけます。

    - `Enter_the_Application_Id_Here` をクリックし、先ほど登録したアプリの **アプリケーション (クライアント) ID** に置き換えます。
    - `Enter_the_Redirect_URI_Here` プラットフォーム リダイレクト URL を追加したときに前にダウンロードした Microsoft Authentication Library (MSAL) 構成ファイルの *kRedirectUri* の値に置き換えます。
    - `Enter_the_Protected_API_Scopes_Here` をクリックし、「 [管理者の同意を付与](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app#grant-admin-consent-external-tenants-only)する」に記録されているスコープに置き換えます。 スコープを記録していない場合は、このスコープ リストを空のままにすることができます。
    - `Enter_the_Tenant_Subdomain_Here` ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com`されている場合は、 `contoso`を使用します。 テナント サブドメインがわからない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。

アプリを構成し、実行する準備ができました。

---

### サンプル アプリを実行してテストする

## [Android](#tab/android-external)
アプリをビルドして実行するには、次の手順に従います。

1. ツール バーの [実行構成] メニューからアプリを選択します。
2. ターゲット デバイス メニューで、アプリを実行するデバイスを選択します。

    デバイスが構成されていない場合は、Android Emulator を使用する Android 仮想デバイスを作成するか、物理 Android デバイスを接続する必要があります。
3. [ **実行** ] ボタンを選択します。
4. アクセス トークンを要求するには、[ **対話形式でトークンを取得** する] を選択します。
5. **[API - Perform GET]** を選択して保護された ASP.NET Core Web API を呼び出すと、エラーが発生します。

保護された Web API の呼び出しの詳細については、次の手順を参照してください。

## [Android(.NET MAUI)](#tab/android-netmaui-external)
.NET MAUI アプリは、複数のオペレーティング システムとデバイスで実行するように設計されています。 アプリをテストしてデバッグするターゲットを選択する必要があります。

Visual Studio ツール バーの **デバッグ ターゲット** を、デバッグしてテストするデバイスに設定します。 次の手順は、 **デバッグ ターゲット** を Android に設定する方法を示 *しています*。

1. [ **デバッグ ターゲット]** ドロップダウンを選択します。
2. **[Android エミュレーター]** を選択します。
3. エミュレーター デバイスを選択します。

*F5* キーを押すか、Visual Studio の上部にある*再生ボタン*を選択して、アプリを実行します。

1. サンプルの .NET MAUI Android アプリをテストできるようになりました。 アプリを実行すると、エミュレーターに Android アプリ ウィンドウが表示されます。

    [Image: Android アプリケーションのサインイン ボタンのスクリーンショット。]
2. 表示された Android ウィンドウ **で、[サインイン** ] ボタンを選択します。 ブラウザー ウィンドウが開き、サインインするように求められます。

    [Image: Android アプリケーションで資格情報を入力するためのユーザー プロンプトのスクリーンショット。]

    サインイン プロセス中に、さまざまなアクセス許可を付与するように求められます (アプリケーションがデータにアクセスできるようにします)。 サインインと同意が成功すると、アプリケーション画面にメイン ページが表示されます。

    [Image: サインイン後の Android アプリケーションのメイン ページのスクリーンショット。]

## [iOS/macOS](#tab/ios-macos-external)
アプリをビルドして実行するには、次の手順に従います。

1. コードをビルドして実行するには、Xcode の **[製品**] メニューから [**実行**] を選択します。 ビルドが成功すると、Xcode はシミュレーターでサンプル アプリを起動します。
2. アクセス トークンを要求するには、[ **対話形式でトークンを取得** する] を選択します。
3. **[API - Perform GET]** を選択して保護された ASP.NET Core Web API を呼び出すと、エラーが発生します。

保護された Web API の呼び出しの詳細については、次の手順を参照してください。

---

### 次のステップ

## [Android](#tab/android-external)
- [サンプル Android (Kotlin) アプリでユーザーをサインインさせ、保護された Web API を呼び出](https://learn.microsoft.com/ja-jp/entra/external-id/customers/sample-mobile-app-android-kotlin-sign-in-call-api)します。

## [Android(.NET MAUI)](#tab/android-netmaui-external)
- [既定のブランドをカスタマイズします](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-customize-branding-customers)。
- [Google でサインインを構成します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-google-federation-customers)。

## [iOS/macOS](#tab/ios-macos-external)
- [サンプル iOS (Swift) アプリでユーザーをサインインさせ、保護された Web API を呼び出します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/sample-mobile-app-ios-swift-sign-in-call-api)。

---

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-native-authentication"} -->
## クイックスタート: 埋め込み型ネイティブ認証を使用してサインインする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-native-authentication
- Summary: テナント検証済みのカスタム ドメイン エッジで JavaScript SDK と CORS を使用して、埋め込みネイティブ認証用の React Next.js サンプルを構成します。

**適用対象**: [Image: 緑色の円の中に白いチェックマークの記号があり、このコンテンツが「外部テナント」に適用されることを示しています。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証アプローチ:** 埋め込みネイティブ認証。

このクイックスタートでは、Microsoft Authentication Library (MSAL) for JavaScript 5.31.0 以降を使用した埋め込みネイティブ認証用の React Next.js サンプルを構成します。 電子メールとパスワードのフローでは、テナントで検証済みのカスタム ドメインと、エッジでのクロスオリジン リソース共有 (CORS) を使用します。

### Prerequisites

- 埋め込みネイティブ認証用に構成された外部テナントとパブリック クライアント アプリケーション。 [アプリケーションの構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)を完了します。
- テナント検証済みカスタム ドメイン、アプリケーション ID、ディレクトリ テナント GUID。
- `http://localhost:3000` のサンプルのブラウザーのオリジン用に構成された、カスタム ドメイン エッジでの CORS。 配信元、プレフライト、SDK ヘッダー、成功応答とエラー応答に対して [共有プロキシ コントラクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-cors#proxy-contract) を適用します。
- 電子メールとパスワードを持つ顧客アカウント。 テナント ポリシーで多要素認証 (MFA) が必要な場合は、このサンプル フローに対して有効な電子メールまたは SMS の認証要素を準備します。
- Node.js 20.9.0 以降、npm、Git、およびコードエディターが必要です。
- アプリケーションで使用できるポートはポート 3000 です。
- 既存の V1 統合については、 [SDK の互換性と V1 からの移行](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-migrate-native-authentication-v1-v2#sdk-compatibility)を確認してください。

### サンプルを入手する

このサンプルには、V1 と V2 用の統合ランチャーがあります。 次の手順では、サンプルの依存関係を含む MSAL Browser 5.31.0 をインストールします。

1. リポジトリを複製し、その React Next.js アプリケーションを開きます。

    ```bash
    git clone https://github.com/Azure-Samples/ms-identity-ciam-native-javascript-samples
    cd ms-identity-ciam-native-javascript-samples
    cd typescript/native-auth/react-nextjs-sample
    ```
2. サンプルの依存関係を含む SDK をインストールします。

    ```bash
    npm install @azure/msal-browser@5.31.0
    ```

### アプリケーションの構成

このクイック スタートでは、 `http://localhost:3000`を許可するように CORS が構成されたテナント検証済みカスタム ドメインを使用します。 `auth.authority`と`customAuth.authApiProxyUrl`の両方を`https://<tenant-verified-custom-domain>/<tenant-GUID>`に設定します。 SDK は、サービスから返されたリンクに従う要求を含め、このドメインを介して認証要求を送信します。 ブラウザーの構成にクライアント シークレットを追加しないでください。

1. `src/config/auth-config.ts` を開きます。
2. `Enter_the_Application_Id_Here`をアプリケーション ID に置き換えます。
3. 完全な `auth.authority` 値を `https://<tenant-verified-custom-domain>/<tenant-GUID>` に置き換えます。その際、確認済みのホスト名とテナント GUID を使用します。
4. スキームやパスを指定せずに、検証済みのホスト名を含む配列として `auth.knownAuthorities` を追加します。
5. 必要な `customAuth.authApiProxyUrl` 文字列を同じ完全な `https://<tenant-verified-custom-domain>/<tenant-GUID>` 機関に設定します。 両方の SDK URL 設定にテナント GUID を含めます。
6. 構成ファイルを保存します。 V2 サンプルでは、カスタム クレームなしで SDK の既定のスコープを使用します。 MFA の要件は、V2 を選択することではなく、テナント ポリシーに由来します。

### サンプルを実行する

サンプル ディレクトリからアプリケーションを実行します。 このカスタム ドメイン エッジ構成では、サンプルのローカル CORS プロキシは使用されません。

1. アプリケーションを起動します。

    ```bash
    npm run dev
    ```
2. ブラウザーで `http://localhost:3000` を開き、[ **V2**] を選択します。 テスト中はアプリケーション プロセスを実行したままにします。

### テスト用顧客でサインイン

サンプルの統合ランチャーを使用して、現在のトランザクションで有効になっているメソッドのみをテストしてください。

1. テスト用の顧客のメール アドレスを入力し、[ **サインイン**] を選択します。
2. サービスで複数の第1要素の認証方法が提供されている場合は、パスワード方式を選択します。 要求されたらパスワードを入力し、[ **サインイン**] を選択します。
3. サービスから MFA が要求された場合は、返された電子メールまたは SMS の方法を選択して、その確認コードを入力します。
4. サンプル レポートがサインインを完了したことを確認します。 スクリーンショット、ログ、またはサポート出力でトークンを公開しないでください。

メールによるワンタイム パスコード サインインでは、この方法用に構成された顧客アカウントとユーザー フローが使用されます。 このクイックスタートでは、電子メールとパスワードのフローを説明します。

### セッションをクリーンアップする

共有テナント構成を削除せずにローカル テストを終了します。

サンプルからサインアウトしても、他のアプリケーションまたはブラウザー セッションは終了しません。

1. サンプルからサインアウトし、アカウント関連のアプリケーション UI を消去します。
2. そのターミナルでアプリケーションのプロセスを停止します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-register-app"} -->
## Microsoft Entra IDにアプリを登録する方法 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app
- Summary: Microsoft Entra ID でアプリを登録し、シングルテナントまたはマルチテナントで使用できるように構成する方法について説明します。

このハウツー ガイドでは、Microsoft Entra ID でアプリケーションを登録する方法について説明します。 このプロセスは、アプリケーションと Microsoft ID プラットフォームの間に信頼関係を確立するために不可欠です。 このクイックスタートを完了すると、アプリの ID とアクセス管理 (IAM) を有効にして、Microsoft のサービスと API と安全に対話できるようになります。

### 前提条件

- アクティブなサブスクリプションが含まれる Azure アカウント。 [アカウントを無料で作成します](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- Azure アカウントは、少なくとも [Application Developer](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer) である必要があります。
- 従業員または外部テナント。 このクイック スタートでは **、既定のディレクトリ** を使用できます。 外部テナントが必要な場合は、 [外部テナントの設定を完了します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/quickstart-tenant-setup)。

### アプリケーションを登録する

Microsoft Entra にアプリケーションを登録すると、アプリと Microsoft ID プラットフォームの間に信頼関係が確立されます。 信頼は一方向です。 アプリは Microsoft ID プラットフォームを信頼しますが、他の方法では信頼しません。 一度作成すると、異なるテナント間でアプリケーション オブジェクトを移動することはできません。

アプリ登録を作成するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[アプリケーション開発者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)としてサインインします。
2. 複数のテナントにアクセスできる場合は、上部メニューの **[設定]** アイコン  を使用して、アプリケーションを登録するテナントに切り替えます。
3. **Entra ID**&gt;**アプリの登録** に移動し、[**新規登録**] を選択します。
4. アプリのわかりやすい **名前** を入力します。たとえば、 *identity-client-app* です。 アプリ ユーザーはこの名前を表示でき、いつでも変更できます。 同じ名前で複数のアプリ登録を行うことができます。
5. [ **サポートされているアカウントの種類**] で、ドロップダウンを開き、アプリケーションを使用できるユーザーを選択します。 ほとんどのアプリケーションには、**シングル テナントのみ - &lt;ご利用のテナント&gt;**をお勧めします。 各オプションの詳細については、表を参照してください。

    | サポートされているアカウントの種類 | 説明 |
    | --- | --- |
    | **シングルテナントのみ - &lt;ご利用のテナント&gt;** | *テナント内の*ユーザー (またはゲスト) のみが使用するシングルテナント アプリの*場合*。 |
    | **複数の Entra ID テナント** | *マルチテナント* アプリの場合、*any* Microsoft Entra テナントのユーザーがアプリケーションを使用できるようにする場合。 複数の組織に提供する予定のサービスとしてのソフトウェア (SaaS) アプリケーションに最適です。 |
    | **任意の Entra ID テナント + 個人用 Microsoft アカウント** | 組織と個人の両方の Microsoft アカウント (Skype、Xbox、Live、Hotmail など) をサポートする *マルチテナント* アプリの場合。 |
    | **個人用アカウントのみ** | 個人のMicrosoft アカウントでのみ使用されるアプリの場合 (例: Xbox、Live、Hotmail)。 |
6. [ **登録** ] を選択してアプリの登録を完了します。
7. アプリケーションの **[概要]** ページが表示されます。 **アプリケーション (クライアント) ID を**記録します。この ID は、アプリケーションを一意に識別し、Microsoft ID プラットフォームから受け取るセキュリティ トークンの検証の一環としてアプリケーションのコードで使用されます。

重要

新しいアプリの登録は、既定ではユーザーに対して非表示になっています。 ユーザーが自分の [\[マイ アプリ\] ページ](https://support.microsoft.com/account-billing/sign-in-and-start-apps-from-the-my-apps-portal-2f3b1bae-0e5a-4a86-a33e-876fbd2a4510) にアプリを表示する準備ができたら、それを有効にすることができます。 アプリを有効にするには、Microsoft Entra 管理センターで **Entra ID**&gt;**Enterprise apps** に移動し、アプリを選択します。 次に、[**プロパティ**] ページで [**ユーザーに表示**] を [**はい**] に設定します。

### 管理者の同意を付与する (外部テナントのみ)

アプリケーションを登録すると、 **User.Read** アクセス許可が割り当てられます。 ただし、外部テナントの場合、顧客ユーザーはアクセス許可自体に同意できません。 管理者は、テナント内のすべてのユーザーに代わって、このアクセス許可に同意する必要があります。

1. アプリ登録の **[概要**] ページの [**管理**] で **[API のアクセス許可**] を選択します。
2. [**テナント名&lt;&gt;管理者の同意を付与**する] を選択し、[**はい**] を選択します。
3. **[更新]** を選択し、その後、[**&lt;テナント名に付与されました&gt;**] が権限の **[状態]** に表示されていることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-single-page-app-sign-in"} -->
## クイック スタート - シングルページ アプリ (SPA) でユーザーをサインインさせ、Microsoft Graph API を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-sign-in
- Summary: Microsoft ID プラットフォームを使用して従業員または顧客をサインインさせるサンプル SPA を構成する方法を示すクイック スタート

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このクイック スタートでは、サンプルシングルページ アプリ (SPA) を使用して、Proof Key for Code Exchange (PKCE) で [承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) を使用してユーザーをサインインさせ、Microsoft Graph API を呼び出す方法を示します。 このサンプルでは、 [Microsoft 認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) を使用して認証を処理します。

::: zone pivot="workforce"

### [前提条件]

- アクティブなサブスクリプションを持つ Azure アカウント。 アカウントをまだお持ちでない場合は、 [無料でアカウントを作成してください](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 以下のいずれの Microsoft Entra ロールにも、必要なアクセス許可が含まれています。
    - アプリケーション管理者
    - アプリケーション開発者
- 従業員テナント。 既定のディレクトリを使用するか、 [新しいテナントを設定](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)できます。
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター。

## [JavaScript](#tab/javascript-workforce)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **シングルページ アプリケーション** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:3000/`
- [Node.js](https://nodejs.org/en/download/)

## [反応する](#tab/react-workforce)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **シングルページ アプリケーション** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:3000/`
- [Node.js](https://nodejs.org/en/download/)

## [角度](#tab/angular-workforce)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **シングルページ アプリケーション** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:4200/`
- [Node.js](https://nodejs.org/en/download/)

## [Blazor](#tab/blazor-workforce)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **シングルページ アプリケーション** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:5000/authentication/login-callback.`
- [.NET SDK](https://dotnet.microsoft.com/download/dotnet)

---

### サンプル アプリケーションを複製またはダウンロードする

サンプル アプリケーションを取得するには、GitHub から複製するか、.zip ファイルとしてダウンロードします。

## [JavaScript](#tab/javascript-workforce)
- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-docs-code-javascript.git
    ```
- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-docs-code-javascript/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

## [反応する](#tab/react-workforce)
- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-docs-code-javascript.git
    ```
- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-docs-code-javascript/tree/main)。 名前の長さが 260 文字未満のファイル パスに抽出します。

## [角度](#tab/angular-workforce)
- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-docs-code-javascript.git
    ```
- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-docs-code-javascript/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

## [Blazor](#tab/blazor-workforce)
- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-docs-code-dotnet.git
    ```
- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-docs-code-dotnet/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

---

### プロジェクトを構成する

## [JavaScript](#tab/javascript-workforce)
1. IDE で、サンプルを含むプロジェクト フォルダー *ms-identity-docs-code-javascript* を開きます。
2. *vanillajs-spa/App/public/authConfig.js* を開き、管理センターに記録された情報で次の値を更新します。

    ```JavaScript
    /**
     * Configuration object to be passed to MSAL instance on creation. 
     * For a full list of MSAL.js configuration parameters, visit:
     * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/configuration.md 
     */
    const msalConfig = {
        auth: {
             clientId: "Enter_the_Application_Id_Here",
             // WORKFORCE TENANT
             authority: "https://login.microsoftonline.com/Enter_the_Tenant_Info_Here", //  Replace the placeholder with your tenant info
             // EXTERNAL TENANT
             // authority: "https://Enter_the_Tenant_Subdomain_Here.ciamlogin.com/", // Replace the placeholder with your tenant subdomain
            redirectUri: '/', // You must register this URI on App Registration. Defaults to window.location.href e.g. http://localhost:3000/
            navigateToLoginRequestUrl: true, // If "true", will navigate back to the original request location before processing the auth code response.
        },
        cache: {
            cacheLocation: 'sessionStorage', // Configures cache location. "sessionStorage" is more secure, but "localStorage" gives you SSO.
            storeAuthStateInCookie: false, // set this to true if you have to support IE
        },
        system: {
            loggerOptions: {
                loggerCallback: (level, message, containsPii) => {
                    if (containsPii) {
                        return;
                    }
                    switch (level) {
                        case msal.LogLevel.Error:
                            console.error(message);
                            return;
                        case msal.LogLevel.Info:
                            console.info(message);
                            return;
                        case msal.LogLevel.Verbose:
                            console.debug(message);
                            return;
                        case msal.LogLevel.Warning:
                            console.warn(message);
                            return;
                    }
                },
            },
        },
    };
    
    /**
     * Scopes you add here will be prompted for user consent during sign-in.
     * By default, MSAL.js will add OIDC scopes (openid, profile, email) to any login request.
     * For more information about OIDC scopes, visit: 
     * https://learn.microsoft.com/en-us/entra/identity-platform/permissions-consent-overview#openid-connect-scopes
     */
    const loginRequest = {
        scopes: ["User.Read"],
    };
    
    /**
     * An optional silentRequest object can be used to achieve silent SSO
     * between applications by providing a "login_hint" property.
     */
    
    // const silentRequest = {
    //   scopes: ["openid", "profile"],
    //   loginHint: "example@domain.net"
    // };
    
    // exporting config object for jest
    if (typeof exports !== 'undefined') {
        module.exports = {
            msalConfig: msalConfig,
            loginRequest: loginRequest,
        };
    }
    ```

    - `clientId` - アプリケーションの識別子 。クライアントとも呼ばれます。 引用符で囲まれたテキストを、前に記録した **アプリケーション (クライアント) ID** 値に置き換えます。
    - `authority` - 機関は、MSAL がトークンを要求できるディレクトリを示す URL です。 *Enter\_the\_Tenant\_Info\_Here*を、先ほど記録した**ディレクトリ (テナント) ID** の値に置き換えます。
    - `redirectUri` - アプリケーションの **リダイレクト URI** 。 必要に応じて、引用符で囲まれたテキストを、前に記録したリダイレクト URI に置き換えます。

## [反応する](#tab/react-workforce)
1. IDE で、サンプルを含む ms-identity-docs-code-javascript/react-spaプロジェクト フォルダーを開きます。
2. *react-spa/src/authConfig.js* を開き、管理センターに記録された情報で次の値を更新します。

    ```JavaScript
    /*
     * Copyright (c) Microsoft Corporation. All rights reserved.
     * Licensed under the MIT License.
     */
    
    import { LogLevel } from "@azure/msal-browser";
    
    /**
     * Configuration object to be passed to MSAL instance on creation. 
     * For a full list of MSAL.js configuration parameters, visit:
     * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/configuration.md 
     */
    
    export const msalConfig = {
        auth: {
            clientId: "Enter_the_Application_Id_Here",
            authority: "https://login.microsoftonline.com/Enter_the_Tenant_Info_Here",
            redirectUri: "http://localhost:3000",
        },
        cache: {
            cacheLocation: "sessionStorage", // This configures where your cache will be stored
            storeAuthStateInCookie: false, // Set this to "true" if you are having issues on IE11 or Edge
        },
        system: {	
            loggerOptions: {	
                loggerCallback: (level, message, containsPii) => {	
                    if (containsPii) {		
                        return;		
                    }		
                    switch (level) {
                        case LogLevel.Error:
                            console.error(message);
                            return;
                        case LogLevel.Info:
                            console.info(message);
                            return;
                        case LogLevel.Verbose:
                            console.debug(message);
                            return;
                        case LogLevel.Warning:
                            console.warn(message);
                            return;
                        default:
                            return;
                    }	
                }	
            }	
        }
    };
    
    /**
     * Scopes you add here will be prompted for user consent during sign-in.
     * By default, MSAL.js will add OIDC scopes (openid, profile, email) to any login request.
     * For more information about OIDC scopes, visit: 
     * https://docs.microsoft.com/en-us/azure/active-directory/develop/v2-permissions-and-consent#openid-connect-scopes
     */
    export const loginRequest = {
        scopes: ["User.Read"]
    };
    
    /**
     * Add here the scopes to request when obtaining an access token for MS Graph API. For more information, see:
     * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/resources-and-scopes.md
     */
    export const graphConfig = {
        graphMeEndpoint: "https://graph.microsoft.com/v1.0/me",
    };
    ```

    - `clientId` - アプリケーションの識別子 。クライアントとも呼ばれます。 引用符で囲まれたテキストを、前に記録した **アプリケーション (クライアント) ID** 値に置き換えます。
    - `authority` - 機関は、MSAL がトークンを要求できるディレクトリを示す URL です。 *Enter\_the\_Tenant\_Info\_Here*を、先ほど記録した**ディレクトリ (テナント) ID** の値に置き換えます。
    - `redirectUri` - アプリケーションの **リダイレクト URI** 。 必要に応じて、引用符で囲まれたテキストを、前に記録したリダイレクト URI に置き換えます。

## [角度](#tab/angular-workforce)
1. IDE で、サンプルを含むプロジェクト フォルダー *ms-identity-docs-code-javascript/angular-spa* を開きます。
2. *angular-spa/src/app/app.module.ts* を開き、管理センターに記録されている情報で次の値を更新します。

    ```JavaScript
    // Required for Angular multi-browser support
    import { BrowserModule } from '@angular/platform-browser';
    
    // Required for Angular
    import { NgModule } from '@angular/core';
    
    // Required modules and components for this application
    import { AppRoutingModule } from './app-routing.module';
    import { AppComponent } from './app.component';
    import { ProfileComponent } from './profile/profile.component';
    import { HomeComponent } from './home/home.component';
    
    // HTTP modules required by MSAL
    import { HTTP_INTERCEPTORS, HttpClientModule } from '@angular/common/http';
    
    // Required for MSAL
    import { IPublicClientApplication, PublicClientApplication, InteractionType, BrowserCacheLocation, LogLevel } from '@azure/msal-browser';
    import { MsalGuard, MsalInterceptor, MsalBroadcastService, MsalInterceptorConfiguration, MsalModule, MsalService, MSAL_GUARD_CONFIG, MSAL_INSTANCE, MSAL_INTERCEPTOR_CONFIG, MsalGuardConfiguration, MsalRedirectComponent } from '@azure/msal-angular';
    
    const isIE = window.navigator.userAgent.indexOf('MSIE ') > -1 || window.navigator.userAgent.indexOf('Trident/') > -1;
    
    export function MSALInstanceFactory(): IPublicClientApplication {
      return new PublicClientApplication({
        auth: {
          // 'Application (client) ID' of app registration in the Microsoft Entra admin center - this value is a GUID
          clientId: "Enter_the_Application_Id_Here",
          // Full directory URL, in the form of https://login.microsoftonline.com/<tenant>
          authority: "https://login.microsoftonline.com/Enter_the_Tenant_Info_Here",
          // Must be the same redirectUri as what was provided in your app registration.
          redirectUri: "http://localhost:4200",
        },
        cache: {
          cacheLocation: BrowserCacheLocation.LocalStorage,
          storeAuthStateInCookie: isIE
        }
      });
    }
    
    // MSAL Interceptor is required to request access tokens in order to access the protected resource (Graph)
    export function MSALInterceptorConfigFactory(): MsalInterceptorConfiguration {
      const protectedResourceMap = new Map<string, Array<string>>();
      protectedResourceMap.set('https://graph.microsoft.com/v1.0/me', ['user.read']);
    
      return {
        interactionType: InteractionType.Redirect,
        protectedResourceMap
      };
    }
    
    // MSAL Guard is required to protect routes and require authentication before accessing protected routes
    export function MSALGuardConfigFactory(): MsalGuardConfiguration {
      return { 
        interactionType: InteractionType.Redirect,
        authRequest: {
          scopes: ['user.read']
        }
      };
    }
    
    // Create an NgModule that contains the routes and MSAL configurations
    @NgModule({
      declarations: [
        AppComponent,
        HomeComponent,
        ProfileComponent
      ],
      imports: [
        BrowserModule,
        AppRoutingModule,
        HttpClientModule,
        MsalModule
      ],
      providers: [
        {
          provide: HTTP_INTERCEPTORS,
          useClass: MsalInterceptor,
          multi: true
        },
        {
          provide: MSAL_INSTANCE,
          useFactory: MSALInstanceFactory
        },
        {
          provide: MSAL_GUARD_CONFIG,
          useFactory: MSALGuardConfigFactory
        },
        {
          provide: MSAL_INTERCEPTOR_CONFIG,
          useFactory: MSALInterceptorConfigFactory
        },
        MsalService,
        MsalGuard,
        MsalBroadcastService
      ],
      bootstrap: [AppComponent, MsalRedirectComponent]
    })
    export class AppModule { }
    ```

    - `clientId` - アプリケーションの識別子 。クライアントとも呼ばれます。 引用符で囲まれたテキストを、前に記録した **アプリケーション (クライアント) ID** 値に置き換えます。
    - `authority` - 機関は、MSAL がトークンを要求できるディレクトリを示す URL です。 *Enter\_the\_Tenant\_Info\_Here*を、先ほど記録した**ディレクトリ (テナント) ID** の値に置き換えます。
    - `redirectUri` - アプリケーションの **リダイレクト URI** 。 必要に応じて、引用符で囲まれたテキストを、前に記録したリダイレクト URI に置き換えます。

## [Blazor](#tab/blazor-workforce)
1. IDE で、サンプルを含むプロジェクト フォルダー *ms-identity-docs-code-dotnet/spa-blazor-wasm* を開きます。
2. *spa-blazor-wasm/wwwroot/appsettings.json* を開き、管理センターで前に記録した情報で次の値を更新します。

    ```JavaScript
    {
      "AzureAd": {
        "Authority": "https://login.microsoftonline.com/<Enter the tenant ID obtained from the Microsoft Entra admin center>",
        "ClientId": "Enter the client ID obtained from the Microsoft Entra admin center",
        "ValidateAuthority": true
      }
    }
    ```

    - `Authority` - 機関は、MSAL がトークンを要求できるディレクトリを示す URL です。 *Enter\_the\_Tenant\_Info\_Here*を、先ほど記録した**ディレクトリ (テナント) ID** の値に置き換えます。
    - `ClientId` - アプリケーションの識別子 。クライアントとも呼ばれます。 引用符で囲まれたテキストを、前に記録した **アプリケーション (クライアント) ID** 値に置き換えます。

---

### アプリケーションを実行してサインインしてサインアウトする

## [JavaScript](#tab/javascript-workforce)
Node.js を使用して Web サーバーでプロジェクトを実行します。

1. サーバーを起動するには、プロジェクト ディレクトリ内から次のコマンドを実行します。

    ```console
    cd vanillajs-spa/App
    npm install
    npm start
    ```
2. ターミナルに表示される `https` URL (`https://localhost:3000`など) をコピーし、ブラウザーに貼り付けます。 プライベートまたはシークレット のブラウザー セッションを使用することをお勧めします。
3. 手順に従い、Microsoft アカウントでサインインするために必要な詳細を入力します。 ワンタイム パスコードを送信できるように、メール アドレスが要求されます。 メッセージが表示されたら、コードを入力します。
4. アプリケーションは、アクセス権を付与したデータへのアクセスを維持し、サインインしてプロファイルを読み取るアクセス許可を要求します。 [ **承諾]** を選択します。 次のスクリーンショットは、アプリケーションにサインインし、Microsoft Graph API からプロファイルの詳細にアクセスしたことを示しています。

    [Image: API 呼び出しの結果を示す JavaScript アプリのスクリーンショット。]

## [反応する](#tab/react-workforce)
Node.js を使用して Web サーバーでプロジェクトを実行します。

1. サーバーを起動するには、プロジェクト ディレクトリ内から次のコマンドを実行します。

    ```console
    cd react-spa
    npm install
    npm start
    ```
2. ターミナルに表示される `https` URL (`https://localhost:3000`など) をコピーし、ブラウザーに貼り付けます。 プライベートまたはシークレット のブラウザー セッションを使用することをお勧めします。
3. 手順に従い、Microsoft アカウントでサインインするために必要な詳細を入力します。 1 回限りパスコードを送信できるように、電子メール アドレスが要求されます。 メッセージが表示されたら、コードを入力します。
4. アプリケーションは、アクセス権を付与したデータへのアクセスを維持し、サインインしてプロファイルを読み取るアクセス許可を要求します。 [ **承諾]** を選択します。 次のスクリーンショットは、アプリケーションにサインインし、Microsoft Graph API からプロファイルの詳細にアクセスしたことを示しています。

    [Image: API 呼び出しの結果を示す JavaScript アプリのスクリーンショット。]

## [角度](#tab/angular-workforce)
Node.js を使用して Web サーバーでプロジェクトを実行します。

1. サーバーを起動するには、プロジェクト ディレクトリ内から次のコマンドを実行します。

    ```console
    cd angular-spa
    npm install
    npm start
    ```
2. ターミナルに表示される `https` URL ( `https://localhost:4200`など) をコピーし、ブラウザーのアドレス バーに貼り付けます。 プライベートまたはシークレット のブラウザー セッションを使用することをお勧めします。
3. 手順に従い、Microsoft アカウントでサインインするために必要な詳細を入力します。 ワンタイム パスコードを送信できるように、メール アドレスが要求されます。 メッセージが表示されたら、コードを入力します。
4. アプリケーションは、アクセス権を付与したデータへのアクセスを維持し、サインインしてプロファイルを読み取るアクセス許可を要求します。 [ **承諾]** を選択します。 次のスクリーンショットは、アプリケーションにサインインし、Microsoft Graph API からプロファイルの詳細にアクセスしたことを示しています。

    [Image: API 呼び出しの結果を示す JavaScript アプリのスクリーンショット。]

## [Blazor](#tab/blazor-workforce)
dotnet を使用して Web サーバーでプロジェクトを実行します。

1. サーバーを起動するには、プロジェクト ディレクトリ内から次のコマンドを実行します。

    ```console
    cd spa-blazor-wasm
    dotnet workload install wasm-tools
    dotnet run
    ```
2. ターミナルに表示される `http` URL (`http://localhost:5000`など) をコピーし、ブラウザーに貼り付けます。 プライベートまたはシークレット のブラウザー セッションを使用することをお勧めします。
3. 手順に従い、Microsoft アカウントでサインインするために必要な詳細を入力します。 ワンタイム パスコードを送信できるように、メール アドレスが要求されます。 メッセージが表示されたら、コードを入力します。
4. アプリケーションは、アクセス権を付与したデータへのアクセスを維持し、サインインしてプロファイルを読み取るアクセス許可を要求します。 [ **承諾]** を選択します。 次のスクリーンショットは、アプリケーションにサインインし、Microsoft Graph API からプロファイルの詳細にアクセスしたことを示しています。

    [Image: API 呼び出しの結果を示す Blazor WASM SPA アプリのスクリーンショット。]

---

::: zone-end

::: zone pivot="external"

### [前提条件]

- アクティブなサブスクリプションを持つ Azure アカウント。 アカウントをまだお持ちでない場合は、 [無料でアカウントを作成してください](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 以下のいずれの Microsoft Entra ロールにも、必要なアクセス許可が含まれています。
    - アプリケーション管理者
    - アプリケーション開発者
- 外部テナント。 作成するには、次の方法から選択します。
    - [Microsoft Entra 外部 ID 拡張機能](https://aka.ms/ciamvscode/samples/marketplace)を使用して、Visual Studio Code で外部テナントを直接設定します。 *(おすすめ)*
    - Microsoft Entra 管理センターで[新しい外部テナントを作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal)します。
- ユーザーの流れ。 詳細については、 [外部テナント内のアプリのセルフサービス サインアップ ユーザー フローを作成する方法](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)に関するページを参照してください。 このユーザー フローは、複数のアプリケーションに使用できます。
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター。

## [JavaScript](#tab/javascript-external)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **シングルページ アプリケーション** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:3000/`
- [アプリケーションをユーザー フローに追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)
- [Node.js](https://nodejs.org/en/download/)

## [反応する](#tab/react-external)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **シングルページ アプリケーション** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:3000/`
- [アプリケーションをユーザー フローに追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)
- [Node.js](https://nodejs.org/en/download/)

## [角度](#tab/angular-external)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **シングルページ アプリケーション** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:4200/`
- [アプリケーションをユーザー フローに追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)
- [Node.js](https://nodejs.org/en/download/)

---

### サンプル SPA を複製またはダウンロードする

サンプル アプリケーションを取得するには、GitHub から複製するか、.zip ファイルとしてダウンロードします。

## [JavaScript](#tab/javascript-external)
- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial.git
    ```
- [サンプルをダウンロードします](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

## [反応する](#tab/react-external)
- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial.git
    ```
- [サンプルをダウンロードします](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

## [角度](#tab/angular-external)
- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial.git
    ```
- [サンプルをダウンロードします](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

---

### サンプル SPA を構成する

## [JavaScript](#tab/javascript-external)
1. `App/public/authConfig.js`開き、次の値を Microsoft Entra 管理センターから取得した値に置き換えます。

    - `Enter_the_Application_Id_Here` を、前に登録したアプリのアプリケーション (クライアント) ID に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。
2. ファイルを保存します。

## [反応する](#tab/react-external)
1. `SPA\src\authConfig.js`開き、次の値を Microsoft Entra 管理センターから取得した値に置き換えます。

    - `Enter_the_Application_Id_Here` を、前に登録したアプリのアプリケーション (クライアント) ID に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。
2. ファイルを保存します。

## [角度](#tab/angular-external)
1. `SPA/src/app/auth-config.ts`開き、次の値を Microsoft Entra 管理センターから取得した値に置き換えます。

    - `Enter_the_Application_Id_Here` を、前に登録したアプリのアプリケーション (クライアント) ID に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。
2. ファイルを保存します。

---

### プロジェクトを実行してサインインする

## [JavaScript](#tab/javascript-external)
1. サーバーを起動するには、プロジェクト ディレクトリ内から次のコマンドを実行します。

    ```console
    cd 1-Authentication\0-sign-in-vanillajs\App
    npm install
    npm start
    ```
2. ターミナルに表示される `https` URL (`https://localhost:3000`など) をコピーし、ブラウザーに貼り付けます。 プライベートまたはシークレット のブラウザー セッションを使用することをお勧めします。
3. テナントに登録されているアカウントでサインインします。
4. 次のスクリーンショットは、アプリケーションにサインインし、Microsoft Graph API からプロファイルの詳細にアクセスしたことを示しています。

    [Image: API 呼び出しの結果を示す JavaScript アプリのスクリーンショット。]

## [反応する](#tab/react-external)
1. サーバーを起動するには、プロジェクト ディレクトリ内から次のコマンドを実行します。

    ```console
    cd 1-Authentication\1-sign-in-react\SPA
    npm install
    npm start
    ```
2. ターミナルに表示される `https` URL (`https://localhost:3000`など) をコピーし、ブラウザーに貼り付けます。 プライベートまたはシークレット のブラウザー セッションを使用することをお勧めします。
3. 外部テナントに登録されているアカウントでサインインします。
4. 次のスクリーンショットは、アプリケーションにサインインし、Microsoft Graph API からプロファイルの詳細にアクセスしたことを示しています。

## [角度](#tab/angular-external)
1. サーバーを起動するには、プロジェクト ディレクトリ内から次のコマンドを実行します。

    ```console
    cd 1-Authentication\2-sign-in-angular\SPA
    npm install
    npm start
    ```
2. ターミナルに表示される `https` URL (`https://localhost:4200`など) をコピーし、ブラウザーに貼り付けます。 プライベートまたはシークレット のブラウザー セッションを使用することをお勧めします。
3. 外部テナントに登録されているアカウントでサインインします。
4. 次のスクリーンショットは、アプリケーションにサインインし、Microsoft Graph API からプロファイルの詳細にアクセスしたことを示しています。

    [Image: API 呼び出しの結果を示す JavaScript アプリのスクリーンショット。]

---

::: zone-end

### アプリケーションからサインアウトする

1. ページの **[サインアウト** ] ボタンを見つけて選択します。
2. サインアウト元のアカウントを選択するように求められます。 サインインに使用したアカウントを選択します。

サインアウトしたことを示すメッセージが表示されます。ブラウザー ウィンドウを閉じることができるようになりました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-v2-windows-desktop"} -->
## クイック スタート: Windows デスクトップ アプリケーションでユーザーをサインインさせ、Microsoft Graph を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-v2-windows-desktop
- Summary: このクイック スタートでは、Windows Presentation Foundation (WPF) アプリがアクセス トークンを取得し、Microsoft ID プラットフォームによって保護された API を呼び出す方法について説明します。

ようこそ。 ご要望のページを表示できません。 問題の修正に取り組んでいますが、次のリンクから目的の記事にアクセスできるかお試しください。

>
> [クイック スタート: Windows デスクトップ アプリでユーザーをサインインさせ、Microsoft Graph を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-desktop-app-wpf-sign-in)

ご不便をおかけして申し訳ありませんが、問題が解決するまで今しばらくお待ちください。

このクイック スタートでは、Windows Presentation Foundation (WPF) アプリケーションがユーザーをサインインさせ、Microsoft Graph API を呼び出すアクセス トークンを取得する方法を示すコード サンプルをダウンロードして実行します。

図については、「このサンプルのしくみ」を参照してください。

##### 手順 1:Azure portal でのアプリケーションの構成

このクイックスタートのコード サンプルを機能させるには、と`https://login.microsoftonline.com/common/oauth2/nativeclient`の`ms-appx-web://microsoft.aad.brokerplugin/{client_id}`追加します。

[Image: 構成済み] アプリケーションはこれらの属性で構成されています。

##### 手順 2:Visual Studio プロジェクトをダウンロードする

Visual Studio 2019 を使用してプロジェクトを実行します。

ヒント

Windows におけるパスの長さの制限に起因したエラーを防ぐため、ドライブのルートに近いディレクトリをアーカイブの展開先またはリポジトリのクローン先とすることをお勧めします。

##### 手順 3:アプリが構成され、実行準備ができる

アプリのプロパティの値を使用してプロジェクトを構成したら、実行する準備は完了です。

注

`Enter_the_Supported_Account_Info_Here`

### 詳細情報

#### このサンプルのしくみ

[Image: このクイック スタートで生成されたサンプル アプリの動作の紹介]

#### MSAL.NET

MSAL ([Microsoft.Identity.Client](https://www.nuget.org/packages/Microsoft.Identity.Client)) は、ユーザーのサインインと、Microsoft ID プラットフォームによって保護された API へのアクセスに使用されるトークンの要求に使用されるライブラリです。 MSAL は、Visual Studio の "**パッケージ マネージャー コンソール**" で次のコマンドを実行してインストールできます。

```powershell
Install-Package Microsoft.Identity.Client -IncludePrerelease
```

#### MSAL の初期化

MSAL への参照を追加するには、次のコードを追加します。

```csharp
using Microsoft.Identity.Client;
```

続いて、次のコードを使用して MSAL を初期化します。

```csharp
IPublicClientApplication publicClientApp = PublicClientApplicationBuilder.Create(ClientId)
                .WithRedirectUri("https://login.microsoftonline.com/common/oauth2/nativeclient")
                .WithAuthority(AzureCloudInstance.AzurePublic, Tenant)
                .Build();
```

| 場所は: | 説明 |
| --- | --- |
| `ClientId` | Azure portal に登録されているアプリケーションの "**アプリケーション (クライアント) ID**"。 この値は、Azure portal のアプリの **[概要]** ページで確認できます。 |

#### トークンの要求

MSAL には、トークンを取得するための 2 つの方法 ( `AcquireTokenInteractive` と `AcquireTokenSilent`) があります。

##### ユーザー トークンを対話形式で取得する

状況によっては、ユーザーが資格情報を検証したり同意したりするために、ポップアップ ウィンドウを介して Microsoft ID プラットフォームとやり取りする必要があります。 いくつかの例を次に示します。

- ユーザーが初めてアプリケーションにサインインした場合
- パスワードの有効期限が切れているため、ユーザーが資格情報を再入力する必要がある場合
- アプリケーションが、ユーザーが同意する必要があるリソースへのアクセスを要求している場合
- 2 要素認証が必須である場合

```csharp
authResult = await App.PublicClientApp.AcquireTokenInteractive(_scopes)
                                      .ExecuteAsync();
```

| 場所は: | 説明 |
| --- | --- |
| `_scopes` | 要求するスコープを含む (Microsoft Graph 用の `{ "user.read" }` またはカスタム Web API 用の `{ "api://<Application ID>/access_as_user" }` など) |

##### ユーザートークンを静かに取得する

リソースにアクセスする必要があるたびに、ユーザーに資格情報の検証を要求する必要はありません。 ほとんどの場合、ユーザーの操作なしでトークンの取得と更新を行う必要があります。 `AcquireTokenSilent` メソッドを使用すると、最初の`AcquireTokenInteractive`メソッドの後に、保護されたリソースにアクセスするためのトークンを取得できます。

```csharp
var accounts = await App.PublicClientApp.GetAccountsAsync();
var firstAccount = accounts.FirstOrDefault();
authResult = await App.PublicClientApp.AcquireTokenSilent(scopes, firstAccount)
                                      .ExecuteAsync();
```

| 場所は: | 説明 |
| --- | --- |
| `scopes` | 要求するスコープを含む (Microsoft Graph 用の `{ "user.read" }` またはカスタム Web API 用の `{ "api://<Application ID>/access_as_user" }` など) |
| `firstAccount` | キャッシュ内の最初のユーザーを指定します (MSAL は 1 つのアプリで複数のユーザーをサポートします)。 |

### ヘルプとサポート

ヘルプが必要な場合、問題を報告したい場合、またはサポート オプションについて知りたい場合は、「 [開発者向けのヘルプとサポート](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-support-help-options)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-web-api-dotnet-protect-app"} -->
## クイック スタート: Microsoft ID プラットフォームによって保護されている Web API を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-api-dotnet-protect-app
- Summary: このクイック スタートでは、承認に Microsoft ID プラットフォームを使用して ASP.NET Web API を保護する方法を示すコード サンプルをダウンロードして変更します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このクイック スタートでは、サンプル Web アプリを使用して、Microsoft ID プラットフォームを使用して ASP.NET Web API を保護する方法について説明します。 このサンプルでは、 [Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) を使用して認証と承認を処理します。

### [前提条件]

- アクティブなサブスクリプションを持つ Azure アカウント。 [アカウントを無料で作成します](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- [Microsoft Entra 管理センター](https://entra.microsoft.com)で新しいアプリを登録し、アプリ**の [概要**] ページからその識別子を記録します。 詳細については、「 [アプリケーションの登録」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)参照してください。
    - **名前**: *NewWebAPI1*
    - **サポートされているアカウントの種類**: *この組織のディレクトリ内のアカウントのみ (シングル テナント)*

## [ASP.NET](#tab/aspnet)
- Visual Studio 2022。 [Visual Studio を無料でダウンロードします](https://www.visualstudio.com/downloads/)。

## [ASP.NET Core](#tab/aspnet-core)
- [Visual Studio Code](https://code.visualstudio.com/download)

---

### API を公開する

API が登録されると、API がクライアント アプリケーションに公開するスコープを定義することで、そのアクセス許可を構成することができます。 クライアント アプリケーションは、アクセス トークンとその要求を保護された Web API に渡すことで、操作を実行するためのアクセス許可を要求します。 そして Web API は、受け取ったアクセス トークンに必要なスコープが含まれている場合のみ、要求された操作を実行します。

## [ASP.NET](#tab/aspnet)
1. [**管理**] で、[**API の公開**] を選択&gt;**スコープを追加します**。 `api://{clientId}` を選択して、提案されたアプリケーション ID URI () を受け入れ、次の情報を入力します。

    1. **[スコープ名]** に「`access_as_user`」と入力します。
    2. [ **同意できるユーザー**] で、[ **管理者とユーザー** ] オプションが選択されていることを確認します。
    3. [ **管理者の同意の表示名** ] ボックスに「 `Access TodoListService as a user`」と入力します。
    4. [ **管理者の同意の説明** ] ボックスに「 `Accesses the TodoListService web API as a user`」と入力します。
    5. [ **ユーザーの同意の表示名** ] ボックスに「 `Access TodoListService as a user`」と入力します。
    6. [ **ユーザーの同意の説明** ] ボックスに「 `Accesses the TodoListService web API as a user`」と入力します。
    7. **[状態]** の場合は、**[有効]**のままにします。
2. [ **スコープの追加] を選択します**。

## [ASP.NET Core](#tab/aspnet-core)
#### 委任されたアクセス許可 (スコープ) を追加する

API は、クライアント アプリがユーザーのアクセス トークンを正常に取得するために、少なくとも 1 つのスコープ ( [委任されたアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)とも呼ばれます) を発行する必要があります。 スコープを発行するには、次の手順に従います。

1. [ **アプリの登録** ] ページで、作成した API アプリケーション (*ciam-ToDoList-api*) を選択して **[概要** ] ページを開きます。
2. [ **管理**] で、[ **API の公開**] を選択します。
3. ページの上部にある [ **アプリケーション ID URI**] の横にある **[追加** ] リンクを選択して、このアプリに対して一意の URI を生成します。
4. 提案されたアプリケーション ID URI ( `api://{clientId}`など) を受け入れ、[ **保存]** を選択します。 Web アプリケーションで Web API のアクセス トークンを要求すると、API に対して定義する各スコープのプレフィックスとしてこの URI が追加されます。
5. **この API で定義されているスコープで**、[**スコープの追加]** を選択します。
6. API への読み取りアクセスを定義する次の値を入力し、[ **スコープの追加]** を選択して変更を保存します。

    | プロパティ | 価値 |
    | --- | --- |
    | スコープ名 | *ToDoList.Read* |
    | 誰が同意できるか | **管理者のみ** |
    | 管理者の同意の表示名 | *'TodoListApi' を使用してユーザーの ToDo リストを読み取る* |
    | 管理者の同意の説明 | *アプリが 'TodoListApi' を使用してユーザーの ToDo リストを読み取*れるようにします。 |
    | 状態 | **有効** |
7. もう一度 [ **スコープの追加]** を選択し、API への読み取りと書き込みのアクセス スコープを定義する次の値を入力します。 [ **スコープの追加]** を選択して変更を保存します。

    | プロパティ | 価値 |
    | --- | --- |
    | スコープ名 | *ToDoList.ReadWrite* |
    | 誰が同意できるか | **管理者のみ** |
    | 管理者の同意の表示名 | *'ToDoListApi' を使用したユーザーの ToDo リストの読み取りと書き込み* |
    | 管理者の同意の説明 | *アプリが 'ToDoListApi' を使用してユーザーの ToDo リストの読み取りと書き込みを行えるようにする* |
    | 状態 | **有効** |

Web API [のアクセス許可を発行するときの最小特権の原則](https://learn.microsoft.com/ja-jp/security/zero-trust/develop/protected-api-example) の詳細について説明します。

#### アプリケーションのアクセス許可 (アプリ ロール) を追加する

API は、クライアント アプリがアクセス トークンをそれ自体として取得するために、アプリケーションに対して少なくとも 1 つのアプリ ロール ( [アプリケーションアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)とも呼ばれます) を発行する必要があります。 アプリケーションのアクセス許可は、クライアント アプリケーションが自身として正常に認証できるようにして、ユーザーをサインインさせる必要がないようにする場合に、API が発行するアクセス許可の種類です。 アプリケーションのアクセス許可を発行するには、次の手順に従います。

1. [ **アプリの登録** ] ページで、作成したアプリケーション ( *ciam-ToDoList-api* など) を選択して **[概要** ] ページを開きます。
2. [ **管理**] で、[ **アプリ ロール**] を選択します。
3. [ **アプリ ロールの作成**] を選択し、次の値を入力し、[ **適用** ] を選択して変更を保存します。

    | プロパティ | 価値 |
    | --- | --- |
    | 表示名 | *ToDoList.Read.All* |
    | Allowed member types (許可されるメンバーの種類) | **アプリケーション** |
    | 価値 | *ToDoList.Read.All* |
    | 説明 | *アプリが 'TodoListApi' を使用してすべてのユーザーの ToDo リストを読み取れるようにする* |
    | このアプリ ロールを有効にしますか? | オンのままにする |
4. [ **アプリ ロールの作成** ] をもう一度選択し、2 つ目のアプリ ロールに次の値を入力し、[ **適用** ] を選択して変更を保存します。

    | プロパティ | 価値 |
    | --- | --- |
    | 表示名 | *ToDoList.ReadWrite.All* |
    | Allowed member types (許可されるメンバーの種類) | **アプリケーション** |
    | 価値 | *ToDoList.ReadWrite.All* |
    | 説明 | *アプリで 'ToDoListApi' を使用して、すべてのユーザーの ToDo リストの読み取りと書き込みを許可する* |
    | このアプリ ロールを有効にしますか? | オンのままにする |

[Image: API にスコープを追加するときのフィールド値を示すスクリーンショット。]

---

### サンプル アプリケーションを複製またはダウンロードする

サンプル アプリケーションを取得するには、GitHub から複製するか、 *.zip* ファイルとしてダウンロードします。

## [ASP.NET](#tab/aspnet)
```console
git clone https://github.com/AzureADQuickStarts/AppModelv2-NativeClient-DotNet.git
```

- [ZIP ファイルとしてダウンロードします](https://github.com/AzureADQuickStarts/AppModelv2-NativeClient-DotNet/archive/complete.zip)。

ヒント

Windows におけるパスの長さの制限に起因したエラーを防ぐため、ドライブのルートに近いディレクトリをアーカイブの展開先またはリポジトリのクローン先とすることをお勧めします。

## [ASP.NET Core](#tab/aspnet-core)
```console
git clone https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial.git
```

- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

---

### サンプル アプリケーションを構成する

登録済みの Web API と一致するようにコード サンプルを構成します。

## [ASP.NET](#tab/aspnet)
1. Visual Studio でソリューションを開き、TodoListService プロジェクトのルートにある *appsettings.json* ファイルを開きます。
2. `Enter_the_Application_Id_here` および  の両方のプロパティで、`ClientID` の値を`Audience`ポータルで登録したアプリケーションのクライアント ID (アプリケーション ID) に置き換えます。

#### 新しいスコープを app.config ファイルに追加する

TodoListClient *app.config* ファイルに新しいスコープを追加するには、次の手順に従います。

1. TodoListClient プロジェクトのルート フォルダーで、 *app.config* ファイルを開きます。
2. `TodoListServiceScope` パラメーターで TodoListService プロジェクトに登録したアプリケーションのアプリケーション ID を貼り付け、`{Enter the Application ID of your TodoListService from the app registration portal}` 文字列を置き換えます。

注

アプリケーション ID の形式が `api://{TodoListService-Application-ID}/access_as_user` になっていることを確認してください (`{TodoListService-Application-ID}` は TodoListService アプリのアプリケーション ID を表す GUID です)。

### Web アプリを登録する (TodoListClient)

Microsoft Entra 管理センターの **アプリ登録** で TodoListClient アプリを登録し、TodoListClient プロジェクトでコードを構成します。 クライアントとサーバーが同じアプリケーションと見なされる場合は、手順 2 で登録したアプリケーションを再利用できます。 ユーザーが個人用 Microsoft アカウントでサインインできるようにするには、同じアプリケーションを使用します。

#### アプリを登録する

TodoListClient アプリを登録するには、これらの手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. **Entra ID**&gt;**App registrations** に移動し、[**新規登録**] を選択します。
3. [ **新しい登録**] を選択します。
4. [ **アプリケーションの登録] ページ** が開いたら、アプリケーションの登録情報を入力します。

    1. [ **名前** ] セクションに、アプリのユーザーに表示されるわかりやすいアプリケーション名 ( **NativeClient-DotNet-TodoListClient** など) を入力します。
    2. **[サポートされているアカウントの種類**] で、**任意の組織ディレクトリの [アカウント**] を選択します。
    3. [ **登録** ] を選択してアプリケーションを作成します。

    注

    TodoListClient プロジェクト *app.config* ファイルでは、 `ida:Tenant` の既定値は `common` に設定されます。 指定できる値は次のとおりです。

    - `common`: 職場または学校のアカウントまたは個人の Microsoft アカウントを使用してサインインできます (前の手順 **で任意の組織のディレクトリで [アカウント]** を選択したため)。
    - `organizations`:職場または学校アカウントを使用してサインインできます。
    - `consumers`:Microsoft の個人用アカウントを使用してのみサインインできます。
5. アプリの **[概要** ] ページで [ **認証**] を選択し、次の手順を実行してプラットフォームを追加します。

    1. [ **プラットフォームの構成**] で、[ **プラットフォームの追加] ボタンを** 選択します。
    2. **モバイル アプリケーションとデスクトップ アプリケーションの場合は**、[**モバイル アプリケーションとデスクトップ アプリケーション**] を選択します。
    3. **[リダイレクト URI] で**、[`https://login.microsoftonline.com/common/oauth2/nativeclient`] チェック ボックスをオンにします。
    4. **構成**を選択します。
6. **API のアクセス許可**を選択し、次の手順を実行してアクセス許可を追加します。

    1. [ **アクセス許可の追加] ボタンを** 選択します。
    2. [ **マイ API** ] タブを選択します。
    3. API の一覧で、 **AppModelv2-NativeClient-DotNet-TodoListService API** または Web API に入力した名前を選択します。
    4. まだ選択されていない場合は、[ **access\_as\_user** アクセス許可] チェック ボックスをオンにします。 必要に応じて検索ボックスを使用します。
    5. [ **アクセス許可の追加]** ボタンを選択します。

#### プロジェクトを構成する

*app.config* ファイルにアプリケーション ID を追加して、TodoListClient プロジェクトを構成します。

1. **アプリ登録**ポータルの **[概要**] ページで、**アプリケーション (クライアント) ID** の値をコピーします。
2. TodoListClient プロジェクトのルート フォルダーから  *、app.config* ファイルを開き、 `ida:ClientId` パラメーターにアプリケーション ID の値を貼り付けます。

## [ASP.NET Core](#tab/aspnet-core)
1. IDE で、サンプルを含むプロジェクト フォルダー *ms-identity-ciam-dotnet-tutorial/2-Authorization/3-call-own-api-dotnet-core-daemon/ToDoListAPI* を開きます。
2. 次のコード スニペットを含む `appsettings.json` ファイルを開きます。

    ```json
    {
      "AzureAd": {
        "Instance": "Enter_the_Authority_URL_Here", //For external tenants, use instance in the form of "https://Enter_the_Tenant_Subdomain_Here.ciamlogin.com/"
        "TenantId": "Enter_the_Tenant_Id_Here",
        "ClientId": "Enter_the_Application_Id_Here",
        "Scopes": {
          "Read": ["ToDoList.Read", "ToDoList.ReadWrite"],
          "Write": ["ToDoList.ReadWrite"]
        },
        "AppPermissions": {
          "Read": ["ToDoList.Read.All", "ToDoList.ReadWrite.All"],
          "Write": ["ToDoList.ReadWrite.All"]
        }
      },
      "Logging": {...},
      "AllowedHosts": "*"
    }
    ```

    次の値を見つけます。

    - `ClientId` - アプリケーションの識別子 。クライアントとも呼ばれます。 引用符で囲まれた`value`テキストを、登録済みアプリケーションの **[概要**] ページから先ほど記録したアプリケーション **(クライアント) ID** に置き換えます。
    - `TenantId` - アプリケーションが登録されているテナントの識別子。 引用符で囲まれた`value`テキストを、登録済みアプリケーションの **[概要**] ページから前に記録した**ディレクトリ (テナント) ID** 値に置き換えます。
    - `Instance` - Microsoft 認証ライブラリ (MSAL) がトークンを要求できるディレクトリを指定します。 シナリオに応じて、 `Enter_the_Authority_URL_Here`を次のいずれかの値に置き換えます。
        - 従業員テナントの場合は、インスタンスとして `https://login.microsoftonline.com/` を使用します。
        - 外部テナントの場合は、次の形式で機関 URL を追加します。 `https://<Enter_the_Tenant_Subdomain_Here>.ciamlogin.com/`

---

### サンプル アプリケーションの実行

## [ASP.NET](#tab/aspnet)
両方のプロジェクトを開始します。 Visual Studio ユーザーの場合は次のとおりです。

1. Visual Studio ソリューションを右クリックし、[**プロパティ**] を選択します
2. **[共通プロパティ] で**、[**スタートアップ プロジェクト**] を選択し、[**複数のスタートアップ プロジェクト**] を選択します。
3. 両方のプロジェクトで、アクションとして **[開始** ] を選択します
4. 上向きの矢印を使用して TodoListService サービスを一覧の最初の位置に移動し、最初に開始されるようにします。

TodoListClient プロジェクトにサインインして実行します。

1. F5 キーを押して、プロジェクトを開始します。 サービスのページと、デスクトップ アプリケーションが開きます。
2. TodoListClient の右上にある [ **サインイン**] を選択し、アプリケーションの登録に使用したのと同じ資格情報でサインインするか、同じディレクトリ内のユーザーとしてサインインします。

    初めてサインインする場合は、TodoListService Web API に同意するように求められることがあります。

    TodoListService Web API にアクセスして *To-Do リストを* 操作するために、サインインは *access\_as\_user* スコープへのアクセス トークンも要求します。

### クライアント アプリケーションを事前承認する

Web API にアクセスするクライアント アプリケーションを事前承認することで、他のディレクトリのユーザーに Web API へのアクセスを許可することができます。 これを行うには、クライアント アプリから Web API の事前認証されたアプリケーションの一覧にアプリケーション ID を追加します。 事前認証されたクライアントを追加することで、ユーザーは同意を得ることなく Web API にアクセスできるようになります。

1. **アプリ登録**ポータルで、TodoListService アプリのプロパティを開きます。
2. [ **API の公開** ] セクションの [ **承認されたクライアント アプリケーション**] で、[ **クライアント アプリケーションの追加]** を選択します。
3. [ **クライアント ID** ] ボックスに、TodoListClient アプリのアプリケーション ID を貼り付けます。
4. [ **承認されたスコープ** ] セクションで、 `api://<Application ID>/access_as_user` Web API のスコープを選択します。
5. [ **アプリケーションの追加] を選択します**。

#### プロジェクトの実行

1. F5 キーを押してプロジェクトを実行します。 TodoListClient アプリが開きます。
2. 右上にある [ **サインイン**] を選択し、個人の Microsoft アカウント ( *live.com* 、 *hotmail.com* アカウント、職場または学校アカウントなど) を使用してサインインします。

### 省略可能:サインイン アクセスを特定のユーザーに制限する

既定では、 *outlook.com* アカウントや *live.com* アカウント、Microsoft Entra ID と統合されている組織の職場または学校アカウントなどの個人アカウントは、トークンを要求して Web API にアクセスできます。

アプリケーションにサインインできるユーザーを指定するには、`TenantId` ファイルの  プロパティを変更します。

## [ASP.NET Core](#tab/aspnet-core)
1. Web API プロジェクト ディレクトリのルートから次のコマンドを実行して、アプリを起動します。

    ```bash
    dotnet run
    ```
2. すべてが正常に機能した場合、ターミナルには次のような出力が表示されます。

    ```bash
     Building...
         info: Microsoft.Hosting.Lifetime[14]
               Now listening on: https://localhost:{port}
         info: Microsoft.Hosting.Lifetime[0]
               Application started. Press Ctrl+C to shut down.
         info: Microsoft.Hosting.Lifetime[0]
               Hosting environment: Development
    ...
    ```

    ポート番号を `https://localhost:{port}` URL に記録します。
3. エンドポイントが保護されていることを確認するには、次の cURL コマンドのベース URL を、前の手順で受信した URL と一致するように更新し、コマンドを実行します。

    ```bash
    curl -k -X GET https://localhost:<your-api-port>/api/todolist -w "%{http_code}\n"
    ```

    想定される応答は 401 Unauthorized です。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-web-app-node-sign-in-call-api"} -->
## クイック スタート - サンプル Nodejs Web アプリから Web API を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-node-sign-in-call-api
- Summary: Node.js Web アプリのコード サンプルを構成して、ユーザーをサインインさせ、外部テナントで API を呼び出す方法について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このクイック スタートでは、ユーザーをサインインさせ、外部テナントの Node.js Web アプリケーションから Web API を呼び出す方法について説明します。 サンプル アプリケーションは.NET API を呼び出します。 サンプル Web アプリケーションでは、Node 用の [Microsoft Authentication Library (MSAL)](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) を使用して認証を処理します。

### [前提条件]

- 「[クイック スタート: サンプル Web アプリでユーザーをサインインする」](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-sign-in?pivots=external&tabs=node-external) 記事の手順と前提条件を完了します。 この記事では、サンプルの Node.js Web アプリを使用してユーザーにサインインする方法について説明します。
- 外部テナント。 作成するには、次の方法から選択します。
    - (推奨)[Microsoft Entra External ID 拡張機能](https://aka.ms/ciamvscode/samples/marketplace) を使用して、Visual Studio Code で外部テナントを直接設定します。
    - [Microsoft Entra 管理センターで新しい外部テナント](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal) を作成します。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*で、Web API 用の新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコードエディター。
- [Node.js](https://nodejs.org)。
- [.NET 7.0](https://dotnet.microsoft.com/learn/dotnet/hello-world-tutorial/install) 以降。

### API のスコープとロールを構成する

Web API を登録することで、クライアント アプリケーションが Web API へのアクセスを要求できるアクセス許可を定義するように API スコープを構成する必要があります。 さらに、ユーザーまたはアプリケーションで使用できるロールを指定するようにアプリ ロールを設定し、Web API を呼び出せるようにするために必要な API アクセス許可を Web アプリに付与する必要があります。

#### API スコープを構成する

クライアント アプリがユーザーのアクセス トークンを正常に取得するために、API は少なくとも 1 つのスコープ ([委任されたアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)とも呼ばれます) を発行する必要があります。 スコープを発行するには、次の手順に従います。

1. **[アプリの登録]** ページで、作成した API アプリケーション (*ciam-ToDoList-api*) を選択して **[概要]** ページを開きます。
2. **[管理]** の **[API の公開]** を選択します。
3. ページ上部の **[アプリケーション ID URI]** の横にある **[追加]** リンクを選択して、このアプリに一意の URI を生成します。
4. 提案されたアプリケーション ID URI (`api://{clientId}` など) を受け入れ、**[保存]** を選択します。 Web アプリケーションで Web API のアクセス トークンを要求すると、API に対して定義する各スコープのプレフィックスとしてこの URI が追加されます。
5. **[この API で定義されるスコープ]** で、 **[スコープの追加]** を選択します。
6. API への読み取りアクセスを定義する次の値を入力した後に、**[スコープの追加]** を選択して変更を保存します。

    | プロパティ | 価値 |
    | --- | --- |
    | スコープ名 | *ToDoList.Read* |
    | 誰が同意できるか | **管理者のみ** |
    | 管理者の同意の表示名 | *'TodoListApi' を使用してユーザーの ToDo リストを読み取る* |
    | 管理者の同意の説明 | *'TodoListApi' を使用して、アプリがユーザーの ToDo リストを読み取ることを許可します*。 |
    | 状態 | **有効** |
7. もう一度 **[スコープの追加]** を選択し、API への読み取りおよび書き込みアクセスを定義する次の値を入力します。 **[スコープの追加]** を選択して変更を保存します。

    | プロパティ | 価値 |
    | --- | --- |
    | スコープ名 | *ToDoList.ReadWrite* |
    | 誰が同意できるか | **管理者のみ** |
    | 管理者の同意の表示名 | *'ToDoListApi' を使用した、ユーザーの ToDo リストの読み取りと書き込み* |
    | 管理者の同意の説明 | *'ToDoListApi' を使用して、アプリからユーザーの ToDo リストを読み書きできるようにする* |
    | 状態 | **有効** |

Web API の[アクセス許可を発行するときの最小限の特権の原則](https://learn.microsoft.com/ja-jp/security/zero-trust/develop/protected-api-example)について説明します。

#### アプリ ロールを構成する

API は、クライアント アプリがアクセス トークンをそれ自体として取得するために、アプリケーションに対して少なくとも 1 つのアプリ ロール ( [アプリケーションアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)とも呼ばれます) を発行する必要があります。 アプリケーションのアクセス許可は、クライアント アプリケーションが自身として正常に認証できるようにして、ユーザーをサインインさせる必要がないようにする場合に、API が発行するアクセス許可の種類です。 アプリケーションのアクセス許可を発行するには、次の手順に従います。

1. **[アプリの登録]** ページから、作成したアプリケーション (*ciam-ToDoList-api* など) を選択して、その **[概要]** ページを開きます。
2. **[管理]** で、**[アプリ ロール]** を選択します。
3. **[アプリ ロールの作成]** を選択し、次の値を入力し、**[適用]** を選択して変更を保存します:

    | プロパティ | 価値 |
    | --- | --- |
    | 表示名 | *ToDoList.Read.All* |
    | Allowed member types (許可されるメンバーの種類) | **アプリケーション** |
    | 価値 | *ToDoList.Read.All* |
    | 説明 | *'ToDoListApi' を使用して、アプリがすべてのユーザーの ToDo リストを読むことができるようにする* |
    | このアプリ ロールを有効にしますか? | オンのままにする |
4. もう一度 **[アプリ ロールの作成]** を選択し、2 番目のアプリ ロールに次の値を入力し、**[適用]** を選択して変更を保存します:

    | プロパティ | 価値 |
    | --- | --- |
    | 表示名 | *ToDoList.ReadWrite.All* |
    | Allowed member types (許可されるメンバーの種類) | **アプリケーション** |
    | 価値 | *ToDoList.ReadWrite.All* |
    | 説明 | *'ToDoListApi' を使用して、アプリがすべてのユーザーの ToDo リストを読み書きできるようにする* |
    | このアプリ ロールを有効にしますか? | オンのままにする |

#### オプションクレームの設定

**idtyp** の省略可能な要求を追加すると、Web API がトークンが **アプリ** トークンなのか **アプリ + ユーザー** トークンなのかを判断するのに役立ちます。 **scp** と**ロール**要求の組み合わせを同じ目的で使用できますが、**idtyp** 要求を使用すると、アプリ トークンとアプリ + ユーザー トークンを区別する最も簡単な方法です。 たとえば、トークンがアプリ専用トークンの場合、この要求の値は *app* です。

アクセス トークンに [idtyp](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims?tabs=appui) 要求を追加するには、*オプションの要求の構成*に関する記事の手順を使用します。

- **[トークンの種類**] で [**アクセス**] を選択します。
- 省略可能な要求の一覧から **idtyp** を選択します。

#### Web アプリに API のアクセス許可を付与する

クライアント アプリ (*ciam-client-app*) に API のアクセス許可を付与するには、次の手順に従います。

1. [**アプリの登録**] ページで、作成したアプリケーション (ciam-client-app など) を選択して、**の [概要]** ページを開きます。
2. [**管理**] で **API 許可**を選択します。
3. **[構成されたアクセス許可]** の下で **[アクセス許可の追加]** を選択します。
4. **[所属する組織で使用している API]** タブを選択します。
5. API の一覧で、API (*ciam-ToDoList-api* など) を選択します。
6. **[委任されたアクセス許可]** オプションを選択します。
7. アクセス許可の一覧で **[ToDoList.Read, ToDoList.ReadWrite]** を選択します (必要に応じて検索ボックスを使用します)。
8. **[アクセス許可の追加]** ボタンを選択します。 この時点で、アクセス許可が正しく割り当てられました。 ただし、このテナントは顧客のテナントであるため、コンシューマー ユーザー自身がこれらのアクセス許可に同意することはできません。 この問題に対処するには、管理者が次のように、テナント内のすべてのユーザーに代わってこれらのアクセス許可に同意する必要があります。

    1. **[&lt;テナント名&gt; に管理者の同意を与えます]** を選択してから、**[はい]** を選択します。
    2. **[最新の情報に更新]** を選択し、両方のスコープの &lt; に、"**&gt;テナント名 に付与されました**" と表示されていることを確認します。
9. **[Configured permissions] (構成されたアクセス許可)** の一覧で**ToDoList.Read** と **ToDoList.ReadWrite** のアクセス許可を一度に 1 つずつ選択し、後で使用するためにアクセス許可の完全な URI をコピーします。 完全なアクセス許可 URI は、`api://{clientId}/{ToDoList.Read}` または `api://{clientId}/{ToDoList.ReadWrite}` のようになります。

### サンプル Web アプリケーションと Web API を複製またはダウンロードする

サンプル アプリケーションを取得するには、GitHub から複製するか、.zip ファイルとしてダウンロードします。

- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial.git
    ```
- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

### プロジェクトの依存関係をインストールする

1. コンソール ウィンドウを開き、Node.js/Express サンプル アプリが含まれるディレクトリに移動します。

    ```console
    cd 2-Authorization\4-call-api-express\App
    ```
2. 次のコマンドを実行して Web アプリの依存関係をインストールします。

    ```console
    npm install && npm update
    ```

### サンプル Web アプリと API を構成する

クライアント Web アプリのサンプルでアプリの登録を使用するには:

1. コード エディターで、`App\authConfig.js` ファイルを開きます。
2. プレースホルダーを見つけてください。

    - `Enter_the_Application_Id_Here` をクリックし、先ほど登録したクライアント アプリのアプリケーション (クライアント) ID に置き換えます。 クライアント アプリは、前提条件に登録したアプリです。
    - `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。
    - `Enter_the_Client_Secret_Here` を、先ほどコピーしたアプリ シークレットの値に置き換えます。
    - `Enter_the_Web_Api_Application_Id_Here` 前提条件の一部として先ほどコピーした Web API のアプリケーション (クライアント) ID に置き換えます。

Web API サンプルでアプリの登録を使用するには:

1. コード エディターで、`API\ToDoListAPI\appsettings.json` ファイルを開きます。
2. プレースホルダーを見つけてください。

    - `Enter_the_Application_Id_Here` を、コピーした Web API のアプリケーション (クライアント) ID に置き換えます。 Web API アプリは、前提条件の一環として以前に登録したものです。
    - `Enter_the_Tenant_Id_Here` を、先ほどコピーしたディレクトリ (テナント) ID に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。

### サンプル Web アプリと API を実行してテストする

1. コンソール ウィンドウを開き、次のコマンドを使用して Web API を実行します。

    ```console
    cd 2-Authorization\4-call-api-express\API\ToDoListAPI
    dotnet run
    ```
2. 次のコマンドを使用して Web アプリ クライアントを実行します。

    ```console
    cd 2-Authorization\4-call-api-express\App
    npm install
    npm start
    ```
3. ブラウザーを開き、http://localhost:3000. に移動します
4. **[サインイン]** ボタンを選択します。 サインインするように要求されます。

    [Image: ノード Web アプリへのサインインのスクリーンショット。]
5. サインイン ページで、**[メール アドレス]** を入力して **[次へ]** を選択し、**[パスワード]** を入力してから **[サインイン]** を選択します。 アカウントをお持ちでない場合は、**[アカウントをお持ちではない場合、作成できます]** リンクを選択します。これで、サインアップ フローが開始されます。
6. サインアップ オプションを選択した場合は、メール、ワンタイム パスコード、新しいパスワード、その他のアカウントの詳細を入力すると、サインアップ フロー全体が完了します。 以下のスクリーンショットのようなページが表示されます。 サインイン オプションを選択すると、同様のページが表示されます。

    [Image: ノード Web アプリへのサインインと API の呼び出しのスクリーンショット。]

#### API の呼び出し

1. API を呼び出すには、**[View your todolist] (Todolist の表示)** リンクを選択します。 以下のスクリーンショットのようなページが表示されます。

    [Image: API To Do リストを操作するスクリーンショット。]
2. 項目を作成および削除して、To Do リストを操作します。

#### 動作方法

タスクを表示、追加、または削除するたびに、API 呼び出しをトリガーします。 API 呼び出しをトリガーするたびに、クライアント Web アプリは API エンドポイントを呼び出すために必要なアクセス許可 (スコープ) を持つアクセス トークンを取得します。 たとえば、タスクを読み取るために、クライアント Web アプリは `ToDoList.Read` アクセス許可/スコープを持つアクセス トークンを取得する必要があります。

Web API エンドポイントは、クライアント アプリによって提供されるアクセス トークンのアクセス許可またはスコープが有効かどうかを確認する必要があります。 アクセス トークンが有効な場合、エンドポイントは HTTP 要求に応答し、それ以外の場合は `401 Unauthorized` の HTTP エラーで応答します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-web-app-node-sign-in-edit-profile"} -->
## クイック スタート - サンプル Node.js Web アプリでプロファイルを編集する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-node-sign-in-edit-profile
- Summary: ユーザーのプロファイルを編集できるようにサンプルの Web アプリを構成する方法について説明します。 プロファイルの編集操作を行うには、顧客ユーザーが多要素認証 (MFA) を完了する必要があります

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このクイック スタートでは、Web アプリ Node.js サンプルを使用して、Web アプリでサインインとプロファイルの編集を追加する方法について説明します。 このサンプル Web アプリでは、[Microsoft Authentication Library for Node (MSAL Node)](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) と Microsoft Graph API を使用して、サインインとプロファイルの編集操作を完了します。 プロファイルの編集操作では、ユーザーが多要素認証 (MFA) を完了する必要があります。

### 前提条件

- 「[クイック スタート: サンプル Web アプリでユーザーをサインインする」](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-sign-in?pivots=external&tabs=node-external) 記事の手順と前提条件を完了します。 このクイック スタートでは、Web アプリ Node.js サンプルを使用してユーザーをサインインさせる方法について説明します。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *edit-profile-service* という名前で、*Microsoft Entra 管理センター*で Web API 用の新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- アプリの登録にクライアント シークレットを追加します。 運用アプリではクライアント シークレットを使用**しないでください**。 代わりに、証明書またはフェデレーション資格情報を使用してください。 詳細については、「 [アプリケーションに資格情報を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials?tabs=client-secret)。

### API のスコープとロールを構成する

Web API を登録することで、クライアント アプリケーションが Web API へのアクセスを要求できるアクセス許可を定義するように API スコープを構成する必要があります。 さらに、ユーザーまたはアプリケーションで使用できるロールを指定するようにアプリ ロールを設定し、Web API を呼び出せるようにするために必要な API アクセス許可を Web アプリに付与する必要があります。

#### EditProfileService アプリの API スコープを構成する

EditProfileService アプリは、Web API を呼び出すためにクライアント アプリが取得するアクセス許可を公開する必要があります。

クライアント アプリがユーザーのアクセス トークンを正常に取得するために、API は少なくとも 1 つのスコープ ([委任されたアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)とも呼ばれます) を発行する必要があります。 スコープを発行するには、次の手順に従います。

1. **[アプリの登録]** ページで、作成した API アプリケーション (例: *edit-profile-service*) を選択して **[概要]** ページを開きます。
2. **[管理]** の **[API の公開]** を選択します。
3. ページ上部の **[アプリケーション ID URI]** の横にある **[追加]** リンクを選択して、このアプリに一意の URI を生成します。
4. 提案されたアプリケーション ID URI (`api://{clientId}` など) を受け入れ、**[保存]** を選択します。 Web アプリケーションで Web API のアクセス トークンを要求すると、API に対して定義する各スコープのプレフィックスとしてこの URI が追加されます。
5. **[この API で定義されるスコープ]** で、 **[スコープの追加]** を選択します。
6. API への読み取りアクセスを定義する次の値を入力した後に、**[スコープの追加]** を選択して変更を保存します。

    | プロパティ | 価値 |
    | --- | --- |
    | スコープ名 | *EditProfileService.ReadWrite* |
    | 誰が同意できるか | **管理者のみ** |
    | 管理者の同意の表示名 | *クライアントがプロファイルの編集サービスを使用してプロファイルを編集する* |
    | 管理者の同意の説明 | *クライアント Web アプリがプロファイルの編集サービスを呼び出してプロファイルを編集できるスコープ*。 |
    | 状態 | **有効** |

#### EditProfileService アプリに User.ReadWrite アクセス許可を付与する

*User.ReadWrite* は、ユーザーが自分のプロファイルを更新できるようにする Microsoft Graph API のアクセス許可です。 EditProfileService アプリに *User.ReadWrite* アクセス許可を付与するには、次の手順に従います。

1. **[アプリの登録]** ページで作成したアプリケーション (例: *edit-profile-service*) を選択し、**[概要]** ページを開きます。
2. [**管理**] で **API 許可**を選択します。
3. **[Microsoft API]** タブを選択し、**[よく使用される Microsoft API]** で **[Microsoft Graph]** を選択します。
4. **[委任されたアクセス許可]** を選択し、アクセス許可の一覧で **[User.ReadWrite]** を検索して選択します。
5. **[アクセス許可の追加]** ボタンを選択します。
6. EditProfileService アプリに *User.ReadWrite* アクセス許可が正しく割り当てられている。 ただし、テナントは外部テナントであるため、顧客ユーザー自身がこれらのアクセス許可に同意することはできません。 テナント管理者は、テナント内のすべてのユーザーに代わってこのアクセス許可に同意する必要があります。

    1. **[&lt;テナント名&gt; に管理者の同意を与えます]** を選択してから、**[はい]** を選択します。
    2. **[最新の情報に更新]** を選択し、両方のスコープの &lt; に、"**&gt;テナント名 に付与されました**" と表示されていることを確認します。

### クライアント Web アプリに API のアクセス許可を付与する

このセクションでは、前に登録したクライアント Web アプリ (前提条件) に API アクセス許可を付与します。

クライアント Web アプリに *EditProfileService.ReadWrite* アクセス許可を付与します。 このアクセス許可は EditProfileService アプリによって公開され、MFA を使用して更新プロファイル操作を保護します。 クライアント Web アプリに *EditProfileService.ReadWrite* アクセス許可を付与するには、次の手順に従います。

1. **[アプリの登録]** ページで、作成した API アプリケーション (例: *ciam-client-app*) を選択し、**[概要]** ページを開きます。
2. [**管理**] で **API 許可**を選択します。
3. **[構成されたアクセス許可]** の下で **[アクセス許可の追加]** を選択します。
4. **[所属する組織で使用している API]** タブを選択します。
5. API の一覧で、*edit-profile-service* などの API を選択します。
6. **[委任されたアクセス許可]** オプションを選択します。
7. アクセス許可の一覧から、**[EditProfileService.ReadWrite]** を選択します。
8. **[アクセス許可の追加]** ボタンを選択します。
9. **[構成されたアクセス許可]** の一覧で **[EditProfileService.ReadWrite]** アクセス許可を選択し、後で使用するためにアクセス許可の完全な URI をコピーします。 アクセス許可の完全な URI は、`api://{clientId}/{EditProfileService.ReadWrite}` のようになります。
10. \**EditProfileService.ReadWrite* アクセス許可がクライアント Web アプリに正しく割り当てられている。 ただし、テナントは外部テナントであるため、顧客ユーザー自身がこれらのアクセス許可に同意することはできません。 テナント管理者は、テナント内のすべてのユーザーに代わってこのアクセス許可に同意する必要があります。

    1. **[&lt;テナント名&gt; に管理者の同意を与えます]** を選択してから、**[はい]** を選択します。
    2. **[最新の情報に更新]** を選択し、両方のスコープの &lt; に、"**&gt;テナント名 に付与されました**" と表示されていることを確認します。

### 条件付きアクセス MFA ポリシーを作成する

先ほど登録した EditProfileService アプリは、MFA で保護するリソースです。

MFA 条件付きアクセス (CA) ポリシーを作成するには、「[アプリ](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-multifactor-authentication-customers)に多要素認証を追加する」の手順を使用します。 ポリシーを作成する際には、次の設定を使用します。

- **[名前]** には、"MFA ポリシー" を使用します。
- [ターゲット リソース] には、前に登録した EditProfileService API アプリ (*edit-profile-service* など) を選びます。

### サンプル Web API を複製またはダウンロードする

[サンプル アプリは前提条件から](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial) 複製済みですが、まだ複製していない場合は、GitHub から複製するか、`.zip` ファイルとしてダウンロードできます。

[.zip ファイルをダウンロードする](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/archive/refs/heads/main.zip)か、次のコマンドを実行して GitHub からサンプル Web アプリを複製します。

```Console
git clone https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial.git
```

### サンプル Web アプリを構成する

このコード サンプルには、クライアント Web アプリと API アプリ (EditProfileService アプリ) の 2 つのアプリが含まれています。 外部テナント設定を使用するには、これらのアプリを更新する必要があります。 そのためには、次の手順を行ってください。

1. コード エディターで `1-Authentication\7-edit-profile-with-mfa-express\App\authConfig.js` ファイルを開き、次のプレースホルダーを検索します。

    - `Enter_the_Application_Id_Here` し、先ほど登録したクライアント Web アプリのアプリケーション (クライアント) ID に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-customer-tenant-portal#get-the-customer-tenant-details)。
    - `Enter_the_Client_Secret_Here` し、先ほどコピーしたクライアント Web アプリのアプリ シークレット値に置き換えます。
    - `graph_end_point`を Microsoft Graph API エンドポイントである`https://graph.microsoft.com/`に置き換えます。
    - `Add_your_protected_scope_here` を API アプリ (EditProfileService アプリ) スコープに置き換えます。 この値は、*api://{clientId}/EditProfileService.ReadWrite* のようになります。 `{clientId}` は、先ほど登録した *EditProfileService* のアプリケーション (クライアント) ID 値です。
2. コード エディターで `1-Authentication\7-edit-profile-with-mfa-express\Api\authConfig.js` ファイルを開き、次のプレースホルダーを検索します。

    - `Enter_the_Tenant_Subdomain_Here`。これを、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-customer-tenant-portal#get-the-customer-tenant-details)。
    - `Enter_the_Tenant_ID_Here`。これを、テナント ID に置き換えます。 テナント ID がわからない場合は、[テナントの詳細を読み取る](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-customer-tenant-portal#get-the-customer-tenant-details)方法を確認してください。
    - `Enter_the_Edit_Profile_Service_Application_Id_Here` を使用して、 *EditProfileService* アプリケーションのアプリケーション (クライアント) ID 値に置き換えます。
    - `Enter_the_Client_Secret_Here` 前提条件の一部として作成されたクライアント シークレット値に置き換えます。
    - `graph_end_point`を Microsoft Graph API エンドポイントである`https://graph.microsoft.com/`に置き換えます。

### プロジェクトの依存関係をインストールしてアプリを実行する

アプリをテストするには、クライアント アプリとサービス/API アプリの両方にプロジェクトの依存関係をインストールし、次にそれらのアプリを実行します。

1. クライアント アプリを実行するには、ターミナル ウィンドウを開き、次のコマンドを実行します。

    ```Console
    cd 1-Authentication\7-edit-profile-with-mfa-express\App
    npm install
    npm start
    ```
2. サービス/API の編集アプリを実行するには、ディレクトリをサービス/API の編集アプリ (*1-Authentication\7-edit-profile-with-mfa-express\Api*) に変更し、次のコマンドを実行します。

    ```Console
    npm install
    npm start
    ```
3. ブラウザーを開き、http://localhost:3000. に移動します SSL 証明書エラーが発生した場合は、`.env` ファイルを作成し、次の構成を追加します。

    ```Console
    # Use this variable only in the development environment. 
    # Remove the variable when you move the app to the production environment.
    NODE_TLS_REJECT_UNAUTHORIZED='0'
    ```
4. **[サインイン]** ボタンを選択し、サインインします。
5. サインイン ページで、**[メール アドレス]** を入力して **[次へ]** を選択し、**[パスワード]** を入力してから **[サインイン]** を選択します。 アカウントをお持ちでない場合は、**[アカウントをお持ちではない場合、作成できます]** リンクを選択します。これで、サインアップ フローが開始されます。
6. プロファイルを更新するには、**[プロファイル編集]** リンクを選択します。 次のスクリーンショットのようなページが表示されます。

    [Image: ユーザー プロファイルの更新のスクリーンショット。]
7. プロファイルを編集するには、**[プロファイルの編集]** ボタンを選択します。 MFA チャレンジをまだ完了していない場合、アプリから、完了するように求められます。
8. プロファイルの詳細を変更し、**[保存]** ボタンを選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-web-app-sign-in"} -->
## クイック スタート - サンプル Web アプリでユーザーをサインインする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-sign-in
- Summary: 従業員テナントの従業員または外部テナントの顧客をサインインさせるサンプル Web アプリを構成する方法を示す Web アプリのクイック スタート

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

::: zone pivot="workforce"

このクイック スタートでは、サンプル Web アプリを使用して、従業員テナントでユーザーをサインインさせ、Microsoft Graph API を呼び出す方法を示します。 サンプル アプリでは、 [Microsoft 認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) を使用して認証を処理します。

開始する前に、このページの上部にある **[テナントの種類** の選択] セレクターを使用して、テナントの種類を選択します。 Microsoft Entra ID には、 [従業員](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#workforce-tenants) と [外部](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#external-tenants)の 2 つのテナント構成が用意されています。 従業員テナントの構成は、従業員、内部アプリ、およびその他の組織リソースを対象としています。 外部テナントは、顧客向けのアプリ用です。

### [前提条件]

- アクティブなサブスクリプションを持つ Azure アカウント。 アカウントをまだお持ちでない場合は、 [無料でアカウントを作成してください](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 次の Microsoft Entra ロールには、必要なアクセス許可が含まれます。
    - アプリケーション管理者
    - アプリケーション開発者
- 従業員テナント。 既定のディレクトリを使用するか、 [新しいテナントを設定](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)できます。
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター。

## [ノード](#tab/node-workforce)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **Web** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:3000/auth/redirect`
    - **フロント チャネル ログアウト URL**: `https://localhost:5001/signout-callback-oidc`
- アプリの登録にクライアント シークレットを追加します。 運用アプリではクライアント シークレットを使用**しないでください**。 代わりに、証明書またはフェデレーション資格情報を使用してください。 詳細については、「 [アプリケーションに資格情報を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials?tabs=client-secret)。
- [Node.js](https://nodejs.org/en/download/package-manager)

## [ASP.NET Core](#tab/asp-dot-net-core-workforce)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **Web** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `https://localhost:5001/signin-oidc`
    - **フロント チャネル ログアウト URL**: `https://localhost:5001/signout-callback-oidc`
- アプリの登録に自己署名証明書を追加します。 実稼働アプリでは自己署名証明書を使用**しないでください**。 代わりに、信頼された証明機関またはフェデレーション資格情報の証明書を使用してください。 詳細については、「 [アプリケーションに資格情報を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials?tabs=certificate)。 次のコマンドを使用して証明書を作成します。

    ```console
    dotnet dev-certs https -ep ./certificate.crt --trust
    ```
- [.NET 8.0 SDK](https://dotnet.microsoft.com/download/dotnet) の最小要件

## [Python Flask](#tab/python-flask-workforce)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **Web** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:5000/getAToken`
- [Python 3 +](https://www.python.org/downloads/)
- アプリの登録にクライアント シークレットを追加します。 運用アプリではクライアント シークレットを使用**しないでください**。 代わりに、証明書またはフェデレーション資格情報を使用してください。 詳細については、「 [アプリケーションに資格情報を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials?tabs=client-secret)。

---

### サンプル Web アプリケーションを複製またはダウンロードする

サンプル アプリケーションを取得するには、GitHub から複製するか、 *.zip* ファイルとしてダウンロードします。

## [ノード](#tab/node-workforce)
- [.zip ファイルをダウンロード](https://github.com/Azure-Samples/ms-identity-node/archive/refs/heads/main.zip)し、名前の長さが 260 文字未満のファイル パスに抽出するか、リポジトリを複製します。
- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-node.git
    ```

## [ASP.NET Core](#tab/asp-dot-net-core-workforce)
- [.zip ファイルをダウンロード](https://github.com/Azure-Samples/ms-identity-docs-code-dotnet/archive/refs/heads/main.zip)し、名前の長さが 260 文字未満のファイル パスに抽出するか、リポジトリを複製します。
- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-docs-code-dotnet.git
    ```

## [Python Flask](#tab/python-flask-workforce)
- [Python コード サンプルをダウンロード](https://github.com/Azure-Samples/ms-identity-docs-code-python/archive/refs/heads/main.zip) し、名前の長さが 260 文字未満のファイル パスに抽出するか、リポジトリを複製します。
- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

```Console
git clone https://github.com/Azure-Samples/ms-identity-docs-code-python/
```

---

### サンプル Web アプリを構成する

サンプル アプリを使用してユーザーをサインインさせるには、アプリとテナントの詳細でユーザーを更新する必要があります。

## [ノード](#tab/node-workforce)
*ms-identity-node* フォルダーで *App/.env* ファイルを開き、次のプレースホルダーを置き換えます。

| Variable | Description | 例 |
| --- | --- | --- |
| `Enter_the_Cloud_Instance_Id_Here` | アプリケーションが登録されている Azure クラウド インスタンス | `https://login.microsoftonline.com/` (末尾のスラッシュを含む) |
| `Enter_the_Tenant_Info_here` | テナント ID またはプライマリ ドメイン | `contoso.microsoft.com` または `aaaabbbb-0000-cccc-1111-dddd2222eeee` |
| `Enter_the_Application_Id_Here` | 登録したアプリケーションのクライアント ID | `00001111-aaaa-2222-bbbb-3333cccc4444` |
| `Enter_the_Client_Secret_Here` | 登録したアプリケーションのクライアント シークレット | `A1b-C2d_E3f.H4i,J5k?L6m!N7o-P8q_R9s.T0u` |
| `Enter_the_Graph_Endpoint_Here` | アプリが呼び出す Microsoft Graph API クラウド インスタンス | `https://graph.microsoft.com/` (末尾のスラッシュを含む) |
| `Enter_the_Express_Session_Secret_Here` | Express セッション Cookie の署名に使用されるランダムな文字列 | `A1b-C2d_E3f.H4...` |

変更を加えた後、ファイルは次のスニペットのようになります。

```env
CLOUD_INSTANCE=https://login.microsoftonline.com/
TENANT_ID=aaaabbbb-0000-cccc-1111-dddd2222eeee
CLIENT_ID=00001111-aaaa-2222-bbbb-3333cccc4444
CLIENT_SECRET=A1b-C2d_E3f.H4...

REDIRECT_URI=http://localhost:3000/auth/redirect
POST_LOGOUT_REDIRECT_URI=http://localhost:3000

GRAPH_API_ENDPOINT=https://graph.microsoft.com/

EXPRESS_SESSION_SECRET=6DP6v09eLiW7f1E65B8k
```

## [ASP.NET Core](#tab/asp-dot-net-core-workforce)
1. IDE で、サンプルを含むプロジェクト フォルダー *ms-identity-docs-code-dotnet\web-app-aspnet* を開きます。
2. *appsettings.json* を開き、ファイルの内容を次のスニペットに置き換えます。

    ```json
    {
    "AzureAd": {
      "Instance": "https://login.microsoftonline.com/",
      "TenantId": "Enter the tenant ID obtained from the Microsoft Entra admin center",
      "ClientId": "Enter the client ID obtained from the Microsoft Entra admin center",
      "ClientCredentials": [
        {
          "SourceType": "StoreWithThumbprint",
          "CertificateStorePath": "CurrentUser/My",
          "CertificateThumbprint": "Enter the certificate thumbprint obtained the Microsoft Entra admin center"
        }   
      ],
      "CallbackPath": "/signin-oidc"
    },
      "DownstreamApis": {
        "MicrosoftGraph" :{
          "BaseUrl": "https://graph.microsoft.com/v1.0/",
          "RelativePath": "me",
          "Scopes": [ 
            "user.read" 
          ]
       }
      },
      "Logging": {
        "LogLevel": {
          "Default": "Information",
          "Microsoft.AspNetCore": "Warning"
        }
      },
      "AllowedHosts": "*"
    }
    ```

    - `TenantId` - アプリケーションが登録されているテナントの識別子。 引用符で囲まれたテキストを、登録済みアプリケーションの概要ページから前に記録した `Directory (tenant) ID` に置き換えます。
    - `ClientId` - アプリケーションの識別子 。クライアントとも呼ばれます。 引用符で囲まれたテキストを、登録済みアプリケーションの概要ページから前に記録した `Application (client) ID` 値に置き換えます。
    - `ClientCertificates` - 自己署名証明書は、アプリケーションでの認証に使用されます。 `CertificateThumbprint`のテキストを、以前に記録した証明書の拇印に置き換えます。

## [Python Flask](#tab/python-flask-workforce)
1. IDE でダウンロードしたアプリケーションを開き、サンプル アプリのルート フォルダーに移動します。

    ```console
    cd flask-web-app
    ```
2. .*env.sample.entra-id* をガイドとして使用して、プロジェクトのルート フォルダーに .*env* ファイルを作成します。

    ```python
    # The following variables are required for the app to run.
    CLIENT_ID=<Enter_your_client_id>
    CLIENT_SECRET=<Enter_your_client_secret>
    AUTHORITY=<Enter_your_authority_url>
    ```

    - `CLIENT_ID`の値を、概要ページで使用可能な登録済みアプリケーションのアプリケーション **(クライアント) ID** に設定します。
    - `CLIENT_SECRET`の値を、登録済みアプリケーションの**証明書とシークレット**で作成したクライアント シークレットに設定します。
    - `AUTHORITY`の値を`https://login.microsoftonline.com/<TENANT_GUID>`に設定します。 **ディレクトリ (テナント) ID** は、アプリ登録の概要ページで使用できます。

    環境変数は *app\_config.py*で参照され、ソース管理から除外するために別の *.env* ファイルに保持されます。 指定された *.gitignore* ファイルを使用すると、 *.env* ファイルがチェックインされなくなります。

---

### サンプル Web アプリの実行とテスト

サンプル アプリを構成しました。 実行とテストに進むことができます。

## [ノード](#tab/node-workforce)
1. サーバーを起動するには、プロジェクト ディレクトリ内から次のコマンドを実行します。

    ```console
    cd App
    npm install
    npm start
    ```
2. `http://localhost:3000/` にアクセスします。
3. [ **サインイン** ] を選択してサインイン プロセスを開始します。

初めてサインインすると、アプリケーションによるサインインとプロファイルへのアクセスを許可する同意を求められます。 正常にサインインすると、アプリケーションのホーム ページにリダイレクトされます。

#### アプリのしくみ

このサンプルでは、localhost のポート 3000 で Web サーバーをホストします。 Web ブラウザーがこのアドレスにアクセスすると、アプリによってホーム ページがレンダリングされます。 ユーザーが **[サインイン**] を選択すると、アプリは MSAL Node ライブラリによって生成された URL を使用して、ブラウザーを Microsoft Entra サインイン画面にリダイレクトします。 ユーザーの同意後、ブラウザーは ID とアクセス トークンと共にユーザーをアプリケーションのホーム ページにリダイレクトします。

## [ASP.NET Core](#tab/asp-dot-net-core-workforce)
1. プロジェクト ディレクトリで、ターミナルを使用して次のコマンドを入力します。

    ```console
    cd ms-identity-docs-code-dotnet/web-app-aspnet
    dotnet run
    ```
2. ターミナルに表示される `https` URL ( `https://localhost:5001`など) をコピーし、ブラウザーに貼り付けます。 プライベートまたはシークレット のブラウザー セッションを使用することをお勧めします。
3. 手順に従い、Microsoft アカウントでサインインするために必要な詳細を入力します。 ワンタイム パスコードを送信できるように、電子メール アドレスを指定するように求められます。 メッセージが表示されたら、コードを入力します。
4. アプリケーションは、アクセス権を付与したデータへのアクセスを維持し、サインインしてプロファイルを読み取るアクセス許可を要求します。 [ **承諾]** を選択します。 次のスクリーンショットが表示されます。 これは、アプリケーションにサインインしていて、Microsoft Graph API からプロファイルの詳細を表示していることを示します。

    [Image: API 呼び出しの結果を示すスクリーンショット。]

#### アプリケーションからサインアウトする

1. ページの右上隅にある **[サインアウト** ] リンクを見つけて選択します。
2. サインアウトするアカウントを選択するように求められます。 サインインに使用したアカウントを選択します。
3. サインアウトしたことを示すメッセージが表示されます。ブラウザー ウィンドウを閉じることができるようになりました。

## [Python Flask](#tab/python-flask-workforce)
1. アプリの仮想環境を作成します。

    - **Windows** の場合は、次のコマンドを実行します。

    ```console
    py -m venv .venv
    .venv\scripts\activate
    ```

    - **macOS/Linux** の場合は、次のコマンドを実行します。

    ```console
    python3 -m venv .venv
    source .venv/bin/activate
    ```
2. `pip`を使用して要件をインストールします。

    ```Console
    pip install -r requirements.txt
    ```
3. コマンド ラインからアプリを実行します。 前に構成したリダイレクト URI と同じポートでアプリが実行されていることを確認します。

    ```Console
    flask run --debug --host=localhost --port=5000
    ```
4. ターミナルに表示される https URL ( https://localhost:5000など) をコピーし、ブラウザーに貼り付けます。 プライベートまたはシークレット のブラウザー セッションを使用することをお勧めします。
5. 手順に従い、Microsoft アカウントでサインインするために必要な詳細を入力します。 サインインするための電子メール アドレスとパスワードを指定するように求められます。
6. アプリケーションは、アクセスを許可するデータへのアクセスを維持し、サインインしてプロファイルを読み取るアクセス許可を要求します (スクリーンショットを参照)。 [ **承諾]** を選択します。

    [Image: 必要なアクセス許可にアクセスするための同意を要求するサンプル アプリを示す図。]
7. 次のスクリーンショットが表示されます。これは、アプリケーションに正常にサインインしたことを示しています。

[Image: サンプル アプリがユーザーに正常にサインインした方法を示す図。]

#### アプリのしくみ

次の図は、サンプル アプリのしくみを示しています。

[Image: このクイック スタートで生成されたサンプル アプリのしくみを示す図。]

1. アプリケーションは[、`identity` パッケージ](https://github.com/azure-samples/ms-identity-python)を使用して、Microsoft ID プラットフォームからアクセス トークンを取得します。 このパッケージは、Web アプリでの認証と承認を簡素化するために、Python 用 Microsoft Authentication Library (MSAL) の上に構築されています。
2. 前の手順で取得したアクセス トークンは、Microsoft Graph API を呼び出すときにユーザーを認証するためのベアラー トークンとして使用されます。

---

::: zone-end

::: zone pivot="external"

このクイック スタートでは、サンプル Web アプリを使用して、外部テナントのユーザーをサインインさせる方法を示します。 サンプル アプリでは、 [Microsoft 認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) を使用して認証を処理します。

開始する前に、このページの上部にある **[テナントの種類** の選択] セレクターを使用して、テナントの種類を選択します。 Microsoft Entra ID には、 [従業員](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#workforce-tenants) と [外部](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#external-tenants)の 2 つのテナント構成が用意されています。 従業員テナントの構成は、従業員、内部アプリ、およびその他の組織リソースを対象としています。 外部テナントは、顧客向けのアプリ用です。

### [前提条件]

- アクティブなサブスクリプションを持つ Azure アカウント。 アカウントをまだお持ちでない場合は、 [無料でアカウントを作成してください](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 次の Microsoft Entra ロールには、必要なアクセス許可が含まれます。
    - アプリケーション管理者
    - アプリケーション開発者
- 外部テナント。 作成するには、次の方法から選択します。
    - [Microsoft Entra 外部 ID 拡張機能](https://aka.ms/ciamvscode/samples/marketplace)を使用して、Visual Studio Code で外部テナントを直接設定します。 *(おすすめ)*
    - Microsoft Entra 管理センターで[新しい外部テナントを作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal)します。
- ユーザー フロー。 詳細については、 [外部テナント内のアプリのセルフサービス サインアップ ユーザー フローを作成する方法](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)に関するページを参照してください。 このユーザー フローは、複数のアプリケーションに使用できます。
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター。

## [ノード](#tab/node-external)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **Web** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:3000/auth/redirect`
    - **フロント チャネル ログアウト URL**: `https://localhost:5001/signout-callback-oidc`
- アプリの登録にクライアント シークレットを追加します。 運用アプリではクライアント シークレットを使用**しないでください**。 代わりに、証明書またはフェデレーション資格情報を使用してください。 詳細については、「 [アプリケーションに資格情報を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials?tabs=client-secret)。
- [アプリケーションをユーザー フローに追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)
- [Node.js](https://nodejs.org/en/download/package-manager)

## [ASP.NET Core](#tab/asp-dot-net-core-external)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **Web** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `https://localhost:5001/signin-oidc`
    - **フロント チャネル ログアウト URL**: `https://localhost:5001/signout-callback-oidc`
- アプリの登録にクライアント シークレットを追加します。 運用アプリではクライアント シークレットを使用**しないでください**。 代わりに、証明書またはフェデレーション資格情報を使用してください。 詳細については、「 [アプリケーションに資格情報を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials?tabs=client-secret)。
- [アプリケーションをユーザー フローに追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)
- [.NET 8.0 SDK の](https://dotnet.microsoft.com/download/dotnet)最小バージョン。

## [Python - Django](#tab/python-django-external)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **Web** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:5000/getAToken`
- [アプリケーションをユーザー フローに追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)
- [Python 3 +](https://www.python.org/downloads/)
- アプリの登録にクライアント シークレットを追加します。 運用アプリではクライアント シークレットを使用**しないでください**。 代わりに、証明書またはフェデレーション資格情報を使用してください。 詳細については、「 [アプリケーションに資格情報を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials?tabs=client-secret)。

## [Python Flask](#tab/python-flask-external)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **Web** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:5000/getAToken`
- [アプリケーションをユーザー フローに追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)
- [Python 3 +](https://www.python.org/downloads/)
- アプリの登録にクライアント シークレットを追加します。 運用アプリではクライアント シークレットを使用**しないでください**。 代わりに、証明書またはフェデレーション資格情報を使用してください。 詳細については、「 [アプリケーションに資格情報を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials?tabs=client-secret)。

---

### サンプル Web アプリケーションを複製またはダウンロードする

## [ノード](#tab/node-external)
サンプル アプリケーションを取得するには、GitHub から複製するか、.zip ファイルとしてダウンロードします。

- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial.git
    ```
- または、 [サンプル .zip ファイルをダウンロード](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/archive/refs/heads/main.zip)し、名前の長さが 260 文字未満のファイル パスに抽出します。

#### プロジェクトの依存関係をインストールする

1. コンソール ウィンドウを開き、Node.js サンプル アプリを含むディレクトリに移動します。

    ```console
    cd 1-Authentication\5-sign-in-express\App
    ```
2. 次のコマンドを実行して、アプリの依存関係をインストールします。

    ```console
    npm install
    ```

## [ASP.NET Core](#tab/asp-dot-net-core-external)
サンプル アプリケーションを取得するには、GitHub から複製するか、.zip ファイルとしてダウンロードします。

- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial.git
    ```
- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

## [Python - Django](#tab/python-django-external)
サンプル アプリケーションを取得するには、GitHub から複製するか、.zip ファイルとしてダウンロードします。

- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-docs-code-python.git
    ```
- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-docs-code-python/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

#### プロジェクトの依存関係をインストールする

1. コンソール ウィンドウを開き、Flask サンプル Web アプリを含むディレクトリに移動します。

    ```console
    cd django-web-app
    ```
2. 仮想環境を設定します。

    - **Windows** の場合は、次のコマンドを実行します。

    ```console
    py -m venv .venv
    .venv\scripts\activate
    ```

    - **macOS/Linux** の場合は、次のコマンドを実行します。

    ```console
    python3 -m venv .venv
    source .venv/bin/activate
    ```
3. アプリの依存関係をインストールするには、次のコマンドを実行します。

    ```console
    python3 -m pip install -r requirements.txt
    ```

## [Python Flask](#tab/python-flask-external)
サンプル アプリケーションを取得するには、GitHub から複製するか、.zip ファイルとしてダウンロードします。

- サンプルを複製するには、コマンド プロンプトを開き、プロジェクトを作成する場所に移動し、次のコマンドを入力します。

    ```console
    git clone https://github.com/Azure-Samples/ms-identity-docs-code-python.git
    ```
- [.zip ファイルをダウンロードします](https://github.com/Azure-Samples/ms-identity-docs-code-python/archive/refs/heads/main.zip)。 名前の長さが 260 文字未満のファイル パスに抽出します。

#### プロジェクトの依存関係をインストールする

1. コンソール ウィンドウを開き、Flask サンプル Web アプリを含むディレクトリに移動します。

    ```console
    cd flask-web-app
    ```
2. 仮想環境を設定します。

    - **Windows** の場合は、次のコマンドを実行します。

    ```console
    py -m venv .venv
    .venv\scripts\activate
    ```

    - **macOS/Linux** の場合は、次のコマンドを実行します。

    ```console
    python3 -m venv .venv
    source .venv/bin/activate
    ```
3. アプリの依存関係をインストールするには、次のコマンドを実行します。

    ```console
    python3 -m pip install -r requirements.txt
    ```

---

### サンプル Web アプリを構成する

サンプル アプリを使用してユーザーをサインインさせるには、アプリとテナントの詳細でユーザーを更新する必要があります。

## [ノード](#tab/node-external)
1. コード エディターで、 *App\authConfig.jsファイルを*  開きます。
2. プレースホルダーを見つけます。

    - `Enter_the_Application_Id_Here` をクリックし、先ほど登録したアプリのアプリケーション (クライアント) ID に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com`されている場合は、 `contoso`を使用します。 テナント名がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-customer-tenant-portal#get-the-customer-tenant-details)る方法について説明します。
    - `Enter_the_Client_Secret_Here` を選択し、先ほどコピーしたアプリ シークレットの値に置き換えます。

## [ASP.NET Core](#tab/asp-dot-net-core-external)
1. ASP.NET Core サンプル アプリを含むルート ディレクトリに移動します。

    ```console
    cd 1-Authentication\1-sign-in-aspnet-core-mvc
    ```
2. *appsettings.json* ファイルを開きます。
3. **[機関]** で、`Enter_the_Tenant_Subdomain_Here`を見つけて、テナントのサブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが *caseyjensen@onmicrosoft.com*されている場合、入力する必要がある値は *casyjensen です*。
4. `Enter_the_Application_Id_Here`値を見つけ、Microsoft Entra 管理センターに登録したアプリのアプリケーション ID (clientId) に置き換えます。
5. `Enter_the_Client_Secret_Here`を設定したクライアント シークレットの値に置き換えます。

## [Python - Django](#tab/python-django-external)
1. Visual Studio Code または使用しているエディターでプロジェクト ファイルを開きます。
2. .*env.sample.external-id* ファイルをガイドとして使用して、プロジェクトのルート フォルダーに .*env* ファイルを作成します。
3. *.env* ファイルで、次の環境変数を指定します。

    1. `CLIENT_ID` これは、先ほど登録したアプリのアプリケーション (クライアント) ID です。
    2. `CLIENT_SECRET` これは、前にコピーしたアプリ シークレットの値です。
    3. `AUTHORITY` トークン機関を識別する URL です。 これは *、{subdomain}.ciamlogin.com/{subdomain}.onmicrosoft.com https://* 形式である必要があります。 *サブドメイン*をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com`されている場合は、 `contoso`を使用します。 テナント サブドメインがない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。
    4. `REDIRECT_URI` これは、前に登録したリダイレクト URI と同じにする必要があります。これは、構成と一致する必要があります。

## [Python Flask](#tab/python-flask-external)
1. Visual Studio Code または使用しているエディターでプロジェクト ファイルを開きます。
2. .*env.sample.external-id* ファイルをガイドとして使用して、プロジェクトのルート フォルダーに .*env* ファイルを作成します。
3. *.env* ファイルで、次の環境変数を指定します。

    - `CLIENT_ID` これは、先ほど登録したアプリのアプリケーション (クライアント) ID です。
    - `CLIENT_SECRET` これは、前にコピーしたアプリ シークレットの値です。
    - `AUTHORITY` トークン機関を識別する URL です。 これは *、{subdomain}.ciamlogin.com/{subdomain}.onmicrosoft.com https://* 形式である必要があります。 *サブドメイン*をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com`されている場合は、 `contoso`を使用します。 テナント サブドメインがない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-customer-tenant-portal#get-the-customer-tenant-details)る方法について説明します。
4. リダイレクト URI が適切に構成されていることを確認します。 前に登録したリダイレクト URI は、構成と一致している必要があります。 このサンプルでは、既定でリダイレクト URI パスが `/getAToken`に設定されます。 この構成は、 *REDIRECT\_PATHとしてapp\_config.py* ファイル内 *にあります*。

---

### サンプル Web アプリの実行とテスト

## [ノード](#tab/node-external)
Web アプリ Node.js サンプルをテストできるようになりました。 Node.js サーバーを起動し、 `http://localhost:3000`のブラウザーからアクセスする必要があります。

1. ターミナルで、次のコマンドを実行します。

    ```console
    npm start 
    ```
2. ブラウザーを開き、 `http://localhost:3000`に移動します。 次のスクリーンショットのようなページが表示されます。

    [Image: ノード Web アプリへのサインインのスクリーンショット。]
3. ページの読み込みが完了したら、メッセージが表示されたら **[サインイン** ] を選択します。
4. サインイン ページで、 **メール アドレス**を入力し、[ **次へ**] を選択し、 **パスワード**を入力して、[ **サインイン**] を選択します。 アカウントをお持ちでない場合は、[アカウントなし] を選択してください **。1 つの** リンクを作成して、サインアップ フローを開始します。
5. サインアップ オプションを選択した場合は、メール、ワンタイム パスコード、新しいパスワード、その他のアカウントの詳細を入力した後、サインアップ フロー全体を完了します。 次のスクリーンショットのようなページが表示されます。 サインイン オプションを選択すると、同様のページが表示されます。

    [Image: ビュー ID トークン要求のスクリーンショット。]
6. [ **サインアウト** ] を選択してユーザーを Web アプリからサインアウトするか、[ **ID トークン要求の表示** ] を選択して Microsoft Entra から返された ID トークン要求を表示します。

#### 動作方法

ユーザーが **[サインイン** ] リンクを選択すると、アプリは認証要求を開始し、ユーザーを Microsoft Entra 外部 ID にリダイレクトします。 表示されるサインインまたはサインアップ ページで、ユーザーが正常にサインインするか、アカウントを作成すると、Microsoft Entra External ID は ID トークンをアプリに返します。 アプリは ID トークンを検証し、要求を読み取り、セキュリティで保護されたページをユーザーに返します。

ユーザーが **[サインアウト** ] リンクを選択すると、アプリはセッションをクリアし、ユーザーを Microsoft Entra External ID サインアウト エンドポイントにリダイレクトして、ユーザーがサインアウトしたことを通知します。

実行したサンプルと同様のアプリを構築する場合は、「 [独自の Node.js Web アプリケーションの記事でユーザーをサインイン](https://learn.microsoft.com/ja-jp/entra/external-id/customers/tutorial-web-app-node-sign-in-prepare-tenant) させる」の手順を実行します。

## [ASP.NET Core](#tab/asp-dot-net-core-external)
1. シェルまたはコマンド ラインから、次のコマンドを実行します。

    ```console
    dotnet run
    ```
2. Web ブラウザーを開き、 `https://localhost:7274`に移動します。
3. 外部テナントに登録されているアカウントでサインインします。
4. サインインすると、次のスクリーンショットに示すように、[ **サインアウト** ] ボタンの横に表示名が表示されます。

    [Image: ASP.NET Core Web アプリへのサインインのスクリーンショット。]
5. アプリケーションからサインアウトするには、[ **サインアウト** ] ボタンを選択します。

## [Python - Django](#tab/python-django-external)
アプリを実行して、サインイン エクスペリエンスを確認します。

1. ターミナルで、次のコマンドを実行します。

    ```console
    python manage.py runserver localhost:5000                                             
    ```

    選択したポート番号を使用できます。
2. ブラウザーを開き、 `http://localhost:5000`に移動します。 次のスクリーンショットのようなページが表示されます。

    [Image: Django Web アプリのサンプル サインイン ページのスクリーンショット。]
3. ページの読み込みが完了したら、[ **サインイン** ] リンクを選択します。 サインインするように求められます。
4. サインイン ページで、 **メール アドレス**を入力し、[ **次へ**] を選択し、 **パスワード**を入力して、[ **サインイン**] を選択します。 アカウントをお持ちでない場合は、[アカウントなし] を選択してください **。1 つの** リンクを作成して、サインアップ フローを開始します。
5. サインアップ オプションを選択した場合は、サインアップ フローを実行します。 メール、ワンタイム パスコード、新しいパスワード、その他のアカウントの詳細を入力して、サインアップ フロー全体を完了します。
6. サインインまたはサインアップすると、Web アプリにリダイレクトされます。 次のスクリーンショットのようなページが表示されます。

    [Image: 認証が成功した後の Flask Web アプリサンプルのスクリーンショット。]
7. **[ログアウト**] を選択してユーザーを Web アプリからサインアウトするか、[**ダウンストリーム API を呼び出**して Microsoft Graph エンドポイントを呼び出す] を選択します。

#### 動作方法

ユーザーが **[サインイン** ] リンクを選択すると、アプリは認証要求を開始し、ユーザーを Microsoft Entra 外部 ID にリダイレクトします。 ユーザーは、表示されるページにサインインするか、ページにサインアップします。 必要な資格情報を入力し、必要なスコープに同意すると、Microsoft Entra External ID によって、承認コードを使用してユーザーが Web アプリにリダイレクトされます。 その後、Web アプリはこの承認コードを使用して、Microsoft Entra 外部 ID からトークンを取得します。

ユーザーが **[ログアウト** ] リンクを選択すると、アプリはセッションをクリアし、ユーザーを Microsoft Entra External ID サインアウト エンドポイントにリダイレクトして、ユーザーがサインアウトしたことを通知します。その後、ユーザーは Web アプリにリダイレクトされます。

## [Python Flask](#tab/python-flask-external)
アプリを実行して、サインイン エクスペリエンスを確認します。

1. ターミナルで、次のコマンドを実行します。

    ```console
    python3 -m flask run --debug --host=localhost --port=3000
    ```

    選択したポートを使用できます。 これは、先ほど登録したリダイレクト URI のポートに似ています。
2. ブラウザーを開き、 `http://localhost:3000`に移動します。 次のスクリーンショットのようなページが表示されます。

    [Image: Flask Web アプリのサンプル サインイン ページのスクリーンショット。]
3. ページの読み込みが完了したら、[ **サインイン** ] リンクを選択します。 サインインするように求められます。
4. サインイン ページで、 **メール アドレス**を入力し、[ **次へ**] を選択し、 **パスワード**を入力して、[ **サインイン**] を選択します。 アカウントをお持ちでない場合は、[アカウントなし] を選択してください **。1 つの** リンクを作成して、サインアップ フローを開始します。
5. サインアップ オプションを選択した場合は、sign-uo フローを実行します。 サインアップ フロー全体を完了するには、メール、ワンタイム パスコード、新しいパスワード、その他のアカウントの詳細を入力します。
6. サインインまたはサインアップすると、Web アプリにリダイレクトされます。 次のスクリーンショットのようなページが表示されます。

    [Image: 認証が成功した後の Flask Web アプリサンプルのスクリーンショット。]
7. **[ログアウト**] を選択してユーザーを Web アプリからサインアウトするか、[**ダウンストリーム API を呼び出**して Microsoft Graph エンドポイントを呼び出す] を選択します。

#### 動作方法

ユーザーが **[サインイン** ] リンクを選択すると、アプリは認証要求を開始し、ユーザーを Microsoft Entra 外部 ID にリダイレクトします。 ユーザーは、表示されるページにサインインするか、ページにサインアップします。 必要な資格情報を入力し、必要なスコープに同意すると、Microsoft Entra External ID によって、承認コードを使用してユーザーが Web アプリにリダイレクトされます。 その後、Web アプリはこの承認コードを使用して、Microsoft Entra 外部 ID からトークンを取得します。

ユーザーが **[ログアウト** ] リンクを選択すると、アプリはセッションをクリアし、ユーザーを Microsoft Entra External ID サインアウト エンドポイントにリダイレクトして、ユーザーがサインアウトしたことを通知します。その後、ユーザーは Web アプリにリダイレクトされます。

---

### 関連コンテンツ

## [ノード](#tab/node-external)
- [Node.js Web アプリケーションでユーザーをサインインする](https://learn.microsoft.com/ja-jp/entra/external-id/customers/tutorial-web-app-node-sign-in-prepare-tenant)
- [クイック スタート - サンプル Node.js Web アプリでユーザーをサインインさせ、Web API を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-node-sign-in-call-api)
- [クイック スタート - サンプル Node.js Web アプリでプロファイルを編集する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-node-sign-in-edit-profile)

## [ASP.NET Core](#tab/asp-dot-net-core-external)
- [マルチパートチュートリアルシリーズを使用して、この ASP.NET Web アプリケーションをゼロから構築する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/tutorial-web-app-dotnet-sign-in-prepare-app)
- [パスワード リセットを有効にする](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-enable-password-reset-customers)
- [既定のブランドをカスタマイズする](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-customize-branding-customers)

## [Python - Django](#tab/python-django-external)
- [サンプルの Flask Web アプリケーションを使用してユーザーをサインインする](https://learn.microsoft.com/ja-jp/entra/external-id/customers/sample-web-app-python-flask-sign-in)
- [パスワード リセットを有効にする](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-enable-password-reset-customers)
- [既定のブランドをカスタマイズする](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-customize-branding-customers)

## [Python Flask](#tab/python-flask-external)
- [パスワード リセットを有効にする](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-enable-password-reset-customers)
- [既定のブランドをカスタマイズする](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-customize-branding-customers)

---

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-app-manifest"} -->
## アプリ マニフェストについて (Azure AD Graph 形式) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest
- Summary: Microsoft Entra テナントでのアプリケーションの ID 構成を表す Microsoft Entra アプリ マニフェストについて説明します。

アプリケーション マニフェストには、Microsoft ID プラットフォーム内のアプリケーション オブジェクトのすべての属性の定義が含まれます。 それは、アプリケーション オブジェクトを更新するメカニズムとしても機能します。 Application エンティティとそのスキーマの詳細については、 [Graph API アプリケーション エンティティのドキュメントを参照してください](https://learn.microsoft.com/ja-jp/graph/api/resources/application)。

アプリの属性は、Microsoft Entra 管理センターから構成することも、 [Microsoft Graph API](https://learn.microsoft.com/ja-jp/graph/api/resources/application) または [Microsoft Graph PowerShell SDK](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.applications/?view=graph-powershell-1.0&preserve-view=true) を使用してプログラムで構成することもできます。 ただし、一部のシナリオでは、アプリ マニフェストを編集してアプリの属性を構成する必要があります。 これらのシナリオには、以下が含まれます。

- Microsoft Entra マルチテナントと個人用 Microsoft アカウントの設定でアプリを登録した場合、サポートされる Microsoft アカウントを UI で変更することはできません。 代わりに、アプリケーション マニフェスト エディターを使用して、サポートされるアカウントの種類を変更する必要があります。
- アプリでサポートされるアクセス許可とロールを定義するには、アプリケーション マニフェストを変更する必要があります。

### アプリ マニフェストを構成する

アプリケーション マニフェストを構成するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[アプリケーション開発者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)としてサインインします。
2. **Entra ID**&gt;**App 登録に移動します**。
3. 構成するアプリを選択します。
4. アプリの **[管理** ] セクションで、[マニフェスト] を選択 **します**。 Web ベースのマニフェスト エディターが開き、マニフェストを編集できます。 必要に応じて、[ **ダウンロード** ] を選択してマニフェストをローカルで編集し、[ **アップロード]** を使用してアプリケーションに再適用できます。

### マニフェスト リファレンス

ここでは、アプリケーション マニフェストで見られる属性について説明します。

#### id 属性

| 鍵 | 値の型 |
| --- | --- |
| 身分証明書 | 糸 |

ディレクトリ内のアプリの一意識別子。 この ID は、いずれかのプロトコル トランザクション内のアプリを識別するために使用される識別子ではありません。 これは、ディレクトリ クエリ内のオブジェクトを参照するために使用されます。

例:

```json
"id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee"
```

#### acceptMappedClaims 属性

| 鍵 | 値の型 |
| --- | --- |
| acceptMappedClaims | Null 許容ブール値 |

[`apiApplication` リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/apiapplication#properties)に関するドキュメントに記載されているように、これにより、アプリケーションはカスタム署名キーを指定せずに[要求マッピング](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization)を使用できます。 トークンを受信するアプリケーションは、クレーム値が Microsoft Entra ID によって正式に発行され、改ざんできないという事実に依存しています。 ただし、クレームマッピング ポリシーによってトークンの内容を変更すると、この前提は通用しなくなります。 悪意のある目的で作成されたクレームマッピング ポリシーからアプリケーションを保護するため、アプリケーションでは、クレームマッピング ポリシーの作成者がトークンを変更したことを、明示的に確認する必要があります。

警告

マルチテナント アプリでは `acceptMappedClaims` プロパティを `true` に設定しないでください。悪意のある者がアプリのクレームマッピング ポリシーを作成することを許可してしまう場合があります。

例:

```json
"acceptMappedClaims": true
```

#### requestedAccessTokenVersion 属性

| 鍵 | 値の型 |
| --- | --- |
| requestedAccessTokenVersion | Null 許容の Int32 |

リソースで想定されているアクセス トークンのバージョンを指定します。 このパラメーターを使うと、アクセス トークンを要求するために使用されたエンドポイントまたはクライアントとは関係なく、生成される JWT のバージョンと形式を変更できます。

使用されるエンドポイント (v1.0 または v2.0) はクライアントによって選択され、id\_token のバージョンにのみ影響します。 リソースでは、サポートされるアクセス トークンの形式を明示的に示すように、`requestedAccessTokenVersion` を構成する必要があります。

`requestedAccessTokenVersion` に指定できる値は、1、2、または null です。 値が null の場合、このパラメーターの既定値は 1 であり、v1.0 のエンドポイントに対応します。

`signInAudience` が `AzureADandPersonalMicrosoftAccount` の場合は、値は `2` である必要があります。

例:

```json

"requestedAccessTokenVersion": 2

```

#### addIns 属性

| 鍵 | 値の型 |
| --- | --- |
| addIns | コレクション |

使用するサービスが特定のコンテキストでアプリの呼び出しに使用できるカスタム動作を定義します。 たとえば、ファイル ストリームをレンダリングできるアプリケーションでは、その "FileHandler" 機能の `addIns` プロパティを設定できます。 このパラメーターを使うと、Microsoft 365 などのサービスで、ユーザーが作業中のドキュメントのコンテキストでアプリケーションを呼び出すことができます。

例:

```json
"addIns": [
    {
        "id": "aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb",
        "type": " FileHandler",
        "properties": [
            {
                "key": "version",
                "value": "2"
            }
        ]
    }
]
```

#### allowPublicClient 属性

| 鍵 | 値の型 |
| --- | --- |
| allowPublicClient | ブール値 |

フォールバック アプリケーションの種類を指定します。 Microsoft Entra ID は、既定では replyUrlsWithType からアプリケーションの種類を推測します。 Microsoft Entra ID がクライアント アプリの種類を判断できない特定のシナリオがあります。 たとえば、このようなシナリオの 1 つは、HTTP 要求が URL リダイレクトなしで行われる [ROPC](https://tools.ietf.org/html/rfc6749#section-4.3) フローです)。 そのような場合、Microsoft Entra ID では、このプロパティの値に基づいて、アプリケーションの種類を解釈します。 この値が true に設定されている場合、フォールバック アプリケーションの種類は、モバイル デバイス上で実行されているインストール済みのアプリなど、パブリック クライアントとして設定されます。 既定値は false です。これは、フォールバック アプリケーションの種類が、Web アプリなどの機密クライアントであることを意味します。

例:

```json
"allowPublicClient": false
```

#### appId 属性

| 鍵 | 値の型 |
| --- | --- |
| アプリID | 糸 |

Microsoft Entra ID によってアプリに割り当てられた一意識別子を指定します。

例:

```json
"appId": "00001111-aaaa-2222-bbbb-3333cccc4444"
```

#### appRoles 属性

| 鍵 | 値の型 |
| --- | --- |
| appRoles | コレクション |

アプリが宣言する可能性のあるロールのコレクションを指定します。 これらのロールは、ユーザー、グループ、またはサービス プリンシパルに割り当てることができます。 詳細な例と情報については、「 [アプリケーションにアプリ ロールを追加し、トークンで受け取る」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)。

アプリ ロールと公開された委任されたアクセス許可スコープは、アプリケーションまたはサービス プリンシパルごとに既定の制限である 700 個のアクセス許可定義を共有します。 無効な定義もカウントされます。 制限を超える既存のオブジェクトのルールと動作のカウントについては、「 [アプリ ロール](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps#app-role-limits) の制限」を参照してください。

例:

```json
"appRoles": [
    {
        "allowedMemberTypes": [
            "User"
        ],
        "description": "Read-only access to device information",
        "displayName": "Read Only",
        "id": "aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb",
        "isEnabled": true,
        "value": "ReadOnly"
    }
]
```

#### errorUrl 属性

| 鍵 | 値の型 |
| --- | --- |
| エラーURL | 糸 |

サポートされていません。

#### groupMembershipClaims 属性

| 鍵 | 値の型 |
| --- | --- |
| groupMembershipClaims | 糸 |

アプリが期待する、ユーザーまたは OAuth 2.0 アクセス トークンで発行される `groups` 要求を構成します。 この属性を設定するには、次のいずれかの有効な文字列値を使用します。

- `"None"`
- `"SecurityGroup"`(セキュリティ グループと Microsoft Entra ロールの場合)
- `"ApplicationGroup"` (このオプションには、アプリケーションに割り当てられているグループのみが含まれます)
- `"DirectoryRole"` (ユーザーがメンバーになっている Microsoft Entra ディレクトリ ロールを取得します)
- `"All"` (これは、サインイン ユーザーがメンバーになっているすべてのセキュリティ グループ、配布グループ、Microsoft Entra ディレクトリ ロールを取得します)。

例:

```json
"groupMembershipClaims": "SecurityGroup"
```

#### optionalClaims 属性

| 鍵 | 値の型 |
| --- | --- |
| optionalClaims | 糸 |

この特定のアプリのセキュリティ トークン サービスによってトークンで返される省略可能な要求。

個人アカウントと Microsoft Entra ID の両方をサポートするアプリでは、省略可能な要求を使用できません。 ただし、v2.0 エンドポイントを使用して Microsoft Entra ID のみに登録されたアプリは、マニフェストで要求した省略可能な要求を取得することができます。 詳細については、「 [省略可能な要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)」を参照してください。

例:

```json
"optionalClaims": null
```

#### identifierUris 属性

| 鍵 | 値の型 |
| --- | --- |
| identifierUris | 文字列配列 |

Microsoft Entra テナントまたは検証済みの顧客所有ドメイン内で Web アプリを一意に識別するユーザー定義 URI。 アプリケーションをリソース アプリとして使用する場合、リソースを一意に識別してアクセスするために、identifierUri 値が使用されます。 パブリック クライアント アプリケーションは、identifierUris の値を持つことはできません。

次の API および HTTP スキームベースのアプリケーション ID URI 形式がサポートされます。 表の後の一覧の説明に従って、プレースホルダーの値を置き換えてください。

| サポートされるアプリケーション IDURI 形式 | アプリ ID URI の例 |
| --- | --- |
| *api://&lt;appId&gt;* | *api://aaaabbbb-0000-cccc-1111-dddd2222eeee* |
| *api://&lt;tenantId&gt;/&lt;appId&gt;* | *api://aaaabbbb-0000-cccc-1111-dddd2222eeee/00001111-aaaa-2222-bbbb-3333cccc4444* |
| *api://&lt;tenantId&gt;/&lt;string&gt;* | *api://aaaabbbb-0000-cccc-1111-dddd2222eeee/api* |
| *api://&lt;string&gt;/&lt;appId&gt;* | *api://productapi/00001111-aaaa-2222-bbbb-3333cccc4444* |
| *https://&lt;tenantInitialDomain&gt;.onmicrosoft.com/&lt;string&gt;* | *`https://contoso.onmicrosoft.com/productsapi`* |
| *https://&lt;verifiedCustomDomain&gt;/&lt;string&gt;* | *`https://contoso.com/productsapi`* |
| *https://&lt;string&gt;.&lt;verifiedCustomDomain&gt;* | *`https://product.contoso.com`* |
| *https://&lt;string&gt;.&lt;verifiedCustomDomain&gt;/&lt;string&gt;* | *`https://product.contoso.com/productsapi`* |
| *api://&lt;string&gt;.&lt;verifiedCustomDomainOrInitialDomain&gt;/&lt;string&gt;* | *`api://contoso.com/productsapi`* |

- *&lt;appId&gt;* - アプリケーション オブジェクトのアプリケーション識別子 (appId) プロパティ。
- *&lt;string&gt;* - ホストまたは API パス セグメントの文字列値。
- *&lt;tenantId&gt;* - Azure 内のテナントを表すために Azure によって生成された GUID。
- *&lt;tenantInitialDomain&gt;* - *&lt;tenantInitialDomain&gt;.onmicrosoft.com*。*ここで、&lt;tenantInitialDomain&gt; はテナント*の作成時にテナント作成者が指定した初期ドメイン名です。
- *&lt;verifiedCustomDomain&gt;* - Microsoft Entra テナント用に構成 [された検証済みのカスタム ドメイン](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain) 。

注

*api://* スキームを使用する場合は、"api://" の直後に文字列値を追加します。 たとえば、 *api://&lt;string&gt;*。 その文字列値には、GUID または任意の文字列を指定できます。 GUID 値を追加する場合は、アプリ ID またはテナント ID と一致する必要があります。 文字列値を使用する場合は、テナントの検証済みのカスタム ドメインまたは初期ドメインを使用する必要があります。 *api://&lt;appId&gt;* を使用することをお勧めします。

重要

アプリケーション ID URI の値は、スラッシュ "/" 文字で終わる必要があります。

重要

アプリケーション ID URI の値は、テナント内で一意である必要があります。

例:

```json
"identifierUris": "https://contoso.onmicrosoft.com/00001111-aaaa-2222-bbbb-3333cccc4444"
```

#### informationalUrls 属性

| 鍵 | 値の型 |
| --- | --- |
| informationalUrls | 糸 |

アプリのサービス利用規約とプライバシーに関する声明へのリンクを指定します。 サービス利用規約とプライバシーに関する声明は、ユーザーの同意エクスペリエンスからユーザーに提示されます。 詳細については、「 [方法: 登録済みの Microsoft Entra アプリのサービス利用規約とプライバシーに関する声明を追加する」](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-terms-of-service-privacy-statement)を参照してください。

例:

```json
"informationalUrls": {
    "termsOfService": "https://MyRegisteredApp/termsofservice",
    "support": "https://MyRegisteredApp/support",
    "privacy": "https://MyRegisteredApp/privacystatement",
    "marketing": "https://MyRegisteredApp/marketing"
}
```

#### keyCredentials 属性

| 鍵 | 値の型 |
| --- | --- |
| keyCredentials | コレクション |

アプリで割り当てられた資格情報、文字列ベースの共有シークレット、および X.509 証明書への参照を保持します。 これらの資格情報は、アクセス トークンを要求するときに使用されます (そのアプリがリソースとしてではなく、クライアントとして機能している場合)。

例:

```json
"keyCredentials": [
    {
        "customKeyIdentifier": null,
        "endDateTime": "2018-09-13T00:00:00Z",
        "keyId": "<guid>",
        "startDateTime": "2017-09-12T00:00:00Z",
        "type": "AsymmetricX509Cert",
        "usage": "Verify",
        "value": null
    }
]
```

#### knownClientApplications 属性

| 鍵 | 値の型 |
| --- | --- |
| knownClientApplications | 文字列配列 |

クライアント アプリとカスタム Web API アプリの 2 つの部分を含むソリューションがある場合に、同意をバンドルするために使用されます。 この値にクライアント アプリの appID を入力すると、ユーザーは、クライアント アプリに 1 回同意するだけで済みます。 クライアントへの同意が Web API への暗黙的な同意を意味することが Microsoft Entra ID によって認識されます。 クライアントと Web API の両方のサービス プリンシパルが同時に自動でプロビジョニングされます。 クライアントと Web API アプリの両方が同じテナントに登録されている必要があります。

例:

```json
"knownClientApplications": ["00001111-aaaa-2222-bbbb-3333cccc4444"]
```

#### logoUrl 属性

| 鍵 | 値の型 |
| --- | --- |
| logoUrl | 糸 |

アップロードされたロゴへの CDN URL を指す値のみを読み取ります。

例:

```json
"logoUrl": "https://MyRegisteredAppLogo"
```

#### logoutUrl 属性

| 鍵 | 値の型 |
| --- | --- |
| logoutUrl | 糸 |

アプリからサインアウトするための URL。

例:

```json
"logoutUrl": "https://MyRegisteredAppLogout"
```

#### name 属性

| 鍵 | 値の型 |
| --- | --- |
| 名前 | 糸 |

アプリの表示名。

例:

```json
"name": "MyRegisteredApp"
```

#### oauth2AllowImplicitFlow 属性

| 鍵 | 値の型 |
| --- | --- |
| oauth2AllowImplicitFlow | ブール値 |

この Web アプリで OAuth2.0 暗黙的フロー アクセス トークンを要求できるかどうかを指定します。 既定値は false です。 このフラグは、ブラウザーベースのアプリ (JavaScript シングルページ アプリなど) に使用されます。 詳細については、目次に「`OAuth 2.0 implicit grant flow`」と入力し、暗黙的フローに関するトピックを表示します。 ただし、SPA でも暗黙的な許可を使用することはお勧めしません。PKCE で [承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) を使用することをお勧めします。

例:

```json
"oauth2AllowImplicitFlow": false
```

#### oauth2AllowIdTokenImplicitFlow 属性

| 鍵 | 値の型 |
| --- | --- |
| oauth2AllowIdTokenImplicitFlow | ブール値 |

この Web アプリで OAuth2.0 暗黙的フロー ID トークンを要求できるかどうかを指定します。 既定値は false です。 このフラグは、ブラウザーベースのアプリ (JavaScript シングルページ アプリなど) に使用されます。 ただし、SPA でも暗黙的な許可を使用することはお勧めしません。PKCE で [承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) を使用することをお勧めします。

Microsoft Graph アプリ マニフェストでは、この属性は、`enableIdTokenIssuance`属性の`implicitGrantSettings` プロパティの`web` プロパティに置き換えられます。

例:

```json
"oauth2AllowIdTokenImplicitFlow": false
```

#### oauth2Permissions 属性

| 鍵 | 値の型 |
| --- | --- |
| oauth2Permissions | コレクション |

Web API (リソース) アプリがクライアント アプリに公開する OAuth 2.0 アクセス許可スコープのコレクションを指定します。 これらのアクセス許可スコープは、同意中にクライアント アプリに付与できます。

例:

```json
"oauth2Permissions": [
    {
        "adminConsentDescription": "Allow the app to access resources on behalf of the signed-in user.",
        "adminConsentDisplayName": "Access resource1",
        "id": "<guid>",
        "isEnabled": true,
        "type": "User",
        "userConsentDescription": "Allow the app to access resource1 on your behalf.",
        "userConsentDisplayName": "Access resources",
        "value": "user_impersonation"
    }
]
```

#### oauth2RequiredPostResponse 属性

| 鍵 | 値の型 |
| --- | --- |
| oauth2RequiredPostResponse | ブール値 |

OAuth 2.0 トークン要求の一部として、Microsoft Entra ID が GET 要求ではなく、POST 要求を許可するかどうかを指定します。 既定値は false です。これは、GET 要求のみが許可されることを指定します。

例:

```json
"oauth2RequirePostResponse": false
```

#### parentalControlSettings 属性

| 鍵 | 値の型 |
| --- | --- |
| parentalControlSettings | 糸 |

- `countriesBlockedForMinors` は、未成年者に関してアプリがブロックされる国/地域を指定します。
- `legalAgeGroupRule` は、アプリのユーザーに適用される法的年齢グループ ルールを指定します。 `Allow`、`RequireConsentForPrivacyServices`、`RequireConsentForMinors`、`RequireConsentForKids`、`BlockMinors` のいずれかに設定できます。

例:

```json
"parentalControlSettings": {
    "countriesBlockedForMinors": [],
    "legalAgeGroupRule": "Allow"
}
```

#### passwordCredentials 属性

| 鍵 | 値の型 |
| --- | --- |
| passwordCredentials | コレクション |

`keyCredentials` プロパティの説明を参照してください。

例:

```json
"passwordCredentials": [
    {
        "customKeyIdentifier": null,
        "displayName": "Generated by App Service",
        "endDateTime": "2022-10-19T17:59:59.6521653Z",
        "hint": "Nsn",
        "keyId": "<guid>",
        "secretText": null,
        "startDateTime": "2022-10-19T17:59:59.6521653Z"
    }
]
```

#### preAuthorizedApplications 属性

| 鍵 | 値の型 |
| --- | --- |
| preAuthorizedApplications | コレクション |

暗黙的に同意するアプリケーションと要求されたアクセス許可がリストされます。 管理者がアプリケーションに同意する必要があります。 preAuthorizedApplications では、ユーザーが要求されたアクセス許可に同意する必要はありません。 PreAuthorizedApplications でリストされるアクセス許可にはユーザーの同意は必要ありません。 しかし、preAuthorizedApplications にリストされていない追加の要求されたアクセス許可にはユーザーの同意が必要です。

例:

```json
"preAuthorizedApplications": [
    {
        "appId": "00001111-aaaa-2222-bbbb-3333cccc4444",
        "permissionIds": [
            "aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb"
        ]
    }
]
```

#### publisherDomain 属性

| 鍵 | 値の型 |
| --- | --- |
| publisherDomain | 糸 |

アプリケーションの確認された発行元のドメイン。 読み取り専用です。

例:

```json
"publisherDomain": "{tenant}.onmicrosoft.com"
```

#### replyUrlsWithType 属性

| 鍵 | 値の型 |
| --- | --- |
| replyUrlsWithType | コレクション |

この複数値プロパティには、トークンを返すときに Microsoft Entra ID が送信先として受け入れる登録済みの redirect\_uri 値の一覧が保持されます。 各 URI 値には、関連付けられているアプリの種類の値を含める必要があります。 サポートされる種類の値は次のとおりです。

- `Web`
- `InstalledClient`
- `Spa`

詳細については、 [replyUrl の制限事項と制限事項に関するページを](https://learn.microsoft.com/ja-jp/entra/identity-platform/reply-url)参照してください。

例:

```json
"replyUrlsWithType": [
    {
        "url": "https://localhost:4400/services/office365/redirectTarget.html",
        "type": "InstalledClient"
    }
]
```

#### requiredResourceAccess 属性

| 鍵 | 値の型 |
| --- | --- |
| requiredResourceAccess | コレクション |

動的な同意では、静的な同意を使用しているユーザーに対する管理者の同意エクスペリエンスおよびユーザーの同意エクスペリエンスが `requiredResourceAccess` によって作動します。 ただし、このパラメーターを使用しても、一般的な場合のユーザーの同意エクスペリエンスは促進されません。

- `resourceAppId` は、アプリがアクセスする必要があるリソースの一意識別子です。 この値は、ターゲット リソース アプリで宣言された appId に等しくなるようにしてください。
- `resourceAccess` は、指定されたリソースに対してアプリが必要とする OAuth2.0 アクセス許可スコープとアプリ ロールを格納する配列です。 指定されたリソースの `id` と `type` の値が格納されます。

例:

```json
"requiredResourceAccess": [
    {
        "resourceAppId": "00000002-0000-0000-c000-000000000000",
        "resourceAccess": [
            {
                "id": "311a71cc-e848-46a1-bdf8-97ff7156d8e6",
                "type": "Scope"
            }
        ]
    }
]
```

#### samlMetadataUrl 属性

| 鍵 | 値の型 |
| --- | --- |
| samlMetadataUrl | 糸 |

アプリの SAML メタデータへの URL。

例:

```json
"samlMetadataUrl": "https://MyRegisteredAppSAMLMetadata"
```

#### signInUrl 属性

| 鍵 | 値の型 |
| --- | --- |
| signInUrl | 糸 |

アプリのホーム ページへの URL を指定します。

例:

```json
"signInUrl": "https://MyRegisteredApp"
```

#### signInAudience 属性

| 鍵 | 値の型 |
| --- | --- |
| signInAudience | 糸 |

現在のアプリケーションでサポートされる Microsoft アカウントを指定します。 サポートされる値は次のとおりです。

- `AzureADMyOrg` - 自分の組織の Microsoft Entra テナント (たとえば、シングル テナント) に、Microsoft の職場アカウントまたは学校アカウントを持つユーザー
- `AzureADMultipleOrgs` - 任意の組織の Microsoft Entra テナント (たとえば、マルチテナント) に、Microsoft の職場アカウントまたは学校アカウントを持つユーザー
- `AzureADandPersonalMicrosoftAccount` - 個人用の Microsoft アカウント、または任意の組織の Microsoft Entra テナントに職場アカウントまたは学校アカウントを持つユーザー
- `PersonalMicrosoftAccount` - Xbox や Skype などのサービスのサインインに使用する個人用アカウント。

例:

```json
"signInAudience": "AzureADandPersonalMicrosoftAccount"
```

#### tags 属性

| 鍵 | 値の型 |
| --- | --- |
| タグ | 文字列配列 |

アプリケーションの分類と特定に使用できるカスタム文字列。

個々のタグは、1 ~ 256 文字 (両端を含む) である必要があります。 空白や重複するタグは使用できません。 一般的なマニフェスト サイズの制限に従って、追加できるタグの数に特定の制限はありません。

例:

```json
"tags": [
    "ProductionApp"
]
```

### 一般的な問題

#### マニフェストの制限

個々のコレクションにも制限があります。 アプリ ロールと公開された委任されたアクセス許可スコープは、集計マニフェストの制限とは別に、既定の制限である 700 個のアクセス許可定義を共有します。 「 [アプリ ロールの制限」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps#app-role-limits)参照してください。

アプリケーション マニフェストには、appRoles、keyCredentials、knownClientApplications、identifierUris、redirectUris、requiredResourceAccess、oauth2Permissions など複数の属性があり、コレクションと呼ばれています。 任意のアプリケーションの完全なアプリケーション マニフェスト内では、すべてのコレクションを組み合わせたときのエントリの合計数は 1200 個に制限されています。 アプリケーション マニフェストで 100 個のリダイレクト URI を以前に指定した場合、マニフェストを構成する他の組み合わされたコレクション全体で使用できるエントリ数は残りの 1,100 個です。

注

アプリケーション マニフェストに 1,200 を超えるエントリを追加しようとすると、 **"アプリケーション xxxxxx の更新に失敗しました。エラーの詳細: マニフェストのサイズが制限を超えています。値の数を減らして、要求を再試行してください。**

#### サポート外の属性

アプリケーション マニフェストは、Microsoft Entra ID の基礎となっているアプリケーション モデルのスキーマを表しています。 基礎となるスキーマの進化に応じて、マニフェスト エディターは新しいスキーマを反映するように随時更新されます。 このため、アプリケーション マニフェストに新しい属性が表示される場合があります。 まれに、既存の属性が構文上またはセマンティックに変更されていたり、以前に存在していた属性がサポートされなくなっていたりする場合があります。 たとえば、アプリの登録に新しい属性が表示されます。これは、 [アプリ登録](https://go.microsoft.com/fwlink/?linkid=2083908) (レガシ) エクスペリエンスで別の名前で認識されます。

| アプリの登録 (レガシ) | アプリの登録 |
| --- | --- |
| `availableToOtherTenants` | `signInAudience` |
| `displayName` | `name` |
| `errorUrl` | - |
| `homepage` | `signInUrl` |
| `objectId` | `Id` |
| `publicClient` | `allowPublicClient` |
| `replyUrls` | `replyUrlsWithType` |

これらの属性の説明については、 マニフェストリファレンス セクションを参照してください。

以前にダウンロードしたマニフェストをアップロードしようとすると、次のいずれかのエラーが表示される場合があります。 マニフェスト エディターで現在サポートされている新しいバージョンのスキーマが、アップロードしようとしているスキーマと一致していないためにこのエラーが発生している可能性があります。

- "xxxxxx アプリケーションを更新できませんでした。 エラーの詳細:無効なオブジェクト識別子 'undefined' です。 []."
- "xxxxxx アプリケーションを更新できませんでした。 エラーの詳細:指定した 1 つ以上のプロパティ値が無効です。 []."
- "xxxxxx アプリケーションを更新できませんでした。 エラーの詳細:この API バージョンで更新用に availableToOtherTenants を設定することはできません。 []."
- "xxxxxx アプリケーションを更新できませんでした。 エラーの詳細:'replyUrls' プロパティの更新は、このアプリケーションでは許可されていません。 代わりに、'replyUrlsWithType' プロパティを使用してください。 []."
- "xxxxxx アプリケーションを更新できませんでした。 エラーの詳細:型名のない値が見つかりましたが、使用できる必要な型がありません。 モデルが指定されている場合、ペイロード内の値ごとに型が必要です。その型は、ペイロードで指定できる型か、呼び出し元による明示的な型か、親値から暗黙的に推定される型にすることができます。 []"

これらのエラーのいずれかが表示された場合、以下の操作を実行することをお勧めします。

1. 以前にダウンロードしたマニフェストのアップロードではなく、マニフェスト エディターで個別に属性を編集します。 関心のある属性を正常に編集できるように、 マニフェスト参照 テーブルを使用して、古い属性と新しい属性の構文とセマンティクスを理解します。
2. ワークフローで後で使用するためにソース リポジトリにマニフェストを保存する必要がある場合は、リポジトリに保存されたマニフェストを、 **アプリ登録** エクスペリエンスに表示されるマニフェストと再調整することをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-breaking-changes"} -->
## 更新プログラムと破壊的変更 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-breaking-changes
- Summary: アプリケーションに影響を与える可能性があるMicrosoft ID プラットフォームの変更について説明します。

Microsoft は、セキュリティ、使いやすさ、標準へのコンプライアンスを向上させるために、Microsoft ID プラットフォームの機能を定期的に追加および変更します。

特に記載がない限り、ここで説明する変更は、指定された変更の有効日の後に登録されたアプリケーションにのみ適用されます。

この記事を定期的に調べて、以下の内容を確認してください。

- 既知の問題と修正
- プロトコルの変更
- 非推奨の機能

Tip

このページの更新に関する通知を受け取るには、この URL を RSS フィード リーダーに追加してください。`https://learn.microsoft.com/api/search/rss?search=%22Azure+Active+Directory+breaking+changes+reference%22&locale=en-us`

### 2024 年 8 月

#### フェデレーション ID 資格情報で大文字と小文字が区別される照合が使用されるようになりました

**有効日:** 2024 年 9 月

**影響を受けたプロトコル:** ワークロード ID フェデレーション

**変更**

以前は、外部 IdP によって Microsoft Entra ID に送信されたトークンに含まれる値と`issuer`、フェデレーション ID 資格情報 (FIC) `subject``audience`、および値を照合`issuer``subject`するときに、大文字と`audience`小文字を区別しない照合が使用されていました。 よりきめ細かな制御を顧客に提供するために、大文字と小文字を区別した照合の適用に切り替えています。

無効な例:

- トークンの件名: `repo:contoso/contoso-org:ref:refs/heads/main`
- FIC の件名: `repo:Contoso/Contoso-Org:ref:refs/heads/main`

これら 2 つのサブジェクト値は大文字と小文字が区別されないので、検証は失敗します。 同じメカニズムが適用 `issuer` され、 `audience` 検証されます。

この変更は、最初に後に作成された `August 14th, 2024`アプリケーションまたはマネージド ID に適用されます。 非アクティブなアプリケーションまたはマネージド ID は、その期間`August 1st, 2024``August 31st, 2024`の間にアプリケーションまたはマネージド ID によって行われたワークロード ID フェデレーション要求がゼロであることによって決定され、開始時`September 27th, 2024`に大文字と小文字を区別する照合を使用する必要があります。 アクティブなアプリケーションの場合、大文字と小文字が区別される照合は後日伝達されます。

大文字と小文字の区別によるエラーをより適切に強調表示するために、`AADSTS700213`のエラー メッセージを改良しています。 次に、次の状態になります。

```
`AADSTS700213: No matching federated identity record found for presented assertion subject '{subject}'. Please note that matching is done using a case-sensitive comparison. Check your federated identity credential Subject, Audience, and Issuer against the presented assertion.` 
```

プレースホルダー `'{subject}'` は、外部 IdP から Microsoft Entra ID に送信されるトークンに含まれるサブジェクト要求の値を提供します。 このエラー テンプレートは、大文字と小文字を区別しないエラーの周囲 `issuer` と `audience` 検証にも使用されます。 このエラーが発生した場合は、エラーに対応するフェデレーション ID 資格情報、または`issuer`エラーに`subject``audience`一覧表示されているフェデレーション ID 資格情報を見つけ、対応する値が大文字と小文字を区別する観点から同等であることを確認する必要があります。 不一致がある場合は、FIC の現在 `issuer`の値、 `subject`または `audience` 値を、エラー メッセージに `issuer`含まれていた 、 `subject`または `audience` 値に置き換える必要があります。

Note

GitHub Actions を使用し、このエラーが発生するAzure アプリサービスのお客様の場合 このガイダンスは、Azure アプリ サービスのシナリオにのみ適用されます。 別のシナリオでこのエラーが発生した場合は、上記のガイダンスを参照してください。

### 2024 年 6 月

#### アプリケーションは 1 つのディレクトリに登録する必要がある

**発効日**: 2024 年 6 月

**影響を受けたエンドポイント**: v2.0 と v1.0

**影響を受けたプロトコル**: すべてのフロー

**変更**

以前は、Microsoft Entra アプリ登録エクスペリエンス[を使用して](https://aka.ms/ra/prod)アプリケーションを登録するときに、ユーザーが個人の Microsoft アカウント (MSA) でサインインした場合、アプリケーションを自分の個人用アカウントにのみ関連付ける選択をできました。 つまり、アプリケーションはディレクトリ ("テナント" または "組織" とも呼ばれます) に関連付けられていないか、または含まれません。 ただし、2024 年 6 月以降は、すべてのアプリケーションを 1 つのディレクトリに登録する必要があります。 これは、既存のディレクトリ、または個人の Microsoft アカウント ユーザーが Microsoft Entra アプリケーションやその他の Microsoft リソースを格納するために作成する新しいディレクトリです。 ユーザーは、Microsoft 365 開発者プログラム[に参加するか](https://aka.ms/signUpForAzure)[、Azure](https://aka.ms/joinM365DeveloperProgram) にサインアップすることで、この目的に使用する新しいディレクトリを簡単に作成できます。

アプリケーションを個人用アカウントに関連付けるのではなく、ディレクトリに登録すると、さまざまな利点があります。 これらには次のものが含まれます。

- ディレクトリに登録されているアプリケーションには、アプリに複数の所有者を追加する機能や、アプリを [発行元が確認](https://learn.microsoft.com/ja-jp/entra/identity-platform/publisher-verification-overview) する機能など、より多くの機能があります。
- アプリケーションは、開発者が使用する他の Microsoft リソース (Azure リソースなど) と同じ場所にあります。
- アプリケーションは、回復性の向上の利点を受け取ります。

これは、個人用アカウントにのみ関連付けられている既存のアプリケーションを含め、既存のアプリケーションには影響しません。 新しいアプリケーションを登録する機能のみが影響を受けます。

### 2023 年 10 月

#### 更新された RemoteConnect UX プロンプト

**発効日**: 2023 年 10 月

**影響を受けたエンドポイント**: v2.0 と v1.0

**影響を受けたプロトコル**: RemoteConnect

RemoteConnect は、[プライマリ更新トークン](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-primary-refresh-token)など、Microsoft 認証ブローカーと Microsoft Intune 関連のシナリオに使用されるクロスデバイス フローです。 フィッシング攻撃を防ぐために、RemoteConnect フローは更新された UX 言語を受け取り、フローの正常な完了時にリモート デバイス (フローを開始したデバイス) が組織で使用されるすべてのアプリケーションにアクセスできることを呼び出しています。

表示されるプロンプトは次のようになります。

[Image: [You will be signed in on a remote device or service, you will be signed in a remote device or service, you to access any apps used by your organization](リモート デバイスまたはサービスでサインインし、組織で使用されるすべてのアプリにアクセスできるようにする) という更新されたリモート接続プロンプトのスクリーンショット。]

### 2023 年 6 月

#### 未確認のドメイン所有者を持つ電子メール要求の省略

**発効日**: 2023 年 6 月

**影響を受けたエンドポイント**: v2.0 と v1.0

**変更**

**マルチテナント アプリケーション**の場合、トークン ペイロードで省略可能な`email`要求が要求されると、ドメイン所有者が検証されていない電子メールは既定で省略されます。

次の場合、電子メールはドメイン所有者を確認済みと見なされます。

1. ユーザー アカウントが存在するテナントにドメインが属しており、テナント管理者によってドメインの確認が行われた。
2. Microsoft アカウント (MSA) からの電子メールである。
3. Google アカウントからの電子メールである。
4. ワンタイム パスコード (OTP) フローを使用した認証に使用された電子メールである。

また、Facebook アカウントと SAML/WS-Fed アカウントには、検証済みドメインがないことに注意する必要があります。

### 2023 年 5 月

#### Power BI 管理者ロールの名称は Fabric 管理者に変更されます。

**発効日**: 2023 年 6 月

**影響を受けたエンドポイント**:

- roleDefinitions の一覧表示 - Microsoft Graph v1.0
- directoryRoles の一覧表示 - Microsoft Graph v1.0

**変更**

Power BI 管理者ロールの名前がファブリック管理者に変更されました。

2023 年 5 月 23 日、Microsoft は Microsoft Fabric を発表しました。Data Factory によるデータ統合エクスペリエンス、Synapse によるデータ エンジニアリング、データ ウェアハウス、データ サイエンス、リアルタイム分析エクスペリエンス、Power BI を使ったビジネス インテリジェンス (BI) を備えており、これらすべてがレイク中心の SaaS ソリューションでホストされています。 これらのエクスペリエンス用のテナントと容量の管理は、Fabric 管理ポータル (旧称は Power BI 管理ポータル) に一元化されています。

2023 年 6 月以降、このロールのスコープと責任の変化に合わせて、Power BI 管理者ロールの名前がファブリック管理者に変更されます。 Microsoft Entra ID、Microsoft Graph API、Microsoft 365、GDAP を含むすべてのアプリケーションには、今後数週間で新しいロール名が反映される予定です。

アプリケーション コードやスクリプトでは、ロール名や表示名に基づいて決定を下さないように注意してください。

### 2021 年 12 月

#### AD FS ユーザーには、正しいユーザーがサインインしていることを確認するための追加のログイン プロンプトが表示されます。

**発効日**: 2021 年 12 月

**影響を受けたエンドポイント**: 統合Windows認証

**影響を受けたプロトコル**: 統合Windows認証

**変更**

現在、ユーザーは認証のために AD FS に送られると、AD FS とのセッションが既に存在するアカウントに自動的にサインインさせられます。 この自動サインインは、ユーザーが別のユーザー アカウントにサインインするつもりであっても発生します。 この誤ったサインインの発生頻度を減らすために、12 月より、Windows の Web アカウント マネージャーがサインイン時にサインインに特定のユーザーが必要であることを示すパラメーター `prompt=login` を Microsoft Entra ID に提供した場合、Microsoft Entra ID は AD FS にパラメーター `login_hint` を送信するようになります。

上記の要件が満たされている場合 (サインインに向けてユーザーを Microsoft Entra ID に送信するために WAM が使用され、`login_hint` が含まれており、[ユーザーのドメインの AD FS インスタンスが `prompt=login` をサポートしている場合](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/ad-fs-prompt-login))、ユーザーは自動的にサインインされません。代わりに AD FS にサインインし続けるユーザー名を指定する必要があります。 既存の AD FS セッションにサインインする場合は、ログイン プロンプトの下に表示される [現在のユーザーとして続行] オプションを選択できます。 それ以外の場合は、サインインに使用するユーザー名で続行できます。

この変更は、2021 年 12 月、数週間にかけて展開されます。 次の場合、サインインの動作は変更されません。

- IWA を直接使用するアプリケーション
- OAuth を使用するアプリケーション
- AD FS インスタンスにフェデレーションされていないドメイン

### 2021 年 10 月

#### 対話型認証中にエラー 50105 が`interaction_required`返されない問題を修正しました

**発効日**: 2021 年 10 月

**影響を受けたエンドポイント**: v2.0 と v1.0

**影響を受けたプロトコル**: ユーザー[割り当てを必要とする](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/what-is-access-management#requiring-user-assignment-for-an-app)アプリのすべてのユーザー フロー

**変更**

割り当てられていないユーザーが、管理者がユーザー割り当てを要求するとマークしたアプリにサインインしようとすると、エラー 50105 (現在の指定) が生成されます。 これは一般的なアクセス制御パターンであり、ユーザーは多くの場合、アクセスのブロックを解除するために割り当てを要求する管理者を見つける必要があります。 エラーには、`interaction_required`エラー応答を正しく処理する適切にコード化されたアプリケーションで無限ループを引き起こすバグが存在しました。 `interaction_required`は対話型認証を実行するようにアプリに指示しますが、その後もMicrosoft Entra ID`interaction_required`エラー応答が返されます。

エラー シナリオが更新されたので、非対話型認証 (`prompt=none`はUX を非表示にする場合) に、`interaction_required`エラー応答を使用して対話型認証を実行するようにアプリに指示されます。 その後の対話型認証では、Microsoft Entra ID がユーザーを保持し、エラーメッセージを直接表示して、ループが発生しないようにします。

アプリケーション コードでは、`AADSTS50105` のようなエラー コード文字列に基づいて決定を行うべきではないことに注意してください。 代わりに、[エラー処理に関するガイダンスに従い](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes#handling-error-codes-in-your-application)、応答の標準  フィールドにある `interaction_required` や `login_required` のような`error`を使用します。 他の応答フィールドは、問題のトラブルシューティングを行う人間による使用のみを目的としています。

エラー検索サービス `https://login.microsoftonline.com/error?code=50105` では、50105 エラーの現在のテキストと詳細を確認できます。

#### シングル テナント アプリケーションの AppId URI には、既定のスキームまたは検証済みドメインを使用する必要があります

**発効日**: 2021 年 10 月

**影響を受けたエンドポイント**: v2.0 と v1.0

**影響を受けたプロトコル**: すべてのフロー

**変更**

シングル テナント アプリケーションの場合、AppId URI を追加または更新すると、HTTPS スキームの URI のドメインが顧客テナントの検証済みドメイン リストに含まれるか、または Microsoft Entra ID によって提供される既定のスキーム (`api://{appId}`) がその値で使われているかが検証されます。 これにより、ドメインが検証済みドメイン リストに含まれない場合、または値で既定のスキームが使用されていない場合は、アプリケーションで AppID URI を追加できないおそれがあります。 検証済みドメインの詳細については、[カスタム ドメインのドキュメント](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain)を参照してください。

この変更は、AppID URI で未検証のドメインが使用されている既存のアプリケーションには影響しません。 検証が行われるのは、新しいアプリケーションの場合、または既存のアプリケーションで識別子 URI が更新されるか、新しいものが identifierUri コレクションに追加されるときだけです。 新しい制限は、2021 年 10 月 15 日より後にアプリの identifierUris コレクションに追加された URI にのみ適用されます。 2021 年 10 月 15 日に制限が有効になった時点でアプリケーションの identifierUris コレクションに既に存在している AppId URI は、そのコレクションに新しい URI が追加されても引き続き機能します。

検証チェックで要求に問題があった場合、作成および更新用のアプリケーション API からは HostNameNotOnVerifiedDomain を示す `400 badrequest` がクライアントに返されます。

次の API および HTTP スキームベースのアプリケーション ID URI 形式がサポートされます。 表の後の一覧の説明に従って、プレースホルダーの値を置き換えてください。

| サポートされるアプリケーション IDURI 形式 | アプリ ID URI の例 |
| --- | --- |
| *api://&lt;appId&gt;* | *api://aaaabbbb-0000-cccc-1111-dddd2222eeee* |
| *api://&lt;tenantId&gt;/&lt;appId&gt;* | *api://aaaabbbb-0000-cccc-1111-dddd2222eeee/00001111-aaaa-2222-bbbb-3333cccc4444* |
| *api://&lt;tenantId&gt;/&lt;string&gt;* | *api://aaaabbbb-0000-cccc-1111-dddd2222eeee/api* |
| *api://&lt;string&gt;/&lt;appId&gt;* | *api://productapi/00001111-aaaa-2222-bbbb-3333cccc4444* |
| *https://&lt;tenantInitialDomain&gt;.onmicrosoft.com/&lt;string&gt;* | *`https://contoso.onmicrosoft.com/productsapi`* |
| *https://&lt;verifiedCustomDomain&gt;/&lt;string&gt;* | *`https://contoso.com/productsapi`* |
| *https://&lt;string&gt;.&lt;verifiedCustomDomain&gt;* | *`https://product.contoso.com`* |
| *https://&lt;string&gt;.&lt;verifiedCustomDomain&gt;/&lt;string&gt;* | *`https://product.contoso.com/productsapi`* |
| *api://&lt;string&gt;.&lt;verifiedCustomDomainOrInitialDomain&gt;/&lt;string&gt;* | *`api://contoso.com/productsapi`* |

- *&lt;appId&gt;* - アプリケーション オブジェクトのアプリケーション識別子 (appId) プロパティ。
- *&lt;string&gt;* - ホストまたは API パス セグメントの文字列値。
- *&lt;tenantId&gt;* - Azure内のテナントを表すためにAzureによって生成される GUID。
- *&lt;tenantInitialDomain&gt;* - *&lt;tenantInitialDomain&gt;.onmicrosoft.com*。ここで*、&lt;tenantInitialDomain&gt; はテナント*の作成時にテナント作成者が指定した初期ドメイン名です。
- *&lt;verifiedCustomDomain&gt;* - Microsoft Entra テナント用に構成[された検証済みのカスタム ドメイン](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain)。

Note

*api://* スキームを使用している場合は、"api://" の直後に文字列値を追加します。 たとえば、*api://&lt;string&gt;* です。 その文字列値には、GUID または任意の文字列を指定できます。 GUID 値を追加する場合は、アプリ ID またはテナント ID と一致する必要があります。 文字列値を使用する場合は、テナントの検証済みのカスタム ドメインまたは初期ドメインを使用する必要があります。 *api://&lt;appId&gt;* を使用することをお勧めします。

Important

アプリケーション ID URI の値は、スラッシュ "/" 文字で終わる必要があります。

Important

アプリケーション ID URI の値は、テナント内で一意である必要があります。

Note

現在のテナント内でアプリ登録の identifierUris を削除しても問題はありませんが、identifierUris を削除すると、クライアントが他のアプリ登録で失敗する可能性があります。

### 2021 年 8 月

#### 条件付きアクセスは、明示的に要求されたスコープに対してのみトリガーされる

**発効日**: 2021 年 8 月。段階的なロールアウトは 4 月から開始されます。

**影響を受けたエンドポイント**: v2.0

**影響を受けたプロトコル**: [動的同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview#user-consent)を使用するすべてのフロー

現在、動的な同意が使用されているアプリケーションでは、名前を指定して `scope` パラメーターで要求されなかった場合でも、同意があるすべてのアクセス許可が付与されます。 たとえば、`user.read` のみが要求されているが、`files.read` に対する同意も含まれているアプリでは、`files.read` のために割り当てられている条件付きアクセス要件が強制的に渡される場合があります。

不要な条件付きアクセスのプロンプト数を減らすため、Microsoft Entra ID では、スコープがアプリケーションに提供される方法を変更し、明示的に要求されたスコープのみによって条件付きアクセスがトリガーされるようにします。 *all*スコープをトークンに含めるというMicrosoft Entra IDの以前の動作に依存しているアプリケーションは、要求されたかどうかに関係なく、スコープが不足しているために中断される可能性があります。

今後、アプリでは、混合したアクセス許可 (要求されたトークンと、同意はあるが、条件付きアクセスのプロンプトが必要ないもの) が含まれたアクセス トークンを受け取ります。 トークンに対するアクセスのスコープは、トークン応答の `scope` パラメーターに反映されます。

この変更は、この動作に対して、依存関係が確認されたものを除く、すべてのアプリを対象に行われます。 それらが追加の条件付きアクセス プロンプトに依存している可能性があるため、この変更から除外されている場合、開発者はアウトリーチを受け取ります。

**Examples**

アプリには、`user.read`、`files.readwrite`、および `tasks.read` に対する同意があります。 `files.readwrite` には条件付きアクセス ポリシーが適用されていますが、他の 2 つには適用されません。 アプリで `scope=user.read` に対するトークン要求が行われ、現在サインインしているユーザーが条件付きアクセス ポリシーを渡していない場合、結果として得られるトークンは `user.read` と `tasks.read` のアクセス許可を対象としたものになります。 `tasks.read` は、アプリに同意があり、条件付きアクセス ポリシーを適用する必要がないために含まれます。

次に、アプリで `scope=files.readwrite` が要求されると、テナントによって要求される条件付きアクセスがトリガーされ、条件付きアクセス ポリシーを満たすことができる対話型認証プロンプトの表示がアプリに対して強制されます。 返されるトークンには、3 つすべてのスコープが含まれます。

次に、アプリがその 3 つのスコープのいずれか (たとえば、`scope=tasks.read`) に対して最後の要求を行うと、Microsoft Entra ID では、ユーザーが `files.readwrite` に必要な条件付きアクセス ポリシーを既に完了していることを確認し、3 つすべてのアクセス許可が含まれたトークンを再び発行します。

### 2021年 6 月

#### デバイス コード フロー UX にアプリの確認プロンプトが含まれるようになります

**発効日**: 2021 年 6 月。

**影響を受けたエンドポイント**: v2.0 と v1.0

**影響を受けたプロトコル**: [デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-device-code)

フィッシング攻撃を防ぐために、デバイス コード フローに、ユーザーが予想するアプリにサインインしていることを検証するプロンプトが含まれるようになりました。

表示されるプロンプトは次のように表示されます。

[Image: 新しいプロンプト「Azure CLIにサインインしようとしていますか?」]

### 2020 年 5 月

#### バグ修正: Microsoft Entra ID が状態パラメーターを 2 回 URL エンコードしなくなります

**発効日**: 2021 年 5 月

**影響を受けたエンドポイント**: v1.0 と v2.0

**影響を受けたプロトコル**: `/authorize` エンドポイントにアクセスするすべてのフロー (暗黙的フローと承認コード フロー)

Microsoft Entra 承認応答でバグが見つかり、修正されました。 認証の `/authorize` 段階では、応答に要求からの `state` パラメーターが含まれます。これにより、アプリの状態が維持され、CSRF 攻撃を防ぐことができます。 `state` パラメーターがエンコードされた応答に、このパラメーターを挿入する前に、Microsoft Entra ID により、誤ってこのパラメーターがもう一度 URL エンコードされます。 これにより、アプリケーションが Microsoft Entra ID からの応答を誤って拒否する可能性があります。

Microsoft Entra ID によるこのパラメーターのダブルエンコードがなくなり、アプリで結果を正しく解析できるようになります。 この変更はすべてのアプリケーションに対して行われます。

#### Azure Government エンドポイントの変更

**発効日**:2020年5月5日(2020年6月終了)

**影響を受けたエンドポイント**: すべて

**影響を受けたプロトコル**: すべてのフロー

2018 年 6 月 1 日、Azure Government の公式 Microsoft Entra Authority が `https://login-us.microsoftonline.com` から `https://login.microsoftonline.us` に変更されました。 この変更は、Azure Government Microsoft Entra ID でもサービスが提供される Microsoft 365 GCC High および DoD にも適用されます。 米国政府テナント内でアプリケーションを所有している場合は、`.us` エンドポイントでユーザーをサインインさせるようにアプリケーションを更新する必要があります。

2020 年 5 月 5 日に、Microsoft Entra ID でエンドポイントの変更の適用が開始され、政府ユーザーはパブリック エンドポイント (`microsoftonline.com`) を使用して米国政府テナントでホストされているアプリにサインインできなくなります。 影響を受けるアプリでは、`AADSTS900439` - `USGClientNotSupportedOnPublicEndpoint` エラーが表示されるようになります。 このエラーは、アプリがパブリック クラウド エンドポイントで米国政府ユーザーのサインインを試みていることを示します。 アプリがパブリック クラウド テナント内にあり、米国政府ユーザーのサポートを意図している場合は、[それらのユーザーを明示的にサポートするようにアプリを更新する](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud)必要があります。 これには、米国政府機関向けクラウドで新しいアプリの登録を作成することが必要になる場合があります。

この変更の適用は、米国政府のクラウドからアプリケーションにサインインするユーザーの頻度に基づいて、段階的なロールアウトを使用して行われます。米国政府ユーザーがサインインする頻度の少ないアプリは最初に適用され、米国政府ユーザーが頻繁に使用するアプリは最後に適用されます。 2020 年 6 月には、すべてのアプリで適用が完了するものと思われます。

詳細については、[この移行に関する Azure Government ブログ記事](https://devblogs.microsoft.com/azuregov/azure-government-aad-authority-endpoint-update/)を参照してください。

### 2020 年 3 月

#### ユーザーのパスワードは、256 文字に制限されます。

**発効日**: 2020 年 3 月 13 日

**影響を受けたエンドポイント**: すべて

**影響を受けたプロトコル**: すべてのユーザー フロー。

Microsoft Entra ID に直接サインインし、パスワードが 256 文字を超えるユーザー (AD FS のようなフェデレーション IDP ではない) は、サインインする前にパスワードの変更を求められます。 管理者は、ユーザーのパスワード リセットを支援するように要求される場合があります。

サインイン ログのエラーは、*AADSTS 50052: InvalidPasswordExceedsMaxLength* とほぼ同じです。

メッセージ: `The password entered exceeds the maximum length of 256. Please reach out to your admin to reset the password.`

Remediation:

パスワードが許可されている最大長を超えているため、ユーザーはログインできません。 パスワードをリセットするには、管理者に連絡する必要があります。 テナントで SSPR が有効になっている場合は、[パスワードを忘れた場合] のリンクを使用してパスワードをリセットできます。

### 2020 年 2 月

#### ログイン エンドポイントからのすべての HTTP リダイレクトに空のフラグメントが追加されます。

**発効日**: 2020 年 2 月 8 日

**影響を受けたエンドポイント**: v1.0 と v2.0 の両方

**影響を受けたプロトコル**: `response_type=query` を使用する OAuth フローと OIDC フロー -これは、場合によっては [承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) と [暗黙的フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow)を対象とします。

認証応答が HTTP リダイレクトを介して *login.microsoftonline.com* からアプリケーションに送信されると、サービスは応答 URL に空のフラグメントを追加します。 これにより、ブラウザーで認証要求内の既存のフラグメントがすべて消去され、リダイレクト攻撃のクラスを防止できます。 アプリはこの動作に依存しないようにしてください。

### 2019 年 8 月

#### POST フォームのセマンティクスがより厳密に適用され、スペースおよび引用符は無視されます

**発効日**: 2019 年 9 月 2 日

**影響を受けたエンドポイント**: v1.0 と v2.0 の両方

**影響を受けたプロトコル**: 任意の場所で POST が使用されます ([クライアント資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)、 [承認コードの利用](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)、 [ROPC](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc)、 [OBO](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow)、 [更新トークンの引き換え](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#refresh-the-access-token))

2019 年 9 月 2 日の週から、POST メソッドを使用する認証要求は、より厳格な HTTP 標準を使用して検証されます。 具体的には、スペースと二重引用符 (") が要求フォームの値から削除されなくなります。 これらの変更によって、既存のクライアントが中断されることはなく、Microsoft Entra ID に送信された要求は毎回確実に処理されます。 今後 (上記参照)、重複するパラメーターを拒否し、要求内の BOM を無視することをさらに計画しています。

Example:

現在、`?e=    "f"&g=h` は `?e=f&g=h` と同じように解析されるため、`e` == `f` となります。 この変更により、これは `e` == `    "f"` と解析されるようになりました。これは有効な引数である可能性が低く、要求は失敗します。

### 2019 年 7 月

#### シングルテナント アプリケーションのアプリ専用トークンは、クライアント アプリがリソース テナントに存在する場合にのみ発行される

**発効日**: 2019 年 7 月 26 日

**影響を受けたエンドポイント**: v1.0 と [v2.0 の](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)両方

**影響を受けたプロトコル**: クライアント資格情報 (アプリ専用トークン)

(クライアント資格情報の付与による) アプリ専用トークンの発行方法を変更するセキュリティの変更が、2019 年 7 月 26 日に有効になりました。 以前は、テナント内の存在またはそのアプリケーションに対して同意されているロールに関係なく、アプリケーションではトークンを取得して他のアプリを呼び出すことができました。 この動作が更新され、シングルテナント (既定) に設定されているリソース (Web API と呼ばれることもあります) の場合、クライアント アプリケーションはリソース テナント内に存在する必要があります。 クライアントと API の間の既存の同意は依然として必須ではなく、アプリでは、`roles` 要求が存在し、API に必要な値が含まれていることを確認するために、独自の承認チェックを実行する必要があります。

現在、このシナリオのエラー メッセージは次のようになっています。

`The service principal named <appName> was not found in the tenant named <tenant_name>. This can happen if the application has not been installed by the administrator of the tenant.`

この問題を解決するには、管理者の同意エクスペリエンスを使ってテナントにクライアント アプリケーション サービス プリンシパルを作成するか、手動で作成します。 この要件により、テナントによってアプリケーションにテナント内で動作するアクセス許可が付与されていることが確認されます。

##### 要求の例

`https://login.microsoftonline.com/contoso.com/oauth2/authorize?resource=https://gateway.contoso.com/api&response_type=token&client_id=ffffffff-eeee-dddd-cccc-bbbbbbbbbbb0&...` この例では、リソース テナント (機関) が contoso.com され、リソース アプリは Contoso テナントの `gateway.contoso.com/api` と呼ばれるシングルテナント アプリであり、クライアント アプリは `ffffffff-eeee-dddd-cccc-bbbbbbbbbbb0`。 クライアント アプリが Contoso.com 内にサービス プリンシパルを持っている場合は、この要求を続行できます。 そうでない場合、要求は上記のエラーで失敗します。

ただし、Contoso ゲートウェイ アプリがマルチテナント アプリケーションの場合は、クライアント アプリのサービス プリンシパルが Contoso.com 内にあるかどうかに関係なく、要求は続行されます。

#### リダイレクト URI にクエリ文字列パラメーターを含めることができるようになった

**発効日**: 2019 年 7 月 22 日

**影響を受けたエンドポイント**: v1.0 と v2.0 の両方

**影響を受けたプロトコル**: すべてのフロー

[RFC 6749](https://tools.ietf.org/html/rfc6749#section-3.1.2) ごとに、Microsoft Entra アプリケーションは、OAuth 2.0 要求の静的クエリ パラメーター (`https://contoso.com/oauth2?idp=microsoft` など) を使用してリダイレクト (応答) URI を登録して使用できるようになりました。 動的リダイレクト URI は、セキュリティ上のリスクがあり、認証要求全体で状態情報を保持するために使用できないため、引き続き許可されません。そのためには、`state` パラメーターを使用します。

静的クエリ パラメーターは、リダイレクト URI の他の部分と同様に、リダイレクト URI の文字列照合の対象になります。URI でデコードされたリダイレクト URI に一致する文字列が登録されていない場合、要求は拒否されます。 アプリの登録で URI が見つかった場合は、静的クエリ パラメーターを含む文字列全体が、ユーザーをリダイレクトするために使われます。

現時点 (2019 年 7 月末) では、Azure portal のアプリ登録 UX では、クエリ パラメーターが引き続きブロックされます。 ただし、アプリケーション マニフェストを手動で編集して、クエリ パラメーターを追加し、アプリでこれをテストすることができます。

### 2019 年 3 月

#### クライアントのループ処理が中断されます

**発効日**: 2019 年 3 月 25 日

**影響を受けたエンドポイント**: v1.0 と v2.0 の両方

**影響を受けたプロトコル**: すべてのフロー

クライアント アプリケーションが誤動作し、短期間に数百の同じログイン要求を発行する場合があります。 これらの要求は成功する場合もしない場合もありますが、そのすべてがユーザー エクスペリエンスの低下や IDP のワークロードの増加につながるため、すべてのユーザーの待ち時間が長くなり、IDP の可用性が低下します。 これらのアプリケーションは通常の使用の範囲外で動作しており、正しく動作するように更新する必要があります。

重複した要求を複数回発行するクライアントには `invalid_grant` エラー: `AADSTS50196: The server terminated an operation because it encountered a loop while processing a request` が送信されます。

ほとんどのクライアントは、動作を変更してこのエラーを回避する必要はありません。 正しく構成されていない (トークンのキャッシュを使用していない、または既にプロンプト ループを示している) クライアントのみがこのエラーの影響を受けます。 クライアントは、次の要因に対して (Cookie 経由で) ローカルにインスタンスごとに追跡されます。

- ユーザー ヒント (存在する場合)
- 要求されているスコープまたはリソース
- クライアント ID
- リダイレクトURI
- 応答の種類とモード

短期間 (5 分) に複数の (15 を超える) 要求を発行しているアプリは、ループ処理していることを示す `invalid_grant` エラーを受信します。 要求されているトークンには十分に長い有効期間 (最小 10 分、既定では 60 分) があるため、この期間にわたって繰り返される要求は必要ありません。

すべてのアプリが、確認なしでトークンを要求するのではなく、対話型プロンプトを示すことによって `invalid_grant` を処理する必要があります。 このエラーを回避するために、クライアントは、受信したトークンを正しくキャッシュしていることを確認する必要があります。

### 2018 年 10 月

#### 認証コードを再利用できなくなりました

**発効日**: 2018 年 11 月 15 日

**影響を受けたエンドポイント**: v1.0 と v2.0 の両方

**影響を受けたプロトコル**: [コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)

2018 年 11 月 15 日以降、Microsoft Entra ID では、以前使用されていた、アプリの認証コードの受け入れが停止されます。 このセキュリティの変更により、Microsoft Entra ID と OAuth の仕様が一致するようになります。この変更は、v1 と v2 両方のエンドポイントに適用されます。

お使いのアプリで承認コードを再利用して複数のリソースに対するトークンを取得している場合は、コードを使用して更新トークンを取得した後、その更新トークンを使用して他のリソース用のトークンを追加取得することお勧めします。 承認コードは 1 回しか使用できませんが、更新トークンは複数のリソースで複数回使用できます。 OAuth コード フローの使用時に新しいアプリで認証コードを再利用しようとすると、invalid\_grant エラーが発生します。

更新トークンについて詳しくは、「[アクセス トークンの更新](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#refresh-the-access-token)」をご覧ください。 MSAL を使用している場合、これはライブラリによって自動的に処理されます。 `AcquireTokenByAuthorizationCodeAsync` の 2 番目のインスタンスを `AcquireTokenSilentAsync`に置き換えます。

### 2018 年 5 月

#### ID トークンは、OBO フローに使用できません

**日付**: 2018 年 5 月 1 日

**影響を受けたエンドポイント**: v1.0 と v2.0 の両方

**影響を受けたプロトコル**: 暗黙的フローと [代理フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow)

2018 年 5 月 1 日以降、id\_tokens は新しいアプリケーションの OBO フローでアサーションとして使用できません。 代わりに、アクセス トークンを使用して、同じアプリケーションのクライアントと中間層の間でも、API のセキュリティを確保する必要があります。 2018 年 5 月 1 日より前に登録されたアプリは、引き続き動作し、id\_tokens をアクセス トークンに交換することができますが、このパターンはベスト プラクティスとは見なされません。

この変更を回避するには、次の操作を行います。

1. 1 つ以上のスコープを使用して、アプリケーション用の Web API を作成します。 この明示的なエントリ ポイントにより、きめ細かな制御とセキュリティが可能になります。
2. アプリのマニフェストで、[Azure ポータル](https://portal.azure.com)または [app 登録ポータル](https://apps.dev.microsoft.com)で、暗黙的フローを介してアクセス トークンを発行できることを確認します。 これは `oauth2AllowImplicitFlow` キーによって制御されます。
3. クライアント アプリケーションで `response_type=id_token` を使用して id\_token を要求した場合、上記で作成した Web API に対してもアクセス トークン (`response_type=token`) を要求します。 したがって、v2.0 エンドポイントを使用する場合、`scope` パラメータは `api://GUID/SCOPE` と同様のものになります。 v1.0 エンドポイントでは、`resource` パラメータを Web API のアプリ URI にする必要があります。
4. このアクセストークンを、id\_token の代わりに、中間層に渡します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-claims-customization"} -->
## 要求のカスタマイズ - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-claims-customization
- Summary: カスタム要求ポリシーと要求マッピング ポリシーの種類について説明します。これは、Microsoft ID プラットフォームのトークンで出力される要求を変更するために使用されます。

ポリシー オブジェクトは、組織の個々のアプリケーションまたはすべてのアプリケーションに適用される規則のセットを表しています。 それぞれのポリシーの種類は、割り当てられているオブジェクトに適用されるプロパティのセットを含む一意の構造体を持ちます。

Microsoft Entra IDでは、アプリケーションに対して Microsoft Graph/PowerShell を使用して要求をカスタマイズする 2 つの方法がサポートされています。

- [カスタム クレーム ポリシー (プレビュー)](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-customization-custom-claims-policy) の使用
- [要求マッピング ポリシー](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-customization-powershell)の使用

カスタム要求ポリシーと要求マッピング ポリシーは、トークン内に含まれる要求を変更するポリシー オブジェクトの異なる 2 つのタイプです。

[カスタム要求ポリシー (プレビュー)](https://learn.microsoft.com/ja-jp/graph/api/resources/customclaimspolicy) を使用すると、管理者はアプリケーションに対する追加の要求をカスタマイズできます。 [claims のカスタマイズ](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization)と同じ意味で使用できます。このカスタマイズはMicrosoft Entra 管理センターを通じて提供され、管理者はMicrosoft Entra 管理センターまたは MS Graph/PowerShell を使用して要求を管理できます。 カスタム要求ポリシーと[要求のカスタマイズ](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization)の両方Microsoft Entra 管理センター使用して、同じ基になるポリシーを使用して、サービス プリンシパルの追加要求を構成します。 ただし、管理者が 1 つのサービス プリンシパルに対して構成できる[カスタム要求ポリシー (プレビュー)](https://learn.microsoft.com/ja-jp/graph/api/resources/customclaimspolicy) は 1 つだけです。 `PUT` メソッドによって管理者はポリシー オブジェクトを作成したり、既存のポリシー オブジェクトを要求本文内で渡された値に置き換えたりすることができるのに対して、`PATCH` メソッドでは管理者は要求本文内で渡された値でポリシー オブジェクトを更新することができます。 カスタム要求ポリシーを使用して追加の要求を[構成して管理する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-customization-custom-claims-policy)をこちらで確認してください。

管理者は[要求マッピング ポリシー](https://learn.microsoft.com/ja-jp/graph/api/resources/claimsmappingpolicy)でもアプリケーションに対する追加の要求をカスタマイズすることができます。 管理者は、1 つの要求マッピング ポリシーを構成し、それをテナント内の複数のアプリケーションに割り当てることができます。 管理者が要求マッピング ポリシーを使用してアプリケーションの追加の要求を管理することを選択した場合、それらのアプリケーションのMicrosoft Entra 管理センターの [[c0>カスタマイズ](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization) ブレードで要求を編集または更新することはできません。 要求マッピング ポリシーを使用して追加の要求を[構成して管理する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-customization-powershell)をこちらで確認してください。

注

要求マッピング ポリシーは、カスタムクレーム ポリシーと [c0](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization)Microsoft Entra 管理センターを通じて提供されるカスタマイズの両方に優先します。 要求マッピング ポリシーを使用してアプリケーションの要求をカスタマイズすると、そのアプリケーションに対して発行されたトークンは、カスタム要求ポリシーの構成、またはMicrosoft Entra 管理センターの [c0](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization) ブレードの構成が無視されることを意味します。 要求のカスタマイズの詳細については、「[エンタープライズ アプリケーションに対するトークン内で発行された要求のカスタマイズ](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization)」を参照してください。

### 要求セット

次の表に示す要求セットは、トークンで要求をいつ、どのように使用するかを定義したものです。

| 要求セット | 説明 |
| --- | --- |
| コア要求セット | ポリシーに関係なく、すべてのトークンに存在します。 また、この要求は制限付きと見なされ、変更できません。 |
| 基本要求セット | コア要求セットに加えて、既定でトークンに含められる要求が入っています。 カスタム要求ポリシーと要求マッピング ポリシーを使用することで、基本要求を省略または変更することができます。 |
| 制限付き要求セット | ポリシーを使用して変更することはできません。 データ ソースを変更できず、要求を生成するときに変換が適用されません。 |

#### JSON Web トークン (JWT) 制限付き要求セット

JWT の制限付き要求セットには、以下の要求が含まれます。

- `.`
- `_claim_names`
- `_claim_sources`
- `aai`
- `access_token`
- `account_type`
- `acct`
- `acr`
- `acrs`
- `actor`
- `actortoken`
- `ageGroup`
- `aio`
- `altsecid`
- `amr`
- `app_chain`
- `app_displayname`
- `app_res`
- `appctx`
- `appctxsender`
- `appid`
- `appidacr`
- `assertion`
- `at_hash`
- `aud`
- `auth_data`
- `auth_time`
- `authorization_code`
- `azp`
- `azpacr`
- `bk_claim`
- `bk_enclave`
- `bk_pub`
- `brk_client_id`
- `brk_redirect_uri`
- `c_hash`
- `ca_enf`
- `ca_policy_result`
- `capolids`
- `capolids_latebind`
- `cc`
- `cert_token_use`
- `child_client_id`
- `child_redirect_uri`
- `client_id`
- `client_ip`
- `cloud_graph_host_name`
- `cloud_instance_host_name`
- `cloud_instance_name`
- `CloudAssignedMdmId`
- `cnf`
- `code`
- `controls`
- `controls_auds`
- `credential_keys`
- `csr`
- `csr_type`
- `ctry`
- `deviceid`
- `dns_names`
- `domain_dns_name`
- `domain_netbios_name`
- `e_exp`
- `email`
- `endpoint`
- `enfpolids`
- `exp`
- `expires_on`
- `extn. as prefix`
- `fido_auth_data`
- `fido_ver`
- `fwd`
- `fwd_appidacr`
- `grant_type`
- `graph`
- `group_sids`
- `groups`
- `hasgroups`
- `hash_alg`
- `haswids`
- `home_oid`
- `home_puid`
- `home_tid`
- `iat`
- `identityprovider`
- `idp`
- `idtyp`
- `in_corp`
- `instance`
- `inviteTicket`
- `ipaddr`
- `isbrowserhostedapp`
- `iss`
- `isViral`
- `jwk`
- `key_id`
- `key_type`
- `login_hint`
- `mam_compliance_url`
- `mam_enrollment_url`
- `mam_terms_of_use_url`
- `mdm_compliance_url`
- `mdm_enrollment_url`
- `mdm_terms_of_use_url`
- `msgraph_host`
- `msproxy`
- `nameid`
- `nbf`
- `netbios_name`
- `nickname`
- `nonce`
- `oid`
- `on_prem_id`
- `onprem_sam_account_name`
- `onprem_sid`
- `openid2_id`
- `origin_header`
- `password`
- `platf`
- `polids`
- `pop_jwk`
- `preferred_username`
- `previous_refresh_token`
- `primary_sid`
- `prov_data`
- `puid`
- `pwd_exp`
- `pwd_url`
- `rdp_bt`
- `redirect_uri`
- `refresh_token`
- `refresh_token_issued_on`
- `refreshtoken`
- `request_nonce`
- `resource`
- `rh`
- `role`
- `roles`
- `rp_id`
- `rt_type`
- `scope`
- `scp`
- `secaud`
- `sid`
- `sid`
- `signature`
- `signin_state`
- `source_anchor`
- `src1`
- `src2`
- `sub`
- `target_deviceid`
- `tbid`
- `tbidv2`
- `tenant_ctry`
- `tenant_display_name`
- `tenant_id`
- `tenant_region_scope`
- `tenant_region_sub_scope`
- `thumbnail_photo`
- `tid`
- `tokenAutologonEnabled`
- `trustedfordelegation`
- `ttr`
- `unique_name`
- `upn`
- `user_agent`
- `user_setting_sync_url`
- `username`
- `uti`
- `ver`
- `verified_primary_email`
- `verified_secondary_email`
- `vnet`
- `vsm_binding_key`
- `wamcompat_client_info`
- `wamcompat_id_token`
- `wamcompat_scopes`
- `wids`
- `win_ver`
- `x5c_ca`
- `xcb2b_rclient`
- `xcb2b_rcloud`
- `xcb2b_rtenant`
- `ztdid`

注

`xms_` で始まる要求はすべて、制限付きです。

#### SAML 制限付き要求セット

次の表に、制限付き要求セットに含まれる SAML 要求を示します。

制限付き要求の種類 (URI):

- `http://schemas.microsoft.com/2012/01/devicecontext/claims/ismanaged`
- `http://schemas.microsoft.com/2014/02/devicecontext/claims/isknown`
- `http://schemas.microsoft.com/2014/03/psso`
- `http://schemas.microsoft.com/2014/09/devicecontext/claims/iscompliant`
- `http://schemas.microsoft.com/claims/authnmethodsreferences`
- `http://schemas.microsoft.com/claims/groups.link`
- `http://schemas.microsoft.com/identity/claims/accesstoken`
- `http://schemas.microsoft.com/identity/claims/acct`
- `http://schemas.microsoft.com/identity/claims/agegroup`
- `http://schemas.microsoft.com/identity/claims/aio`
- `http://schemas.microsoft.com/identity/claims/identityprovider`
- `http://schemas.microsoft.com/identity/claims/objectidentifier`
- `http://schemas.microsoft.com/identity/claims/openid2_id`
- `http://schemas.microsoft.com/identity/claims/puid`
- `http://schemas.microsoft.com/identity/claims/scope`
- `http://schemas.microsoft.com/identity/claims/tenantid`
- `http://schemas.microsoft.com/identity/claims/xms_et`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/authenticationinstant`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/authenticationmethod`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/confirmationkey`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/denyonlyprimarygroupsid`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/denyonlyprimarysid`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/denyonlywindowsdevicegroup`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/expiration`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/expired`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/groups`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/ispersistent`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/role`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/role`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/samlissuername`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/wids`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/windowsdeviceclaim`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/windowsdevicegroup`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/windowsfqbnversion`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/windowssubauthority`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/windowsuserclaim`
- `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/authentication`
- `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/authorizationdecision`
- `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/denyonlysid`
- `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/privatepersonalidentifier`
- `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/spn`
- `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/upn`
- `http://schemas.xmlsoap.org/ws/2009/09/identity/claims/actor`

これらの要求\*は既定では\*制限されますが、[カスタム署名キー*](https://learn.microsoft.com/ja-jp/entra/identity-platform/jwt-claims-customization#configure-a-custom-signing-key)がある場合 は制限されません。 アプリ マニフェストで `acceptMappedClaims` を設定しないでください。

- `http://schemas.microsoft.com/ws/2008/06/identity/claims/windowsaccountname`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/primarysid`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/primarygroupsid`
- `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/sid`
- `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/x500distinguishedname`

これらの要求\*は既定では\*制限されますが、[カスタム署名キー*](https://learn.microsoft.com/ja-jp/entra/identity-platform/jwt-claims-customization#configure-a-custom-signing-key)がある場合 は制限されません：

- `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/upn`
- `http://schemas.microsoft.com/ws/2008/06/identity/claims/role`

### 要求のカスタマイズに使用されるポリシーのプロパティ

含められる要求と、データのソースを制御するには、要求のカスタマイズに対するポリシーのプロパティを使用します。 ポリシーがない場合、システムは、次の要求が含まれるトークンを発行します。

- コア要求セット。
- 基本要求セット。
- アプリケーションが受信することを選択した、[省略可能な要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)。

注

コア要求セット内の要求については、このプロパティの設定に関係なく、すべてのトークンに提示されます。

| 糸 | データ型 | まとめ |
| --- | --- | --- |
| **IncludeBasicClaimSet** | ブール値 (True または False) | このポリシーの影響を受けるトークンに、基本要求セットを含めるかどうかを決定します。 True に設定されている場合、基本要求セット内のすべての要求が、ポリシーの影響を受けるトークンに出力されます。 False に設定されている場合、基本要求セット内の要求は、同じポリシーの要求スキーマ プロパティに個別に追加されない限り、トークンに追加されません。 |
| **ClaimsSchema** | 1 つ以上の要求スキーマ エントリを含む JSON BLOB | 基本要求セットおよびコア要求セットに加えて、このポリシーの影響を受けるトークンに含める要求を定義します。 このプロパティで定義されている要求スキーマ エントリごとに、特定の情報が必要です。 データのソース (**Value**、**Source/ID ペア**、または **Source/ExtensionID ペア**) と、**要求の種類** (**JWTClaimType** または **SamlClaimType** として出力される) を指定します。 |

#### 要求スキーマ エントリ要素

- **Value** - 要求で出力されるデータとして静的な値を定義します。
- **SAMLNameForm**- この要求の NameFormat 属性の値を定義します。 存在する場合、使用可能な値は次のとおりです。
    - `urn:oasis:names:tc:SAML:2.0:attrname-format:unspecified`
    - `urn:oasis:names:tc:SAML:2.0:attrname-format:uri`
    - `urn:oasis:names:tc:SAML:2.0:attrname-format:basic`
- **Source/ID ペア** - 要求のデータのソースを定義します。
- **Source/ExtensionID ペア** - 要求のデータのソースであるディレクトリ拡張属性を定義します。 詳細については、「[要求でディレクトリ拡張属性を使用する](https://learn.microsoft.com/ja-jp/entra/identity-platform/schema-extensions)」を参照してください。
- **要求の種類** - **JwtClaimType** および **SamlClaimType**要素は、この要求スキーマ エントリが、どの要求を参照するかを定義します。
    - **JwtClaimType** には、JWT で出力される要求の名前を含める必要があります。
    - **SamlClaimType** には、SAML トークンで出力される要求の URI を含める必要があります。

**Source** 要素を、次の表のいずれかの値に設定します。

| 送信元の値 | 要求内のデータ |
| --- | --- |
| `user` | User オブジェクトのプロパティ。 |
| `application` | アプリケーション (クライアント) サービス プリンシパルのプロパティ。 |
| `resource` | リソース サービス プリンシパルのプロパティ。 |
| `audience` | トークンのオーディエンスであるサービス プリンシパル (クライアントまたはリソースのサービス プリンシパル) のプロパティ。 |
| `company` | リソース テナントの Company オブジェクトのプロパティ。 |
| `transformation` | 要求の変換。 この要求を使用する場合、**TransformationID** 要素を、要求の定義に含める必要があります。 **TransformationID** 要素は、この要求のデータを生成する方法を定義する、**ClaimsTransformation** プロパティの変換エントリの ID 要素と一致する必要があります。 |

ID 要素は、要求の値を提供するソースのプロパティを特定します。 次の表に、Source の各値に対する ID 要素の値を示します。

| source | ID | 説明 |
| --- | --- | --- |
| `user` | `surname` | ユーザーの姓。 |
| `user` | `givenname` | ユーザーの姓名の名。 |
| `user` | `displayname` | ユーザーの表示名です。 |
| `user` | `objectid` | ユーザーのオブジェクト ID。 |
| `user` | `mail` | ユーザーのメール アドレス。 |
| `user` | `userprincipalname` | ユーザーのユーザー プリンシパル名。 |
| `user` | `department` | ユーザーの部署。 |
| `user` | `onpremisessamaccountname` | ユーザーのオンプレミスの SAM アカウント名。 |
| `user` | `netbiosname` | ユーザーの NetBios 名。 |
| `user` | `dnsdomainname` | ユーザーの DNS ドメイン名。 |
| `user` | `onpremisesecurityidentifier` | ユーザーのオンプレミスのセキュリティ ID。 |
| `user` | `companyname` | ユーザーの組織名。 |
| `user` | `streetaddress` | ユーザーの番地。 |
| `user` | `postalcode` | ユーザーの郵便番号。 |
| `user` | `preferredlanguage` | ユーザーの、優先する言語。 |
| `user` | `onpremisesuserprincipalname` | ユーザーのオンプレミスの UPN。 代替 ID を使用する場合、オンプレミスの属性 `userPrincipalName` が `onPremisesUserPrincipalName` 属性と同期されます。 この属性は、代替 ID が構成されている場合にのみ使用できます。 |
| `user` | `mailnickname` | ユーザーのメール ニックネーム。 |
| `user` | `extensionattribute1` | 拡張属性 1。 |
| `user` | `extensionattribute2` | 拡張属性 2。 |
| `user` | `extensionattribute3` | 拡張属性 3。 |
| `user` | `extensionattribute4` | 拡張属性 4。 |
| `user` | `extensionattribute5` | 拡張属性 5。 |
| `user` | `extensionattribute6` | 拡張属性 6。 |
| `user` | `extensionattribute7` | 拡張属性 7。 |
| `user` | `extensionattribute8` | 拡張属性 8。 |
| `user` | `extensionattribute9` | 拡張属性 9。 |
| `user` | `extensionattribute10` | 拡張属性 10。 |
| `user` | `extensionattribute11` | 拡張属性 11。 |
| `user` | `extensionattribute12` | 拡張属性 12。 |
| `user` | `extensionattribute13` | 拡張属性 13。 |
| `user` | `extensionattribute14` | 拡張属性 14。 |
| `user` | `extensionattribute15` | 拡張属性 15。 |
| `user` | `othermail` | ユーザーの他のメール。 |
| `user` | `country` | ユーザーの国/地域。 |
| `user` | `city` | ユーザーの市区町村。 |
| `user` | `state` | ユーザーの都道府県。 |
| `user` | `jobtitle` | ユーザーの役職。 |
| `user` | `employeeid` | ユーザーの従業員 ID。 |
| `user` | `facsimiletelephonenumber` | ユーザーのファックスの電話番号。 |
| `user` | `assignedroles` | ユーザーに割り当てられたアプリ ロールの一覧。 |
| `user` | `accountEnabled` | ユーザー アカウントが有効かどうかを示します。 |
| `user` | `consentprovidedforminor` | 未成年者に対する同意が提供されたかどうかを示します。 |
| `user` | `createddatetime` | ユーザー アカウントが作成された日時。 |
| `user` | `creationtype` | ユーザー アカウントがどのように作成されたかを示します。 |
| `user` | `lastpasswordchangedatetime` | パスワードが最後に変更された日時。 |
| `user` | `mobilephone` | ユーザーの携帯電話。 |
| `user` | `officelocation` | ユーザーのオフィスの所在地。 |
| `user` | `onpremisesdomainname` | ユーザーのオンプレミスのドメイン名。 |
| `user` | `onpremisesimmutableid` | ユーザーのオンプレミスの不変 ID。 |
| `user` | `onpremisessyncenabled` | オンプレミスの同期が有効かどうかを示します。 |
| `user` | `preferreddatalocation` | ユーザーの、優先されるデータの場所を定義します。 |
| `user` | `proxyaddresses` | ユーザーのプロキシ アドレス。 |
| `user` | `usertype` | ユーザー アカウントの種類。 |
| `user` | `telephonenumber` | ユーザーの会社またはオフィスの電話。 |
| `application`、`resource`、`audience` | `displayname` | オブジェクトの表示名。 |
| `application`、`resource`、`audience` | `objectid` | オブジェクトの ID。 |
| `application`、`resource`、`audience` | `tags` | オブジェクトのサービス プリンシパル タグ。 |
| `company` | `tenantcountry` | テナントの国/地域。 |

ユーザー オブジェクトで使用可能な複数値要求ソースは、Active Directory Connect から同期された複数値の拡張属性のみです。 その他のプロパティ (`othermails` や `tags` など) は、複数値ではありますが、ソースとして選択されたときに出力される値は 1 つだけです。

制限付き要求セット内の要求の名前と URI は、要求の種類の要素に使用することはできません。

#### グループ フィルター

- **文字列** - GroupFilter
- **データ型:** - JSON BLOB
- **概要** - このプロパティを使用して、グループ要求に含めるユーザーのグループにフィルターを適用します。 このプロパティは、トークンのサイズを小さくする便利な方法です。
- **MatchOn:** - フィルターを適用するグループ属性を特定します。 **MatchOn**プロパティは、次のいずれかの値に設定します。
    - `displayname` - グループの表示名。
    - `samaccountname` - オンプレミスの SAM アカウント名。
- **Type** - **MatchOn** プロパティで選択された属性に適用するフィルターの種類を定義します。 **Type**プロパティは、次のいずれかの値に設定します。
    - `prefix` - **MatchOn** プロパティの先頭が、指定された **Value** プロパティであるグループを含めます。
    - `suffix` - **MatchOn** プロパティの末尾が、指定された **Value** プロパティであるグループを含めます。
    - `contains` - **MatchOn** プロパティに、指定された **Value** プロパティが含まれるグループを含めます。

#### 要求の変換

- **文字列** - ClaimsTransformation
- **データ型** - 1 つ以上の変換エントリを含む JSON BLOB
- **概要** - このプロパティを使用して、共通の変換をソース データに適用し、要求スキーマで指定された要求の出力データを生成します。
- **ID** - TransformationID 要求スキーマ エントリの変換エントリを参照します。 この値は、このポリシー内の変換エントリごとに一意である必要があります。
- **TransformationMethod** - 要求のデータを生成するときに実行される操作を特定します。

選択した方法に基づいて、一連の入力と出力が想定されます。 **InputClaims** 要素、**InputParameters** 要素、**OutputClaims** 要素を使用して入出力を定義します。

| トランスフォーメーションメソッド | 想定される入力 | 想定される出力 | 説明 |
| --- | --- | --- | --- |
| **接続** | string1、string2、separator | 出力要求 | 入力文字列の間に区切り記号を使用して、その文字列を結合します。 例えば、string1:`foo@bar.com`、string2:`sandbox`、separator:`.` の結果は、出力要求: `foo@bar.com.sandbox` になります。 |
| **ExtractMailPrefix** | 電子メールまたは UPN | 抽出された文字列 | ユーザーの UPN またはメール アドレスの値を格納する、拡張属性 1-15 または他のディレクトリ拡張。 たとえば、「 `johndoe@contoso.com` 」のように入力します。 メール アドレスのローカル部分を抽出します。 例えば、mail:`foo@bar.com` の結果は、出力要求: `foo` になります。 @ 記号がない場合、元の入力文字列が返されます。 |
| **ToLowercase()** | 文字列 | 出力文字列 | 選択した属性の文字を小文字に変換します。 |
| **ToUppercase()** | 文字列 | 出力文字列 | 選択した属性の文字を大文字に変換します。 |
| **RegexReplace()** |  |  | RegexReplace() 変換は、入力パラメーターとして次を受け入れます。- パラメーター1：正規表現入力としてのユーザー属性- ソースを複数値として信頼するオプション‐正規表現パターン‐置換パターン。 置換パターンには、正規表現出力グループを指す参照、および追加の入力パラメーターと共に、静的テキスト形式を含めることができます。 |

- **InputClaims** - 要求スキーマ エントリから変換にデータを渡すために使用されます。 **ClaimTypeReferenceId**、**TransformationClaimType**、**TreatAsMultiValue**という 3 つの属性があります。
    - **ClaimTypeReferenceId** - 要求スキーマ エントリの ID 要素と結合され、該当する入力要求を検索します。
    - **TransformationClaimType** は、この入力に一意の名前を指定します。 この名前は、変換方法に対する想定される入力のいずれかと一致する必要があります。
    - **TreatAsMultiValue** は、変換の適用対象がすべての値か、それとも最初の値のみかを示すブール値のフラグです。 既定では、複数値の要求における、最初の要素にのみ変換が適用されます。 この値を true に設定すると、すべてに適用されます。 複数値の要求として処理する可能性が高い入力要求の例として、ProxyAddresses と groups の 2 つがあります。
- **InputParameters** - 定数値を変換に渡します。 この要素には 2 つの属性があります。**Value** と **ID**です。
    - **Value** は、渡される実際の定数値です。
    - **ID** は、入力に一意の名前を指定するときに使用されます。 この名前は、変換方法に対する想定される入力のいずれかと一致する必要があります。
- **OutputClaims** - 変換によって生成されたデータを保持し、要求スキーマ エントリに関連付けます。 この要素には 2 つの属性があります。**ClaimTypeReferenceId** と **TransformationClaimType**です。
    - **ClaimTypeReferenceId** は要求スキーマ エントリの ID と結合され、該当する出力要求を検索します。
    - **TransformationClaimType** は、出力に一意の名前を指定するときに使用されます。 この名前は、変換方法に対する想定される出力のいずれかと一致する必要があります。

#### 例外と制限事項

**SAML NameID と UPN** - NameID と UPN の値のソースとなる属性と、許可される要求変換には、制限があります。 カスタム要求プロバイダー属性は、MICROSOFT ENTRA ID SAML SSO では NameID ソースとして使用できません。

| source | ID | 説明 |
| --- | --- | --- |
| `user` | `mail` | ユーザーのメール アドレス。 |
| `user` | `userprincipalname` | ユーザーのユーザー プリンシパル名。 |
| `user` | `onpremisessamaccountname` | オンプレミスの Sam アカウント名 |
| `user` | `employeeid` | ユーザーの従業員 ID。 |
| `user` | `telephonenumber` | ユーザーの会社またはオフィスの電話。 |
| `user` | `extensionattribute1` | 拡張属性 1。 |
| `user` | `extensionattribute2` | 拡張属性 2。 |
| `user` | `extensionattribute3` | 拡張属性 3。 |
| `user` | `extensionattribute4` | 拡張属性 4。 |
| `user` | `extensionattribute5` | 拡張属性 5。 |
| `user` | `extensionattribute6` | 拡張属性 6。 |
| `user` | `extensionattribute7` | 拡張属性 7。 |
| `user` | `extensionattribute8` | 拡張属性 8。 |
| `user` | `extensionattribute9` | 拡張属性 9。 |
| `user` | `extensionattribute10` | 拡張属性 10。 |
| `user` | `extensionattribute11` | 拡張属性 11。 |
| `user` | `extensionattribute12` | 拡張属性 12。 |
| `user` | `extensionattribute13` | 拡張属性 13。 |
| `user` | `extensionattribute14` | 拡張属性 14。 |
| `User` | `extensionattribute15` | 拡張属性 15。 |

次の表に示す変換方法は、SAML NameID に対して許可されています。

| トランスフォーメーションメソッド | 制限 |
| --- | --- |
| **ExtractMailPrefix** | なし |
| **接続** | 結合されているサフィックスは、リソース テナントの確認済みドメインである必要があります。 |

#### アプリケーション ID 付きの発行者

- **文字列** - issuerWithApplicationId
- **データ型**- ブール値 (True または False)
    - `True` に設定した場合、ポリシーの影響を受けるトークンの発行者の要求にアプリケーション ID が追加されます。
    - `False` に設定した場合、ポリシーの影響を受けるトークンの発行者の要求にアプリケーション ID が追加されません。 (既定値)。
- **概要** - 発行者の要求にアプリケーション ID を含めることができるようにします。 同じアプリケーションの複数のインスタンスが、各インスタンスで一意の要求値を持っていることを確認します。 アプリケーションのカスタム署名キーが構成されていない場合、この設定は無視されます。

#### 対象ユーザーのオーバーライド

- **文字列** - audienceOverride
- **データ型** - 文字列
- **概要** - アプリケーションに送信されたオーディエンス要求のオーバーライドを可能にします。 指定した値は有効な絶対 URI である必要があります。 アプリケーションのカスタム署名キーが構成されていない場合、この設定は無視されます。
<!-- /MSL-PAGE -->
