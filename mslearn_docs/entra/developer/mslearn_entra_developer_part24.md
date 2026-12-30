# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 24)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 36

---

<!-- MSL-PAGE {"url":"entra/msal/python/getting-started/acquiring-tokens"} -->
## アプリのトークンを取得する - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/getting-started/acquiring-tokens
- Service: msal / msal-python
- Article date: 2025-04-24
- Summary: Python アプリケーションのトークンを取得する方法について説明します。 トークンは、Web ブラウザーを介してサイレントモードまたは対話形式で取得できます。

MSAL Pythonを使用してトークンを取得する方法は多数あります。 ユーザーの操作が必要な場合もあれば、必要でないものもあります。 トークンの取得に使用されるアプローチは、開発者がパブリック クライアント (デスクトップまたはモバイル) または機密クライアント アプリケーション (Web アプリ、Web API、Windows サービスなどのデーモン) を構築しているかどうかによって異なります。

### Prerequisites

MSAL Pythonでトークンを取得する前に、[クライアント アプリケーションの種類](https://learn.microsoft.com/ja-jp/entra/msal/python/getting-started/client-applications)について説明します。

### ユーザー アカウントを取得する

アプリは、それ自体として、またはユーザーの代わりにトークンを取得できます。 ユーザーに代わってトークンを取得するには、アプリがユーザーのアカウントを認識している必要があります。 MSAL Pythonは、ユーザーのアカウントを取得する[`get_accounts`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.clientapplication#msal-application-clientapplication-get-accounts)メソッドを提供します。 このメソッドは、 [`PublicClientApplication`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication) クラスと [`ConfidentialClientApplication`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.confidentialclientapplication) クラスの両方で使用できます。 このメソッドは、ユーザーが以前にサインインしたアカウント、つまりキャッシュに存在するアカウントの一覧を返します。

```python
accounts = app.get_accounts(username=user.get("preferred_username"))
```

ユーザーがサインインのために選択したアカウントは、後で `acquire_token_silent()` でトークンを検索するために使用できます。

### トークン付与フロー

MSAL Pythonでトークンを取得するために使用できる認証フローがいくつかあります。 これらのフローの詳細については、[Microsoft ID プラットフォームドキュメントを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)。

Warning

MSAL を使用してセキュリティ トークンを取得し、アプリで保護された Web API を呼び出します。 独自のトークン取得ロジックを実装することはお勧めしません。 これらのフローは、物事のしくみをより深く理解するのに役立ちます。 Web アプリケーションをセキュリティで保護する場合は、 [ID](https://pypi.org/project/identity/) ライブラリを使用することをお勧めします。 このライブラリは、Microsoftによって正式に管理されていませんが、Web アプリでトークンを取得するために必要なロジックのほとんどを実装しています。

### 対話型とサイレント

MSAL Pythonでは、対話型トークンとサイレント トークンの取得の両方がサポートされています。 対話型トークンの取得にはユーザーの操作が必要ですが、サイレント トークンの取得は必要ありません。 一般に、パブリック クライアントではユーザーの操作が必要ですが、機密クライアントは証明書やシークレットなどの事前プロビジョニングされた資格情報に依存します。

トークンをサイレント モードで取得するには、 [`acquire_token_silent_with_error`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.clientapplication#msal-application-clientapplication-acquire-token-silent-with-error) メソッドを使用します。 このメソッドは、キャッシュから有効なアクセス トークン、またはキャッシュから有効な更新トークンを検索し、それを自動的に使用して新しいアクセス トークンを使用します。 どちらも true でない場合は、対話型メソッドを使用してトークンを取得する必要があります。

アプリがトークン キャッシュの検索中に正確なトークン更新エラーを気にしない場合は、 [`acquire_token_silent`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.clientapplication#msal-application-clientapplication-acquire-token-silent) メソッドをお勧めします。

このメソッドの使用例は、次のコード スニペットに示されています。

```python
if accounts:
    # If so, you could then somehow display these accounts and let end user choose
    chosen = accounts[0]
    result = app.acquire_token_silent(scopes=["your_scope"], account=chosen)
    
    # At this point, you can save you can update your cache if you are using token caching
    # check result variable, if its None then you should interactively acquire a token
    if not result:
        # So no suitable token exists in cache. Let's get a new one from Microsoft Entra.
        result = app.acquire_token_by_one_of_the_actual_method(..., scopes=["User.Read"])
    
    if "access_token" in result:
        access_token = result["access_token"]
    else:
        print(result.get("error"))  
        print(result.get("error_description"))
        print(result.get("correlation_id"))  # You may need this when reporting a bug
```

対話型トークンの取得には、いくつかの方法を使用できます。 使用する方法は、ビルドするアプリの種類と、シナリオに適用できるトークン付与フローによって異なります。

### パブリック クライアントによる対話形式でのトークン取得

パブリック クライアント アプリケーションは、シークレットを安全に格納することはできません。また、製品と対話しているユーザーのみを認証できます。 MSAL Pythonは、[`PublicClientApplication`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication)を介してパブリック アプリケーションのトークン取得ロジックを公開します。 パブリック クライアント アプリケーションがトークンを取得するために使用できるさまざまな方法を次に示します。

#### デバイス コード フロー

[デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-device-code) は、Web ブラウザーにアクセスできないデバイスで実行されるアプリケーションでトークンを取得するために使用されます。 これらは、ヘッドレス アプリケーションと呼ばれるアプリケーションです。 このフローにより、ユーザーに URL とコードが提供されます。 ユーザーは別のデバイス上の Web ブラウザーに移動し、コードを入力してサインインします。 認証が成功すると、Microsoft Entraはブラウザーのないデバイスにトークンを返します。

まず、 [`initiate_device_flow`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication#msal-application-publicclientapplication-initiate-device-flow) メソッドを呼び出します。

```python
flow = app.initiate_device_flow(scopes=config["scope"])
if "user_code" not in flow:
    raise ValueError(
        "Fail to create device flow. Err: %s" % json.dumps(flow, indent=4))

print(flow["message"])
sys.stdout.flush()  # Some terminal needs this to ensure the message is shown

# Ideally you should wait here, in order to save some unnecessary polling
# input("Press Enter after signing in from another device to proceed, CTRL+C to abort.")
```

次に、フロー ディクショナリ オブジェクトを [`acquire_token_by_device_flow`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication#msal-application-publicclientapplication-acquire-token-by-device-flow) メソッドに渡してトークンを取得します。 既定では、このメソッドは現在のスレッドをブロックします。 [次の手順](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication#msal-application-publicclientapplication-acquire-token-by-device-flow)に従ってブロック時間を短縮したり、ブロック動作をオフにして、独自のカスタマイズされたループで`acquire_token_by_device_flow`を呼び出し続けたりすることもできます。

```python
result = app.acquire_token_by_device_flow(flow)

if "access_token" in result:
    access_token = result["access_token"]
else:
    print(result.get("error"))  
```

`access_token` キーを含む辞書の成功した応答。

#### トークンを対話型で取得する

MSAL Pythonには、パブリック クライアント アプリ (デスクトップとモバイル) がユーザーとしてトークンを取得する機能も用意されています。 ユーザーは、Web ブラウザー経由で承認要求 URL を使用してサインインします。 アプリの登録のMicrosoft Entra 管理センターで`http://localhost`するようにアプリのリダイレクト URI を設定します。 の作成時に`PublicClientApplication`することを選択した場合、アプリでは`ms-appx-web://Microsoft.AAD.BrokerPlugin/YOUR_CLIENT_ID`をリダイレクト URI として登録する必要もあります。

```python
result = app.acquire_token_interactive(  # It automatically provides PKCE protection
    scopes=config["scope"])

if "access_token" in result:
    access_token = result["access_token"]
else:
    print(result.get("error"))  
```

#### ユーザー名とパスワード

Warning

この API は、セキュリティ 上のリスクがあるため、パブリック クライアント フローでは非推奨となりました。より安全なフローを使用してください。 移行 [ガイダンスについては、このガイド](https://aka.ms/msal-ropc-migration) に従ってください。

この方法を使用することはお勧めしません。 [ユーザー名とパスワード](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc)を使用してトークンを取得することもできます。 MSAL Pythonは、このユース ケースの[`acquire_token_by_username_password`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.clientapplication#msal-application-clientapplication-acquire-token-by-username-password)メソッドを提供します。 アプリケーションがユーザーにパスワードを直接要求するため、これは安全ではないパターンであるため、お勧めしません。

より安全なフローを使用できます。 詳細については、 [ユーザー名とパスワードの認証フロー](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/username-password-authentication) のガイダンスを参照してください。

```python
result = app.acquire_token_by_username_password(
    username=config["username"], password=config["password"], scopes=config["scope"])

if "access_token" in result:
    access_token = result["access_token"]
else:
    print(result.get("error"))  
```

### 機密クライアントの対話型トークンの取得

機密クライアント アプリケーションは、シークレットを安全に格納でき、アプリケーションに代わって認証することも、特定のユーザーの代わりに認証することもできます。 MSAL Pythonでは、[`ConfidentialClientApplication`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.confidentialclientapplication)を開発するときにトークンを取得するさまざまな方法を開発者に提供します。

#### クライアントのトークンを取得する

ユーザーではなく、 [クライアント資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)を使用して、アプリケーション自体としてトークンを取得します。 たとえば、同期ツールなど、特定のユーザーではなく、バッチでユーザーを処理するアプリケーションでこれを使用できます。 MSAL Pythonには、これを行う[`acquire_token_for_client`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.confidentialclientapplication#msal-application-confidentialclientapplication-acquire-token-for-client)メソッドが用意されています。 MSAL Python 1.23 であるため、このメソッドはキャッシュからトークンを自動的に検索し、キャッシュミス時にのみ ID プロバイダーに要求を送信します。

```python
result = app.acquire_token_for_client(scopes=config["scope"])

if "access_token" in result:
    access_token = result["access_token"]
else:
    print(result.get("error"))    
```

#### 代理でトークンを取得する

Web アプリまたは Web API がユーザーの名前で別のダウンストリーム Web API を呼び出す場合は、 [On Behalf Of フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow) を使用して、ユーザー アサーションに基づいてトークンを取得します。 たとえば、SAML と JWT です。 現在のアプリは、エンド ユーザーを表すトークンを使用して呼び出された中間層サービスです。 現在のアプリでは、このようなトークン (ユーザー アサーションとも呼ばれます) を使用して、そのユーザーに代わってダウンストリーム Web API にアクセスするための別のトークンを要求できます。 中間層アプリには、同意を得るためのユーザー操作がありません。 中間層アプリの事前の同意を得る方法については、ドキュメントを参照 [してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow#gaining-consent-for-the-middle-tier-application)。

[`acquire_token_on_behalf_of`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.confidentialclientapplication#msal-application-confidentialclientapplication-acquire-token-on-behalf-of) メソッドを使用してアクセス トークンを取得するコードの例を次に示します。

```python
def get(self, request): # a web service endpoint receiving a request
    
    scopes = ["your-scopes"]
    downstream_api = "https://your-downstreamapi.com/resource" #your downstream API resource endpoint
    current_access_token = request.headers.get("Authorization", None)
    
    # initialize the app
    app = msal.ConfidentialClientApplication(...) # refer to initialization of the app documentation

    #acquire token on behalf of the user that called this API
    downstream_api_access_token = app.acquire_token_on_behalf_of(
        user_assertion=current_app_access_token.split(' ')[1],
        scopes=_scopes
    )

    if "access_token" in result:
        access_token = result["access_token"]
        # use access_token to call dowstream API e.g
        requests.get(downstream_api, headers={'Authorization': f'Bearer {downstream_api_access_token}'})
    else:
        print(result.get("error")) 
```

#### 承認コード フローによるトークンの取得

ユーザーの名前で認証する Web アプリの場合は、承認要求 URL を使用してユーザーがサインインできるようにした後、承認 [コード](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) を使用してトークンを取得します。 これは通常、ユーザーがこの特定のユーザーの Web API にサインインしてアクセスできるようにするアプリケーションで使用されるメカニズムです。

最初に、 [`initiate_auth_code_flow`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.clientapplication#msal-application-clientapplication-initiate-auth-code-flow)を使用して認証コード フローを開始する必要があります。 このメソッドは、リダイレクト URI と状態文字列を他のパラメーターの中から取り込みます。 状態パラメーターの値もトークン応答に含まれます。 この値が存在しない場合、MSAL Python は内部的に値を自動生成します。 指定されたリダイレクト URI は、Microsoft Entra 管理センターに登録されているリダイレクト URI と一致する必要があります。 このメソッドは、 `auth_uri` と `state`を含むディクショナリである認証コード フローを返します。 `auth_uri`は、ユーザーがサインインするためにアクセスする必要がある URL です。

```python
flow = app.initiate_auth_code_flow(
    scopes=config["scope"], redirect_uri=config["redirect_uri"], state="your-state-value")

if "error" in flow:
    print(flow.get("error"))

# Save the response somewhere e.g in session
session["auth_flow"] = flow

# At this point, the app should guide the user to visit the auth ur (session["auth_flow"]["auth_uri"])
```

認証 URI エンドポイントへのアクセスからの応答は、 [`acquire_token_by_auth_code_flow`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.clientapplication#msal-application-clientapplication-acquire-token-by-auth-code-flow) メソッドで使用されます。 状態は、承認サーバーからの応答を確認するために使用できる一意の識別子です。 ユーザーはサインイン時に要求されたスコープに同意する必要があります。

```python
# The uth_response value from visiting the auth_uri endpoint is passed as a query string
# You can change this by passing a value to the response_mode in the initiate_auth_code_flow method
try:
    result = app.acquire_token_by_auth_code_flow(session.get("flow", {}), auth_response)
    
    if "access_token" in result:
        access_token = result["access_token"]
    else:
        print(result.get("error"))
except ValueError:  # Usually caused by CSRF
    pass  # Simply ignore them
```

### MSAL Python トークン キャッシュ

パブリック クライアント アプリケーションと機密クライアント アプリケーションの両方で、MSAL Pythonによって直接処理されるトークン キャッシュがサポートされます。 アプリケーションは、他の手段に依存する前に、まずキャッシュからトークンを取得しようとする必要があります。 詳細については、 [推奨されるトークン取得パターン](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-desktop-acquire-token?tabs=python)を参照してください。

キャッシュを保持できるようにするには、開発者は [トークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-python-token-cache-serialization) ロジックを構成する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/getting-started/client-applications"} -->
## クライアント アプリケーション - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/getting-started/client-applications
- Service: msal / msal-python
- Article date: 2025-04-24
- Summary: MSAL Pythonでクライアント アプリケーションをインスタンス化する方法。

Microsoft Authentication Library (MSAL) Pythonでは、パブリック クライアント アプリケーションと機密クライアント アプリケーションの 2 種類のクライアント アプリケーションがサポートされています。 クライアントの種類は、承認サーバーで安全に認証し、機密性の高い ID 証明情報を保持して、アクセスのスコープ内でユーザーにアクセスまたは認識できないようにする機能によって区別されます。 この記事では、MSAL Pythonを使用してこれらのアプリケーションを初期化する方法について説明します。

### Prerequisites

[パブリック クライアント アプリケーションと機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications)の基本的な概念について説明します。

### アプリケーションをインスタンス化する

アプリを開始するには、アプリの登録が必要です。 Microsoft Entra 管理センターに[アプリを登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)します。 登録ページでは、次のものが必要です。

- アプリケーション クライアントの識別子。 これは GUID の形式の文字列です。
- アプリケーションの ID プロバイダー URL (インスタンス) とサインイン対象ユーザー。 これら 2 つのパラメーターは、総称して機関と呼 *ばれます*。
- 必要に応じて、組織 (シングルテナント アプリケーションとも呼ばれます) のみを対象とした基幹業務アプリケーションを作成する場合のテナント識別子 (GUID) です。
- 機密クライアント アプリを構築する場合は、文字列または証明書の形式でアプリケーション シークレットを作成します。
- Web アプリケーションの場合は、コードを返すために使用Microsoft Entra IDリダイレクト URL を設定します。 デスクトップ アプリケーションの場合は、認証ブローカーに依存していない場合は、 `http://localhost` を追加します。

### パブリック クライアント アプリケーションをインスタンス化する

パブリック クライアント アプリケーションは、 [`PublicClientApplication`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication) クラスを使用します。

```python
import msal

app = msal.PublicClientApplication(
    "client_id",
    authority="authority",
    )
```

### 機密クライアント アプリケーションをインスタンス化する

機密クライアント アプリケーションは、 [`ConfidentialClientApplication`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.confidentialclientapplication) クラスを使用します。

```python
import msal

app = msal.ConfidentialClientApplication(
    "client_id",
    authority="authority",
    client_credential="client_secret",
    )
```

### Caching

クライアント アプリケーションをインスタンス化するときに、キャッシュ設定を定義するために使用できるパラメーターが 2 つあります。 これらのパラメーターは *、token\_cache* と *http\_cache*です。

- *token\_cache* は、クライアント アプリケーション インスタンスによって使用されるトークン キャッシュを設定します。 既定では、メモリ内キャッシュが作成され、使用されます。 詳細については、「[MSAL Pythonでのトークン キャッシュ」を参照してください](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/msal-python-token-cache-serialization)。
- *http\_cache*は、MSAL Python バージョン 1.16 以降で使用できます。 これにより、一部の有限数の非トークン http 応答が自動的にキャッシュされるため、一部の状況では有効期間の長い *PublicClientApplication* インスタンスと *ConfidentialClientApplication* インスタンスのパフォーマンスと応答性が向上します。 *http\_cache* パラメーターが指定されていない場合、MSAL はメモリ内の dict を使用します。 アプリがコマンド ライン アプリ (CLI) の場合は、異なる CLI の実行間 *でhttp\_cache* を保持する必要があります。 詳細については、 [リファレンス ガイドを参照](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.clientapplication)してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb"} -->
## Microsoft Identity Web ドキュメント

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: ASP.NET Core Web アプリ、Web API、デーモン アプリケーション、およびポリグロット マイクロサービスに認証と承認を追加するための Microsoft Identity Web ドキュメントについて説明します。

Microsoft ID プラットフォームを使用して、.NET アプリケーションとポリグロット マイクロサービスに認証と承認を追加します。

### 概要

#### 概要

- [Microsoft.Identity.Webとは何ですか?](https://learn.microsoft.com/ja-jp/entra/msidweb/overview)
- [NuGet パッケージ](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/packages)

#### クイックスタート

- [Web アプリでユーザーをサインインする](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/quickstart-webapp)
- [Web API を保護する](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/quickstart-webapi)
- [デーモン アプリから API を呼び出す](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/daemon-app)

### 認証と資格情報

#### 概念

- [資格証明の概要](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/credentials-overview)
- [証明書なしの認証](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificateless)
- [証明書](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificates)
- [クライアント シークレット](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/client-secrets)
- [トークンの暗号化解除](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/token-decryption)

#### 攻略ガイド

- [トークン キャッシュの構成](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/token-cache-overview)
- [トークン キャッシュのトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/token-cache-troubleshooting)
- [承認を設定する](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/authorization)

### Microsoft Entra ID 認証 SDK (サイドカー)

#### 概要

- [Entra ID 認証 SDK (サイドカー) とは?](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/overview)
- [Microsoftとの比較。Identity.Web](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/comparison)

#### 作業の開始

- [インストールと展開](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation)
- [構成参照](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/configuration)
- [セキュリティのベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/security)

#### チュートリアル

- [承認ヘッダーを検証する](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/validate-authorization-header)
- [ダウンストリーム API を呼び出す](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/call-downstream-api)
- [マネージド ID の使用](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/managed-identity)
- [TypeScript から統合する](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/using-from-typescript)
- [Pythonからの統合](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/using-from-python)

### フレームワーク サポート

#### 攻略ガイド

- [.NET Aspire](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/aspire)
- [ASP.NET Framework と .NET Standard](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/aspnet-framework)
- [Microsoft.Identity.Web と共に MSAL.NET を使用します。](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/msal-dotnet-framework)
- [OWIN の統合](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/owin)

#### リファレンス

- [IDownstreamApi への移行](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/migrate-to-downstreamapi)
- [Graph サービス クライアント](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/graph-service-client)

### ダウンストリーム API を呼び出す

#### 概念

- [API 呼び出し方法を選択する](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/overview)
- [トークン バインディング (mTLS)](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/token-binding)
- [エージェントのアイデンティティ](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/agent-identities)

#### 攻略ガイド

- [Web アプリから API を呼び出す](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/from-web-apps)
- [Web API から API を呼び出す](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/from-web-apis)
- [Microsoft Graph を呼び出す](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/microsoft-graph)
- [Azure SDK を呼び出す](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/azure-sdks)
- [カスタム API を呼び出す](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/custom-apis)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/advanced/api-gateways"} -->
## ゲートウェイの背後に保護された API をデプロイする

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/advanced/api-gateways
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Webで保護されたASP.NET Core Web APIをAzure API Management、Application Gateway、その他のリバースプロキシの背後にデプロイする方法を学びましょう。

Microsoft.Identity.Web で保護された ASP.NET Core Web API を、Azure API Management (APIM)、Azure Front Door、Azure Application Gateway を含む、Azure API ゲートウェイおよびリバースプロキシの背後にデプロイします。

### ゲートウェイの要件を理解する

ゲートウェイの背後に保護された API をデプロイする場合は、いくつかの問題に対処する必要があります。

- **転送されたヘッダー** - 元の要求コンテキスト (スキーム、ホスト、IP) を保持する
- **トークンの検証** - 対象ユーザーの要求がゲートウェイ URL と一致していることを確認する
- **CORS 構成** - クロスオリジン要求を正しく処理する
- **ヘルスエンドポイント** - 認証不要の正常性チェックを提供します
- **パスベースのルーティング** - ゲートウェイ レベルのパス プレフィックスをサポートする
- **SSL/TLS 終了** - ゲートウェイが SSL を終了するときに HTTPS を適切に処理する

### 一般的なゲートウェイ シナリオを確認する

要件に基づいてゲートウェイを選択します。 次のセクションでは、保護された API の最も一般的なAzure ゲートウェイ サービスについて説明します。

#### Azure API Management (APIM)

**ユース ケース:** ポリシー、レート制限、変換を使用したエンタープライズ API ゲートウェイ

**アーキテクチャ**:

```
Client → Microsoft Entra ID → Token
Client → APIM (apim.azure-api.net) → Backend API (app.azurewebsites.net)
```

**重要な考慮事項:**

- APIM ポリシーは、バックエンドに転送する前に JWT トークンを検証できます
- バックエンド API は引き続きトークンを検証します
- 対象ユーザー要求は、APIM URL またはバックエンド URL と一致する必要があります (適宜構成する)

#### Azure Front Door

**ユース ケース:** グローバル負荷分散、CDN、DDoS 保護

**アーキテクチャ**:

```
Client → Microsoft Entra ID → Token
Client → Front Door (azurefd.net) → Backend API (regional endpoints)
```

**重要な考慮事項:**

- Front Door は、 `X-Forwarded-*` ヘッダーを使用して要求を転送します
- Front Door での SSL/TLS 終端
- トークン対象ユーザーの検証には構成が必要

#### Azure Application Gateway

**ユース ケース:** リージョンの負荷分散、WAF、パスベースのルーティング

**アーキテクチャ**:

```
Client → Microsoft Entra ID → Token
Client → Application Gateway → Backend API (multiple instances)
```

**重要な考慮事項:**

- Web Application Firewall (WAF) 統合
- パスベースのルーティング規則
- バックエンド正常性プローブには、認証されていないエンドポイントが必要です

### 一般的なパターンを構成する

これらの構成パターンを適用して、保護された API がゲートウェイの背後で正しく動作することを確認します。

#### ヘッダーの転送ミドルウェア

ゲートウェイの背後にある場合は、常にフォワード ヘッダー ミドルウェアを設定します。 次のコードは、ミドルウェアを登録し、認証前に実行するように設定します。

```csharp
using Microsoft.AspNetCore.HttpOverrides;

var builder = WebApplication.CreateBuilder(args);

// Configure forwarded headers BEFORE authentication
builder.Services.Configure<ForwardedHeadersOptions>(options =>
{
    options.ForwardedHeaders = ForwardedHeaders.XForwardedFor |
                                ForwardedHeaders.XForwardedProto |
                                ForwardedHeaders.XForwardedHost;

    // Clear known networks/proxies to accept forwarded headers from any source
    // (Azure infrastructure will be the proxy)
    options.KnownNetworks.Clear();
    options.KnownProxies.Clear();

    // Limit to specific headers if needed
    options.ForwardedForHeaderName = "X-Forwarded-For";
    options.ForwardedProtoHeaderName = "X-Forwarded-Proto";
    options.ForwardedHostHeaderName = "X-Forwarded-Host";
});

// Add authentication
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"));

var app = builder.Build();

// USE forwarded headers BEFORE authentication middleware
app.UseForwardedHeaders();
app.UseAuthentication();
app.UseAuthorization();

app.Run();
```

転送されたヘッダー ミドルウェアは、次の理由で重要です。

- ログ記録のために元のクライアント IP アドレスを保持します
- `HttpContext.Request.Scheme`が元の HTTPS スキームを反映していることを確認します
- リダイレクト URL とトークン検証用の正しい `Host` ヘッダーを提供します

#### 2. トークン対象ユーザーの構成

##### オプション A: ゲートウェイ URL とバックエンド URL の両方を受け入れる

`appsettings.json`構成に複数の有効な対象ユーザーを追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "Audience": "api://your-client-id",
    "TokenValidationParameters": {
      "ValidAudiences": [
        "api://your-client-id",
        "https://your-backend.azurewebsites.net",
        "https://your-apim.azure-api.net"
      ]
    }
  }
}
```

または、 `Program.cs`でプログラムによって複数の対象ユーザーを構成します。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.Identity.Web;

builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

// Customize token validation to accept multiple audiences
builder.Services.Configure<JwtBearerOptions>(JwtBearerDefaults.AuthenticationScheme, options =>
{
    var existingValidation = options.TokenValidationParameters.AudienceValidator;

    options.TokenValidationParameters.AudienceValidator = (audiences, token, parameters) =>
    {
        var validAudiences = new[]
        {
            "api://your-client-id",
            "https://your-backend.azurewebsites.net",
            "https://your-apim.azure-api.net",
            builder.Configuration["AzureAd:ClientId"] // Also accept ClientId
        };

        return audiences.Any(a => validAudiences.Contains(a, StringComparer.OrdinalIgnoreCase));
    };
});
```

##### オプション B: APIM ポリシーで対象ユーザーを書き換える

バックエンドに転送する前に対象ユーザー要求を検証するように APIM を構成します。

```xml
<policies>
    <inbound>
        <validate-jwt header-name="Authorization" failed-validation-httpcode="401">
            <openid-config url="https://login.microsoftonline.com/{tenant-id}/v2.0/.well-known/openid-configuration" />
            <audiences>
                <audience>api://your-client-id</audience>
            </audiences>
        </validate-jwt>

        <!-- Optionally modify token claims for backend -->
        <set-header name="X-Gateway-Validated" exists-action="override">
            <value>true</value>
        </set-header>
    </inbound>
</policies>
```

#### 3. ヘルスエンドポイントの構成

ゲートウェイでは、プローブに認証不要の正常性エンドポイントが必要です。 認証ミドルウェアの前に正常性エンドポイントをマップして、トークンの検証をバイパスします。

```csharp
var app = builder.Build();

// Health endpoint BEFORE authentication middleware
app.MapGet("/health", () => Results.Ok(new { status = "healthy" }))
    .AllowAnonymous();

app.UseForwardedHeaders();
app.UseAuthentication();
app.UseAuthorization();

// Protected endpoints require authentication
app.MapControllers();

app.Run();
```

または、組み込みの ASP.NET Core Health Checks フレームワークを使用して、より充実した正常性レポートを作成することもできます。

```csharp
using Microsoft.Extensions.Diagnostics.HealthChecks;

builder.Services.AddHealthChecks()
    .AddCheck("api", () => HealthCheckResult.Healthy());

var app = builder.Build();

app.MapHealthChecks("/health").AllowAnonymous();
app.MapHealthChecks("/ready").AllowAnonymous();

app.UseForwardedHeaders();
app.UseAuthentication();
app.UseAuthorization();
app.MapControllers();

app.Run();
```

#### 4. ゲートウェイの背後での CORS 構成

フロントエンド アプリケーションで Azure Front Door または APIM を使用する場合は、ゲートウェイの配信元からの要求を許可するように CORS を構成します。

```csharp
builder.Services.AddCors(options =>
{
    options.AddPolicy("AllowGateway", policy =>
    {
        policy.WithOrigins(
            "https://your-apim.azure-api.net",
            "https://your-frontend.azurefd.net",
            "https://your-app.azurewebsites.net"
        )
        .AllowAnyMethod()
        .AllowAnyHeader()
        .AllowCredentials(); // If using cookies
    });
});

var app = builder.Build();

app.UseForwardedHeaders();
app.UseCors("AllowGateway");
app.UseAuthentication();
app.UseAuthorization();

app.Run();
```

重要

CORS は、転送されたヘッダー **の後** と認証 **の前に** 構成する必要があります。

### Azure API Managementとの統合

このセクションでは、保護された API をAzure API Managementの背後にデプロイするための完全な構成について説明します。

#### バックエンド API を構成する

`Program.cs` で転送されたヘッダーとMicrosoft Entra ID認証を設定します。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.AspNetCore.HttpOverrides;
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// Forwarded headers for APIM
builder.Services.Configure<ForwardedHeadersOptions>(options =>
{
    options.ForwardedHeaders = ForwardedHeaders.All;
    options.KnownNetworks.Clear();
    options.KnownProxies.Clear();
});

// Authentication
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"));

builder.Services.AddControllers();

var app = builder.Build();

// Middleware order matters
app.UseForwardedHeaders();
app.UseHttpsRedirection();
app.UseAuthentication();
app.UseAuthorization();
app.MapControllers();

app.Run();
```

Microsoft Entra構成を `appsettings.json` に追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-backend-api-client-id",
    "Audience": "api://your-backend-api-client-id"
  }
}
```

#### JWT 検証用の APIM 受信ポリシーを追加する

JWT トークンを検証し、レート制限を適用し、バックエンドに要求を転送する受信ポリシーを定義します。

```xml
<policies>
    <inbound>
        <base />

        <!-- Validate JWT token -->
        <validate-jwt header-name="Authorization" failed-validation-httpcode="401" failed-validation-error-message="Unauthorized">
            <openid-config url="https://login.microsoftonline.com/{your-tenant-id}/v2.0/.well-known/openid-configuration" />
            <audiences>
                <audience>api://your-backend-api-client-id</audience>
            </audiences>
            <issuers>
                <issuer>https://login.microsoftonline.com/{your-tenant-id}/v2.0</issuer>
            </issuers>
            <required-claims>
                <claim name="scp" match="any">
                    <value>access_as_user</value>
                </claim>
            </required-claims>
        </validate-jwt>

        <!-- Rate limiting -->
        <rate-limit calls="100" renewal-period="60" />

        <!-- Forward original host header -->
        <set-header name="X-Forwarded-Host" exists-action="override">
            <value>@(context.Request.OriginalUrl.Host)</value>
        </set-header>

        <!-- Forward to backend -->
        <set-backend-service base-url="https://your-backend.azurewebsites.net" />
    </inbound>

    <backend>
        <base />
    </backend>

    <outbound>
        <base />
    </outbound>

    <on-error>
        <base />
    </on-error>
</policies>
```

#### APIM API の設定を構成する

APIM 構成を完了するには、次の名前付き値と API 設定を使用します。

**名前付き値 (再利用性のため):**

- `tenant-id`: Microsoft Entra テナント ID
- `backend-api-client-id`: バックエンド API のクライアント ID
- `backend-base-url`: `https://your-backend.azurewebsites.net`

**API 設定:**

- **API URL サフィックス**: `/api` (省略可能なパス プレフィックス)
- **Web サービス URL**: 名前付き値を使用してポリシーを使用して設定する
- **サブスクリプションが必要**: はい (別のセキュリティ層を追加)

#### クライアント アプリケーションを構成する

クライアント アプリは、APIM ではなくバックエンド **API** のトークンを要求します。 次のコードは、トークンを取得し、APIM エンドポイントを介して API を呼び出します。

```csharp
// Client app requests token
var result = await app.AcquireTokenSilent(
    scopes: new[] { "api://your-backend-api-client-id/access_as_user" },
    account)
    .ExecuteAsync();

// Call APIM URL with token
var client = new HttpClient();
client.DefaultRequestHeaders.Authorization =
    new AuthenticationHeaderValue("Bearer", result.AccessToken);

// Add APIM subscription key
client.DefaultRequestHeaders.Add("Ocp-Apim-Subscription-Key", "your-subscription-key");

var response = await client.GetAsync("https://your-apim.azure-api.net/api/weatherforecast");
```

### Azure Front Door と統合する

Azure Front Doorの背後にあるグローバル分散用に保護された API を構成します。

#### バックエンド API を構成する

Azure Front Doorの転送されたヘッダーを`Program.cs`で設定します。

```csharp
using Microsoft.AspNetCore.HttpOverrides;

var builder = WebApplication.CreateBuilder(args);

// Configure for Azure Front Door
builder.Services.Configure<ForwardedHeadersOptions>(options =>
{
    options.ForwardedHeaders = ForwardedHeaders.XForwardedFor |
                                ForwardedHeaders.XForwardedProto |
                                ForwardedHeaders.XForwardedHost;

    // Accept headers from any source (Azure Front Door)
    options.KnownNetworks.Clear();
    options.KnownProxies.Clear();

    // Front Door specific headers
    options.ForwardedForHeaderName = "X-Forwarded-For";
    options.ForwardedProtoHeaderName = "X-Forwarded-Proto";
});

builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"));

var app = builder.Build();

app.UseForwardedHeaders();
app.UseAuthentication();
app.UseAuthorization();

app.MapControllers();

app.Run();
```

#### Front Door のオリジンを設定する

Azure ポータルで次の手順を実行して、Front Door の配信元を設定します。

1. Front Door プロファイルの作成
2. バックエンド API インスタンスで配信元グループを追加する
3. `/health` エンドポイントに正常性プローブを構成する
4. HTTPS のみの転送を設定する
5. WAF ポリシーを有効にする (省略可能)

**ヘルスプローブの設定:**

- **パス**: `/health`
- **プロトコル**: HTTPS
- **メソッド**: GET
- **間隔**: 30 秒

#### 複数のリージョンを処理する

Front Door の背後にある複数のリージョンにデプロイする場合は、ログ記録と診断に関するリージョン認識を追加します。

```csharp
// Add region awareness for logging/diagnostics
builder.Services.AddSingleton<IHttpContextAccessor, HttpContextAccessor>();

app.Use(async (context, next) =>
{
    // Log the actual client IP and region
    var clientIp = context.Connection.RemoteIpAddress?.ToString();
    var forwardedFor = context.Request.Headers["X-Forwarded-For"].ToString();
    var frontDoorId = context.Request.Headers["X-Azure-FDID"].ToString();

    // Add to logger scope or response headers
    context.Response.Headers.Add("X-Served-By-Region",
        builder.Configuration["Region"] ?? "unknown");

    await next();
});
```

#### Front Door を使用してトークンを検証する

クライアントが Front Door URL のスコープを持つトークンを要求する場合は、有効な対象ユーザーリストに追加します。

```csharp
builder.Services.Configure<JwtBearerOptions>(JwtBearerDefaults.AuthenticationScheme, options =>
{
    options.TokenValidationParameters.ValidAudiences = new[]
    {
        "api://your-backend-api-client-id",
        "https://your-frontend.azurefd.net", // Front Door URL
        builder.Configuration["AzureAd:ClientId"]
    };
});
```

### Azure Application Gateway との統合

Azure Application Gateway の背後にある保護された API を Web Application Firewall (WAF) サポートで構成します。

#### バックエンド API を構成する

Application Gateway の転送用ヘッダーを `Program.cs` で設定します。

```csharp
using Microsoft.AspNetCore.HttpOverrides;

var builder = WebApplication.CreateBuilder(args);

// Application Gateway uses standard forwarded headers
builder.Services.Configure<ForwardedHeadersOptions>(options =>
{
    options.ForwardedHeaders = ForwardedHeaders.XForwardedFor |
                                ForwardedHeaders.XForwardedProto;
    options.KnownNetworks.Clear();
    options.KnownProxies.Clear();
});

builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"));

builder.Services.AddHealthChecks();

var app = builder.Build();

// Health endpoint for Application Gateway probes
app.MapHealthChecks("/health").AllowAnonymous();

app.UseForwardedHeaders();
app.UseAuthentication();
app.UseAuthorization();
app.MapControllers();

app.Run();
```

#### Application Gateway の設定を構成する

Azure ポータルで、次のバックエンド、正常性プローブ、および WAF 設定を設定します。

**バックエンド設定:**

- **プロトコル**: HTTPS (推奨) または HTTP
- **ポート**: 443 または 80
- **オーバーライド バックエンド パス**: いいえ (必要な場合を除く)
- **カスタム プローブ**: はい、`/health`を指しています

**健康プローブ:**

- **プロトコル**: HTTPS または HTTP
- **ホスト**: 既定値のままにするか、指定します
- **パス**: `/health`
- **間隔**: 30 秒
- **異常しきい値**: 3

**WAF ポリシー:**

- OWASP 3.2 ルールセットで WAF を有効にする
- **重要**: `Authorization` ヘッダー内の JWT トークンがブロックされていないことを確認する
- "Authorization" を含む `RequestHeaderNames` の WAF 除外を作成することが必要になる場合があります

#### パスベースのルーティングを設定する

パスベースのルーティング規則を使用する場合は、パス プレフィックスを処理するようにバックエンド API を構成します。

```csharp
// Backend API should work regardless of path prefix
var app = builder.Build();

// Option 1: Use path base (if gateway adds prefix)
app.UsePathBase("/api/v1");

// Option 2: Configure routing explicitly
app.UseForwardedHeaders();
app.UseAuthentication();
app.UseAuthorization();

app.MapControllers();

app.Run();
```

**Application Gateway ルール:**

- **パス**: `/api/v1/*`
- **バックエンド ターゲット**: バックエンド プール
- **バックエンド設定**: 構成済みの設定を使用する

### 一般的な問題のトラブルシューティング

これらのソリューションを使用して、ゲートウェイの背後に保護された API をデプロイするときの最も一般的な問題を解決します。

#### 問題: 401 ゲートウェイの背後にデプロイした後に承認されていません

**症状：**

- API はローカルで動作しますが、ゲートウェイの背後で 401 を返します
- トークンは、jwt.ms でデコードされると有効なようです

**考えられる原因**:

1. **対象ユーザー要求の不一致**

    ```bash
    # Check token audience
    # Decode token and verify 'aud' claim matches one of:
    # - api://your-client-id
    # - https://your-backend.azurewebsites.net
    # - https://your-gateway-url
    ```
2. **転送されたヘッダー ミドルウェアが見つかりません**

    ```csharp
    // Ensure this is BEFORE authentication
    app.UseForwardedHeaders();
    app.UseAuthentication();
    ```
3. **HTTPS リダイレクトの問題**

    ```csharp
    // If gateway terminates SSL, may need to disable or configure carefully
    if (!app.Environment.IsDevelopment())
    {
        app.UseHttpsRedirection();
    }
    ```

**Solution:**

- デバッグ ログを有効にしてトークン検証の詳細を表示する
- トークン検証に複数の有効な対象ユーザーを追加する
- `X-Forwarded-*` ヘッダーがゲートウェイによって転送されることを確認する

#### 問題: ヘルスプローブが失敗する

**症状：**

- ゲートウェイによってバックエンドが異常としてマークされる
- ヘルスエンドポイントから 401 が返される

**Solution:**

認証ミドルウェアの前にヘルスチェックエンドポイントが実行されるようにします。

```csharp
// Ensure health endpoint is BEFORE authentication
app.MapHealthChecks("/health").AllowAnonymous();

// Alternative: Use custom middleware
app.Map("/health", healthApp =>
{
    healthApp.Run(async context =>
    {
        context.Response.StatusCode = 200;
        await context.Response.WriteAsync("healthy");
    });
});

app.UseAuthentication(); // Health endpoint bypasses this
```

#### 問題: Front Door の背後にある CORS エラー

**症状：**

- プレフライト OPTIONS 要求が失敗する
- ブラウザー コンソールに CORS エラーが表示される

**Solution:**

CORS ポリシーに Front Door とフロントエンドのオリジンを追加します。

```csharp
builder.Services.AddCors(options =>
{
    options.AddDefaultPolicy(policy =>
    {
        policy.WithOrigins(
            "https://your-frontend.azurefd.net",
            "https://your-app.com"
        )
        .AllowAnyMethod()
        .AllowAnyHeader()
        .AllowCredentials();
    });
});

var app = builder.Build();

app.UseForwardedHeaders();
app.UseCors(); // Before authentication
app.UseAuthentication();
app.UseAuthorization();
```

#### 問題: ログにおける「転送されたヘッダー」の警告

**症状：**

```
Microsoft.AspNetCore.HttpOverrides.ForwardedHeadersMiddleware: Unknown proxy
```

**Solution:**

既知のネットワークとプロキシをクリアして、Azureインフラストラクチャから転送されたヘッダーを受け入れます。

```csharp
builder.Services.Configure<ForwardedHeadersOptions>(options =>
{
    // Clear known networks to accept from any proxy
    options.KnownNetworks.Clear();
    options.KnownProxies.Clear();

    // Or explicitly add Azure IP ranges (more secure but complex)
    // options.KnownProxies.Add(IPAddress.Parse("20.x.x.x"));
});
```

#### 問題: APIM は 401 を返しますが、バックエンドは 200 を返します

**症状：**

- トークンはバックエンドに対して有効です
- APIM `validate-jwt` ポリシーが失敗する

**Solution:**

APIM ポリシーの対象ユーザーがトークンの対象ユーザーと一致するかどうかを確認します。

```xml
<validate-jwt header-name="Authorization">
    <openid-config url="https://login.microsoftonline.com/{tenant}/v2.0/.well-known/openid-configuration" />
    <audiences>
        <!-- Must match the 'aud' claim in your token -->
        <audience>api://your-backend-api-client-id</audience>
    </audiences>
</validate-jwt>
```

#### 問題: 複数の認証スキームが競合する

**症状：**

- JWT ベアラーとその他のスキームの両方を使用する
- 誤ったスキームが選択されている

**Solution:**

コントローラーで認証スキームを明示的に指定します。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.Identity.Web;

builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"))
    .AddScheme<MyCustomOptions, MyCustomHandler>("CustomScheme", options => {});

// In controller, specify scheme explicitly
[Authorize(AuthenticationSchemes = JwtBearerDefaults.AuthenticationScheme)]
public class WeatherForecastController : ControllerBase
{
    // ...
}
```

### ベスト プラクティスに従う

これらのプラクティスを適用して、ゲートウェイの背後に安全で回復性の高い API デプロイを構築します。

#### 1. 多層防御

ゲートウェイ**がトークンを検証した場合でも、バックエンド API でトークンを常**に検証します。

```csharp
// Gateway validates token (APIM policy)
// Backend ALSO validates token (Microsoft.Identity.Web)
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"));
```

ゲートウェイの構成は変更でき、トークンを再生できます。 多層防御は、セキュリティにとって非常に重要です。

#### 2. ゲートウェイ間通信にマネージド ID を使用する

ゲートウェイが独自の ID でバックエンドを呼び出す場合は、ユーザー トークンとマネージド ID トークンの両方を受け入れるようにバックエンドを構成します。

```csharp
// Backend accepts both user tokens and gateway's managed identity
builder.Services.Configure<JwtBearerOptions>(JwtBearerDefaults.AuthenticationScheme, options =>
{
    options.TokenValidationParameters.ValidAudiences = new[]
    {
        "api://backend-api-client-id", // User tokens
        "https://management.azure.com" // Managed identity tokens (if applicable)
    };
});
```

#### 3.ゲートウェイ メトリックを監視する

ゲートウェイのデプロイの可視性を維持するために、次の主要なメトリックを追跡します。

- 401/403 エラー率
- トークン検証エラー
- 正常性プローブの障害
- 転送されたヘッダー (デバッグ用)

#### 4. Application Insights を使用する

Application Insights テレメトリを追加して、ゲートウェイ固有の要求プロパティをログに記録します。

```csharp
builder.Services.AddApplicationInsightsTelemetry();

// Log custom properties
app.Use(async (context, next) =>
{
    var telemetry = context.RequestServices.GetRequiredService<TelemetryClient>();
    telemetry.TrackEvent("ApiRequest", new Dictionary<string, string>
    {
        ["ForwardedFor"] = context.Request.Headers["X-Forwarded-For"],
        ["OriginalHost"] = context.Request.Headers["X-Forwarded-Host"],
        ["Gateway"] = "APIM" // or "FrontDoor", "AppGateway"
    });

    await next();
});
```

#### 5. 正常性を準備完了から分離する

ライブネス (サービスは実行中ですか?) と準備 (サービスがトラフィックを受け入れるか) のチェックには、個別のエンドポイントを使用します。

```csharp
// Health: Is the service running?
app.MapGet("/health", () => Results.Ok()).AllowAnonymous();

// Ready: Can the service accept traffic?
app.MapHealthChecks("/ready", new HealthCheckOptions
{
    Predicate = check => check.Tags.Contains("ready")
}).AllowAnonymous();

builder.Services.AddHealthChecks()
    .AddCheck("database", () => /* check DB */ , tags: new[] { "ready" })
    .AddCheck("cache", () => /* check cache */ , tags: new[] { "ready" });
```

#### 6. ゲートウェイの構成を文書化する

次のドキュメントを含む README または Wiki ページを作成します。

- 使用中のゲートウェイはどれですか
- トークンの対象ユーザーの期待
- CORS 構成
- ヘルスプローブエンドポイント
- 転送されたヘッダーの構成
- 緊急ロールバック手順

### Azure API Managementを使用して完全な例を作成する

このセクションでは、Microsoft Entra ID認証を使用したAzure API Managementの背後にある ASP.NET Core API の完全な実稼働対応の例を示します。

#### バックエンド API (ASP.NET Core)

次の `Program.cs` では、転送ヘッダー、Microsoft Entra 認証、正常性チェック、および Application Insights を構成します。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.AspNetCore.HttpOverrides;
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// Forwarded headers for APIM
builder.Services.Configure<ForwardedHeadersOptions>(options =>
{
    options.ForwardedHeaders = ForwardedHeaders.All;
    options.KnownNetworks.Clear();
    options.KnownProxies.Clear();
});

// Authentication
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddMicrosoftGraph()
    .AddInMemoryTokenCaches();

// Application Insights
builder.Services.AddApplicationInsightsTelemetry();

// Health checks
builder.Services.AddHealthChecks();

builder.Services.AddControllers();

var app = builder.Build();

// Health endpoint (unauthenticated)
app.MapHealthChecks("/health").AllowAnonymous();

// Middleware order is critical
app.UseForwardedHeaders();
app.UseHttpsRedirection();
app.UseAuthentication();
app.UseAuthorization();

app.MapControllers();

app.Run();
```

次のMicrosoft Entraと Application Insights の構成を `appsettings.json` に追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "backend-api-client-id",
    "Audience": "api://backend-api-client-id"
  },
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning",
      "Microsoft.Identity.Web": "Debug"
    }
  },
  "ApplicationInsights": {
    "ConnectionString": "your-connection-string"
  }
}
```

次のコントローラーでは、デバッグ用の認証ヘッダーとログ転送ヘッダーが必要です。

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Identity.Web.Resource;

[Authorize]
[ApiController]
[Route("[controller]")]
[RequiredScope("access_as_user")]
public class WeatherForecastController : ControllerBase
{
    private readonly ILogger<WeatherForecastController> _logger;

    public WeatherForecastController(ILogger<WeatherForecastController> logger)
    {
        _logger = logger;
    }

    [HttpGet]
    public IActionResult Get()
    {
        // Log forwarded headers for debugging
        var forwardedFor = HttpContext.Request.Headers["X-Forwarded-For"];
        var forwardedHost = HttpContext.Request.Headers["X-Forwarded-Host"];

        _logger.LogInformation(
            "Request from {ForwardedFor} via {ForwardedHost}",
            forwardedFor,
            forwardedHost);

        return Ok(new[] { "Weather", "Forecast", "Data" });
    }
}
```

#### APIM 構成

次の受信ポリシーは、JWT トークンの検証、レート制限の適用、ヘッダーの転送、CORS の構成を行います。

```xml
<policies>
    <inbound>
        <base />

        <!-- Rate limiting per subscription -->
        <rate-limit-by-key calls="100" renewal-period="60"
                           counter-key="@(context.Subscription.Id)" />

        <!-- Validate JWT -->
        <validate-jwt header-name="Authorization"
                      failed-validation-httpcode="401"
                      failed-validation-error-message="Unauthorized">
            <openid-config url="https://login.microsoftonline.com/{tenant-id}/v2.0/.well-known/openid-configuration" />
            <audiences>
                <audience>api://backend-api-client-id</audience>
            </audiences>
            <issuers>
                <issuer>https://login.microsoftonline.com/{tenant-id}/v2.0</issuer>
            </issuers>
            <required-claims>
                <claim name="scp" match="any">
                    <value>access_as_user</value>
                </claim>
            </required-claims>
        </validate-jwt>

        <!-- Forward headers -->
        <set-header name="X-Forwarded-Host" exists-action="override">
            <value>@(context.Request.OriginalUrl.Host)</value>
        </set-header>
        <set-header name="X-Forwarded-Proto" exists-action="override">
            <value>@(context.Request.OriginalUrl.Scheme)</value>
        </set-header>

        <!-- Backend URL -->
        <set-backend-service base-url="https://your-backend.azurewebsites.net" />
    </inbound>

    <backend>
        <base />
    </backend>

    <outbound>
        <base />

        <!-- Add CORS headers if needed -->
        <cors>
            <allowed-origins>
                <origin>https://your-frontend.com</origin>
            </allowed-origins>
            <allowed-methods>
                <method>GET</method>
                <method>POST</method>
            </allowed-methods>
            <allowed-headers>
                <header>*</header>
            </allowed-headers>
        </cors>
    </outbound>

    <on-error>
        <base />
    </on-error>
</policies>
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/advanced/customization"} -->
## Microsoft.Identity.Web を使用して認証をカスタマイズします。

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/advanced/customization
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Web を使用して ASP.NET Core アプリの認証動作をカスタマイズし、セキュリティを維持しつつ、イベント、クレーム、サインインオプションを設定します。

Microsoft.Identity.Web は、Microsoft Entra ID と統合された ASP.NET Core アプリケーションにおいて、認証および承認のためのセキュリティ保護されたデフォルトを提供します。 ライブラリの組み込みのセキュリティ機能を維持しながら、認証動作のさまざまな側面をカスタマイズできます。

### カスタマイズ可能な領域を特定する

| 面積 | カスタマイズ オプション |
| --- | --- |
| **Configuration** | すべての `MicrosoftIdentityOptions`、 `OpenIdConnectOptions`、 `JwtBearerOptions` プロパティ |
| **イベント** | OpenID Connect イベント (`OnTokenValidated`、 `OnRedirectToIdentityProvider`など) |
| **トークンの取得** | 関連付け ID、追加のクエリ パラメーター |
| **請求** | カスタム要求を追加する `ClaimsPrincipal` |
| **UI** | サインアウト ページ、リダイレクト動作 |
| **サインイン** | ログイン ヒント、ドメイン ヒント |

### カスタマイズ方法を選択する

次の表は、カスタマイズできる領域と、各領域でサポートされる内容をまとめたものです。

オプションをカスタマイズするには、次の 2 つの方法のいずれかを使用します。

1. **`Configure<TOptions>`** - 使用する前にオプションを構成する
2. **`PostConfigure<TOptions>`** - すべての `Configure` 呼び出しの後にオプションを構成します

**実行順序:**

```
Configure → Configure → ... → PostConfigure → PostConfigure → ... → Options used
```

### 認証オプションを構成する

このセクションでは、Microsoft.Identity.Webで使用されるさまざまな認証オプションクラスを設定する方法について説明します。

#### 構成マッピングについて

`"AzureAd"`の `appsettings.json` セクションは、複数のクラスにマップされます。

- [`MicrosoftIdentityOptions`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.web.microsoftidentityoptions)
- [`ConfidentialClientApplicationOptions`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplicationoptions)

これらのクラスの任意のプロパティを構成で使用できます。

#### パターン 1: MicrosoftIdentityOptions を構成する

次のコードでは、PII ログの有効化、クライアント機能の設定、トークン検証パラメーターの調整を行うために、 `MicrosoftIdentityOptions` をカスタマイズします。

```csharp
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"));

// Customize Microsoft Identity options
builder.Services.Configure<MicrosoftIdentityOptions>(options =>
{
    // Enable PII logging (development only!)
    options.EnablePiiLogging = true;

    // Custom client capabilities
    options.ClientCapabilities = new[] { "CP1", "CP2" };

    // Override token validation parameters
    options.TokenValidationParameters.ValidateLifetime = true;
    options.TokenValidationParameters.ClockSkew = TimeSpan.FromMinutes(5);
});

var app = builder.Build();
```

#### パターン 2: OpenIdConnectOptions (Web アプリ) を構成する

次のコードでは、Web アプリの `OpenIdConnectOptions` をカスタマイズして、応答の種類を設定し、スコープを追加し、Cookie とトークンの検証設定を構成します。

```csharp
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"));

// Customize OpenIdConnect options
builder.Services.Configure<OpenIdConnectOptions>(
    OpenIdConnectDefaults.AuthenticationScheme,
    options =>
{
    // Override response type
    options.ResponseType = "code id_token";

    // Add extra scopes
    options.Scope.Add("offline_access");
    options.Scope.Add("profile");

    // Customize token validation
    options.TokenValidationParameters.NameClaimType = "preferred_username";
    options.TokenValidationParameters.RoleClaimType = "roles";

    // Set redirect URI
    options.CallbackPath = "/signin-oidc";

    // Configure cookie options
    options.Cookie.HttpOnly = true;
    options.Cookie.SecurePolicy = CookieSecurePolicy.Always;
    options.Cookie.SameSite = SameSiteMode.Lax;
});
```

#### パターン 3: JwtBearerOptions (Web API) を構成する

次のコードでは、Web API の `JwtBearerOptions` をカスタマイズして、有効な対象ユーザー、要求マッピング、トークンの有効期間の検証を設定します。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;

builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"));

// Customize JWT Bearer options
builder.Services.Configure<JwtBearerOptions>(
    JwtBearerDefaults.AuthenticationScheme,
    options =>
{
    // Customize audience validation
    options.TokenValidationParameters.ValidAudiences = new[]
    {
        "api://your-api-client-id",
        "https://your-api.com"
    };

    // Set custom claim mappings
    options.TokenValidationParameters.NameClaimType = "name";
    options.TokenValidationParameters.RoleClaimType = "roles";

    // Customize token validation
    options.TokenValidationParameters.ValidateLifetime = true;
    options.TokenValidationParameters.ClockSkew = TimeSpan.Zero; // No tolerance
});
```

#### パターン 4: Cookie オプションを構成する

次のコードでは、セキュリティ設定や有効期限の動作など、アプリの Cookie ポリシーと Cookie 認証オプションを構成します。

```csharp
using Microsoft.AspNetCore.Authentication.Cookies;

// Configure cookie policy
builder.Services.Configure<CookiePolicyOptions>(options =>
{
    options.MinimumSameSitePolicy = SameSiteMode.Lax;
    options.Secure = CookieSecurePolicy.Always;
    options.HttpOnly = Microsoft.AspNetCore.CookiePolicy.HttpOnlyPolicy.Always;
});

// Configure cookie authentication options
builder.Services.Configure<CookieAuthenticationOptions>(
    CookieAuthenticationDefaults.AuthenticationScheme,
    options =>
{
    options.Cookie.Name = "MyApp.Auth";
    options.Cookie.HttpOnly = true;
    options.Cookie.SecurePolicy = CookieSecurePolicy.Always;
    options.Cookie.SameSite = SameSiteMode.Lax;
    options.ExpireTimeSpan = TimeSpan.FromHours(1);
    options.SlidingExpiration = true;
});
```

### イベント ハンドラーをカスタマイズする

OpenID Connect と JWT Bearer 認証では、フックできるイベントが公開されます。 Microsoft。Identity.Web は独自のイベント ハンドラーを設定するため、組み込みの機能を維持するには、カスタム ハンドラーを既存のハンドラーと連結する必要があります。

#### 既存のハンドラーを保持する

カスタム イベント ハンドラーを追加するときは、常に既存のハンドラーを保存して呼び出します。 次の例は、間違った正しい方法を示しています。

次のコード**誤って**Microsoft.Identity.Web ハンドラーを上書きします。

```csharp
services.Configure<JwtBearerOptions>(JwtBearerDefaults.AuthenticationScheme, options =>
{
    options.Events.OnTokenValidated = async context =>
    {
        // Your code - but you LOST the built-in validation!
        await Task.CompletedTask;
    };
});
```

次のコードは、既存のハンドラーと **正しく** チェーンします。

```csharp
services.Configure<JwtBearerOptions>(JwtBearerDefaults.AuthenticationScheme, options =>
{
    var existingOnTokenValidatedHandler = options.Events.OnTokenValidated;

    options.Events.OnTokenValidated = async context =>
    {
        // Call Microsoft.Identity.Web's handler FIRST
        await existingOnTokenValidatedHandler(context);

        // Then your custom code
        // (executes AFTER built-in security checks)
        var identity = context.Principal.Identity as ClaimsIdentity;
        identity?.AddClaim(new Claim("custom_claim", "custom_value"));
    };
});
```

#### 一般的なイベント シナリオを適用する

##### トークン検証後にカスタム要求を追加する

次のコードでは、Web API でのトークン検証後に、 `ClaimsPrincipal` にカスタム要求を追加します。 データベースからユーザーの部署を検索し、電子メール ドメインに基づいてアプリケーション固有のロールを割り当てます。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;
using System.Security.Claims;

builder.Services.Configure<JwtBearerOptions>(
    JwtBearerDefaults.AuthenticationScheme,
    options =>
{
    var existingHandler = options.Events.OnTokenValidated;

    options.Events.OnTokenValidated = async context =>
    {
        // Preserve built-in validation
        await existingHandler(context);

        // Add custom claims
        var identity = context.Principal.Identity as ClaimsIdentity;

        // Example: Add department claim from database
        var userObjectId = context.Principal.FindFirst("oid")?.Value;
        if (!string.IsNullOrEmpty(userObjectId))
        {
            var department = await GetUserDepartment(userObjectId);
            identity?.AddClaim(new Claim("department", department));
        }

        // Example: Add application-specific role
        var email = context.Principal.FindFirst("email")?.Value;
        if (email?.EndsWith("@admin.com") == true)
        {
            identity?.AddClaim(new Claim(ClaimTypes.Role, "SuperAdmin"));
        }
    };
});
```

次のコードでは、トークンの検証後に追加のユーザー プロファイル データを取得するMicrosoft Graphを呼び出して、Web アプリにカスタム要求を追加します。

```csharp
using Microsoft.AspNetCore.Authentication.OpenIdConnect;

builder.Services.Configure<OpenIdConnectOptions>(
    OpenIdConnectDefaults.AuthenticationScheme,
    options =>
{
    var existingHandler = options.Events.OnTokenValidated;

    options.Events.OnTokenValidated = async context =>
    {
        // Preserve built-in processing
        await existingHandler(context);

        // Call Microsoft Graph to get additional user data
        var graphClient = context.HttpContext.RequestServices
            .GetRequiredService<GraphServiceClient>();

        var user = await graphClient.Me.GetAsync();

        var identity = context.Principal.Identity as ClaimsIdentity;
        identity?.AddClaim(new Claim("jobTitle", user?.JobTitle ?? ""));
        identity?.AddClaim(new Claim("department", user?.Department ?? ""));
    };
});
```

##### 承認要求にクエリ パラメーターを追加する

次のコードは、Microsoft Entra ID プロバイダーに送信された承認要求にカスタム クエリ パラメーターを追加します。

```csharp
builder.Services.Configure<OpenIdConnectOptions>(
    OpenIdConnectDefaults.AuthenticationScheme,
    options =>
{
    var existingHandler = options.Events.OnRedirectToIdentityProvider;

    options.Events.OnRedirectToIdentityProvider = async context =>
    {
        // Preserve existing behavior
        if (existingHandler != null)
        {
            await existingHandler(context);
        }

        // Add custom query parameters
        context.ProtocolMessage.Parameters.Add("slice", "testslice");
        context.ProtocolMessage.Parameters.Add("custom_param", "custom_value");

        // Conditional parameters based on request
        if (context.HttpContext.Request.Query.ContainsKey("prompt"))
        {
            context.ProtocolMessage.Prompt = context.HttpContext.Request.Query["prompt"];
        }
    };
});
```

##### 認証エラーの処理をカスタマイズする

次のコードは、エラーをログに記録し、カスタム JSON エラー応答を返すことによって、認証エラーを処理します。

```csharp
builder.Services.Configure<OpenIdConnectOptions>(
    OpenIdConnectDefaults.AuthenticationScheme,
    options =>
{
    options.Events.OnAuthenticationFailed = async context =>
    {
        // Log the error
        var logger = context.HttpContext.RequestServices
            .GetRequiredService<ILogger<Program>>();
        logger.LogError(context.Exception, "Authentication failed");

        // Customize error response
        context.Response.StatusCode = 401;
        context.Response.ContentType = "application/json";
        await context.Response.WriteAsync($$"""
            {
                "error": "authentication_failed",
                "error_description": "{{context.Exception.Message}}"
            }
            """);

        context.HandleResponse(); // Suppress default error handling
    };
});
```

##### アクセス拒否の処理

次のコードは、ユーザーが同意を拒否したときにカスタム ページにリダイレクトします。

```csharp
builder.Services.Configure<OpenIdConnectOptions>(
    OpenIdConnectDefaults.AuthenticationScheme,
    options =>
{
    options.Events.OnAccessDenied = async context =>
    {
        // User denied consent
        context.Response.Redirect("/Home/AccessDenied");
        context.HandleResponse();
        await Task.CompletedTask;
    };
});
```

### トークンの取得をカスタマイズする

`IDownstreamApi`にオプションを渡すことで、ダウンストリーム API を呼び出すときにトークンを取得する方法をカスタマイズできます。

#### カスタム オプションで IDownstreamApi を使用する

次のコードは、 `IDownstreamApi`を介してトークンを取得するときに、関連付け ID と追加のクエリ パラメーターを渡します。

```csharp
using Microsoft.Identity.Abstractions;

public class TodoListController : ControllerBase
{
    private readonly IDownstreamApi _downstreamApi;

    public TodoListController(IDownstreamApi downstreamApi)
    {
        _downstreamApi = downstreamApi;
    }

    [HttpGet("{id}")]
    public async Task<ActionResult> GetTodo(int id, Guid correlationId)
    {
        var result = await _downstreamApi.GetForUserAsync<Todo>(
            "TodoListService",
            options =>
            {
                options.RelativePath = $"api/todolist/{id}";

                // Customize token acquisition
                options.TokenAcquisitionOptions = new TokenAcquisitionOptions
                {
                    CorrelationId = correlationId,
                    ExtraQueryParameters = new Dictionary<string, string>
                    {
                        { "slice", "test_slice" }
                    }
                };
            });

        return Ok(result);
    }
}
```

### UI をカスタマイズする

ユーザーがサインインおよびサインアウトした後の場所を制御し、サインアウトエクスペリエンスをカスタマイズできます。

#### サインイン後に特定のページにリダイレクトする

サインイン後にユーザーを特定のページに送信するには、 `redirectUri` パラメーターを使用します。

```html
<!-- Razor view -->
<a href="/MicrosoftIdentity/Account/SignIn?redirectUri=/Dashboard">Sign In</a>

<!-- Or in controller -->
[HttpGet]
public IActionResult SignInToDashboard()
{
    return RedirectToAction("SignIn", "Account", new
    {
        area = "MicrosoftIdentity",
        redirectUri = "/Dashboard"
    });
}
```

#### サインアウトページをカスタマイズする

**オプション 1: Razor ページをオーバーライドする**

カスタム コンテンツを使用して `Areas/MicrosoftIdentity/Pages/Account/SignedOut.cshtml` にファイルを作成します。

```cshtml
@page
@model Microsoft.Identity.Web.UI.Areas.MicrosoftIdentity.Pages.Account.SignedOutModel
@{
    ViewData["Title"] = "Signed out";
}

<div class="container text-center mt-5">
    <h1>You have been signed out</h1>
    <p>Thank you for using our application.</p>
    <a asp-area="" asp-controller="Home" asp-action="Index" class="btn btn-primary">
        Return to Home
    </a>
</div>
```

**オプション 2: カスタム ページにリダイレクトする**

次のコードは、ユーザーを既定ではなくカスタムのサインアウト ページにリダイレクトします。

```csharp
builder.Services.Configure<OpenIdConnectOptions>(
    OpenIdConnectDefaults.AuthenticationScheme,
    options =>
{
    options.Events.OnSignedOutCallbackRedirect = context =>
    {
        context.Response.Redirect("/Home/SignedOut");
        context.HandleResponse();
        return Task.CompletedTask;
    };
});
```

### サインイン エクスペリエンスをカスタマイズする

#### ログイン ヒントとドメイン ヒントを使用する

ユーザー名を事前に設定し、特定のMicrosoft Entra テナントにユーザーを誘導することで、サインイン エクスペリエンスを効率化します。

##### ヒントを理解する

| Hint | Purpose | 例 |
| --- | --- | --- |
| **loginHint** | ユーザー名/電子メール フィールドを事前設定する | `"user@contoso.com"` |
| **domainHint** | 特定のテナント ログイン ページに直接移動する | `"contoso.com"` |

##### ヒント パターンを適用する

**パターン 1: コントローラー ベース**

次のコードは、標準サインイン、ログイン ヒント、ドメイン ヒント、またはその両方を使用したサインインに対するコントローラー アクションを示しています。

```csharp
using Microsoft.AspNetCore.Mvc;

public class AuthController : Controller
{
    [HttpGet]
    public IActionResult SignIn()
    {
        // Standard sign-in
        return RedirectToAction("SignIn", "Account", new
        {
            area = "MicrosoftIdentity",
            redirectUri = "/Dashboard"
        });
    }

    [HttpGet]
    public IActionResult SignInWithLoginHint()
    {
        // Pre-populate username
        return RedirectToAction("SignIn", "Account", new
        {
            area = "MicrosoftIdentity",
            redirectUri = "/Dashboard",
            loginHint = "user@contoso.com"
        });
    }

    [HttpGet]
    public IActionResult SignInWithDomainHint()
    {
        // Direct to Contoso tenant
        return RedirectToAction("SignIn", "Account", new
        {
            area = "MicrosoftIdentity",
            redirectUri = "/Dashboard",
            domainHint = "contoso.com"
        });
    }

    [HttpGet]
    public IActionResult SignInWithBothHints()
    {
        // Pre-populate AND direct to tenant
        return RedirectToAction("SignIn", "Account", new
        {
            area = "MicrosoftIdentity",
            redirectUri = "/Dashboard",
            loginHint = "user@contoso.com",
            domainHint = "contoso.com"
        });
    }
}
```

**パターン 2: ビュー ベース**

次の HTML は、さまざまなヒント構成を持つサインイン リンクを示しています。

```html
<div class="sign-in-options">
    <h2>Sign In Options</h2>

    <!-- Standard sign-in -->
    <a href="/MicrosoftIdentity/Account/SignIn?redirectUri=/Dashboard"
       class="btn btn-primary">
        Sign In
    </a>

    <!-- With login hint -->
    <a href="/MicrosoftIdentity/Account/SignIn?redirectUri=/Dashboard&loginHint=user@contoso.com"
       class="btn btn-secondary">
        Sign In as user@contoso.com
    </a>

    <!-- With domain hint -->
    <a href="/MicrosoftIdentity/Account/SignIn?redirectUri=/Dashboard&domainHint=contoso.com"
       class="btn btn-secondary">
        Sign In (Contoso)
    </a>
</div>
```

**パターン 3: OnRedirectToIdentityProvider を使用したプログラム**

次のコードは、ID プロバイダーへのリダイレクト中にクエリ パラメーターと Cookie に基づいてヒントを動的に設定します。

```csharp
builder.Services.Configure<OpenIdConnectOptions>(
    OpenIdConnectDefaults.AuthenticationScheme,
    options =>
{
    var existingHandler = options.Events.OnRedirectToIdentityProvider;

    options.Events.OnRedirectToIdentityProvider = async context =>
    {
        if (existingHandler != null)
        {
            await existingHandler(context);
        }

        // Add hints based on application logic
        if (context.HttpContext.Request.Query.TryGetValue("tenant", out var tenant))
        {
            context.ProtocolMessage.DomainHint = tenant;
        }

        // Get suggested user from cookie or session
        var suggestedUser = context.HttpContext.Request.Cookies["LastSignedInUser"];
        if (!string.IsNullOrEmpty(suggestedUser))
        {
            context.ProtocolMessage.LoginHint = suggestedUser;
        }
    };
});
```

##### 利用事例

**Eコマース プラットフォーム:**

```csharp
// Pre-fill returning customer email
loginHint = customerEmail
```

**B2B アプリケーション:**

```csharp
// Direct to customer's tenant
domainHint = customerDomain
```

**マルチテナント型SaaS:**

```csharp
// Route based on subdomain
domainHint = GetTenantFromSubdomain(Request.Host)
```

### ベスト プラクティスに従う

#### やるべきこと

**1. 常に既存のイベント ハンドラーを保持します。** カスタム ロジックを実行する前に、既存のハンドラーを保存して呼び出します。

```csharp
var existingHandler = options.Events.OnTokenValidated;
options.Events.OnTokenValidated = async context =>
{
    await existingHandler(context); // Call Microsoft.Identity.Web's handler
    // Your custom code
};
```

**2. トレースに関連付け ID を使用します。** 診断用のトークン取得要求に関連付け ID をアタッチします。

```csharp
var tokenOptions = new TokenAcquisitionOptions
{
    CorrelationId = Activity.Current?.Id ?? Guid.NewGuid()
};
```

**3. カスタム要求を検証します。** アクセスを許可する前に、カスタム要求に予期される値が含まれていることを確認します。

```csharp
var department = context.Principal.FindFirst("department")?.Value;
if (!IsValidDepartment(department))
{
    throw new UnauthorizedAccessException("Invalid department");
}
```

**4. カスタマイズ エラーをログに記録します。** カスタムロジックをtry-catchブロックで囲み、エラーをログに記録します。

```csharp
try
{
    // Custom logic
}
catch (Exception ex)
{
    logger.LogError(ex, "Custom authentication logic failed");
    throw;
}
```

**5. 成功パスと失敗パスの両方をテストします。** テストのすべての認証シナリオについて説明します。

```csharp
// Test with valid tokens
// Test with missing claims
// Test with expired tokens
// Test with wrong audience
```

#### してはいけないこと

**1. Microsoft.Identity.Webのイベントハンドラーをスキップしないでください:**

```csharp
//  Wrong - loses built-in security checks
options.Events.OnTokenValidated = async context => { /* your code */ };

//  Correct - preserves security
var existing = options.Events.OnTokenValidated;
options.Events.OnTokenValidated = async context =>
{
    await existing(context);
    /* your code */
};
```

**2. 運用環境で PII ログを有効にしないでください。**

```csharp
//  Wrong
options.EnablePiiLogging = true; // In production!

//  Correct
if (builder.Environment.IsDevelopment())
{
    options.EnablePiiLogging = true;
}
```

**3. トークン検証をバイパスしない:**

```csharp
//  Wrong - insecure!
options.TokenValidationParameters.ValidateLifetime = false;
options.TokenValidationParameters.ValidateAudience = false;

//  Correct - maintain security
options.TokenValidationParameters.ValidateLifetime = true;
options.TokenValidationParameters.ClockSkew = TimeSpan.FromMinutes(5);
```

**4. 機密値をハードコーディングしないでください。**

```csharp
//  Wrong
options.ClientSecret = "mysecret123";

//  Correct
options.ClientSecret = builder.Configuration["AzureAd:ClientSecret"];
```

**5. ミドルウェアの認証を変更しないでください。**

```csharp
//  Wrong - configure in Startup, not middleware
app.Use(async (context, next) =>
{
    // Modifying auth options here is too late!
});
```

### 一般的な問題のトラブルシューティング

#### カスタマイズが有効にならない問題を解決する

**実行順序を確認します。**

1. `AddMicrosoftIdentityWebApp` / `AddMicrosoftIdentityWebApi` 既定値を設定する
2. `Configure`呼び出しが実行される
3. `PostConfigure` 呼び出しの実行 (ある場合)
4. オプションが使用されます

**ソリューション：**すべての`PostConfigure`呼び出しの後に`Configure`が実行されるため、`PostConfigure`呼び出しが有効でない場合は、`Configure`を使用します。

```csharp
services.PostConfigure<OpenIdConnectOptions>(
    OpenIdConnectDefaults.AuthenticationScheme,
    options => { /* your changes */ }
);
```

#### カスタム要求が見つからない問題を修正する

カスタム要求が表示されない場合は、次のことを確認します。

1. `OnTokenValidated` ハンドラーは、既存のハンドラーと正しく連結されます。
2. コードが要求を追加する前に認証が成功します。
3. クレームが正しい `ClaimsIdentity`に追加されます。

次のコードは、デバッグ用のすべての要求をログに記録します。

```csharp
var claims = context.Principal.Claims.ToList();
logger.LogInformation($"Claims count: {claims.Count}");
foreach (var claim in claims)
{
    logger.LogInformation($"{claim.Type}: {claim.Value}");
}
```

#### 発生しないイベントを修正する

イベントが発生しない場合は、認証と承認ミドルウェアが正しい順序で登録されていることを確認します。

```csharp
app.UseAuthentication(); // Must be first
app.UseAuthorization();  // Must be second
app.MapControllers();    // Then endpoints
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/advanced/logging"} -->
## Microsoft.Identity.Web のログ記録と診断

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/advanced/logging
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoftでログ記録を構成します。Identity.Web を使用して、ASP.NET Core アプリでの認証フロー、トークン取得、ダウンストリーム API 呼び出しの問題を診断します。

Microsoft。Identity.Web は、ASP.NET Coreのログ 記録インフラストラクチャと統合されます。 これを使用して、次の問題を診断します。

- **認証フロー** - サインイン、サインアウト、トークンの検証
- **トークンの取得** - トークン キャッシュヒット/ミス、MSAL 操作
- **ダウンストリーム API 呼び出し** - HTTP 要求、API のトークン取得
- **エラー条件** - 例外、検証エラー

### ログ記録されたコンポーネントを理解する

| コンポーネント | ログ ソース | Purpose |
| --- | --- | --- |
| **Microsoft。Identity.Web** | コア認証ロジック | 構成、トークンの取得、API 呼び出し |
| **MSAL.NET** | `Microsoft.Identity.Client` | トークン キャッシュ操作、機関の検証 |
| **IdentityModel** | トークンの検証 | JWT 解析、署名の検証、要求の抽出 |
| **ASP.NET Core 認証** | `Microsoft.AspNetCore.Authentication` | クッキー操作、検証/禁止するアクション |

### ログ記録を始める

#### 最小構成

次のログ レベルのエントリを `appsettings.json` に追加して、ID ログを有効にします。

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.Identity": "Information"
    }
  }
}
```

これにより、Microsoft.Identity.Web とその依存関係 (MSAL.NET、IdentityModel) の **Information レベル** のログ記録が有効になります。

#### 開発構成

開発中に詳細な診断を行う場合:

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft": "Warning",
      "Microsoft.Identity": "Debug",
      "Microsoft.AspNetCore.Authentication": "Information"
    }
  },
  "AzureAd": {
    "EnablePiiLogging": true  // Development only!
  }
}
```

#### 運用構成

運用環境では、エラーをキャプチャしながらログ ボリュームを最小限に抑えます。

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Warning",
      "Microsoft": "Warning",
      "Microsoft.Identity": "Warning"
    }
  },
  "AzureAd": {
    "EnablePiiLogging": false  // Never true in production
  }
}
```

### ログ のフィルター処理を構成する

#### 名前空間ベースのフィルター処理

名前空間別にログの詳細度を制御します。 次の構成では、ID 関連の名前空間ごとに詳細なレベルを設定します。

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",

      // General Microsoft namespaces
      "Microsoft": "Warning",
      "Microsoft.AspNetCore": "Warning",

      // Identity-specific namespaces
      "Microsoft.Identity": "Information",
      "Microsoft.Identity.Web": "Information",
      "Microsoft.Identity.Client": "Information",

      // ASP.NET Core authentication
      "Microsoft.AspNetCore.Authentication": "Information",
      "Microsoft.AspNetCore.Authentication.JwtBearer": "Information",
      "Microsoft.AspNetCore.Authentication.OpenIdConnect": "Debug",

      // Token validation
      "Microsoft.IdentityModel": "Warning"
    }
  }
}
```

#### 特定のログ記録を無効にする

ノイズの多いコンポーネントを他のコンポーネントに影響を与えずに無音にするには、ログ レベルを `None` または `Warning` に設定します。

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.Identity.Web": "None",  // Completely disable
      "Microsoft.Identity.Client": "Warning"  // Only errors/warnings
    }
  }
}
```

#### 環境固有の構成

環境設定ごとに `appsettings.{Environment}.json` を使用します。

**appsettings.Development.json:**

```json
{
  "Logging": {
    "LogLevel": {
      "Microsoft.Identity": "Debug"
    }
  },
  "AzureAd": {
    "EnablePiiLogging": true
  }
}
```

**appsettings.Production.json:**

```json
{
  "Logging": {
    "LogLevel": {
      "Microsoft.Identity": "Warning"
    }
  },
  "AzureAd": {
    "EnablePiiLogging": false
  }
}
```

### ログ レベルを理解する

ASP.NET Coreでは、次のログ レベルを定義します。 環境のログ ボリュームに対して診断の詳細のバランスを取るレベルを選択します。

#### ASP.NET Core のログレベル

| レベル | 使用方法 | ボリューム | 生産ですか？ |
| --- | --- | --- | --- |
| **トレース** | 最も詳細な、すべての操作 | 非常に高 | いいえ |
| **デバッグ** | 詳細なフロー。開発に役立ちます | 高 | いいえ |
| **情報** | 一般的なフロー、キー イベント | 適度 | 選択的 |
| **警告** | 予期しないが処理された条件 | 低 | はい |
| **エラー** | エラーと例外 | 非常に低い | はい |
| **重大** | 回復不可能なエラー | 非常に低い | はい |
| **なし** | ログ記録を無効にする | なし | 選択的 |

#### MSAL.NET を ASP.NET Core レベルにマップする

| MSAL.NET レベル | ASP.NET Coreに相当する | 説明 |
| --- | --- | --- |
| `Verbose` | `Debug` または `Trace` | 最も詳細なメッセージ |
| `Info` | `Information` | キー認証イベント |
| `Warning` | `Warning` | 異常だが正常に処理された状態 |
| `Error` | `Error` または `Critical` | エラーと例外 |

#### 環境別に推奨設定を適用する

環境ごとに次の構成を使用します。

**開発：**

```json
{
  "Logging": {
    "LogLevel": {
      "Microsoft.Identity": "Debug",
      "Microsoft.Identity.Client": "Information"
    }
  }
}
```

**ステージング：**

```json
{
  "Logging": {
    "LogLevel": {
      "Microsoft.Identity": "Information",
      "Microsoft.Identity.Client": "Warning"
    }
  }
}
```

**生産：**

```json
{
  "Logging": {
    "LogLevel": {
      "Microsoft.Identity": "Warning",
      "Microsoft.Identity.Client": "Error"
    }
  }
}
```

### PII ログの設定

既定では、Microsoft。Identity.Web は、個人を特定できる情報 (PII) をログから編集します。 開発環境でのみ PII ログを有効にして、完全なユーザーの詳細を表示します。

#### PII とは

**個人を特定できる情報 (PII)** には、次のものが含まれます。

- ユーザー名、メール アドレス
- 表示名
- オブジェクト ID、テナント ID
- IP アドレス
- トークン値、要求

#### セキュリティの警告

>
> **警告**: お客様とアプリケーションは、 [GDPR](https://www.microsoft.com/trust-center/privacy/gdpr-overview) で規定されているものを含め、適用されるすべての規制要件に準拠する責任を負います。 PII ログを有効にする前に、この機密性の高いデータを安全に処理できることを確認してください。

#### PII ログを有効にする (開発のみ)

`EnablePiiLogging`を開発構成ファイルの`true`に設定します。

**appsettings.Development.json:**

```json
{
  "AzureAd": {
    "EnablePiiLogging": true  //  Development/Testing ONLY
  },
  "Logging": {
    "LogLevel": {
      "Microsoft.Identity": "Debug"
    }
  }
}
```

#### プログラムによる PII ログ記録の制御

ホスティング環境に基づいて PII ログを切り替えます。

```csharp
var builder = WebApplication.CreateBuilder(args);

builder.Services.Configure<MicrosoftIdentityOptions>(options =>
{
    // Only enable PII in Development
    options.EnablePiiLogging = builder.Environment.IsDevelopment();
});
```

#### PII を有効にした場合の変更点

**PII ログなし:**

```
[Information] Token validation succeeded for user '{hidden}'
[Information] Acquired token from cache for scopes '{hidden}'
```

**PII が有効になっている場合:**

```
[Information] Token validation succeeded for user 'john.doe@contoso.com'
[Information] Acquired token from cache for scopes 'user.read api://my-api/.default'
```

#### ログ内のPIIの抹消

PII ログが無効になっている場合、機密データは次のように置き換えられます。

- `{hidden}` - ユーザー識別子を非表示にします
- `{hash:XXXX}` - 実際の値の代わりにハッシュを表示します
- `***` - トークンを隠す

### 関連付け ID を使用する

関連付け ID は、サービス間で認証要求をトレースします。 問題の解決を高速化するために、ログやサポートチケットにそれらを含めてください。

#### 関連付け ID とは

関連付け ID は、次の間で認証またはトークン取得要求を一意に識別する **GUID** です。

- ご利用のアプリケーション
- Microsoft ID プラットフォーム
- MSAL.NET ライブラリ
- バックエンド サービスのMicrosoft

#### 関連付け ID を取得する

**方法 1: AuthenticationResult から取得**

トークンの取得が成功した後、 `AuthenticationResult` から関連付け ID を抽出します。

```csharp
using Microsoft.Identity.Web;

public class TodoController : ControllerBase
{
    private readonly ITokenAcquisition _tokenAcquisition;
    private readonly ILogger<TodoController> _logger;

    public TodoController(
        ITokenAcquisition tokenAcquisition,
        ILogger<TodoController> logger)
    {
        _tokenAcquisition = tokenAcquisition;
        _logger = logger;
    }

    [HttpGet]
    public async Task<IActionResult> GetTodos()
    {
        var result = await _tokenAcquisition.GetAuthenticationResultForUserAsync(
            new[] { "user.read" });

        _logger.LogInformation(
            "Token acquired. CorrelationId: {CorrelationId}, Source: {TokenSource}",
            result.CorrelationId,
            result.AuthenticationResultMetadata.TokenSource);

        return Ok(result.CorrelationId);
    }
}
```

**方法 2: MsalServiceException を使用して**

トークンの取得が失敗したときに、 `MsalServiceException` から関連付け ID をキャプチャします。

```csharp
using Microsoft.Identity.Client;

try
{
    var token = await _tokenAcquisition.GetAccessTokenForUserAsync(
        new[] { "user.read" });
}
catch (MsalServiceException ex)
{
    _logger.LogError(ex,
        "Token acquisition failed. CorrelationId: {CorrelationId}, ErrorCode: {ErrorCode}",
        ex.CorrelationId,
        ex.ErrorCode);

    // Return correlation ID to user for support
    return StatusCode(500, new {
        error = "authentication_failed",
        correlationId = ex.CorrelationId
    });
}
```

**方法 3: カスタム関連付け ID を設定する**

カスタム関連付け ID を割り当てて、アプリケーション トレースとMicrosoft Entra ID要求をリンクします。

```csharp
[HttpGet("{id}")]
public async Task<IActionResult> GetTodo(int id)
{
    // Use request trace ID as correlation ID
    var correlationId = Activity.Current?.Id ?? HttpContext.TraceIdentifier;

    var todo = await _downstreamApi.GetForUserAsync<Todo>(
        "TodoListService",
        options =>
        {
            options.RelativePath = $"api/todolist/{id}";
            options.TokenAcquisitionOptions = new TokenAcquisitionOptions
            {
                CorrelationId = Guid.Parse(correlationId)
            };
        });

    _logger.LogInformation(
        "Called downstream API. TraceId: {TraceId}, CorrelationId: {CorrelationId}",
        HttpContext.TraceIdentifier,
        correlationId);

    return Ok(todo);
}
```

#### サポート用の関連付け ID を提供する

Microsoftサポートに問い合わせる場合は、次の詳細を入力します。

1. **関連付け ID** - ログまたは例外から
2. **タイムスタンプ** - エラーが発生したとき (UTC)
3. **テナント ID** - あなたの Microsoft Entra ID テナント
4. **エラー コード** - 該当する場合 (例: `AADSTS50058`)

**サポート要求の例:**

```
Subject: Token acquisition failing for user.read scope

Correlation ID: 12345678-1234-1234-1234-123456789012
Timestamp: 2025-01-15 14:32:45 UTC
Tenant ID: contoso.onmicrosoft.com
Error Code: AADSTS50058
```

### トークン キャッシュのログ記録を有効にする

トークン キャッシュ のログ記録は、キャッシュのヒット/ミスの動作を理解し、分散キャッシュのパフォーマンスの問題を診断するのに役立ちます。

#### トークン キャッシュ診断を有効にする

分散トークン キャッシュを使用する .NET Framework または .NET Core アプリの場合は、詳細なログ記録を構成します。

```csharp
using Microsoft.Extensions.Logging;
using Microsoft.Identity.Web.TokenCacheProviders;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddDistributedTokenCaches();

// Enable detailed token cache logging
builder.Services.AddLogging(configure =>
{
    configure.AddConsole();
    configure.AddDebug();
})
.Configure<LoggerFilterOptions>(options =>
{
    options.MinLevel = LogLevel.Debug;  // Detailed cache operations
});
```

#### トークン キャッシュ ログの例

**キャッシュ ヒット:**

```
[Debug] Token cache: Token found in cache for scopes 'user.read'
[Information] Token source: Cache
```

**キャッシュ ミス:**

```
[Debug] Token cache: No token found in cache for scopes 'user.read'
[Information] Token source: IdentityProvider
[Debug] Token cache: Token stored in cache
```

#### 分散キャッシュのトラブルシューティング

プロバイダー固有のログ記録を有効にして、キャッシュの接続とパフォーマンスの問題を診断します。

**Redis Cache:**

```csharp
builder.Services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = builder.Configuration["Redis:ConnectionString"];
});

// Enable Redis logging
builder.Services.AddLogging(configure =>
{
    configure.AddFilter("Microsoft.Extensions.Caching", LogLevel.Debug);
});
```

**SQL Server cache:**

ログを使用して分散キャッシュSQL Server構成します。

```csharp
builder.Services.AddDistributedSqlServerCache(options =>
{
    options.ConnectionString = builder.Configuration["SqlCache:ConnectionString"];
    options.SchemaName = "dbo";
    options.TableName = "TokenCache";
});

// Enable SQL cache logging
builder.Services.AddLogging(configure =>
{
    configure.AddFilter("Microsoft.Extensions.Caching.SqlServer", LogLevel.Information);
});
```

### 一般的な問題のトラブルシューティング

次のシナリオを使用して、頻繁に発生する認証と承認の問題を診断します。

#### 一般的なログ記録シナリオ

##### シナリオ 1: トークン検証エラー

**現象:** 401 未承認の応答

**詳細なログを有効にします。**

```json
{
  "Logging": {
    "LogLevel": {
      "Microsoft.AspNetCore.Authentication.JwtBearer": "Debug",
      "Microsoft.IdentityModel": "Information"
    }
  }
}
```

**以下のものを探します。**

```
[Information] Microsoft.AspNetCore.Authentication.JwtBearer.JwtBearerHandler:
  Failed to validate the token.
[Debug] Microsoft.IdentityModel.Tokens: IDX10230: Lifetime validation failed.
  The token is expired.
```

##### シナリオ 2: トークン取得エラー

**現象:**`MsalServiceException` または `MsalUiRequiredException`

**詳細なログを有効にします。**

```json
{
  "Logging": {
    "LogLevel": {
      "Microsoft.Identity.Web": "Debug",
      "Microsoft.Identity.Client": "Information"
    }
  }
}
```

**以下のものを探します。**

```
[Error] Microsoft.Identity.Web: Token acquisition failed.
  ErrorCode: invalid_grant, CorrelationId: {guid}
[Information] Microsoft.Identity.Client: MSAL returned exception:
  AADSTS50058: Silent sign-in failed.
```

##### シナリオ 3: ダウンストリーム API 呼び出しエラー

**症状：** ダウンストリーム API を呼び出す HTTP 502 またはタイムアウト エラー

**詳細なログを有効にします。**

```json
{
  "Logging": {
    "LogLevel": {
      "Microsoft.Identity.Abstractions": "Debug",
      "System.Net.Http": "Information"
    }
  }
}
```

コントローラーにカスタム ログを追加して、ダウンストリーム API エラーをキャプチャします。

```csharp
[HttpGet]
public async Task<IActionResult> GetUserProfile()
{
    try
    {
        _logger.LogInformation("Acquiring token for Microsoft Graph");

        var user = await _downstreamApi.GetForUserAsync<User>(
            "MicrosoftGraph",
            options => options.RelativePath = "me");

        _logger.LogInformation(
            "Successfully retrieved user profile for {UserPrincipalName}",
            user.UserPrincipalName);

        return Ok(user);
    }
    catch (MsalUiRequiredException ex)
    {
        _logger.LogWarning(ex,
            "User interaction required. CorrelationId: {CorrelationId}",
            ex.CorrelationId);
        return Challenge();
    }
    catch (HttpRequestException ex)
    {
        _logger.LogError(ex, "Failed to call Microsoft Graph API");
        return StatusCode(502, "Downstream API error");
    }
}
```

#### ログ パターンを解釈する

次の例は、一般的な認証イベントの一般的なログ出力を示しています。

**成功した認証フロー:**

```
[Info] Authentication scheme OpenIdConnect: Authorization response received
[Debug] Correlation id: {guid}
[Info] Authorization code received
[Info] Token validated successfully
[Info] Authentication succeeded for user: {user}
```

**同意が必要:**

```
[Warning] Microsoft.Identity.Web: Incremental consent required
[Info] AADSTS65001: User consent is required for scopes: {scopes}
[Info] Redirecting to consent page
```

**トークンの更新:**

```
[Debug] Token expired, attempting silent token refresh
[Info] Token source: IdentityProvider
[Info] Token refreshed successfully
```

#### 外部プロバイダーを使用してログを集計する

監視とアラートのために、一元化されたログ プラットフォームに ID ログを転送します。

**Application Insights の統合:**

関連付け ID エンリッチメントを使用して Application Insights に ID テレメトリを送信します。

```csharp
using Microsoft.ApplicationInsights.Extensibility;

builder.Services.AddApplicationInsightsTelemetry();

// Enrich telemetry with correlation IDs
builder.Services.AddSingleton<ITelemetryInitializer, CorrelationIdTelemetryInitializer>();
```

**Serilog の統合:**

コンソールとローリング ファイルの出力に ID ログをキャプチャするように Serilog を構成します。

```csharp
using Serilog;

Log.Logger = new LoggerConfiguration()
    .MinimumLevel.Information()
    .MinimumLevel.Override("Microsoft.Identity", Serilog.Events.LogEventLevel.Debug)
    .Enrich.FromLogContext()
    .WriteTo.Console()
    .WriteTo.File("logs/identity-.txt", rollingInterval: RollingInterval.Day)
    .CreateLogger();

builder.Host.UseSerilog();
```

### ログのベスト プラクティスに従う

これらのプラクティスを適用して、ID ログをセキュリティで保護し、役立ち、パフォーマンスを維持します。

#### やるべきこと

**1. 構造化ログを使用する:**

ログ アグリゲーターがインデックスを作成してクエリできるように、値を名前付きパラメーターとして渡します。

```csharp
_logger.LogInformation(
    "Token acquired for user {UserId} with scopes {Scopes}",
    userId, string.Join(" ", scopes));
```

**2. ログ相関 ID:**

サポートの調査を簡略化するために、常にエラー ログに関連付け ID を含めます。

```csharp
_logger.LogError(ex,
    "Operation failed. CorrelationId: {CorrelationId}",
    ex.CorrelationId);
```

**3. 適切なログ レベルを使用します。**

ログ レベルを重大度と対象ユーザーと一致させます。

```csharp
_logger.LogDebug("Detailed diagnostic info");      // Development
_logger.LogInformation("Key application events");  // Selective production
_logger.LogWarning("Unexpected but handled");      // Production
_logger.LogError(ex, "Operation failed");          // Production
```

**4. 運用環境でログをサニタイズする:**

機密性の高い値を運用ログに書き込む前にマスクします。

```csharp
var sanitizedEmail = environment.IsProduction()
    ? MaskEmail(email)
    : email;
_logger.LogInformation("Processing request for {Email}", sanitizedEmail);
```

#### してはいけないこと

**1. 運用環境で PII を有効にしないでください。**

```csharp
//  Wrong
"EnablePiiLogging": true  // In production config!

//  Correct
"EnablePiiLogging": false
```

**2. シークレットをログに記録しない:**

```csharp
//  Wrong
_logger.LogInformation("Token: {Token}", accessToken);

//  Correct
_logger.LogInformation("Token acquired, expires: {ExpiresOn}", expiresOn);
```

**3. 運用環境では詳細ログを使用しないでください。**

```csharp
//  Wrong - production appsettings.json
"Microsoft.Identity": "Debug"

//  Correct
"Microsoft.Identity": "Warning"
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/advanced/multiple-auth-schemes"} -->
## Microsoftの複数の認証スキーム。Identity.Web

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/advanced/multiple-auth-schemes
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Web を使用して、ASP.NET Core で複数の認証スキームを構成し、多数の ID プロバイダーを利用するシナリオに対応します。

Microsoft。Identity.Web では、1 つの ASP.NET Core アプリケーションで複数の認証スキームがサポートされています。 この方法は、アプリケーションがさまざまな種類の認証を同時に処理する場合に使用します。

既定では、ASP.NET Coreは 1 つの既定の認証スキームを使用します。 ただし、多くの実際のアプリケーションには複数のスキームが必要です。

| シナリオ | 関連するスキーム |
| --- | --- |
| API も公開する Web アプリ | OpenID Connect + JWT Bearer |
| 複数の ID プロバイダーからのトークンを受け入れる API | 複数の JWT ベアラー スキーム |
| ユーザー認証とサービス間認証の両方を使用する API | JWT ベアラー + API キー/証明書 |
| 移行のためのハイブリッド認証 | レガシ スキーム + 最新の OAuth |

### 認証スキームのフローについて

次の図は、ASP.NET Coreが要求を処理するときに認証スキームを解決する方法を示しています。

```mermaid
flowchart LR
    Request[Incoming Request] --> Middleware[Authentication Middleware]
    Middleware --> Default{Default Scheme?}
    Default -->|Yes| DefaultHandler[Default Handler]
    Default -->|No| Explicit{Explicit Scheme<br/>Specified?}
    Explicit -->|Yes| SpecificHandler[Specific Handler]
    Explicit -->|No| Error[401 Unauthorized]
```

### 一般的なシナリオを調べる

次のシナリオは、一般的なマルチスキーム構成を示しています。

#### シナリオ 1: 同じプロジェクト内の Web アプリと Web API

アプリケーションは、(Cookie/OpenID Connect を使用して) Web ページと API エンドポイント (JWT ベアラー トークンを使用) の両方を提供します。 次のコードは、両方のスキームを登録します。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.AspNetCore.Authentication.OpenIdConnect;
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// Add OpenID Connect for web app (browser sign-in)
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

// Add JWT Bearer for API endpoints
builder.Services.AddAuthentication()
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"), 
        JwtBearerDefaults.AuthenticationScheme);

builder.Services.AddControllersWithViews();

var app = builder.Build();

app.UseAuthentication();
app.UseAuthorization();

app.MapControllers();
app.Run();
```

#### シナリオ 2: 複数の ID プロバイダー

Microsoft Entra IDと Azure AD B2C の両方からトークンを受け入れます。 次のコードは、プライマリスキームとセカンダリスキームを登録します。

```csharp
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    // Primary scheme: Microsoft Entra ID
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"), 
        JwtBearerDefaults.AuthenticationScheme)
    // Secondary scheme: Azure AD B2C
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAdB2C"), 
        "AzureAdB2C");
```

**appsettings.json:**

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-api-client-id"
  },
  "AzureAdB2C": {
    "Instance": "https://your-tenant.b2clogin.com/",
    "Domain": "your-tenant.onmicrosoft.com",
    "TenantId": "your-b2c-tenant-id",
    "ClientId": "your-b2c-api-client-id",
    "SignUpSignInPolicyId": "B2C_1_SignUpSignIn"
  }
}
```

### 認証スキームを構成する

アプリケーションの起動時に認証スキームを登録して構成します。

#### 複数のスキームを登録する

次のコードは、既定のスキームを設定し、JWT Bearer と OpenID Connect の両方を登録します。

```csharp
using Microsoft.AspNetCore.Authentication;
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.AspNetCore.Authentication.OpenIdConnect;
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// Set the default authentication scheme (can also do with AddAuthentication(scheme))
builder.Services.AddAuthentication(options =>
{
    options.DefaultScheme = JwtBearerDefaults.AuthenticationScheme;
    options.DefaultChallengeScheme = JwtBearerDefaults.AuthenticationScheme;
})
// Add JWT Bearer (primary)
.AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"), 
    JwtBearerDefaults.AuthenticationScheme)
// Add OpenID Connect (secondary)
.AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"), 
    OpenIdConnectDefaults.AuthenticationScheme);
```

#### 名前付きスキームを定義する

スキームの名前付き定数を定義して、読みやすさを向上させ、入力ミスを防ぎます。

```csharp
public static class AuthSchemes
{
    public const string AzureAd = "AzureAd";
    public const string AzureAdB2C = "AzureAdB2C";
}

builder.Services.AddAuthentication(AuthSchemes.AzureAd)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"), AuthSchemes.AzureAd)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAdB2C"), AuthSchemes.AzureAdB2C);
```

### コントローラーでスキームを指定する

`[Authorize]`属性をコントローラーとアクションに適用して、各要求を処理する認証スキームを制御します。

#### [Authorize] 属性を使用する

コントローラーまたはアクションに使用する認証スキームを指定します。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

// Use default scheme
[Authorize]
[ApiController]
[Route("api/[controller]")]
public class DefaultController : ControllerBase
{
    [HttpGet]
    public IActionResult Get() => Ok("Using default scheme");
}

// Use specific scheme
[Authorize(AuthenticationSchemes = JwtBearerDefaults.AuthenticationScheme)]
[ApiController]
[Route("api/[controller]")]
public class ApiController : ControllerBase
{
    [HttpGet]
    public IActionResult Get() => Ok("Using JWT Bearer scheme");
}

// Accept multiple schemes (any one succeeds)
[Authorize(AuthenticationSchemes = "AzureAd,AzureAdB2C")]
[ApiController]
[Route("api/[controller]")]
public class MultiSchemeController : ControllerBase
{
    [HttpGet]
    public IActionResult Get() => Ok($"Authenticated via: {User.Identity?.AuthenticationType}");
}
```

#### アクションごとのスキームの選択

同じコントローラー内の個々のアクションに異なるスキームを適用します。

```csharp
[ApiController]
[Route("api/[controller]")]
public class MixedController : ControllerBase
{
    // This action uses JWT Bearer
    [Authorize(AuthenticationSchemes = JwtBearerDefaults.AuthenticationScheme)]
    [HttpGet("api-data")]
    public IActionResult GetApiData() => Ok("API data");

    // This action uses OpenID Connect (for browser-based calls)
    [Authorize(AuthenticationSchemes = OpenIdConnectDefaults.AuthenticationScheme)]
    [HttpGet("web-data")]
    public IActionResult GetWebData() => Ok("Web data");

    // This action accepts either scheme
    [Authorize(AuthenticationSchemes = $"{JwtBearerDefaults.AuthenticationScheme},{OpenIdConnectDefaults.AuthenticationScheme}")]
    [HttpGet("any-data")]
    public IActionResult GetAnyData() => Ok("Data for any authenticated user");
}
```

### API を呼び出すときにスキームを指定する

アプリケーションで複数の認証スキームを使用し、ダウンストリーム API を呼び出す場合は、トークンの取得に使用するスキームを指定します。

#### Microsoft Graph を呼び出す

次のコードは、Microsoft Graphを呼び出すときの認証スキームを指定します。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.Graph;

[Authorize]
public class GraphController : ControllerBase
{
    private readonly GraphServiceClient _graphClient;

    public GraphController(GraphServiceClient graphClient)
    {
        _graphClient = graphClient;
    }

    [HttpGet("profile")]
    public async Task<ActionResult> GetProfile()
    {
        // Specify which authentication scheme to use for token acquisition
        var user = await _graphClient.Me
            .GetAsync(r => r.Options
                .WithAuthenticationScheme(JwtBearerDefaults.AuthenticationScheme));

        return Ok(user);
    }

    [HttpGet("mail")]
    public async Task<ActionResult> GetMail()
    {
        // More detailed options including scopes and scheme
        var messages = await _graphClient.Me.Messages
            .GetAsync(r =>
            {
                r.Options.WithAuthenticationOptions(options =>
                {
                    // Specify authentication scheme
                    options.AcquireTokenOptions.AuthenticationOptionsName = 
                        JwtBearerDefaults.AuthenticationScheme;
                    
                    // Specify additional scopes if needed
                    options.Scopes = new[] { "Mail.Read" };
                });
            });

        return Ok(messages);
    }
}
```

#### IDownstreamApi を使用してダウンストリーム API を呼び出す

次のコードは、ダウンストリーム API を呼び出すときの認証スキームを指定します。

```csharp
using Microsoft.Identity.Abstractions;

[Authorize]
public class DownstreamController : ControllerBase
{
    private readonly IDownstreamApi _downstreamApi;

    public DownstreamController(IDownstreamApi downstreamApi)
    {
        _downstreamApi = downstreamApi;
    }

    [HttpGet("data")]
    public async Task<ActionResult> GetData()
    {
        var result = await _downstreamApi.CallApiForUserAsync<MyData>(
            "MyApi",
            options =>
            {
                options.AcquireTokenOptions.AuthenticationOptionsName = 
                    JwtBearerDefaults.AuthenticationScheme;
            });

        return Ok(result);
    }
}
```

### 一般的な問題のトラブルシューティング

#### 問題: 選択されているスキームが正しくありません

**症状：**

- 401 未承認のエラー
- 間違ったアクセス許可で取得されたトークン
- ユーザーの主張が見当たらないか、間違っている

**ソリューション：** コントローラー属性とトークン取得呼び出しの両方で認証スキームを明示的に指定します。

```csharp
// In controller
[Authorize(AuthenticationSchemes = JwtBearerDefaults.AuthenticationScheme)]
public class MyApiController : ControllerBase { }

// When calling APIs
var user = await _graphClient.Me
    .GetAsync(r => r.Options.WithAuthenticationScheme(JwtBearerDefaults.AuthenticationScheme));
```

#### 問題: 複数のスキームが競合する

**症状：**

- 認証は 1 つのスキームに対して機能しますが、別のスキームでは機能しません
- 予期しないリダイレクトまたはチャレンジ

**ソリューション：** 認証構成で既定のスキームを明示的に設定します。

```csharp
builder.Services.AddAuthentication(options =>
{
    // Default for API calls
    options.DefaultScheme = JwtBearerDefaults.AuthenticationScheme;
    options.DefaultAuthenticateScheme = JwtBearerDefaults.AuthenticationScheme;
    
    // Default for unauthenticated challenges (redirects)
    options.DefaultChallengeScheme = JwtBearerDefaults.AuthenticationScheme;
});
```

#### 問題: トークン キャッシュの競合

**症状：**

- 間違ったスキームのためにキャッシュされたトークン
- ユーザー コンテキストが正しくありません

**ソリューション：** スキーム対応のトークン取得を使用して、正しいキャッシュが使用されていることを確認します。

```csharp
// Specify the authentication scheme when acquiring tokens
var accessToken = await _tokenAcquisition.GetAccessTokenForUserAsync(
    scopes,
    authenticationScheme: "AzureAdB2C");
```

#### 問題: 承認ポリシーが機能しない

**症状：**

- ポリシー要件が適用されない
- クレームが見つかりません

**ソリューション：** ポリシーが正しいスキームを参照していることを確認します。

```csharp
builder.Services.AddAuthorization(options =>
{
    options.AddPolicy("ApiPolicy", policy =>
    {
        policy.AuthenticationSchemes.Add(JwtBearerDefaults.AuthenticationScheme);
        policy.RequireAuthenticatedUser();
        policy.RequireClaim("scope", "access_as_user");
    });
});
```

### ベスト プラクティスに従う

これらのプラクティスを適用して、マルチスキーム構成を保守可能な状態に保ちます。

#### 1. スキーム名に定数を使用する

スキーマ名を定数として定義して、入力ミスを回避し、リファクタリングを改善します。 使用可能な場合 `SchemeDefaults.AuthenticationScheme` 使用するか、静的クラスを定義します。

```csharp
public static class AuthSchemes
{
    public const string Primary = JwtBearerDefaults.AuthenticationScheme;
    public const string B2C = "AzureAdB2C";
    public const string Internal = "InternalApi";
}

// Usage
[Authorize(AuthenticationSchemes = AuthSchemes.Primary)]
public class MyController : ControllerBase { }
```

#### 2. スキーム構成を文書化する

他の開発者が構成されているスキームとその目的を理解できるように、認証セットアップに XML ドキュメントを追加します。

```csharp
/// <summary>
/// Configures authentication for the application.
/// 
/// Schemes configured:
/// - JwtBearer (default): For API clients using Microsoft Entra tokens
/// - AzureAdB2C: For consumer-facing API clients using B2C tokens
/// - OpenIdConnect: For browser-based authentication (web app)
/// </summary>
public static IServiceCollection AddApplicationAuthentication(
    this IServiceCollection services, 
    IConfiguration configuration)
{
    // Implementation...
}
```

#### 3. 各スキームを個別にテストする

各スキームが正しく動作することを確認する統合テストを作成します。 次のテストでは、JWT ベアラーと B2C トークン認証を個別に検証します。

```csharp
[Fact]
public async Task Api_WithJwtBearerToken_ReturnsSuccess()
{
    var token = await GetJwtBearerTokenAsync();
    _client.DefaultRequestHeaders.Authorization = 
        new AuthenticationHeaderValue("Bearer", token);
    
    var response = await _client.GetAsync("/api/data");
    
    Assert.Equal(HttpStatusCode.OK, response.StatusCode);
}

[Fact]
public async Task Api_WithB2CToken_ReturnsSuccess()
{
    var token = await GetB2CTokenAsync();
    _client.DefaultRequestHeaders.Authorization = 
        new AuthenticationHeaderValue("Bearer", token);
    
    var response = await _client.GetAsync("/api/data");
    
    Assert.Equal(HttpStatusCode.OK, response.StatusCode);
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/advanced/web-apps-behind-proxies"} -->
## プロキシとゲートウェイの背後に Web アプリをデプロイする

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/advanced/web-apps-behind-proxies
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Web を使用して、ASP.NET Core Web アプリをリバース プロキシ、ロード バランサー、Azure ゲートウェイの背後にデプロイし、正しいリダイレクト URI 処理を行います。

ASP.NET Core WebアプリをMicrosoft.Identity.Webを使用してリバースプロキシ、ロードバランサー、またはAzureゲートウェイの背後にデプロイするとき、認証コールバックを成功させるには、**redirect URI**を適切に処理する必要があります。

リダイレクト URI は、次の理由でプロキシ シナリオで複雑になります。

- **Microsoft Entra IDは、サインイン後にユーザー**を構成済みのリダイレクト URI にリダイレクトします
- **プロキシは要求コンテキストを変更します** -スキーム (HTTP/HTTPS)、ホスト、ポート、パス
- **Redirect URI は、Microsoft Entra IDに登録されているもの**正確に一致する必要があります
- **CallbackPath** はプロキシ経由で動作する必要があります

### 一般的なプロキシ シナリオを特定する

次のシナリオは、さまざまなプロキシ アーキテクチャがリダイレクト URI の構築にどのように影響するかを示しています。

#### Azure Application Gateway

**ユース ケース:** リージョン負荷分散、WAF、SSL 終了

**リダイレクト URI への影響:**

- ゲートウェイ URL: `https://gateway.contoso.com/myapp`
- バックエンド URL: `http://backend.internal/`
- Microsoft Entra ID リダイレクト: `https://gateway.contoso.com/myapp/signin-oidc`

#### Azure Front Door

**ユース ケース:** グローバル分散、CDN、複数のリージョン

**リダイレクト URI への影響:**

- フロントドア URL: `https://myapp.azurefd.net`
- バックエンド URL: `https://app-eastus.azurewebsites.net`、 `https://app-westus.azurewebsites.net`
- Microsoft Entra ID リダイレクト: `https://myapp.azurefd.net/signin-oidc`

#### オンプレミスのリバース プロキシ

**ユース ケース:** 企業ネットワーク、既存のインフラストラクチャ

**リダイレクト URI への影響:**

- プロキシ URL: `https://apps.corp.com/myapp`
- バックエンド URL: `http://appserver:5000/`
- Microsoft Entra ID リダイレクト: `https://apps.corp.com/myapp/signin-oidc`

#### Kubernetes イングレス

**ユース ケース:** コンテナー オーケストレーション、マイクロサービス

**リダイレクト URI への影響:**

- イングレス URL: `https://apps.k8s.com/webapp`
- サービス URL: `http://webapp-service.default.svc.cluster.local`
- Microsoft Entra ID リダイレクト: `https://apps.k8s.com/webapp/signin-oidc`

### 転送されたヘッダーを構成する

転送されたヘッダーは、プロキシのデプロイに不可欠です。 これを使用しないと、バックエンド アプリによって正しくないリダイレクト URI が作成されます。

#### 転送されたヘッダーが重要な理由

Web アプリ **には、次の適切な要求コンテキストが必要** です。

1. Microsoft Entra IDの絶対リダイレクト URI を構築する
2. 受信認証応答を検証する
3. 正しいサインアウト URI を生成する
4. HTTPS 要件の適用を処理する

**転送ヘッダー用のミドルウェアが使用されていない場合:**

```
User visits: https://gateway.contoso.com/myapp
Backend sees: http://localhost:5000/
Redirect URI built: http://localhost:5000/signin-oidc  Wrong!
Microsoft Entra ID redirects to: https://gateway.contoso.com/myapp/signin-oidc
Backend doesn't recognize it: Error!
```

**転送されたヘッダー ミドルウェアの場合:**

```
User visits: https://gateway.contoso.com/myapp
Backend sees forwarded headers: X-Forwarded-Proto: https, X-Forwarded-Host: gateway.contoso.com
Redirect URI built: https://gateway.contoso.com/myapp/signin-oidc  Correct!
Microsoft Entra ID redirects to: https://gateway.contoso.com/myapp/signin-oidc
Backend recognizes it: Success!
```

#### 基本的な転送ヘッダーを設定する

認証の前に、 `Program.cs` で転送されたヘッダー ミドルウェアを構成します。

```csharp
using Microsoft.AspNetCore.Authentication.OpenIdConnect;
using Microsoft.AspNetCore.HttpOverrides;
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// CRITICAL: Configure forwarded headers BEFORE authentication
builder.Services.Configure<ForwardedHeadersOptions>(options =>
{
    options.ForwardedHeaders = ForwardedHeaders.XForwardedFor |
                                ForwardedHeaders.XForwardedProto |
                                ForwardedHeaders.XForwardedHost;

    // Accept headers from any source (proxy/gateway)
    options.KnownNetworks.Clear();
    options.KnownProxies.Clear();

    // Standard header names
    options.ForwardedForHeaderName = "X-Forwarded-For";
    options.ForwardedProtoHeaderName = "X-Forwarded-Proto";
    options.ForwardedHostHeaderName = "X-Forwarded-Host";
});

// Authentication
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"));

builder.Services.AddRazorPages();

var app = builder.Build();

// CRITICAL: Use forwarded headers BEFORE authentication
app.UseForwardedHeaders();

// Only enforce HTTPS if you're sure the proxy forwards the scheme correctly
if (!app.Environment.IsDevelopment())
{
    app.UseHttpsRedirection();
}

app.UseStaticFiles();
app.UseRouting();
app.UseAuthentication();
app.UseAuthorization();
app.MapRazorPages();

app.Run();
```

`appsettings.json`に認証設定を追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "ClientSecret": "your-client-secret",
    "CallbackPath": "/signin-oidc"
  }
}
```

Microsoft Entra アプリの登録で、ゲートウェイ URL をリダイレクト URI として登録します。

```
https://gateway.contoso.com/myapp/signin-oidc
```

### パスベースのルーティングを処理する

プロキシが要求にパス プレフィックスを追加する場合は、パスベースのルーティングを使用します。

#### 問題: プロキシがパス プレフィックスを追加する

**シナリオ:**

- プロキシ URL: `https://apps.contoso.com/webapp1`
- バックエンド URL: `http://backend:5000/`
- バックエンドは `/` についてのみ認識しており、`/webapp1` については認識していません。

#### 解決策 1: PathBase を使用する (推奨)

`UsePathBase`を設定して、そのパス プレフィックスについてアプリに通知します。

```csharp
var app = builder.Build();

// Tell the app it's hosted at a path prefix
app.UsePathBase("/webapp1");

app.UseForwardedHeaders();
app.UseStaticFiles();
app.UseRouting();
app.UseAuthentication();
app.UseAuthorization();
app.MapRazorPages();

app.Run();
```

**しくみ**:

- `HttpContext.Request.Path` は、ルーティングの `/webapp1` プレフィックスを削除します
- `HttpContext.Request.PathBase` は`/webapp1`を含む
- リンクの生成にパス ベースが自動的に含まれる
- リダイレクト URI にパス ベースが自動的に含まれる

Microsoft Entra アプリ登録時に完全なパスを登録します。

```
https://apps.contoso.com/webapp1/signin-oidc
```

#### 解決策 2: プロキシがパスを書き換える

一部のプロキシでは、転送前にパス プレフィックスが削除されます。 パスを書き換えて元のヘッダーを転送するようにプロキシを構成します。

**NGINX の構成:**

```nginx
location /webapp1/ {
    proxy_pass http://backend:5000/;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header X-Forwarded-Host $host;
    proxy_set_header X-Original-URL $request_uri;
}
```

プロキシがプレフィックスを削除する場合、アプリケーションで `PathBase` は必要ありません。

```csharp
// No PathBase needed if proxy strips the prefix
app.UseForwardedHeaders();
```

Microsoft Entra アプリの登録にプロキシに接続する URL を登録します。

```
https://apps.contoso.com/webapp1/signin-oidc
```

#### ソリューション 3: 動的 PathBase のカスタム ミドルウェア

パス ベースが環境によって異なる場合は、構成から読み取るか、要求ヘッダーから検出します。

```csharp
// Read path base from configuration or headers
var pathBase = builder.Configuration["PathBase"];
if (!string.IsNullOrEmpty(pathBase))
{
    app.UsePathBase(pathBase);
}

// Or detect from X-Forwarded-Prefix header
app.Use((context, next) =>
{
    var forwardedPrefix = context.Request.Headers["X-Forwarded-Prefix"].ToString();
    if (!string.IsNullOrEmpty(forwardedPrefix))
    {
        context.Request.PathBase = forwardedPrefix;
    }
    return next();
});

app.UseForwardedHeaders();
```

### SSL/TLS 終了の処理

プロキシが SSL/TLS を終了すると、ヘッダー転送を構成しない限り、バックエンドは HTTP 要求を受信し、正しくないリダイレクト URI を作成します。

#### 問題: プロキシが HTTPS を終了する

**シナリオ:**

- ユーザーが HTTPS 経由でプロキシに接続する
- プロキシが HTTP 経由でバックエンドに接続する
- バックエンドが HTTP リダイレクト URI をビルドする (間違っています!)

#### 解決策: X-Forwarded-Proto ヘッダー

バックエンドが元のスキームを認識できるように、 `X-Forwarded-Proto` ヘッダーを送信するようにプロキシを構成します。

**プロキシ構成 (NGINX):**

```nginx
location / {
    proxy_pass http://backend:5000;
    proxy_set_header X-Forwarded-Proto $scheme;  # Critical!
    proxy_set_header X-Forwarded-Host $host;
}
```

転送された proto ヘッダーを読み取り、要求スキームを設定するようにアプリを構成します。

```csharp
builder.Services.Configure<ForwardedHeadersOptions>(options =>
{
    options.ForwardedHeaders = ForwardedHeaders.XForwardedProto |
                                ForwardedHeaders.XForwardedHost;
    options.KnownNetworks.Clear();
    options.KnownProxies.Clear();
});

var app = builder.Build();

app.UseForwardedHeaders(); // Reads X-Forwarded-Proto and sets Request.Scheme = "https"

// HTTPS redirection becomes safe
app.UseHttpsRedirection(); // Won't create infinite redirect loop

app.UseAuthentication();
```

#### 一般的な間違い: HTTPS リダイレクト ループ

**問題:**

```csharp
// Without UseForwardedHeaders()
app.UseHttpsRedirection(); // Sees Request.Scheme = "http", redirects to HTTPS
// User gets infinite redirect loop!
```

**Solution:**

```csharp
// WITH UseForwardedHeaders()
app.UseForwardedHeaders(); // Sets Request.Scheme = "https" from X-Forwarded-Proto
app.UseHttpsRedirection(); // Sees HTTPS, no redirect needed 
```

### カスタム ドメインを構成する

Azure Front Door付きのカスタム ドメインを使用して、バックエンド サービスへのトラフィックのルーティング中にブランド化された URL をユーザーに提示します。

#### シナリオ: Azure Front Doorを介したカスタム ドメイン

**アーキテクチャ**:

- カスタム ドメイン: `https://myapp.contoso.com`
- Front Door: `https://myapp.azurefd.net` (バックエンドのオリジン)
- Azure Web アプリ: `https://myapp-backend.azurewebsites.net`

**Front Door の構成:**

1. Front Door にカスタム ドメイン `myapp.contoso.com` を追加する
2. SSL 証明書の構成 (Front Door マネージドまたはカスタム)
3. バックエンド プールを `myapp-backend.azurewebsites.net`
4. HTTPS のみを有効にする

Front Door から転送されたヘッダーを受け入れるようにアプリを構成します。

```csharp
// No special configuration needed if headers are forwarded correctly
builder.Services.Configure<ForwardedHeadersOptions>(options =>
{
    options.ForwardedHeaders = ForwardedHeaders.XForwardedFor |
                                ForwardedHeaders.XForwardedProto |
                                ForwardedHeaders.XForwardedHost;
    options.KnownNetworks.Clear();
    options.KnownProxies.Clear();
});
```

Microsoft Entra アプリの登録に、サインインとサインアウトの両方のコールバック URI を登録します。

```
https://myapp.contoso.com/signin-oidc
https://myapp.contoso.com/signout-callback-oidc
```

次の診断エンドポイントを使用して、アプリによって生成されるリダイレクト URI を確認します。

```csharp
// In a controller or page
public IActionResult TestRedirectUri()
{
    var request = HttpContext.Request;
    var scheme = request.Scheme; // Should be "https"
    var host = request.Host.Value; // Should be "myapp.contoso.com"
    var pathBase = request.PathBase.Value; // Should be "" or your path base
    var path = "/signin-oidc";

    var redirectUri = $"{scheme}://{host}{pathBase}{path}";
    // Expected: https://myapp.contoso.com/signin-oidc

    return Content($"Redirect URI would be: {redirectUri}");
}
```

### 複数のリダイレクト URI を登録する

アプリが複数の環境で異なるゲートウェイの背後で実行されている場合は、それぞれにリダイレクト URI を登録します。

#### 問題: 同じアプリ、複数のゲートウェイ

**シナリオ:**

- 生産: `https://app.contoso.com` (フロントドア)
- ステージング: `https://app-staging.azurewebsites.net` (ダイレクト)
- 開発: `https://localhost:5001` (ローカル)

#### 解決策: すべてのリダイレクト URI を登録する

すべての環境固有のリダイレクト URI を、Microsoft Entra アプリの登録に追加します。

```
https://app.contoso.com/signin-oidc
https://app-staging.azurewebsites.net/signin-oidc
https://localhost:5001/signin-oidc
```

アプリケーション コードでは、環境固有の変更は必要ありません。

```csharp
var app = builder.Build();

app.UseForwardedHeaders(); // Handles proxy scenarios
app.UseAuthentication(); // Builds correct redirect URI based on request context
```

**しくみ**:

- アプリケーションが受信要求に基づいてリダイレクト URI を動的に構築する
- `HttpContext.Request.Scheme`、`Host`、および URI を決定`PathBase`
- Microsoft Entra IDに登録されている限り、認証は成功します

### Azure Application Gateway を構成する

このセクションでは、パスベースのルーティングを使用してAzure Application Gatewayの背後に Web アプリをデプロイするための完全な構成例を示します。

#### パスベースのルーティングを使用した完全な例

**Application Gateway の設定:**

**バックエンド プール:**

- ターゲット: `backend.azurewebsites.net` または IP アドレス

**HTTP 設定:**

- プロトコル: HTTPS (推奨) または HTTP
- ポート: 443 または 80
- バックエンド パスをオーバーライドする: いいえ
- カスタム プローブ: はい

**ヘルスプローブ:**

- プロトコル: HTTPS または HTTP
- ホスト: 空白のままにします (バックエンド プールのホスト名を使用)
- パス: `/health` (匿名エンドポイントである必要があります)
- 間隔: 30 秒

**ルーティング規則:**

- 名前: `webapp-rule`
- リスナー: ポート 443 の HTTPS リスナー
- バックエンド プール: あなたのバックエンド プール
- HTTP 設定: あなたのHTTP設定

転送されたヘッダー、認証、正常性プローブを処理するようにアプリケーションを構成します。

```csharp
using Microsoft.AspNetCore.HttpOverrides;

var builder = WebApplication.CreateBuilder(args);

// Forwarded headers for Application Gateway
builder.Services.Configure<ForwardedHeadersOptions>(options =>
{
    options.ForwardedHeaders = ForwardedHeaders.XForwardedFor |
                                ForwardedHeaders.XForwardedProto |
                                ForwardedHeaders.XForwardedHost;
    options.KnownNetworks.Clear();
    options.KnownProxies.Clear();
});

// Authentication
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"));

// Health checks (for Application Gateway probe)
builder.Services.AddHealthChecks();

builder.Services.AddRazorPages();

var app = builder.Build();

// Health endpoint BEFORE authentication (critical for gateway probes)
app.MapHealthChecks("/health").AllowAnonymous();

// Middleware order
app.UseForwardedHeaders();
app.UseHttpsRedirection();
app.UseStaticFiles();
app.UseRouting();
app.UseAuthentication();
app.UseAuthorization();
app.MapRazorPages();

app.Run();
```

`appsettings.json`に認証設定を追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "ClientSecret": "your-client-secret",
    "CallbackPath": "/signin-oidc"
  }
}
```

Microsoft Entra アプリの登録にゲートウェイに接続するリダイレクト URI を登録します。

```
https://gateway.contoso.com/signin-oidc
https://gateway.contoso.com/signout-callback-oidc
```

### Azure Front Doorの構成

このセクションでは、一貫した認証を使用して、Azure Front Doorの背後に複数リージョンの Web アプリをデプロイする方法について説明します。

#### 複数リージョンの Web アプリのデプロイ

**シナリオ:**

- Front Door: `https://app.azurefd.net` (グローバル エンドポイント)
- 米国東部: `https://app-eastus.azurewebsites.net`
- 米国西部: `https://app-westus.azurewebsites.net`
- 最も近いリージョンにルーティングされたユーザー

**Front Door の構成:**

**配信元グループ:**

- 名前: `webapp-origins`
- ヘルスプローブ: `/health`
- 負荷分散: レイテンシーベース

**起源：**

1. `app-eastus.azurewebsites.net` (優先順位 1)
2. `app-westus.azurewebsites.net` (優先順位 1)

**ルート：**

- パス: `/*`
- 転送プロトコル: HTTPS のみ
- 配信元グループ: `webapp-origins`

同じアプリケーション コードを両方のリージョンにデプロイします。

```csharp
using Microsoft.AspNetCore.HttpOverrides;

var builder = WebApplication.CreateBuilder(args);

// Forwarded headers for Front Door
builder.Services.Configure<ForwardedHeadersOptions>(options =>
{
    options.ForwardedHeaders = ForwardedHeaders.XForwardedFor |
                                ForwardedHeaders.XForwardedProto |
                                ForwardedHeaders.XForwardedHost;
    options.KnownNetworks.Clear();
    options.KnownProxies.Clear();
});

builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"));

builder.Services.AddHealthChecks();
builder.Services.AddRazorPages();

var app = builder.Build();

// Health check for Front Door probe
app.MapHealthChecks("/health").AllowAnonymous();

app.UseForwardedHeaders();
app.UseHttpsRedirection();
app.UseStaticFiles();
app.UseRouting();
app.UseAuthentication();
app.UseAuthorization();
app.MapRazorPages();

app.Run();
```

どちらのリージョンも、**同じ Microsoft Entra アプリ登録**を**同じリダイレクト URI**と共有します。

```
https://app.azurefd.net/signin-oidc
https://app.azurefd.net/signout-callback-oidc
```

**動作する理由:**

- Front Door URL はリージョン間で一貫しています
- 転送されたヘッダーにより、バックエンドが正しいリダイレクト URI をビルドすることを確認する
- トークンの取得はリージョン バックエンドで行われます
- 分散トークン キャッシュ (Redis) は、リージョン間でトークンを共有します

### 一般的な問題のトラブルシューティング

このセクションでは、プロキシデプロイでの最も一般的な認証エラーとその解決方法について説明します。

#### 問題: "リダイレクト URI の不一致" エラー

**症状：**

```
AADSTS50011: The redirect URI 'http://localhost:5000/signin-oidc'
specified in the request does not match the redirect URIs configured
for the application 'your-app-id'.
```

**考えられる原因**:

1. **転送されたヘッダー ミドルウェアが見つかりません**

    ```csharp
    // Fix: Add BEFORE authentication
    app.UseForwardedHeaders();
    app.UseAuthentication();
    ```
2. **Microsoft Entra ID に誤って登録されたリダイレクト URI**

    - Azure ポータルで登録済みのURIを確認する。
    - 運用環境で HTTPS (HTTP ではなく) を確認する
    - ホストが一致していることを確認する (標準以外の場合はポートを含む)
    - パスに PathBase が含まれていることを確認します (該当する場合)
3. **プロキシがヘッダーを転送しない**

    - プロキシの構成を確認する
    - `X-Forwarded-Proto`、`X-Forwarded-Host`が設定されていることを確認する
    - curl を使用してテストする: `curl -H "X-Forwarded-Proto: https" -H "X-Forwarded-Host: gateway.com" http://backend:5000/`
4. **PathBase が構成されていません**

    ```csharp
    // If proxy adds /myapp prefix, add this:
    app.UsePathBase("/myapp");
    ```

次の診断ミドルウェアを追加して、アプリがビルドするリダイレクト URI をログに記録します。

```csharp
// Add this middleware to log the redirect URI being built
app.Use(async (context, next) =>
{
    var logger = context.RequestServices.GetRequiredService<ILogger<Program>>();
    logger.LogInformation(
        "Request: Scheme={Scheme}, Host={Host}, PathBase={PathBase}, Path={Path}",
        context.Request.Scheme,
        context.Request.Host,
        context.Request.PathBase,
        context.Request.Path);

    await next();
});
```

#### 問題: 認証はローカルで機能しますが、プロキシの背後には機能しません

**症状：**

- サインインは`localhost:5001`で動作します。
- サインインが失敗する `gateway.contoso.com`
- エラー: リダイレクト URI の不一致または関連付けの失敗

**ソリューションのチェックリスト:**

1. **転送されたヘッダーを最初に構成して使用する**

```csharp
app.UseForwardedHeaders(); // Must be first!
```

1. **プロキシで必要なヘッダーが転送される**

- `X-Forwarded-Proto: https`
- `X-Forwarded-Host: gateway.contoso.com`
- 省略可能: パス ベースの`X-Forwarded-Prefix`

1. **Microsoft Entra ID に登録されたリダイレクトURI**

- `https://gateway.contoso.com/signin-oidc`

1. **必要に応じて PathBase を構成する**

```csharp
app.UsePathBase("/myapp"); // If proxy adds prefix
```

1. **HTTPS が正しく適用される**

```csharp
app.UseForwardedHeaders(); // Reads X-Forwarded-Proto first
app.UseHttpsRedirection(); // Then enforces HTTPS
```

#### 問題: Sign-Out が失敗するか、間違った URL にリダイレクトされる

**症状：**

- サインインが正常に動作します
- サインアウトにより、間違った URL (localhost、http://、間違ったホスト) にリダイレクトされる

転送された要求コンテキストを使用して `PostLogoutRedirectUri` を設定します。

```csharp
// Ensure PostLogoutRedirectUri uses correct base URL
builder.Services.Configure<OpenIdConnectOptions>(
    OpenIdConnectDefaults.AuthenticationScheme,
    options =>
    {
        options.Events.OnRedirectToIdentityProviderForSignOut = context =>
        {
            // Build correct post-logout redirect URI
            var request = context.HttpContext.Request;
            var postLogoutUri = $"{request.Scheme}://{request.Host}{request.PathBase}/signout-callback-oidc";

            context.ProtocolMessage.PostLogoutRedirectUri = postLogoutUri;
            return Task.CompletedTask;
        };
    });
```

Microsoft Entra アプリの登録にサインアウト コールバック URI を登録します。

```
https://gateway.contoso.com/signout-callback-oidc
```

#### 問題: 無限リダイレクト ループ

**症状：**

- ブラウザーがアプリとMicrosoft Entra IDの間でリダイレクトを続ける
- ログインが完了しない

**考えられる原因**:

1. **転送されたヘッダーの前の HTTPS リダイレクト**

    ```csharp
    // WRONG ORDER:
    app.UseHttpsRedirection(); // Sees HTTP, redirects to HTTPS
    app.UseForwardedHeaders(); // Too late!
    
    // CORRECT ORDER:
    app.UseForwardedHeaders(); // Sets scheme to HTTPS
    app.UseHttpsRedirection(); // Sees HTTPS, no redirect
    ```
2. **プロキシと互換性のない Cookie 設定**

    ```csharp
    builder.Services.Configure<CookiePolicyOptions>(options =>
    {
        options.MinimumSameSitePolicy = SameSiteMode.None; // For cross-site scenarios
        options.Secure = CookieSecurePolicy.Always; // Requires HTTPS
    });
    ```
3. **Cookie ドメインの不一致**

    ```csharp
    // If subdomain issues, may need to set cookie domain
    builder.Services.ConfigureApplicationCookie(options =>
    {
        options.Cookie.Domain = ".contoso.com"; // Allows cookies across subdomains
    });
    ```

### ベスト プラクティスに従う

一般的な落とし穴を避けるために、これらのプラクティスをすべてのプロキシデプロイに適用します。

#### 1. 常に転送ヘッダー ミドルウェアを使用する

```csharp
// For ANY deployment behind proxy/gateway/load balancer
builder.Services.Configure<ForwardedHeadersOptions>(options =>
{
    options.ForwardedHeaders = ForwardedHeaders.XForwardedFor |
                                ForwardedHeaders.XForwardedProto |
                                ForwardedHeaders.XForwardedHost;
    options.KnownNetworks.Clear();
    options.KnownProxies.Clear();
});

var app = builder.Build();
app.UseForwardedHeaders(); // FIRST middleware!
```

#### 2. すべてのリダイレクト URI を登録する

Microsoft Entra アプリの登録ですべての環境のリダイレクト URI を登録します。

```text
Production:  https://app.contoso.com/signin-oidc
Staging:     https://app-staging.azurewebsites.net/signin-oidc
Development: https://localhost:5001/signin-oidc
```

#### 3. リダイレクト URI の生成をテストする

開発専用診断エンドポイントを追加して、リダイレクト URI を確認します。

```csharp
// Add diagnostics endpoint (development only!)
if (app.Environment.IsDevelopment())
{
    app.MapGet("/debug/redirect-uri", (HttpContext context) =>
    {
        var redirectUri = $"{context.Request.Scheme}://{context.Request.Host}{context.Request.PathBase}/signin-oidc";
        return Results.Ok(new { redirectUri });
    }).AllowAnonymous();
}
```

#### 4. ゲートウェイ プローブの正常性エンドポイント

ゲートウェイ プローブがサインインを必要としないように、認証ミドルウェアの前に正常性エンドポイントをマップします。

```csharp
// Must be BEFORE authentication middleware
app.MapHealthChecks("/health").AllowAnonymous();

app.UseAuthentication(); // Health endpoint bypasses this
```

#### 5. マルチリージョンの分散トークン キャッシュ

Redis などの分散キャッシュを使用して、リージョン間でトークンを共有します。

```csharp
// Use Redis for token cache across regions
builder.Services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = builder.Configuration["Redis:ConnectionString"];
    options.InstanceName = "TokenCache_";
});

builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDistributedTokenCaches();
```

#### 6. トラブルシューティング用のログ記録を構成する

Microsoft.Identity.Webのデバッグ ログおよび転送されたヘッダーを有効にして問題を診断します。

```csharp
builder.Logging.AddConfiguration(builder.Configuration.GetSection("Logging"));

// In appsettings.json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning",
      "Microsoft.Identity.Web": "Debug",
      "Microsoft.AspNetCore.HttpOverrides": "Debug"
    }
  }
}
```

### 完全な例を確認する

このエンド ツー エンドの例では、Microsoft Graph統合を使用して、Azure Application Gatewayの背後に Web アプリをデプロイします。

#### アプリケーション コード

次の `Program.cs` では、転送されたヘッダー、Microsoft Graphによる認証、正常性チェックが構成されます。

```csharp
using Microsoft.AspNetCore.Authentication.OpenIdConnect;
using Microsoft.AspNetCore.HttpOverrides;
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.UI;

var builder = WebApplication.CreateBuilder(args);

// Forwarded headers for Application Gateway
builder.Services.Configure<ForwardedHeadersOptions>(options =>
{
    options.ForwardedHeaders = ForwardedHeaders.XForwardedFor |
                                ForwardedHeaders.XForwardedProto |
                                ForwardedHeaders.XForwardedHost;
    options.KnownNetworks.Clear();
    options.KnownProxies.Clear();
});

// Authentication
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddMicrosoftGraph()
    .AddInMemoryTokenCaches();

// Health checks
builder.Services.AddHealthChecks();

// Add Microsoft Identity UI for sign-in/sign-out
builder.Services.AddRazorPages()
    .AddMicrosoftIdentityUI();

var app = builder.Build();

// Health endpoint (before authentication)
app.MapHealthChecks("/health").AllowAnonymous();

// Middleware order is critical
app.UseForwardedHeaders();

if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Error");
    app.UseHsts();
}

app.UseHttpsRedirection();
app.UseStaticFiles();
app.UseRouting();
app.UseAuthentication();
app.UseAuthorization();
app.MapRazorPages();
app.MapControllers();

app.Run();
```

認証とログ記録の構成を `appsettings.json`に追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "ClientSecret": "your-client-secret",
    "CallbackPath": "/signin-oidc",
    "SignedOutCallbackPath": "/signout-callback-oidc"
  },
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning",
      "Microsoft.Identity.Web": "Information",
      "Microsoft.AspNetCore.HttpOverrides": "Debug"
    }
  }
}
```

Microsoft Entra アプリの登録に次の URI を登録します。

**リダイレクト URI:**

```
https://gateway.contoso.com/signin-oidc
https://gateway.contoso.com/signout-callback-oidc
```

**フロント チャネル ログアウト URL:**

```
https://gateway.contoso.com/signout-oidc
```

#### Application Gateway の構成

次の Application Gateway リソースを構成します。

**バックエンド プール:**

- 名前: `webapp-backend`
- ターゲット: `webapp.azurewebsites.net` または IP アドレス

**HTTP 設定:**

- 名前: `webapp-https-settings`
- プロトコル:HTTPS
- ポート: 443
- バックエンド パスをオーバーライドする: いいえ
- バックエンド ターゲットからホスト名を選択する: はい
- カスタム プローブ: はい → `webapp-health-probe`

**ヘルスプローブ:**

- 名前: `webapp-health-probe`
- プロトコル:HTTPS
- バックエンド HTTP 設定からホスト名を選択する: はい
- パス: `/health`
- 間隔: 30 秒
- 異常しきい値: 3

**リスナー:**

- 名前: `webapp-listener`
- フロントエンド IP: パブリック
- プロトコル:HTTPS
- ポート: 443
- SSL 証明書: あなたの証明書

**ルーティング規則:**

- 名前: `webapp-rule`
- ルールの種類: 基本
- リスナー： `webapp-listener`
- バックエンド ターゲット: `webapp-backend`
- HTTP 設定: `webapp-https-settings`
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/agent-identities"} -->
## エージェント ID: 自律パターンと対話型エージェント

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/agent-identities
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: 自律的および対話型の認証シナリオで Microsoft Entra ID Auth SDK (サイドカー) でエージェント ID を使用する方法について説明します。

エージェント ID を使用すると、エージェント アプリケーションが自律的に、またはユーザーに代わって動作する高度な認証シナリオが可能になります。 Microsoft Entra ID Auth SDK (サイドカー) でエージェント ID を使用すると、独自のコンテキストで動作する自律エージェントと、ユーザーに代わって動作する対話型エージェントの両方を作成できます。 これらのシナリオを容易にするために、SDK では、エージェント ID とユーザー コンテキストを指定するための特定のクエリ パラメーターがサポートされています。

エージェント ID の詳細なガイダンスについては、[Microsoft エージェント ID プラットフォームのドキュメント](https://learn.microsoft.com/ja-jp/entra/agent-id/identity-platform)を参照してください。

### 概要

エージェント ID では、次の 2 つの主要なパターンがサポートされます。

- **自律エージェント**: エージェントは、独自のアプリケーション コンテキストで動作します。
- **対話型エージェント**: 対話型エージェントは、ユーザーに代わって動作します。

SDK は、次の 3 つの省略可能なクエリ パラメーターを受け入れます。

- `AgentIdentity` - エージェント ID の GUID。
- `AgentUsername` - 特定のユーザーのユーザープリンシパル名 (UPN)。
- `AgentUserId` - UPN の代わりに、特定のユーザーのユーザー オブジェクト ID (OID)。

### 優先順位ルール

`AgentUsername` と `AgentUserId` は相互に排他的です。 規則 2: 相互排他性で説明されているように、両方のパラメーターを含む要求は検証に失敗します。 要求ごとにこれらのパラメーターを 1 つだけ指定します。

### Microsoft Entra ID構成

アプリケーションでエージェント ID を構成する前に、Microsoft Entra IDで必要なコンポーネントを設定します。 新しいアプリケーションをMicrosoft Entra IDテナントに登録するには、[アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/quickstart-webapp)に関するページを参照してください。

#### エージェント ID の前提条件

1. **エージェント アプリケーションの登録**:

    - Microsoft Entra IDに親エージェント アプリケーションを登録します。
    - ダウンストリーム API の API アクセス許可を構成します。
    - クライアント資格情報 (FIC+MSI、証明書、またはシークレット) を設定します。
2. **エージェント ID の構成**:

    - エージェント ブループリントを使用してエージェント ID を作成します。
    - エージェント ID に必要なアクセス許可を割り当てます。
3. **アプリケーションのアクセス許可**:

    - 自律的なシナリオに対してアプリケーションのアクセス許可を付与します。
    - ユーザー委任シナリオに対して権限を委任します。
    - 必要に応じて、管理者の同意が提供されていることを確認します。

Microsoft Entra IDでエージェント ID を構成する詳細な手順については、[Microsoft エージェント ID プラットフォームのドキュメント](https://learn.microsoft.com/ja-jp/entra/agent-id/identity-platform)を参照してください。

### セマンティック ルール

正常に認証するには、エージェント ID パラメーターを正しく使用する必要があります。 次の規則は、 `AgentIdentity`、 `AgentUsername`、および `AgentUserId` パラメーターの使用を制御します。 SDK から返される検証エラーを回避するには、次の規則に従います。

#### 規則 1: AgentIdentity の要件

**`AgentUsername`** または **`AgentUserId`** は **`AgentIdentity`**とペアにする必要があります。

`AgentUsername`なしで`AgentUserId`または`AgentIdentity`を指定した場合、要求は検証エラーで失敗します。

```bash
# INVALID - AgentUsername without AgentIdentity
GET /AuthorizationHeader/Graph?AgentUsername=user@contoso.com

# VALID - AgentUsername with AgentIdentity
GET /AuthorizationHeader/Graph?AgentIdentity=agent-client-id&AgentUsername=user@contoso.com
```

#### 規則 2: 相互排他性

**`AgentUsername`** と **`AgentUserId`** は相互に排他的なパラメーターです。

同じ要求で `AgentUsername` と `AgentUserId` の両方を指定することはできません。 両方のパラメーターを指定すると、要求は検証エラーで失敗します。

```bash
# INVALID - Both AgentUsername and AgentUserId specified
GET /AuthorizationHeader/Graph?AgentIdentity=agent-id&AgentUsername=user@contoso.com&AgentUserId=user-oid

# VALID - Only AgentUsername
GET /AuthorizationHeader/Graph?AgentIdentity=agent-id&AgentUsername=user@contoso.com

# VALID - Only AgentUserId
GET /AuthorizationHeader/Graph?AgentIdentity=agent-id&AgentUserId=user-object-id
```

#### ルール 3: 自律型と対話型

パラメーターの組み合わせによって、認証パターンが決まります。

| パラメーター | パターン | Description |
| --- | --- | --- |
| `AgentIdentity` のみ | **自律エージェント** | エージェント ID のアプリケーション トークンを取得します |
| `AgentIdentity` + `AgentUsername` | **対話型エージェント** | 指定されたユーザーのユーザー トークンを取得します (UPN 別) |
| `AgentIdentity` + `AgentUserId` | **対話型エージェント** | 指定したユーザーのユーザー トークンを取得します (オブジェクト ID による)。 |

**例**:

```bash
# Autonomous agent - application context
GET /AuthorizationHeader/Graph?AgentIdentity=agent-id

# Interactive agent - user context by username
GET /AuthorizationHeader/Graph?AgentIdentity=agent-id&AgentUsername=user@contoso.com

# Interactive agent - user context by user ID
GET /AuthorizationHeader/Graph?AgentIdentity=agent-id&AgentUserId=user-object-id
```

### 使用パターン

使用パターンごとに、パラメーターの組み合わせによって、認証フローと取得されたトークンの種類が決まります。

#### パターン 1: 自律エージェント

エージェント アプリケーションは、独自のアプリケーション コンテキストで独立して実行され、アプリケーション トークンを取得します。

**シナリオ**: ファイルを単独で処理するバッチ処理サービス。

```bash
GET /AuthorizationHeader/Graph?AgentIdentity=12345678-1234-1234-1234-123456789012
```

**トークンの特性**:

- トークンの種類: アプリケーション トークン
- 件名 (`sub`): エージェント アプリケーションのオブジェクト ID
- エージェントの ID 用に作成されたトークン
- **アクセス許可**: エージェント ID に割り当てられたアプリケーションのアクセス許可

**ユース ケース**:

- 自動バッチ処理
- バックグラウンド タスク
- システム間操作
- ユーザー コンテキストのないスケジュールされたジョブ

#### パターン 2: 自律ユーザー エージェント (ユーザー名別)

エージェントは、UPN によって識別された特定のユーザーに代わって実行されます。

**シナリオ**: チャット アプリケーションでユーザーに代わって機能する AI アシスタント。

```bash
GET /AuthorizationHeader/Graph?AgentIdentity=12345678-1234-1234-1234-123456789012&AgentUsername=alice@contoso.com
```

**トークンの特性**:

- トークンの種類: ユーザー トークン
- 件名 (`sub`): ユーザーのオブジェクト ID
- トークン クレームに含まれるエージェントIDの側面
- **インタラクティブ権限**: ユーザーにスコープが設定されたインタラクティブな権限

**ユース ケース**:

- 対話型エージェント アプリケーション
- ユーザー委任を使用した AI アシスタント
- ユーザースコープにおける自動化
- カスタマイズされたワークフロー

#### パターン 3: 自律ユーザー エージェント (オブジェクト ID 別)

エージェントは、オブジェクト ID で識別された特定のユーザーに代わって動作します。

**シナリオ**: 格納されているユーザー ID を使用してユーザー固有のタスクを処理するワークフロー エンジン。

```bash
GET /AuthorizationHeader/Graph?AgentIdentity=12345678-1234-1234-1234-123456789012&AgentUserId=87654321-4321-4321-4321-210987654321
```

**トークンの特性**:

- トークンの種類: ユーザー トークン
- 件名 (`sub`): ユーザーのオブジェクト ID
- トークン クレームに含まれるエージェントIDの側面
- **インタラクティブ権限**: ユーザーにスコープが設定されたインタラクティブな権限

**ユース ケース**:

- 保存されたユーザー識別子を持つ実行時間の長いワークフロー
- 複数のユーザーに代わってバッチ操作を実行する
- ユーザー参照にオブジェクト ID を使用するシステム

#### パターン 4: 対話型エージェント (呼び出し元のユーザーに代わって動作)

エージェント Web API は、ユーザー トークンを受け取り、検証し、そのユーザーに代わって委任された呼び出しを行います。

**シナリオ**: 着信ユーザー トークンを検証し、ダウンストリーム サービスへの委任された呼び出しを行う対話型エージェントとして機能する Web API。

**フロー**:

1. エージェント Web API は、呼び出し元のアプリケーションからユーザー トークンを受け取ります。
2. `/Validate` エンドポイントを介してトークンを検証します。
3. `/AuthorizationHeader`と受信 Authorization ヘッダーのみを使用して`AgentIdentity`を呼び出すことによって、ダウンストリーム API のトークンを取得します。

```bash
# Step 1: Validate incoming user token
GET /Validate
Authorization: Bearer <user-token>

# Step 2: Get authorization header on behalf of the user
GET /AuthorizationHeader/Graph?AgentIdentity=<agent-client-id>
Authorization: Bearer <user-token>
```

**トークンの特性**:

- トークンの種類: ユーザー トークン (OBO フロー)
- 件名 (`sub`): 元のユーザーのオブジェクト ID
- エージェントがユーザーの仲介役として機能する
- **アクセス許可**: ユーザーにスコープが設定された対話型のアクセス許可

**ユース ケース**:

- エージェントとして機能する Web API
- 対話型エージェント サービス
- ダウンストリーム API に委任するエージェントベースのミドルウェア
- ユーザー コンテキストを検証して転送するサービス

#### パターン 5: 通常の要求 (エージェントなし)

エージェント パラメーターを指定しない場合、SDK は受信トークンの ID を使用します。

**シナリオ**: エージェント ID を使用しない標準の代理 (OBO) フロー。

```bash
GET /AuthorizationHeader/Graph
Authorization: Bearer <user-token>
```

**トークンの特性**:

- トークンの種類: 受信トークンと構成に依存
- 標準の OBO またはクライアント資格情報フローを使用する
- エージェント ID ファセットなし

### コード例

次のコード スニペットは、さまざまなプログラミング言語を使用してさまざまなエージェント ID パターンを実装する方法と、SDK エンドポイントと対話する方法を示しています。 このコードでは、SDK へのプロセス外呼び出しを処理して、ダウンストリーム API 呼び出しの承認ヘッダーを取得する方法を示します。

#### TypeScript: 自律エージェント

```typescript
const sidecarUrl = "http://localhost:5000";
const Agent ID = "12345678-1234-1234-1234-123456789012";

async function runBatchJob() {
  const response = await fetch(
    `${sidecarUrl}/AuthorizationHeader/Graph?AgentIdentity=${agentId}`,
    {
      headers: {
        'Authorization': 'Bearer system-token'
      }
    }
  );
  
  const { authorizationHeader } = await response.json();
  // Use authorizationHeader for downstream API calls
}
```

#### Python: ユーザー ID を持つエージェント

```python
import requests

sidecar_url = "http://localhost:5000"
agent_id = "12345678-1234-1234-1234-123456789012"
user_email = "alice@contoso.com"

response = requests.get(
    f"{sidecar_url}/AuthorizationHeader/Graph",
    params={
        "AgentIdentity": agent_id,
        "AgentUsername": user_email
    },
    headers={"Authorization": f"Bearer {system_token}"}
)

token = response.json()["authorizationHeader"]
```

#### TypeScript: 対話型エージェント

```typescript
async function delegateCall(userToken: string) {
  // Validate incoming token
  const validation = await fetch(
    `${sidecarUrl}/Validate`,
    {
      headers: { 'Authorization': `Bearer ${userToken}` }
    }
  );
  
  const claims = await validation.json();
  
  // Call downstream API on behalf of user
  const response = await fetch(
    `${sidecarUrl}/DownstreamApi/Graph`,
    {
      headers: { 'Authorization': `Bearer ${userToken}` }
    }
  );
  
  return await response.json();
}
```

#### HttpClient を使用した C#

```csharp
using System.Net.Http;

var httpClient = new HttpClient();

// Autonomous agent
var autonomousUrl = $"http://localhost:5000/AuthorizationHeader/Graph" +
    $"?AgentIdentity={agentClientId}";
var response = await httpClient.GetAsync(autonomousUrl);

// Delegated agent with username
var delegatedUrl = $"http://localhost:5000/AuthorizationHeader/Graph" +
    $"?AgentIdentity={agentClientId}" +
    $"&AgentUsername={Uri.EscapeDataString(userPrincipalName)}";
response = await httpClient.GetAsync(delegatedUrl);

// Delegated agent with user ID
var delegatedByIdUrl = $"http://localhost:5000/AuthorizationHeader/Graph" +
    $"?AgentIdentity={agentClientId}" +
    $"&AgentUserId={userObjectId}";
response = await httpClient.GetAsync(delegatedByIdUrl);
```

### エラー シナリオ

エージェント ID パラメーターを正しく構成しないか、正しく使用しないと、SDK は検証エラーを返します。 次のセクションでは、一般的なエラー シナリオとそれに対応する応答について説明します。 エラー処理の詳細については、 [トラブルシューティング ガイドを](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/troubleshooting)参照してください。

#### AgentUsername で AgentIdentity が見つからない

**要求**:

```bash
GET /AuthorizationHeader/Graph?AgentUsername=user@contoso.com
```

**応答:**

```json
{
  "type": "https://tools.ietf.org/html/rfc7231#section-6.5.1",
  "title": "Bad Request",
  "status": 400,
  "detail": "AgentUsername requires AgentIdentity to be specified"
}
```

#### AgentUsername と AgentUserId の両方を指定

**要求**:

```bash
GET /AuthorizationHeader/Graph?AgentIdentity=agent-id&AgentUsername=user@contoso.com&AgentUserId=user-oid
```

**応答:**

```json
{
  "type": "https://tools.ietf.org/html/rfc7231#section-6.5.1",
  "title": "Bad Request",
  "status": 400,
  "detail": "AgentUsername and AgentUserId are mutually exclusive"
}
```

#### AgentUserId 形式が無効です

**要求**:

```bash
GET /AuthorizationHeader/Graph?AgentIdentity=agent-id&AgentUserId=invalid-guid
```

**応答:**

```json
{
  "type": "https://tools.ietf.org/html/rfc7231#section-6.5.1",
  "title": "Bad Request",
  "status": 400,
  "detail": "AgentUserId must be a valid GUID"
}
```

### ベスト プラクティス

1. **入力を検証**する: 要求を行う前に、常にエージェント ID パラメーターを検証します。
2. **使用可能な場合はオブジェクト ID を使用**します。オブジェクト ID の方が安定しています。
3. **適切なエラー処理を実装**する: エージェント ID 検証エラーを適切に処理します。
4. **セキュリティで保護されたエージェント資格情報**: エージェント ID クライアント ID と資格情報を保護します。
5. **監査エージェントの操作**: セキュリティとコンプライアンスのためにエージェント ID の使用状況をログに記録して監視します。
6. **両方のパターンをテストする**: テストで自律的なシナリオと委任されたシナリオの両方を検証します。
7. **ドキュメントの意図**: 各ユース ケースに適したエージェント パターンを明確に文書化します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/comparison"} -->
## 比較: Microsoft Entra ID Auth SDK (サイドカー) と In-Process Microsoft.Identity.Web

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/comparison
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft Entra ID 認証 SDK (サイドカー) とインプロセスの Microsoft.Identity.Web ライブラリを比較して、アプリケーションに適したアプローチを選択します。

このガイドは、アプリケーションで認証を処理する際の、Microsoft Entra ID Auth SDK（サイドカー）とインプロセスの Microsoft.Identity.Web ライブラリの違いを把握するのに役立ちます。 Microsoft。Identity.Web ライブラリは、パフォーマンスを最大化するために、.NET アプリケーションに直接統合されます。 Microsoft Entra ID Auth SDK (サイドカー) は別のコンテナーとして実行され、HTTP API を介して任意のプログラミング言語をサポートします。 適切なアプローチの選択は、アプリケーションのアーキテクチャ、言語、デプロイ環境によって異なります。

### アーキテクチャの違い

基本的な違いは、 **認証ロジックが実行される場所**にあります。 Microsoft。Identity.Web は、アプリケーション プロセス内で実行されます。 Microsoft Entra ID認証 SDK (サイドカー) は、アプリケーションと共に独立したサービスとして動作します。 このアーキテクチャの選択は、開発ワークフローや運用の複雑さなどの要因に影響します。

| 特徴 | Microsoft.Identity.Web (In-Process) | Microsoft Entra ID Auth SDK (サイドカー) (プロセス外) |
| --- | --- | --- |
| **プロセス境界** | アプリケーションと同じプロセス、メモリ、ライフサイクルを共有し、ダイレクト メソッド呼び出しと共有構成を有効にします | 完全な分離を維持し、HTTP API 経由でのみ通信し、独自のリソースを個別に管理します |
| **言語結合** | 認証戦略を.NETに密に結合し、認証が必要なすべての場所で C# のエクスペリエンスと.NETランタイムを必要とします | アプリケーションのテクノロジ スタックから認証を分離し、Python、Node.js、Go、または任意の HTTP 対応言語と同等に機能する言語に依存しない HTTP インターフェイスを公開します |
| **デプロイメント モデル** | アプリケーション バイナリに埋め込まれた NuGet パッケージとしてデプロイし、モノリシック デプロイ ユニットを作成する | 個別のコンテナー イメージとしてデプロイし、アプリケーション コードに影響を与えることなく、認証ロジックの独立したバージョン管理、スケーリング、および更新を有効にします。 |

#### Microsoft.Identity.Web (インプロセス)

このコードスニペットは、Microsoft.Identity.Web が ASP.NET Core アプリケーションにどのように直接統合されるかを示しています。

```csharp
// Startup configuration
services.AddMicrosoftIdentityWebApiAuthentication(Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDownstreamApi("Graph", Configuration.GetSection("DownstreamApis:Graph"))
    .AddInMemoryTokenCaches();

// Usage in controller
public class MyController : ControllerBase
{
    private readonly IDownstreamApi _downstreamApi;
    
    public MyController(IDownstreamApi downstreamApi)
    {
        _downstreamApi = downstreamApi;
    }
    
    public async Task<ActionResult> GetUserData()
    {
        var user = await _downstreamApi.GetForUserAsync<User>("Graph", 
            options => options.RelativePath = "me");
        return Ok(user);
    }
}
```

#### Microsoft Entra ID Auth SDK (サイドカー) (プロセス外)

このコード スニペットは、HTTP を使用して Node.js アプリケーションから Microsoft Entra ID 認証 SDK (サイドカー) を呼び出す方法を示しています。 SDK の `/DownstreamApi` エンドポイントへの呼び出しは、 `Authorization` ヘッダーで OBO フローの受信トークンを渡すなど、トークンの取得とダウンストリーム API 呼び出しを処理します。

```typescript
// Configuration
const SidecarUrl = process.env.SIDECAR_URL || "http://localhost:5000";

// Usage in application
async function getUserData(incomingToken: string) {
  const response = await fetch(
    `${SidecarUrl}/DownstreamApi/Graph?optionsOverride.RelativePath=me`,
    {
      headers: {
        'Authorization': `Bearer ${incomingToken}`
      }
    }
  );
  
  const result = await response.json();
  return JSON.parse(result.content);
}
```

### 機能の比較

| 特徴 | Microsoft。Identity.Web | Microsoft Entra ID 認証 SDK (サイドカー) |
| --- | --- | --- |
| **言語サポート** | C# / .NETのみ | 任意の言語 (HTTP) |
| **Deployment** | プロセス内ライブラリ | 個別のコンテナー |
| **トークンの取得** | MSAL.NET を直接に | HTTP API 経由 |
| **トークン キャッシュ** | インメモリ型、分散型 | インメモリ型、分散型 |
| **OBO フロー** | ネイティブ サポート | HTTP エンドポイント経由 |
| **クライアント資格情報** | ネイティブ サポート | HTTP エンドポイント経由 |
| **マネージド ID** | 直接サポート | 直接サポート |
| **エージェント ID** | 拡張機能によって | クエリ パラメーター |
| **トークンの検証** | ミドルウェア | /Validate エンドポイント |
| **ダウンストリーム API** | IDownstreamApi | /DownstreamApi エンドポイント |
| **Microsoft Graph** | Graph SDK の統合 | 「DownstreamApi」経由 |
| **パフォーマンス** | インプロセス (最速) | HTTP オーバーヘッド |
| **Configuration** | `appsettings.json` とコード | `appsettings.json` と環境変数 |
| **デバッグ** | 標準.NETデバッグ | コンテナーのデバッグ |
| **ホット リロード** | .NET ホット リロード（ホットリロード技術） | コンテナーの再起動 |
| **パッケージの更新** | NuGet パッケージ | コンテナー イメージ |
| **ライセンス** | MIT | MIT |

### 各アプローチを使用するタイミング

Microsoft.Identity.Web と Microsoft Entra ID Auth SDK（サイドカー）のどちらを選ぶかは、アプリケーションの要件、アーキテクチャ、およびデプロイ戦略によって決まります。 ニーズに応じて、一方のアプローチが他のアプローチよりも適している場合があります。 次のガイドラインは、情報に基づいた意思決定を行う際に役立ちます。

| Scenario | Microsoft.Identity.Web (In-Process) | Microsoft Entra ID Auth SDK (サイドカー) (アウトオブプロセス) |
| --- | --- | --- |
| **アプリケーション スタック** | .NETアプリケーションを排他的に使用するため• ASP.NET Core Web API• ASP.NET Core Web Apps• .NET Worker サービス• Blazor アプリケーション• デーモン アプリ | 複数言語マイクロサービス• Node.js、Python、Go、Javaサービス• ポリグロット アーキテクチャ• .NET以外のサービス• レガシ システムの統合 |
| **パフォーマンス要件** | パフォーマンスが重要• 高スループットのシナリオ• 待機時間の影響を受けやすい操作• ミリ秒ごとのカウント | HTTP オーバーヘッドを許容できる• 最大 1 ~ 5 ミリ秒の追加待機時間が許容可能• 認証によってボトルネックにならないスループット |
| **統合のニーズ** | 詳細な統合が必要• カスタム MSAL.NET 構成• MSAL 機能への直接アクセス• 高度なトークン キャッシュ戦略 | 標準化された統合• HTTP API で十分• サービス間で一貫した認証パターン |
| **開発エクスペリエンス** | 迅速な開発• クイックプロトタイピング• 開発用ホットリロード• 標準.NETデバッグ | コンテナーベースの開発• 変更のためのコンテナーの再起動• コンテナーのデバッグが必要 |
| **チームとアーキテクチャ** | 単一言語スタック• C#/.NET でのチームの専門知識• 多言語要件なし | テクノロジの多様性• フレームワークと言語の組み合わせ• Polyglot チームの構造 |
| **デプロイメント モデル** | モノリシック展開• 単一アプリケーションのデプロイ• 従来のホスティング モデル | コンテナ化によるデプロイメント• Kubernetes 環境• Docker Compose のセットアップサービス メッシュ アーキテクチャ |
| **Operations** | 結合認証の更新• 認証の変更にはアプリのリビルドが必要• アプリケーションとの共有ライフサイクル | 運用上の利点認証ロジックの独立したスケーリング• 認証更新プログラムをアプリ コードから分離する認証の一元的な監視 |

### 移行ガイダンス

#### Microsoft.Identity.Web から Microsoft Entra ID Auth SDK（サイドカー）への移行

特定のシナリオでは、認証に Microsoft Entra ID Auth SDK（サイドカー）を活用するために、Microsoft.Identity.Web を使用している既存の .NET アプリケーションを移行したい場合があります。 移行の理由としては、複数言語アーキテクチャの採用、サービス間での認証の標準化、コンテナー化されたデプロイ モデルへの移行などがあります。

この変更を行う前に、慎重な検討と計画が必要です。 このセクションでは、アプリケーションの移行に役立つコード例を含む高度な移行パスを示します。

注意事項

Microsoft は、Microsoft.Identity.Web から Microsoft Entra ID Auth SDK (sidecar) へ移行することを推奨していません。 この変更を行う場合、次の例は、他の言語やフレームワークでも同様の概念を示しています。

##### 手順 1: SDK コンテナーをデプロイする

まず、SDK コンテナーをポッドに追加します。

```yaml
# Before: Single ASP.NET Core container
containers:
- name: app
  image: myregistry/myapp:latest

# After: App + Microsoft Entra ID Auth SDK (sidecar)
containers:
- name: app
  image: myregistry/myapp:latest
  env:
  - name: SIDECAR_URL
    value: "http://localhost:5000"

- name: sidecar
  image: mcr.microsoft.com/entra-sdk/auth-sidecar:1.0.0
  env:
  - name: AzureAd__TenantId
    value: "your-tenant-id"
  - name: AzureAd__ClientId
    value: "your-client-id"
```

##### 手順 2: 構成を移行する

次に、 `appsettings.json` から環境変数に構成を転送します。

**変更前 (appsettings.json)**

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id"
  },
  "DownstreamApis": {
    "Graph": {
      "BaseUrl": "https://graph.microsoft.com/v1.0",
      "Scopes": "User.Read Mail.Read", 
      "RelativePath": "/me"
    }
  }
}
```

**After (Kubernetes ConfigMap / 環境変数)**

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: sidecar-config
data:
  AzureAd__Instance: "https://login.microsoftonline.com/"
  AzureAd__TenantId: "your-tenant-id"
  AzureAd__ClientId: "your-client-id"
  DownstreamApis__Graph__BaseUrl: "https://graph.microsoft.com/v1.0"
  DownstreamApis__Graph__Scopes: "User.Read Mail.Read"
  DownstreamApis__Graph__RelativePath: "/me"
```

##### 手順 3: アプリケーション コードを更新する

Microsoft.Identity.Web へのインプロセス呼び出しをすべて特定し、Microsoft Entra ID Auth SDK（サイドカー）のエンドポイントへの HTTP 呼び出しに置き換えます。

**（IDownstreamApiを使用するC#の）前の状態**：

```csharp
public class UserController : ControllerBase
{
    private readonly IDownstreamApi _downstreamApi;
    
    public UserController(IDownstreamApi downstreamApi)
    {
        _downstreamApi = downstreamApi;
    }
    
    [HttpGet]
    public async Task<ActionResult<User>> GetMe()
    {
        var user = await _downstreamApi.GetForUserAsync<User>(
            "Graph",
            options => options.RelativePath = "me"
        );
        return Ok(user);
    }
}
```

**After (HTTP クライアントを使用する任意の言語)**:

次のスニペットでは、`/DownstreamApi` エンドポイントを使用して Microsoft Entra ID Auth SDK (サイドカー) を呼び出してユーザー データを取得します。 例は、C# と TypeScript で提供されています。

```csharp
public class UserController : ControllerBase
{
    private readonly HttpClient _httpClient;
    private readonly string _SidecarUrl;
    
    public UserController(IHttpClientFactory httpClientFactory, IConfiguration config)
    {
        _httpClient = httpClientFactory.CreateClient();
        _SidecarUrl = config["SIDECAR_URL"];
    }
    
    [HttpGet]
    public async Task<ActionResult<User>> GetMe()
    {
        var inboundAuthorizationHeader = Request.Headers["Authorization"].ToString();
        // this validates the inbound authorization header and calls the downstream API.
        // If you don't call a downstream API, Do validate the inbound authorization header 
        // (calling the /Validate endpoint)
        var request = new HttpRequestMessage(
            HttpMethod.Get,
            $"{_SidecarUrl}/DownstreamApi/Graph?optionsOverride.RelativePath=me"
        );
        request.Headers.Add("Authorization", inboundAuthorizationHeader);
        
        var response = await _httpClient.SendAsync(request);
        var result = await response.Content.ReadFromJsonAsync<SidecarResponse>();
        var user = JsonSerializer.Deserialize<User>(result.Content);
        return Ok(user);
    }
}
```

#### TypeScript

TypeScript には、次のように同じロジックを実装できます。

```typescript
export async function getMe(incomingToken: string): Promise<User> {
  const SidecarUrl = process.env.SIDECAR_URL!;
  
  const response = await fetch(
    `${SidecarUrl}/DownstreamApi/Graph?optionsOverride.RelativePath=me`,
    {
      headers: {
        'Authorization': incomingToken
      }
    }
  );
  
  const result = await response.json();
  return JSON.parse(result.content) as User;
}
```

##### 手順 4: Microsoft.Identity.Web の依存関係を削除する

以前の手順を完了したら、プロジェクトから Microsoft.Identity.Web の NuGet パッケージを削除して、アプリケーションを整理します。

```xml
<!-- Remove these from .csproj -->
<PackageReference Include="Microsoft.Identity.Web" Version="..." />
<PackageReference Include="Microsoft.Identity.Web.MicrosoftGraph" Version="..." />
<PackageReference Include="Microsoft.Identity.Web.DownstreamApi" Version="..." />
```

それでもアプリでトークンを検証する場合は、元の認証構成を削除する必要はありません。 代わりに、検証を完全に Microsoft Entra ID Auth SDK (サイドカー) に委任できます。

```csharp
// Remove from Program.cs or Startup.cs
services.AddMicrosoftIdentityWebApiAuthentication(Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDownstreamApi("Graph", Configuration.GetSection("DownstreamApis:Graph"))
    .AddInMemoryTokenCaches();
```

##### 手順 5: テストと検証

1. **単体テスト**: SDK への HTTP 呼び出しをモックするようにテストを更新します。
2. **統合テスト**: ステージングで SDK 通信をテストします。
3. **パフォーマンス テスト**: HTTP オーバーヘッドへの影響を測定します。
4. **セキュリティ テスト**: トークンの処理とネットワーク ポリシーを検証します。

### パフォーマンスに関する考慮事項

#### SDK のオーバーヘッド

Microsoft Entra ID認証 SDK (サイドカー) では、HTTP 通信のオーバーヘッドが発生します。

| パフォーマンス係数 | インパクト | 軽減戦略 |
| --- | --- | --- |
| **Latency** | localhost 通信の要求あたり約 1 ~ 5 ミリ秒 | HTTP/2 を使用して、接続のオーバーヘッドを削減します。 |
| **Throughput** | HTTP 接続プールによって制限される | HTTP 接続を再利用するための接続プールを実装します。 |
| **メモリ** | 追加のコンテナー メモリのオーバーヘッド | 適切な SDK リソースの割り当てを確認します。 |
| **要求の効率** | 複雑な操作を行うための多重ラウンドトリップ | 可能な限り複数の操作を組み合わせるバッチ要求。 |
| **トークンのパフォーマンス** | トークン取得のオーバーヘッドの繰り返し | 最適なパフォーマンスを得るための SDK のトークン キャッシュを活用します。 |

#### 処理中のパフォーマンス

Microsoft.Identity.Web を使用すると、アプリケーションと同じプロセスで実行されるため、オーバーヘッドは最小限です。 これは、HTTP の制限なしに、マイクロ秒の待機時間と共有プロセス メモリを備えたネイティブ メソッド呼び出しを提供します。 パフォーマンスが重要な場合は、インプロセス統合が最適な選択肢です。 ただし、Microsoft Entra ID認証 SDK (サイドカー) の柔軟性と言語に依存しない設計は、多くのシナリオでのパフォーマンスのトレードオフを上回る可能性があります。

次の表は、インプロセスの使用状況と Microsoft Entra ID 認証 SDK (サイドカー) (アウトプロセス) の使用に関するいくつかのパフォーマンスとコストの比較を示しています。

### コストに関する考慮事項

| コストファクター | Microsoft.Identity.Web (In-Process) | Microsoft Entra ID 認証 SDK (サイドカー) (プロセス外) |
| --- | --- | --- |
| **計算する** | アプリケーション プロセスでの追加の CPU とメモリを最小限に抑えます | ポッドあたりの追加のコンテナー リソース。 |
| **Network** | 追加のオーバーヘッドなし | 最小限の localhost 通信。 |
| **ストレージ** | NuGet パッケージ サイズ (最大 10 MB) | コンテナー イメージ ストレージ。 |
| **管理** | 追加のオーバーヘッドなし | コンテナー オーケストレーションのオーバーヘッド。 |

#### コストの例

128 MiB/100m SDK 構成の 10 個のレプリカの場合:

| Resource | 処理中 | Microsoft Entra ID 認証 SDK (サイドカー) |
| --- | --- | --- |
| **メモリ** | 約 0 MB の追加 | 10 × 128 MiB = 1.28 GB |
| **CPU** | 約0%追加 | 10 × 100m = 1 コア |
| **ストレージ** | デプロイあたりおおよそ 10 MB | ノードあたりのコンテナー イメージ のサイズ |

### サポートとメンテナンス

| 特徴 | Microsoft。Identity.Web | Microsoft Entra ID 認証 SDK (サイドカー) |
| --- | --- | --- |
| **Updates** | NuGet パッケージの更新 | コンテナー イメージの更新 |
| **重大な変更** | パッケージのバージョニング経由で | コンテナー タグを使用する |
| **バグ修正** | コンパイル時の統合 | ランタイム コンテナーの更新 |
| **セキュリティ パッチ** | アプリケーションのリビルド | コンテナーを再デプロイする |
| **ドキュメンテーション** | 広範な.NETドキュメント | このドキュメント |
| **Community** | 大規模な.NET コミュニティ | 成長するコミュニティ |

### ハイブリッド アプローチ

同じアーキテクチャ内で両方のアプローチを組み合わせることができます。 最大限のパフォーマンスが求められる .NET サービスには Microsoft.Identity.Web を使用し、.NET 以外のサービスや、言語に依存しない認証パターンが必要な場合には Microsoft Entra ID Auth SDK（サイドカー）を使用します。 このハイブリッド戦略は、サービス エコシステム全体の一貫性と柔軟性を維持しながら、重要なパフォーマンスを最適化するのに役立ちます。

アーキテクチャの例を次に示します。

```mermaid
graph TB
    subgraph cluster["Kubernetes Cluster"]
        subgraph netpod["<b>.NET API Pod</b>"]
            netapi["<b>.NET API</b><br/>(Microsoft.Identity.Web)"]
            style netapi fill:#0078d4,stroke:#005a9e,stroke-width:2px,color:#fff
        end
        subgraph nodepod["<b>Node.js API Pod</b>"]
            nodeapi["<b>Node.js API</b>"]
            sidecar["<b>Microsoft Entra ID Auth SDK (sidecar)</b>"]
            style nodeapi fill:#68a063,stroke:#4a7c45,stroke-width:2px,color:#fff
            style sidecar fill:#f2711c,stroke:#d85e10,stroke-width:2px,color:#fff
        end
    end
    style cluster fill:#f0f0f0,stroke:#333,stroke-width:3px
    style netpod fill:#e8f4f8,stroke:#0078d4,stroke-width:2px
    style nodepod fill:#e8f4e8,stroke:#68a063,stroke-width:2px
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/configuration"} -->
## 構成リファレンス: Microsoft Entra ID Auth SDK (サイドカー) 設定

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/configuration
- Service: msal / microsoft-identity-web
- Article date: 2026-09-15
- Summary: Microsoft Entra ID認証 SDK (サイドカー) 環境変数、資格情報、ダウンストリーム API を構成するための完全なリファレンス。

このガイドでは、コンテナー化された環境でのアプリケーションのトークンの取得と管理を処理するコンテナー化認証サービスである Microsoft Entra ID Auth SDK (サイドカー) の構成オプションを提供します。 SDK は、認証ライブラリを直接埋め込むアプリケーションを必要とせずに、Microsoft Entra ID認証、代理 (OBO) トークン フロー、ダウンストリーム API 呼び出しを管理することで、ID 統合を簡素化します。

このガイドでは Kubernetes デプロイ パターンに焦点を当てていますが、SDK は、Docker、Azure Container Instances、その他のコンテナー オーケストレーション プラットフォームを含む任意のコンテナー化された環境にデプロイできます。

Azure Kubernetes Service (AKS)にデプロイする場合、開発環境を設定する場合、または運用ワークロードを構成する場合、このリファレンスでは、Microsoft Entra IDを使用してアプリケーションをセキュリティで保護するために必要な構成パターン、資格情報の種類、環境変数について説明します。

### 構成の概要

Microsoft Entra ID認証 SDK (サイドカー) は、ASP.NET Core規則に従って構成ソースを使用して構成されます。 構成値は、次のような複数の方法で指定できます。

- 環境変数 (Kubernetes に推奨)
- Entra ID構成 - `appsettings.json` ファイルがコンテナーにアタッチされているか、yaml ファイルに埋め込まれています。
- コマンドライン引数
- Azure App ConfigurationまたはKey Vault (高度なシナリオの場合)

### コア Entra ID設定

Microsoft Entra ID認証 SDK (サイドカー) デプロイでは、受信トークンを認証し、ダウンストリーム API のトークンを取得するためのコア Entra ID設定が必要です。 セキュリティで保護された認証を確保するには、次の YAML 形式の適切なクライアント資格情報 (通常は環境変数) を使用します。

#### 必要な構成

まず、SDK のコア Entra ID設定を構成して、受信トークンを認証し、ダウンストリーム API のトークンを取得します。

```yaml
env:
- name: AzureAd__Instance
  value: "https://login.microsoftonline.com/"
- name: AzureAd__TenantId
  value: "<your-tenant-id>"
- name: AzureAd__ClientId
  value: "<your-client-id>"
```

| Key | Description | 必須 | 既定値 |
| --- | --- | --- | --- |
| `AzureAd__Instance` | Microsoft Entra機関の URL | いいえ | `https://login.microsoftonline.com/` |
| `AzureAd__TenantId` | Microsoft Entra テナント ID | イエス | - |
| `AzureAd__ClientId` | アプリケーション (クライアント) ID | イエス | - |
| `AzureAd__Audience` | 受信トークンで予想される対象ユーザー | いいえ | `api://{ClientId}` |
| `AzureAd__Scopes` | 受信トークンに必要なスコープ (スペース区切り) | いいえ | - |

注

予想される対象ユーザーの値は、アプリの登録の [**要求されたAccessTokenVersion**](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest#requestedaccesstokenversion-attribute) によって異なります。

- **バージョン 2**: `{ClientId}` 値を直接使用する
- **バージョン 1** または **null**: アプリ ID URI を使用する (通常はカスタマイズしていない限り `api://{ClientId}` )

### クライアント資格情報の構成

Microsoft Entra ID認証 SDK (サイドカー) では、ダウンストリーム API のトークンを取得するときに、Microsoft Entra IDで認証するための複数のクライアント資格情報の種類がサポートされています。 デプロイ環境とセキュリティ要件に最適な資格情報の種類を選択し、選択した構成がシナリオに適していることを確認します。

資格情報の種類ごとに、さまざまなシナリオが提供されます。

- **クライアント シークレット**: 開発とテスト用の簡単なセットアップ (運用環境では推奨されません)
- **Key Vault 証明書**: 証明書管理を一元化した運用環境
- **ファイル証明書**: 証明書がファイルとしてマウントされている場合 (たとえば、Kubernetes シークレットを使用)
- **Certificate Store**: 証明書ストアを含むWindows環境
- **Workload Identity for Containers**: ファイル ベースのトークン プロジェクションでMicrosoft Entra ワークロード ID を使用する AKS に推奨
- ** VM/App Services の管理 ID**: システムまたはユーザー割り当てマネージド ID を使用したAzure 仮想マシンと App Services (コンテナー用ではない)

次の YAML 形式で 1 つ以上の資格情報ソースを構成します。

#### 環境別に資格情報を選択する

サイドカーの実行場所に基づいて資格情報を選択します。 `SignedAssertionFilePath`と`SignedAssertionFromManagedIdentity`はどちらもフェデレーション ID 資格情報 (FIC) です。 サイドカーが署名付きアサーションを取得する方法は異なります。

| Environment | `SourceType` | 注記 |
| --- | --- | --- |
| Azure Kubernetes Service (AKS) | `SignedAssertionFilePath` | Azure ワークロード ID Webhook は、トークンをプロジェクトしてローテーションします。 |
| 非Azureまたはオンプレミスの Kubernetes | `SignedAssertionFilePath` | 投影されたトークン パスを設定します。 これは、ワークロード ID フェデレーションによってサポートされます。 |
| マネージド ID を使用して VM、App Service、または Container Apps をAzureする | `SignedAssertionFromManagedIdentity` | IMDS を介してマネージド ID Azure使用します。 Azureのみ。 |
| Docker または OIDC 発行者のない任意のホスト | `KeyVault`、 `Path`、または `StoreWithThumbprint` | プラットフォームが OIDC トークンを投影できない場合は、証明書を使用します。 |
| 開発またはテスト | `ClientSecret` | 運用環境での使用は推奨されません。 |

**重要**: `SignedAssertionFromManagedIdentity` は汎用 Kubernetes 資格情報ではなく、 `SignedAssertionFilePath`のフォールバックではありません。 Azureマネージド ID とプローブを使用して、Service Fabric、App Service、IMDS などのホスティング環境Azureします。 Azure以外のホストでは、これらのいずれも検出されず、最終的に IMDS に対して要求がタイムアウトします。 サイドカーが予期せず IMDS に到達した場合は、このソースの種類を選択しました。 `SignedAssertionFilePath` を代わりに使用します。

#### クライアント シークレット

この構成では、サービス間認証にクライアント シークレットを使用してEntra ID認証を設定します。

```yaml
- name: AzureAd__ClientCredentials__0__SourceType
  value: "ClientSecret"
- name: AzureAd__ClientCredentials__0__ClientSecret
  value: "<your-client-secret>"
```

#### Key Vaultからの証明書

この構成では、Azure Key Vaultに格納されている証明書を使用して、Entra ID認証を設定します。

```yaml
- name: AzureAd__ClientCredentials__0__SourceType
  value: "KeyVault"
- name: AzureAd__ClientCredentials__0__KeyVaultUrl
  value: "https://<your-keyvault>.vault.azure.net"
- name: AzureAd__ClientCredentials__0__KeyVaultCertificateName
  value: "<certificate-name>"
```

#### ファイルからの証明書

この構成では、ファイルとして格納されている証明書を使用してEntra ID認証を設定します。

```yaml
- name: AzureAd__ClientCredentials__0__SourceType
  value: "Path"
- name: AzureAd__ClientCredentials__0__CertificateDiskPath
  value: "/path/to/certificate.pfx"
- name: AzureAd__ClientCredentials__0__CertificatePassword
  value: "<certificate-password>"
```

#### ストアからの証明書

この構成では、ローカル証明書ストアの証明書を使用してEntra ID認証を設定します。

```yaml
- name: AzureAd__ClientCredentials__0__SourceType
  value: "StoreWithThumbprint"
- name: AzureAd__ClientCredentials__0__CertificateStorePath
  value: "CurrentUser/My"
- name: AzureAd__ClientCredentials__0__CertificateThumbprint
  value: "<thumbprint>"
```

#### AKS のワークロード ID (AKS に推奨)

この構成では、AKS でMicrosoft Entra ワークロード ID を使用してEntra ID認証を設定します。 これは、Azure Workload Identity Webhook がプロジェクトを行い、トークンをローテーションするため、AKS で推奨されるアプローチです。

```yaml
- name: AzureAd__ClientCredentials__0__SourceType
  value: "SignedAssertionFilePath"
```

**注**: AKS では、サービス アカウントの注釈とポッド ラベルを使用してポッドが適切に構成されている場合、トークン ファイル パス `/var/run/secrets/azure/tokens/azure-identity-token`または環境変数は、Azure Workload Identity webhook によって自動的に投影されます。 完全なセットアップ手順については [、マネージド ID の使用](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/managed-identity) に関する記事を参照してください。

#### 非Azureまたはオンプレミスの Kubernetes のワークロード ID

エージェント ID フローは、AKS に限定されません。 オンプレミスやその他のクラウドを含むすべての Kubernetes プラットフォームでは、ワークロード ID フェデレーションで `SignedAssertionFilePath` を使用できます。 AKS の外部にはワークロード ID webhook Azureがないため、プラットフォームがマウントする投影されたサービス アカウント トークンにサイドカーをポイントします。

```yaml
- name: AzureAd__ClientCredentials__0__SourceType
  value: "SignedAssertionFilePath"
- name: AzureAd__ClientCredentials__0__SignedAssertionFileDiskPath
  value: "/var/run/secrets/tokens/sa-token"
```

サイドカーは各トークン要求でファイルを再読み込みするため、投影されたアサーションのプラットフォーム駆動型ローテーションが自動的にサポートされます。

Azure以外の Kubernetes でこの資格情報を使用するには、環境が次の前提条件を満たしている必要があります。

- Kubernetes プラットフォームは、たとえば、投影された `serviceAccountToken` ボリュームを通じて、サービス アカウント トークンをサイドカー ポッドに投影します。
- クラスターは、パブリックに到達可能な OIDC 発行者と JWKS エンドポイントを公開して、Microsoft Entraがアサーションを検証できるようにします。
- ブループリント アプリケーションでフェデレーション ID 資格情報 (FIC) が構成され、発行者とサブジェクトが投影されたトークンと一致します。

投影された OIDC トークンまたはパブリック発行者をプラットフォームで提供できない場合は、代わりに、証明書資格情報 (Key Vaultからの証明書やファイルからの証明書など) を使用します。

#### VM と App Services のマネージド ID

Virtual Machines または App Services (コンテナーではない) での従来のAzureマネージド ID のシナリオでは、`SignedAssertionFromManagedIdentity`を使用します。

```yaml
- name: AzureAd__ClientCredentials__0__SourceType
  value: "SignedAssertionFromManagedIdentity"
- name: AzureAd__ClientCredentials__0__ManagedIdentityClientId
  value: "<managed-identity-client-id>"
```

**重要**: Azure以外の環境またはオンプレミス環境では`SignedAssertionFromManagedIdentity`を使用しないでください。 IMDS を介してマネージド ID Azure使用し、マネージド ID を提供するAzureコンピューティングでのみ機能します。 Azure以外のホストでは、ホスト エンドポイントAzureプローブされ、IMDS に対してタイムアウトします。これは、SDK が IMDS にハードコーディングされているような場合があります。 AKS を含む任意の場所の Kubernetes では、 `SignedAssertionFilePath`を使用します。 詳細については、 https://aka.ms/idweb/client-credentials

#### その他のリソース

すべての資格情報構成オプションとその使用方法の詳細については、microsoft-identity-abstractions-for-dotnet リポジトリの [CredentialDescription 仕様](https://github.com/AzureAD/microsoft-identity-abstractions-for-dotnet/blob/main/docs/credentialdescription.md) を参照してください。

### 資格情報の優先順位

優先順位ベースの選択を使用して複数の資格情報を構成します。

```yaml
# First priority - Key Vault certificate
- name: AzureAd__ClientCredentials__0__SourceType
  value: "KeyVault"
- name: AzureAd__ClientCredentials__0__KeyVaultUrl
  value: "https://prod-keyvault.vault.azure.net"
- name: AzureAd__ClientCredentials__0__KeyVaultCertificateName
  value: "prod-cert"

# Second priority - Client secret (fallback)
- name: AzureAd__ClientCredentials__1__SourceType
  value: "ClientSecret"
- name: AzureAd__ClientCredentials__1__ClientSecret
  valueFrom:
    secretKeyRef:
      name: app-secrets
      key: client-secret
```

Microsoft Entra ID認証 SDK (サイドカー) は、資格情報を数値順 (0、1、2 など) で評価し、正常に認証された最初の資格情報を使用します。

### ダウンストリーム API の構成

アプリケーションが代理 (OBO) トークン フローを使用して呼び出す必要があるダウンストリーム API を構成します。 Microsoft Entra ID認証 SDK (サイドカー) は、トークンの取得を管理し、これらの API 呼び出しの認証ヘッダーを提供します。 各ダウンストリーム API には、トークンの取得と HTTP 要求の処理に一意の構成名と特定のパラメーターが必要です。

各ダウンストリーム API は、そのベース URL、必要なスコープ、および省略可能なパラメーターを使用して定義します。 SDK は、受信ユーザー トークンを使用してトークンの取得を自動的に処理し、アプリケーションの API 呼び出しに適切な承認ヘッダーを提供します。

```yaml
- name: DownstreamApis__Graph__BaseUrl
  value: "https://graph.microsoft.com/v1.0"
- name: DownstreamApis__Graph__Scopes
  value: "User.Read Mail.Read"
- name: DownstreamApis__Graph__RelativePath
  value: "/me"

- name: DownstreamApis__MyApi__BaseUrl
  value: "https://api.contoso.com"
- name: DownstreamApis__MyApi__Scopes
  value: "api://myapi/.default"
```

| キー パターン | Description | 必須 |
| --- | --- | --- |
| `DownstreamApis__<Name>__BaseUrl` | API のベース URL | イエス |
| `DownstreamApis__<Name>__Scopes` | 要求するスペース区切りのスコープ | イエス |
| `DownstreamApis__<Name>__HttpMethod` | 既定の HTTP メソッド | いいえ (GET) |
| `DownstreamApis__<Name>__RelativePath` | 既定の相対パス | いいえ |
| `DownstreamApis__<Name>__RequestAppToken` | OBO の代わりにアプリ トークンを使用する | いいえ (false) |

### トークン取得オプション

トークン取得の動作を微調整します。

```yaml
- name: DownstreamApis__Graph__AcquireTokenOptions__Tenant
  value: "<specific-tenant-id>"

- name: DownstreamApis__Graph__AcquireTokenOptions__AuthenticationScheme
  value: "Bearer"

- name: DownstreamApis__Graph__AcquireTokenOptions__CorrelationId
  value: "<correlation-id>"
```

### 送信トークン取得用の署名付き HTTP 要求 (SHR) 構成

セキュリティ強化のために署名済み HTTP 要求を有効にします。

```yaml
- name: DownstreamApis__SecureApi__AcquireTokenOptions__PopPublicKey
  value: "<base64-encoded-public-key>"

- name: DownstreamApis__SecureApi__AcquireTokenOptions__PopClaims
  value: '{"custom_claim": "value"}'
```

### ログ記録の構成

ログ 記録レベルを構成します。

```yaml
- name: Logging__LogLevel__Default
  value: "Information"
- name: Logging__LogLevel__Microsoft.Identity.Web
  value: "Debug"
- name: Logging__LogLevel__Microsoft.AspNetCore
  value: "Warning"
```

### ASP.NET Core設定

```yaml
- name: ASPNETCORE_ENVIRONMENT
  value: "Production"
- name: ASPNETCORE_URLS
  value: "http://+:5000"
```

### Per-Request 構成のオーバーライド

すべてのトークン取得エンドポイントは、構成をオーバーライドするクエリ パラメーターを受け入れます。

```bash
# Override scopes
GET /AuthorizationHeader/Graph?optionsOverride.Scopes=User.Read&optionsOverride.Scopes=Mail.Read

# Request app token instead of OBO
GET /AuthorizationHeader/Graph?optionsOverride.RequestAppToken=true

GET /AuthorizationHeaderUnauthenticated/Graph?optionsOverride.RequestAppToken=true

# Override tenant
GET /AuthorizationHeader/Graph?optionsOverride.AcquireTokenOptions.Tenant=<tenant-id>

# Override relative path
GET /DownstreamApi/Graph?optionsOverride.RelativePath=me/messages

# Enable SHR for this request
GET /AuthorizationHeader/Graph?optionsOverride.AcquireTokenOptions.PopPublicKey=<base64-key>
```

### エージェント ID のオーバーライド

要求時にエージェント ID を指定します。

```bash
# Autonomous agent
GET /AuthorizationHeader/Graph?AgentIdentity=<agent-client-id>

# Autonomous agent with specific agent user identity (by username)
GET /AuthorizationHeader/Graph?AgentIdentity=<agent-client-id>&AgentUsername=user@contoso.com

# Autonomous agent with specific agent user identity (by object ID)
GET /AuthorizationHeader/Graph?AgentIdentity=<agent-client-id>&AgentUserId=<user-object-id>
```

**重要な規則:**

- `AgentUsername` と `AgentUserId` が必要 `AgentIdentity`
- `AgentUsername` と `AgentUserId` は相互に排他的です

詳細なセマンティクスについては [、「エージェント ID」を](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/agent-identities) 参照してください。

### 完全な構成例

次に、構成とシークレットを適切に分離して SDK をデプロイする方法を示す実稼働対応の例を示します。 この例では、機密性の低い設定に Kubernetes ConfigMaps を使用して複数のダウンストリーム API を構成し、資格情報をシークレットに安全に格納し、環境固有の構成を適用してセキュリティで保護されたデプロイを行う方法を示します。

このパターンは、構成データを機密性の高い資格情報から分離し、セキュリティを維持しながらさまざまな環境を効果的に管理できるようにすることで、Kubernetes のベスト プラクティスに従います。

#### Kubernetes ConfigMap

ConfigMap には、Entra ID設定、ダウンストリーム API、ログ レベルなど、SDK の機密性の高い構成設定が格納されます。

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: sidecar-config
data:
  ASPNETCORE_ENVIRONMENT: "Production"
  ASPNETCORE_URLS: "http://+:5000"
  
  AzureAd__Instance: "https://login.microsoftonline.com/"
  AzureAd__TenantId: "common"
  AzureAd__ClientId: "your-app-client-id"
  AzureAd__Scopes: "access_as_user"
  
  DownstreamApis__Graph__BaseUrl: "https://graph.microsoft.com/v1.0"
  DownstreamApis__Graph__Scopes: "User.Read Mail.Read"
  
  DownstreamApis__MyApi__BaseUrl: "https://api.contoso.com"
  DownstreamApis__MyApi__Scopes: "api://myapi/.default"
  
  Logging__LogLevel__Default: "Information"
  Logging__LogLevel__Microsoft.Identity.Web: "Debug"
```

#### Kubernetes シークレット

シークレットには、クライアント シークレットなどの機密性の高い資格情報が ConfigMap とは別に格納されます。

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: sidecar-secrets
type: Opaque
stringData:
  AzureAd__ClientCredentials__0__ClientSecret: "your-client-secret"
```

#### ConfigMap とシークレットを使用したデプロイ

Deployment によって ConfigMap とシークレットの両方が SDK コンテナーにマウントされ、構成と資格情報が適切に分離されます。

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: myapp
spec:
  template:
    spec:
      containers:
      - name: sidecar
        image: mcr.microsoft.com/entra-sdk/auth-sidecar:1.0.0
        envFrom:
        - configMapRef:
            name: sidecar-config
        - secretRef:
            name: sidecar-secrets
```

### 環境固有の構成

環境固有の設定を構成して、デプロイ環境のセキュリティ、ログ記録、テナントの分離を調整します。 開発効率、ステージング検証、運用のセキュリティ要件のバランスを取るために、環境ごとに異なる構成アプローチが必要です。

#### 発達

```yaml
- name: ASPNETCORE_ENVIRONMENT
  value: "Development"
- name: Logging__LogLevel__Default
  value: "Debug"
- name: AzureAd__TenantId
  value: "<dev-tenant-id>"
```

#### Staging

```yaml
- name: ASPNETCORE_ENVIRONMENT
  value: "Staging"
- name: Logging__LogLevel__Default
  value: "Information"
- name: AzureAd__TenantId
  value: "<staging-tenant-id>"
```

#### 生産

```yaml
- name: ASPNETCORE_ENVIRONMENT
  value: "Production"
- name: Logging__LogLevel__Default
  value: "Warning"
- name: Logging__LogLevel__Microsoft.Identity.Web
  value: "Information"
- name: AzureAd__TenantId
  value: "<prod-tenant-id>"
- name: ApplicationInsights__ConnectionString
  value: "<app-insights-connection>"
```

### Validation

Microsoft Entra ID認証 SDK (サイドカー) は起動時に構成を検証し、次のエラーをログに記録します。

- 必要な設定がない (`TenantId`、 `ClientId`)
- 無効な資格情報の構成
- 形式が正しくないダウンストリーム API 定義
- 無効な URL またはスコープ形式

検証メッセージのコンテナー ログを確認します。

```bash
kubectl logs <pod-name> -c sidecar
```

### 資格情報のトラブルシューティング

#### 要求が予期せず IMDS またはタイムアウトに達する

**現象**: サイドカーがハングしたり、ダウンストリーム トークンを取得したりタイムアウトしたりすると、Azure以外のホストでも IMDS エンドポイント (`169.254.169.254`) への要求がログに表示されます。

**原因**: 資格情報は `SignedAssertionFromManagedIdentity`として構成されています。 そのソースの種類は、ホスト環境と IMDS Azure意図的にプローブします。これは、Azureの外部には存在しません。 これは構成の選択であり、 `SignedAssertionFilePath`からのフォールバックではありません。

**解決方法**:

1. 有効な`SourceType`が`SignedAssertionFromManagedIdentity`ではなく`SignedAssertionFilePath`されていることを確認します。
2. 環境変数または ConfigMap が再導入 `SignedAssertionFromManagedIdentity`オーバーライドされていないことを確認します。
3. `SignedAssertionFileDiskPath`が、サイドカー コンテナーにマウントされている投影されたトークンを指していることを確認します。
4. Azure以外の Kubernetes では、クラスターの OIDC 発行者と JWKS にパブリックに到達可能であり、一致する FIC がブループリント アプリケーションに存在することを確認します。

永続的な問題を報告する場合は、1 つの失敗した要求からサイドカーのバージョン、有効なランタイム構成、およびコンテナー ログをキャプチャします。

### ベスト プラクティス

1. **資格情報のシークレットの使用**: クライアント シークレットと証明書を Kubernetes シークレットまたはAzure Key Vaultに格納します。 関連項目 https://aka.ms/msidweb/client-credentials
2. **環境ごとに個別の構成**: ConfigMaps を使用して環境固有の設定を管理する
3. **適切なログ記録を有効にする**: 開発中はデバッグ ログを使用し、運用環境では情報/警告を使用する
4. **正常性チェックの構成**: 正常性チェック エンドポイントが正しく構成されていることを確認する
5. **コンテナーのワークロード ID を使用する**: コンテナー化されたデプロイ (AKS) の場合は、セキュリティ強化のためにクライアント シークレットよりも `SignedAssertionFilePath` を使用したMicrosoft Entra ワークロード ID を優先します
6. ** VM/App Services のマネージド ID の使用**: Azure VM と App Services の場合は、システム割り当てマネージド ID またはユーザー割り当てマネージド ID を使用します
7. **デプロイ時に検証**する: 運用環境のデプロイ前にステージングで構成をテストする
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/endpoints"} -->
## エンドポイント リファレンス: Microsoft Entra ID Auth SDK (サイドカー) HTTP API

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/endpoints
- Service: msal / microsoft-identity-web
- Article date: 2026-09-15
- Summary: 要求/応答形式やエラー処理など、すべての Microsoft Entra ID Auth SDK (サイドカー) HTTP エンドポイントの完全なリファレンス。

このドキュメントでは、Microsoft Entra ID認証 SDK (サイドカー) によって公開される HTTP エンドポイントの完全なリファレンスを提供します。

### API 仕様

**OpenAPI 仕様**: `/openapi/v1.json` (開発環境) およびリポジトリで使用できます: https://github.com/AzureAD/microsoft-identity-web/blob/master/src/Microsoft.Identity.Web.Sidecar/OpenAPI/Microsoft.Identity.Web.Sidecar.json

これは次の目的で使用されます。

- クライアント コードを生成する
- 要求を検証する
- 使用可能なエンドポイントを検出する

### エンドポイントの概要

| エンドポイント | メソッド | 目的 | 認証が必要 |
| --- | --- | --- | --- |
| `/Validate` | GET | 受信ベアラー トークンまたはアプリ専用 PoP 署名済み HTTP 要求を検証し、要求を返す | イエス |
| `/AuthorizationHeader/{serviceName}` | GET | 受信トークン (存在する場合) を検証し、ダウンストリーム API の承認ヘッダーを取得する | イエス |
| `/AuthorizationHeaderUnauthenticated/{serviceName}` | GET | 受信ユーザー トークンなしで承認ヘッダー (アプリまたはエージェント ID) を取得する | イエス |
| `/DownstreamApi/{serviceName}` | GET、POST、PUT、PATCH、DELETE | 受信トークン (存在する場合) を検証し、自動トークン取得を使用してダウンストリーム API を呼び出す | イエス |
| `/DownstreamApiUnauthenticated/{serviceName}` | GET、POST、PUT、PATCH、DELETE | ダウンストリーム API を呼び出す (アプリまたはエージェント ID のみ) | イエス |
| `/healthz` | GET | 正常性プローブ (liveness/readiness) | いいえ |
| `/openapi/v1.json` | GET | OpenAPI 3.0 ドキュメント | いいえ (開発のみ) |

### Authentication

ベアラーは、認証されたエンドポイントの既定の認証スキームのままです。 `/Validate` エンドポイントは、アプリ専用の署名付き HTTP 要求 (SHR) 資格情報の`PoP`スキームも受け入れます。 認証されていないと明示的にマークされている場合を除き、他の認証済みエンドポイントには Bearer が必要です。

```http
GET /AuthorizationHeader/Graph
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
```

トークンは、テナント、対象ユーザー、発行者、スコープを含む、構成されたMicrosoft Entra ID設定に対して検証されます (有効になっている場合)。 PoP 要求の場合、サイドカーは、同じテナント、対象ユーザー、発行者、署名キーの構成に対して SHR 署名とその埋め込みアクセス トークンを検証します。

### `/Validate`

受信ベアラー トークンまたはアプリ専用の SHR PoP 資格情報を検証し、検証済みのトークンとその要求を返します。

#### リクエスト

ベアラー要求:

```http
GET /Validate HTTP/1.1
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
```

PoP 要求:

```http
GET /Validate HTTP/1.1
Authorization: PoP <signed-http-request>
original-method: GET
original-uri: https://api.contoso.com/data
```

PoP の場合は、 `original-method` と `original-uri` が必要です。 SHR 資格情報がサインオンされた元の要求のメソッドと絶対 URI を含める必要があります。 サイドカーはこれらの値を使用して要求バインディングを検証します。 `/Validate` 要求自体が署名されたリソース要求ではありません。

#### 成功した応答 (200)

```json
{
  "protocol": "Bearer",
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "claims": {
    "aud": "api://your-api-id",
    "iss": "https://sts.windows.net/tenant-id/",
    "iat": 1234567890,
    "nbf": 1234567890,
    "exp": 1234571490,
    "acr": "1",
    "appid": "client-id",
    "appidacr": "1",
    "idp": "https://sts.windows.net/tenant-id/",
    "oid": "user-object-id",
    "tid": "tenant-id",
    "scp": "access_as_user",
    "sub": "subject",
    "ver": "1.0"
  }
}
```

`protocol`値はベアラー要求に対して`Bearer`され、PoP 要求の`PoP`されます。 PoP の場合、 `token` には、署名された HTTP 要求に埋め込まれた検証済みアクセス トークンが含まれます。 返される要求は、アクセス トークンのバージョンとテナントの構成によって異なります。

Important

受信 PoP 検証では、アプリ専用のクライアント資格情報アクセス トークンがサポートされます。 委任されたトークンまたはユーザー トークン、OBO またはアクター トークン フロー、mTLS PoP、または PFT/CDT over-PoP はサポートされていません。 `AzureAd__Scopes` これらのトークンには `scp` 要求が含まれていないため、アプリ専用の PoP 要求には適用されません。 アプリケーションは、そのロール、アプリケーションのアクセス許可、またはその他の信頼された要求を使用して、返されたアプリ ID を承認する必要があります。

#### エラーの例

不足している承認資格情報は、エンドポイントを実行する前に拒否されます。

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Bearer
```

無効なベアラー トークンは、ベアラー チャレンジを返します。

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Bearer error="invalid_token"
```

失敗した PoP 要求には、次のチャレンジが含まれます。 `/Validate`は両方の認証スキームを受け入れるため、応答にはベアラー チャレンジを含めることもできます。

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: PoP error="invalid_token"
```

### `/AuthorizationHeader/{serviceName}`

構成されたダウンストリーム API のアクセス トークンを取得し、承認ヘッダー値として返します。 ユーザー ベアラー トークンが受信で提供されている場合は、OBO (委任) が使用されます。それ以外の場合は、アプリ コンテキスト パターンが適用されます (有効な場合)。

#### Path パラメーター

- `serviceName` – 構成内のダウンストリーム API の名前

#### クエリ パラメーター

##### 標準のオーバーライド

| パラメーター | タイプ | Description | Example |
| --- | --- | --- | --- |
| `optionsOverride.Scopes` | string[] | 構成されたスコープをオーバーライドする (繰り返し可能) | `?optionsOverride.Scopes=User.Read&optionsOverride.Scopes=Mail.Read` |
| `optionsOverride.RequestAppToken` | ブーリアン | アプリ専用トークンを強制する (OBO をスキップする) | `?optionsOverride.RequestAppToken=true` |
| `optionsOverride.AcquireTokenOptions.Tenant` | 文字列 | テナント ID をオーバーライドする | `?optionsOverride.AcquireTokenOptions.Tenant=tenant-guid` |
| `optionsOverride.AcquireTokenOptions.PopPublicKey` | 文字列 | PoP/SHR (base64 公開キー) を有効にする | `?optionsOverride.AcquireTokenOptions.PopPublicKey=base64key` |
| `optionsOverride.AcquireTokenOptions.PopClaims` | 文字列 | 追加の PoP 要求 (JSON) | `?optionsOverride.AcquireTokenOptions.PopClaims={"nonce":"abc"}` |

##### エージェント ID

| パラメーター | タイプ | Description | Example |
| --- | --- | --- | --- |
| `AgentIdentity` | 文字列 | エージェント アプリ (クライアント) ID | `?AgentIdentity=11111111-2222-3333-4444-555555555555` |
| `AgentUsername` | 文字列 | ユーザー プリンシパル名 (委任されたエージェント) | `?AgentIdentity=<id>&AgentUsername=user@contoso.com` |
| `AgentUserId` | 文字列 | ユーザー オブジェクト ID (委任されたエージェント) | `?AgentIdentity=<id>&AgentUserId=aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee` |

準則：

- `AgentUsername`または`AgentUserId``AgentIdentity` (ユーザー エージェント) が必要です。
- `AgentUsername` と `AgentUserId` は相互に排他的です。
- `AgentIdentity` alone = 自律エージェント。
- `AgentIdentity` + ユーザー受信トークン = 委任されたエージェント。

#### 例示

基本的な要求:

```http
GET /AuthorizationHeader/Graph HTTP/1.1
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
```

```http
GET /AuthorizationHeader/Graph?optionsOverride.RequestAppToken=true HTTP/1.1
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
```

```http
GET /AuthorizationHeader/Graph?AgentIdentity=agent-id HTTP/1.1
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
```

#### [応答]

```json
{
  "authorizationHeader": "Bearer eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

PoP/SHR 応答:

```json
{
  "authorizationHeader": "PoP eyJ0eXAiOiJhdCtqd3QiLCJhbGc..."
}
```

### `/AuthorizationHeaderUnauthenticated/{serviceName}`

`/AuthorizationHeader/{serviceName}`と同じ動作とパラメーターですが、受信ユーザー トークンは必要ありません。 ユーザー コンテキストなしでアプリ専用または自律/エージェント ID を取得するために使用されます。 ユーザー トークンを検証するオーバーヘッドを回避します。

#### リクエスト

```http
GET /AuthorizationHeaderUnauthenticated/Graph HTTP/1.1
```

#### [応答]

```json
{
  "authorizationHeader": "Bearer eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### `/DownstreamApi/{serviceName}`

アクセス トークンを取得し、ダウンストリーム API への HTTP 要求を実行します。 ダウンストリーム応答から状態コード、ヘッダー、および本文を返します。 ユーザー OBO、アプリ専用、またはエージェント ID パターンをサポートします。

#### Path パラメーター

- `serviceName` – ダウンストリーム API 名を構成しました。

#### 追加のクエリ パラメーター ( `/AuthorizationHeader` パラメーターに加えて)

| パラメーター | タイプ | Description | Example |
| --- | --- | --- | --- |
| `optionsOverride.HttpMethod` | 文字列 | HTTP メソッドをオーバーライドする | `?optionsOverride.HttpMethod=POST` |
| `optionsOverride.RelativePath` | 文字列 | 構成された BaseUrl への相対パスの追加 | `?optionsOverride.RelativePath=me/messages` |
| `optionsOverride.CustomHeader.<Name>` | 文字列 | カスタム ヘッダーを追加する | `?optionsOverride.CustomHeader.X-Custom=value` |

#### 要求本文の転送

本文は変更されずに渡されます。

```http
POST /DownstreamApi/Graph?optionsOverride.RelativePath=me/messages HTTP/1.1
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
Content-Type: application/json
```

```json
{ 
  "subject": "Hello", 
   "body": { "contentType": "Text", "content": "Hello world" } 
}
```

#### [応答]

```json
{
  "statusCode": 200,
  "headers": {
    "content-type": "application/json"
  },
  "content": "{\"@odata.context\":\"...\",\"displayName\":\"...\"}"
}
```

エラーは、 `/AuthorizationHeader` とダウンストリーム API エラー状態コードを反映します。

### `/DownstreamApiUnauthenticated/{serviceName}`

`/DownstreamApi/{serviceName}`と同じですが、受信ユーザー トークンは検証されません。 アプリ専用または自律的なエージェント操作に使用します。

### /healthz

基本的な正常性プローブ エンドポイント。

#### [応答]

**正常 (200):**

```http
HTTP/1.1 200 OK
```

**異常 (503):**

```http
HTTP/1.1 503 Service Unavailable
```

### `/openapi/v1.json`

OpenAPI 3.0 仕様を返します (開発環境のみ)。 次の用途に使用します。

- クライアント コードを生成する
- 要求を検証する
- エンドポイントの検出

### 一般的なエラー パターン

#### 不適切な要求 (400)

サービス名がありません:

```json
// 400 Bad Request - Missing service name
{ "type": "https://tools.ietf.org/html/rfc7231#section-6.5.1", "title": "Bad Request", "status": 400, "detail": "Service name is required" }

// 400 Bad Request - Invalid agent combination
{ "type": "https://tools.ietf.org/html/rfc7231#section-6.5.1", "title": "Bad Request", "status": 400, "detail": "AgentUsername and AgentUserId are mutually exclusive" }

// 401 Unauthorized - Invalid token
{ "type": "https://tools.ietf.org/html/rfc7231#section-6.5.1", "title": "Unauthorized", "status": 401 }

// 403 Forbidden - Missing scope
{ "type": "https://tools.ietf.org/html/rfc7231#section-6.5.3", "title": "Forbidden", "status": 403, "detail": "The scope 'access_as_user' is required" }

// 404 Not Found - Service not configured
{ "type": "https://tools.ietf.org/html/rfc7231#section-6.5.4", "title": "Not Found", "status": 404, "detail": "Downstream API 'UnknownService' not configured" }

// 500 Internal Server Error - Token acquisition failure
{ "type": "https://tools.ietf.org/html/rfc7231#section-6.6.1", "title": "Internal Server Error", "status": 500, "detail": "Failed to acquire token for downstream API" }
```

#### MSAL エラーの例

```json
{ "type": "https://tools.ietf.org/html/rfc7231#section-6.6.1", "title": "Internal Server Error", "status": 500, "detail": "MSAL.NetCore.invalid_grant: AADSTS50076: Due to a configuration change ...", "extensions": { "errorCode": "invalid_grant", "correlationId": "..." } }
```

### 完全なオーバーライド リファレンス

```text
optionsOverride.Scopes=<scope>     # Repeatable
optionsOverride.RequestAppToken=<true|false>
optionsOverride.BaseUrl=<url>
optionsOverride.RelativePath=<path>
optionsOverride.HttpMethod=<method>
optionsOverride.AcquireTokenOptions.Tenant=<tenant-id>
optionsOverride.AcquireTokenOptions.AuthenticationScheme=<scheme>
optionsOverride.AcquireTokenOptions.CorrelationId=<guid>
optionsOverride.AcquireTokenOptions.PopPublicKey=<base64-key>
optionsOverride.AcquireTokenOptions.PopClaims=<json>
optionsOverride.CustomHeader.<Name>=<value>

AgentIdentity=<agent-client-id>
AgentUsername=<user-upn>            # Requires AgentIdentity
AgentUserId=<user-object-id>        # Requires AgentIdentity
```

#### オーバーライドの例

**スコープをオーバーライドします**。

```http
GET /AuthorizationHeader/Graph?optionsOverride.Scopes=User.Read&optionsOverride.Scopes=Mail.Read HTTP/1.1
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
```

### レート制限

Microsoft Entra ID認証 SDK (サイドカー) 自体では、レート制限は課されません。 有効な制限は次のとおりです。

1. Microsoft Entra ID トークン サービスの調整 (SDK がトークンをキャッシュする場合は発生しません)
2. ダウンストリーム API の制限
3. トークン キャッシュの効率 (取得量を削減)

### ベスト プラクティス

1. アドホック オーバーライドよりも構成を優先します。
2. サービス名は静的および宣言型のままにします。
3. 一時的な障害 (HTTP 500/503) の再試行ポリシーを実装します。
4. 呼び出す前にエージェント パラメーターを検証します。
5. サービス間でトレースするためのログ関連付け ID。
6. トークン取得の待機時間とエラー率を監視します。
7. オーケストレーション プラットフォームで正常性プローブを使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/faq"} -->
## Microsoft Entra ID認証 SDK (サイドカー) についてよく寄せられる質問

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/faq
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft Entra ID認証 SDK (サイドカー) に関する一般的な質問への回答。

### 一般的な質問

#### Microsoft Entra ID認証 SDK (サイドカー) とは

Microsoft Entra ID認証 SDK (サイドカー) は、トークンの取得、検証、および安全なダウンストリーム API 呼び出しを処理するコンテナー化された Web サービスです。 アプリケーションと共にコンパニオン コンテナーとして実行されるため、ID ロジックを専用サービスにオフロードできます。 SDK で ID 操作を一元化することで、各サービスに複雑なトークン管理ロジックを埋め込む必要がなくなり、コードの重複と潜在的なセキュリティの脆弱性が軽減されます。

#### Microsoftの代わりにMicrosoft Entra ID認証 SDK (サイドカー) を使用する理由。Identity.Web?

| 特徴 | Microsoft。Identity.Web | Microsoft Entra ID Auth SDK (サイドカー) |
| --- | --- | --- |
| **言語サポート** | C# / .NETのみ | 任意の言語 (HTTP) |
| **Deployment** | インプロセス ライブラリ | 個別のコンテナー |
| **トークンの取得** | 直接 MSAL.NET | HTTP API 経由 |
| **トークン キャッシュ** | メモリ内、分散 | メモリ内、分散 |
| **OBO フロー** | ネイティブ サポート | HTTP エンドポイント経由 |
| **クライアント資格情報** | ネイティブ サポート | HTTP エンドポイント経由 |
| **マネージド ID** | 直接サポート | 直接サポート |
| **エージェント ID** | 拡張機能を使用する | クエリ パラメーター |
| **トークンの検証** | ミドルウェア | /Validate endpoint |
| **ダウンストリーム API** | IDownstreamApi | /DownstreamApi エンドポイント |
| **Microsoft Graph** | Graph SDK の統合 | DownstreamApi 経由 |
| **パフォーマンス** | インプロセス (最速) | HTTP オーバーヘッド |
| **Configuration** | `appsettings.json` とコード | `appsettings.json` 環境変数と環境変数 |
| **デバッグ** | 標準.NETデバッグ | コンテナーのデバッグ |
| **ホット リロード** | .NET ホット リロード (ホットリロード機能) | コンテナーの再起動 |
| **パッケージの更新** | NuGet パッケージ | コンテナー イメージ |
| **ライセンス** | MIT | MIT |

詳細なガイダンスについては、 [比較ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/comparison) を参照してください。

#### Microsoft Entra ID認証 SDK (サイドカー) は運用環境に対応していますか?

はい。SDK は運用環境の準備ができています。 最新のリリースの状態と運用環境の準備のガイドラインについては、[GitHub リリース](https://github.com/AzureAD/microsoft-identity-web/releases)を参照してください。

#### コンテナー イメージは使用できますか?

はい - 使用可能なイメージとバージョン タグについては [、インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation#container-image) を参照してください。

#### Kubernetes の外部で SDK を実行できますか?

はい - Docker Compose またはその他のコンテナー環境 (Docker Compose、Azure Container Instances、AWS ECS/Fargate、スタンドアロン Docker) で SDK を実行する手順については、[>インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation#docker-compose) を参照してください。

#### SDK はどのネットワーク ポートを使用しますか?

既定のポート: `5000` (構成可能)

SDK にはアプリケーション コンテナーからのみアクセスでき、外部に公開されることはありません。

### デプロイメント

デプロイ オプション、リソース要件、Docker Compose や Kubernetes などのコンテナー プラットフォームとの統合について説明します。

#### リソースの要件は何ですか?

詳細なリソース要件については、 [インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation#resource-requirements) を参照してください。

#### Docker compose で SDK を使用できますか?

はい - Docker Compose の例の [インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation#docker-compose) を参照してください。

#### マネージド ID を使用して AKS にデプロイする方法

はい - マネージド ID を使用した Azure Kubernetes Service (AKS) の のインストール ガイド セクションに従います。

### コンフィギュレーション

デプロイ要件に合わせて、資格情報、ダウンストリーム API、要求オーバーライドなどの SDK 設定を構成します。

#### 構成参照は利用できますか?

はい - 詳細な構成オプションについては、 [構成リファレンスを参照](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/configuration#required-configuration) してください。

#### クライアント シークレットまたは証明書を使用する必要がありますか?

クライアント シークレットよりも**証明書を優先**する:

- セキュリティの強化
- 回転が簡単
- Microsoftのおすすめ

**Best**: Azureでマネージド ID を使用します (資格情報は必要ありません)

ガイダンスについては、「 [セキュリティのベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/security) 」を参照してください。

#### 複数のダウンストリーム API を構成できますか?

Yes. それぞれに独自のセクションを構成します。

```yaml
DownstreamApis__Graph__BaseUrl: "https://graph.microsoft.com/v1.0"
DownstreamApis__Graph__Scopes: "User.Read"

DownstreamApis__MyApi__BaseUrl: "https://api.contoso.com"
DownstreamApis__MyApi__Scopes: "api://myapi/.default"
```

#### 要求ごとに構成をオーバーライドする方法

エンドポイントでクエリ パラメーターを使用する:

```bash
# Override scopes
GET /AuthorizationHeader/Graph?optionsOverride.Scopes=User.Read

# Request app token instead of OBO
GET /AuthorizationHeader/Graph?optionsOverride.RequestAppToken=true

# Override relative path
GET /DownstreamApi/Graph?optionsOverride.RelativePath=me/messages
```

すべてのオプションについては、「 [構成リファレンス」を参照](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/configuration) してください。

### エージェントのアイデンティティ

エージェント ID を使用すると、エージェント アプリケーションが適切なコンテキスト分離とスコープを使用して、自律的に、またはユーザーの代わりに動作できるシナリオが可能になります。

#### エージェント ID とは

エージェント ID を使用すると、エージェント アプリケーションが次のいずれかの動作をするシナリオが有効になります。

- **自律的 -** 独自のアプリケーション コンテキストで
- **対話型** - 呼び出したユーザーに代わって

包括的なドキュメントについては [、エージェント ID](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/agent-identities) を参照してください。

#### 自律エージェント モードを使用する必要があるタイミング

自律エージェント モードは、次の場合に使用します。

- ユーザー コンテキストを使用しないバッチ処理
- バックグラウンド タスク
- システム間操作
- スケジュールされたジョブ

例:

```bash
GET /AuthorizationHeader/Graph?AgentIdentity=<agent-client-id>
```

#### 対話型エージェント モードを使用する必要があるタイミング

次の場合は、委任されたエージェント モードを使用します。

- 対話型エージェント アプリケーション
- ユーザーに代わって動作する AI アシスタント
- ユーザー スコープの自動化
- カスタマイズされたワークフロー

例:

```bash
GET /AuthorizationHeader/Graph?AgentIdentity=<agent-client-id>&AgentUsername=user@contoso.com
```

#### AgentIdentity なしで AgentUsername を使用できないのはなぜですか?

`AgentUsername` は、エージェントが代理で操作するユーザーを指定する修飾子です。 使用するエージェント コンテキストを指定するには、 `AgentIdentity` が必要です。 `AgentIdentity`しないと、パラメーターには意味がありません。

#### AgentUsername と AgentUserId が相互に排他的なのはなぜですか?

同じユーザーを識別するには、次の 2 つの方法があります。

- `AgentUsername` - ユーザー プリンシパル名 (UPN)
- `AgentUserId` - オブジェクト ID (OID)

両方を許可すると、あいまいさが生じします。 シナリオに合ったものを選択します。

- ユーザーの UPN がある場合に `AgentUsername` を使用する
- ユーザーのオブジェクト ID がある場合に `AgentUserId` を使用する

### API の使用

SDK では、認証されたフローと認証されていないフローの両方をサポートする、トークンの取得、検証、およびダウンストリーム API 呼び出し用の HTTP エンドポイントがいくつか公開されています。

#### SDK で公開されているエンドポイントは何ですか?

- `/Validate` - トークンを検証し、要求を返す
- `/AuthorizationHeader/{serviceName}` - トークンを使用して承認ヘッダーを取得する
- `/AuthorizationHeaderUnauthenticated/{serviceName}` - 受信ユーザー トークンなしでトークンを取得する
- `/DownstreamApi/{serviceName}` - ダウンストリーム API を直接呼び出す
- `/DownstreamApiUnauthenticated/{serviceName}` - 受信ユーザー トークンを使用せずにダウンストリーム API を呼び出す
- `/healthz` - 正常性プローブ

詳細については、「 [エンドポイント リファレンス」](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/endpoints) を参照してください。

#### 認証されたエンドポイントと認証されていないエンドポイントの違いは何ですか?

**認証済み**: `Authorization` ヘッダーにベアラー トークンを要求する (OBO フローの場合) **認証されていない**: 受信トークンを検証しない (アプリ専用またはエージェントのシナリオの場合)

#### ユーザー トークンを検証する方法

```bash
GET /Validate
Authorization: Bearer <user-token>
```

応答には、トークンからのすべての要求が含まれます。

#### ダウンストリーム API のアクセス トークンを取得するにはどうすればよいですか?

```bash
GET /AuthorizationHeader/Graph
Authorization: Bearer <user-token>
```

応答には、ダウンストリーム API で使用できる承認ヘッダーが含まれます。

#### 要求ごとに HTTP メソッドまたはパスをオーバーライドできますか?

はい。クエリ パラメーターを使用します。

```bash
# Override method
GET /DownstreamApi/Graph?optionsOverride.HttpMethod=POST

# Override path
GET /DownstreamApi/Graph?optionsOverride.RelativePath=me/messages
```

### トークンのキャッシュ

SDK は、パフォーマンスを最適化し、冗長なトークン取得要求を減らすために、トークンをメモリに自動的にキャッシュします。

#### SDK はトークンをキャッシュしますか?

はい - SDK は既定でメモリにトークンをキャッシュします。

#### トークンはどのくらいの期間キャッシュされますか?

トークンは有効期限が近くまでキャッシュされ、自動的に更新されます。 正確な期間は、トークンの有効期間 (通常、Entra ID トークンの場合は 1 時間) によって異なります。

#### キャッシュを無効にすることはできますか?

トークン キャッシュは自動で最適化されています。 現在、無効にするオプションはありません。

#### トークン キャッシュは SDK インスタンス間で共有されますか?

いいえ - 各 SDK インスタンスは、独自のメモリ内キャッシュを維持します。 高可用性デプロイでは、各ポッドには独立したキャッシュがあります。

### セキュリティ

セキュリティで保護された SDK デプロイは、マネージド ID の使用、ネットワークの分離、適切な資格情報の処理など、Microsoft Entra ID とデータ保護のベスト プラクティスに従います。

#### SDK を実行しても安全ですか?

はい - [セキュリティのベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/security#is-it-safe-to-run-the-sdk) については、セキュリティのベスト プラクティスを参照してください。

#### SDK を外部で公開する必要がありますか?

**なし** - SDK には、アプリケーション コンテナーからのみアクセスできます。 セキュリティのベスト プラクティスの詳細については、「 [セキュリティのベスト プラクティス」](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/security)を参照してください。

#### SDK をセキュリティで保護する方法

包括的なガイダンスについては、「 [セキュリティのベスト プラクティス」](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/security#best-practices-checklist) を参照してください。

#### どのような資格情報を使用する必要がありますか?

基本設定の順序:

1. **管理 ID** (Azure) - 最も安全、資格情報なし
2. **証明書** - セキュリティで保護され、ローテーション可能
3. **クライアント シークレット** - あまり優先されません。セキュリティで保護されたコンテナーに保持する

#### SDK のコンプライアンスが認定されていますか?

[GitHub リポジトリ](https://github.com/AzureAD/microsoft-identity-web)で現在のコンプライアンス情報を確認します。

### Performance

SDK のパフォーマンスは、トークン キャッシュの有効性とネットワークラウンドトリップ待機時間に依存し、キャッシュされたトークンの一般的な応答時間は 10 から 50 ミリ秒です。

#### SDK を使用した場合のパフォーマンスへの影響は何ですか?

一般的な HTTP ラウンド トリップ: 10 ~ 50 ミリ秒

トークン キャッシュにより、取得の繰り返しが最小限に抑えられます。 最初の要求は低速 (トークンの取得) であり、後続の要求ではキャッシュされたトークンが使用されます。

#### SDK のパフォーマンスはインプロセス ライブラリとどのように比較されますか?

インプロセス ライブラリの方が高速ですが (ネットワークラウンドトリップはありません)、SDK では次の機能が提供されます。

- 言語に依存しないアクセス
- 一元化された構成
- サービス間の共有トークン キャッシュ
- 簡素化スケーリング

詳細については、 [比較ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/comparison) を参照してください。

#### SDK を水平方向にスケーリングできますか?

Yes. Kubernetes Deployment を使用して複数の SDK レプリカをデプロイします。 各ポッドは、独立したトークン キャッシュを維持します。

### Migration

Microsoftからの移動。IDENTITy.Web to the SDK には、複数言語のサポート、一元化された構成、サービス間の簡素化されたスケーリングの利点があります。

#### Microsoftから移行することはできますか。Microsoft Entra ID Auth SDK (サイドカー) への Identity.Web?

はい - 移行の詳細な手順については、 [比較ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/comparison#migration-guidance) を参照してください

### Support

公式チャネルを使用して、問題に関するヘルプを表示したり、追加のドキュメントを見つけたり、コミュニティ リソースにアクセスしたりできます。

#### バグを報告する場所

Entra ID テンプレートを使用して、[GitHub リポジトリ](https://github.com/AzureAD/microsoft-identity-web/issues)に関する問題を報告します。

### トラブルシューティング

SDK で問題が発生した場合は、トラブルシューティング ガイドの診断手順、一般的な問題、および解決策に関する包括的な [トラブルシューティング ガイドを](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/troubleshooting)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/installation"} -->
## インストール ガイド: Microsoft Entra ID Auth SDK (サイドカー) をデプロイする

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Kubernetes、Docker、および Azure 環境で Microsoft Entra ID Auth SDK (サイドカー) コンテナーを取得してデプロイする手順。

Microsoft Entra ID認証 SDK (サイドカー) は、アプリケーションのセキュリティで保護されたトークンの取得を効率化する、すぐにデプロイできるコンテナー化された認証サービスです。 このインストール ガイドでは、Kubernetes、Docker、および Azure 環境に SDK コンテナーをデプロイする手順について説明します。これにより、アプリケーション コードに機密性の高い資格情報を直接埋め込む必要がなくなります。

### [前提条件]

- [Microsoft Artifact Registry](https://mcr.microsoft.com/)へのアクセス
- コンテナー ランタイム (Docker、Kubernetes、またはコンテナー サービス)
- [Microsoft Entra 管理センター](https://entra.microsoft.com)で、この組織ディレクトリ内のアカウントのみに構成された新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/quickstart-webapp) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- アプリケーションの資格情報:
    - セキュリティで保護されたクライアント シークレットまたは証明書 (例: Azure Key Vault)
- Azureデプロイの場合: [Azure CLI](https://learn.microsoft.com/ja-jp/cli/azure/install-azure-cli)または[Azure ポータルへのアクセス](https://portal.azure.com/)

### コンテナー イメージ

Microsoft Entra ID認証 SDK (サイドカー) は、成果物レジストリからコンテナー イメージとして配布されます

```text
mcr.microsoft.com/entra-sdk/auth-sidecar
```

Note

受信 SHR PoP 検証には、サイドカー バージョン `1.1.2-preview` 以降が必要です。

### デプロイ パターン

Microsoft Entra ID認証 SDK (サイドカー) は、アプリケーションと共にコンパニオン コンテナーとして実行するように設計されています。 これにより、アプリケーションは HTTP 呼び出しを介してトークンの取得と管理を SDK にオフロードし、アプリケーション コードから機密性の高い資格情報を保持できます。 一般的なデプロイ パターンを次に示します。特定の環境に合わせて調整する必要があります。

#### Kubernetes パターン

セキュリティで保護されたポッドローカル通信のために、アプリケーション コンテナーと同じポッドに Microsoft Entra ID Auth SDK (サイドカー) をデプロイします。 このパターンにより、認証サービスがアプリと共に実行され、アプリケーション コードから資格情報を分離したまま、HTTP ベースのトークンの迅速な取得が可能になります。

```yaml
apiVersion: v1
kind: Pod
metadata:
  # Your application container
  name: myapp
spec:
  containers:
  - name: app
    image: myregistry/myapp:latest
    ports:
    - containerPort: 8080
    env:
    - name: SIDECAR_URL
      value: "http://localhost:5000"
  # Microsoft Entra ID Auth SDK (sidecar) container
  - name: sidecar
    image: mcr.microsoft.com/entra-sdk/auth-sidecar:1.0.0
    ports:
    - containerPort: 5000
    env:
    - name: AzureAd__TenantId
      value: "your-tenant-id"
    - name: AzureAd__ClientId
      value: "your-client-id"
    - name: AzureAd__ClientCredentials__0__SourceType
      value: "KeyVault"
    - name: AzureAd__ClientCredentials__0__KeyVaultUrl
      value: "https://your-keyvault.vault.azure.net"
    - name: AzureAd__ClientCredentials__0__KeyVaultCertificateName
      value: "your-cert-name"
```

#### Kubernetes のデプロイ

Azure Kubernetes Services をターゲットにする場合は、[Azure の Kubernetes チュートリアル - Azure Kubernetes Service (AKS) 用にアプリケーションを準備する](https://learn.microsoft.com/ja-jp/azure/aks/tutorial-kubernetes-prepare-app?tabs=azure-cli) を参照してください。 このパターンでは、デプロイ リソースを使用してアプリケーションと Auth SDK (サイドカー) コンテナー Microsoft Entra ID管理し、スケーリングと更新を可能にします。 デプロイでは、正常性チェックとリソースの割り当ても処理され、運用環境での安全な操作が保証されます。

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: myapp-deployment
spec:
  replicas: 3
  selector:
    matchLabels:
      app: myapp
  template:
    metadata:
      labels:
        app: myapp
    spec:
      serviceAccountName: myapp-sa
      containers:
      - name: app
        image: myregistry/myapp:latest
        ports:
        - containerPort: 8080
        env:
        - name: SIDECAR_URL
          value: "http://localhost:5000"
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
      
      - name: sidecar
        image: mcr.microsoft.com/entra-sdk/auth-sidecar:1.0.0
        ports:
        - containerPort: 5000
        env:
        - name: AzureAd__TenantId
          valueFrom:
            configMapKeyRef:
              name: app-config
              key: tenant-id
        - name: AzureAd__ClientId
          valueFrom:
            configMapKeyRef:
              name: app-config
              key: client-id
        - name: AzureAd__Instance
          value: "https://login.microsoftonline.com/"
        resources:
          requests:
            memory: "128Mi"
            cpu: "100m"
          limits:
            memory: "256Mi"
            cpu: "250m"
        livenessProbe:
          httpGet:
            path: /healthz
            port: 5000
          initialDelaySeconds: 10
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /healthz
            port: 5000
          initialDelaySeconds: 5
          periodSeconds: 5
```

#### Docker Compose

Docker 環境で作業する場合は、Docker Compose を使用してマルチコンテナー アプリケーションを定義して実行できます。 次の例では、ローカル開発環境でアプリケーション コンテナーと共に Microsoft Entra ID Auth SDK (サイドカー) を設定する方法を示します。

```yaml
version: '3.8'

services:
  app:
    image: myregistry/myapp:latest
    ports:
      - "8080:8080"
    environment:
      - AzureAd__TenantId=${TENANT_ID}
      - AzureAd__ClientId=${CLIENT_ID}
      - AzureAd__ClientCredentials__0__SourceType=ClientSecret
      - AzureAd__ClientCredentials__0__ClientSecret=${CLIENT_SECRET}
    networks:
      - app-network

networks:
  app-network:
    driver: bridge
```

### Azure Kubernetes サービス (AKS) におけるマネージド ID

AKS にデプロイするときは、[Azureマネージド ID を](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/overview)使用して、構成に資格情報を格納せずに Microsoft Entra ID Auth SDK (サイドカー) を認証できます。 まず、AKS クラスターでMicrosoft Entra ワークロード ID を有効にし、マネージド ID のフェデレーション ID 資格情報を作成する必要があります。 次に、認証にマネージド ID を使用するように SDK を構成します。

#### 手順 1: マネージド ID を作成する

マネージド ID を作成し、適切なアクセス許可を割り当てる

```bash
# Create managed identity
az identity create \
  --resource-group myResourceGroup \
  --name myapp-identity

# Get the identity details
IDENTITY_CLIENT_ID=$(az identity show \
  --resource-group myResourceGroup \
  --name myapp-identity \
  --query clientId -o tsv)

IDENTITY_OBJECT_ID=$(az identity show \
  --resource-group myResourceGroup \
  --name myapp-identity \
  --query principalId -o tsv)
```

#### 手順 2: アクセス許可を割り当てる

ダウンストリーム API にアクセスするためのアクセス許可をマネージド ID に付与します。

```bash
# Example: Grant permission to call Microsoft Graph
az ad app permission add \
  --id $IDENTITY_CLIENT_ID \
  --api 00000003-0000-0000-c000-000000000000 \
  --api-permissions e1fe6dd8-ba31-4d61-89e7-88639da4683d=Scope
```

#### 手順 3: ワークロード ID を構成する

ワークロード ID フェデレーションを使用してサービス アカウントを作成します。

```bash
export AKS_OIDC_ISSUER=$(az aks show \
  --resource-group myResourceGroup \
  --name myAKSCluster \
  --query "oidcIssuerProfile.issuerUrl" -o tsv)

az identity federated-credential create \
  --name myapp-federated-identity \
  --identity-name myapp-identity \
  --resource-group myResourceGroup \
  --issuer $AKS_OIDC_ISSUER \
  --subject system:serviceaccount:default:myapp-sa
```

#### 手順 4: ワークロード ID を使用してデプロイする

次のデプロイ例では、Microsoft Entra ID Auth SDK (サイドカー) は、ファイル ベースのトークン プロジェクションを使用した認証にMicrosoft Entra ワークロード ID を使用するように構成されています。 `SignedAssertionFilePath`資格情報タイプは、ワークロード アイデンティティ Webhook によって投影されたファイルからトークンを読み取ります。

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: myapp-sa
  namespace: default
  annotations:
    azure.workload.identity/client-id: "<MANAGED_IDENTITY_CLIENT_ID>"

---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: myapp-deployment
spec:
  template:
    metadata:
      labels:
        azure.workload.identity/use: "true"
    spec:
      serviceAccountName: myapp-sa
      containers:
      - name: app
        image: myregistry/myapp:latest
        env:
        - name: SIDECAR_URL
          value: "http://localhost:5000"
      
      - name: sidecar
        image: mcr.microsoft.com/entra-sdk/auth-sidecar:1.0.0
        ports:
        - containerPort: 5000
        env:
        - name: AzureAd__TenantId
          value: "your-tenant-id"
        - name: AzureAd__ClientId
          value: "<MANAGED_IDENTITY_CLIENT_ID>"
        
        # Workload Identity credentials - uses file-based token projection
        - name: AzureAd__ClientCredentials__0__SourceType
          value: "SignedAssertionFilePath"
```

**注**: ワークロード ID webhook は、ポッドに必要なラベルとサービス アカウントの注釈がある場合に、フェデレーション トークンを `/var/run/secrets/azure/tokens/azure-identity-token` または環境変数に自動的に投影します。

### ネットワーク構成

承認されていないアクセスを制限しながら、Microsoft Entra ID認証 SDK (サイドカー) と外部サービス間の安全な通信を確保するには、正しいネットワーク構成が不可欠です。 適切な構成により、セキュリティの脆弱性が防止され、Microsoft Entra IDエンドポイントへの信頼性の高い接続が保証されます。 デプロイ環境に応じて、SDK のネットワーク アクセスを構成するには、次のガイドラインを使用します。

#### 内部通信のみ

内部ポッドローカル通信専用に Microsoft Entra ID Auth SDK (サイドカー) を構成するには、環境に応じて、アプリケーションのエンドポイント URL を `localhost` または`127.0.0.1`を指すように設定します。

```yaml
containers:
- name: sidecar
  env:
  - name: Kestrel__Endpoints__Http__Url
    value: "http://127.0.0.1:5000" # Same pod, localhost communication
```

注意事項

LoadBalancer またはイングレスを使用して、Microsoft Entra ID認証 SDK (サイドカー) を外部に公開しないでください。 アプリケーション コンテナーからのみアクセスできる必要があります。

#### ネットワーク ポリシー

ネットワーク アクセスをさらに制限するには、SDK コンテナーとの間のトラフィックを制限する Kubernetes ネットワーク ポリシーの実装を検討してください。

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: sidecar-network-policy
spec:
  podSelector:
    matchLabels:
      app: myapp
  policyTypes:
  - Ingress
  - Egress
  ingress:
  # No external ingress rules - only pod-local communication
  egress:
  - to:
    - namespaceSelector:
        matchLabels:
          name: kube-system
    ports:
    - protocol: TCP
      port: 53  # DNS
  - to:
    - podSelector: {}
  - to:
    # Allow outbound to Microsoft Entra ID
    ports:
    - protocol: TCP
      port: 443
```

### 健康診断

Microsoft Entra ID認証 SDK (サイドカー) は、ライブネスプローブと準備プローブ用の`/healthz`エンドポイントを公開し、コンテナーが安全に実行されていることを確認します。 次のプローブを含むようにデプロイを構成します。

```yaml
livenessProbe:
  httpGet:
    path: /healthz
    port: 5000
  initialDelaySeconds: 10
  periodSeconds: 10

readinessProbe:
  httpGet:
    path: /healthz
    port: 5000
  initialDelaySeconds: 5
  periodSeconds: 5
```

### リソース要件

推奨されるリソースの割り当ては次のとおりですが、トークンの取得頻度、構成済みのダウンストリーム API の数、キャッシュ サイズの要件に基づいて調整してください。

| リソース プロファイル | 記憶 | CPU |
| --- | --- | --- |
| **最低限** | 128Mi | 100m |
| **推奨** | 256Mi | 250m |
| **高トラフィック** | 512Mi | 500m |

### スケーリングに関する考慮事項

Microsoft Entra ID Auth SDK (サイドカー) は、アプリケーションに合わせてスケールするように設計されています。

1. **ステートレス設計**: 各 SDK インスタンスは独自のトークン キャッシュを保持します
2. **水平スケーリング**: アプリケーション ポッドを追加してスケーリングする (それぞれに独自の SDK インスタンスがある)
3. **キャッシュ ウォーミング**: トラフィックの多いシナリオに対するキャッシュ ウォーミング戦略の実装を検討する

### デプロイのトラブルシューティング

一般的な問題は、無効な構成値、Microsoft Entra IDへのネットワーク接続、または資格情報または証明書の不足が原因である可能性があります。 マネージド ID またはサービス プリンシパルに、適切なアプリケーションアクセス許可、管理者の同意 (必要な場合)、および正しいロールの割り当てが付与されていることを確認します。

デプロイの問題の解決に役立つ一般的なトラブルシューティング手順を次に示します。

#### コンテナーが起動しない

コンテナー ログを確認します。

```bash
kubectl logs <pod-name> -c sidecar
```

#### ヘルスチェックの障害

Microsoft Entra ID認証 SDK (サイドカー) が応答することを確認します。

```bash
kubectl exec <pod-name> -c sidecar -- curl http://localhost:5000/healthz
```

トラブルシューティングの詳細な手順については、トラブルシューティング [ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/troubleshooting)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/overview"} -->
## Microsoft Entra ID認証 SDK (サイドカー) の概要

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/overview
- Service: msal / microsoft-identity-web
- Article date: 2026-09-15
- Summary: polyglot マイクロサービス環境のトークンの検証と取得を処理するコンテナー化されたサービスである Microsoft Entra ID Auth SDK (サイドカー) について説明します。

Microsoft Entra ID認証 SDK (サイドカー) は、トークンの取得、検証、および安全なダウンストリーム API 呼び出しを処理するコンテナー化された Web サービスです。 アプリケーションと共にコンパニオン コンテナーとして実行されるため、ID ロジックを専用サービスにオフロードできます。 Microsoft Entra ID認証 SDK (サイドカー) で ID 操作を一元化することで、各サービスに複雑なトークン管理ロジックを埋め込む必要がなくなり、コードの重複や潜在的なセキュリティの脆弱性が軽減されます。

Kubernetes、Docker を使用したコンテナー化されたサービス、またはAzure上の最新のマイクロサービスを使用して構築する場合、Microsoft Entra ID認証 SDK (サイドカー) は、クラウドネイティブ アプリケーションでの認証と承認を処理するための標準化された方法を提供します。

### Microsoft Entra ID 認証 SDK (サイドカー) とは何ですか?

Microsoft Entra ID認証 SDK (サイドカー) は、認証と承認のために HTTP API を介してアプリケーションと通信し、テクノロジ スタックに関係なく一貫した統合パターンを提供します。 Microsoft Entra ID認証 SDK (サイドカー) は、アプリケーション コードに ID ロジックを直接埋め込む代わりに、標準の HTTP 要求を介してトークンの管理、検証、および API 呼び出しを処理します。

このアプローチにより、一貫した認証パターンを維持しながら、さまざまなサービスをPython、Node.js、Go、Javaなどで記述できるポリグロット マイクロサービス アーキテクチャが可能になります。

一般的なアーキテクチャは次のとおりです。

*クライアント アプリケーション → お客様の Web API → Microsoft Entra ID Auth SDK (サイドカー) → Microsoft Entra ID*

最新のコンテナー イメージとバージョン タグについては、使用を開始する [コンテナー イメージ](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation) を参照してください。

#### セキュリティ

Microsoft Entra ID認証 SDK (サイドカー) のデプロイが、セキュリティで保護された操作のベスト プラクティスに従っていることを確認します。 SDK は、許可されていないアクセスを防ぐために、ネットワーク アクセスが制限されたコンテナー化された環境で実行する必要があります。 SDK API をパブリックに公開すると、未承認のトークン取得などのセキュリティの脆弱性につながる可能性があります。

セキュリティ [のベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/security) を参照して、ネットワーク、資格情報、および実行時のセキュリティに関する推奨事項のベスト プラクティスを確認します。

注意事項

SDK API にパブリックにアクセスすることはできません。 承認されていないトークンの取得を防ぐために、同じ信頼境界内 (同じポッドや仮想ネットワークなど) 内のアプリケーションのみがアクセスできるようにする必要があります。

### 簡単スタート

Microsoft Entra ID認証 SDK (サイドカー) の使用を開始するには、次の手順を実行することをお勧めします。

1. **[デプロイを選択する](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation)** - Kubernetes、Docker、または AKS を選択する
2. **[設定の構成](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/configuration)** - 環境変数を設定する
3. **[シナリオを選択する](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/validate-authorization-header)** - ガイド付き例に従う
4. **[運用環境へのデプロイ](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/security)** - セキュリティのベスト プラクティスを確認する

### 主な利点

このアーキテクチャでは、ID に関する懸念事項をビジネス ロジックから分離し、次の利点を提供します。

| メリット | Description |
| --- | --- |
| **複数言語のサポート** | Python、Node.js、Go、Javaなどから HTTP 経由で呼び出す |
| **一元化されたセキュリティ構成** | ID 構成、トークン管理、資格情報管理の 1 つの場所 |
| **コンテナー ネイティブ** | Kubernetes、Docker、AKS、およびその他の最新のデプロイ用に構築されています |
| **ゼロ トラスト準備完了** | マネージド ID と所有証明トークンとの統合 - 機密データをアプリケーション コードから除外する |

### Microsoft Entra ID Auth SDK（サイドカー）または Microsoft.Identity.Web を使用する場合

| Scenario | Microsoft Entra ID認証 SDK (サイドカー) を使用する | Microsoft.Identity.Web を使用します。 |
| --- | --- | --- |
| **言語サポート** | 複数の言語 (Python、Node.js、Go、Javaなど) | .NETのみ |
| **デプロイメント モデル** | コンテナー (Kubernetes、Docker、AKS) | 任意のデプロイ モデル |
| **ID パターン** | すべてのサービスで一貫したパターン | ディープ .NET フレームワークの統合 |
| **エージェント ID** | サポートされているすべての言語で利用可能 | .NETのみ |
| **トークンの検証** | サポートされているすべての言語で利用可能 | .NETのみ |
| **セキュリティ モデル** | アプリケーション コードから分離されたシークレットとトークン | アプリケーションとの統合 |
| **パフォーマンス** | 追加のネットワーク ホップが必要 | 直接インプロセス呼び出し |
| **フレームワークの統合** | HTTP API の統合 | ネイティブ .NET統合 |
| **コンテナー化** | コンテナー化された環境向けに設計 | コンテナーの有無にかかわらず動作します |

[Microsoft.Identity.Web](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/comparison) との比較を参照して、2 つのアプローチの選択に関する詳細なガイダンスを確認してください。

#### トークンの検証

Microsoft Entra ID認証 SDK (サイドカー) は、Microsoft Entra IDの公開キーに対して署名を検証し、有効期限を確認し、トークンがアプリケーション用であることを確認することで、SHR PoP 資格情報に埋め込まれたアプリ専用アクセス トークンなど、Microsoft Entra IDによって発行されたアクセス トークンと ID トークンを検証します。 SHR PoP 資格情報の場合、SHR 署名も検証され、常にタイムスタンプ (`ts`) が検証されます。 既定では、HTTP メソッド (`m`)、ホスト、ホスト、ポート (`u`)、およびパス (`p`) を検証します。演算子はこれらのチェックを無効にすることができます。 クエリ バインド (`q`) はオプトインされ、URI スキーム、ヘッダー (`h`)、本文 (`b`) は検証されません。 検証が完了したら、要求、ロール、スコープを抽出して、アプリケーション ロジック内で十分な情報に基づいた承認決定を行うことができます。

#### トークン取得/承認ヘッダーの作成

- **オン・ビハーフ・オブ OAuth 2.0 フロー** - ダウンストリーム API にユーザーコンテキストを委任する
- **クライアント資格情報** - アプリケーション間認証
- **管理 ID** - ネイティブ Azure サービス認証
- **エージェント ID** - 自律または委任されたエージェント パターン

#### ダウンストリーム API 呼び出し

- トークンを自動的に取得してアタッチする
- 省略可能な要求のオーバーライド (スコープ、メソッド、ヘッダー)
- 署名された HTTP 要求 (PoP/SHR) のサポート

#### シナリオとチュートリアル

次のガイドは、Microsoft Entra ID認証 SDK (サイドカー) をアプリケーションに統合する方法を示す実用的なコード例を含む、包括的なステップバイステップのチュートリアルです。 各シナリオでは、さまざまなプログラミング言語とフレームワークに合わせて調整された完全な要求/応答の例、コード スニペット、実装パターンが提供されます。

| Scenario | Description |
| --- | --- |
| **[承認ヘッダーの検証](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/validate-authorization-header)** | アクセス制御とカスタム承認ミドルウェア用の Bearer トークンまたはアプリ専用の SHR PoP 資格情報から要求を抽出する |
| **[承認ヘッダーを取得する](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/obtain-authorization-header)** | ダウンストリーム API を安全に呼び出すためのトークンを取得する |
| **[ダウンストリーム API を呼び出す](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/call-downstream-api)** | 複数言語マイクロサービスの自動トークン添付を使用して、保護された API への HTTP 呼び出しを行う |
| **[マネージド ID を使用する](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/managed-identity)** | Microsoft Graphまたはその他のAzure サービスを呼び出すためのAzure サービスとして認証する |
| **[長時間連続実行のOBOフローを実装する](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/long-running-on-behalf)** | 拡張操作におけるトークンの更新とOn-Behalf-Ofデリゲーションを用いたユーザーコンテキストの管理 |
| **[署名付き HTTP 要求を使用する](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/signed-http-request)** | PoP トークンを使用して所有証明セキュリティを実装する |
| **[エージェントの自律バッチ処理](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/agent-autonomous-batch)** | 自律エージェント ID を使用してバッチ ジョブを処理する |
| **[TypeScript から統合する](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/using-from-typescript)** | Node.js/Express/NestJS アプリケーションから Microsoft Entra ID Auth SDK (サイドカー) を使用する |
| **[Pythonから統合する](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/using-from-python)** | Flask/FastAPI/Django アプリケーションから Microsoft Entra ID Auth SDK (サイドカー) を使用する |

### アーキテクチャのパターン

クライアントが Web API を呼び出す一般的なフローである API は、HTTP エンドポイントを介して ID 操作を Microsoft Entra ID Auth SDK (サイドカー) に委任します。 SDK は、 `/Validate` エンドポイントを使用して受信トークンを検証し、 `/AuthorizationHeader` と `/AuthorizationHeaderUnauthenticated`を使用してトークンを取得し、 `/DownstreamApi` と `/DownstreamApiUnauthenticated`を使用してダウンストリーム API を直接呼び出すことができます。

次のスニペットに示すアーキテクチャを使用して、トークンの発行と Open ID Connect メタデータ取得のMicrosoft Entra IDと対話します。

```mermaid
%%{init: {
  "theme": "base",
  "themeVariables": {
    "background": "#121212",
    "primaryColor": "#1E1E1E",
    "primaryBorderColor": "#FFFFFF",
    "primaryTextColor": "#FFFFFF",
    "textColor": "#FFFFFF",
    "lineColor": "#FFFFFF",
    "labelBackground": "#000000"
  }
}}%%
flowchart LR
    classDef dnode fill:#1E1E1E,stroke:#FFFFFF,stroke-width:2px,color:#FFFFFF
    linkStyle default stroke:#FFFFFF,stroke-width:2px,color:#FFFFFF

    client[Client Application]:::dnode -->| Bearer or PoP over HTTP | webapi[Web API]:::dnode
    subgraph Pod / Host
        webapi -->|"/Validate<br/>/AuthorizationHeader/{name}<br/>/DownstreamApi/{name}"| sidecar["Microsoft Entra ID Auth SDK (sidecar)"]:::dnode
    end
    sidecar -->|Token validation & acquisition| entra[Microsoft Entra ID]:::dnode
```

### サポートとリソース

次のリソースは、包括的なガイダンスを提供し、一般的な質問に対する問題と回答のトラブルシューティングに役立ちます。

| Resource | Description |
| --- | --- |
| **[エージェント ID](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/agent-identities)** | 高度なシナリオの自律型および委任されたエージェント パターンについて説明します |
| **[API リファレンス](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/endpoints)** | 要求/応答形式、クエリ パラメーター、およびエラー コードを含む完全なエンドポイント ドキュメント |
| **[トラブルシューティング](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/troubleshooting)** | デプロイとランタイムの問題に関する一般的な問題と詳細な解決策 |
| **[FAQ](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/faq)** | 構成、セキュリティ、統合に関するトピックについてよく寄せられる質問 |

その他のヘルプ:

- Microsoft-identity-web リポジトリ
- [Microsoft Entra IDトラブルシューティング ガイドを確認してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/quickstart-python"} -->
## クイック スタート: Python で Microsoft Entra ID Auth SDK (サイドカー) を使用してユーザーをサインインさせ、ダウンストリーム API を呼び出す

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/quickstart-python
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Pythonの Microsoft Entra ID Auth SDK (サイドカー) を使用してMicrosoft Graphなどのダウンストリーム API をユーザーにサインインし、呼び出す方法について説明します。

このクイック スタートでは、サンプル Web アプリを使用して、ユーザーまたはエージェントにサインインし、独自の ID を使用してダウンストリーム API を呼び出す方法を学習します。 サンプル アプリでは、Microsoft Entra ID Auth SDK (サイドカー) を使用して委任されたアクセスのユーザー トークンを検証し、Microsoft Graphなどのダウンストリーム API とのサービス間通信にアプリケーション ID を使用します。

### [前提条件]

- [UV パッケージ マネージャー](https://github.com/astral-sh/uv)をインストールします。 UV は、Rust で記述された高速Python パッケージ インストーラーおよびリゾルバーです。
- [Docker Desktop をインストールします](https://www.docker.com/products/docker-desktop/)。
- アクティブなサブスクリプションを持つAzure アカウント。 アカウントをまだお持ちでない場合は、 [無料でアカウントを作成してください](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- このAzure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 次のMicrosoft Entraのロールには、必要なアクセス許可が含まれます。

    - アプリケーション管理者
    - アプリケーション開発者
- 従業員テナント。 既定のディレクトリを使用するか、 [新しいテナントを設定](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)できます。

### Microsoft Entra アプリケーションを作成して構成する

クイックスタートの残りの部分を完了するには、まずアプリケーションをMicrosoft Entra IDに登録する必要があります。

#### アプリケーションの登録を作成する

アプリ登録を作成するには、次の手順に従います。

1. 少なくとも [Microsoft Entra 管理センター](https://entra.microsoft.com)[Application Developer](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer) としてサインインします。
2. 複数のテナントにアクセスできる場合は、上部メニューの **[設定]** アイコン  を使用して、アプリケーションを登録するテナントに切り替えます。
3. **Entra ID**&gt;**アプリの登録** に移動し、**新しい登録** を選択します。
4. **IDENTITY-client-app** など、アプリのわかりやすい*名前*を入力します。 アプリ ユーザーにはこの名前が表示され、いつでも変更できます。 同じ名前で複数のアプリ登録を行うことができます。
5. [ **サポートされているアカウントの種類] で**、アプリケーションを使用できるユーザーを指定します。 **ほとんどのアプリケーションに対してのみ、この組織ディレクトリのアカウント**を選択します。 各オプションの詳細については、表を参照してください。

    | サポートされているアカウントの種類 | Description |
    | --- | --- |
    | **この組織のディレクトリ内のアカウントのみ** | *テナント内の*ユーザー (またはゲスト) のみが使用するシングルテナント アプリの*場合*。 |
    | **任意の組織のディレクトリ内のアカウント** | *マルチテナント* アプリの場合、*any* Microsoft Entra テナントのユーザーがアプリケーションを使用できるようにする必要があります。 複数の組織に提供する予定のサービスとしてのソフトウェア (SaaS) アプリケーションに最適です。 |
    | **任意の組織ディレクトリおよび個人用 Microsoft アカウントのアカウント** | マルチテナント アプリの場合、組織と個人の両方のMicrosoft アカウントをサポートするアプリ (例: Skype、Xbox、Live、Hotmail)。 |
    | **個人Microsoft アカウント** | 個人のMicrosoft アカウント (Skype、Xbox、Live、Hotmail など) でのみ使用されるアプリの場合。 |
6. [ **登録** ] を選択してアプリの登録を完了します。

    [Image: Web ブラウザーでのMicrosoft Entra 管理センターのスクリーンショット。[アプリケーションの登録] ウィンドウが表示されます。]
7. アプリケーションの **[概要]** ページが表示されます。 後で使用するために、アプリケーションの [概要] ページから次の値を記録します。

    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID

    [Image: Web ブラウザーのMicrosoft Entra 管理センターのスクリーンショット。アプリ登録の [概要] ウィンドウが表示されます。]

#### リダイレクト URI を追加する

Pythonサンプル アプリでは、ブラウザーベースのサインイン フローで対話型認証を使用します。 認証応答を処理するようにリダイレクト URI を構成します。

1. アプリの登録で、[ **管理**] で [ **認証**] を選択します。
2. **[プラットフォームの追加]** を選択します。
3. **[モバイルアプリケーションとデスクトップアプリケーション] を選択します**。
4. [ **カスタム リダイレクト URI] に**「 `http://localhost`」と入力します。
5. **設定**を選択します。

#### クライアント資格情報を追加する

Microsoft Entra ID Auth SDK (サイドカー) は、クライアント資格情報を使用してダウンストリーム API の認証とトークンの取得を行います。 ローカルの開発とテストでは、認証に自己署名証明書を使用します。

##### 自己署名証明書を生成する

管理者として PowerShell を実行し、次のコマンドを使用して自己署名証明書を生成します。

```powershell
# Generate a self-signed certificate
$cert = New-SelfSignedCertificate `
    -Subject "CN=AgentID-Client-Certificate" `
    -CertStoreLocation "Cert:\CurrentUser\My" `
    -KeyExportPolicy Exportable `
    -KeySpec Signature `
    -KeyLength 2048 `
    -KeyAlgorithm RSA `
    -HashAlgorithm SHA256 `
    -NotAfter (Get-Date).AddDays(7)

# Export public key (CER) for upload to Azure
$cerPath = "agentid-client-certificate.cer"
Export-Certificate -Cert $cert -FilePath $cerPath

# Export private key (PFX) for the Entra ID Auth SDK (sidecar) container
# Replace <your-pfx-password> with a strong password and store it securely (for example, in a secret store).
$pfxPath = "agentid-client-certificate.pfx"
$certPassword = ConvertTo-SecureString -String "<your-pfx-password>" -Force -AsPlainText
Export-PfxCertificate -Cert $cert -FilePath $pfxPath -Password $certPassword

Write-Host "Certificate generated successfully!"
Write-Host "CER file (public key): $cerPath"
Write-Host "PFX file (private key): $pfxPath"
Write-Host "Certificate Thumbprint: $($cert.Thumbprint)"
```

PowerShell 出力に表示される証明書の拇印を記録します。 Microsoft Entra 管理センターの証明書がローカルにインストールされたものと一致することを確認するために必要です。

##### 証明書をMicrosoft Entra IDにアップロードする

現在のディレクトリに作成された `.cer` ファイルをMicrosoft Entra 管理センターにアップロードするには、次の手順に従います。

1. Microsoft Entra 管理センターでアプリの登録を開く
2. **[管理]** で、**[証明書とシークレット]** を選択します。
3. **証明書** タブで、**証明書のアップロード**を選択します。
4. 生成した `.cer` ファイル (たとえば、 `agentid-client-cert.cer`) を選択します。
5. 説明 ("AgentID ローカル開発証明書" など) を指定します。
6. [**] を選択し、[**] を追加します。
7. 表示された証明書の **拇印** を記録します (証明書生成の拇印と一致する必要があります)。

注

運用環境では、信頼された証明機関 (CA) によって発行された証明書を使用し、マネージド ID アクセスを使用してAzure Key Vaultに格納します。 自己署名証明書は、ローカルの開発とテストにのみ使用します。

#### API のアクセス許可を構成する

委任されたアクセス許可をMicrosoft Graphに構成するには、次の手順に従います。 これらのアクセス許可を使用すると、クライアント アプリケーションは、サインインしているユーザーの代わりに、メールの読み取りなどの操作を実行できます。

1. アプリの登録で、**Manage** で、**API アクセス許可**&gt;**アクセス許可の追加**&gt;**Microsoft Graph** を選択します。
2. **[委任されたアクセス許可]** を選択します。 Microsoft Graphでは、多くのアクセス許可が公開され、最もよく使用されるアクセス許可が一覧の一番上に表示されます。
3. [ **アクセス許可の選択**] で、 **User.Read** を選択して追加します。

#### アプリケーションのアクセス許可を構成する

Entra ID Auth SDK (サイドカー) が (ユーザー コンテキストなしで) 独自の ID を使用して API を呼び出すアプリケーション専用フローをテストするには、アプリケーションのアクセス許可を構成します。

1. **API のアクセス許可** ページで、**アクセス許可の追加**&gt;**Microsoft Graph** を選択します。
2. **[アプリケーションのアクセス許可]** を選択します。
3. [ **アクセス許可の選択**] で、 **User.Read.All** を検索して選択します。
4. **アクセス許可の追加** を選択します。
5. **[テナント]に管理者の同意を付与する** を選択し、確認します。

注

アプリケーションのアクセス許可には管理者の同意が必要です。 この手順を実行しないと、テスト セクションのアプリケーション専用エンドポイントは失敗します。

#### API を公開する (トークン検証テスト用)

(`/validate` スコープを使用して) アプリケーション専用に発行されたトークンを使用して、Entra ID認証 SDK (サイドカー) の`api://<application-client-id>/access_as_user` エンドポイントを呼び出すには、この手順を完了**する必要があります**。 委任されたアクセス許可を持つMicrosoft Graphシナリオのみをテストする場合は、このセクションをスキップできます。 必要なスコープを含む API を公開するには、次の手順に従います。

1. [ **管理**] で、[ **API の公開**] を選択します。
2. ページの上部で、**アプリケーション ID URI** の横にある **[追加]** を選択します。 この値の既定値は `api://<application-client-id>` です。 アプリ ID URI は、API のコードで参照するスコープのプレフィックスとして機能し、グローバルに一意である必要があります。 **保存** を選択します。
3. 次のように [ **スコープの追加]** を選択します。

    Microsoft Entra 管理センター のアプリ登録の [API の公開] ペインのスクリーンショット
4. 次に、[スコープの追加] ウィンドウで、次のようにスコープの属性 **を** 指定します。

    - **スコープ名**: `access_as_user`
    - **同意できるユーザー**: 管理者とユーザー
    - **管理者の同意の表示名**: Entra ID認証 SDK (サイドカー) にユーザーとしてアクセスする
    - **管理者の同意の説明**: サインインしているユーザーとして Entra ID Auth SDK (サイドカー) API へのアクセスを許可する
    - **状態**: 有効
5. **[スコープの追加]** を選択します。

### Microsoft Entra ID認証 SDK (サイドカー) を起動する

Microsoft Entra ID認証 SDK (サイドカー) は、トークンの取得、検証、および安全なダウンストリーム API 呼び出しを処理するコンテナー化された Web サービスです。 アプリケーションと共にコンパニオン コンテナーとして実行されるため、ID ロジックを専用サービスにオフロードできます。

#### 構成ファイルを作成する

Entra ID認証 SDK (サイドカー) には、Microsoft Entra アプリケーションに接続するための構成ファイルが必要です。 構成用の新しいディレクトリを作成し、 `appsettings.json` ファイルを作成します。

```powershell
# Create a directory for the Entra ID Auth SDK (sidecar) configuration
New-Item -ItemType Directory -Path "agentid-config" -Force
cd agentid-config

# Create the appsettings.json file
New-Item -ItemType File -Path "appsettings.json"
```

優先するテキスト エディターで `appsettings.json` を開き、次の構成を追加します。プレースホルダーの値は、Microsoft Entra アプリケーションの詳細に置き換えてください。

```json
{
    "AzureAd": {
        "Instance": "https://login.microsoftonline.com/",
        "TenantId": "YOUR_TENANT_ID_HERE",
        "ClientId": "YOUR_CLIENT_ID_HERE",
        "ClientCredentials": [
            {
                "SourceType": "Path",
                "CertificateStorePath": "agentid-client-certificate.pfx",
                "CertificateDistinguishedName": "<your-pfx-password>"
            }
        ]
    },
    "DownstreamApis": {
        "me": {
            "BaseUrl": "https://graph.microsoft.com/v1.0/",
            "RelativePath": "me",
            "Scopes": [ "User.Read" ]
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

#### Entra ID認証 SDK (サイドカー) コンテナーをプルして実行する

Entra ID認証 SDK (サイドカー) は、[Microsoft Container Registry (MCR](https://mcr.microsoft.com/en-us/artifact/mar/entra-sdk/auth-sidecar)) の事前構築済みコンテナー イメージとして使用できます。 コンテナー イメージをプルする前に、Docker Desktop が実行されていることを確認します。 Docker が実行されていない場合は、Docker Desktop を開き、状態が "Docker Desktop が実行されています" と表示されるまで待ちます。

構成ディレクトリに移動し、次のコマンドを実行します。

```powershell
# Navigate to your config directory
cd agentid-config

# Pull the Entra ID Auth SDK (sidecar) container image from MCR
docker pull mcr.microsoft.com/entra-sdk/auth-sidecar:1.0.0-rc.2-azurelinux3.0-distroless

# Run the container
docker run -d `
    --name agentid-sdk `
    -p 5178:8080 `
    -e ASPNETCORE_ENVIRONMENT=Development `
    mcr.microsoft.com/entra-sdk/auth-sidecar:1.0.0-rc.2-azurelinux3.0-distroless

# Copy configuration files into the container
docker cp appsettings.json agentid-sdk:/app/appsettings.json
docker cp agentid-client-certificate.pfx agentid-sdk:/app/agentid-client-certificate.pfx

# Restart the container to apply the configuration
docker restart agentid-sdk
```

注

Windows ホストの場合は、Windows コンテナーバリアント `mcr.microsoft.com/entra-sdk/auth-sidecar:1.0.0-rc.2-windows` を使用します。

次の Docker コマンドを使用して、Entra ID認証 SDK (サイドカー) コンテナーを管理できます。

- **コンテナー ログの表示**: `docker logs agentid-sdk`
- **リアルタイム ログを表示**する: `docker logs -f agentid-sdk`
- **コンテナーを停止します**。 `docker stop agentid-sdk`
- **コンテナーをもう一度起動します**。 `docker start agentid-sdk`
- **コンテナーを削除します**。 `docker rm agentid-sdk`

#### コンテナーが実行されていることを確認する

Entra ID Auth SDK (サイドカー) コンテナーが正常に実行されているかどうかは、ヘルス チェック エンドポイントを呼び出して確認できます`/healthz`:

```powershell
Invoke-RestMethod -Uri "http://localhost:5178/healthz" -ErrorAction SilentlyContinue
```

このエンドポイントは、`Healthy`を返します。これにより、Entra ID認証 SDK (サイドカー) が正しく実行されており、要求を処理する準備が整っています。 テスト中は、Entra ID認証 SDK (サイドカー) を終了しないでください。 Python アプリからのすべての認証と API 呼び出しが機能するためには、コンテナーをバックグラウンドで実行し続ける必要があります。

### Python サンプル アプリを実行する

Pythonサンプル アプリでは、認証と API 呼び出しに Microsoft Entra ID Auth SDK (サイドカー) を使用する方法を示します。 Entra ID認証 SDK (サイドカー) は、ローカル Web サービスとして実行され、認証プロキシとして機能します。 ユーザー トークンを検証し、ユーザーに代わってMicrosoft Graphなどのダウンストリーム API を呼び出します。

このサンプルには、2 つの認証パターンを示すPython スクリプトが含まれています。

- **委任されたアクセス許可**: Entra ID Auth SDK (サイドカー) は、ユーザー トークンを検証し、サインインしているユーザーの代わりに API を呼び出します。
- **アプリケーションのアクセス許可**: Entra ID認証 SDK (サイドカー) は、独自の ID を使用して、ユーザー コンテキストなしで API を呼び出します。

この方法では、アプリケーションが単純な HTTP 要求を通じて使用できる 1 つのサービスでトークン管理と API アクセスを一元化します。

#### Python サンプル アプリを複製またはダウンロードする

[Python サンプル アプリ](https://github.com/AzureAD/microsoft-identity-web/tree/master/tests/DevApps/SidecarAdapter/python)をダウンロードし、ローカル ディレクトリに抽出します。 または、コマンド プロンプトを開き、目的のプロジェクトの場所に移動し、次のコマンドを実行して、リポジトリを複製します。

```powershell
git clone https://github.com/AzureAD/microsoft-identity-web.git
cd microsoft-identity-web/tests/DevApps/SidecarAdapter/python
```

サンプル アプリには、次のPython スクリプトが含まれています。

- `get_token.py` – Microsoft Authentication Library (MSAL) を介してユーザー アクセス トークンを取得します。
- `main.py`– Entra ID認証 SDK (サイドカー) エンドポイントを呼び出し、JSON 応答を表示するコマンド ライン インターフェイス。
- `MicrosoftIdentityWebSidecarClient.py` – Entra ID Auth SDK (sidecar) の `/Validate`、`/AuthorizationHeader`、および `/DownstreamApi` エンドポイント用の HTTP クライアントのラッパー。

Python スクリプトは、Auth SDK (サイドカー) エンドポイントEntra ID呼び出すときにパラメーター `me`を使用します。 このパラメーターは、Entra ID Auth SDK (サイドカー) `appsettings.json`の "me" という名前のダウンストリーム API 構成を参照します。

```json
"DownstreamApis": {
    "me": {
        "BaseUrl": "https://graph.microsoft.com/v1.0/",
        "RelativePath": "me",
        "Scopes": [ "User.Read" ]
    }
}
```

`me` パラメーターを使用して Entra ID Auth SDK (サイドカー) エンドポイントを呼び出すと、SDK は構成のベース URL と相対パスを使用して完全な API エンドポイントを構築し、指定されたスコープを要求し、Microsoft Graph `/me` エンドポイントを呼び出してサインインしているユーザーのプロファイルを取得します。 別の名前とエンドポイントを使用して `appsettings.json` にダウンストリーム API 構成を追加して、追加の API を呼び出すことができます。

### Microsoft Entra ID認証 SDK (サイドカー) と Python アプリの間の対話をテストする

このクイック スタートでは、3 層認証パターンを示します。

1. **User authentication**: Pythonに MSAL を使用してユーザー アクセス トークンを取得します。 このトークンは、ユーザーの ID を証明します。
2. **トークン検証**: Entra ID認証 SDK (サイドカー) は、ユーザー トークンを検証して、アプリケーションに対して本物で発行されていることを確認します。
3. **トークン交換**: Entra ID Auth SDK (サイドカー) は、On-Behalf-Of (OBO) フローを使用して、ユーザー トークンを Microsoft Graph をスコープとする新しいトークンに交換してから、API を呼び出します。

アプリケーションのみのシナリオでは、Entra ID Auth SDK (サイドカー) はユーザー認証をバイパスし、独自のクライアント資格情報を使用してトークンを直接取得します。 SDK によってこの認証ロジックが一元化されるため、Python アプリケーションは複雑な OAuth フローを管理せずに単純な HTTP 要求を行うだけで済みます。

#### ユーザー アクセス トークンを取得する

Entra ID認証 SDK (サイドカー) エンドポイントをテストする前に、有効なアクセス トークンを取得します。 `get_token.py` スクリプトは、Pythonに MSAL を使用して、ブラウザー ベースのサインイン フローを介して対話形式でトークンを取得します。

**トークンスコープと対象ユーザー:**

要求するスコープによって、トークンの対象ユーザー (`aud` 要求) が決まります。これは、呼び出すエンドポイントと一致する必要があります。

- **トークン検証テストの場合**は、 `api://<client-id>/access_as_user` を使用して `/validate` エンドポイントをテストします
- **Microsoft Graph テスト**では、`User.Read` スコープを持つ新しいトークンを取得して、`/authorizationheader` と `/downstreamapi` エンドポイントをテストします

次のコマンドを使用して、構成変数を設定し、トークンを取得します。

```powershell
# Set your configuration
$clientId = "YOUR_CLIENT_ID_HERE"
$tenantId = "YOUR_TENANT_ID_HERE"
$authority = "https://login.microsoftonline.com/$tenantId"

# For testing Entra ID Auth SDK (sidecar) APIs (if you exposed the API)
$scope = "api://$clientId/access_as_user"

# Or for testing Microsoft Graph directly
# $scope = "User.Read"

# Acquire token
$token = uv run --with msal get_token.py --client-id $clientId --authority $authority --scope $scope
```

トークン取得コマンドを実行すると、スクリプトによってブラウザーベースの対話型サインイン フローが開始されます。 このブラウザー認証は、最初の実行時にのみ行われます。 認証が成功すると、トークンは後で使用するためにローカルにキャッシュされます。 その後、アクセス トークンがコンソールに出力され、後続のコマンドで使用するために `$token` PowerShell 変数に格納されます。

#### 委任されたアクセス許可を使用して Microsoft Entra ID Auth SDK (サイドカー) エンドポイントをテストする

有効なユーザー トークンを取得したら、Entra ID認証 SDK (サイドカー) コア エンドポイントをテストできます。 これらの操作では委任されたアクセス許可が使用されるため、SDK はサインインしているユーザーに代わって動作します。

まず、SDK のベース URL を設定します。

```powershell
$side_car_url = "http://localhost:5178"
```

##### 1. ユーザー トークンを検証する

`/validate` エンドポイントには、`api://<client-id>/access_as_user` スコープを使用してアプリケーション専用に発行されたトークンが必要です。 トークンの検証をテストする前に、「API を公開する」セクションの手順を完了していることを確認してください。 次のコマンドを使用して、 `/validate` エンドポイントを呼び出します。

```powershell
uv run --with requests main.py --base-url $side_car_url --authorization-header "Bearer $token" validate
```

**予想される応答:**

`/validate` エンドポイントは、トークンが有効であることを確認し、要求情報を抽出します。

```json
{
  "protocol": "Bearer",
  "token": "eyJ0eXAiOiJKV1QiLCJub25jZSI6...",
  "claims": {
    "aud": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
    "iss": "https://login.microsoftonline.com/...",
    "name": "Your Name",
    "upn": "your.email@domain.com"
  }
}
```

この応答では、次のことが確認されます。

- トークン形式が正しい (ベアラー トークン)
- トークンは、予期される機関によって発行されます
- 対象ユーザー (`aud`) がアプリケーションと一致する
- ユーザーのアイデンティティ クレームが存在しており、有効である

##### 2. Microsoft Graphの承認ヘッダーを取得する

`/authorizationheader` エンドポイントは、ダウンストリーム API を呼び出すための適切に書式設定された承認ヘッダーを取得します。

```powershell
uv run --with requests main.py --base-url $side_car_url --authorization-header "Bearer $token" get-auth-header me
```

このエンドポイント:

- 受信ユーザー トークンを検証します
- ユーザーに代わってMicrosoft Graphの新しいトークンを取得します
- 書式設定された承認ヘッダーを返します。

##### 3. Microsoft Entra ID認証 SDK (サイドカー) を使用してMicrosoft Graphを呼び出す

`/downstreamapi` エンドポイントはMicrosoft Graphを直接呼び出し、応答を返します。

```powershell
uv run --with requests main.py --base-url $side_car_url --authorization-header "Bearer $token" invoke-downstream me
```

**予想される応答:**

```json
{
  "statusCode": 200,
  "headers": {...},
  "content": {
    "displayName": "Your Name",
    "mail": "your.email@domain.com",
    "userPrincipalName": "your.email@domain.com"
  }
}
```

`me` パラメーターは、`appsettings.json`で定義したダウンストリーム API 構成に対応します。 Entra ID 認証 SDK（サイドカー）:

1. ユーザー トークンを検証します
2. on-behalf-of (OBO) フローを使用して、Microsoft Graphの新しいトークンを取得します
3. Microsoft Graphで `/me` エンドポイントを呼び出します
4. ユーザー プロファイル データを返します

##### 4. 既定のスコープをオーバーライドし、要求本文を指定する

API 呼び出しをカスタマイズするには、 `appsettings.json` で構成されている既定のスコープをオーバーライドするか、書き込み操作の要求本文を指定します。

```powershell
uv run --with requests main.py --base-url $side_car_url --authorization-header "Bearer $token" --scope <scopes> invoke-downstream <api-name> --body-file <path-to-file>
```

この方法は、次の場合に役立ちます。

- さまざまなアクセス許可レベルをテストする。 たとえば、--scope `User.Read Mail.Read` などのさまざまなスコープを指定して、追加のアクセス許可を要求できます。
- ダウンストリーム API には、既定で構成されていないスコープが必要です
- 追加のアクセス許可を動的に要求する必要がある
- 要求本文を必要とする API (リソースの作成や更新など) を呼び出す場合は、POST/PUT 操作に使用される省略可能な `--body-file` パラメーターを追加します

#### アプリケーション専用エンドポイントをテストする

Microsoft Entra ID認証 SDK (サイドカー) では、アプリケーションのみのフローもサポートされています。 これらのフローでは、Entra ID認証 SDK (サイドカー) は、ユーザーに代わって動作するのではなく、独自のアプリ ID を使用します。 これらのエンドポイントでは、ユーザー承認ヘッダーは必要ありません。

注

アプリケーション専用フローでは、委任されたアクセス許可だけでなく**アプリケーションのアクセス許可** (`User.Read.All` など) がMicrosoft Entra IDに付与されている必要があります。 管理者は、これらのエンドポイントをテストする前に、これらのアクセス許可に同意する必要があります。

##### ユーザー コンテキストなしで承認ヘッダーを取得する

このエンドポイントを使用して、Entra ID Auth SDK (サイドカー) 独自の ID でMicrosoft Graphを呼び出すための承認ヘッダーを取得します。

```powershell
uv run --with requests main.py --base-url $side_car_url get-auth-header-unauth me
```

このエンドポイント:

- Entra ID認証 SDK (サイドカー) のクライアント資格情報 (アプリ ID) を使用して認証します。
- Microsoft Graphのアプリ専用アクセス トークンを取得します
- 承認ヘッダーを返します。

##### ユーザー コンテキストなしでMicrosoft Graphを呼び出す

このエンドポイントを使用して、Entra ID認証 SDK (サイドカー) ID を使用してMicrosoft Graphを直接呼び出します。

```powershell
uv run --with requests main.py --base-url $side_car_url invoke-downstream-unauth me
```

この例では、次の場所でサービス間通信を示します。

- 認証フローにユーザーが関与していない
- Entra ID認証 SDK (サイドカー) は、独自のクライアント ID と証明書を使用して認証します
- API 呼び出しでは、委任されたアクセス許可ではなく、アプリケーションのアクセス許可が使用されます
- このパターンは、バックグラウンド サービス、バッチ処理、または自動化されたタスクに最適です

#### 応答を理解する

##### トークン検証応答の構造

検証応答では、トークンに関する詳細情報が提供されます。

| フィールド | Description |
| --- | --- |
| `protocol` | 認証スキーム (OAuth 2.0 トークンの場合は常に "Bearer") |
| `token` | 元のアクセス トークン (例では切り捨てられます) |
| `claims` | トークンのペイロードから抽出されたキー・バリューペア |
| `claims.aud` | 対象ユーザー (クライアント ID) |
| `claims.iss` | トークン発行者 (Microsoft Entra ID) |
| `claims.name` | サインインしているユーザーの表示名 |
| `claims.upn` | ユーザー プリンシパル名 (電子メール アドレス) |

##### Microsoft Graph呼び出し応答の構造

| フィールド | Description |
| --- | --- |
| `statusCode` | Microsoft Graphからの HTTP 状態コード (200 = 成功) |
| `headers` | API 呼び出しからの応答ヘッダー |
| `content` | Microsoft Graphによって返される実際のデータ |
| `content.displayName` | ディレクトリ内のユーザーの表示名 |
| `content.mail` | ユーザーのメール アドレス |
| `content.userPrincipalName` | ユーザーの UPN |

#### 一般的な問題のトラブルシューティング

Microsoft Entra ID認証 SDK (サイドカー) エンドポイントのテスト中にエラーが発生した場合は、一般的な問題に対して次の解決策を確認してください。

| 問題点 | 解決策 |
| --- | --- |
| **"接続が拒否されました" エラー** | Entra ID認証 SDK (サイドカー) コンテナーが実行されていることを確認します:`docker ps -a`。 コンテナーの状態に "Exited" と表示されている場合は、ログを確認します: `docker logs agentid-sdk`。 コンテナーを再起動します。 `docker start agentid-sdk` し、正常性エンドポイント ( `Invoke-RestMethod -Uri "http://localhost:5178/healthz"`) をテストします。 |
| **コンテナーから 500 内部サーバー エラーが返される** | 詳細なエラーのコンテナー ログを表示する: `docker logs agentid-sdk`。 一般的な原因: `appsettings.json`の無効な JSON、正しくない証明書パス、間違った証明書パスワード、または TenantId/ClientId 値がありません。 |
| **証明書が見つからないエラー** | PFX ファイルが正しくコピーされたことを確認します: `docker exec agentid-sdk ls -la /app/agentid-client-certificate.pfx`。 見つからない場合は、もう一度コピーします: `docker cp agentid-client-certificate.pfx agentid-sdk:/app/agentid-client-certificate.pfx` して再起動します: `docker restart agentid-sdk`。 |
| **"無効なトークン" または "対象ユーザーの検証に失敗しました" エラー** | トークンの対象ユーザー (`aud` 要求) がクライアント ID と一致していることを確認します。 `/validate` エンドポイントには、`api://<client-id>/access_as_user` スコープを使用します。 Microsoft Graph呼び出しの場合は、`User.Read` を使用します。 トークン キャッシュ ( `Remove-Item -Path "$env:USERPROFILE\.msal_token_cache.bin" -ErrorAction SilentlyContinue`) をクリアします。 |
| **appsettings.jsonが読み込まれない** | ファイルがコンテナーにコピーされたことを確認します: `docker exec agentid-sdk cat /app/appsettings.json`。 JSON が有効であることを確認します (コメントなし、適切な構文)。 ファイルが見つからないか正しくない場合は、もう一度コピーしてコンテナーを再起動します。 |
| **構成の変更後にコンテナーが起動しない** | コンテナーを停止して削除します: `docker stop agentid-sdk && docker rm agentid-sdk`。 「Entra ID認証 SDK (サイドカー) コンテナーをプルして実行する」セクションに従って、更新された構成ファイルでコンテナーを再度実行します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/quickstart-typescript"} -->
## クイック スタート: TypeScript で Microsoft Entra ID Auth SDK (サイドカー) を使用してユーザーをサインインさせ、ダウンストリーム API を呼び出す

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/quickstart-typescript
- Service: msal / microsoft-identity-web
- Article date: 2026-09-15
- Summary: TypeScript の Microsoft Entra ID Auth SDK (サイドカー) を使用してMicrosoft Graphなどのダウンストリーム API をユーザーにサインインし、呼び出す方法について説明します。

このクイック スタートでは、サンプル Web アプリを使用して、ユーザーまたはエージェントにサインインし、独自の ID を使用してダウンストリーム API を呼び出す方法を学習します。 サンプル アプリでは、Microsoft Entra ID Auth SDK (サイドカー) を使用して委任されたアクセスのユーザー トークンを検証し、Microsoft Graphなどのダウンストリーム API とのサービス間通信にアプリケーション ID を使用します。

### [前提条件]

- [18.x 以降Node.js](https://nodejs.org/en/download) インストールします。
- [Docker Desktop をインストールします](https://www.docker.com/products/docker-desktop/)。
- アクティブなサブスクリプションを持つAzure アカウント。 アカウントをまだお持ちでない場合は、 [無料でアカウントを作成してください](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- このAzure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 次のMicrosoft Entraのロールには、必要なアクセス許可が含まれます。

    - アプリケーション管理者
    - アプリケーション開発者
- 従業員テナント。 既定のディレクトリを使用するか、 [新しいテナントを設定](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)できます。

### Microsoft Entra アプリケーションを作成して構成する

クイックスタートの残りの部分を完了するには、まずアプリケーションをMicrosoft Entra IDに登録する必要があります。

#### アプリケーションの登録を作成する

アプリ登録を作成するには、次の手順に従います。

1. 少なくとも [Microsoft Entra 管理センター](https://entra.microsoft.com)[Application Developer](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer) としてサインインします。
2. 複数のテナントにアクセスできる場合は、上部メニューの **[設定]** アイコン  を使用して、アプリケーションを登録するテナントに切り替えます。
3. **Entra ID**&gt;**アプリの登録** に移動し、**新しい登録** を選択します。
4. **IDENTITY-client-app** など、アプリのわかりやすい*名前*を入力します。 アプリ ユーザーにはこの名前が表示され、いつでも変更できます。 同じ名前で複数のアプリ登録を行うことができます。
5. [ **サポートされているアカウントの種類] で**、アプリケーションを使用できるユーザーを指定します。 **ほとんどのアプリケーションに対してのみ、この組織ディレクトリのアカウント**を選択します。 各オプションの詳細については、表を参照してください。

    | サポートされているアカウントの種類 | Description |
    | --- | --- |
    | **この組織のディレクトリ内のアカウントのみ** | *テナント内の*ユーザー (またはゲスト) のみが使用するシングルテナント アプリの*場合*。 |
    | **任意の組織のディレクトリ内のアカウント** | *マルチテナント* アプリの場合、*any* Microsoft Entra テナントのユーザーがアプリケーションを使用できるようにする必要があります。 複数の組織に提供する予定のサービスとしてのソフトウェア (SaaS) アプリケーションに最適です。 |
    | **任意の組織ディレクトリおよび個人用 Microsoft アカウントのアカウント** | マルチテナント アプリの場合、組織と個人の両方のMicrosoft アカウントをサポートするアプリ (例: Skype、Xbox、Live、Hotmail)。 |
    | **個人Microsoft アカウント** | 個人のMicrosoft アカウント (Skype、Xbox、Live、Hotmail など) でのみ使用されるアプリの場合。 |
6. [ **登録** ] を選択してアプリの登録を完了します。

    [Image: Web ブラウザーでのMicrosoft Entra 管理センターのスクリーンショット。[アプリケーションの登録] ウィンドウが表示されます。]
7. アプリケーションの **[概要]** ページが表示されます。 後で使用するために、アプリケーションの [概要] ページから次の値を記録します。

    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID

    [Image: Web ブラウザーのMicrosoft Entra 管理センターのスクリーンショット。アプリ登録の [概要] ウィンドウが表示されます。]

#### リダイレクト URI を追加する

TypeScript サンプル アプリでは、ブラウザーベースのサインイン フローで対話型認証を使用します。 認証応答を処理するようにリダイレクト URI を構成します。

1. アプリの登録で、[ **管理**] で [ **認証**] を選択します。
2. **[プラットフォームの追加]** を選択します。
3. **[モバイルアプリケーションとデスクトップアプリケーション] を選択します**。
4. [ **カスタム リダイレクト URI] に**「 `http://localhost`」と入力します。
5. **設定**を選択します。

#### クライアント資格情報を追加する

Microsoft Entra ID認証 SDK (サイドカー) は、クライアント資格情報を使用してダウンストリーム API のトークンを認証および取得します。 ローカルの開発とテストでは、認証に自己署名証明書を使用します。

##### 自己署名証明書を生成する

管理者として PowerShell を実行し、次のコマンドを使用して自己署名証明書を生成します。

```powershell
# Generate a self-signed certificate
$cert = New-SelfSignedCertificate `
    -Subject "CN=AgentID-Client-Certificate" `
    -CertStoreLocation "Cert:\CurrentUser\My" `
    -KeyExportPolicy Exportable `
    -KeySpec Signature `
    -KeyLength 2048 `
    -KeyAlgorithm RSA `
    -HashAlgorithm SHA256 `
    -NotAfter (Get-Date).AddDays(7)

# Export public key (CER) for upload to Azure
$cerPath = "agentid-client-certificate.cer"
Export-Certificate -Cert $cert -FilePath $cerPath

# Export private key (PFX) for the Entra ID Auth SDK (sidecar) container
# Replace <your-pfx-password> with a strong password and store it securely (for example, in a secret store).
$pfxPath = "agentid-client-certificate.pfx"
$certPassword = ConvertTo-SecureString -String "<your-pfx-password>" -Force -AsPlainText
Export-PfxCertificate -Cert $cert -FilePath $pfxPath -Password $certPassword

Write-Host "Certificate generated successfully!"
Write-Host "CER file (public key): $cerPath"
Write-Host "PFX file (private key): $pfxPath"
Write-Host "Certificate Thumbprint: $($cert.Thumbprint)"
```

PowerShell 出力に表示される証明書の拇印を記録します。 Microsoft Entra 管理センターの証明書がローカルにインストールされたものと一致することを確認するために必要です。

##### 証明書をMicrosoft Entra IDにアップロードする

現在のディレクトリに作成された `.cer` ファイルをMicrosoft Entra 管理センターにアップロードするには、次の手順に従います。

1. Microsoft Entra 管理センターでアプリの登録を開く
2. **[管理]** で、**[証明書とシークレット]** を選択します。
3. **証明書** タブで、**証明書のアップロード**を選択します。
4. 生成した `.cer` ファイル (たとえば、 `agentid-client-cert.cer`) を選択します。
5. 説明 ("AgentID ローカル開発証明書" など) を指定します。
6. [**] を選択し、[**] を追加します。
7. 表示された証明書の **拇印** を記録します (証明書生成の拇印と一致する必要があります)。

注

運用環境では、信頼された証明機関 (CA) によって発行された証明書を使用し、マネージド ID アクセスを使用してAzure Key Vaultに格納します。 自己署名証明書は、ローカルの開発とテストにのみ使用する必要があります。

#### API のアクセス許可を構成する

委任されたアクセス許可をMicrosoft Graphに構成するには、次の手順に従います。 これらのアクセス許可を使用すると、クライアント アプリケーションは、サインインしているユーザーの代わりに、メールの読み取りなどの操作を実行できます。

1. アプリの登録で、**Manage** で、**API アクセス許可**&gt;**アクセス許可の追加**&gt;**Microsoft Graph** を選択します。
2. **[委任されたアクセス許可]** を選択します。 Microsoft Graphでは、多くのアクセス許可が公開され、最もよく使用されるアクセス許可が一覧の一番上に表示されます。
3. [ **アクセス許可の選択**] で、 **User.Read** を選択して追加します。

#### アプリケーションのアクセス許可を構成する

Entra ID Auth SDK (サイドカー) が (ユーザー コンテキストなしで) 独自の ID を使用して API を呼び出すアプリケーション専用フローをテストするには、アプリケーションのアクセス許可を構成します。

1. **API のアクセス許可** ページで、**アクセス許可の追加**&gt;**Microsoft Graph** を選択します。
2. **[アプリケーションのアクセス許可]** を選択します。
3. [ **アクセス許可の選択**] で、 **User.Read.All** を検索して選択します。
4. **アクセス許可の追加** を選択します。
5. **[テナント]に管理者の同意を付与する** を選択し、確認します。

注

アプリケーションのアクセス許可には管理者の同意が必要です。 この手順を実行しないと、テスト セクションのアプリケーション専用エンドポイントは失敗します。

#### API を公開する (トークン検証テスト用)

(`/validate` スコープを使用して) アプリケーション専用に発行されたトークンを使用して、Entra ID認証 SDK (サイドカー) の`api://<application-client-id>/access_as_user` エンドポイントを呼び出すには、この手順を完了**する必要があります**。 委任されたアクセス許可を持つMicrosoft Graphシナリオのみをテストする場合は、このセクションをスキップできます。 必要なスコープを含む API を公開するには、次の手順に従います。

1. [ **管理**] で、[ **API の公開**] を選択します。
2. ページの上部で、**アプリケーション ID URI** の横にある **[追加]** を選択します。 この値の既定値は `api://<application-client-id>` です。 アプリ ID URI は、API のコードで参照するスコープのプレフィックスとして機能し、グローバルに一意である必要があります。 **保存** を選択します。
3. 次のように [ **スコープの追加]** を選択します。

    Microsoft Entra 管理センター のアプリ登録の [API の公開] ペインのスクリーンショット
4. 次に、[スコープの追加] ウィンドウで、次のようにスコープの属性 **を** 指定します。

    - **スコープ名**: `access_as_user`
    - **同意できるユーザー**: 管理者とユーザー
    - **管理者の同意の表示名**: Entra ID認証 SDK (サイドカー) にユーザーとしてアクセスする
    - **管理者の同意の説明**: サインインしているユーザーとして Entra ID Auth SDK (サイドカー) API へのアクセスを許可する
    - **状態**: 有効
5. **[スコープの追加]** を選択します。

### Microsoft Entra ID認証 SDK (サイドカー) を起動する

Microsoft Entra ID認証 SDK (サイドカー) は、トークンの取得、検証、および安全なダウンストリーム API 呼び出しを処理するコンテナー化された Web サービスです。 アプリケーションと共にコンパニオン コンテナーとして実行されるため、ID ロジックを専用サービスにオフロードできます。

#### 構成ファイルを作成する

Entra ID認証 SDK (サイドカー) には、Microsoft Entra アプリケーションに接続するための構成ファイルが必要です。 構成用の新しいディレクトリを作成し、 `appsettings.json` ファイルを作成します。

```powershell
# Create a directory for the Entra ID Auth SDK (sidecar) configuration
New-Item -ItemType Directory -Path "agentid-config" -Force
cd agentid-config

# Create the appsettings.json file
New-Item -ItemType File -Path "appsettings.json"
```

優先するテキスト エディターで `appsettings.json` を開き、次の構成を追加します。プレースホルダーの値は、Microsoft Entra アプリケーションの詳細に置き換えてください。

```json
{
    "AzureAd": {
        "Instance": "https://login.microsoftonline.com/",
        "TenantId": "YOUR_TENANT_ID_HERE",
        "ClientId": "YOUR_CLIENT_ID_HERE",
        "ClientCredentials": [
            {
                "SourceType": "Path",
                "CertificateStorePath": "agentid-client-certificate.pfx",
                "CertificateDistinguishedName": "<your-pfx-password>"
            }
        ]
    },
    "DownstreamApis": {
        "me": {
            "BaseUrl": "https://graph.microsoft.com/v1.0/",
            "RelativePath": "me",
            "Scopes": [ "User.Read" ]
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

#### Entra ID認証 SDK (サイドカー) コンテナーをプルして実行する

Entra ID認証 SDK (サイドカー) は、[Microsoft Container Registry (MCR](https://mcr.microsoft.com/en-us/artifact/mar/entra-sdk/auth-sidecar)) の事前構築済みコンテナー イメージとして使用できます。 コンテナー イメージをプルする前に、Docker Desktop が実行されていることを確認します。 Docker が実行されていない場合は、Docker Desktop を開き、状態が "Docker Desktop が実行されています" と表示されるまで待ちます。

構成ディレクトリに移動し、次のコマンドを実行します。

```powershell
# Navigate to your config directory
cd agentid-config

# Set the recommended sidecar image version
$sidecarVersion = "1.1.2-preview"
$sidecarImage = "mcr.microsoft.com/entra-sdk/auth-sidecar:${sidecarVersion}-azurelinux3.0-distroless"

# Pull the Entra ID Auth SDK (sidecar) container image from MCR
docker pull $sidecarImage

# Run the container
docker run -d `
    --name agentid-sdk `
    -p 5178:8080 `
    -e ASPNETCORE_ENVIRONMENT=Development `
    $sidecarImage

# Copy configuration files into the container
docker cp appsettings.json agentid-sdk:/app/appsettings.json
docker cp agentid-client-certificate.pfx agentid-sdk:/app/agentid-client-certificate.pfx

# Restart the container to apply the configuration
docker restart agentid-sdk
```

注

Windows ホストの場合は、コンテナーをプルして実行する前に`$sidecarImage = "mcr.microsoft.com/entra-sdk/auth-sidecar:${sidecarVersion}-windows"`を設定します。

次の Docker コマンドを使用して、Entra ID認証 SDK (サイドカー) コンテナーを管理できます。

- **コンテナー ログの表示**: `docker logs agentid-sdk`
- **リアルタイム ログを表示**する: `docker logs -f agentid-sdk`
- **コンテナーを停止します**。 `docker stop agentid-sdk`
- **コンテナーをもう一度起動します**。 `docker start agentid-sdk`
- **コンテナーを削除します**。 `docker rm agentid-sdk`

#### コンテナーが実行されていることを確認する

Entra ID Auth SDK (サイドカー) コンテナーが正常に実行されているかどうかは、ヘルス チェック エンドポイントを呼び出して確認できます`/healthz`:

```powershell
Invoke-RestMethod -Uri "http://localhost:5178/healthz" -ErrorAction SilentlyContinue
```

このエンドポイントは、`Healthy`を返します。これにより、Entra ID認証 SDK (サイドカー) が正しく実行されており、要求を処理する準備が整っています。 テスト中は、Entra ID認証 SDK (サイドカー) を終了しないでください。 TypeScript サンプル アプリからのすべての認証と API 呼び出しが機能するためには、コンテナーをバックグラウンドで実行し続ける必要があります。

### TypeScript サンプル アプリを実行する

TypeScript サンプル アプリでは、Microsoft Entra ID認証 SDK (サイドカー) を使用してユーザー トークンを検証する方法を示します。 アプリは、Entra ID認証 SDK (サイドカー) を介して受信要求を検証する Express.js サーバーです。 Entra ID認証 SDK (サイドカー) は、ユーザーに代わってMicrosoft Graphなどのダウンストリーム API を呼び出すこともできます。

#### サンプル アプリをクローンまたはダウンロードする

[TypeScript サンプル アプリをダウンロード](https://github.com/AzureAD/microsoft-identity-web/tree/master/tests/DevApps/SidecarAdapter/typescript) し、ローカル ディレクトリに展開します。 または、コマンド プロンプトを開き、目的のプロジェクトの場所に移動し、次のコマンドを実行して、リポジトリを複製します。

```powershell
git clone https://github.com/AzureAD/microsoft-identity-web.git
```

リポジトリを複製した後、TypeScript サンプル アプリに移動します。

```powershell
cd microsoft-identity-web/tests/DevApps/SidecarAdapter/typescript
```

TypeScript サンプル アプリは、Microsoft Entra ID認証 SDK (サイドカー) を使用して認証パターンを示すために連携する 3 つの主要なファイルで構成されています。

**sidecar.ts**: `SidecarClient` クラスを提供します。これは、Entra ID認証 SDK (サイドカー) コンテナーと通信する TypeScript クライアントです。 Entra ID認証 SDK (サイドカー) の`/Validate` エンドポイントにベアラー トークンを送信し、検証済みのトークンをユーザー要求と共に受け取り、トークン検証エラーを処理します。

**app.ts**: 受信要求を認証する Express.js Web サーバー。 承認ヘッダーからベアラー トークンまたはアプリ専用の SHR PoP 資格情報を抽出し、 `SidecarClient`を使用して検証します。 PoP の場合、サイドカーが要求バインディングを検証できるように、 `original-method` と `original-uri` を転送します。 サイドカーが資格情報を拒否した場合、サーバーはサイドカーの状態コードを伝達します。 サイドカー接続エラーでは 502 が返され、予期しないアプリケーション エラーでは 500 が返されます。 検証が成功すると、ダウンストリーム ルート ハンドラーで使用するために、 `req.sidecarValidation` を介して返された要求が要求オブジェクトにアタッチされます。

Important

開発サンプルは、着信 Express 要求から外部スキームとホストを派生させます。 運用環境で使用する前に、これらの値を信頼された構成からの正規の外部オリジンに置き換え、エンコードされた要求ターゲットを信頼されたサーバーまたはプロキシの境界に保持します。

**sidecar.test.ts**: 完全な認証フローを検証する自動統合テストが含まれています。 テスト スイートは、まず Express サーバーを起動してから、MSAL Node を使用して対話型ブラウザー認証を実行し、必要なスコープでアクセス トークンを取得します。 その後、取得したトークンを使用してサーバーに HTTP 要求を行い、Entra ID認証 SDK (サイドカー) がトークンを正しく検証してから、予期されるユーザー要求を返します。

#### 依存関係のインストール

TypeScript サンプル ディレクトリに移動し、必要なパッケージをインストールします。

```powershell
cd d:\SDKs\microsoft-identity-web\tests\DevApps\SidecarAdapter\typescript
npm install
```

#### サンプル アプリを構成する

サンプル アプリを実行する前に、次のようにアプリケーションの詳細を使用して構成します。

1. `sidecar.test.ts`を開き、クライアント ID、テナント ID、およびスコープをアプリの登録に合わせて更新します。
2. 環境変数の `.env` ディレクトリに`typescript` ファイルを作成します。

    ```powershell
    # Create .env file
    New-Item -ItemType File -Path ".env" -Force
    ```

    次の構成を `.env`に追加します。

    ```env
    PORT=5555
    SIDECAR_BASE_URL=http://localhost:5178
    ```

#### Express サーバーを起動する

`npm start`を実行して TypeScript サンプル アプリを起動します。 サーバーは `http://localhost:5555` で起動し、認証された要求を受け入れる準備ができています。 次のような出力が表示されます。

```text
Server listening on port 5555
Sidecar base URL: http://localhost:5178
```

このターミナル ウィンドウは開いたままにしておきます。 次のセクションでテスト要求を処理するには、Express サーバーの実行を続ける必要があります。

### TypeScript サンプル アプリをテストする

Entra ID認証 SDK (サイドカー) コンテナーと Express サーバーの両方が実行されたので、認証と API 呼び出しのシナリオをテストできます。

#### ユーザーが委任したアクセス許可を使用してテストする

このシナリオでは、ユーザーのサインイン、トークンの取得、そのトークンを使用した Express サーバーの呼び出しを行う方法を示します。

##### ユーザー トークンを取得する

このサンプルには、MSAL を使用してユーザー トークンを取得する自動テストが含まれています。 **新**しい PowerShell ウィンドウを開き (Express サーバーを実行したままにする)、次のコマンドを実行します。

```powershell
cd d:\SDKs\microsoft-identity-web\tests\DevApps\SidecarAdapter\typescript
npm test
```

このコマンドは、次の統合テストを実行します。

1. 対話型認証用のブラウザー ウィンドウを開きます
2. `api://<your-client-id>/access_as_user` スコープを持つアクセス トークンを取得します。
3. トークンを使用して Express サーバーを呼び出す
4. Entra ID認証 SDK (サイドカー) がトークンを正常に検証することを確認します

最初の実行時に、Microsoft Entra資格情報を使用してサインインするように求められます。 ブラウザー ウィンドウが自動的に開きます。 認証が成功したら、ブラウザーを閉じます。

##### curl を使用した手動テスト

手動テストを希望する場合は、トークンを取得し、Express サーバーを直接呼び出すことができます。

```powershell
# First, get a token (you'll need to implement token acquisition or extract from test output)
$token = "YOUR_ACCESS_TOKEN_HERE"

# Call the Express server
Invoke-RestMethod -Uri "http://localhost:5555/api/protected" `
    -Headers @{ Authorization = "Bearer $token" } `
    -Method Get
```

想定される応答は次のとおりです。

```json
message                                                  protocol token          claims
-------                                                  -------- -----          ------
Request authenticated via Microsoft Identity Web Sidecar Bearer   ***redacted*** @{aud=api://"Your client ID"; iss=https://sts.win…
```

#### アプリケーションのみの認証をテストする

このシナリオでは、ユーザー コンテキストなしでアプリケーションの独自の ID を使用してダウンストリーム API を呼び出す方法を示します。

PowerShell ウィンドウから、Entra ID認証 SDK (サイドカー) を直接呼び出して、アプリケーションのみのフローをテストします。

```powershell
# Call Microsoft Graph using application identity
Invoke-RestMethod -Uri "http://localhost:5178/DownstreamApiUnauthenticated/me" `
    -Method Get
```

このエンドポイント:

1. アプリケーションの証明書 ( `appsettings.json` で構成) を使用して認証します
2. Microsoft Graphのアプリ専用アクセス トークンを取得します
3. Graph API `/me` エンドポイントを呼び出します
4. サービス プリンシパル情報を返します

注

このシナリオでは、管理者の同意を得た `User.Read.All` アプリケーションのアクセス許可が必要です (クイック スタートで前に構成しました)。

#### カスタム ダウンストリーム API 呼び出しをテストする

カスタム ダウンストリーム API 構成は、Entra ID Auth SDK (サイドカー) の`appsettings.json`に追加することでテストできます。

```json
"DownstreamApis": {
    "me": {
        "BaseUrl": "https://graph.microsoft.com/v1.0/",
        "RelativePath": "me",
        "Scopes": [ "User.Read" ]
    },
    "users": {
        "BaseUrl": "https://graph.microsoft.com/v1.0/",
        "RelativePath": "users",
        "Scopes": [ "User.Read.All" ]
    }
}
```

次に、Entra ID認証 SDK (サイドカー) コンテナーを再起動し、新しいエンドポイントをテストします。

```powershell
# Restart container to reload configuration
docker restart agentid-sdk

# Test the new endpoint
Invoke-RestMethod -Uri "http://localhost:5178/DownstreamApiUnauthenticated/users" `
    -Method Get
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/scenarios/agent-autonomous-batch"} -->
## シナリオ: エージェントの自律バッチ処理

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/agent-autonomous-batch
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: ユーザー コンテキストなしで自律的なバッチ処理にエージェント ID を使用する方法について説明します。

エージェント ID を使用して自律的なバッチ処理を実装し、ユーザー コンテキストなしで操作を実行します。 このシナリオでは、大量のデータのバッチ処理、cron ジョブによるスケジュールされたタスク、ユーザー セッション外のバックグラウンド操作、セキュリティで保護されたサービスからシステムへのワークフローが可能になります。 このガイドでは、Microsoft Entra ID認証 SDK (サイドカー) を構成し、スケジュールされたジョブやキューベースの処理などの一般的なパターンを実装する方法について説明します。

### [前提条件]

- アクティブなサブスクリプションを持つAzure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/free/?WT.mc_id=A261C142F)。
- エージェント ID サポートが有効になっているお使いの環境にデプロイされた **Microsoft Entra ID Auth SDK (サイドカー)**。 セットアップ手順については [、インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation) を参照してください。
- ** Microsoft Entra ID** の登録アプリケーション - バッチ サービスの [Microsoft Entra 管理センター](https://entra.microsoft.com) に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/quickstart-webapp)」を参照してください。 記録：
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
    - 認証用のクライアント シークレットまたは証明書を作成する
    - バッチ ジョブがアクセスするダウンストリーム API のアプリケーションアクセス許可を構成する (Microsoft Graphアクセス許可など)
- Microsoft Entra ID - アカウントには、アプリケーションの登録、エージェント ID の構成、アプリケーションのアクセス許可の付与を行うアクセス許可が必要です。
- **ダウンストリーム API へのアクセス** - ターゲット API (Microsoft Graph など) にアクセスし、バッチ操作に必要なスコープで構成する必要があります。

### エージェント ID のセットアップ

エージェント ID の作成とフェデレーション ID 資格情報の構成の詳細については、[Microsoft エージェント ID プラットフォームのドキュメント](https://learn.microsoft.com/ja-jp/entra/agent-id/identity-platform)を参照してください。

#### 主要な構成要件

バッチ処理用にエージェント ID を設定する場合:

1. **フェデレーション ID 資格情報**: アプリケーションがシークレットを格納せずにトークンを取得できるようにワークロード ID フェデレーションを構成する
2. **アプリケーションのアクセス許可**: バッチ操作に必要な Microsoft Graph API アクセス許可 (またはその他のダウンストリーム API アクセス許可) のみをエージェント ID に付与します
3. **環境変数**: 実行中の Microsoft Entra ID Auth SDK (サイドカー) インスタンスを指すように`ENTRA_SDK_URL`を設定し、バッチ処理コードで使用するエージェント `CLIENT_ID`を格納します
4. **トークン スコープ**: Microsoft Entra ID認証 SDK (サイドカー) が、ユーザーの代わりにではなく、サービス プリンシパルのコンテキストでトークンを要求するように構成されていることを確認します

### Implementation

次のコード スニペットは、エージェント ID を使用して自律的なバッチ処理を実装する方法を示しています。 重要な原則は、エージェント ID を Microsoft Entra ID Auth SDK (サイドカー) に渡し、ユーザー委任トークンではなくアプリケーション トークンを要求することです。

#### TypeScript

バッチ操作を処理するために、エージェント ID を使用してアプリケーション トークンを要求します。

```typescript
async function processBatchWithAgent(
  incomingToken: string,
  agentIdentity: string
) {
  const sdkUrl = process.env.ENTRA_SDK_URL!;
  
  // Get users list using agent identity (autonomous)
  const response = await fetch(
    `${sdkUrl}/DownstreamApi/Graph?` +
    `AgentIdentity=${agentIdentity}&` +
    `optionsOverride.RelativePath=users&` +
    `optionsOverride.RequestAppToken=true`,
    {
      headers: {
        'Authorization': incomingToken
      }
    }
  );
  
  const result = await response.json();
  const users = JSON.parse(result.content);
  
  // Process each user
  for (const user of users.value) {
    await processUser(user);
  }
}

async function scheduledReportGeneration() {
  const agentIdentity = process.env.AGENT_CLIENT_ID!;
  const token = await getSystemToken();
  
  // Generate reports for all departments
  const departments = await getDepartments(token, agentIdentity);
  
  for (const dept of departments) {
    await generateDepartmentReport(token, agentIdentity, dept);
  }
}
```

#### Python

要求ライブラリを使用するPythonでの同等の実装を次に示します。

```python
import requests
import os
import json

def process_batch_with_agent(incoming_token: str, agent_identity: str):
    """Process batch using autonomous agent."""
    sdk_url = os.getenv('ENTRA_SDK_URL', 'http://localhost:5000')
    
    # Get users using agent identity
    response = requests.get(
        f"{sdk_url}/DownstreamApi/Graph",
        params={
            'AgentIdentity': agent_identity,
            'optionsOverride.RelativePath': 'users',
            'optionsOverride.RequestAppToken': 'true'
        },
        headers={'Authorization': incoming_token}
    )
    
    result = response.json()
    users = json.loads(result['content'])
    
    # Process each user
    for user in users['value']:
        process_user(user)
```

### バッチ処理パターン

さまざまなシナリオでは、さまざまなバッチ処理アプローチが必要です。 次のコード スニペットは、エージェント ID を利用する最も一般的な実装のパターンを提供します。

#### スケジュール化されたジョブ

特定の時刻にバッチ操作を実行する必要がある場合は、スケジュールされたジョブを使用します。

```typescript
// Cron-based batch processor
import cron from 'node-cron';

// Run every day at 2 AM
cron.schedule('0 2 * * *', async () => {
  console.log('Starting nightly batch process');
  
  try {
    await runAutonomousBatch(
      process.env.AGENT_CLIENT_ID!
    );
    console.log('Batch completed successfully');
  } catch (error) {
    console.error('Batch failed:', error);
  }
});
```

#### キューベースの処理

バッチ項目が非同期的または予測不能に到着する場合は、キューベースの処理を使用します。

```typescript
// Process messages from queue
async function processQueueMessages(queueClient, agentIdentity: string) {
  while (true) {
    const messages = await queueClient.receiveMessages(10);
    
    for (const message of messages) {
      try {
        await processMessage(message, agentIdentity);
        await queueClient.deleteMessage(message);
      } catch (error) {
        console.error('Message processing failed:', error);
      }
    }
    
    await sleep(5000);
  }
}
```

### ベスト プラクティス

1. **アプリケーションのアクセス許可を使用**する: 最小特権の原則に従って、バッチ操作に必要なアプリケーションのアクセス許可のみを付与します
2. **再試行ロジックを実装**する: 指数バックオフで一時的な障害を処理して信頼性を向上させる
3. **進行状況の監視**: バッチ ジョブの進行状況を追跡し、主要メトリックをログに記録してトラブルシューティングとパフォーマンス分析を有効にする
4. **スコープの制限**: 各操作に必要なアクセス許可のみを要求する
5. **監査操作**: 処理された内容とエージェントの詳細を含むすべてのエージェント アクションをログに記録します
6. **スロットリングの処理**: APIのレート制限を守り、適切なバックオフ戦略を実装する
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/scenarios/call-downstream-api"} -->
## シナリオ: ダウンストリーム API を呼び出す

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/call-downstream-api
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft Entra ID認証 SDK (サイドカー) を使用してトークンを取得し、ダウンストリーム API への HTTP 呼び出しを行う方法について説明します。

Microsoft Entra ID認証 SDK (サイドカー) を使用して、トークンの取得と HTTP 通信の両方を 1 回の操作で処理します。 SDK は、受信トークンをダウンストリーム API にスコープ指定されたトークンと交換し、HTTP 呼び出しを行い、応答を返します。 このガイドでは、ダウンストリーム API の構成、TypeScript とPythonでの呼び出しの実装、さまざまな HTTP メソッドの処理、再試行によるエラーの管理を行う方法について説明します。

### [前提条件]

- アクティブなサブスクリプションを持つAzure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/free/?WT.mc_id=A261C142F)。
- **Microsoft Entra ID Auth SDK (サイドカー)** がデプロイされ、環境内で実行されています。 セットアップ手順については [、インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation) を参照してください。
- SDKでは、呼び出すAPIのベースURLと必要なスコープを用いて**ダウンストリームAPIを構成**します。
- **認証されたクライアントからのベアラー トークン** - アプリケーションは、SDK に転送するクライアント アプリケーションからトークンを受け取ります。
- ** Microsoft Entra ID** のアクセス許可を適用する - アカウントには、アプリケーションを登録し、API アクセス許可を付与するためのアクセス許可が必要です。

### コンフィギュレーション

Microsoft Entra ID Auth SDK (サイドカー) 環境設定でダウンストリーム API を構成します。

```yaml
env:
- name: DownstreamApis__Graph__BaseUrl
  value: "https://graph.microsoft.com/v1.0"
- name: DownstreamApis__Graph__Scopes__0
  value: "User.Read"
- name: DownstreamApis__Graph__Scopes__1
  value: "Mail.Read"
```

この構成では、次を指定します。

- **BaseUrl**: ダウンストリーム API のルート エンドポイント
- **スコープ**: ダウンストリーム API へのアクセスに必要なアクセス許可

### TypeScript/Node.js

次の例は、TypeScript および Node.js アプリケーションからダウンストリーム API を呼び出す方法を示しています。 このコードは、再利用可能な関数と Express.jsとの統合の両方を示しています。

```typescript
interface DownstreamApiResponse {
  statusCode: number;
  headers: Record<string, string>;
  content: string;
}

async function callDownstreamApi(
  incomingToken: string,
  serviceName: string,
  relativePath: string,
  method: string = 'GET',
  body?: any
): Promise<any> {
  const sdkUrl = process.env.ENTRA_SDK_URL || 'http://localhost:5000';
  
  const url = new URL(`${sdkUrl}/DownstreamApi/${serviceName}`);
  url.searchParams.append('optionsOverride.RelativePath', relativePath);
  if (method !== 'GET') {
    url.searchParams.append('optionsOverride.HttpMethod', method);
  }
  
  const requestOptions: any = {
    method: method,
    headers: {
      'Authorization': incomingToken
    }
  };
  
  if (body) {
    requestOptions.headers['Content-Type'] = 'application/json';
    requestOptions.body = JSON.stringify(body);
  }
  
  const response = await fetch(url.toString(), requestOptions);
  
  if (!response.ok) {
    throw new Error(`SDK error: ${response.statusText}`);
  }
  
  const data = await response.json() as DownstreamApiResponse;
  
  if (data.statusCode >= 400) {
    throw new Error(`API error ${data.statusCode}: ${data.content}`);
  }
  
  return JSON.parse(data.content);
}

// Usage examples
async function getUserProfile(incomingToken: string) {
  return await callDownstreamApi(incomingToken, 'Graph', 'me');
}

async function listEmails(incomingToken: string) {
  return await callDownstreamApi(
    incomingToken,
    'Graph',
    'me/messages?$top=10&$select=subject,from,receivedDateTime'
  );
}

async function sendEmail(incomingToken: string, message: any) {
  return await callDownstreamApi(
    incomingToken,
    'Graph',
    'me/sendMail',
    'POST',
    { message }
  );
}
```

次の例では、ミドルウェアとルート ハンドラーを使用して、これらの関数を Express.js アプリケーションに統合する方法を示します。

```javascript
// Express.js API example
import express from 'express';

const app = express();
app.use(express.json());

app.get('/api/profile', async (req, res) => {
  try {
    const incomingToken = req.headers.authorization;
    if (!incomingToken) {
      return res.status(401).json({ error: 'No authorization token' });
    }
    
    const profile = await getUserProfile(incomingToken);
    res.json(profile);
  } catch (error) {
    console.error('Error:', error);
    res.status(500).json({ error: 'Failed to fetch profile' });
  }
});

app.get('/api/messages', async (req, res) => {
  try {
    const incomingToken = req.headers.authorization;
    if (!incomingToken) {
      return res.status(401).json({ error: 'No authorization token' });
    }
    
    const messages = await listEmails(incomingToken);
    res.json(messages);
  } catch (error) {
    console.error('Error:', error);
    res.status(500).json({ error: 'Failed to fetch messages' });
  }
});

app.post('/api/messages/send', async (req, res) => {
  try {
    const incomingToken = req.headers.authorization;
    if (!incomingToken) {
      return res.status(401).json({ error: 'No authorization token' });
    }
    
    const message = req.body;
    await sendEmail(incomingToken, message);
    res.json({ success: true });
  } catch (error) {
    console.error('Error:', error);
    res.status(500).json({ error: 'Failed to send message' });
  }
});

app.listen(8080, () => {
  console.log('Server running on port 8080');
});
```

### Python

次の例では、HTTP 処理のために要求ライブラリと Flask を使用して、Python アプリケーションからダウンストリーム API を呼び出す方法を示します。

```python
import os
import json
import requests
from typing import Dict, Any, Optional

def call_downstream_api(
    incoming_token: str,
    service_name: str,
    relative_path: str,
    method: str = 'GET',
    body: Optional[Dict[str, Any]] = None
) -> Any:
    """Call a downstream API via the Microsoft Entra ID Auth SDK (sidecar)."""
    sdk_url = os.getenv('ENTRA_SDK_URL', 'http://localhost:5000')
    
    params = {
        'optionsOverride.RelativePath': relative_path
    }
    
    if method != 'GET':
        params['optionsOverride.HttpMethod'] = method
    
    headers = {'Authorization': incoming_token}
    json_body = None
    
    if body:
        headers['Content-Type'] = 'application/json'
        json_body = body
    
    response = requests.request(
        method,
        f"{sdk_url}/DownstreamApi/{service_name}",
        params=params,
        headers=headers,
        json=json_body
    )
    
    if not response.ok:
        raise Exception(f"SDK error: {response.text}")
    
    data = response.json()
    
    if data['statusCode'] >= 400:
        raise Exception(f"API error {data['statusCode']}: {data['content']}")
    
    return json.loads(data['content'])

# Usage examples
def get_user_profile(incoming_token: str) -> Dict[str, Any]:
    return call_downstream_api(incoming_token, 'Graph', 'me')

def list_emails(incoming_token: str) -> Dict[str, Any]:
    return call_downstream_api(
        incoming_token,
        'Graph',
        'me/messages?$top=10&$select=subject,from,receivedDateTime'
    )

def send_email(incoming_token: str, message: Dict[str, Any]) -> None:
    call_downstream_api(
        incoming_token,
        'Graph',
        'me/sendMail',
        'POST',
        {'message': message}
    )
```

これらの関数を Flask アプリケーションに統合する場合は、次の例を使用できます。

```python
# Flask API example
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/profile')
def profile():
    incoming_token = request.headers.get('Authorization')
    if not incoming_token:
        return jsonify({'error': 'No authorization token'}), 401
    
    try:
        profile_data = get_user_profile(incoming_token)
        return jsonify(profile_data)
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': 'Failed to fetch profile'}), 500

@app.route('/api/messages')
def messages():
    incoming_token = request.headers.get('Authorization')
    if not incoming_token:
        return jsonify({'error': 'No authorization token'}), 401
    
    try:
        messages_data = list_emails(incoming_token)
        return jsonify(messages_data)
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': 'Failed to fetch messages'}), 500

@app.route('/api/messages/send', methods=['POST'])
def send_message():
    incoming_token = request.headers.get('Authorization')
    if not incoming_token:
        return jsonify({'error': 'No authorization token'}), 401
    
    try:
        message = request.json
        send_email(incoming_token, message)
        return jsonify({'success': True})
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': 'Failed to send message'}), 500

if __name__ == '__main__':
    app.run(port=8080)
```

### POST/PUT/PATCH リクエスト

`/DownstreamApi` エンドポイントは、HTTP メソッドと要求本文を渡すことによって変更操作をサポートします。 これらのパターンは、ダウンストリーム API でリソースを作成、更新、または削除する必要がある場合に使用します。

#### リソースの作成

```typescript
// POST example - Create a calendar event
async function createEvent(incomingToken: string, event: any) {
  return await callDownstreamApi(
    incomingToken,
    'Graph',
    'me/events',
    'POST',
    event
  );
}

// Usage
const newEvent = {
  subject: "Team Meeting",
  start: {
    dateTime: "2024-01-15T14:00:00",
    timeZone: "Pacific Standard Time"
  },
  end: {
    dateTime: "2024-01-15T15:00:00",
    timeZone: "Pacific Standard Time"
  }
};

const createdEvent = await createEvent(incomingToken, newEvent);
```

#### リソースの更新

```typescript
// PATCH example - Update user profile
async function updateProfile(incomingToken: string, updates: any) {
  return await callDownstreamApi(
    incomingToken,
    'Graph',
    'me',
    'PATCH',
    updates
  );
}

// Usage
await updateProfile(incomingToken, {
  mobilePhone: "+1 555 0100",
  officeLocation: "Building 2, Room 201"
});
```

### 高度なシナリオ

次のシナリオは、特殊なユース ケースの高度な構成を示しています。

#### カスタム ヘッダー

ダウンストリーム API 要求にカスタム ヘッダーを追加します。

```typescript
const url = new URL(`${sdkUrl}/DownstreamApi/MyApi`);
url.searchParams.append('optionsOverride.RelativePath', 'items');
url.searchParams.append('optionsOverride.CustomHeader.X-Custom-Header', 'custom-value');
url.searchParams.append('optionsOverride.CustomHeader.X-Request-Id', requestId);
```

#### スコープをオーバーライドする

既定で構成されたスコープとは異なるスコープを要求します。

```typescript
const url = new URL(`${sdkUrl}/DownstreamApi/Graph`);
url.searchParams.append('optionsOverride.RelativePath', 'me');
url.searchParams.append('optionsOverride.Scopes', 'User.ReadWrite');
url.searchParams.append('optionsOverride.Scopes', 'Mail.Send');
```

#### エージェント ID を用いた認証

エージェント ID を使用して、アプリケーションのアクセス許可を持つ API を呼び出します。

```typescript
const url = new URL(`${sdkUrl}/DownstreamApi/Graph`);
url.searchParams.append('optionsOverride.RelativePath', 'users');
url.searchParams.append('AgentIdentity', agentClientId);
url.searchParams.append('AgentUsername', 'admin@contoso.com');
```

### エラー処理

一時的な障害を適切に処理するために、指数バックオフを使用して再試行ロジックを実装します。

```typescript
async function callDownstreamApiWithRetry(
  incomingToken: string,
  serviceName: string,
  relativePath: string,
  method: string = 'GET',
  body?: any,
  maxRetries: number = 3
): Promise<any> {
  let lastError: Error;
  
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      return await callDownstreamApi(
        incomingToken,
        serviceName,
        relativePath,
        method,
        body
      );
    } catch (error) {
      lastError = error as Error;
      
      // Don't retry on client errors (4xx)
      if (error.message.includes('API error 4')) {
        throw error;
      }
      
      // Retry on server errors (5xx) or network errors
      if (attempt < maxRetries) {
        const delay = Math.pow(2, attempt) * 100;
        await new Promise(resolve => setTimeout(resolve, delay));
      }
    }
  }
  
  throw new Error(`Failed after ${maxRetries} retries: ${lastError!.message}`);
}
```

### AuthorizationHeader アプローチとの比較

Microsoft Entra ID認証 SDK (サイドカー) には、ダウンストリーム API を呼び出すための 2 つの方法が用意されています。 この比較を使用して、ニーズに最も適したアプローチを決定します。

#### 機能の比較

| 能力 | /DownstreamApi | /AuthorizationHeader |
| --- | --- | --- |
| トークンの取得 | SDK によって処理されます | SDK によって処理されます |
| HTTP 要求 | SDK によって処理されます | お客様の責任 |
| 応答の解析 | JSON 形式で包む | 直接 HTTP 応答 |
| カスタム ヘッダー | クエリ パラメーターを使用する | 完全な HTTP 制御 |
| 要求本文 | 自動的に転送される | フル コントロール |
| エラー処理 | SDK によってラップされたエラー | 標準 HTTP エラー |

#### 各アプローチを使用するタイミング

| 使用事例 | 勧告 | 最適な対象者 |
| --- | --- | --- |
| 従来のパターンを使用した標準 REST API 呼び出し | `/DownstreamApi` | GET、POST、PUT、PATCH、DELETE 操作。定型句の削減 |
| カスタム構成を必要とする複雑な HTTP クライアント | `/AuthorizationHeader` | 特殊な要求/応答処理。きめ細かい制御 |
| 必要な HTTP エラー コードとヘッダーへの直接アクセス | `/AuthorizationHeader` | 低レベルの HTTP 動作制御を必要とするアプリケーション |
| シンプルで迅速な統合の優先順位付け | `/DownstreamApi` | 低レベルの制御よりもシンプルさを優先するアプリケーション |

### ベスト プラクティス

1. **HTTP クライアントを再利用**する: 接続のオーバーヘッドを回避するために 1 回作成して再利用する
2. **エラー処理を実装**する: 指数バックオフを伴う一時的な障害の再試行ロジックを追加する
3. **状態コードの確認**: 応答コンテンツを解析する前に、常に状態コードを確認してください
4. **タイムアウトの設定**: 要求のハングを防ぐために適切な要求タイムアウトを構成する
5. **関連付け ID を含める**: エンド ツー エンドトレースの一意の識別子を持つすべての要求をログに記録する
6. **入力の検証**: ダウンストリーム API に送信する前にデータをサニタイズして検証する
7. **パフォーマンスの監視**: API 呼び出しの待機時間と失敗率を追跡して監視可能
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/scenarios/long-running-on-behalf"} -->
## シナリオ: 長時間実行の代理(OBO)

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/long-running-on-behalf
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: 操作がトークンの有効期間を超えて拡張される、実行時間の長い OBO シナリオを実装する方法について説明します。

Microsoft Entra ID認証 SDK (サイドカー) を使用してトークンを自動的に更新することで、ユーザーのトークンの有効期間を超える実行時間の長い操作を実装します。 このガイドでは、ユーザー コンテキストを格納し、バックグラウンド処理を実装し、トークンの有効期限を処理する方法について説明します。

### [前提条件]

- アクティブなサブスクリプションを持つAzure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/free/?WT.mc_id=A261C142F)。
- **Microsoft Entra ID Auth SDK (サイドカー)** がデプロイされ、更新トークンのサポートが有効になっている状態で実行されます。 セットアップ手順については [、インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation) を参照してください。
- ** Microsoft Entra ID** に登録されたアプリケーション - [Microsoft Entra 管理センター](https://entra.microsoft.com) に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/quickstart-webapp)」を参照してください。 記録：
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
    - [**API の公開**] セクションで**アプリ ID URI を**構成する
    - ダウンストリーム サービスの API アクセス許可を付与する (たとえば、タスクのMicrosoft Graphアクセス許可やバッチ ジョブアクセスレポート)
    - デバイス フローまたは同様のパターンを使用している場合は **、[パブリック クライアント フローを許可する]** を有効にする
- 実行時間の長い操作に適したスコープを持つ SDK で**構成されたダウンストリーム API**。
- 実行時間の長いバックグラウンド操作中にユーザー コンテキストを格納するための**ストレージ メカニズム** (データベース、キャッシュ、またはメッセージ キュー)。
- ** Microsoft Entra ID での適切な権限** - アカウントには、OBO フローを構成し、API 権限を付与できる権限が必要です。

### コンフィギュレーション

Microsoft Entra IDで更新トークンの有効期間を長く構成します。

```bash
# Set refresh token lifetime (via Microsoft Graph PowerShell)
Connect-MgGraph -Scopes "Policy.Read.All", "Policy.ReadWrite.ApplicationConfiguration"

# Create token lifetime policy (example: 90 days)
$params = @{
    Definition = @(
        '{"TokenLifetimePolicy":{"Version":1,"AccessTokenLifetime":"1:00:00","RefreshTokenMaxInactiveTime":"90.00:00:00","RefreshTokenMaxAge":"90.00:00:00"}}'
    )
    DisplayName = "LongRunningOBOPolicy"
    IsOrganizationDefault = $false
}

New-MgPolicyTokenLifetimePolicy -BodyParameter $params
```

### 実装パターン

実行時間の長い OBO シナリオには、操作の開始時にユーザー コンテキストを格納する、バックグラウンドで処理する、トークンの更新を自動的に処理する、という 3 つの重要なコンポーネントが必要です。

注

このセクションの TypeScript スニペットとPython スニペットは、例示の擬似コードです。 `ValidateToken`、`generateTaskId`、`storeUserContext`、`getUserContext`、`queueBackgroundTask`、`fetchData`、`generateReport`、`uploadToOneDrive`、`sendNotification`、`markTaskComplete`、`markTaskFailed`、`updateUserContext`、`isTokenExpiredError`などのヘルパー関数は、アプリケーション独自のストレージ、キュー、およびビジネス ロジックを表します。 それらをスタックの同等の実装に置き換えます。

#### ユーザー コンテキストを格納する

操作を開始するときに、ユーザーの ID とトークンを格納します。

```typescript
// When user initiates long-running task
interface UserContext {
  userId: string;
  userPrincipalName: string;
  originalToken: string;
  taskId: string;
  createdAt: Date;
}

async function initiateLongRunningTask(incomingToken: string): Promise<string> {
  // Extract user information from token
  const tokenClaims = ValidateToken(incomingToken);
  
  const taskId = generateTaskId();
  
  // Store user context
  const userContext: UserContext = {
    userId: tokenClaims.oid,
    userPrincipalName: tokenClaims.upn,
    originalToken: incomingToken,
    taskId: taskId,
    createdAt: new Date()
  };
  
  await storeUserContext(taskId, userContext);
  
  // Start background process
  await queueBackgroundTask(taskId);
  
  return taskId;
}
```

#### バックグラウンド処理

格納されているユーザー コンテキストを使用して、キューに登録されたタスクを処理します。

```typescript
async function processLongRunningTask(taskId: string) {
  // Retrieve user context
  const userContext = await getUserContext(taskId);
  
  // Use stored token with the SDK - refresh handled automatically
  try {
    // Step 1: Process data
    const data = await fetchData(userContext.originalToken);
    
    // Step 2: Generate report (may take hours)
    const report = await generateReport(data);
    
    // Step 3: Upload to user's OneDrive
    await uploadToOneDrive(userContext.originalToken, report);
    
    // Step 4: Send notification
    await sendNotification(userContext.originalToken, userContext.userId);
    
    await markTaskComplete(taskId);
  } catch (error) {
    // Handle token expiration
    if (isTokenExpiredError(error)) {
      await markTaskFailed(taskId, 'User token expired and could not be refreshed');
    } else {
      await markTaskFailed(taskId, error.message);
    }
  }
}

async function uploadToOneDrive(token: string, report: Buffer) {
  // SDK automatically handles token refresh
  const response = await fetch(
    `${sidecarUrl}/DownstreamApi/Graph?optionsOverride.RelativePath=me/drive/root:/reports/report.pdf:/content`,
    {
      method: 'PUT',
      headers: {
        'Authorization': token,
        'Content-Type': 'application/pdf'
      },
      body: report
    }
  );
  
  return await response.json();
}
```

#### 定期的なトークン更新

有効期限が切れる前にトークンを自動的に更新します。

```typescript
// Proactively refresh tokens before expiration
async function refreshTokenPeriodically(taskId: string) {
  const userContext = await getUserContext(taskId);
  
  // Call SDK to refresh token
  const response = await fetch(
    `${sidecarUrl}/AuthorizationHeader/Graph`,
    {
      headers: {
        'Authorization': userContext.originalToken
      }
    }
  );
  
  if (response.ok) {
    const data = await response.json();
    // Extract new token
    const newToken = data.authorizationHeader;
    
    // Update stored context
    userContext.originalToken = newToken;
    await updateUserContext(taskId, userContext);
  }
}
```

### Pythonの例

次の例では、Flask または FastAPI を使用してPythonで実行時間の長いタスク プロセッサを示します。

```python
import asyncio
from datetime import datetime, timedelta
import requests
import os

class LongRunningTaskProcessor:
    def __init__(self, sidecar_url: str):
        self.sidecar_url = sidecar_url
    
    async def process_task(self, task_id: str, user_token: str):
        """Process a long-running task using the user's token."""
        try:
            # Step 1: Fetch data
            data = await self.fetch_data(user_token)
            
            # Step 2: Process (may take hours)
            await asyncio.sleep(3600)  # Simulate long processing
            result = await self.process_data(data)
            
            # Step 3: Upload result
            await self.upload_result(user_token, result)
            
            # Step 4: Notify user
            await self.notify_user(user_token, task_id)
            
        except Exception as e:
            print(f"Task {task_id} failed: {e}")
            # Handle failure
    
    async def fetch_data(self, token: str):
        """Fetch data from API - token refresh handled by the SDK."""
        response = requests.get(
            f"{self.sidecar_url}/DownstreamApi/Graph",
            params={'optionsOverride.RelativePath': 'me/messages'},
            headers={'Authorization': token}
        )
        response.raise_for_status()
        return response.json()
    
    async def upload_result(self, token: str, result):
        """Upload result to user's OneDrive."""
        response = requests.put(
            f"{self.sidecar_url}/DownstreamApi/Graph",
            params={'optionsOverride.RelativePath': 'me/drive/root:/results/output.json:/content'},
            headers={'Authorization': token},
            json=result
        )
        response.raise_for_status()
```

### トークンの有効期限処理

SDK を介して API を呼び出す場合は、トークンの有効期限など、一時的なエラーを処理するための再試行ロジックを実装します。

```typescript
async function callApiWithRetry(
  token: string,
  apiCall: (token: string) => Promise<any>,
  maxRetries: number = 3
): Promise<any> {
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      return await apiCall(token);
    } catch (error) {
      if (attempt < maxRetries) {
        // Wait and retry
        await new Promise(resolve => setTimeout(resolve, 1000 * attempt));
        continue;
      }
      throw error;
    }
  }
}
```

### ベスト プラクティスとセキュリティ

| 練習 | メリット |
| --- | --- |
| **最小コンテキストを格納する** | 操作を完了するために必要な重要なユーザー情報のみを保持する |
| **格納されているトークンを暗号化する** | 暗号化を使用して保存中のトークンを保護し、未承認のアクセスを防ぐ |
| **セキュリティで保護されたキー管理** | 暗号化キーにセキュリティで保護されたキー管理プラクティスを使用する |
| **コンテキストの有効期限を設定する** | 保存されているユーザー コンテキストに時間制限を実装して、無期限のストレージを回避する |
| **アクセス制御** | 保存されているユーザー コンテキストへのアクセスを承認されたプロセスのみに制限する |
| **更新エラーの処理** | 更新トークンの有効期限を検出し、ユーザーに適切に通知する |
| **トークンの使用状況を監視する** | 更新トークンの使用量を追跡して、トークンの有効期間と使用パターンを理解する |
| **監査ログ** | コンプライアンスとトラブルシューティングのために、すべてのトークン使用状況と実行時間の長い操作をログに記録する |
| **ユーザーの同意** | 開始する前に、実行時間の長い操作に対するユーザーの同意を取得して文書化する |
| **失効のサポート** | ユーザーが実行時間の長い操作を取り消し、トークン アクセスを取り消せるようにする |
| **ユーザーに通知する** | 特に操作が失敗した場合に、実行時間の長いタスクの状態をユーザーに通知する |
| **クリーンアップを実装する** | ストレージから完了したタスク コンテキストを削除して蓄積を防ぐ |

### 制限事項

- **更新トークンの有効期間**: 更新トークンの有効期間は最大 (通常は 90 日) であり、操作を実行できる期間が制限されます
- **ユーザーの同意の失効**: ユーザーはいつでも同意を取り消すことができるので、操作が失敗する
- **条件付きアクセスの変更**: 管理者が処理中に条件付きアクセス ポリシーを変更する場合がある
- **MFA の中断**: 多要素認証の要件によってトークンの更新が妨げられます
- **セッションの終了**: ユーザー セッションは、管理者またはセキュリティ ポリシーによって終了される可能性があります
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/scenarios/managed-identity"} -->
## シナリオ: マネージド ID の使用

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/managed-identity
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft Entra ID Auth SDK (サイドカー) で Azure マネージド ID を使用して資格情報管理を排除する方法について説明します。

Microsoft Entra ワークロード ID を使用すると、資格情報を保存することなく、Azure Kubernetes Service (AKS) 内のポッドを Microsoft Entra ID Auth SDK (サイドカー) に対して認証できます。 SDK はポッドのマネージド ID を使用してトークンを自動的に取得するため、クライアント シークレットや証明書が不要で、アプリケーションのセキュリティが維持されます。

Important

AKS の場合、Microsoft Entra ワークロード ID は **file ベースのトークン プロジェクション**`SignedAssertionFilePath` 資格情報の種類を使用します。 ワークロード ID webhook は、トークンをポッド内の `/var/run/secrets/azure/tokens/azure-identity-token` に自動的に投影します。 これは、 `SignedAssertionFromManagedIdentity` 資格情報の種類を使用する VM または App Services のクラシック マネージド ID とは異なります。

### [前提条件]

- アクティブなサブスクリプションを持つAzure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/free/?WT.mc_id=A261C142F)。
- OIDC 発行者とワークロード ID が有効になっている**Azure Kubernetes Service (AKS) クラスター**。 「 [クイック スタート: AKS クラスターをデプロイする」を](https://learn.microsoft.com/ja-jp/azure/aks/learn/quick-kubernetes-deploy-cli)参照してください。
- **Microsoft Entra ID Auth SDK (サイドカー)** コンテナー イメージを使用でき、デプロイする準備ができました。 セットアップ手順については [、インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation) を参照してください。
- Microsoft Entra ID - アカウントには、マネージド ID の作成と管理、フェデレーション ID 資格情報の作成、アプリケーションのアクセス許可の付与を行うアクセス許可が必要です。
- ポッドをデプロイし、Kubernetes リソースを作成するための AKS クラスター**への kubectl アクセス**。

### 設定手順

Microsoft Entra ID Auth SDK (サイドカー) を使用してマネージド ID Azure構成するには、次の手順に従います。

#### 1. AKS でワークロード ID を有効にする

ワークロード ID を有効にするには、OIDC 発行者とワークロード ID のサポートを使用して AKS クラスターを作成または更新します。

```bash
# Create or update AKS cluster with workload identity
az aks create \
  --resource-group myResourceGroup \
  --name myAKSCluster \
  --enable-oidc-issuer \
  --enable-workload-identity

# Get OIDC issuer URL
export AKS_OIDC_ISSUER=$(az aks show \
  --resource-group myResourceGroup \
  --name myAKSCluster \
  --query "oidcIssuerProfile.issuerUrl" -o tsv)
```

#### 2.マネージド ID を作成する

次に、AKS ポッドが Microsoft Entra ID 認証 SDK (サイドカー) に対する認証に使用するマネージド ID をAzureに作成する必要があります。

```bash
# Create managed identity
az identity create \
  --resource-group myResourceGroup \
  --name myapp-identity

# Get identity details
export IDENTITY_CLIENT_ID=$(az identity show \
  --resource-group myResourceGroup \
  --name myapp-identity \
  --query clientId -o tsv)

export IDENTITY_OBJECT_ID=$(az identity show \
  --resource-group myResourceGroup \
  --name myapp-identity \
  --query principalId -o tsv)
```

#### 3. アクセス許可を付与する

Microsoft Entra ID Auth SDK (サイドカー) を介してダウンストリーム API にアクセスするために必要な API アクセス許可をマネージド ID に付与します。

```bash
# Grant Microsoft Graph permissions
az ad app permission add \
  --id $IDENTITY_CLIENT_ID \
  --api 00000003-0000-0000-c000-000000000000 \
  --api-permissions e1fe6dd8-ba31-4d61-89e7-88639da4683d=Scope  # User.Read

# Grant admin consent
az ad app permission admin-consent --id $IDENTITY_CLIENT_ID
```

#### 4. フェデレーテッド ID 資格情報を作成する

AKS ワークロード ID とマネージド ID をリンクするためのフェデレーション ID 資格情報を作成します。

```bash
# Create federated credential for Kubernetes service account
az identity federated-credential create \
  --name myapp-federated-identity \
  --identity-name myapp-identity \
  --resource-group myResourceGroup \
  --issuer $AKS_OIDC_ISSUER \
  --subject system:serviceaccount:default:myapp-sa
```

#### 5. Kubernetes サービス アカウントを作成する

最後に、マネージド ID クライアント ID で注釈が付けられた Kubernetes サービス アカウントを作成します。

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: myapp-sa
  namespace: default
  annotations:
    azure.workload.identity/client-id: "<MANAGED_IDENTITY_CLIENT_ID>"
```

作成したら、kubectl を使用してサービス アカウントの構成を適用できます。

```bash
kubectl apply -f serviceaccount.yaml
```

### デプロイの構成

Microsoft Entra ID認証 SDK (サイドカー) をアプリケーションと共に Kubernetes ポッドにデプロイします。 SDK では、構成時にワークロード ID が自動的に使用されます。

#### ポッド構成の完了

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: myapp
  namespace: default
spec:
  replicas: 3
  selector:
    matchLabels:
      app: myapp
  template:
    metadata:
      labels:
        app: myapp
        azure.workload.identity/use: "true"  # Required for workload identity
    spec:
      serviceAccountName: myapp-sa
      containers:
      # Application container
      - name: app
        image: myregistry/myapp:latest
        ports:
        - containerPort: 8080
        env:
        - name: SIDECAR_URL
          value: "http://localhost:5000"
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
      
      # SDK container
      - name: sidecar
        image: mcr.microsoft.com/entra-sdk/auth-sidecar:1.0.0
        ports:
        - containerPort: 5000
        env:
        # Microsoft Entra ID Configuration
        - name: AzureAd__Instance
          value: "https://login.microsoftonline.com/"
        - name: AzureAd__TenantId
          value: "common"  # Or specific tenant ID
        - name: AzureAd__ClientId
          value: "<MANAGED_IDENTITY_CLIENT_ID>"
        
        # Client Credentials - Use SignedAssertionFilePath for workload identity
        - name: AzureAd__ClientCredentials__0__SourceType
          value: "SignedAssertionFilePath"
        
        # Downstream API Configuration
        - name: DownstreamApis__Graph__BaseUrl
          value: "https://graph.microsoft.com/v1.0"
        - name: DownstreamApis__Graph__Scopes
          value: "User.Read Mail.Read"
        
        # Logging
        - name: Logging__LogLevel__Default
          value: "Information"
        - name: Logging__LogLevel__Microsoft.Identity.Web
          value: "Information"
        
        resources:
          requests:
            memory: "128Mi"
            cpu: "100m"
          limits:
            memory: "256Mi"
            cpu: "250m"
        
        livenessProbe:
          httpGet:
            path: /healthz
            port: 5000
          initialDelaySeconds: 10
          periodSeconds: 10
        
        readinessProbe:
          httpGet:
            path: /healthz
            port: 5000
          initialDelaySeconds: 5
          periodSeconds: 5
```

#### ワークロード ID トークンプロジェクションのしくみ

Azure Workload Identity ラベル (`azure.workload.identity/use: "true"`) と適切に注釈が付けられたサービス アカウントを使用してポッドを構成すると、Azure Workload Identity webhook は自動的に次のようになります。

1. 環境変数をポッドに**挿入**します。

    - `AZURE_CLIENT_ID` - サービス アカウント注釈からのマネージド ID クライアント ID
    - `AZURE_TENANT_ID` テナントID（識別子）
    - `AZURE_FEDERATED_TOKEN_FILE` - 投影されたトークン ファイルへのパス (`/var/run/secrets/azure/tokens/azure-identity-token`)
2. **トークン ファイルを** ボリューム マウントとして投影します。 `/var/run/secrets/azure/tokens/azure-identity-token`
3. 有効期限が切れる前にトークンを**自動的に更新**する

SDK では、 `SignedAssertionFilePath` 資格情報の種類を使用して、この投影されたファイルの場所からトークンを読み取る。 このアプローチは、コンテナー化されたワークロード ID に固有であり、VM または App Services のクラシック マネージド ID とは異なります。

### 検証

ワークロード ID が適切に構成されていること、および Microsoft Entra ID 認証 SDK (サイドカー) が次の手順を使用してトークンを取得できることを確認します。

#### ワークロード ID のテスト

kubectl コマンドを使用して、ポッド ラベルとサービス アカウントの構成を確認します。

```bash
# Check pod labels
kubectl get pod -l app=myapp -o yaml | grep -A 5 "labels:"

# Verify service account
kubectl get pod -l app=myapp -o yaml | grep serviceAccountName

# Check SDK logs
kubectl logs -l app=myapp -c sidecar

# Test token acquisition
kubectl exec -it $(kubectl get pod -l app=myapp -o name | head -1) -c app -- \
  curl -H "Authorization: Bearer <test-token>" \
  http://localhost:5000/AuthorizationHeader/Graph
```

#### 環境変数を確認する

Azureワークロード ID 環境変数がポッドで正しく設定されていることを確認します。

```bash
# Check identity environment variables in pod
kubectl exec -it $(kubectl get pod -l app=myapp -o name | head -1) -c sidecar -- env | grep AZURE

# You should see:
# AZURE_CLIENT_ID=<managed-identity-client-id>
# AZURE_TENANT_ID=<tenant-id>
# AZURE_FEDERATED_TOKEN_FILE=/var/run/secrets/azure/tokens/azure-identity-token
```

### アプリケーション コード

Microsoft Entra ID認証 SDK (サイドカー) はポッドのマネージド ID を使用してMicrosoft Entra IDに対する認証を行うため、アプリケーションはクライアント シークレットや証明書を管理しません。 アプリケーションは引き続き受信ユーザー トークンを SDK に転送するため、On-Behalf-of (OBO) フローは適切なユーザーをターゲットにすることができますが、資格情報処理コードは必要ありません。

```typescript
// TypeScript example
async function getUserProfile(incomingToken: string) {
  const sidecarUrl = process.env.SIDECAR_URL!;

  const response = await fetch(
    `${sidecarUrl}/DownstreamApi/Graph?optionsOverride.RelativePath=me`,
    {
      method: 'POST',
      headers: {
        'Authorization': incomingToken
      }
    }
  );

  const result = await response.json();
  return JSON.parse(result.content);
}
```

### 複数の環境

開発環境と運用環境全体でさまざまな認証方法を管理します。

#### 発達

ローカル開発にクライアント シークレットを使用する - シークレットを安全に格納し、ソース管理にコミットしないようにします。

```yaml
# dev-secrets.yaml (local only, not committed)
apiVersion: v1
kind: Secret
metadata:
  name: sidecar-secrets-dev
type: Opaque
stringData:
  AzureAd__ClientCredentials__0__SourceType: "ClientSecret"
  AzureAd__ClientCredentials__0__ClientSecret: "<dev-client-secret>"
```

#### 生産

セキュリティで保護された資格情報のない認証には、運用環境でワークロード ID を使用します。

```yaml
# prod-serviceaccount.yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: myapp-sa-prod
  annotations:
    azure.workload.identity/client-id: "<prod-managed-identity-client-id>"
```

### トラブルシューティング

ワークロード ID と Microsoft Entra ID 認証 SDK (サイドカー) に関する一般的な問題を診断して解決します。

#### ポッドの起動に失敗する

ポッドのイベントとログを確認して、スタートアップ エラーを特定します。

```bash
# Check pod events
kubectl describe pod -l app=myapp

# Check SDK logs
kubectl logs -l app=myapp -c sidecar
```

一般的な問題:

- マネージド ID クライアント ID を持つサービス アカウントの注釈がありません
- ポッド ラベルがありません `azure.workload.identity/use: "true"`
- サービス アカウント注釈のクライアント ID が不正確か、不一致です

#### トークンの取得が失敗する

```bash
# Check logs for AADSTS errors
kubectl logs -l app=myapp -c sidecar | grep AADSTS
```

一般的な問題:

- フェデレーション資格情報 OIDC 発行者 URL がクラスターの発行者 URL と正確に一致しない
- サブジェクト パターンの不一致 ( `system:serviceaccount:<namespace>:<service-account>`であるべきです)
- マネージド ID に必要なアクセス許可がない、または管理者の同意が付与されていない
- サービス アカウントに適切なラベルまたは注釈が付けされていません

#### 環境変数が設定されていない

ワークロード ID ウェブフックが正しく設定され、ポッドが適切にミューテートされていることを確認します。

```bash
# Verify workload identity webhook is running
kubectl get pods -n kube-system | grep azure-workload-identity-webhook

# Check pod mutation
kubectl get pod -l app=myapp -o yaml | grep -A 10 "env:"
```

### ベスト プラクティス

マネージド ID を使用したセキュリティとオペレーショナル エクセレンスについては、次のプラクティスに従ってください。

- **環境ごとに個別の ID**: 開発、ステージング、運用に異なるマネージド ID を使用して、ID が侵害された場合の爆発半径を制限します。
- **最小特権の適用**: 各マネージド ID に必要なアクセス許可のみを付与し、定期的に監査して不要なアクセスを取り消します。
- **有効な診断ログ**: ID の使用状況を監視し、疑わしいパターンを検出するように、Microsoft Entra監査ログと SDK 診断ログを構成します。
- **アクセス許可を定期的に確認**する: 付与されたアクセス許可がアプリケーションに必要なままであることを定期的に検証します。
- **ドキュメントの管理**: 各マネージド ID に付与されたすべてのアクセス許可とその業務上の正当な理由を文書化します。
- **ステージングでのテスト**: 運用環境のデプロイ前に、ステージング環境でワークロード ID の構成を確認します。
- **適切なラベルを適用**する: マネージド ID ポッドに一貫性のある Kubernetes ラベル (`azure.workload.identity/use: "true"`) を使用して操作を簡略化します。

マネージド ID を使用すると、クライアント シークレットまたは証明書を管理したり、トークンを自動的に更新したり、Microsoft Entra IDで完全な監査証跡を提供したり、Azure RBAC とシームレスに統合したり、資格情報の公開リスクを軽減してセキュリティ体制を強化したりする必要がなくなります。

### 他のメソッドとの比較

マネージド ID と代替認証方法を比較します。

| メソッド | セキュリティ | 複雑さ | Maintenance |
| --- | --- | --- | --- |
| **ワークロードアイデンティティ** | 高 - リークまたはローテーションする共有シークレットのない有効期間の短いフェデレーション トークン。 | 中程度 — OIDC 発行者、連合資格情報、ポッドラベルの一度限りのセットアップ。 | 低 — トークンはプラットフォームによって自動的に発行され、ローテーションされます。 |
| 証明書 (Key Vault) | High — 秘密キーがKey Vaultを離れることはなく、アクセスは監査可能です。 | 中程度 — Key Vaultプロビジョニングとアクセス ポリシーが必要です。 | Moderate — 証明書を更新し、アクセス ポリシーを維持する必要があります。 |
| 証明書 (Kubernetes シークレット) | ミディアム — 秘密キーはクラスターに格納されており、RBAC と静止時のデータ暗号化に依存しています。 | 低 — 標準の Kubernetes シークレット リソースを使用します。 | 高 — 証明書を手動で更新して再配布する必要があります。 |
| クライアント シークレット | 低 - 漏えいに対して脆弱な有効期間の長い共有シークレット。 | 低 - シークレット値の格納のみが必要です。 | 高 - シークレットは頻繁にローテーションし、安全に配布する必要があります。 |

ワークロード ID は、共有シークレットを使用しないトークンベースの認証により、最高のセキュリティ評価を提供し、中程度のセットアップ作業が必要であり、他の方法と比較して継続的なメンテナンスが最小限必要です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/scenarios/obtain-authorization-header"} -->
## シナリオ: 承認ヘッダーを取得する

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/obtain-authorization-header
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft Entra ID認証 SDK (サイドカー) を使用して、ダウンストリーム API をスコープとした承認ヘッダーのトークンを交換する方法について説明します。

Microsoft Entra ID Auth SDK (サイドカー) の `/AuthorizationHeader` エンドポイントを使用して、受信したベアラー トークンを、ダウンストリーム API を対象とする認可ヘッダーに交換します。 この方法では、トークンの取得を SDK に委任しながら、HTTP 要求を完全に制御できます。

### [前提条件]

- アクティブなサブスクリプションを持つAzure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/free/?WT.mc_id=A261C142F)。
- **Microsoft Entra ID Auth SDK (サイドカー)** がデプロイされ、環境内で実行されています。 セットアップ手順については [、インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation) を参照してください。
- ベース URL とトークン交換に必要なスコープを使用して SDK で**構成されたダウンストリーム API**。
- **認証されたクライアントからのベアラー トークン** - アプリケーションは、ダウンストリーム API トークンと交換するクライアント アプリケーションからトークンを受け取ります。
- ** Microsoft Entra ID** のアクセス許可を適用する - アカウントには、アプリケーションを登録し、API アクセス許可を付与するためのアクセス許可が必要です。

### コンフィギュレーション

ベース URL、必要なスコープ、およびオプションの相対パスを使用して、Microsoft Entra ID Auth SDK (サイドカー) でダウンストリーム API を構成します。

```yaml
env:
- name: DownstreamApis__Graph__BaseUrl
  value: "https://graph.microsoft.com/v1.0"
- name: DownstreamApis__Graph__Scopes
  value: "User.Read Mail.Read"
```

### TypeScript/Node.js

Microsoft Entra ID認証 SDK (サイドカー) を呼び出し、承認ヘッダーを取得する TypeScript 関数を作成します。 その後、HTTP クライアントでこのヘッダーを使用して、ダウンストリーム API を呼び出すことができます。

```typescript
import fetch from 'node-fetch';

interface AuthHeaderResponse {
  authorizationHeader: string;
}

async function getAuthorizationHeader(
  incomingToken: string,
  serviceName: string
): Promise<string> {
  const sidecarUrl = process.env.SIDECAR_URL || 'http://localhost:5000';
  
  const response = await fetch(
    `${sidecarUrl}/AuthorizationHeader/${serviceName}`,
    {
      headers: {
        'Authorization': incomingToken
      }
    }
  );
  
  if (!response.ok) {
    throw new Error(`Failed to get authorization header: ${response.statusText}`);
  }
  
  const data = await response.json() as AuthHeaderResponse;
  return data.authorizationHeader;
}

// Usage example
async function getUserProfile(incomingToken: string) {
  // Get authorization header for Microsoft Graph
  const authHeader = await getAuthorizationHeader(incomingToken, 'Graph');
  
  // Use the authorization header to call Microsoft Graph
  const graphResponse = await fetch(
    'https://graph.microsoft.com/v1.0/me',
    {
      headers: {
        'Authorization': authHeader
      }
    }
  );
  
  return await graphResponse.json();
}
```

次の例では、ミドルウェアとルート ハンドラーを使用して、この関数を Express.js アプリケーションに統合する方法を示します。

```javascript
// Express.js middleware example
import express from 'express';

const app = express();

app.get('/api/profile', async (req, res) => {
  try {
    const incomingToken = req.headers.authorization;
    if (!incomingToken) {
      return res.status(401).json({ error: 'No authorization token provided' });
    }
    
    const profile = await getUserProfile(incomingToken);
    res.json(profile);
  } catch (error) {
    console.error('Error fetching profile:', error);
    res.status(500).json({ error: 'Failed to fetch profile' });
  }
});
```

### Python

次のスニペットは、Microsoft Entra ID認証 SDK (サイドカー) を呼び出し、承認ヘッダーを取得するPython関数を示しています。

```python
import os
import requests
from typing import Dict, Any

def get_authorization_header(incoming_token: str, service_name: str) -> str:
    """Get an authorization header from the SDK."""
    sidecar_url = os.getenv('SIDECAR_URL', 'http://localhost:5000')
    
    response = requests.get(
        f"{sidecar_url}/AuthorizationHeader/{service_name}",
        headers={'Authorization': incoming_token}
    )
    
    if not response.ok:
        raise Exception(f"Failed to get authorization header: {response.text}")
    
    data = response.json()
    return data['authorizationHeader']

def get_user_profile(incoming_token: str) -> Dict[str, Any]:
    """Get user profile from Microsoft Graph."""
    # Get authorization header for Microsoft Graph
    auth_header = get_authorization_header(incoming_token, 'Graph')
    
    # Use the authorization header to call Microsoft Graph
    graph_response = requests.get(
        'https://graph.microsoft.com/v1.0/me',
        headers={'Authorization': auth_header}
    )
    
    if not graph_response.ok:
        raise Exception(f"Graph API error: {graph_response.text}")
    
    return graph_response.json()
```

この関数を Flask アプリケーションに統合する場合は、次の例を使用できます。

```python
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/profile')
def profile():
    incoming_token = request.headers.get('Authorization')
    if not incoming_token:
        return jsonify({'error': 'No authorization token provided'}), 401
    
    try:
        profile_data = get_user_profile(incoming_token)
        return jsonify(profile_data)
    except Exception as e:
        print(f"Error fetching profile: {e}")
        return jsonify({'error': 'Failed to fetch profile'}), 500

if __name__ == '__main__':
    app.run(port=8080)
```

### Go

次に、Microsoft Entra ID認証 SDK (サイドカー) を呼び出し、承認ヘッダーを取得する Go 関数を示します。 この実装では、JSON 応答を解析し、ヘッダーを使用する方法を示します。

```go
package main

import (
    "encoding/json"
    "fmt"
    "io"
    "net/http"
    "os"
)

type AuthHeaderResponse struct {
    AuthorizationHeader string `json:"authorizationHeader"`
}

type UserProfile struct {
    DisplayName string `json:"displayName"`
    Mail        string `json:"mail"`
    UserPrincipalName string `json:"userPrincipalName"`
}

func getAuthorizationHeader(incomingToken, serviceName string) (string, error) {
    sidecarURL := os.Getenv("SIDECAR_URL")
    if sidecarURL == "" {
        sidecarURL = "http://localhost:5000"
    }
    
    url := fmt.Sprintf("%s/AuthorizationHeader/%s", sidecarURL, serviceName)
    
    req, err := http.NewRequest("GET", url, nil)
    if err != nil {
        return "", err
    }
    
    req.Header.Set("Authorization", incomingToken)
    
    client := &http.Client{}
    resp, err := client.Do(req)
    if err != nil {
        return "", err
    }
    defer resp.Body.Close()
    
    if resp.StatusCode != http.StatusOK {
        body, _ := io.ReadAll(resp.Body)
        return "", fmt.Errorf("failed to get authorization header: %s", string(body))
    }
    
    var authResp AuthHeaderResponse
    if err := json.NewDecoder(resp.Body).Decode(&authResp); err != nil {
        return "", err
    }
    
    return authResp.AuthorizationHeader, nil
}

func getUserProfile(incomingToken string) (*UserProfile, error) {
    // Get authorization header for Microsoft Graph
    authHeader, err := getAuthorizationHeader(incomingToken, "Graph")
    if err != nil {
        return nil, err
    }
    
    // Use the authorization header to call Microsoft Graph
    req, err := http.NewRequest("GET", "https://graph.microsoft.com/v1.0/me", nil)
    if err != nil {
        return nil, err
    }
    
    req.Header.Set("Authorization", authHeader)
    
    client := &http.Client{}
    resp, err := client.Do(req)
    if err != nil {
        return nil, err
    }
    defer resp.Body.Close()
    
    if resp.StatusCode != http.StatusOK {
        body, _ := io.ReadAll(resp.Body)
        return nil, fmt.Errorf("Graph API error: %s", string(body))
    }
    
    var profile UserProfile
    if err := json.NewDecoder(resp.Body).Decode(&profile); err != nil {
        return nil, err
    }
    
    return &profile, nil
}

// HTTP handler example
func profileHandler(w http.ResponseWriter, r *http.Request) {
    incomingToken := r.Header.Get("Authorization")
    if incomingToken == "" {
        http.Error(w, "No authorization token provided", http.StatusUnauthorized)
        return
    }
    
    profile, err := getUserProfile(incomingToken)
    if err != nil {
        fmt.Printf("Error fetching profile: %v\n", err)
        http.Error(w, "Failed to fetch profile", http.StatusInternalServerError)
        return
    }
    
    w.Header().Set("Content-Type", "application/json")
    json.NewEncoder(w).Encode(profile)
}

func main() {
    http.HandleFunc("/api/profile", profileHandler)
    fmt.Println("Server starting on :8080")
    http.ListenAndServe(":8080", nil)
}
```

### C# の実装

Microsoft Entra ID認証 SDK (サイドカー) を呼び出して承認ヘッダーを取得する C# クラスを作成します。 この実装では、ASP.NET Coreの依存関係の挿入を使用します。

```csharp
using System;
using System.Net.Http;
using System.Net.Http.Json;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

public class SidecarClient
{
    private readonly HttpClient _httpClient;
    private readonly string _sidecarUrl;
    
    public SidecarClient(IHttpClientFactory httpClientFactory, IConfiguration config)
    {
        _httpClient = httpClientFactory.CreateClient();
        _sidecarUrl = config["SIDECAR_URL"] ?? "http://localhost:5000";
    }
    
    public async Task<string> GetAuthorizationHeaderAsync(
        string incomingAuthorizationHeader, 
        string serviceName)
    {
        var request = new HttpRequestMessage(
            HttpMethod.Get,
            $"{_sidecarUrl}/AuthorizationHeader/{serviceName}"
        );
        
        request.Headers.Add("Authorization", incomingAuthorizationHeader);
        
        var response = await _httpClient.SendAsync(request);
        response.EnsureSuccessStatusCode();
        
        var result = await response.Content.ReadFromJsonAsync<AuthHeaderResponse>();
        return result.AuthorizationHeader;
    }
}

public record AuthHeaderResponse(string AuthorizationHeader);

public record UserProfile(string DisplayName, string Mail, string UserPrincipalName);

// Controller example
[ApiController]
[Route("api/[controller]")]
public class ProfileController : ControllerBase
{
    private readonly SidecarClient _sidecarClient;
    private readonly HttpClient _httpClient;
    
    public ProfileController(SidecarClient sidecarClient, IHttpClientFactory httpClientFactory)
    {
        _sidecarClient = sidecarClient;
        _httpClient = httpClientFactory.CreateClient();
    }
    
    [HttpGet]
    public async Task<ActionResult<UserProfile>> GetProfile()
    {
        var incomingToken = Request.Headers["Authorization"].ToString();
        if (string.IsNullOrEmpty(incomingToken))
        {
            return Unauthorized("No authorization token provided");
        }
        
        try
        {
            // Get authorization header for Microsoft Graph
            var authHeader = await _sidecarClient.GetAuthorizationHeaderAsync(
                incomingToken, 
                "Graph"
            );
            
            // Use the authorization header to call Microsoft Graph
            var request = new HttpRequestMessage(
                HttpMethod.Get,
                "https://graph.microsoft.com/v1.0/me"
            );
            request.Headers.Add("Authorization", authHeader);
            
            var response = await _httpClient.SendAsync(request);
            response.EnsureSuccessStatusCode();
            
            var profile = await response.Content.ReadFromJsonAsync<UserProfile>();
            return Ok(profile);
        }
        catch (Exception ex)
        {
            return StatusCode(500, $"Failed to fetch profile: {ex.Message}");
        }
    }
}
```

### 高度なシナリオ

Microsoft Entra ID認証 SDK (サイドカー) では、クエリ パラメーターを使用していくつかの高度なパターンがサポートされています。

#### スコープをオーバーライドする

構成とは異なる特定のスコープを要求します。

```typescript
const response = await fetch(
  `${sidecarUrl}/AuthorizationHeader/Graph?` +
  `optionsOverride.Scopes=User.Read&` +
  `optionsOverride.Scopes=Mail.Send`,
  {
    headers: { 'Authorization': incomingToken }
  }
);
```

#### マルチテナントのサポート

特定のユーザーのテナントをオーバーライドします。

```typescript
const response = await fetch(
  `${sidecarUrl}/AuthorizationHeader/Graph?` +
  `optionsOverride.AcquireTokenOptions.Tenant=${userTenantId}`,
  {
    headers: { 'Authorization': incomingToken }
  }
);
```

#### アプリケーション トークンを要求する

OBO の代わりにアプリケーション トークンを要求します。

```typescript
const response = await fetch(
  `${sidecarUrl}/AuthorizationHeader/Graph?` +
  `optionsOverride.RequestAppToken=true`,
  {
    headers: { 'Authorization': incomingToken }
  }
);
```

#### エージェント ID を用いた認証

委任にエージェント ID を使用します。

```typescript
const response = await fetch(
  `${sidecarUrl}/AuthorizationHeader/Graph?` +
  `AgentIdentity=${agentClientId}&` +
  `AgentUsername=${encodeURIComponent(userPrincipalName)}`,
  {
    headers: { 'Authorization': incomingToken }
  }
);
```

### エラー処理

一時的な障害と永続的な障害を区別するために、Microsoft Entra ID認証 SDK (サイドカー) を呼び出すときに、適切なエラー処理を実装します。

#### 一時的なエラーを処理する

一時的な障害に対して指数バックオフを使用して再試行ロジックを実装します。

```typescript
async function getAuthorizationHeaderWithRetry(
  incomingToken: string,
  serviceName: string,
  maxRetries = 3
): Promise<string> {
  let lastError: Error;
  
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      const response = await fetch(
        `${sidecarUrl}/AuthorizationHeader/${serviceName}`,
        {
          headers: { 'Authorization': incomingToken }
        }
      );
      
      if (response.ok) {
        const data = await response.json();
        return data.authorizationHeader;
      }
      
      // Don't retry on 4xx errors (client errors)
      if (response.status >= 400 && response.status < 500) {
        const error = await response.json();
        throw new Error(`Client error: ${error.detail || response.statusText}`);
      }
      
      // Retry on 5xx errors (server errors)
      lastError = new Error(`Server error: ${response.statusText}`);
      
      if (attempt < maxRetries) {
        // Exponential backoff
        await new Promise(resolve => 
          setTimeout(resolve, Math.pow(2, attempt) * 100)
        );
      }
    } catch (error) {
      lastError = error as Error;
      if (attempt < maxRetries) {
        await new Promise(resolve => 
          setTimeout(resolve, Math.pow(2, attempt) * 100)
        );
      }
    }
  }
  
  throw new Error(`Failed after ${maxRetries} retries: ${lastError.message}`);
}
```

### ベスト プラクティス

Microsoft Entra ID認証 SDK (サイドカー) から承認ヘッダーを取得する場合は、次のプラクティスに従います。

- **HTTP クライアントの再利用**: 1 つの HTTP クライアント インスタンスを作成し、呼び出しごとに新しいクライアントを作成するのではなく、要求間で再利用します。 これにより、パフォーマンスが向上し、接続プールが有効になります。
- **エラーを適切に処理**する: 一時的なエラー (5xx エラー) の再試行ロジックを実装しますが、構成の問題を示すクライアント エラー (4xx 応答) では直ちに失敗します。
- **適切なタイムアウトの設定**: 予想される待機時間に基づいて SDK 呼び出しのタイムアウトを構成します。 これにより、SDK が応答しない場合にアプリケーションがハングするのを防ぐことができます。
- **キャッシュ承認ヘッダー**: SDK への不要な呼び出しを減らすために、キャッシュは有効期間中に返されたヘッダーをキャッシュします。 キャッシュ時にトークンの有効期限を尊重します。
- **ログ関連付け ID**: SDK 応答からの関連付け ID をログに含めて、システム境界を越えた要求トレースを有効にします。
- **応答の検証**: 承認ヘッダーを使用する前に、常に応答状態コードを確認し、必須フィールドが存在することを検証します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/scenarios/signed-http-request"} -->
## シナリオ: 署名済み HTTP 要求 (SHR)

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/signed-http-request
- Service: msal / microsoft-identity-web
- Article date: 2026-09-15
- Summary: 所有証明トークンを使用してセキュリティを強化するために署名付き HTTP 要求を使用する方法について説明します。

Microsoft Entra ID認証 SDK (サイドカー) と共に署名済み HTTP 要求 (SHR) を使用して、所有証明 (PoP) トークン セキュリティを実装します。 PoP トークンはトークンを公開キーに暗号でバインドし、ダウンストリーム API を呼び出すときにトークンの盗難や攻撃の再生を防ぎます。

### [前提条件]

- アクティブなサブスクリプションを持つAzure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/free/?WT.mc_id=A261C142F)。
- **Microsoft Entra ID Auth SDK（サイドカー）** がデプロイされ、proof-of-possession サポートが有効化された状態で実行されている。 セットアップ手順については [、インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation) を参照してください。
- **RSA キー ペア** - 暗号化署名用の公開キーと秘密キーのペアを生成します。 公開キーは SDK で構成されますが、秘密キーはアプリケーションでセキュリティで保護されたままになります。
- **PoP トークンをサポートするダウンストリーム API** - ターゲット API は、所有証明トークンを検証し、公開キーを使用して署名を検証する必要があります。
- Microsoft Entra ID - アプリケーションを登録し、PoP 設定を構成するためのアクセス許可がアカウントに必要です。

### キー ペアを生成する

PoP トークンを実装する前に、RSA キー ペアを生成します。 秘密キーは要求に署名するためにアプリケーションに残り、公開キーは Microsoft Entra ID 認証 SDK (サイドカー) で構成されます。

```bash
# Generate RSA private key
openssl genrsa -out private.pem 2048

# Extract public key
openssl rsa -in private.pem -pubout -out public.pem

# Base64 encode public key for configuration
base64 -w 0 public.pem > public.pem.b64

# View base64-encoded key
cat public.pem.b64
```

### コンフィギュレーション

RSA 公開キーとダウンストリーム API 設定を使用して、Microsoft Entra ID Auth SDK (サイドカー) を構成します。 機密キーをセキュリティで保護された構成ストアに格納する:

#### SDK の構成

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: shr-keys
type: Opaque
data:
  public-key: <base64-encoded-public-key>

---
apiVersion: v1
kind: ConfigMap
metadata:
  name: sidecar-config
data:
  # ... other configuration ...
  DownstreamApis__SecureApi__BaseUrl: "https://api.contoso.com"
  DownstreamApis__SecureApi__Scopes: "api://secureapi/.default"
  DownstreamApis__SecureApi__AcquireTokenOptions__PopPublicKey: "<base64-public-key>"
```

### 使用例

アプリケーションで PoP トークンを使用するには、公開キーを指定して Microsoft Entra ID Auth SDK (サイドカー) から PoP トークンを要求し、それを API 要求に含めます。

#### TypeScript

```typescript
// Request PoP token
async function getPopToken(incomingToken: string, publicKey: string): Promise<string> {
  const sidecarUrl = process.env.SIDECAR_URL!;
  
  const response = await fetch(
    `${sidecarUrl}/AuthorizationHeader/SecureApi?` +
    `optionsOverride.AcquireTokenOptions.PopPublicKey=${encodeURIComponent(publicKey)}`,
    {
      headers: {
        'Authorization': incomingToken
      }
    }
  );
  
  const data = await response.json();
  return data.authorizationHeader; // Returns "PoP <pop-token>"
}

// Use PoP token with signed request
async function callSecureApi(incomingToken: string, publicKey: string, privateKey: string) {
  // Get PoP token from the SDK
  const popToken = await getPopToken(incomingToken, publicKey);
  
  // Make request to API with PoP token
  const response = await fetch('https://api.contoso.com/secure/data', {
    headers: {
      'Authorization': popToken
    }
  });
  
  return await response.json();
}
```

#### Python

```python
import base64
import requests
import os

def get_pop_token(incoming_token: str, public_key: str) -> str:
    """Get a PoP token from the SDK."""
    sidecar_url = os.getenv('SIDECAR_URL', 'http://localhost:5000')
    
    response = requests.get(
        f"{sidecar_url}/AuthorizationHeader/SecureApi",
        params={
            'optionsOverride.AcquireTokenOptions.PopPublicKey': public_key
        },
        headers={'Authorization': incoming_token}
    )
    
    response.raise_for_status()
    data = response.json()
    return data['authorizationHeader']

def call_secure_api(incoming_token: str, public_key_b64: str):
    """Call API with PoP token."""
    pop_token = get_pop_token(incoming_token, public_key_b64)
    
    response = requests.get(
        'https://api.contoso.com/secure/data',
        headers={'Authorization': pop_token}
    )
    
    return response.json()
```

### 要求ごとの SHR

異なる API またはスコープに異なる公開キーを指定することで、要求ごとに PoP 設定をオーバーライドできます。

```typescript
// Enable SHR for specific request
const response = await fetch(
  `${sidecarUrl}/AuthorizationHeader/Graph?` +
  `optionsOverride.AcquireTokenOptions.PopPublicKey=${encodeURIComponent(publicKey)}`,
  {
    headers: { 'Authorization': incomingToken }
  }
);
```

### キー管理

RSA キーを保護し、必要に応じてキーのローテーションを有効にするために、セキュリティで保護されたキー管理プラクティスを実装します。

#### セキュリティで保護されたキー ストレージ

Kubernetes シークレットを使用して RSA キーを安全に格納する:

```yaml
# Store keys in Kubernetes Secret
apiVersion: v1
kind: Secret
metadata:
  name: shr-keys
type: Opaque
data:
  public-key: <base64-encoded-public-key>
  private-key: <base64-encoded-private-key>

---
# Mount keys in application
volumes:
- name: shr-keys
  secret:
    secretName: shr-keys
    defaultMode: 0400

containers:
- name: app
  volumeMounts:
  - name: shr-keys
    mountPath: /keys
    readOnly: true
```

#### キーのローテーション

OpenSSL と更新構成を使用して、署名キーを定期的にローテーションします。

```bash
#!/bin/bash
# Script to rotate SHR keys

# Generate new key pair
openssl genrsa -out private-new.pem 2048
openssl rsa -in private-new.pem -pubout -out public-new.pem
base64 -w 0 public-new.pem > public-new.pem.b64

# Update Kubernetes secret
kubectl create secret generic shr-keys-new \
  --from-file=public-key=public-new.pem.b64 \
  --from-file=private-key=private-new.pem \
  --dry-run=client -o yaml | kubectl apply -f -

# Update deployment to use new keys
kubectl rollout restart deployment myapp
```

### PoP トークンの検証

ダウンストリーム API は、PoP トークンが正しく署名され、要求にバインドされていることを確認するために、PoP トークンを検証する必要があります。

1. トークンから抽出された公開キーを使用して JWT 署名を確認する
2. 標準的な JWT 要求 (発行者、対象ユーザー、有効期限) を検証する
3. `cnf`要求に予期される公開キーが含まれていることを確認します
4. `cnf`要求のキーを使用して、HTTP 要求の署名が一致することを検証します

Microsoft Entra ID Auth SDK（サイドカー）を使用して受信したアプリ専用の SHR PoP 資格情報を検証するには、[認可ヘッダーを検証する](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/validate-authorization-header)を参照してください。

### メリット

所有証明トークンを使用して署名付き HTTP 要求を実装すると、いくつかのセキュリティ上の利点があります。

- **トークン バインド**: 各トークンは、暗号化によって特定の公開キーにバインドされ、傍受された場合でも未承認の使用を防ぎます。
- **再生防止**: 攻撃者は、対応する秘密キーを所有していないと、キャプチャされたトークンを再生できません。
- **セキュリティ強化**: 機密性の高い操作やセキュリティの高い環境で特に重要なトークンの盗難に対する保護を提供します。
- **所有証明**: クライアントがトークンに対応する秘密キーを保持していることを暗号で証明します。

### ベスト プラクティス

署名付き HTTP 要求を実装する場合は、次のプラクティスに従って、セキュリティと運用の信頼性を維持します。

- **セキュリティで保護された秘密キー**: ログ、構成ファイル、またはコード リポジトリで秘密キーを公開しないでください。 キー コンテナーまたは構成管理システムを使用して安全に格納します。
- **キーを定期的にローテーション**する: キー交換スケジュールを実装して、潜在的なキー侵害の影響を最小限に抑えます。 ローテーション中に SDK とダウンストリーム API の両方を更新します。
- **Per-API キーの使用**: 1 つのキーが侵害された場合の影響を制限するために、異なる API またはセキュリティ ゾーンに対して異なるキー ペアを使用します。
- **使用状況の監視**: PoP トークンの使用状況を監査および監視して、疑わしいパターンや未承認のアクセス試行を検出します。
- **徹底的なテスト**: 運用環境にデプロイする前に PoP トークンの検証が正しく機能することを確認し、署名の検証と要求のバインディング チェックの両方に合格することを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/scenarios/using-from-python"} -->
## シナリオ: Pythonからの Microsoft Entra ID 認証 SDK (サイドカー) の使用

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/using-from-python
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft Entra ID Auth SDK (サイドカー) とPython アプリケーションを統合する方法について説明します。

Microsoft Entra ID認証 SDK (サイドカー) と統合してトークンを取得し、ダウンストリーム API を呼び出すPython クライアント ライブラリを作成します。 次に、このクライアントを Flask、FastAPI、または Django アプリケーションに統合して、認証された要求を処理します。

### [前提条件]

- アクティブなサブスクリプションを持つAzure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/free/?WT.mc_id=A261C142F)。
- **Python** (バージョン 3.7 以降)、pip が開発用コンピューターにインストールされています。
- **Microsoft Entra ID Auth SDK (サイドカー)** がデプロイされ、環境内で実行されています。 セットアップ手順については [、インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation) を参照してください。
- ベース URL と必要なスコープを使用して SDK で**構成されたダウンストリーム API**。
- ** Microsoft Entra ID** のアクセス許可を適用する - アカウントには、アプリケーションを登録し、API アクセス許可を付与するためのアクセス許可が必要です。

### 設定

クライアント ライブラリを作成する前に、HTTP 要求を行うのに必要な依存関係をインストールします。

```bash
pip install requests
```

### クライアント ライブラリの実装

Microsoft Entra ID認証 SDK (サイドカー) への HTTP 呼び出しをラップする再利用可能なクライアント クラスを作成します。 このクラスは、トークン転送、要求構成、およびエラー処理を処理します。

```python
# sidecar_client.py
import os
import json
import requests
from typing import Dict, Any, Optional, List
from urllib.parse import urlencode

class SidecarClient:
    """Client for interacting with the Microsoft Entra ID Auth SDK (sidecar)."""
    
    def __init__(self, base_url: Optional[str] = None, timeout: int = 10):
        self.base_url = base_url or os.getenv('SIDECAR_URL', 'http://localhost:5000')
        self.timeout = timeout
    
    def get_authorization_header(
        self,
        incoming_token: str,
        service_name: str,
        scopes: Optional[List[str]] = None,
        tenant: Optional[str] = None,
        agent_identity: Optional[str] = None,
        agent_username: Optional[str] = None
    ) -> str:
        """Get authorization header from the SDK."""
        params = {}
        
        if scopes:
            params['optionsOverride.Scopes'] = scopes
        
        if tenant:
            params['optionsOverride.AcquireTokenOptions.Tenant'] = tenant
        
        if agent_identity:
            params['AgentIdentity'] = agent_identity
            if agent_username:
                params['AgentUsername'] = agent_username
        
        response = requests.get(
            f"{self.base_url}/AuthorizationHeader/{service_name}",
            params=params,
            headers={'Authorization': incoming_token},
            timeout=self.timeout
        )
        
        response.raise_for_status()
        data = response.json()
        return data['authorizationHeader']
    
    def call_downstream_api(
        self,
        incoming_token: str,
        service_name: str,
        relative_path: str,
        method: str = 'GET',
        body: Optional[Dict[str, Any]] = None,
        scopes: Optional[List[str]] = None
    ) -> Any:
        """Call downstream API via the SDK."""
        params = {'optionsOverride.RelativePath': relative_path}
        
        if method != 'GET':
            params['optionsOverride.HttpMethod'] = method
        
        if scopes:
            params['optionsOverride.Scopes'] = scopes
        
        headers = {'Authorization': incoming_token}
        json_body = None
        
        if body:
            headers['Content-Type'] = 'application/json'
            json_body = body
        
        response = requests.request(
            method,
            f"{self.base_url}/DownstreamApi/{service_name}",
            params=params,
            headers=headers,
            json=json_body,
            timeout=self.timeout
        )
        
        response.raise_for_status()
        data = response.json()
        
        if data['statusCode'] >= 400:
            raise Exception(f"API error {data['statusCode']}: {data['content']}")
        
        return json.loads(data['content'])

# Usage
sidecar = SidecarClient(base_url='http://localhost:5000')

# Get authorization header
auth_header = sidecar.get_authorization_header(token, 'Graph')

# Call API
profile = sidecar.call_downstream_api(token, 'Graph', 'me')
```

### Flask の統合

ヘルパー関数で受信トークンを抽出し、それをルート ハンドラーで使用してダウンストリーム API を呼び出すことで、クライアント ライブラリを Flask アプリケーションに統合します。

```python
from flask import Flask, request, jsonify
from sidecar_client import SidecarClient

app = Flask(__name__)
sidecar = SidecarClient()

def get_token():
    """Extract token from request."""
    token = request.headers.get('Authorization')
    if not token:
        raise ValueError('No authorization token provided')
    return token

@app.route('/api/profile')
def profile():
    try:
        token = get_token()
        profile_data = sidecar.call_downstream_api(
            token,
            'Graph',
            'me'
        )
        return jsonify(profile_data)
    except ValueError as e:
        return jsonify({'error': str(e)}), 401
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/messages')
def messages():
    try:
        token = get_token()
        messages_data = sidecar.call_downstream_api(
            token,
            'Graph',
            'me/messages?$top=10'
        )
        return jsonify(messages_data)
    except ValueError as e:
        return jsonify({'error': str(e)}), 401
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/messages/send', methods=['POST'])
def send_message():
    try:
        token = get_token()
        message = request.json
        
        result = sidecar.call_downstream_api(
            token,
            'Graph',
            'me/sendMail',
            method='POST',
            body={'message': message}
        )
        
        return jsonify({'success': True, 'result': result})
    except ValueError as e:
        return jsonify({'error': str(e)}), 401
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
```

### FastAPI の統合

FastAPI アプリケーションの場合は、依存関係挿入システムと `Header` 依存関係を使用して、承認トークンを抽出して検証してから、それをルーティング ハンドラーに渡します。

```python
from fastapi import FastAPI, Header, HTTPException
from sidecar_client import SidecarClient
from typing import Optional

app = FastAPI()
sidecar = SidecarClient()

async def get_token(authorization: Optional[str] = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="No authorization token")
    return authorization

@app.get("/api/profile")
async def get_profile(token: str = Depends(get_token)):
    try:
        return sidecar.call_downstream_api(token, 'Graph', 'me')
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/messages")
async def get_messages(token: str = Depends(get_token)):
    try:
        return sidecar.call_downstream_api(
            token,
            'Graph',
            'me/messages?$top=10'
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

### Django の統合

Django アプリケーションの場合は、要求ヘッダーから承認トークンを抽出し、それを使用してダウンストリーム API を呼び出すビュー クラスを作成します。

```python
# views.py
from django.http import JsonResponse
from django.views import View
from sidecar_client import SidecarClient

sidecar = SidecarClient()

class ProfileView(View):
    def get(self, request):
        token = request.META.get('HTTP_AUTHORIZATION')
        if not token:
            return JsonResponse({'error': 'No authorization token'}, status=401)
        
        try:
            profile = sidecar.call_downstream_api(token, 'Graph', 'me')
            return JsonResponse(profile)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

class MessagesView(View):
    def get(self, request):
        token = request.META.get('HTTP_AUTHORIZATION')
        if not token:
            return JsonResponse({'error': 'No authorization token'}, status=401)
        
        try:
            messages = sidecar.call_downstream_api(
                token,
                'Graph',
                'me/messages?$top=10'
            )
            return JsonResponse(messages)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
```

### 上級: requests.Session の使用

パフォーマンスと回復性を向上させるには、再試行ロジックで `requests.Session` オブジェクトを使用します。 この方法では、一時的な障害と接続プールの自動再試行を有効にして、オーバーヘッドを削減します。

```python
import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

class SidecarClient:
    def __init__(self, base_url: Optional[str] = None):
        self.base_url = base_url or os.getenv('SIDECAR_URL', 'http://localhost:5000')
        
        # Configure session with retry logic
        self.session = requests.Session()
        retry = Retry(
            total=3,
            backoff_factor=0.3,
            status_forcelist=[500, 502, 503, 504]
        )
        adapter = HTTPAdapter(max_retries=retry)
        self.session.mount('http://', adapter)
        self.session.mount('https://', adapter)
    
    def call_downstream_api(self, token, service_name, relative_path, **kwargs):
        # Use self.session instead of requests
        response = self.session.get(...)
        return response
```

### ベスト プラクティス

Pythonから Microsoft Entra ID Auth SDK (サイドカー) を使用する場合は、次のプラクティスに従って、信頼性と保守性に優れたアプリケーションを構築します。

- **クライアント インスタンスの再利用**: 1 つの `SidecarClient` インスタンスを作成し、要求ごとに新しいインスタンスを作成するのではなく、アプリケーション全体で再利用します。 これにより、パフォーマンスとリソースの使用量が向上します。
- **適切なタイムアウトの設定**: ダウンストリーム API の待機時間に基づいて要求タイムアウトを構成します。 これにより、SDK またはダウンストリーム サービスの速度が低下した場合に、アプリケーションが無期限にハングすることを防ぐことができます。
- **エラー処理を実装**する: 特に一時的なエラーの場合は、適切なエラー処理と再試行ロジックを追加します。 クライアント エラー (4xx) とサーバー エラー (5xx) を区別して、適切な応答を判断します。
- **型ヒントを使用**する: コードをわかりやすくし、開発時にエラーをキャッチするために、関数パラメーターと戻り値に型ヒントを追加します。
- **接続プールを有効にする**: 要求間で接続を再利用するために `requests.Session` オブジェクトを使用します。これにより、オーバーヘッドが軽減され、複数の API 呼び出しのスループットが向上します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/scenarios/using-from-typescript"} -->
## シナリオ: TypeScript から Microsoft Entra ID Auth SDK (サイドカー) を使用する

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/using-from-typescript
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft Entra ID Auth SDK (サイドカー) と TypeScript および Node.js アプリケーションを統合する方法について説明します。

トークンを取得し、ダウンストリーム API を呼び出すために、Microsoft Entra ID Auth SDK (サイドカー) と統合する TypeScript/Node.js クライアント ライブラリを作成します。 次に、認証された API 要求を処理するために、このクライアントを Express.js または NestJS アプリケーションに統合します。

### [前提条件]

- アクティブなサブスクリプションを持つAzure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/free/?WT.mc_id=A261C142F)。
- npm が開発用コンピューターにインストールされている **Node.js** (バージョン 14 以降)。
- **Microsoft Entra ID Auth SDK (サイドカー)** がデプロイされ、環境内で実行されています。 セットアップ手順については [、インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation) を参照してください。
- ベース URL と必要なスコープを使用して SDK で**構成されたダウンストリーム API**。
- ** Microsoft Entra ID** のアクセス許可を適用する - アカウントには、アプリケーションを登録し、API アクセス許可を付与するためのアクセス許可が必要です。

### 設定

クライアント ライブラリを作成する前に、HTTP 要求を行うのに必要な依存関係をインストールします。

```bash
npm install node-fetch
npm install --save-dev @types/node-fetch
```

### クライアント ライブラリの実装

Microsoft Entra ID認証 SDK (サイドカー) への HTTP 呼び出しをラップする再利用可能なクライアント クラスを作成します。 このクラスは、トークン転送、要求構成、およびエラー処理を処理します。

```typescript
// sidecar-client.ts
import fetch from 'node-fetch';

export interface SidecarConfig {
  baseUrl: string;
  timeout?: number;
}

export class SidecarClient {
  private readonly baseUrl: string;
  private readonly timeout: number;
  
  constructor(config: SidecarConfig) {
    this.baseUrl = config.baseUrl || process.env.SIDECAR_URL || 'http://localhost:5000';
    this.timeout = config.timeout || 10000;
  }
  
  async getAuthorizationHeader(
    incomingToken: string,
    serviceName: string,
    options?: {
      scopes?: string[];
      tenant?: string;
      agentIdentity?: string;
      agentUsername?: string;
    }
  ): Promise<string> {
    const url = new URL(`${this.baseUrl}/AuthorizationHeader/${serviceName}`);
    
    if (options?.scopes) {
      options.scopes.forEach(scope => 
        url.searchParams.append('optionsOverride.Scopes', scope)
      );
    }
    
    if (options?.tenant) {
      url.searchParams.append('optionsOverride.AcquireTokenOptions.Tenant', options.tenant);
    }
    
    if (options?.agentIdentity) {
      url.searchParams.append('AgentIdentity', options.agentIdentity);
      if (options.agentUsername) {
        url.searchParams.append('AgentUsername', options.agentUsername);
      }
    }
    
    const response = await fetch(url.toString(), {
      headers: { 'Authorization': incomingToken },
      signal: AbortSignal.timeout(this.timeout)
    });
    
    if (!response.ok) {
      throw new Error(`SDK error: ${response.statusText}`);
    }
    
    const data = await response.json();
    return data.authorizationHeader;
  }
  
  async callDownstreamApi<T>(
    incomingToken: string,
    serviceName: string,
    relativePath: string,
    options?: {
      method?: string;
      body?: any;
      scopes?: string[];
    }
  ): Promise<T> {
    const url = new URL(`${this.baseUrl}/DownstreamApi/${serviceName}`);
    url.searchParams.append('optionsOverride.RelativePath', relativePath);
    
    if (options?.method && options.method !== 'GET') {
      url.searchParams.append('optionsOverride.HttpMethod', options.method);
    }
    
    if (options?.scopes) {
      options.scopes.forEach(scope => 
        url.searchParams.append('optionsOverride.Scopes', scope)
      );
    }
    
    const fetchOptions: any = {
      method: options?.method || 'GET',
      headers: { 'Authorization': incomingToken },
      signal: AbortSignal.timeout(this.timeout)
    };
    
    if (options?.body) {
      fetchOptions.headers['Content-Type'] = 'application/json';
      fetchOptions.body = JSON.stringify(options.body);
    }
    
    const response = await fetch(url.toString(), fetchOptions);
    
    if (!response.ok) {
      throw new Error(`SDK error: ${response.statusText}`);
    }
    
    const data = await response.json();
    
    if (data.statusCode >= 400) {
      throw new Error(`API error ${data.statusCode}: ${data.content}`);
    }
    
    return JSON.parse(data.content) as T;
  }
}

// Usage
const sidecar = new SidecarClient({ baseUrl: 'http://localhost:5000' });

// Get authorization header
const authHeader = await sidecar.getAuthorizationHeader(token, 'Graph');

// Call API
interface UserProfile {
  displayName: string;
  mail: string;
  userPrincipalName: string;
}

const profile = await sidecar.callDownstreamApi<UserProfile>(
  token,
  'Graph',
  'me'
);
```

### Express.js 統合

ミドルウェアを作成してクライアント ライブラリを Express.js アプリケーションに統合し、ダウンストリーム API を呼び出す受信トークンとルート ハンドラーを抽出します。

```typescript
import express from 'express';
import { SidecarClient } from './sidecar-client';

const app = express();
app.use(express.json());

const sidecar = new SidecarClient({ baseUrl: process.env.SIDECAR_URL! });

// Middleware to extract token
app.use((req, res, next) => {
  const token = req.headers.authorization;
  if (!token && !req.path.startsWith('/health')) {
    return res.status(401).json({ error: 'No authorization token' });
  }
  req.userToken = token;
  next();
});

// Routes
app.get('/api/profile', async (req, res) => {
  try {
    const profile = await sidecar.callDownstreamApi(
      req.userToken,
      'Graph',
      'me'
    );
    res.json(profile);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

app.get('/api/messages', async (req, res) => {
  try {
    const messages = await sidecar.callDownstreamApi(
      req.userToken,
      'Graph',
      'me/messages?$top=10'
    );
    res.json(messages);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

app.listen(8080, () => {
  console.log('Server running on port 8080');
});
```

### NestJS の統合

NestJS アプリケーションの場合は、クライアント ライブラリをラップするサービスを作成します。 このサービスをコントローラーに挿入して、認証された要求を処理できます。

```typescript
import { Injectable } from '@nestjs/common';
import { SidecarClient } from './sidecar-client';

@Injectable()
export class GraphService {
  private readonly sidecar: SidecarClient;
  
  constructor() {
    this.sidecar = new SidecarClient({ 
      baseUrl: process.env.SIDECAR_URL! 
    });
  }
  
  async getUserProfile(token: string) {
    return await this.sidecar.callDownstreamApi(
      token,
      'Graph',
      'me'
    );
  }
  
  async getUserMessages(token: string, top: number = 10) {
    return await this.sidecar.callDownstreamApi(
      token,
      'Graph',
      `me/messages?$top=${top}`
    );
  }
}
```

### ベスト プラクティス

TypeScript から Microsoft Entra ID Auth SDK (サイドカー) を使用する場合は、次のプラクティスに従って、信頼性と保守性に優れたアプリケーションを構築します。

- **クライアント インスタンスの再利用**: 1 つの `SidecarClient` インスタンスを作成し、要求ごとに新しいインスタンスを作成するのではなく、アプリケーション全体で再利用します。 これにより、パフォーマンスとリソースの使用量が向上します。
- **適切なタイムアウトの設定**: ダウンストリーム API の待機時間に基づいて要求タイムアウトを構成します。 これにより、SDK またはダウンストリーム サービスの速度が低下した場合に、アプリケーションが無期限にハングすることを防ぐことができます。
- **エラー処理を実装**する: 特に一時的なエラーの場合は、適切なエラー処理と再試行ロジックを追加します。 クライアント エラー (4xx) とサーバー エラー (5xx) を区別して、適切な応答を判断します。
- **TypeScript インターフェイスを使用**する: API 応答の TypeScript インターフェイスを定義して、型の安全性を確保し、実行時ではなくコンパイル時にエラーをキャッチします。
- **接続プールを有効にする**: HTTP エージェントを使用して、要求間での接続の再利用を有効にします。これにより、オーバーヘッドが削減され、スループットが向上します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/scenarios/validate-authorization-header"} -->
## シナリオ: 承認ヘッダーを検証する

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/validate-authorization-header
- Service: msal / microsoft-identity-web
- Article date: 2026-09-15
- Summary: Microsoft Entra ID Auth SDK（サイドカー）を使用して、受信した Bearer 資格情報とアプリ専用の PoP 資格情報を検証し、クレームを抽出する方法について説明します。

受信した Bearer トークン、またはアプリ専用の署名付き HTTP 要求 (SHR) の Proof-of-Possession トークンを Microsoft Entra ID Auth SDK (サイドカー) の `/Validate` エンドポイントに転送して検証し、その後、返されたクレームを抽出して認可の判断を行います。 このガイドでは、トークン検証ミドルウェアを実装し、スコープまたはロールに基づいて承認の決定を行う方法について説明します。

Note

インバウンド SHR PoP 検証は、sidecar バージョン `1.1.2-preview` 以降でサポートされています。

### [前提条件]

- アクティブなサブスクリプションを持つAzure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/free/?WT.mc_id=A261C142F)。
- **Microsoft Entra ID Auth SDK (サイドカー)** バージョン`1.1.2-preview`以降がデプロイされ、アプリケーションからのネットワーク アクセスで実行されます。 セットアップ手順については [、インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation) を参照し、サポートされている適切なイメージバリアントを使用してください。
- ** Microsoft Entra ID** に登録されたアプリケーション - [Microsoft Entra 管理センター](https://entra.microsoft.com) に新しいアプリを登録します。この組織のディレクトリ内の *Accounts のみ*に構成されます。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/quickstart-webapp) 」を参照してください。 アプリケーションの **[概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
    - [**API の公開**] セクションで**アプリ ID URI を**構成する (トークン検証の対象ユーザーとして使用)
- **認証されたクライアントからのベアラー トークン** - アプリケーションは、OAuth 2.0 フローを介してクライアント アプリケーションからトークンを受け取る必要があります。
- **PoP 検証用のアプリ専用アクセス トークン - PoP** パスは、委任されたアクセス トークンまたはユーザー アクセス トークンを受け入れていません。
- Microsoft Entra ID - アプリケーションを登録して認証設定を構成するためのアクセス許可がアカウントに必要です。

### コンフィギュレーション

API のトークンを検証するには、Microsoft Entra ID テナント情報を使用して Microsoft Entra ID Auth SDK (サイドカー) を構成します。

```yaml
env:
- name: AzureAd__Instance
  value: "https://login.microsoftonline.com/"
- name: AzureAd__TenantId
  value: "your-tenant-id"
- name: AzureAd__ClientId
  value: "your-api-client-id"
- name: AzureAd__Audience
  value: "api://your-api-id"
```

これらの `AzureAd` 設定は、ベアラー トークンと、SHR 資格情報に埋め込まれたアクセス トークンを検証します。 `AzureAd__Scopes` は Bearer 検証には適用されますが、アプリ専用の PoP トークンには適用されません。

#### PoP 検証の設定

PoP のサポートは自動的に登録され、個別の有効化スイッチはありません。 セキュリティで保護された要求バインドの既定値を変更する必要がある場合にのみ、 `Sidecar__PopValidation` を構成します。

| 構成キー | デフォルト | Description |
| --- | --- | --- |
| `Sidecar__PopValidation__ValidateM` | `true` | 元の HTTP メソッドに対して `m` 要求を検証します。 |
| `Sidecar__PopValidation__ValidateU` | `true` | `u`要求が、元の URI ホストまたはそのホストとポートのいずれかと一致することを検証します。 |
| `Sidecar__PopValidation__ValidateP` | `true` | 元の URI のパスに対して `p` 要求を検証します。 |
| `Sidecar__PopValidation__ValidateQ` | `false` | `q`要求の署名付きクエリ パラメーターを検証します。 |
| `Sidecar__PopValidation__AcceptUnsignedQueryParameters` | `true` | SHR 署名でカバーされていないクエリ パラメーターを許可します。 |
| `Sidecar__PopValidation__ValidatePresentClaims` | `false` | これらの要求が存在する場合は常に、 `ClaimsToValidateWhenPresent` に記載されている要求を検証します。 |
| `Sidecar__PopValidation__SignedHttpRequestLifetime` | `00:05:00` | `ts`要求の時間の経過後に SHR が有効な状態を維持する期間を設定します。 値が 0 より大きいか、サイドカーの起動が失敗する必要があります。 埋め込みアクセス トークンの有効期間は個別に検証されます。 |
| `Sidecar__PopValidation__ClaimsToValidateWhenPresent__<index>` | `m`、`p` | `ValidatePresentClaims`が`true`されるときに使用されるインデックス付きリストを定義します。 `h`または`b`を含めないでください。サイドカーは元の要求ヘッダーまたは本文を受け取りません。 |

`ValidateTs`、 `ValidateH`、 `ValidateB`、および `AcceptUnsignedHeaders` は、個別に構成可能なサイドカー オプションではありません。 タイムスタンプ (`ts`) 検証は常に有効です。 サイドカーはヘッダー (`h`) と本文ハッシュ (`b`) 検証をオフに設定し、元の要求行のみを受信するため、署名されていないヘッダーを受け入れます。 ただし、 `ValidatePresentClaims` は、その要求が存在する場合に、一覧表示されている要求の検証を呼び出すことができます。 検証に必要な情報は使用できないため、 `h` または `b` を `ClaimsToValidateWhenPresent`に追加しないでください。 サイドカーは、サーバーのノンスやリプレイ キャッシュ保護を強制せず、リモートの `jku` URL から PoP 署名キーを取得しません。

### サポートされている検証スキーム

`/Validate` エンドポイントは、ベアラー資格情報と PoP 資格情報の両方を受け入れます。

| Scheme | サポートされているトークン | 情報リクエスト |
| --- | --- | --- |
| `Bearer` | Bearer スキームを使用して直接提示されるアクセス トークン | `Authorization` ヘッダー |
| `PoP` | SHR 資格情報に埋め込まれたアプリ専用アクセス トークン | `Authorization`、 `original-method`、および絶対 `original-uri` ヘッダー |

ベアラー要求:

```http
GET /Validate HTTP/1.1
Authorization: Bearer <access-token>
```

PoP リクエスト:

```http
GET /Validate HTTP/1.1
Authorization: PoP <signed-http-request>
original-method: GET
original-uri: https://api.contoso.com/data
```

PoP の場合、`original-method` と `original-uri` は、SHR 認証情報の署名対象となったリクエスト行を表している必要があります。 既定では、サイドカーは、ポート、パス、タイムスタンプの有無にかかわらず、メソッド、ホストを検証します。 クエリ パラメーターは、 `ValidateQ` が有効になっている場合にのみ検証されます。 リバース プロキシまたは TLS ターミネータの背後で、信頼されたプロキシからのみ転送されたヘッダーを処理するようにフレームワークを構成するか、信頼された正規ルーティング メタデータから URI を構築します。 クライアントが指定した `original-method` または `original-uri` の値を変更せずに転送しないでください。 `/Validate`の呼び出し自体は、署名されたリソース要求ではありません。

正常に応答すると、`Bearer`または`PoP`に`protocol`が設定されます。 PoP の場合、 `token` には、SHR 資格情報に埋め込まれた検証済みアクセス トークンが含まれます。 失敗した PoP 要求は、`WWW-Authenticate: PoP error="invalid_token"`で`401 Unauthorized`を返します。 `/Validate`は両方のスキームを受け入れるため、応答には Bearer チャレンジを含めることもできます。

Important

受信 PoP 検証では、アプリ専用アクセス トークンがサポートされます。 委任されたトークンまたはユーザー トークン、OBO またはアクター トークン フロー、mTLS PoP、または PFT/CDT over-PoP はサポートされていません。

アダプターの完全な例については、[TypeScript アダプター](https://github.com/AzureAD/microsoft-identity-web/blob/master/tests/DevApps/SidecarAdapter/typescript/README.md)と [Python アダプター](https://github.com/AzureAD/microsoft-identity-web/blob/master/tests/DevApps/SidecarAdapter/python/README.md)を参照してください。

これらの開発例を運用環境に適応させる前に、要求から派生したスキームまたはホストを信頼された構成からの正規の外部オリジンに置き換え、エンコードされた要求ターゲットを信頼されたサーバーまたはプロキシの境界に保持します。

PoP の構成例については、[sidecar appsettings の構成](https://github.com/AzureAD/microsoft-identity-web/blob/master/src/Microsoft.Identity.Web.Sidecar/appsettings.json#L42-L53)を参照してください。

### TypeScript/Node.js

次の実装では、TypeScript または JavaScript を使用して Microsoft Entra ID Auth SDK (サイドカー) と統合するトークン検証ミドルウェアを作成する方法を示します。 ベアラー リクエストは`Authorization`ヘッダーを引き継ぎます。 PoP 要求では、元のメソッドと絶対 URI も転送されます。

この例では、Node.js 18 以降の組み込みの Fetch API を使用します。

```typescript
interface ValidateResponse {
  protocol: string;
  token: string;
  claims: {
    aud: string;
    iss: string;
    oid?: string;
    sub?: string;
    tid?: string;
    upn?: string;
    scp?: string;
    roles?: string[];
    [key: string]: unknown;
  };
}

class TokenValidationError extends Error {
  constructor(
    public readonly status: number,
    public readonly challenges: string[]
  ) {
    super(`Token validation failed with status ${status}`);
  }
}

async function validateToken(
  authorizationHeader: string,
  originalMethod?: string,
  originalUri?: string
): Promise<ValidateResponse> {
  const sidecarUrl = process.env.SIDECAR_URL || 'http://localhost:5000';

  const headers: Record<string, string> = {
    'Authorization': authorizationHeader
  };

  if (authorizationHeader.toLowerCase().startsWith('pop ')) {
    if (!originalMethod || !originalUri) {
      throw new Error(
        'PoP validation requires the original HTTP method and absolute URI.'
      );
    }

    headers['original-method'] = originalMethod;
    headers['original-uri'] = originalUri;
  }

  const response = await fetch(`${sidecarUrl}/Validate`, {
    headers
  });
  
  if (!response.ok) {
    const challenge = response.headers.get('www-authenticate');
    throw new TokenValidationError(
      response.status,
      challenge ? [challenge] : []
    );
  }
  
  return await response.json() as ValidateResponse;
}
```

次のスニペットは、Express.js ミドルウェアで `validateToken` 関数を使用して API エンドポイントを保護する方法を示しています。 `EXTERNAL_ORIGIN`を信頼された外部スキームとホストに設定します。 信頼されたサーバーまたはプロキシの境界は、エンコードされた元の要求ターゲット (パス プレフィックスやクエリ文字列など) を `req.originalUrl`に保持する必要があります。

```javascript
// Express.js middleware example
import express from 'express';

const app = express();
const externalOrigin = process.env.EXTERNAL_ORIGIN?.replace(/\/+$/, '');

if (!externalOrigin) {
  throw new Error(
    'EXTERNAL_ORIGIN must contain the trusted external scheme and host.'
  );
}

// Token validation middleware
async function requireAuth(req, res, next) {
  const authHeader = req.headers.authorization;
  
  if (!authHeader) {
    return res.status(401).json({ error: 'No authorization token provided' });
  }
  
  try {
    let validation;
    if (authHeader.toLowerCase().startsWith('pop ')) {
      const originalUri = `${externalOrigin}${req.originalUrl}`;
      validation = await validateToken(
        authHeader,
        req.method,
        originalUri
      );
    } else {
      validation = await validateToken(authHeader);
    }
    
    // Attach claims to request object
    req.user = {
      id: validation.claims.oid,
      upn: validation.claims.upn,
      tenantId: validation.claims.tid,
      scopes: validation.claims.scp?.split(' ') || [],
      roles: validation.claims.roles || [],
      claims: validation.claims
    };
    
    next();
  } catch (error) {
    console.error('Token validation failed:', error);
    if (error instanceof TokenValidationError) {
      for (const challenge of error.challenges) {
        res.append('WWW-Authenticate', challenge);
      }
      return res.status(error.status).json({ error: 'Invalid token' });
    }

    return res.status(502).json({ error: 'Token validation unavailable' });
  }
}

// Protected endpoint
app.get('/api/protected', requireAuth, (req, res) => {
  res.json({
    message: 'Access granted',
    user: {
      id: req.user.id,
      upn: req.user.upn
    }
  });
});

// Scope-based authorization
app.get('/api/admin', requireAuth, (req, res) => {
  if (!req.user.roles.includes('Admin')) {
    return res.status(403).json({ error: 'Insufficient permissions' });
  }
  
  res.json({ message: 'Admin access granted' });
});

app.listen(8080);
```

### Python

次のPython スニペットでは、Flask デコレーターを使用して、トークン検証でルート ハンドラーをラップします。 ベアラー リクエストは `Authorization` ヘッダーを転送します。 PoP 要求では、元のメソッドと絶対 URI も転送されます。

PoP 要求の場合は、クエリ文字列を含む元のエンコードされた要求ターゲットを `RAW_URI` または `REQUEST_URI`に保持するように WSGI サーバーまたは信頼されたプロキシを構成します。 これらの環境値のサポートはサーバー固有です。 `EXTERNAL_ORIGIN`を信頼された外部スキームとホストに設定し、クライアント提供のヘッダーから派生させないでください。 プロキシがパスまたはクエリ文字列を書き換える場合、アプリケーションの境界で書き換え前の未加工ターゲットを保持する必要があります。

```python
import os
import requests
from flask import Flask, request, jsonify
from functools import wraps

app = Flask(__name__)
app.config['EXTERNAL_ORIGIN'] = os.environ['EXTERNAL_ORIGIN'].rstrip('/')

class TokenValidationError(Exception):
    def __init__(self, status_code: int, challenges: list[str]):
        super().__init__(f'Token validation failed with status {status_code}')
        self.status_code = status_code
        self.challenges = challenges

def get_original_uri() -> str:
    raw_target = (
        request.environ.get('RAW_URI')
        or request.environ.get('REQUEST_URI')
    )
    if not raw_target or not raw_target.startswith('/'):
        raise RuntimeError(
            'PoP validation requires a WSGI server or trusted proxy that '
            'preserves the origin-form raw request target.'
        )

    return f"{app.config['EXTERNAL_ORIGIN']}{raw_target}"

def validate_token(
    authorization_header: str,
    original_method: str = '',
    original_uri: str = ''
) -> dict:
    """Validate token using the SDK."""
    sidecar_url = os.getenv('SIDECAR_URL', 'http://localhost:5000')

    headers = {'Authorization': authorization_header}
    if authorization_header.lower().startswith('pop '):
        if not original_method or not original_uri:
            raise ValueError(
                'PoP validation requires the original HTTP method and absolute URI.'
            )
        headers['original-method'] = original_method
        headers['original-uri'] = original_uri

    response = requests.get(
        f"{sidecar_url}/Validate",
        headers=headers
    )
    
    if not response.ok:
        raise TokenValidationError(
            response.status_code,
            response.raw.headers.getlist('WWW-Authenticate')
        )
    
    return response.json()

# Token validation decorator
def require_auth(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        
        if not auth_header:
            return jsonify({'error': 'No authorization token provided'}), 401
        
        try:
            if auth_header.lower().startswith('pop '):
                validation = validate_token(
                    auth_header,
                    request.method,
                    get_original_uri()
                )
            else:
                validation = validate_token(auth_header)
            
            # Attach user info to Flask's g object
            from flask import g
            g.user = {
                'id': validation['claims']['oid'],
                'upn': validation['claims'].get('upn'),
                'tenant_id': validation['claims']['tid'],
                'scopes': validation['claims'].get('scp', '').split(' '),
                'roles': validation['claims'].get('roles', []),
                'claims': validation['claims']
            }
            
            return f(*args, **kwargs)
        except TokenValidationError as error:
            response = jsonify({'error': 'Invalid token'})
            response.status_code = error.status_code
            for challenge in error.challenges:
                response.headers.add('WWW-Authenticate', challenge)
            return response
        except Exception as error:
            print(f"Token validation failed: {error}")
            return jsonify({'error': 'Token validation unavailable'}), 502
    
    return decorated_function

# Protected endpoint
@app.route('/api/protected')
@require_auth
def protected():
    from flask import g
    return jsonify({
        'message': 'Access granted',
        'user': {
            'id': g.user['id'],
            'upn': g.user['upn']
        }
    })

# Role-based authorization
@app.route('/api/admin')
@require_auth
def admin():
    from flask import g
    if 'Admin' not in g.user['roles']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    return jsonify({'message': 'Admin access granted'})

if __name__ == '__main__':
    app.run(port=8080)
```

### Go

次の Go 実装は、標準の HTTP ハンドラー パターンを使用したトークンの検証を示しています。 Bearer 要求では、`Authorization` ヘッダーを転送します。 PoP 要求では、元のメソッドと絶対 URI も転送されます。 `EXTERNAL_ORIGIN`を信頼された外部スキームとホストに設定します。 信頼されたサーバーまたはプロキシの境界は、エンコードされた元の要求ターゲット (パス プレフィックスやクエリ文字列など) を `RequestURI`に保持する必要があります。

```go
package main

import (
    "encoding/json"
    "errors"
    "fmt"
    "net/http"
    "os"
    "strings"
)

type ValidateResponse struct {
    Protocol string                 `json:"protocol"`
    Token    string                 `json:"token"`
    Claims   map[string]interface{} `json:"claims"`
}

type User struct {
    ID       string
    UPN      string
    TenantID string
    Scopes   []string
    Roles    []string
    Claims   map[string]interface{}
}

type OriginalRequest struct {
    Method string
    URI    string
}

type TokenValidationError struct {
    StatusCode int
    Challenges []string
}

func (e *TokenValidationError) Error() string {
    return fmt.Sprintf("token validation failed with status %d", e.StatusCode)
}

func hasPoPScheme(authHeader string) bool {
    return len(authHeader) >= 4 && strings.EqualFold(authHeader[:4], "PoP ")
}

func getOriginalURI(r *http.Request) (string, error) {
    externalOrigin := strings.TrimRight(os.Getenv("EXTERNAL_ORIGIN"), "/")
    if externalOrigin == "" {
        return "", fmt.Errorf(
            "EXTERNAL_ORIGIN must contain the trusted external scheme and host",
        )
    }
    if r.RequestURI == "" || !strings.HasPrefix(r.RequestURI, "/") {
        return "", fmt.Errorf(
            "the trusted server or proxy must preserve the origin-form raw request target",
        )
    }

    return externalOrigin + r.RequestURI, nil
}

func validateToken(
    authHeader string,
    originalRequest *OriginalRequest,
) (*ValidateResponse, error) {
    sidecarURL := os.Getenv("SIDECAR_URL")
    if sidecarURL == "" {
        sidecarURL = "http://localhost:5000"
    }
    
    req, err := http.NewRequest("GET", fmt.Sprintf("%s/Validate", sidecarURL), nil)
    if err != nil {
        return nil, err
    }
    
    req.Header.Set("Authorization", authHeader)

    if hasPoPScheme(authHeader) {
        if originalRequest == nil ||
            originalRequest.Method == "" ||
            originalRequest.URI == "" {
            return nil, fmt.Errorf(
                "PoP validation requires the original HTTP method and absolute URI",
            )
        }
        req.Header.Set("original-method", originalRequest.Method)
        req.Header.Set("original-uri", originalRequest.URI)
    }
    
    client := &http.Client{}
    resp, err := client.Do(req)
    if err != nil {
        return nil, err
    }
    defer resp.Body.Close()
    
    if resp.StatusCode != http.StatusOK {
        return nil, &TokenValidationError{
            StatusCode: resp.StatusCode,
            Challenges: resp.Header.Values("WWW-Authenticate"),
        }
    }
    
    var validation ValidateResponse
    if err := json.NewDecoder(resp.Body).Decode(&validation); err != nil {
        return nil, err
    }
    
    return &validation, nil
}

// Middleware for token validation
func requireAuth(next http.HandlerFunc) http.HandlerFunc {
    return func(w http.ResponseWriter, r *http.Request) {
        authHeader := r.Header.Get("Authorization")
        
        if authHeader == "" {
            http.Error(w, "No authorization token provided", http.StatusUnauthorized)
            return
        }
        
        var originalRequest *OriginalRequest
        if hasPoPScheme(authHeader) {
            originalURI, err := getOriginalURI(r)
            if err != nil {
                http.Error(w, err.Error(), http.StatusInternalServerError)
                return
            }
            originalRequest = &OriginalRequest{
                Method: r.Method,
                URI:    originalURI,
            }
        }

        validation, err := validateToken(authHeader, originalRequest)
        if err != nil {
            var validationError *TokenValidationError
            if errors.As(err, &validationError) {
                for _, challenge := range validationError.Challenges {
                    w.Header().Add("WWW-Authenticate", challenge)
                }
                http.Error(w, "Invalid token", validationError.StatusCode)
            } else {
                http.Error(w, "Token validation unavailable", http.StatusBadGateway)
            }
            return
        }
        
        // Extract user information from claims
        user := &User{
            Claims: validation.Claims,
        }

        if oid, ok := validation.Claims["oid"].(string); ok {
            user.ID = oid
        }

        if tid, ok := validation.Claims["tid"].(string); ok {
            user.TenantID = tid
        }
        
        if upn, ok := validation.Claims["upn"].(string); ok {
            user.UPN = upn
        }
        
        if scp, ok := validation.Claims["scp"].(string); ok {
            user.Scopes = strings.Split(scp, " ")
        }
        
        if roles, ok := validation.Claims["roles"].([]interface{}); ok {
            for _, role := range roles {
                if roleName, ok := role.(string); ok {
                    user.Roles = append(user.Roles, roleName)
                }
            }
        }
        
        // Store user in context (simplified - use context.Context in production)
        r.Header.Set("X-User-ID", user.ID)
        r.Header.Set("X-User-UPN", user.UPN)
        
        next(w, r)
    }
}

func protectedHandler(w http.ResponseWriter, r *http.Request) {
    w.Header().Set("Content-Type", "application/json")
    json.NewEncoder(w).Encode(map[string]interface{}{
        "message": "Access granted",
        "user": map[string]string{
            "id":  r.Header.Get("X-User-ID"),
            "upn": r.Header.Get("X-User-UPN"),
        },
    })
}

func main() {
    http.HandleFunc("/api/protected", requireAuth(protectedHandler))
    
    fmt.Println("Server starting on :8080")
    http.ListenAndServe(":8080", nil)
}
```

### C#

`EXTERNAL_ORIGIN`を信頼された外部スキームとホストに設定します。 信頼されたサーバーまたはプロキシの境界で、エンコードされたパスとクエリが `GetEncodedPathAndQuery()`によって公開されていることを確認します。

次の C# 実装では、ASP.NET Core ミドルウェアを使用したトークン検証を示します。 ベアラー要求は、 `Authorization` ヘッダーを転送します。 PoP 要求では、元のメソッドと絶対 URI も転送されます。

```csharp
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Http.Extensions;
using System.Linq;
using System.Net.Http;
using System.Net.Http.Json;
using System.Text.Json;

public class ValidateResponse
{
    public string Protocol { get; set; } = string.Empty;
    public string Token { get; set; } = string.Empty;
    public JsonElement Claims { get; set; }
}

public sealed class TokenValidationException : Exception
{
    public int StatusCode { get; }
    public string[] Challenges { get; }

    public TokenValidationException(int statusCode, string[] challenges)
        : base($"Token validation failed with status {statusCode}")
    {
        StatusCode = statusCode;
        Challenges = challenges;
    }
}

public class TokenValidationService
{
    private readonly HttpClient _httpClient;
    private readonly string _sidecarUrl;
    
    public TokenValidationService(IHttpClientFactory httpClientFactory, IConfiguration config)
    {
        _httpClient = httpClientFactory.CreateClient();
        _sidecarUrl = config["SIDECAR_URL"] ?? "http://localhost:5000";
    }
    
    public async Task<ValidateResponse> ValidateTokenAsync(
        string authorizationHeader,
        string? originalMethod = null,
        string? originalUri = null)
    {
        var request = new HttpRequestMessage(HttpMethod.Get, $"{_sidecarUrl}/Validate");
        request.Headers.Add("Authorization", authorizationHeader);

        if (authorizationHeader.StartsWith("PoP ", StringComparison.OrdinalIgnoreCase))
        {
            if (string.IsNullOrEmpty(originalMethod) || string.IsNullOrEmpty(originalUri))
            {
                throw new ArgumentException(
                    "PoP validation requires the original HTTP method and absolute URI.");
            }

            request.Headers.Add("original-method", originalMethod);
            request.Headers.Add("original-uri", originalUri);
        }

        var response = await _httpClient.SendAsync(request);

        if (!response.IsSuccessStatusCode)
        {
            var challenges = response.Headers.WwwAuthenticate
                .Select(challenge => challenge.ToString())
                .ToArray();
            throw new TokenValidationException((int)response.StatusCode, challenges);
        }
        
        return await response.Content.ReadFromJsonAsync<ValidateResponse>()
            ?? throw new HttpRequestException(
                "The sidecar returned an empty validation response.");
    }
}

// Middleware example
public class TokenValidationMiddleware
{
    private readonly RequestDelegate _next;
    private readonly TokenValidationService _validationService;
    private readonly string _externalOrigin;
    
    public TokenValidationMiddleware(
        RequestDelegate next,
        TokenValidationService validationService,
        IConfiguration config)
    {
        _next = next;
        _validationService = validationService;
        _externalOrigin = (config["EXTERNAL_ORIGIN"]
            ?? throw new InvalidOperationException(
                "EXTERNAL_ORIGIN must contain the trusted external scheme and host."))
            .TrimEnd('/');
    }
    
    public async Task InvokeAsync(HttpContext context)
    {
        var authHeader = context.Request.Headers["Authorization"].ToString();
        
        if (string.IsNullOrEmpty(authHeader))
        {
            context.Response.StatusCode = 401;
            await context.Response.WriteAsJsonAsync(new { error = "No authorization token" });
            return;
        }
        
        try
        {
            ValidateResponse validation;
            if (authHeader.StartsWith("PoP ", StringComparison.OrdinalIgnoreCase))
            {
                var originalUri =
                    $"{_externalOrigin}{context.Request.GetEncodedPathAndQuery()}";
                validation = await _validationService.ValidateTokenAsync(
                    authHeader,
                    context.Request.Method,
                    originalUri);
            }
            else
            {
                validation = await _validationService.ValidateTokenAsync(authHeader);
            }
            
            // Store claims in HttpContext.Items for use in controllers
            context.Items["UserClaims"] = validation.Claims;
            if (validation.Claims.TryGetProperty("oid", out JsonElement oid) &&
                oid.ValueKind == JsonValueKind.String)
            {
                context.Items["UserId"] = oid.GetString();
            }
            
            await _next(context);
        }
        catch (TokenValidationException ex)
        {
            foreach (var challenge in ex.Challenges)
            {
                context.Response.Headers.Append("WWW-Authenticate", challenge);
            }
            context.Response.StatusCode = ex.StatusCode;
            await context.Response.WriteAsJsonAsync(new { error = "Invalid token" });
        }
        catch (Exception ex) when (
            ex is HttpRequestException or JsonException or NotSupportedException)
        {
            context.Response.StatusCode = 502;
            await context.Response.WriteAsJsonAsync(
                new { error = "Token validation unavailable" });
        }
    }
}

// Controller example
[ApiController]
[Route("api")]
public class ProtectedController : ControllerBase
{
    [HttpGet("protected")]
    public IActionResult GetProtected()
    {
        var userId = HttpContext.Items["UserId"] as string;
        
        return Ok(new
        {
            message = "Access granted",
            user = new { id = userId }
        });
    }
}
```

### 特定のクレームの抽出

トークンを検証した後、要求を抽出して、アプリケーションで承認の決定を行うことができます。 `/Validate` エンドポイントは、次の情報を含む要求オブジェクトを返します。

```json
{
  "protocol": "Bearer",
  "claims": {
    "oid": "user-object-id",
    "upn": "user@contoso.com",
    "tid": "tenant-id",
    "scp": "User.Read Mail.Read",
    "roles": ["Admin"]
  }
}
```

**一般的な要求は次のとおりです。**

- **`oid`**: トークンによって表されるユーザーまたはクライアント サービス プリンシパルのオブジェクト ID
- **`upn`**: 委任されたユーザー トークンのユーザー プリンシパル名。この要求は通常、アプリ専用トークンには存在しません
- **`tid`**: トークンを発行したテナントの ID
- **`scp`**: ユーザーがアプリケーションに付与した委任されたスコープ
- **`roles`**: 表される ID に付与されるアプリケーション ロール。アプリ専用トークンの場合、これらの値はクライアントに付与されたアプリケーションのアクセス許可またはアプリ ロールを表します

PoP 応答の場合、 `protocol` は `PoP`され、要求は委任されたユーザーではなくアプリケーション ID を記述します。 承認のためにアプリケーション ロールまたはその他の信頼されたアプリ要求を使用する。委任されたスコープは必要ありません。

次の例は、検証応答から特定の要求を抽出する方法を示しています。

**ユーザー ID**:

```typescript
// Extract user identity
const userId = validation.claims.oid;  // Object ID
const userPrincipalName = validation.claims.upn;  // User Principal Name
const tenantId = validation.claims.tid;  // Tenant ID
```

**スコープとロール**:

```typescript
// Extract scopes (delegated permissions)
const scopes = validation.claims.scp?.split(' ') || [];

// Check for specific scope
if (scopes.includes('User.Read')) {
  // Allow access
}

// Extract roles (application permissions)
const roles = validation.claims.roles || [];

// Check for specific role
if (roles.includes('Admin')) {
  // Allow admin access
}
```

### 承認パターン

トークンを検証した後、認証スキームではなくトークンの要求に基づいて承認を適用します。 検証されたトークンに `scp` または `scope` 要求が含まれている場合は、委任されたスコープを使用します。 アプリ専用トークンには、アプリケーション ロールまたはその他の信頼できるアプリ クレームを使用します。これらが直接提示される場合でも、PoP 資格情報に埋め込まれている場合でも同様です。 受信 PoP 検証では、アプリ専用トークンのみがサポートされます。

#### スコープベースの承認

アクセスを許可する前に、委任されたトークンに必要なスコープが含まれているかどうかを確認します。

```typescript
function requireScopes(requiredScopes: string[]) {
  return async (req, res, next) => {
    const validation = await validateToken(req.headers.authorization);
    const userScopes = validation.claims.scp?.split(' ') || [];
    const hasAllScopes = requiredScopes.every(s => userScopes.includes(s));
    
    if (!hasAllScopes) {
      return res.status(403).json({ error: 'Insufficient scopes' });
    }
    next();
  };
}

app.get('/api/mail', requireScopes(['Mail.Read']), (req, res) => {
  res.json({ message: 'Mail access granted' });
});
```

#### ロール ベースの承認

アプリ専用 ID に必要なアプリケーション ロールがあるかどうかを確認します。

```typescript
function requireRoles(requiredRoles: string[]) {
  return (req, res, next) => {
    const identityRoles = req.user?.roles || [];
    const hasRole = requiredRoles.some(r => identityRoles.includes(r));
    
    if (!hasRole) {
      return res.status(403).json({ error: 'Insufficient permissions' });
    }
    next();
  };
}

app.delete('/api/resource', requireAuth, requireRoles(['Admin']), (req, res) => {
  res.json({ message: 'Resource deleted' });
});
```

### エラー処理

資格情報の有効期限が切れているか無効であるか、直接提示されたアクセス トークンが `AzureAd:Scopes`で構成されているスコープを満たしていないため、トークンの検証が失敗する可能性があります。 アプリケーション ロールまたはその他の信頼されたアプリ要求が見つからない場合は、 `/Validate` が成功した後のアプリケーション層承認エラーです。 これらのシナリオを区別するエラー処理を実装します。 PoP 資格情報の場合は、元のメソッドと URI を次のヘルパーに渡します。

```typescript
async function validateTokenSafely(
  authHeader: string,
  originalMethod?: string,
  originalUri?: string
): Promise<ValidateResponse | null> {
  try {
    return await validateToken(authHeader, originalMethod, originalUri);
  } catch (error: unknown) {
    if (error instanceof TokenValidationError && error.status === 401) {
      console.error('Token is invalid or expired');
    } else if (error instanceof TokenValidationError && error.status === 403) {
      console.error('Token lacks a required configured scope');
    } else if (error instanceof Error) {
      console.error('Token validation error:', error.message);
    } else {
      console.error('Unknown token validation error');
    }
    return null;
  }
}
```

#### 一般的な検証エラー

| エラー | 原因 | 解決策 |
| --- | --- | --- |
| 401 ベアラーチャレンジで未承認 | Authorization ヘッダーが見つからないか、形式が正しくありません | 有効なベアラーまたは PoP 資格情報を送信する |
| 401 ベアラーチャレンジで未承認 | 無効または期限切れのベアラー トークン | クライアントに新しいトークンを要求する |
| 401 `PoP` チャレンジで承認されていません | 無効な SHR 署名、期限切れの `ts`、要求バインドの不一致、またはサポートされていない埋め込みトークンの種類 | SHR とアプリ専用アクセス トークンを確認し、元のメソッドと URI を確認します |
| PoP リクエストに対して 401 Unauthorized が返される | `original-method` または `original-uri` がありません | 元の署名済み要求から両方のヘッダーを転送する |
| `/Validate` からの 403 アクセス禁止 | 直接提示されたアクセス トークンは、`AzureAd:Scopes` で設定されているスコープを満たしていません | 必要なスコープで委任されたトークンを要求するか、構成されたスコープ要件を更新します |
| 403 アプリケーションから許可されていません | 検証済みのアプリ ID に、必要なアプリケーション ロールまたはその他の信頼された要求がない | 必要なロールを割り当てるか、アプリケーションの承認ポリシーを更新する |

### 応答の構造

`/Validate` エンドポイントは次を返します。

```json
{
  "protocol": "Bearer",
  "token": "******",
  "claims": {
    "aud": "api://your-api-id",
    "iss": "https://sts.windows.net/tenant-id/",
    "iat": 1234567890,
    "nbf": 1234567890,
    "exp": 1234571490,
    "oid": "user-object-id",
    "sub": "subject",
    "tid": "tenant-id",
    "upn": "user@contoso.com",
    "scp": "User.Read Mail.Read",
    "roles": ["Admin"]
  }
}
```

`protocol` プロパティは、`/Validate` が正常に処理した認証スキームに応じて、`Bearer` または `PoP` になります。 PoP の場合、 `token` には SHR 資格情報に埋め込まれた検証済みアクセス トークンが含まれており、 `claims` にはその埋め込みアクセス トークンからの要求のみが含まれます。 外部 SHR からの要求 ( `resourceProvider`など) は返されません。

### ベスト プラクティス

1. **早期検証**: API ゲートウェイまたはエントリ ポイントでトークンを検証する
2. **ID を承認**する: 委任されたトークンとアプリケーション ロールの委任されたスコープ、アプリケーションのアクセス許可、またはアプリ専用トークンに対するその他の信頼された要求 (PoP 資格情報に埋め込まれているものも含む) を確認する
3. **ログエラー**: セキュリティ監視のためのログ検証エラー
4. **エラーの処理**: デバッグ用の明確なエラー メッセージを提供する
5. **ミドルウェアの使用**: 整合性のためにミドルウェアとして検証を実装する
6. **セキュリティで保護された SDK**: SDK にアプリケーションからのみアクセスできることを確認する
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/security"} -->
## セキュリティのベスト プラクティス: Microsoft Entra ID認証 SDK (サイドカー) の強化

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/security
- Service: msal / microsoft-identity-web
- Article date: 2026-09-15
- Summary: Microsoft Entra ID認証 SDK (サイドカー) のデプロイと運用に関するセキュリティ構成とセキュリティ強化のベスト プラクティス。

このガイドでは、運用環境で Microsoft Entra ID Auth SDK (サイドカー) を安全にデプロイして運用するための包括的なセキュリティ構成とセキュリティ強化のベスト プラクティスについて説明します。 ネットワーク分離、資格情報管理、トークン検証、ランタイム セキュリティ、監視などの重要なセキュリティ制御が含まれており、SDK のデプロイがセキュリティのベスト プラクティスに従っていることを確認します。

注意事項

Microsoft Entra ID認証 SDK (サイドカー) API に**パブリックにアクセス**することはできません。 アクセスできるのは、同じ信頼境界内のアプリケーション (同じポッド、同じ仮想ネットワークなど) だけです。 既定では、許可されるホストは localhost です。 この API を公開すると、 **承認されていないトークンの取得**が有効になります。これは重大なセキュリティ リスクです。 また、同じ信頼境界内のすべてのアプリケーションがこの API にアクセスできる点にも注意してください。 その境界内のすべてのアプリケーションが信頼され、適切にセキュリティ保護されていることを確認します。

### SDK を実行しても安全ですか?

Microsoft Entra ID認証 SDK (サイドカー) はセキュリティを念頭に置いて設計されていますが、その安全性は適切な構成とデプロイのプラクティスによって異なります。 セキュリティで保護されたデプロイを確保するには、次のベスト プラクティスに従います。

- コンテナー化された環境でのみ実行する
- localhost/pod-internal のみにアクセスを制限する
- Kubernetes ネットワーク ポリシーを使用する
- 資格情報を安全に格納する (Key Vault、シークレット)
- 非ルート ユーザーとして実行する
- 監査ログを有効にする

### ネットワークのセキュリティ

ネットワークの分離は、認証操作を保護するために重要です。 Microsoft Entra ID認証 SDK (サイドカー) は、厳密なアクセス制御と包括的なトラフィック フィルタリングを使用して、信頼された境界内で実行する必要があります。 これには、localhost 専用のバインド、ポッド内部通信、認証エンドポイントへの不正アクセスを防止するネットワーク ポリシーが含まれます。

#### SDK アクセスを制限する

認証エンドポイントへの外部ネットワーク アクセスを防ぐために、localhost でのみリッスンするように Kestrel を構成します。

```yaml
containers:
- name: sidecar
  image: mcr.microsoft.com/entra-sdk/auth-sidecar:1.0.0
  env:
  - name: Kestrel__Endpoints__Http__Url
    value: "http://127.0.0.1:5000"
```

または、アクセスを制限するために、AllowedHosts で Kestrel のホスト フィルター処理を使用します。

```yaml
containers:
- name: sidecar
  image: mcr.microsoft.com/entra-sdk/auth-sidecar:1.0.0
  env:
  - name: AllowedHosts
    value: "localhost;127.0.0.1"
```

#### ポッドローカル通信を使用する

localhost 経由で Microsoft Entra ID Auth SDK (サイドカー) と通信するようにアプリケーションを構成して、トラフィックが同じポッド内に残り、ネットワークを通過しないようにします。

```yaml
containers:
- name: app
  env:
  - name: SIDECAR_URL
    value: "http://localhost:5000" # Pod-local communication only
```

LoadBalancer またはイングレスを介して公開しないでください (これにより、信頼された境界外からの未承認のトークン取得が許可されます)。

```yaml
# WRONG - exposes Microsoft Entra ID Auth SDK (sidecar) publicly
apiVersion: v1
kind: Service
metadata:
  name: sidecar-service
spec:
  type: LoadBalancer # Exposes SDK publicly - INSECURE
  selector:
    app: myapp
  ports:
  - port: 5000
```

### 資格情報の管理

セキュリティで保護された資格情報管理は、SDK セキュリティの基礎となります。 可能な限りマネージド ID を使用してシークレットを排除し、認証資格情報を構成するときに最小限の特権の原則に従います。

#### コンテナーのワークロード ID を優先する

コンテナー化されたデプロイ (AKS) のMicrosoft Entra ワークロード ID を使用して、シークレットを完全に排除し、ファイル ベースのトークン プロジェクションを使用してセキュリティで保護された資格情報管理を確保します。

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: myapp-sa
  annotations:
    azure.workload.identity/client-id: "<managed-identity-client-id>"

---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: myapp
spec:
  template:
    metadata:
      labels:
        azure.workload.identity/use: "true"
    spec:
      serviceAccountName: myapp-sa
      containers:
      - name: sidecar
        image: mcr.microsoft.com/entra-sdk/auth-sidecar:1.0.0
        env:
        - name: AzureAd__ClientId
          value: "<web-api-client-id>"
        
        # Workload Identity credentials - uses file-based token projection
        - name: AzureAd__ClientCredentials__0__SourceType
          value: "SignedAssertionFilePath"
```

**Benefits**: ワークロード ID を使用すると、資格情報の自動管理、Azure RBAC 統合、完全な監査証跡を提供しながら、シークレットを格納またはローテーションする必要がなくなります。 トークンはワークロード ID webhook によってポッドに自動的に投影され、SDK は `SignedAssertionFilePath` 資格情報の種類を使用してそれを読み取ります。 このアプローチにより、従来のシークレットベースの認証と比較して、セキュリティ リスクと運用オーバーヘッドが大幅に削減されます。

**Note**: Azure VM と App Services (コンテナー化されていない環境) の場合は、代わりに、`SignedAssertionFromManagedIdentity` 資格情報の種類でシステム割り当てマネージド ID またはユーザー割り当てマネージド ID を使用します。 詳細については、「 [マネージド ID の使用」を](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/overview)参照してください。

#### シークレットに対して証明書を使用する

クライアント シークレットを回避できない場合は、認証に証明書を優先します。 証明書は公開キー暗号化を使用し、抽出や誤用が困難なため、クライアント シークレットよりも強力なセキュリティを提供します。 Azure Key Vaultに証明書を格納して、一元管理と自動更新を行います。

```yaml
- name: AzureAd__ClientCredentials__0__SourceType
  value: "KeyVault"
- name: AzureAd__ClientCredentials__0__KeyVaultUrl
  value: "https://your-keyvault.vault.azure.net"
- name: AzureAd__ClientCredentials__0__KeyVaultCertificateName
  value: "your-cert-name"
```

**Benefits**: Azure Key Vaultは、自動ローテーション、アクセス ポリシー、包括的な監査を使用して一元化された証明書管理を提供し、証明書がコンテナー イメージに埋め込まれることはありません。 詳細については、「 [認証に証明書を使用する」を](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/overview)参照してください。

#### シークレットを安全に格納する

Kubernetes シークレットは、マネージド ID または証明書がオプションでない場合にクライアント シークレットを格納するのに適したオプションですが、シークレットが保存時に暗号化され、アクセスが厳密に制御されていることを確認します。

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: app-cert
type: Opaque
data:
  certificate.pfx: <base64-encoded-pfx>
  certificate.password: <base64-encoded-password>

---
containers:
- name: sidecar
  volumeMounts:
  - name: cert-volume
    mountPath: /certs
    readOnly: true
  env:
  - name: AzureAd__ClientCredentials__0__SourceType
    value: "Path"
  - name: AzureAd__ClientCredentials__0__CertificateDiskPath
    value: "/certs/certificate.pfx"
  - name: AzureAd__ClientCredentials__0__CertificatePassword
    valueFrom:
      secretKeyRef:
        name: app-cert
        key: certificate.password

volumes:
- name: cert-volume
  secret:
    secretName: app-cert
    items:
    - key: certificate.pfx
      path: certificate.pfx
    defaultMode: 0400  # Read-only for owner
```

#### クライアント シークレット (可能な場合は避ける)

クライアント シークレットを使用する必要がある場合は、リスクを最小限に抑えるために追加のセキュリティ対策を実装します。 クライアント シークレットはマネージド ID や証明書よりも安全性が低いので、短い有効期限、保存時の暗号化によるストレージのセキュリティ保護、RBAC によるアクセスの制限、頻繁なローテーション スケジュールなど、追加の保護が必要です。 デプロイ マニフェストに表示されるコンテナー イメージまたは環境変数にシークレットを格納しないでください。

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: app-secrets
type: Opaque
stringData:
  client-secret: "<your-client-secret>"

---
containers:
- name: sidecar
  env:
  - name: AzureAd__ClientCredentials__0__SourceType
    value: "ClientSecret"
  - name: AzureAd__ClientCredentials__0__ClientSecret
    valueFrom:
      secretKeyRef:
        name: app-secrets
        key: client-secret
```

注意事項

シークレットをソース管理にコミットしないでください。 外部シークレット管理 (Azure Key Vault、シールされたシークレットなど) を使用します。

### トークンのセキュリティ

トークン セキュリティにより、有効な適切なスコープのトークンのみが SDK によって受け入れられ、処理されるようになります。 トークンの検証、スコープの要件、および対象ユーザーチェックを実装して、未承認のアクセスを防ぎ、トークンの誤用を制限します。

#### スコープの検証を有効にする

受信トークンに特定のスコープを要求する (スペース区切り):

```yaml
- name: AzureAd__Scopes
  value: "access_as_user"
```

#### 適切な対象ユーザーを設定する

トークンの検証に必要な対象ユーザーを構成します。

```yaml
- name: AzureAd__Audience
  value: "api://your-api-id"
```

注

予想される対象ユーザーの値は、アプリの登録の [**要求されたAccessTokenVersion**](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest#requestedaccesstokenversion-attribute) によって異なります。

- **バージョン 2**: `{ClientId}` 値を直接使用する
- **バージョン 1** または **null**: アプリ ID URI を使用する (通常はカスタマイズしていない限り `api://{ClientId}` )

#### 使用する前にトークンを検証する

ユーザー トークンを受け入れる前に、常に `/Validate` を呼び出します。

```bash
GET /Validate
Authorization: Bearer <user-token>
```

#### 受信 PoP 検証をセキュリティで保護する

注

インバウンド SHR PoP 検証には、サイドカー バージョン `1.1.2-preview` 以降が必要です。

アプリ専用の SHR PoP 資格情報の場合は、信頼された要求処理パスから `original-method` と `original-uri` を派生させます。 信頼されていないクライアントによって提供される置換値を受け入れないでください。 サイドカーはこれらの値に対して SHR 資格情報を検証しますが、元のリクエストを直接確認することはありません。

`ts`要求は、`Sidecar:PopValidation:SignedHttpRequestLifetime`を使用して SHR の有効期限を決定します。既定値は 5 分です。 このチェックはリプレイキャッシュではなく、サーバーのノンス検証はサポートされていません。

検証後、ロール、アプリケーションのアクセス許可、またはその他の信頼された要求を使用してアプリ ID を承認します。 `AzureAd:Scopes` は Bearer 検証に適用され、アプリ専用の PoP 資格情報の承認には使用されません。

### ランタイム セキュリティ

ランタイム セキュリティ コントロールは、変更、特権エスカレーション、および承認されていない機能アクセスから SDK コンテナーを保護します。 攻撃対象領域を減らすために、最小限の特権と読み取り専用ファイルシステムで実行するようにコンテナーを構成します。

#### 読み取り専用のルートファイルシステム

コンテナー ファイルシステムの変更を防止する:

```yaml
    securityContext:
      readOnlyRootFilesystem: true
```

SDK ではメモリ内キーとトークン キャッシュが使用されるため、読み取り専用のデプロイに書き込み可能なマウントは必要ありません。

#### ポッドのセキュリティ ポリシー

セキュリティ標準を適用する:

```yaml
apiVersion: policy/v1beta1
kind: PodSecurityPolicy
metadata:
  name: sidecar-psp
spec:
  privileged: false
  allowPrivilegeEscalation: false
  requiredDropCapabilities:
  - ALL
  runAsUser:
    rule: 'MustRunAsNonRoot'
  seLinux:
    rule: 'MustRunAs'
  fsGroup:
    rule: 'MustRunAs'
  readOnlyRootFilesystem: true
```

### ログ記録と監視

効果的なログ記録と監視により、異常を検出し、問題のトラブルシューティングを行い、コンプライアンスのために監査証跡を維持することができます。 環境に適したログ レベルを構成し、正常性プローブを実装して、SDK が期待どおりに動作することを確認します。

#### 適切なログ記録を構成する

運用環境:

```yaml
- name: Logging__LogLevel__Default
  value: "Warning"
- name: Logging__LogLevel__Microsoft.Identity.Web
  value: "Information"
```

開発環境 (詳細):

```yaml
- name: Logging__LogLevel__Default
  value: "Debug"
- name: ASPNETCORE_ENVIRONMENT
  value: "Development"
```

#### ヘルスモニタリングを有効にする

liveness と readiness のプローブを構成します。

```yaml
livenessProbe:
  httpGet:
    path: /health
    port: 5000
  initialDelaySeconds: 10
  periodSeconds: 10
  failureThreshold: 3

readinessProbe:
  httpGet:
    path: /health
    port: 5000
  initialDelaySeconds: 5
  periodSeconds: 5
  failureThreshold: 3
```

### ベスト プラクティスチェックリスト

この包括的なチェックリストを使用して、SDK のデプロイが、ネットワーク、資格情報、トークン、ランタイム、監視の各ディメンションにわたって推奨されるすべてのセキュリティ プラクティスに従っていることを確認します。

ネットワーク：

- [ ] SDK は localhost/127.0.0.1 でのみリッスンします
- [ ] LoadBalancer またはイングレスを介して公開されない
- [ ] ネットワーク ポリシーによって外部アクセスが制限される
- [ ] 外部通信用の HTTPS/TLS

資格 情報：

- [ ] コンテナーにワークロード ID を使用する (AKS、Kubernetes、Docker) `SignedAssertionFilePath`
- [ ] VM/App Services でマネージド ID を使用する `SignedAssertionFromManagedIdentity`
- [ ] シークレットよりも証明書を優先する
- [ ] セキュリティで保護された管理システムに格納されているシークレット
- [ ] 定期的な資格情報の更新

トークン：

- [ ] スコープの検証が有効になっている
- [ ] 対象ユーザーの検証が構成されている
- [ ] 使用前に検証されたトークン

ランタイム：

- [ ] コンテナーは非ルートとして実行されます
- [ ] 読み取り専用ルート ファイルシステム
- [ ] 適用されるセキュリティ コンテキスト
- [ ] リソース制限の設定

モニタリング：

- [ ] 適切に構成されているログ設定
- [ ] ヘルスチェック有効
- [ ] 監査ログが有効になっている
- [ ] 構成されたアラート

### 一般的なセキュリティ パターン

参照実装では、複数のセキュリティ制御をまとまりのあるデプロイ パターンに組み合わせる方法を示します。 これらのパターンは、さまざまな脅威モデルでの運用デプロイのテンプレートとして機能します。

#### 高セキュリティ展開

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: secure-app-sa
  annotations:
    azure.workload.identity/client-id: "<managed-identity-id>"

---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: secure-app
spec:
  template:
    metadata:
      labels:
        azure.workload.identity/use: "true"
    spec:
      serviceAccountName: secure-app-sa
      securityContext:
        fsGroup: 1654
      containers:
      - name: sidecar
        image: mcr.microsoft.com/entra-sdk/auth-sidecar:1.0.0
        ports:
        - containerPort: 5000
        env:
        - name: Kestrel__Endpoints__Http__Url
          value: "http://127.0.0.1:5000"
        - name: AzureAd__TenantId
          valueFrom:
            configMapKeyRef:
              name: app-config
              key: tenant-id
        - name: AzureAd__ClientId
          value: "<managed-identity-client-id>"
        securityContext:
          runAsNonRoot: true
          runAsUser: 1654
          runAsGroup: 1654
          readOnlyRootFilesystem: true
          allowPrivilegeEscalation: false
          capabilities:
            drop:
            - ALL
        resources:
          requests:
            memory: "128Mi"
            cpu: "100m"
          limits:
            memory: "256Mi"
            cpu: "250m"
        livenessProbe:
          httpGet:
            path: /health
            port: 5000
          initialDelaySeconds: 10
          periodSeconds: 10
```

#### 資格情報を定期的にローテーションする

資格情報をローテーションすると、資格情報が漏洩または侵害された場合に攻撃者の機会を減らすことができます。 ローテーションの頻度は、資格情報の種類と組織のセキュリティ ポリシーによって異なります。

- **クライアント シークレット**: 90 日ごと (推奨)
- **証明書**: 有効期限が切れる前(通常は 1 ~ 2 年ごと)
- **署名済み HTTP 要求 (SHR) のキー**: 組織のセキュリティ ポリシーに従います

**実装ガイダンス**: 自動ローテーション機能を備えたAzure Key Vaultを使用するか、外部シークレット マネージャー (Sealed Secrets など) をデプロイ パイプラインに統合します。 これにより、手動による介入が最小限に抑え、一貫したローテーション スケジュールが保証されます。

#### 侵害された資格情報に対応する

資格情報が侵害されたと思われる場合は、すぐに次の手順に従ってインシデントを封じ込め、未承認のアクセスを防ぎます。

1. **Microsoft Entra ID で資格情報の侵害を取り消す** - 資格情報をアプリケーション登録から削除して、直ちに使用をブロックします。
2. **新しい資格情報の生成** - Microsoft Entra IDに新しいクライアント シークレットまたは証明書を作成して、侵害された資格情報を置き換えます。
3. **シークレット管理システムの更新** - 新しい資格情報を Kubernetes シークレットに格納するか、適切なアクセス制御を使用してAzure Key Vaultします。
4. **SDK コンテナーを再デプロイ** する - 新しい資格情報を使用するようにデプロイを更新し、実行中のすべてのインスタンスが変更を確実に取得できるようにします。
5. **Review アクセス ログ** - 侵害期間中に、承認されていないトークン要求や疑わしいアクティビティの兆候がないか、Azure Monitorと Kubernetes 監査ログを確認します。
6. **インシデントを文書化する** - インシデントの詳細 (検出されたとき、発生した方法、アクセスされた内容) を記録し、組織のインシデント対応手順に従って繰り返しを防ぎます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/agent-id-sdk/troubleshooting"} -->
## トラブルシューティング: Microsoft Entra ID認証 SDK (サイドカー) に関する一般的な問題

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/troubleshooting
- Service: msal / microsoft-identity-web
- Article date: 2026-09-15
- Summary: Microsoft Entra ID認証 SDK (サイドカー) のデプロイと操作に関する一般的な問題の解決策。

SDK のデプロイと運用に関する一般的な問題の解決策。

### クイック診断

#### SDK の正常性を確認する

```bash
# Check if SDK is running
kubectl get pods -l app=myapp

# Check SDK logs
kubectl logs <pod-name> -c sidecar

# Test health endpoint
kubectl exec <pod-name> -c sidecar -- curl http://localhost:5000/healthz
```

#### 構成の確認

```bash
# View SDK environment variables
kubectl exec <pod-name> -c sidecar -- env | grep AzureAd

# Check ConfigMap
kubectl get configmap sidecar-config -o yaml

# Check Secrets
kubectl get secret sidecar-secrets -o yaml
```

### 一般的な問題

#### コンテナーが起動しない

##### 症状

ポッドには、 `CrashLoopBackOff` または `Error` 状態が表示されます。

##### 考えられる原因

**必要な構成がない**

```bash
# Check logs for configuration errors
kubectl logs <pod-name> -c sidecar

# Look for messages like:
# "AzureAd:TenantId is required"
# "AzureAd:ClientId is required"
```

**解決策**:

```yaml
# Ensure all required configuration is set
env:
- name: AzureAd__TenantId
  value: "<your-tenant-id>"
- name: AzureAd__ClientId
  value: "<your-client-id>"
```

**無効な資格情報の構成**

```bash
# Check for credential errors in logs
kubectl logs <pod-name> -c sidecar | grep -i "credential"
```

**Solution**: 資格情報の構成とKey Vaultまたはシークレットへのアクセスを確認します。

**ポートの競合**

```bash
# Check if port 5000 is already in use
kubectl exec <pod-name> -c sidecar -- netstat -tuln | grep 5000
```

**解決策**: 必要に応じて SDK ポートを変更します。

```yaml
env:
- name: ASPNETCORE_URLS
  value: "http://+:5001"
```

#### 401 未承認のエラー

##### 症状

SDK に要求すると、401 Unauthorized が返されます。

##### 考えられる原因

**承認ヘッダーがありません**

```bash
# Test with curl
curl -v http://localhost:5000/AuthorizationHeader/Graph
# Should show 401 because no Authorization header
```

**解決策**: Authorization ヘッダーを含める:

```bash
curl -H "Authorization: Bearer <token>" \
  http://localhost:5000/AuthorizationHeader/Graph
```

**無効なトークンまたは期限切れのトークン**

```bash
# Check token claims
kubectl exec <pod-name> -c sidecar -- curl -H "Authorization: Bearer <token>" \
  http://localhost:5000/Validate
```

**Solution**: Microsoft Entra IDから新しいトークンを取得します。

**対象ユーザーの不一致**

```bash
# Check logs for audience validation errors
kubectl logs <pod-name> -c sidecar | grep -i "audience"
```

**解決策**: 対象ユーザーの構成がトークンと一致するかどうかを確認する:

```yaml
env:
- name: AzureAd__Audience
  value: "api://<your-api-id>"
```

注

予想される対象ユーザーの値は、アプリの登録の [**要求されたAccessTokenVersion**](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest#requestedaccesstokenversion-attribute) によって異なります。

- **バージョン 2**: `{ClientId}` 値を直接使用する
- **バージョン 1** または **null**: アプリ ID URI を使用する (通常はカスタマイズしていない限り `api://{ClientId}` )

**スコープ検証エラー**

```bash
# Check logs for scope errors
kubectl logs <pod-name> -c sidecar | grep -i "scope"
```

**解決策**: トークンに必要なスコープが含まれていることを確認します。

```yaml
env:
- name: AzureAd__Scopes
  value: "access_as_user"  # Or remove to disable scope validation
```

**PoP 検証エラー**

`/Validate` への PoP 要求は、SHR 検証が失敗した場合、次のチャレンジを含む `401 Unauthorized` を返します。

```http
WWW-Authenticate: PoP error="invalid_token"
```

`/Validate`は両方の認証スキームを受け入れるため、応答にベアラー チャレンジを含めることもできます。

次のことを確認します。

- `Authorization` ヘッダーは`PoP <signed-http-request>`を使用します。
- `original-method` と `original-uri` が存在し、SHR 資格情報の署名に使用される外部から参照できる要求行と一致します。
- 埋め込みアクセス トークンはアプリ専用トークンです。
- 現在の時刻は、 `ts` 要求と `Sidecar:PopValidation:SignedHttpRequestLifetime`を渡していません。既定値は `00:05:00` です。
- SHR 署名と、要求にバインドされた `m`、`u`、および `p` クレームは一致します。 クエリの検証が有効になっている場合は、 `q` 要求も確認します。

構成と統合の例については、「 [承認ヘッダーの検証」を](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/scenarios/validate-authorization-header)参照してください。

詳細なエラーを理解するには、ログ レベルを上げる必要がある場合があります。

```bash
Logging__LogLevel__Default=Debug 
Logging__LogLevel__Microsoft.Identity.Web=Debug 
Logging__LogLevel__Microsoft.AspNetCore=Debug 
```

#### 400 無効な要求 - エージェント ID の検証

##### 症状

エージェント ID パラメーターを持つ要求は、400 Bad Request を返します。

##### エラー: AgentUsername に AgentIdentity がありません

**要求**:

```bash
curl -H "Authorization: Bearer <token>" \
  "http://localhost:5000/AuthorizationHeader/Graph?AgentUsername=user@contoso.com"
```

**エラー応答**:

```json
{
  "status": 400,
  "detail": "AgentUsername requires AgentIdentity to be specified"
}
```

**解決策**: AgentIdentity パラメーターを含めます。

```bash
curl -H "Authorization: Bearer <token>" \
  "http://localhost:5000/AuthorizationHeader/Graph?AgentIdentity=<client-id>&AgentUsername=user@contoso.com"
```

##### エラー: AgentUsername と AgentUserId の両方が指定されました

**要求**:

```bash
curl -H "Authorization: Bearer <token>" \
  "http://localhost:5000/AuthorizationHeader/Graph?AgentIdentity=<id>&AgentUsername=user@contoso.com&AgentUserId=<oid>"
```

**エラー応答**:

```json
{
  "status": 400,
  "detail": "AgentUsername and AgentUserId are mutually exclusive"
}
```

**解決策**: 次の 1 つだけを使用します。

```bash
# Use AgentUsername
curl -H "Authorization: Bearer <token>" \
  "http://localhost:5000/AuthorizationHeader/Graph?AgentIdentity=<id>&AgentUsername=user@contoso.com"

# OR use AgentUserId
curl -H "Authorization: Bearer <token>" \
  "http://localhost:5000/AuthorizationHeader/Graph?AgentIdentity=<id>&AgentUserId=<oid>"
```

##### エラー: AgentUserId 形式が無効です

**要求**:

```bash
curl -H "Authorization: Bearer <token>" \
  "http://localhost:5000/AuthorizationHeader/Graph?AgentIdentity=<id>&AgentUserId=invalid-guid"
```

**エラー応答**:

```json
{
  "status": 400,
  "detail": "AgentUserId must be a valid GUID"
}
```

**解決策**: 有効な GUID を指定します。

```bash
curl -H "Authorization: Bearer <token>" \
  "http://localhost:5000/AuthorizationHeader/Graph?AgentIdentity=<id>&AgentUserId=12345678-1234-1234-1234-123456789012"
```

#### 404 が見つかりません - サービスが構成されていません

##### 症状

```json
{
  "status": 404,
  "detail": "Downstream API 'UnknownService' not configured"
}
```

##### 考えられる原因

**サービス名の入力ミス**

```bash
# Wrong service name in URL
curl -H "Authorization: Bearer <token>" \
  http://localhost:5000/AuthorizationHeader/Grafh
# Should be "Graph"
```

**解決策**: 構成から正しいサービス名を使用します。

**DownstreamApis の構成が見つからない**

**解決策**: サービス構成を追加する:

```yaml
env:
- name: DownstreamApis__Graph__BaseUrl
  value: "https://graph.microsoft.com/v1.0"
- name: DownstreamApis__Graph__Scopes
  value: "User.Read"
```

#### トークン取得エラー

##### 症状

トークンを取得するときの 500 内部サーバー エラー。

##### AADSTS エラー コード

**AADSTS50076: 多要素認証が必要**

```text
AADSTS50076: Due to a configuration change made by your administrator,
or because you moved to a new location, you must use multi-factor authentication.
```

**解決策**: ユーザーは MFA を完了する必要があります。 これは、条件付きアクセス ポリシーで想定される動作です。

**AADSTS65001: ユーザーの同意が必要です**

```text
AADSTS65001: The user or administrator has not consented to use the application.
```

**解決策**:

1. アプリケーションの管理者の同意を要求する
2. 委任されたアクセス許可が正しく構成されていることを確認する

**AADSTS700016: アプリケーションが見つかりません**

```text
AADSTS700016: Application with identifier '<client-id>' was not found.
```

**解決策**: ClientId が正しく、アプリケーションがテナントに存在するかどうかを確認します。

**AADSTS7000215: クライアント シークレットが無効です**

```text
AADSTS7000215: Invalid client secret is provided.
```

**解決策**:

1. クライアント シークレットが正しいことを確認する
2. シークレットの有効期限が切れているかどうかを確認する
3. 新しいシークレットの生成と構成の更新

**AADSTS700027: 証明書または秘密キーが構成されていません**

```text
AADSTS700027: The certificate with identifier '<thumbprint>' was not found.
```

**解決策**:

1. 証明書がアプリ登録に登録されていることを確認する
2. SDK で証明書の構成を確認する
3. コンテナーから証明書にアクセスできることを確認する

##### トークン キャッシュの問題

**解決策**: トークン キャッシュをクリアして再起動します。

```bash
kubectl rollout restart deployment <deployment-name>
```

分散キャッシュ (Redis) の場合:

```bash
# Clear Redis cache
redis-cli FLUSHDB
```

#### ネットワーク接続の問題

##### Microsoft Entra IDに到達できない

**現象**: トークンを取得するときのタイムアウト エラー。

**診断**:

```bash
# Test connectivity from SDK container
kubectl exec <pod-name> -c sidecar -- curl -v https://login.microsoftonline.com

# Check DNS resolution
kubectl exec <pod-name> -c sidecar -- nslookup login.microsoftonline.com
```

**解決策**:

- ネットワーク ポリシーを確認する
- ファイアウォール規則で HTTPS の login.microsoftonline.com が許可されていることを確認する
- DNS が正しく動作していることを確認する

##### ダウンストリーム API に到達できない

**診断**:

```bash
# Test connectivity to downstream API
kubectl exec <pod-name> -c sidecar -- curl -v https://graph.microsoft.com

# Check configuration
kubectl exec <pod-name> -c sidecar -- env | grep DownstreamApis__Graph__BaseUrl
```

**解決策**:

- ダウンストリーム API URL が正しいことを確認する
- ネットワーク エグレス ルールを確認する
- クラスターから API にアクセスできることを確認する

#### アプリケーションが SDK に到達できない

##### 症状

SDK を呼び出すと、アプリケーションに接続エラーが表示されます。

**診断**:

```bash
# Test from application container
kubectl exec <pod-name> -c app -- curl -v http://localhost:5000/healthz

# Check if sidecar is listening
kubectl exec <pod-name> -c sidecar -- netstat -tuln | grep 5000
```

**解決策**:

- 環境変数SIDECAR\_URL確認する
- SDK が実行されていることを確認します。 `kubectl get pods`
- ポート 5000 がブロックされていないことを確認する

#### パフォーマンスの問題

##### トークンの取得が遅い

**診断**:

```bash
# Enable detailed logging
# Add to SDK configuration:
# - name: Logging__LogLevel__Microsoft.Identity.Web
#   value: "Debug"

# Check logs for timing information
kubectl logs <pod-name> -c sidecar | grep "Token acquisition"
```

**解決策**:

1. **トークン キャッシュの確認**: キャッシュが有効になっていて動作していることを確認する
2. **リソースの増加**: より多くの CPU/メモリを SDK に割り当てる
3. **Network Latency**: Microsoft Entra IDへのレイテンシを確認する
4. **接続プール**: HTTP 接続の再利用を確認する

##### メモリ使用量が多い

**診断**:

```bash
# Check resource usage
kubectl top pod <pod-name> --containers

# Check for memory leaks in logs
kubectl logs <pod-name> -c sidecar | grep -i "memory"
```

**解決策**:

1. メモリ制限を増やす
2. トークン キャッシュ サイズの問題を確認する
3. アプリケーションの使用パターンを確認する
4. 複数のレプリカの分散キャッシュを検討する

#### 証明書の問題

##### 証明書が見つかりません

**現象**:

```
Certificate with thumbprint '<thumbprint>' not found in certificate store.
```

**解決策**:

- 証明書が正しくマウントされていることを確認する
- 証明書ストアのパスを確認する
- 証明書のアクセス許可が正しいことを確認する

##### 証明書の有効期限が切れました

**現象**:

```
The certificate has expired.
```

**解決策**:

1. 新しい証明書を生成する
2. Microsoft Entra IDに登録する
3. SDK の構成を更新する
4. コンテナーを再デプロイする

##### Key Vault アクセスが拒否されました

**現象**:

```
Access denied to Key Vault '<vault-name>'.
```

**解決策**:

- マネージド ID にKey Vaultへのアクセス ポリシーがあることを確認する
- Key Vault のファイアウォール規則を確認する
- 証明書がKey Vaultに存在することを確認する

#### 送信署名付き HTTP リクエスト (SHR) に関する問題

##### PoP トークンが無効です

**現象**: ダウンストリーム API が PoP トークンを拒否します。

**診断**:

```bash
# Check if PoP token is being requested
kubectl logs <pod-name> -c sidecar | grep -i "pop"

# Verify PopPublicKey is configured correctly
kubectl exec <pod-name> -c sidecar -- env | grep PopPublicKey
```

**解決策**:

- 公開キーが base64 で正しくエンコードされていることを確認する
- ダウンストリーム API で PoP トークンがサポートされていることを確認する
- PoP トークンの形式を確認する

##### 秘密キーがありません

**現象**: HTTP 要求に署名できません。

**解決策**: アプリケーションが要求に署名するために秘密キーを使用できることを確認します。

### エラー参照テーブル

| エラー コード | メッセージ | 原因 | 解決策 |
| --- | --- | --- | --- |
| 400 | AgentUsername には AgentIdentity が必要です | AgentIdentity のない AgentUsername | AgentIdentity パラメーターの追加 |
| 400 | AgentUsername と AgentUserId は相互に排他的です | 指定された両方のパラメーター | パラメーターを 1 つだけ使用する |
| 400 | AgentUserId は有効な GUID である必要があります | GUID 形式が無効です | 有効な GUID を指定する |
| 400 | サービス名が必要です | パスにサービス名がありません | URL にサービス名を含める |
| 401 | 無許可 | Authorization ヘッダーが見つからないか、形式が正しくありません | 有効なベアラーまたは PoP 資格情報を含める |
| 401 | 無許可 | 無効または期限切れのベアラー トークン | 新しいトークンを取得する |
| 401 | PoP error="invalid\_token" | SHR 署名、要求バインド、タイムスタンプ、元の要求ヘッダー、または埋め込みアプリ専用トークンの検証に失敗しました | PoP 資格情報、元のメソッドと URI、タイムスタンプ、埋め込みトークンを確認する |
| 4:03 | 許可されていません | 必要なスコープがありません | 正しいスコープを持つリクエストトークン |
| 404 | ダウンストリーム API が構成されていません | サービスが構成に含まれていない | DownstreamApis 構成を追加する |
| 500 | トークンの取得に失敗しました | さまざまな MSAL エラー | ログで特定の AADSTS エラーを確認する |
| 503 | サービス利用不可 | 正常性チェックの失敗 | SDK の状態と構成を確認する |

### デバッグ ツール

#### 詳細なログ記録を有効にする

```yaml
env:
- name: Logging__LogLevel__Default
  value: "Debug"
- name: Logging__LogLevel__Microsoft.Identity.Web
  value: "Trace"
- name: Logging__LogLevel__Microsoft.AspNetCore
  value: "Debug"
```

**警告**: デバッグ/トレース ログは機密情報をログに記録することがあります。 開発時にのみ使用するか、運用環境で一時的に使用します。

#### トークンの検証をテストする

```bash
# Validate token
curl -H "Authorization: Bearer <token>" \
  http://localhost:5000/Validate | jq .

# Check claims
curl -H "Authorization: Bearer <token>" \
  http://localhost:5000/Validate | jq '.claims'

# Validate an app-only SHR PoP credential
curl -i \
  -H "Authorization: PoP <signed-http-request>" \
  -H "original-method: GET" \
  -H "original-uri: https://api.contoso.com/data" \
  http://localhost:5000/Validate
```

#### トークンの取得をテストする

```bash
# Get authorization header
curl -H "Authorization: Bearer <token>" \
  http://localhost:5000/AuthorizationHeader/Graph | jq .

# Extract and decode token
curl -H "Authorization: Bearer <token>" \
  http://localhost:5000/AuthorizationHeader/Graph | \
  jq -r '.authorizationHeader' | \
  cut -d' ' -f2 | \
  jwt decode -
```

#### Application Insights での監視

構成されている場合:

```bash
# Query Application Insights
az monitor app-insights query \
  --app <app-insights-name> \
  --analytics-query "traces | where message contains 'token acquisition' | take 100"
```

### ヘルプを受ける

#### 診断情報の収集

イシューを開く際には、以下を含めてください。

1. **SDK のバージョン**:

    ```bash
    kubectl describe pod <pod-name> | grep -A 5 "sidecar:"
    ```
2. **構成** (機密データの編集):

    ```bash
    kubectl get configmap sidecar-config -o yaml
    ```
3. **ログ** (最後の 100 行):

    ```bash
    kubectl logs <pod-name> -c sidecar --tail=100
    ```
4. **エラー メッセージ**: SDK からの完全なエラー応答
5. **要求の詳細**: HTTP メソッド、エンドポイント、使用されるパラメーター

#### サポート リソース

- **GitHubの問題**: [microsoft-identity-web/issues](https://github.com/AzureAD/microsoft-identity-web/issues)
- Microsoft Q&A: Microsoft Identity Platform
- **スタック オーバーフロー**: タグ `[microsoft-identity-web]`

### トラブルシューティングのベスト プラクティス

1. **正常性チェックから始める**: 常に SDK が正常であることを最初に確認する
2. **ログの確認**: SDK ログに重要な診断情報が含まれている
3. **構成の確認**: 必要なすべての設定が存在し、正しいことを確認する
4. **段階的なテスト**: 単純な要求から開始し、複雑さを徐々に追加する
5. **関連付け ID の使用**: サービス間のトレースに関連付け ID を含める
6. **継続的な監視**: 認証エラーのアラートを設定する
7. **ドキュメントの問題**: 今後のリファレンスに関する問題と解決策に関するメモを保持する

#### 関連するリソース

- [インストール ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation)
- [構成リファレンス](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/configuration)
- [セキュリティのベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/security)
- [よくある質問](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/faq)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/authentication/authorization"} -->
## Microsoft.Identity.Web を使用して Web API に認証を実装します。

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/authorization
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Web を使用して、ASP.NET Core Web API に承認を実装し、ポリシーを使用してスコープ、アプリケーションのアクセス許可、およびテナントアクセスを検証します。

この記事では、Microsoft.Identity.Webを使用して、ASP.NET Coreのweb APIで認可を実装します。 **スコープ** (委任されたアクセス許可) と**アプリのアクセス許可** (アプリケーションのアクセス許可) を検証して、保護されたリソースへのアクセスを制御します。 この例では、ID プロバイダーとして Microsoft Entra ID を使用します。

### 承認の概念を理解する

このセクションでは、認証と承認の主な違いを説明し、Microsoft.Identity.Web がアクセストークンで何を検証するかについて述べます。

#### 認証と承認

| 概念 | Purpose | 結果 |
| --- | --- | --- |
| **認証** | ID を確認する | 401 失敗した場合は未承認 |
| **認可** | アクセス許可の確認 | 403 不十分な場合は禁止 |

#### 検証される内容

Web API がアクセス トークンを受信すると、Microsoft。Identity.Web によって次の検証が行われます。

1. **トークン署名** - 信頼された機関からの署名ですか?
2. **トークンの対象ユーザー** - この API を対象としていますか?
3. **トークンの有効期限** - まだ有効ですか?
4. **スコープ/ロール** - クライアント アプリとサブジェクト (ユーザー) に適切なアクセス許可がありますか?

このガイドでは **、#4 ( スコープとアプリのアクセス許可の検証**) に焦点を当てています。

#### スコープ (委任アクセス許可)

スコープは、ユーザーが自分の代わりに動作するアクセス許可をアプリに委任する場合に適用されます (たとえば、サインインしているユーザーの代わりに呼び出される Web API)。

| Detail | 価値 |
| --- | --- |
| **トークン要求** | `scp` または `scope` (クライアント アプリ)、 `roles` (ユーザー) |
| **値の例** | `"access_as_user"`、`"User.Read"`、`"Files.ReadWrite"` |

#### アプリのアクセス許可 (アプリケーションのアクセス許可)

アプリのアクセス許可は、アプリがクライアント資格情報を使用してデーモンやバックグラウンド サービスなどのユーザー コンテキストなしで Web API をそれ自体として呼び出す場合に適用されます。

| Detail | 価値 |
| --- | --- |
| **トークン要求** | `roles` |
| **値の例** | `"Mail.Read.All"`、`"User.Read.All"` |

### RequiredScope を使用してスコープを検証する

`RequiredScope`属性は、アクセス トークンに指定されたスコープの少なくとも 1 つが含まれていることを確認します。 この属性は、API がユーザー委任要求のみを処理する場合に使用します。

#### スコープの検証を設定する

API でスコープの検証を有効にするには、次の手順に従います。

**1. API で承認を有効にします。**

アプリケーション パイプラインに認証サービスと承認サービスを追加します。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"));

builder.Services.AddAuthorization(); // Required for authorization

var app = builder.Build();

app.UseAuthentication();
app.UseAuthorization(); // Must be after UseAuthentication
app.MapControllers();

app.Run();
```

**2. コントローラーまたはアクションを保護する:**

コントローラーまたは個々のアクションに `[Authorize]` 属性と `[RequiredScope]` 属性を適用します。

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.Identity.Web.Resource;

[Authorize]
[RequiredScope("access_as_user")]
public class TodoListController : ControllerBase
{
    [HttpGet]
    public IActionResult GetTodos()
    {
        // Only accessible if token has "access_as_user" scope
        return Ok(new[] { "Todo 1", "Todo 2" });
    }
}
```

#### スコープ パターンを適用する

アプリケーションでスコープを管理する方法に最も適したパターンを選択します。

##### パターン 1: ハードコーディングされたスコープ

このパターンは、開発時にスコープが固定され既知である場合に使用します。

```csharp
[Authorize]
[RequiredScope("access_as_user")]
public class TodoListController : ControllerBase
{
    // All actions require "access_as_user" scope
}
```

複数のスコープのいずれかを受け入れるには、パラメーターとして一覧表示します。

```csharp
[Authorize]
[RequiredScope("read", "write", "admin")]
public class TodoListController : ControllerBase
{
    // Token must have "read" OR "write" OR "admin"
}
```

##### パターン 2: 構成からのスコープ

環境ごとにスコープを構成する必要がある場合は、このパターンを使用します。 構成ファイルでスコープを定義します。

**appsettings.json:**

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-api-client-id",
    "Scopes": "access_as_user read write"
  }
}
```

コントローラーの構成キーを参照します。

```csharp
[Authorize]
[RequiredScope(RequiredScopesConfigurationKey = "AzureAd:Scopes")]
public class TodoListController : ControllerBase
{
    // Scopes read from configuration
}
```

この方法では、再コンパイルせずにスコープを変更できます。

##### パターン 3: アクション レベルのスコープ

このパターンは、異なるアクションで異なるアクセス許可が必要な場合に使用します。 個々のアクション メソッドに `[RequiredScope]` を適用します。

```csharp
[Authorize]
public class TodoListController : ControllerBase
{
    [HttpGet]
    [RequiredScope("read")]
    public IActionResult GetTodos()
    {
        return Ok(todos);
    }

    [HttpPost]
    [RequiredScope("write")]
    public IActionResult CreateTodo([FromBody] Todo todo)
    {
        // Only tokens with "write" scope can create
        return CreatedAtAction(nameof(GetTodos), todo);
    }

    [HttpDelete("{id}")]
    [RequiredScope("admin")]
    public IActionResult DeleteTodo(int id)
    {
        // Only tokens with "admin" scope can delete
        return NoContent();
    }
}
```

#### 検証フローを理解する

要求が到着すると、ミドルウェアは次の順序で処理します。

1. 認証ミドルウェア ASP.NET Coreトークンを検証する
2. `RequiredScope` 属性は、 `scp` または `scope` 要求をチェックします
3. トークンに少なくとも 1 つの一致するスコープが含まれている場合、要求は続行されます。
4. 一致するスコープが見つからない場合、API は 403 Forbidden 応答を返します。

次の例は、一般的なエラー応答を示しています。

```json
{
  "error": "insufficient_scope",
  "error_description": "The token does not have the required scope 'access_as_user'."
}
```

### RequiredScopeOrAppPermission を使用してアプリのアクセス許可を検証する

`RequiredScopeOrAppPermission`属性は、**スコープ** (委任) または**アプリのアクセス許可** (アプリケーション) を検証します。 この属性は、API が同じエンドポイントからユーザー委任アプリとデーモン/サービス アプリの両方にサービスを提供する場合に使用します。

API がユーザー委任要求のみを処理する場合は、代わりに `RequiredScope` を使用します。

#### スコープまたはアプリのアクセス許可の検証を設定する

属性を適用して、いずれかのトークンの種類を受け入れます。

```csharp
using Microsoft.Identity.Web.Resource;

[Authorize]
[RequiredScopeOrAppPermission(
    AcceptedScope = new[] { "access_as_user" },
    AcceptedAppPermission = new[] { "TodoList.ReadWrite.All" }
)]
public class TodoListController : ControllerBase
{
    [HttpGet]
    public IActionResult GetTodos()
    {
        // Accessible with EITHER:
        // - User-delegated token with "access_as_user" scope, OR
        // - App-only token with "TodoList.ReadWrite.All" app permission
        return Ok(todos);
    }
}
```

#### 設定からアプリのアクセス許可を構成する

スコープとアプリのアクセス許可を構成に格納して、再コンパイルせずに変更します。

**appsettings.json:**

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-api-client-id",
    "Scopes": "access_as_user",
    "AppPermissions": "TodoList.ReadWrite.All TodoList.Admin"
  }
}
```

コントローラーの構成キーを参照します。

```csharp
[Authorize]
[RequiredScopeOrAppPermission(
    RequiredScopesConfigurationKey = "AzureAd:Scopes",
    RequiredAppPermissionsConfigurationKey = "AzureAd:AppPermissions"
)]
public class TodoListController : ControllerBase
{
    // Scopes and app permissions from configuration
}
```

#### トークン要求の違いを比較する

次の表は、ユーザー委任トークンとアプリ専用トークンの要求の違いを示しています。

| トークンの種類 | 請求 | 値の例 |
| --- | --- | --- |
| **ユーザーによる委任** | `scp` または `scope` | `"access_as_user User.Read"` |
| **アプリのみ** | `roles` | `["TodoList.ReadWrite.All"]` |

次の例は、ユーザー委任トークンを示しています。

```json
{
  "aud": "api://your-api-client-id",
  "iss": "https://login.microsoftonline.com/.../v2.0",
  "scp": "access_as_user",
  "sub": "user-object-id",
  ...
}
```

次の例は、アプリ専用トークンを示しています。

```json
{
  "aud": "api://your-api-client-id",
  "iss": "https://login.microsoftonline.com/.../v2.0",
  "roles": ["TodoList.ReadWrite.All"],
  "sub": "app-object-id",
  ...
}
```

### 承認ポリシーを作成する

複雑な承認シナリオでは、ASP.NET Core承認ポリシーを使用します。 ポリシーを使用すると、ルールを一元化し、複数の要件を組み合わせ、テスト可能な承認ロジックを記述できます。

| メリット | Description |
| --- | --- |
| **一元化されたロジック** | 承認規則を 1 回定義し、どこでも再利用する |
| **コンポーザブル** | 複数の要件を組み合わせる (スコープ + 要求 + カスタム ロジック) |
| **テスト可能** | 簡単な単体テスト承認ロジック |
| **フレキシブル** | スコープ検証以外のカスタム要件 |

#### パターン 1: RequireScope を使用してポリシーを定義する

特定のスコープを必要とする名前付きポリシーを定義し、コントローラーで参照します。

```csharp
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"));

builder.Services.AddAuthorization(options =>
{
    options.AddPolicy("TodoReadPolicy", policyBuilder =>
    {
        policyBuilder.RequireScope("read", "access_as_user");
    });

    options.AddPolicy("TodoWritePolicy", policyBuilder =>
    {
        policyBuilder.RequireScope("write", "admin");
    });
});

var app = builder.Build();
```

コントローラー アクションにポリシーを適用します。

```csharp
[Authorize]
public class TodoListController : ControllerBase
{
    [HttpGet]
    [Authorize(Policy = "TodoReadPolicy")]
    public IActionResult GetTodos()
    {
        return Ok(todos);
    }

    [HttpPost]
    [Authorize(Policy = "TodoWritePolicy")]
    public IActionResult CreateTodo([FromBody] Todo todo)
    {
        return CreatedAtAction(nameof(GetTodos), todo);
    }
}
```

#### パターン 2: ScopeAuthorizationRequirement を使用してポリシーを定義する

より明示的なスコープ要件には、 `ScopeAuthorizationRequirement` を使用します。

```csharp
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.Resource;

builder.Services.AddAuthorization(options =>
{
    options.AddPolicy("CustomPolicy", policyBuilder =>
    {
        policyBuilder.AddRequirements(
            new ScopeAuthorizationRequirement(new[] { "access_as_user" })
        );
    });
});
```

#### パターン 3: 既定のポリシーを設定する

すべての `[Authorize]` 属性に自動的に適用される既定のポリシーを設定します。

```csharp
builder.Services.AddAuthorization(options =>
{
    var defaultPolicy = new AuthorizationPolicyBuilder()
        .RequireScope("access_as_user")
        .Build();

    options.DefaultPolicy = defaultPolicy;
});
```

すべての `[Authorize]` 属性に `access_as_user` スコープが必要になりました。

```csharp
[Authorize] // Automatically requires "access_as_user" scope
public class TodoListController : ControllerBase
{
    // All actions protected by default policy
}
```

#### パターン 4: 複数の要件を組み合わせる

スコープ、ロール、および認証の要件を 1 つのポリシーで結合します。

```csharp
builder.Services.AddAuthorization(options =>
{
    options.AddPolicy("AdminPolicy", policyBuilder =>
    {
        policyBuilder.RequireScope("admin");
        policyBuilder.RequireRole("Admin"); // Also check role claim
        policyBuilder.RequireAuthenticatedUser();
    });
});
```

#### パターン 5: 構成からポリシーを構築する

ポリシー環境固有の状態を維持するために、構成からスコープを読み込みます。

```csharp
var requiredScopes = builder.Configuration["AzureAd:Scopes"]?.Split(' ');

builder.Services.AddAuthorization(options =>
{
    options.AddPolicy("ApiAccessPolicy", policyBuilder =>
    {
        if (requiredScopes != null)
        {
            policyBuilder.RequireScope(requiredScopes);
        }
    });
});
```

### テナント別に要求をフィルター処理する

特定のMicrosoft Entra テナントからのトークンへの API アクセスを制限します。 これは、マルチテナント API が承認された顧客テナントからの要求のみを受け入れる必要がある場合に便利です。

#### 許可されたテナントへのアクセスを制限する

許可リストに対してテナント ID 要求をチェックするポリシーを定義します。

```csharp
builder.Services.AddAuthorization(options =>
{
    string[] allowedTenants =
    {
        "14c2f153-90a7-4689-9db7-9543bf084dad", // Contoso tenant
        "af8cc1a0-d2aa-4ca7-b829-00d361edb652", // Fabrikam tenant
        "979f4440-75dc-4664-b2e1-2cafa0ac67d1"  // Northwind tenant
    };

    options.AddPolicy("AllowedTenantsOnly", policyBuilder =>
    {
        policyBuilder.RequireClaim(
            "http://schemas.microsoft.com/identity/claims/tenantid",
            allowedTenants
        );
    });

    // Apply to all endpoints by default
    options.DefaultPolicy = options.GetPolicy("AllowedTenantsOnly");
});
```

#### 設定からテナント フィルター処理を構成する

コードを変更せずに管理できるように、許可されたテナント ID を構成に格納します。

**appsettings.json:**

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "ClientId": "your-api-client-id",
    "AllowedTenants": [
      "14c2f153-90a7-4689-9db7-9543bf084dad",
      "af8cc1a0-d2aa-4ca7-b829-00d361edb652"
    ]
  }
}
```

テナントの一覧を読み取り、起動時にポリシーを作成します。

```csharp
var allowedTenants = builder.Configuration.GetSection("AzureAd:AllowedTenants")
    .Get<string[]>();

builder.Services.AddAuthorization(options =>
{
    options.AddPolicy("AllowedTenantsOnly", policyBuilder =>
    {
        policyBuilder.RequireClaim(
            "http://schemas.microsoft.com/identity/claims/tenantid",
            allowedTenants ?? Array.Empty<string>()
        );
    });
});
```

#### スコープとテナント フィルターの組み合わせ

有効なスコープと承認済みのテナントの両方を必要とするポリシーを作成します。

```csharp
builder.Services.AddAuthorization(options =>
{
    options.AddPolicy("SecureApiAccess", policyBuilder =>
    {
        // Require specific scope
        policyBuilder.RequireScope("access_as_user");

        // AND require specific tenant
        policyBuilder.RequireClaim(
            "http://schemas.microsoft.com/identity/claims/tenantid",
            allowedTenants
        );
    });
});
```

### ベスト プラクティスに従う

これらの推奨事項を適用して、セキュリティで保護された保守可能な承認ロジックを構築します。

#### やるべきこと

**1. スコープの検証と常に `[Authorize]` をペアリングします。**

```csharp
[Authorize] // Authentication
[RequiredScope("access_as_user")] // Authorization
public class MyController : ControllerBase { }
```

**2. 環境固有のスコープの構成を使用します。**

```csharp
[RequiredScope(RequiredScopesConfigurationKey = "AzureAd:Scopes")]
```

**3. 最小特権を適用します。**

```csharp
[HttpGet]
[RequiredScope("read")] // Only read permission needed

[HttpPost]
[RequiredScope("write")] // Write permission for modifications
```

**4. 複雑な承認にポリシーを使用する:**

```csharp
builder.Services.AddAuthorization(options =>
{
    options.AddPolicy("AdminOnly", policy =>
    {
        policy.RequireScope("admin");
        policy.RequireClaim("department", "IT");
    });
});
```

**5. 開発中に詳細なエラー応答を有効にする:**

```csharp
if (builder.Environment.IsDevelopment())
{
    Microsoft.IdentityModel.Logging.IdentityModelEventSource.ShowPII = true;
}
```

#### してはいけないこと

**1. `[Authorize]`を使用するときは、`RequiredScope`をスキップしないでください。**

```csharp
//  Wrong - RequiredScope won't work without [Authorize]
[RequiredScope("access_as_user")]
public class MyController : ControllerBase { }

//  Correct
[Authorize]
[RequiredScope("access_as_user")]
public class MyController : ControllerBase { }
```

**2. 運用環境でテナント ID をハードコーディングしないでください。**

```csharp
//  Wrong
policyBuilder.RequireClaim("tid", "14c2f153-90a7-4689-9db7-9543bf084dad");

//  Better - use configuration
var tenants = Configuration.GetSection("AllowedTenants").Get<string[]>();
policyBuilder.RequireClaim("tid", tenants);
```

**3. スコープとロールを混同しないでください。**

```csharp
//  Wrong - This checks roles claim, not scopes
[RequiredScope("Admin")] // "Admin" is typically a role, not a scope

//  Correct
[RequiredScope("access_as_user")] // Scope
[Authorize(Roles = "Admin")] // Role
```

**4. 運用環境のエラー メッセージで機密性の高いスコープ情報を公開しないでください。**

運用環境に適したログ レベルとエラー処理を構成します。

### 承認に関する問題のトラブルシューティング

承認に関する一般的な問題を診断するには、次のガイダンスを使用します。

#### 403 禁止 - 範囲が設定されていません

**エラー：** API は、有効なトークンを持つ場合でも 403 を返します。

**診断：**

1. https://jwt.ms でトークンをデコードします。
2. `scp`または`scope`要求を確認します。
3. 値が `RequiredScope` 属性と一致するかどうかを確認します。

**Solution:**

- トークンを取得するときに、クライアント アプリが正しいスコープを要求していることを確認します。
- Microsoft Entraの API アプリ登録でスコープが公開されていることを確認します。
- 必要に応じて、管理者の同意を付与します。

#### RequiredScope が機能しない

**症状：** 属性は無視されるように見えます。

**チェック**:

1. `[Authorize]`属性を追加しましたか?
2. `app.UseAuthorization()`は`app.UseAuthentication()`後に呼び出されますか？
3. `services.AddAuthorization()`登録されていますか?

#### 構成キーが見つかりません

**エラー：** スコープの検証はサイレントモードで失敗します。

**チェック**:

```json
{
  "AzureAd": {
    "Scopes": "access_as_user" // Matches RequiredScopesConfigurationKey
  }
}
```

構成パスが正確に一致していることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/authentication/certificateless"} -->
## Microsoft.Identity.Webを使用した証明書なしの認証

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificateless
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Web で、フェデレーション ID 資格情報とマネージド ID を使用して、証明書なしの認証を構成し、資格情報不要のデプロイを実現します。

この記事では、証明書やクライアント シークレットを管理せずにアプリケーションがMicrosoft Entra IDで認証されるように、証明書なしの認証を構成する方法について説明します。 アプリでは、Azureマネージド ID によってサポートされるフェデレーション ID 資格情報 (FIC) を使用してトークンを取得します。これにより、資格情報のローテーションが不要になり、シークレットの拡散が軽減され、Azureデプロイが簡略化されます。

Microsoft。Identity.Web では、バージョン 2.12.0 以降で使用可能な `SignedAssertionFromManagedIdentity` 資格情報ソースの種類を使用した証明書レス認証がサポートされています。

### 証明書なしの認証について

このセクションでは、証明書なしの認証のしくみと、それを使用するタイミングについて説明します。

従来、機密クライアント アプリケーションは、クライアント シークレットまたは証明書を提示することで、Microsoft Entra ID に対して本人確認を行います。 どちらの方法でも、資格情報のライフサイクルを管理する必要があります。つまり、有効期限が切れる前にシークレットをローテーションし、証明書を更新し、安全に保存する必要があります。

フェデレーション ID 資格情報 (FIC) によってこのモデルが変更されます。 FIC では、アプリの登録とマネージド ID の間に信頼関係を構成します。 アプリケーションを認証する必要がある場合:

1. Microsoft。Identity.Web は、Azure ホスト上のマネージド ID エンドポイントからトークンを要求します。
2. ライブラリは、マネージド ID トークンを署名付きアサーションとして使用して、Microsoft Entra IDで認証します。
3. Microsoft Entra IDは、アプリの登録時にフェデレーション資格情報構成に対して署名済みアサーションを検証します。
4. Microsoft Entra IDは、要求されたリソースのアクセス トークンを発行します。

その結果、構成、コード、または環境変数にシークレットや証明書が存在しない、完全に資格情報のないデプロイになります。

#### 適切な認証方法を選択する

次の表は、証明書なしの認証が適切な選択であるタイミングを判断するのに役立ちます。

| シナリオ | 推奨される方法 |
| --- | --- |
| アプリはAzureで実行され、資格情報の管理をゼロにする必要がある | FIC を使用した証明書なし |
| アプリはAzureで実行されますが、オンプレミスのフォールバックをサポートする必要があります | FIC をプライマリとして使用する証明書ベースの資格情報 |
| アプリはAzure (オンプレミス、その他のクラウド) の外部で実行されます | 証明書またはクライアント シークレット |
| ローカル コンピューターでの開発とテスト | ローカル ストアからのクライアント シークレットまたは証明書 |

### 前提条件

開始する前に、次のリソースとツールがあることを確認します。

- **Azure サブスクリプション**。 アカウントがない場合は、[無料アカウントを作成](https://azure.microsoft.com/free/)してください。
- Microsoft Entra ID で、シナリオに必要な API アクセス許可を持つ **アプリ登録**。
- Azure内の **Managed Identity**、つまり、コンピューティング リソースにシステムによって割り当てられるもの、またはスタンドアロンでユーザーによって割り当てられるものとして機能するマネージドID。
- **Microsoft。Identity.Web** バージョン 2.12.0 以降がプロジェクトにインストールされています。
- Azure App Service、Azure Kubernetes Service (AKS)、Azure Container Apps、Azure 仮想マシンなど、マネージド ID をサポートするAzure コンピューティング リソース。

### 手順 1: マネージド ID を作成または識別する

システム割り当てマネージド ID またはユーザー割り当てマネージド ID を使用できます。 まだ作成していない場合は、シナリオの指示に従います。

#### オプション A: システム割り当てマネージド ID を使用する

システム割り当てマネージド ID は、Azure リソースのライフサイクルに関連付けられます。 App Service などのリソースでシステム割り当て ID を有効にすると、Azureによって ID が自動的に作成されます。

1. [Azure ポータル](https://portal.azure.com)で、コンピューティング リソース (App Service など) に移動します。
2. 左側のナビゲーション メニューから **[ID] を** 選択します。
3. **[システム割り当て済み]** タブで、**[状態]** を **[オン]** に設定します。
4. [ **保存] を** 選択し、アクションを確認します。
5. ID が作成されたら、 **オブジェクト (プリンシパル) ID をコピーします**。 この値は、フェデレーション資格情報を構成するときに必要です。

#### オプション B: ユーザー割り当てマネージド ID を作成する

ユーザー割り当てマネージド ID は、1 つ以上のコンピューティング リソースに割り当てることができるスタンドアロン Azure リソースです。

1. [Azure ポータル](https://portal.azure.com)で、**Managed Identities** を検索して選択します。
2. **を選択して**を作成します。
3. **サブスクリプション**、**リソース グループ**、**リージョン**を選択し、ID の**名前**を入力します。
4. [ **確認と作成**]、[ **作成**] の順に選択します。
5. デプロイが完了したら、新しいマネージド ID リソースを開きます。
6. **[概要**] ページから**クライアント ID を**コピーします。 この値は、アプリケーション構成に必要です。

### 手順 2: Azure ポータルでフェデレーション ID 資格情報を構成する

フェデレーション ID 資格情報は、アプリの登録とマネージド ID の間に信頼関係を確立します。 次の手順に従って作成します。

1. [Azure ポータル](https://portal.azure.com)で、**Microsoft Entra ID**&gt;**アプリの登録** に移動します。
2. アプリケーションで使用するアプリの登録を選択します。
3. 左側のナビゲーション メニューで、[ **証明書とシークレット**] を選択します。
4. [ **フェデレーション資格情報** ] タブを選択します。
5. **資格情報の追加**を選択します。
6. **[フェデレーション資格情報のシナリオ**] で、[**カスタマー マネージド キー**] または **[その他の発行者**] を選択します (使用可能なオプションは、ポータルのバージョンによって異なります)。
7. 次のフィールドを構成します。

    | フィールド | 価値 |
    | --- | --- |
    | **発行者** | `https://login.microsoftonline.com/{tenant-id}/v2.0` — `{tenant-id}`をMicrosoft Entraテナント ID に置き換えます。 |
    | **サブジェクト識別子** | マネージド ID の **オブジェクト (プリンシパル) ID** 。 システム割り当ての場合は、リソースの [ID] ページでこれを見つけます。 ユーザー割り当ての場合は、マネージド ID の [概要] ページの **[プリンシパル ID**] でこれを見つけます。 |
    | **氏名** | わかりやすい名前 (例: `fic-managed-identity-prod`)。 |
    | **オーディエンス** | `api://AzureADTokenExchange` (既定値)。 |
8. [**] を選択し、[**] を追加します。

Important

**サブジェクト識別子**は、マネージド ID の**オブジェクト (プリンシパル) ID と**正確に一致する必要があります。 不一致により、認証が失敗し、 `AADSTS70021` エラーが発生します。

#### Azure CLIを使用してフェデレーション ID 資格情報を構成する

または、Azure CLIを使用してフェデレーション資格情報を作成します。 次のコマンドは、アプリの登録時に資格情報を作成します。

```azurecli
az ad app federated-credential create \
    --id <app-object-id> \
    --parameters '{
        "name": "fic-managed-identity-prod",
        "issuer": "https://login.microsoftonline.com/<tenant-id>/v2.0",
        "subject": "<managed-identity-principal-id>",
        "audiences": ["api://AzureADTokenExchange"],
        "description": "FIC for production managed identity"
    }'
```

#### Azure サービス別の発行者 URL

フェデレーション資格情報の発行者 URL は、アプリケーションをホストするAzure サービスによって異なります。

| Azure サービス | 発行者 URL |
| --- | --- |
| Azure App Service/Azure Functions | `https://login.microsoftonline.com/{tenant-id}/v2.0` |
| Azure Container Apps | `https://login.microsoftonline.com/{tenant-id}/v2.0` |
| Azure Kubernetes Service (AKS) | クラスターの OIDC 発行者 URL ( `az aks show --query oidcIssuerProfile.issuerUrl`で取得) |
| Azure 仮想マシン | `https://login.microsoftonline.com/{tenant-id}/v2.0` |

#### サブジェクト識別子の形式

サブジェクト識別子の形式は、マネージド ID の種類によって異なります。

**システム割り当てマネージド ID** — リソースの **[ID** ] ページのオブジェクト (プリンシパル) ID を使用します。 これは GUID 値です (たとえば、 `a1b2c3d4-e5f6-7890-abcd-ef1234567890`)。

**ユーザー割り当てマネージド ID - マネージド ID** リソースの **[概要**] ページから**プリンシパル ID** (オブジェクト ID とも呼ばれます) を使用します。 これは GUID 値でもあります。

注

ワークロード ID を持つ AKS の場合、サブジェクト識別子は別の形式 ( `system:serviceaccount:{namespace}:{service-account-name}`) を使用します。 この値は、ポッドが使用する Kubernetes サービス アカウントと一致する必要があります。

### 手順 3: アプリケーションを構成する

#### appsettings.json の更新

`ClientCredentials`構成に `AzureAd` セクションを追加します。 `SourceType` を `SignedAssertionFromManagedIdentity` に設定します。

##### ユーザー割り当てマネージド ID の場合

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "YOUR_TENANT_ID",
    "ClientId": "YOUR_CLIENT_ID",
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity",
        "ManagedIdentityClientId": "USER_ASSIGNED_MSI_CLIENT_ID"
      }
    ]
  }
}
```

次のプレースホルダーを置き換えてください。

| プレースホルダー | 説明 |
| --- | --- |
| `YOUR_TENANT_ID` | Microsoft Entra テナント ID。 |
| `YOUR_CLIENT_ID` | アプリ登録のアプリケーション (クライアント) ID。 |
| `USER_ASSIGNED_MSI_CLIENT_ID` | ユーザー割り当てマネージド ID のクライアント ID (ID の [概要] ページから)。 |

##### システム割り当てマネージド ID の場合

システム割り当てマネージド ID を使用する場合は、 `ManagedIdentityClientId` プロパティを省略します。 Microsoft。Identity.Web では、ホストのシステム割り当て ID が自動的に使用されます。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "YOUR_TENANT_ID",
    "ClientId": "YOUR_CLIENT_ID",
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity"
      }
    ]
  }
}
```

#### Program.csにサービスを登録する

スタートアップ構成では、特別なコード変更は必要ありません。 標準Microsoft。Identity.Web 登録メソッドは、`ClientCredentials` セクションを自動的に読み取ります。

次の例では、ユーザーをサインインさせ、ダウンストリーム API を呼び出す Web アプリの認証を登録します。

```csharp
// For a web app that signs in users and calls downstream APIs
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();
```

次の例では、ダウンストリーム API を呼び出す Web API の認証を登録します。

```csharp
// For a web API that calls downstream APIs
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();
```

次の例では、ユーザー操作なしでデーモン アプリケーションの認証を登録します。

```csharp
// For a daemon application (no user interaction)
builder.Services.AddAuthentication()
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"));

builder.Services.AddTokenAcquisition()
    .AddInMemoryTokenCaches();
```

Microsoft。Identity.Web は、`SignedAssertionFromManagedIdentity` ソースの種類を検出し、トークン交換を透過的に処理します。

### システム割り当てマネージド ID とユーザー割り当てマネージド ID を比較する

アーキテクチャに最適なマネージド ID の種類を選択します。 次のセクションでは、トレードオフについて説明します。

#### システム割り当てマネージド ID

システム割り当て ID は、それが属するAzure リソースを使用して自動的に作成および削除されます。

**長所:**

- 管理する個別のリソースはありません。ID ライフサイクルはコンピューティング リソースと一致します。
- 単一リソースデプロイのセットアップが簡単です。
- 構成には`ManagedIdentityClientId`は必要ありません。

**Considerations:**

- 複数のリソース間で ID を共有することはできません。
- リソースを削除して再作成すると、ID が変更されます。フェデレーション ID 資格情報を更新する必要があります。

**次の場合に最適です。** 1 つのコンピューティング リソースが 1 つのアプリ登録にマップされる単一インスタンスデプロイ。

#### ユーザー割り当てマネージド ID

ユーザー割り当て ID は、独自のライフサイクルを持つスタンドアロン Azure リソースです。

**長所:**

- 複数のコンピューティング リソース間で 1 つの ID を共有します (たとえば、異なるリージョンの複数の App Service インスタンス)。
- ID は、コンピューティング リソースのライフサイクルとは無関係に保持されます。
- コンピューティング リソースをデプロイする前に、事前に作成して事前構成します。

**Considerations:**

- 管理する追加のAzure リソース。
- 構成で `ManagedIdentityClientId` を指定する必要があります。

**次の場合に最適です。** 複数インスタンスまたは複数リージョンのデプロイ、ブルーグリーンのデプロイ パターン、コンピューティング リソースが頻繁に再作成されるシナリオ。

### Azure コンピューティング サービスにデプロイする

アプリケーションを構成したら、マネージド ID をサポートする Azure コンピューティング サービスにデプロイします。

#### Azure App Service

1. App Service でマネージド ID を有効にします ( 手順 1 を参照)。
2. 任意の方法 (Visual Studio、Azure CLI、GitHub Actions) を使用して、アプリケーションを App Service にデプロイします。
3. デプロイした構成の `AzureAd` セクションが 手順 3 の設定と一致していることを確認します。
4. ユーザー割り当てマネージド ID を使用する場合は、App Service に割り当てます。

    ```azurecli
    az webapp identity assign \
      --resource-group <resource-group> \
      --name <app-service-name> \
      --identities <managed-identity-resource-id>
    ```
5. App Service を再起動して、ID の割り当てを取得します。

#### Azure Kubernetes サービス (AKS)

AKS の場合は、ワークロード ID を使用して、Kubernetes サービス アカウントをマネージド ID に関連付けます。 次の手順を実行します。

1. AKS クラスターでワークロード ID 機能を有効にします。

    ```azurecli
    az aks update \
      --resource-group <resource-group> \
      --name <aks-cluster-name> \
      --enable-oidc-issuer \
      --enable-workload-identity
    ```
2. マネージド ID クライアント ID で注釈が付けられた Kubernetes サービス アカウントを作成します。

    ```yaml
    apiVersion: v1
    kind: ServiceAccount
    metadata:
      name: my-app-sa
      namespace: default
      annotations:
        azure.workload.identity/client-id: "<USER_ASSIGNED_MSI_CLIENT_ID>"
    ```
3. AKS OIDC 発行者をマネージド ID にリンクするフェデレーション資格情報を作成します。
4. サービス アカウントを使用するようにポッドを構成します。

    ```yaml
    apiVersion: v1
    kind: Pod
    metadata:
      name: my-app
      namespace: default
      labels:
        azure.workload.identity/use: "true"
    spec:
      serviceAccountName: my-app-sa
      containers:
        - name: my-app
          image: <your-container-image>
    ```
5. ポッドをデプロイします。 ワークロード ID Webhook は、マネージド ID トークン エンドポイントに必要な環境変数を挿入します。

#### Azure Container Apps

1. マネージド ID を使用してコンテナー アプリを作成または更新します。

    ```azurecli
    az containerapp identity assign \
      --resource-group <resource-group> \
      --name <container-app-name> \
      --user-assigned <managed-identity-resource-id>
    ```
2. 適切な `AzureAd` 構成でコンテナー イメージをデプロイします。
3. マネージド ID トークン エンドポイントは、コンテナー内で自動的に使用できます。

### 証明書から証明書なしの認証に移行する

アプリケーションで現在証明書ベースの認証を使用している場合は、構成を最小限に抑えて証明書なしの認証に移行できます。

#### 移行手順を完了する

1. Azure コンピューティング リソースのマネージド ID を作成します (Step 1)。
2. フェデレーション **ID 資格情報を**アプリの登録に追加します (手順 2 を参照)。
3. **構成を更新** して、 `SignedAssertionFromManagedIdentity` 資格情報を追加します。 移行中は、既存の証明書資格情報をフォールバックとして保持できます。

    ```json
    {
      "AzureAd": {
        "Instance": "https://login.microsoftonline.com/",
        "TenantId": "YOUR_TENANT_ID",
        "ClientId": "YOUR_CLIENT_ID",
        "ClientCredentials": [
          {
            "SourceType": "SignedAssertionFromManagedIdentity",
            "ManagedIdentityClientId": "USER_ASSIGNED_MSI_CLIENT_ID"
          },
          {
            "SourceType": "KeyVault",
            "KeyVaultUrl": "https://your-keyvault.vault.azure.net",
            "KeyVaultCertificateName": "your-cert-name"
          }
        ]
      }
    }
    ```

    Microsoft。Identity.Web は、資格情報ソースを順番に試行します。 Azureで実行すると、最初の資格情報 (`SignedAssertionFromManagedIdentity`) が成功します。 失敗した場合 (たとえば、ローカル開発中)、ライブラリは証明書にフォールバックします。
4. 運用環境に適用する前に、ステージング環境に**デプロイして検証**します。
5. **証明書** なしの認証が運用環境で動作することを確認した後、構成から証明書資格情報を削除します。
6. **Azure Key Vaultから証明書**を削除し、不要になったらアプリの登録を削除します。

#### 構成の前後を比較する

次の例は、証明書ベースから証明書レス認証への構成の変更を示しています。

**従来の（証明書ベース）:**

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://your-keyvault.vault.azure.net",
        "KeyVaultCertificateName": "your-cert-name"
      }
    ]
  }
}
```

**証明書不要の場合：**

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity",
        "ManagedIdentityClientId": "USER_ASSIGNED_MSI_CLIENT_ID"
      }
    ]
  }
}
```

### 一般的なエラーのトラブルシューティング

証明書なしの認証に関する問題を診断して解決するには、次のガイダンスを使用します。

#### AADSTS70021: 一致するフェデレーション ID レコードが見つかりません

**原因：** フェデレーション ID 資格情報のサブジェクト識別子が、マネージド ID のオブジェクト (プリンシパル) ID と一致しません。

**解決方法:**

1. Azure ポータルで、マネージド ID リソースに移動し、**Principal ID** (オブジェクト ID とも呼ばれます) を **Overview** ページからコピーします。
2. アプリ登録の&gt;に移動し、&gt;を確認します。
3. **[サブジェクト識別子**] フィールドがプリンシパル ID と正確に一致するかどうかを確認します。
4. 値が一致しない場合は、資格情報を削除し、正しいサブジェクト識別子で再作成します。

#### AADSTS700024: クライアント アサーションが有効な時間範囲に含まれていません

**原因：** 署名付きアサーションの有効期限が切れているか、システム クロックが偏っている場合に使用されるマネージド ID トークン。

**解決方法:**

- Azure リソースのシステム クロックが正確であることを確認します。
- アプリケーションを再起動して、新しいマネージド ID トークン要求を強制します。
- コンテナーで実行する場合は、コンテナーのクロックがホストと同期されていることを確認します。

#### ManagedIdentityException: マネージド ID エンドポイントを使用できません

**Cause:** アプリケーションは、Azure インスタンス メタデータ サービス (IMDS) またはマネージド ID トークン エンドポイントに到達できません。

**解決方法:**

- マネージド ID をサポートするAzureコンピューティング リソースでアプリケーションが実行されていることを確認します。
- マネージド ID が有効になっており、コンピューティング リソースに割り当てられているかどうかを確認します。
- AKS の場合は、ワークロード ID webhook が実行されており、ポッドに正しいサービス アカウント注釈があることを確認します。
- ローカル開発では、このエラーが発生する可能性があります。 フォールバック資格情報ソースを使用します ( 移行手順を参照)。

#### AADSTS700016: ディレクトリにアプリケーションが見つかりません

**原因：** 構成の `ClientId` が、指定したテナントでの有効なアプリ登録と一致しません。

**解決方法:**

- `ClientId`がアプリ登録の**アプリケーション (クライアント) ID と**一致するかどうかを確認します。
- `TenantId`が、アプリが登録されているテナントと一致するかどうかを確認します。

#### デバッグログを有効化する

**原因：** 資格情報ソースの順序または構成の不一致により、ライブラリが FIC 資格情報をスキップする可能性があります。

**解決方法:**

1. Microsoft.Identity.Webでログ記録を有効にして、トークン取得の詳細な手順を確認します。 次のコードは、ID ライブラリのデバッグ レベルのログ記録を構成します。

    ```csharp
    builder.Services.AddLogging(logging =>
    {
        logging.AddConsole();
        logging.SetMinimumLevel(LogLevel.Debug);
        logging.AddFilter("Microsoft.Identity", LogLevel.Debug);
    });
    ```
2. ライブラリが試行した資格情報ソースと返されたエラーに関するメッセージのログを確認します。

#### ユーザー割り当てマネージド ID が取得されない

**原因：** 複数のユーザー割り当てマネージド ID がコンピューティング リソースに割り当てられている場合、 `ManagedIdentityClientId` が指定されていない場合、ライブラリで間違った ID が使用される可能性があります。

**解決方法:**

- ユーザー割り当てマネージド ID を使用する場合は、常に `ManagedIdentityClientId` プロパティを指定します。
- クライアント ID が、フェデレーション ID 資格情報を構成した ID と一致するかどうかを確認します。

### セキュリティ上の利点を確認する

FIC を使用した証明書レス認証は、従来の資格情報ベースのアプローチよりも大きなセキュリティ上の利点を提供します。

#### 漏えいするシークレットなし

構成または展開成果物には証明書ファイル、PFX パスワード、またはクライアント シークレットが存在しないため、攻撃者が抽出するものはありません。 攻撃者が構成ファイルへの読み取りアクセス権を取得した場合でも、Azureの外部からアプリケーションを偽装することはできません。

#### 資格情報のローテーションなし

マネージド ID トークンは有効期間が短く、Azure プラットフォームによって自動的に更新されます。 ローテーション スケジュールを実装したり、有効期限を監視したり、デプロイ全体で資格情報の更新を調整したりする必要はありません。

#### 攻撃面の縮小

マネージド ID トークン エンドポイントには、ID が割り当てられている特定のAzure リソースからのみアクセスできます。 攻撃者は、別のホスト、ネットワーク、またはクラウド環境の資格情報を使用できません。

#### コンプライアンスの簡素化

有効期間が長い資格情報がないと、コンプライアンスに関するいくつかのカテゴリの問題を排除できます。

- ソース管理、環境変数、または構成ファイルに格納されているシークレットはありません。
- 監査、ローテーション、または取り消しを行う重要な資料はありません。
- 保守する証明書インフラストラクチャ (CA、更新プロセス) はありません。

#### 多層防御

証明書なしの認証を他のAzureセキュリティ機能と組み合わせて、階層型保護を実現します。

- **Azure RBAC**: どの ID がどのリソースにアクセスできるかを制御します。
- **条件付きアクセス**: ID のリスク、場所、デバイスの状態に基づいてポリシーを適用します。
- **Private エンドポイント**: Azure リソースへのネットワーク アクセスを制限します。
- **Microsoft Defender for Cloud**: 疑わしい認証パターンを監視します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/authentication/certificates"} -->
## Microsoft.Identity.Web で証明書を使用します。

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificates
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoftで証明書ベースの認証を構成する方法について説明します。Azure Key Vault、証明書ストア、ファイル パス、または Base64 でエンコードされた値を使用する Identity.Web。

Microsoft。Identity.Web では、機密クライアント アプリケーションのクライアント シークレットに代わるセキュリティで保護された代替手段として、証明書ベースの認証がサポートされています。 証明書では非対称暗号化が使用されるため、秘密キー所有者のみが認証できます。

この記事では、さまざまなソースから証明書の資格情報を構成し、アプリに登録して、運用環境で管理します。

#### 証明書を使用する理由

| 要因 | クライアント シークレット | 証書 |
| --- | --- | --- |
| **Security** | 共有シークレット (対称) | 非対称キー ペア |
| **回転** | アプリの再デプロイまたは構成の変更が必要 | Key Vaultを介して自動化できます |
| **露出リスク** | 構成内のシークレットが漏洩する可能性がある | 秘密キーはセキュリティで保護されたストレージにとどまります |
| **コンプライアンス** | エンタープライズ ポリシーを満たしていない可能性がある | ほとんどのエンタープライズ セキュリティ要件を満たす |
| **推奨対象** | 開発、プロトタイプ作成 | プロダクション ワークロード |

Important

Microsoftは、運用アプリケーションのクライアント シークレットよりも証明書を推奨します。 最高のセキュリティ体制を実現するには、ホスティング環境で証明書 [レス認証](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificateless) (マネージド ID またはワークロード ID フェデレーション) がサポートされている場合に使用します。

#### どのように機能するのか

1. 秘密キーを使用して X.509 証明書を生成または取得します。
2. 証明書の **public key** (または拇印) をMicrosoft Entraアプリの登録に登録します。
3. 実行時に、Microsoft。Identity.Web は、構成されたソースから証明書 (秘密キーを含む) を読み込みます。
4. ライブラリは秘密キーを使用してクライアント アサーションに署名し、トークンを取得するためにMicrosoft Entra IDに送信します。

#### 証明書のソース

Microsoft。Identity.Web では、複数のソースからの証明書の読み込みがサポートされています。

| ソースの種類 | `SourceType`値 | 最適な対象者 |
| --- | --- | --- |
| Azure Key Vault | `KeyVault` | 運用環境 (推奨) |
| 証明書ストア | `StoreWithThumbprint` または `StoreWithDistinguishedName` | Windows サーバー、オンプレミス |
| ファイルパス | `Path` | アプリ開発とコンテナー化 |
| Base64 でエンコードされた文字列 | `Base64Encoded` | Kubernetes シークレット、CI/CD パイプライン |

証明書資格情報は、`ClientCertificates` (または`AzureAd`) 構成セクション内の `AzureAdB2C` 配列で構成します。 ローテーション シナリオでは、複数の証明書 (Microsoft) を指定できます。Identity.Web は、最初に検出された有効な証明書を使用します。

### Azure Key Vaultから (推奨)

Azure Key Vaultは、運用環境の証明書に推奨されるソースです。 一元管理、アクセス制御、監査、自動ローテーション機能が提供されます。

#### コンフィギュレーション

証明書の構成を `appsettings.json`に追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",

    "ClientCertificates": [
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://your-keyvault-name.vault.azure.net",
        "KeyVaultCertificateName": "your-certificate-name"
      }
    ]
  }
}
```

| 財産 | 説明 |
| --- | --- |
| `SourceType` | `"KeyVault"`である必要があります。 |
| `KeyVaultUrl` | Azure Key Vaultの URI (たとえば、`https://myapp-kv.vault.azure.net`)。 |
| `KeyVaultCertificateName` | Key Vaultに格納されている証明書の名前。 |

#### Key Vault アクセス ポリシーを設定する

アプリケーションの ID には、Key Vaultから証明書を読み取るアクセス許可が必要です。 これを付与する方法は、ボールト アクセス ポリシー モデルを使用するか、Azure ロールベースのアクセス制御 (RBAC) を使用するかによって決まります。

##### オプション 1: ボールト アクセス ポリシー

```azurecli
az keyvault set-policy \
  --name your-keyvault-name \
  --object-id <app-or-managed-identity-object-id> \
  --certificate-permissions get list \
  --secret-permissions get
```

注

Azure Key Vaultは秘密キーを証明書にリンクされたシークレットとして格納するため、`--secret-permissions get` アクセス許可が必要です。 Microsoft。Identity.Web は、証明書とその秘密キーの両方にアクセスする必要があります。

##### オプション 2: AZURE RBAC

**Key Vault Certificate User** ロールをアプリケーションの ID に割り当てます。

```azurecli
az role assignment create \
  --role "Key Vault Certificate User" \
  --assignee <app-or-managed-identity-object-id> \
  --scope /subscriptions/<sub-id>/resourceGroups/<rg>/providers/Microsoft.KeyVault/vaults/<vault-name>
```

#### マネージド ID を使用してKey Vaultにアクセスする

アプリが Azure (App Service、Azure Functions、Azure Kubernetes Service、VM) で実行されている場合は、マネージド ID を使用してKey Vaultに対する認証を行います。 これにより、ボールトそのものにアクセスするための資格情報が必要なくなります。

##### システム割り当てマネージド ID

アプリでシステム割り当てマネージド ID が有効になっている場合は、Microsoft。Identity.Web は、`DefaultAzureCredential` を自動的に使用して、Key Vaultに対する認証を行います。 `ClientCertificates` エントリを超える追加の構成は必要ありません。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",

    "ClientCertificates": [
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://your-keyvault-name.vault.azure.net",
        "KeyVaultCertificateName": "your-certificate-name"
      }
    ]
  }
}
```

##### ユーザー割り当てマネージド ID

ユーザー割り当てマネージド ID の場合は、Key Vault証明書記述子で `ManagedIdentityClientId`を指定します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",

    "ClientCertificates": [
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://your-keyvault-name.vault.azure.net",
        "KeyVaultCertificateName": "your-certificate-name",
        "ManagedIdentityClientId": "user-assigned-managed-identity-client-id"
      }
    ]
  }
}
```

ヒント

開発中にローカルで実行すると、`DefaultAzureCredential`はAzure CLIまたはVisual Studio資格情報にフォールバックします。 `az login` でサインインしていること、および開発者アカウントに適切なKey Vaultアクセス許可があることを確認します。

### 証明書ストアから (Windowsのみ)

Windowsでは、Windows証明書ストアから証明書を読み込むことができます。 これは、オンプレミスまたは IIS でホストされる展開で一般的です。

#### 拇印による認証

`StoreWithThumbprint`を使用して、SHA-1 拇印で証明書を識別します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",

    "ClientCertificates": [
      {
        "SourceType": "StoreWithThumbprint",
        "CertificateStorePath": "CurrentUser/My",
        "CertificateThumbprint": "A1B2C3D4E5F6A1B2C3D4E5F6A1B2C3D4E5F6A1B2"
      }
    ]
  }
}
```

| 財産 | 説明 |
| --- | --- |
| `SourceType` | `"StoreWithThumbprint"`である必要があります。 |
| `CertificateStorePath` | 証明書ストアの場所。 一般的な値: `"CurrentUser/My"`、 `"LocalMachine/My"`。 |
| `CertificateThumbprint` | 証明書の SHA-1 拇印 (40 16 進文字)。 |

#### 識別名

`StoreWithDistinguishedName`を使用して、サブジェクト名で証明書を識別します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",

    "ClientCertificates": [
      {
        "SourceType": "StoreWithDistinguishedName",
        "CertificateStorePath": "CurrentUser/My",
        "CertificateDistinguishedName": "CN=MyAppCertificate"
      }
    ]
  }
}
```

| 財産 | 説明 |
| --- | --- |
| `SourceType` | `"StoreWithDistinguishedName"`である必要があります。 |
| `CertificateStorePath` | 証明書ストアの場所。 一般的な値: `"CurrentUser/My"`、 `"LocalMachine/My"`。 |
| `CertificateDistinguishedName` | 証明書のサブジェクト識別名 (たとえば、 `"CN=MyAppCertificate"`)。 |

#### 証明書ストアの場所

次の表に、一般的な証明書ストア パスと、それらにアクセスするために必要なアクセス許可を示します。

| Path | 説明 | 権限が必要です |
| --- | --- | --- |
| `CurrentUser/My` | 現在のユーザーの個人用ストア | ユーザー レベルのアクセス |
| `LocalMachine/My` | システム全体の個人用ストア | 管理者アクセス |
| `LocalMachine/Root` | 信頼されたルート CA | 管理者アクセス |
| `CurrentUser/Root` | 現在のユーザーの信頼されたルート CA | ユーザー レベルのアクセス |

注

IIS でホストする場合、アプリケーション プール ID には証明書の秘密キーへの読み取りアクセス権が必要です。 証明書 MMC スナップインの [ **秘密キーの管理** ] オプションを使用して、これを許可できます。

### ファイル パスから

証明書は、ディスク上の `.pfx` (PKCS#12) ファイルから直接読み込むことができます。

Warnung

運用環境では、パスワードが構成されているディスクに証明書ファイル **を格納することはお勧めしません**。 この方法は、ローカル開発、またはファイル システムがセキュリティで保護されている環境 (コンテナーにマウントされたシークレットなど) でのみ使用します。

#### コンフィギュレーション

証明書ファイルのパスとパスワードを `appsettings.json`に追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",

    "ClientCertificates": [
      {
        "SourceType": "Path",
        "CertificateDiskPath": "/path/to/certificate.pfx",
        "CertificatePassword": "your-certificate-password"
      }
    ]
  }
}
```

| 財産 | 説明 |
| --- | --- |
| `SourceType` | `"Path"`である必要があります。 |
| `CertificateDiskPath` | `.pfx` ファイルへの絶対パスまたは相対パス。 |
| `CertificatePassword` | `.pfx` ファイルのパスワード。 証明書にパスワードがない場合は、このプロパティを省略するか、空の文字列に設定します。 |

ヒント

パスワードをプレーン テキストで `appsettings.json`に格納しないようにするには、環境変数またはシークレット マネージャーからパスワードを参照します。

**.NET ユーザー シークレット (開発) の使用:**

```bash
dotnet user-secrets set "AzureAd:ClientCertificates:0:CertificatePassword" "your-password"
```

**環境変数の使用:**

```bash
export AzureAd__ClientCertificates__0__CertificatePassword="your-password"
```

### Base64 でエンコードされた値から

証明書は Base64 でエンコードされた文字列として指定できます。 この方法は、環境変数、Kubernetes シークレット、または CI/CD パイプライン変数を使用して証明書を挿入する場合に便利です。

#### コンフィギュレーション

Base64 でエンコードされた証明書の値を `appsettings.json`に追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",

    "ClientCertificates": [
      {
        "SourceType": "Base64Encoded",
        "Base64EncodedValue": "MIIKcQIBAzCCCi0GCSqGSIb3DQEHAaCCCh4Egg..."
      }
    ]
  }
}
```

| 財産 | 説明 |
| --- | --- |
| `SourceType` | `"Base64Encoded"`である必要があります。 |
| `Base64EncodedValue` | Base64 文字列としてエンコードされた完全な証明書 (秘密キーを含む)。 |

#### Base64 値を生成する

`.pfx` ファイルを Base64 文字列に変換します。

**PowerShell**:

```powershell
$certBytes = [System.IO.File]::ReadAllBytes("path/to/certificate.pfx")
$base64 = [System.Convert]::ToBase64String($certBytes)
$base64 | Set-Clipboard  # Copies to clipboard
```

**Bash：**

```bash
base64 -w 0 path/to/certificate.pfx
```

#### Kubernetes シークレットでの使用

Base64 でエンコードされた証明書を Kubernetes シークレットに格納し、環境変数にマップします。

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: app-cert-secret
type: Opaque
data:
  AzureAd__ClientCertificates__0__Base64EncodedValue: <base64-encoded-pfx>
```

デプロイ内のシークレットを参照する。

```yaml
env:
  - name: AzureAd__ClientCertificates__0__SourceType
    value: "Base64Encoded"
  - name: AzureAd__ClientCertificates__0__Base64EncodedValue
    valueFrom:
      secretKeyRef:
        name: app-cert-secret
        key: AzureAd__ClientCertificates__0__Base64EncodedValue
```

#### CI/CD パイプラインでの使用

Azure DevOpsまたはGitHub Actionsで、Base64 でエンコードされた証明書をシークレット変数として格納し、実行時に環境変数として設定します。

**GitHub Actions例:**

```yaml
env:
  AzureAd__ClientCertificates__0__SourceType: "Base64Encoded"
  AzureAd__ClientCertificates__0__Base64EncodedValue: ${{ secrets.APP_CERTIFICATE_BASE64 }}
```

**Azure DevOps例:**

```yaml
variables:
  AzureAd__ClientCertificates__0__SourceType: "Base64Encoded"
  AzureAd__ClientCertificates__0__Base64EncodedValue: $(AppCertificateBase64)
```

Important

証明書は Base64 でエンコードされていますが、秘密キーが含まれており、シークレットとして扱う必要があります。 CI/CD パイプラインでは常にシークレット変数を使用します。Base64 でエンコードされた証明書をソース管理にコミットしないでください。

### C# コードで証明書を構成する

JSON 構成に加えて、`CredentialDescription` の `Microsoft.Identity.Abstractions` クラスを使用して、証明書資格情報をプログラムで構成できます。

#### ヘルパー メソッド

`CredentialDescription` クラスは、証明書のソースの種類ごとに静的ヘルパー メソッドを提供します。

```csharp
using Microsoft.Identity.Abstractions;

// From Azure Key Vault
var kvCredential = CredentialDescription.FromKeyVault(
    "https://your-keyvault-name.vault.azure.net",
    "your-certificate-name");

// From certificate store (by thumbprint)
var thumbprintCredential = CredentialDescription.FromCertificateStore(
    "CurrentUser/My",
    thumbprint: "A1B2C3D4E5F6A1B2C3D4E5F6A1B2C3D4E5F6A1B2");

// From certificate store (by distinguished name)
var dnCredential = CredentialDescription.FromCertificateStore(
    "CurrentUser/My",
    distinguishedName: "CN=MyAppCertificate");

// From file path
var pathCredential = CredentialDescription.FromCertificatePath(
    "/path/to/certificate.pfx",
    "your-certificate-password");

// From Base64-encoded string
var base64Credential = CredentialDescription.FromBase64String(
    "MIIKcQIBAzCCCi0GCSqGSIb3DQEHAaCCCh4Egg...");
```

#### ASP.NET Coreで使用する

認証を構成するときに、資格情報の説明を直接渡します。

```csharp
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(options =>
    {
        options.Instance = "https://login.microsoftonline.com/";
        options.TenantId = "your-tenant-id";
        options.ClientId = "your-client-id";
        options.ClientCredentials = new[]
        {
            CredentialDescription.FromKeyVault(
                "https://your-keyvault-name.vault.azure.net",
                "your-certificate-name")
        };
    });
```

ヒント

ヘルパー メソッドは、 `CredentialDescription` オブジェクトのプロパティを手動で設定することと同じです。 `appsettings.json`ではなく、コードで資格情報を構成するときに、より簡潔な構文が提供されます。

### 開発用の自己署名証明書を作成する

ローカルでの開発とテストでは、自己署名証明書を作成できます。 運用環境では自己署名証明書を使用しないでください。

#### PowerShell の使用 (Windows)

次のコマンドを実行して自己署名証明書を作成し、エクスポートし、拇印を表示します。

```powershell
$cert = New-SelfSignedCertificate `
  -Subject "CN=MyDevCertificate" `
  -CertStoreLocation "Cert:\CurrentUser\My" `
  -KeyExportPolicy Exportable `
  -KeySpec Signature `
  -KeyLength 2048 `
  -KeyAlgorithm RSA `
  -HashAlgorithm SHA256 `
  -NotAfter (Get-Date).AddYears(2)

# Export the .pfx file (with private key)
$password = ConvertTo-SecureString -String "YourPassword123!" -Force -AsPlainText
Export-PfxCertificate -Cert $cert -FilePath ".\MyDevCertificate.pfx" -Password $password

# Export the .cer file (public key only — for app registration)
Export-Certificate -Cert $cert -FilePath ".\MyDevCertificate.cer"

# Display the thumbprint
Write-Host "Thumbprint: $($cert.Thumbprint)"
```

#### OpenSSL (クロスプラットフォーム) の使用

次のコマンドを実行して証明書を生成し、 `.pfx` ファイルとしてパッケージ化し、拇印を表示します。

```bash
# Generate a self-signed certificate and private key
openssl req -x509 -newkey rsa:2048 \
  -keyout key.pem -out cert.pem \
  -days 730 -nodes \
  -subj "/CN=MyDevCertificate"

# Package into a .pfx file
openssl pkcs12 -export \
  -out MyDevCertificate.pfx \
  -inkey key.pem -in cert.pem \
  -passout pass:YourPassword123!

# Get the thumbprint
openssl x509 -in cert.pem -noout -fingerprint -sha1
```

#### .NET CLI の使用

開発用 HTTPS 証明書を `.pfx` ファイルとしてエクスポートします。

```bash
dotnet dev-certs https --export-path ./MyDevCertificate.pfx --password YourPassword123!
```

注

`dotnet dev-certs` コマンドは、HTTPS 開発証明書を生成します。 証明書の読み込みのテストに使用できますが、これは主にローカル HTTPS を対象としており、すべての認証テスト シナリオに適していない場合があります。

### Microsoft Entra IDに証明書を登録する

証明書を作成または取得した後、その公開キーを Microsoft Entra ID のアプリ登録に登録する必要があります。

#### Azure ポータルの使用

1. [Azure ポータル](https://portal.azure.com)に移動し、**Microsoft Entra ID**&gt;**アプリの登録** に移動します。
2. アプリケーションを選択します。
3. **証明書とシークレット**&gt;**Certificates**&gt;**証明書のアップロード**を選択します。
4. `.cer`含む`.pem`またはファイルをアップロードします。 秘密キーを含む `.pfx` ファイルをアップロードしないでください。
5. アップロード後に表示される **拇印** の値に注意してください。構成に必要な場合があります。

#### Azure CLIの使用

```azurecli
az ad app credential reset \
  --id <application-client-id> \
  --cert @/path/to/certificate.pem \
  --append
```

`--append` フラグは、既存の資格情報を削除せずに証明書を追加します。

#### Microsoft Graph PowerShell の使用

```powershell
$certData = [System.IO.File]::ReadAllBytes(".\MyDevCertificate.cer")
$base64Cert = [System.Convert]::ToBase64String($certData)

$keyCredential = @{
    type = "AsymmetricX509Cert"
    usage = "Verify"
    key = [System.Convert]::FromBase64String($base64Cert)
    displayName = "MyAppCertificate"
}

Update-MgApplication -ApplicationId <app-object-id> -KeyCredentials @($keyCredential)
```

Important

**公開キー** (`.cer`または`.pem`) のみをアプリ登録にアップロードします。 秘密キーを含む `.pfx` ファイルをアップロードしないでください。 秘密キーは安全に保存され、アプリケーションにのみアクセスできる必要があります。

### 証明書ローテーション

証明書のローテーションでは、期限切れの証明書が期限切れになる前に新しい証明書に置き換えられ、サービスが中断されないようにします。

#### 戦略: 証明書の重複

推奨される方法では、重複する有効期間が使用されます。

1. 現在の証明書の有効期限が切れる前 (たとえば、30 ~ 60 日前) に**新しい証明書を生成**します。
2. **既存の証明書と共にMicrosoft Entraアプリの登録に新しい証明書**を登録します。 Microsoft Entra IDは、登録されている証明書によって署名されたトークンを受け入れます。
3. **新しい証明書**をアプリケーションの証明書ソース (Key Vault、証明書ストアなど) にデプロイします。
4. 新しい証明書をポイントするように**構成を更新**します (必要な場合)。
5. すべてのインスタンスが新しい証明書を使用することを確認した後、アプリの登録から**古い証明書を削除**します。

#### 構成内の複数の証明書

Microsoft。Identity.Web では、複数の証明書の指定がサポートされています。 ライブラリはそれらを順番に試行し、最初の有効な証明書を使用します。

```json
{
  "AzureAd": {
    "ClientCertificates": [
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://your-keyvault.vault.azure.net",
        "KeyVaultCertificateName": "new-cert-2026"
      },
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://your-keyvault.vault.azure.net",
        "KeyVaultCertificateName": "current-cert-2025"
      }
    ]
  }
}
```

#### Azure Key Vaultを使用した自動回転

Azure Key Vaultでは、証明書の自動更新がサポートされます。 自動ローテーションを有効にする場合:

1. Key Vaultは、有効期限が切れる前に新しい証明書バージョンを生成します。
2. Microsoft。Identity.Web は、(次の証明書フェッチ時に) 最新バージョンを自動的に取得します。
3. 古い証明書のバージョンは、有効期限が切れるまで有効なままです。

Key Vaultで自動ローテーションを構成するには:

```azurecli
az keyvault certificate set-attributes \
  --vault-name your-keyvault-name \
  --name your-certificate-name \
  --policy @rotation-policy.json
```

ヒント

実行時間の長いプロセスを使用するアプリケーションの場合は、定期的な証明書更新の実装を検討してください。 Microsoft。Identity.Web は、証明書をメモリにキャッシュします。 証明書がKey Vaultでローテーションされた場合、アプリケーションは次回新しい MSAL 機密クライアント アプリケーション インスタンスを作成する必要がある場合に、新しい証明書を取得します。

### 証明書エラーのトラブルシューティングを行う

このセクションでは、一般的なエラー メッセージとその解決策を示します。

#### 一般的なエラー

##### 証明書が見つかりません

**エラー メッセージ:**

```text
System.Security.Cryptography.CryptographicException: The certificate cannot be found.
```

**考えられる原因と解決策:**

| 原因 | ソリューション |
| --- | --- |
| 間違った拇印 | 構成の拇印がインストールされている証明書と一致していることを確認します。 非表示の文字 (スペース、非表示の Unicode) を削除します。 |
| 間違った証明書ストア | 証明書 `CertificateStorePath` インストールされている場所と一致したことを確認します (`CurrentUser/My` と `LocalMachine/My`)。 |
| 証明書がインストールされていない | `certmgr.msc` (CurrentUser) または `certlm.msc` (LocalMachine) を使用して、証明書を正しいストアにインポートします。 |
| Key Vault名の不一致 | `KeyVaultUrl`と`KeyVaultCertificateName`が正しいことを確認します。 |
| ファイルが見つかりません | `CertificateDiskPath`が既存の`.pfx` ファイルを指しており、アプリケーションに読み取りアクセス権があることを確認します。 |

##### Key Vaultへのアクセスが拒否されました

**エラー メッセージ:**

```text
Azure.RequestFailedException: The user, group or application '...' does not have certificates get permission on key vault '...'
```

**ソリューション**

- アクセス ポリシーで`get`とシークレットの両方アクセス許可が付与されていることを確認**します**。
- AZURE RBAC を使用する場合は、ID に **Key Vault Certificate User** ロールがあることを確認します。
- マネージド ID の場合は、ID が有効になっており、ポリシーで正しいオブジェクト ID が使用されていることを確認します。

##### 証明書の秘密キーにアクセスできない

**エラー メッセージ:**

```text
System.Security.Cryptography.CryptographicException: Keyset does not exist.
```

**ソリューション**

- Windows/IIS では、アプリケーション プール ID が秘密キーに**read** アクセスできることを確認します。 秘密 **キーの管理**を使用してアクセス権を付与するには、証明書 MMC スナップインを使用します。
- Linux では、 `.pfx` ファイルに適切なファイルアクセス許可 (`chmod 600`) があることを確認します。
- 証明書が秘密キー (`Export-PfxCertificate` または `openssl pkcs12 -export`) でエクスポートされていることを確認します。

##### 証明書の有効期限が切れました

**エラー メッセージ:**

```text
AADSTS700027: Client assertion contains an invalid signature. The key was expired.
```

**ソリューション**

- 証明書の有効期間 ( `openssl x509 -in cert.pem -noout -dates`) を確認します。
- 新しい証明書を生成し、アプリの登録とアプリケーションの構成の両方を更新します。
- 将来の有効期限の問題を防ぐために、証明書のローテーションを実装します。 「 証明書のローテーション」を参照してください。

##### 証明書のパスワードが正しくありません

**エラー メッセージ:**

```text
System.Security.Cryptography.CryptographicException: The specified network password is not correct.
```

**ソリューション**

- `CertificatePassword`が、`.pfx` ファイルのエクスポート時に使用したパスワードと一致するかどうかを確認します。
- 環境変数を使用する場合は、エンコードの問題 (末尾の改行、特殊文字) を確認します。
- 既知のパスワードを使用して証明書を再エクスポートします。

#### 診断チェックリスト

証明書認証が機能しない場合は、次のチェックリストを使用します。

- [ ] **証明書の有効性** — 証明書は有効期間内ですか? `NotBefore`と`NotAfter`の日付を確認します。
- [ ] **アプリの登録** — 証明書の公開キーは正しいアプリ登録にアップロードされていますか?
- [ ] **拇印の一致** — 構成の拇印はアプリ登録の証明書と一致しますか?
- [ ] **秘密キー アクセス** — アプリケーション プロセスは証明書の秘密キーを読み取ることができますか?
- [ ] **Key Vault アクセス許可** — Key Vault ソースの場合、ID には `certificates/get` と `secrets/get` アクセス許可の両方がありますか?
- [ ] **構成セクション** — 正しいセクション (`AzureAd` または `AzureAdB2C`) の下の証明書の構成ですか?
- [ ] **NuGet パッケージ** — `Microsoft.Identity.Web`は最新ですか? 以前のバージョンでは、特定の証明書ソースの種類のサポートが不足している可能性があります。

#### ログ記録を有効にする

詳細な診断情報を取得するには、MSAL ログを有効にします。

```csharp
builder.Services.AddMicrosoftIdentityWebAppAuthentication(builder.Configuration, "AzureAd")
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

builder.Logging.AddFilter("Microsoft.Identity", LogLevel.Debug);
```

証明書の読み込み、クライアント アサーションの作成、トークンの取得に関するメッセージのログを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/authentication/client-secrets"} -->
## Microsoft.Identity.Web でクライアント シークレットを使用します。

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/client-secrets
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Webでクライアントシークレット認証を開発とテスト用に構成し、運用環境の資格情報に移行する方法を学びます。

クライアント シークレットは、Microsoft ID プラットフォームからトークンを要求するときにアプリケーションが ID を証明するために使用する文字列値です。 Microsoft。Identity.Web は、機密クライアント アプリケーションの資格情報の種類の 1 つとしてクライアント シークレットをサポートします。

Important

クライアント シークレットは、 **開発環境とテスト環境**でのみ使用する必要があります。 運用ワークロードの場合は、 [証明書](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificates) または [証明書なしの資格情報](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificateless) (マネージド ID やフェデレーション ID 資格情報など) を使用します。 クライアント シークレットは、証明書ベースの資格情報よりも侵害が容易であり、特定の操作にスコープを設定することはできません。

### 資格情報タイプの選択

機密クライアント アプリケーションには、Microsoft ID プラットフォームで認証するための資格情報が必要です。 Microsoft。Identity.Web では、`ClientCredentials` 構成セクションを通じて、次の資格情報の種類がサポートされます。

| 認証タイプ | 推奨される環境 | セキュリティ レベル |
| --- | --- | --- |
| **クライアント シークレット** | 開発、テスト | 低 |
| **証書** | ステージング、運用 | 高 |
| **マネージド ID** | Azureホスト型運用環境 | 最高 |
| **フェデレーション ID** | CI/CD、Kubernetes | 高 |

クライアント シークレットは、Microsoft Entra IDでアプリに登録された単純な文字列です。 これらはセットアップするのが最も簡単な資格情報の種類ですが、セキュリティ上の重要な制限もあります。

- ソース コード、ログ、または構成ファイルで誤って公開される可能性があります。
- 有効期限があり、手動でローテーションする必要があります。
- これらは、シークレットの所有を超えて呼び出し元の ID の暗号化証明を提供しません。

### appsettings.json でクライアント シークレットを構成する

クライアント シークレットを構成するには、`ClientCredentials` ファイルの `AzureAd` セクションに`appsettings.json`配列を追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "YOUR_TENANT_ID",
    "ClientId": "YOUR_CLIENT_ID",
    "ClientCredentials": [
      {
        "SourceType": "ClientSecret",
        "ClientSecret": "YOUR_SECRET_VALUE"
      }
    ]
  }
}
```

`ClientCredentials`配列は、複数のエントリをサポートしています。 Microsoft。Identity.Web は、各資格情報が成功するまで順番に試行します。これは、シークレットローテーションのシナリオに役立ちます。

Warnung

実際のシークレット値をソース管理にコミットしないでください。 前の例の `YOUR_SECRET_VALUE` プレースホルダーは、次のセクションで説明するように、セキュリティで保護されたストアへの参照に置き換える必要があります。

### 開発用のシークレットを格納する

このセクションでは、ローカル開発時にシークレット値をソース コードから除外する方法について説明します。

#### .NET ユーザーシークレット

ローカル開発中にシークレットを格納するための推奨される方法は、 [Secret Manager ツール](https://learn.microsoft.com/ja-jp/aspnet/core/security/app-secrets)です。 ユーザー シークレットは、プロジェクト ツリーの外部に機密データを格納するため、ソース管理への誤ったコミットを防ぎます。

1. プロジェクトのユーザーシークレットを初期化せよ。

    ```dotnetcli
    dotnet user-secrets init
    ```
2. クライアント シークレットの値を設定します。

    ```dotnetcli
    dotnet user-secrets set "AzureAd:ClientCredentials:0:ClientSecret" "your-secret-value"
    ```
3. シークレットが格納されたことを確認します。

    ```dotnetcli
    dotnet user-secrets list
    ```

ユーザー シークレットは、`Development`または`WebApplication.CreateBuilder()`を使用すると、`Host.CreateDefaultBuilder()`環境に自動的に読み込まれます。

`appsettings.json`には、実際のシークレット値のない構造が含まれている必要があります。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "YOUR_TENANT_ID",
    "ClientId": "YOUR_CLIENT_ID",
    "ClientCredentials": [
      {
        "SourceType": "ClientSecret"
      }
    ]
  }
}
```

#### 環境変数

環境変数を使用して、クライアント シークレットを提供することもできます。 .NET構成では、`__` (二重アンダースコア) 区切り記号を使用する環境変数が構成階層に自動的にマップされます。 シェルの変数を設定します。

## [PowerShell](#tab/powershell)
```powershell
$env:AzureAd__ClientCredentials__0__ClientSecret = "your-secret-value"
```

## [バッシュ](#tab/bash)
```bash
export AzureAd__ClientCredentials__0__ClientSecret="your-secret-value"
```

---

環境変数は `appsettings.json`の値よりも優先されるため、構成ファイル内のシークレット値は空または省略できます。

### 上位環境のシークレットを格納する

ステージング、QA、または任意の共有環境の場合は、Azure Key Vaultを構成ソースとして使用します。 この方法では、監査、アクセス ポリシー、自動ローテーション機能を提供しながら、構成ファイルと環境変数からシークレットを保持します。

#### 構成ソースとしてAzure Key Vaultを追加する

1. 必要な NuGet パッケージをインストールします。

    ```dotnetcli
    dotnet add package Azure.Extensions.AspNetCore.Configuration.Secrets
    ```
2. 構成パスにマップされる名前を使用して、クライアント シークレットをAzure Key Vaultに格納します。 区切り記号として `--` (二重ダッシュ) を使用します。

    ```azurecli
    az keyvault secret set \
      --vault-name "your-keyvault-name" \
      --name "AzureAd--ClientCredentials--0--ClientSecret" \
      --value "your-secret-value"
    ```
3. Key Vaultを構成ソースとして `Program.cs` に追加します。 次のコードは、標準構成 API を通じてシークレットを使用できるように、Key Vaultを登録します。

    ```csharp
    var builder = WebApplication.CreateBuilder(args);
    
    builder.Configuration.AddAzureKeyVault(
        new Uri("https://your-keyvault-name.vault.azure.net/"),
        new DefaultAzureCredential());
    ```

Key Vault シークレット名 `AzureAd--ClientCredentials--0--ClientSecret` は、`AzureAd:ClientCredentials:0:ClientSecret` 構成パスに自動的にマップされます。

ヒント

Key Vaultを使用してクライアント シークレットを格納する場合でも、運用環境のワークロードが証明書またはマネージド ID によってより適切に処理されるかどうかを検討してください。 Key Vaultは、共有開発環境またはステージング環境に役立ちますが、運用環境のアプリケーションでは、より強力な資格情報の種類を使用する必要があります。

### Azure ポータルでクライアント シークレットを作成する

アプリケーションのクライアント シークレットを Microsoft Entra ID に登録するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Identity**&gt;**Applications**&gt;**アプリの登録** に移動します。
3. 一覧からアプリケーションを選択します。
4. 左側のメニューで、[ **証明書とシークレット**] を選択します。
5. [ **クライアント シークレット** ] タブを選択します。
6. **新しいクライアント シークレット**を選択します。
7. [ **クライアント シークレットの追加] ウィンドウで、次の操作を**行います。
    - シークレットの **説明** ("開発シークレット" など) を入力します。
    - **[有効期限] 期間を**選択します。 使用できるオプションには、180 日、365 日、730 日、またはカスタム日付があります。
    - [**] を選択し、[**] を追加します。
8. **シークレット値をすぐにコピーします。** 値は 1 回だけ表示され、ページから移動した後は取得できません。

Important

作成直後にシークレット値を安全な場所に記録します。 Microsoft Entra IDは、作成時にのみ値を表示します。 値を失った場合は、新しいシークレットを作成する必要があります。

### シークレットの有効期限とローテーションを管理する

クライアント シークレットの有効期間は最大であり、作成時に指定された日付に有効期限が切れます。 アプリケーションの停止を回避するためにシークレットローテーションを計画します。

#### 有効期限の監視

- アプリ登録の **[証明書とシークレット**] ページの [**有効期限**] 列を確認します。
- 資格情報の有効期限が切れる前にアラートを受信するように[Microsoft Entraの推奨事項](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/recommendation-renew-expiring-application-credential)を設定します。

#### ローテーション戦略

ダウンタイムなしのローテーションをサポートするには、 `ClientCredentials` 配列を使用します。

1. Azure ポータルで新しいクライアント シークレットを作成します。
2. `ClientCredentials`配列の追加エントリとして新しいシークレットを追加します。 新しいシークレットを最初に配置して、古いシークレットの前に試行されるようにします。

    ```json
    {
      "AzureAd": {
        "ClientCredentials": [
          {
            "SourceType": "ClientSecret",
            "ClientSecret": "[NEW_SECRET_REFERENCE]"
          },
          {
            "SourceType": "ClientSecret",
            "ClientSecret": "[OLD_SECRET_REFERENCE]"
          }
        ]
      }
    }
    ```
3. 更新された構成をデプロイします。 Microsoft。Identity.Web は最初の資格情報を試行し、最初の資格情報が失敗した場合は 2 番目の資格情報にフォールバックします。
4. 新しいシークレットが動作することを確認したら、構成とAzure ポータルの両方から古いシークレットを削除します。

### 本番資格情報への移行

運用環境にデプロイする前に、クライアント シークレットからより安全な資格情報の種類に移行します。

#### 証明書ベースの認証

証明書は、ID の暗号化証明を提供し、運用環境で推奨される資格情報の種類です。 次の構成では、Key Vaultから証明書を取得します。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://your-keyvault-name.vault.azure.net",
        "KeyVaultCertificateName": "your-certificate-name"
      }
    ]
  }
}
```

詳細な手順については、[Microsoft.Identity.Web で証明書を使用する](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificates)を参照してください。

#### マネージド ID (証明書なし)

Azureでホストされているアプリケーションの場合、マネージド ID では資格情報を完全に管理する必要がなくなります。 次の構成では、ユーザー割り当てマネージド ID が使用されます。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity",
        "ManagedIdentityClientId": "YOUR_MANAGED_IDENTITY_CLIENT_ID"
      }
    ]
  }
}
```

詳細な手順については、Microsoft.Identity.Web を使用した [証明書レス認証](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificateless) を参照してください。

#### 移行チェックリスト

- [ ] 新しい資格情報 (証明書またはマネージド ID) を生成またはプロビジョニングします。
- [ ] 新しい資格情報の種類を使用するようにアプリケーション構成を更新します。
- [ ] ステージング環境で新しい資格情報をテストします。
- [ ] 運用環境にデプロイします。
- [ ] Azure ポータルから古いクライアント シークレットを削除します。
- [ ] 古いシークレットなしでアプリケーションが正しく機能するかどうかを確認します。

### 一般的なセキュリティミスを回避する

クライアント シークレットを使用する場合は、次のアンチパターンとその推奨される代替手段を確認します。

| アンチパターン | リスク | レコメンデーション |
| --- | --- | --- |
| ソースコードに秘密情報をハードコードする | バージョン 管理で公開されるシークレット | ユーザー シークレット、環境変数、またはKey Vaultを使用する |
| シークレットを含む `appsettings.Development.json` のコミット | リポジトリ アクセス権を持つすべてのユーザーに公開されるシークレット | ファイルを `.gitignore` に追加し、代わりにユーザー シークレットを使用する |
| 環境間でシークレットを共有する | 侵害された開発シークレットによって運用環境が公開される | 環境ごとに一意のシークレットを使用する |
| 運用環境でのシークレットの使用 | 資格情報の盗難のリスクが高い | 証明書またはマネージド ID への移行 |
| 有効期限のないシークレットの作成 | シークレットの有効期限が切れたときのアプリケーションの停止 | 有効期限のアラームを設定し、ローテーションを実装する |
| シークレット値のログ記録 | ログ ファイルで公開されるシークレット | 資格情報の値をログに記録しないでください。資格情報のソースの種類のみをログに記録する |
| サーバー上のプレーンテキスト ファイルにシークレットを格納する | サーバー アクセス権を持つすべてのユーザーに公開されるシークレット | 環境変数またはKey Vaultを使用する |

### 一般的なエラーのトラブルシューティング

このセクションでは、クライアント シークレットを構成するときに発生する可能性がある頻繁なエラーについて説明します。

#### 無効なクライアント シークレット

**エラー**: `AADSTS7000215: Invalid client secret provided.`

**考えられる原因**:

- シークレット値が正しくコピーされませんでした。 シークレット値には、コピー/貼り付け操作中に切り捨てられる特殊文字を含めることができます。
- シークレットは、 `ClientId`で構成されたものとは異なるアプリ登録用に作成されました。
- 構成パスが誤っており、シークレット値がアプリケーションによって読み取られていません。

**解決方法:**

1. Azure ポータルで新しいクライアント シークレットを作成し、完全な値を慎重にコピーします。
2. 構成内の `ClientId` と `TenantId` が、シークレットが作成されたアプリの登録と一致するかどうかを確認します。
3. ブレークポイントまたはログ ステートメントを追加して、構成が正しく読み込まれたかどうかを確認します。

    ```csharp
    // For debugging only — remove before committing
    var config = builder.Configuration.GetSection("AzureAd:ClientCredentials:0:ClientSecret").Value;
    Console.WriteLine($"Secret loaded: {!string.IsNullOrEmpty(config)}");
    ```

#### 期限切れのクライアント シークレット

**エラー**: `AADSTS7000222: The provided client secret keys for app '{app-id}' are expired.`

**解決方法:**

1. Microsoft Entra 管理センターでアプリの登録に移動します。
2. [ **証明書とシークレット**&gt;**Client シークレット**] で有効期限を確認します。
3. 新しいシークレットを作成し、アプリケーション構成を更新します。
4. 期限切れのシークレットをポータルから削除します。

#### 構成でシークレットが見つかりません

**症状：**シークレット値が`NullReferenceException`のため、アプリケーションは`null`を発生させるか、認証に失敗します。

**考えられる原因**:

- ユーザー シークレットはプロジェクト用に初期化されません。
- 環境変数の名前が、想定される構成パスと一致しません。
- Key Vaultは構成ソースとして構成されていません。
- アプリケーションは、ユーザー シークレットが読み込まれない開発環境以外で実行されています。

**解決方法:**

1. ユーザー シークレットが初期化されていることを確認するには、`UserSecretsId` ファイル内の`.csproj`を確認します。
2. `dotnet user-secrets list`を実行してシークレットが設定されていることを確認します。
3. 構成パスが正確に一致することを確認します: `AzureAd:ClientCredentials:0:ClientSecret`。
4. 開発環境の外部で実行している場合は、適切な構成ソース (環境変数またはKey Vault) が使用可能であることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/authentication/credentials-overview"} -->
## Microsoft.Identity.Web の資格情報の概要

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/credentials-overview
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Webを使用してMicrosoftのアイデンティティプラットフォームでアプリケーションを認証するために使用できるさまざまな資格情報の種類について学びます。

アプリケーションがMicrosoft ID プラットフォームで認証されると、その ID を証明するための資格情報が提示されます。 Microsoft。Identity.Web では、複数の資格情報の種類がサポートされており、それぞれ異なる環境とセキュリティ要件に適しています。

この記事では、使用可能な資格情報の種類を理解し、シナリオに適した資格情報を選択し、アプリケーションで資格情報を構成する方法について説明します。

### 資格情報の選択が重要な理由

アプリケーションが使用する資格情報は、セキュリティ体制、運用上のオーバーヘッド、デプロイの柔軟性に直接影響します。 資格情報が適切に選択されていないと、シークレットが公開されたり、手動でローテーションされたり、アプリケーションを実行できる場所が制限されたりする可能性があります。

Microsoft。Identity.Web には、次のことが可能な統合構成モデルが用意されています。

- 自動フォールバックを使用して複数の資格情報を指定します。
- アプリケーション コードを変更せずに資格情報の種類を変更します。
- 環境ごとに異なる資格情報 (開発、ステージング、運用) を使用します。

### サポートされている資格情報の種類

Microsoft。Identity.Web では、機密クライアント アプリケーションの資格情報の 3 つのカテゴリがサポートされています。

#### 証明書なしの資格情報 (フェデレーション ID 資格情報 + マネージド ID)

証明書なしの資格情報では、Azureマネージド ID とフェデレーション ID 資格情報 (FIC) を組み合わせて使用し、シークレットや証明書を管理せずにアプリケーションを認証します。 Azureは、資格情報のライフサイクル全体を処理します。

**動作方法:**アプリケーションは、そのマネージド ID を使用してトークンを取得します。このトークンは、Microsoft ID プラットフォームが事前に構成されたフェデレーション信頼を通じてアプリケーションの ID の証明として受け入れます。

**Azureで実行されている運用ワークロードの**最適です。

[証明書レス認証の詳細](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificateless)

#### 証明書

証明書は、強力な非対称キーベースの認証を提供します。 アプリケーションは、証明書の秘密キーを使用してアサーションに署名することで、その ID を証明します。 Microsoft。Identity.Web では、複数のソースから証明書を読み込むことができます。

- **Azure Key Vault** - アクセス ポリシーを使用した一元化されたマネージド証明書ストレージ。
- **Certificate Store** - Windows証明書ストア (CurrentUser または LocalMachine)。
- **ファイル パス** - ディスク上の証明書ファイル (.pfx 形式)。
- **Base64 エンコード** - 構成に直接埋め込まれた証明書。

**次の場合に最適です。** 証明書なしの資格情報を使用できない運用ワークロード、またはハイブリッド環境。

[証明書資格情報についてもっと知る](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificates)

#### クライアント シークレット

クライアント シークレットは、アプリケーションがMicrosoft ID プラットフォームに提示する共有文字列です。 これらは構成する最も簡単な資格情報の種類ですが、最も弱いセキュリティを提供します。

**次の場合に最適です。** ローカル開発とテストのみ。

[クライアント シークレットの詳細](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/client-secrets)

### 適切な資格情報の種類を選択する

次のデシジョン ツリーを使用して、シナリオに適した資格情報の種類を決定します。

```text
Is your application running on Azure?
├── Yes
│   ├── Can you use Managed Identity?
│   │   ├── Yes → Use certificateless credentials (recommended)
│   │   └── No → Use certificates from Azure Key Vault
└── No
    ├── Is this a production environment?
    │   ├── Yes → Use certificates (Key Vault, Certificate Store, or file path)
    │   └── No → Use client secrets for development/testing
```

#### 一般的なガイダンス

資格情報の種類を選択するときは、次の原則に従います。

- **アプリケーションがAzureで実行される場合、常に証明書レスの資格情報を優先します**。 資格情報の管理を完全に排除します。
- **証明書** なしの資格情報を使用できない場合は、証明書を使用します。 可能な限り、Azure Key Vaultに保存してください。
- **クライアント シークレットを開発環境に制限します。** 運用環境のデプロイではクライアント シークレットを使用しないでください。

### 資格情報の種類を比較する

次の表は、資格情報の種類の主な違いをまとめたものです。

| 特徴 | 証明書なし (FIC + MI) | 証明書 | クライアント シークレット |
| --- | --- | --- | --- |
| **セキュリティ レベル** | 最高 | 高 | 低 |
| **秘密の露出リスク** | なし - 漏洩するシークレットなし | 低 - 秘密キーが保護されている | 高 - 文字列をコピーできます |
| **回転が必要** | いいえ - Azureはライフサイクルを管理します | はい - 証明書の有効期限が切れる前 | はい - シークレットの有効期限が切れる前 |
| **回転の複雑さ** | なし | 中 - 証明書の更新、再デプロイ | 低 - 文字列を更新して再配置 |
| **Azure ポータルのセットアップ** | マネージド アイデンティティ + FIC トラスト | 証明書をアプリ登録にアップロードする | アプリ登録でシークレットを生成する |
| **適切な環境** | Azureプロダクション | 任意の運用環境 | 開発とテストのみ |
| **インフラストラクチャの依存関係** | Azure コンピューティング リソース | 証明書ストアまたはKey Vault | なし |
| **コンプライアンス** | ゼロトラスト要件を満たす | ほとんどのコンプライアンス フレームワークを満たす | セキュリティ ポリシーを満たしていない可能性があります |

### appsettings.json で資格情報を構成する

Microsoft。Identity.Web では、構成で `ClientCredentials` 配列を使用して、1 つ以上の資格情報を指定します。 配列内の各エントリには、資格情報の取得元を示す `SourceType` プロパティが含まれています。

#### 構成構造

次の例は、1 つの証明書なしの資格情報を使用した最小限の構成を示しています。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",

    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity",
        "ManagedIdentityClientId": "user-assigned-managed-identity-client-id"
      }
    ]
  }
}
```

#### SourceTypeの値

`SourceType` プロパティは`CredentialSource` 列挙型に対応し、Microsoft.Identity.Web が資格情報をどのように読み込むかを決定します。

| SourceType の値 | 認証タイプ | 説明 |
| --- | --- | --- |
| `SignedAssertionFromManagedIdentity` | 証明書なし | マネージド ID を使用して署名付きアサーションを取得します。 Azure運用環境に推奨されます。 |
| `KeyVault` | 証書 | URI でAzure Key Vaultから証明書を読み込みます。 |
| `StoreWithThumbprint` | 証書 | 拇印によってWindows証明書ストアから証明書を読み込みます。 |
| `StoreWithDistinguishedName` | 証書 | サブジェクト識別名を使用して、Windows証明書ストアから証明書を読み込みます。 |
| `Path` | 証書 | ディスク上の .pfx ファイルから証明書を読み込みます。 |
| `Base64Encoded` | 証書 | 構成で Base64 でエンコードされた文字列から証明書を読み込みます。 |
| `ClientSecret` | クライアント シークレット | クライアント シークレット文字列を使用します。 |
| `AutoDecryptKeys` | トークンの暗号化解除 | 暗号化されたトークンを復号化するためのキーを自動的に取得します。 |
| `SignedAssertionFilePath` | フェデレーテッド | (Kubernetes ワークロード ID の場合) ファイル パスから署名付きアサーションを読み取ります。 |

#### 種類別の資格情報の例

次の例は、 `appsettings.json` で各資格情報の種類を構成する方法と、使用可能な場合は C# コードで構成する方法を示しています。

##### 証明書なしの (マネージド ID)

クライアント ID を指定することによって、ユーザー割り当てマネージド ID を使用します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity",
        "ManagedIdentityClientId": "user-assigned-managed-identity-client-id"
      }
    ]
  }
}
```

システム割り当てマネージド ID の場合は、 `ManagedIdentityClientId` プロパティを省略します。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity"
      }
    ]
  }
}
```

##### Azure Key Vaultからの証明書

コンテナーの URL と証明書名を指定して、Azure Key Vaultに格納されている証明書を読み込みます。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://your-keyvault.vault.azure.net",
        "KeyVaultCertificateName": "your-certificate-name"
      }
    ]
  }
}
```

C# で `CredentialDescription` ヘルパー メソッドを使用することもできます。

```csharp
var credential = CredentialDescription.FromKeyVault(
    "https://your-keyvault.vault.azure.net",
    "your-certificate-name");
```

##### 証明書ストアからの証明書

拇印を使用してWindows証明書ストアから証明書を読み込みます。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "StoreWithThumbprint",
        "CertificateThumbprint": "ABC123DEF456...",
        "CertificateStorePath": "CurrentUser/My"
      }
    ]
  }
}
```

識別名を使用することもできます。これにより、新しい証明書が自動的に選択されるため、証明書のローテーションが簡略化されます。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "StoreWithDistinguishedName",
        "CertificateDistinguishedName": "CN=YourAppCertificate",
        "CertificateStorePath": "CurrentUser/My"
      }
    ]
  }
}
```

C# では、ヘルパー メソッドを使用します。

```csharp
// By thumbprint
var credential = CredentialDescription.FromCertificateStore(
    "CurrentUser/My",
    thumbprint: "ABC123DEF456...");

// By distinguished name (recommended for rotation)
var credential = CredentialDescription.FromCertificateStore(
    "CurrentUser/My",
    distinguishedName: "CN=YourAppCertificate");
```

##### ファイル パスからの証明書

ディスク上の `.pfx` ファイルから証明書を読み込みます。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "Path",
        "CertificateDiskPath": "/var/certs/app-cert.pfx",
        "CertificatePassword": "certificate-password"
      }
    ]
  }
}
```

Warnung

証明書パスワードを `appsettings.json`に直接保存しないようにします。 機密値には、[ASP.NET Core Secret Manager](https://learn.microsoft.com/ja-jp/aspnet/core/security/app-secrets)、環境変数、またはAzure Key Vaultを使用します。

##### Base64 でエンコードされた証明書

Base64 でエンコードされた文字列として証明書を構成に直接埋め込みます。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "Base64Encoded",
        "Base64EncodedValue": "MIIKcQIBAzCCCi0..."
      }
    ]
  }
}
```

##### クライアント シークレット

開発およびテスト用のクライアント シークレット文字列を指定します。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "ClientSecret",
        "ClientSecret": "your-client-secret"
      }
    ]
  }
}
```

注意事項

クライアント シークレットは、開発中にのみ使用する必要があります。 シークレットをソース管理にコミットしたり、運用環境にデプロイしたりしないでください。

### フォールバック機能を使用して複数の資格情報を使用する

`ClientCredentials`配列には複数の資格情報を指定できます。 Microsoft。Identity.Web は、各資格情報を順番に試行し、現在の資格情報が失敗した場合は次の資格情報にフォールバックします。 このパターンは、複数の環境で実行されるアプリケーションに役立ちます。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity",
        "ManagedIdentityClientId": "your-managed-identity-client-id"
      },
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://your-keyvault.vault.azure.net",
        "KeyVaultCertificateName": "your-certificate-name"
      },
      {
        "SourceType": "ClientSecret",
        "ClientSecret": "development-only-secret"
      }
    ]
  }
}
```

この例は次のとおりです。

1. アプリケーションはまず、マネージド ID を使用して証明書なしの認証を試みます (Azureで動作します)。
2. マネージド ID が使用できない場合は、Key Vaultから証明書にフォールバックします。
3. 最後の手段として、クライアント シークレット (ローカル開発用) を使用します。

この方法では、コードを変更することなく、環境間で同じ構成ファイルを使用できます。

### コードで資格情報を構成する

`Program.cs`または`Startup.cs`で、プログラムで資格情報を構成することもできます。

```csharp
using Microsoft.Identity.Web;

builder.Services.AddMicrosoftIdentityWebAppAuthentication(builder.Configuration, "AzureAd")
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDownstreamApi("MyApi", builder.Configuration.GetSection("MyApi"))
    .AddDistributedTokenCaches();

// Or configure credentials programmatically
builder.Services.Configure<MicrosoftIdentityOptions>(options =>
{
    options.ClientCredentials = new[]
    {
        new CredentialDescription
        {
            SourceType = CredentialSource.SignedAssertionFromManagedIdentity,
            ManagedIdentityClientId = "your-managed-identity-client-id"
        }
    };
});
```

### トークン暗号化解除資格情報

認証用のクライアント資格情報を超えて、Microsoft。Identity.Web では、トークン暗号化解除の資格情報もサポートされています。 アプリケーションが暗号化されたトークンを受け取り、暗号化を解除する必要がある場合は、トークン暗号化解除資格情報を使用します。

トークン復号化資格情報では、クライアント資格情報と同じ `SourceType` 値と構成パターンが使用されますが、 `TokenDecryptionCredentials` 配列で指定されます。

```json
{
  "AzureAd": {
    "TokenDecryptionCredentials": [
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://your-keyvault.vault.azure.net",
        "KeyVaultCertificateName": "token-decryption-cert"
      }
    ]
  }
}
```

[トークンの暗号化解除の詳細を確認する](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/token-decryption)

### ベスト プラクティス

アプリケーションの資格情報を構成するときは、次の推奨事項に留意してください。

**運用環境では証明書なしの資格情報を優先します。** 秘密情報の露出リスクを排除し、ローテーションによる負荷を軽減する。 マネージド ID をサポートAzureコンピューティング リソースでアプリケーションが実行されるたびに使用します。

**移植性のために資格情報フォールバックを使用します。** コードを変更せずに開発、ステージング、運用全体でアプリケーションが動作するように、複数の資格情報を優先度順に構成します。

**運用環境ではクライアント シークレットを使用しないでください。** クライアント シークレットは、ログ、構成ファイル、またはソース管理によってリークする可能性があります。 代わりに、証明書または証明書なしの資格情報を使用してください。

**機密性の高い値を構成ファイルの外部に格納します。** 証明書パスワードとクライアント シークレットには、Azure Key Vault、環境変数、または ASP.NET Core Secret Manager を使用します。 機密性の高い値をソース管理にコミットしないでください。

**有効期限が切れる前に証明書をローテーションします。** 証明書の有効期限を監視し、ローテーション プロセスを確立します。 Azure Key Vaultは、証明書の更新を自動化できます。

**証明書ストレージにはAzure Key Vaultを使用します。** Key Vaultでは、一元管理、アクセス ポリシー、監査ログ、証明書の自動ローテーションが提供されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/authentication/token-cache-overview"} -->
## Microsoftのトークン キャッシュの概要。Identity.Web

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/token-cache-overview
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoftでのトークン キャッシュ戦略について説明します。Identity.Web (インメモリ、分散、L1/L2 キャッシュ アーキテクチャを含む)。

トークン キャッシュにより、アプリケーションのパフォーマンス、信頼性、およびユーザー エクスペリエンスが向上します。 Microsoft。Identity.Web は、パフォーマンス、永続化、運用の信頼性のバランスを取る柔軟なキャッシュ戦略を提供します。

### 概要

このセクションでは、Microsoft.Identity.Webがどのトークンをキャッシュするか、そしてなぜキャッシュがアプリケーションにとって重要なのかを説明します。

#### キャッシュされるトークンは何ですか?

Microsoft。Identity.Web は、いくつかの種類のトークンをキャッシュします。

| トークンの種類 | サイズ | Scope | 立ち退き |
| --- | --- | --- | --- |
| **アクセス トークン** | 最大 2 KB | Per (ユーザー/アプリ、テナント、リソース) | 自動 (有効期間ベース) |
| **更新トークン** | Variable | ユーザー アカウントごと | 手動またはポリシーベースのアプローチ |
| **ID トークン** | ~ 2 ~ 7 KB | ユーザーあたり | 自動 |

**トークン キャッシュが適用される場所:**

- **[API を呼び出す Web アプリ](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/from-web-apps)** - 委任されたアクセスのユーザー トークン
- **[ダウンストリーム API を呼び出す Web API](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/from-web-apis)** - OBO トークン (慎重な削除ポリシーが必要)
- **デーモン アプリケーション** - サービス間呼び出し用のアプリ専用トークン

#### トークンをキャッシュする理由

**パフォーマンス上の利点:**

- Microsoft Entra IDへのラウンド トリップを減らします
- API 呼び出しの高速化 (L1: &lt;10 ミリ秒対 L2: 最大 30 ミリ秒対ネットワーク: &gt;100 ミリ秒)
- エンド ユーザーの待機時間の短縮

**信頼性の利点:**

- 一時的なMicrosoft Entraの停止中に作業を続行する
- ネットワークの一時的な障害に対する回復性
- 分散キャッシュが障害を起こしたときの優雅な劣化

**コスト上の利点:**

- 認証要求を減らす (スロットリング回避)
- 認証操作のAzure コストを削減する

### クイック スタート

環境に応じて、次のいずれかのキャッシュ構成をすぐに開始します。

#### 開発 - メモリ内キャッシュ

次の例では、開発とサンプルに適したメモリ内トークン キャッシュを追加します。

```csharp
using Microsoft.Identity.Web;

builder.Services.AddMicrosoftIdentityWebAppAuthentication(builder.Configuration, "AzureAd")
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();
```

**長所:**

- 設定が簡単
- 高速パフォーマンス
- 外部依存関係なし

**欠点：**

- アプリの再起動時にキャッシュが失われました。 Web アプリでは、ユーザーは Cookie 経由でサインインしたままですが、アクセス トークンを取得してキャッシュを再作成するには、再サインインする必要があります
- 運用マルチサーバー展開には適していません
- アプリケーション インスタンス間で共有されない

#### 生産 - 分散キャッシュ

運用アプリケーション 、特にマルチサーバーデプロイの場合は、Redis または別のプロバイダーによってサポートされる分散キャッシュを使用します。

```csharp
using Microsoft.Identity.Web;

builder.Services.AddMicrosoftIdentityWebAppAuthentication(builder.Configuration, "AzureAd")
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDistributedTokenCaches();

// Choose your cache implementation
builder.Services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = builder.Configuration.GetConnectionString("Redis");
    options.InstanceName = "MyApp_";
});
```

**長所:**

- アプリの再起動後も存続する
- すべてのアプリケーション インスタンス間で共有
- L1 + L2 の自動キャッシュ

**欠点：**

- 外部キャッシュ インフラストラクチャが必要
- 追加の構成の複雑さ
- キャッシュ操作のネットワーク待機時間

### キャッシュ戦略の選択

次の決定フローチャートとマトリックスを使用して、デプロイに最適なキャッシュ戦略を選択します。

```mermaid
flowchart TD
    Start([Token Caching<br/>Decision]) --> Q1{Production<br/>Environment?}

    Q1 -->|No - Dev/Test| DevChoice[In-Memory Cache<br/>AddInMemoryTokenCaches]
    Q1 -->|Yes| Q2{Multiple Server<br/>Instances?}

    Q2 -->|No - Single Server| Q3{App Restarts<br/>Acceptable?}
    Q3 -->|Yes| DevChoice
    Q3 -->|No| DistChoice

    Q2 -->|Yes| DistChoice[Distributed Cache<br/>AddDistributedTokenCaches]

    DistChoice --> Q4{Cache<br/>Implementation?}

    Q4 -->|High Performance| Redis[Redis Cache<br/>StackExchange.Redis<br/>⭐ Recommended]
    Q4 -->|Azure Native| Azure[Azure Cache for Redis,<br/>Azure Cosmos DB,<br/>or Azure Database for PostgreSQL]
    Q4 -->|On-Premises| SQL[SQL Server Cache<br/>AddDistributedSqlServerCache]
    Q4 -->|Testing| DistMem[Distributed Memory<br/>Not for production]

    Redis --> L1L2[Automatic L1+L2<br/>Caching]
    Azure --> L1L2
    SQL --> L1L2
    DistMem --> L1L2

    L1L2 --> Config[Configure Options<br/>MsalDistributedTokenCacheAdapterOptions]
    DevChoice --> MemConfig[Configure Memory Options<br/>MsalMemoryTokenCacheOptions]

    style Start fill:#e1f5ff
    style DevChoice fill:#d4edda
    style DistChoice fill:#fff3cd
    style Redis fill:#d1ecf1
    style L1L2 fill:#f8d7da
```

#### デシジョン マトリックス

次の表は、一般的なデプロイ シナリオで推奨されるキャッシュの種類をまとめたものです。

| シナリオ | 推奨されるキャッシュ | 根拠 |
| --- | --- | --- |
| **ローカル開発** | In-Memory | シンプルで、インフラストラクチャは必要ありません |
| **サンプル/デモ** | In-Memory | デモ用の簡単なセットアップ |
| **単一サーバー運用 (再起動 OK)** | In-Memory | セッションを再確立できる場合は許容されます |
| **マルチサーバー運用** | Redis | 共有キャッシュ、高パフォーマンス、信頼性 |
| **Azure ホストされるアプリケーション** | Azure Cache for Redis | ネイティブ Azure統合、マネージド サービス |
| **オンプレミスエンタープライズ** | SQL Server | 既存のインフラストラクチャを活用する |
| **PostgreSQL 環境** | PostgreSQL | 既存の PostgreSQL データベースを使用し、使い慣れた SQL セマンティクス |
| **セキュリティの高い環境** | SQL Server + 暗号化 | データ所在地、保存時の暗号化 |
| **分散シナリオのテスト** | 分散メモリ | インフラストラクチャを使用せずに L2 キャッシュの動作をテストする |

### キャッシュの実装

Microsoft。Identity.Web では、いくつかのキャッシュ実装がサポートされています。 インフラストラクチャと可用性の要件に一致するものを選択します。

#### メモリ内キャッシュ

**使用するタイミング:**

- 開発とテスト
- 許容可能な再起動動作を持つ単一サーバーデプロイ
- サンプルとプロトタイプ

**環境設定:**

次のコードは、メモリ内トークン キャッシュを既定の設定に登録します。

```csharp
builder.Services.AddMicrosoftIdentityWebAppAuthentication(builder.Configuration, "AzureAd")
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();
```

**カスタム オプションの場合:**

オプションを渡すことで、有効期限とサイズの制限をカスタマイズできます。

```csharp
builder.Services.AddMicrosoftIdentityWebAppAuthentication(builder.Configuration, "AzureAd")
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches(options =>
    {
        // Token cache entry will expire after this duration
        options.AbsoluteExpirationRelativeToNow = TimeSpan.FromHours(1);

        // Limit cache size (default is unlimited)
        options.SizeLimit = 500 * 1024 * 1024; // 500 MB
    });
```

→メモリ内キャッシュの構成の詳細を確認する

#### 自動 L1 をサポートする分散キャッシュ (L2)

**使用するタイミング:**

- 本番マルチサーバー展開
- 再起動後のキャッシュ永続化を必要とするアプリケーション
- 高可用性のシナリオ

**Key feature:** Microsoft 以降。Identity.Web v1.8.0 では、分散キャッシュには、パフォーマンスと信頼性のためにメモリ内 L1 キャッシュが自動的に含まれます。

##### Redis Cache (推奨)

Redis 接続文字列を **appsettings.json**に追加します。

```json
{
  "ConnectionStrings": {
    "Redis": "localhost:6379"
  }
}
```

次に、分散トークン キャッシュと Redis プロバイダーを **Program.cs**に登録します。

```csharp
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.TokenCacheProviders.Distributed;

builder.Services.AddMicrosoftIdentityWebAppAuthentication(builder.Configuration, "AzureAd")
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDistributedTokenCaches();

// Redis cache implementation
builder.Services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = builder.Configuration.GetConnectionString("Redis");
    options.InstanceName = "MyApp_"; // Unique prefix per application
});

// Optional: Configure distributed cache behavior
builder.Services.Configure<MsalDistributedTokenCacheAdapterOptions>(options =>
{
    // Control L1 cache size
    options.L1CacheOptions.SizeLimit = 500 * 1024 * 1024; // 500 MB

    // Handle L2 cache failures gracefully
    options.OnL2CacheFailure = (exception) =>
    {
        if (exception is StackExchange.Redis.RedisConnectionException)
        {
            // Log the failure
            // Optionally attempt reconnection
            return true; // Retry the operation
        }
        return false; // Don't retry
    };
});
```

##### Azure Cache for Redis

Azure Cache for Redisを使用するには、キャッシュをAzure 接続文字列に登録します。

```csharp
builder.Services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = builder.Configuration.GetConnectionString("AzureRedis");
    options.InstanceName = "MyApp_";
});
```

**接続文字列の形式:**

```
<cache-name>.redis.cache.windows.net:6380,password=<access-key>,ssl=True,abortConnect=False
```

##### SQL Server キャッシュ

次の例では、分散キャッシュ バックエンドとしてSQL Serverを構成します。

```csharp
builder.Services.AddDistributedSqlServerCache(options =>
{
    options.ConnectionString = builder.Configuration.GetConnectionString("TokenCacheDb");
    options.SchemaName = "dbo";
    options.TableName = "TokenCache";

    // Set expiration longer than access token lifetime (default 1 hour)
    // This prevents cache entries from expiring before tokens
    options.DefaultSlidingExpiration = TimeSpan.FromMinutes(90);
});
```

##### Azure Cosmos DB キャッシュ

次の例では、分散キャッシュ バックエンドとしてAzure Cosmos DBを構成します。

```csharp
builder.Services.AddCosmosCache((CosmosCacheOptions options) =>
{
    options.ContainerName = builder.Configuration["CosmosCache:ContainerName"];
    options.DatabaseName = builder.Configuration["CosmosCache:DatabaseName"];
    options.ClientBuilder = new CosmosClientBuilder(
        builder.Configuration["CosmosCache:ConnectionString"]);
    options.CreateIfNotExists = true;
});
```

##### PostgreSQL キャッシュ

`Microsoft.Extensions.Caching.Postgres` NuGet パッケージが必要です。

**appsettings.json:**

```json
{
  "ConnectionStrings": {
    "PostgresCache": "Host=localhost;Database=mydb;Username=myuser;Password=mypassword"
  },
  "PostgresCache": {
    "SchemaName": "public",
    "TableName": "token_cache",
    "CreateIfNotExists": true
  }
}
```

次に、PostgreSQL キャッシュを **Program.cs**に登録します。

```csharp
builder.Services.AddDistributedPostgresCache(options =>
{
    options.ConnectionString = builder.Configuration.GetConnectionString("PostgresCache");
    options.SchemaName = builder.Configuration["PostgresCache:SchemaName"];
    options.TableName = builder.Configuration["PostgresCache:TableName"];
    options.CreateIfNotExists = builder.Configuration.GetValue<bool>("PostgresCache:CreateIfNotExists");
    options.DefaultSlidingExpiration = TimeSpan.FromMinutes(90);
});
```

→ 分散キャッシュ構成の詳細を確認する

#### セッション キャッシュ (推奨されません)

注意事項

セッション ベースのキャッシュには、大きな制限があります。 代わりに分散キャッシュを使用してください。

次の例は、参照用のセッション ベースのトークン キャッシュを示しています。

```csharp
using Microsoft.Identity.Web.TokenCacheProviders.Session;

// In Program.cs
builder.Services.AddSession();

builder.Services.AddMicrosoftIdentityWebAppAuthentication(builder.Configuration, "AzureAd")
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddSessionTokenCaches();

// In middleware pipeline
app.UseSession(); // Must be before UseAuthentication()
app.UseAuthentication();
app.UseAuthorization();
```

**Limitations:**

- **Cookie サイズの問題** - クレームが多い大きな ID トークンが原因で問題が発生する
- **Scope conflicts** - シングルトン `TokenAcquisition` (Microsoft Graph SDK など) では使用できません
- **セッション アフィニティが必要** - 負荷分散シナリオではうまく機能しない
- **推奨されません** - 代わりに分散キャッシュを使用する

### 詳細な構成

これらのオプションを使用すると、パフォーマンス、セキュリティ、および削除ポリシーのキャッシュ動作を微調整できます。

#### L1 キャッシュ制御

L1 (メモリ内) キャッシュは、分散キャッシュを使用する場合のパフォーマンスを向上させます。 次のコードは、L1 キャッシュのサイズと動作を構成します。

```csharp
builder.Services.Configure<MsalDistributedTokenCacheAdapterOptions>(options =>
{
    // Control L1 cache size (default: 500 MB)
    options.L1CacheOptions.SizeLimit = 100 * 1024 * 1024; // 100 MB

    // Disable L1 cache if session affinity is not available
    // (forces all requests to use L2 cache for consistency)
    options.DisableL1Cache = false;
});
```

**L1 を無効にするタイミング:**

- ロード バランサーにセッション アフィニティがない
- キャッシュの不整合が原因でユーザーが MFA の入力を頻繁に求めるメッセージを表示する
- トレードオフ: L2 アクセスが遅い (約 30 ミリ秒と最大 10 ミリ秒)

#### キャッシュ削除ポリシー

削除ポリシーは、キャッシュされたトークンが削除されるタイミングを制御します。 次のコードは、絶対有効期限とスライディング有効期限を設定します。

```csharp
builder.Services.Configure<MsalDistributedTokenCacheAdapterOptions>(options =>
{
    // Absolute expiration (removed after this time, regardless of use)
    options.AbsoluteExpirationRelativeToNow = TimeSpan.FromHours(72);

    // Sliding expiration (renewed on each access)
    options.SlidingExpiration = TimeSpan.FromHours(2);
});
```

appsettings.json** を使用 **して削除を構成することもできます。

```json
{
  "TokenCacheOptions": {
    "AbsoluteExpirationRelativeToNow": "72:00:00",
    "SlidingExpiration": "02:00:00"
  }
}
```

```csharp
builder.Services.Configure<MsalDistributedTokenCacheAdapterOptions>(
    builder.Configuration.GetSection("TokenCacheOptions"));
```

**推奨事項:**

- トークンの **有効期間より長く** 有効期限を設定する (トークンは通常、1 時間で期限切れ)
- 既定値: スライド式有効期限 90 分
- メモリ使用量とユーザー エクスペリエンスのバランスを取る
- 考慮: 72 時間の絶対時間 + 2 時間のスライディング時間で良い UX を得る

→ キャッシュ削除戦略の詳細を確認する

#### 静止時の暗号化

分散キャッシュ内の機密トークン データを保護するには、ASP.NET Core Data Protection を使用して暗号化を有効にします。

##### 1 台のマシン

1 台のコンピューターで、組み込みの Data Protection プロバイダーによる暗号化を有効にします。

```csharp
builder.Services.Configure<MsalDistributedTokenCacheAdapterOptions>(options =>
{
    options.Encrypt = true; // Uses ASP.NET Core Data Protection
});
```

##### 分散システム (複数のサーバー)

Important

分散システム **では、** 暗号化キーは既定では共有されません。 キー共有を構成する必要があります。

**Azure Key Vault (推奨):**

次のコードでは、キーをAzure Blob Storageに保存し、Azure Key Vaultで保護します。

```csharp
using Microsoft.AspNetCore.DataProtection;

builder.Services.AddDataProtection()
    .PersistKeysToAzureBlobStorage(new Uri(builder.Configuration["DataProtection:BlobUri"]))
    .ProtectKeysWithAzureKeyVault(
        new Uri(builder.Configuration["DataProtection:KeyIdentifier"]),
        new DefaultAzureCredential());
```

**証明書ベース:**

次のコードは、ファイル共有にキーを保持し、X.509 証明書で保護します。

```csharp
builder.Services.AddDataProtection()
    .PersistKeysToFileSystem(new DirectoryInfo(@"\\server\share\keys"))
    .ProtectKeysWithCertificate(
        new X509Certificate2("current.pfx", builder.Configuration["CertPassword"]))
    .UnprotectKeysWithAnyCertificate(
        new X509Certificate2("current.pfx", builder.Configuration["CertPassword"]),
        new X509Certificate2("previous.pfx", builder.Configuration["PrevCertPassword"]));
```

→ 暗号化とデータ保護の詳細

### キャッシュのパフォーマンスに関する考慮事項

アプリケーションのキャッシュ容量を計画するには、次の見積もりを使用します。

#### トークン サイズの見積もり

| トークンの種類 | 一般的なサイズ | ごと | メモ |
| --- | --- | --- | --- |
| アプリ トークン | 最大 2 KB | テナント × リソース | 自動退去 |
| ユーザー トークン | 最大 7 KB | ユーザー × テナント × リソース | 手動による削除が必要 |
| 更新トークン | Variable | User | 長命 |

#### メモリ計画

**3 つの API を**呼び出す **500 人の同時ユーザー**の場合:

- ユーザー トークン: 500 × 3 × 7 KB = **10.5 MB**
- オーバーヘッド: **15～20 MB**

**10,000 人の同時ユーザーの場合**:

- ユーザー トークン: 10,000 × 3 × 7 KB = **210 MB**
- オーバーヘッド: **約300~350 MB**

**推薦：** 予想される同時ユーザーに基づいて、L1 キャッシュ サイズの制限を設定します。

### ベスト プラクティス

信頼性が高く効率的なトークン キャッシュを確保するには、次のガイドラインに従ってください。

**運用環境で分散キャッシュを使用** する - マルチサーバー展開に不可欠

**適切なキャッシュ サイズ制限を設定する** - 無制限のメモリの増加を防ぐ

**削除ポリシーの構成** - UX とメモリ使用量のバランスを取る

**機密データの暗号化を有効にする** - 静止データとしてのトークンを保護する

**キャッシュの正常性を監視** する - ヒット率、エラー、パフォーマンスを追跡する

**L2 キャッシュエラーを適切に処理する** - L1 キャッシュは回復性を保証します

**テスト キャッシュの動作** - 再起動シナリオとフェールオーバーを確認する

**運用環境で分散メモリ キャッシュを使用しない** - 非永続的または分散

**セッション キャッシュを使用しない** - 重大な制限があります

**有効期限をトークンの有効期間よりも短く設定しない** - 不要な再認証を強制する

**暗号化キーの共有を忘れないでください** - 分散システムには共有キーが必要です
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/authentication/token-cache-troubleshooting"} -->
## Microsoft.Identity.Web のトークン キャッシュ問題のトラブルシューティング

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/token-cache-troubleshooting
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoftでのトークン キャッシュの問題を診断して解決します。Identity.Web(分散キャッシュの障害、メモリの増加、キャッシュの削除など)。

この記事は、Microsoftでのトークン キャッシュの問題を診断して解決するのに役立ちます。Identity.Web。 トークン キャッシュの問題により、認証エラー、パフォーマンスの低下、または予期しないサインイン プロンプトが発生する可能性があります。 Microsoftでのトークン キャッシュのしくみの概要について説明します。Identity.Web については、「[トークン キャッシュの概要](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/token-cache-overview)」を参照してください。

### 前提条件

トラブルシューティングを行う前に、次の内容を確認してください。

- [サポートされているバージョンのMicrosoft.Identity.Webを使用しています。](https://www.nuget.org/packages/Microsoft.Identity.Web)。
- アプリケーションのトークン キャッシュは、 `Program.cs` または `Startup.cs`で構成されています。
- アプリケーション ログにアクセスでき、該当する場合は分散キャッシュ インフラストラクチャにアクセスできます。

### トークン キャッシュのログ記録と診断を有効にする

最初の診断手順として詳細なログ記録を有効にします。 Microsoft。Identity.Web は、ASP.NET Core ログ 記録インフラストラクチャを使用し、Microsoft Authentication Library (MSAL) を介してイベントを生成します。

#### MSAL ログを有効にする

`Debug`内の ID ライブラリのログ レベルを`appsettings.json`に設定します。

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.Identity.Web": "Debug",
      "Microsoft.IdentityModel": "Debug"
    }
  }
}
```

#### MSAL キャッシュ イベントを登録する

MSAL トークン キャッシュ通知イベントをサブスクライブして、キャッシュ ヒット、ミス、シリアル化アクティビティを追跡します。

```csharp
services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDistributedTokenCaches();

services.Configure<MsalDistributedTokenCacheAdapterOptions>(options =>
{
    options.OnL2CacheFailure = (ex) =>
    {
        logger.LogWarning(ex, "L2 cache failure encountered.");
        // Return true to allow the operation to continue despite the cache failure.
        // Return false to propagate the exception.
        return true;
    };
});
```

#### キャッシュ メトリックの監視

運用環境の監視では、次の主要なメトリックを追跡します。

- **キャッシュ ヒット 率** — ヒット率が低い場合は、トークンがキャッシュから取得されていないことを示します。
- **L2 キャッシュ待機時間** — 待機時間が長い場合は、分散キャッシュ接続またはパフォーマンスの問題が示唆されます。
- **キャッシュのシリアル化エラー** — 読み取りまたは書き込み中のエラーは、破損またはバージョンの不一致を示します。
- **メモリ消費量** — 持続的な増加は、削除ポリシーの不足を示す可能性があります。

### 分散キャッシュ (L2) 接続エラー

#### 症状:

アプリケーション ログには、接続タイムアウト エラーまたは断続的な認証エラーが表示されます。 ユーザーにはサインインの遅延が発生し、次のような例外が表示されます。

```text
Microsoft.Extensions.Caching.StackExchangeRedis.RedisCache:
  StackExchange.Redis.RedisConnectionException: 
  No connection is active/available to service this operation.
```

または、分散キャッシュSQL Serverの場合:

```text
Microsoft.Data.SqlClient.SqlException:
  A network-related or instance-specific error occurred while 
  establishing a connection to SQL Server.
```

#### 原因

分散キャッシュ バッキング ストア (Redis または SQL Server) に到達できません。 一般的な原因には、次のようなものがあります。

- 正しくない接続文字列または期限切れのアクセス資格情報。
- アプリ ホストからの接続をブロックするネットワーク ファイアウォール規則。
- キャッシュ サービスが停止しているか、メンテナンス中です。
- クライアントとキャッシュ サーバーの間の SSL/TLS 構成の不一致。

#### 診断手順

接続エラーを特定するには、次の手順に従います。

1. **接続を確認します。** アプリケーション ホストから、`Test-NetConnection` (PowerShell) または `redis-cli` を使用して、Redis またはSQL Serverへの接続をテストします。
2. **接続文字列を確認します。** キャッシュ サーバーのホスト名、ポート、資格情報と一致する接続文字列を確認します。
3. **ファイアウォール規則を確認します。** Azureで、アプリ サービスまたは仮想ネットワークがキャッシュ リソースに到達できることを確認します。
4. **サービスの正常性を確認する。** Azure ポータルで、Azure Cache for Redisまたは SQL Database インスタンスの正常性とメトリックを確認します。

#### ソリューション

手順 1: 接続文字列

`appsettings.json`で接続文字列を確認してください。

```json
{
  "ConnectionStrings": {
    "Redis": "your-redis-instance.redis.cache.windows.net:6380,password=your-access-key,ssl=True,abortConnect=False"
  }
}
```

Important

Redis 接続文字列で `abortConnect=False` を設定します。 この設定により、一時的な接続エラーが発生した後、アプリケーションは直ちにスローされるのではなく、自動的に再接続できます。

**手順 2: 再試行と回復性を構成する**

分散キャッシュが一時的に使用できないときにアプリケーションが正常に低下するように、 `OnL2CacheFailure` コールバックを構成します。

```csharp
services.Configure<MsalDistributedTokenCacheAdapterOptions>(options =>
{
    options.OnL2CacheFailure = (ex) =>
    {
        // Log the failure for monitoring and alerting.
        logger.LogWarning(ex, "Distributed token cache is unavailable. " +
            "Falling back to in-memory cache.");
        return true; // Continue without the L2 cache.
    };

    // Set a timeout to avoid blocking the request pipeline.
    options.AbsoluteExpirationRelativeToNow = TimeSpan.FromHours(12);
});
```

**手順 3: ファイアウォール規則を開く**

アプリケーションがAzure App Serviceで実行され、キャッシュが仮想ネットワーク内にある場合は、App Service の送信 IP アドレスをキャッシュ ファイアウォールの許可リストに追加します。

### キャッシュの逆シリアル化エラー

#### 症状:

Microsoft.Identity.Web または MSAL.NET をアップグレードした後、アプリケーションは分散キャッシュから読み取る際に逆シリアル化例外を発生させます。 ユーザーはもう一度サインインする必要があり、次のような例外が表示されます。

```text
System.Text.Json.JsonException:
  The JSON value could not be converted to the expected type.
```

または:

```text
Microsoft.Identity.Client.MsalClientException:
  Error code: json_parse_failed
```

#### 原因

トークン キャッシュのシリアル化形式がライブラリ バージョン間で変更されました。 以前のバージョンによってキャッシュされたトークンは、新しいバージョンでは逆シリアル化できません。 この問題は、MSAL.NET またはMicrosoftのメジャー バージョンのアップグレード中に最も頻繁に発生します。Identity.Web。

#### ソリューション

**オプション A: キャッシュをクリアする**

最も簡単な修正は、分散キャッシュ内のすべてのエントリをクリアすることです。 ユーザーは 1 回再認証し、以降のトークンは新しい形式で書き込まれます。

Redis キャッシュをクリアします。

```bash
redis-cli FLUSHDB
```

または、SQL Server分散キャッシュ テーブルをクリアします。

```sql
DELETE FROM [dbo].[TokenCache];
```

注

キャッシュをクリアすると、アクティブなすべてのユーザーが再認証されます。 アプリケーションが大規模なユーザー ベースを提供する場合は、メンテナンス期間中にこの操作を計画します。

**オプション B: 逆シリアル化エラーを適切に処理する**

逆シリアル化エラーを致命的なエラーではなくキャッシュ ミスとして扱うようにキャッシュ アダプターを構成します。

```csharp
services.Configure<MsalDistributedTokenCacheAdapterOptions>(options =>
{
    options.OnL2CacheFailure = (ex) =>
    {
        if (ex is JsonException or MsalClientException)
        {
            logger.LogWarning(ex, "Cache deserialization failed. " +
                "Treating as cache miss.");
            return true;
        }
        return false; // Propagate unexpected errors.
    };
});
```

この方法では、影響を受けるキャッシュ エントリはユーザーが再認証すると自動的に置き換えられ、手動キャッシュ フラッシュは必要ありません。

### サーバー間の暗号化キーの不一致

#### 症状:

分散キャッシュが動作している場合でも、複数インスタンスのデプロイで逆シリアル化エラーが発生します。 あるサーバー インスタンスによってキャッシュされたトークンは、別のサーバー インスタンスが読み取ることはできません。 ログに `json_parse_failed` エラーまたは `IDW10802` エラーが表示されます。

#### 原因

キャッシュ暗号化が有効になっている場合 (`options.Encrypt = true`)、Microsoft。Identity.Web では、ASP.NET Core Data Protection を使用してキャッシュ エントリを暗号化します。 既定では、各サーバー インスタンスは独自の Data Protection キーを生成するため、1 つのインスタンスは別のインスタンスによって書き込まれたエントリを復号化できません。

#### ソリューション

ASP.NET Core Data Protection を構成して、すべてのサーバー インスタンス間で暗号化キーを共有します。

**Option A: Azure Blob Storage + Azure Key Vault (Azure デプロイに推奨)**

```csharp
using Microsoft.AspNetCore.DataProtection;
using Azure.Identity;

builder.Services.AddDataProtection()
    .PersistKeysToAzureBlobStorage(
        new Uri("https://yourstorageaccount.blob.core.windows.net/dataprotection/keys.xml"),
        new DefaultAzureCredential())
    .ProtectKeysWithAzureKeyVault(
        new Uri("https://yourkeyvault.vault.azure.net/keys/dataprotection-key"),
        new DefaultAzureCredential());

builder.Services.Configure<MsalDistributedTokenCacheAdapterOptions>(options =>
{
    options.Encrypt = true;
});
```

この構成では、データ保護キー リングがAzure Blob Storageに格納され、保存されているキーがAzure Key Vaultで保護されます。 同じ BLOB とキーにアクセスするすべてのアプリケーション インスタンスは、互いのキャッシュ エントリを暗号化および暗号化解除できます。

**オプション B: 証明書保護を使用した共有ファイル システム**

```csharp
builder.Services.AddDataProtection()
    .PersistKeysToFileSystem(new DirectoryInfo(@"\\server\share\keys"))
    .ProtectKeysWithCertificate(certificate);
```

ヒント

データ保護証明書をローテーションするときは、 `UnprotectKeysWithAnyCertificate` を使用して、現在の証明書と以前の証明書の両方を含めます。 これにより、ローテーション ウィンドウ中に古い証明書で保護されたキーの復号化が可能になります。

### メモリ内キャッシュによるメモリの増加

#### 症状:

アプリケーション メモリの消費量は、時間の経過と同時に着実に増加します。 固定メモリ制限があるコンテナーまたは App Service プランでアプリケーションを実行すると、最終的に再起動されるか、 `OutOfMemoryException`がスローされます。 監視結果では、ガベージ コレクションによる回収が行われないまま、マネージド ヒープが増加していることを示しています。

#### 原因

サイズ制限なしで `AddInMemoryTokenCaches()` を使用すると、無制限のキャッシュの増加が発生します。 この状況は、各ユーザーのトークン エントリが無期限にメモリを消費するため、多くのユーザーにサービスを提供するアプリケーションでは特に問題になります。

既定では、 `MemoryCache` は最大サイズを適用せず、有効期限ポリシーが設定されていない限りエントリを削除しません。

#### ソリューション

**オプション A: サイズ制限とスライド式の有効期限を設定する**

有効期限ポリシーを使用してメモリ内キャッシュを構成します。

```csharp
services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

services.Configure<MsalMemoryTokenCacheOptions>(options =>
{
    options.AbsoluteExpirationRelativeToNow = TimeSpan.FromHours(12);
    options.SlidingExpiration = TimeSpan.FromHours(2);
});
```

これらの設定では、エントリはアクセスに関係なく 12 時間後に期限切れになり、2 時間アイドル状態のエントリは以前に削除されます。

**オプション B: 分散キャッシュに切り替える**

同時実行ユーザーが多いアプリケーションの場合、メモリ内キャッシュはスケーリングされません。 Redis などの分散キャッシュに切り替えます。

```csharp
services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = Configuration.GetConnectionString("Redis");
});

services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDistributedTokenCaches();
```

分散キャッシュは、アプリケーション プロセスからメモリをオフロードし、再起動の間にトークンを保持し、マルチインスタンスデプロイをサポートします。

**オプション C: L1/L2 ハイブリッド アーキテクチャを使用する**

Microsoft。Identity.Web では、高速のメモリ内 L1 キャッシュと永続的な分散 L2 キャッシュを組み合わせたハイブリッド アプローチがサポートされています。 L1/L2 ハイブリッド キャッシュを構成します。

```csharp
services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDistributedTokenCaches();

services.Configure<MsalDistributedTokenCacheAdapterOptions>(options =>
{
    options.L1CacheOptions = new MsalMemoryTokenCacheOptions
    {
        AbsoluteExpirationRelativeToNow = TimeSpan.FromMinutes(5),
        SlidingExpiration = TimeSpan.FromMinutes(2)
    };
});
```

L1/L2 キャッシュでは、頻繁にアクセスされるトークンは、ミリ秒未満の待機時間でインメモリ (L1) から提供されます。 L2 キャッシュは、永続化とインスタンス間の一貫性を提供します。 L1 キャッシュは、メモリの増加を制限するために短い有効期限を使用します。

### 多要素認証 (MFA) または同意プロンプトの繰り返し

#### 症状:

ユーザーは、最近これらの手順を完了した場合でも、多要素認証 (MFA) または同意を繰り返し求められます。 アプリケーションがキャッシュ内の既存のトークンを見つけることができません。

#### 原因

この問題は、トークン キャッシュ参照がキャッシュされたエントリと現在のユーザー アカウントとの一致に失敗した場合に発生します。 一般的な原因には、次のようなものがあります。

- キャッシュ キーは、トークンの格納時に使用されるキーとは異なります。 この状況は、 `HomeAccountId` またはテナント コンテキストが変更された場合に発生する可能性があります。
- アプリケーションは、メモリ内キャッシュを使用してロード バランサーの背後で複数のインスタンスを実行し、ユーザーのトークンを持たないインスタンスにルートを要求します。
- 要求された要求またはスコープが変更されたので、キャッシュされたトークンは新しい要件を満たしていません。
- セッション アフィニティが有効になっていないため、ユーザーはキャッシュされたトークンがない別のインスタンスにルーティングされます。

#### 診断手順

キャッシュにトークンが見つからない理由を特定するには、次の手順に従います。

1. **キャッシュの種類を確認します。** 複数インスタンスデプロイで `AddInMemoryTokenCaches()` を使用する場合、あるインスタンスにキャッシュされたトークンは別のインスタンスでは使用できません。 分散キャッシュに切り替えます。
2. **アカウント識別子を確認します。** デバッグ レベルのログ記録を有効にして、 `HomeAccountId`を検索します。 要求間で識別子が一貫していることを確認します。
3. **スコープを調べます。**`GetAccessTokenForUserAsync`によって要求されたスコープが、最初に同意したスコープと一致することを確認します。 スコープが一致しない場合、MSAL は新しいトークンを要求します。
4. **条件付きアクセス ポリシーを確認します。** 特定のリソースのステップアップ認証を必要とするMicrosoft Entra ID条件付きアクセス ポリシーでは、キャッシュとは無関係な追加のプロンプトが発生します。

#### ソリューション

**手順 1: 分散キャッシュに切り替える**

アプリケーションで複数のインスタンスを実行する場合は、分散キャッシュを使用してインスタンス間でトークンを共有します。

```csharp
services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = Configuration.GetConnectionString("Redis");
});

services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDistributedTokenCaches();
```

**手順 2: 一貫性のあるスコープを確認する**

トークンを取得するときに要求するスコープが、認証時に構成されたスコープと一致していることを確認します。

```csharp
// In authentication setup — initial scopes.
.EnableTokenAcquisitionToCallDownstreamApi(new[] { "User.Read", "Mail.Read" })

// When acquiring a token — use the same scopes.
var token = await tokenAcquisition.GetAccessTokenForUserAsync(
    new[] { "User.Read", "Mail.Read" });
```

**手順 3: セッション アフィニティを有効にする (一時的な回避策)**

分散キャッシュにすぐに切り替えることができない場合は、ロード バランサーでセッション アフィニティ (スティッキー セッション) を有効にします。 セッション アフィニティは、ユーザーの要求を同じインスタンスにルーティングします。 この方法は、スケーラビリティの制限を伴う一時的な回避策です。

### キャッシュのパフォーマンスの問題

#### 症状:

トークンの取得が遅く、ダウンストリーム API 呼び出しの待機時間が長くなっています。 監視では、トークン取得要求の平均応答時間が高くなります。 待機時間は ID プロバイダーからではなく、トークンはキャッシュから提供されます。

#### 原因

キャッシュのパフォーマンスの問題は、通常、次の結果になります。

- **L2 キャッシュ待機時間が長い。** 分散キャッシュは、負荷が高く、アプリケーションから地理的に離れているか、またはサービス レベルが不足しています。
- **大きなトークン キャッシュ エントリ。** ユーザーごとに多数のリソースのトークンをキャッシュするアプリケーションでは、読み取りと書き込みに時間がかかる大きなシリアル化されたキャッシュ エントリが生成される可能性があります。
- **L1 キャッシュなし。** トークンの取得は、頻繁に使用されるトークンの場合でも、ネットワーク経由で分散キャッシュに送られます。

#### ソリューション

**手順 1: L1 インメモリ キャッシュを有効にする**

L1 キャッシュは、頻繁にアクセスされるトークンをプロセス メモリに格納し、L2 へのネットワーク ラウンド トリップを回避します。

```csharp
services.Configure<MsalDistributedTokenCacheAdapterOptions>(options =>
{
    options.L1CacheOptions = new MsalMemoryTokenCacheOptions
    {
        AbsoluteExpirationRelativeToNow = TimeSpan.FromMinutes(5),
        SlidingExpiration = TimeSpan.FromMinutes(2)
    };
});
```

この構成では、L1 から提供されるトークンの待機時間はミリ秒未満になります。 L1 にないトークンは、L2 分散キャッシュにフォールバックします。

**手順 2: 分散キャッシュ層を最適化する**

L2 キャッシュの待機時間が長い場合は、次のアクションを検討してください。

- **Redis インスタンスをスケールアップします。** より高いレベル (たとえば、Azure Cache for Redisの Basic から Standard または Premium) に移行して、スループットを向上させ、待機時間を短縮します。
- **ジオレプリケーションを有効にします。** アプリケーションが複数のリージョンのユーザーにサービスを提供する場合は、Azure Cache for Redis geo レプリケーションを使用して、キャッシュが各リージョンのコンピューティングに近づくようにします。
- **ネットワーク構成を確認します。** Private Linkまたは VNet 統合を使用して、アプリケーションとキャッシュの間のネットワーク ホップを減らします。

**手順 3: シリアル化されたトークン のサイズを小さくする**

トークン キャッシュ エントリが大きい場合は、アプリケーションが必要以上に多くのリソースのトークンを要求するかどうかを確認します。 一意のリソースとスコープの組み合わせごとに、キャッシュ エントリ のサイズが追加されます。 API 呼び出しを可能な限り統合して、ユーザーごとにキャッシュされる個別のアクセス トークンの数を減らします。

### Redis Cache の削除

#### 症状:

ユーザーは、トークンの有効期限に基づくパターンなしで、断続的に再認証を求められます。 Redis の監視では、`evicted_keys`が増加しており、`used_memory`が`maxmemory`の制限に近づいていることが示されています。

#### 原因

Redis は、 `maxmemory` 制限に達すると、構成された `maxmemory-policy`に基づいてキーを削除します。 既定のポリシー (`volatile-lru`) は、有効期限がある、最も最近使用されていないキーを削除します。 Redis インスタンスが他のアプリケーション データと共有されている場合、トークン キャッシュ エントリは領域と競合し、途中で削除される可能性があります。

#### ソリューション

**手順 1: 削除ポリシーを確認する**

現在の削除ポリシーを確認します。

```bash
redis-cli CONFIG GET maxmemory-policy
```

トークン キャッシュの場合、トークン キャッシュ エントリの有効期限が切れているため、 `volatile-lru` (既定値) が適しています。 ただし、有効期限のない他のデータがメモリを消費する場合、トークン エントリは最初に削除されます。

**手順 2: 専用 Redis インスタンスを使用する**

専用 Redis インスタンスを使用して、他のアプリケーション データからトークン キャッシュを分離します。

```json
{
  "ConnectionStrings": {
    "RedisTokenCache": "token-cache-redis.redis.cache.windows.net:6380,password=...,ssl=True,abortConnect=False",
    "RedisAppData": "app-data-redis.redis.cache.windows.net:6380,password=...,ssl=True,abortConnect=False"
  }
}
```

```csharp
// Register the token cache Redis instance specifically for distributed caching.
services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = Configuration.GetConnectionString("RedisTokenCache");
});
```

**手順 3: Redis のメモリ制限を増やす**

専用インスタンスが実現できない場合は、 `maxmemory` 設定を増やします。 Azure Cache for Redisでは、上位レベルにスケールアップするか、キャッシュ サイズを増やします。

**手順 4: 適切なキャッシュ エントリの有効期限を設定する**

メモリが不足する前に古いエントリが削除されるように、適切な有効期限を設定します。

```csharp
services.Configure<MsalDistributedTokenCacheAdapterOptions>(options =>
{
    options.AbsoluteExpirationRelativeToNow = TimeSpan.FromHours(12);
    options.SlidingExpiration = TimeSpan.FromHours(2);
});
```

### SQL 分散キャッシュ テーブルの増加

#### 症状:

SQL 分散キャッシュ テーブルは継続的に拡張され、ディスク領域が消費されます。 キャッシュ テーブルに対するデータベース クエリは時間の経過と同時に遅くなり、テーブル のサイズまたはストレージの制限に関する警告が表示される場合があります。

#### 原因

SQL Server分散キャッシュ (`Microsoft.Extensions.Caching.SqlServer`) は、期限切れのエントリを自動的に削除しません。 期限切れのエントリは明示的に消去されるまで保持され、無制限のテーブルの増加、クエリ パフォーマンスの低下、ストレージの消費の原因となります。

#### ソリューション

**手順 1: 定期的なクリーンアップ ジョブを設定する**

SQL Server エージェント ジョブまたはスケジュールされたタスクを作成して、期限切れのエントリを定期的に削除します。

```sql
-- Delete expired entries from the SQL distributed cache table.
-- Schedule this query to run every 30 minutes.
DELETE FROM [dbo].[TokenCache]
WHERE ExpiresAtTime < GETUTCDATE();
```

ヒント

SQL Server エージェントが使用できないAzure SQL Databaseでは、Azure Automation、タイマー トリガーを使用したAzure Functions、またはエラスティック ジョブを使用してクリーンアップをスケジュールします。

**手順 2: 効率的なクリーンアップのためのインデックスを追加する**

キャッシュ テーブルに有効期限列のインデックスがまだない場合は、削除操作を高速化するためにインデックスを追加します。

```sql
CREATE NONCLUSTERED INDEX IX_TokenCache_ExpiresAtTime
ON [dbo].[TokenCache] (ExpiresAtTime);
```

**手順 3: テーブル のサイズを監視する**

監視を追加して、一定期間の行数とテーブル サイズを追跡します。

```sql
SELECT
    COUNT(*) AS TotalEntries,
    COUNT(CASE WHEN ExpiresAtTime < GETUTCDATE() THEN 1 END) AS ExpiredEntries,
    COUNT(CASE WHEN ExpiresAtTime >= GETUTCDATE() THEN 1 END) AS ActiveEntries
FROM [dbo].[TokenCache];
```

**手順 4: Redis への切り替えを検討する**

SQL キャッシュのクリーンアップの管理が面倒な場合は、組み込みの TTL メカニズムを使用して有効期限を自動的に処理する Redis に切り替えます。

```csharp
// Replace SQL distributed cache with Redis.
services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = Configuration.GetConnectionString("Redis");
});
```

### 一般的なトラブルシューティングのヒント

問題がこの記事の特定のシナリオと一致しない場合は、次のヒントを使用します。

#### キャッシュが使用されていることを確認する

トークンの読み取りとキャッシュへの書き込みを確認するための一時的なログ記録を追加します。

```csharp
services.Configure<MsalDistributedTokenCacheAdapterOptions>(options =>
{
    options.Encrypt = false; // Disable encryption temporarily for debugging only.
    options.OnL2CacheFailure = (ex) =>
    {
        logger.LogError(ex, "L2 cache operation failed.");
        return true;
    };
});
```

#### 複数のキャッシュ登録を確認する

スタートアップ コードに `AddInMemoryTokenCaches()` または `AddDistributedTokenCaches()` の呼び出しが複数存在する場合は、最後の登録が優先されます。 1 つのキャッシュの種類のみが登録されていることを確認します。

#### トークンの有効期間を確認する

アクセス トークンの有効期間は有限です (通常は 60 ~ 90 分)。 この期間が経過した後にユーザーが再認証を報告した場合、キャッシュの問題ではなく動作が予想されます。 更新トークンは、新しいアクセス トークンを自動的に取得し、キャッシュに格納されます。 更新トークンが見つからないか有効期限が切れている場合、ユーザーは再認証する必要があります。

#### クリーン キャッシュを使用してテストする

問題を診断するときは、キャッシュをクリアして、破損したエントリまたは古いエントリを除外します。

- **メモリ内キャッシュ:** アプリケーションを再起動します。
- **Redis：** キャッシュ データベースで `FLUSHDB` を実行します。
- **SQL Server:** キャッシュ テーブルからすべての行を削除します。

### アプリケーションの再起動後にトークン キャッシュが空になる

#### 症状:

ユーザーは、アプリケーションの再起動または再デプロイのたびに再認証する必要があります。 分散キャッシュが空であるか、トークンが永続化されていないように見えます。

#### 原因

この問題は通常、運用環境でメモリ内キャッシュ (`AddInMemoryTokenCaches()`) または非永続的分散メモリ キャッシュ (`AddDistributedMemoryCache()`) を使用する場合に発生します。 どちらのオプションも、アプリケーションの再起動中にトークンを保持しません。

`AddDistributedMemoryCache()` は、データをメモリに格納する `IDistributedCache` 実装を登録します。 "分散" 名にもかかわらず、データは外部に保持されないため、開発とテストのみを目的としています。

#### ソリューション

永続的な分散キャッシュに切り替えます。

```csharp
// Register a persistent cache (Redis example).
builder.Services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = builder.Configuration.GetConnectionString("Redis");
    options.InstanceName = "MyApp_";
});

// Use distributed token caches instead of in-memory.
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDistributedTokenCaches();
```

Warnung

`AddDistributedMemoryCache()`と永続的な分散キャッシュを混同しないでください。 運用ワークロードには、`AddStackExchangeRedisCache()` (Redis)、`AddDistributedSqlServerCache()` (SQL Server)、または別の永続的な `IDistributedCache` 実装を使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/authentication/token-decryption"} -->
## Microsoftでトークンの暗号化解除を構成します。Identity.Web

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/token-decryption
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Webで、マイクロソフトアイデンティティプラットフォームから暗号化されたトークンを受け取るアプリケーションのために、トークン暗号化解除用証明書を構成する方法について学びます。

この記事では、Microsoftでトークン暗号化解除証明書を構成する方法について説明します。アプリケーションがMicrosoft ID プラットフォームから暗号化されたトークンを復号化できるようにする Identity.Web。

既定では、Microsoft ID プラットフォームはトークン (ID トークン、SAML トークン) を署名済みで暗号化されていない JWT として発行します。 トークンをインターセプトするすべての仲介者は、その要求を読み取ることができます。 機密性の高い要求を処理するアプリケーション、または厳密なコンプライアンス環境で動作するアプリケーションの場合、Microsoft ID プラットフォームは **token 暗号化**をサポートします。 有効にすると、ID プラットフォームは、アプリケーションに登録されている公開キーを使用してトークン ペイロードを暗号化します。 トークンの暗号化を解除して読み取ることができるのは、対応する秘密キーを保持しているアプリケーションだけです。

#### トークン暗号化のしくみ

1. 公開キーと秘密キーのペアを使用して証明書を生成します。
2. **public key** (`.cer` ファイル) をMicrosoft Entra IDのアプリ登録にアップロードします。
3. Microsoft ID プラットフォームがアプリケーションのトークンを発行すると、公開キーを使用してトークンが暗号化されます。
4. アプリケーションでは、要求を処理する前に **秘密キー** を使用してトークンの暗号化を解除します。

暗号化では、2 層スキームが使用されます。トークン ペイロードは対称コンテンツ暗号化キーで暗号化され、公開キーを使用してラップ (暗号化) されます。 Microsoft Entraでは、RSA-OAEP および RSA-OAEP-256 キー ラッピング アルゴリズムがサポートされています。

### トークン暗号化解除を構成するタイミングを決定する

アプリケーションが次のいずれかの条件を満たす場合にトークンの暗号化解除を構成します。

- **暗号化された SAML トークンを受信** します。SAML ベースのシングル サインオンを使用し、コンプライアンスまたは規制上の理由から暗号化された SAML アサーションを必要とするエンタープライズ アプリケーション。
- **暗号化された ID トークンを受け取ります** 。機密性の高い要求 (グループ メンバーシップ、カスタムクレーム) が転送中に読み取られるのを防ぎ、ID トークン暗号化をオプトインする Web アプリケーション。
- **高セキュリティ環境で動作します** 。トークンの機密性がポリシーによって義務付けられている、政府、財務、または医療のシナリオでのアプリケーション。

注

トークンの暗号化は省略可能です。 ほとんどのアプリケーションでは必要ありません。 操作の複雑さ (証明書の管理、ローテーション) が追加され、トラブルシューティングがより困難になるため、特定の要件がある場合にのみトークン暗号化を有効にします。

### 前提条件を満たす

トークンの暗号化解除を構成する前に、次の要件を確認します。

- **秘密キーを持つ X.509 証明書** — `.pfx` (PKCS#12) 形式の証明書が必要です。または、アプリケーション (Azure Key Vault、証明書ストア、またはファイル システム) からアクセスできる場所に格納する必要があります。 トークンの暗号化を解除するには、秘密キーが必要です。
- **トークン暗号化用に構成されたアプリケーション登録** — 証明書の公開キーをMicrosoft Entra IDのアプリ登録にアップロードします。 この記事 で後述する暗号化解除証明書の登録 を参照してください。
- **Microsoft.Identity.Web 2.1.0 以降** — `TokenDecryptionCredentials` 構成プロパティは、Microsoft.Identity.Web 2.1.0 以降で利用可能です。

### appsettings.json でトークン暗号化解除を構成する

Microsoft・Identity.Web は、`TokenDecryptionCredentials` 配列を`AzureAd` 構成セクションで使用します。 この配列は、`ClientCredentials` と同じ資格情報の説明形式に従うので、Azure Key Vault、証明書ストア、ファイル パス、または Base64 でエンコードされた文字列から復号化証明書を読み込むことができます。

#### 基本的な構成を設定する

次の例は、Azure Key Vaultから復号化証明書を読み込む最小構成を示しています。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "CallbackPath": "/signin-oidc",

    "TokenDecryptionCredentials": [
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://mykeyvault.vault.azure.net",
        "KeyVaultCertificateName": "MyCertificate"
      }
    ]
  }
}
```

追加のコードは必要ありません。 Microsoft.Identity.Web が `TokenDecryptionCredentials` 構成を検出すると、指定された証明書を自動的に読み込み、トークンの復号化用に OpenID Connect 認証ハンドラーに登録します。

### 資格情報ソースを選択する

`TokenDecryptionCredentials`配列は、`ClientCredentials`と同じソース型をサポートします。 各オプションの概要を次の表に示します。

| ソースタイプ | 説明 | 必須プロパティ |
| --- | --- | --- |
| **KeyVault** | Azure Key Vaultから証明書を読み込みます。 本番環境に推奨されます。 | `KeyVaultUrl`、`KeyVaultCertificateName` |
| **StoreWithThumbprint** | 拇印を使用してローカル証明書ストアから読み込みます。 | `CertificateStorePath`、`CertificateThumbprint` |
| **StoreWithDistinguishedName** | サブジェクト識別名を使用してローカル証明書ストアから読み込みます。 | `CertificateStorePath`、`CertificateDistinguishedName` |
| **Path** | ファイル システム上の `.pfx` ファイルから読み込みます。 | `CertificateDiskPath`、`CertificatePassword` |
| **Base64Encoded** | Base64 でエンコードされた `.pfx` 文字列から読み込みます (環境変数に役立ちます)。 | `Base64EncodedValue` |

#### Key Vault (本番環境用に推奨)

次の構成では、Azure Key Vaultから暗号化解除証明書を読み込みます。

```json
{
  "TokenDecryptionCredentials": [
    {
      "SourceType": "KeyVault",
      "KeyVaultUrl": "https://mykeyvault.vault.azure.net",
      "KeyVaultCertificateName": "TokenDecryptionCert"
    }
  ]
}
```

アプリケーションのマネージド ID またはサービス プリンシパルには、Key Vault証明書に対する **Get** および **List** アクセス許可が必要です。

#### 証明書ストア (Windows)

次の構成では、拇印によってWindows証明書ストアから証明書を読み込みます。

```json
{
  "TokenDecryptionCredentials": [
    {
      "SourceType": "StoreWithThumbprint",
      "CertificateStorePath": "CurrentUser/My",
      "CertificateThumbprint": "A1B2C3D4E5F6..."
    }
  ]
}
```

#### ファイルパス

次の構成では、ディスク上の `.pfx` ファイルから証明書を読み込みます。

```json
{
  "TokenDecryptionCredentials": [
    {
      "SourceType": "Path",
      "CertificateDiskPath": "/var/ssl/private/decrypt-cert.pfx",
      "CertificatePassword": "your-certificate-password"
    }
  ]
}
```

Warnung

運用環境の `appsettings.json` に証明書パスワードを格納しないようにします。 代わりに、環境変数、Azure Key Vault参照、またはシークレット マネージャーを使用します。

#### Base64 エンコード

次の構成では、Base64 でエンコードされた文字列から証明書を読み込みます。

```json
{
  "TokenDecryptionCredentials": [
    {
      "SourceType": "Base64Encoded",
      "Base64EncodedValue": "MIIJ..."
    }
  ]
}
```

このオプションは、環境変数または CI/CD パイプライン シークレットを使用して証明書を挿入する場合に便利です。

### 複数の暗号化解除証明書を構成する

`TokenDecryptionCredentials`配列には複数の証明書を指定できます。 Microsoft。Identity.Web は、トークンの暗号化が正常に解除されるまで、各証明書を順番に試行します。 この機能は、証明書の **ローテーション** に不可欠です (証明書の ローテーションを参照)。

```json
{
  "TokenDecryptionCredentials": [
    {
      "SourceType": "KeyVault",
      "KeyVaultUrl": "https://mykeyvault.vault.azure.net",
      "KeyVaultCertificateName": "TokenDecryptionCert-New"
    },
    {
      "SourceType": "KeyVault",
      "KeyVaultUrl": "https://mykeyvault.vault.azure.net",
      "KeyVaultCertificateName": "TokenDecryptionCert-Old"
    }
  ]
}
```

### 暗号化解除証明書をMicrosoft Entra IDに登録する

Microsoft ID プラットフォームがアプリケーションのトークンを暗号化するには、証明書の **public key** をアプリの登録にアップロードする必要があります。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Identity**&gt;**Applications**&gt;**アプリの登録** に移動し、アプリケーションを選択します。
3. **証明書とシークレット**&gt;**Certificates**&gt;**証明書のアップロード**を選択します。
4. 暗号化解除証明書の `.cer` ファイル (公開キーのみ) をアップロードします。
5. アップロード後、 **拇印** の値を書き留めます。これは、アプリケーションが使用する証明書と一致している必要があります。

#### アプリケーションのトークン暗号化を有効にする

証明書をアップロードした後、暗号化されたトークンを受信するようにアプリケーションを構成する必要があります。 現在、この構成は Microsoft Graph API または PowerShell を通じて使用できます。

**Microsoft Graph PowerShell の使用:**

```powershell
# Get the key credential ID of the uploaded certificate
$app = Get-MgApplication -Filter "appId eq 'your-client-id'"
$keyId = ($app.KeyCredentials | Where-Object { $_.DisplayName -eq "CN=TokenDecryptionCert" }).KeyId

# Set the token encryption key ID
Update-MgApplication -ApplicationId $app.Id -BodyParameter @{
    "tokenEncryptionKeyId" = $keyId
}
```

Important

アプリケーション オブジェクトの `tokenEncryptionKeyId` プロパティは、トークンの暗号化に使用Microsoft Entraアップロードされた証明書を識別します。 一度にアクティブにできる暗号化キーは 1 つだけです。

### 暗号化解除証明書をローテーションする

トークン暗号化解除の証明書ローテーションでは、ダウンタイムを回避するために慎重で段階的なアプローチが必要です。

#### 回転ステップ

1. **新しい証明書を生成** する - 秘密キーを使用して新しい X.509 証明書を作成します。
2. **新しい証明書をアプリケーション構成に追加** する - 新しい証明書を既存の証明書と共に `TokenDecryptionCredentials` 配列に追加します。 配列の最初に新しい証明書を配置します。
3. **新しい公開キーをアップロード** — 新しい証明書の `.cer` ファイルをMicrosoft Entraのアプリ登録にアップロードします。
4. **アプリケーションをデプロイする** — 更新された構成をデプロイして、アプリケーションがいずれかの証明書でトークンを復号化できるようにします。
5. **アクティブな暗号化キーを切り替える** - アプリケーション オブジェクトの `tokenEncryptionKeyId` を更新して、新しい証明書の `keyId`をポイントします。
6. **検証** — アプリケーションが新しい証明書で暗号化されたトークンの暗号化を正常に解除したことを確認します。
7. **古い証明書を削除する** — 猶予期間 (キャッシュされたトークンの有効期限が切れるようにするには少なくとも 24 時間後) に、アプリの登録とアプリケーション構成の両方から古い証明書を削除します。

#### ローテーション中の構成

ローテーション ウィンドウでは、 `TokenDecryptionCredentials` に両方の証明書が含まれている必要があります。

```json
{
  "TokenDecryptionCredentials": [
    {
      "SourceType": "KeyVault",
      "KeyVaultUrl": "https://mykeyvault.vault.azure.net",
      "KeyVaultCertificateName": "TokenDecryptionCert-2026"
    },
    {
      "SourceType": "KeyVault",
      "KeyVaultUrl": "https://mykeyvault.vault.azure.net",
      "KeyVaultCertificateName": "TokenDecryptionCert-2025"
    }
  ]
}
```

ヒント

Azure Key Vaultの自動ローテーション機能とKey Vaultイベント通知を組み合わせて使用して証明書のローテーションを自動化し、アプリケーションの再デプロイをトリガーします。

### トークンの暗号化解除のトラブルシューティング

一般的なトークン暗号化解除の問題を診断して解決するには、次のガイダンスを使用します。

#### トークンの暗号化解除の失敗

**症状：** アプリケーションが `SecurityTokenDecryptionFailedException` をスローするか、トークンを処理するときに 401/500 エラーを返します。

**一般的な原因:**

| 原因 | ソリューション |
| --- | --- |
| 証明書が見つかりません | 構成された場所 (Key Vault、ストア、またはファイル パス) に証明書が存在するかどうかを確認します。 アプリケーションにアクセスするために必要なアクセス許可があることを確認します。 |
| 間違った証明書 | アプリケーション構成の証明書の拇印が、アプリ登録にアップロードされた証明書と一致することを確認します。 |
| `tokenEncryptionKeyId` 設定されていません | Microsoft Entraのアプリケーション オブジェクトに`tokenEncryptionKeyId` プロパティを設定します。 このプロパティがないと、ID プラットフォームはトークンを暗号化しません。 |

#### 秘密キーがありません

**現象:**`CryptographicException: The certificate key is not accessible` または `InvalidOperationException: Certificate does not have a private key`。

**原因と解決策**:

- **秘密キーなしでエクスポートされた証明書** — `.pfx` 形式で証明書を再エクスポートし、エクスポート時に秘密キーを含めます。
- **Key Vault アクセス ポリシー** — Azure Key Vaultを使用する場合は、 アプリケーションの ID に、**Certificates** と **Secrets** の両方に対する **Get** アクセス許可があることを確認します。 秘密キーはシークレットとしてKey Vaultに格納されます。
- **Certificate ストアのアクセス許可** — Windowsで、アプリケーション プール ID またはサービス アカウントが秘密キーへの読み取りアクセス権を持っていることを確認します。 証明書ストア MMC スナップインの **[秘密キーの管理** ] オプションを使用します。

#### アルゴリズムの不一致

**現象:**`SecurityTokenDecryptionFailedException` サポートされていないアルゴリズムを示すメッセージが表示されます。

**原因と解決策**:

- **サポートされていないキータイプ** — Microsoft Entraでは、トークン暗号化用のRSA証明書がサポートされています。 証明書で (EC/ECDSA ではなく) RSA キー ペアを使用していることを確認します。
- **キー サイズが小さすぎます** - 少なくとも 2048 ビットのキー サイズを使用します。 2048 ビットより小さい RSA キーは拒否される可能性があります。
- **アルゴリズムはサポートされていません** — Microsoft Entra はキーラッピングに RSA-OAEP を使用しています。 証明書とアプリケーション インフラストラクチャがこのアルゴリズムをサポートしていることを確認します。

#### 暗号化されたトークンが発行されていない

**症状：** トークンの暗号化解除を構成した場合でも、アプリケーションは暗号化されていないトークンを受け取ります。

**原因と解決策**:

- **`tokenEncryptionKeyId` は構成されていません** — Microsoft Graphを使用してこのプロパティを明示的に設定する必要があります。 証明書だけをアップロードするだけでは不十分です。
- **アプリ登録で証明書の有効期限が切れた - アプリ** 登録にアップロードされた証明書の有効期限が切れていないことを確認します。 必要に応じて、新しい証明書をアップロードします。
- **アクセス トークンは暗号化されません** 。トークン暗号化は **ID トークン** と **SAML トークン** にのみ適用されます。 Microsoft Entraからのアクセス トークンは、証明書で暗号化されません。

### トークンの暗号化解除とクライアント資格情報を比較する

トークン暗号化解除資格情報は、クライアント資格情報とは異なる目的で機能します。 アプリケーションでは、両方に同じ証明書を使用することも、個別の証明書を使用することもできます。

次の例は、認証とトークンの暗号化解除の両方に同じKey Vault証明書を使用する構成を示しています。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://mykeyvault.vault.azure.net",
        "KeyVaultCertificateName": "AppAuthCert"
      }
    ],
    "TokenDecryptionCredentials": [
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://mykeyvault.vault.azure.net",
        "KeyVaultCertificateName": "AppAuthCert"
      }
    ]
  }
}
```

注

両方の目的で同じ証明書を使用する場合、証明書には`KeyEncipherment`キーの使用法が必要であり、(`KeyExchange`ではなく) `Signature`キー 仕様を使用する必要があります。 `KeySpec = Signature`で生成された証明書はクライアント資格情報で機能しますが、トークンの暗号化解除では失敗します。

### ベスト プラクティスに従う

トークンの暗号化解除を実装するときに、これらの推奨事項を適用します。

** Azure Key Vault**を使用する - Key Vaultに暗号化解除証明書を格納して、一元管理、アクセス制御、監査ログを行います。

**ローテーションを計画する** — トークン暗号化をデプロイする前に、常にローテーション戦略を立てる。 ローテーション ウィンドウの間に、新しい証明書と古い証明書の両方を含めます。

**RSA 2048 ビット以上のキーを使用** する - 適切なセキュリティのために、証明書で少なくとも 2048 ビットの RSA キーを使用していることを確認します。

**Monitor 証明書の有効期限** — 証明書の有効期限が切れる前に通知するように、Azure Key Vaultまたは監視システムでアラートを設定します。

**ステージング環境でテスト** する - 運用環境で有効にする前に、非運用環境でトークンの暗号化と暗号化解除を確認します。

**秘密キーをソース管理に格納しないでください** — 証明書ストレージにKey Vault、環境変数、またはシークレット マネージャーを使用します。

**ローテーション中に古い証明書を削除しすぎないでください** 。キャッシュされたトークンの有効期限が切れるように、両方の証明書を少なくとも 24 時間アクティブにしてください。

**暗号化解除証明書を構成せずにトークン暗号化を有効にしないでください** 。暗号化を解除できない場合、アプリケーションはトークンの処理に失敗します。
<!-- /MSL-PAGE -->
