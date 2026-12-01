# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 2)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 35

---

<!-- MSL-PAGE {"url":"entra/identity-platform/app-only-access-primer"} -->
## Microsoft ID プラットフォームでのアプリ専用アクセスのシナリオ - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/app-only-access-primer
- Service: identity-platform / workforce
- Article date: 2025-05-21
- Summary: Microsoft ID プラットフォーム エンドポイントでアプリ専用アクセスを使用するタイミングと方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

アプリケーションが Microsoft Graph などのリソースに直接アクセスする場合、そのアクセスは、1 人のユーザーが使用できるファイルや操作に限定されません。 アプリは独自の ID を使用して API を直接呼び出し、管理者権限を持つユーザーまたはアプリがリソースへのアクセスを承認する必要があります。 このシナリオは、アプリケーション専用アクセスです。

### アプリケーション専用アクセスを使用する必要があるのはどのような場合ですか?

ほとんどの場合、アプリケーション専用アクセスは[委任されたアクセス](https://learn.microsoft.com/ja-jp/entra/identity-platform/delegated-access-primer)よりも広範かつ強力であるため、必要な場合にのみアプリ専用アクセスを使用する必要があります。 通常は、次の場合に適しています。

- ユーザーによる入力なしで、自動化された方法でアプリケーションを実行する必要がある。 たとえば、特定の連絡先からのメールをチェックして自動応答を送信する日次のスクリプトなどです。
- アプリケーションで、複数の異なるユーザーのリソースにアクセスする必要がある。 たとえば、バックアップ アプリやデータ損失防止アプリでは、それぞれ異なる参加者がいるさまざまなチャット チャンネルからメッセージを取得する必要がある場合があります。
- 資格情報をローカルに保存し、アプリでユーザーまたは管理者 "として" サインインできるようにする必要がある。

これに対し、ユーザーが通常サインインして独自のリソースを管理する場合は、アプリケーション専用アクセスを使用しないでください。 このようなシナリオでは、最小限の特権となるように委任されたアクセスを使用する必要があります。

[Image: 委任されたアクセス許可とアプリケーションのアクセス許可の違いを示す図。]

### アプリケーション専用の呼び出しをアプリに許可する

アプリ専用の呼び出しを行うには、クライアント アプリに適切なアプリ ロールを割り当てる必要があります。 アプリ ロールは、アプリケーション専用のアクセス許可とも呼ばれます。 これらは、ロールを定義するリソース アプリのコンテキストでのみアクセス権を付与するため、"アプリ" ロールです。

たとえば、組織内で作成されたすべてのチームの一覧を読み取るために、アプリケーションに Microsoft Graph `Team.ReadBasic.All` アプリ ロールを割り当てる必要があります。 このアプリ ロールでは、Microsoft Graph がリソース アプリである場合に、このデータを読み取る権限が付与されます。 これを割り当てても、クライアント アプリケーションに、他のサービスを介してこのデータを表示できる可能性のある Teams ロールは割り当てられません。

開発者は、アプリケーションの登録時に、必要なすべてのアプリ専用アクセス許可 (アプリ ロールとも呼ばれます) を構成する必要があります。 アプリによって要求されたアプリ専用のアクセス許可は、Azure portal または Microsoft Graph を使用して構成できます。 アプリ専用アクセスでは動的な同意がサポートされていないため、実行時に個々のアクセス許可やアクセス許可のセットを要求することはできません。

アプリに必要なすべてのアクセス許可を構成したら、リソースにアクセスするために [管理者の同意](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/grant-admin-consent) を得る必要があります。 たとえば、Microsoft Graph API のアプリ専用アクセス許可 (アプリ ロール) を付与できるのは、少なくとも特権ロール管理者ロールを持つユーザーだけです。 アプリケーション管理者やクラウド アプリケーション管理者などの他の管理者ロールを持つユーザーは、他のリソースに対するアプリ専用アクセス許可を付与できます。

管理者ユーザーは、Azure portal を使用するか、Microsoft Graph API を使用してプログラムで許可を作成することにより、アプリ専用アクセス許可を付与できます。 アプリ内から対話型の同意を求めることもできますが、アプリ専用アクセスではユーザーを必要としないため、このオプションは推奨されません。

Outlook.com や Xbox Live アカウントなどの Microsoft アカウントを持つコンシューマー ユーザーは、アプリケーション専用アクセスを承認することはできません。 常に最小限の特権の原則に従ってください。アプリで必要でないアプリ ロールは要求しないでください。 この原則に従えば、アプリが侵害された場合のセキュリティ リスクを限定するのに役立ち、管理者がアプリにアクセスを付与しやすくなります。 たとえば、アプリ専用で詳細なプロファイル情報を読み取らずにユーザーを識別する必要がある場合は、`User.ReadBasic.All` ではなく、より制限された Microsoft Graph `User.Read.All` アプリ ロールを要求する必要があります。

### リソース サービス用のアプリ ロールの設計と発行

他のクライアントが呼び出す API を公開するサービスを Microsoft Entra ID で構築している場合は、アプリ ロール (アプリ専用のアクセス許可) を使用した自動アクセスをサポートできます。 アプリケーションのアプリ ロールは、Microsoft Entra 監理センターの **[アプリ ロール]** セクションで定義できます。 アプリ ロールを作成する方法の詳細については、「[アプリケーションのロールを宣言する](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps#declare-roles-for-an-application)」を参照してください。

他のユーザーが使用するアプリ ロールを公開する場合は、そのロールを割り当てる管理者にシナリオの明確な説明を提供します。 アプリ専用アクセスはユーザー権限の制約を受けないため、通常アプリ ロールはできるだけ狭くし、特定の機能シナリオをサポートするようにする必要があります。 サービスに含まれるすべての API とリソースへのフル `read` アクセスまたはフル `read/write` アクセスを許可する単一のロールを公開することは避けてください。

Note

アプリ ロール (アプリ専用アクセス許可) は、ユーザーやグループへの割り当てをサポートするように構成することもできます。 目的のアクセス シナリオに合わせてアプリ ロールを正しく構成してください。 API のアプリ ロールをアプリ専用アクセスに使用する場合は、アプリ ロールの作成時に、許可される唯一のメンバーの種類としてアプリケーションを選択します。

### アプリケーション専用アクセスが機能する仕組み

アプリ専用アクセスについて覚えておくべき最も重要なことは、呼び出し元のアプリ自体が代理として、また独自の ID として機能することです。 ユーザーによる操作はありません。 アプリがリソースの特定のアプリ ロールに割り当てられている場合、アプリは、そのアプリ ロールによって管理されるすべてのリソースと操作に完全に制約のないアクセス権を持ちます。

アプリが 1 つ以上のアプリ ロール (アプリ専用アクセス許可) に割り当てられると、 [クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow) またはその他のサポートされている認証フローを使用して、Microsoft Entra ID にアプリ専用トークンを要求できます。 割り当てられたロールは、アプリのアクセス トークンの `roles` 要求に追加されます。

一部のシナリオでは、委任された呼び出しのユーザー権限と同様に、アプリケーション ID がアクセスを許可するかどうかを決定することがあります。 たとえば、`Application.ReadWrite.OwnedBy` アプリ ロールでは、アプリ自体が所有するサービス プリンシパルを管理する権限がアプリに付与されます。

### アプリケーション専用アクセスの例 - Microsoft Graph を使用した自動電子メール通知

次の例は、現実的な自動化シナリオを示しています。

Alice は、Windows ファイル共有に存在する部門レポート フォルダーで新しいドキュメントが登録されるたびに、電子メールでチームに通知したいと考えています。 Alice は、フォルダーを調べて新しいファイルを検索する PowerShell スクリプトを実行するスケジュールされたタスクを作成します。 このスクリプトでは、リソース API である Microsoft Graph によって保護されたメールボックスを使用して電子メールを送信します。

スクリプトはユーザーの操作なしで実行されるため、認可システムではアプリケーションの認可のみがチェックされます。 Exchange Online は、呼び出しを行うクライアントに、管理者によって `Mail.Send` アプリケーションアクセス許可 (アプリ ロール) が付与されているかどうかを確認します。 `Mail.Send` がアプリに付与されていない場合、Exchange Online は要求に失敗します。

| POST /users/{id}/{userPrincipalName}/sendMail | クライアント アプリに Mail.Send が付与されている場合 | クライアント アプリに Mail.Send が付与されていない場合 |
| --- | --- | --- |
| このスクリプトでは、Alice のメールボックスを使用して電子メールを送信します。 | 200 - アクセスが付与されます。 管理者が、任意のユーザーとしてメールを送信することをアプリに許可しました。 | 403 - 承認されません。 管理者は、このクライアントが電子メールを送信することを許可しません。 |
| このスクリプトでは、電子メールを送信するための専用メールボックスを作成します。 | 200 - アクセスが付与されます。 管理者が、任意のユーザーとしてメールを送信することをアプリに許可しました。 | 403 - 承認されません。 管理者は、このクライアントが電子メールを送信することを許可しません。 |

上記の例は、アプリケーションの認可を簡単に示したものです。 運用環境の Exchange Online サービスでは、アプリケーションのアクセス許可を特定の Exchange Online メールボックスに制限するなど、他にもさまざまなアクセス シナリオがサポートされています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/app-resilience-continuous-access-evaluation"} -->
## 継続的アクセス評価が有効になった API をアプリケーションで使用する方法 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/app-resilience-continuous-access-evaluation
- Service: identity-platform
- Article date: 2024-11-18
- Summary: 継続的アクセス評価のサポートを追加し、重大なイベントとポリシー評価に基づいて取り消すことができる有効期間の長いアクセス トークンを実現することで、アプリのセキュリティと回復性を強化します。

[継続的アクセス評価 (CAE)](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-continuous-access-evaluation) は、有効期間をベースとしたトークンの失効に頼るのではなく、[クリティカル イベント](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-continuous-access-evaluation#critical-event-evaluation)と[ポリシー評価](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-continuous-access-evaluation#conditional-access-policy-evaluation)に基づいてアクセス トークンを取り消すことができる Microsoft Entra 機能です。

リスクとポリシーはリアルタイムで評価されるため、一部のリソース API のトークンの有効期間は最大で 28 時間延長される可能性があります。 このような有効期間が長いトークンは、[Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) によって事前に更新されるため、アプリケーションの回復性が向上します。

MSAL を使用していないアプリケーションでは、CAE を使用するための [要求のチャレンジ、要求要求、およびクライアント機能](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge) のサポートを追加できます。

### 実装時の注意事項

CAE を使用するには、アプリもそれがアクセスするリソース API も CAE 対応であることが必要です。 リソース API によって CAE が実装されていて、CAE を処理できることがご利用のアプリケーションで宣言されている場合、アプリは、そのリソースに対する CAE トークンを受信します。 このため、アプリが CAE 対応であることを宣言する場合、アプリケーションは、Microsoft Identity アクセス トークンを受け入れるすべてのリソース API の CAE 要求チャレンジを処理する必要があります。

ただし、CAE 対応リソースをサポートするようにコードを準備しても、CAE をサポートしていない API を操作する機能が制限されるわけではありません。 アプリが CAE 応答を正しく処理しない場合、技術的には有効でも CAE が原因で取り消されるトークンを使用する API 呼び出しをアプリが繰り返し再試行する可能性があります。

### アプリケーション内での CAE の処理

まずは、CAE が原因で呼び出しを拒否しているリソース API からの応答を処理するコードを追加します。 CAE では、アクセス トークンが取り消されているとき、または API が使用されている IP アドレスの変更を検出すると、API は 401 状態と `WWW-Authenticate` ヘッダーを返します。 この `WWW-Authenticate` ヘッダーには、アプリケーションが新しいアクセス トークンを取得するために使用できる要求チャレンジが含まれています。

次に例を示します。

```console
// Line breaks for legibility only

HTTP 401; Unauthorized

Bearer authorization_uri="https://login.windows.net/common/oauth2/authorize",
  error="insufficient_claims",
  claims="eyJhY2Nlc3NfdG9rZW4iOnsibmJmIjp7ImVzc2VudGlhbCI6dHJ1ZSwgInZhbHVlIjoiMTYwNDEwNjY1MSJ9fX0="
```

アプリは以下がないかを確認します。

- 401 状態を返す API 呼び出し
- 以下を含む `WWW-Authenticate`ヘッダーの存在。
    - `error` という値を持つ `insufficient_claims` パラメーター
    - `claims` パラメーター

## [.NET](#tab/dotnet)
これらの条件が満たされると、アプリは [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/)`WwwAuthenticateParameters` クラスを使用して、要求チャレンジを抽出してデコードすることができます。

```csharp
if (APIresponse.IsSuccessStatusCode)
{
    // ...
}
else
{
    if (APIresponse.StatusCode == System.Net.HttpStatusCode.Unauthorized
        && APIresponse.Headers.WwwAuthenticate.Any())
    {
        string claimChallenge = WwwAuthenticateParameters.GetClaimChallengeFromResponseHeaders(APIresponse.Headers);
```

アプリは次に、要求チャレンジを使用して、リソースの新しいアクセス トークンを取得します。

```csharp
try
{
    authResult = await _clientApp.AcquireTokenSilent(scopes, firstAccount)
        .WithClaims(claimChallenge)
        .ExecuteAsync()
        .ConfigureAwait(false);
}
catch (MsalUiRequiredException)
{
    try
    {
        authResult = await _clientApp.AcquireTokenInteractive(scopes)
            .WithClaims(claimChallenge)
            .WithAccount(firstAccount)
            .ExecuteAsync()
            .ConfigureAwait(false);
    }
    // ...
```

アプリケーションで CAE 対応リソースから返された要求チャレンジを処理する準備ができたら、アプリが CAE 対応であることを Microsoft Identity に伝えることができます。 これを MSAL アプリケーション内で行うには、`"cp1"` というクライアント機能を使用してパブリック クライアントを構築します。

```csharp
_clientApp = PublicClientApplicationBuilder.Create(App.ClientId)
    .WithDefaultRedirectUri()
    .WithAuthority(authority)
    .WithClientCapabilities(new [] {"cp1"})
    .Build();
```

## [JavaScript](#tab/JavaScript)
これらの条件が満たされると、アプリは API 応答ヘッダーから次のように要求チャレンジを抽出できます。

```javascript
try {
  const response = await fetch(apiEndpoint, options);

  if (response.status === 401 && response.headers.get('www-authenticate')) {
    const authenticateHeader = response.headers.get('www-authenticate');
    const claimsChallenge = parseChallenges(authenticateHeader).claims;
    // use the claims challenge to acquire a new access token...
  }
} catch(error) {
  // ...
}

// helper function to parse the www-authenticate header
function parseChallenges(header) {
    const schemeSeparator = header.indexOf(' ');
    const challenges = header.substring(schemeSeparator + 1).split(',');
    const challengeMap = {};

    challenges.forEach((challenge) => {
        const [key, value] = challenge.split('=');
        challengeMap[key.trim()] = window.decodeURI(value.replace(/['"]+/g, ''));
    });
    return challengeMap;
}
```

アプリは次に、要求チャレンジを使用して、リソースの新しいアクセス トークンを取得します。

```javascript
const tokenRequest = {
    claims: window.atob(claimsChallenge), // decode the base64 string
    scopes: ['User.Read'],
    account: msalInstance.getActiveAccount()
};

let tokenResponse;

try {
    tokenResponse = await msalInstance.acquireTokenSilent(tokenRequest);
} catch (error) {
     if (error instanceof InteractionRequiredAuthError) {
        tokenResponse = await msalInstance.acquireTokenPopup(tokenRequest);
    }
}
```

アプリケーションで CAE 対応のリソースから返された要求チャレンジを処理する準備ができたら、MSAL 構成に `clientCapabilities` プロパティを追加することで、そのアプリが CAE に対応可能な状態にあることを Microsoft Identity に伝えることができます。

```javascript
const msalConfig = {
    auth: {
        clientId: 'Enter_the_Application_Id_Here', 
        clientCapabilities: ["CP1"]
        // remaining settings...
    }
}

const msalInstance = new PublicClientApplication(msalConfig);
```

## [MSAL-Python](#tab/Python)
これらの条件が満たされると、アプリは API 応答ヘッダーから次のように要求チャレンジを抽出できます。

```python
import msal  # pip install msal
import requests  # pip install requests
import www_authenticate  # pip install www-authenticate==0.9.2

# Once your application is ready to handle the claim challenge returned by a CAE-enabled resource, you can tell Microsoft Identity your app is CAE-ready. To do this in your MSAL application, build your Public Client using the Client Capabilities of "cp1".
app = msal.PublicClientApplication("your_client_id", client_capabilities=["cp1"])

...

# When these conditions are met, the app can extract the claims challenge from the API response header as follows:
response = requests.get("<your_resource_uri_here>")
if response.status_code == 401 and response.headers.get('WWW-Authenticate'):
    parsed = www_authenticate.parse(response.headers['WWW-Authenticate'])
    claims = parsed.get("bearer", {}).get("claims")

    # Your app would then use the claims challenge to acquire a new access token for the resource.
    if claims:
        auth_result = app.acquire_token_interactive(["scope"], claims_challenge=claims)
```

## [MSAL-Android](#tab/Java)
#### CP1 クライアント機能のサポートを宣言する

アプリケーション構成内では、`CP1` クライアント機能を含めることで、アプリケーションが CAE をサポートすることを宣言する必要があります。 これは、`client_capabilities` JSON プロパティを使用することで指定します。

```java
{
  "client_id" : "<your_client_id>",
  "authorization_user_agent" : "DEFAULT",
  "redirect_uri" : "msauth://<pkg>/<cert_hash>",
  "multiple_clouds_supported":true,
  "broker_redirect_uri_registered": true,
  "account_mode": "MULTIPLE",
  "client_capabilities": "CP1",
  "authorities" : [
    {
      "type": "AAD",
      "audience": {
        "type": "AzureADandPersonalMicrosoftAccount"
      }
    }
  ]
}
```

#### 実行時に CAE チャレンジに対応する

リソースに対して要求を行い、その応答に要求チャレンジが含まれている場合は、次の要求で使用するために、それを抽出し、MSAL に送り返します。

```java
final HttpURLConnection connection = ...;
final int responseCode = connection.getResponseCode();

// Check the response code...
if (200 == responseCode) {
    // ...
} else if (401 == responseCode) {
    final String authHeader = connection.getHeaderField("WWW-Authenticate");

    if (null != authHeader) {
        final ClaimsRequest claimsRequest = WWWAuthenticateHeader
                                                .getClaimsRequestFromWWWAuthenticateHeaderValue(authHeader);

        // Feed the challenge back into MSAL, first silently, then interactively if required
        final AcquireTokenSilentParameters silentParameters = new AcquireTokenSilentParameters.Builder()
            .fromAuthority(authority)
            .forAccount(account)
            .withScopes(scope)
            .withClaims(claimsRequest)
            .build();
        
        try {
            final IAuthenticationResult silentRequestResult = mPublicClientApplication.acquireTokenSilent(silentParameters);
            // If successful - your business logic goes here...

        } catch (final Exception e) {
            if (e instanceof MsalUiRequiredException) {
                // Retry the request interactively, passing in any claims challenge...
            }
        }
    }
} else {
    // ...
}

// Don't forget to close your connection
```

## [MSAL-ObjC](#tab/ObjC)
以下のコード スニペットでは、トークンをサイレントで取得し、リソース プロバイダーに対する HTTP 呼び出しを行った後、CAE ケースを処理するフローについて説明します。 サイレント呼び出しが要求で失敗した場合は、追加の対話呼び出しが必要になる場合があります。

#### CP1 クライアント機能のサポートを宣言する

アプリケーション構成内では、`CP1` クライアント機能を含めることで、アプリケーションが CAE をサポートすることを宣言する必要があります。 これは、`clientCapabilities` プロパティを使用することで指定します。

```objc
let clientConfigurations = MSALPublicClientApplicationConfig(clientId: "contoso-app-ABCDE-12345",
                                                            redirectUri: "msauth.com.contoso.appbundle://auth",
                                                            authority: try MSALAuthority(url: URL(string: "https://login.microsoftonline.com/organizations")!))
clientConfigurations.clientApplicationCapabilities = ["CP1"]
let applicationContext = try MSALPublicClientApplication(configuration: clientConfigurations)
```

要求チャレンジを解析するためのヘルパー関数を実装します。

```objc
func parsewwwAuthenticateHeader(headers:Dictionary<AnyHashable, Any>) -> String? {
    // !! This is a sample code and is not validated, please provide your own implementation or fully test the sample code provided here.
    // Can also refer here for our internal implementation: https://github.com/AzureAD/microsoft-authentication-library-common-for-objc/blob/dev/IdentityCore/src/webview/embeddedWebview/challangeHandlers/MSIDPKeyAuthHandler.m#L112
    guard let wwwAuthenticateHeader = headers["WWW-Authenticate"] as? String else {
        // did not find the header, handle gracefully
        return nil
    }
    
    var parameters = [String: String]()
    // regex mapping
    let regex = try! NSRegularExpression(pattern: #"(\w+)="([^"]*)""#)
    let matches = regex.matches(in: wwwAuthenticateHeader, range: NSRange(wwwAuthenticateHeader.startIndex..., in: wwwAuthenticateHeader))
    
    for match in matches {
        if let keyRange = Range(match.range(at: 1), in: wwwAuthenticateHeader),
           let valueRange = Range(match.range(at: 2), in: wwwAuthenticateHeader) {
            let key = String(wwwAuthenticateHeader[keyRange])
            let value = String(wwwAuthenticateHeader[valueRange])
            parameters[key] = value
        }
    }
    
    guard let jsonData = try? JSONSerialization.data(withJSONObject: parameters, options: .prettyPrinted) else {
        // cannot convert params into json date, end gracefully
        return nil
    }
    return String(data: jsonData, encoding: .utf8)
}
```

401 / 要求チャレンジをキャッチして解析します。

```objc
let response = .... // HTTPURLResponse object from 401'd service response

switch response.statusCode {
case 200:
    // ...succeeded!
    break
case 401:
    let headers = response.allHeaderFields

    // Parse header fields
    guard let wwwAuthenticateHeaderString = self.parsewwwAuthenticateHeader(headers: headers) else {
        // 3.7 no valid wwwAuthenticateHeaderString is returned from header, end gracefully
        return
    }
    
    let claimsRequest = MSALClaimsRequest(jsonString: wwwAuthenticateHeaderString, error: nil)
    // Create claims request
    let parameters = MSALSilentTokenParameters(scopes: "Enter_the_Protected_API_Scopes_Here", account: account)
    parameters.claimsRequest = claimsRequest
    // Acquire token silently again with the claims challenge
    applicationContext.acquireTokenSilent(with: parameters) { (result, error) in
        
        if let error = error {
            // error happened end flow gracefully, and handle error. (e.g. interaction required)
            return
        }
        
        guard let result = result else {
            
            // no result end flow gracefully
            return
        }                    
        // Success - You got a token!
    }
    
    break
default:
    break
}
```

## [MSAL-Go](#tab/Go)
これらの条件が満たされると、アプリは API 応答ヘッダーから次のように要求チャレンジを抽出できます。

クライアント機能をアドバタイズします。

```Go
client, err := New("client-id", WithAuthority(authority), WithClientCapabilities([]string{"cp1"}))
```

`WWW-Authenticate` ヘッダーを解析し、結果のチャレンジを MSAL-Go に渡します。

```Go
// No snippet provided at this time
```

要求チャレンジを使用してサイレントでのトークンの取得を試みます。

```Go
var ar AuthResult;
ar, err := client.AcquireTokenSilent(ctx, tokenScope, public.WithClaims(claims))
```

---

ユーザーをサインインさせてから、Azure portal を使用してユーザーのセッションを取り消すことで、アプリケーションをテストできます。 CAE 対応の API が次にアプリで呼び出されたとき、ユーザーは再認証を行うように求められます。

### コード サンプル

- [ユーザーをサインインさせ、Microsoft Graph を呼び出すことを Angular シングルページ アプリケーションで可能にする](https://github.com/Azure-Samples/ms-identity-docs-code-javascript/tree/main/angular-spa)
- [ユーザーをサインインさせ、Microsoft Graph を呼び出すことを React シングルページ アプリケーションで可能にする](https://github.com/Azure-Samples/ms-identity-javascript-react-tutorial/tree/main/2-Authorization-I/1-call-graph)
- [ユーザーをサインインさせ、Microsoft Graph を呼び出すことを ASP.NET Core Web アプリで可能にする](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/tree/master/2-WebApp-graph-user/2-1-Call-MSGraph)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/app-sign-in-flow"} -->
## Microsoft ID プラットフォームを使用したアプリのサインイン フロー - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/app-sign-in-flow
- Service: identity-platform
- Article date: 2023-08-11
- Summary: Microsoft ID プラットフォームでの Web、デスクトップ、およびモバイル アプリのサインイン フローについて説明します。

このトピックでは、Microsoft ID プラットフォームを使用した Web アプリ、デスクトップ アプリ、およびモバイル アプリの基本的なサインイン フローについて説明します。 Microsoft ID プラットフォームでサポートされるサインイン シナリオの詳細については、[認証フローとアプリ シナリオ](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios)に関する記事を参照してください。

### Web アプリのサインイン フロー

ユーザーがブラウザーで Web アプリに移動すると、次のことが起こります。

- Web アプリで、ユーザーが認証されているかどうかが判断されます。
- ユーザーが認証されていない場合は、ユーザーをサインインさせるように Web アプリから Microsoft Entra ID に委任されます。 そのサインインは組織のポリシーに準拠します。したがって、ユーザーに資格情報を入力するように求めることもあれば、[多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks) (2 要素認証や 2FA と呼ばれることがあります) を使用することも、パスワードをまったく使用しない (Windows Hello を使用するなど) 場合もあります。
- ユーザーは、クライアント アプリが必要とするアクセスに同意するように求められます。 これは、ユーザーが同意したアクセスを表すトークンを Microsoft ID プラットフォームで配信できるように、クライアント アプリを Microsoft Entra ID に登録する必要があるためです。

ユーザーが正常に認証されると、次のことが起こります。

- Microsoft ID プラットフォームから、Web アプリにトークンが送信されます。
- Cookie が保存され、Microsoft Entra のドメインに関連付けられ、ブラウザーの cookie jar にユーザーの ID が含まれます。 アプリが次にブラウザーを使用して Microsoft ID プラットフォーム承認エンドポイントに移動すると、ユーザーが再度サインインする必要がないように、ブラウザーによって Cookie が表示されます。 これも SSO の実現方法です。 クッキーはMicrosoft Entra ID によって生成され、Microsoft Entra ID でのみ理解できます。
- その後、Web アプリにより、トークンが検証されます。 検証が成功した場合、Web アプリで、保護されたページが表示され、セッション Cookie がブラウザーの cookie jar に保存されます。 ユーザーが別のページに移動すると、Web アプリでは、そのユーザーがセッション Cookie に基づいて認証されていることを認識します。

次のシーケンス図は、この相互作用をまとめたものです。

[Image: Web アプリの認証プロセス]

#### Web アプリで、ユーザーが認証されているかどうかが判断されるしくみ

Web アプリの開発者は、すべてのページまたは特定のページのみで認証を必要とするかどうかを指定できます。 たとえば、ASP.NET/ASP.NET Core では、`[Authorize]` 属性をコントローラー アクションに追加してこれを行います。

この属性により、ASP.NET で、ユーザーの ID が含まれるセッション Cookie の存在が確認されます。 Cookie が存在しない場合、ASP.NET により、指定された ID プロバイダーに認証がリダイレクトされます。 ID プロバイダーが Microsoft Entra ID 場合、Web アプリにより、`https://login.microsoftonline.com` に認証がリダイレクトされ、サインイン ダイアログが表示されます。

#### Web アプリでサインインが Microsoft ID プラットフォームに委任され、トークンが取得されるしくみ

ユーザー認証は、ブラウザーを介して行われます。 OpenID プロトコルで、標準の HTTP プロトコル メッセージが使用されます。

- Web アプリでは、Microsoft ID プラットフォームを使用するために HTTP 302 (リダイレクト) がブラウザーに送信されます。
- ユーザーが認証されると、Microsoft ID プラットフォームでは、ブラウザーからのリダイレクトを使用して Web アプリにトークンが送信されます。
- リダイレクトは、リダイレクト URI の形式で Web アプリから提供されます。 このリダイレクト URI は、Microsoft Entra アプリケーション オブジェクトに登録されます。 アプリケーションは複数の URL でデプロイされる可能性があるため、リダイレクト URI は複数存在する場合があります。 そのため、Web アプリで、使用するリダイレクト URI も指定する必要があります。
- Microsoft Entra ID では、Web アプリから送信されるリダイレクト URI が、アプリの登録されたリダイレクト URI のいずれかであることを確認します。

### デスクトップ アプリおよびモバイル アプリのサインイン フロー

上述したフローは、デスクトップ アプリケーションとモバイル アプリケーションに適用されますが、若干の違いがあります。

デスクトップ アプリケーションとモバイル アプリケーションでは、認証のために、埋め込み Web コントロールまたはシステム ブラウザーを使用できます。 次の図は、デスクトップ アプリまたはモバイル アプリで Microsoft 認証ライブラリ (MSAL) を使用してアクセス トークンを取得し、Web API を呼び出す方法を示しています。

[Image: デスクトップ アプリのしくみ]

MSAL では、ブラウザーを使用してトークンを取得します。 Web アプリと同様に、認証は Microsoft ID プラットフォームに委任されます。

Microsoft Entra ID は Web アプリの場合と同じ ID Cookie をブラウザーに保存するため、ネイティブ アプリまたはモバイル アプリでシステム ブラウザーを使用する場合は、対応する Web アプリを使用してすぐに SSO を取得します。

既定では、MSAL ではシステム ブラウザーが使用されます。 埋め込みコントロールを使用して、より統合されたユーザー エクスペリエンスを提供する .NET Framework デスクトップ アプリケーションは、例外となります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/apple-sso-plugin"} -->
## Apple デバイス用の Microsoft Enterprise SSO プラグイン - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/apple-sso-plugin
- Service: identity-platform
- Article date: 2025-01-28
- Summary: iOS、iPadOS を使用する Apple デバイスと、macOS デバイスに対する Microsoft Entra SSO プラグインについて説明します。

**Apple デバイス用の Microsoft Enterprise SSO プラグイン**は、Apple の[エンタープライズ シングル サインオン](https://developer.apple.com/documentation/authenticationservices)機能をサポートするすべてのアプリケーションで、macOS、iOS、iPadOS 上の Microsoft Entra アカウントに対するシングル サインオン (SSO) を提供します。 このプラグインにより、業務に必要だが、最新の ID ライブラリやプロトコルはまだサポートしていない古いアプリケーションにも SSO が提供されます。 Microsoft は Apple と密接に連携してこのプラグインを開発し、アプリケーションの使いやすさを向上させ、利用可能な最高の保護を提供しています。

Enterprise SSO プラグインは現在、次のアプリの組み込み機能です。

- [Microsoft Authenticator](https://support.microsoft.com/account-billing/how-to-use-the-microsoft-authenticator-app-9783c865-0308-42fb-a519-8cf666fe0acc): iOS、iPadOS
- Microsoft Intune [ポータル サイト](https://learn.microsoft.com/ja-jp/mem/intune/apps/apps-company-portal-macos): macOS

### Features

Apple デバイス用の Microsoft Enterprise SSO プラグインには、次のような利点があります。

- Apple のエンタープライズ SSO 機能をサポートするすべてのアプリケーションで、Microsoft Entra アカウントに対する SSO を提供します。
- すべてのモバイル デバイス管理 (MDM) ソリューションで有効にすることができ、デバイスとユーザーの両方の登録でサポートされます。
- Microsoft Authentication Library (MSAL) をまだ使用していないアプリケーションにまで SSO を拡張します。
- OAuth 2、OpenID Connect、SAML を使用するアプリケーションに SSO を拡張します。
- MSAL とネイティブに統合されるため、Microsoft Enterprise SSO プラグインが有効になっている場合にエンド ユーザーにスムーズなネイティブ エクスペリエンスを提供します。

### Requirements

Apple デバイス用の Microsoft Enterprise SSO プラグインを使用するには:

- デバイスは、Apple デバイス用の Microsoft Enterprise SSO プラグインを備えたアプリを *サポート*し、インストールされている必要があります。
    - iOS 13.0 以降: [Microsoft Authenticator アプリ](https://support.microsoft.com/account-billing/how-to-use-the-microsoft-authenticator-app-9783c865-0308-42fb-a519-8cf666fe0acc)
    - iPadOS 13.0 以降: [Microsoft Authenticator アプリ](https://support.microsoft.com/account-billing/how-to-use-the-microsoft-authenticator-app-9783c865-0308-42fb-a519-8cf666fe0acc)
    - macOS 10.15 以降: [Intune ポータル サイト アプリ](https://learn.microsoft.com/ja-jp/mem/intune/user-help/enroll-your-device-in-intune-macos-cp)
- Microsoft Intune を使用するなどして、デバイスが *MDM に登録*されている必要があります。
- 構成を*デバイスにプッシュ*して、Enterprise SSO プラグインを有効にする必要があります。 このセキュリティ制約は Apple の要件です。
- Apple デバイスは、ID プロバイダーの URL と独自の URL の両方にアクセスできるようにする必要があります。 詳細については、「 [エンタープライズ ネットワークでの Apple 製品の使用」を](https://support.apple.com/101555)参照してください。

SSO プラグインが 2022 以降にリリースされ、プラットフォーム SSO を対象としていないオペレーティング システムのバージョンで機能するために許可する必要がある URL の最小セットは次のとおりです (最新のオペレーティング システム バージョンでは、Apple はその CDN に完全に依存しています)。

- `app-site-association.cdn-apple.com`
- `app-site-association.networking.apple`
- `config.edge.skype.com` - 実験構成サービス (ECS) との通信を維持することで、Microsoft が重大なバグにタイムリーに対応できるようになります。

SSO プラグインがプラットフォーム SSO 対象デバイスまたは 2022 より前にリリースされたオペレーティング システム バージョンで機能するために許可する必要がある URL の最小セット:

- `app-site-association.cdn-apple.com`
- `app-site-association.networking.apple`
- `login.microsoftonline.com`
- `login.microsoft.com`
- `sts.windows.net`
- `login.partner.microsoftonline.cn`(\*\*)
- `login.chinacloudapi.cn`(\*\*)
- `login.microsoftonline.us`(\*\*)
- `login-us.microsoftonline.com`(\*\*)
- `config.edge.skype.com`(\*\*\*)

( \* )Microsoft ドメインの許可は、2022 年より前にリリースされたオペレーティング システムのバージョンでのみ必要です。 最新のオペレーティング システム バージョンでは、Apple は CDN に完全に依存しています。 ( \*\* ) ソブリンクラウドドメインに依存している場合にのみ、それらを許可する必要があります。 ( \*\*\* )実験構成サービス (ECS) との通信を維持することで、Microsoft が重大なバグにタイムリーに対応できるようになります。

**デバイス登録フローで許可する必要がある URL**

[ここに](https://learn.microsoft.com/ja-jp/entra/identity/devices/plan-device-deployment#network-requirements-for-device-registration-with-microsoft-entra)記載されている URL へのトラフィックが既定で許可され、TLS インターセプトまたは検査から明示的に除外されていることを確認します。 これは、正常に完了するために TLS チャレンジに依存する登録フローにとって重要です。

Important

**注: 登録フローで使用される TLS エンドポイントに対する最新の更新が行われています。 中断を回避するために、環境の許可リストに最新の URL 要件が反映されていることを確認してください。**

Microsoft Enterprise SSO プラグインは、Apple の [Enterprise SSO](https://developer.apple.com/documentation/authenticationservices) フレームワークに依存しています。 Apple の Enterprise SSO フレームワークを使用すると、[Associated Domains](https://developer.apple.com/documentation/xcode/supporting-associated-domains) と呼ばれるテクノロジを利用して、承認された SSO プラグインのみが各 ID プロバイダーで機能できるようになります。 SSO プラグインの ID を確認するために、各 Apple デバイスは ID プロバイダーが所有するエンドポイントにネットワーク要求を送信し、承認された SSO プラグインに関する情報を読み取ります。Apple では、ID プロバイダーに直接アクセスするだけでなく、この情報に対する別のキャッシュも実装しています。

Warning

データ損失防止やテナントの制限などのシナリオで SSL トラフィックを傍受するプロキシ サーバーを組織で使用している場合、それらの URL へのトラフィックが TLS の中断と検査から除外されていることを確認してください。 これらの URL が除外されないと、クライアント証明書の認証に干渉し、デバイス登録とデバイスベースの条件付きアクセスに問題が発生する可能性があります。 SSO プラグインは、Apple CDN ドメインをインターセプトから完全に除外しないと安定して機能せず、そのようにするまで断続的に問題が発生します。 組織で 2022 年より後にリリースされた OS バージョンを使用している場合、MICROSOFT ログイン URL を TLS 間の検査から除外する必要はありません。 テナント制限機能を使用しているお客様は、Microsoft ログイン URL で TLS 検査を行い、要求に必要なヘッダーを追加できます。

Note

企業プロキシを使用してテナント制限が展開されている場合、プラットフォーム SSO は Microsoft Entra ID テナント制限 v2 機能と互換性がありません。 代替オプションが [TRv2 の既知の制限事項](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-restrictions-v2#known-limitation)に記載されている

これらの URL が組織でブロックされている場合、ユーザーに対して `1012 NSURLErrorDomain error`、`1000 com.apple.AuthenticationServices.AuthorizationError` や `1001 Unexpected` などのエラーが表示される場合があります。

許可する必要があるその他の Apple URL については、サポート記事「[エンタープライズ ネットワークで Apple 製品を使用する](https://support.apple.com/HT210060)」を参照してください。

#### iOS の要件

- iOS 13.0 以降がデバイスにインストールされている必要があります。
- Apple デバイス用の Microsoft Enterprise SSO プラグインを提供する Microsoft アプリケーションが、デバイスにインストールされている必要があります。 このアプリは、[Microsoft Authenticator アプリ](https://support.microsoft.com/account-billing/how-to-use-the-microsoft-authenticator-app-9783c865-0308-42fb-a519-8cf666fe0acc)です。

#### macOS の要件

- macOS 10.15 以降がデバイスにインストールされている必要があります。
- Apple デバイス用の Microsoft Enterprise SSO プラグインを提供する Microsoft アプリケーションが、デバイスにインストールされている必要があります。 このアプリは、[Intune ポータル サイト アプリ](https://learn.microsoft.com/ja-jp/mem/intune/user-help/enroll-your-device-in-intune-macos-cp)です。

### SSO プラグインの有効化

MDM を使用して SSO プラグインを有効にするには、次の情報を使用します。

#### Microsoft Intune の構成

MDM サービスとして Microsoft Intune を使用する場合は、組み込みの構成プロファイル設定を使用して、Microsoft Enterprise SSO プラグインを有効にすることができます。

1. 構成プロファイルの [SSO アプリ プラグイン](https://learn.microsoft.com/ja-jp/mem/intune/configuration/use-enterprise-sso-plug-in-ios-ipados-with-intune)の設定を構成します。
2. プロファイルがまだ割り当てられていない場合、[プロファイルをユーザーまたはデバイス グループに割り当てます](https://learn.microsoft.com/ja-jp/mem/intune/configuration/device-profile-assign)。

SSO プラグインを有効にするプロファイル設定は、各デバイスが次回 Intune でチェックインするときに、グループのデバイスに自動的に適用されます。

#### 他の MDM サービスの手動構成

MDM に Intune を使用しない場合は、Apple デバイス用に拡張可能なシングル サインオン プロファイル ペイロードを構成できます。 Microsoft Enterprise SSO プラグインとその構成オプションを構成するには、次のパラメーターを使用します。

iOS の設定:

- **拡張機能 ID**: `com.microsoft.azureauthenticator.ssoextension`
- **チーム ID**: iOS ではこのフィールドは不要です。

macOS の設定:

- **拡張機能 ID**: `com.microsoft.CompanyPortalMac.ssoextension`
- **チーム ID**: `UBF8T346G9`

一般的な設定:

- **型**: リダイレクト
    - `https://login.microsoftonline.com`
    - `https://login.microsoft.com`
    - `https://sts.windows.net`
    - `https://login.partner.microsoftonline.cn`
    - `https://login.chinacloudapi.cn`
    - `https://login.microsoftonline.us`
    - `https://login-us.microsoftonline.com`

#### デプロイ ガイド

選択した MDM ソリューションを使用して Microsoft Enterprise SSO プラグインを有効にするには、次のデプロイ ガイドを使用します。

##### Intune:

- [iOS ガイド](https://learn.microsoft.com/ja-jp/mem/intune/configuration/use-enterprise-sso-plug-in-ios-ipados-with-intune?tabs=prereq-intune%2Ccreate-profile-intune)
- [macOS ガイド](https://learn.microsoft.com/ja-jp/mem/intune/configuration/use-enterprise-sso-plug-in-macos-with-intune?tabs=prereq-intune%2Ccreate-profile-intune)

##### Jamf Pro:

- [iOS ガイド](https://learn.microsoft.com/ja-jp/mem/intune/configuration/use-enterprise-sso-plug-in-ios-ipados-with-intune?tabs=prereq-jamf-pro%2Ccreate-profile-jamf-pro)
- [macOS ガイド](https://learn.microsoft.com/ja-jp/mem/intune/configuration/use-enterprise-sso-plug-in-macos-with-intune?tabs=prereq-jamf-pro%2Ccreate-profile-jamf-pro)

##### その他の MDM:

- [iOS ガイド](https://learn.microsoft.com/ja-jp/mem/intune/configuration/use-enterprise-sso-plug-in-ios-ipados-with-intune?tabs=prereq-other-mdm%2Ccreate-profile-other-mdm)
- [macOS ガイド](https://learn.microsoft.com/ja-jp/mem/intune/configuration/use-enterprise-sso-plug-in-macos-with-intune?tabs=prereq-other-mdm%2Ccreate-profile-other-mdm)

#### その他の構成オプション

構成オプションをさらに追加して、SSO 機能を他のアプリに拡張することができます。

##### MSAL を使用しないアプリで SSO を有効にする

SSO プラグインを使用すると、Microsoft 認証ライブラリ (MSAL) などの Microsoft SDK を使用して開発されていないアプリケーションでも、SSO に参加させることができます。

SSO プラグインは、次の条件を満たすデバイスによって自動的にインストールされます。

- Authenticator アプリ (iOS、iPadOS の場合) または Intune ポータル サイト アプリ (macOS の場合) がダウンロード済みである。
- デバイスが組織に MDM 登録されている。

組織では、多要素認証、パスワードレス認証、条件付きアクセスなどのシナリオで Authenticator アプリを使用している可能性があります。 MDM プロバイダーを使用して、アプリケーション用の SSO プラグインを有効にすることができます。 Microsoft では、プラグインの構成を Microsoft Intune を使用して簡単にできるようにしました。 許可リストは、SSO プラグインを使用するようにこれらのアプリケーションを構成するために使用されます。

Important

Microsoft Enterprise SSO プラグインでは、ネイティブの Apple ネットワーク テクノロジまたは Web ビューを使用するアプリのみをサポートしています。 独自のネットワーク レイヤー実装が組み込まれているアプリケーションはサポートしていません。

MSAL を使用しないアプリ用に Microsoft Enterprise SSO プラグインを構成するには、次のパラメーターを使用します。

Important

Microsoft 認証ライブラリを使用するアプリをこの許可リストに追加する必要はありません。 これらのアプリは既定で SSO に参加します。 Microsoft で構築されたほとんどのアプリでは、Microsoft Authentication Library を使用します。

##### すべてのマネージド アプリに対して SSO を有効にする

- **キー**: `Enable_SSO_On_All_ManagedApps`
- **種類**: `Integer`
- **値**: 1 または 0。 既定では、この値は 0 に設定されます。

このフラグがオンの場合 (その値は `1` に設定されます)、`AppBlockList` に含まれていないすべての MDM マネージド アプリが SSO に参加する可能性があります。

##### SSO を特定のアプリで有効にする

- **キー**: `AppAllowList`
- **種類**: `String`
- **値**: SSO への参加が許可されているアプリケーションのアプリケーション バンドル ID のコンマ区切りの一覧。
- **例**: `com.contoso.workapp, com.contoso.travelapp`

Note

Safari と Safari View Service は、既定で SSO に参加できます。 AppBlockList に Safari と Safari View Service のバンドル ID を追加することで、SSO に参加"*しない*"構成を行えます。 iOS バンドル ID: [com.apple.mobilesafari、com.apple.SafariViewService] macOS バンドル ID: [com.apple.Safari]

##### SSO を特定のバンドル ID プレフィックスを持つすべてのアプリに対して有効にする

- **キー**: `AppPrefixAllowList`
- **種類**: `String`
- **値**: SSO への参加が許可されているアプリケーションのアプリケーション バンドル ID プレフィックスのコンマ区切りの一覧です。 このパラメーターによって、特定のプレフィックスで始まるすべてのアプリを SSO に参加させることができます。 iOS の場合、既定値は `com.apple.` に設定され、すべての Apple アプリの SSO が有効になります。 macOS の場合、既定値は `com.apple.` と `com.microsoft.` に設定され、すべての Apple と Microsoft アプリの SSO が有効になります。 管理者は、既定値をオーバーライドするか、 にアプリを `AppBlockList` 追加して、SSO に参加できないようにすることができます。
- **例**: `com.contoso., com.fabrikam.`

##### SSO を特定のアプリで無効にする

- **キー**: `AppBlockList`
- **種類**: `String`
- **値**: SSO への参加が許可されていないアプリケーションのアプリケーション バンドル ID のコンマ区切りの一覧。
- **例**: `com.contoso.studyapp, com.contoso.travelapp`

Safari または Safari View Service の SSO を"*無効*"にするには、バンドル ID を `AppBlockList` に追加して明示的に行う必要があります。

- iOS: `com.apple.mobilesafari`、`com.apple.SafariViewService`
- Macos： `com.apple.Safari`

Note

この設定を使用して Microsoft 認証ライブラリを使用するアプリでは、SSO を無効にすることはできません。

##### 特定のアプリケーションに対して Cookie を使用して SSO を有効にする

高度なネットワーク設定を持つ一部の iOS アプリでは、SSO が有効になっていると予期しない問題が発生するおそれがあります。 たとえば、ネットワーク要求が取り消されたか、中断されたことを示すエラーが表示される場合があります。

ユーザーがアプリケーションへサインインできず、他の設定からそれを有効にした後でも問題がある場合は、それを `AppCookieSSOAllowList` に追加して問題を解決してみてください。

Note

Cookie メカニズムを介した SSO の使用には、厳格な制限があります。 たとえば、Microsoft Entra ID 条件付きアクセス ポリシーとは互換性がありません。また、1 つのアカウントのみがサポートされます。 通常の SSO と互換性がないと判断された一連の限られたアプリケーションに対して、Microsoft のエンジニアリングまたはサポート チームが明示的に推奨しない限り、この機能を使用しないでください。

- **キー**: `AppCookieSSOAllowList`
- **種類**: `String`
- **値**: SSO への参加が許可されているアプリケーションのアプリケーション バンドル ID プレフィックスのコンマ区切りの一覧です。 一覧に含まれるプレフィックスで始まるすべてのアプリが、SSO への参加を許可されます。
- **例**: `com.contoso.myapp1, com.fabrikam.myapp2`

**その他の要件**: `AppCookieSSOAllowList`を使用してアプリケーションの SSO を有効にするには、バンドル ID プレフィックス `AppPrefixAllowList` も追加する必要があります。

この構成は、予期しないサインイン エラーが発生したアプリケーションに対してのみ試してください。 このキーは、iOS アプリにのみ使用され、macOS アプリでは使用されません。

##### キーの概要

Note

このセクションで説明するキーは、Microsoft 認証ライブラリを使用していないアプリにのみ適用されます。

| Key | タイプ | Value |
| --- | --- | --- |
| `Enable_SSO_On_All_ManagedApps` | Integer | `1` はすべてのマネージド アプリで SSO を有効にします。`0` はすべてのマネージド アプリで SSO を無効にします。 |
| `AppAllowList` | String*(コンマ区切りリスト)* | SSO に参加することが許可されているアプリケーションのバンドル ID。 |
| `AppBlockList` | String*(コンマ区切りリスト)* | SSO に参加することが許可されていないアプリケーションのバンドル ID。 |
| `AppPrefixAllowList` | String*(コンマ区切りリスト)* | SSO に参加することが許可されているアプリケーションのバンドル ID プレフィックス。 iOS の場合、既定値は `com.apple.` に設定され、すべての Apple アプリの SSO が有効になります。 macOS の場合、既定値は `com.apple.` と `com.microsoft.` に設定され、すべての Apple と Microsoft アプリの SSO が有効になります。 開発者、顧客または管理者は、既定値をオーバーライドするか、 にアプリを `AppBlockList` 追加して、SSO に参加できないようにすることができます。 |
| `AppCookieSSOAllowList` | String*(コンマ区切りリスト)* | SSO に参加することが許可されているが、特別なネットワーク設定を使用し、他の設定を使用した SSO に問題があるアプリケーションのバンドル ID プレフィックス。 `AppCookieSSOAllowList` に追加するアプリは、`AppPrefixAllowList` にも追加する必要があります。 このキーは、iOS アプリにのみ使用され、macOS アプリには使用されないことに注意してください。 |

##### 一般的なシナリオの設定

- *シナリオ*: SSO をほとんどの管理対象アプリケーションで有効にしたいが、すべてではない。

    | Key | Value |
    | --- | --- |
    | `Enable_SSO_On_All_ManagedApps` | `1` |
    | `AppBlockList` | SSO に参加できないようにしたいアプリのバンドル ID (コンマ区切りリスト)。 |
- *シナリオ* SSO を Safari で無効にしたい (既定では有効) が、SSO をすべてのマネージド アプリで有効にしたい。

    | Key | Value |
    | --- | --- |
    | `Enable_SSO_On_All_ManagedApps` | `1` |
    | `AppBlockList` | SSO に参加できないようにしたい Safari アプリのバンドル ID (コンマ区切りリスト)。<br>    - iOS の場合: `com.apple.mobilesafari`、`com.apple.SafariViewService`<br>    - macOS の場合: `com.apple.Safari` |
- *シナリオ*: SSO をすべてのマネージド アプリといくつかの非マネージド アプリで有効にしたいが、SSO を他のいくつかのアプリで無効にしたい。

    | Key | Value |
    | --- | --- |
    | `Enable_SSO_On_All_ManagedApps` | `1` |
    | `AppAllowList` | SSO の場合に参加できるようにしたいアプリのバンドル ID (コンマ区切りリスト)。 |
    | `AppBlockList` | SSO に参加できないようにしたいアプリのバンドル ID (コンマ区切りリスト)。 |

###### iOS デバイスでのアプリ バンドル ID の確認

Apple では、App Store からバンドル ID を簡単に取得する方法は提供していません。 SSO に使用するアプリのバンドル ID を取得するには、ベンダーまたはアプリ開発者に問い合わせるのが最も簡単です。 この選択肢が使用できない場合、MDM 構成を使用してバンドル ID を確認できます。

1. MDM 構成で次のフラグを一時的に有効にします。

    - **キー**: `admin_debug_mode_enabled`
    - **種類**: `Integer`
    - **値**: 1 または 0
2. このフラグがオンであるときに、バンドル ID を知りたいデバイス上の iOS アプリにサインインします。
3. Authenticator アプリで、**[ヘルプ]**&gt;**[ログの送信]**&gt;**[ログの表示]** を選択します。
4. ログ ファイルで、次の行を探します: `[ADMIN MODE] SSO extension has captured following app bundle identifiers`。 この行により、SSO 拡張機能から認識可能なすべてのアプリケーション バンドル ID が得られます。

これらのバンドル ID を使用して、アプリの SSO を構成します。 完了したら、管理者モードを無効にします。

##### MSAL を使用していないアプリケーションおよび Safari ブラウザーからユーザーがサインインできるようにする

既定では、Microsoft Enterprise SSO プラグインは、新しいトークンの取得中に MSAL を使用する別のアプリによって呼び出されたときに、共有資格情報を取得します。 Microsoft Enterprise SSO プラグインは、構成によっては MSAL を使用しないアプリによって呼び出されたときにも共有資格情報を取得できます。

`browser_sso_interaction_enabled` フラグを有効にすると、MSAL を使用していないアプリで、初期ブートストラップを実行して共有資格情報を取得できるようになります。 Safari ブラウザーでも、初期ブートストラップを実行して共有資格情報を取得できるようになります。

Microsoft Enterprise SSO プラグインにまだ共有資格情報がない場合、Safari ブラウザー、ASWebAuthenticationSession、SafariViewController、または別の許可されたネイティブ アプリケーション内の Microsoft Entra URL からサインインが要求されると、資格情報の取得が試行されます。

フラグを有効にするには、次のパラメーターを使用します。

- **キー**: `browser_sso_interaction_enabled`
- **種類**: `Integer`
- **値**: 1 または 0。 既定では、この値が 1 に設定されています。

Microsoft Enterprise SSO プラグインで提供されるエクスペリエンスがすべてのアプリで一貫性を持つように、iOS と macOS の両方にこの設定が必要です。 この設定は既定で有効になっており、エンド ユーザーが自分の資格情報でサインインできない場合にのみ無効にしてください。

##### OAuth 2 アプリケーションのプロンプトを無効にする

Microsoft Enterprise SSO プラグインがデバイス上の他のアプリケーションに対して機能している場合でも、アプリケーションからユーザーにサインインを求めるメッセージが表示される場合、アプリはプロトコル層で SSO をバイパスしている可能性があります。 このようなアプリケーションでは共有資格情報も無視されます。このプラグインでは、許可されたアプリケーションによって行われたネットワーク要求に資格情報を追加することで SSO が提供されます。

これらのパラメーターは、ネイティブアプリケーションと Web アプリケーションがプロトコル層で SSO をバイパスし、ユーザーにサインイン プロンプトを表示するように SSO 拡張機能を使用しないかどうかを指定します。

デバイス上のすべてのアプリで一貫した SSO エクスペリエンスを得られるように、MSAL を使用していないアプリでこれらの設定のいずれかを有効にすることをお勧めします。 この設定は、ユーザーに予期しないプロンプトが表示される場合にのみ、MSAL を使用するアプリで有効にしてください。

###### Microsoft Authentication Library を使用しないアプリ:

アプリ プロンプトを無効にして、アカウント ピッカーを表示します。

- **キー**: `disable_explicit_app_prompt`
- **種類**: `Integer`
- **値**: 1 または 0。 この値は既定で 1 に設定され、この既定の設定ではプロンプトが減ります。

アプリ プロンプトを無効にし、一致する SSO アカウントの一覧からアカウントを自動的に選択します。

- **キー**: `disable_explicit_app_prompt_and_autologin`
- **種類**: `Integer`
- **値**: 1 または 0。 既定では、この値は 0 に設定されます。

###### Microsoft Authentication Library を使用するアプリ:

[アプリ保護ポリシー](https://learn.microsoft.com/ja-jp/mem/intune/apps/app-protection-policy)が使用されている場合、次の設定はお勧めしません。

アプリ プロンプトを無効にして、アカウント ピッカーを表示します。

- **キー**: `disable_explicit_native_app_prompt`
- **種類**: `Integer`
- **値**: 1 または 0。 既定では、この値は 0 に設定されます。

アプリ プロンプトを無効にし、一致する SSO アカウントの一覧からアカウントを自動的に選択します。

- **キー**: `disable_explicit_native_app_prompt_and_autologin`
- **種類**: `Integer`
- **値**: 1 または 0。 既定では、この値は 0 に設定されます。

##### 予期しない SAML アプリケーション プロンプト

Microsoft Enterprise SSO プラグインがデバイス上の他のアプリケーションに対して機能している場合でも、アプリケーションからユーザーにサインインを求めるメッセージが表示される場合、アプリはプロトコル層で SSO をバイパスしている可能性があります。 アプリケーションで SAML プロトコルが使用されている場合は、Microsoft Enterprise SSO プラグインを使ってアプリで SSO を実行できません。 アプリケーション ベンダーは、この動作に関する通知を受けて、SSO をバイパスしないようアプリに変更を加える必要があります。

##### MSAL 対応アプリケーションの iOS のエクスペリエンスを変更する

MSAL を使用するアプリでは常に、対話型要求で SSO 拡張機能をネイティブに呼び出します。 iOS デバイスによっては、この動作が望ましくない場合があります。 具体的には、ユーザーが Microsoft Authenticator アプリ内で多要素認証も完了する必要がある場合、そのアプリへの対話型リダイレクトの方が、より良いユーザー エクスペリエンスが得られる可能性があります。

この動作は、`disable_inapp_sso_signin` フラグを使用して構成できます。 このフラグが有効になっている場合、MSAL を使用するアプリは、すべての対話型要求で Microsoft Authenticator アプリにリダイレクトされます。 このフラグは、これらのアプリからのサイレント トークン要求、MSAL を使用しないアプリの動作、または macOS アプリには影響しません。 このフラグは既定で無効になっています。

- **キー**: `disable_inapp_sso_signin`
- **種類**: `Integer`
- **値**: 1 または 0。 既定では、この値は 0 に設定されます。

##### Microsoft Entra デバイス登録を構成する

Intune マネージド デバイスの場合、Microsoft Enterprise SSO プラグインを使用すると、ユーザーがリソースにアクセスしようとしたときに Microsoft Entra デバイスの登録を実行できます。 こうすると、より合理化されたエンド ユーザー エクスペリエンスが実現します。

Microsoft Intune を使用して iOS/iPadOS での Just-In Time Registration を有効にするには、次の構成を使用します。

- **キー**: `device_registration`
- **種類**: `String`
- **値**: {{DEVICEREGISTRATION}}

Just In Time Registration の詳細については、[こちら](https://techcommunity.microsoft.com/t5/intune-customer-success/just-in-time-registration-for-ios-ipados-with-microsoft-intune/ba-p/3660843)を参照してください。

##### 条件付きアクセス ポリシーとパスワードの変更

Apple デバイス用の Microsoft Enterprise SSO プラグインは、さまざまな [Microsoft Entra 条件付きアクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)およびパスワード変更イベントと互換性があります。 互換性を実現するには、`browser_sso_interaction_enabled` を有効にする必要があります。

互換性のあるイベントとポリシーについては、次のセクションで説明します。

###### パスワードの変更とトークンの失効

ユーザーがパスワードをリセットすると、その前に発行されたすべてのトークンが取り消されます。 ユーザーがパスワード リセット イベントの後にリソースにアクセスしようとする場合、通常、ユーザーは各アプリでもう一度サインインする必要があります。 Microsoft Enterprise SSO プラグインが有効な場合、ユーザーは SSO に参加している最初のアプリケーションにサインインするように求められます。 現在アクティブなアプリケーションの上に、Microsoft Enterprise SSO プラグイン独自のユーザー インターフェイスが表示されます。

###### Microsoft Entra 多要素認証

[多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks)は、サインイン プロセスでユーザーに別の形式の ID (携帯電話に示されるコードや指紋スキャンなど) を求めるプロセスです。 多要素認証は、特定のリソースで有効にすることができます。 Microsoft Enterprise SSO プラグインが有効になっている場合、ユーザーは、多要素認証を必要とする最初のアプリケーションで認証を実行するように求められます。 現在アクティブなアプリケーションの上に、Microsoft Enterprise SSO プラグイン独自のユーザー インターフェイスが表示されます。

###### ユーザー サインインの頻度

[サインインの頻度](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-session-lifetime#user-sign-in-frequency)は、ユーザーがリソースにアクセスしようとしたときにサインインし直すように求められるまでの期間を定義します。 さまざまなアプリでユーザーがこの期間の経過後にリソースにアクセスしようとする場合、通常、ユーザーはそれらの各アプリでサインインし直す必要があります。 Microsoft Enterprise SSO プラグインが有効な場合、ユーザーは SSO に参加している最初のアプリケーションにサインインするように求められます。 現在アクティブなアプリケーションの上に、Microsoft Enterprise SSO プラグイン独自のユーザー インターフェイスが表示されます。

##### Intune を使用して構成を簡略化する

Intune を MDM サービスとして使用し、Microsoft Enterprise SSO プラグインの構成を容易にすることができます。 たとえば、Intune を使用して、プラグインを有効にしたり、古いアプリを許可リストに追加して SSO に参加させたりできます。

詳細については、「[Intune を使用して Apple デバイス用の Microsoft Enterprise SSO プラグインを展開する](https://learn.microsoft.com/ja-jp/mem/intune/configuration/use-enterprise-sso-plug-in-ios-ipados-macos)」をご参照してください。

### アプリケーションで SSO プラグインを使用する

[Apple デバイス用の MSAL](https://github.com/AzureAD/microsoft-authentication-library-for-objc) のバージョン 1.1.0 以降では、Apple デバイス用の Microsoft Enterprise SSO プラグインがサポートされています。 Microsoft Enterprise SSO プラグインのサポートを追加するには、この方法をお勧めします。 これにより、Microsoft ID プラットフォームのすべての機能が試用できるようになります。

フロントライン ワーカーのシナリオ向けにアプリケーションを構築している場合は、「[iOS デバイスの共有デバイス モード](https://learn.microsoft.com/ja-jp/entra/msal/objc/shared-devices-ios)」でセットアップ情報を参照してください。

### SSO プラグインのしくみを理解する

Microsoft Enterprise SSO プラグインは、[Apple Enterprise SSO フレームワーク](https://developer.apple.com/documentation/authenticationservices/asauthorizationsinglesignonprovider?language=objc)に依存しています。 このフレームワークに参加している ID プロバイダーは、ドメインのネットワーク トラフィックを傍受し、それらの要求の処理方法を強化または変更することができます。 たとえば、SSO プラグインでは、エンドユーザーの資格情報を安全に収集する追加の UI を表示すること、MFA を要求すること、またはアプリケーションにトークンをサイレントで提供することができます。

ネイティブ アプリケーションは、カスタム操作を実装し、SSO プラグインと直接通信することもできます。 詳細については、こちらの [2019 Worldwide Developer Conference のビデオ (Apple 提供)](https://developer.apple.com/videos/play/tech-talks/301/) をご覧ください。

Tip

SSO プラグインのしくみと「[Apple デバイス向け SSO トラブルシューティング ガイド](https://learn.microsoft.com/ja-jp/entra/identity/devices/troubleshoot-mac-sso-extension-plugin)」を使用した Microsoft Enterprise SSO 拡張機能のトラブルシューティングの方法について説明します。

#### MSAL を使用するアプリケーション

[Apple デバイス用の MSAL](https://github.com/AzureAD/microsoft-authentication-library-for-objc) のバージョン 1.1.0 以降では、職場および学校アカウントに対して、Apple デバイス用の Microsoft Enterprise SSO プラグインがネイティブでサポートされています。

[すべての推奨される手順](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-v2-ios)を実行し、既定の[リダイレクト URI 形式](https://learn.microsoft.com/ja-jp/entra/msal/objc/redirect-uris-ios)を使用した場合、特別な構成は必要ありません。 SSO プラグインがあるデバイスでは、すべての対話型およびサイレントなトークン要求に対して、このプラグインが MSAL によって自動的に呼び出されます。 これは、アカウント列挙攻撃およびアカウントの削除の操作に対しても呼び出されます。 MSAL にはカスタム操作に依存するネイティブ SSO プラグイン プロトコルが実装されているため、この設定にすると、エンド ユーザーにとって最もスムーズなネイティブ エクスペリエンスが提供されます。

iOS と iPadOS デバイスでは、SSO プラグインが MDM で有効にされていないが、デバイスに Microsoft Authenticator アプリが存在する場合、MSAL では、対話型トークンの要求に対して Authenticator アプリが代わりに使用されます。 Microsoft Enterprise SSO プラグインでは、Authenticator アプリとの間で SSO を共有します。

#### MSAL を使用しないアプリケーション

MSAL を使用しないアプリケーションでも、管理者がそれらのアプリケーションを許可リストに追加すると、SSO を取得できます。

次の条件が満たされている限り、これらのアプリのコードを変更する必要はありません。

- アプリケーションでは、Apple のフレームワークを使用してネットワーク要求を実行している。 これらのフレームワークの例としては、[WKWebView](https://developer.apple.com/documentation/webkit/wkwebview) や [NSURLSession](https://developer.apple.com/documentation/foundation/nsurlsession) があります。
- アプリケーションで、標準プロトコルを使用して Microsoft Entra ID と通信している。 これらのプロトコルの例としては、OAuth 2、SAML、WS-Federation などがあります。
- アプリケーションのネイティブ UI で、プレーンテキストのユーザー名とパスワードを収集していない。

この場合、アプリケーションでネットワーク要求を作成し、Web ブラウザーを開いてユーザーをサインインすると、SSO が提供されます。 ユーザーが Microsoft Entra サインイン URL にリダイレクトされると、SSO プラグインによって URL が検証され、その URL の SSO 資格情報が確認されます。 資格情報が見つかった場合、SSO プラグインから Microsoft Entra ID に渡されます。これにより、ユーザーに資格情報の入力が求められることなく、アプリケーションがネットワーク要求を完了できるようになります。 さらに、デバイスが Microsoft Entra ID に認識されている場合、デバイスベースの条件付きアクセス チェックを満たすデバイス証明書が SSO プラグインによって渡されます。

非 MSAL アプリに対する SSO をサポートするために、SSO プラグインには、「[プライマリ更新トークンとは](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-primary-refresh-token#how-is-a-prt-used)」で説明されている Windows ブラウザー プラグインと同様のプロトコルが実装されています。

MSAL ベースのアプリと比較すると、SSO プラグインは、非 MSAL アプリに対してさらに透過的に機能します。 アプリで提供される既存のブラウザー ログイン エクスペリエンスと統合します。

エンド ユーザーには慣れ親しんだエクスペリエンスが提供され、アプリケーションごとにサインインを繰り返す必要はありません。 たとえば、SSO プラグインでは、ネイティブ アカウント ピッカーを表示する代わりに、SSO セッションを Web ベースのアカウント ピッカー エクスペリエンスに追加します。

### デバイス ID キー ストレージ

2024 年 3 月、Microsoft Entra ID は、デバイス ID キーを格納するために Apple のキーチェーンから Apple の Secure Enclave に移行すると発表しました。 2025 年 8 月以降、Secure Storage ロールアウトでは、Secure Enclave がすべての新しいデバイス登録の既定のキー ストレージになります。 新しいデバイス登録では、既定でセキュリティで保護されたストレージ モデルが使用されます。 セキュリティで保護されたエンクレーブをサポートしていない既存のデバイスでは、登録キーがユーザーのキーチェーンに格納されます (従来のログイン キーチェーンには保存されません)。 Secure Storage を使用しないデバイスの既存の機能は変わりません。

アプリケーションまたは MDM ソリューションがキーチェーンを使用して Microsoft Entra デバイス登録キーにアクセスすることに依存している場合は、Microsoft ID プラットフォームとの互換性を維持するために、Microsoft 認証ライブラリ (MSAL) と Enterprise SSO プラグインを使用するように更新する必要があります。

Important

デバイス ID キーを格納するために Secure Enclave を使用するマネージド デバイスは、デバイス ID を Microsoft Entra ID [に報告するために](https://learn.microsoft.com/ja-jp/intune/intune-service/configuration/platform-sso-macos)、Enterprise SSO または [Platform SSO](https://learn.microsoft.com/ja-jp/entra/identity/devices/overview) を使用してプロビジョニングする必要もあります。

#### Microsoft Authentication Library (MSAL) を使用して登録デバイス情報を読み取る

この使用可能な MSAL API を呼び出して、デバイスの登録の詳細を確認できます。

>
>
> ```objc
> - (void)getWPJMetaDataDeviceWithParameters:(nullable MSALParameters *)parameters
>                                forTenantId:(nullable NSString *)tenantId
>                            completionBlock:
>                                (nonnull MSALWPJMetaDataCompletionBlock)
>                                    completionBlock;
> ```

この API ドキュメントの詳細については [、こちらをご覧ください](https://azuread.github.io/microsoft-authentication-library-for-objc/Classes/MSALPublicClientApplication.html#/c:objc%28cs%29MSALPublicClientApplication%28im%29getWPJMetaDataDeviceWithParameters:forTenantId:completionBlock:)。

#### セキュリティで保護されたエンクレーブ ベースのデバイス ID のトラブルシューティング

Secure Enclave ベースのストレージを有効にすると、アクセスできるようにデバイスを設定することを通知するエラー メッセージが表示されることがあります。 このエラー メッセージは、アプリケーションがデバイスのマネージド状態を認識できなかったことを示し、新しいキーの保存場所との互換性がないことを示唆しています。

[Image: このリソースにアクセスするためにデバイスを管理する必要があることをユーザーに通知する条件付きアクセス エラー メッセージのスクリーンショット。]

このエラーは、次の詳細を含む Microsoft Entra ID サインイン ログに表示されます。

- **サインイン エラー コード:**`530003`
- **エラーの理由:**`Device is required to be managed to access this resource.`

テスト中にこのエラー メッセージが表示される場合は、まず、SSO 拡張機能が正常に有効になっていることと、必要なアプリケーション固有の拡張機能 (たとえば、[Chrome 用 Microsoft シングル サインオン](https://chromewebstore.google.com/detail/microsoft-single-sign-on/ppnbnpeolgkicgegkbkbjmhlideopiji)) がインストールされていることを確認します。 このメッセージが引き続き表示される場合は、アプリケーションのベンダーに連絡して、新しい保存場所との非互換性について注意を喚起することをお勧めします。

##### セキュリティで保護されたエンクレーブのトラブルシューティング

セキュリティで保護されたエンクレーブに関する問題をトラブルシューティングする必要がある場合は、Apple デバイスの MDM 構成で次のキーを更新することで無効にすることができます。

- **キー**: `use_most_secure_storage`
- **種類**: `Integer`
- **値**: 0

Warning

セキュリティで保護されたエンクレーブの無効化は、トラブルシューティング中にのみ行う必要があります。

##### トラブルシューティング: テストのためにセキュリティで保護されたエンクレーブを無効にする

何らかの理由で Secure Enclave を無効にする必要がある場合は、次の推奨手順に従います。

1. **構成を更新する**: MDM 構成で整数型に対してフラグを`use_most_secure_storage`に設定して、`0`を無効にします。
2. **デバイスの登録を解除する**: 次のいずれかの方法を使用してデバイスの登録を削除します。

- **Microsoft Authenticator**: デバイス登録メニューに移動し、登録解除の手順に従います。
    1. 左上のホーム画面からメニュー `...` を選択します
    2. 設定、デバイス登録を押します。
    3. デバイスに現在登録されている会社名を登録ボタンを押してください。
    4. デバイスの登録解除を押します。
- **Intune ポータル サイト**: ポータル サイトにログインし、[デバイス] タブを選択します。
    1. デバイスの一覧からデバイスを選択します。
    2. 名前の下で `...`を押すと、メニューがポップアップ表示されます。
    3. [デバイスの削除] を選択します。

1. **デバイスを再登録する**: 登録を解除した後、次のいずれかを使用してデバイスをもう一度登録します。

- **Intune ポータル サイト**: デバイスを選択して再登録する
- **Microsoft Authenticator**: メニューに移動し、[デバイスの登録] を選択し、もう一度デバイスを登録します (注: この方法は macOS では使用できません)

Important

ストレージの場所の変更を有効にするには、デバイスの登録を解除して再登録する必要があります。 再登録せずに構成フラグを更新するだけでは、既存のデバイス登録の保存場所は変更されません。

##### Secure Storage のオプトアウト

セキュリティで保護されたストレージのロールアウトからテナントをオプトアウトするには、Microsoft カスタマー サポートに問い合わせて、セキュリティで保護されたストレージの展開からの除外を要求してください。 処理が完了すると、テナントは最大 6 か月間、このロールアウトから一時的に除外されます。 以前にセキュリティで保護されたストレージに登録されているテナント内のすべてのデバイスは、一時的なオプトアウトが完了した後にデバイスを削除して再追加するための前のガイダンスに従う必要があります。

Important

セキュリティで保護されたストレージからの一時的な除外は 6 か月に制限され、お勧めできません。これは、組織がこのセキュリティ強化と今後のセキュリティ強化の恩恵を受けるのを妨げる可能性があり、Microsoft が最終的に従来のストレージ方法を段階的に除外するときにサポート オプションを制限する可能性があるためです。

将来の日付に Secure Storage をオプトインするには、 [Microsoft カスタマー サポート](https://learn.microsoft.com/ja-jp/services-hub/unified/support/open-support-requests)にお問い合わせください。

#### 影響を受けたシナリオ

これらの変更の影響を受けるいくつかの一般的なシナリオを、次の一覧に示します。 既定では、Apple のキーチェーンを介したデバイス ID アーティファクトへのアクセスに依存するすべてのアプリケーションが影響を受けます。

Note

これは完全なリストではなく、アプリケーションのコンシューマーとベンダーの両方に、この新しいデータストアとの互換性のためにソフトウェアをテストすることをお勧めします。

##### ブラウザにおける登録/登録済みデバイスの条件付きアクセス ポリシーサポート

セキュリティで保護されたエンクレーブ ベースのストレージが有効になっている場合、ブラウザーはデバイスの条件付きアクセス ポリシーをサポートするために特定の構成を必要とします。

**Safari (iOS および macOS)**

- 組み込みの SSO 統合 - 追加の構成は必要ありません

**Google Chrome (macOS)**

- [Microsoft シングル サインオン](https://chromewebstore.google.com/detail/windows-accounts/ppnbnpeolgkicgegkbkbjmhlideopiji)拡張機能をインストールするか、
- Enterprise SSO の自動サポートのための Chrome 135+ への更新

**Microsoft Edge (iOS および macOS)**

- Microsoft SSO の自動統合のために Edge プロファイルにサインインする
- 詳細情報: [Microsoft Edge のセキュリティと ID](https://learn.microsoft.com/ja-jp/deployedge/microsoft-edge-security-identity#seamless-sso)

**Firefox (macOS)**

- ブラウザー統合用に MicrosoftEntraSSO ポリシーを構成する
- 参照: [Firefox ポリシー テンプレート](https://mozilla.github.io/policy-templates/#microsoftentrasso) と [Firefox Enterprise 133 リリース ノート](https://support.mozilla.org/en-US/kb/firefox-enterprise-133-release-notes)

### macOS 15.3 および iOS 18.1.1 の重要な更新プログラムが Enterprise SSO に影響を与える

#### Overview

macOS 15.3 と iOS 18.1.1 の最近の更新により、Enterprise SSO 拡張機能フレームワークが正しく機能しなくなり、Entra ID と統合されているすべてのアプリで予期しない認証エラーが発生します。 影響を受けるユーザーは、"4s8qh" というタグが付いたエラーが発生する可能性もあります。

#### 根本原因

この問題の根本原因は、基になる PluginKit レイヤーに回帰する可能性があるため、Microsoft Enterprise SSO Extension がオペレーティング システムによって起動されないようにします。 Apple は問題を調査し、解決策について協力しています。

#### 影響を受けたユーザーの特定

ユーザーが影響を受けるかどうかを判断するには、sysdiagnose を収集し、次のエラー情報を探します。

エラードメイン=PlugInKit コード=16 別のバージョンが使用中

このエラーの例を次に示します。

`Request for extension <EXConcreteExtension: 0x60000112d080> {id = com.microsoft.CompanyPortalMac.ssoextension} failed with error Error Domain=PlugInKit Code=16 "other version in use: <id<PKPlugIn>: 0x1526066c0; core = <[...] [com.microsoft.CompanyPortalMac.ssoextension(5.2412.0)],[...] [/Applications/Company Portal.app/Contents/PlugIns/Mac SSO Extension.appex]>, instance = [(null)], state = 1, useCount = 1>" UserInfo={NSLocalizedDescription=other version in use: <id<PKPlugIn>: 0x1526066c0; core = <[...] [com.microsoft.CompanyPortalMac.ssoextension(5.2412.0)],[...] [/Applications/Company Portal.app/Contents/PlugIns/Mac SSO Extension.appex]>, instance = [(null)], state = 1, useCount = 1>}`

#### 回復手順

ユーザーがこの問題の影響を受けた場合は、デバイスを再起動して回復できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/application-consent-experience"} -->
## Microsoft Entra ID でのアプリケーションの同意エクスペリエンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/application-consent-experience
- Service: identity-platform
- Article date: 2025-02-27
- Summary: Microsoft Entra の同意エクスペリエンスについて、Microsoft Entra ID でアプリケーションを管理および開発する場合の使用方法を詳しく説明します

この記事では、Microsoft Entra アプリケーションの同意ユーザー エクスペリエンスについて説明します。 これにより、ご自分の組織でアプリケーションをインテリジェントに管理したり、よりシームレスな同意エクスペリエンスでアプリケーションを開発したりすることができます。

同意は、保護されたリソースにアプリケーションが代理でアクセスする認証を、ユーザーが許可するプロセスです。 管理者またはユーザーは、組織または個人のデータへのアクセスを許可するように同意を求められることがあります。

同意を許可する実際のユーザー エクスペリエンスは、ユーザーのテナント、ユーザーの機関でのスコープ (またはロール)、クライアント アプリケーションによって要求されている[アクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)の種類に設定されたポリシーによって異なります。 つまり、そのアプリケーション開発者とテナント管理者は、同意エクスペリエンスの一部を制御できます。 管理者は、テナントで同意エクスペリエンスを制御するために、テナント上でポリシーまたはアプリを柔軟に設定および無効化することができます。 アプリケーション開発者は、要求されるアクセス許可の種類を指定できます。 また、ユーザーの同意フローまたは管理者の同意フローをユーザーに案内するかどうかを決定することもできます。

- **ユーザーの同意フロー**は、現在のユーザーのみに対する同意を記録する目的で、アプリケーション開発者がユーザーを承認エンドポイントに直接アクセスさせます。
- **管理者の同意フロー**は、テナント全体に対する同意を記録する目的で、アプリケーション開発者がユーザーを管理者の同意エンドポイントに直接アクセスさせます。 管理者の同意フローが適切に動作するようにするため、アプリケーション開発者はアプリケーション マニフェストで `RequiredResourceAccess` プロパティのアクセス許可をすべて一覧する必要があります。 詳細については、[アプリケーション マニフェスト](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest)に関するページを参照してください。

注

外部テナントのアプリケーションの場合、お客様はアクセス許可自体に同意できません。 管理者は、アプリケーションが自分の代わりにリソースにアクセスすることに同意する必要があります。 詳細については、「管理者の [同意を付与する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app#grant-admin-consent-external-tenants-only)」を参照してください。

### 同意プロンプトの構成要素

同意プロンプトは、代理でクライアント アプリケーションが保護されたリソースにアクセスすることを信頼するかどうかを判断するために必要な情報を、ユーザーが確実に所有できるように設計されています。 構成要素を理解することは、同意を与えるユーザーがより多くの情報に基づいた意思決定を行うのに役立ち、開発者がより良いユーザー エクスペリエンスを構築するのに役立ちます。

次の図と表では、同意プロンプトの構成要素に関する情報を示しています。

[Image: 同意プロンプトの構成要素]

| # | コンポーネント | 目的 |
| --- | --- | --- |
| 1 | ユーザー識別子 | この識別子は、クライアント アプリケーションが代わりに、保護されたリソースにアクセスすることを要求していることを表します。 |
| 2 | タイトル | このタイトルは、ユーザーの同意フローまたは管理者の同意フローのいずれをユーザーが経由しているかに基づいて変更されます。 ユーザーの同意フローでは、タイトルは "アクセス許可が要求されました" ですが、管理者の同意フローでは、タイトルには別の行 "Accept for your organization" があります。 |
| 3 | アプリのロゴ | このイメージは、ユーザーがアクセスしようとしているアプリがこのアプリであるかどうかの目印になります。 このイメージは、アプリケーション開発者によって提供され、このイメージの所有権は検証されていません。 |
| 4 | アプリの名前 | この値によって、ユーザーのデータへのアクセスを要求しているアプリケーションをユーザーに通知します。 この名前は開発者によって提供され、このアプリ名の所有権は検証されていないことに注意してください。 |
| 5 | 発行元の名前と検証 | 青い "検証済み" バッジは、アプリの発行元が Microsoft Partner Network アカウントを使用して ID を確認し、検証プロセスを完了したことを意味します。 アプリの発行元が検証済みの場合は、発行元の名前が表示されます。 アプリの発行元が確認されていない場合は、発行元名の代わりに [未確認] と表示されます。 詳細については、「[発行元の検証](https://learn.microsoft.com/ja-jp/entra/identity-platform/publisher-verification-overview)」を参照してください。 発行元名を選択すると、使用可能なアプリ情報が表示されます。 情報には、発行元名、発行元ドメイン、作成日、認定の詳細、応答 URL が含まれます。 |
| 6 | Microsoft 365 認定 | Microsoft 365 認定ロゴは、主要な業界標準フレームワークから派生したコントロールに対してアプリが審査されることを意味します。 これは、顧客データを保護するために、強力なセキュリティとコンプライアンスのプラクティスが実施されていることを示しています。 詳細については、[Microsoft 365 認定](https://learn.microsoft.com/ja-jp/microsoft-365-app-certification/docs/certification)に関する記事を参照してください。 |
| 7 | パブリッシャー情報 | アプリケーションが Microsoft によって公開されているかどうかが表示されます。 |
| 8 | アクセス許可 | この一覧には、クライアント アプリケーションによって要求されているアクセス許可が含まれます。 ユーザーは、要求されているアクセス許可の種類を常に評価して、クライアント アプリケーションが自分の代わりにアクセスする権限を持つデータを理解する必要があります。 アプリケーション開発者は、最小限の特権を含むアクセス許可を要求することをお勧めします。 |
| 9 | アクセス許可の説明 | この値は、アクセス許可を公開しているサービスによって提供されます。 アクセス許可の説明を表示するには、アクセス許可の横にあるシェブロンを切り替える必要があります。 |
| 10 | `https://myapps.microsoft.com` | このリンクを使用すると、ユーザーは現在データにアクセスできる Microsoft 以外のアプリケーションを確認および削除できます。 |
| 11 | こちらでご報告ください | このリンクは、アプリを信頼していない場合、別のアプリを偽装していると思われる場合、データを悪用する可能性がある場合、またはその他の理由で疑わしいアプリを報告するために使用されます。 |

### 一般的なシナリオと同意エクスペリエンス

次のセクションでは、一般的なシナリオと、それぞれの想定される同意エクスペリエンスについて説明します。

#### アプリにはユーザーに付与する権限があるアクセス許可が必要である

この同意シナリオでは、ユーザーは、そのユーザーの権限の範囲内にあるアクセス許可セットを必要とするアプリにアクセスします。 ユーザーは、ユーザーの同意フローにリダイレクトされます。

管理者は、従来の同意プロンプトに対して、テナント全体に代わって同意を与える別のコントロールを表示します。 コントロールは既定でオフに設定されているため、管理者が明示的にチェック ボックスをオンにした場合にのみ、テナント全体に代わって同意が付与されます。 このチェック ボックスは、少なくとも [特権ロール管理者ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)に対してのみ表示されるため、クラウド管理者とアプリ管理者にはこのチェック ボックスは表示されません。

[Image: シナリオ 1a の同意プロンプト]

ユーザーには従来の同意プロンプトが表示されます。

[Image: 従来の同意プロンプトを示しているスクリーンショット。]

#### アプリにはユーザーに付与する権限がないアクセス許可が必要である

この同意シナリオでは、ユーザーは、ユーザーの権限の範囲外にある少なくとも 1 つのアクセス許可を必要とするアプリにアクセスします。

管理者は、従来の同意プロンプトで、テナント全体に代わって同意できるようにする別のコントロールを表示します。

[Image: シナリオ 1a の同意プロンプト]

管理者ではないユーザーはアプリケーションへの同意をブロックされ、管理者にアプリへのアクセスを求めるように指示されます。 ユーザーのテナントで管理者の同意ワークフローが有効になっている場合、ユーザーは同意プロンプトから管理者の承認を求めるリクエストを送信できます。 管理者の同意ワークフローについて詳しくは、「[管理者の同意ワークフロー](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/admin-consent-workflow-overview)」を参照してください。

[Image: アプリへのアクセスを管理者に依頼するようユーザーに通知する同意プロンプトのスクリーンショット。]

#### ユーザーが管理者の同意フローにリダイレクトされる

この同意シナリオでは、ユーザーは管理者の同意フローに移動するか、リダイレクトされます。

管理ユーザーには管理者の同意プロンプトが表示されます。 このプロンプトで変更されたタイトルとアクセス許可の説明は、このプロンプトを受け入れることで、テナント全体に代わって要求されたデータへのアクセス権をアプリに付与するという事実を強調しています。

[Image: シナリオ 3a の同意プロンプト]

ユーザーはアプリケーションへの同意の許可からブロックされ、そのアプリへのアクセス許可を管理者に要求するように指示されます。

[Image: アプリへのアクセスを管理者に依頼するようユーザーに通知する同意プロンプトのスクリーンショット。]

#### Microsoft Entra 管理センターを使用した管理者の同意

このシナリオでは、管理者はアプリケーションによって要求されるすべてのアクセス許可に同意します。これには、テナント内のすべてのユーザーに代わって委任されたアクセス許可を含めることができます。 管理者は、**Microsoft Entra 管理センター**のアプリケーション登録の [\[API のアクセス許可\]](https://entra.microsoft.com) ページで同意を許可します。

[Image: Microsoft Entra 管理センターでの明示的な管理者の同意のスクリーンショット。]

アプリケーションに新しいアクセス許可が必要でない限り、そのテナント内のすべてのユーザーには同意ダイアログが表示されません。 委任されたアクセス許可に同意できる管理者ロールについては、「[Microsoft Entra ID の管理者ロールのアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)」を参照してください。

重要

現時点では、MSAL.js を使用するシングルページ アプリケーション (SPA) では、**[アクセス許可の付与]** ボタンを使用して明示的に同意を付与する必要があります。 そうしないと、アクセス トークンが要求されたときにアプリケーションでエラーが発生します。

### 一般的な問題

このセクションでは、同意エクスペリエンスに関する一般的な問題と考えられるトラブルシューティングのヒントについて説明します。

- 403 エラー

    - このケースは委任されたシナリオ ですか? ユーザーはどのようなアクセス許可を持っていますか?
    - エンドポイントを使用するために必要なアクセス許可が追加されていますか?
    - [トークン](https://jwt.ms/)を確認して、エンドポイントを呼び出すために必要な要求があるかどうかを確かめます。
    - どのアクセス許可に同意しますか? だれが同意したのですか?
- ユーザーが同意できない

    - テナント管理者が組織のユーザーの同意を無効にしたかどうかを確認する
    - 要求するアクセス許可が、管理者によって制限されているアクセス許可であるかどうかを確認します。
- 管理者の同意後もユーザーがブロックされる

    - [静的アクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/consent-types-developer)が、動的に要求されたアクセス許可のスーパーセットとして構成されているかどうかを確認します。
    - アプリにユーザー割り当てが必要かどうかを確認します。

### 既知のエラーのトラブルシューティングを行う

トラブルシューティング手順については、「[アプリケーションに同意すると、予期しないエラーが発生する](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/application-sign-in-unexpected-user-consent-error)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/application-model"} -->
## アプリケーション モデル - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/application-model
- Service: identity-platform
- Article date: 2024-04-26
- Summary: アプリケーションを Microsoft ID プラットフォームと統合できるように登録するプロセスについて説明します。

アプリケーションは、ユーザー自身をサインインさせたり、サインインを ID プロバイダーに委任したりできます。 この記事では、アプリケーションを Microsoft ID プラットフォームに登録するために必要な手順について説明します。

### アプリケーションを登録する

ユーザーが特定のアプリにアクセスできるかどうかを ID プロバイダーが認識するには、ユーザーとアプリケーションの両方を ID プロバイダーに登録する必要があります。 アプリケーションを Microsoft Entra ID に登録すると、アプリケーションの ID 構成が提供されます。これにより、アプリケーションは Microsoft ID プラットフォームと統合できます。 アプリを登録すると、次のことができます。

- サインイン ダイアログ ボックスでアプリケーションのブランドをカスタマイズします。 サインインは、ユーザーがアプリで最初に使用するエクスペリエンスであるため、このブランド化は重要です。
- ユーザーが組織に属している場合にのみサインインを許可するかどうかを決定します。 このアーキテクチャは、シングルテナント アプリケーションと呼ばれます。 または、マルチテナント アプリケーションと呼ばれる任意の職場または学校アカウントを使用して、ユーザーにサインインを許可することもできます。 LinkedIn や Google などの個人用 Microsoft アカウントやソーシャル アカウントを許可することもできます。
- スコープのアクセス許可を要求します。 たとえば、サインインしているユーザーのプロファイルを読み取るためのアクセス許可を付与する "user.read" スコープを要求できます。
- Web API へのアクセスを定義するスコープを定義します。 通常、アプリが API にアクセスする場合は、定義したスコープへのアクセス許可を要求する必要があります。
- アプリの ID を証明する Microsoft ID プラットフォームとシークレットを共有します。 シークレットの使用は、アプリが機密クライアント アプリケーションである場合に関連します。 機密 [クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary#client-application) は、 [Web クライアント](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary#web-client)のように資格情報を安全に保持できるアプリケーションです。 資格情報を格納するには、信頼できるバックエンド サーバーが必要です。

アプリが登録されると、トークンを要求するときに Microsoft ID プラットフォームと共有する一意の識別子が付与されます。 アプリが機密クライアント アプリケーションの場合、証明書またはシークレットが使用されたかどうかに応じて、シークレットまたは公開キーも共有されます。

Microsoft ID プラットフォームは、次の 2 つの主要な機能を満たすモデルを使用してアプリケーションを表します。

- サポートされている認証プロトコルによってアプリを識別します。
- 認証に必要なすべての識別子、URL、シークレット、関連情報を指定します。

Microsoft ID プラットフォーム:

- 実行時に認証をサポートするために必要なすべてのデータを保持します。
- アプリがアクセスする必要があるリソースと、特定の要求を満たす必要がある状況を決定するためのすべてのデータを保持します。
- アプリ開発者のテナント内および他の Microsoft Entra テナントにアプリ プロビジョニングを実装するためのインフラストラクチャを提供します。
- トークン要求時にユーザーの同意を処理し、テナント間でのアプリの動的プロビジョニングを容易にします。

[*同意*](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary#consent) とは、リソース所有者に代わって、特定のアクセス許可の下で、保護されたリソースにアクセスするための承認をクライアント アプリケーションに付与するリソース所有者のプロセスです。 Microsoft ID プラットフォームでは、次のことが可能になります。

- ユーザーと管理者は、アプリが自分の代わりにリソースにアクセスするための同意を動的に許可または拒否します。
- 管理者は最終的に、実行できるアプリと、特定のアプリを使用できるユーザー、およびディレクトリ リソースへのアクセス方法を決定します。

### マルチテナント アプリ

重要

マルチテナント アプリケーション (MTA) は、各クラウド内でサービス プリンシパル機関が分離されているため、クラウド境界を越えて機能しません。 たとえば、アプリケーション オブジェクトが商用クラウドでホストされている場合、関連付けられているサービス プリンシパルは、顧客のオンボード中にローカルに作成されます。 このプロセスは、機関 URL が異なるため (たとえば、 `.com` と `.us`)、非互換性が発生するため、クラウド境界を越えると失敗します。

Microsoft ID プラットフォームでは、 [アプリケーション オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary#application-object) によってアプリケーションが記述されます。 デプロイ時に、Microsoft ID プラットフォームは、アプリケーション オブジェクトをブループリントとして使用して [サービス プリンシパル](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary#service-principal-object)を作成します。これは、ディレクトリまたはテナント内のアプリケーションの具体的なインスタンスを表します。 サービス プリンシパルは、アプリが特定のターゲット ディレクトリで実際に実行できる内容、使用できるユーザー、アクセスできるリソースなどを定義します。 Microsoft ID プラットフォームは、同意を通じてアプリケーション オブジェクトからサービス プリンシパルを作成します。

次の図は、同意によって駆動される簡略化された Microsoft ID プラットフォームのプロビジョニング フローを示しています。 *A* と *B* の 2 つのテナントが表示されます。

- *テナント A* はアプリケーションを所有します。
- *テナント B* は、サービス プリンシパルを使用してアプリケーションをインスタンス化しています。

[Image: 同意に基づく簡略化されたプロビジョニング フローを示す図。]

このプロビジョニング フローでは、次の操作を行います。

1. テナント B のユーザーがアプリでサインインを試みます。 承認エンドポイントは、アプリケーションのトークンを要求します。
2. ユーザー資格情報が取得され、認証用に検証されます。
3. ユーザーは、アプリがテナント B にアクセスするための同意を求められます。
4. Microsoft ID プラットフォームは、テナント A のアプリケーション オブジェクトを、テナント B にサービス プリンシパルを作成するためのブループリントとして使用します。
5. ユーザーは要求されたトークンを受け取ります。

このプロセスは、より多くのテナントに対して繰り返すことができます。 テナント A は、アプリ (アプリケーション オブジェクト) のブループリントを保持します。 アプリに同意が与えられている他のすべてのテナントのユーザーと管理者は、各テナントの対応するサービス プリンシパル オブジェクトを介してアプリケーションが実行できる操作を制御します。 詳細については、「 [Microsoft ID プラットフォームのアプリケーション オブジェクトとサービス プリンシパル オブジェクト」を参照](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/authentication-flows-app-scenarios"} -->
## Microsoft ID プラットフォームのアプリの種類と認証フロー - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios
- Service: identity-platform
- Article date: 2025-04-14
- Summary: ID の認証、トークンの取得、保護された API の呼び出しなど、Microsoft ID プラットフォームのアプリケーション シナリオについて説明します。

Microsoft ID プラットフォームは、さまざまなモダン アプリケーション アーキテクチャのための認証をサポートしています。 アーキテクチャはいずれも、業界標準のプロトコル [OAuth 2.0 and OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols) に基づいています。 アプリケーションでは、[Microsoft ID プラットフォームの認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用して ID が認証され、保護された API にアクセスするためのトークンが取得されます。

この記事では、認証フローと、アプリケーションでそれらを使用するシナリオについて説明します。

### アプリケーションのカテゴリ

[セキュリティ トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-tokens)を取得できるアプリケーションには、以下をはじめとするいくつかの種類があります。

- ウェブアプリ
- モバイル アプリ
- デスクトップ アプリ
- Web API

また、ブラウザーがインストールされていないデバイスやモノのインターネット (IoT) 上で運用されているデバイスで稼働しているアプリからも、トークンを取得できます。

以降のセクションでは、アプリケーションのカテゴリについて説明します。

#### 保護されたリソースとクライアント アプリケーション

認証シナリオには、次の 2 つのアクティビティが含まれます。

- **保護された Web API のセキュリティ トークンの取得**:Microsoft が開発し、サポートしている [Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) の使用をお勧めします。
- **Web API (または Web アプリ) の保護**:これらのリソースの保護に関する課題の 1 つに、セキュリティ トークンの検証があります。 Microsoft では、一部のプラットフォームについて[ミドルウェア ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を提供しています。

#### ユーザーありまたはユーザーなし

ほとんどの認証シナリオでは、サインインしたユーザーのためにトークンを取得することになります。

[Image: ユーザーありのシナリオ]

ただし、デーモン アプリも存在します。 それらのシナリオではユーザーが存在せず、アプリケーションが自らのためにトークンを取得します。

[Image: デーモン アプリを使ったシナリオ]

#### シングルページ、パブリック クライアント、機密クライアント アプリケーション

セキュリティ トークンは、さまざまなアプリケーションから取得できます。 そのようなアプリケーションは多くの場合、次の 3 つのカテゴリに分類されます。 それぞれ、併用するライブラリとオブジェクトが異なります。

- **シングルページ アプリケーション**:SPA とも呼ばれる Web アプリで、ブラウザーで実行している JavaScript または TypeScript アプリからトークンを取得します。 モダン アプリケーションには、主に JavaScript で記述されたシングルページのアプリケーションがフロントエンドに備わっていることが少なくありません。 アプリケーションで Angular、React、Vue などのフレームワークを使用することもよくあります。 MSAL.js は、シングルページ アプリケーションをサポートする唯一の Microsoft 認証ライブラリです。
- **パブリック クライアント アプリケーション**:このカテゴリのアプリは、常にユーザーをサインインさせます。たとえば、次のタイプのアプリがあります。

    - サインイン ユーザーの代わりに Web API を呼び出すデスクトップ アプリケーション
    - モバイル アプリ
    - ブラウザーがインストールされていないデバイス (IoT 上で運用されているデバイスなど) で稼働しているアプリ
- **機密クライアント アプリケーション**:このカテゴリには、次のようなアプリが該当します。

    - Web API を呼び出す Web アプリ
    - Web API を呼び出すための Web API
    - デーモン アプリケーション (Linux デーモンや Windows サービスのようにコンソール サービスとして実装されている場合も含む)

#### サインイン対象ユーザー

利用できる認証フローは、サインインの対象ユーザーによって異なります。 一部のフローは、職場または学校アカウントでのみ利用できます。 職場または学校アカウントと個人用の Microsoft アカウントの両方で利用できるものもあります。

詳細については、「[サポートされているアカウントの種類](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-supported-account-types#account-type-support-in-authentication-flows)」を参照してください。

### アプリケーションのタイプ

Microsoft ID プラットフォームでは、これらのアプリ アーキテクチャのための認証がサポートされています。

- シングルページアプリケーション
- ウェブアプリ
- Web API
- モバイル アプリ
- ネイティブ アプリ
- デーモン アプリ
- サーバーサイド アプリ

アプリケーションでは、さまざまな認証フローを使用してユーザーのサインインを行い、トークンを取得して保護された API を呼び出します。

#### シングルページアプリケーション

最新の Web アプリの多くは、クライアント側のシングル ページ アプリケーションとして構築されています。 これらのアプリケーションでは、JavaScript またはフレームワーク (Angular、Vue、React など) が使用されています。 このようなアプリケーションは、Web ブラウザー内で稼働します。

シングルページ アプリケーションは、認証の特性の点で、従来からあるサーバー側の Web アプリとは異なります。 Microsoft ID プラットフォームを使うと、シングルページ アプリケーションでユーザーをサインインさせ、バックエンド サービスまたは Web API にアクセスするためのトークンを取得することができます。 Microsoft ID プラットフォームでは、JavaScript アプリケーション用の 2 つの付与タイプが提供されています。

| MSAL.js (2.x) | MSAL.js (1.x) |
| --- | --- |
| [Image: シングルページ アプリケーション: 認証] | [Image: シングルページ アプリケーション: 暗黙的] |

#### ユーザーをサインインさせる Web アプリ

[Image: ユーザーをサインインさせる Web アプリ]

ユーザーをサインインさせる Web アプリを効果的に保護するには、次の方法を使用します。

- 開発に .NET 環境を採用している場合には、ASP.NET OpenID Connect ミドルウェアを使用した ASP.NET または ASP.NET Core を使用します。 リソース保護の一環として発生するセキュリティ トークンの検証処理については、MSAL ライブラリではなく、[.NET 用の IdentityModel 拡張機能](https://github.com/AzureAD/azure-activedirectory-identitymodel-extensions-for-dotnet/wiki)が担当します。
- 開発に Node.js を採用している場合には、[MSAL ノード](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) を使用します。

詳細については、「 [サンプル Web アプリでユーザーをサインインする」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-sign-in)参照してください。

#### ユーザーをサインインさせ、そのユーザーに代わって Web API を呼び出す Web アプリ

[Image: Web API を呼び出す Web アプリ]

ユーザーに代わって Web アプリから Web API を呼び出すには、承認コード フローを使用し、取得したトークンをトークン キャッシュに格納します。 必要に応じて、MSAL によりトークンが更新されるほか、コントローラーによりキャッシュからトークンが取得されます。

詳細については、[Web API を呼び出す Web アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-app-call-api-app-configuration)に関するページを参照してください。

#### サインイン済みのユーザーに代わって Web API を呼び出すデスクトップ アプリ

ユーザーをサインインさせるデスクトップ アプリで Web API を呼び出す場合には、MSAL に用意されている対話型のトークン取得メソッドを使用します。 このような対話型メソッドを使用すると、サインイン UI のエクスペリエンスを制御できます。 MSAL では、この対話に Web ブラウザーを使用します。

[Image: Web API を呼び出すデスクトップ アプリ]

Windows ドメインに参加しているか、Microsoft Entra ID を使用して参加しているコンピューターで稼働している Windows ホスト アプリケーションについては、もう 1 つ選択肢があります。 このようなアプリケーションでは、[統合 Windows 認証](https://aka.ms/msal-net-iwa)を使用すると、確認を表示せずにトークンを取得します。

ブラウザーがインストールされていないデバイス上で稼働しているアプリケーションであっても、ユーザーのために API を呼び出すことは可能です。 認証するには、Web ブラウザーがインストールされている別のデバイス上でユーザーがサインインする必要があります。 このシナリオでは、[デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-device-code)を使用する必要があります。

[Image: デバイス コード フロー]

パブリック クライアント アプリケーションであれば[ユーザー名とパスワードを使ったフロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-username-password)を使用することもできますが、お勧めはしません。 もっとも、DevOps などの一部のシナリオではこのフローが必要になります。

ユーザー名/パスワード フローを使用すると、アプリケーションが制限され、セキュリティで保護されたとは見なされなくなります。 たとえば、アプリケーションでは、Microsoft Entra ID の多要素認証や条件付きアクセス ツールを使用する必要があるユーザーをサインインさせることができなくなります。 また、アプリケーションでシングル サインオン (SSO) のメリットを享受することもできません。 ユーザー名とパスワードを使った認証は先進認証の原則に反しており、レガシへの対応のためにのみ提供されています。

デスクトップ アプリでトークン キャッシュを永続的にする場合は、[トークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization)をカスタマイズすることができます。 デュアル トークン キャッシュのシリアル化を実装すると、後方互換性と前方互換性を備えたトークン キャッシュを利用できるようになります。

詳細については、[Web API を呼び出すデスクトップ アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-app-configuration)に関するページを参照してください。

#### 対話ユーザーに代わって Web API を呼び出すモバイル アプリ

モバイル アプリケーションでは、デスクトップ アプリケーションと同じように、MSAL に用意されている対話型のトークン取得メソッドを呼び出して、Web API を呼び出すためのトークンを取得します。

[Image: Web API を呼び出すモバイル アプリ]

MSAL iOS と MSAL Android では、既定でシステム Web ブラウザーが使用されます。 もっとも、代わりに埋め込みの Web ビューを使用するように指定することもできます。 モバイル プラットフォームには、iOS または Android に依存する固有性があります。

デバイス ID やデバイス登録に関連して条件付きアクセスを使用するシナリオなど、一部のシナリオでは、デバイス上にブローカーをインストールする必要があります。 ブローカーにはたとえば、Microsoft ポータル サイト (Android)、Microsoft Authenticator (Android および iOS) があります。

詳細については、[Web API を呼び出すモバイル アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-mobile-app-configuration)に関するページを参照してください。

注

MSAL iOS または MSAL Android を使用しているモバイル アプリでは、アプリ保護ポリシーを適用できます。 このポリシーを使うと、保護されているテキストをユーザーがコピーできないようにしたりすることができます。 モバイル アプリは Intune によって管理され、Intune によりマネージド アプリとして認識されます。 詳細については、「[Microsoft Intune App SDK の概要](https://learn.microsoft.com/ja-jp/mem/intune/developer/app-sdk)」を参照してください。

[Intune SDK](https://learn.microsoft.com/ja-jp/mem/intune/developer/app-sdk-get-started) は MSAL ライブラリとは別のものであり、独自に Microsoft Entra ID と対話します。

#### 保護された Web API

Microsoft ID プラットフォーム エンドポイントを使用すると、アプリの RESTful API などの Web サービスをセキュリティで保護できます。 保護された Web API は、アクセス トークンを使用して呼び出されます。 トークンは、API のデータの保護と受信要求の認証に役立てられます。 Web API の呼び出し元によって、HTTP 要求の Authorization ヘッダーにアクセス トークンが付加されます。

ASP.NET または ASP.NET Core Web API を保護する場合は、アクセス トークンを検証します。 この検証には、ASP.NET JWT ミドルウェアを使用します。 検証は MSAL.NET ではなく、[.NET ライブラリ用の IdentityModel 拡張機能](https://github.com/AzureAD/azure-activedirectory-identitymodel-extensions-for-dotnet/wiki)によって行われます。

詳細については、[保護された Web API](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-protected-web-api-expose-scopes)に関するページを参照してください。

#### ユーザーに代わって別の Web API を呼び出す Web API

保護された Web API から、ユーザーに代わって別の Web API を呼び出すには、アプリでダウンストリームの Web API のトークンを取得する必要があります。 このような呼び出しは、"*サービス間*" 呼び出しと呼ばれることがあります。 他の Web API を呼び出す Web API では、カスタム キャッシュのシリアル化を提供する必要があります。

[Image: 別の Web API を呼び出す Web API]

詳細については、[Web API を呼び出す Web API](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-api-call-api-app-configuration) に関するページを参照してください。

#### デーモンの名前で Web API を呼び出すデーモン アプリ

長時間実行されるプロセスを含んだアプリや、ユーザーの介入なしで動作するアプリも、セキュリティで保護された Web API になんらかの形でアクセスする必要があります。 そのようなアプリでは、認証やトークンの取得にアプリの ID を使用します。 アプリの ID 証明には、クライアント シークレットまたは証明書が使用されます。

呼び出し元のアプリに代わってトークンを取得するデーモン アプリは、MSAL の[クライアント資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-acquire-token#acquiretokenforclient-api)取得メソッドを使用して作成できます。 これらのメソッドには、Microsoft Entra ID にアプリの登録を追加するクライアント シークレットが必要です。 そのうえで、そのアプリと呼び出されたデーモンとの間でシークレットが共有されます。 シークレットには、アプリケーションのパスワード、証明書アサーション、クライアント アサーションなどがあります。

[Image: 他のアプリと API によって呼び出されるデーモン アプリ]

詳細については、[Web API を呼び出すデーモン アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-app-configuration)に関するページを参照してください。

### シナリオとサポートされている認証フロー

トークンを要求するアプリケーションのシナリオを実装するには、認証フローを使用します。 アプリケーション シナリオと認証フローの間に 1 対 1 の対応関係はありません。

トークンの取得が必要なシナリオは、OAuth 2.0 認証フローにも対応します。 詳細については、「[Microsoft ID プラットフォームにおける OAuth 2.0 プロトコルと OpenID Connect プロトコル](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols)」を参照してください。

| シナリオ | 詳細なシナリオのウォークスルー | OAuth 2.0 のフローと許可 | 対象ユーザー |
| --- | --- | --- | --- |
| [Image: シングル ページ アプリ (認証コード)] | [シングルページ アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-app-configuration) | PKCE を使用した[認可コード](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) | 職場または学校アカウント、個人用アカウント、Azure Active Directory B2C (Azure AD B2C) |
| [Image: シングルページアプリ（インプリシット）] | [シングルページ アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-app-configuration) | [暗黙的](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow) | 職場または学校アカウント、個人用アカウント、Azure Active Directory B2C (Azure AD B2C) |
| [Image: ユーザーをサインインさせる Web アプリ] | [ユーザーをサインインさせる Web アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-sign-in) | [承認コード](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) | 職場または学校アカウント、個人用アカウント、Azure AD B2C |
| [Image: Web API を呼び出す Web アプリ] | [Web API を呼び出す Web アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-app-call-api-app-configuration) | [承認コード](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) | 職場または学校アカウント、個人用アカウント、Azure AD B2C |
| [Image: Web API を呼び出すデスクトップ アプリ] | [Web API を呼び出すデスクトップ アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-app-configuration) | 対話型 (PKCE を使用した[認可コード](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)を利用) | 職場または学校アカウント、個人用アカウント、Azure AD B2C |
|  |  | 統合 Windows 認証 | 職場または学校アカウント |
|  |  | [リソース所有者のパスワード](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc) | 職場または学校アカウントと Azure AD B2C |
| [Image: ブラウザーレス アプリケーション] | [ブラウザーレス アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-device-code-flow) | [デバイス コード](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-device-code) | Azure AD B2C でない職場または学校アカウント、個人用アカウント |
| [Image: Web API を呼び出すモバイル アプリ] | [Web API を呼び出すモバイル アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-mobile-app-configuration) | 対話型 (PKCE を使用した[認可コード](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)を利用) | 職場または学校アカウント、個人用アカウント、Azure AD B2C |
|  |  | [リソース所有者のパスワード](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc) | 職場または学校アカウントと Azure AD B2C |
| [Image: Web API を呼び出すデーモン アプリ] | [Web API を呼び出すデーモン アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-app-configuration) | [クライアントの資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow) | ユーザーが介在せず、Microsoft Entra 組織でのみ使用されるアプリ専用アクセス許可 |
| [Image: Web API を呼び出す Web API] | [Web API を呼び出す Web API](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-api-call-api-app-configuration) | [On-Behalf-Of](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow) | 職場または学校アカウントと個人用アカウント |

### シナリオとサポートされているプラットフォームと言語

Microsoft 認証ライブラリでは、さまざまなプラットフォームをサポートしています。

- .NET
- .NET Framework
- Java
- JavaScript
- macOS
- ネイティブ Android
- ネイティブ iOS
- Node.js
- Python

また、さまざまな言語を使用してアプリケーションをビルドすることもできます。

次の表の Windows の列で .NET と書いてある場合には、.NET Framework でも対応可能です。 後者は表を煩雑にしないため省略しています。

| シナリオ | ウィンドウズ | Linux | マック | iOS | Android |
| --- | --- | --- | --- | --- | --- |
| [シングルページ アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-app-configuration)[Image: シングル ページ アプリ認証] | [Image: MSAL.js]MSAL.js | [Image: MSAL.js]MSAL.js | [Image: MSAL.js]MSAL.js | [Image: MSAL.js] MSAL.js | [Image: MSAL.js]MSAL.js |
| [シングルページ アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-app-configuration)[Image: シングルページ アプリ暗黙] | [Image: MSAL.js]MSAL.js | [Image: MSAL.js]MSAL.js | [Image: MSAL.js]MSAL.js | [Image: MSAL.js] MSAL.js | [Image: MSAL.js]MSAL.js |
| [ユーザーをサインインさせる Web アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-sign-in)[Image: ユーザーをサインインさせる Web アプリ] | [Image: ASP.NET Core]ASP.NET Core [Image: MSAL ノード]MSAL ノード | [Image: ASP.NET Core]ASP.NET Core [Image: MSAL ノード]MSAL ノード | [Image: ASP.NET Core]ASP.NET Core [Image: MSAL ノード]MSAL ノード |  |  |
| [Web API を呼び出す Web アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-api-call-api-app-configuration)[Image: Web API を呼び出す Web アプリ] | [Image: ASP.NET Core]ASP.NET Core + [Image: MSAL.NET MSAL Java]MSAL Java[Image: MSAL Python]Flask + MSAL Python [Image: MSAL ノード]MSAL ノード | [Image: ASP.NET Core]ASP.NET Core + [Image: MSAL.NET MSAL Java]MSAL Java[Image: MSAL Python]Flask + MSAL Python [Image: MSAL ノード]MSAL ノード | [Image: ASP.NET Core]ASP.NET Core + [Image: MSAL.NET MSAL Java]MSAL Java[Image: MSAL Python]Flask + MSAL Python [Image: MSAL ノード]MSAL ノード |  |  |
| [Web API を呼び出すデスクトップ アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-app-configuration)[Image: Web API を呼び出すデスクトップ アプリ][Image: デバイス コード フロー] | [Image: .NET] MSAL.NET [Image: MSAL Java]MSAL Java[Image: MSAL Python]MSAL Python [Image: MSAL ノード]MSAL ノード | [Image: .NET] MSAL.NET [Image: MSAL Java]MSAL Java[Image: MSAL Python]MSAL Python [Image: MSAL ノード]MSAL ノード | [Image: .NET] MSAL.NET [Image: MSAL Java]MSAL Java[Image: MSAL Python]MSAL Python[Image: MSAL ノード]MSAL ノード[Image: iOS/Objective C または swift] MSAL.objc |  |  |
| [Web API を呼び出すモバイル アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-mobile-app-configuration)[Image: Web API を呼び出すモバイル アプリ] | [Image: UWP] MSAL.NET |  |  | [Image: iOS/Objective C または swift] MSAL.objc | [Image: アンドロイド] MSAL。アンドロイド |
| [デーモン アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-app-configuration)[Image: デーモン アプリ] | [Image: .NET] MSAL.NET [Image: MSAL Java]MSAL Java[Image: MSAL Python]MSAL Python [Image: MSAL ノード]MSAL ノード | [Image: .NET] MSAL.NET [Image: MSAL Java]MSAL Java[Image: MSAL Python]MSAL Python [Image: MSAL ノード]MSAL ノード | [Image: .NET] MSAL.NET [Image: MSAL Java]MSAL Java[Image: MSAL Python]MSAL Python [Image: MSAL ノード]MSAL ノード |  |  |
| [Web API を呼び出す Web API](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-api-call-api-app-configuration)[Image: Web API を呼び出す Web API] | [Image: ASP.NET Core]ASP.NET Core + [Image: MSAL.NET MSAL Java]MSAL Java[Image: MSAL Python]MSAL Python [Image: MSAL ノード]MSAL ノード | [Image: .NET]ASP.NET Core + [Image: MSAL.NET MSAL Java]MSAL Java[Image: MSAL Python]MSAL Python [Image: MSAL ノード]MSAL ノード | [Image: .NET]ASP.NET Core + [Image: MSAL.NET MSAL Java]MSAL Java[Image: MSAL Python]MSAL Python [Image: MSAL ノード]MSAL ノード |  |  |

詳細については、「[Microsoft ID プラットフォームの認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/authentication-national-cloud"} -->
## Microsoft Entra の認証と各国のクラウド - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud
- Service: identity-platform
- Article date: 2025-01-15
- Summary: 各国のクラウドのアプリ登録と認証エンドポイントについて説明します。

各国のクラウドは、物理的に分離された Azure のインスタンスです。 Azure のこれらのリージョンは、データ所在地、主権、およびコンプライアンス要件が地理的境界内で確実に守られるように設計されています。

グローバル Azure クラウドを含め、Microsoft Entra ID は次の各国のクラウドにデプロイされています。

- Azure Government（アジュール・ガバメント）
- 21Vianet が運用する Microsoft Azure
- Azure Germany ([2021 年 10 月 29 日は閉鎖](https://www.microsoft.com/cloud-platform/germany-cloud-regions))。 Azure Germany の移行について詳しくは、こちらをご覧ください。

個々の国内クラウドとグローバル Azure クラウドはクラウド *インスタンスです*。 各クラウド インスタンスは他のクラウド インスタンスとは異なり、独自の環境と *エンドポイントを持ちます*。 クラウド固有のエンドポイントには、OAuth 2.0 アクセス トークンと OpenID Connect ID トークン要求エンドポイント、アプリの管理とデプロイのための URL が含まれています。

アプリを開発する場合は、アプリケーションをデプロイするクラウド インスタンスのエンドポイントを使用します。

### アプリ登録エンドポイント

各国のクラウドには、それぞれ別個の Azure portal があります。 各国のクラウドでアプリケーションを Microsoft ID プラットフォームに統合するには、その環境に固有の各 Azure Portal で個別にアプリケーションを登録する必要があります。

注

Microsoft Entra ゲスト アカウントを持つ別のナショナル クラウドのユーザーは、コスト管理と請求機能にアクセスして EA 登録を管理することはできません。 次の表は、各国のクラウドごとにアプリケーションを登録するために使用される Microsoft Entra エンドポイントのベース URL の一覧を示しています。

| 各国のクラウド | Azure portal エンドポイント |
| --- | --- |
| 米国政府の Azure portal | `https://portal.azure.us` |
| 21Vianet が運営する中国の Azure portal | `https://portal.azure.cn` |
| Azure portal (グローバル サービス) | `https://portal.azure.com` |

### アプリケーション エンドポイント

アプリケーションの認証エンドポイントを見つけることができます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. **Entra ID**&gt;**App 登録**を参照してください。
3. 上部のメニューで [ **エンドポイント** ] を選択します。

    **[エンドポイント]** ページが表示され、アプリケーションの認証エンドポイントが表示されます。

    アプリケーション **(クライアント) ID** と組み合わせて使用している認証プロトコルと一致するエンドポイントを使用して、アプリケーションに固有の認証要求を作成します。

### Microsoft Entra の認証エンドポイント

各国のクラウドはすべて、各環境で別個にユーザーを認証し、別個の認証エンドポイントを備えています。

次の表は、各国のクラウドごとにトークンを取得するために使用される Microsoft Entra エンドポイントのベース URL の一覧を示しています。

| 各国のクラウド | Microsoft Entra の認証エンドポイント |
| --- | --- |
| 米国政府のMicrosoft Entra ID | `https://login.microsoftonline.us` |
| 21Vianet が運営する中国の Microsoft Entra | `https://login.partner.microsoftonline.cn` |
| Microsoft Entra ID (グローバル サービス) | `https://login.microsoftonline.com` |

適切なリージョン固有のベース URL を使用して、Microsoft Entra 承認またはトークン エンドポイントへの要求を構成できます。 たとえば、グローバル Azure の場合:

- 承認共通エンドポイントは `https://login.microsoftonline.com/common/oauth2/v2.0/authorize` です。
- トークン共通エンドポイントは `https://login.microsoftonline.com/common/oauth2/v2.0/token` です。

シングルテナント アプリケーションの場合は、前の URL にある "common" をテナント ID またはテナント名に置き換えます。 たとえば `https://login.microsoftonline.com/contoso.com` です。

### Azure Germany (Microsoft Cloud Deutschland)

Azure Germany からアプリケーションを移行していない場合は、 [Microsoft Entra の情報に従って Azure Germany からの移行](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/ms-cloud-germany-transition-azure-ad) を開始します。

### Microsoft Graph API

国内クラウド環境で Microsoft Graph API を呼び出す方法については、 [国内クラウドデプロイの Microsoft Graph](https://learn.microsoft.com/ja-jp/graph/deployments) にアクセスしてください。

グローバル Azure クラウドのサービスや機能の中には、各国のクラウドのような他のクラウド インスタンスでは利用できないものがあります。

特定のクラウド インスタンスで使用できるサービスと機能を確認するには、「 [リージョン別に利用可能な製品](https://azure.microsoft.com/global-infrastructure/services/?products=all&amp;regions=usgov-non-regional,us-dod-central,us-dod-east,usgov-arizona,usgov-iowa,usgov-texas,usgov-virginia,china-non-regional,china-east,china-east-2,china-north,china-north-2,germany-non-regional,germany-central,germany-northeast)」を参照してください。

Microsoft ID プラットフォームを使用してアプリケーションを構築する方法については、 [認証コード フローを使用したシングルページ アプリケーション (SPA) のチュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-angular-auth-code)に従ってください。 具体的には、このアプリはユーザーをサインインさせ、Microsoft Graph API を呼び出すためのアクセス トークンを取得します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/authentication-vs-authorization"} -->
## 認証と承認 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-vs-authorization
- Service: identity-platform
- Article date: 2025-03-21
- Summary: 認証、承認、および Microsoft ID プラットフォームが開発者向けにこれらのプロセスを簡素化する方法の基礎について説明します。

この記事では、認証と承認を定義します。 また、多要素認証と、Microsoft ID プラットフォームを使用して Web アプリ、Web API、または保護された Web API を呼び出すアプリのユーザーを認証および認可する方法についても簡単に説明します。 よく知らない用語がある場合は、[用語集](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary)または基本的な概念を説明する [Microsoft ID プラットフォームの動画](https://learn.microsoft.com/ja-jp/entra/identity-platform/identity-videos)をご覧ください。

### 認証

"*認証*" は、ユーザーが身元を証明するプロセスです。 これは、ユーザーまたはデバイスの ID の検証によって実現されます。 *AuthN* と短縮される場合があります。 Microsoft ID プラットフォームでは、認証の処理に [OpenID Connect](https://openid.net/connect/) プロトコルが使用されます。

### 認可

*承認*は、認証された利用者に対し、何かを実行する権限を付与する行為です。 アクセスが許可されるデータと、そのデータで実行できる操作を指定します。 承認は *AuthZ* と短縮される場合があります。 Microsoft ID プラットフォームは、リソース所有者に承認を処理するために [OAuth 2.0](https://oauth.net/2/) プロトコルを使用する機能を提供しますが、Microsoft クラウドには、[Microsoft Entra 組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)、[Azure RBAC](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/overview)、Exchange RBAC などの他の承認システムもあります。

### 多要素認証

"*多要素認証*" とは、アカウントに別の認証要素を追加する操作です。 これは、ブルート フォース攻撃から保護するためによく使用されます。 *MFA* または *2FA* と短縮される場合があります。 [Microsoft Authenticator](https://support.microsoft.com/account-billing/set-up-the-microsoft-authenticator-app-as-your-verification-method-33452159-6af9-438f-8f82-63ce94cf3d29) は、2 要素認証を処理するためのアプリとして使用できます。 詳細については、「[多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks)」を参照してください。

### Microsoft ID プラットフォームを使用した認証と承認

それぞれ独自のユーザー名とパスワードの情報を保持するアプリを作成した場合、複数のアプリにまたがってユーザーを追加または削除するときに管理上の負担が大きくなります。 アプリでは、代わりにその責任を一元化された ID プロバイダーに委任できます。

Microsoft Entra ID は、クラウド内の一元化された ID プロバイダーです。 認証と承認をこれに委任することで、次のようなシナリオが可能になります。

- ユーザーが特定の場所にいることを求める条件付きアクセス ポリシー。
- ユーザーが特定のデバイスを所有していることを要求する多要素認証。
- ユーザーが一度サインインした後、同じ一元化されたディレクトリを共有するすべての Web アプリに自動的にサインインできるようにする。 この機能は、"*シングル サインオン (SSO)* " と呼ばれます。

Microsoft ID プラットフォームでは、ID をサービスとして提供することで、アプリケーション開発者を対象とする承認と認証が簡略化されます。 コーディングを迅速に開始できるように、さまざまなプラットフォーム用の業界標準プロトコルとオープンソース ライブラリがサポートされています。 これにより、開発者は、すべての Microsoft ID にサインインするアプリケーションの作成、[Microsoft Graph](https://developer.microsoft.com/graph/) を呼び出すためのトークンの取得、Microsoft API へのアクセス、または開発者が作成したその他の API へのアクセスを行うことができます。

次の動画では、Microsoft ID プラットフォームと、先進認証の基本について説明します。

Microsoft ID プラットフォームで使用されるプロトコルの比較を次に示します。

- **OAuth と OpenID Connect**:このプラットフォームでは、OAuth が承認に使用され、OpenID Connect (OIDC) が認証に使用されます。 OpenID Connect は OAuth 2.0 に基づいて構築されているため、これら 2 つの間では用語とフローが似ています。 さらに、(OpenID Connect を使用して) ユーザーを認証することと、(OAuth 2.0 を使用して) ユーザーが所有する保護されたリソースにアクセスするための承認を得ることを、1 回の要求で行うこともできます。 詳細については、[OAuth 2.0 と OpenID Connect プロトコル](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols)および [OpenID Connect プロトコル](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc)に関するページを参照してください。
- **OAuth と SAML**:このプラットフォームでは、OAuth 2.0 が承認に使用され、SAML が認証に使用されます。 これらのプロトコルを一緒に使用することで、ユーザーの認証および保護されたリソースにアクセスするための承認の取得の両方を行う方法の詳細については、「[Microsoft ID プラットフォームと OAuth 2.0 SAML ベアラー アサーション フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-token-exchange-saml-oauth)」を参照してください。
- **OpenID Connect と SAML**:このプラットフォームでは OpenID Connect と SAML の両方が、ユーザーを認証し、シングル サインオンを有効にするために使用されます。 SAML 認証は一般的に、Microsoft Entra ID にフェデレーションされた Active Directory フェデレーション サービス (AD FS) などの ID プロバイダーと一緒に使用されるため、エンタープライズ アプリケーションで多く使用されます。 OpenID Connect は一般的に、モバイル アプリ、Web サイト、Web API など、純粋にクラウド内にあるアプリに対して使用されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/authorization-basics"} -->
## 承認の基本 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/authorization-basics
- Service: identity-platform
- Article date: 2024-08-25
- Summary: Microsoft ID プラットフォームの承認の基本について説明します。

**承認** (*AuthZ* と省略されることもあります) は、リソースまたは機能へのアクセスを評価できるようにするアクセス許可を設定するため使用されます。 これに対し、**認証** (*AuthN* と省略されることもあります) は、ユーザーまたはサービスのようなエンティティが、主張する本人であることを証明することに重点を置いています。

承認には、エンティティがアクセスできる機能、リソース、またはデータの指定を含めることができます。 承認では、データに対して実行できる処理も指定されます。 この承認アクションは、多くの場合 "アクセス制御" と呼ばれます。

認証と承認は、ユーザーのみに限定されない概念です。 サービスまたはデーモン アプリケーションは、多くの場合、特定のユーザーの代わりではなく、それら自身としてリソースに対する要求を行うように構築されます。 この記事では、ユーザーまたはアプリケーションのいずれかを示すために "エンティティ" という用語が使用されます。

### 承認方法

承認を処理するいくつかの一般的な方法があります。 [ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-rbac-for-developers)は、Microsoft ID プラットフォームを使用する、現在最も一般的な方法です。

#### 承認としての認証

おそらく承認の最も単純な形式は、要求を行うエンティティが認証されているかどうかに基づいてアクセスを許可または拒否することです。 要求元は、自分が本人であることを証明できる場合、保護されたリソースまたは機能にアクセスできます。

#### アクセス制御リスト

アクセス制御リスト (ACL) を使用した承認では、リソースまたは機能へのアクセスが許可されている、または許可されていない特定のエンティティの明示的なリストを保持する必要があります。 ACL では、承認としての認証よりも細かい制御が可能になりますが、エンティティの数が増えるにつれて管理が困難になります。

#### ロールベースのアクセス制御

ロールベースのアクセス制御 (RBAC) は、アプリケーションで承認を適用するためのおそらく最も一般的な方法です。 RBAC を使用すると、あるエンティティが実行できるアクティビティの種類を記述するためにロールが定義されます。 アプリケーション開発者は、個々のエンティティではなくロールに対してアクセスを許可します。 その後管理者は、さまざまなエンティティにロールを割り当てて、どのエンティティがどのリソースと機能にアクセスできるかを制御できます。

高度な RBAC 実装では、ロールがアクセス許可のコレクションにマップされることがあり、このときアクセス許可には実行できるアクションやアクティビティが細かく記述されます。 ロールはその後、アクセス許可の組み合わせとして構成されます。 エンティティの全体的なアクセス許可セットを計算するには、エンティティを割り当てる先の各種ロールに付与するアクセス許可を結合します。 このアプローチの好例として、Azure サブスクリプション内のリソースへのアクセスを制御する RBAC 実装が挙げられます。

注

[アプリケーション RBAC](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-rbac-for-developers) は [Azure RBAC](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/overview) および [Microsoft Entra RBAC](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/custom-overview#understand-azure-ad-role-based-access-control) とは異なります。 Azure カスタム ロールと組み込みロールはどちらも Azure RBAC の一部であり、Azure リソースの管理に役立ちます。 Microsoft Entra RBAC を使用すると、Microsoft Entra リソースを管理できます。

#### 属性ベースのアクセス制御

属性ベースのアクセス制御 (ABAC) は、よりきめ細かいアクセス制御のメカニズムです。 この方法では、エンティティ、アクセス対象のリソース、現在の環境にルールが適用されます。 ルールによって、リソースと機能へのアクセスのレベルが決まります。 たとえば、マネージャーであるユーザーのみが、営業日の午前 9 時から午後 5 時までの時間帯に "営業時間中にマネージャーのみ" というメタデータ タグで識別されたファイルにアクセスできるようにすることができます。 この場合、アクセスは、ユーザーの属性 (マネージャーとしてのステータス)、リソースの属性 (ファイルのメタデータ タグ)、環境属性 (現在の時刻) を調べることによって決定されます。

ABAC の利点の 1 つは、ルールと条件の評価によってよりきめ細かい動的なアクセス制御を実現でき、具体的なロールと RBAC 割り当てを大量に作成せずに済むことです。

Microsoft Entra ID で ABAC を実現する 1 つの方法は、[動的メンバーシップ グループ](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-create-rule)を使用することです。 動的グループを使用すると、管理者は必要な値を持つ特定のユーザー属性に基づいて、ユーザーをグループに動的に割り当てることができます。 たとえば、作成者グループを作成して、作成者という役職を持つすべてのユーザーを作成者グループに動的に割り当てることができます。 動的グループを承認のための RBAC と組み合わせて使用して、ロールをグループにマップし、ユーザーをグループに動的に割り当てることができます。

[Azure ABAC](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/conditions-overview) は、現在利用できる ABAC ソリューションの一例です。 Azure ABAC は、Azure RBAC を基盤としたものであり、特定のアクションのコンテキストにおける属性に基づいたロールの割り当て条件を追加することにより構築されます。

### 承認の実装

承認ロジックは多くの場合、アクセス制御が必要なアプリケーションまたはソリューション内に実装されます。 多くの場合、アプリケーション開発プラットフォームには、承認の実装を簡略化するミドルウェアまたはその他の API ソリューションが提供されています。 例としては、ASP.NET の [AuthorizeAttribute](https://learn.microsoft.com/ja-jp/aspnet/core/security/authorization/simple?view=aspnetcore-5.0&preserve-view=true) や Angular の [Route Guards](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-sign-in?tabs=angular2#sign-in-with-a-pop-up-window) の使用などがあります。

認証対象のエンティティに関する情報に依存した承認方法の場合、アプリケーションでは認証時に交換される情報が評価されます。 たとえば、[セキュリティ トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-tokens)内に指定された情報を使用します。 承認のためにトークンからの情報を使用する予定の場合は、[クレームの検証を通じてアプリを適切にセキュリティで保護する方法に関するこちらのガイダンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-validation)に従うことをお勧めします。 セキュリティ トークンに含まれていない情報については、アプリケーションが外部リソースに対して追加の呼び出しを行う場合があります。

開発者がアプリケーション内に承認ロジックを完全に埋め込むことが絶対に必要というわけではありません。 代わりに、専用の承認サービスを使用して、承認の実装と管理を一元化することができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/azure-active-directory-graph-app-manifest-deprecation"} -->
## アプリ マニフェスト (Azure AD Graph 形式)の廃止 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/azure-active-directory-graph-app-manifest-deprecation
- Service: identity-platform
- Article date: 2024-09-18
- Summary: アプリ マニフェスト (Azure AD Graph 形式) の廃止と新しい形式での属性の違いについて説明します。

Azure AD Graph の廃止に伴い、アプリケーション マニフェストの Azure AD Graph 形式は廃止され、Microsoft Entra 管理センターではアプリ マニフェストが Microsoft Graph 形式で表示されます。 アプリ マニフェストの移行がユーザー エクスペリエンスにどのような影響を与えるかについて詳しくは、この記事をお読みください。

重要

個人用の Microsoft アカウント (MSA アカウント) に登録されたアプリは、この廃止の対象外です。 個人の MSA アカウントに登録されたアプリは、追って通知があるまで、Microsoft Entra 管理センターで Azure AD Graph 形式のアプリ マニフェストを引き続き管理します。

### 移行日

2024 年 6 月 13 日から 9 月 16 日まで、Microsoft Entra 管理センターの **アプリ登録** マニフェスト ページでは、Azure AD Graph 形式と Microsoft Graph 形式の両方でアプリ マニフェストを表示、編集、アップロード、ダウンロードできる新しいタブ付きエクスペリエンスが開始されました。

重要

新しいタブ付きエクスペリエンスは、エクスペリエンスの品質を確保するために、Microsoft Entra ユーザーにバッチでロールアウトされます。 新しいエクスペリエンスはすぐには表示されない場合があります。

2025 年 1 月 7 日以降、Microsoft Entra 管理センターの [アプリ **登録** マニフェスト] ページで Azure AD Graph アプリ マニフェストを表示、保存、アップロード、またはダウンロードすることはできません。

### アプリ マニフェストの移行はユーザー エクスペリエンスにどのような影響を与えますか?

アプリマニフェストを表示、編集、保存しない場合は、この移行はワークフローに影響しません。

アプリ マニフェストを表示または編集すると、 Azure AD Graph 形式と Microsoft Graph 形式の属性の違いに気付きます。 [Microsoft Graph 形式のリファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-microsoft-graph-app-manifest)に従って、アプリ マニフェストの表示と編集を開始することをお勧めします。

ワークフローで後で使用するためにソース リポジトリにマニフェストを保存する必要がある場合は、 Azure AD Graph 形式のアプリ マニフェストを Microsoft Graph 形式に変換する必要があります。

### Azure AD Graph と Microsoft Graph 形式の属性の違い

Azure AD Graph アプリのマニフェスト属性のほとんどは同じままです。 ただし、次の Azure AD Graph アプリ マニフェスト属性は、Microsoft Graph マニフェストで非推奨、名前変更、または再配置されています。

| Azure AD マニフェスト属性 | Microsoft Graph マニフェスト |
| --- | --- |
| `acceptMappedClaims` | `acceptMappedClaims` 属性の `api` プロパティとして再配置された |
| `accessTokenAcceptedVersion` | `requestedAccessTokenVersion` 属性の `api` プロパティとして再配置され、名前が変更された |
| `allowPublicClient` | `isFallbackPublicClient` という名前に変更されました |
| `errorUrl` | 非推奨/サポート終了 |
| `informationalUrls` | `info` という名前に変更されました |
| `knownClientApplications` | `api` 属性のプロパティとして再配置された |
| `logoUrl` | `info` 属性のプロパティとして再配置された |
| `logoutUrl` | `logoutUrl` 属性のプロパティ `web` として再配置された |
| `name` | `displayName` |
| `oauth2AllowIdTokenImplicitFlow` | `web` 属性内の `implicitGrantSettings` プロパティの `enableIdTokenIssuance` プロパティに移動し、名前が変更されました |
| `oauth2AllowImplicitFlow` | `web` 属性内で、プロパティ `implicitGrantSettings` のプロパティ `enableAccessTokenIssuance` に移動され、名前が変更されました |
| `oauth2Permissions` | `oauth2PermissionScopes` 属性の `api` プロパティとして再配置され、名前が変更された |
| `preAuthorizedApplications` | `preAuthorizedApplications` 属性の `api` プロパティとして再配置された |
| `replyUrlsWithType` | 複数の属性でプロパティ `redirectUris` として名前が変更された: `web` 属性、`spa` 属性、`publicClient` 属性 |
| `signInUrl` | `homePageUrl` 属性のプロパティ `web` として再配置され、名前変更された |
| `trustedCertificateSubjects` | これは Microsoft の内部プロパティです。 ポータルには MS Graph アプリ マニフェストの v1.0 バージョンが表示されますが、このプロパティは MS Graph アプリ マニフェストのベータ 版にのみ存在します。 Microsoft Entra 管理センターで Azure AD Graph アプリ マニフェストを使用して、このプロパティの編集を続けてください。 Azure AD Graph アプリ マニフェストを廃止する前に、Microsoft Entra 管理センターで MS Graph アプリ マニフェストのベータ版を公開します。 |

### アプリ マニフェストの形式を確認するにはどうすればよいですか?

アプリ マニフェストが Azure AD Graph 形式か Microsoft Graph 形式かを、それに含まれる属性で確認できます。 たとえば、

- アプリ マニフェストに属性 `replyUrlsWithType` がある場合、そのアプリは Azure AD Graph 形式です。
- アプリ マニフェストに属性 `implicitGrantSettings` がある場合、そのアプリは Microsoft Graph 形式です。

### Azure AD Graph 形式のアプリ マニフェストを Microsoft Graph 形式に変換する

アプリ マニフェストを Azure AD Graph 形式で保存していて、それを Microsoft Graph 形式に変換する場合は、次の手順を実行します。

2024 年 6 月 13 日から 2025 年 1 月 7 日までの間に、以下の手順に従い、ポータルを使用して Azure AD Graph 形式のアプリ マニフェストを Microsoft 形式に変換できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com/)に、少なくとも[アプリケーション開発者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)としてサインインします。
2. **Entra ID**&gt;**アプリ登録**に移動します。
3. [ **新しい登録** ] を選択し、新しいアプリの登録を作成します。
4. そのアプリケーションの **[マニフェスト** ] ページで、[ **Azure AD Graph アプリ マニフェスト** ] タブを選択します。
5. 使用している Azure AD Graph 形式でアプリ マニフェストをアップロードします。
6. **Microsoft Graph アプリ マニフェスト** タブを選択します。
7. [ **ダウンロード**] を選択します。

2025 年 1 月 7 日以降、Microsoft Entra 管理センターでは、Azure AD Graph 形式のアプリ マニフェストはサポートされなくなります。 ただし、手動で変換を実行することもできます。

1. **Entra ID**&gt;**アプリ登録**に移動します。
2. [ **新しい登録** ] を選択し、新しいアプリの登録を作成します。
3. アプリ マニフェストは、既定値を使用して新しい形式で作成されます。
4. Azure AD Graph 形式のアプリ マニフェストの各属性を 1 つずつ確認し、Microsoft Graph 形式のアプリ マニフェスト内の対応する属性をその値と一致するように編集します。

    1. 属性が Azure AD Graph マニフェストと Microsoft Graph マニフェストの属性の違いに記載されている場合は、Microsoft Graph アプリ マニフェストで新しい属性の値を正常に編集できるように、古い属性と新しい属性の構文とセマンティクスを理解する必要があります。
    2. 属性が Azure AD Graph マニフェストと Microsoft Graph マニフェストの属性の違いに 記載されていないが、Microsoft Graph アプリ マニフェストで対応する属性が見つからない場合、この属性は非推奨になっている可能性が高く、この属性を破棄できます。
    3. その他のすべての属性については、Azure AD Graph アプリ マニフェストの属性の値をコピーし、Microsoft Graph アプリ マニフェストの属性の値に貼り付けることができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/certificate-credentials"} -->
## Microsoft ID プラットフォームの証明書資格情報 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials
- Service: identity-platform
- Article date: 2025-01-04
- Summary: この記事では、アプリケーションを認証するための証明書資格情報の登録と使用について説明します。

Microsoft ID プラットフォームでは、OAuth 2.0 [クライアント資格情報付与](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)フローや [On-Behalf-Of](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow) (OBO) フローなど、クライアント シークレットを使用できるあらゆる場所で、認証用の独自の資格情報をアプリケーションで使用することが許可されています。

アプリケーションが認証を行うために使用できる資格情報の 1 つの形式は、アプリケーションが所有する証明書を使用して署名された [JSON Web トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-tokens#json-web-tokens-and-claims) (JWT) アサーションです。 これについては、クライアント認証オプションの`private_key_jwt`仕様」を参照してください。

アプリケーションの資格情報として別の id プロバイダーによって発行された JWT の使用に関心がある場合は、[ワークロード IDフェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)でフェデレーションポリシーを設定する方法を参照してください。

### アサーションの形式

アサーションを計算するには、自分が選択した言語の多数ある JWT ライブラリの中からいずれかを使用できます。[MSAL は、`.WithCertificate()` のこのような使用をサポートしています](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/msal-net-client-assertions)。 この情報は、トークンによって**ヘッダー**、**要求**、および**署名**で伝達されます。

#### ヘッダー

| パラメーター | 注記 |
| --- | --- |
| `alg` | **PS256** である必要があります |
| `typ` | **JWT** です |
| `x5t#S256` | X.509 証明書の DER エンコーディングの Base64url でエンコードした SHA-256 サムプリント。 |

#### 要求 (ペイロード)

| 要求の種類 | 値 | 説明 |
| --- | --- | --- |
| `aud` | `https://login.microsoftonline.com/{tenantId}/oauth2/v2.0/token` | "aud" (対象ユーザー) 要求では、JWT が意図する受信者 (ここでは Microsoft Entra ID) を指定します。[\[RFC 7519、セクション 4.1.3\]](https://tools.ietf.org/html/rfc7519#section-4.1.3) を参照してください。 この場合、その受信者はログイン サーバー (`login.microsoftonline.com`) です。 |
| `exp` | 1601519414 | "exp" (有効期限) 要求は、それ以降 JWT の処理を受け入れることが**できなくなる**時刻を指定します。 [\[RFC 7519、セクション 4.1.4\]](https://tools.ietf.org/html/rfc7519#section-4.1.4) を参照してください。 これにより、そのときまでアサーションを使用できるようになるため、間隔を短く (最大でも `nbf` の 5 ～ 10 分後に) してください。 Microsoft Entra ID では、現在 `exp` の時刻に対して制限は設定されていません。 |
| `iss` | {クライアントID} | "iss" (発行者) 要求では、JWT を発行したプリンシパル (この場合はクライアント アプリケーション) を指定します。 GUID (アプリケーション ID) を使用します。 |
| `jti` | (Guid) | "jti" (JWT ID) 要求は、JWT の一意の識別子を提供します。 識別子の値は、同じ値が誤って異なるデータ オブジェクトに割り当てられる可能性が無視できるほど低くなる方法で割り当てる**必要があります**。複数の発行者を使用するアプリケーションの場合は、異なる発行者が生成した値が競合しないように防ぐ必要もあります。 "jti" 値は大文字と小文字が区別される文字列です。 [\[RFC 7519、セクション 4.1.7\]](https://tools.ietf.org/html/rfc7519#section-4.1.7) |
| `nbf` | 1601519114 | "nbf" (指定時刻よりも後) 要求では、指定した時刻よりも後に JWT の処理を受け入れることができるようになります。 [\[RFC 7519、セクション 4.1.5\]](https://tools.ietf.org/html/rfc7519#section-4.1.5) 現在の時刻を使用するのが適切です。 |
| `sub` | {クライアントID} | "sub" (主題) 要求では、JWT の件名 (この場合はお使いのアプリケーション) を指定します。 `iss` と同じ値を使用します。 |
| `iat` | 1601519114 | "iat" (発行時刻) 要求では、JWT が発行された時刻を指定します。 この要求を使用して、JWT の経過時間を特定できます。 [\[RFC 7519、セクション 4.1.5\]](https://tools.ietf.org/html/rfc7519#section-4.1.5) |

#### 署名

署名は、[JSON Web トークン RFC7519 仕様](https://tools.ietf.org/html/rfc7519)の説明に従って証明書を適用することによって計算されます。 PSS パディングを使用します。

### デコードされた JWT アサーションの例

```JSON
{
  "alg": "PS256",
  "typ": "JWT",
  "x5t#S256": "A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u"
}
.
{
  "aud": "https: //login.microsoftonline.com/contoso.onmicrosoft.com/oauth2/v2.0/token",
  "exp": 1484593341,
  "iss": "aaaabbbb-0000-cccc-1111-dddd2222eeee",
  "jti": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
  "nbf": 1484592741,
  "sub": "aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb"
}
.
"A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u..."
```

### エンコードされた JWT アサーションの例

次の文字列は、エンコードされたアサーションの例です。 よく見ると、ドット (`.`) で区切られた 3 つのセクションがあることがわかります。

- 最初のセクションは、"*ヘッダー*" をエンコードしています。
- 2 番目のセクションは、"*要求*" (ペイロード) をエンコードしています。
- 最後のセクションは、最初の 2 つのセクションのコンテンツからの証明書を使用して計算された "*署名*" です。

```
"eyJhbGciOiJQUzI1NiIsIng1dCNTMjU2IjoiZ3g4dEd5c3lqY1JxS2pGUG5kN1JGd3Z3WkkwIn0.eyJhdWQiOiJodHRwczpcL1wvbG9naW4ubWljcm9zb2Z0b25saW5lLmNvbVwvam1wcmlldXJob3RtYWlsLm9ubWljcm9zb2Z0LmNvbVwvb2F1dGgyXC90b2tlbiIsImV4cCI6MTQ4NDU5MzM0MSwiaXNzIjoiOTdlMGE1YjctZDc0NS00MGI2LTk0ZmUtNWY3N2QzNWM2ZTA1IiwianRpIjoiMjJiM2JiMjYtZTA0Ni00MmRmLTljOTYtNjVkYmQ3MmMxYzgxIiwibmJmIjoxNDg0NTkyNzQxLCJzdWIiOiI5N2UwYTViNy1kNzQ1LTQwYjYtOTRmZS01Zjc3ZDM1YzZlMDUifQ.
Gh95kHCOEGq5E_ArMBbDXhwKR577scxYaoJ1P{a lot of characters here}KKJDEg"
```

### Microsoft ID プラットフォームに証明書を登録する

次のいずれかの方法を使用して、Microsoft Entra 管理センター経由で Microsoft ID プラットフォームのクライアント アプリケーションに証明書資格情報を関連付けることができます。

#### 証明書ファイルのアップロード

クライアント アプリケーションの **[アプリの登録]** タブで、次を実行します。

1. **[証明書とシークレット]**、&gt; の順に選択します。
2. **[証明書のアップロード]** を選択し、アップロードする証明書ファイルを選択します。
3. **[追加]** を選択します。 証明書がアップロードされると、サムプリント、開始日、有効期限の値が表示されます。

#### アプリケーション マニフェストの更新

証明書を取得した後、これらの値を計算します。

- `$base64Thumbprint` - Base64 でエンコードされた証明書ハッシュの値
- `$base64Value` - Base64 でエンコードされた証明書生データの値

GUID を指定して、アプリケーション マニフェストでキーを特定します (`$keyId`)。

クライアント アプリケーションの Azure アプリ登録で、以下を実行します。

1. **[マニフェスト]** を選択して、アプリケーション マニフェストを開きます。
2. Microsoft Graph アプリ マニフェストを選択します。
3. 次のスキーマを使用して、*keyCredentials* プロパティを新しい証明書情報に置き換えます。

    ```JSON
    "keyCredentials": [
        {
            "customKeyIdentifier": "$base64Thumbprint",
            "keyId": "$keyid",
            "type": "AsymmetricX509Cert",
            "usage": "Verify",
            "key":  "$base64Value"
        }
    ]
    ```
4. 編集内容をアプリケーション マニフェストに保存した後、そのマニフェストを Microsoft ID プラットフォームにアップロードします。

    `keyCredentials` プロパティは複数値であるため、複数の証明書をアップロードして、高度なキー管理を行うこともできます。

### クライアント アサーションの使用

クライアント アサーションは、クライアント シークレットが使用されるあらゆる場所で使用できます。 たとえば、[認証コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)では、`client_secret` を渡して、要求がアプリから送信されていることを証明することができます。 これを `client_assertion` パラメーターと `client_assertion_type` パラメーターに置き換えることができます。

| パラメーター | 値 | 説明 |
| --- | --- | --- |
| `client_assertion_type` | `urn:ietf:params:oauth:client-assertion-type:jwt-bearer` | これは固定値であり、証明書の資格情報を使用していることを示します。 |
| `client_assertion` | `JWT` | これは、上記で作成した JWT です。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/claims-challenge"} -->
## 要求のチャレンジ、クレーム要求、およびクライアントの能力 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge
- Service: identity-platform
- Article date: 2024-04-10
- Summary: Microsoft ID プラットフォームのクレーム チャレンジ、クレーム要求、およびクライアントの機能についての説明。

*クレーム チャレンジ*とは、API から送信される応答であり、クライアント アプリケーションによって送信されたアクセス トークンのクレームが不十分であることを示します。 これは、トークンがその API に設定された条件付きアクセス ポリシーを満たしていないか、アクセス トークンが取り消されていることが原因である可能性があります。

"クレーム要求" はクライアント アプリケーションによって行われ、ユーザーを ID プロバイダーにリダイレクトして、満たされていないその他の要件を満たすクレームを含む新しいトークンを取得します。

[継続的アクセス評価 (CAE)](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-continuous-access-evaluation) や[条件付きアクセス認証コンテキスト](https://techcommunity.microsoft.com/blog/identity/granular-conditional-access-for-sensitive-data-and-actions/1751775)などの強化されたセキュリティ機能を使用するアプリケーションは、クレーム チャレンジを処理できるように準備する必要があります。

アプリケーションは、サービスの呼び出しでクライアントの機能を宣言する場合にのみ、[Microsoft Graph](https://learn.microsoft.com/ja-jp/graph/overview) などの一般的なサービスからのクレーム チャレンジを受け取ります。

### クレーム チャレンジ ヘッダーの書式

クレーム チャレンジは、提示された[アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)が承認されない場合に API によって返される `www-authenticate` ヘッダーとしてのディレクティブであり、代わりに適切な機能がある新しいアクセス トークンが必要です。 クレーム チャレンジは複数の部分 (応答の HTTP 状態コードと `www-authenticate` ヘッダー) で構成されています。このヘッダー自体にも複数の部分があり、クレーム ディレクティブが含まれている必要があります。

次に例を示します。

```https
HTTP 401; Unauthorized

www-authenticate =Bearer realm="", authorization_uri="https://login.microsoftonline.com/common/oauth2/authorize", error="insufficient_claims", claims="eyJhY2Nlc3NfdG9rZW4iOnsiYWNycyI6eyJlc3NlbnRpYWwiOnRydWUsInZhbHVlIjoiY3AxIn19fQ=="
```

**HTTP 状態コード**: **401 Unauthorized** である必要があります。

次のものを含む **www-authenticate 応答ヘッダー**。

| パラメーター | 必須/省略可能 | 説明 |
| --- | --- | --- |
| 認証の種類 | 必須 | **ベアラー**である必要があります。 |
| Realm | 省略可能 | アクセスされるテナント ID またはテナント ドメイン名 (たとえば、microsoft.com)。 認証が[共通エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-convert-app-to-be-multi-tenant#update-your-code-to-send-requests-to-common)を通過する場合は、空の文字列である必要があります。 |
| `authorization_uri` | 必須 | 必要に応じて対話型認証を実行できる `authorize` エンドポイントの URI。 領域で指定する場合、テナント情報を authorization\_uri に含める必要があります。 領域が空の文字列である場合、authorization\_uri は[共通エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-convert-app-to-be-multi-tenant#update-your-code-to-send-requests-to-common)に対して存在する必要があります。 |
| `error` | 必須 | クレーム チャレンジを生成する必要がある場合は、"insufficient\_claims" である必要があります。 |
| `claims` | エラーが "insufficient\_claims" の場合は必須です。 | Base 64 でエンコードされた[クレーム要求](https://openid.net/specs/openid-connect-core-1_0.html#ClaimsParameter)を含む、引用符で囲まれた文字列。 クレーム要求は、JSON オブジェクトのトップ レベルにある"access\_token" のクレームを要求する必要があります。 値 (要求されたクレーム) はコンテキストに依存します。このドキュメントで後ほど指定します。 サイズ上の理由から、証明書利用者アプリケーションは、base64 エンコードの前に JSON のミニファイ処理を行う必要があります。 上記の例の未加工の JSON は `{"access_token":{"acrs":{"essential":true,"value":"cp1"}}}` です。 |

**401** 応答には、複数の `www-authenticate` ヘッダーが含まれる場合があります。 前の表のすべてのフィールドが、同じ `www-authenticate` ヘッダー内に含まれている必要があります。 クレーム チャレンジを含む `www-authenticate` ヘッダーには、他のフィールドを含めることが "*できます*"。 ヘッダー内のフィールドは順序指定されません。 RFC 7235 に従って、各パラメーター名は、認証スキームのチャレンジごとに 1 回だけ出現する必要があります。

### クレーム要求

アプリケーションがクレーム チャレンジを受け取った場合は、以前のアクセス トークンが有効とは見なされなくなったことを示しています。 このシナリオでは、アプリケーションがすべてのローカル キャッシュまたはユーザー セッションでトークンをクリアする必要があります。 その後、サインインしたユーザーを Microsoft Entra IDにリダイレクトして、[OAuth 2.0 認証コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)と *claims* パラメーターを使用して、満たされなかったその他の要件を満たす新しいトークンを取得する必要があります。

次に例を示します。

```https
GET https://login.microsoftonline.com/aaaabbbb-0000-cccc-1111-dddd2222eeee/oauth2/v2.0/authorize
?client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&redirect_uri=https%3A%2F%contoso.com%3A44321%2Fsignin-oidc
&response_type=code
&scope=openid%20profile%20offline_access%20user.read%20Sites.Read.All
&response_mode=form_post
&login_hint=kalyan%ccontoso.onmicrosoft.com
&domain_hint=organizations
&claims=%7B%22access_token%22%3A%7B%22acrs%22%3A%7B%22essential%22%3Atrue%2C%22value%22%3A%22c1%22%7D%7D%7D
```

クレーム チャレンジは、トークンが正常に取得されるまで、Microsoft Entra の [/authorize](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#request-an-authorization-code) エンドポイントに対するすべての呼び出しの一部として渡される必要があります。 トークンが取得された後は、不要になります。

クレーム パラメーターを設定するには、開発者は次のことを行う必要があります。

1. 以前に受信した Base64 文字列をデコードします。
2. 文字列を URL エンコードし、claims パラメーターに **もう一度 を追加** します。

このフローが完了すると、アプリケーションは、ユーザーが必要な条件を満たしていることを証明するその他のクレームを含むアクセス トークンを受け取ります。

### クライアントの機能

クライアントの機能は、呼び出し元のクライアント アプリケーションがクレーム チャレンジを認識し、それに応じて応答をカスタマイズできるかどうかを Web API のようなリソース プロバイダーが検出するために役立ちます。 この機能は、すべての API クライアントがクレーム チャレンジを処理できるわけではなく、一部の旧バージョンでは別の応答が期待される場合に便利であることがあります。

[Microsoft Graph](https://learn.microsoft.com/ja-jp/graph/overview) などの一般的なアプリケーションでは、呼び出し元のクライアント アプリが "*クライアントの機能*" を使用してクレーム チャレンジを処理できると宣言している場合にのみ、クレーム チャレンジが送信されます。

余分なトラフィックやユーザー エクスペリエンスへの影響を回避するために、Microsoft Entra ID では、明示的にオプトインしない限り、チャレンジされたクレームをアプリで処理できるとは想定していません。 アプリケーションは、"cp1" 機能を使用して、それらを処理する準備ができていると宣言しない限り、クレーム チャレンジを受け取りません (また、CAE トークンなどの関連機能を使用できません)。

#### クライアント機能を Microsoft Entra ID に伝える方法

次の claims パラメーターの例は、クライアント アプリケーションがその機能を [OAuth 2.0 認証コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)で Microsoft Entra ID に伝える方法を示しています。

```json
Claims: {"access_token":{"xms_cc":{"values":["cp1"]}}}
```

## [.NET](#tab/dotnet)
MSAL ライブラリを使用する場合は、次のコードを使用します。

```c
_clientApp = PublicClientApplicationBuilder.Create(App.ClientId)
 .WithDefaultRedirectUri()
 .WithAuthority(authority)
 .WithClientCapabilities(new [] {"cp1"})
 .Build();
```

Microsoft.Identity.Web を使用する場合は、次のコードを構成ファイルに追加できます。

```c
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "ClientId": 'Enter_the_Application_Id_Here' 
    "ClientCapabilities": [ "cp1" ],
    // remaining settings...
},
```

## [JavaScript](#tab/JavaScript)
MSAL.js または MSAL Node を使用しているユーザーは、構成オブジェクトに `clientCapabilities` プロパティを追加できます。 注: このオプションは、パブリック アプリケーションと機密のクライアント アプリケーションの両方で使用できます。

```javascript
const msalConfig = {
    auth: {
        clientId: 'Enter_the_Application_Id_Here', 
        clientCapabilities: ["CP1"]
        // remaining settings...
    }
}

const msalInstance = new msal.PublicClientApplication(msalConfig);
```

---

Microsoft Entra ID に対するサンプル要求を確認するには、次のスニペットを参照してください。

```https
GET https://login.microsoftonline.com/aaaabbbb-0000-cccc-1111-dddd2222eeee/oauth2/v2.0/authorize
?client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&redirect_uri=https%3A%2F%contoso.com%3A44321%2Fsignin-oidc
&response_type=code
&scope=openid%20profile%20offline_access%20user.read%20Sites.Read.All
&response_mode=form_post
&login_hint=kalyan%ccontoso.onmicrosoft.com
&domain_hint=organizations
&claims=%7B%22access_token%22%3A%7B%22xms_cc%22%3A%7B%22values%22%3A%5B%22cp1%22%5D%7D%7D%7D
```

クレーム パラメーターのペイロードが既にある場合は、これを既存のセットに追加します。

たとえば、条件アクセス認証コンテキスト操作から次の応答を既に取得している場合、次のようになります。

```json
{"access_token":{"acrs":{"essential":true,"value":"c25"}}}
```

既存の **claims** ペイロードにクライアント機能を追加します。

```json
{"access_token":{"xms_cc":{"values":["cp1"]},"acrs":{"essential":true,"value":"c25"}}}
```

### アクセス トークンで xms\_cc クレームを受け取る

クライアント アプリケーションがクレーム チャレンジを処理できるかどうかに関する情報を受け取るには、API 実装者は、アプリケーション マニフェストのオプションのクレームとして **xms\_cc** を要求する必要があります。

アクセス トークン内の値が "cp1" の **xms\_cc** クレームは、クライアント アプリケーションがクレーム チャレンジを処理できることを識別するための信頼できる方法です。 **xms\_cc** は、省略可能なクレームであり、クライアントが "xms\_cc" を使用してクレーム要求を送信した場合でも、アクセス トークンで常に発行されるとは限りません。 アクセス トークンに **xms\_cc** クレームを含めるには、リソース アプリケーション (つまり、API 実装者) がアプリケーション マニフェストで[省略可能なクレーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)として xms\_cc を要求する必要があります。 **xms\_cc** は、省略可能なクレームとして要求された場合、クライアント アプリケーションがクレーム要求で **xms\_cc** を送信した場合にのみアクセス トークンに追加されます。 **xms\_cc** クレーム要求の値は、既知の値である場合、アクセス トークンの **xms\_cc** クレームの値として含まれます。 現在の既知の値は、**cp1** のみです。

値は、大文字と小文字が区別されず、順序指定もされません。 **xms\_cc** クレーム要求で複数の値が指定されている場合、それらの値は、 **xms\_cc** クレームの値として複数値のコレクションになります。

例として、次の要求を取り上げます。

```json
{ "access_token": { "xms_cc":{"values":["cp1","foo", "bar"] } }}
```

これにより、**cp1**、**foo**、および **bar** が既知の機能である場合、アクセス トークンに次のスニペットの要求が生成されます。

```json
"xms_cc": ["cp1", "foo", "bar"]
```

[オプションのクレーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)である **xms\_cc** が要求された後、アプリのマニフェストは次のように変化します。

```c
"optionalClaims":
{
    "accessToken": [
    {
        "additionalProperties": [],
        "essential": false,
        "name": "xms_cc",
        "source": null
    }],
    "idToken": [],
    "saml2Token": []
}
```

この後、API では、クライアントがクレーム チャレンジを処理できるかどうかに基づいて、応答をカスタマイズできます。

## [.NET](#tab/dotnet)
```c
Claim ccClaim = context.User.FindAll(clientCapabilitiesClaim).FirstOrDefault(x => x.Type == "xms_cc");
if (ccClaim != null && ccClaim.Value == "cp1")
{
    // Return formatted claims challenge as this client understands this
}
else
{
    // Throw generic exception
    throw new UnauthorizedAccessException("The caller does not meet the authentication bar to carry our this operation. The service cannot allow this operation");
}
```

## [JavaScript](#tab/JavaScript)
次のスニペットは、カスタム Express.js ミドルウェアを示しています。

```javascript
const checkIsClientCapableOfClaimsChallenge = (req, res, next) => {
    // req.authInfo contains the decoded access token payload
    if (req.authInfo['xms_cc'] && req.authInfo['xms_cc'].includes('CP1')) {
          // Return formatted claims challenge as this client understands this
    } else {
          return res.status(403).json({ error: 'Client is not capable' });
    }
}

```

---

### コード サンプル

- [ユーザーをサインインさせ、Microsoft Graph を呼び出すことを Angular シングルページ アプリケーションで可能にする](https://github.com/Azure-Samples/ms-identity-docs-code-javascript/tree/main/angular-spa)
- [ユーザーをサインインさせ、Microsoft Graph を呼び出すことを React シングルページ アプリケーションで可能にする](https://github.com/Azure-Samples/ms-identity-javascript-react-tutorial/tree/main/2-Authorization-I/1-call-graph)
- [ユーザーをサインインさせ、Microsoft Graph を呼び出すことを ASP.NET Core Web アプリで可能にする](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/tree/master/2-WebApp-graph-user/2-1-Call-MSGraph)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/claims-customization-custom-claims-policy"} -->
## Microsoft Graph カスタム クレーム ポリシーを使用してクレームをカスタマイズする (プレビュー) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-customization-custom-claims-policy
- Service: identity-platform
- Article date: 2024-06-11
- Summary: この記事では、カスタム クレーム ポリシーを使用して Microsoft Entra ID でクレームをカスタマイズする方法について説明します。

要求とは、そのユーザーに発行するトークンの中にあるユーザーに関する ID プロバイダーが提示した情報を指します。 テナント管理者は、自身のテナント内の特定のアプリケーションに対してトークンに含まれるクレームをカスタマイズすることができます。 クレームのカスタマイズでは、SAML、OAuth、OpenID Connect のプロトコルを使用したアプリケーションのクレームの構成がサポートされています。 クレームのカスタマイズを使用すると、次のことを実行できます。

- トークンに含める要求を選択する。
- まだ存在しない種類のクレームを作成します。
- 特定の要求で出力されたデータのソースを選択または変更する。

この攻略ガイドでは、[カスタム クレーム ポリシー](https://learn.microsoft.com/ja-jp/graph/api/resources/customclaimspolicy)の使用方法を理解するのに役立ついくつかの一般的なシナリオを取り上げます。

### 前提条件

- [Microsoft Entra テナント](https://learn.microsoft.com/ja-jp/entra/external-id/customers/quickstart-tenant-setup)。
- Microsoft Entra 管理センターで構成された[エンタープライズ アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/add-application-portal)。
- PowerShell ユーザーの場合は、最新の [Microsoft Graph PowerShell SDK](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation) をダウンロードします。 このステップはオプションです。

### Microsoft Entra ID でのクレームのカスタマイズ

Microsoft Entra ID では、アプリケーションで Microsoft Graph/PowerShell を使用してクレームをカスタマイズするための次の 2 つの方法がサポートされています。

- [カスタム クレーム ポリシー (プレビュー)](https://learn.microsoft.com/ja-jp/graph/api/resources/customclaimspolicy) の使用
- [クレーム マッピング ポリシー](https://learn.microsoft.com/ja-jp/graph/api/resources/claimsmappingpolicy)の使用

次の例では、サービス プリンシパルのポリシーの作成、更新、置き換えを行います。 カスタム クレーム ポリシーは常に、[サービス プリンシパル](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal) オブジェクトにリンクされます。 アプリケーションまたはサービス プリンシパルのカスタム クレーム ポリシーを作成する前に、前提条件の一部としてエンタープライズ アプリケーションが構成されていることを確認してください。

ブラウザーで Microsoft Graph エクスプローラーを開き、少なくとも[アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)として Microsoft Graph エクスプローラーにサインインし、次のいずれかのシナリオを選択します。

- トークンから基本要求を除外する
- EmployeeID と TenantCountry を要求としてトークンに含める
- トークンで要求変換を使用する

カスタム クレーム ポリシーを作成した後、カスタマイズされたクレームがトークンに含まれていることを確認するようにアプリケーションを構成する必要があります。 詳細については、「[セキュリティに関する考慮事項](https://learn.microsoft.com/ja-jp/entra/identity-platform/jwt-claims-customization#security-considerations)」を参照してください。

#### トークンから基本要求を除外する

この例では、リンクされたサービス プリンシパルに対して発行されたトークンから[基本クレーム セット](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-claims-customization#claim-sets)を削除するカスタム クレーム ポリシーを作成します。

1. Microsoft Graph エクスプローラーで、[サービス プリンシパル API](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal) を使用するためにカスタム クレーム ポリシーを構成するアプリケーションを識別します。
2. 次の API を実行してカスタム クレーム ポリシーを作成します。 このポリシーは、サービス プリンシパルにリンクされ、トークンから基本クレームを除外します。

    ```http
    PUT https://graph.microsoft.com/beta/servicePrincipals/<servicePrincipal-id>/claimsPolicy
    ```

    リクエスト本文

    ```json
    {
        "includeBasicClaimSet": false
    }
    ```
3. 新しいポリシーを表示するには、次のコマンドを実行します

    ```http
    GET https://graph.microsoft.com/beta/servicePrincipals/<servicePrincipal-id>/claimsPolicy
    ```

    応答:

    ```json
    HTTP/1.1 200 OK
    Content-type: application/json
    
    {
        "@odata.context": "…",
        "id": "aaaaaaaa-bbbb-cccc-1111-222222222222.",
        "includeBasicClaimSet": false,
        "includeApplicationIdInIssuer": false,
        "audienceOverride": null,
        "groupFilter": null,
        "claims": []
    }
    ```

#### トークンに要求として `EmployeeID` と `TenantCountry` を含める

この例では、トークンに `EmployeeID` と `TenantCountry` を追加するクレームのカスタマイズを作成します。 この例では、トークンに基本クレーム セットも含めます。

1. Microsoft Graph エクスプローラーで、[サービス プリンシパル API](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal) を使用するためにカスタム クレーム ポリシーを構成するアプリケーションを識別します。
2. 次の API を実行してカスタム クレーム ポリシーを作成します。 このポリシーは、サービス プリンシパルにリンクされ、トークンに EmployeeID クレームと TenantCountry クレームを追加します。

    ```http
    PUT https://graph.microsoft.com/beta/servicePrincipals/<servicePrincipal-id>/claimsPolicy
    ```

    リクエスト本文

    ```json
    {
        "includeBasicClaimSet": true,
        "claims": [
            {
                "@odata.type": "#microsoft.graph.customClaim",
                "name": "employeeId",
                "namespace": null,
                "tokenFormat": [
                    "jwt"
                ],
                "samlAttributeNameFormat": null,
                "configurations": [
                    {
                        "condition": null,
                        "attribute": {
                            "@odata.type": "#microsoft.graph.sourcedAttribute",
                            "id": " employeeId",
                            "source": "user",
                            "isExtensionAttribute": false
                        },
                        "transformations": []
                    }
                ]
            },
            {
                "@odata.type": "#microsoft.graph.customClaim",
                "name": "country",
                "namespace": null,
                "tokenFormat": [
                    "jwt"
                ],
                "samlAttributeNameFormat": null,
                "configurations": [
                    {
                        "condition": null,
                        "attribute": {
                            "@odata.type": "#microsoft.graph.sourcedAttribute",
                            "id": " tenantcountry",
                            "source": "user",
                            "isExtensionAttribute": false
                        },
                        "transformations": []
                    }
                ]
            }
        ]
    }
    ```
3. 新しいポリシーを表示するには、次のコマンドを実行します。

    ```http
    GET https://graph.microsoft.com/beta/servicePrincipals/<servicePrincipal-id>/claimsPolicy
    ```

    応答:

    ```json
    {
        "@odata.context": "…",
        "id": "aaaaaaaa-bbbb-cccc-1111-222222222222",
        "includeBasicClaimSet": true,
        "includeApplicationIdInIssuer": false,
        "audienceOverride": null,
        "groupFilter": null,
        "claims": [...]
    }
    ```

#### トークンでクレーム変換を使用する

この例では、リンクされたサービス プリンシパルに対して発行された JWT に、カスタム クレーム "JoinedData" を出力するようにポリシーを更新します。 この要求には、ユーザー オブジェクトの extensionattribute1 属性に格納されたデータと "-ext" を結合して作成された値が追加されます。

1. Microsoft Graph エクスプローラーで、[サービス プリンシパル API](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal) を使用するためにカスタム クレーム ポリシーを構成するアプリケーションを識別します。
2. 次の API を実行してカスタム クレーム ポリシーを作成します。 このポリシーは、カスタム クレーム `JoinedData` をトークンに出力します。

    ```http
    PATCH https://graph.microsoft.com/beta/servicePrincipals/<servicePrincipal-id>/claimsPolicy
    ```

    リクエスト本文

    ```json
    {
        "includeBasicClaimSet": true,
        "claims": 
        [
            {
                "@odata.type": "#microsoft.graph.customClaim",
                "name": "JoinedData",
                "namespace": null,
                "tokenFormat": [
                    "jwt"
                ],
                "samlAttributeNameFormat": null,
                "configurations": 
                [
                    {
                        "condition": null,
                        "attribute": null,
                        "transformations": 
                        [
                            {
                                "@odata.type": "#microsoft.graph.joinTransformation",
                                "separator": "-",
                                "input": 
                                {
                                    "treatAsMultiValue": false,
                                    "attribute": 
                                    {
                                        "@odata.type": "#microsoft.graph.sourcedAttribute",
                                        "id": "extensionattribute1",
                                        "source": "user",
                                        "isExtensionAttribute": false
                                    }
                                },
                                "input2": 
                                {
                                    "treatAsMultiValue": false,
                                    "attribute": 
                                    {
                                        "@odata.type":"#microsoft.graph.valueBasedAttribute",
                                        "value": "ext"
                                     }
                                }
                            }
                        ]
                    }
                ]
            }
        ]
    }
    ```

    注意

    カスタム クレーム ポリシーは、厳密に型指定されたポリシーであり、各変換では異なる `@odata.type` 値が使用されます。
3. 新しいポリシーを表示し、ポリシーの `ObjectId` を取得するには、次のコマンドを実行します。

    ```http
    GET https://graph.microsoft.com/beta/servicePrincipals/<servicePrincipal-id>/claimsPolicy
    ```

    応答:

    ```json
    {
        "@odata.context": "…",
        "id": "aaaaaaaa-bbbb-cccc-1111-222222222222",
        "includeBasicClaimSet": true,
        "includeApplicationIdInIssuer": false,
        "audienceOverride": null,
        "groupFilter": null,
        "claims": [...]
    }
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/claims-customization-powershell"} -->
## PowerShell とクレーム マッピング ポリシーを使用したクレームのカスタマイズ - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-customization-powershell
- Service: identity-platform
- Article date: 2023-11-02
- Summary: この記事では、PowerShell を使用して Microsoft Entra ID の要求をカスタマイズする方法について説明します

要求とは、そのユーザーに発行するトークンの中にあるユーザーに関する ID プロバイダーが提示した情報を指します。 テナント管理者は、自身のテナントの特定のアプリケーションに対するトークンに組み込むクレームをカスタマイズできます。 要求のマッピング ポリシーを使用すると、次の操作を行うことができます。

- トークンに組み込むクレームを選ぶ。
- まだ存在しない種類のクレームを作成する。
- 特定のクレームに入れるデータのソースを指定、変更する。

要求のカスタマイズでは、SAML、OAuth、OpenID Connect のプロトコルに対する要求のマッピング ポリシーを構成できます。

注

クレーム マッピング ポリシーは、カスタム クレーム ポリシーと、Microsoft Entra 管理センターを通じて提供される[クレームのカスタマイズ](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization)の両方に代わるものです。 クレーム マッピング ポリシーを使用してアプリケーションに対するクレームをカスタマイズすることは、そのアプリケーションに対して発行されたトークンで、カスタム クレーム ポリシーの構成や Microsoft Entra 管理センターの[\[クレームのカスタマイズ\]](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization) ブレード内の構成が無視されることを意味します。

### 前提条件

- [Microsoft Entra テナントを取得する方法](https://learn.microsoft.com/ja-jp/entra/external-id/customers/quickstart-tenant-setup)について学習します。
- 最新の [Microsoft Graph PowerShell SDK](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation) をダウンロードします。

### はじめに

次の例では、サービス プリンシパルのポリシーを作成、更新、リンク、および削除します。 クレームマッピング ポリシーは、サービス プリンシパル オブジェクトにのみ割り当てることができます。

要求のマッピング ポリシーを作成するときに、トークンのディレクトリ拡張属性から要求を発信するように設定することもできます。 `ExtensionID` 要素の ID ではなく、拡張属性の `ClaimsSchema` を使用します。 拡張属性の詳細については、[ディレクトリ拡張属性の使用](https://learn.microsoft.com/ja-jp/entra/identity-platform/schema-extensions)に関するページをご覧ください。

注

[要求のマッピング ポリシーを構成するには、Microsoft Graph PowerShell SDK](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation) が必要です。

ターミナルを開き、次のコマンドを実行して Microsoft Entra 管理者アカウントにサインインします。 新しいセッションを開始するたびにこのコマンドを実行します。

```PowerShell
Import-Module Microsoft.Graph.Identity.SignIns

Connect-MgGraph -Scopes "Policy.ReadWrite.ApplicationConfiguration", "Policy.Read.All"
```

次に、要求のマッピング ポリシーを作成してサービス プリンシパルに割り当てます。 一般的なシナリオについては、次の例を参照してください。

- トークンから基本要求を除外する
- EmployeeID と TenantCountry を要求としてトークンに含める
- トークンで要求変換を使用する

クレームマッピング ポリシーを作成したら、トークンにカスタム クレームを組み込むことを承認するよう、アプリケーションを設定します。 詳しくは「[セキュリティに関する考慮事項](https://learn.microsoft.com/ja-jp/entra/identity-platform/jwt-claims-customization#security-considerations)」を読んでください。

#### トークンから基本要求を除外する

この例では、リンク サービス プリンシパルに対して発行されたトークンから、[基本要求セット](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-claims-customization#claim-sets)を削除するポリシーを作成します。

1. クレームマッピング ポリシーを作成します。 このポリシーは、特定のサービス プリンシパルにリンクされ、トークンから基本要求セットを削除します。
2. 開いているターミナルを使用して、次のコマンドを実行してポリシーを作成します。

    ```PowerShell
    New-MgPolicyClaimMappingPolicy -Definition @('{"ClaimsMappingPolicy":{"Version":1,"IncludeBasicClaimSet":"false"}}') -DisplayName "OmitBasicClaims"
    ```
3. 新しいポリシーを表示し、ポリシーの `ObjectId` を取得するには、次のコマンドを実行します。

    ```PowerShell
    Get-MgPolicyClaimMappingPolicy
    
    Definition                    DeletedDateTime Description DisplayName      Id
    ----------                    --------------- ----------- -----------      --
    {"ClaimsMappingPolicy":{..}}                              OmitBasicClaims  36d1aa10-f9ac...
    ```

#### トークンに要求として `EmployeeID` と `TenantCountry` を含める

この例では、リンクされたサービス プリンシパルに対して発行されたトークンに、`EmployeeID` と `TenantCountry` を追加するポリシーを作成します。 EmployeeID は、SAML トークンと JWT の両方で名前要求の種類として出力されます。 TenantCountry は、SAML トークンと JWT の両方で国/リージョン要求の種類として出力されます。 この例では、操作を続行し、トークンに基本要求セットを含めます。

1. クレームマッピング ポリシーを作成します。 このポリシーは、特定のサービス プリンシパルにリンクされ、EmployeeID 要求と TenantCountry 要求をトークンに追加します。
2. ポリシーを作成するには、ターミナルで次のコマンドを実行します。

    ```PowerShell
    New-MgPolicyClaimMappingPolicy -Definition @('{"ClaimsMappingPolicy":{"Version":1,"IncludeBasicClaimSet":"true", "ClaimsSchema": [{"Source":"user","ID":"employeeid","SamlClaimType":"http://schemas.xmlsoap.org/ws/2005/05/identity/claims/employeeid","JwtClaimType":"employeeid"},{"Source":"company","ID":"tenantcountry","SamlClaimType":"http://schemas.xmlsoap.org/ws/2005/05/identity/claims/country","JwtClaimType":"country"}]}}') -DisplayName "ExtraClaimsExample"
    ```
3. 新しいポリシーを表示し、ポリシーの `ObjectId` を取得するには、次のコマンドを実行します。

    ```PowerShell
    Get-MgPolicyClaimMappingPolicy
    ```

#### トークンで要求変換を使用する

この例では、リンクされたサービス プリンシパルに対して発行された JWT に、カスタム要求 "JoinedData" を出力するポリシーを作成します。 この要求には、ユーザー オブジェクトの extensionattribute1 属性に格納されたデータと "-ext" を結合して作成された値が追加されます。 この例では、トークンで基本要求セットを除外します。

1. クレームマッピング ポリシーを作成します。 このポリシーは、特定のサービス プリンシパルにリンクされ、トークンにカスタム要求 `JoinedData` を出力します。
2. ポリシーを作成するには、次のコマンドを実行します。

    ```PowerShell
    New-MgPolicyClaimMappingPolicy -Definition @('{"ClaimsMappingPolicy":{"Version":1,"IncludeBasicClaimSet":"true", "ClaimsSchema":[{"Source":"user","ID":"extensionattribute1"},{"Source":"transformation","ID":"DataJoin","TransformationId":"JoinTheData","JwtClaimType":"JoinedData"}],"ClaimsTransformations":[{"ID":"JoinTheData","TransformationMethod":"Join","InputClaims":[{"ClaimTypeReferenceId":"extensionattribute1","TransformationClaimType":"string1"}], "InputParameters": [{"ID":"string2","Value":"ext"},{"ID":"separator","Value":"-"}],"OutputClaims":[{"ClaimTypeReferenceId":"DataJoin","TransformationClaimType":"outputClaim"}]}]}}') -DisplayName "TransformClaimsExample"
    ```
3. 新しいポリシーを表示し、ポリシーの `ObjectId` を取得するには、次のコマンドを実行します。

    ```PowerShell
    Get-MgPolicyClaimMappingPolicy
    ```

### 要求のマッピング ポリシーをサービス プリンシパルに割り当てる

サービス プリンシパルにポリシーを割り当てるには、要求のマッピング ポリシーの `ObjectId` と、ポリシーを割り当てる必要があるサービス プリンシパルの `objectId` が必要です。

1. 組織のすべてのサービス プリンシパルを表示するには、[Microsoft Graph API にクエリを実行する](https://learn.microsoft.com/ja-jp/graph/api/serviceprincipal-list)か、[Microsoft Graph エクスプローラー](https://developer.microsoft.com/graph/graph-explorer)でチェックします。
2. テナント内のすべての要求のマッピング ポリシーを表示し、ポリシー `ObjectId` を取得するには、次のコマンドを実行します。

    ```PowerShell
    Get-MgPolicyClaimMappingPolicy
    ```
3. 要求のマッピング ポリシーとサービス プリンシパルの `ObjectId` がある場合は、次のコマンドを実行します。

    ```PowerShell
    New-MgServicePrincipalClaimMappingPolicyByRef -ServicePrincipalId <servicePrincipalId> -BodyParameter @{"@odata.id" = "https://graph.microsoft.com/v1.0/policies/claimsMappingPolicies/<claimsMappingPolicyId>"}
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/claims-validation"} -->
## クレームを検証してアプリケーションと API をセキュリティで保護する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-validation
- Service: identity-platform
- Article date: 2025-03-21
- Summary: トークンでクレームを検証して、アプリケーションと API のビジネス ロジックをセキュリティで保護する方法について説明します。

トークンの操作は、ユーザーを認可するためのアプリケーション構築の中核部分です。 最小限の特権アクセスに関する[ゼロ トラスト原則](https://learn.microsoft.com/ja-jp/entra/identity-platform/zero-trust-for-developers)に従って、認可の実行時にアクセス トークン内にある特定のクレームの値をアプリケーションで検証する必要があります。

クレーム ベースの認可により、アプリケーションでは、トークン内にあるテナント、サブジェクト、アクターなどの正しい値がトークンに含まれていることを確認できます。 とはいえ、クレーム ベースの認可は、利用するためのさまざまな方法と追跡するシナリオを考えると複雑に思えるかもしれません。 この記事では、アプリケーションが最も安全なプラクティスに確実に準拠しているようにするため、クレーム ベースの認可プロセスを簡略化する予定です。

認可ロジックがセキュリティで保護されていることを確認するには、クレームで次の情報を検証する必要があります。

- トークンに適切な対象ユーザーが指定されている。
- トークンのテナント ID が、データが保存されているテナントの ID と一致している。
- トークンのサブジェクトが適切である。
- アクター (クライアント アプリ) が認可されている。

注

アクセス トークンは、クライアントによって取得された Web API でのみ検証されます。 クライアントはアクセス トークンを検証しないでください。

この記事で説明するクレームの詳細については、「[Microsoft ID プラットフォーム アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)」を参照してください。

### 対象ユーザーを検証する

`aud` クレームにより、トークンの想定されている対象ユーザーを識別します。 クレームを検証する前に、アクセス トークンに含まれる `aud` クレームの値がWeb API と一致することを常に確認する必要があります。 値は、クライアントがトークンを要求した方法によって異なります。 アクセス トークンの対象ユーザーは、エンドポイントによって異なります。

- v2.0 トークンの場合、対象ユーザーは Web API のクライアント ID です。 これは GUID です。
- v1.0 トークンの場合、対象ユーザーは、トークンを検証する Web API で宣言されている appID URI のいずれかです。 たとえば、`api://{ApplicationID}`、またはドメイン名で始まる一意の名前です (ドメイン名がテナントに関連付けられている場合)。

アプリケーションの appID URI の詳細については、「[アプリケーション ID URI](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-best-practices-for-app-registration#application-id-uri-also-known-as-identifier-uri)」を参照してください。

### テナントを検証する

トークンの `tid` が、アプリケーションでデータを保存するために使用されるテナント ID と一致することを常にチェックします。 テナントのコンテキストでアプリケーションの情報が保存されている場合、同じテナントで後でもう一度アクセスする必要があります。 あるテナント内のデータへの、別のテナントからのアクセスを許可しないでください。

テナントの検証は最初の手順ですが、この記事で説明するサブジェクトとアクターのチェックは引き続き必要です。 テナント内のすべてのユーザーを承認する場合は、これらのユーザーを明示的にグループに追加し、グループに基づいて承認することを強くお勧めします。 たとえば、テナント ID と `oid` 要求のプレゼンスを確認するだけで、API はユーザーに加えて、そのテナント内のすべてのサービス プリンシパルを誤って承認する可能性があります。

### サブジェクトを検証する

ユーザー (またはアプリ専用トークン場合はアプリケーション自体) などの、トークンのサブジェクトが認可されているかどうかを判断します。

特定の `sub` または `oid` のクレームのいずれかに対してチェックします。

または、

サブジェクトが、`roles`、`scp`、`groups`、`wids` のクレームを持つ適切なロールまたはグループに属していることを確認できます。 たとえば、変更できないクレーム値 `tid` および `oid` を、アプリケーション データの結合キーとして使用し、ユーザーにアクセスを付与するかどうかを判断します。

`roles`、`groups`、または`wids`要求を使用して、サブジェクトに操作を実行する権限があるかどうかを判断することもできますが、サブジェクトにアクセス許可を付与できるすべての方法の完全な一覧ではありません。 たとえば、管理者が API に書き込むためのアクセス許可を持っていても、通常のユーザーではない場合や、ユーザーが何らかのアクションを実行できるグループに属している場合があります。 `wid` クレームは、Microsoft Entra 組み込みロールに存在するロールからユーザーに割り当てられたテナント全体のロールを示します。 詳細については、「[Microsoft Entra 組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)」を参照してください。

警告

`email`、`preferred_username`、`unique_name` のようなクレームを使用して、保存したり、アクセス トークン内のユーザーがデータにアクセスできるかどうかを判断したりしないでください。 これらの要求は一意ではなく、テナント管理者または場合によってはユーザーが制御できるため、承認の決定には適していません。 これらは表示目的でのみ使用できます。 また、`upn` クレームは認可に使用しないでください。 UPN は一意ですが、ユーザー プリンシパルの有効期間中に頻繁に変更されるため、認可用としては信頼できません。

### アクターを検証する

ユーザーに代わって動作するクライアント アプリケーション ("アクター" と呼ばれます) も認可されている必要があります。`scp` クレーム (スコープ) を使用して、操作を実行するためのアクセス許可がアプリケーションにあることを検証します。 `scp` のアクセス許可は、ユーザーが実際に必要とするものに限定し、[最小限の特権](https://learn.microsoft.com/ja-jp/entra/identity-platform/secure-least-privileged-access)の原則に従う必要があります。

ただし、トークンに `scp` が存在しない発生があります。 次のシナリオでは、`scp` の要求がないことを確認する必要があります。

- デーモン アプリ/アプリのみのアクセス許可
- ID トークン

スコープとアクセス許可の詳細については、「[Microsoft ID プラットフォームのスコープとアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc)」を参照してください。

注

アプリケーションが、アプリ専用トークン (デーモン アプリなど、ユーザーなしでのアプリケーションからの要求) を処理し、個々のサービス プリンシパル ID ではなく、複数のテナント間で特定のアプリケーションを認可する場合があります。 その場合、`appid` クレーム (v1.0 トークンの場合) または `azp` クレーム (v2.0 トークンの場合) をサブジェクト認可に使用できます。 ただし、これらのクレームを使用する場合、アプリケーションは、`idtyp` の省略可能なクレームを検証して、トークンがアプリケーションに対して直接発行されたことを確認する必要があります。 委任されたユーザー トークンはアプリケーション以外のエンティティによって取得される可能性があるため、この方法で認可できるのは `app` の種類のトークンのみです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/concept-native-authentication"} -->
## 埋め込みネイティブ認証の概要 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication
- Service: identity-platform / external
- Article date: 2026-11-17
- Summary: 埋め込みネイティブ認証によってアプリケーションがインターフェイスを制御し、Microsoft Entra 外部 ID が認証を制御する方法を理解します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

埋め込みネイティブ認証は、アプリケーションがサインアップ、サインイン、パスワード リセットを提示できる一方で、Microsoft Entra 外部 ID が資格情報を検証し、認証要件を適用する認証アプローチです。 アプリはインターフェイスを制御し、ネイティブ認証 API によって返されるアクション、使用可能なメソッド、およびリンクを処理します。

### API バージョンの範囲

Important

ネイティブ認証 API V2 はプレビュー段階です。 [ネイティブ認証 API V1](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1) は一般提供されています。 プレビュー機能に適用される法的条件については、[Microsoft Azure プレビューの追加使用条件](https://azure.microsoft.com/support/legal/preview-supplemental-terms/)を参照してください。

プライマリ参照は、`/api/v2.0` などのネイティブなルートを備えた、レスポンス駆動型のネイティブ認証 API について説明します。 バージョンやパスを書き換えずに、サービスから返されるリンクに従います。 `/oauth2/v2.0` OAuth エンドポイント パスは、V1 統合でも使用されます。

既存の V1 統合では、 [V1 API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1) とその [SDK ライブラリ参照](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#sdk-references)を引き続き使用できます。 従来の V1 ガイドとチュートリアルは、このドキュメントから削除されています。 このドキュメントの変更は、V1 またはその SDK の提供終了を発表するものではありません。 プラットフォームとパッケージの要件については [、SDK の互換性と移行](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-migrate-native-authentication-v1-v2#sdk-compatibility) に関する説明を参照してください。

### アプリケーション所有のエクスペリエンス、サービスによって制御される認証

埋め込みネイティブ認証を使用すると、モバイル、デスクトップ、またはシングルページ アプリケーション (SPA) が独自のインターフェイス内で認証を行えます。 アプリケーションは、レイアウト、相互作用、検証のフィードバックを制御します。 Microsoft Entra 外部 IDは、資格情報の検証、認証要件の適用、トークンの発行を行います。

テナントポリシーと条件付きアクセス ポリシーとアプリケーションのユーザー フローは、Microsoftホスト型認証、埋め込みネイティブ認証、Bring Your Own UX (BYO UX) に適用されます。 プレゼンテーションと統合の責任は異なります。 埋め込みネイティブ認証を使用すると、パスワード検証後の第 2 要素チャレンジや電子メール検証後の属性の収集など、必要な操作がアプリで処理されます。

Microsoftホスト型認証では、アプリの代わりにページが表示されます。 チームがインターフェイスの制御を必要とし、応答処理とセキュリティの責任を実装できる場合は、埋め込みネイティブ認証を選択します。 より広範な比較については、「 [認証方法の選択](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-choose-authentication-approach) 」を参照してください。

### 顧客体験

各体験は、同じ承認トランザクションで囲まれています。 アプリが承認を開始し、返された認証操作を完了し、承認を再開して、承認コードをトークンと交換します。

| 旅路 | Behavior |
| --- | --- |
| **サインアップ** | パスワード付きメールまたはパスワードなしの電子メール ワンタイム パスコード (OTP) アカウントを作成します。 属性を収集し、ユーザーフローで要求される確認手順を完了します。 |
| **サインイン** | 顧客の識別子と完全なパスワード、または提供されている方法を使用してメールによるワンタイムパスコード確認を送信します。 ユーザー名とパスワードによるサインインは、構成済みのローカル アカウントでも使用できます。 |
| **パスワードのリセット** | 提供されたメールまたは SMS によるワンタイム パスコードを確認し、置換パスワードを送信して、パスワード更新ポーリング応答に従います。 サインイン検出の前に、またはパスワード メソッドの `recover` リンクから、回復を開始できます。 |
| **多要素認証 (MFA) とインライン登録** | ポリシーで MFA が必要な場合は、メールまたは SMS による認証を完了します。 登録が必要な場合は、返された `enroll` および `activate` 操作を処理します。 電子メール OTP 第 1 要素アカウントでは、SMS などの別の第 2 要素が使用されます。 |
| **サインアップまたはパスワードリセット後のポリシー要件** | トークンを要求する前に、MFA や条件付きアクセスなど、必要な認証を引き続き処理してください。 アカウントの作成またはパスワードの更新を完了しても、ポリシーはバイパスされません。 |

現在のトランザクションで使用できるジャーニーと方法を選択します。 アプリケーションでは、選択肢を提示したり、それらのオプション内でそのフロー ロジックを適用したりできます。

ネイティブ認証 API では、フェデレーション、第 1 要素としての電話番号、時間ベースのワンタイム パスワード (TOTP)、パスキー、プッシュ認証、または外部 MFA メソッドはサポートされていません。 後続の操作でのステップアップ認証と、プロファイルまたは資格情報管理 API でネイティブ発行トークンを使用することはサポートされていません。 Microsoftホスト型認証と BYO UX との比較については、[メソッドと統合のマトリックス](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers#methods-and-journeys-by-approach)を参照してください。

サポートされているカスタム認証拡張機能イベントについては、アプローチの [比較](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers#custom-authentication-extension-applicability)を参照してください。 構成については、「 [カスタム認証拡張機能](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-custom-extensions)」を参照してください。

### 統合の責任

構成ガイドと API リファレンスを使用して直接統合するか、文書化された JavaScript、Android、または Apple SDK を使用します。 [SDK クイック スタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-native-authentication)は、React Next.js サンプルを構成します。 SDK エントリ ポイントとサポートされる継続インターフェイスは、パッケージとプラットフォームに固有です。

| 責任 | アプリケーションが実装する内容 |
| --- | --- |
| **応答処理** | 最新の `state`、`action`、およびリンクを使用して、ユーザーの選択またはアプリケーション フロー ロジックを通じて許可された操作を選択します。 |
| **メソッドの選択** | 返されたメソッドから選択し、必要に応じマスクされたヒントを使用し、選択したメソッドのリンクに従います。 |
| **属性の収集** | 返されるフィールドの要件と検証メタデータに従って値を収集します。 ページ グループ化メタデータは必要ありません。 |
| **トランザクションの継続性** | 最新の継続トークンをメモリ内に保持し、同じ応答からのリンクでのみ使用します。 |
| **認可** | 最初に必要な範囲を要求し、最後の認証コードをトークンに交換します。 |
| **回復** | 資格情報を自動的に再生することなく、検証エラー、スロットリング、期限切れ、サポートされていない対話、およびキャンセルを処理します。 個別に構成されたブラウザーのサインインによって、新しい認証の試行が開始されます。ネイティブ側で進行中の認証プロセスは再開されません。 |

埋め込みネイティブ認証と BYO UX Web サイトを使用する SPA には、クロスオリジン ブラウザー API 呼び出し用のプロキシまたはエッジクロスオリジン リソース共有 (CORS) ポリシーが必要です。 ネイティブ HTTP トランスポートを使用する Android と iOS のアプリでは、CORS または CORS プロキシは必要ありません。 [ネイティブ認証 CORS の概念を](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-cors)参照してください。

Native Authentication API V2 では、クロスサイト 要求フォージェリ (CSRF) から保護するために、SPA などのブラウザー ベースのアプリには、テナント検証済みのカスタム ドメインが必要です。 ネイティブ HTTP トランスポートを使用する Android アプリや iOS アプリなどのブラウザー以外のクライアントでは、カスタム ドメインは必要ありません。 埋め込みブラウザーまたは Web ビューは、ネイティブ HTTP トランスポートではありません。 BYO UX Web サイトには、引き続きテナント検証カスタム ドメインが必要です。 ジャーニーを開始する前に、サービス認証情報を構成してください。[API 認証情報の構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app#configure-the-api-authority)を参照してください。

### セキュリティの境界

アプリケーションが資格情報を処理するため、パスワード、ワンタイム パスコード、継続トークン、承認コード、発行済みトークンを保護します。 HTTPS を使用します。認証の本文をログに記録したり、資格情報の応答をキャッシュしたりしないでください。 トランザクション データを送信する前に、返された URL 権限を検証します。

クライアント側の検証を使用して、お客様が入力を修正できるようにします。 サービスは認証要求を検証します。

### セッション境界

埋め込みネイティブ認証では、埋め込み Web ビューのシングル サインオン (SSO) がサポートされます。 サインインしたネイティブ アプリは、Web リソースのアクセス トークンを要求し、Webview 要求の `Authorization` ヘッダーに含めます。 リソースはトークンを検証し、セッションを確立し、別のサインイン プロンプトなしでアクセスできるようにします。 「[ネイティブ アプリからの埋め込み Web ビューを認証する](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-webview-sso)」を参照してください。

ネイティブ アプリからサインアウトしても、他のアプリケーションまたはブラウザー セッションは終了しません。 サインアウト エクスペリエンスで必要な場合は、各アプリケーションのセッションを個別にクリアしてください。

### 既存の V1 アプリケーション構成

既存の V1 アプリケーションの場合は、 [パブリック クライアントとネイティブ認証フローを有効](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#enable-public-client-and-native-authentication-flows)にしてから、プラットフォーム構成を更新します。 [V1 API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#v1-challenge-types-and-capabilities)では、チャレンジの種類と機能について説明します。 応答主導型の統合の場合は、「[アプリケーションの構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)」に従って V2 エントリ ポイントを選択して構成します。

### 条件付きアクセスとサインインの頻度

Microsoft Entra 外部 IDでは、Microsoftホスト型認証とネイティブ認証の両方に対する条件付きアクセス [サインイン頻度 (SIF)](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-session-lifetime#user-sign-in-frequency) セッション制御がサポートされています。

ネイティブ認証の場合、ポリシーで再認証が必要なとき、Microsoft Entra 外部 ID は、更新トークン付与時 (`grant_type=refresh_token`) のトークンの発行を防止します。 アプリは、失敗したトークンの更新を処理し、新しいトークンを取得する前に、もう一度サインインするようにユーザーに求める必要があります。 このポリシーでは、アプリのサインイン UI は表示されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/concept-native-authentication-challenge-types"} -->
## Microsoft Entra 外部 ID ネイティブ認証 API V1 リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-challenge-types
- Service: identity-platform / external
- Article date: 2026-11-13
- Summary: Native Authentication API V1 を使用して、既存の顧客向けアプリをサインアップとサインインMicrosoft Entra 外部 IDと統合します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

このリファレンスでは、既存の統合の V1 コントラクトについて説明します。 ライブラリ固有のインターフェイスの場合は、 SDK 参照を使用します。

[埋め込みネイティブ認証](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication)では、アプリケーションによって認証インターフェイスが表示されます。 認証要求を検証Microsoft Entra 外部 IDしながら、そのレイアウトと対話を制御します。

この V1 API リファレンスでは、維持される統合に対する生の HTTP 要求について説明します。 既存のライブラリ統合については、 [SDK ライブラリのリファレンスを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#sdk-references)。

体験応答には、次の操作に必要な情報が含まれます。 トークン応答には、要求とエンドポイント コントラクトに従って、ユーザー識別用の [ID](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens) トークンと、保護された API の [アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens) を含めることができます。

Native Authentication API では、次の 2 つの認証フローのサインアップとサインインがサポートされています。

- メールとパスワード。メールとパスワードによるサインアップとサインイン、およびセルフサービス パスワード リセット (SSPR) をサポートします。

    - メール アドレスとパスワードでサインインするユーザーは、 [ユーザー名とパスワードでサインイン](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias)することもできます。
- メールのワンタイム パスコード。メールのワンタイム パスコードを使用したサインアップとサインインをサポートします。

### ブラウザーの CORS 要件

Note

Native Authentication API V1 エンドポイントでは、クロスオリジン [リソース共有 (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS) を介した直接のクロスオリジン ブラウザー アクセスはサポートされていません。 既存のブラウザー統合にはプロキシが必要です。 ネイティブ HTTP トランスポートを使用する Android アプリと iOS アプリでは、CORS または CORS プロキシは必要ありません。

クライアントで使用される V1 エンドポイント パスのプロキシを構成します。

### SDK リファレンス

インストールされているパッケージに一致するライブラリ参照を使用します。 リンクされたドキュメントでは、新しい SDK インターフェイスについても説明できます。この記事では、V1 HTTP コントラクトを定義します。

- **Android:**[MSAL Android ライブラリ](https://github.com/AzureAD/microsoft-authentication-library-for-android) と [`INativeAuthPublicClientApplication` インターフェイス](https://github.com/AzureAD/microsoft-authentication-library-for-android/blob/dev/msal/src/main/java/com/microsoft/identity/nativeauth/INativeAuthPublicClientApplication.kt)。
- **iOS および macOS:**[MSAL iOS/macOS ライブラリ](https://github.com/AzureAD/microsoft-authentication-library-for-objc) と [SDK API リファレンス](https://azuread.github.io/microsoft-authentication-library-for-objc/)。
- **JavaScript:**[MSAL JavaScript ライブラリ](https://github.com/AzureAD/microsoft-authentication-library-for-js) と [SDK API リファレンス](https://learn.microsoft.com/ja-jp/javascript/api/overview/msal-overview?view=msal-js-latest&preserve-view=true)。

### Prerequisites

1. Microsoft Entra の外部テナント。 外部テナントをまだ作成していない場合は、[ここで作成してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal)。
2. まだ登録していない場合は、[Microsoft Entra 管理センターでアプリケーションを登録します](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)。 次のことを確認します。

    - 後で使用するために、 **アプリケーション (クライアント) ID** と **ディレクトリ (テナント) ID を** 記録します。
    - アプリケーション[に管理者の同意を付与](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app#grant-admin-consent-external-tenants-only)します。
    - パブリック クライアントとネイティブ認証フローを有効にします。
3. まだ行っていない場合は、[Microsoft Entra管理センターでユーザー フローを作成します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers#to-add-a-new-user-flow)。 ユーザー フローを作成するときは、必要に応じて構成したユーザー属性を書き留めます。これらの属性は、アプリの送信Microsoft Entra想定される属性です。
4. [アプリの登録をユーザー フローに関連付けます](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)。
5. サインインフローでは、 [顧客ユーザーを登録](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-manage-customer-accounts#create-a-customer-account)し、それを使ってフローをテストします。 または、サインアップ フローを実行した後に、このテスト ユーザーを取得できます。
6. SSPR フローの場合は、顧客テナント内の顧客ユーザーに対して [セルフサービス パスワード リセットを有効](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-enable-password-reset-customers) にします。 SSPR は、パスワードの認証方式のメールを使用する顧客ユーザーが利用できます。
7. メールアドレスとパスワードでサインインしたユーザーもユーザー名とパスワードでサインインできるようにしたい場合は、「 [別名またはユーザー名でサインイン](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias) 」記事の手順をご利用ください。

    1. [サインインでユーザー名を有効にします](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#enable-username-in-sign-in-identifier-policy)。
    2. [管理センターでユーザー名を持つユーザーを作成するか、](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#create-and-update-users-with-username) ユーザー [名を追加して既存のユーザーを更新します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#create-and-update-users-with-username)。 または、 [Microsoft Graph API を使用して、アプリでのユーザーの作成と更新を自動化](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#create-and-update-users-with-username)することもできます。
8. 顧客に多要素認証 (MFA) を適用するには、「 [アプリに多要素認証 (MFA) を追加して](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-multifactor-authentication-customers) サインイン フローに MFA を追加する」の手順を使用します。 ネイティブ認証では、MFA の 2 番目の要素として電子メール ワンタイム パスコードと SMS がサポートされます。

### 継続トークン

サインイン、サインアップ、または SSPR エンドポイントを呼び出すたびに、応答には *継続トークン*が含まれます。 このトークンは、現在のフローを一意に識別し、エンドポイント全体の状態Microsoft Entra ID維持できるようにします。 そのフロー内の後続のすべての要求にトークンを含めます。 これは限られた時間だけ有効であり、同じフロー内の後続の要求にのみ使用できます。

### V1 チャレンジの種類と機能

V1 クライアントは、 `challenge_type` を介して認証方法をアドバタイズし、 `capabilities`を介して追加の UI とフローのサポートを提供します。

| チャレンジの種類 | Description |
| --- | --- |
| *password* | このチャレンジの種類は、アプリがユーザーからのパスワード資格情報の収集をサポートしていることを示します。 |
| *oob* | このチャレンジの種類は、アプリケーションがセカンダリ チャネルを使用してユーザーに送信されるワンタイム パスワードまたはパスコード (OTP) コードの使用をサポートしていることを示します。 現時点では、この API は電子メールと SMS OTP のみをサポートしています。 |
| *redirect* | このチャレンジの種類は、アプリケーションがブラウザー委任認証 (Web フォールバックとも呼ばれます) へのフォールバックをサポートしていることを示します。 すべてのネイティブ認証に準拠したアプリでは、この機能がサポートされている必要があります。 この要件は、アプリが Native Authentication API に対して行うすべての呼び出しで、このチャレンジの種類を含める必要があることを意味します。 クライアント アプリにこのチャレンジの種類を含めなければ、要求は失敗します。 |

| 認証方法 | Sign-up | Sign-in | セルフサービスパスワードリセット |
| --- | --- | --- | --- |
| パスワードを含む電子メール | `oob password redirect` | `oob password redirect` | `oob redirect` |
| メールワンタイムパスコード | `oob redirect` | `oob redirect` | 適用されません。 |

ダイレクト API クライアントには、チャレンジの種類を宣言するときに `redirect` が含まれます。 V1 Android、iOS、JavaScript SDK には自動的に含まれます。

| Capability | Meaning |
| --- | --- |
| `mfa_required` | クライアントは、 `/introspect`、 `/challenge`、 `/token` シーケンス、対応する UI など、インライン MFA を処理できます。 これには、テナント ポリシーで必要な場合の認証コンテキストドリブン MFA が含まれます。 |
| `registration_required` | クライアントは、強力な認証方法登録 API を呼び出し、登録 UI を表示できます。 |

サポートされていないチャレンジの種類または機能により、要求が無効になります。 クライアントが必要なチャレンジの種類を省略した場合、サービスには Web フォールバックが必要です。 クライアントが MFA または登録機能を省略した場合、フローは、その機能がサービスで必要でない場合にのみ続行できます。それ以外の場合は、Web フォールバックが必要です。

V1 Web フォールバックがブラウザー委任認証に切り替わる。 たとえば、パスワードを使用したメール のサインアップ フローには、 `oob` と `password`の両方が必要です。 `oob`のみをアドバタイズするアプリでは、そのフローに対してブラウザー フォールバックが使用されます。 プラットフォーム エラー チェックと対話型ライブラリ エントリ ポイントに SDK 参照 を使用します。 ブラウザーフォールバックは、ネイティブの進行状況を再開するのではなく、個別の認証試行を開始します。

#### パブリック クライアントとネイティブ認証フローを有効にする

管理が承認されている既存の V1 アプリケーション登録の場合:

登録には、アプリケーションの所有権または委任された [アプリケーション管理アクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/delegate-app-roles) を使用します。 認証設定では、このタスクに対してのみテナント全体の管理者割り当てが必要ありません。同意とポリシーの変更には、個別のアクセス許可要件があります。

1. Microsoft Entra 管理センターでアプリケーション登録を開きます。
2. **[管理]** で、 **[認証]** を選択します。
3. [**詳細設定]** で、[**次のモバイルおよびデスクトップ フローを有効にする** **] と [ネイティブ認証を有効にする]** を **[はい**] に設定します。
4. **保存** を選択します。

#### V1 ユーザー名のサインイン

メール アドレスとパスワードを使用してサインインするユーザーも、ユーザー名とパスワードでサインインできます。 代替サインイン識別子とも呼ばれるユーザー名には、顧客 ID、アカウント番号、またはユーザー名として使用する別の識別子を指定できます。

Microsoft Entra 管理センターを使用してユーザー アカウントにユーザー名を手動で割り当てたり、Microsoft Graph API を使用してアプリで自動化したりできます。

[「エイリアスまたはユーザー名](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias)を使用してサインインする」の記事の手順を使用して、ユーザーがアプリケーションでユーザー名を使用してサインインできるようにします。

1. [サインインでユーザー名を有効にします](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#enable-username-in-sign-in-identifier-policy)。
2. [管理センターでユーザー名を持つユーザーを作成するか、ユーザー名](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#create-and-update-users-with-username) を [追加して既存のユーザーを更新します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#create-and-update-users-with-username)。 または、 [Microsoft Graph API を使用して、アプリでのユーザーの作成と更新を自動化](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#create-and-update-users-with-username)することもできます。

### サインアップのためのAPI参照

いずれかの認証方法でユーザーのサインアップ フローを完了するために、アプリでは、`/signup/v1.0/start`、`/signup/v1.0/challenge`、`/signup/v1.0/continue`、`/token` の 4 つのエンドポイントと対話します。

#### サインアップ用のAPIエンドポイント

| エンドポイント | Description |
| --- | --- |
| `/signup/v1.0/start` | このエンドポイントは、サインアップ フローを開始します。 有効なアプリケーション ID、新しいユーザー名、チャレンジ型を渡すと、新しい継続トークンが返されます。 エンドポイントは、アプリケーションが選択した認証方法がMicrosoft Entraでサポートされていない場合に、Web 認証フローを使用するようにアプリケーションに指示する応答を返すことができます。 |
| `/signup/v1.0/challenge` | アプリは、Microsoft Entraでサポートされている challenge 型の一覧を使用して、このエンドポイントを呼び出します。 Microsoft Entra、ユーザーが認証を行うためにサポートされている認証方法の 1 つを選択します。 |
| `/signup/v1.0/continue` | このエンドポイントは、パスワード ポリシーの要件や不適切な属性形式などの要件がないため、フローを続行してユーザー アカウントを作成したり、フローを中断したりするのに役立ちます。 このエンドポイントは継続トークンを生成し、アプリに返します。 エンドポイントは、アプリケーションがMicrosoft Entraによって選択された認証方法ではない場合に、Web ベースの認証フローを使用することをアプリケーションに示す応答を返すことができます。 |
| `oauth/v2.0/token` | アプリケーションはこのエンドポイントを呼び出して、最終的にセキュリティ トークンを要求します。 アプリは、 `/signup/v1.0/continue` エンドポイントへの最後に成功した呼び出しから取得した継続トークンを使用する必要があります。 |

#### サインアップ チャレンジ型

この API を使用すると、クライアント アプリは、Microsoft Entraの呼び出しを行うときに、サポートする認証方法をアドバタイズできます。 これを行うために、アプリではアプリの要求に `challenge_type` パラメーターを使用します。 このパラメーターには、さまざまな認証方法を表す定義済みの値が保持されます。

チャレンジ型の詳細については、「ネイティブ認証のチャレンジ型」を参照してください。 この記事では、認証方法に使用するチャレンジの種類の値について説明します。

#### サインアップ フロー プロトコルの詳細

シーケンス図は、サインアップ プロセスのフローを示しています。

[Image: ネイティブ認証のサインアップ フローの図。]

この図は、アプリがユーザー名 (電子メール)、パスワード (パスワード認証フローを含む電子メールの場合)、およびユーザーからの属性を異なるタイミングで (場合によっては別の画面で) 収集することを示しています。 ただし、同じ画面でユーザー名 (電子メール)、パスワード、必要なすべての属性値、および省略可能な属性値を収集するようにアプリを設計し、それらのすべてを `/signup/v1.0/start` エンドポイントに送信できます。 アプリが必要なすべての情報を `/signup/v1.0/start` エンドポイントに送信する場合、アプリは呼び出しを行い、オプションの手順で応答を処理する必要はありません。

手順 21 では、ユーザーは既にサインアップしています。 ただし、アプリがサインアップ後にユーザーを自動的にサインインさせる必要がある場合、アプリは `oauth/v2.0/token` エンドポイントを呼び出してセキュリティ トークンを要求します。

#### ステップ 1: サインアップ フローの開始を要求する

サインアップ フローは、アプリケーションが `/signup/v1.0/start` エンドポイントに POST 要求を行ってサインアップ フローを開始することで始まります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します)。

例 1:

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/start
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob password redirect
&username=contoso-consumer@contoso.com
```

例 2 (要求にユーザー属性とパスワードを含める):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/start
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob password redirect
&password={secure_password}
&attributes={"displayName": "{given_name}", "extension_2588abcdwhtfeehjjeeqwertc_age": "{user_age}", "postalCode": "{user_postal_code}"}
&username=contoso-consumer@contoso.com
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `username` | Yes | *contoso-consumer@contoso.com* など、サインアップさせる顧客ユーザーのメール。 |
| `challenge_type` | Yes | `oob password redirect` など、アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト。 リストには、常に `redirect` チャレンジ型が含まれている必要があります。 この値は、メールとパスワードの認証方法では `oob redirect` または `oob password redirect` であると想定されます。 |
| `password` | No | アプリが顧客ユーザーから収集するパスワード値。 ユーザーのパスワードは、`/signup/v1.0/start` エンドポイントの `/signup/v1.0/continue` 以降を使用して送信できます。 `{secure_password}` をアプリケーションが顧客ユーザーから収集するパスワードの値を置き換えます。 アプリの UI でパスワードの確認フィールドを指定して、ユーザーが使用するパスワードを認識していることを確認するのはユーザーの責任です。 また、組織のポリシーに従って、何が強力なパスワードであるかをユーザーに認識させる必要があります。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 **このパラメーターは、パスワード認証方法を使用した電子メールにのみ適用されます**。 |
| `attributes` | No | アプリが顧客ユーザーから収取するユーザー属性値。 値は文字列ですが、キー値がユーザー属性の[プログラミング可能な名前](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-user-attributes#built-in-user-attributes)である JSON オブジェクトとして書式設定されます。 これらの属性は、組み込みまたはカスタムにすることができ、必須または省略可能です。 オブジェクトのキー名は、管理者が管理センターで構成Microsoft Entra属性によって異なります。 一部またはすべてのユーザー属性は、`/signup/v1.0/start` エンドポイント経由で送信することも、後で `/signup/v1.0/continue` エンドポイントで送信することもできます。 `/signup/v1.0/start` エンドポイント経由ですべての必要な属性を送信する場合、`/signup/v1.0/continue` エンドポイントで属性を送信する必要はありません。 ただし、`/signup/v1.0/start` エンドポイント経由で一部の必要な属性を送信する場合は、後で `/signup/v1.0/continue` エンドポイントで残りの必須属性を送信できます。 `{given_name}`、`{user_age}`、`{postal_code}` は、アプリが顧客ユーザーから収集する名前、年齢、郵便番号の値にそれぞれ置き換えます。 **Microsoft Entraは、送信した属性が無視され、存在しません**。 |
| `capabilities` | No | クライアント アプリの機能を記述するスペース区切りのフラグ。 `challenge_type`はチャレンジできる方法を定義しますが、`capabilities`、クライアント アプリが処理できる追加フローと、ユーザーに表示できる UI をネイティブ認証 API に指示します。 たとえば、 `mfa_required` は別の `/challenge` と `/token` ループを意味します。 `registration_required` は、クライアント アプリが登録 API を呼び出し、登録 UI を表示します。 必要な機能がクライアント アプリによってアドバタイズされていない場合、API はリダイレクトを返します。 サポートされている値は、`mfa_required` および `registration_required` です。 機能の詳細を確認します。 |

##### 成功応答

アップロードの成功の例を次に示します:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "AQABAAEAAA…"
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "user_already_exists",
    "error_description": "AADSTS1003037: It looks like you may already have an account.... .\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        1003037
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `invalid_attributes` | 検証に失敗した属性の (オブジェクトの配列) のリスト。 この応答は、アプリがユーザー属性を送信し、 `suberror` プロパティの値が *attribute\_validation\_failed*場合に可能です。 |
| `suberror` | エラーの種類を詳細に分類するのに使用できるエラー コード文字列。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | challenge\_type パラメーター値にサポートされていない認証方法が含まれている場合や、要求にクライアント ID 値が空または無効な `client_id` パラメーターが含まれていなかった場合に、要求パラメーターの検証に失敗しました。 `error_description` パラメーターを使用して、エラーの正確な原因を確認します。 |
| `invalid_client` | アプリが要求に含めるクライアント ID は、パブリック クライアントではない、ネイティブ認証が有効になっていないなど、ネイティブ認証構成がないアプリ用です。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |
| `unauthorized_client` | 要求で使用されるクライアント ID には有効なクライアント ID 形式がありますが、外部テナントに存在しないか、正しくありません。 |
| `unsupported_challenge_type` | `challenge_type` パラメーター値には `redirect` チャレンジ型が含まれていません。 |
| `user_already_exists` | ユーザーは既に存在します。 |
| `invalid_grant` | アプリが送信するパスワードは、パスワードが短すぎるなど、複雑さの要件をすべて満たしていません。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 **このパラメーターは、パスワード認証方法を使用した電子メールにのみ適用されます**。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_grant `suberror` プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `password_too_weak` | 複雑さの要件を満たしていないため、パスワードが弱すぎます。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |
| `password_too_short` | 新しいパスワードは 8 文字未満です。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |
| `password_too_long` | 新しいパスワードが 256 文字を超えています。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |
| `password_recently_used` | 新しいパスワードは、最近使用したパスワードと同じにすることはできません。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |
| `password_banned` | 新しいパスワードには、禁止されている単語、語句、またはパターンが含まれています。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |
| `password_is_invalid` | パスワードは無効です。たとえば、許可されていない文字が使用されているためです。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |

エラー パラメーターの値が *invalid\_client* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_client エラーの `suberror` プロパティの値を次 *に* 示します。

| サブエラー値 | Description |
| --- | --- |
| `nativeauthapi_disabled` | ネイティブ認証が有効になっていないアプリのクライアント ID。 |

Note

必要なすべての属性を `/signup/v1.0/start` エンドポイント経由で送信するが、すべての省略可能な属性を送信しない場合、後で `/signup/v1.0/continue` エンドポイント経由で追加の省略可能な属性を送信することはできません。 Microsoft Entraは、サインアップ フローを完了するために必須でないので、省略可能な属性を明示的に要求しません。  と `/signup/v1.0/start` エンドポイントに送信できるユーザー属性については、「`/signup/v1.0/continue`」セクションの表をご覧ください。

#### ステップ 2: 認証方法を選びます

アプリは、ユーザーが認証を行うためにサポートされているチャレンジの種類のいずれかを選択するようにMicrosoft Entra要求します。 これを行うために、アプリで `/signup/v1.0/challenge` エンドポイントを呼び出します。 アプリでは、`/signup/v1.0/start` エンドポイントから取得した継続トークンを要求に含める必要があります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/challenge
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob password redirect
&continuation_token=AQABAAEAAA…
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `challenge_type` | No | アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト (例: `oob password redirect`). リストには、常に `redirect` チャレンジ型が含まれている必要があります。 この値は、認証方法がメールのワンタイム パスコードの場合は `oob redirect`、メールとパスワードの場合は `oob password redirect` であると想定されます。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |

##### 成功応答

Microsoft Entraユーザーの電子メールにワンタイム パスコードを送信し、チャレンジの種類として値が *oob* とワンタイム パスコードに関する追加情報で応答します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "interval": 300,
    "continuation_token": "AQABAAEAAAYn...",
    "challenge_type": "oob",
    "binding_method": "prompt",
    "challenge_channel": "email",
    "challenge_target_label": "c***r@co**o**o.com",
    "code_length": 8
}
```

| プロパティ | Description |
| --- | --- |
| `interval` | アプリが OTP の再送信を試みる前に待機する必要がある時間 (秒単位)。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `challenge_type` | 認証するユーザーに選択されたチャレンジ型。 |
| `binding_method` | 有効な値は *prompt* だけです。 このパラメータは、将来的に、さらに多くのワンタイム パスコード入力方法をユーザーに提供するために使用できます。 `challenge_type` が *oob* の場合発行されます |
| `challenge_channel` | ワンタイム パスコードが送信されたチャネルの種類。 現時点では、メール チャネルのみがサポートされています。 |
| `challenge_target_label` | ワンタイム パスコードが送信された難読化されたメール。 |
| `code_length` | Microsoft Entra生成されるワンタイム パスコードの長さ。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The challenge_type list parameter does not include the 'redirect' type.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        901007
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | クライアント ID が空または無効など、要求パラメーターの検証に失敗しました。 |
| `expired_token` | 継続トークンが期限切れです。 |
| `unsupported_challenge_type` | `challenge_type` パラメーター値には `redirect` チャレンジ型が含まれていません。 |
| `invalid_grant` | 継続トークンが無効です。 |

#### 手順 3: ワンタイム パスコードを送信する

アプリは、ユーザーのメール アドレスに送信されたワンタイム パスコードを送信します。 ワンタイム パスコードを送信しているので、`oob` パラメータが必要であり、`grant_type` パラメータの値は *oob* である必要があります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/continue
Content-Type: application/x-www-form-urlencoded
continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&grant_type=oob
&oob={otp_code}
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `grant_type` | Yes | `/signup/v1.0/continue` エンドポイントへの要求を使って、ワンタイム パスコード、パスワード、またはユーザー属性を送信できます。 この場合、この `grant_type` 値はこれら 3 つのユース ケースを区別するために使用されます。 grant\_type に使用できる値は、*oob*、*password*、*attributes* です。 この呼び出しでは、ワンタイム パスコードを送信しているので、値は *oob* である必要があります。 |
| `oob` | Yes | 顧客ユーザーがメールで受け取ったワンタイム パスコード。 `{otp_code}` を顧客ユーザーがメールで受け取ったワンタイム パスコードの値に置き換えます。 **ワンタイム パスコードを再送信**するには、アプリで `/signup/v1.0/challenge` エンドポイントにもう一度要求を行う必要があります。 |

アプリによるワンタイム パスコードの送信が成功した後のサインアップ フローは、次の表に示すようにシナリオによって異なります。

| Scenario | 作業の進め方 |
| --- | --- |
| アプリは、`/signup/v1.0/start` エンドポイント経由でユーザーのパスワード (パスワード認証方法を使用した電子メールの場合) を正常に送信し、Microsoft Entra管理センターで属性が構成されていないか、必要なすべてのユーザー属性が `/signup/v1.0/start` エンドポイント経由で送信されます。 | Microsoft Entraは継続トークンを発行します。 アプリでは、「セキュリティ トークンの要求」に示すように、継続トークンを使用して セキュリティ トークンを要求できます。 |
| アプリは、 を介してユーザーのパスワード (パスワード認証方法を使用した電子メールの場合) を正常に送信しますが、必要なすべてのユーザー属性ではなく、Microsoft Entraは、ユーザー属性が必要。 | アプリから、`/signup/v1.0/continue` エンドポイント経由で必要なユーザー属性を送信する必要があります。 応答は、「必要なユーザー属性」に示すもののようになります。 「ユーザー属性の送信」に示されているユーザー属性を送信します。 |
| アプリでは、`/signup/v1.0/start` エンドポイント経由でユーザーのパスワード (メールとパスワードの認証方法の場合) を送信しません。 | Microsoft Entraの応答は、資格情報が必要であることを示します。 応答を参照してください。 **この応答は、パスワード認証方法を使用した電子メールに対して可能です**。 |

##### Response

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "credential_required",
    "error_description": "AADSTS55103: Credential required. Trace ID: d6966055-...-80500 Correlation ID: 3944-...-60d6 Timestamp: yy-mm-dd 02:37:33Z",
    "error_codes": [
        55103
    ],
    "timestamp": "yy-mm-dd 02:37:33Z",
    "trace_id": "d6966055-...-80500",
    "correlation_id": "3944-...-60d6",
    "continuation_token": "AQABEQEAAAA..."
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `suberror` | エラーの種類を詳細に分類するのに使用できるエラー コード文字列。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `credential_required` | アカウントの作成には認証が必要であるため、`/signup/v1.0/challenge` エンドポイントを呼び出して、ユーザーが指定する必要がある資格情報を特定する必要があります。 |
| `invalid_request` | *継続トークン*の検証に失敗したか、要求に `client_id` パラメーターが含まれていない、クライアント ID 値が空か無効か、外部テナント管理者がすべてのテナント ユーザーに対してメール OTP を有効にしていないなど、要求パラメーターの検証に失敗しました。 |
| `invalid_grant` | 要求に含まれる許可の種類が有効またはサポートされていないか、OTP 値が正しくありません。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_grant `suberror` プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `invalid_oob_value` | ワンタイム パスコードの値が無効です。 |

ユーザーからパスワード資格情報を収集するには、アプリが `/signup/v1.0/challenge` エンドポイントを呼び出して、ユーザーが指定する必要がある資格情報を決定する必要があります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/challenge
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob password redirect
&continuation_token=AQABAAEAAA…
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `challenge_type` | No | アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト (例: `oob password redirect`). リストには、常に `redirect` チャレンジ型が含まれている必要があります。 パスワード サインアップ フローを含むメールの場合、値には `password redirect` を含める必要があります。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |

##### 成功応答

パスワードがMicrosoft Entra管理センターでユーザー用に構成された認証方法である場合、継続トークンを含む成功応答がアプリに返されます。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "challenge_type": "password",
    "continuation_token": " AQABAAEAAAAty..."
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | *パスワード* は、必要な資格情報の応答で返されます。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

#### ステップ 4: サインアップするトークンを認証して取得する

アプリは、前の手順で要求Microsoft Entraユーザーの資格情報 (この場合はパスワード) を送信する必要があります。 `/signup/v1.0/start` エンドポイント経由でパスワード資格情報を送信しなかった場合、アプリはパスワード資格情報を送信する必要があります。 アプリは、 `/signup/v1.0/continue` エンドポイントにパスワードの送信を要求します。 パスワードを送信するため、`password` パラメーターが必要であり、`grant_type` パラメーターには値 *password* が必要です。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/continue
Content-Type: application/x-www-form-urlencoded
continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&grant_type=password
&password={secure_password}
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の手順で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `grant_type` | Yes | `/signup/v1.0/continue` エンドポイントへの要求を使って、ワンタイム パスコード、パスワード、またはユーザー属性を送信できます。 この場合、この `grant_type` 値はこれら 3 つのユース ケースを区別するために使用されます。 grant\_type に使用できる値は、*oob*、*password*、*attributes* です。 この呼び出しでは、ユーザーのパスワードを送信しているため、値は *password* である必要があります。 |
| `password` | Yes | アプリが顧客ユーザーから収集するパスワード値。 `{secure_password}` をアプリケーションが顧客ユーザーから収集するパスワードの値を置き換えます。 アプリの UI でパスワードの確認フィールドを指定して、ユーザーが使用するパスワードを認識していることを確認するのはユーザーの責任です。 また、組織のポリシーに従って、何が強力なパスワードであるかをユーザーに認識させる必要があります。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |

##### 成功応答

要求が成功しても、Microsoft Entra管理センターで属性が構成されていない場合、または必要なすべての属性が `/signup/v1.0/start` エンドポイント経由で送信された場合、アプリは属性を送信せずに継続トークンを取得します。 アプリでは、「セキュリティ トークンの要求」に示すように、継続トークンを使用して セキュリティ トークンを要求できます。 それ以外の場合、Microsoft Entraの応答は、アプリが必要な属性を送信する必要があることを示します。 これらの属性は、組み込みまたはカスタムで、テナント管理者によってMicrosoft Entra管理センターで構成されました。

###### 必要なユーザー属性

この応答は、 *名前*、 *年齢*、 *および電話* の属性の値を送信するようにアプリに要求します。

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "attributes_required",
    "error_description": "User attributes required",
    "error_codes": [
            55106
        ],
    "timestamp": "yy-mm-dd 02:37:33Z",
    "trace_id": "d6966055-...-80500",
    "correlation_id": "3944-...-60d6",
    "continuation_token": "AQABAAEAAAAtn...",
    "required_attributes": [
        {
            "name": "displayName",
            "type": "string",
            "required": true,
            "options": {
              "regex": ".*@.**$"
            }
        },
        {
            "name": "extension_2588abcdwhtfeehjjeeqwertc_age",
            "type": "string",
            "required": true
        },
        {
            "name": "postalCode",
            "type": "string",
            "required": true,
            "options": {
              "regex":"^[1-9][0-9]*$"
            }
        }
    ]
}
```

Note

カスタム属性 (ディレクトリ拡張機能とも呼ばれます) は、規則 `extension_{appId-without-hyphens}_{attribute-name}` を使用して名前が付けられます。なお `{appId-without-hyphens}` は *拡張機能アプリ*のクライアント ID を取り除いたバージョンです。 たとえば、*拡張機能アプリ*のクライアント ID が `2588a-bcdwh-tfeehj-jeeqw-ertc` で、属性名が *hobbies* の場合、カスタム属性は `extension_2588abcdwhtfeehjjeeqwertc_hobbies` と命名されます。 [カスタム属性と拡張機能アプリ](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-define-custom-attributes#create-custom-user-attributes)に関する詳細情報をご確認ください。

| プロパティ | Description |
| --- | --- |
| `error` | この属性は、Microsoft Entra属性を検証または送信する必要があるため、ユーザー アカウントを作成できない場合に設定されます。 |
| `error_description` | エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `required_attributes` | 続行するためにアプリが次の呼び出しを送信する必要がある属性のリスト (オブジェクトの配列)。 これらの属性は、アプリがユーザー名とは別に送信する必要がある追加の属性です。 このパラメーター Microsoft Entra含まれるのは、`error` パラメーターの値が *attributes\_required* の場合の応答です。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗した、要求に `client_id`パ ラメータが含まれていない、クライアント ID の値が空または無効であるなど、要求パラメータの検証に失敗しました。 |
| `invalid_grant` | 要求に含まれる許可の種類が無効であるか、サポートされていません。 `grant_type` に使用できる値は、*oob*、*password*、*attributes* です |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |
| `attributes_required` | 1 つ以上のユーザー属性が必要です。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_grant",
    "error_description": "New password is too weak",
    "error_codes": [
        399246
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd",
    "suberror": "password_too_weak"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `suberror` | エラーの種類を詳細に分類するのに使用できるエラー コード文字列。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | `challenge_type` パラメーターに無効なチャレンジ型が含まれている場合など、要求パラメーターの検証に失敗しました。 |
| `invalid_grant` | 送信されたパスワードが短すぎるなど、送信された許可が無効です。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |
| `expired_token` | 継続トークンが期限切れです。 |
| `attributes_required` | 1 つ以上のユーザー属性が必要です。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 `suberror` プロパティで使用できる値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `password_too_weak` | 複雑さの要件を満たしていないため、パスワードが弱すぎます。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_too_short` | 新しいパスワードは 8 文字未満です。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_too_long` | 新しいパスワードが 256 文字を超えています。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_recently_used` | 新しいパスワードは、最近使用したパスワードと同じにすることはできません。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_banned` | 新しいパスワードには、禁止されている単語、語句、またはパターンが含まれています。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_is_invalid` | パスワードは無効です。たとえば、許可されていない文字が使用されているためです。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |

##### ユーザー属性の送信

フローを続行するには、アプリで `/signup/v1.0/continue` エンドポイントを呼び出して、必要なユーザー属性を送信する必要があります。 属性を送信するため、`attributes` パラメーターが必要であり、`grant_type` パラメーターには *attributes* と等しい値が必要です。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/continue
Content-Type: application/x-www-form-urlencoded
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&grant_type=attributes
&attributes={"displayName": "{given_name}", "extension_2588abcdwhtfeehjjeeqwertc_age": "{user_age}", "postalCode": "{postal_code}"}
&continuation_token=AQABAAEAAAAtn...
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `grant_type` | Yes | `/signup/v1.0/continue` エンドポイントへの要求を使って、ワンタイム パスコード、パスワード、またはユーザー属性を送信できます。 この場合、この `grant_type` 値はこれら 3 つのユース ケースを区別するために使用されます。 grant\_type に使用できる値は、*oob*、*password*、*attributes* です。 この呼び出しでは、ユーザー属性を送信しているため、値は *attributes* であることが期待されます。 |
| `attributes` | Yes | アプリが顧客ユーザーから収集するユーザー属性値。 値は文字列ですが、組み込みまたはカスタムのユーザー属性の名前をキー値とする JSON オブジェクトとして書式設定されます。 オブジェクトのキー名は、管理者が管理センターで構成Microsoft Entra属性によって異なります。 `{given_name}`、`{user_age}`、`{postal_code}` は、アプリが顧客ユーザーから収集する名前、年齢、郵便番号の値にそれぞれ置き換えます。 **Microsoft Entraは、送信した属性が無視され、存在しません**。 |

##### 成功応答

要求が成功した場合は、ユーザー Microsoft Entraサインアップし、継続トークンを発行します。 アプリは継続トークンを使用して、 `oauth/v2.0/token` エンドポイントからセキュリティ トークンを要求できます。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "AQABAAEAAAYn..."
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "expired_token",
    "error_description": "AADSTS901007: The continuation_token is expired.  .\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        552003
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `unverified_attributes` | 検証する必要がある属性キー名のリスト (オブジェクトの配列)。 このパラメーターは、`error` パラメーターの値が *verification\_required* の場合に応答に含まれます。 |
| `required_attributes` | アプリが送信する必要がある属性のリスト (オブジェクトの配列)。 Microsoft Entraは、`error` パラメーターの値が *attributes\_required*の場合に、応答にこのパラメーターを含めます。 |
| `invalid_attributes` | 検証に失敗した属性の (オブジェクトの配列) のリスト。 このパラメーターは、 `suberror` プロパティの値がattribute\_validation\_failedされるときに応答に含 *まれます*。 |
| `suberror` | エラーの種類を詳細に分類するのに使用できるエラー コード文字列。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗した、要求に `client_id`パ ラメータが含まれていない、クライアント ID の値が空または無効であるなど、要求パラメータの検証に失敗しました。 |
| `invalid_grant` | 指定された許可の種類が無効であるか、サポートされていないか、検証に失敗しました (属性の検証に失敗するなど)。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |
| `attributes_required` | 1 つ以上のユーザー属性が必要です。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_grant `suberror` プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `attribute_validation_failed` | ユーザー属性の検証に失敗しました。 `invalid_attributes` パラメーターには、検証に失敗した属性のリスト (オブジェクトの配列) が含まれています。 |

#### 手順 5: サインアップ後に自動的にサインインする

ユーザーがサインアップ後に自動的にサインインする必要がある場合、アプリは `oauth/v2.0/token` エンドポイントに POST 要求を行い、前の手順で取得した継続トークンを提供してセキュリティ トークンを取得します。 トークン エンドポイントを呼び出す方法について説明します。

### エンドポイントへのユーザー属性の送信

Microsoft Entra管理センターでは、必要に応じて、または省略可能なユーザー属性を構成できます。 この構成により、エンドポイントへの呼び出しを行ったときにMicrosoft Entraがどのように応答するかが決まります。 サインアップ フローが完了するために、省略可能な属性は必要ありません。 したがって、すべての属性が省略可能な場合は、ユーザー名が検証される前にそれらを送信する必要があります。 そうしないと、省略可能な属性なしでサインアップが完了します。

次の表は、Microsoft Entraエンドポイントにユーザー属性を送信できるタイミングをまとめたものです。

| エンドポイント | 必須の属性 | 省略可能な属性 | 必須属性と省略可能属性の両方 |
| --- | --- | --- | --- |
| `/signup/v1.0/start` endpoint | Yes | Yes | Yes |
| `/signup/v1.0/continue` ユーザー名の確認前のエンドポイント | Yes | Yes | Yes |
| `/signup/v1.0/continue` ユーザー名検証後のエンドポイント | Yes | No | Yes |

### ユーザー属性値の形式

Microsoft Entra管理センターでユーザー フロー設定を構成して、ユーザーから収集する情報を指定します。 「[サインアップ時にカスタム ユーザー属性](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-define-custom-attributes)」に関する記事を使用して、ビルトインとカスタム属性の両方の値を収集する方法を確認してください。

構成する属性の**ユーザーによる入力の種類**も指定することができます。 次の表は、サポートされているユーザー入力の種類と、UI コントロールによって収集された値をMicrosoft Entraに送信する方法をまとめたものです。

| ユーザーによる入力の種類 | 送信された値の形式 |
| --- | --- |
| テキストボックス | 役職、*ソフトウェア エンジニア*などの単一の値。 |
| SingleRadioSelect | 言語、*ノルウェー語*などの 1 つの値。 |
| チェックボックス複数選択 | 趣味などの 1 つまたは複数の値、*ダンス*、または*ダンス、水泳、旅行*。 |

属性の値を送信する方法を示す要求の例を次に示します:

```http
POST /{tenant_subdomain}.onmicrosoft.com/signup/v1.0/continue HTTP/1.1
Host: {tenant_subdomain}.ciamlogin.com
Content-Type: application/x-www-form-urlencoded
 
continuation_token=ABAAEAAAAtfyo... 
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444 
&grant_type=attributes 
&attributes={"jobTitle": "Software Engineer", "extension_2588abcdwhtfeehjjeeqwertc_language": "Norwegian", "extension_2588abcdwhtfeehjjeeqwertc_hobbies": "Dancing,Swimming,Traveling"}
&continuation_token=AQABAAEAAAAtn...
```

ユーザー属性の入力型の詳細については、「[カスタム ユーザー属性の入力の種類](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-user-attributes#custom-user-attributes-input-types)」の記事を参照してください。

#### ユーザー属性の参照方法

[サインアップ ユーザー フローを作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)する場合は、サインアップ時にユーザーから収集するユーザー属性を構成します。 Microsoft Entra 管理センターのユーザー属性の名前は、ネイティブ認証 API で参照する方法とは異なります。

たとえば、Microsoft Entra 管理センターの *Display Name* は、API で *displayName* として参照されます。

ネイティブ認証 API で組み込みユーザー属性とカスタム ユーザー属性の両方を参照する方法については、 [ユーザー プロファイル](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-user-attributes) 属性に関する記事を参照してください。

### サインインフローのAPI参照

ユーザーは、サインアップに使用する認証方法でサインインする必要があります。 たとえば、メールとパスワードの認証方法を使用してサインアップするユーザーは、メールとパスワードでサインインする必要があります。

セキュリティ トークンを要求するために、アプリは 3 つのエンドポイント ( `oauth/v2.0/initiate`、 `oauth/v2.0/challenge`、 `oauth/v2.0/token`、必要に応じて `oauth/v2.0/introspect`) と対話します。

#### サインイン用のAPIエンドポイント

| エンドポイント | Description |
| --- | --- |
| `oauth/v2.0/initiate` | このエンドポイントは、サインイン フローを開始します。 アプリが既に存在するユーザー アカウントのユーザー名を使用して呼び出した場合、継続トークンを使用して成功応答を返します。 アプリがMicrosoft Entraでサポートされていない認証方法の使用を要求した場合、このエンドポイント応答は、ブラウザー ベースの認証フローを使用する必要があることをアプリに示すことができます。 |
| `oauth/v2.0/challenge` | アプリはこのエンドポイントを呼び出して、ユーザーの認証に使用するサポートされている sign-in チャレンジの種類のいずれかを選択するようにMicrosoft Entraを要求します。 テナント管理者が顧客ユーザーに対して MFA を適用する場合、アプリはこのエンドポイントを呼び出して、第 2 要素認証方法についてユーザーにチャレンジします。 |
| `oauth/v2.0/token` | このエンドポイントは、アプリから受け取ったユーザーの資格情報を検証し、アプリにセキュリティ トークンを発行します。 このエンドポイントからの応答は、ユーザーが MFA チャレンジを完了するか、強力な認証方法を登録する必要があるかを示すこともできます。 |
| `oauth/v2.0/introspect` | アプリが呼び出して、多要素認証 (MFA) に登録されている強力な認証方法の一覧を要求します。 イントロスペクト エンドポイントを使用する方法について説明します |

#### サインイン チャレンジ型

API を使用すると、アプリは、Microsoft Entraの呼び出しを行うときに、サポートする認証方法をアドバタイズできます。 これを行うために、アプリはその要求に `challenge_type` パラメーターを使用します。 このパラメーターには、さまざまな認証方法を表す定義済みの値が保持されます。

特定の認証方法では、サインアップ フロー中にアプリがMicrosoft Entraに送信するチャレンジの種類の値は、アプリがサインインしたときと同じです。 たとえば、メールとパスワードの認証方法では、サインアップとサインインの両方のフローで *oob*、*password*、*redirect* というチャレンジ型の値を使用します。

チャレンジ型の詳細については、「ネイティブ認証のチャレンジ型」の記事を参照してください。

#### サインイン フロー プロトコルの詳細

シーケンス図は、サインイン プロセスのフローを示しています。 サインイン フローは、ユーザーの認証方法によって異なります。

## [ワンタイム パスコードを電子メールで送信する](#tab/emailOtp)
[Image: 電子メール ワンタイム パスコードを使用したネイティブ認証サインインの図。]

アプリはユーザーの OTP 付きのメールを確認した後、セキュリティ トークンを受け取ります。 ワンタイム パスコードの配信が遅れたり、ユーザーのメール アドレスに配信されない場合、ユーザーは別のワンタイム パスコードの送信を要求できます。 Microsoft Entra前のパスコードが検証されていない場合は、別のワンタイム パスコードを再送信します。 Microsoft Entraワンタイム パスコードを再送信すると、以前に送信されたコードが無効になります。

## [パスワードを含む電子メール](#tab/emailPassword)
[Image: 電子メールとパスワード オプションを使用したネイティブ認証サインインの図。]

- この図は、アプリがユーザーのユーザー名 (メール) とパスワードを異なるタイミングで (場合によっては別の画面で) 収集することを示しています。 ただし、同じ画面で 2 つの値を収集するようにアプリを設計できます。
- 同じ画面でユーザー名 (メール) とパスワードを収集すると、ステップ **2** と **3** がステップ **8** と **9**にマージされます。 この場合、アプリはパスワードを保持し、必要に応じてステップ **10** で送信します。

テナント管理者がテナント ユーザーに対して MFA を有効にした場合、 `/oauth2/v2.0/token` エンドポイントからの応答は、ユーザーが既に登録済みの強力な認証方法を持っているかどうかによって異なります。

- ユーザーが強力な認証方法を登録している場合は、MFA チャレンジ フローを完了します。
- ユーザーが強力な認証方法を登録していない場合は、 強力な認証方法フローの登録を 完了します。

このシーケンス図は、MFA パスを示しています。 (1) ユーザーが既に登録済みの強力な認証方法を持っているか、(2) ユーザーが何も持っず、Just-In-Time を 1 つ登録する必要がある、という 2 つのケースについて説明します。 フローは、アプリがユーザーから正しいパスワードを収集し、/oauth2/v2.0/token を呼び出した後に開始されます。これにより、ユーザーが MFA を完了するか、強力な認証方法を登録する必要があるかを示す応答が返されます。

[Image: ネイティブ認証呼び出しトークン エンドポイントの登録認証方法または完全な MFA の図。]

---

次のセクションでは、サインイン フローを 3 つの基本的な手順にまとめます。

#### ステップ 1: サインイン フローの開始を要求する

認証フローは、アプリケーションが`/initiate` エンドポイントに POST 要求を行ってサインイン フローを開始することで始まります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/oauth2/v2.0/initiate
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=password redirect
&username=contoso-consumer@contoso.com
&capabilities=registration_required mfa_required
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `username` | Yes | *contoso-consumer@contoso.com* などの顧客ユーザーのメール。 |
| `challenge_type` | Yes | アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト (例: `oob password redirect`). リストには、常に `redirect` チャレンジ型が含まれている必要があります。 この値は、メールのワンタイム パスコードの場合は `oob redirect`、メールとパスワードの場合は `password redirect` であると想定されます。 |
| `capabilities` | No | クライアント アプリの "方法" の準備状況を説明するスペース区切りのフラグ。 `challenge_type`はチャレンジできる方法を定義しますが、`capabilities`、クライアント アプリが処理できる追加フローと表示できる UI をネイティブ認証 API に指示します。 たとえば、 `mfa_required` は、 `/introspect`、 `/challenge`、および `/token` ループを意味します。 `registration_required` は、クライアント アプリが登録 API を呼び出して登録 UI を表示します。 必要な機能がクライアント アプリに含まれていない場合、API はリダイレクトを返します。 サポートされている値は、`mfa_required` および `registration_required` です。 機能の詳細を確認します。 |

##### 成功応答

アップロードの成功の例を次に示します:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY..."
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json

```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The challenge_type list parameter does not include the 'redirect' type.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        901007
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | `challenge_type` パラメーターに無効なチャレンジ型が含まれている場合など、要求パラメーターの検証に失敗しました。 または、要求に `client_id` パラメーターが含まれていませんでした。クライアント ID 値が空または無効です。 `error_description` パラメーターを使用して、エラーの正確な原因を確認します。 |
| `unauthorized_client` | 要求で使用されるクライアント ID には有効なクライアント ID 形式がありますが、外部テナントに存在しないか、正しくありません。 |
| `invalid_client` | アプリが要求に含めるクライアント ID は、パブリック クライアントではない、ネイティブ認証が有効になっていないなど、ネイティブ認証構成がないアプリ用です。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |
| `user_not_found` | username が存在しません。 |
| `unsupported_challenge_type` | `challenge_type` パラメーター値には `redirect` チャレンジ型が含まれていません。 |

エラー パラメーターの値が *invalid\_client* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_client エラーの `suberror` プロパティの値を次 *に* 示します。

| サブエラー値 | Description |
| --- | --- |
| `nativeauthapi_disabled` | ネイティブ認証が有効になっていないアプリのクライアント ID。 |

#### ステップ 2: 認証方法を選びます

フローを続行するために、アプリは前の手順で取得した継続トークンを使用してMicrosoft Entraを要求し、ユーザーが MFA チャレンジを認証または完了するためにサポートされているチャレンジの種類のいずれかを選択します。 アプリが `/oauth2/v2.0/challenge` エンドポイントに POST 要求を行います。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/oauth2/v2.0/challenge
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=password redirect
&continuation_token=uY29tL2F1dGhlbnRpY...
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 前の要求では、 `/oauth2/v2.0/initiate` エンドポイントが呼び出されます。ユーザーが MFA チャレンジを完了した場合は、 `/oauth2/v2.0/introspect` エンドポイントが呼び出されます。 |
| `challenge_type` | No | アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト (例: `oob password redirect`). リストには、常に `redirect` チャレンジ型が含まれている必要があります。 この値は、メールのワンタイム パスコードの場合は `oob redirect`、メールとパスワードの場合は `password redirect` であると想定されます。 |
| `id` | No | `/oauth2/v2.0/introspect` エンドポイントから返される強力な認証方法の文字列識別子。 このパラメーターは、クライアント アプリがユーザーに第 2 要素認証を要求する場合に必要です。 イントロスペクト エンドポイントを使用する方法について説明します。 |

##### 成功応答

成功応答は、ユーザーの認証方法によって異なります。

## [ワンタイム パスコードを電子メールで送信する](#tab/emailOtp)
テナント管理者がMicrosoft Entra管理センターで電子メールワンタイム パスコードをユーザーの認証方法として構成した場合、Microsoft Entraはワンタイム パスコードをユーザーの電子メールに送信し、チャレンジの種類として *oob* に応答し、ワンタイム パスコードに関する詳細情報を提供します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY...",
    "challenge_type": "oob",
    "binding_method": "prompt ",
    "challenge_channel": "email",
    "challenge_target_label ": "c***r@co**o**o.com ",
    "code_length": 8
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `challenge_type` | 認証するユーザーに選択されたチャレンジ型。 |
| `binding_method` | 有効な値は *prompt* だけです。 このパラメーターは、将来的に、さらに多くのワンタイム パスコード入力方法をユーザーに提供するために使用できます。 `challenge_type` が *oob* の場合発行されます |
| `challenge_channel` | ワンタイム パスコードが送信されたチャネルの種類。 現時点では、メールがサポートされています。 |
| `challenge_target_label` | ワンタイム パスコードが送信された難読化されたメール。 |
| `code_length` | Microsoft Entra生成されるワンタイム パスコードの長さ。 |

## [パスワードを含む電子メール](#tab/emailPassword)
テナント管理者がユーザーの認証方法としてMicrosoft Entra管理センターでパスワードを使用して電子メールを構成した場合、応答は、`/oauth2/v2.0/challenge` エンドポイントに対する要求が、ユーザーが認証する方法を選択するか、MFA チャレンジを完了するかによって異なります。

**要求が認証方法を選択する場合の応答**

`/oauth2/v2.0/challenge` エンドポイントに対する要求が、ユーザーの認証方法 (第 1 要素認証) を選択する場合、Microsoft Entraは成功応答を返します。これには、チャレンジの種類として *password* が含まれます。

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "continuation_token": "uY29tL2F1dGhlbnRpY",
   "challenge_type": "password"
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `challenge_type` | Microsoft Entraは、Microsoft Entra管理センターでユーザーに対して構成された、サポートされているチャレンジの種類を返します。 この場合、値は *password* であることが期待されます。 |

**要求が MFA チャレンジを完了する場合の応答**

`/oauth2/v2.0/challenge` エンドポイントへの要求が MFA チャレンジ (第 2 要素認証) を完了する場合、Microsoft Entraはユーザーが選択した MFA チャレンジ チャネルにワンタイム パスコードを送信し、ワンタイム パスコードに関する詳細情報を提供します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY...",
    "challenge_type": "oob",
    "binding_method": "prompt ",
    "challenge_channel": "email",
    "challenge_target_label ": "c***r@co**o**o.com ",
    "code_length": 8
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `challenge_type` | ユーザーが MFA を完了するために選択したチャレンジの種類。 |
| `binding_method` | 有効な値は *prompt* だけです。 このパラメーターは、将来的に、さらに多くのワンタイム パスコード入力方法をユーザーに提供するために使用できます。 `challenge_type` が *oob* の場合発行されます |
| `challenge_channel` | ワンタイム パスコードが送信された MFA チャレンジ チャネルの種類。 サポートされている値: *電子メール、SMS*。 |
| `challenge_target_label` | ワンタイム パスコードが送信された難読化されたメール。 |
| `code_length` | Microsoft Entra生成されるワンタイム パスコードの長さ。 |

---

##### リダイレクト応答

次のシナリオでは、Web ベースの認証フローへのフォールバックが必要になる場合があります。

- クライアント アプリは、Microsoft Entraが必要とする認証方法や機能をサポートしていません。
- ユーザーは強力な認証方法として SMS を使用しようとしますが、不正な保護によって要求が高リスクと見なされた場合 (パスワード認証を使用したメールでのみ) 要求がブロックされます。

これらのシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The challenge_type list parameter does not include the 'redirect' type.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        901007
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | `challenge_type` パラメーターに無効なチャレンジ型が含まれている場合など、要求パラメーターの検証に失敗しました。 |
| `invalid_grant` | 要求に含まれる継続トークンが有効ではありません。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |
| `unsupported_challenge_type` | `challenge_type` パラメーター値には `redirect` チャレンジ型が含まれていません。 |

#### ステップ 3: セキュリティ トークンの要求

アプリは、 `oauth2/v2.0/token` エンドポイントに POST 要求を行い、セキュリティ トークンを取得するために前の手順で選択したユーザーの資格情報を提供します。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/oauth2/v2.0/token
Content-Type: application/x-www-form-urlencoded

continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444 
&grant_type=password 
&password={secure_password}
&scope=openid offline_access 
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra[継続トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#continuation-token)。 |
| `grant_type` | Yes | 許可の種類。 トークン エンドポイントを呼び出す場合、この値は、ユーザーの最初の要素認証を確認するために、サインイン フローのパスワード認証方法を使用した電子メールの  - *password* である必要があります。  - サインイン フローでの電子メール ワンタイム パスコード認証方法の *oob*。  - *サインアップ* フロー後の自動サインインのcontinuation\_token。  - セルフサービス パスワード リセット フロー後の自動サインインの*continuation\_token*。  - *強力* な [認証方法の登録フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#register-a-strong-authentication-method-api-reference)の後にcontinuation\_tokenします。  - ユーザーの第 2 要素認証を確認するときに*mfa\_oob*します。 |
| `scope` | Yes | スコープのスペースで区切られた一覧。 すべてのスコープは、 *プロファイル*、 *openid*、 *電子メール*などの OpenID Connect (OIDC) スコープと共に、1 つのリソースからのスコープである必要があります。 アプリは、ID トークンを発行するためにMicrosoft Entra*openid* スコープを含める必要があります。 Microsoft Entraが更新トークンを発行するには、アプリに *offline\_access* スコープを含める必要があります。 [Microsoft ID プラットフォームでのアクセス許可と同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)に関する詳細をご覧ください。 |
| `password` | No | アプリがユーザーから収集するパスワード値。 `{secure_password}`を、アプリがユーザーから収集するパスワード値に置き換えます。 認証方法がパスワード付きの電子メールである場合は、このパラメーターが **必要** です。 |
| `oob` | No | ユーザーが電子メールで受信するワンタイム パスコード。 必須の場合:  - プライマリ認証方法は電子メール ワンタイム パスコードです。  - プライマリ認証方法がパスワード付きの電子メールである場合、アプリは MFA チャレンジを満たすために電子メール ワンタイム パスコードを送信しています。  ワンタイム パスコードを再送信するには、 `/challenge` エンドポイントをもう一度呼び出します。 |
| `username` | No | contoso-consumer@contoso.comなど、サインアップするユーザーの電子メール。 このパラメーターは、サインアップ フローで **必要** です。 |

##### 成功した応答

アップロードの成功の例を次に示します:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "token_type": "Bearer",
    "scope": "openid profile",
    "expires_in": 4141,
    "access_token": "eyJ0eXAiOiJKV1Qi...",
    "refresh_token": "AwABAAAA...",
    "id_token": "eyJ0eXAiOiJKV1Q..."
}
```

| プロパティ | Description |
| --- | --- |
| `token_type` | トークンの種類の値を示します。 Microsoft Entraがサポートする唯一の型は、*Bearer*です。 |
| `scopes` | アクセス トークンが有効なスコープのスペース区切りのリスト。 |
| `expires_in` | アクセス トークンが有効な時間の長さ (秒単位) です。 |
| `access_token` | アプリが `/token` エンドポイントから要求したアクセス トークン。 アプリはこのアクセス トークンを使用して、Web API などのセキュリティで保護されたリソースへのアクセスを要求できます。 |
| `refresh_token` | OAuth 2.0 更新トークン。 現在のアクセス トークンの有効期限が切れた後に他のアクセス トークンを取得するために、アプリでこのトークンを使用できます。 更新トークンの有効期間は長期です。 これは、リソースへのアクセスを長期間維持できます。 アクセス トークンの更新の詳細については、「アクセス トークン [の更新](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#refresh-the-access-token)」を参照してください。 **注**: *offline\_access* スコープを要求した場合にのみ発行されます。 |
| `id_token` | ユーザーを識別するために使用される JSON Web トークン (Jwt)。 アプリはトークンをデコードして、サインインしたユーザーに関する情報を要求できます。 アプリではこの値をキャッシュして表示できます。また、機密クライアントでは認可にこのトークンを使用できます。 ID トークンの詳細については、 [Microsoft ID プラットフォームの ID トークンを](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)参照してください。**注**: *openid* スコープを要求した場合にのみ発行されます。 |

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{ 
    "error": "invalid_grant", 
    "error_description": "AADSTS901007: Error validating credentials due to invalid username or password.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [ 
        50126 
    ], 
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333", 
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
} 
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対応するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | パラメーター検証の要求に失敗しました。 何が起こったかを理解するには、エラーの説明のメッセージを使用します。 |
| `invalid_grant` | 要求に含まれる継続トークンが無効です。要求に含まれているユーザー サインイン資格情報が無効であるか、ユーザーからさらに操作が必要であるか、要求に含まれる許可の種類が不明です。 |
| `invalid_client` | 要求に含まれるクライアント ID がパブリック クライアント用ではありません。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |
| `invalid_scope` | 要求に含まれる 1 つ以上のスコープが無効です。 |
| `unauthorized_client` | 要求に含まれるクライアント ID が無効であるか、存在しません。 |
| `unsupported_grant_type` | 要求に含まれる許可の種類がサポートされていないか、正しくありません。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_grant `suberror` プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `invalid_oob_value` | アプリが送信するワンタイム パスコードの値が無効です。 |
| `mfa_required` | MFA が必要です。 応答には [継続トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#continuation-token)が含まれます。 `oauth2/v2.0/introspect` エンドポイントを呼び出して、ユーザーの登録済みの強力な認証方法を取得します。 **このサブエラーは、ユーザーのプライマリ認証方法がパスワード付きの電子メールである場合にのみ発生します。**[ユーザーが登録した強力な認証方法を取得する方法について説明します](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#get-user-registered-strong-authentication-methods)。 **注**: 場合によっては MFA が必要ですが、ネイティブ認証では `mfa_required`が返されません。 たとえば、 [強力な認証方法の登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#register-a-strong-authentication-method-api-reference) フローが `/oauth2/v2.0/token` の呼び出しの前にあり、そのフロー中に使用可能な唯一のメソッド (電子メール) が既に検証されている場合です。 |
| `registration_required` | ユーザーは MFA チャレンジを完了する必要がありますが、強力な認証方法が登録されていません。 ユーザーに登録を求めるメッセージを表示します。 **このエラーは、ユーザーのプライマリ認証方法がパスワード付きの電子メールである場合に発生します。**[強力な認証方法を登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#register-a-strong-authentication-method-api-reference)方法について説明します。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{     
    "challenge_type": "redirect",
    "redirect_reason": "Client is missing registration_required capability"
} 
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |
| `redirect_reason` | リダイレクトが必要な理由。 たとえば、Microsoft Entraは、MFA または強力な認証方法の登録が必要であることを検出しますが、アプリでは要求にこれらの機能が含まれていませんでした。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

#### ユーザーが登録した強力な認証方法を取得する

`oauth2/v2.0/introspect` エンドポイントを使用して、登録されている強力な認証方法のユーザーの一覧を要求します。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/oauth2/v2.0/introspect
Content-Type: application/x-www-form-urlencoded
continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |

##### 成功応答

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY...",
    "methods":[
        {
            "id":"0a0a0a0a-1111-bbbb-2222-3c3c3c3c3c3c",
            "challenge_type":"oob",
            "challenge_channel":"email",
            "login_hint":"c***r@co**o**o.com"
        },
        {
          "id": "1b1b1b1b-2222-cccc-3333-4d4d4d4d4d4d",
          "challenge_type": "oob",
          "challenge_channel": "sms",
          "login_hint": "+1********6"
        }
    ]
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `methods` | ユーザーが登録した強力な認証方法の一覧 (オブジェクト)。 |

MFA メソッド オブジェクトには、次のプロパティがあります。

| プロパティ | Description |
| --- | --- |
| `id` | MFA メソッドの自動生成された一意の文字列識別子。 アプリは、`id` エンドポイントを呼び出すときに`/oauth2/v2.0/challenge`としてこの文字列を使用します。 |
| `challenge_type` | MFA メソッドとして使用するユーザーに対して選択されたチャレンジの種類。 現在サポートされているチャレンジの種類は *oob です*。 |
| `challenge_channel` | MFA メソッドが送信されるチャネルの種類。 現在サポートされているチャレンジ チャネルは *電子メールです*。 |
| `login_hint` | 難読化された電子メールなどの強力な認証方法のヒント。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The continuation_token provided is not valid for this endpoint.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        50126
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | パラメーター検証の要求に失敗しました。 何が起こったかを理解するには、エラーの説明のメッセージを使用します。 |
| `invalid_client` | 要求に含まれるクライアント ID がパブリック クライアント用ではありません。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |
| `server_error` | 要求に問題が発生しました。 |

クライアント アプリがユーザーに登録されている強力な認証方法の一覧を正常に取得すると、ユーザーは MFA チャレンジを完了するために使用する方法を選択します。 その後、フローは次のように進みます。

1. クライアント アプリは `/oauth2/v2.0/challenge` を呼び出し、 `/oauth2/v2.0/introspect` から取得した継続トークンと、選択した MFA メソッドの `id` を含めます。

    ```http
    POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/oauth2/v2.0/challenge
    Content-Type: application/x-www-form-urlencoded
    client_id=00001111-aaaa-2222-bbbb-3333cccc4444
    &id=0a0a0a0a-1111-bbbb-2222-3c3c3c3c3c3c
    &continuation_token=uY29tL2F1dGhlbnRpY...
    ```
2. Microsoft Entra、電子メールなどのチャレンジ コードをユーザーのチャレンジ チャネルに送信し、継続トークンと MFA チャレンジの詳細を使用してクライアント アプリに応答します。

    ```http
    HTTP/1.1 200 OK
    Content-Type: application/json
    ```

    ```json
    {
        "continuation_token": "uY29tL2F1dGhlbnRpY...",
        "challenge_type": "oob",
        "binding_method": "prompt ",
        "challenge_channel": "email",
        "challenge_target_label ": "c***r@co**o**o.com ",
        "code_length": 8
    }
    ```
3. アプリは、 `/oauth2/v2.0/token` エンドポイントに POST 要求を行い、継続トークン、正しい許可の種類、対応する許可の種類の値を含め、セキュリティ トークンを取得できるようになりました。 セキュリティ トークンの要求で想定される応答を参照してください。

    ```http
    POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/oauth2/v2.0/token
    Content-Type: application/x-www-form-urlencoded
    client_id=00001111-aaaa-2222-bbbb-3333cccc4444
    &continuation_token=uY29tL2F1dGhlbnRpY...
    &grant_type=mfa_oob
    &oob={otp_code}
    &scope=openid offline_access
    ```

### 強力な認証方法の API リファレンスを登録する

ネイティブ認証では、強力な認証方法の登録がサポートされます。 アプリが /oauth2/v2.0/token エンドポイントを呼び出し、MFA が必要であるが、ユーザーに強力なメソッドが登録されていない場合、応答 *registration\_required*は、トークンを発行する前にユーザーに登録するようアプリに指示します。

クライアント アプリは、強力な認証方法を登録するフローを完了した後、 `/oauth2/v2.0/token` エンドポイントを呼び出してセキュリティ トークンを要求します。

#### 強力な認証方法の登録エンドポイント

強力な認証方法登録 API を使用するために、アプリは次の表に示すエンドポイントを使用します。

| エンドポイント | Description |
| --- | --- |
| `/register/v1.0/introspect` | このエンドポイントを呼び出して、ユーザーが登録できる強力な認証方法の一覧をフェッチします。 |
| `/register/v1.0/challenge` | このエンドポイントを呼び出して、電子メールワンタイム パスコードなど、チャレンジをユーザーに送信します。 |
| `/register/v1.0/continue` | このエンドポイントを呼び出して、アプリがユーザーから収集するチャレンジ (ワンタイム パスコードなど) を送信して、強力な認証方法を登録するフローを完了します。 呼び出しが成功し、継続トークンを取得したら、 `/oauth2/v2.0/token` エンドポイントを呼び出してセキュリティ トークンを要求します。 トークン エンドポイントを呼び出す方法について説明します。 |

#### 手順 1: 強力な認証方法の一覧を取得する

登録フローは、ユーザーが登録を許可されている強力な認証方法の一覧をアプリが要求したときに開始されます。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/register/v1.0/introspect
Content-Type: application/x-www-form-urlencoded
?continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |

##### 成功応答

アップロードの成功の例を次に示します:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY...",
    "methods":[
        {
            "id":"email",
            "challenge_type":"oob",
            "challenge_channel":"email",
            "login_hint":"caseyjensen@contoso.com"
        },
        {
          "id": "sms",
          "challenge_type": "oob",
          "challenge_channel": "sms"
        }
    ]
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `methods` | ユーザーが登録できる強力な認証方法の (オブジェクトの) 一覧。 |

強力な認証方法オブジェクトには、次のプロパティがあります。

| プロパティ | Description |
| --- | --- |
| `id` | メソッドの文字列キー。 サポートされている値 *の電子メール、SMS*。 |
| `challenge_type` | MFA メソッドとして使用するユーザーに対して選択されたチャレンジの種類。 現在サポートされているチャレンジの種類は *oob です*。 |
| `challenge_channel` | MFA メソッドが送信されるチャネルの種類。 サポートされている値 *の電子メール、SMS*。 |
| `login_hint` | 電子メールなどの強力な認証方法のヒント。 この値は、クライアント アプリによって電子メール テキスト ボックスを事前入力するために使用されます。 |

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The continuation_token provided is not valid for this endpoint.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        50126
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗したか、要求に `client_id` パラメーターが含まれていない、クライアント ID 値が空か無効か、外部テナント管理者がすべてのテナント ユーザーに対してメール OTP を有効にしていないなど、要求パラメーターの検証に失敗しました。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |

#### 手順 2: 強力な認証方法を選択する

この手順では、ユーザーが登録する強力な認証方法を送信します。 Microsoft Entra、電子メールワンタイム パスコードなどのチャレンジをユーザーに送信します。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/register/v1.0/challenge

?continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob
&challenge_channel=email
&challenge_target=contoso-consumer@contoso.com
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `continuation_token` | Yes | continuation トークン`/register/v1.0/introspect` エンドポイントから返Microsoft Entra |
| `challenge_type` | Yes | 認証方法のチャレンジの種類。 現在の型は *oob* です。 |
| `challenge_target` | Yes | ユーザーが登録する電子メールまたは電話番号。 |
| `challenge_channel` | No | チャレンジを送信するチャネル。 サポートされているチャレンジ チャネルの値: *電子メール、SMS*。 |

##### 成功応答

成功した応答の例を次に示します。

例 1:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
  "continuation_token": "uY29tL2F1dGhlbnRpY...",
  "challenge_type": "oob",
  "binding_method": "prompt",
  "challenge_target": "contoso-consumer@contoso.com",
  "challenge_channel": "email",
  "code_length": 8
}
```

例 2:

サインアップ フローが強力な認証方法の登録フローの前にあり、 `/register/v1.0/challenge` エンドポイントに送信された電子メールがサインアップ フローで検証されたものと一致する場合、Native Authentication API はチャレンジをユーザーに送信せずにメソッドを登録します。 この場合、応答は次のスニペットのようになります。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
  "continuation_token": "uY29tL2F1dGhlbnRpY...",
  "challenge_type": "preverified"
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `challenge_type` | 認証に使用するユーザーに対して選択されたチャレンジの種類 ( *oob* など)、強力な認証方法が事前検証された場合は *事前* 検証済み。 |
| `binding_method` | 有効な値は *prompt* だけです。 このパラメータは、将来的に、さらに多くのワンタイム パスコード入力方法をユーザーに提供するために使用できます。 `challenge_type`が *oob* であり、強力な認証方法が事前検証されていない場合に発行されます。 |
| `challenge_channel` | ワンタイム パスコードが送信されたチャネルの種類。 サポートされている値 *の電子メール、SMS*。 強力な認証方法が事前検証されていない場合に返されます。 |
| `code_length` | `binding_method`がプロンプトの場合のワンタイム パスコードの長さ。 強力な認証方法が事前検証されていない場合に返されます。 |
| `challenge_target` | チャレンジが送信されたターゲット。 これは、要求で指定された入力と同じです。 強力な認証方法が事前検証されていない場合に返されます。 |
| `interval` | /register/continue のポーリングの間にクライアントが待機する間隔 (秒単位)。 `prompt=none`し、強力な認証方法が事前検証されていない場合にのみ返されます。 クライアントは、Native Authentication API から `HTTP 429` を受け取るたびに間隔を 2 倍にする必要があります。 |

##### エラー応答

ここでのエラーは、 `/register/v1.0/introspect` エンドポイントを呼び出すときに発生する可能性があるエラーと似ています。 ただし、電話番号を登録するときに、電話番号が高リスクと見なされる場合は、要求がブロックされる可能性があります。

要求がブロックされた場合に発生する可能性のあるエラーを次に示します。

| エラー値 | Description |
| --- | --- |
| `access_denied` | SMS がブロックされました。 |

エラー パラメーターの値が *access\_denied* の場合、Microsoft Entraは応答にサブエラー プロパティを含めます。 invalid\_grant エラーのサブエラー プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `provider_blocked_by_admin` | テナント管理者が電話リージョンをブロックしました。 |
| `provider_blocked_by_rep` | 多要素認証方法がブロックされています (電話番号は RepMap によってブロックされました)。 |

#### 手順 3: チャレンジを送信する

この手順では、 `/register/v1.0/continue` エンドポイントを呼び出して、強力な認証方法の登録を完了します。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/register/v1.0/continue

?continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&grant_type=oob
&oob={otp_code}
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `grant_type` | Yes | 許可の種類。 現在サポートされている値は *oob* *です。*`/register/v1.0/challenge` エンドポイントで強力な認証方法が事前検証される場合はcontinuation\_token。 |
| `oob` | No | 顧客ユーザーがメールで受け取ったワンタイム パスコード。 `{otp_code}` を顧客ユーザーがメールで受け取ったワンタイム パスコードの値に置き換えます。 **ワンタイム パスコードを再送信**するには、アプリで `/register/v1.0/challenge` エンドポイントにもう一度要求を行う必要があります。 `/register/v1.0/challenge` エンドポイントで強力な認証方法が事前検証されていない場合に必要です。 |

##### 成功応答

アップロードの成功の例を次に示します:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
  "continuation_token": "uY29tL2F1dGhlbnRpY..."
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返すコンティニュエーション トークン。 この継続トークンを使用して、 `/oauth2/v2.0/token` エンドポイントを呼び出してセキュリティ トークンを要求します。 トークン エンドポイントを呼び出す方法について説明します。 |

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS55200: The continuation_token is invalid.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        55200
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗したか、要求に `client_id` パラメーターが含まれていない、クライアント ID 値が空か無効か、外部テナント管理者がすべてのテナント ユーザーに対してメール OTP を有効にしていないなど、要求パラメーターの検証に失敗しました。 |
| `invalid_grant` | 要求に含まれる許可の種類が有効またはサポートされていないか、OTP 値が正しくありません。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_grant `suberror` プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `invalid_oob_value` | ワンタイム パスコードの値が無効です。 |

### セルフサービス パスワード リセット (SSPR)

**プライマリ認証方法がパスワード付きの電子メールであるユーザーの場合は**、セルフサービス パスワード リセット (SSPR) API を使用して、顧客ユーザーが自分のパスワードをリセットできるようにします。 この API は、パスワードを忘れた場合やパスワードを変更するシナリオに使用できます。

#### セルフサービスパスワードリセット用のAPIエンドポイント

この API を使用するために、アプリは次の表に示すエンドポイントを使用します。

| エンドポイント | Description |
| --- | --- |
| `/resetpassword/v1.0/start` | 顧客ユーザーがアプリの **[パスワードを忘れた場合]** または **[パスワードの変更]** リンクまたはボタンを選択すると、アプリによってこのエンドポイントが呼び出されます。 このエンドポイントは、ユーザーのユーザー名 (電子メール) を検証し、パスワード リセット フローで使用する *継続トークン* を返します。 アプリがMicrosoft Entraでサポートされていない認証方法の使用を要求した場合、このエンドポイント応答は、ブラウザー ベースの認証フローを使用する必要があることをアプリに示すことができます。 |
| `/resetpassword/v1.0/challenge` | クライアントと*継続トークン*でサポートされているチャレンジ型の一覧を受け入れます。 優先する復旧資格情報のいずれかにチャレンジが発行されます。 たとえば、oob チャレンジは、顧客ユーザー アカウントに関連付けられているメール アドレスに帯域外ワンタイム パスコードを発行します。 アプリがMicrosoft Entraでサポートされていない認証方法の使用を要求した場合、このエンドポイント応答は、ブラウザー ベースの認証フローを使用する必要があることをアプリに示すことができます。 |
| `/resetpassword/v1.0/continue` | `/resetpassword/v1.0/challenge` エンドポイントによって発行されたチャレンジを検証し、 エンドポイントの`/resetpassword/v1.0/submit`を返すか、ユーザーに別のチャレンジを発行します。 |
| `/resetpassword/v1.0/submit` | ユーザーによる新しいパスワード入力と*継続トークン*を受け入れて、パスワード リセット フローを完了します。 このエンドポイントは、別の*継続トークン*を発行します。 |
| `/resetpassword/v1.0/poll_completion` | アプリは、 エンドポイントによって発行された`/resetpassword/v1.0/submit`を使用して、パスワード リセット要求の状態を確認できます。 |
| `oauth2/v2.0/token` | パスワードのリセットが成功した場合、アプリは、 `/resetpassword/v1.0/poll_completion` エンドポイントから取得した継続トークンを使用して、 `oauth2/v2.0/token` エンドポイントからセキュリティ トークンを取得できます。 |

#### セルフサービス パスワード リセット チャレンジ型

API を使用すると、アプリは、Microsoft Entraの呼び出しを行うときに、サポートする認証方法をアドバタイズできます。 これを行うために、アプリはその要求に `challenge_type` パラメーターを使用します。 このパラメーターには、さまざまな認証方法を表す定義済みの値が保持されます。

SSPR フローの場合、チャレンジ型の値は oob および redirect です。

チャレンジ型の詳細については、「ネイティブ認証のチャレンジ型」を参照してください。

#### セルフサービス パスワード リセット フロー プロトコルの詳細

シーケンス図は、パスワード リセット プロセスのフローを示しています。

[Image: ネイティブ認証セルフサービス パスワード リセット フローの図。]

この図は、アプリがユーザーのユーザー名 (メール) とパスワードを異なるタイミングで (場合によっては別の画面で) 収集することを示しています。 ただし、同じ画面でユーザー名 (メール) と新しいパスワードを収集するようにアプリを設計できます。 この場合、アプリはパスワードを保持し、必要に応じて `/resetpassword/v1.0/submit` エンドポイントを介して送信します。

#### ステップ 1: セルフサービス パスワード リセット フローの開始を要求する

パスワード リセット フローは、アプリがエンドポイントに `/resetpassword/v1.0/start` POST 要求を行ってセルフサービス パスワード リセット フローを開始することから始まります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/resetpassword/v1.0/start
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob redirect
&username=contoso-consumer@contoso.com
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `username` | Yes | *contoso-consumer@contoso.com* などの顧客ユーザーのメール。 |
| `challenge_type` | Yes | アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト (例: `oob password redirect`). リストには、常に `redirect` チャレンジ型が含まれている必要があります。 この要求では、値に`oob redirect` を含める必要があります。 |
| `capabilities` | No | クライアント アプリの "方法" の準備状況を説明するスペース区切りのフラグ。 `challenge_type`はチャレンジできる方法を定義しますが、`capabilities`、クライアント アプリが処理できる追加フローと表示できる UI をネイティブ認証 API に指示します。 たとえば、 `mfa_required` は別の `/challenge` と `/token` ループを意味します。 `registration_required` は、クライアント アプリが登録 API を呼び出し、登録 UI を表示します。 必要な機能がクライアント アプリによってアドバタイズされていない場合、API はリダイレクトを返します。 サポートされている値は、`mfa_required` および `registration_required` です。 機能の詳細を確認します。 |

##### 成功応答

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY..."
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The challenge_type list parameter does not include the 'redirect' type.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        901007
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | `challenge_type` パラメーターに無効なチャレンジ型が含まれる場合、または要求に `client_id` パラメーターが含まれない場合、クライアント ID 値が空または無効な場合など、要求パラメーター認証が失敗しました。 `error_description` パラメーターを使用して、エラーの正確な原因を確認します。 |
| `user_not_found` | username が存在しません。 |
| `unsupported_challenge_type` | `challenge_type` パラメーター値には `redirect` チャレンジ型が含まれていません。 |
| `invalid_client` | アプリが要求に含めるクライアント ID は、パブリック クライアントではない、ネイティブ認証が有効になっていないなど、ネイティブ認証構成がないアプリ用です。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |
| `unauthorized_client` | 要求で使用されるクライアント ID には有効なクライアント ID 形式がありますが、外部テナントに存在しないか、正しくありません。 |

エラー パラメーターの値が *invalid\_client* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_client エラーの `suberror` プロパティの値を次 *に* 示します。

| サブエラー値 | Description |
| --- | --- |
| `nativeauthapi_disabled` | ネイティブ認証が有効になっていないアプリのクライアント ID。 |

#### ステップ 2: 認証方法を選びます

フローを続行するために、アプリは前の手順で取得した継続トークンを使用してMicrosoft Entraを要求し、ユーザーが認証に使用するためにサポートされているチャレンジの種類のいずれかを選択します。 アプリが `/resetpassword/v1.0/challenge` エンドポイントに POST 要求を行います。 この要求が成功した場合、Microsoft Entraはユーザーのアカウント電子メールにワンタイム パスコードを送信します。 現時点では、メール OTP のみがサポートされています。

次に例を示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/resetpassword/v1.0/challenge
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob redirect
&continuation_token=uY29tL2F1dGhlbnRpY...
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `challenge_type` | No | アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト (例: `oob redirect`). リストには、常に `redirect` チャレンジ型が含まれている必要があります。 この要求では、値に`oob redirect` を含める必要があります。 |

##### 成功応答

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY...",
    "challenge_type": "oob",
    "binding_method": "prompt ",
    "challenge_channel": "email",
    "challenge_target_label ": "c***r@co**o**o.com ",
    "code_length": 8
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `challenge_type` | 認証するユーザーに選択されたチャレンジ型。 |
| `binding_method` | 有効な値は *prompt* だけです。 このパラメータは、将来的に、さらに多くのワンタイム パスコード入力方法をユーザーに提供するために使用できます。 `challenge_type` が *oob* の場合発行されます |
| `challenge_channel` | ワンタイム パスコードが送信されたチャネルの種類。 現時点では、メールがサポートされています。 |
| `challenge_target_label` | ワンタイム パスコードが送信された難読化されたメール。 ユーザーに対して MFA が有効になっている場合、ワンタイム パスコードを含む電子メールが次のアドレスに送信されます。  - 電子メール アドレスがアカウントの電子メール アドレスと異なる場合に、強力な認証方法として使用される電子メール アドレス。  - 強力な認証方法が SMS の場合のアカウントの電子メール アドレス。 |
| `code_length` | Microsoft Entra生成されるワンタイム パスコードの長さ。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The challenge_type list parameter does not include the 'redirect' type.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        901007
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | `challenge_type` パラメーターに無効なチャレンジ型が含まれている場合や*継続トークン*の検証に失敗した場合など、要求パラメーターの検証に失敗しました。 |
| `expired_token` | 継続トークンが期限切れです。 |
| `unsupported_challenge_type` | `challenge_type` パラメーター値には `redirect` チャレンジ型が含まれていません。 |

#### 手順 3: ワンタイム パスコードを送信する

その後、アプリは `/resetpassword/v1.0/continue` エンドポイントに POST 要求を行います。 要求には、前のステップで選択したユーザーの資格情報と、`/resetpassword/v1.0/challenge` エンドポイントから発行された継続トークンをアプリに含める必要があります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/resetpassword/v1.0/continue
Content-Type: application/x-www-form-urlencoded
continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&grant_type=oob
&oob={otp_code}
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `grant_type` | Yes | 有効な値は *oob* だけです。 |
| `oob` | Yes | 顧客ユーザーがメールで受け取ったワンタイム パスコード。 `{otp_code}` を顧客ユーザーがメールで受け取ったワンタイム パスコードに置き換えます。 **ワンタイム パスコードを再送信**するには、アプリで `/resetpassword/v1.0/challenge` エンドポイントにもう一度要求を行う必要があります。 |

##### 成功応答

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "expires_in": 600,
    "continuation_token": "czZCaGRSa3F0MzpnW..."
}
```

| プロパティ | Description |
| --- | --- |
| `expires_in` | *continuation\_token* の有効期限が切れるまでの時間 (秒単位)。 `expires_in` の最大値は **600 秒**です。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS55200: The continuation_token is invalid.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        55200
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `suberror` | エラーの種類を詳細に分類するのに使用できるエラー コード文字列。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗したか、要求に `client_id` パラメーターが含まれていないか、クライアント ID 値が空か無効か、外部テナント管理者がすべてのテナント ユーザーに対して SSPR とメール OTP を有効にしていないなど、要求パラメーターの検証に失敗しました。 `error_description` パラメーターを使用して、エラーの正確な原因を確認します。 |
| `invalid_grant` | 許可の種類が不明であるか、予想される許可の種類の値と一致しません。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |
| `expired_token` | 継続トークンが期限切れです。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_grant `suberror` プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `invalid_oob_value` | ワンタイム パスコードの値が無効です。 |

#### ステップ 4: 新しいパスワードを送信する

アプリはユーザーから新しいパスワードを収集し、 エンドポイントによって発行された`/resetpassword/v1.0/continue`を使用して、`/resetpassword/v1.0/submit` エンドポイントに POST 要求を行ってパスワードを送信します。

次に例を示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/resetpassword/v1.0/submit
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&continuation_token=czZCaGRSa3F0Mzp...
&new_password={new_password}
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `new_password` | Yes | ユーザーの新しいパスワード。 `{new_password}` をユーザーの新しいパスワードに置き換えます。 アプリの UI でパスワードの確認フィールドを指定して、ユーザーが使用するパスワードを認識していることを確認するのはユーザーの責任です。 また、組織のポリシーに従って、何が強力なパスワードであるかをユーザーに認識させる必要があります。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |

##### 成功応答

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY...",
    "poll_interval": 2
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `poll_interval` | `/resetpassword/v1.0/poll_completion` エンドポイントを介してパスワード リセット要求の状態を確認するために、ポーリング要求の間にアプリが待機する必要がある最小時間 (秒) (ステップ 5 を参照) |

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The challenge_type list parameter does not include the 'redirect' type.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        901007
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `suberror` | エラーの種類を詳細に分類するのに使用できるエラー コード文字列。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗するなど、要求パラメーターの検証に失敗しました。 |
| `expired_token` | *継続トークン*が期限切れです。 |
| `invalid_grant` | 送信されたパスワードが短すぎるなど、送信された許可が無効です。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 `suberror` プロパティで使用できる値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `password_too_weak` | 複雑さの要件を満たしていないため、パスワードが弱すぎます。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_too_short` | 新しいパスワードは 8 文字未満です。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_too_long` | 新しいパスワードが 256 文字を超えています。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_recently_used` | 新しいパスワードは、最近使用したパスワードと同じにすることはできません。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_banned` | 新しいパスワードには、禁止されている単語、語句、またはパターンが含まれています。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_is_invalid` | パスワードは無効です。たとえば、許可されていない文字が使用されているためです。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |

#### ステップ 5: パスワード リセットの状態をポーリングする

最後に、新しいパスワードを使用してユーザーの構成を更新すると多少の遅延が発生するため、アプリは `/resetpassword/v1.0/poll_completion` エンドポイントを使用して、パスワード リセット状態のMicrosoft Entraをポーリングできます。 ポーリング要求の間にアプリが待機する必要がある最小時間 (秒単位) は、`/resetpassword/v1.0/submit` パラメーターの `poll_interval` エンドポイントから返されます。

次に例を示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/resetpassword/v1.0/poll_completion
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&continuation_token=czZCaGRSa3F0...
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |

##### 成功応答

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "status": "succeeded",
    "continuation_token":"czZCaGRSa3F0..."
}
```

| プロパティ | Description |
| --- | --- |
| `status` | パスワード リセット要求の状態。 Microsoft Entraが *failed* の状態を返す場合、アプリは、`/resetpassword/v1.0/submit` エンドポイントに別の要求を行って新しいパスワードを再送信し、新しい継続トークンを含めることができます。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 状態が *ucceeded* の場合、Microsoft Entraが返す継続トークンを使用して、セキュリティ トークンの`oauth2/v2.0/token` で説明されているように、 エンドポイント経由でセキュリティ トークンを要求できます。 つまり、ユーザーがパスワードを正常にリセットした後は、新しいサインイン フローを開始しなくても、アプリに直接サインインできます。 |

Microsoft Entraが返す可能性のある状態を次に示します (`status` パラメーターの使用可能な値)。

| エラー値 | Description |
| --- | --- |
| `succeeded` | パスワードのリセットが正常に完了しました。 |
| `failed` | パスワードのリセットに失敗しました。 アプリは、`/resetpassword/v1.0/submit` エンドポイントに別の要求を行うことで、新しいパスワードを再送信できます。 |
| `not_started` | パスワードのリセットが開始されていません。 アプリは後でもう一度状態を確認できます。 |
| `in_progress` | パスワードのリセットが進行中です。 アプリは後でもう一度状態を確認できます。 |

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "expired_token",
    "error_description": "AADSTS901007: The continuation_token is expired.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        552003
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗するなど、要求パラメーターの検証に失敗しました。 |
| `expired_token` | *継続トークン*が期限切れです。 |

#### パスワードのリセット後に自動的にサインインする

パスワードのリセットが成功した後にユーザーがサインインする必要がある場合。 アプリは、 `/oauth2/v2.0/token` エンドポイントを呼び出す必要があります。 トークン エンドポイントを呼び出す方法について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/concept-native-authentication-sms-mfa-third-party-fraud-protection"} -->
## 埋め込みネイティブ認証の概要 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-sms-mfa-third-party-fraud-protection
- Service: identity-platform / external
- Article date: 2026-11-17
- Summary: 埋め込みネイティブ認証によってアプリケーションがインターフェイスを制御し、Microsoft Entra 外部 ID が認証を制御する方法を理解します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

埋め込みネイティブ認証は、アプリケーションがサインアップ、サインイン、パスワード リセットを提示できる一方で、Microsoft Entra 外部 ID が資格情報を検証し、認証要件を適用する認証アプローチです。 アプリはインターフェイスを制御し、ネイティブ認証 API によって返されるアクション、使用可能なメソッド、およびリンクを処理します。

### API バージョンの範囲

Important

ネイティブ認証 API V2 はプレビュー段階です。 [ネイティブ認証 API V1](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1) は一般提供されています。 プレビュー機能に適用される法的条件については、[Microsoft Azure プレビューの追加使用条件](https://azure.microsoft.com/support/legal/preview-supplemental-terms/)を参照してください。

プライマリ参照は、`/api/v2.0` などのネイティブなルートを備えた、レスポンス駆動型のネイティブ認証 API について説明します。 バージョンやパスを書き換えずに、サービスから返されるリンクに従います。 `/oauth2/v2.0` OAuth エンドポイント パスは、V1 統合でも使用されます。

既存の V1 統合では、 [V1 API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1) とその [SDK ライブラリ参照](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#sdk-references)を引き続き使用できます。 従来の V1 ガイドとチュートリアルは、このドキュメントから削除されています。 このドキュメントの変更は、V1 またはその SDK の提供終了を発表するものではありません。 プラットフォームとパッケージの要件については [、SDK の互換性と移行](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-migrate-native-authentication-v1-v2#sdk-compatibility) に関する説明を参照してください。

### アプリケーション所有のエクスペリエンス、サービスによって制御される認証

埋め込みネイティブ認証を使用すると、モバイル、デスクトップ、またはシングルページ アプリケーション (SPA) が独自のインターフェイス内で認証を行えます。 アプリケーションは、レイアウト、相互作用、検証のフィードバックを制御します。 Microsoft Entra 外部 IDは、資格情報の検証、認証要件の適用、トークンの発行を行います。

テナントポリシーと条件付きアクセス ポリシーとアプリケーションのユーザー フローは、Microsoftホスト型認証、埋め込みネイティブ認証、Bring Your Own UX (BYO UX) に適用されます。 プレゼンテーションと統合の責任は異なります。 埋め込みネイティブ認証を使用すると、パスワード検証後の第 2 要素チャレンジや電子メール検証後の属性の収集など、必要な操作がアプリで処理されます。

Microsoftホスト型認証では、アプリの代わりにページが表示されます。 チームがインターフェイスの制御を必要とし、応答処理とセキュリティの責任を実装できる場合は、埋め込みネイティブ認証を選択します。 より広範な比較については、「 [認証方法の選択](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-choose-authentication-approach) 」を参照してください。

### 顧客体験

各体験は、同じ承認トランザクションで囲まれています。 アプリが承認を開始し、返された認証操作を完了し、承認を再開して、承認コードをトークンと交換します。

| 旅路 | Behavior |
| --- | --- |
| **サインアップ** | パスワード付きメールまたはパスワードなしの電子メール ワンタイム パスコード (OTP) アカウントを作成します。 属性を収集し、ユーザーフローで要求される確認手順を完了します。 |
| **サインイン** | 顧客の識別子と完全なパスワード、または提供されている方法を使用してメールによるワンタイムパスコード確認を送信します。 ユーザー名とパスワードによるサインインは、構成済みのローカル アカウントでも使用できます。 |
| **パスワードのリセット** | 提供されたメールまたは SMS によるワンタイム パスコードを確認し、置換パスワードを送信して、パスワード更新ポーリング応答に従います。 サインイン検出の前に、またはパスワード メソッドの `recover` リンクから、回復を開始できます。 |
| **多要素認証 (MFA) とインライン登録** | ポリシーで MFA が必要な場合は、メールまたは SMS による認証を完了します。 登録が必要な場合は、返された `enroll` および `activate` 操作を処理します。 電子メール OTP 第 1 要素アカウントでは、SMS などの別の第 2 要素が使用されます。 |
| **サインアップまたはパスワードリセット後のポリシー要件** | トークンを要求する前に、MFA や条件付きアクセスなど、必要な認証を引き続き処理してください。 アカウントの作成またはパスワードの更新を完了しても、ポリシーはバイパスされません。 |

現在のトランザクションで使用できるジャーニーと方法を選択します。 アプリケーションでは、選択肢を提示したり、それらのオプション内でそのフロー ロジックを適用したりできます。

ネイティブ認証 API では、フェデレーション、第 1 要素としての電話番号、時間ベースのワンタイム パスワード (TOTP)、パスキー、プッシュ認証、または外部 MFA メソッドはサポートされていません。 後続の操作でのステップアップ認証と、プロファイルまたは資格情報管理 API でネイティブ発行トークンを使用することはサポートされていません。 Microsoftホスト型認証と BYO UX との比較については、[メソッドと統合のマトリックス](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers#methods-and-journeys-by-approach)を参照してください。

サポートされているカスタム認証拡張機能イベントについては、アプローチの [比較](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers#custom-authentication-extension-applicability)を参照してください。 構成については、「 [カスタム認証拡張機能](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-custom-extensions)」を参照してください。

### 統合の責任

構成ガイドと API リファレンスを使用して直接統合するか、文書化された JavaScript、Android、または Apple SDK を使用します。 [SDK クイック スタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-native-authentication)は、React Next.js サンプルを構成します。 SDK エントリ ポイントとサポートされる継続インターフェイスは、パッケージとプラットフォームに固有です。

| 責任 | アプリケーションが実装する内容 |
| --- | --- |
| **応答処理** | 最新の `state`、`action`、およびリンクを使用して、ユーザーの選択またはアプリケーション フロー ロジックを通じて許可された操作を選択します。 |
| **メソッドの選択** | 返されたメソッドから選択し、必要に応じマスクされたヒントを使用し、選択したメソッドのリンクに従います。 |
| **属性の収集** | 返されるフィールドの要件と検証メタデータに従って値を収集します。 ページ グループ化メタデータは必要ありません。 |
| **トランザクションの継続性** | 最新の継続トークンをメモリ内に保持し、同じ応答からのリンクでのみ使用します。 |
| **認可** | 最初に必要な範囲を要求し、最後の認証コードをトークンに交換します。 |
| **回復** | 資格情報を自動的に再生することなく、検証エラー、スロットリング、期限切れ、サポートされていない対話、およびキャンセルを処理します。 個別に構成されたブラウザーのサインインによって、新しい認証の試行が開始されます。ネイティブ側で進行中の認証プロセスは再開されません。 |

埋め込みネイティブ認証と BYO UX Web サイトを使用する SPA には、クロスオリジン ブラウザー API 呼び出し用のプロキシまたはエッジクロスオリジン リソース共有 (CORS) ポリシーが必要です。 ネイティブ HTTP トランスポートを使用する Android と iOS のアプリでは、CORS または CORS プロキシは必要ありません。 [ネイティブ認証 CORS の概念を](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-cors)参照してください。

Native Authentication API V2 では、クロスサイト 要求フォージェリ (CSRF) から保護するために、SPA などのブラウザー ベースのアプリには、テナント検証済みのカスタム ドメインが必要です。 ネイティブ HTTP トランスポートを使用する Android アプリや iOS アプリなどのブラウザー以外のクライアントでは、カスタム ドメインは必要ありません。 埋め込みブラウザーまたは Web ビューは、ネイティブ HTTP トランスポートではありません。 BYO UX Web サイトには、引き続きテナント検証カスタム ドメインが必要です。 ジャーニーを開始する前に、サービス認証情報を構成してください。[API 認証情報の構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app#configure-the-api-authority)を参照してください。

### セキュリティの境界

アプリケーションが資格情報を処理するため、パスワード、ワンタイム パスコード、継続トークン、承認コード、発行済みトークンを保護します。 HTTPS を使用します。認証の本文をログに記録したり、資格情報の応答をキャッシュしたりしないでください。 トランザクション データを送信する前に、返された URL 権限を検証します。

クライアント側の検証を使用して、お客様が入力を修正できるようにします。 サービスは認証要求を検証します。

### セッション境界

埋め込みネイティブ認証では、埋め込み Web ビューのシングル サインオン (SSO) がサポートされます。 サインインしたネイティブ アプリは、Web リソースのアクセス トークンを要求し、Webview 要求の `Authorization` ヘッダーに含めます。 リソースはトークンを検証し、セッションを確立し、別のサインイン プロンプトなしでアクセスできるようにします。 「[ネイティブ アプリからの埋め込み Web ビューを認証する](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-webview-sso)」を参照してください。

ネイティブ アプリからサインアウトしても、他のアプリケーションまたはブラウザー セッションは終了しません。 サインアウト エクスペリエンスで必要な場合は、各アプリケーションのセッションを個別にクリアしてください。

### 既存の V1 アプリケーション構成

既存の V1 アプリケーションの場合は、 [パブリック クライアントとネイティブ認証フローを有効](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#enable-public-client-and-native-authentication-flows)にしてから、プラットフォーム構成を更新します。 [V1 API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#v1-challenge-types-and-capabilities)では、チャレンジの種類と機能について説明します。 応答主導型の統合の場合は、「[アプリケーションの構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)」に従って V2 エントリ ポイントを選択して構成します。

### 条件付きアクセスとサインインの頻度

Microsoft Entra 外部 IDでは、Microsoftホスト型認証とネイティブ認証の両方に対する条件付きアクセス [サインイン頻度 (SIF)](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-session-lifetime#user-sign-in-frequency) セッション制御がサポートされています。

ネイティブ認証の場合、ポリシーで再認証が必要なとき、Microsoft Entra 外部 ID は、更新トークン付与時 (`grant_type=refresh_token`) のトークンの発行を防止します。 アプリは、失敗したトークンの更新を処理し、新しいトークンを取得する前に、もう一度サインインするようにユーザーに求める必要があります。 このポリシーでは、アプリのサインイン UI は表示されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/concept-native-authentication-user-attribute-builder"} -->
## Microsoft Entra 外部 ID ネイティブ認証 API V1 リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-user-attribute-builder
- Service: identity-platform / external
- Article date: 2026-11-13
- Summary: Native Authentication API V1 を使用して、既存の顧客向けアプリをサインアップとサインインMicrosoft Entra 外部 IDと統合します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

このリファレンスでは、既存の統合の V1 コントラクトについて説明します。 ライブラリ固有のインターフェイスの場合は、 SDK 参照を使用します。

[埋め込みネイティブ認証](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication)では、アプリケーションによって認証インターフェイスが表示されます。 認証要求を検証Microsoft Entra 外部 IDしながら、そのレイアウトと対話を制御します。

この V1 API リファレンスでは、維持される統合に対する生の HTTP 要求について説明します。 既存のライブラリ統合については、 [SDK ライブラリのリファレンスを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#sdk-references)。

体験応答には、次の操作に必要な情報が含まれます。 トークン応答には、要求とエンドポイント コントラクトに従って、ユーザー識別用の [ID](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens) トークンと、保護された API の [アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens) を含めることができます。

Native Authentication API では、次の 2 つの認証フローのサインアップとサインインがサポートされています。

- メールとパスワード。メールとパスワードによるサインアップとサインイン、およびセルフサービス パスワード リセット (SSPR) をサポートします。

    - メール アドレスとパスワードでサインインするユーザーは、 [ユーザー名とパスワードでサインイン](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias)することもできます。
- メールのワンタイム パスコード。メールのワンタイム パスコードを使用したサインアップとサインインをサポートします。

### ブラウザーの CORS 要件

Note

Native Authentication API V1 エンドポイントでは、クロスオリジン [リソース共有 (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS) を介した直接のクロスオリジン ブラウザー アクセスはサポートされていません。 既存のブラウザー統合にはプロキシが必要です。 ネイティブ HTTP トランスポートを使用する Android アプリと iOS アプリでは、CORS または CORS プロキシは必要ありません。

クライアントで使用される V1 エンドポイント パスのプロキシを構成します。

### SDK リファレンス

インストールされているパッケージに一致するライブラリ参照を使用します。 リンクされたドキュメントでは、新しい SDK インターフェイスについても説明できます。この記事では、V1 HTTP コントラクトを定義します。

- **Android:**[MSAL Android ライブラリ](https://github.com/AzureAD/microsoft-authentication-library-for-android) と [`INativeAuthPublicClientApplication` インターフェイス](https://github.com/AzureAD/microsoft-authentication-library-for-android/blob/dev/msal/src/main/java/com/microsoft/identity/nativeauth/INativeAuthPublicClientApplication.kt)。
- **iOS および macOS:**[MSAL iOS/macOS ライブラリ](https://github.com/AzureAD/microsoft-authentication-library-for-objc) と [SDK API リファレンス](https://azuread.github.io/microsoft-authentication-library-for-objc/)。
- **JavaScript:**[MSAL JavaScript ライブラリ](https://github.com/AzureAD/microsoft-authentication-library-for-js) と [SDK API リファレンス](https://learn.microsoft.com/ja-jp/javascript/api/overview/msal-overview?view=msal-js-latest&preserve-view=true)。

### Prerequisites

1. Microsoft Entra の外部テナント。 外部テナントをまだ作成していない場合は、[ここで作成してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal)。
2. まだ登録していない場合は、[Microsoft Entra 管理センターでアプリケーションを登録します](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)。 次のことを確認します。

    - 後で使用するために、 **アプリケーション (クライアント) ID** と **ディレクトリ (テナント) ID を** 記録します。
    - アプリケーション[に管理者の同意を付与](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app#grant-admin-consent-external-tenants-only)します。
    - パブリック クライアントとネイティブ認証フローを有効にします。
3. まだ行っていない場合は、[Microsoft Entra管理センターでユーザー フローを作成します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers#to-add-a-new-user-flow)。 ユーザー フローを作成するときは、必要に応じて構成したユーザー属性を書き留めます。これらの属性は、アプリの送信Microsoft Entra想定される属性です。
4. [アプリの登録をユーザー フローに関連付けます](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)。
5. サインインフローでは、 [顧客ユーザーを登録](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-manage-customer-accounts#create-a-customer-account)し、それを使ってフローをテストします。 または、サインアップ フローを実行した後に、このテスト ユーザーを取得できます。
6. SSPR フローの場合は、顧客テナント内の顧客ユーザーに対して [セルフサービス パスワード リセットを有効](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-enable-password-reset-customers) にします。 SSPR は、パスワードの認証方式のメールを使用する顧客ユーザーが利用できます。
7. メールアドレスとパスワードでサインインしたユーザーもユーザー名とパスワードでサインインできるようにしたい場合は、「 [別名またはユーザー名でサインイン](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias) 」記事の手順をご利用ください。

    1. [サインインでユーザー名を有効にします](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#enable-username-in-sign-in-identifier-policy)。
    2. [管理センターでユーザー名を持つユーザーを作成するか、](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#create-and-update-users-with-username) ユーザー [名を追加して既存のユーザーを更新します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#create-and-update-users-with-username)。 または、 [Microsoft Graph API を使用して、アプリでのユーザーの作成と更新を自動化](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#create-and-update-users-with-username)することもできます。
8. 顧客に多要素認証 (MFA) を適用するには、「 [アプリに多要素認証 (MFA) を追加して](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-multifactor-authentication-customers) サインイン フローに MFA を追加する」の手順を使用します。 ネイティブ認証では、MFA の 2 番目の要素として電子メール ワンタイム パスコードと SMS がサポートされます。

### 継続トークン

サインイン、サインアップ、または SSPR エンドポイントを呼び出すたびに、応答には *継続トークン*が含まれます。 このトークンは、現在のフローを一意に識別し、エンドポイント全体の状態Microsoft Entra ID維持できるようにします。 そのフロー内の後続のすべての要求にトークンを含めます。 これは限られた時間だけ有効であり、同じフロー内の後続の要求にのみ使用できます。

### V1 チャレンジの種類と機能

V1 クライアントは、 `challenge_type` を介して認証方法をアドバタイズし、 `capabilities`を介して追加の UI とフローのサポートを提供します。

| チャレンジの種類 | Description |
| --- | --- |
| *password* | このチャレンジの種類は、アプリがユーザーからのパスワード資格情報の収集をサポートしていることを示します。 |
| *oob* | このチャレンジの種類は、アプリケーションがセカンダリ チャネルを使用してユーザーに送信されるワンタイム パスワードまたはパスコード (OTP) コードの使用をサポートしていることを示します。 現時点では、この API は電子メールと SMS OTP のみをサポートしています。 |
| *redirect* | このチャレンジの種類は、アプリケーションがブラウザー委任認証 (Web フォールバックとも呼ばれます) へのフォールバックをサポートしていることを示します。 すべてのネイティブ認証に準拠したアプリでは、この機能がサポートされている必要があります。 この要件は、アプリが Native Authentication API に対して行うすべての呼び出しで、このチャレンジの種類を含める必要があることを意味します。 クライアント アプリにこのチャレンジの種類を含めなければ、要求は失敗します。 |

| 認証方法 | Sign-up | Sign-in | セルフサービスパスワードリセット |
| --- | --- | --- | --- |
| パスワードを含む電子メール | `oob password redirect` | `oob password redirect` | `oob redirect` |
| メールワンタイムパスコード | `oob redirect` | `oob redirect` | 適用されません。 |

ダイレクト API クライアントには、チャレンジの種類を宣言するときに `redirect` が含まれます。 V1 Android、iOS、JavaScript SDK には自動的に含まれます。

| Capability | Meaning |
| --- | --- |
| `mfa_required` | クライアントは、 `/introspect`、 `/challenge`、 `/token` シーケンス、対応する UI など、インライン MFA を処理できます。 これには、テナント ポリシーで必要な場合の認証コンテキストドリブン MFA が含まれます。 |
| `registration_required` | クライアントは、強力な認証方法登録 API を呼び出し、登録 UI を表示できます。 |

サポートされていないチャレンジの種類または機能により、要求が無効になります。 クライアントが必要なチャレンジの種類を省略した場合、サービスには Web フォールバックが必要です。 クライアントが MFA または登録機能を省略した場合、フローは、その機能がサービスで必要でない場合にのみ続行できます。それ以外の場合は、Web フォールバックが必要です。

V1 Web フォールバックがブラウザー委任認証に切り替わる。 たとえば、パスワードを使用したメール のサインアップ フローには、 `oob` と `password`の両方が必要です。 `oob`のみをアドバタイズするアプリでは、そのフローに対してブラウザー フォールバックが使用されます。 プラットフォーム エラー チェックと対話型ライブラリ エントリ ポイントに SDK 参照 を使用します。 ブラウザーフォールバックは、ネイティブの進行状況を再開するのではなく、個別の認証試行を開始します。

#### パブリック クライアントとネイティブ認証フローを有効にする

管理が承認されている既存の V1 アプリケーション登録の場合:

登録には、アプリケーションの所有権または委任された [アプリケーション管理アクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/delegate-app-roles) を使用します。 認証設定では、このタスクに対してのみテナント全体の管理者割り当てが必要ありません。同意とポリシーの変更には、個別のアクセス許可要件があります。

1. Microsoft Entra 管理センターでアプリケーション登録を開きます。
2. **[管理]** で、 **[認証]** を選択します。
3. [**詳細設定]** で、[**次のモバイルおよびデスクトップ フローを有効にする** **] と [ネイティブ認証を有効にする]** を **[はい**] に設定します。
4. **保存** を選択します。

#### V1 ユーザー名のサインイン

メール アドレスとパスワードを使用してサインインするユーザーも、ユーザー名とパスワードでサインインできます。 代替サインイン識別子とも呼ばれるユーザー名には、顧客 ID、アカウント番号、またはユーザー名として使用する別の識別子を指定できます。

Microsoft Entra 管理センターを使用してユーザー アカウントにユーザー名を手動で割り当てたり、Microsoft Graph API を使用してアプリで自動化したりできます。

[「エイリアスまたはユーザー名](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias)を使用してサインインする」の記事の手順を使用して、ユーザーがアプリケーションでユーザー名を使用してサインインできるようにします。

1. [サインインでユーザー名を有効にします](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#enable-username-in-sign-in-identifier-policy)。
2. [管理センターでユーザー名を持つユーザーを作成するか、ユーザー名](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#create-and-update-users-with-username) を [追加して既存のユーザーを更新します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#create-and-update-users-with-username)。 または、 [Microsoft Graph API を使用して、アプリでのユーザーの作成と更新を自動化](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-sign-in-alias#create-and-update-users-with-username)することもできます。

### サインアップのためのAPI参照

いずれかの認証方法でユーザーのサインアップ フローを完了するために、アプリでは、`/signup/v1.0/start`、`/signup/v1.0/challenge`、`/signup/v1.0/continue`、`/token` の 4 つのエンドポイントと対話します。

#### サインアップ用のAPIエンドポイント

| エンドポイント | Description |
| --- | --- |
| `/signup/v1.0/start` | このエンドポイントは、サインアップ フローを開始します。 有効なアプリケーション ID、新しいユーザー名、チャレンジ型を渡すと、新しい継続トークンが返されます。 エンドポイントは、アプリケーションが選択した認証方法がMicrosoft Entraでサポートされていない場合に、Web 認証フローを使用するようにアプリケーションに指示する応答を返すことができます。 |
| `/signup/v1.0/challenge` | アプリは、Microsoft Entraでサポートされている challenge 型の一覧を使用して、このエンドポイントを呼び出します。 Microsoft Entra、ユーザーが認証を行うためにサポートされている認証方法の 1 つを選択します。 |
| `/signup/v1.0/continue` | このエンドポイントは、パスワード ポリシーの要件や不適切な属性形式などの要件がないため、フローを続行してユーザー アカウントを作成したり、フローを中断したりするのに役立ちます。 このエンドポイントは継続トークンを生成し、アプリに返します。 エンドポイントは、アプリケーションがMicrosoft Entraによって選択された認証方法ではない場合に、Web ベースの認証フローを使用することをアプリケーションに示す応答を返すことができます。 |
| `oauth/v2.0/token` | アプリケーションはこのエンドポイントを呼び出して、最終的にセキュリティ トークンを要求します。 アプリは、 `/signup/v1.0/continue` エンドポイントへの最後に成功した呼び出しから取得した継続トークンを使用する必要があります。 |

#### サインアップ チャレンジ型

この API を使用すると、クライアント アプリは、Microsoft Entraの呼び出しを行うときに、サポートする認証方法をアドバタイズできます。 これを行うために、アプリではアプリの要求に `challenge_type` パラメーターを使用します。 このパラメーターには、さまざまな認証方法を表す定義済みの値が保持されます。

チャレンジ型の詳細については、「ネイティブ認証のチャレンジ型」を参照してください。 この記事では、認証方法に使用するチャレンジの種類の値について説明します。

#### サインアップ フロー プロトコルの詳細

シーケンス図は、サインアップ プロセスのフローを示しています。

[Image: ネイティブ認証のサインアップ フローの図。]

この図は、アプリがユーザー名 (電子メール)、パスワード (パスワード認証フローを含む電子メールの場合)、およびユーザーからの属性を異なるタイミングで (場合によっては別の画面で) 収集することを示しています。 ただし、同じ画面でユーザー名 (電子メール)、パスワード、必要なすべての属性値、および省略可能な属性値を収集するようにアプリを設計し、それらのすべてを `/signup/v1.0/start` エンドポイントに送信できます。 アプリが必要なすべての情報を `/signup/v1.0/start` エンドポイントに送信する場合、アプリは呼び出しを行い、オプションの手順で応答を処理する必要はありません。

手順 21 では、ユーザーは既にサインアップしています。 ただし、アプリがサインアップ後にユーザーを自動的にサインインさせる必要がある場合、アプリは `oauth/v2.0/token` エンドポイントを呼び出してセキュリティ トークンを要求します。

#### ステップ 1: サインアップ フローの開始を要求する

サインアップ フローは、アプリケーションが `/signup/v1.0/start` エンドポイントに POST 要求を行ってサインアップ フローを開始することで始まります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します)。

例 1:

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/start
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob password redirect
&username=contoso-consumer@contoso.com
```

例 2 (要求にユーザー属性とパスワードを含める):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/start
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob password redirect
&password={secure_password}
&attributes={"displayName": "{given_name}", "extension_2588abcdwhtfeehjjeeqwertc_age": "{user_age}", "postalCode": "{user_postal_code}"}
&username=contoso-consumer@contoso.com
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `username` | Yes | *contoso-consumer@contoso.com* など、サインアップさせる顧客ユーザーのメール。 |
| `challenge_type` | Yes | `oob password redirect` など、アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト。 リストには、常に `redirect` チャレンジ型が含まれている必要があります。 この値は、メールとパスワードの認証方法では `oob redirect` または `oob password redirect` であると想定されます。 |
| `password` | No | アプリが顧客ユーザーから収集するパスワード値。 ユーザーのパスワードは、`/signup/v1.0/start` エンドポイントの `/signup/v1.0/continue` 以降を使用して送信できます。 `{secure_password}` をアプリケーションが顧客ユーザーから収集するパスワードの値を置き換えます。 アプリの UI でパスワードの確認フィールドを指定して、ユーザーが使用するパスワードを認識していることを確認するのはユーザーの責任です。 また、組織のポリシーに従って、何が強力なパスワードであるかをユーザーに認識させる必要があります。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 **このパラメーターは、パスワード認証方法を使用した電子メールにのみ適用されます**。 |
| `attributes` | No | アプリが顧客ユーザーから収取するユーザー属性値。 値は文字列ですが、キー値がユーザー属性の[プログラミング可能な名前](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-user-attributes#built-in-user-attributes)である JSON オブジェクトとして書式設定されます。 これらの属性は、組み込みまたはカスタムにすることができ、必須または省略可能です。 オブジェクトのキー名は、管理者が管理センターで構成Microsoft Entra属性によって異なります。 一部またはすべてのユーザー属性は、`/signup/v1.0/start` エンドポイント経由で送信することも、後で `/signup/v1.0/continue` エンドポイントで送信することもできます。 `/signup/v1.0/start` エンドポイント経由ですべての必要な属性を送信する場合、`/signup/v1.0/continue` エンドポイントで属性を送信する必要はありません。 ただし、`/signup/v1.0/start` エンドポイント経由で一部の必要な属性を送信する場合は、後で `/signup/v1.0/continue` エンドポイントで残りの必須属性を送信できます。 `{given_name}`、`{user_age}`、`{postal_code}` は、アプリが顧客ユーザーから収集する名前、年齢、郵便番号の値にそれぞれ置き換えます。 **Microsoft Entraは、送信した属性が無視され、存在しません**。 |
| `capabilities` | No | クライアント アプリの機能を記述するスペース区切りのフラグ。 `challenge_type`はチャレンジできる方法を定義しますが、`capabilities`、クライアント アプリが処理できる追加フローと、ユーザーに表示できる UI をネイティブ認証 API に指示します。 たとえば、 `mfa_required` は別の `/challenge` と `/token` ループを意味します。 `registration_required` は、クライアント アプリが登録 API を呼び出し、登録 UI を表示します。 必要な機能がクライアント アプリによってアドバタイズされていない場合、API はリダイレクトを返します。 サポートされている値は、`mfa_required` および `registration_required` です。 機能の詳細を確認します。 |

##### 成功応答

アップロードの成功の例を次に示します:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "AQABAAEAAA…"
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "user_already_exists",
    "error_description": "AADSTS1003037: It looks like you may already have an account.... .\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        1003037
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `invalid_attributes` | 検証に失敗した属性の (オブジェクトの配列) のリスト。 この応答は、アプリがユーザー属性を送信し、 `suberror` プロパティの値が *attribute\_validation\_failed*場合に可能です。 |
| `suberror` | エラーの種類を詳細に分類するのに使用できるエラー コード文字列。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | challenge\_type パラメーター値にサポートされていない認証方法が含まれている場合や、要求にクライアント ID 値が空または無効な `client_id` パラメーターが含まれていなかった場合に、要求パラメーターの検証に失敗しました。 `error_description` パラメーターを使用して、エラーの正確な原因を確認します。 |
| `invalid_client` | アプリが要求に含めるクライアント ID は、パブリック クライアントではない、ネイティブ認証が有効になっていないなど、ネイティブ認証構成がないアプリ用です。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |
| `unauthorized_client` | 要求で使用されるクライアント ID には有効なクライアント ID 形式がありますが、外部テナントに存在しないか、正しくありません。 |
| `unsupported_challenge_type` | `challenge_type` パラメーター値には `redirect` チャレンジ型が含まれていません。 |
| `user_already_exists` | ユーザーは既に存在します。 |
| `invalid_grant` | アプリが送信するパスワードは、パスワードが短すぎるなど、複雑さの要件をすべて満たしていません。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 **このパラメーターは、パスワード認証方法を使用した電子メールにのみ適用されます**。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_grant `suberror` プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `password_too_weak` | 複雑さの要件を満たしていないため、パスワードが弱すぎます。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |
| `password_too_short` | 新しいパスワードは 8 文字未満です。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |
| `password_too_long` | 新しいパスワードが 256 文字を超えています。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |
| `password_recently_used` | 新しいパスワードは、最近使用したパスワードと同じにすることはできません。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |
| `password_banned` | 新しいパスワードには、禁止されている単語、語句、またはパターンが含まれています。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |
| `password_is_invalid` | パスワードは無効です。たとえば、許可されていない文字が使用されているためです。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |

エラー パラメーターの値が *invalid\_client* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_client エラーの `suberror` プロパティの値を次 *に* 示します。

| サブエラー値 | Description |
| --- | --- |
| `nativeauthapi_disabled` | ネイティブ認証が有効になっていないアプリのクライアント ID。 |

Note

必要なすべての属性を `/signup/v1.0/start` エンドポイント経由で送信するが、すべての省略可能な属性を送信しない場合、後で `/signup/v1.0/continue` エンドポイント経由で追加の省略可能な属性を送信することはできません。 Microsoft Entraは、サインアップ フローを完了するために必須でないので、省略可能な属性を明示的に要求しません。  と `/signup/v1.0/start` エンドポイントに送信できるユーザー属性については、「`/signup/v1.0/continue`」セクションの表をご覧ください。

#### ステップ 2: 認証方法を選びます

アプリは、ユーザーが認証を行うためにサポートされているチャレンジの種類のいずれかを選択するようにMicrosoft Entra要求します。 これを行うために、アプリで `/signup/v1.0/challenge` エンドポイントを呼び出します。 アプリでは、`/signup/v1.0/start` エンドポイントから取得した継続トークンを要求に含める必要があります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/challenge
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob password redirect
&continuation_token=AQABAAEAAA…
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `challenge_type` | No | アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト (例: `oob password redirect`). リストには、常に `redirect` チャレンジ型が含まれている必要があります。 この値は、認証方法がメールのワンタイム パスコードの場合は `oob redirect`、メールとパスワードの場合は `oob password redirect` であると想定されます。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |

##### 成功応答

Microsoft Entraユーザーの電子メールにワンタイム パスコードを送信し、チャレンジの種類として値が *oob* とワンタイム パスコードに関する追加情報で応答します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "interval": 300,
    "continuation_token": "AQABAAEAAAYn...",
    "challenge_type": "oob",
    "binding_method": "prompt",
    "challenge_channel": "email",
    "challenge_target_label": "c***r@co**o**o.com",
    "code_length": 8
}
```

| プロパティ | Description |
| --- | --- |
| `interval` | アプリが OTP の再送信を試みる前に待機する必要がある時間 (秒単位)。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `challenge_type` | 認証するユーザーに選択されたチャレンジ型。 |
| `binding_method` | 有効な値は *prompt* だけです。 このパラメータは、将来的に、さらに多くのワンタイム パスコード入力方法をユーザーに提供するために使用できます。 `challenge_type` が *oob* の場合発行されます |
| `challenge_channel` | ワンタイム パスコードが送信されたチャネルの種類。 現時点では、メール チャネルのみがサポートされています。 |
| `challenge_target_label` | ワンタイム パスコードが送信された難読化されたメール。 |
| `code_length` | Microsoft Entra生成されるワンタイム パスコードの長さ。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The challenge_type list parameter does not include the 'redirect' type.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        901007
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | クライアント ID が空または無効など、要求パラメーターの検証に失敗しました。 |
| `expired_token` | 継続トークンが期限切れです。 |
| `unsupported_challenge_type` | `challenge_type` パラメーター値には `redirect` チャレンジ型が含まれていません。 |
| `invalid_grant` | 継続トークンが無効です。 |

#### 手順 3: ワンタイム パスコードを送信する

アプリは、ユーザーのメール アドレスに送信されたワンタイム パスコードを送信します。 ワンタイム パスコードを送信しているので、`oob` パラメータが必要であり、`grant_type` パラメータの値は *oob* である必要があります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/continue
Content-Type: application/x-www-form-urlencoded
continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&grant_type=oob
&oob={otp_code}
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `grant_type` | Yes | `/signup/v1.0/continue` エンドポイントへの要求を使って、ワンタイム パスコード、パスワード、またはユーザー属性を送信できます。 この場合、この `grant_type` 値はこれら 3 つのユース ケースを区別するために使用されます。 grant\_type に使用できる値は、*oob*、*password*、*attributes* です。 この呼び出しでは、ワンタイム パスコードを送信しているので、値は *oob* である必要があります。 |
| `oob` | Yes | 顧客ユーザーがメールで受け取ったワンタイム パスコード。 `{otp_code}` を顧客ユーザーがメールで受け取ったワンタイム パスコードの値に置き換えます。 **ワンタイム パスコードを再送信**するには、アプリで `/signup/v1.0/challenge` エンドポイントにもう一度要求を行う必要があります。 |

アプリによるワンタイム パスコードの送信が成功した後のサインアップ フローは、次の表に示すようにシナリオによって異なります。

| Scenario | 作業の進め方 |
| --- | --- |
| アプリは、`/signup/v1.0/start` エンドポイント経由でユーザーのパスワード (パスワード認証方法を使用した電子メールの場合) を正常に送信し、Microsoft Entra管理センターで属性が構成されていないか、必要なすべてのユーザー属性が `/signup/v1.0/start` エンドポイント経由で送信されます。 | Microsoft Entraは継続トークンを発行します。 アプリでは、「セキュリティ トークンの要求」に示すように、継続トークンを使用して セキュリティ トークンを要求できます。 |
| アプリは、 を介してユーザーのパスワード (パスワード認証方法を使用した電子メールの場合) を正常に送信しますが、必要なすべてのユーザー属性ではなく、Microsoft Entraは、ユーザー属性が必要。 | アプリから、`/signup/v1.0/continue` エンドポイント経由で必要なユーザー属性を送信する必要があります。 応答は、「必要なユーザー属性」に示すもののようになります。 「ユーザー属性の送信」に示されているユーザー属性を送信します。 |
| アプリでは、`/signup/v1.0/start` エンドポイント経由でユーザーのパスワード (メールとパスワードの認証方法の場合) を送信しません。 | Microsoft Entraの応答は、資格情報が必要であることを示します。 応答を参照してください。 **この応答は、パスワード認証方法を使用した電子メールに対して可能です**。 |

##### Response

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "credential_required",
    "error_description": "AADSTS55103: Credential required. Trace ID: d6966055-...-80500 Correlation ID: 3944-...-60d6 Timestamp: yy-mm-dd 02:37:33Z",
    "error_codes": [
        55103
    ],
    "timestamp": "yy-mm-dd 02:37:33Z",
    "trace_id": "d6966055-...-80500",
    "correlation_id": "3944-...-60d6",
    "continuation_token": "AQABEQEAAAA..."
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `suberror` | エラーの種類を詳細に分類するのに使用できるエラー コード文字列。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `credential_required` | アカウントの作成には認証が必要であるため、`/signup/v1.0/challenge` エンドポイントを呼び出して、ユーザーが指定する必要がある資格情報を特定する必要があります。 |
| `invalid_request` | *継続トークン*の検証に失敗したか、要求に `client_id` パラメーターが含まれていない、クライアント ID 値が空か無効か、外部テナント管理者がすべてのテナント ユーザーに対してメール OTP を有効にしていないなど、要求パラメーターの検証に失敗しました。 |
| `invalid_grant` | 要求に含まれる許可の種類が有効またはサポートされていないか、OTP 値が正しくありません。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_grant `suberror` プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `invalid_oob_value` | ワンタイム パスコードの値が無効です。 |

ユーザーからパスワード資格情報を収集するには、アプリが `/signup/v1.0/challenge` エンドポイントを呼び出して、ユーザーが指定する必要がある資格情報を決定する必要があります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/challenge
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob password redirect
&continuation_token=AQABAAEAAA…
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `challenge_type` | No | アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト (例: `oob password redirect`). リストには、常に `redirect` チャレンジ型が含まれている必要があります。 パスワード サインアップ フローを含むメールの場合、値には `password redirect` を含める必要があります。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |

##### 成功応答

パスワードがMicrosoft Entra管理センターでユーザー用に構成された認証方法である場合、継続トークンを含む成功応答がアプリに返されます。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "challenge_type": "password",
    "continuation_token": " AQABAAEAAAAty..."
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | *パスワード* は、必要な資格情報の応答で返されます。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

#### ステップ 4: サインアップするトークンを認証して取得する

アプリは、前の手順で要求Microsoft Entraユーザーの資格情報 (この場合はパスワード) を送信する必要があります。 `/signup/v1.0/start` エンドポイント経由でパスワード資格情報を送信しなかった場合、アプリはパスワード資格情報を送信する必要があります。 アプリは、 `/signup/v1.0/continue` エンドポイントにパスワードの送信を要求します。 パスワードを送信するため、`password` パラメーターが必要であり、`grant_type` パラメーターには値 *password* が必要です。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/continue
Content-Type: application/x-www-form-urlencoded
continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&grant_type=password
&password={secure_password}
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の手順で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `grant_type` | Yes | `/signup/v1.0/continue` エンドポイントへの要求を使って、ワンタイム パスコード、パスワード、またはユーザー属性を送信できます。 この場合、この `grant_type` 値はこれら 3 つのユース ケースを区別するために使用されます。 grant\_type に使用できる値は、*oob*、*password*、*attributes* です。 この呼び出しでは、ユーザーのパスワードを送信しているため、値は *password* である必要があります。 |
| `password` | Yes | アプリが顧客ユーザーから収集するパスワード値。 `{secure_password}` をアプリケーションが顧客ユーザーから収集するパスワードの値を置き換えます。 アプリの UI でパスワードの確認フィールドを指定して、ユーザーが使用するパスワードを認識していることを確認するのはユーザーの責任です。 また、組織のポリシーに従って、何が強力なパスワードであるかをユーザーに認識させる必要があります。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |

##### 成功応答

要求が成功しても、Microsoft Entra管理センターで属性が構成されていない場合、または必要なすべての属性が `/signup/v1.0/start` エンドポイント経由で送信された場合、アプリは属性を送信せずに継続トークンを取得します。 アプリでは、「セキュリティ トークンの要求」に示すように、継続トークンを使用して セキュリティ トークンを要求できます。 それ以外の場合、Microsoft Entraの応答は、アプリが必要な属性を送信する必要があることを示します。 これらの属性は、組み込みまたはカスタムで、テナント管理者によってMicrosoft Entra管理センターで構成されました。

###### 必要なユーザー属性

この応答は、 *名前*、 *年齢*、 *および電話* の属性の値を送信するようにアプリに要求します。

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "attributes_required",
    "error_description": "User attributes required",
    "error_codes": [
            55106
        ],
    "timestamp": "yy-mm-dd 02:37:33Z",
    "trace_id": "d6966055-...-80500",
    "correlation_id": "3944-...-60d6",
    "continuation_token": "AQABAAEAAAAtn...",
    "required_attributes": [
        {
            "name": "displayName",
            "type": "string",
            "required": true,
            "options": {
              "regex": ".*@.**$"
            }
        },
        {
            "name": "extension_2588abcdwhtfeehjjeeqwertc_age",
            "type": "string",
            "required": true
        },
        {
            "name": "postalCode",
            "type": "string",
            "required": true,
            "options": {
              "regex":"^[1-9][0-9]*$"
            }
        }
    ]
}
```

Note

カスタム属性 (ディレクトリ拡張機能とも呼ばれます) は、規則 `extension_{appId-without-hyphens}_{attribute-name}` を使用して名前が付けられます。なお `{appId-without-hyphens}` は *拡張機能アプリ*のクライアント ID を取り除いたバージョンです。 たとえば、*拡張機能アプリ*のクライアント ID が `2588a-bcdwh-tfeehj-jeeqw-ertc` で、属性名が *hobbies* の場合、カスタム属性は `extension_2588abcdwhtfeehjjeeqwertc_hobbies` と命名されます。 [カスタム属性と拡張機能アプリ](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-define-custom-attributes#create-custom-user-attributes)に関する詳細情報をご確認ください。

| プロパティ | Description |
| --- | --- |
| `error` | この属性は、Microsoft Entra属性を検証または送信する必要があるため、ユーザー アカウントを作成できない場合に設定されます。 |
| `error_description` | エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `required_attributes` | 続行するためにアプリが次の呼び出しを送信する必要がある属性のリスト (オブジェクトの配列)。 これらの属性は、アプリがユーザー名とは別に送信する必要がある追加の属性です。 このパラメーター Microsoft Entra含まれるのは、`error` パラメーターの値が *attributes\_required* の場合の応答です。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗した、要求に `client_id`パ ラメータが含まれていない、クライアント ID の値が空または無効であるなど、要求パラメータの検証に失敗しました。 |
| `invalid_grant` | 要求に含まれる許可の種類が無効であるか、サポートされていません。 `grant_type` に使用できる値は、*oob*、*password*、*attributes* です |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |
| `attributes_required` | 1 つ以上のユーザー属性が必要です。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_grant",
    "error_description": "New password is too weak",
    "error_codes": [
        399246
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd",
    "suberror": "password_too_weak"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `suberror` | エラーの種類を詳細に分類するのに使用できるエラー コード文字列。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | `challenge_type` パラメーターに無効なチャレンジ型が含まれている場合など、要求パラメーターの検証に失敗しました。 |
| `invalid_grant` | 送信されたパスワードが短すぎるなど、送信された許可が無効です。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |
| `expired_token` | 継続トークンが期限切れです。 |
| `attributes_required` | 1 つ以上のユーザー属性が必要です。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 `suberror` プロパティで使用できる値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `password_too_weak` | 複雑さの要件を満たしていないため、パスワードが弱すぎます。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_too_short` | 新しいパスワードは 8 文字未満です。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_too_long` | 新しいパスワードが 256 文字を超えています。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_recently_used` | 新しいパスワードは、最近使用したパスワードと同じにすることはできません。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_banned` | 新しいパスワードには、禁止されている単語、語句、またはパターンが含まれています。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_is_invalid` | パスワードは無効です。たとえば、許可されていない文字が使用されているためです。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |

##### ユーザー属性の送信

フローを続行するには、アプリで `/signup/v1.0/continue` エンドポイントを呼び出して、必要なユーザー属性を送信する必要があります。 属性を送信するため、`attributes` パラメーターが必要であり、`grant_type` パラメーターには *attributes* と等しい値が必要です。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/signup/v1.0/continue
Content-Type: application/x-www-form-urlencoded
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&grant_type=attributes
&attributes={"displayName": "{given_name}", "extension_2588abcdwhtfeehjjeeqwertc_age": "{user_age}", "postalCode": "{postal_code}"}
&continuation_token=AQABAAEAAAAtn...
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `grant_type` | Yes | `/signup/v1.0/continue` エンドポイントへの要求を使って、ワンタイム パスコード、パスワード、またはユーザー属性を送信できます。 この場合、この `grant_type` 値はこれら 3 つのユース ケースを区別するために使用されます。 grant\_type に使用できる値は、*oob*、*password*、*attributes* です。 この呼び出しでは、ユーザー属性を送信しているため、値は *attributes* であることが期待されます。 |
| `attributes` | Yes | アプリが顧客ユーザーから収集するユーザー属性値。 値は文字列ですが、組み込みまたはカスタムのユーザー属性の名前をキー値とする JSON オブジェクトとして書式設定されます。 オブジェクトのキー名は、管理者が管理センターで構成Microsoft Entra属性によって異なります。 `{given_name}`、`{user_age}`、`{postal_code}` は、アプリが顧客ユーザーから収集する名前、年齢、郵便番号の値にそれぞれ置き換えます。 **Microsoft Entraは、送信した属性が無視され、存在しません**。 |

##### 成功応答

要求が成功した場合は、ユーザー Microsoft Entraサインアップし、継続トークンを発行します。 アプリは継続トークンを使用して、 `oauth/v2.0/token` エンドポイントからセキュリティ トークンを要求できます。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "AQABAAEAAAYn..."
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "expired_token",
    "error_description": "AADSTS901007: The continuation_token is expired.  .\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        552003
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `unverified_attributes` | 検証する必要がある属性キー名のリスト (オブジェクトの配列)。 このパラメーターは、`error` パラメーターの値が *verification\_required* の場合に応答に含まれます。 |
| `required_attributes` | アプリが送信する必要がある属性のリスト (オブジェクトの配列)。 Microsoft Entraは、`error` パラメーターの値が *attributes\_required*の場合に、応答にこのパラメーターを含めます。 |
| `invalid_attributes` | 検証に失敗した属性の (オブジェクトの配列) のリスト。 このパラメーターは、 `suberror` プロパティの値がattribute\_validation\_failedされるときに応答に含 *まれます*。 |
| `suberror` | エラーの種類を詳細に分類するのに使用できるエラー コード文字列。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗した、要求に `client_id`パ ラメータが含まれていない、クライアント ID の値が空または無効であるなど、要求パラメータの検証に失敗しました。 |
| `invalid_grant` | 指定された許可の種類が無効であるか、サポートされていないか、検証に失敗しました (属性の検証に失敗するなど)。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |
| `attributes_required` | 1 つ以上のユーザー属性が必要です。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_grant `suberror` プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `attribute_validation_failed` | ユーザー属性の検証に失敗しました。 `invalid_attributes` パラメーターには、検証に失敗した属性のリスト (オブジェクトの配列) が含まれています。 |

#### 手順 5: サインアップ後に自動的にサインインする

ユーザーがサインアップ後に自動的にサインインする必要がある場合、アプリは `oauth/v2.0/token` エンドポイントに POST 要求を行い、前の手順で取得した継続トークンを提供してセキュリティ トークンを取得します。 トークン エンドポイントを呼び出す方法について説明します。

### エンドポイントへのユーザー属性の送信

Microsoft Entra管理センターでは、必要に応じて、または省略可能なユーザー属性を構成できます。 この構成により、エンドポイントへの呼び出しを行ったときにMicrosoft Entraがどのように応答するかが決まります。 サインアップ フローが完了するために、省略可能な属性は必要ありません。 したがって、すべての属性が省略可能な場合は、ユーザー名が検証される前にそれらを送信する必要があります。 そうしないと、省略可能な属性なしでサインアップが完了します。

次の表は、Microsoft Entraエンドポイントにユーザー属性を送信できるタイミングをまとめたものです。

| エンドポイント | 必須の属性 | 省略可能な属性 | 必須属性と省略可能属性の両方 |
| --- | --- | --- | --- |
| `/signup/v1.0/start` endpoint | Yes | Yes | Yes |
| `/signup/v1.0/continue` ユーザー名の確認前のエンドポイント | Yes | Yes | Yes |
| `/signup/v1.0/continue` ユーザー名検証後のエンドポイント | Yes | No | Yes |

### ユーザー属性値の形式

Microsoft Entra管理センターでユーザー フロー設定を構成して、ユーザーから収集する情報を指定します。 「[サインアップ時にカスタム ユーザー属性](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-define-custom-attributes)」に関する記事を使用して、ビルトインとカスタム属性の両方の値を収集する方法を確認してください。

構成する属性の**ユーザーによる入力の種類**も指定することができます。 次の表は、サポートされているユーザー入力の種類と、UI コントロールによって収集された値をMicrosoft Entraに送信する方法をまとめたものです。

| ユーザーによる入力の種類 | 送信された値の形式 |
| --- | --- |
| テキストボックス | 役職、*ソフトウェア エンジニア*などの単一の値。 |
| SingleRadioSelect | 言語、*ノルウェー語*などの 1 つの値。 |
| チェックボックス複数選択 | 趣味などの 1 つまたは複数の値、*ダンス*、または*ダンス、水泳、旅行*。 |

属性の値を送信する方法を示す要求の例を次に示します:

```http
POST /{tenant_subdomain}.onmicrosoft.com/signup/v1.0/continue HTTP/1.1
Host: {tenant_subdomain}.ciamlogin.com
Content-Type: application/x-www-form-urlencoded
 
continuation_token=ABAAEAAAAtfyo... 
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444 
&grant_type=attributes 
&attributes={"jobTitle": "Software Engineer", "extension_2588abcdwhtfeehjjeeqwertc_language": "Norwegian", "extension_2588abcdwhtfeehjjeeqwertc_hobbies": "Dancing,Swimming,Traveling"}
&continuation_token=AQABAAEAAAAtn...
```

ユーザー属性の入力型の詳細については、「[カスタム ユーザー属性の入力の種類](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-user-attributes#custom-user-attributes-input-types)」の記事を参照してください。

#### ユーザー属性の参照方法

[サインアップ ユーザー フローを作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)する場合は、サインアップ時にユーザーから収集するユーザー属性を構成します。 Microsoft Entra 管理センターのユーザー属性の名前は、ネイティブ認証 API で参照する方法とは異なります。

たとえば、Microsoft Entra 管理センターの *Display Name* は、API で *displayName* として参照されます。

ネイティブ認証 API で組み込みユーザー属性とカスタム ユーザー属性の両方を参照する方法については、 [ユーザー プロファイル](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-user-attributes) 属性に関する記事を参照してください。

### サインインフローのAPI参照

ユーザーは、サインアップに使用する認証方法でサインインする必要があります。 たとえば、メールとパスワードの認証方法を使用してサインアップするユーザーは、メールとパスワードでサインインする必要があります。

セキュリティ トークンを要求するために、アプリは 3 つのエンドポイント ( `oauth/v2.0/initiate`、 `oauth/v2.0/challenge`、 `oauth/v2.0/token`、必要に応じて `oauth/v2.0/introspect`) と対話します。

#### サインイン用のAPIエンドポイント

| エンドポイント | Description |
| --- | --- |
| `oauth/v2.0/initiate` | このエンドポイントは、サインイン フローを開始します。 アプリが既に存在するユーザー アカウントのユーザー名を使用して呼び出した場合、継続トークンを使用して成功応答を返します。 アプリがMicrosoft Entraでサポートされていない認証方法の使用を要求した場合、このエンドポイント応答は、ブラウザー ベースの認証フローを使用する必要があることをアプリに示すことができます。 |
| `oauth/v2.0/challenge` | アプリはこのエンドポイントを呼び出して、ユーザーの認証に使用するサポートされている sign-in チャレンジの種類のいずれかを選択するようにMicrosoft Entraを要求します。 テナント管理者が顧客ユーザーに対して MFA を適用する場合、アプリはこのエンドポイントを呼び出して、第 2 要素認証方法についてユーザーにチャレンジします。 |
| `oauth/v2.0/token` | このエンドポイントは、アプリから受け取ったユーザーの資格情報を検証し、アプリにセキュリティ トークンを発行します。 このエンドポイントからの応答は、ユーザーが MFA チャレンジを完了するか、強力な認証方法を登録する必要があるかを示すこともできます。 |
| `oauth/v2.0/introspect` | アプリが呼び出して、多要素認証 (MFA) に登録されている強力な認証方法の一覧を要求します。 イントロスペクト エンドポイントを使用する方法について説明します |

#### サインイン チャレンジ型

API を使用すると、アプリは、Microsoft Entraの呼び出しを行うときに、サポートする認証方法をアドバタイズできます。 これを行うために、アプリはその要求に `challenge_type` パラメーターを使用します。 このパラメーターには、さまざまな認証方法を表す定義済みの値が保持されます。

特定の認証方法では、サインアップ フロー中にアプリがMicrosoft Entraに送信するチャレンジの種類の値は、アプリがサインインしたときと同じです。 たとえば、メールとパスワードの認証方法では、サインアップとサインインの両方のフローで *oob*、*password*、*redirect* というチャレンジ型の値を使用します。

チャレンジ型の詳細については、「ネイティブ認証のチャレンジ型」の記事を参照してください。

#### サインイン フロー プロトコルの詳細

シーケンス図は、サインイン プロセスのフローを示しています。 サインイン フローは、ユーザーの認証方法によって異なります。

## [ワンタイム パスコードを電子メールで送信する](#tab/emailOtp)
[Image: 電子メール ワンタイム パスコードを使用したネイティブ認証サインインの図。]

アプリはユーザーの OTP 付きのメールを確認した後、セキュリティ トークンを受け取ります。 ワンタイム パスコードの配信が遅れたり、ユーザーのメール アドレスに配信されない場合、ユーザーは別のワンタイム パスコードの送信を要求できます。 Microsoft Entra前のパスコードが検証されていない場合は、別のワンタイム パスコードを再送信します。 Microsoft Entraワンタイム パスコードを再送信すると、以前に送信されたコードが無効になります。

## [パスワードを含む電子メール](#tab/emailPassword)
[Image: 電子メールとパスワード オプションを使用したネイティブ認証サインインの図。]

- この図は、アプリがユーザーのユーザー名 (メール) とパスワードを異なるタイミングで (場合によっては別の画面で) 収集することを示しています。 ただし、同じ画面で 2 つの値を収集するようにアプリを設計できます。
- 同じ画面でユーザー名 (メール) とパスワードを収集すると、ステップ **2** と **3** がステップ **8** と **9**にマージされます。 この場合、アプリはパスワードを保持し、必要に応じてステップ **10** で送信します。

テナント管理者がテナント ユーザーに対して MFA を有効にした場合、 `/oauth2/v2.0/token` エンドポイントからの応答は、ユーザーが既に登録済みの強力な認証方法を持っているかどうかによって異なります。

- ユーザーが強力な認証方法を登録している場合は、MFA チャレンジ フローを完了します。
- ユーザーが強力な認証方法を登録していない場合は、 強力な認証方法フローの登録を 完了します。

このシーケンス図は、MFA パスを示しています。 (1) ユーザーが既に登録済みの強力な認証方法を持っているか、(2) ユーザーが何も持っず、Just-In-Time を 1 つ登録する必要がある、という 2 つのケースについて説明します。 フローは、アプリがユーザーから正しいパスワードを収集し、/oauth2/v2.0/token を呼び出した後に開始されます。これにより、ユーザーが MFA を完了するか、強力な認証方法を登録する必要があるかを示す応答が返されます。

[Image: ネイティブ認証呼び出しトークン エンドポイントの登録認証方法または完全な MFA の図。]

---

次のセクションでは、サインイン フローを 3 つの基本的な手順にまとめます。

#### ステップ 1: サインイン フローの開始を要求する

認証フローは、アプリケーションが`/initiate` エンドポイントに POST 要求を行ってサインイン フローを開始することで始まります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/oauth2/v2.0/initiate
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=password redirect
&username=contoso-consumer@contoso.com
&capabilities=registration_required mfa_required
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `username` | Yes | *contoso-consumer@contoso.com* などの顧客ユーザーのメール。 |
| `challenge_type` | Yes | アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト (例: `oob password redirect`). リストには、常に `redirect` チャレンジ型が含まれている必要があります。 この値は、メールのワンタイム パスコードの場合は `oob redirect`、メールとパスワードの場合は `password redirect` であると想定されます。 |
| `capabilities` | No | クライアント アプリの "方法" の準備状況を説明するスペース区切りのフラグ。 `challenge_type`はチャレンジできる方法を定義しますが、`capabilities`、クライアント アプリが処理できる追加フローと表示できる UI をネイティブ認証 API に指示します。 たとえば、 `mfa_required` は、 `/introspect`、 `/challenge`、および `/token` ループを意味します。 `registration_required` は、クライアント アプリが登録 API を呼び出して登録 UI を表示します。 必要な機能がクライアント アプリに含まれていない場合、API はリダイレクトを返します。 サポートされている値は、`mfa_required` および `registration_required` です。 機能の詳細を確認します。 |

##### 成功応答

アップロードの成功の例を次に示します:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY..."
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json

```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The challenge_type list parameter does not include the 'redirect' type.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        901007
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | `challenge_type` パラメーターに無効なチャレンジ型が含まれている場合など、要求パラメーターの検証に失敗しました。 または、要求に `client_id` パラメーターが含まれていませんでした。クライアント ID 値が空または無効です。 `error_description` パラメーターを使用して、エラーの正確な原因を確認します。 |
| `unauthorized_client` | 要求で使用されるクライアント ID には有効なクライアント ID 形式がありますが、外部テナントに存在しないか、正しくありません。 |
| `invalid_client` | アプリが要求に含めるクライアント ID は、パブリック クライアントではない、ネイティブ認証が有効になっていないなど、ネイティブ認証構成がないアプリ用です。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |
| `user_not_found` | username が存在しません。 |
| `unsupported_challenge_type` | `challenge_type` パラメーター値には `redirect` チャレンジ型が含まれていません。 |

エラー パラメーターの値が *invalid\_client* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_client エラーの `suberror` プロパティの値を次 *に* 示します。

| サブエラー値 | Description |
| --- | --- |
| `nativeauthapi_disabled` | ネイティブ認証が有効になっていないアプリのクライアント ID。 |

#### ステップ 2: 認証方法を選びます

フローを続行するために、アプリは前の手順で取得した継続トークンを使用してMicrosoft Entraを要求し、ユーザーが MFA チャレンジを認証または完了するためにサポートされているチャレンジの種類のいずれかを選択します。 アプリが `/oauth2/v2.0/challenge` エンドポイントに POST 要求を行います。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/oauth2/v2.0/challenge
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=password redirect
&continuation_token=uY29tL2F1dGhlbnRpY...
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 前の要求では、 `/oauth2/v2.0/initiate` エンドポイントが呼び出されます。ユーザーが MFA チャレンジを完了した場合は、 `/oauth2/v2.0/introspect` エンドポイントが呼び出されます。 |
| `challenge_type` | No | アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト (例: `oob password redirect`). リストには、常に `redirect` チャレンジ型が含まれている必要があります。 この値は、メールのワンタイム パスコードの場合は `oob redirect`、メールとパスワードの場合は `password redirect` であると想定されます。 |
| `id` | No | `/oauth2/v2.0/introspect` エンドポイントから返される強力な認証方法の文字列識別子。 このパラメーターは、クライアント アプリがユーザーに第 2 要素認証を要求する場合に必要です。 イントロスペクト エンドポイントを使用する方法について説明します。 |

##### 成功応答

成功応答は、ユーザーの認証方法によって異なります。

## [ワンタイム パスコードを電子メールで送信する](#tab/emailOtp)
テナント管理者がMicrosoft Entra管理センターで電子メールワンタイム パスコードをユーザーの認証方法として構成した場合、Microsoft Entraはワンタイム パスコードをユーザーの電子メールに送信し、チャレンジの種類として *oob* に応答し、ワンタイム パスコードに関する詳細情報を提供します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY...",
    "challenge_type": "oob",
    "binding_method": "prompt ",
    "challenge_channel": "email",
    "challenge_target_label ": "c***r@co**o**o.com ",
    "code_length": 8
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `challenge_type` | 認証するユーザーに選択されたチャレンジ型。 |
| `binding_method` | 有効な値は *prompt* だけです。 このパラメーターは、将来的に、さらに多くのワンタイム パスコード入力方法をユーザーに提供するために使用できます。 `challenge_type` が *oob* の場合発行されます |
| `challenge_channel` | ワンタイム パスコードが送信されたチャネルの種類。 現時点では、メールがサポートされています。 |
| `challenge_target_label` | ワンタイム パスコードが送信された難読化されたメール。 |
| `code_length` | Microsoft Entra生成されるワンタイム パスコードの長さ。 |

## [パスワードを含む電子メール](#tab/emailPassword)
テナント管理者がユーザーの認証方法としてMicrosoft Entra管理センターでパスワードを使用して電子メールを構成した場合、応答は、`/oauth2/v2.0/challenge` エンドポイントに対する要求が、ユーザーが認証する方法を選択するか、MFA チャレンジを完了するかによって異なります。

**要求が認証方法を選択する場合の応答**

`/oauth2/v2.0/challenge` エンドポイントに対する要求が、ユーザーの認証方法 (第 1 要素認証) を選択する場合、Microsoft Entraは成功応答を返します。これには、チャレンジの種類として *password* が含まれます。

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "continuation_token": "uY29tL2F1dGhlbnRpY",
   "challenge_type": "password"
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `challenge_type` | Microsoft Entraは、Microsoft Entra管理センターでユーザーに対して構成された、サポートされているチャレンジの種類を返します。 この場合、値は *password* であることが期待されます。 |

**要求が MFA チャレンジを完了する場合の応答**

`/oauth2/v2.0/challenge` エンドポイントへの要求が MFA チャレンジ (第 2 要素認証) を完了する場合、Microsoft Entraはユーザーが選択した MFA チャレンジ チャネルにワンタイム パスコードを送信し、ワンタイム パスコードに関する詳細情報を提供します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY...",
    "challenge_type": "oob",
    "binding_method": "prompt ",
    "challenge_channel": "email",
    "challenge_target_label ": "c***r@co**o**o.com ",
    "code_length": 8
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `challenge_type` | ユーザーが MFA を完了するために選択したチャレンジの種類。 |
| `binding_method` | 有効な値は *prompt* だけです。 このパラメーターは、将来的に、さらに多くのワンタイム パスコード入力方法をユーザーに提供するために使用できます。 `challenge_type` が *oob* の場合発行されます |
| `challenge_channel` | ワンタイム パスコードが送信された MFA チャレンジ チャネルの種類。 サポートされている値: *電子メール、SMS*。 |
| `challenge_target_label` | ワンタイム パスコードが送信された難読化されたメール。 |
| `code_length` | Microsoft Entra生成されるワンタイム パスコードの長さ。 |

---

##### リダイレクト応答

次のシナリオでは、Web ベースの認証フローへのフォールバックが必要になる場合があります。

- クライアント アプリは、Microsoft Entraが必要とする認証方法や機能をサポートしていません。
- ユーザーは強力な認証方法として SMS を使用しようとしますが、不正な保護によって要求が高リスクと見なされた場合 (パスワード認証を使用したメールでのみ) 要求がブロックされます。

これらのシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The challenge_type list parameter does not include the 'redirect' type.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        901007
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | `challenge_type` パラメーターに無効なチャレンジ型が含まれている場合など、要求パラメーターの検証に失敗しました。 |
| `invalid_grant` | 要求に含まれる継続トークンが有効ではありません。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |
| `unsupported_challenge_type` | `challenge_type` パラメーター値には `redirect` チャレンジ型が含まれていません。 |

#### ステップ 3: セキュリティ トークンの要求

アプリは、 `oauth2/v2.0/token` エンドポイントに POST 要求を行い、セキュリティ トークンを取得するために前の手順で選択したユーザーの資格情報を提供します。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/oauth2/v2.0/token
Content-Type: application/x-www-form-urlencoded

continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444 
&grant_type=password 
&password={secure_password}
&scope=openid offline_access 
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra[継続トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#continuation-token)。 |
| `grant_type` | Yes | 許可の種類。 トークン エンドポイントを呼び出す場合、この値は、ユーザーの最初の要素認証を確認するために、サインイン フローのパスワード認証方法を使用した電子メールの  - *password* である必要があります。  - サインイン フローでの電子メール ワンタイム パスコード認証方法の *oob*。  - *サインアップ* フロー後の自動サインインのcontinuation\_token。  - セルフサービス パスワード リセット フロー後の自動サインインの*continuation\_token*。  - *強力* な [認証方法の登録フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#register-a-strong-authentication-method-api-reference)の後にcontinuation\_tokenします。  - ユーザーの第 2 要素認証を確認するときに*mfa\_oob*します。 |
| `scope` | Yes | スコープのスペースで区切られた一覧。 すべてのスコープは、 *プロファイル*、 *openid*、 *電子メール*などの OpenID Connect (OIDC) スコープと共に、1 つのリソースからのスコープである必要があります。 アプリは、ID トークンを発行するためにMicrosoft Entra*openid* スコープを含める必要があります。 Microsoft Entraが更新トークンを発行するには、アプリに *offline\_access* スコープを含める必要があります。 [Microsoft ID プラットフォームでのアクセス許可と同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)に関する詳細をご覧ください。 |
| `password` | No | アプリがユーザーから収集するパスワード値。 `{secure_password}`を、アプリがユーザーから収集するパスワード値に置き換えます。 認証方法がパスワード付きの電子メールである場合は、このパラメーターが **必要** です。 |
| `oob` | No | ユーザーが電子メールで受信するワンタイム パスコード。 必須の場合:  - プライマリ認証方法は電子メール ワンタイム パスコードです。  - プライマリ認証方法がパスワード付きの電子メールである場合、アプリは MFA チャレンジを満たすために電子メール ワンタイム パスコードを送信しています。  ワンタイム パスコードを再送信するには、 `/challenge` エンドポイントをもう一度呼び出します。 |
| `username` | No | contoso-consumer@contoso.comなど、サインアップするユーザーの電子メール。 このパラメーターは、サインアップ フローで **必要** です。 |

##### 成功した応答

アップロードの成功の例を次に示します:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "token_type": "Bearer",
    "scope": "openid profile",
    "expires_in": 4141,
    "access_token": "eyJ0eXAiOiJKV1Qi...",
    "refresh_token": "AwABAAAA...",
    "id_token": "eyJ0eXAiOiJKV1Q..."
}
```

| プロパティ | Description |
| --- | --- |
| `token_type` | トークンの種類の値を示します。 Microsoft Entraがサポートする唯一の型は、*Bearer*です。 |
| `scopes` | アクセス トークンが有効なスコープのスペース区切りのリスト。 |
| `expires_in` | アクセス トークンが有効な時間の長さ (秒単位) です。 |
| `access_token` | アプリが `/token` エンドポイントから要求したアクセス トークン。 アプリはこのアクセス トークンを使用して、Web API などのセキュリティで保護されたリソースへのアクセスを要求できます。 |
| `refresh_token` | OAuth 2.0 更新トークン。 現在のアクセス トークンの有効期限が切れた後に他のアクセス トークンを取得するために、アプリでこのトークンを使用できます。 更新トークンの有効期間は長期です。 これは、リソースへのアクセスを長期間維持できます。 アクセス トークンの更新の詳細については、「アクセス トークン [の更新](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#refresh-the-access-token)」を参照してください。 **注**: *offline\_access* スコープを要求した場合にのみ発行されます。 |
| `id_token` | ユーザーを識別するために使用される JSON Web トークン (Jwt)。 アプリはトークンをデコードして、サインインしたユーザーに関する情報を要求できます。 アプリではこの値をキャッシュして表示できます。また、機密クライアントでは認可にこのトークンを使用できます。 ID トークンの詳細については、 [Microsoft ID プラットフォームの ID トークンを](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)参照してください。**注**: *openid* スコープを要求した場合にのみ発行されます。 |

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{ 
    "error": "invalid_grant", 
    "error_description": "AADSTS901007: Error validating credentials due to invalid username or password.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [ 
        50126 
    ], 
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333", 
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
} 
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対応するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | パラメーター検証の要求に失敗しました。 何が起こったかを理解するには、エラーの説明のメッセージを使用します。 |
| `invalid_grant` | 要求に含まれる継続トークンが無効です。要求に含まれているユーザー サインイン資格情報が無効であるか、ユーザーからさらに操作が必要であるか、要求に含まれる許可の種類が不明です。 |
| `invalid_client` | 要求に含まれるクライアント ID がパブリック クライアント用ではありません。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |
| `invalid_scope` | 要求に含まれる 1 つ以上のスコープが無効です。 |
| `unauthorized_client` | 要求に含まれるクライアント ID が無効であるか、存在しません。 |
| `unsupported_grant_type` | 要求に含まれる許可の種類がサポートされていないか、正しくありません。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_grant `suberror` プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `invalid_oob_value` | アプリが送信するワンタイム パスコードの値が無効です。 |
| `mfa_required` | MFA が必要です。 応答には [継続トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#continuation-token)が含まれます。 `oauth2/v2.0/introspect` エンドポイントを呼び出して、ユーザーの登録済みの強力な認証方法を取得します。 **このサブエラーは、ユーザーのプライマリ認証方法がパスワード付きの電子メールである場合にのみ発生します。**[ユーザーが登録した強力な認証方法を取得する方法について説明します](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#get-user-registered-strong-authentication-methods)。 **注**: 場合によっては MFA が必要ですが、ネイティブ認証では `mfa_required`が返されません。 たとえば、 [強力な認証方法の登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#register-a-strong-authentication-method-api-reference) フローが `/oauth2/v2.0/token` の呼び出しの前にあり、そのフロー中に使用可能な唯一のメソッド (電子メール) が既に検証されている場合です。 |
| `registration_required` | ユーザーは MFA チャレンジを完了する必要がありますが、強力な認証方法が登録されていません。 ユーザーに登録を求めるメッセージを表示します。 **このエラーは、ユーザーのプライマリ認証方法がパスワード付きの電子メールである場合に発生します。**[強力な認証方法を登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#register-a-strong-authentication-method-api-reference)方法について説明します。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{     
    "challenge_type": "redirect",
    "redirect_reason": "Client is missing registration_required capability"
} 
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |
| `redirect_reason` | リダイレクトが必要な理由。 たとえば、Microsoft Entraは、MFA または強力な認証方法の登録が必要であることを検出しますが、アプリでは要求にこれらの機能が含まれていませんでした。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

#### ユーザーが登録した強力な認証方法を取得する

`oauth2/v2.0/introspect` エンドポイントを使用して、登録されている強力な認証方法のユーザーの一覧を要求します。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/oauth2/v2.0/introspect
Content-Type: application/x-www-form-urlencoded
continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |

##### 成功応答

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY...",
    "methods":[
        {
            "id":"0a0a0a0a-1111-bbbb-2222-3c3c3c3c3c3c",
            "challenge_type":"oob",
            "challenge_channel":"email",
            "login_hint":"c***r@co**o**o.com"
        },
        {
          "id": "1b1b1b1b-2222-cccc-3333-4d4d4d4d4d4d",
          "challenge_type": "oob",
          "challenge_channel": "sms",
          "login_hint": "+1********6"
        }
    ]
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `methods` | ユーザーが登録した強力な認証方法の一覧 (オブジェクト)。 |

MFA メソッド オブジェクトには、次のプロパティがあります。

| プロパティ | Description |
| --- | --- |
| `id` | MFA メソッドの自動生成された一意の文字列識別子。 アプリは、`id` エンドポイントを呼び出すときに`/oauth2/v2.0/challenge`としてこの文字列を使用します。 |
| `challenge_type` | MFA メソッドとして使用するユーザーに対して選択されたチャレンジの種類。 現在サポートされているチャレンジの種類は *oob です*。 |
| `challenge_channel` | MFA メソッドが送信されるチャネルの種類。 現在サポートされているチャレンジ チャネルは *電子メールです*。 |
| `login_hint` | 難読化された電子メールなどの強力な認証方法のヒント。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The continuation_token provided is not valid for this endpoint.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        50126
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | パラメーター検証の要求に失敗しました。 何が起こったかを理解するには、エラーの説明のメッセージを使用します。 |
| `invalid_client` | 要求に含まれるクライアント ID がパブリック クライアント用ではありません。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |
| `server_error` | 要求に問題が発生しました。 |

クライアント アプリがユーザーに登録されている強力な認証方法の一覧を正常に取得すると、ユーザーは MFA チャレンジを完了するために使用する方法を選択します。 その後、フローは次のように進みます。

1. クライアント アプリは `/oauth2/v2.0/challenge` を呼び出し、 `/oauth2/v2.0/introspect` から取得した継続トークンと、選択した MFA メソッドの `id` を含めます。

    ```http
    POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/oauth2/v2.0/challenge
    Content-Type: application/x-www-form-urlencoded
    client_id=00001111-aaaa-2222-bbbb-3333cccc4444
    &id=0a0a0a0a-1111-bbbb-2222-3c3c3c3c3c3c
    &continuation_token=uY29tL2F1dGhlbnRpY...
    ```
2. Microsoft Entra、電子メールなどのチャレンジ コードをユーザーのチャレンジ チャネルに送信し、継続トークンと MFA チャレンジの詳細を使用してクライアント アプリに応答します。

    ```http
    HTTP/1.1 200 OK
    Content-Type: application/json
    ```

    ```json
    {
        "continuation_token": "uY29tL2F1dGhlbnRpY...",
        "challenge_type": "oob",
        "binding_method": "prompt ",
        "challenge_channel": "email",
        "challenge_target_label ": "c***r@co**o**o.com ",
        "code_length": 8
    }
    ```
3. アプリは、 `/oauth2/v2.0/token` エンドポイントに POST 要求を行い、継続トークン、正しい許可の種類、対応する許可の種類の値を含め、セキュリティ トークンを取得できるようになりました。 セキュリティ トークンの要求で想定される応答を参照してください。

    ```http
    POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/oauth2/v2.0/token
    Content-Type: application/x-www-form-urlencoded
    client_id=00001111-aaaa-2222-bbbb-3333cccc4444
    &continuation_token=uY29tL2F1dGhlbnRpY...
    &grant_type=mfa_oob
    &oob={otp_code}
    &scope=openid offline_access
    ```

### 強力な認証方法の API リファレンスを登録する

ネイティブ認証では、強力な認証方法の登録がサポートされます。 アプリが /oauth2/v2.0/token エンドポイントを呼び出し、MFA が必要であるが、ユーザーに強力なメソッドが登録されていない場合、応答 *registration\_required*は、トークンを発行する前にユーザーに登録するようアプリに指示します。

クライアント アプリは、強力な認証方法を登録するフローを完了した後、 `/oauth2/v2.0/token` エンドポイントを呼び出してセキュリティ トークンを要求します。

#### 強力な認証方法の登録エンドポイント

強力な認証方法登録 API を使用するために、アプリは次の表に示すエンドポイントを使用します。

| エンドポイント | Description |
| --- | --- |
| `/register/v1.0/introspect` | このエンドポイントを呼び出して、ユーザーが登録できる強力な認証方法の一覧をフェッチします。 |
| `/register/v1.0/challenge` | このエンドポイントを呼び出して、電子メールワンタイム パスコードなど、チャレンジをユーザーに送信します。 |
| `/register/v1.0/continue` | このエンドポイントを呼び出して、アプリがユーザーから収集するチャレンジ (ワンタイム パスコードなど) を送信して、強力な認証方法を登録するフローを完了します。 呼び出しが成功し、継続トークンを取得したら、 `/oauth2/v2.0/token` エンドポイントを呼び出してセキュリティ トークンを要求します。 トークン エンドポイントを呼び出す方法について説明します。 |

#### 手順 1: 強力な認証方法の一覧を取得する

登録フローは、ユーザーが登録を許可されている強力な認証方法の一覧をアプリが要求したときに開始されます。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/register/v1.0/introspect
Content-Type: application/x-www-form-urlencoded
?continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |

##### 成功応答

アップロードの成功の例を次に示します:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY...",
    "methods":[
        {
            "id":"email",
            "challenge_type":"oob",
            "challenge_channel":"email",
            "login_hint":"caseyjensen@contoso.com"
        },
        {
          "id": "sms",
          "challenge_type": "oob",
          "challenge_channel": "sms"
        }
    ]
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `methods` | ユーザーが登録できる強力な認証方法の (オブジェクトの) 一覧。 |

強力な認証方法オブジェクトには、次のプロパティがあります。

| プロパティ | Description |
| --- | --- |
| `id` | メソッドの文字列キー。 サポートされている値 *の電子メール、SMS*。 |
| `challenge_type` | MFA メソッドとして使用するユーザーに対して選択されたチャレンジの種類。 現在サポートされているチャレンジの種類は *oob です*。 |
| `challenge_channel` | MFA メソッドが送信されるチャネルの種類。 サポートされている値 *の電子メール、SMS*。 |
| `login_hint` | 電子メールなどの強力な認証方法のヒント。 この値は、クライアント アプリによって電子メール テキスト ボックスを事前入力するために使用されます。 |

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The continuation_token provided is not valid for this endpoint.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        50126
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗したか、要求に `client_id` パラメーターが含まれていない、クライアント ID 値が空か無効か、外部テナント管理者がすべてのテナント ユーザーに対してメール OTP を有効にしていないなど、要求パラメーターの検証に失敗しました。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |

#### 手順 2: 強力な認証方法を選択する

この手順では、ユーザーが登録する強力な認証方法を送信します。 Microsoft Entra、電子メールワンタイム パスコードなどのチャレンジをユーザーに送信します。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/register/v1.0/challenge

?continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob
&challenge_channel=email
&challenge_target=contoso-consumer@contoso.com
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `continuation_token` | Yes | continuation トークン`/register/v1.0/introspect` エンドポイントから返Microsoft Entra |
| `challenge_type` | Yes | 認証方法のチャレンジの種類。 現在の型は *oob* です。 |
| `challenge_target` | Yes | ユーザーが登録する電子メールまたは電話番号。 |
| `challenge_channel` | No | チャレンジを送信するチャネル。 サポートされているチャレンジ チャネルの値: *電子メール、SMS*。 |

##### 成功応答

成功した応答の例を次に示します。

例 1:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
  "continuation_token": "uY29tL2F1dGhlbnRpY...",
  "challenge_type": "oob",
  "binding_method": "prompt",
  "challenge_target": "contoso-consumer@contoso.com",
  "challenge_channel": "email",
  "code_length": 8
}
```

例 2:

サインアップ フローが強力な認証方法の登録フローの前にあり、 `/register/v1.0/challenge` エンドポイントに送信された電子メールがサインアップ フローで検証されたものと一致する場合、Native Authentication API はチャレンジをユーザーに送信せずにメソッドを登録します。 この場合、応答は次のスニペットのようになります。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
  "continuation_token": "uY29tL2F1dGhlbnRpY...",
  "challenge_type": "preverified"
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `challenge_type` | 認証に使用するユーザーに対して選択されたチャレンジの種類 ( *oob* など)、強力な認証方法が事前検証された場合は *事前* 検証済み。 |
| `binding_method` | 有効な値は *prompt* だけです。 このパラメータは、将来的に、さらに多くのワンタイム パスコード入力方法をユーザーに提供するために使用できます。 `challenge_type`が *oob* であり、強力な認証方法が事前検証されていない場合に発行されます。 |
| `challenge_channel` | ワンタイム パスコードが送信されたチャネルの種類。 サポートされている値 *の電子メール、SMS*。 強力な認証方法が事前検証されていない場合に返されます。 |
| `code_length` | `binding_method`がプロンプトの場合のワンタイム パスコードの長さ。 強力な認証方法が事前検証されていない場合に返されます。 |
| `challenge_target` | チャレンジが送信されたターゲット。 これは、要求で指定された入力と同じです。 強力な認証方法が事前検証されていない場合に返されます。 |
| `interval` | /register/continue のポーリングの間にクライアントが待機する間隔 (秒単位)。 `prompt=none`し、強力な認証方法が事前検証されていない場合にのみ返されます。 クライアントは、Native Authentication API から `HTTP 429` を受け取るたびに間隔を 2 倍にする必要があります。 |

##### エラー応答

ここでのエラーは、 `/register/v1.0/introspect` エンドポイントを呼び出すときに発生する可能性があるエラーと似ています。 ただし、電話番号を登録するときに、電話番号が高リスクと見なされる場合は、要求がブロックされる可能性があります。

要求がブロックされた場合に発生する可能性のあるエラーを次に示します。

| エラー値 | Description |
| --- | --- |
| `access_denied` | SMS がブロックされました。 |

エラー パラメーターの値が *access\_denied* の場合、Microsoft Entraは応答にサブエラー プロパティを含めます。 invalid\_grant エラーのサブエラー プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `provider_blocked_by_admin` | テナント管理者が電話リージョンをブロックしました。 |
| `provider_blocked_by_rep` | 多要素認証方法がブロックされています (電話番号は RepMap によってブロックされました)。 |

#### 手順 3: チャレンジを送信する

この手順では、 `/register/v1.0/continue` エンドポイントを呼び出して、強力な認証方法の登録を完了します。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/register/v1.0/continue

?continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&grant_type=oob
&oob={otp_code}
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `grant_type` | Yes | 許可の種類。 現在サポートされている値は *oob* *です。*`/register/v1.0/challenge` エンドポイントで強力な認証方法が事前検証される場合はcontinuation\_token。 |
| `oob` | No | 顧客ユーザーがメールで受け取ったワンタイム パスコード。 `{otp_code}` を顧客ユーザーがメールで受け取ったワンタイム パスコードの値に置き換えます。 **ワンタイム パスコードを再送信**するには、アプリで `/register/v1.0/challenge` エンドポイントにもう一度要求を行う必要があります。 `/register/v1.0/challenge` エンドポイントで強力な認証方法が事前検証されていない場合に必要です。 |

##### 成功応答

アップロードの成功の例を次に示します:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
  "continuation_token": "uY29tL2F1dGhlbnRpY..."
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返すコンティニュエーション トークン。 この継続トークンを使用して、 `/oauth2/v2.0/token` エンドポイントを呼び出してセキュリティ トークンを要求します。 トークン エンドポイントを呼び出す方法について説明します。 |

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS55200: The continuation_token is invalid.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        55200
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗したか、要求に `client_id` パラメーターが含まれていない、クライアント ID 値が空か無効か、外部テナント管理者がすべてのテナント ユーザーに対してメール OTP を有効にしていないなど、要求パラメーターの検証に失敗しました。 |
| `invalid_grant` | 要求に含まれる許可の種類が有効またはサポートされていないか、OTP 値が正しくありません。 |
| `expired_token` | 要求に含まれる継続トークンの有効期限が切れています。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_grant `suberror` プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `invalid_oob_value` | ワンタイム パスコードの値が無効です。 |

### セルフサービス パスワード リセット (SSPR)

**プライマリ認証方法がパスワード付きの電子メールであるユーザーの場合は**、セルフサービス パスワード リセット (SSPR) API を使用して、顧客ユーザーが自分のパスワードをリセットできるようにします。 この API は、パスワードを忘れた場合やパスワードを変更するシナリオに使用できます。

#### セルフサービスパスワードリセット用のAPIエンドポイント

この API を使用するために、アプリは次の表に示すエンドポイントを使用します。

| エンドポイント | Description |
| --- | --- |
| `/resetpassword/v1.0/start` | 顧客ユーザーがアプリの **[パスワードを忘れた場合]** または **[パスワードの変更]** リンクまたはボタンを選択すると、アプリによってこのエンドポイントが呼び出されます。 このエンドポイントは、ユーザーのユーザー名 (電子メール) を検証し、パスワード リセット フローで使用する *継続トークン* を返します。 アプリがMicrosoft Entraでサポートされていない認証方法の使用を要求した場合、このエンドポイント応答は、ブラウザー ベースの認証フローを使用する必要があることをアプリに示すことができます。 |
| `/resetpassword/v1.0/challenge` | クライアントと*継続トークン*でサポートされているチャレンジ型の一覧を受け入れます。 優先する復旧資格情報のいずれかにチャレンジが発行されます。 たとえば、oob チャレンジは、顧客ユーザー アカウントに関連付けられているメール アドレスに帯域外ワンタイム パスコードを発行します。 アプリがMicrosoft Entraでサポートされていない認証方法の使用を要求した場合、このエンドポイント応答は、ブラウザー ベースの認証フローを使用する必要があることをアプリに示すことができます。 |
| `/resetpassword/v1.0/continue` | `/resetpassword/v1.0/challenge` エンドポイントによって発行されたチャレンジを検証し、 エンドポイントの`/resetpassword/v1.0/submit`を返すか、ユーザーに別のチャレンジを発行します。 |
| `/resetpassword/v1.0/submit` | ユーザーによる新しいパスワード入力と*継続トークン*を受け入れて、パスワード リセット フローを完了します。 このエンドポイントは、別の*継続トークン*を発行します。 |
| `/resetpassword/v1.0/poll_completion` | アプリは、 エンドポイントによって発行された`/resetpassword/v1.0/submit`を使用して、パスワード リセット要求の状態を確認できます。 |
| `oauth2/v2.0/token` | パスワードのリセットが成功した場合、アプリは、 `/resetpassword/v1.0/poll_completion` エンドポイントから取得した継続トークンを使用して、 `oauth2/v2.0/token` エンドポイントからセキュリティ トークンを取得できます。 |

#### セルフサービス パスワード リセット チャレンジ型

API を使用すると、アプリは、Microsoft Entraの呼び出しを行うときに、サポートする認証方法をアドバタイズできます。 これを行うために、アプリはその要求に `challenge_type` パラメーターを使用します。 このパラメーターには、さまざまな認証方法を表す定義済みの値が保持されます。

SSPR フローの場合、チャレンジ型の値は oob および redirect です。

チャレンジ型の詳細については、「ネイティブ認証のチャレンジ型」を参照してください。

#### セルフサービス パスワード リセット フロー プロトコルの詳細

シーケンス図は、パスワード リセット プロセスのフローを示しています。

[Image: ネイティブ認証セルフサービス パスワード リセット フローの図。]

この図は、アプリがユーザーのユーザー名 (メール) とパスワードを異なるタイミングで (場合によっては別の画面で) 収集することを示しています。 ただし、同じ画面でユーザー名 (メール) と新しいパスワードを収集するようにアプリを設計できます。 この場合、アプリはパスワードを保持し、必要に応じて `/resetpassword/v1.0/submit` エンドポイントを介して送信します。

#### ステップ 1: セルフサービス パスワード リセット フローの開始を要求する

パスワード リセット フローは、アプリがエンドポイントに `/resetpassword/v1.0/start` POST 要求を行ってセルフサービス パスワード リセット フローを開始することから始まります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/resetpassword/v1.0/start
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob redirect
&username=contoso-consumer@contoso.com
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `username` | Yes | *contoso-consumer@contoso.com* などの顧客ユーザーのメール。 |
| `challenge_type` | Yes | アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト (例: `oob password redirect`). リストには、常に `redirect` チャレンジ型が含まれている必要があります。 この要求では、値に`oob redirect` を含める必要があります。 |
| `capabilities` | No | クライアント アプリの "方法" の準備状況を説明するスペース区切りのフラグ。 `challenge_type`はチャレンジできる方法を定義しますが、`capabilities`、クライアント アプリが処理できる追加フローと表示できる UI をネイティブ認証 API に指示します。 たとえば、 `mfa_required` は別の `/challenge` と `/token` ループを意味します。 `registration_required` は、クライアント アプリが登録 API を呼び出し、登録 UI を表示します。 必要な機能がクライアント アプリによってアドバタイズされていない場合、API はリダイレクトを返します。 サポートされている値は、`mfa_required` および `registration_required` です。 機能の詳細を確認します。 |

##### 成功応答

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY..."
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The challenge_type list parameter does not include the 'redirect' type.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        901007
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | `challenge_type` パラメーターに無効なチャレンジ型が含まれる場合、または要求に `client_id` パラメーターが含まれない場合、クライアント ID 値が空または無効な場合など、要求パラメーター認証が失敗しました。 `error_description` パラメーターを使用して、エラーの正確な原因を確認します。 |
| `user_not_found` | username が存在しません。 |
| `unsupported_challenge_type` | `challenge_type` パラメーター値には `redirect` チャレンジ型が含まれていません。 |
| `invalid_client` | アプリが要求に含めるクライアント ID は、パブリック クライアントではない、ネイティブ認証が有効になっていないなど、ネイティブ認証構成がないアプリ用です。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |
| `unauthorized_client` | 要求で使用されるクライアント ID には有効なクライアント ID 形式がありますが、外部テナントに存在しないか、正しくありません。 |

エラー パラメーターの値が *invalid\_client* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_client エラーの `suberror` プロパティの値を次 *に* 示します。

| サブエラー値 | Description |
| --- | --- |
| `nativeauthapi_disabled` | ネイティブ認証が有効になっていないアプリのクライアント ID。 |

#### ステップ 2: 認証方法を選びます

フローを続行するために、アプリは前の手順で取得した継続トークンを使用してMicrosoft Entraを要求し、ユーザーが認証に使用するためにサポートされているチャレンジの種類のいずれかを選択します。 アプリが `/resetpassword/v1.0/challenge` エンドポイントに POST 要求を行います。 この要求が成功した場合、Microsoft Entraはユーザーのアカウント電子メールにワンタイム パスコードを送信します。 現時点では、メール OTP のみがサポートされています。

次に例を示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/resetpassword/v1.0/challenge
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&challenge_type=oob redirect
&continuation_token=uY29tL2F1dGhlbnRpY...
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `challenge_type` | No | アプリがサポートする認証チャレンジ型文字列のスペース区切りのリスト (例: `oob redirect`). リストには、常に `redirect` チャレンジ型が含まれている必要があります。 この要求では、値に`oob redirect` を含める必要があります。 |

##### 成功応答

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY...",
    "challenge_type": "oob",
    "binding_method": "prompt ",
    "challenge_channel": "email",
    "challenge_target_label ": "c***r@co**o**o.com ",
    "code_length": 8
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `challenge_type` | 認証するユーザーに選択されたチャレンジ型。 |
| `binding_method` | 有効な値は *prompt* だけです。 このパラメータは、将来的に、さらに多くのワンタイム パスコード入力方法をユーザーに提供するために使用できます。 `challenge_type` が *oob* の場合発行されます |
| `challenge_channel` | ワンタイム パスコードが送信されたチャネルの種類。 現時点では、メールがサポートされています。 |
| `challenge_target_label` | ワンタイム パスコードが送信された難読化されたメール。 ユーザーに対して MFA が有効になっている場合、ワンタイム パスコードを含む電子メールが次のアドレスに送信されます。  - 電子メール アドレスがアカウントの電子メール アドレスと異なる場合に、強力な認証方法として使用される電子メール アドレス。  - 強力な認証方法が SMS の場合のアカウントの電子メール アドレス。 |
| `code_length` | Microsoft Entra生成されるワンタイム パスコードの長さ。 |

##### リダイレクト応答

クライアント アプリが、Microsoft Entra必要な認証方法または機能をサポートしていない場合は、Web ベースの認証フローへのフォールバックが必要です。 このシナリオでは、Microsoft Entraは応答で *redirect* チャレンジの種類を返すことによってアプリに通知します。

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
   "challenge_type": "redirect"
}
```

| プロパティ | Description |
| --- | --- |
| `challenge_type` | Microsoft Entraはチャレンジの種類を持つ応答を返します。 このチャレンジ型の値は redirect です。これにより、アプリは Web ベースの認証フローを使用できます。 |

この応答は成功と見なされますが、アプリは Web ベースの認証フローに切り替える必要があります。 この場合は、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用することをおすすめします。

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The challenge_type list parameter does not include the 'redirect' type.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        901007
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | `challenge_type` パラメーターに無効なチャレンジ型が含まれている場合や*継続トークン*の検証に失敗した場合など、要求パラメーターの検証に失敗しました。 |
| `expired_token` | 継続トークンが期限切れです。 |
| `unsupported_challenge_type` | `challenge_type` パラメーター値には `redirect` チャレンジ型が含まれていません。 |

#### 手順 3: ワンタイム パスコードを送信する

その後、アプリは `/resetpassword/v1.0/continue` エンドポイントに POST 要求を行います。 要求には、前のステップで選択したユーザーの資格情報と、`/resetpassword/v1.0/challenge` エンドポイントから発行された継続トークンをアプリに含める必要があります。

要求の例を次に示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/resetpassword/v1.0/continue
Content-Type: application/x-www-form-urlencoded
continuation_token=uY29tL2F1dGhlbnRpY...
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&grant_type=oob
&oob={otp_code}
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `grant_type` | Yes | 有効な値は *oob* だけです。 |
| `oob` | Yes | 顧客ユーザーがメールで受け取ったワンタイム パスコード。 `{otp_code}` を顧客ユーザーがメールで受け取ったワンタイム パスコードに置き換えます。 **ワンタイム パスコードを再送信**するには、アプリで `/resetpassword/v1.0/challenge` エンドポイントにもう一度要求を行う必要があります。 |

##### 成功応答

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "expires_in": 600,
    "continuation_token": "czZCaGRSa3F0MzpnW..."
}
```

| プロパティ | Description |
| --- | --- |
| `expires_in` | *continuation\_token* の有効期限が切れるまでの時間 (秒単位)。 `expires_in` の最大値は **600 秒**です。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS55200: The continuation_token is invalid.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        55200
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `suberror` | エラーの種類を詳細に分類するのに使用できるエラー コード文字列。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗したか、要求に `client_id` パラメーターが含まれていないか、クライアント ID 値が空か無効か、外部テナント管理者がすべてのテナント ユーザーに対して SSPR とメール OTP を有効にしていないなど、要求パラメーターの検証に失敗しました。 `error_description` パラメーターを使用して、エラーの正確な原因を確認します。 |
| `invalid_grant` | 許可の種類が不明であるか、予想される許可の種類の値と一致しません。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |
| `expired_token` | 継続トークンが期限切れです。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 invalid\_grant `suberror` プロパティの値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `invalid_oob_value` | ワンタイム パスコードの値が無効です。 |

#### ステップ 4: 新しいパスワードを送信する

アプリはユーザーから新しいパスワードを収集し、 エンドポイントによって発行された`/resetpassword/v1.0/continue`を使用して、`/resetpassword/v1.0/submit` エンドポイントに POST 要求を行ってパスワードを送信します。

次に例を示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/resetpassword/v1.0/submit
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&continuation_token=czZCaGRSa3F0Mzp...
&new_password={new_password}
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |
| `new_password` | Yes | ユーザーの新しいパスワード。 `{new_password}` をユーザーの新しいパスワードに置き換えます。 アプリの UI でパスワードの確認フィールドを指定して、ユーザーが使用するパスワードを認識していることを確認するのはユーザーの責任です。 また、組織のポリシーに従って、何が強力なパスワードであるかをユーザーに認識させる必要があります。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |

##### 成功応答

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "continuation_token": "uY29tL2F1dGhlbnRpY...",
    "poll_interval": 2
}
```

| プロパティ | Description |
| --- | --- |
| `continuation_token` | Microsoft Entraが返す継続トークン。 |
| `poll_interval` | `/resetpassword/v1.0/poll_completion` エンドポイントを介してパスワード リセット要求の状態を確認するために、ポーリング要求の間にアプリが待機する必要がある最小時間 (秒) (ステップ 5 を参照) |

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "invalid_request",
    "error_description": "AADSTS901007: The challenge_type list parameter does not include the 'redirect' type.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        901007
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `suberror` | エラーの種類を詳細に分類するのに使用できるエラー コード文字列。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗するなど、要求パラメーターの検証に失敗しました。 |
| `expired_token` | *継続トークン*が期限切れです。 |
| `invalid_grant` | 送信されたパスワードが短すぎるなど、送信された許可が無効です。 `suberror` プロパティを使用して、エラーの正確な原因を確認します。 |

エラー パラメーターの値が *invalid\_grant* の場合、Microsoft Entraは応答に `suberror` プロパティを含めます。 `suberror` プロパティで使用できる値を次に示します。

| サブエラー値 | Description |
| --- | --- |
| `password_too_weak` | 複雑さの要件を満たしていないため、パスワードが弱すぎます。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_too_short` | 新しいパスワードは 8 文字未満です。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_too_long` | 新しいパスワードが 256 文字を超えています。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_recently_used` | 新しいパスワードは、最近使用したパスワードと同じにすることはできません。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_banned` | 新しいパスワードには、禁止されている単語、語句、またはパターンが含まれています。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 |
| `password_is_invalid` | パスワードは無効です。たとえば、許可されていない文字が使用されているためです。 [Microsoft Entraのパスワード ポリシーの詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-combined-policy)。 この応答は、アプリがユーザー パスワードを送信した場合に可能です。 |

#### ステップ 5: パスワード リセットの状態をポーリングする

最後に、新しいパスワードを使用してユーザーの構成を更新すると多少の遅延が発生するため、アプリは `/resetpassword/v1.0/poll_completion` エンドポイントを使用して、パスワード リセット状態のMicrosoft Entraをポーリングできます。 ポーリング要求の間にアプリが待機する必要がある最小時間 (秒単位) は、`/resetpassword/v1.0/submit` パラメーターの `poll_interval` エンドポイントから返されます。

次に例を示します (読みやすくするために、要求の例を複数行で示します):

```http
POST https://{tenant_subdomain}.ciamlogin.com/{tenant_subdomain}.onmicrosoft.com/resetpassword/v1.0/poll_completion
Content-Type: application/x-www-form-urlencoded
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&continuation_token=czZCaGRSa3F0...
```

| Parameter | Required | Description |
| --- | --- | --- |
| `tenant_subdomain` | Yes | 作成した外部テナントのサブドメイン。 URL では、`{tenant_subdomain}` を、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、プライマリ ドメインが *contoso.onmicrosoft.com* の場合は、*contoso* を使用します。 テナントのサブドメイン名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 |
| `continuation_token` | Yes | 前の要求で返Microsoft Entra継続トークン。 |
| `client_id` | Yes | Microsoft Entra管理センターに登録したアプリのアプリケーション (クライアント) ID。 |

##### 成功応答

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
    "status": "succeeded",
    "continuation_token":"czZCaGRSa3F0..."
}
```

| プロパティ | Description |
| --- | --- |
| `status` | パスワード リセット要求の状態。 Microsoft Entraが *failed* の状態を返す場合、アプリは、`/resetpassword/v1.0/submit` エンドポイントに別の要求を行って新しいパスワードを再送信し、新しい継続トークンを含めることができます。 |
| `continuation_token` | Microsoft Entraが返す継続トークン。 状態が *ucceeded* の場合、Microsoft Entraが返す継続トークンを使用して、セキュリティ トークンの`oauth2/v2.0/token` で説明されているように、 エンドポイント経由でセキュリティ トークンを要求できます。 つまり、ユーザーがパスワードを正常にリセットした後は、新しいサインイン フローを開始しなくても、アプリに直接サインインできます。 |

Microsoft Entraが返す可能性のある状態を次に示します (`status` パラメーターの使用可能な値)。

| エラー値 | Description |
| --- | --- |
| `succeeded` | パスワードのリセットが正常に完了しました。 |
| `failed` | パスワードのリセットに失敗しました。 アプリは、`/resetpassword/v1.0/submit` エンドポイントに別の要求を行うことで、新しいパスワードを再送信できます。 |
| `not_started` | パスワードのリセットが開始されていません。 アプリは後でもう一度状態を確認できます。 |
| `in_progress` | パスワードのリセットが進行中です。 アプリは後でもう一度状態を確認できます。 |

##### エラー応答

Example:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
```

```json
{
    "error": "expired_token",
    "error_description": "AADSTS901007: The continuation_token is expired.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: yyyy-...",
    "error_codes": [
        552003
    ],
    "timestamp": "yyyy-mm-dd 10:15:00Z",
    "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| プロパティ | Description |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を特定するのに役立つ特定のエラー メッセージ。 |
| `error_codes` | エラーの診断に役立つMicrosoft Entra固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | エラーの診断に役立つ要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

発生する可能性があるエラー ( `error` プロパティの値) を次に示します。

| エラー値 | Description |
| --- | --- |
| `invalid_request` | *継続トークン*の検証に失敗するなど、要求パラメーターの検証に失敗しました。 |
| `expired_token` | *継続トークン*が期限切れです。 |

#### パスワードのリセット後に自動的にサインインする

パスワードのリセットが成功した後にユーザーがサインインする必要がある場合。 アプリは、 `/oauth2/v2.0/token` エンドポイントを呼び出す必要があります。 トークン エンドポイントを呼び出す方法について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/concept-native-authentication-web-fallback"} -->
## 埋め込みネイティブ認証 Web フォールバックの概要 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-web-fallback
- Service: identity-platform
- Article date: 2026-11-13
- Summary: サポートされていないネイティブ操作、ブラウザーのサインインの分離、認証の再起動と再開の境界について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

組み込みのネイティブ認証処理では、アプリがネイティブでは実行できない動作が必要になる場合があります。 ブラウザー フォールバックは、事前に構成された別のブラウザー サインインを開始するための復旧手段です。 ネイティブ トランザクションを再開しません。

Important

ネイティブ認証 API V2 はプレビュー段階です。 [ネイティブ認証 API V1](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1) は一般提供されています。 プレビュー機能に適用される法的条件については、[Microsoft Azure プレビューの追加使用条件](https://azure.microsoft.com/support/legal/preview-supplemental-terms/)を参照してください。

### サービス必須とクライアント主導のフォールバック

この API では、状態、アクション、リンクを使用して、次の対話について説明します。 クライアントは、使用可能なアクションを提示したり、アプリケーション フロー ロジックを適用して許可された操作を選択したりできます。

ネイティブ認証 API は、次の応答を返すことができます。

```json
{
    "state": "redirect"
}
```

この応答に含まれるのは `state` のみです。 継続トークンまたはブラウザーのハンドオフ URL は提供されません。 この応答に `action`、`continuationToken`、または `_links` を要求するのではなく、ネイティブ トランザクションを停止してください。

OAuth 境界では、ブラウザーで必要な処理には、代わりに `web_redirect_required` と `invalid_grant` を使用できます。 その OAuth エラーは、ネイティブ側の JSON 状態とは別に処理します。

クライアントは、安全に処理できない応答 (不明な必須アクション、不足している必須フィールド、サポートされていない資格情報の相互作用、または形式が正しくないデータ) に到達することもできます。 アプリにブラウザーのサインインがある場合は、個別に構成されたブラウザー サインインを提供するか、ユーザーがサインインしたことを示さずに明確なエラーを表示します。

不明なオプションのプロパティやリンクは、それとは異なります。 必須フィールドを処理する際は、それらの追加項目を無視してください。それらが存在するだけでは、ブラウザーへの切り替えは必要ありません。

### トランザクションとユーザー エクスペリエンスの境界

別のブラウザーでサインインすると、認証が最初からやり直され、元の進捗状況は引き継がれません。

ネイティブ継続トークンは、アクティブなトランザクションと現在の操作に属します。 これらは、汎用的なブラウザーのサインイン トークンではありません。 パスワード、ワンタイム パスコード (OTP)、ネイティブ継続トークン、またはセキュリティ トークンをブラウザーの URL に追加しないでください。 構成された認証フローに、登録済みのリダイレクトを処理させましょう。 認可コードやその他の資格情報をログやテレメトリから除外します。 信頼されていないコンテンツから提供された任意の URL ではなく、構成された対話型認証フローを使用します。

ブラウザでの操作の流れは、ネイティブ アプリでの操作のフローとは異なる場合があります。 構成された認証統合で成功が報告されるまで、アプリはサインイン済みとしてマークしないでください。 ユーザーがキャンセルした場合、またはブラウザー フローが失敗した場合は、明確なサインアウト状態または不完全な状態を維持してください。

### ブラウザーの統合

サポートされているブラウザー委任統合を使用してブラウザーを開き、登録されたリダイレクトを処理します。 [モバイル クイック スタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-mobile-app-sign-in?pivots=external)と[シングルページ アプリのクイック スタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-sign-in?pivots=external)では、これらの統合パスについて説明します。 ブラウザーの完了、取り消し、エラー処理は、ネイティブ トランザクション処理とは別に保持します。

Bring Your Own UX (BYO UX) で構成されたアプリケーションの場合、通常のブラウザー承認では、構成されたセルフホステッド ページが使用されます。 ネイティブ `redirect`応答は、その構成をバイパスして Microsoft がホストするページに移動するための URL またはパラメーターではありません。 手動で作成したバイパス URL ではなく、構成されたブラウザー認証フローを使用してください。

アプリにサポートされているブラウザー パスがない場合は、操作を完了できないことを説明します。 資格情報を自動的に再生したり、アクティブなトランザクションを V1 に切り替えたりしないでください。

### V1 フォールバック

V1 クライアントは Web フォールバックをサポートする必要があります。 クライアントは、チャレンジ タイプを通じて、サポートするやり取りを宣言します。 たとえば、パスワードを使用した電子メール ユーザー フローでは、 `oob` と `password`の両方が必要です。いずれかを省略すると、サービスでブラウザー認証が必要になる可能性があります。 [V1 チャレンジの種類](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#v1-challenge-types-and-capabilities)を参照してください。

既存の SDK 統合については、フォールバック インターフェースとして [SDK ライブラリの参照](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#sdk-references)を使用します。 V1 フォールバックは、再開可能なネイティブからブラウザーへの継続ではなく、別のブラウザー サインインを開始します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/configurable-token-lifetimes"} -->
## 構成可能なトークンの有効期間 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/configurable-token-lifetimes
- Service: identity-platform
- Article date: 2026-04-08
- Summary: セキュリティを強化するために、Microsoft Identity Platform でアクセス トークン、SAML トークン、ID トークンのトークンの有効期間を構成する方法について説明します。

Microsoft ID プラットフォームによって発行されたアクセス、ID、またはセキュリティ アサーション マークアップ言語 (SAML) トークンの有効期間を構成できます。 トークンの有効期間は、組織内のすべてのアプリ、マルチテナント アプリケーション、または特定のサービス プリンシパルに対して設定できます。 [マネージド ID サービス プリンシパル](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)のトークンの有効期間の構成はサポートされていません。

Microsoft Entra ID では、ポリシーは、個々のアプリケーションまたは組織内のすべてのアプリケーションに適用されるルールを定義します。 各ポリシーの種類には、割り当てられているオブジェクトに適用される方法を決定する一意のプロパティがあります。

ポリシーは、優先度の高いポリシーによってオーバーライドされない限り、すべてのアプリケーションに適用される、組織の既定値として指定できます。 ポリシーは、ポリシーの種類によって優先順位が異なる特定のアプリケーションに割り当てることもできます。

実際のガイダンスについては、 [トークンの有効期間を構成する方法の例を](https://learn.microsoft.com/ja-jp/entra/identity-platform/configure-token-lifetimes)参照してください。

### 制限事項と考慮事項

トークンの有効期間ポリシーを構成する前に、次の点に注意してください。

- **ポータル UI なし**: トークンの有効期間ポリシーは、 Microsoft Graph API と Microsoft GraphPowerShell SDK を介してのみ管理できます。 Microsoft Entra 管理センターに構成画面はありません。
- **SharePoint と OneDrive**: 構成可能なトークン有効期間ポリシーは、SharePoint Online および OneDrive for Business リソースにアクセスするモバイル およびデスクトップ クライアントにのみ適用されます。 Web ブラウザー セッションには適用されません。 Web ブラウザー セッションの有効期間を管理するには、 [条件付きアクセス セッションの有効期間](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/howto-conditional-access-session-lifetime)を使用します。 アイドル セッション タイムアウトの構成については、 [SharePoint Online のブログ](https://techcommunity.microsoft.com/t5/SharePoint-Blog/Introducing-Idle-Session-Timeout-in-SharePoint-and-OneDrive/ba-p/119208) を参照してください。
- **個人用 Microsoft アカウント**: トークンの有効期間ポリシーは、個人の Microsoft アカウント用に開発されたアプリケーション ( `signInAudience` が `AzureADandPersonalMicrosoftAccount` または `PersonalMicrosoftAccount` に設定されている) ではサポートされていません。
- **マネージド ID**: [マネージド ID サービス プリンシパル](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) のトークンの有効期間の構成はサポートされていません。
- **更新とセッション トークンの有効期間**: 更新とセッション トークンの有効期間は、トークンの有効期間ポリシーを使用して構成できなくなりました。 Microsoft Entra ID では、以下で説明する既定値のみが使用されます。 ユーザーがサインインする必要がある頻度を制御するには、代わりに [条件付きアクセスのサインイン頻度を](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/howto-conditional-access-session-lifetime) 使用します。

### アクセス トークン、SAML トークン、および ID トークンのトークン有効期間ポリシー

アクセス トークン、SAML トークン、および ID トークンにトークン有効期間ポリシーを設定できます。

#### アクセス トークン

クライアントは保護されたリソースにアクセスするためにアクセス トークンを使用します。 アクセス トークンは、ユーザー、クライアント、およびリソースの特定の組み合わせに対してのみ使用できます。 アクセス トークンの有効期間の調整は、システム パフォーマンスの向上と、ユーザーのアカウントが無効になった後にクライアントがアクセスを保持する時間の増加との間で、トレードオフとなります。 システム パフォーマンスの向上は、クライアントが新しいアクセス トークンを取得しなければならない回数を減らすことで実現されます。

アクセス トークンの既定の有効期間は、変数です。 発行されると、アクセス トークンの既定の有効期間には、60 分から 90 分 (平均 75 分) の範囲のランダムな値が割り当てられます。 また、既定の有効期間は、トークンを要求するクライアント アプリケーション、トークンが発行されるリソース、テナントで条件付きアクセスが有効になっているかどうかによっても異なります。 詳細については、「[アクセス トークンの有効期間](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens#token-lifetime)」を参照してください。

クライアントとリソースの両方が [継続的アクセス評価 (CAE)](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-continuous-access-evaluation) をサポートしている場合、トークンの有効期間は安全な場合、自動的に 24 時間から 28 時間に延長される場合があります。 これらの有効期間の長いトークンは、アカウントの無効化やパスワードの変更などの重要なイベントに応答して、ほぼリアルタイムで取り消されます。 [CAE がトークンの有効期間に与える影響の](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-continuous-access-evaluation#token-lifetime)詳細を確認する

#### SAML トークン

SAML トークンは、Web ベースの SaaS アプリケーションの多くで使用され、Microsoft Entra ID の SAML2 プロトコル エンドポイントを使って取得されます。 これらはまた、WS-Federation を使用するアプリケーションでも使用されます。 トークンの既定の有効期間は 1 時間です。 アプリケーションの観点からは、トークンの有効期間は、そのトークン内の `<conditions …>` 要素の NotOnOrAfter 値によって指定されます。 トークンの有効期間が終了したら、クライアントは新しい認証要求を開始する必要があります。これは多くの場合、シングル サインオン (SSO) セッション トークンの結果として、対話型サインインなしで満たされます。

NotOnOrAfter の値は、`AccessTokenLifetime` 内の `TokenLifetimePolicy` パラメーターを使用して変更できます。 この値は、ポリシーで構成されている有効期間に設定され (構成されている場合)、クロック スキュー係数が 5 分になります。

`<SubjectConfirmationData>` 要素で指定されているサブジェクト確認 NotOnOrAfter は、トークンの有効期間の構成には影響されません。

#### ID トークン

ID トークンは、Web サイトとネイティブ クライアントに渡されます。 ID トークンは、ユーザーに関するプロファイル情報を格納します。 ID トークンは、ユーザーとクライアントの特定の組み合わせにバインドされます。 ID トークンは、それらの有効期限まで有効とみなされます。 通常、Web アプリケーションは、アプリケーションにおけるユーザーのセッションの有効期間と、ユーザーに対して発行された ID トークンの有効期間を照合します。 ID トークンの有効期間を調整して、Web アプリケーションがアプリケーション セッションを期限切れにする頻度と、ユーザーが Microsoft ID プラットフォームで再認証する必要がある頻度 (サイレントモードまたは対話形式) を制御できます。

### 構成可能なトークンの有効期間のプロパティ

トークンの有効期間ポリシーとは、トークンの有効期間の規則が含まれる一種のポリシー オブジェクトです。 このポリシーは、このリソースのアクセス トークン、SAML トークン、および ID トークンが有効とみなされる期間を制御します。 有効期間ポリシーは、更新トークンとセッション トークンに対して設定することはできません。 ポリシーが設定されていない場合は、既定の有効期間の値が適用されます。

#### アクセス、ID、および SAML2 トークンの有効期間ポリシーのプロパティ

アクセス トークンの有効期間を短縮すると、侵害されたアクセス トークンまたは ID トークンを悪意のあるアクターが使用できる時間を制限できます。 トレードオフは、トークンをより頻繁に置き換える必要があるため、パフォーマンスが悪影響を受けるということです。

例については、「[Web サインインのポリシーを作成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/configure-token-lifetimes)」を参照してください。

アクセス トークン、ID トークン、SAML2 トークンのトークンの有効期間は、次のポリシー プロパティによって制御されます。

- **プロパティ**: アクセス トークンの有効期間
- **ポリシー プロパティ文字列**: `AccessTokenLifetime`
- **影響**: アクセス トークン、ID トークン、SAML2 トークン
- **既定**:
    - アクセス トークン: トークンを要求するクライアント アプリケーションによって異なります。 CAE 対応セッションをネゴシエートする CAE 対応クライアントは、有効期間が長いトークン (最大 28 時間) を受け取る場合があります。
    - ID トークン、SAML2 トークン: 1 時間
- **最小**: 10 分 (`00:10:00`)
- **最大**: 1 日 (`23:59:59`)

注意

名前にもかかわらず、 `AccessTokenLifetime` はアクセス トークン、ID トークン、SAML2 トークンの有効期間を制御します。

### ポリシーの評価と優先順位付け

トークン有効期間ポリシーを作成して、特定のアプリケーションや組織に割り当てることができます。 複数のポリシーを、特定のアプリケーションに適用できます。 有効なトークン有効期間ポリシーは、次の規則に従います。

重要

トークンの有効期間ポリシーの場合、 **組織レベルの** ポリシーが **アプリケーション レベルの** ポリシーよりも優先されます。 アプリ レベルのポリシーが有効になっていないように見える場合は、組織レベルのポリシーが存在するかどうかを確認します。

- ポリシーが組織に明示的に割り当てられている場合は、そのポリシーが適用されます。
- 組織に明示的に割り当てられているポリシーがない場合、アプリケーションに割り当てられているポリシーが適用されます。
- 組織やアプリケーション オブジェクトに割り当てられているポリシーがない場合は、既定値が適用されます。 (構成可能なトークンの有効期間のプロパティの表を参照してください)。

トークンの有効性は、トークンの使用時に評価されます。 アクセスされているアプリケーションに対して、最も優先度が高いポリシーが有効になります。

### 更新トークンとセッション トークンのトークン有効期間ポリシー (廃止)

重要

2021 年 1 月 30 日の時点で、更新トークンとセッション トークンの有効期間は、トークンの有効期間ポリシーによって構成できなくなりました。 Microsoft Entra ID では、以下で説明する既定値のみが使用されます。 ユーザーがサインインする必要がある頻度を制御するには、代わりに [条件付きアクセスのサインイン頻度を](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/howto-conditional-access-session-lifetime) 使用します。

更新またはセッション トークンのプロパティを設定する既存のポリシーがある場合、これらのプロパティは無視されます。 新しいトークンは、常に既定の構成で発行されます。

#### 更新とセッション トークンの既定値 (構成できません)

次の表に、有効な既定値を示します。 これらの値は、トークンの有効期間ポリシーを使用して変更することはできません。

| プロパティ | ポリシーのプロパティ文字列 | 既定値 |
| --- | --- | --- |
| リフレッシュトークンの最大非アクティブ時間 | `MaxInactiveTime` | 90 日間 |
| 単一要素更新トークンの最長有効期間 | `MaxAgeSingleFactor` | Until-revoked |
| 多要素更新トークンの最長有効期間 | `MaxAgeMultiFactor` | Until-revoked |
| 単一要素セッション トークンの最大有効期間 | `MaxAgeSessionSingleFactor` | Until-revoked |
| 多要素セッション トークンの最長有効期間 | `MaxAgeSessionMultiFactor` | Until-revoked |

非永続的セッション トークンの最大非アクティブ時間は 24 時間です。永続セッション トークンの最大非アクティブ時間は 90 日です。 SSO セッション トークンが有効期間内に使用されると、有効期間はさらに 24 時間または 90 日間延長されます。

インベントリから削除された更新/セッション トークンのプロパティをまだ含む可能性がある既存のポリシーを見つけるには、 PowerShell コマンドレットを使用します。

### REST API リファレンス

ヒント

すべての期間は、C# [TimeSpan](https://learn.microsoft.com/ja-jp/dotnet/api/system.timespan) 形式 ( `hh:mm:ss`) を使用して書式設定されます。 最小値の 10 分は `00:10:00` され、最大値は `23:59:59`。

Microsoft Graph を使用して、トークンの有効期間ポリシーを構成し、これをアプリに割り当てることができます。 詳細については、[`tokenLifetimePolicy` リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/tokenlifetimepolicy)とそれに関連付けられているメソッドに関するページを参照してください。

### コマンドレット リファレンス

以下は、[Microsoft Graph PowerShell SDK](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation) のコマンドレットです。

#### ポリシーの管理

次のコマンドを使用してポリシーを管理できます。

| コマンドレット | 説明 |
| --- | --- |
| [New-MgPolicyTokenLifetimePolicy](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.signins/new-mgpolicytokenlifetimepolicy) | 新しいポリシーを作成します。 |
| [Get-MgPolicyTokenLifetimePolicy](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.signins/get-mgpolicytokenlifetimepolicy) | すべてのトークン有効期間ポリシー、または指定されたポリシーを取得します。 |
| [Update-Mgポリシートークンの有効期間ポリシー](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.signins/update-mgpolicytokenlifetimepolicy) | 既存のポリシーを更新します。 |
| [Remove-MgPolicyTokenLifetimePolicy](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.signins/remove-mgpolicytokenlifetimepolicy) | 指定したポリシーを削除します。 |

#### アプリケーション ポリシー

アプリケーション ポリシーには、次のコマンドレットを使用できます。

| コマンドレット | 説明 |
| --- | --- |
| [New-MgApplicationTokenLifetimePolicyByRef](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.applications/new-mgapplicationtokenlifetimepolicybyref) | 指定したポリシーをアプリケーションにリンクします。 |
| [Get-MgApplicationTokenLifetimePolicyByRef](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.applications/get-mgapplicationtokenlifetimepolicybyref) | アプリケーションに割り当てられているポリシーを取得します。 |
| [Remove-MgApplicationTokenLifetimePolicyByRef](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.applications/remove-mgapplicationtokenlifetimepolicybyref) | アプリケーションからポリシーを削除します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/configure-app-multi-instancing"} -->
## アプリのマルチインスタンス化を構成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/configure-app-multi-instancing
- Service: identity-platform
- Article date: 2023-06-09
- Summary: テナント内で同じアプリケーションの複数のインスタンスを構成するために必要なマルチインスタンス化について説明します。

アプリのマルチインスタンス化とは、テナント内の同じアプリケーションの複数のインスタンスの構成の必要性を指します。 たとえば、組織には複数のアカウントがあり、それぞれにインスタンス固有の要求マッピングとロールの割り当てを処理するための個別のサービス プリンシパルが必要です。 または、顧客がアプリケーションの複数のインスタンスを持っており、特別な要求マッピングは必要ありませんが、個別の署名キーに個別のサービス プリンシパルが必要です。

### サインイン方法

ユーザーは、次のいずれかの方法でアプリケーションにサインインできます。

- サービス プロバイダー (SP) によって開始されるシングル サインオン (SSO) と呼ばれるアプリケーションを直接使用します。
- IDP Initiated SSO と呼ばれる ID プロバイダー (IDP) に直接移動します。

組織内で使用される方法に応じて、この記事で説明されている適切な手順に従います。

### サービスプロバイダー（SP）から開始するSSO

SP によって開始される SSO の SAML 要求では、通常、指定された `issuer` はアプリ ID URI です。 アプリ ID URI を使用しても、SP によって開始される SSO を使用するときに、アプリケーションのどのインスタンスが対象になっているかを顧客が区別することはできません。

#### SP開始SSOの構成

各インスタンスのサービス プロバイダー内で構成された SAML シングル サインオン サービス URL を更新して、URL の一部としてサービス プリンシパル GUID を含めます。 たとえば、SAML の一般的な SSO サインイン URL が `https://login.microsoftonline.com/<tenantid>/saml2`され、URL を更新して、 `https://login.microsoftonline.com/<tenantid>/saml2/<issuer>`などの特定のサービス プリンシパルを対象にすることができます。

発行者の値には、GUID 形式のサービス プリンシパル識別子のみが受け入れられます。 サービス プリンシパル識別子は SAML 要求と応答の発行者をオーバーライドし、残りのフローは通常どおりに完了します。 1 つの例外があります。アプリケーションで要求に署名する必要がある場合、署名が有効であった場合でも要求は拒否されます。 拒否は、署名された要求の値を機能的にオーバーライドするセキュリティ リスクを回避するために行われます。

### アイデンティティプロバイダーによるSSOの開始

IDP Initiated SSO 機能は、アプリケーションごとに次の設定を公開します。

- クレーム マッピングまたはポータルを使って設定用に公開される**オーディエンスオーバーライド**オプション。 目的のユース ケースは、複数のインスタンスに同じ対象ユーザーを必要とするアプリケーションです。 アプリケーションにカスタム署名キーが構成されていない場合、この設定は無視されます。
- 発行者がテナントごとに一意ではなく、アプリケーションごとに一意である必要があることを示すアプリケーション ID フラグを **持つ発行者** 。 アプリケーションにカスタム署名キーが構成されていない場合、この設定は無視されます。

#### IDPから開始されるSSOの構成

1. [クラウド アプリケーション管理者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)にサインインします。
2. **Entra ID**&gt;**エンタープライズアプリケーション**に移動します。
3. SSO が有効なエンタープライズ アプリを開き、SAML シングル サインオン ブレードに移動します。
4. **[ユーザー属性と要求**] パネルで **[編集]** を選択します。
5. [ **編集] を** 選択して、[詳細オプション] ブレードを開きます。
6. 設定に従って両方のオプションを構成し、[ **保存]** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/configure-token-lifetimes"} -->
## トークンの有効期間を設定する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/configure-token-lifetimes
- Service: identity-platform
- Article date: 2026-04-08
- Summary: Microsoft ID プラットフォームによって発行されたアクセス トークン、SAML トークン、または ID トークンのトークンの有効期間を構成する方法について説明します。 セキュリティと認証の管理を強化します。

この記事では、Microsoft ID プラットフォームによって発行されたアクセス トークン、SAML トークン、ID トークンのトークン有効期間ポリシーを構成する方法について説明します。 セキュリティと認証の管理を向上させるために、組織内のすべてのアプリ、特定のアプリ、またはマルチテナント アプリケーションのトークンの有効期間を設定する方法について説明します。 スクリプトが 1 時間を超えて実行されるように、トークンの有効期間を長くできます。 Microsoft Graph PowerShell SDK などの多くの Microsoft ライブラリとアプリケーションは、必要に応じてアクセス トークンを事前に更新するため、アクセス トークン ポリシーを変更する必要はありません。 詳細については、[構成可能なトークンの有効期間](https://learn.microsoft.com/ja-jp/entra/identity-platform/configurable-token-lifetimes)に関する記事を参照してください。 ユーザーがサインインする必要がある頻度を制御するには、代わりに [条件付きアクセスのサインイン頻度を](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/howto-conditional-access-session-lifetime) 使用します。

### 前提条件

開始するには、最新の [Microsoft Graph PowerShell SDK](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation) をダウンロードします。

### ポリシーを作成してアプリに割り当てる

次の手順では、アクセス/ID トークンの有効期間を 4 時間に設定し、そのポリシーをアプリに割り当てるポリシーを作成します。

```powershell
Install-Module Microsoft.Graph

Connect-MgGraph -Scopes  "Policy.ReadWrite.ApplicationConfiguration","Policy.Read.All","Application.ReadWrite.All"

# Create a token lifetime policy
$params = @{
  Definition = @('{"TokenLifetimePolicy":{"Version":1,"AccessTokenLifetime":"04:00:00"}}') 
    DisplayName = "WebPolicyScenario"
  IsOrganizationDefault = $false
}
$tokenLifetimePolicyId=(New-MgPolicyTokenLifetimePolicy -BodyParameter $params).Id

# Display the policy
Get-MgPolicyTokenLifetimePolicy -TokenLifetimePolicyId $tokenLifetimePolicyId

# Assign the token lifetime policy to an app
$params = @{
  "@odata.id" = "https://graph.microsoft.com/v1.0/policies/tokenLifetimePolicies/$tokenLifetimePolicyId"
}

$applicationObjectId="aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb"

New-MgApplicationTokenLifetimePolicyByRef -ApplicationId $applicationObjectId -BodyParameter $params

# List the token lifetime policy on the app
Get-MgApplicationTokenLifetimePolicy -ApplicationId $applicationObjectId

# Remove the policy from the app
Remove-MgApplicationTokenLifetimePolicyByRef -ApplicationId $applicationObjectId -TokenLifetimePolicyId $tokenLifetimePolicyId

# Delete the policy
Remove-MgPolicyTokenLifetimePolicy -TokenLifetimePolicyId $tokenLifetimePolicyId
```

### ポリシーを作成してサービス プリンシパルに割り当てる

次の手順では、アクセス/ID トークンの有効期間を 8 時間に設定し、サービス プリンシパルにポリシーを割り当てるポリシーを作成します。

1. トークンの有効期間ポリシーを作成します。

    ```http
    POST https://graph.microsoft.com/v1.0/policies/tokenLifetimePolicies
    Content-Type: application/json
    {
        "definition": [
            "{\"TokenLifetimePolicy\":{\"Version\":1,\"AccessTokenLifetime\":\"08:00:00\"}}"
        ],
        "displayName": "Contoso token lifetime policy",
        "isOrganizationDefault": false
    }
    ```
2. サービス プリンシパルにポリシーを割り当てます。

    ```http
    POST https://graph.microsoft.com/v1.0/servicePrincipals/00001111-aaaa-2222-bbbb-3333cccc4444/tokenLifetimePolicies/$ref
    Content-Type: application/json
    {
      "@odata.id":"https://graph.microsoft.com/v1.0/policies/tokenLifetimePolicies/00aa00aa-bb11-cc22-dd33-44ee44ee44ee"
    }
    ```
3. サービス プリンシパルのポリシーを一覧表示します。

    ```http
    GET https://graph.microsoft.com/v1.0/servicePrincipals/00001111-aaaa-2222-bbbb-3333cccc4444/tokenLifetimePolicies
    ```
4. サービス プリンシパルからポリシーを削除します。

    ```http
    DELETE https://graph.microsoft.com/v1.0/servicePrincipals/00001111-aaaa-2222-bbbb-3333cccc4444/tokenLifetimePolicies/00aa00aa-bb11-cc22-dd33-44ee44ee44ee/$ref
    ```

### テナント内の既存のポリシーを表示する

組織で作成されたすべてのポリシーを表示するには、[Get-MgPolicyTokenLifetimePolicy](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.signins/get-mgpolicytokenlifetimepolicy) コマンドレットを実行します。 更新またはセッション トークンのプロパティ ( `MaxInactiveTime`、 `MaxAgeSingleFactor`、 `MaxAgeMultiFactor`など) を定義する結果には、受け入れなくなったレガシ設定が含まれます。 これらのプロパティは、2021 年 1 月 30 日に廃止されました。 混乱を避けるために、これらのポリシーを更新または削除することを検討してください。

1. 組織で作成されているすべてのポリシーを表示するには、`Get-MgPolicyTokenLifetimePolicy` を実行します。

    ```powershell
    Get-MgPolicyTokenLifetimePolicy
    ```
2. 指定した特定のポリシーにどのアプリがリンクされているかを確認するには、任意のポリシー ID を指定して [List appliesTo](https://learn.microsoft.com/ja-jp/graph/api/tokenlifetimepolicy-list-appliesto) を実行します。

    ```powershell
    GET https://graph.microsoft.com/v1.0/policies/tokenLifetimePolicies/4d2f137b-e8a9-46da-a5c3-cc85b2b840a4/appliesTo
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/consent-types-developer"} -->
## Microsoft ID プラットフォームにおけるアクセス許可の要求および同委に関する開発者向けガイド - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/consent-types-developer
- Service: identity-platform
- Article date: 2025-05-21
- Summary: 開発者が Microsoft ID プラットフォーム エンドポイントで同意を通じてアクセス許可を要求する方法について説明します。

Microsoft ID プラットフォームのアプリケーションは、必要なリソースまたは API にアクセスするために同意に依存します。 異なる種類の同意は、さまざまなアプリケーション シナリオに適しています。 アプリに同意するための最適なアプローチを選択することで、ユーザーと組織でアプリをより成功させることができます。

この記事では、さまざまな種類の同意と、同意を通じてアプリケーションのアクセス許可を要求する方法について説明します。

注

外部テナントのアプリケーションの場合、お客様はアクセス許可自体に同意できません。 管理者は、アプリケーションが自分の代わりにリソースにアクセスすることに同意する必要があります。 詳細については、「管理者の [同意を付与する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app#grant-admin-consent-external-tenants-only)」を参照してください。

### 静的なユーザーの同意

静的ユーザーの同意シナリオでは、Microsoft Entra 管理センターのアプリの構成で必要なすべてのアクセス許可を指定する必要があります。 ユーザー (または、必要に応じて管理者) がこのアプリに同意しない場合、Microsoft ID プラットフォームでは、その時点でユーザーに同意を求めるメッセージが表示されます。

静的なアクセス許可により、管理者は、組織内のすべてのユーザーの代理として同意することができます。

静的な同意と単一のアクセス許可リストに依存することで、コードは適切でシンプルに保たれますが、アプリが事前に必要とする可能性のあるすべてのアクセス許可を要求することも意味します。 この設定により、ユーザーと管理者がアプリのアクセス要求を承認できない可能性があります。

### 増分および動的なユーザーの同意

Microsoft ID プラットフォーム エンドポイントでは、Microsoft Entra 管理センターのアプリケーション登録情報で定義されている静的アクセス許可を無視できます。 代わりに、アプリケーションのコードからアクセス許可を動的に要求できます。 まず、最小限のアクセス許可セットを事前に要求し、顧客がより多くのアプリケーション機能を使用するように時間をかけて他のユーザーに要求することができます。 これを行うには、`scope`するときに  パラメーターにスコープを含めることで、アプリケーションが必要とするスコープをいつでも指定できます。アプリケーション登録情報で事前に定義する必要はありません。

ユーザーが要求のどのスコープにも同意していない場合は、その要求内のすべてのアクセス許可に対して同意を求めるプロンプトが表示されます。 これらは、そのアプリに対して既に付与されている他のアクセス許可 (つまり増分) に加えて付与されます。 増分同意は、委任されたアクセス許可にのみ適用され、アプリケーションのアクセス許可には適用されません。

`scope` パラメーターを使用してアプリケーションがアクセス許可を動的に要求できるようにすると、開発者はユーザーのエクスペリエンスを完全に制御できます。 同意操作を初期段階に組み込み、1 回の初期承認要求ですべてのアクセス許可を求めることができます。 アプリケーションで多数のアクセス許可が必要な場合は、時間の経過と同時にアプリケーションの特定の機能を使用しようとするときに、ユーザーからそれらのアクセス許可を段階的に収集できます。

重要

動的な同意は便利な場合もありますが、管理者の同意を必要とするアクセス許可の場合、顕著な問題が生じます。 ポータルの **[アプリの登録]** および **[エンタープライズ アプリケーション]** ブレードにおける管理者の同意のエクスペリエンスでは、同意の時点でこれらの動的アクセス許可が認識されていません。 開発者は、ポータルでアプリケーションに必要なすべての管理者特権アクセス許可を一覧表示することをお勧めします。

これにより、テナント管理者が、ポータルで一度にすべてのユーザーを代表して同意できます。 ユーザーは、サインイン時にこれらのアクセス許可に対する同意エクスペリエンスを実行する必要が生じません。 代わりに、これらのアクセス許可に動的な同意を使用します。 管理者の同意を付与するには、個々の管理者がアプリにサインインし、適切なアクセス許可の同意プロンプトをトリガーし、同意ダイアログで **組織全体の同意** を選択します。

### 個々のユーザーの同意を要求する

[OpenID Connect または OAuth 2.0](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols) 承認要求では、アプリケーションは `scope` クエリ パラメーターを使用して、必要なアクセス許可を要求できます。 たとえば、ユーザーがアプリにサインインすると、アプリケーションは次の例のような要求を送信します。 (改行は読みやすくするために追加されます)。

```HTTP
GET https://login.microsoftonline.com/common/oauth2/v2.0/authorize?
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&response_type=code
&redirect_uri=http%3A%2F%2Flocalhost%2Fmyapp%2F
&response_mode=query
&scope=
https%3A%2F%2Fgraph.microsoft.com%2Fcalendars.read%20
https%3A%2F%2Fgraph.microsoft.com%2Fmail.send
&state=12345
```

`scope` パラメーターは、アプリケーションが要求している委任されたアクセス許可のスペース区切りの一覧です。 各アクセス許可は、リソースの識別子 (アプリケーション ID URI) にアクセス許可の値を追加することによって示されます。 要求の例では、アプリケーションには、ユーザーの予定表を読み取り、ユーザーとしてメールを送信するためのアクセス許可が必要です。

サインイン後、Microsoft ID プラットフォームは既存のユーザーの同意を確認します。 ユーザーが要求されたアクセス許可を承認せず、管理者も承認しない場合、プラットフォームはユーザーに同意を求めます。

次の例では、`offline_access` ("アクセス権を与えるデータへのアクセスを管理する") アクセス許可と `User.Read` ("サインインとプロファイルの読み取り") アクセス許可が、アプリケーションへの初期同意に自動的に組み込まれます。 これらのアクセス許可は、適切なアプリケーション機能のために必要です。

`offline_access`アクセス許可は、ネイティブ アプリと Web アプリにとって重要な更新トークンへのアクセス権をアプリケーションに付与します。 `User.Read`アクセス許可は、`sub`要求へのアクセスを許可します。 これにより、クライアントまたはアプリケーションは、時間の経過と同時にユーザーを正しく識別し、基本的なユーザー情報にアクセスできます。

[Image: 職場アカウントの同意を示すスクリーンショットの例。]

ユーザーがアクセス許可要求を承認すると、同意が記録されます。 ユーザーが後でアプリケーションにサインインするときに、もう一度同意する必要はありません。

### 管理者の同意を通じてテナント全体の同意を要求する

テナント全体の同意を要求するには、管理者の同意が必要です。 組織に代わって行われる管理者の同意には、アプリに登録されている静的アクセス許可が必要です。 組織全体に代わって管理者が同意する必要がある場合は、Microsoft Entra アプリ登録ポータルでこれらのアクセス許可を設定します。

#### 委任されたアクセス許可に対する管理者の同意

アプリが [管理者の同意を必要とする委任されたアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc#admin-restricted-permissions) を要求すると、ユーザーに "同意が承認されていません" というエラーが表示され、管理者にアクセスを求める必要があります。 管理者がテナント全体の同意を付与すると、同意が取り消されるか、新しいアクセス許可が追加されない限り、ユーザーに再びプロンプトが表示されることはありません。

同じアプリケーションを使用している管理者には、管理者の同意プロンプトが表示されます。 管理者の同意プロンプトには、テナント全体のユーザーに代わって、要求されたデータへのアクセス権をアプリケーションに付与できるチェック ボックスが表示されます。 ユーザーと管理者の同意エクスペリエンスの詳細については、「アプリケーションの [同意エクスペリエンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/application-consent-experience)」を参照してください。

管理者の同意を必要とする Microsoft Graph の委任されたアクセス許可の例を次に示します。

- User.Read.All を使用したすべてのユーザーの完全なプロファイルの読み取り
- Directory.ReadWrite.All を使用した組織のディレクトリへのデータの書き込み
- Groups.Read.All を使用した組織のディレクトリ内の全グループの読み取り

Microsoft Graph のアクセス許可の完全な一覧を表示するには、「[Microsoft Graph のアクセス許可リファレンス](https://learn.microsoft.com/ja-jp/graph/permissions-reference)を参照してください。

管理者の同意を必要とするように、独自のリソースに対するアクセス許可を構成することもできます。 管理者の同意を必要とするスコープを追加する方法の詳細については、「管理者の同意 [を必要とするスコープを追加する」](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-expose-web-apis#add-a-scope-requiring-admin-consent)を参照してください。

一部の組織では、テナントの既定のユーザーの同意ポリシーが変更される場合があります。 アプリケーションがアクセス許可へのアクセスを要求すると、これらのポリシーに対して評価されます。 ユーザーは、既定で必要でない場合でも、管理者の同意を要求する必要がある場合があります。 管理者がアプリケーションの同意ポリシーを管理する方法については、「アプリの [同意ポリシーの管理](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/manage-app-consent-policies)」を参照してください。

注

Microsoft ID プラットフォームの承認、トークン、または同意要求で、`scope` パラメーターのリソース識別子を省略すると、既定で Microsoft Graph が使用されます。 たとえば、`scope=User.Read` は `https://graph.microsoft.com/User.Read` として処理されます。

#### アプリケーションのアクセス許可に対する管理者の同意

アプリケーションのアクセス許可には、常に管理者の同意が必要です。 アプリケーションのアクセス許可にはユーザー コンテキストがなく、特定のユーザーに代わって同意付与が行われることはありません。 代わりに、クライアント アプリケーションはアクセス許可を "直接" 付与されます。 これらの種類のアクセス許可は、バックグラウンドで実行されるデーモン サービスと他の非対話型アプリケーションでのみ使用されます。 管理者は、事前にアクセス許可を構成し、Microsoft Entra 管理センターを通じて [管理者の同意を付与](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/grant-admin-consent) する必要があります。

#### マルチテナント アプリケーションに対する管理者の同意

アクセス許可を要求しているアプリケーションがマルチテナント アプリケーションの場合、そのアプリケーション登録は作成されたテナントにのみ存在するため、ローカル テナントでアクセス許可を構成することはできません。 アプリケーションが管理者の同意を必要とするアクセス許可を要求する場合、管理者はユーザーの代わりに同意する必要があります。 これらのアクセス許可に同意するには、管理者がアプリケーション自体にサインインする必要があるため、管理者の同意サインイン エクスペリエンスがトリガーされます。 マルチテナント アプリケーションの管理者の同意エクスペリエンスを設定する方法については、「[マルチテナント ログインを有効にする](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-convert-app-to-be-multi-tenant#understand-user-and-admin-consent-and-make-appropriate-code-changes) を参照してください

管理者は、次のオプションを使用して、アプリケーションの同意を付与できます。

#### 推奨:ユーザーをアプリにサインインさせる

通常、管理者の同意を必要とするアプリケーションをビルドする場合、アプリケーションには、管理者がアプリのアクセス許可を承認できるページまたはビューが必要です。 このページは次のようになります。

- アプリのサインアップ フローの一部。
- アプリの設定の一部。
- 専用の "接続" フロー。

多くの場合、ユーザーが職場の Microsoft アカウントまたは学校の Microsoft アカウントでサインインした後にのみ、アプリケーションで "接続" ビューが表示されます。

アプリにユーザーをサインインさせると、必要なアクセス許可の承認を求める前に、管理者が属する組織を特定できます。 この手順は厳密には必要ではありませんが、組織のユーザーにとってより直感的なエクスペリエンスを作成するのに役立ちます。

ユーザーにサインインするには、Microsoft ID プラットフォーム プロトコルのチュートリアル に従います。

#### Microsoft Entra アプリ登録ポータルでアクセス許可を要求する

Microsoft Entra アプリ登録ポータルでは、委任されたアクセス許可とアプリケーションのアクセス許可の両方を含め、アプリケーションで必要なアクセス許可を一覧表示できます。 このセットアップでは、 `.default` スコープと Microsoft Entra 管理センターの [ **管理者の同意の付与]** オプションを使用できます。

一般に、アクセス許可は特定のアプリケーションに対して静的に定義する必要があります。 これらは、アプリケーションが動的または増分的に要求するアクセス許可のスーパーセットであることが必要です。

注

アプリケーションのアクセス許可は、[`.default`](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc#the-default-scope) を使用してのみ要求できます。 そのため、アプリケーションにアプリケーションのアクセス許可が必要な場合は、Microsoft Entra アプリ登録ポータルに表示されていることを確認します。

アプリケーションに対して静的に要求されたアクセス許可の一覧を構成するには:

1. [クラウド アプリケーション管理者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)にサインインします。
2. **Entra ID**&gt;**アプリケーションの登録**&gt;**すべてのアプリケーション**に移動します。
3. アプリケーションを選択するか、まだ作成していない場合は [アプリを作成](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) します。
4. アプリケーションの **[概要**] ページで、[**管理**] で [**API のアクセス許可**] を選択&gt;**アクセス許可を追加します**。
5. 使用可能な API の一覧から **Microsoft Graph** を選択します。 次に、アプリケーションに必要なアクセス許可を追加します。
6. **[アクセス許可の追加]** を選択します。

#### 成功応答

管理者がアプリのアクセス許可を承認した場合、成功した応答は次のようになります。

```HTTP
GET http://localhost/myapp/permissions?tenant=aaaabbbb-0000-cccc-1111-dddd2222eeee&state=state=12345&admin_consent=True
```

| パラメーター | 説明 |
| --- | --- |
| `tenant` | アプリケーションに要求されたアクセス許可を GUID 形式で付与したディレクトリ テナント。 |
| `state` | 要求に含まれ、トークンの応答で返される値。 任意のコンテンツの文字列を指定することができます。 状態は、認証要求が発生する前のアプリケーション内のユーザーの状態 (ページやビューなど) に関する情報をエンコードするために使用されます。 |
| `admin_consent` | は、`True` に設定した場合のみ有効になります。 |

管理者の同意エンドポイントから成功応答を受信した後で、アプリケーションは要求したアクセス許可を付与されます。 次に、必要なリソースのトークンを要求できます。

##### エラー応答

管理者がアプリのアクセス許可を承認しない場合、失敗した応答は次のようになります。

```HTTP
GET http://localhost/myapp/permissions?error=permission_denied&error_description=The+admin+canceled+the+request
```

| パラメーター | 説明 |
| --- | --- |
| `error` | 発生するエラーの種類を分類するために使用できるエラー コード文字列。 また、エラーに対応するためにも使用できます。 |
| `error_description` | 開発者がエラーの根本原因を特定するのに役立つ特定のエラー メッセージ。 |

### 同意後のアクセス許可の使用

ユーザーがアプリのアクセス許可に同意すると、アプリケーションは、一部の容量でリソースにアクセスするためのアプリのアクセス許可を表すアクセス トークンを取得できます。 アクセス トークンは、1 つのリソースにのみ使用できます。 ただし、アクセス トークンの内部には、そのリソースに関してアプリケーションに付与されたすべてのアクセス許可がエンコードされます。 アクセス トークンを取得するために、アプリケーションは次のように Microsoft ID プラットフォーム トークン エンドポイントに要求を行うことができます。

```HTTP
POST common/oauth2/v2.0/token HTTP/1.1
Host: https://login.microsoftonline.com
Content-Type: application/json

{
    "grant_type": "authorization_code",
    "client_id": "00001111-aaaa-2222-bbbb-3333cccc4444",
    "scope": "https://microsoft.graph.com/Mail.Read https://microsoft.graph.com/mail.send",
    "code": "AwABAAAAvPM1KaPlrEqdFSBzjqfTGBCmLdgfSTLEMPGYuNHSUYBrq...",
    "redirect_uri": "https://localhost/myapp",
    "client_secret": "A1bC2dE3f..."  // NOTE: Only required for web apps
}
```

結果のアクセス トークンは、リソースへの HTTP 要求で使用できます。 これは、アプリケーションが特定のタスクを実行するための適切なアクセス許可を持っていることをリソースに確実に示します。

OAuth 2.0 プロトコルとアクセス トークンを取得する方法の詳細については、 [Microsoft ID プラットフォーム エンドポイント プロトコルリファレンスを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/content-security-policy"} -->
## Microsoft Entra ID でのコンテンツ セキュリティ ポリシー (CSP) ロールアウト - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/content-security-policy
- Service: identity-platform
- Article date: 2025-11-13
- Summary: Microsoft Entra ID が CSP ヘッダーを適用してクロスサイト スクリプティング (XSS) 攻撃からサインイン ページを保護する方法と、段階的なロールアウトに備える方法について説明します。

コンテンツ セキュリティ ポリシー (CSP) は、信頼されたスクリプトとリソースの読み込みのみを許可するブラウザー セキュリティ ヘッダーです。 Microsoft Entra ID は、外部ソースからの未承認のスクリプトをブロックし、クロスサイト スクリプティング (XSS) などのスクリプトインジェクション攻撃による脆弱性のリスクを軽減するためのプロアクティブな手段として、サインイン ページに CSP を適用します。

Important

**CSP の適用は、2026 年 10 月中旬から後半にグローバルに開始されます。**`login.microsoftonline.com`でのブラウザー ベースのサインインにのみ適用されます。 カスタム ドメインと MSAL/API フローを使用している Microsoft Entra 外部 ID のお客様は **影響を受けません**。

Microsoft では、Microsoft Entra サインイン エクスペリエンスにコードを挿入するブラウザー拡張機能やツールを使用しないことをお勧めします。 このアドバイスに従えば、エクスペリエンスは変更されず、それ以上のアクションは必要ありません。

Microsoft Entra サインイン ページにコードを挿入するツールまたはブラウザー拡張機能を使用する場合は、この変更がリリースされる前にコードを挿入しない別のツールに切り替えます。

CSP 強制の準備の詳細については、「CSP 強制 の準備方法」を参照してください。

### スクリプトまたはコード挿入のリスク

スクリプトまたはコード挿入は、悪意のあるスクリプトが承認なしでユーザーのブラウザーで実行されるときに発生します。 この脆弱性は、次の原因となる可能性があります。

- **データの盗難**: 攻撃者は資格情報やトークンなどの機密情報を盗むことができます。
- **セッション ハイジャック**: 挿入されたスクリプトは、アクティブなセッションを制御できます。
- **マルウェアの配信**: 悪意のあるコードは、ユーザー デバイスに有害なソフトウェアをインストールする可能性があります。
- **信頼の喪失**: サインイン ページが侵害されると、ユーザーの信頼とブランドの評判が損なわれます。

XSS は、最も一般的なインジェクション攻撃の 1 つです。 これにより、攻撃者はユーザーのブラウザーで悪意のあるスクリプトを実行し、資格情報の盗用、セッションのハイジャック、機密データの侵害を行うことができます。

CSP は、ブラウザーで実行できるスクリプトを制限することで、これらの攻撃を防ぐことができます。 CSP を適用することで、Microsoft Entra ID では、信頼された Microsoft ドメインのスクリプトのみを認証中に実行できます。

### CSP は多層防御です

CSP は、XSS などのスクリプトインジェクション攻撃に対する重要な防御層を追加します。 現在、Microsoft Entra と最新のブラウザーでは、悪意のあるスクリプトが防御の第一層として Web サイトに挿入されるのを防ぐためのメカニズムが既に実装されています。 ただし、ユーザーがインストールした悪意のあるブラウザー拡張機能やゼロデイ脆弱性などのメカニズムにもかかわらず、スクリプトを挿入できる場合、CSP はそのスクリプトの実行を妨げるものです。 CSP は、信頼されたスクリプトの nonce と origin のみを許可リストし、既定で他のすべてをブロックすることでこれを実現します。 この多層防御アプローチにより、既存のセキュリティ対策が強化されます。

### CSP 施行範囲と主要な詳細

CSP の適用により、信頼された Microsoft ドメインからのスクリプトの実行のみを許可することで、Microsoft Entra サインイン エクスペリエンスのセキュリティがさらに強化されます。 これにより、承認されていない外部スクリプトの挿入の機会が最小限に抑えられます。 この分析では、ほとんどの違反は、外部のブラウザー拡張機能またはサード パーティ製ツールにリンクされた挿入されたスクリプトに起因することを示しています。

CSP の適用のスコープと主要な詳細について知る必要がある内容を次に示します。

- **ヘッダーの適用スコープ**: CSP の適用は、 `login.microsoftonline.com`でのブラウザー ベースのサインイン エクスペリエンスにのみ適用されます。 その他のドメインと非ブラウザー認証フローは影響を受けません。
- **Microsoft Authentication Library (MSAL) と API 認証**: Microsoft Entra セキュリティ トークン サービス (STS) API と対話する MSAL ベースの認証フローは、ブラウザーのサインイン URL に制限されているため、影響を受けません。
- **Microsoft Entra 外部 ID とカスタム ドメイン**: サインインにカスタム ドメインまたは CIAM ドメインを使用している外部 ID のお客様には影響はありません。

### CSP 違反を含む Microsoft 以外のツール

一部のサード パーティ製ツールでは、サインイン ページにスクリプトが挿入され、CSP 違反が発生する可能性があります。 `login.microsoftonline.com`に CSP が適用されると、これらのスクリプトの実行がブロックされます。 ユーザーは引き続き正常にサインインできますが、これにより、特定のサインインまたは監視ワークフローが中断される可能性があります。

挿入されたスクリプトに依存するツールを使用しているお客様は、ベンダーと直接協力して、CSP 要件に準拠する修正プログラムを特定して実装する必要があります。

### CSP の適用を準備する方法

早い段階でサインイン エクスペリエンスを確認します。 Microsoft Entra サインイン ページにスクリプトを挿入するブラウザー拡張機能とツールを削除または移行します。 組織がこのようなツールに依存している場合は、ロールアウトの前にベンダーと協力して準拠した代替手段を採用してください。

事前にサインイン フローをテストして、違反を特定して解決し、中断を最小限に抑え、ユーザーのエクスペリエンスをシームレスに保ちます。 テナントでの正確な効果を特定するには、次の手順に従います。

- **手順 1**: 開発コンソールを開いた状態でサインイン フローを実行し、違反を特定します。
- **手順 2**: 赤で表示された違反に関する情報を確認します。 特定のチームまたはユーザーが違反を引き起こした場合は、そのフローにのみ表示されます。 精度を確保するには、組織内のさまざまなサインイン シナリオを十分に評価します。 違反の例を次に示します。

    [Image: CSP 違反の例を示すスクリーンショット。]

この CSP の更新により、承認されていないスクリプトをブロックすることで保護レイヤーが追加され、進化するセキュリティ上の脅威から組織をさらに保護できます。 スムーズなロールアウトを確実に行うために、事前にサインイン フローを徹底的にテストします。 これにより、問題を早期にキャッチして対処できるため、ユーザーは保護され続け、サインイン エクスペリエンスはシームレスに維持されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/custom-claims-provider-overview"} -->
## カスタム クレーム プロバイダーの概要 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-claims-provider-overview
- Service: identity-platform
- Article date: 2025-09-16
- Summary: カスタム認証拡張機能フレームワークの一部であるカスタム クレーム プロバイダーについて説明する概念記事。

この記事では、Microsoft Entra カスタム クレーム プロバイダーの概要について説明します。

ユーザーがアプリケーションに対して認証を行うときは、カスタム クレーム プロバイダーを使用してトークンに要求を追加できます。 カスタム クレーム プロバイダーは、外部システムから要求をフェッチするために、外部 REST API を呼び出すカスタム認証拡張機能で構成されています。 カスタム クレーム プロバイダーは、ディレクトリ内の 1 つまたは複数のアプリケーションに割り当てることができます。

ユーザーに関するキー データは、多くの場合、Microsoft Entra ID の外部システムに格納されます。 たとえば、セカンダリ メール、課金レベル、機密情報などです。 一部のアプリケーションでは、アプリケーションが設計どおりに機能するために、これらの属性に依存する場合があります。 たとえば、アプリケーションでは、トークン内のクレームに基づいて特定の機能へのアクセスをブロックできます。

次のビデオでは、Microsoft Entra カスタム認証拡張機能とカスタム クレーム プロバイダーの素晴らしい概要を紹介します:

次のシナリオでは、カスタム クレーム プロバイダーを使用します。

- **レガシ システムの移行** - ユーザーに関する情報を保持する Active Directory フェデレーション サービス (AD FS) (AD FS) やデータ ストア (LDAP ディレクトリなど) などのレガシ ID システムがある場合があります。 これらのアプリケーションを移行する必要がありますが、ID データを Microsoft Entra ID に完全に移行することはできません。 アプリはトークンに関する特定の情報に依存する可能性があり、再設計することはできません。
- **ディレクトリに同期できない他のデータ ストアとの統合** - サードパーティのシステムや、ユーザー データを格納する独自のシステムがある可能性があります。 この情報は、[同期](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/what-is-cloud-sync)または直接移行によって Microsoft Entra ディレクトリに統合するのが理想的です。 しかし、それは必ずしも実現可能ではありません。 この制限は、データ所在地、規制、またはその他の要件が原因である可能性があります。

注

カスタム クレーム プロバイダーが、カスタム クレームをトークンに追加するための唯一の方法というわけではありません。 [エンタープライズ アプリケーション用の JSON Web トークン (JWT) で発行されるクレームをカスタマイズ](https://learn.microsoft.com/ja-jp/entra/identity-platform/jwt-claims-customization)することもできます。

### トークン発行開始イベント リスナー

イベント リスナーは、イベントの発生を待機するプロシージャです。 カスタム認証拡張機能では、**トークン発行開始**イベント リスナーを使用します。 イベントは、トークンがアプリケーションに発行されるときにトリガーされます。 イベントがトリガーされると、外部システムから属性をフェッチするためにカスタム拡張機能 REST API が呼び出されます。

カスタム クレーム プロバイダーを設定するには、[トークン発行開始イベントを使用して REST API を作成](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-setup)してから、[トークン発行イベント用にカスタム クレーム プロバイダーを構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-configuration)必要があります。

### .NET 用 Azure Functions クライアント ライブラリの認証イベント トリガー

Azure Functions の認証イベント トリガーを使用すると、Microsoft Entra ID 認証イベントを処理するカスタム拡張機能を実装できます。 認証イベント トリガーは、認証イベントの受信 HTTP 要求に対するすべてのバックエンド処理を処理します。

- API 呼び出しをセキュリティで保護するためのトークン検証
- オブジェクトモデル、型指定、IDE IntelliSense
- API 要求スキーマと応答スキーマの受信と送信の検証
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/custom-claims-provider-reference"} -->
## カスタム クレーム プロバイダー リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-claims-provider-reference
- Service: identity-platform
- Article date: 2025-05-25
- Summary: カスタム クレーム プロバイダーのリファレンス ドキュメント

このハウツー ガイドでは、カスタム要求プロバイダー イベントの REST API スキーマと要求マッピング ポリシー構造について説明します。

### トークン発行開始イベント

カスタム クレーム プロバイダー トークン発行イベントを使用すると、外部システムからの情報を使用してアプリケーション トークンを強化またはカスタマイズできます。 この情報は、Microsoft Entra ディレクトリのユーザー プロファイルの一部として格納することができません。

#### コンポーネントの概要

カスタム拡張機能をアプリケーションと設定し統合するには、複数のコンポーネントを接続する必要があります。 次の図は、構成ポイントと、カスタム拡張機能を実装するために作成されたリレーションシップの概要を示しています。

[Image: カスタム クレーム プロバイダーを設定して統合するために Microsoft Entra ID で構成するコンポーネントを示すスクリーンショット。]

- **REST API エンドポイント**を一般公開する必要があります。 この図では、Azure 関数で表されています。 REST API はカスタム要求を生成し、カスタム拡張機能に返します。 これは、Microsoft Entraアプリケーションの登録に関連付けられています。
- API に接続するように構成されている Microsoft Entra ID で**カスタム拡張機能**を構成する必要があります。
- カスタマイズされたトークンを受け取る**アプリケーション**が必要です。 たとえば、トークンのデコードされた内容を表示する https://jwt.ms Microsoft 所有の Web アプリケーション。
- https://jwt.ms などのアプリケーションは、**アプリ登録**を使用して Microsoft Entra ID に登録する必要があります。
- アプリケーションとカスタム拡張機能間に関連付けを作成する必要があります。
- 必要に応じて、認証プロバイダーを使用して Azure 関数をセキュリティで保護できます。この記事では、Microsoft Entra ID を使用します。

#### REST API

REST API エンドポイントは、ダウンストリーム サービスとのインターフェイスを担当します。 たとえば、データベース、他の REST API、LDAP ディレクトリ、またはトークン構成に追加する属性を含む他のストアなどです。

REST API からは、属性を含む Microsoft Entra ID に HTTP 応答が返されます。 REST API によって返される属性は、トークンに自動的に追加されません。 代わりに、任意の属性をトークンに含めるために、アプリケーションの要求マッピング ポリシーを構成する必要があります。 Microsoft Entra ID では、クレーム マッピング ポリシーにより、特定のアプリケーションに対して発行されたトークンに出力されるクレームが変更されます。

#### REST API への要求

トークン発行開始イベント用の独自の REST API を開発するには、次の REST API データ コントラクトを使用します。 スキーマは、要求ハンドラーと応答ハンドラーを設計するコントラクトを表します。

Microsoft Entra ID のカスタム拡張機能では、JSON ペイロードを使用して REST API に HTTP 呼び出しを行います。 JSON ペイロードには、ユーザー プロファイル データ、認証コンテキスト属性、およびユーザーがサインインするアプリケーションに関する情報が含まれています。 次の JSON の `id` 値は、Microsoft Entra 認証イベント サービスを表す Microsoft アプリケーションです。 JSON 属性は、API によって追加のロジックを実行するために使用できます。

次の HTTP 要求は、Microsoft Entra が REST API を呼び出す方法を示しています。 この HTTP 要求は、Microsoft Entra からの要求をシミュレートすることで、REST API をデバッグするために使用できます。

```http
POST https://your-api.com/endpoint

Content-Type: application/json

[Request payload]
```

次の JSON ドキュメントでは、要求ペイロードの例を示します。

```json
{
    "type": "microsoft.graph.authenticationEvent.tokenIssuanceStart",
    "source": "/tenants/<Your tenant GUID>/applications/<Your Test Application App Id>",
    "data": {
        "@odata.type": "microsoft.graph.onTokenIssuanceStartCalloutData",
        "tenantId": "<Your tenant GUID>",
        "authenticationEventListenerId": "<GUID>",
        "customAuthenticationExtensionId": "<Your custom extension ID>",
        "authenticationContext": {
            "correlationId": "<GUID>",
            "client": {
                "ip": "30.51.176.110",
                "locale": "en-us",
                "market": "en-us"
            },
            "protocol": "OAUTH2.0",
            "clientServicePrincipal": {
                "id": "<Your Test Applications servicePrincipal objectId>",
                "appId": "<Your Test Application App Id>",
                "appDisplayName": "My Test application",
                "displayName": "My Test application"
            },
            "resourceServicePrincipal": {
                "id": "<Your Test Applications servicePrincipal objectId>",
                "appId": "<Your Test Application App Id>",
                "appDisplayName": "My Test application",
                "displayName": "My Test application"
            },
            "user": {
                "companyName": "Casey Jensen",
                "createdDateTime": "2016-03-01T15:23:40Z",
                "displayName": "Casey Jensen",
                "givenName": "Casey",
                "id": "90847c2a-e29d-4d2f-9f54-c5b4d3f26471", 
                "mail": "casey@contoso.com",
                "onPremisesSamAccountName": "caseyjensen",
                "onPremisesSecurityIdentifier": "<Enter Security Identifier>",
                "onPremisesUserPrincipalName": "Casey Jensen",
                "preferredLanguage": "en-us",
                "surname": "Jensen",
                "userPrincipalName": "casey@contoso.com",
                "userType": "Member"
            }
        }
    }
}
```

Fabrikam 組織の B2B ユーザーが Contoso の組織に対して認証を行うと、REST API に送信される要求ペイロードには、以下の形式の `user` 要素が含まれています。

```json
"user": {
    "companyName": "Fabrikam",
    "createdDateTime": "2022-07-15T00:00:00Z",
    "displayName": "John Wright",
    "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
    "mail": "johnwright@fabrikam.com",
    "preferredDataLocation": "EUR",
    "userPrincipalName": "johnwright_fabrikam.com#EXT#@contoso.onmicrosoft.com",
    "userType": "Guest"
}
```

#### REST API からの応答

Microsoft Entra ID は、次の HTTP で REST API 応答を受け取ります。

```http
HTTP/1.1 200 OK

Content-Type: application/json

[JSON document]
```

HTTP 応答で、次の JSON ドキュメントを指定します。ここで、要求 `DateOfBirth` と `CustomRoles` が Microsoft Entra に返されます。

```json
{
    "data": {
        "@odata.type": "microsoft.graph.onTokenIssuanceStartResponseData",
        "actions": [
            {
                "@odata.type": "microsoft.graph.tokenIssuanceStart.provideClaimsForToken",
                "claims": {
                    "DateOfBirth": "01/01/2000",
                    "CustomRoles": [
                        "Writer",
                        "Editor"
                    ]
                }
            }
        ]
    }
}
```

追加の要求を返す必要がない場合は、空の `claims` オブジェクトを指定します。

```json
{
    "data": {
        "@odata.type": "microsoft.graph.onTokenIssuanceStartResponseData",
        "actions": [
            {
                "@odata.type": "microsoft.graph.tokenIssuanceStart.provideClaimsForToken",
                "claims": {
                }
            }
        ]
    }
}
```

#### サポートされるデータ型

次の表は、トークン発行開始イベントでカスタム クレーム プロバイダーによってサポートされるデータ型を示しています。

| データ型 | サポートされています |
| --- | --- |
| 糸 | 正しい |
| 文字列配列 | 正しい |
| ブール値 | いいえ |
| JSON | いいえ |

#### 要求サイズの制限

要求プロバイダーが返すことができる最大要求サイズは、3 KB に制限されています。 これは、REST API によって返されるすべてのキーと値のペアの合計です。

#### 要求のマッピング ポリシー

Microsoft Entra ID では、クレーム マッピング ポリシーにより、特定のアプリケーションに対して発行されたトークンに出力されるクレームが変更されます。 これには、カスタム クレーム プロバイダーからの要求と、トークンへの発行が含まれます。

```json
{
    "ClaimsMappingPolicy": {
        "Version": 1,
        "IncludeBasicClaimSet": "true",
        "ClaimsSchema": [{
            "Source": "CustomClaimsProvider",
            "ID": "dateOfBirth",
            "JwtClaimType": "birthdate"
        },
        {
            "Source": "CustomClaimsProvider",
            "ID": "customRoles",
            "JwtClaimType": "my_roles"
        },
        {
            "Source": "CustomClaimsProvider",
            "ID": "correlationId",
            "JwtClaimType": "correlation_Id"
        },
        {
            "Source": "CustomClaimsProvider",
            "ID": "apiVersion",
            "JwtClaimType": "apiVersion"
        },
        {
            "Value": "tokenaug_V2",
            "JwtClaimType": "policy_version"
        }]
    }
}
```

`ClaimsSchema` 要素には、次の属性にマップされる要求の一覧が含まれています。

- **ソース**は属性のソースである `CustomClaimsProvider` を表します。 最後の要素には、テスト目的でポリシー バージョンの固定値が含まれていることに注意してください。 したがって、`source` 属性は省略されます。
- **ID** は、作成した Azure 関数から返される要求の名前です。

    重要

    ID 属性の値では大文字と小文字が区別されます。 要求名は、Azure 関数から返されたとおりに入力してください。
- **JwtClaimType** は、OpenID Connect アプリ用に出力されたトークン内の要求の省略可能な名前です。 これにより、JWT トークンで返される別の名前を指定できます。 たとえば、API 応答の `ID` 値が `dateOfBirth` の場合、トークンで `birthdate` として出力できます。

クレーム マッピング ポリシーを作成したら、次の手順で Microsoft Entra テナントにアップロードします。 テナントで次の [claimsMappingPolicy](https://learn.microsoft.com/ja-jp/graph/api/claimsmappingpolicy-post-claimsmappingpolicies) Graph API を使用します。

重要

**定義**要素は、単一の文字列値を持つ配列である必要があります。 文字列は、要求マッピング ポリシーの文字列化およびエスケープされたバージョンである必要があります。 https://jsontostring.com/ などのツールを使用して、要求マッピング ポリシーを文字列化できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/custom-extension-attribute-collection"} -->
## 属性コレクションの開始および送信イベントのカスタム認証拡張機能を作成する (プレビュー) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-attribute-collection
- Service: identity-platform
- Article date: 2025-09-16
- Summary: Microsoft Entraカスタム認証拡張機能 REST API を開発して登録する方法について説明します。 カスタム認証拡張機能を使用すると、属性コレクションにロジックを追加できます。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事では、顧客のMicrosoft Entra External IDでのユーザー サインアップ エクスペリエンスを拡張する方法について説明します。 顧客サインアップ ユーザー フローでは、イベント リスナーを使用して、属性コレクションの前かつ属性の送信時に、属性コレクション プロセスを拡張できます。

- **OnAttributeCollectionStart** イベントは、属性コレクション ページがレンダリングされる前に、属性コレクション ステップの開始時に発生します。 値の事前入力やブロック エラーの表示などのアクションを追加できます。
- **OnAttributeCollectionSubmit** イベントは、ユーザーが属性を入力して送信した後に発生します。 ユーザーのエントリを検証したり変更したりするアクションを追加できます。

属性コレクションの開始イベントと送信イベントのカスタム認証拡張機能を作成するだけでなく、イベントごとに実行するワークフロー アクションを定義する REST API を作成する必要があります。 任意のプログラミング言語、フレームワーク、ホスティング環境を使用して、REST API を作成およびホストできます。 この記事では、C# Azure関数の使用を簡単に開始する方法について説明します。 Azure Functionsでは、最初に仮想マシン (VM) を作成したり、Web アプリケーションを発行したりする必要なく、サーバーレス環境でコードを実行できます。

### 前提条件

- Azure Functionsを含むAzure サービスを使用するには、Azure サブスクリプションが必要です。 既存のAzure アカウントがない場合は、無料試用版にサインアップするか、Visual Studioサブスクリプション特典を使用して、アカウントを作成<>。
- [サインアップとサインインのユーザー フロー](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)。

### 手順 1: カスタム認証拡張機能 REST API を作成する (Azure関数アプリ)

この手順では、Azure Functionsを使用して HTTP トリガー関数 API を作成します。 関数 API は、ユーザー フローのビジネス ロジックのソースです。 トリガー関数を作成した後、それを次のいずれかのイベント用に構成できます。

- 属性収集開始時
- OnAttributeCollectionSubmit

1. 管理者アカウントで [Azure portal](https://portal.azure.com) にサインインします。
2. Azure ポータル メニューまたは **Home** ページで、**リソースの作成**を選択します。
3. **関数アプリ**を検索して選択し、[**作成**] を選択します。
4. [ **基本** ] ページで、次の表に示すように関数アプリの設定を使用します。

    | 設定 | 提案された値 | 説明 |
    | --- | --- | --- |
    | **Subscription** | あなたのサブスクリプション | 新しい関数アプリを作成するサブスクリプション。 |
    | **リソース グループ ** | *myResourceGroup* | 関数アプリを作成する、既存のリソース グループを選ぶか、新しいリソース グループの名前を選びます。 |
    | **関数アプリ名** | グローバルに一意の名前 | 新しい関数アプリを識別する名前。 有効な文字は、`a-z` (大文字と小文字の区別をしない)、`0-9`、および `-`です。 |
    | **公開** | Code | コード ファイルまたは Docker コンテナーの発行オプション。 このチュートリアルでは、[ **コード**] を選択します。 |
    | **ランタイム スタック** | .NET | 好みのプログラミング言語。 このチュートリアルでは、**.NET** を選択します。 |
    | **バージョン** | 6 (LTS) 分離 (プロセス外) | .NET ランタイムのバージョン。 分離 (アウトプロセス) とは、サポートされているホスティング モデルを使用して関数を作成して実行できることを意味します。 |
    | **リージョン** | 優先リージョン | 自分の近く、または関数がアクセスできる他のサービスの近くの[リージョン](https://azure.microsoft.com/regions/)を選択します。 |
    | **オペレーティング システム** | Windows | オペレーティング システムは、ランタイム スタックの選択に基づいて、事前に自動的に選択されます。 |
    | **プランの種類** | "従量課金 (サーバーレス)" | Function App にどのようにリソースが割り当てられるかを定義するホスティング プラン。 |
5. [ **確認と作成** ] を選択してアプリ構成の選択を確認し、[ **作成**] を選択します。 デプロイには、数分かかります。
6. デプロイが完了したら、[ **リソースに移動** ] を選択して新しい関数アプリを表示します。

#### 1.1 HTTP トリガー関数を作成する

Azure関数アプリを作成したので、HTTP 要求で呼び出すアクションの HTTP トリガー関数を作成します。 HTTP トリガーは、Microsoft Entraカスタム認証拡張機能によって参照および呼び出されます。

1. 関数アプリの **Overview** ページ内で、**Functions** ペインを選択し、**Create in Azure portal** の下にある **Create function** を選択します。
2. [ **関数の作成** ] ウィンドウで、[ **開発環境** ] プロパティを **ポータルの [開発**] のままにします。 [ **テンプレート**] で、[ **HTTP トリガー**] を選択します。
3. [**テンプレートの詳細**] で、[*新しい関数]* プロパティに**「CustomAuthenticationExtensionsAPI**」と入力します。
4. **承認レベル**で、[**関数**] を選択します。
5. **を選択して**を作成します。

#### 1.2 OnAttributeCollectionStart の HTTP トリガーを構成する

1. メニューから、[ **コード + テスト**] を選択します。
2. 実装するシナリオの下のタブ ( **Continue**、 **Block**、 **または SetPrefillValues) を選択します**。 コードを指定されたコード スニペットに置き換えます。
3. コードを置き換えた後、上部のメニューから [ **関数 URL の取得**] を選択し、URL をコピーします。 この URL は 、「手順 2: ターゲット URL のカスタム認証拡張機能を作成して登録 する」 **で使用します**。

## [続ける](#tab/start-continue)
この HTTP トリガーを使用して、追加のアクションが必要ない場合にユーザーがサインアップ フローを続行できるようにします。

```csharp
#r "Newtonsoft.Json"

using System.Net;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Primitives;
using Newtonsoft.Json;
using System.Text;

public static async Task<object> Run(HttpRequest req, ILogger log)
{
    log.LogInformation("C# HTTP trigger function processed a request.");

    string requestBody = await new StreamReader(req.Body).ReadToEndAsync();
    dynamic request = JsonConvert.DeserializeObject(requestBody);

    var actions = new List<ContinueWithDefaultBehavior>{
        new ContinueWithDefaultBehavior { type = "microsoft.graph.attributeCollectionStart.continueWithDefaultBehavior"}
    };

    var dataObject = new Data {
        type = "microsoft.graph.onAttributeCollectionStartResponseData",
        actions= actions
    };

    dynamic response = new ResponseObject {
        data = dataObject
    };

    // Send the response
    return response;
}

public class ResponseObject
{
    public Data data { get; set; }
}

[JsonObject]
public class Data {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
    public List<ContinueWithDefaultBehavior> actions { get; set; }
}

[JsonObject]
public class ContinueWithDefaultBehavior {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
}
```

## [ブロック](#tab/start-block)
この HTTP トリガーを使用して、ユーザーがサインアップ プロセスを続行できないようにします。 たとえば、本人確認サービスや外部の ID データ ソースを使用して、ユーザーのメール アドレスを確認できます。

```csharp
#r "Newtonsoft.Json"

using System.Net;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Primitives;
using Newtonsoft.Json;
using System.Text;

public static async Task<object> Run(HttpRequest req, ILogger log)
{
    log.LogInformation("C# HTTP trigger function processed a request.");

    string requestBody = await new StreamReader(req.Body).ReadToEndAsync();
    
    dynamic request = JsonConvert.DeserializeObject(requestBody);       

    var actions = new List<BlockedActions>{
        new BlockedActions { 
            type = "microsoft.graph.attributeCollectionStart.showBlockPage", 
            message = "AttributeCollectionStart Custom Extension message: Sorry, your access request has been blocked. Try reaching an admin at admin@contoso.com."
        }
    };

    var dataObject = new Data {
        type = "microsoft.graph.onAttributeCollectionStartResponseData",
        actions= actions
    };

    dynamic response = new ResponseObject {
        data = dataObject
    };

    // Send the response
    return response;
}

public class ResponseObject
{
    public Data data { get; set; }
}

[JsonObject]
public class Data {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
    public List<BlockedActions> actions { get; set; }
}

[JsonObject]
public class BlockedActions {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
    public string message { get; set; }
}
```

## [事前入力値](#tab/start-set-prefill-values)
この HTTP トリガーを使用して、外部の人事システムやその他のデータ ソースなどから、ユーザー フローに関連付けられている値を事前入力します。 組み込みの属性 (住所など) やカスタム ユーザー属性 (ロイヤルティ番号など) の値を事前入力できます。

```csharp
#r "Newtonsoft.Json"

using System.Net;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Primitives;
using Newtonsoft.Json;
using Newtonsoft.Json.Linq;
using System.Text;

public static async Task<object> Run(HttpRequest req, ILogger log)
{
    log.LogInformation("C# HTTP trigger function processed a request.");

    string requestBody = await new StreamReader(req.Body).ReadToEndAsync();
    dynamic request = JsonConvert.DeserializeObject(requestBody);

    // The form fields will load with these default values
    var inputs = new Dictionary<string, object>()
    {
        { "postalCode", "<your-prefill-value>" },
        { "streetAddress", "<your-prefill-value>" },
        { "city", "<your-prefill-value>" },
        { "extension_appId_mailingList", false },
        { "extension_appId_memberSince", 2023 }      
    };

    var actions = new List<SetPrefillValuesAction>{
        new SetPrefillValuesAction { 
            type = "microsoft.graph.attributeCollectionStart.setPrefillValues", 
            inputs = inputs }
    };

    var dataObject = new Data {
        type = "microsoft.graph.onAttributeCollectionStartResponseData",
        actions= actions
    };

    dynamic response = new ResponseObject {
        data = dataObject
    };

    // Send the response
    return response;
}

public class ResponseObject
{
    public Data data { get; set; }
}

[JsonObject]
public class Data {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
    public List<SetPrefillValuesAction> actions { get; set; }
}

[JsonObject]
public class SetPrefillValuesAction {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
    public Dictionary<string, object> inputs { get; set; }
}
```

---

#### 1.3 OnAttributeCollectionSubmit の HTTP トリガーを構成する

1. メニューから、[ **コード + テスト**] を選択します。
2. 実装するシナリオとして、次のタブを選択します。 **続行**、 **ブロック**、 **値の変更**、または **検証エラー**。 コードを指定されたコード スニペットに置き換えます。
3. コードを置き換えた後、上部のメニューから [ **関数 URL の取得**] を選択し、URL をコピーします。 この URL は 、「手順 2: ターゲット URL のカスタム認証拡張機能を作成して登録 する」 **で使用します**。

## [続ける](#tab/submit-continue)
この HTTP トリガーを使用して、追加のアクションが必要ない場合にユーザーがサインアップ フローを続行できるようにします。

```csharp
#r "Newtonsoft.Json"

using System.Net;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Primitives;
using Newtonsoft.Json;
using System.Text;

public static async Task<object> Run(HttpRequest req, ILogger log)
{
    log.LogInformation("C# HTTP trigger function processed a request.");

    string requestBody = await new StreamReader(req.Body).ReadToEndAsync();
    dynamic request = JsonConvert.DeserializeObject(requestBody);
    
    var actions = new List<ContinueWithDefaultBehavior>{
        new ContinueWithDefaultBehavior { type = "microsoft.graph.attributeCollectionSubmit.continueWithDefaultBehavior"}
    };					
    var dataObject = new Data {
        type = "microsoft.graph.onAttributeCollectionSubmitResponseData",
        actions= actions
    };    dynamic response = new ResponseObject {
        data = dataObject
    };

    // Send the response
    return response;
}

public class ResponseObject
{
    public Data data { get; set; }
}

[JsonObject]
public class Data {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
    
    public List<ContinueWithDefaultBehavior> actions { get; set; }
}

[JsonObject]
public class ContinueWithDefaultBehavior {
    [JsonProperty("@odata.type")]public string type { get; set; }
}
```

## [ブロック](#tab/submit-block)
この HTTP トリガーを使用して、ユーザーが入力した属性値に基づいて、ユーザーがサインアップ プロセスを続行できないようにします。 たとえば、リスクの高い電話番号に基づいてサインアップをブロックできます。 または、サインアップ フローを終了し、アカウントの作成のためにユーザーをカスタム承認システムに送ることもできます。

```csharp
#r "Newtonsoft.Json"

using System.Net;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Primitives;
using Newtonsoft.Json;
using System.Text;

public static async Task<object> Run(HttpRequest req, ILogger log)
{
    log.LogInformation("C# HTTP trigger function processed a request.");

    string requestBody = await new StreamReader(req.Body).ReadToEndAsync();
    dynamic request = JsonConvert.DeserializeObject(requestBody);
    
    var actions = new List<BlockedActions>{
        new BlockedActions { 
            type = "microsoft.graph.attributeCollectionSubmit.showBlockPage", 
            message = "AttributeCollectionSubmit Custom Extension Message: Thank you for your response. Your access request is processing. You'll be notified when your request has been approved."
        }
    };

    var dataObject = new Data {
        type = "microsoft.graph.onAttributeCollectionSubmitResponseData",
        actions= actions
    };

    dynamic response = new ResponseObject {
        data = dataObject
    };

    // Send the response
    return response;
}

public class ResponseObject
{
    public Data data { get; set; }
}

[JsonObject]
public class Data {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
    public List<BlockedActions> actions { get; set; }
}

[JsonObject]
public class BlockedActions {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
    public string message { get; set; }
}
```

## [値の変更](#tab/submit-modify-collected-values)
この HTTP トリガーを使用して、ユーザー提供の属性コレクションに変更を加えます。 たとえば、ユーザー指定の属性の形式を変更できます。 属性が変更された後は、ユーザーへの通知なしにサインアップが続行されます。 通知が必要な場合は、検証アクションを使用します。

```csharp
#r "Newtonsoft.Json"

using System.Net;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Primitives;
using Newtonsoft.Json;
using System.Text;

public static async Task<object> Run(HttpRequest req, ILogger log)
{
    log.LogInformation("C# HTTP trigger function processed a request.");

    // User attributes will be saved with these override values
    var attributes = new Dictionary<string, object>()
    {
        { "postalCode", "<your-override-value>" },
        { "streetAddress", "<your-override-value>" },
        { "city", "<your-override-value>" },
        { "extension_appId_mailingList", false }
        { "extension_appId_memberSince", 2010 }
    };

    var actions = new List<ModifiedAttributesAction>{
        new ModifiedAttributesAction { 
            type = "microsoft.graph.attributeCollectionSubmit.modifyAttributeValues", 
            attributes = attributes 
        }
    };

    log.LogInformation("actions: " + actions);

    var dataObject = new Data {
        type = "microsoft.graph.onAttributeCollectionSubmitResponseData",
        actions= actions
    };

    dynamic response = new ResponseObject {
        data = dataObject
    };

    // Send the response
    return response;
}

public class ResponseObject
{
    public Data data { get; set; }
}

[JsonObject]
public class Data {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
    public List<ModifiedAttributesAction> actions { get; set; }
}

[JsonObject]
public class ModifiedAttributesAction {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
    public Dictionary<string, object> attributes { get; set; }
}
```

## [検証エラー](#tab/submit-show-validation-error)
この HTTP トリガーを使用して、ユーザーが入力した属性を検証します。 たとえば、外部データ ストアに対して属性を検証できます。 組み込みの属性 (国など) やカスタム ユーザー属性 (ロイヤルティ番号など) を検証できます。

```csharp
#r "Newtonsoft.Json"

using System.Net;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Primitives;
using Newtonsoft.Json;
using Newtonsoft.Json.Linq;
using System.Text;

public static async Task<object> Run(HttpRequest req, ILogger log)
{
    log.LogInformation($"C# HTTP trigger function processed a request.");

    string requestBody = await new StreamReader(req.Body).ReadToEndAsync();
    dynamic request = JsonConvert.DeserializeObject(requestBody);

    // Parse specified attributes
    string cityValue = (JsonConvert.SerializeObject(request?.data?.userSignUpInfo?.attributes?.city?.value)).ToString();

    string postalCodeValue = (JsonConvert.SerializeObject(request?.data?.userSignUpInfo?.attributes?.postalCode?.value)).ToString();

    string streetAddressValue = (JsonConvert.SerializeObject(request?.data?.userSignUpInfo?.attributes?.streetAddress?.value)).ToString();

    // JSON convert makes the length different, so we put 7 here
    if(cityValue.Length < 7 || postalCodeValue.Length < 7 || streetAddressValue.Length < 7){
        var inputs = new Dictionary<string, string>();

        if(cityValue.Length < 7){
            inputs.Add("city", "Length of city string should be of at 5 characters at least");
        }

        if(postalCodeValue.Length < 7){
            inputs.Add("postalCode", "Length of postalCodeValue string should be of at 5 characters at least");
        }

        if(streetAddressValue.Length < 7){
            inputs.Add("streetAddress", "Length of streetAddress string should be of at 5 characters at least");
        }

        string pageMessage = "Please fix below errors to proceed";

        var actions = new List<ValidationErrorActions>{
            new ValidationErrorActions { type = "microsoft.graph.attributeCollectionSubmit.ShowValidationError", message = pageMessage, attributeErrors = inputs }
        };

        var dataObject = new Data {
            type = "microsoft.graph.onAttributeCollectionSubmitResponseData",
            actions= actions
        };

        dynamic response = new ResponseObject {
            data = dataObject
        };

        log.LogInformation($"Returning validation error");

        // Send the validation error response
        return response;

    }else{
        var actions = new List<ContinueWithDefaultBehavior>{
            new ContinueWithDefaultBehavior { type = "microsoft.graph.attributeCollectionSubmit.ContinueWithDefaultBehavior"}
            };

        var dataObject = new DataContinue {
            type = "microsoft.graph.onAttributeCollectionSubmitResponseData",
            actions= actions
            };

        dynamic response = new ResponseObjectContinue {
            data = dataObject
        };

        log.LogInformation($"Returning continue");
        
        // Send the continue response
        return response;
    }
}

public class ResponseObject
{
    public Data data { get; set; }
}

[JsonObject]
public class Data {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
    public List<ValidationErrorActions> actions { get; set; }
}

[JsonObject]
public class ValidationErrorActions {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
    public string message { get; set; }
    public Dictionary<string, string> attributeErrors {get; set;}
}

public class ResponseObjectContinue
{
    public DataContinue data { get; set; }
}

[JsonObject]
public class DataContinue {
    [JsonProperty("@odata.type")]
    public string type { get; set; }
    public List<ContinueWithDefaultBehavior> actions { get; set; }
}

[JsonObject]
public class ContinueWithDefaultBehavior {
    [JsonProperty("@odata.type")]public string type { get; set; }
}
```

---

### 手順 2: カスタム認証拡張機能を作成して登録する

この手順では、Azure関数を呼び出すためにMicrosoft Entra IDによって使用されるカスタム認証拡張機能を登録します。 カスタム認証拡張機能には、REST API エンドポイントに関する情報、REST API から解析する属性コレクションの開始アクションと送信アクション、REST API に対する認証方法が含まれています。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)および[認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)としてサインインします。
2. **Entra ID**&gt;**外部 ID**&gt;**カスタム認証拡張機能**を参照します。
3. [ **カスタム拡張機能の作成] を選択します**。
4. **[基本**] で、**AttributeCollectionStart** イベントまたは **AttributeCollectionSubmit** イベントを選択し、[**次へ**] を選択します。 これが 前の手順の構成と一致していることを確認してください。
5. **エンドポイント構成**で、次のプロパティを入力します。

    - **名前** - カスタム認証拡張機能の名前。 たとえば、*属性コレクションイベント*の場合。
    - **Target Url** - Azure関数 URL の `{Function_Url}`。
    - **説明** - カスタム認証拡張機能の説明。
6. **次へ**を選択します。
7. **API 認証**で、[**新しいアプリ登録の作成**] オプションを選択して、*関数アプリ*を表すアプリ登録を作成します。
8. アプリに、例えば**Azure Functions 認証イベント API**のような名前を付けます。
9. **次へ**を選択します。
10. [ **作成]** を選択すると、カスタム認証拡張機能と関連付けられているアプリケーションの登録が作成されます。

#### 2.2 管理者の同意を付与する

カスタム認証拡張機能が作成された後は、登録済みアプリに管理者の同意を付与します。これにより、カスタム認証拡張機能が API に対する認証を行えるようになります。

1. **Entra ID**&gt;**外部 ID**&gt;**カスタム認証拡張機能**を参照します。
2. 一覧からカスタム認証拡張機能を選択します。
3. [ **概要** ] タブで、[ **アクセス許可の付与** ] ボタンを選択して、登録済みのアプリに管理者の同意を与えます。 カスタム認証拡張機能では、`client_credentials` を使用して、`Receive custom authentication extension HTTP requests` アクセス許可を使用してAzure関数アプリに対する認証を行います。 **[Accept](https://learn.microsoft.com/ja-jp/entra/identity-platform/承認)** を選択します。

### 手順 3: カスタム認証拡張機能をユーザー フローに追加する

カスタム認証拡張機能を 1 つ以上のユーザー フローに関連付けることができるようになりました。

注

ユーザー フローを作成する必要がある場合は、「 [顧客向けのサインアップとサインイン ユーザー フローの作成」の手順に](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)従います。

#### 3.1 カスタム認証拡張機能を既存のユーザー フローに追加する

1. Microsoft Entra管理センターに少なくともアプリケーション管理者および認証管理者
2. 複数のテナントにアクセスできる場合は、上部メニューの **[設定]** アイコン  を使用して外部テナントに切り替えます。
3. **Entra ID**&gt;**外部アイデンティティ**&gt;**ユーザーフロー**を参照します。
4. 一覧からユーザー フローを選択します。
5. [ **カスタム認証拡張機能**] を選択します。
6. [ **カスタム認証拡張機能** ] ページでは、カスタム認証拡張機能をユーザー フローの 2 つの異なる手順に関連付けることができます。

    - **ユーザーから情報を収集する前に***、OnAttributeCollectionStart* イベントに関連付けられています。 編集 (鉛筆) を選択します。 *OnAttributeCollectionStart* イベント用に構成されたカスタム拡張機能のみが表示されます。 属性コレクションの開始イベント用に構成したアプリケーションを選択し、[選択] を **選択します**。
    - **ユーザーが自分の情報を送信すると***、OnAttributeCollectionSubmit* イベントに関連付けられます。 *OnAttributeCollectionSubmit* イベント用に構成されたカスタム拡張機能のみが表示されます。 属性コレクション送信イベント用に構成したアプリケーションを選択し、[選択] を **選択します**。
7. 両方の属性コレクションの手順の横に一覧表示されているアプリケーションが正しいことを確認します。
8. **[保存]** アイコンを選択します。

### ステップ 4: アプリケーションをテストする

トークンを取得してカスタム認証拡張機能をテストするには、https://jwt.ms アプリを使用できます。 これは Microsoft 所有の Web アプリケーションであり、トークンのデコードされた内容を表示します (トークンの内容がお使いのブラウザーの外に出ることはありません)。

jwt.ms Web アプリケーションを登録するには、次 **の手順に** 従います。

#### 4.1 jwt.ms Web アプリケーションを登録する

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)としてサインインします。
2. **Entra ID**&gt;**App registrations** に移動します。
3. **[新規登録]** を選択します。
4. アプリケーションの **名前** を入力します。 たとえば、 **My Test アプリケーション**です。
5. **[サポートされているアカウントの種類]** で、 **[この組織のディレクトリ内のアカウントのみ]** を選択します。
6. [**リダイレクト URI**] の [**プラットフォームの選択**] ドロップダウンで[**Web**] を選択し、[URL] テキスト ボックスに「`https://jwt.ms`」と入力します。
7. [ **登録** ] を選択してアプリの登録を完了します。

#### 4.2 アプリケーション ID を取得する

アプリの登録の [ **概要**] で、 **アプリケーション (クライアント) ID をコピーします**。 後の手順では、アプリ ID を `<client_id>` として参照します。 Microsoft Graphでは、**appId** プロパティによって参照されます。

#### 4.3 暗黙的なフローを有効にする

**jwt.ms** テスト アプリケーションでは、暗黙的なフローが使用されます。 次の手順を使用して、 *My Test アプリケーション* の登録で暗黙的なフローを有効にします。

重要

Microsoft では、使用可能な最も安全な認証フローを使用することをお勧めします。 この手順で使用する認証フローでは、アプリケーションで非常に高い信頼度が要求されるため、他のフローには存在しないリスクが伴います。 この方法は、運用アプリに対するユーザーの認証には使用しないでください ([詳細を参照](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow))。

1. **[管理]** で、 **[認証]** を選択します。
2. [ **暗黙的な許可とハイブリッド フロー**] で、 **ID トークン (暗黙的およびハイブリッド フローに使用)** チェック ボックスをオンにします。
3. **保存**を選びます。

### 手順 5: Azure関数を保護する

カスタム認証拡張機能Microsoft Entraサーバー間フローを使用して、HTTP `Authorization` ヘッダーでAzure関数に送信されるアクセス トークンを取得します。 特に運用環境で関数をAzureに発行する場合は、承認ヘッダーで送信されたトークンを検証する必要があります。

Azure関数を保護するには、次の手順に従って、Microsoft Entra認証を統合し、受信トークンを *Azure Functions 認証イベント API* アプリケーション登録と検証します。

注

Azure関数アプリが、カスタム認証拡張機能が登録されているテナントとは異なるAzure テナントでホストされている場合は、5.1 OpenID Connect ID プロバイダーの使用手順に進みます。

#### 5.1 Azure関数に ID プロバイダーを追加する

1. [Azure ポータル](https://portal.azure.com)にサインインします。
2. 以前に公開した関数アプリを探して選択します。
3. 左側のメニューで [ **認証** ] を選択します。
4. [ **ID プロバイダーの追加] を選択します**。
5. ID プロバイダーとして **Microsoft** を選択します。
6. テナントの種類として **[顧客** ] を選択します。
7. **App registration**で、カスタム クレーム プロバイダーを登録する際に事前に作成した`client_id`アプリ登録のを入力します。
8. **発行者 URL** には、次の URL `https://{domainName}.ciamlogin.com/{tenant_id}/v2.0`を入力します。

    - `{domainName}` は外部テナントのドメイン名です。
    - `{tenantId}` は外部テナントのテナント ID です。 カスタム認証拡張機能をここに登録する必要があります。
9. [ **認証されていない要求**] で、ID プロバイダーとして **[HTTP 401 Unauthorized** ] を選択します。
10. **[トークン ストア**] オプションの選択を解除します。
11. **Add** を選択して、Azure関数に認証を追加します。

    [Image: 外部テナントで関数アプリに認証を追加する方法を示すスクリーンショット。]

#### 5.2 OpenID Connect ID プロバイダーの使用

Step 5: Protect your Azure Function を構成した場合は、この手順をスキップします。 それ以外の場合、Azure関数が、カスタム認証拡張機能が登録されているテナントとは異なるテナントでホストされている場合は、次の手順に従って関数を保護します。

1. [Azure ポータル](https://portal.azure.com)にサインインし、前に発行した関数アプリに移動して選択します。
2. 左側のメニューで [ **認証** ] を選択します。
3. [ **ID プロバイダーの追加] を選択します**。
4. ID プロバイダーとして **OpenID Connect** を選択します。
5. Contoso Microsoft Entra ID。
6. [ **メタデータ] エントリ**で、ドキュメント URL に次の **URL を入力します**。 `{tenantId}`をMicrosoft Entraテナント ID に置き換えます。

    ```http
    https://login.microsoftonline.com/{tenantId}/v2.0/.well-known/openid-configuration
    ```
7. **App registration**で、事前に作成した*Azure Functions の認証イベント API* アプリ登録のアプリケーション ID (クライアント ID) を入力します。
8. Microsoft Entra管理センターで、次の手順を実行します。

    1. *Azure Functions認証イベント API*事前に作成したアプリの登録を選択します。
    2. **[証明書とシークレット**&gt;**クライアント シークレット**&gt;**新しいクライアント シークレット**を選択します。
    3. クライアント シークレットの説明を追加します。
    4. シークレットの有効期限を選択するか、カスタムの有効期間を指定します。
    5. [**] を選択し、[**] を追加します。
    6. クライアント アプリケーション コードで使用する **シークレットの値** を記録します。 このページからの移動後は、このシークレットの値は "二度と表示されません"。
9. Azure関数に戻り、**App registration** で、**Client シークレット**を入力します。
10. **[トークン ストア**] オプションの選択を解除します。
11. OpenID Connect ID プロバイダーを追加するには、[ **追加]** を選択します。

### 手順 6: アプリケーションをテストする

次の手順に従って、カスタム認証拡張機能をテストします。

1. 新しいプライベート ブラウザーを開き、次の URL に移動します。

    ```http
    https://<domainName>.ciamlogin.com/<tenant_id>/oauth2/v2.0/authorize?client_id=<client_id>&response_type=code+id_token&redirect_uri=https://jwt.ms&scope=openid&state=12345&nonce=12345
    ```

    - `<domainName>` を外部テナント名に置き換え、`<tenant-id>` を外部テナント ID に置き換えます。
    - `<client_id>` をユーザー フローに追加したアプリケーションの ID に置き換えます。
2. サインインすると、`https://jwt.ms` でデコードされたトークンが表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/custom-extension-email-otp-get-started"} -->
## OnOtpSend イベントのカスタム 電子メール プロバイダーを構成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-email-otp-get-started
- Service: identity-platform
- Article date: 2025-06-25
- Summary: OnOtpSend イベントを使用してカスタム メール プロバイダーを構成および設定する方法について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事では、ワンタイム パスコード (OTP) 送信イベントの種類用のカスタム メール プロバイダーの構成と設定について説明します。 このイベントは、OTP メールがアクティブ化されたときにトリガーされ、REST API を呼び出して独自のメール プロバイダーを使用できるようになります。

このビデオでは、Azure Logic Appsに基づく Web API を使用して、Microsoft Entraカスタム認証拡張機能を使用して検証メールをカスタマイズする方法について説明します。 ロジック アプリを使用すると、ユーザーはビジュアル デザイナーを使用してワークフローを作成できます。

### 前提条件

- [カスタム認証拡張機能](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-overview)で説明されている概念の知識と理解。
- Azure サブスクリプション。 既存のAzure アカウントをお持ちでない場合は、[無料試用版](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)にサインアップするか、[Visual Studio サブスクリプション](https://visualstudio.microsoft.com/subscriptions/)特典を使用して、[アカウント](https://account.windowsazure.com/Home/Index)を作成します。
- Microsoft Entra ID [外部テナント](https://learn.microsoft.com/ja-jp/entra/external-id/customers/quickstart-tenant-setup)。
- メール リレー サービス プロバイダー:

## [Azure Communication Services](#tab/azure-communication-services)
- Azure Communications Services リソース。 お持ちでない場合は、「クイック スタート: 新規または既存のリソース グループを使用して [Communication Services リソースを作成および管理](https://learn.microsoft.com/ja-jp/azure/communication-services/quickstarts/create-communication-resource?tabs=windows&pivots=platform-azp) する」で作成します。
    - プロビジョニングされたドメインで作成および準備が整った Azure Email Communication Services リソース。 お持ちでない場合は、「[Quickstart: Email Communication Service リソースの作成と管理](https://learn.microsoft.com/ja-jp/azure/communication-services/quickstarts/email/create-email-communication-resource?pivots=platform-azp)を参照し、Azure Communication Servicesと同じリソース グループを使用します。
    - メール ドメインに接続されたアクティブな Communication Services リソース。 [「クイック スタート: 確認済みメール ドメインを接続する方法](https://learn.microsoft.com/ja-jp/azure/communication-services/quickstarts/email/connect-email-communication-resource?branch=main&pivots=azure-portal)」を参照してください
    - (省略可能) [Azure Communication Services](https://learn.microsoft.com/ja-jp/azure/communication-services/quickstarts/email/send-email?tabs=windows%2Cconnection-string%2Csend-email-and-get-status-async%2Csync-client&pivots=platform-azportal) を使用して電子メールを送信し、Azure Communication Servicesを使用して目的の受信者に電子メールを送信するテストを行い、アプリケーションが電子メールを送信するための構成を確認します。

## [SendGrid](#tab/sendgrid)
- SendGrid アカウント。 まだアカウントをお持ちでない場合は、まず SendGrid アカウントを設定してください。 セットアップ手順については、「[SendGrid アカウントの作成](https://docs.sendgrid.com/for-developers/partners/microsoft-azure-2021#create-a-sendgrid-account)」セクションを参照してください[SendGrid と Azure](https://docs.sendgrid.com/for-developers/partners/microsoft-azure-2021#create-a-twilio-sendgrid-accountcreate-a-twilio-sendgrid-account) を使用して電子メールを送信する方法。

---

### 手順 1: Azure関数アプリを作成する

このセクションでは、Azure ポータルでAzure関数アプリを設定する方法について説明します。 関数 API は、メール プロバイダーへのゲートウェイです。 HTTP トリガー関数をホストし、関数の設定を構成するAzure関数アプリを作成します。

ヒント

この記事の手順は、開始するポータルによって若干異なる場合があります。

1. [Azure ポータル](https://portal.azure.com)に少なくとも [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer) および [認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)としてサインインします。
2. Azure ポータル メニューまたは **Home** ページで、**リソースの作成**を選択します。
3. **関数アプリ**を検索して選択し、[**作成**] を選択します。
4. **[関数アプリの作成]** ページで、**[従量課金]** を選択し、**[選択]** を選択します。
5. [ **関数アプリの作成 (従量課金)]** ページの [ **基本** ] タブで、次の表に示すように設定を使用して関数アプリを作成します。

    | 設定 | 推奨値 | 説明 |
    | --- | --- | --- |
    | **Subscription** | 該当するサブスクリプション | この新しい関数アプリが作成されるサブスクリプション。 |
    | **[リソース グループ](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/management/overview)** | *myResourceGroup* | 前提条件の一部として、[Azure Communications Service](https://learn.microsoft.com/ja-jp/azure/communication-services/quickstarts/create-communication-resource?tabs=windows&pivots=platform-azp) および [Email Communication Service](https://learn.microsoft.com/ja-jp/azure/communication-services/quickstarts/email/create-email-communication-resource?pivots=platform-azp) リソースの設定に使用するリソース グループを選択します |
    | **関数アプリ名** | グローバルに一意の名前 | 新しい関数アプリを識別する名前。 有効な文字は、`a-z` (大文字と小文字の区別をしない)、`0-9`、および `-`です。 |
    | **コードまたはコンテナー イメージをデプロイする** | Code | コード ファイルまたは Docker コンテナーの発行オプション。 このチュートリアルでは、[ **コード**] を選択します。 |
    | **ランタイム スタック** | .NET | 好みのプログラミング言語。 このチュートリアルでは、**.NET** を選択します。 |
    | **Version** | 8 (LTS) インプロセス | .NET ランタイムのバージョン。 インプロセスとは、ポータルで関数を作成および変更できることを意味します。このガイドではこれが推奨されています。 |
    | **Region** | 優先リージョン | 自分の近く、または関数がアクセスできる他のサービスの近くの[リージョン](https://azure.microsoft.com/regions/)を選択します。 |
    | **オペレーティング システム** | Windows | オペレーティング システムは、ランタイム スタックの選択に基づいて、事前に自動的に選択されます。 |
6. [ **確認と作成** ] を選択してアプリ構成の選択を確認し、[ **作成**] を選択します。 デプロイには、数分かかります。
7. デプロイが完了したら、[ **リソースに移動** ] を選択して新しい関数アプリを表示します。

#### 1.1 HTTP トリガー関数を作成する

Azure関数アプリが作成されたら、HTTP トリガー関数を作成します。 HTTP トリガーでは、HTTP 要求で関数を呼び出すことができます。 Microsoft Entraカスタム認証拡張機能は、この HTTP トリガー関数にリンクされています。

1. **関数アプリ**内で、メニューから [**関数**] を選択します。
2. [ **関数の作成] を**選択します。
3. [ **関数の作成** ] ウィンドウの [ **テンプレートの選択**] で、 **HTTP トリガー** テンプレートを検索して選択します。 **次へ**を選択します。
4. [**テンプレートの詳細**] で、[*関数名]* プロパティに**「CustomAuthenticationExtensionsAPI**」と入力します。
5. **承認レベル**で、[**関数**] を選択します。
6. **を選択して**を作成します。

#### 1.2 関数を編集する

コードは、受信した JSON オブジェクトの読み取りから始まります。 Microsoft Entra IDは、[JSON オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-claims-provider-reference)を API に送信します。 この例では、メール アドレス (識別子) と OTP を読み取ります。 次に、コードは通信サービスに詳細を送信し、 [動的テンプレート](https://sendgrid.com/en-us/solutions/email-api/dynamic-email-templates)を使用して電子メールを送信します。

このハウツー ガイドでは、Azure Communication Servicesと SendGrid を使用した OTP 送信イベントについて説明します。 タブを使用して実装を選択します。

## [Azure Communication Services](#tab/azure-communication-services)
1. メニューから、[ **コード + テスト**] を選択します。
2. コード全体を次のコード スニペットに置き換えます。

    ```csharp
    using System.Dynamic;
    using System.Text.Json;
    using System.Text.Json.Nodes;
    using System.Text.Json.Serialization;
    using Azure.Communication.Email;
    using Microsoft.AspNetCore.Http;
    using Microsoft.AspNetCore.Http.HttpResults;
    using Microsoft.AspNetCore.Mvc;
    using Microsoft.Azure.Functions.Worker;
    using Microsoft.Extensions.Logging;
    
    namespace Company.AuthEvents.OnOtpSend.CustomEmailACS
    {
        public class CustomEmailACS
        {
            private readonly ILogger<CustomEmailACS> _logger;
    
            public CustomEmailACS(ILogger<CustomEmailACS> logger)
            {
                _logger = logger;
            }
    
            [Function("OnOtpSend_CustomEmailACS")]
            public async Task<IActionResult> RunAsync([HttpTrigger(AuthorizationLevel.Function, "post")] HttpRequest req)
            {
                _logger.LogInformation("C# HTTP trigger function processed a request.");
    
                // Get the request body
                string requestBody = await new StreamReader(req.Body).ReadToEndAsync();
                JsonNode jsonPayload = JsonNode.Parse(requestBody)!;
    
                // Get OTP and mail to
                string emailTo = jsonPayload["data"]!["otpContext"]!["identifier"]!.ToString();
                string otp = jsonPayload["data"]!["otpContext"]!["onetimecode"]!.ToString();
    
                // Send email
                await SendEmailAsync(emailTo, otp);
    
                // Prepare response
                ResponseObject responseData = new ResponseObject("microsoft.graph.OnOtpSendResponseData");
                responseData.Data.Actions = new List<ResponseAction>() { new ResponseAction(
                    "microsoft.graph.OtpSend.continueWithDefaultBehavior") };
    
                return new OkObjectResult(responseData);
            }
    
            private async Task SendEmailAsync(string emailTo, string code)
            {
                // Get app settings
                var connectionString = Environment.GetEnvironmentVariable("mail_connectionString");
                var sender = Environment.GetEnvironmentVariable("mail_sender");
                var subject = Environment.GetEnvironmentVariable("mail_subject");
    
                try
                {
                    if (!string.IsNullOrEmpty(connectionString))
                    {
                        var emailClient = new EmailClient(connectionString);
                        var body = EmailTemplate.GenerateBody(code);
    
                        _logger.LogInformation($"Sending OTP to {emailTo}");
    
                        EmailSendOperation emailSendOperation = await emailClient.SendAsync(
                        Azure.WaitUntil.Started,
                        sender,
                        emailTo,
                        subject,
                        body);
                    }
                }
                catch (System.Exception ex)
                {
                    _logger.LogError(ex.Message);
                }
            }
        }
    
        public class ResponseObject
        {
            [JsonPropertyName("data")]
            public Data Data { get; set; }
    
            public ResponseObject(string dataType)
            {
                Data = new Data(dataType);
            }
        }
    
        public class Data
        {
            [JsonPropertyName("@odata.type")]
            public string DataType { get; set; }
            [JsonPropertyName("actions")]
            public List<ResponseAction> Actions { get; set; }
    
            public Data(string dataType)
            {
                DataType = dataType;
            }
        }
    
        public class ResponseAction
        {
            [JsonPropertyName("@odata.type")]
            public string DataType { get; set; }
    
            public ResponseAction(string dataType)
            {
                DataType = dataType;
            }
        }
    
        public class EmailTemplate
        {
            public static string GenerateBody(string oneTimeCode)
            {
                return @$"<html><body>
                <div style='background-color: #1F6402!important; padding: 15px'>
                    <table>
                    <tbody>
                        <tr>
                            <td colspan='2' style='padding: 0px;font-family: "Segoe UI Semibold", "Segoe UI Bold", "Segoe UI", "Helvetica Neue Medium", Arial, sans-serif;font-size: 17px;color: white;'>Woodgrove Groceries live demo</td>
                        </tr>
                        <tr>
                            <td colspan='2' style='padding: 15px 0px 0px;font-family: "Segoe UI Light", "Segoe UI", "Helvetica Neue Medium", Arial, sans-serif;font-size: 35px;color: white;'>Your Woodgrove verification code</td>
                        </tr>
                        <tr>
                            <td colspan='2' style='padding: 25px 0px 0px;font-family: "Segoe UI", Tahoma, Verdana, Arial, sans-serif;font-size: 14px;color: white;'> To access <span style='font-family: "Segoe UI Bold", "Segoe UI Semibold", "Segoe UI", "Helvetica Neue Medium", Arial, sans-serif; font-size: 14px; font-weight: bold; color: white;'>Woodgrove Groceries</span>'s app, please copy and enter the code below into the sign-up or sign-in page. This code is valid for 30 minutes. </td>
                        </tr>
                        <tr>
                            <td colspan='2' style='padding: 25px 0px 0px;font-family: "Segoe UI", Tahoma, Verdana, Arial, sans-serif;font-size: 14px;color: white;'>Your account verification code:</td>
                        </tr>
                        <tr>
                            <td style='padding: 0px;font-family: "Segoe UI Bold", "Segoe UI Semibold", "Segoe UI", "Helvetica Neue Medium", Arial, sans-serif;font-size: 25px;font-weight: bold;color: white;padding-top: 5px;'>
                            {oneTimeCode}</td>
                            <td rowspan='3' style='text-align: center;'>
                                <img src='https://woodgrovedemo.com/custom-email/shopping.png' style='border-radius: 50%; width: 100px'>
                            </td>
                        </tr>
                        <tr>
                            <td style='padding: 25px 0px 0px;font-family: "Segoe UI", Tahoma, Verdana, Arial, sans-serif;font-size: 14px;color: white;'> If you didn't request a code, you can ignore this email. </td>
                        </tr>
                        <tr>
                            <td style='padding: 25px 0px 0px;font-family: "Segoe UI", Tahoma, Verdana, Arial, sans-serif;font-size: 14px;color: white;'> Best regards, </td>
                        </tr>
                        <tr>
                            <td>
                                <img src='https://woodgrovedemo.com/Company-branding/headerlogo.png' height='20'>
                            </td>
                            <td style='font-family: "Segoe UI", Tahoma, Verdana, Arial, sans-serif;font-size: 14px;color: white; text-align: center;'>
                                <a href='https://woodgrovedemo.com/Privacy' style='color: white; text-decoration: none;'>Privacy Statement</a>
                            </td>
                        </tr>
                    </tbody>
                    </table>
                </div>
                </body></html>";
            }
        }
    }
    ```
3. [ **関数 URL の取得] を**選択し、 **関数キー** の URL をコピーします。この URL は、今後使用され、 `{Function_Url}`と呼ばれます。 関数を終了します。

## [SendGrid](#tab/sendgrid)
1. メニューから、[ **コード + テスト**] を選択します。
2. コード全体を次のコード スニペットに置き換えます。

    ```csharp
    using System.Dynamic;
    using System.Text.Json;
    using System.Text.Json.Nodes;
    using System.Text.Json.Serialization;
    using Azure.Communication.Email;
    using Microsoft.AspNetCore.Http;
    using Microsoft.AspNetCore.Http.HttpResults;
    using Microsoft.AspNetCore.Mvc;
    using Microsoft.Azure.Functions.Worker;
    using Microsoft.Extensions.Logging;
    
    namespace Company.AuthEvents.OnOtpSend.CustomEmailSendGrid
    {
        public class CustomEmailSendGrid
        {
            private readonly ILogger<CustomEmailSendGrid> _logger;
    
            public CustomEmailSendGrid(ILogger<CustomEmailSendGrid> logger)
            {
                _logger = logger;
            }
    
            [Function("OnOtpSend_CustomEmailSendGrid")]
            public async Task<IActionResult> RunAsync([HttpTrigger(AuthorizationLevel.Function, "post")] HttpRequest req)
            {
                _logger.LogInformation("C# HTTP trigger function processed a request.");
    
                // Get the request body
                string requestBody = await new StreamReader(req.Body).ReadToEndAsync();
                JsonNode jsonPayload = JsonNode.Parse(requestBody)!;
    
                // Get OTP and mail to
                string emailTo = jsonPayload["data"]!["otpContext"]!["identifier"]!.ToString();
                string otp = jsonPayload["data"]!["otpContext"]!["onetimecode"]!.ToString();
    
                // Send email
                await SendEmailAsync(emailTo, otp);
    
                // Prepare response
                ResponseObject responseData = new ResponseObject("microsoft.graph.OnOtpSendResponseData");
                responseData.Data.Actions = new List<ResponseAction>() { new ResponseAction(
                    "microsoft.graph.OtpSend.continueWithDefaultBehavior") };
    
                return new OkObjectResult(responseData);
            }
    
            private async Task SendEmailAsync(string emailTo, string code)
            {
                // Get app settings
                var apiKey = Environment.GetEnvironmentVariable("mail_sendgridKey");
                var sender = Environment.GetEnvironmentVariable("mail_sender");
                var senderName = Environment.GetEnvironmentVariable("mail_senderName");
                var template = Environment.GetEnvironmentVariable("mail_template");
    
                _logger.LogInformation($"Sending OTP to {emailTo}");
    
                try
                {
                    if (!string.IsNullOrEmpty(apiKey))
                    {
                        var client = new HttpClient();
                        var request = new HttpRequestMessage(HttpMethod.Post, "https://api.sendgrid.com/v3/mail/send");
                        request.Headers.Add("Authorization", $"Bearer {apiKey}");
    
                        SendGridMessage msg = new SendGridMessage()
                        {
                            template_id = template,
                            from = new Person { email = sender, name = senderName },
                            personalizations = new List<Personalization> {
    
                    new Personalization(emailTo, code)
                    }
                        };
    
                        request.Content = new StringContent(msg.ToString(), null, "application/json");
    
                        var response = await client.SendAsync(request);
                        _logger.LogInformation($"Sendgrid response: {response.StatusCode}");
                        response.EnsureSuccessStatusCode();
                        _logger.LogInformation(await response.Content.ReadAsStringAsync());
                    }
                }
                catch (System.Exception ex)
                {
                    _logger.LogError(ex.Message);
                }
            }
        }
    
        public class ResponseObject
        {
            [JsonPropertyName("data")]
            public Data Data { get; set; }
    
            public ResponseObject(string dataType)
            {
                Data = new Data(dataType);
            }
        }
    
        public class Data
        {
            [JsonPropertyName("@odata.type")]
            public string DataType { get; set; }
            [JsonPropertyName("actions")]
            public List<ResponseAction> Actions { get; set; }
    
            public Data(string dataType)
            {
                DataType = dataType;
            }
        }
    
        public class ResponseAction
        {
            [JsonPropertyName("@odata.type")]
            public string DataType { get; set; }
    
            public ResponseAction(string dataType)
            {
                DataType = dataType;
            }
        }
    
        public class EmailTemplate
        {
            public static string GenerateBody(string oneTimeCode)
            {
                return @$"<html><body>
                <div style='background-color: #1F6402!important; padding: 15px'>
                    <table>
                    <tbody>
                        <tr>
                            <td colspan='2' style='padding: 0px;font-family: "Segoe UI Semibold", "Segoe UI Bold", "Segoe UI", "Helvetica Neue Medium", Arial, sans-serif;font-size: 17px;color: white;'>Woodgrove Groceries live demo</td>
                        </tr>
                        <tr>
                            <td colspan='2' style='padding: 15px 0px 0px;font-family: "Segoe UI Light", "Segoe UI", "Helvetica Neue Medium", Arial, sans-serif;font-size: 35px;color: white;'>Your Woodgrove verification code</td>
                        </tr>
                        <tr>
                            <td colspan='2' style='padding: 25px 0px 0px;font-family: "Segoe UI", Tahoma, Verdana, Arial, sans-serif;font-size: 14px;color: white;'> To access <span style='font-family: "Segoe UI Bold", "Segoe UI Semibold", "Segoe UI", "Helvetica Neue Medium", Arial, sans-serif; font-size: 14px; font-weight: bold; color: white;'>Woodgrove Groceries</span>'s app, please copy and enter the code below into the sign-up or sign-in page. This code is valid for 30 minutes. </td>
                        </tr>
                        <tr>
                            <td colspan='2' style='padding: 25px 0px 0px;font-family: "Segoe UI", Tahoma, Verdana, Arial, sans-serif;font-size: 14px;color: white;'>Your account verification code:</td>
                        </tr>
                        <tr>
                            <td style='padding: 0px;font-family: "Segoe UI Bold", "Segoe UI Semibold", "Segoe UI", "Helvetica Neue Medium", Arial, sans-serif;font-size: 25px;font-weight: bold;color: white;padding-top: 5px;'>
                            {oneTimeCode}</td>
                            <td rowspan='3' style='text-align: center;'>
                                <img src='https://woodgrovedemo.com/custom-email/shopping.png' style='border-radius: 50%; width: 100px'>
                            </td>
                        </tr>
                        <tr>
                            <td style='padding: 25px 0px 0px;font-family: "Segoe UI", Tahoma, Verdana, Arial, sans-serif;font-size: 14px;color: white;'> If you didn't request a code, you can ignore this email. </td>
                        </tr>
                        <tr>
                            <td style='padding: 25px 0px 0px;font-family: "Segoe UI", Tahoma, Verdana, Arial, sans-serif;font-size: 14px;color: white;'> Best regards, </td>
                        </tr>
                        <tr>
                            <td>
                                <img src='https://woodgrovedemo.com/Company-branding/headerlogo.png' height='20'>
                            </td>
                            <td style='font-family: "Segoe UI", Tahoma, Verdana, Arial, sans-serif;font-size: 14px;color: white; text-align: center;'>
                                <a href='https://woodgrovedemo.com/Privacy' style='color: white; text-decoration: none;'>Privacy Statement</a>
                            </td>
                        </tr>
                    </tbody>
                    </table>
                </div>
                </body></html>";
            }
        }
    
        /********* SendGrid data ********/
        public class SendGridMessage
        {
            public List<Personalization> personalizations { get; set; }
            public string template_id { get; set; }
            public Person from { get; set; }
    
            public override string ToString()
            {
                return JsonSerializer.Serialize(this, new JsonSerializerOptions { WriteIndented = true });
            }
        }
    
        public class Personalization
        {
            public Personalization(string to, string otp)
            {
                this.to = new List<Person>() { new Person() { email = to } };
                this.dynamic_template_data = new DynamicTemplateData() { otp = otp };
            }
    
            public List<Person> to { get; set; }
            public DynamicTemplateData dynamic_template_data { get; set; }
        }
    
        public class DynamicTemplateData
        {
            public string otp { get; set; }
        }
    
        public class Person
        {
            public string email { get; set; }
    
            [JsonIgnore(Condition = JsonIgnoreCondition.WhenWritingNull)]
            public string name { get; set; }
        }
    
        public class OTPCodeTemplateData
        {
            [JsonPropertyName("otp")]
            public string OTPCode { get; set; }
    
        }
    }
    ```
3. [ **関数 URL の取得] を**選択し、 **関数キー** の URL をコピーします。この URL は、今後使用され、 `{Function_Url}`と呼ばれます。 関数を終了します。

---

### 手順 2: Azure関数に接続文字列を追加する

接続文字列を使用すると、関数アプリはメール リレー サービスに接続して認証できるようになります。 Azure Communication Servicesと SendGrid の両方で、これらの接続文字列を環境変数としてAzure関数アプリに追加します。

## [Azure Communication Services](#tab/azure-communication-services)
#### 2.1: Azure Communication Services リソースから接続文字列とサービス エンドポイントを抽出する

Communication Services の接続文字列とサービス エンドポイントには、Azure ポータルからアクセスすることも、Azure Resource Manager API を使用してプログラムでアクセスすることもできます。

1. [Azure ポータルの **Home** ページから](https://portal.azure.com/#home)ポータル メニューを開き、**すべてのリソース** を検索して選択します。
2. この記事のPrerequisitesの一部として作成されたAzure Communications Service を検索して選択します。
3. 左側のウィンドウで、[ **設定]** ドロップダウンを選択し、[ **キー**] を選択します。
4. **エンドポイント**をコピーし、**主キーからキー** **と**接続文字列の値をコピー**します**。

    [Image: エンドポイントとキーの場所を示す Azure Communications Service Keys ページのスクリーンショット。]

#### 2.2: 接続文字列を Azure 関数に追加する

1. Azure関数アプリの作成で作成したAzure関数に戻ります。
2. 関数アプリの **[概要**] ページで、左側のメニューで **[設定]** を選択&gt;**Environment 変数**で次のアプリ設定を追加します。 すべての設定が追加されたら、[ **適用**]、[ **確認**] の順に選択します。

    | 設定 | 値 (例) | 説明 |
    | --- | --- | --- |
    | **mail\_connectionString** | `https://ciamotpcommsrvc.unitedstates.communication.azure.com/:accesskey=` | Azure Communication Services エンドポイント |
    | **mail\_sender** | from.email@myemailprovider.com | メール送信元アドレス。 |
    | **mail\_subject** | アカウント確認コード | 電子メールの件名。 |

## [SendGrid](#tab/sendgrid)
#### 2.1: 接続文字列を Azure 関数に追加する

1. Azure関数アプリの作成で作成したAzure関数に戻ります。
2. 関数アプリの **[概要**] ページで、左側のメニューで **[設定]** を選択&gt;**Environment 変数**で次のアプリ設定を追加します。 すべての設定が追加されたら、[ **適用**]、[ **確認**] の順に選択します。

    | 設定 | 値 (例) | 説明 |
    | --- | --- | --- |
    | **mail\_sendgridKey** | SG.12a3456789... | SendGrid API キー。 |
    | **mail\_sender** | from.email@myemailprovider.com | メール送信元アドレス。 |
    | **mail\_senderName** | Contoso | メール送信元の名前。 |
    | **mail\_template** | d-01234567.... | SendGrid の動的テンプレート ID。 |

---

### 手順 3: カスタム認証拡張機能を登録する

この手順では、Azure関数の呼び出しに使用Microsoft Entra IDカスタム認証拡張機能を構成します。 カスタム認証拡張機能には、REST API エンドポイントに関する情報、REST API から解析するクレーム、REST API に対する認証方法が含まれています。 Azure ポータルまたはMicrosoft Graphを使用して、カスタム認証拡張機能を認証するアプリケーションを Azure 関数に登録します。

## [Azure Portal](#tab/azure-portal)
#### カスタム認証拡張機能を登録する

1. [Azure ポータル](https://portal.azure.com)に少なくとも [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer) および [認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)としてサインインします。
2. **Microsoft Entra ID** を検索して選択し、 **Enterprise アプリケーション**を選択します。
3. [ **カスタム認証拡張機能**] を選択し、[ **カスタム拡張機能の作成**] を選択します。
4. **[基本**] で、**EmailOtpSend** イベントの種類を選択し、[**次へ**] を選択します。

    [Image: 電子メール OTP 送信イベントが強調表示されているAzure ポータルのスクリーンショット。]
5. [ **エンドポイント構成** ] タブで、次のプロパティを入力し、[ **次へ** ] を選択して続行します。

    - **名前** - カスタム認証拡張機能の名前。 たとえば、 *電子メール OTP 送信*です。
    - **ターゲット URL** - Azure 関数 URL の `{Function_Url}`。 Azure Function アプリの **Overview** ページに移動し、作成した関数を選択します。 [関数の **概要** ] ページで、[ **関数 URL の取得** ] を選択し、コピー アイコンを使用して **customauthenticationextension\_extension (システム キー)** URL をコピーします。
    - **説明** - カスタム認証拡張機能の説明。
6. [ **API 認証** ] タブで、[ **新しいアプリ登録の作成** ] オプションを選択して、 *関数アプリ*を表すアプリ登録を作成します。
7. アプリに **Azure Functions 認証イベント API** などの名前を付け、**Next** を選択します。
8. [アプリケーション] タブ **で** 、カスタム認証拡張機能に関連付けるアプリケーションを選択します。 **次へ**を選択します。 チェックボックスをオンにして、テナント全体に適用することもできます。 **[次へ]** を選択して続行します。
9. [ **確認** ] タブで、カスタム認証拡張機能の詳細が正しいことを確認します。 Azure Function アプリでの認証を構成するために、**API 認証** の下にある **App ID** に注意してください。 **を選択して**を作成します。

## [Microsoft Graph](#tab/microsoft-graph)
#### 3.1 Graph エクスプローラーにアプリケーションを登録する

1. カスタム認証拡張機能を管理するテナントがホーム テナントであるアカウントを使用して [Graph Explorer](https://aka.ms/ge) にサインインします。 アカウントには、テナント内でアプリケーションの登録を作成および管理する特権が必要です。
2. 次の要求を実行します。

    ```http
    POST https://graph.microsoft.com/v1.0/applications
    Content-type: application/json
    
    {
        "displayName": "authenticationeventsAPI"
    }
    ```
3. 応答から、新しく作成されたアプリ登録の **ID** と **appId** の値を記録します。 この記事では、これらの値はそれぞれ `{authenticationeventsAPI_ObjectId}` および `{authenticationeventsAPI_AppId}` として参照されています。
4. **authenticationeventsAPI** アプリ登録用のサービス プリンシパルをテナントに作成します。
5. Graph エクスプローラーで、次の要求を実行します。 `{authenticationeventsAPI_AppId}`を、前の手順で記録した **appId** の値に置き換えます。

    ```http
    POST https://graph.microsoft.com/v1.0/servicePrincipals
    Content-type: application/json
    
    {
        "appId": "{authenticationeventsAPI_AppId}"
    }
    ```

#### 3.2 アプリ ID の URI、アクセス トークンのバージョン、必要なリソース アクセスを設定する

新しく作成したアプリケーションを更新して、アプリケーション ID URI の値、アクセス トークンのバージョン、必要なリソース アクセスを設定します。

1. Graph エクスプローラーで、次の要求を実行します。

- *identifierUris* プロパティでアプリケーション ID URI 値を設定します。 `{Function_Url_Hostname}` を、前に記録した `{Function_Url}` のホスト名に置き換えます。
- `{authenticationeventsAPI_AppId}` の値を、先ほど記録した **appId** に設定します。
- 値の例が `api://authenticationeventsAPI.azurewebsites.net/00001111-aaaa-2222-bbbb-3333cccc4444`。 この値をメモしておきます。 この記事の後半で `{functionApp_IdentifierUri}` の代わりに必要になります。

    ```http
    PATCH https://graph.microsoft.com/v1.0/applications/{authenticationeventsAPI_ObjectId}
    Content-type: application/json
    {
        "identifierUris": [
            "api://{Function_Url_Hostname}/{authenticationeventsAPI_AppId}"
        ],    
        "api": {
            "requestedAccessTokenVersion": 2,
            "acceptMappedClaims": null,
            "knownClientApplications": [],
            "oauth2PermissionScopes": [],
            "preAuthorizedApplications": []
        },
        "requiredResourceAccess": [
            {
                "resourceAppId": "00000003-0000-0000-c000-000000000000",
                "resourceAccess": [
                    {
                        "id": "214e810f-fda8-4fd7-a475-29461495eb00",
                        "type": "Role"
                    }
                ]
            }
        ]
    }
    ```

#### 3.3 カスタム認証拡張機能を登録する

次に、カスタム認証拡張機能を登録し、それを Azure 関数のアプリの登録と Azure 関数のエンドポイント `{Function_Url}` に関連付けます。

1. Graph エクスプローラーで、次の要求を実行します。 `{Function_Url}`をAzure関数アプリのホスト名に置き換えます。 `{functionApp_IdentifierUri}` は、前のステップで使った identifierUri に置き換えます。

    - *CustomAuthenticationExtension.ReadWrite.All* の委任されたアクセス許可が必要です。

    ```http
    POST https://graph.microsoft.com/beta/identity/customAuthenticationExtensions
    Content-type: application/json
    
    {
        "@odata.type": "#microsoft.graph.OnOtpSendCustomExtension",
        "displayName": "onEmailOtpSendCustomExtension",
        "description": "Use an external Email provider to send OTP Codes.",
        "authenticationConfiguration": {
            "@odata.type": "#microsoft.graph.azureAdTokenAuthentication",
            "resourceId": "{functionApp_IdentifierUri}"
        },
        "endpointConfiguration": {
            "@odata.type": "#microsoft.graph.httpRequestEndpoint",
            "targetUrl": "{Function_Url}"
        }
    }
    ```
2. 作成したカスタム電子メール OTP プロバイダー オブジェクトの **ID** 値を記録します。これは、この記事の後半で `{customExtensionObjectId}`の代わりに使用します。

#### 3.4 カスタム メール プロバイダーをアプリに割り当てる

カスタム メールを使用するには、アプリケーションにカスタム メール プロバイダーを割り当てる必要があります。 カスタム 電子メール プロバイダーは、 **OTP 送信** イベント リスナーで構成されたカスタム認証拡張機能に依存します。

*My Test アプリケーション*をカスタム認証拡張機能に接続するには、次の手順に従います。

1. カスタム認証拡張機能を管理するテナントがホーム テナントであるアカウントを使用して [Graph Explorer](https://aka.ms/ge) にサインインします。
2. 次の要求を実行します。 `{App_to_sendotp_ID}` を、前に記録した "マイ テスト アプリケーション" のアプリ ID に置き換えます。`{customExtensionObjectId}` を、先ほど記録したカスタム認証拡張機能の ID に置き換えます。

    - *EventListener.ReadWrite.All* の委任されたアクセス許可が必要です。

    ```json
    POST https://graph.microsoft.com/beta/identity/authenticationEventListeners
    Content-type: application/json
    
    {
        "@odata.type": "#microsoft.graph.onEmailOtpSendListener",
        "conditions": {
            "applications": {
                "includeAllApplications": false,
                "includeApplications": [
                    {
                        "appId": "{App_to_sendotp_ID}"
                    }
                ]
            }
        },
        "priority": 500,
        "handler": {
            "@odata.type": "#microsoft.graph.onOtpSendCustomExtensionHandler",
            "customExtension": {
                "id": "{customExtensionObjectId}"
            }
        }
    }
    ```
3. 作成されたリスナー オブジェクトの **ID** 値を記録します。これは、この記事の後半で `{customListenerObjectId}`の代わりに使用します。

---

#### 管理者の同意の付与

カスタム認証拡張機能が作成されたら、ポータルの **アプリの登録** でアプリケーションを開き、**API アクセス許可** を選択します。

**[API のアクセス許可**] ページで、[**YourTenant] ボタンに管理者の同意を付与**して登録済みアプリに管理者の同意を与えます。これにより、カスタム認証拡張機能が API に対して認証できるようになります。 カスタム認証拡張機能では、`client_credentials` を使用して、`Receive custom authentication extension HTTP requests` アクセス許可を使用してAzure関数アプリに対する認証を行います。

アクセス許可を付与する方法を示すスクリーンショットを次に示します。

[Image: Azure ポータルのスクリーンショットと、管理者の同意を付与する方法。]

### 手順 4: テストに使用する OpenID Connect アプリを構成する

トークンを取得してカスタム認証拡張機能をテストするには、https://jwt.ms アプリを使用できます。 これは Microsoft 所有の Web アプリケーションであり、トークンのデコードされた内容を表示します (トークンの内容がお使いのブラウザーの外に出ることはありません)。

jwt.ms Web アプリケーションを登録するには、次 **の手順に** 従います。

#### 4.1 テスト Web アプリケーションを登録する

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)としてサインインします。
2. **Entra ID**&gt;**アプリの登録** に移動します。
3. **[新規登録]** を選択します。
4. アプリケーションの **名前** を入力します。 たとえば、 **My Test アプリケーション**です。
5. **[サポートされているアカウントの種類]** で、 **[この組織のディレクトリ内のアカウントのみ]** を選択します。
6. [**リダイレクト URI**] の [**プラットフォームの選択**] ドロップダウンで [**Web**] を選択し、[URL] テキスト ボックスに「`https://jwt.ms`」と入力します。
7. [ **登録** ] を選択してアプリの登録を完了します。
8. アプリの登録の [ **概要**] で、アプリケーション **(クライアント) ID を**コピーします。これは後で使用され、 `{App_to_sendotp_ID}`と呼ばれます。 Microsoft Graphでは、**appId** プロパティによって参照されます。

次のスクリーンショットは、"マイ テスト アプリケーション" の登録方法を示したものです。

[Image: サポートされているアカウントの種類とリダイレクト URI を選択する方法を示すスクリーンショット。]

#### 4.1 アプリケーション ID を取得する

アプリの登録の [ **概要**] で、 **アプリケーション (クライアント) ID をコピーします**。 後の手順では、アプリ ID を `{App_to_sendotp_ID}` として参照します。 Microsoft Graphでは、**appId** プロパティによって参照されます。

#### 4.2 暗黙的なフローを有効にする

**jwt.ms** テスト アプリケーションでは、暗黙的なフローが使用されます。 *マイ テスト アプリケーション*の登録で暗黙的なフローを有効にします。

重要

Microsoft では、使用可能な最も安全な認証フローを使用することをお勧めします。 この手順のテストに使用される認証フローでは、アプリケーションに対する高度な信頼が必要であり、他のフローには存在しないリスクを伴います。 この方法は、運用アプリに対するユーザーの認証には使用しないでください ([詳細を参照](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow))。

1. **[管理]** で、 **[認証]** を選択します。
2. [ **暗黙的な許可とハイブリッド フロー**] で、 **ID トークン (暗黙的およびハイブリッド フローに使用)** チェック ボックスをオンにします。
3. **保存**を選びます。

### 手順 5: Azure関数を保護する

カスタム認証拡張機能Microsoft Entraサーバー間フローを使用して、HTTP `Authorization` ヘッダーでAzure関数に送信されるアクセス トークンを取得します。 特に運用環境で関数をAzureに発行する場合は、承認ヘッダーで送信されたトークンを検証する必要があります。

Azure関数を保護するには、次の手順に従って、Microsoft Entra認証を統合し、受信トークンを *Azure Functions 認証イベント API* アプリケーション登録と検証します。

注

Azure関数アプリがカスタム認証拡張機能が登録されているテナントとは異なる Azure テナントでホストされている場合は、OpenID Connect アイデンティティプロバイダー の手順に進んでください。

1. [Azure ポータル](https://portal.azure.com)にサインインします。
2. 以前公開した関数アプリに移動して選択します。
3. 左側のメニューで [ **認証** ] を選択します。
4. [ **ID プロバイダーの追加] を選択します**。
5. ドロップダウン メニューから、ID プロバイダーとして **Microsoft** を選択します。
6. **[アプリの登録]**-&gt;**[アプリ登録の種類]** で **[このディレクトリ内の既存のアプリ登録を選択]** を選び、カスタム メール プロバイダーの登録時に前に作成した*Azure Functions 認証イベント API* アプリ登録を選びます。
7. アプリの **クライアント シークレット** の有効期限を追加します。
8. [ **認証されていない要求**] で、ID プロバイダーとして **[HTTP 401 Unauthorized** ] を選択します。
9. **[トークン ストア**] オプションの選択を解除します。
10. **Add** を選択して、Azure関数に認証を追加します。

[Image: 関数アプリに認証を追加する方法を示すスクリーンショット。]

#### 5.1 OpenID Connect ID プロバイダーの使用

Microsoft ID プロバイダーを構成した場合は、この手順をスキップします。 それ以外の場合、Azure関数が、カスタム認証拡張機能が登録されているテナントとは異なるテナントでホストされている場合は、次の手順に従って関数を保護します。

1. [Azure ポータル](https://portal.azure.com)にサインインし、前に発行した関数アプリに移動して選択します。
2. 左側のウィンドウで [ **認証** ] を選択します。
3. [ **ID プロバイダーの追加] を選択します**。
4. ID プロバイダーとして **OpenID Connect** を選択します。
5. Contoso Microsoft Entra ID。
6. [ **メタデータ] エントリ**で、ドキュメント URL に次の **URL を入力します**。 `{tenantId}`をMicrosoft Entraテナント ID に置き換え、`{tenantname}` を 'onmicrosoft.com' を持たないテナントの名前に置き換えます。

    ```http
    https://{tenantname}.ciamlogin.com/{tenantId}/v2.0/.well-known/openid-configuration
    ```
7. **App registration** で、*Azure Functions 認証イベント API* アプリ登録 以前に作成したアプリケーション ID (クライアント ID) を入力。
8. Microsoft Entra管理センターで、次の手順を実行します。

    1. *Azure Functions認証イベント API*のアプリ登録を、以前に作成したものから選択します。
    2. **[証明書とシークレット**&gt;**クライアント シークレット**&gt;**新しいクライアント シークレット**を選択します。
    3. クライアント シークレットの説明を追加します。
    4. シークレットの有効期限を選択するか、カスタムの有効期間を指定します。
    5. [**] を選択し、[**] を追加します。
    6. クライアント アプリケーション コードで使用する **シークレットの値** を記録します。 このページからの移動後は、このシークレットの値は "二度と表示されません"。
9. Azure関数に戻り、**App registration** で、**Client シークレット**を入力します。
10. **[トークン ストア**] オプションの選択を解除します。
11. OpenID Connect ID プロバイダーを追加するには、[ **追加]** を選択します。

### ステップ 6: アプリケーションをテストする

カスタム メール プロバイダーをテストするには、次の手順に従います。

1. 新しいプライベート ブラウザーを開き、次の URL に移動してサインインします。

    ```http
    https://{tenantname}.ciamlogin.com/{tenant-id}/oauth2/v2.0/authorize?client_id={App_to_sendotp_ID}&response_type=id_token&redirect_uri=https://jwt.ms&scope=openid&state=12345&nonce=12345
    ```
2. `{tenant-id}` は、テナント ID、テナント名、または検証済みドメイン名の 1 つに置き換えます。 たとえば、「 `contoso.onmicrosoft.com` 」のように入力します。
3. `{tenantname}` を "onmicrosoft.com" を除いたテナントの名前に置き換えます。
4. `{App_to_sendotp_ID}`を My Test アプリケーション登録 ID に置き換えます。
5. [電子メール ワンタイム パスコード アカウント](https://learn.microsoft.com/ja-jp/entra/external-id/one-time-passcode)を使用してサインインしていることを確認します。 次に、[ **コードの送信**] を選択します。 登録されたメール アドレスに送信されるコードが、上記で登録したカスタム プロバイダーを使用していることを確認します。

### 手順 7: Microsoft プロバイダーにフォールバックする

拡張機能 API 内でエラーが発生した場合、既定では Entra ID はユーザーに OTP を送信しません。 代わりに、エラー時の動作を Microsoft プロバイダーにフォールバックするように設定することができます。

これを有効にするには、次の要求を実行します。 `{customListenerObjectId}` を、先ほど記録したカスタム認証リスナー ID に置き換えます。

- *EventListener.ReadWrite.All* の委任されたアクセス許可が必要です。

```json
PATCH https://graph.microsoft.com/beta/identity/authenticationEventListeners/{customListenerOjectId}

{
    "@odata.type": "#microsoft.graph.onEmailOtpSendListener",
    "handler": {
        "@odata.type": "#microsoft.graph.onOtpSendCustomExtensionHandler",
        "configuration": {
            "behaviorOnError": {
                "@odata.type": "#microsoft.graph.fallbackToMicrosoftProviderOnError"
            }
        }
    }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/custom-extension-email-otp-send-data"} -->
## OnOtpSend イベント リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-email-otp-send-data
- Service: identity-platform
- Article date: 2025-05-20
- Summary: 外部 ID の顧客設定に対して OnOtpSend イベントを呼び出す、カスタム認証拡張機能に関するリファレンス ドキュメント。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

[電子メール ワンタイム パスコード (OTP) 送信](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-email-otp-get-started)イベントのカスタム 電子メール プロバイダーを構成するには、カスタム認証拡張機能を作成し、ユーザー フロー内の特定のポイントで呼び出します。 **OnOtpSend** イベントがアクティブになると、Microsoft Entra は、所有する指定した REST API にワンタイム パスコードを送信します。

その後、REST API は、選択したメール プロバイダー (Azure Communication Service や SendGrid など) を使用して、アドレス、電子メールの件名などのカスタム電子メール テンプレートでワンタイム パスコードを送信します。 この記事では、OnOtpSend イベントの REST API スキーマについて説明します。

### 外部 REST API への要求

Microsoft Entra ID で定義したカスタム認証拡張機能は、JSON ペイロードを使用して REST API への HTTP 呼び出しを行います。 JSON ペイロードには、ユーザーのメール アドレスとワンタイム パスコードが含まれています。 要求には、認証コンテキスト属性と、ユーザーがサインインしようとしているアプリケーションに関する情報も含まれます。

次の HTTP 要求は、Microsoft Entra が REST API を呼び出す方法を示しています。 この HTTP 要求は、Microsoft Entra からの要求をシミュレートすることで、REST API をデバッグするために使用できます。

```http
POST https://example.azureWebsites.net/api/functionName

Content-Type: application/json

[Request payload]
```

次の JSON ドキュメントでは、要求ペイロードの例を示します。

```json
{
    "type": "microsoft.graph.authenticationEvent.emailOtpSend",
    "source": "/tenants/ffff5f5f-aa6a-bb7b-cc8c-dddddd9d9d9d/applications/bbbbbbbb-cccc-dddd-2222-333333333333",
    "data": {
        "@odata.type": "microsoft.graph.onOtpSendCalloutData",
        "otpContext": {
            "identifier": "someone@example.com",
            "oneTimeCode": "12345678"
        },
        "tenantId": "aaaabbbb-0000-cccc-1111-dddd2222eeee",
        "authenticationEventListenerId": "00001111-aaaa-2222-bbbb-3333cccc4444",
        "customAuthenticationExtensionId": "11112222-bbbb-3333-cccc-4444dddd5555",
        "authenticationContext": {
            "correlationId": "aaaa0000-bb11-2222-33cc-444444dddddd",
            "client": {
                "ip": "192.168.0.0",
                "locale": "en-us",
                "market": "en-us"
            },
            "protocol": "OAUTH2.0",
            "requestType": "signUp",
            "clientServicePrincipal": {
                "id": "aaaaaaaa-bbbb-cccc-1111-222222222222",
                "appId": "00001111-aaaa-2222-bbbb-3333cccc4444",
                "appDisplayName": "My Test application",
                "displayName": "My Test application"
            },
            "resourceServicePrincipal": {
                "id": "aaaaaaaa-bbbb-cccc-1111-222222222222",
                "appId": "00001111-aaaa-2222-bbbb-3333cccc4444",
                "appDisplayName": "My Test application",
                "displayName": "My Test application"
            }
        }
    }
}
```

#### 外部 REST API からの応答

Microsoft Entra ID は、次の HTTP で REST API 応答を受け取ります。

```http
HTTP/1.1 200 OK

Content-Type: application/json

[JSON document]
```

HTTP 応答で、次の JSON ドキュメントを指定します。

```json
{
    "data": {
        "@odata.type": "microsoft.graph.OnOtpSendResponseData",
        "actions": [
            {
                "@odata.type": "microsoft.graph.OtpSend.continueWithDefaultBehavior"
            }
        ]
    }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/custom-extension-onattributecollectionstart-retrieve-return-data"} -->
## OnAttributeCollectionStart イベント リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-onattributecollectionstart-retrieve-return-data
- Service: identity-platform
- Article date: 2025-09-16
- Summary: 外部 ID 顧客構成の OnAttributeCollectionStart イベントを呼び出すカスタム認証拡張機能のリファレンス ドキュメント。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

顧客のセルフサービス サインアップ ユーザー フローのサインアップ エクスペリエンスを変更するには、カスタム認証拡張機能を作成し、ユーザー フロー内の特定のポイントで呼び出します。 OnAttributeCollectionStart イベントは、属性コレクション ページがレンダリングされる前に、属性コレクション ステップの開始時に発生します。 このイベントを使用すると、ユーザーから属性を収集する前にアクションを定義できます。 たとえば、ユーザーがフェデレーション ID または電子メールに基づいてサインアップ フローを続行するのをブロックしたり、指定した値を持つ属性を事前入力したりできます。 次のアクションを構成できます。

- **continueWithDefaultBehavior** - 属性コレクション ページを通常どおりにレンダリングします。
- **setPreFillValues** - サインアップ フォームの属性を事前入力します。
- **showBlockPage** - エラー メッセージを表示し、ユーザーのサインアップをブロックします。

この記事では、OnAttributeCollectionStart イベントの REST API スキーマについて説明します。 (関連記事「 [OnAttributeCollectionSubmit イベントのカスタム拡張機能](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-onattributecollectionsubmit-reference)」も参照してください)。

### REST API スキーマ

属性コレクション開始イベント用の独自の REST API を開発するには、次の REST API データ コントラクトを使用します。 スキーマは、要求ハンドラーと応答ハンドラーを設計するコントラクトを記述します。

Microsoft Entra ID のカスタム認証拡張機能は、JSON ペイロードを使用して REST API への HTTP 呼び出しを行います。 JSON ペイロードには、ユーザー プロファイル データ、認証コンテキスト属性、およびユーザーがサインインするアプリケーションに関する情報が含まれます。 JSON 属性を使用して、API によって追加のロジックを実行できます。

#### 外部 REST API への要求

REST API への要求は、次に示す形式です。 この例では、要求には、組み込みの属性 (givenName と companyName) とカスタム属性 (universityGroups、graduationYear、onMailingList) と共にユーザー ID 情報が含まれています。

要求には、セルフサービス サインアップ時に収集のためにユーザー フローで選択されたユーザー属性が含まれます。これには、組み込み属性 (givenName や companyName など) や [、既に定義されているカスタム属性](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-define-custom-attributes) (universityGroups、graduationYear、onMailingList など) が含まれます。 REST API で新しい属性を追加することはできません。

要求にはユーザー ID も含まれます。これには、サインアップに検証済みの資格情報として使用された場合のユーザーの電子メールも含まれます。 パスワードは送信されません。

開始要求の属性には、既定値が含まれています。 複数の値を持つ属性の場合、値はコンマ区切りの文字列として送信されます。 属性はまだユーザーから収集されていないため、ほとんどの属性には値が割り当てられません。 次の HTTP 要求は、Microsoft Entra が REST API を呼び出す方法を示しています。

```http
POST https://example.azureWebsites.net/api/functionName

Content-Type: application/json

[Request payload]
```

次の JSON ドキュメントでは、要求ペイロードの例を示します。

```json
{
  "type": "microsoft.graph.authenticationEvent.attributeCollectionStart",
  "source": "/tenants/aaaabbbb-0000-cccc-1111-dddd2222eeee/applications/<resourceAppguid>",
  "data": {
    "@odata.type": "microsoft.graph.onAttributeCollectionStartCalloutData",
    "tenantId": "aaaabbbb-0000-cccc-1111-dddd2222eeee",
    "authenticationEventListenerId": "00001111-aaaa-2222-bbbb-3333cccc4444",
    "customAuthenticationExtensionId": "11112222-bbbb-3333-cccc-4444dddd5555",
    "authenticationContext": {
        "correlationId": "<GUID>",
        "client": {
            "ip": "30.51.176.110",
            "locale": "en-us",
            "market": "en-us"
        },
        "protocol": "OAUTH2.0",
        "clientServicePrincipal": {
            "id": "<Your Test Applications servicePrincipal objectId>",
            "appId": "<Your Test Application App Id>",
            "appDisplayName": "My Test application",
            "displayName": "My Test application"
        },
        "resourceServicePrincipal": {
            "id": "<Your Test Applications servicePrincipal objectId>",
            "appId": "<Your Test Application App Id>",
            "appDisplayName": "My Test application",
            "displayName": "My Test application"
        }
    },
    "userSignUpInfo": {
      "attributes": {
        "givenName": {
          "@odata.type": "microsoft.graph.stringDirectoryAttributeValue",
          "value": "Larissa Price",
          "attributeType": "builtIn"
        },
        "companyName": {
          "@odata.type": "microsoft.graph.stringDirectoryAttributeValue",
          "value": "Contoso University",
          "attributeType": "builtIn"
        },
        "extension_<appid>_universityGroups": {
          "@odata.Type": "microsoft.graph.stringDirectoryAttributeValue",
          "value": "Alumni,Faculty",
          "attributeType": "directorySchemaExtension"
        },
        "extension_<appid>_graduationYear": {
          "@odata.type": "microsoft.graph.int64DirectoryAttributeValue",
          "value": 2010,
          "attributeType": "directorySchemaExtension"
        },
        "extension_<appid>_onMailingList": {
          "@odata.type": "microsoft.graph.booleanDirectoryAttributeValue",
          "value": false,
          "attributeType": "directorySchemaExtension"
        }
      },
      "identities": [
        {
          "signInType": "email",
          "issuer": "contoso.onmicrosoft.com",
          "issuerAssignedId": "larissa.price@contoso.onmicrosoft.com"
        }
      ]
    }
  }
}
```

#### 外部 REST API からの応答

応答値の型は、要求値の型と一致します。次に例を示します。

- 要求に`graduationYear`の`@odata.type`を持つ属性`int64DirectoryAttributeValue`が含まれている場合、応答には、`graduationYear`などの整数値を持つ`2010`属性を含める必要があります。
- 要求にコンマ区切り文字列として指定された複数の値を持つ属性が含まれている場合、応答にはコンマ区切り文字列の値が含まれている必要があります。

Microsoft Entra ID は、次の形式の REST API 応答を受け取ります。

```http
HTTP/1.1 200 OK

Content-Type: application/json

[JSON document]
```

HTTP 応答で、次のいずれかの JSON ドキュメントを指定します。 **continueWithDefaultBehavior** アクションは、外部 REST API が継続応答を返していることを指定します。

```json
{
  "data": {
    "@odata.type": "microsoft.graph.onAttributeCollectionStartResponseData",
    "actions": [
      {
        "@odata.type": "microsoft.graph.attributeCollectionStart.continueWithDefaultBehavior"
      }
    ]
  }
}
```

**setPrefillValues** アクションは、外部 REST API が既定値を持つプリフィル属性への応答を返すように指定します。 REST API で新しい属性を追加することはできません。 返されるが、属性コレクションの一部ではない追加の属性は無視されます。

```json
{
  "data": {
    "@odata.type": "microsoft.graph.onAttributeCollectionStartResponseData",
    "actions": [
      {
        "@odata.type": "microsoft.graph.attributeCollectionStart.setPrefillValues",
        "inputs": {
          "key1": "value1,value2,value3",
          "key2": true
        }
      }
    ]
  }
}
```

**showBlockPage** アクションは、外部 REST API がブロック応答を返していることを指定します。

```json
{
  "data": {
    "@odata.type": "microsoft.graph.onAttributeCollectionStartResponseData",
    "actions": [
      {
        "@odata.type": "microsoft.graph.attributeCollectionStart.showBlockPage",
        "title": "Hold tight...",
        "message": "Your access request is already processing. You'll be notified when your request has been approved."
      }
    ]
  }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/custom-extension-onattributecollectionsubmit-retrieve-return-data"} -->
## OnAttributeCollectionSubmit イベント リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-onattributecollectionsubmit-retrieve-return-data
- Service: identity-platform
- Article date: 2025-09-16
- Summary: 外部 ID の顧客構成に対して OnAttributeCollectionSubmit イベントを呼び出すカスタム認証拡張機能のリファレンス ドキュメント。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

顧客のセルフサービス サインアップ ユーザー フローのサインアップ エクスペリエンスを変更するには、カスタム認証拡張機能を作成し、ユーザー フロー内の特定のポイントで呼び出します。 OnAttributeCollectionSubmit イベントは、ユーザーが属性を入力して送信した後に発生し、ユーザーが提供する情報を検証するために使用できます。 たとえば、招待コードまたはパートナー番号を検証したり、アドレス形式を変更したり、ユーザーが続行したり、検証またはブロック ページを表示したりできます。 次のアクションを構成できます。

- **continueWithDefaultBehavior** - サインアップ フローを続行します。
- **modifyAttributeValues** - サインアップ フォームでユーザーが送信した値を上書きします。
- **showValidationError** - 送信された値に基づいてエラーを返します。
- **showBlockPage** - エラー メッセージを表示し、ユーザーのサインアップをブロックします。

この記事では、OnAttributeCollectionSubmit イベントの REST API スキーマについて説明します。 (関連記事「 [OnAttributeCollectionStart イベントのカスタム拡張機能](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-onattributecollectionstart-reference)」も参照してください)。

### REST API スキーマ

属性コレクション送信イベント用の独自の REST API を開発するには、次の REST API データ コントラクトを使用します。 スキーマは、要求ハンドラーと応答ハンドラーを設計するコントラクトを記述します。

Microsoft Entra ID のカスタム認証拡張機能は、JSON ペイロードを使用して REST API への HTTP 呼び出しを行います。 JSON ペイロードには、ユーザー プロファイル データ、認証コンテキスト属性、およびユーザーがサインインするアプリケーションに関する情報が含まれます。 JSON 属性を使用して、API によって追加のロジックを実行できます。

#### 外部 REST API への要求

REST API への要求は、次の例に示す形式です。 この例では、要求には、組み込みの属性 (givenName と companyName) とカスタム属性 (universityGroups、graduationYear、onMailingList) と共にユーザー ID 情報が含まれています。

要求には、セルフサービス サインアップ時にコレクション用にユーザー フローで選択されたユーザー属性が含まれます。 組み込みの属性 (givenName や companyName など) と [、既に定義されているカスタム属性](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-define-custom-attributes) (universityGroups、graduationYear、onMailingList など) が含まれます。 REST API で新しい属性を追加することはできません。

要求にはユーザー ID も含まれます。これには、サインアップに検証済みの資格情報として使用された場合のユーザーの電子メールも含まれます。 パスワードは送信されません。 複数の値を持つ属性の場合、値はコンマ区切りの文字列として送信されます。 次の HTTP 要求は、Microsoft Entra が REST API を呼び出す方法を示しています。

```http
POST https://example.azureWebsites.net/api/functionName

Content-Type: application/json

[Request payload]
```

次の JSON ドキュメントでは、要求ペイロードの例を示します。

```json
{
  "type": "microsoft.graph.authenticationEvent.attributeCollectionSubmit",
  "source": "/tenants/aaaabbbb-0000-cccc-1111-dddd2222eeee/applications/<resourceAppguid>",
  "data": {
    "@odata.type": "microsoft.graph.onAttributeCollectionSubmitCalloutData",
    "tenantId": "aaaabbbb-0000-cccc-1111-dddd2222eeee",
    "authenticationEventListenerId": "00001111-aaaa-2222-bbbb-3333cccc4444",
    "customAuthenticationExtensionId": "11112222-bbbb-3333-cccc-4444dddd5555",
    "authenticationContext": {
        "correlationId": "<GUID>",
        "client": {
            "ip": "30.51.176.110",
            "locale": "en-us",
            "market": "en-us"
        },
        "protocol": "OAUTH2.0",
        "clientServicePrincipal": {
            "id": "<Your Test Applications servicePrincipal objectId>",
            "appId": "<Your Test Application App Id>",
            "appDisplayName": "My Test application",
            "displayName": "My Test application"
        },
        "resourceServicePrincipal": {
            "id": "<Your Test Applications servicePrincipal objectId>",
            "appId": "<Your Test Application App Id>",
            "appDisplayName": "My Test application",
            "displayName": "My Test application"
        }
    },
    "userSignUpInfo": {
      "attributes": {
        "givenName": {
          "@odata.type": "microsoft.graph.stringDirectoryAttributeValue",
          "value": "Larissa Price",
          "attributeType": "builtIn"
        },
        "companyName": {
          "@odata.type": "microsoft.graph.stringDirectoryAttributeValue",
          "value": "Contoso University",
          "attributeType": "builtIn"
        },
        "extension_<appid>_universityGroups": {
          "@odata.Type": "microsoft.graph.stringDirectoryAttributeValue",
          "value": "Alumni,Faculty",
          "attributeType": "directorySchemaExtension"
        },
        "extension_<appid>_graduationYear": {
          "@odata.type": "microsoft.graph.int64DirectoryAttributeValue",
          "value": 2010,
          "attributeType": "directorySchemaExtension"
        },
        "extension_<appid>_onMailingList": {
          "@odata.type": "microsoft.graph.booleanDirectoryAttributeValue",
          "value": false,
          "attributeType": "directorySchemaExtension"
        }
      },
      "identities": [
        {
          "signInType": "email",
          "issuer": "contoso.onmicrosoft.com",
          "issuerAssignedId": "larissa.price@contoso.onmicrosoft.com"
        }
      ]
    }
  }
}
```

#### 外部 REST API からの応答

応答値の型は、要求値の型と一致します。次に例を示します。

- 要求に`graduationYear`の`@odata.type`を持つ属性`int64DirectoryAttributeValue`が含まれている場合、応答には、`graduationYear`などの整数値を持つ`2010`属性を含める必要があります。
- 要求にコンマ区切り文字列として指定された複数の値を持つ属性が含まれている場合、応答にはコンマ区切り文字列の値が含まれている必要があります。

Microsoft Entra ID は、次の形式の REST API 応答を受け取ります。

```http
HTTP/1.1 200 OK

Content-Type: application/json

[JSON document]
```

HTTP 応答で、次のいずれかの JSON ドキュメントを指定します。 **continueWithDefaultBehavior** アクションは、外部 REST API が継続応答を返していることを指定します。

```json
{
  "data": {
    "@odata.type": "microsoft.graph.onAttributeCollectionSubmitResponseData",
    "actions": [
      {
        "@odata.type": "microsoft.graph.attributeCollectionSubmit.continueWithDefaultBehavior"
      }
    ]
  }
}
```

**modifyAttributeValues** アクションは、属性の収集後に、外部 REST API が属性を変更し、既定値でオーバーライドする応答を返すように指定します。 REST API で新しい属性を追加することはできません。 返されるが、属性コレクションの一部ではない追加の属性は無視されます。

```json
{
  "data": {
    "@odata.type": "microsoft.graph.onAttributeCollectionSubmitResponseData",
    "actions": [
      {
        "@odata.type": "microsoft.graph.attributeCollectionSubmit.modifyAttributeValues",
        "attributes": {
          "key1": "value1,value2,value3",
          "key2": true
        }
      }
    ]
  }
}
```

**showBlockPage** アクションは、外部 REST API がブロック応答を返していることを指定します。

```json
{
  "data": {
    "@odata.type": "microsoft.graph.onAttributeCollectionSubmitResponseData",
    "actions": [
      {
        "@odata.type": "microsoft.graph.attributeCollectionSubmit.showBlockPage",
        "title": "Hold tight...",
        "message": "Your access request is already processing. You'll be notified when your request has been approved."
      }
    ]
  }
}
```

**showValidationError** アクションは、REST API が検証エラーと適切なメッセージと状態コードを返していることを指定します。

```json
{
  "data": {
    "@odata.type": "microsoft.graph.onAttributeCollectionSubmitResponseData",
    "actions": [
      {
        "@odata.type": "microsoft.graph.attributeCollectionSubmit.showValidationError",
        "message": "Please fix the below errors to proceed.",
        "attributeErrors": {
          "city": "City cannot contain any numbers",
          "extension_<appid>_graduationYear": "Graduation year must be at least 4 digits"
        }
      }
    ]
  }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/custom-extension-overview"} -->
## カスタム認証拡張機能の概要 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-overview
- Service: identity-platform
- Article date: 2025-06-25
- Summary: Microsoft Entra カスタム認証拡張機能を使用して、REST API または送信 Webhook によるユーザーのサインイン エクスペリエンスをカスタマイズします。

Microsoft Entra ID 認証パイプラインは、ユーザー資格情報の検証、条件付きアクセス ポリシー、多要素認証、セルフサービス パスワード リセットなど、いくつかの組み込みの認証イベントで構成されます。

Microsoft Entra カスタム認証拡張機能を使用すると、認証フロー内の特定のポイントで独自のビジネス ロジックを使用して認証フローを拡張できます。 カスタム認証拡張機能は、基本的にイベント リスナーであり、アクティブ化されると、ワークフロー アクションを定義する REST API エンドポイントへの HTTP 呼び出しを行います。

たとえば、カスタム クレーム プロバイダーを使用して、トークンが発行される前に外部ユーザー データをセキュリティ トークンに追加できます。 属性コレクション ワークフローを追加して、サインアップ時にユーザーが入力した属性を検証できます。 この記事では、Microsoft Entra ID カスタム認証拡張機能の概要について説明します。

[Microsoft Entra カスタム認証拡張機能の概要](https://youtu.be/ZU90avf0Qyc?si=Gf77u4HS_5uw6Qjp)ビデオでは、カスタム認証拡張機能の主な機能の概要を説明します。

### コンポーネントの概要

構成する必要があるコンポーネントは 2 つあります。Microsoft Entra のカスタム認証拡張機能と REST API です。 カスタム認証拡張機能は、REST API エンドポイント、REST API を呼び出すタイミング、および REST API を呼び出す資格情報を指定します。

このビデオでは、Microsoft Entra カスタム認証拡張機能の構成について詳しく説明し、最適な実装のためのベスト プラクティスと貴重なヒントを提供します。

### サインインの流れ

次の図は、カスタム認証拡張機能と統合されたサインイン フローを示しています。

[Image: 外部ソースからの要求で拡張されているトークンを示す図。]

1. ユーザーがアプリにサインインしようとすると、Microsoft Entra サインイン ページにリダイレクトされます。
2. ユーザーが認証で特定の手順を完了すると、**イベント リスナー**がトリガーされます。
3. **カスタム認証拡張機能**は、**REST API エンドポイント**に HTTP 要求を送信します。 要求には、イベント、ユーザー プロファイル、セッション データ、およびその他のコンテキスト情報に関する情報が含まれています。
4. **REST API** はカスタム ワークフローを実行します。
5. **REST API** は Microsoft Entra ID に HTTP 応答を返します。
6. Microsoft Entra の**カスタム拡張機能**は応答を処理し、イベントの種類と HTTP 応答ペイロードに基づいて認証をカスタマイズします。
7. **アプリ**に**トークン**が返されます。

### REST API エンドポイント

イベントがトリガーされると、Microsoft Entra ID は所有する REST API エンドポイントを呼び出します。 REST API にはパブリックにアクセスできる必要があります。 これは、Azure Functions、Azure App Service、Azure Logic Apps、または他のパブリックに利用可能な API エンドポイントを使用してホストできます。

REST API の開発とデプロイには、任意のプログラミング言語、フレームワーク、またはコードなしのコードなしのソリューション (Azure Logic Apps など) を柔軟に使用できます。 簡単な方法で作業を開始するには、Azure 関数の使用を検討してください。 これにより、最初に仮想マシン (VM) を作成したり、Web アプリケーションを発行したりする必要なく、サーバーレス環境でコードを実行できます。

REST API で次の処理を行う必要があります。

- REST API 呼び出しを保護するためのトークン検証。
- ビジネス ロジック
- データとアクションの種類を返す
- HTTP 要求スキーマと応答スキーマの受信と送信の検証。
- 監査とログ記録。
- 可用性、パフォーマンス、およびセキュリティ制御。

このビデオでは、コードを記述せずに、Azure Logic Apps で認証拡張機能 REST API エンドポイントを作成する方法について説明します。 Azure Logic App を使用すると、ユーザーはビジュアル デザイナーを使用してワークフローを構築できます。 このビデオでは、検証メールのカスタマイズについて説明し、カスタム要求プロバイダーを含むすべての種類のカスタム認証拡張機能に適用されます。

#### 要求ペイロード

REST API への要求には、イベント、ユーザー プロファイル、認証要求データ、およびその他のコンテキスト情報に関する詳細を含む JSON ペイロードが含まれています。 JSON ペイロード内の属性を使用して、API でロジックを実行できます。

たとえば、 トークン発行開始 イベントでは、要求ペイロードにユーザーの一意識別子が含まれる場合があり、独自のデータベースからユーザー プロファイルを取得できます。 要求ペイロード データは、イベント ドキュメントで指定されているスキーマに従う必要があります。

#### データとアクションの種類を返す

Web API は、ビジネス ロジックを使用してワークフローを実行した後、認証プロセスの続行方法を Microsoft Entra に指示する **アクションの種類** を返す必要があります。

たとえば、 属性コレクションの開始 イベントと 属性コレクション送信 イベントの場合、Web API によって返される **アクションの種類** は、アカウントをディレクトリに作成できるか、検証エラーを表示できるか、サインアップ フローを完全にブロックできるかを示します。

REST API 応答には、データが含まれる場合があります。 たとえば、 on トークン発行開始 イベントでは、セキュリティ トークンにマップできる一連の属性を提供できます。

#### REST API を保護する

カスタム認証拡張機能と REST API 間の通信を適切にセキュリティで保護するには、複数のセキュリティ制御を適用する必要があります。

1. カスタム認証拡張機能が REST API を呼び出すと、Microsoft Entra ID によって発行されたベアラー トークンを含む HTTP `Authorization` ヘッダーが送信されます。
2. ベアラー トークンには、`appid` または `azp` 要求が含まれています。 それぞれの要求に `99045fe1-7639-4a75-9d4a-577b6ca3810f`値が含まれていることを検証します。 この値により、Microsoft Entra ID で REST API が確実に呼び出されます。
    1. **V1** アプリケーションの場合は、`appid` 要求を検証します。
    2. **V2** アプリケーションの場合は、`azp` 要求を検証します。
3. ベアラー トークン `aud` 対象ユーザー要求には、関連付けられているアプリケーション登録の ID が含まれています。 REST API エンドポイントでは、その特定の対象ユーザーに対してベアラー トークンが発行されていることを検証する必要があります。
4. ベアラー トークン `iss`発行者のクレームには、Microsoft Entra 発行者の URL が含まれています。 テナントの構成に応じて、発行者の URL は次のいずれかになります。
    - 従業員: `https://login.microsoftonline.com/{tenantId}/v2.0`。
    - お客様: `https://{domainName}.ciamlogin.com/{tenantId}/v2.0`。

### カスタム認証イベントの種類

このセクションでは、Microsoft Entra ID の従業員と外部テナントで使用できるカスタム認証拡張機能イベントの一覧を示します。 イベントの詳細については、それぞれのドキュメントを参照してください。

| 出来事 | 従業員テナント | 外部テナント |
| --- | --- | --- |
| トークン発行の開始 |  |  |
| 属性収集の開始 |  |  |
| 属性コレクションの送信 |  |  |
| ワンタイム パスコード送信 |  |  |
| アカウントの回復 (追加のクレーム検証) |  |  |

#### トークン発行の開始

トークン発行開始イベント **OnTokenIssuanceStart** は、トークンがアプリケーションに発行されるときにトリガーされます。 これは、 [カスタム クレーム プロバイダー](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-claims-provider-overview)内で設定されるイベントの種類です。 カスタム クレーム プロバイダーは、REST API を呼び出して外部システムから要求をフェッチするカスタム認証拡張機能です。 カスタム クレーム プロバイダーは、外部システムからのクレームをトークンにマップします。また、プロバイダーはディレクトリ内の 1 つまたは複数のアプリケーションに割り当てることができます。

#### 属性コレクションの開始

[属性コレクションの開始](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-attribute-collection) イベントをカスタム認証拡張機能と共に使用して、ユーザーから属性を収集する前にロジックを追加できます。 **OnAttributeCollectionStart** イベントは、属性収集ページがレンダリングされる前の、属性収集ステップの開始時に発生します。 このイベントにより、値の事前入力やブロッキング エラーの表示などのアクションを追加できます。

#### 属性コレクションを提出する

[属性コレクションの送信](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-attribute-collection) イベントは、カスタム認証拡張機能と共に使用して、ユーザーから属性を収集した後にロジックを追加できます。 **OnAttributeCollectionSubmit** イベントは、ユーザーが属性を入力して送信した後にトリガーされ、エントリの検証や属性の変更などのアクションを追加できます。

#### ワンタイムパスコードを送信する

**OnOtpSend** イベントは、ワンタイム パスコード電子メールがアクティブになるとトリガーされます。 REST [API を呼び出して、独自の電子メール プロバイダーを使用](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-email-otp-get-started)できます。 このイベントを使用すると、メール アドレスでサインアップする、メールワンタイム パスコード (電子メール OTP) でサインインする、メール OTP を使用してパスワードをリセットする、または多要素認証 (MFA) に電子メール OTP を使用するユーザーに、カスタマイズされた電子メールを送信できます。

**OnOtpSend** イベントがアクティブになると、Microsoft Entra は、所有する指定した REST API にワンタイム パスコードを送信します。 その後、REST API は、選択した電子メール プロバイダー (Azure Communication Service や SendGrid など) を使用して、アドレス、電子メールの件名からカスタム電子メール テンプレートを使用してワンタイム パスコードを送信し、ローカライズもサポートします。

#### アカウントの回復 (追加の要求検証)

**OnVerifiedIdClaimValidation** イベントは、ユーザーが検証済み ID 要求を提示して ID を再確立すると、[アカウントの回復](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-account-recovery-overview)中にトリガーされます。 アカウントの回復にカスタム認証拡張機能を使用する主な理由は、回復を要求するユーザーが、有効な人間だけでなく、実際の従業員であることを確認することです。 ユーザーが検証済み ID を提示すると、Microsoft Entraは資格情報からカスタム認証拡張機能に要求を渡します。 その後、REST API は、これらの要求を人事システムや従業員レコード データベースなどの権限のあるデータ ソースと比較し、合格または失敗の決定を返すことができます。

アカウント回復プロファイルを Eval モードから運用モードに移行する場合は、カスタム認証拡張機能を使用することを強くお勧めします。 組み込みの名と姓の一致は、大規模なユーザー グループでは十分に信頼性が高くなく、ごく少数のユーザーにのみ使用する必要があります。

詳細については、「 [アカウント回復要求の検証用のカスタム認証拡張機能を作成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-custom-authentication-extension-account-recovery)」を参照してください。 このイベントの種類では、テナントごとに 1 つのカスタム認証拡張機能のみが許可されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/custom-extension-tokenissuancestart-configuration"} -->
## OnTokenIssuanceStart イベントのカスタム クレーム プロバイダーを構成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-configuration
- Service: identity-platform
- Article date: 2025-05-04
- Summary: Microsoft Entra IDでトークン発行開始イベントのカスタム クレーム プロバイダーを構成する方法について説明します。 トークンを発行する前に、カスタム クレームをトークンに追加できます。

この記事では、 [トークン発行開始イベント](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-claims-provider-overview#token-issuance-start-event-listener)用にカスタム クレーム プロバイダーを構成する方法について説明します。 既存の Azure Functions REST API を使用して、カスタム認証エクステンションを登録し、REST API から解析が期待される属性を追加します。 カスタム認証拡張機能をテストするため、サンプルの OpenID Connect アプリケーションを登録してトークンを取得し、クレームを表示します。

このビデオでは、カスタム クレーム プロバイダーを使用して外部システムからの要求をセキュリティ トークンMicrosoft Entraマッピングする手順について説明します。

### 前提条件

- Azure Functionsを作成できるAzure サブスクリプション。 既存のAzure アカウントをお持ちでない場合は、[無料試用版](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)にサインアップするか、[Visual Studio サブスクリプション](https://visualstudio.microsoft.com/subscriptions/)特典を使用して、[アカウント](https://account.windowsazure.com/Home/Index)を作成します。
- Azure Functionsにデプロイされたトークン発行イベント用に構成された HTTP トリガー関数。 お持ちでない場合は、Azure Functionsでトークン発行開始イベント用の REST API を作成します。
- [カスタム認証拡張機能の概要](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-overview)で説明されている概念の基本的な理解。
- Microsoft Entra ID テナント。 この攻略ガイドには、顧客または従業員のどちらかのテナントを使用できます。
    - 外部テナントの場合は、 [サインアップとサインインのユーザー フローを使用します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)。

### 手順 1: カスタム認証拡張機能を登録する

次に、Azure関数を呼び出すためにMicrosoft Entra IDによって使用されるカスタム認証拡張機能を構成します。 カスタム認証拡張機能には、REST API エンドポイントに関する情報、REST API から解析するクレーム、REST API に対する認証方法が含まれています。 カスタム認証拡張機能を Azure Function アプリに登録するには、次の手順に従います。

注

最大 100 個のカスタム拡張機能ポリシーを使用できます。

## [Azure Portal](#tab/azure-portal)
#### カスタム認証拡張機能を登録する

1. [Azure ポータル](https://portal.azure.com)に少なくとも [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer) および [認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)としてサインインします。
2. **Microsoft Entra ID** を検索して選択し、 **Enterprise アプリケーション**を選択します。
3. [ **カスタム認証拡張機能**] を選択し、[ **カスタム拡張機能の作成**] を選択します。
4. **[基本**] で、**TokenIssuanceStart** イベントの種類を選択し、[**次へ**] を選択します。
5. **エンドポイント構成**で、次のプロパティを入力します。
    - **名前** - カスタム認証拡張機能の名前。 たとえば、 *トークン発行イベント*です。
    - **ターゲット URL** - Azure 関数の URL の `{Function_Url}`。 Azure Function アプリの **Overview** ページに移動し、作成した関数を選択します。 [関数の **概要** ] ページで、[ **関数 URL の取得** ] を選択し、コピー アイコンを使用して **customauthenticationextension\_extension (システム キー)** URL をコピーします。
    - **説明** - カスタム認証拡張機能の説明。
6. **次へ**を選択します。
7. **API 認証**で、[**新しいアプリ登録の作成**] オプションを選択して、*関数アプリ*を表すアプリ登録を作成します。
8. アプリに、例えば**Azure Functions 認証イベント API**のような名前を付けます。
9. **次へ**を選択します。
10. **クレーム**には、カスタム認証拡張機能がREST APIから解析してトークンにマージする属性を入力します。 次のクレームを追加します。
    - 生年月日
    - カスタムロール
    - ApiVersion
    - CorrelationId
11. [ **次へ**] を選択し、[ **作成**] を選択します。これにより、カスタム認証拡張機能と関連付けられているアプリケーションの登録が登録されます。
12. Azure Function アプリでの認証を構成するために、**API 認証** の下にある **App ID** に注意してください。

## [Microsoft Graph](#tab/microsoft-graph)
#### アプリケーションの登録

1. カスタム認証拡張機能を管理するテナントがホーム テナントであるアカウントを使用して [Graph Explorer](https://aka.ms/ge) にサインインします。 このアカウントには、テナントでアプリケーション登録を作成および管理するための特権が必要です。
2. 次の要求を実行します。

    ```http
    POST https://graph.microsoft.com/v1.0/applications
    Content-type: application/json
    
    {
        "displayName": "authenticationeventsAPI"
    }
    ```
3. 応答から、新しく作成されたアプリ登録の **ID** と **appId** の値を記録します。 この記事では、これらの値はそれぞれ `{authenticationeventsAPI_ObjectId}` および `{authenticationeventsAPI_AppId}` として参照されています。

#### authenticationeventsAPI アプリ登録用のサービス プリンシパルをテナントに作成します。

Graph エクスプローラーで、次の要求を実行します。 `{authenticationeventsAPI_AppId}`を、前の手順で記録した **appId** の値に置き換えます。

```http
POST https://graph.microsoft.com/v1.0/servicePrincipals
Content-type: application/json
    
{
    "appId": "{authenticationeventsAPI_AppId}"
}
```

#### アプリ ID URI、アクセス トークンのバージョン、必要なリソース アクセスを設定する

新しく作成したアプリケーションを更新して、アプリケーション ID URI の値、アクセス トークンのバージョン、必要なリソース アクセスを設定します。

Graph エクスプローラーで、次の要求を実行します。

- *identifierUris* プロパティでアプリケーション ID URI 値を設定します。 `{Function_Url_Hostname}` を、前に記録した `{Function_Url}` のホスト名に置き換えます。
- `{authenticationeventsAPI_AppId}` の値を、先ほど記録した **appId** に設定します。
- 値の例が `api://authenticationeventsAPI.azurewebsites.net/00001111-aaaa-2222-bbbb-3333cccc4444`。 この値は、 `{functionApp_IdentifierUri}`の代わりにこの記事の後半で使用するのでメモしておきます。

```http
POST https://graph.microsoft.com/v1.0/applications/{authenticationeventsAPI_ObjectId}
Content-type: application/json

{
"identifierUris": [
    "api://{Function_Url_Hostname}/{authenticationeventsAPI_AppId}"
],    
"api": {
    "requestedAccessTokenVersion": 2,
    "acceptMappedClaims": null,
    "knownClientApplications": [],
    "oauth2PermissionScopes": [],
    "preAuthorizedApplications": []
},
"requiredResourceAccess": [
    {
        "resourceAppId": "00000003-0000-0000-c000-000000000000",
        "resourceAccess": [
            {
                "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
                "type": "Role"
            }
        ]
    }
]
}
```

#### カスタム認証拡張機能を登録する

カスタム認証拡張機能を登録するには、Azure関数のアプリ登録と、Azure関数エンドポイント `{Function_Url}`に関連付けます。

1. Graph エクスプローラーで、次の要求を実行します。 `{Function_Url}`をAzure関数アプリのホスト名に置き換えます。 `{functionApp_IdentifierUri}` は、前のステップで使った identifierUri に置き換えます。

    - *CustomAuthenticationExtension.ReadWrite.All* の委任されたアクセス許可が必要です。

    ```http
    POST https://graph.microsoft.com/beta/identity/customAuthenticationExtensions
    Content-type: application/json
    
    {
        "@odata.type": "#microsoft.graph.onTokenIssuanceStartCustomExtension",
        "displayName": "onTokenIssuanceStartCustomExtension",
        "description": "Fetch additional claims from custom user store",
        "endpointConfiguration": {
            "@odata.type": "#microsoft.graph.httpRequestEndpoint",
            "targetUrl": "{Function_Url}"
        },
        "authenticationConfiguration": {
            "@odata.type": "#microsoft.graph.azureAdTokenAuthentication",
            "resourceId": "{functionApp_IdentifierUri}"
        },
        "claimsForTokenConfiguration": [
            {
                "claimIdInApiResponse": "DateOfBirth"
            },
            {
                "claimIdInApiResponse": "CustomRoles"
            }
        ]
    }
    ```
2. 作成されたカスタム クレーム プロバイダー オブジェクトの `id` 値を記録します。 この値は、このチュートリアルの後半で `{customExtensionObjectId}`の代わりに使用します。

---

#### 1.2 管理者の同意の付与

カスタム認証拡張機能が作成されたら、API にアクセス許可を付与する必要があります。 カスタム認証拡張機能では、`client_credentials` を使用して、`Receive custom authentication extension HTTP requests` アクセス許可を使用してAzure関数アプリに対する認証を行います。

1. 新しいカスタム認証拡張機能の **[概要]** ページを開きます。 ID プロバイダーを追加するときに必要であるため、**API 認証**の下の**アプリ ID** を書き留めます。
2. [ **API 認証**] で、[ **アクセス許可の付与**] を選択します。
3. 新しいウィンドウが開き、サインインすると、カスタム認証拡張機能の HTTP 要求を受信するためのアクセス許可が要求されます。 これで、API に対してカスタム認証拡張機能を認証できるようになります。 **[Accept](https://learn.microsoft.com/ja-jp/entra/identity-platform/承認)** を選択します。

    [Image: 管理者の同意を付与する方法を示すスクリーンショット。]

### 手順 2: エンリッチされたトークンを受信するように OpenID Connect アプリを構成する

トークンを取得してカスタム認証拡張機能をテストするには、https://jwt.ms アプリを使用できます。 これは Microsoft 所有の Web アプリケーションであり、トークンのデコードされた内容を表示します (トークンの内容がお使いのブラウザーの外に出ることはありません)。

#### 2.1 テスト Web アプリケーションを登録する

jwt.ms Web アプリケーションを登録するには、次 **の手順に** 従います。

1. Azure ポータルの **Home** ページで、**Microsoft Entra ID** を選択します。
2. **アプリの登録**&gt;**New registration** を選択します。
3. アプリケーションの **名前** を入力します。 たとえば、 **My Test アプリケーション**です。
4. **[サポートされているアカウントの種類]** で、 **[この組織のディレクトリ内のアカウントのみ]** を選択します。
5. [**リダイレクト URI**] の [**プラットフォームの選択**] ドロップダウンで[**Web**] を選択し、[URL] テキスト ボックスに「`https://jwt.ms`」と入力します。
6. [ **登録** ] を選択してアプリの登録を完了します。

    [Image: サポートされているアカウントの種類とリダイレクト URI を選択する方法を示すスクリーンショット。]
7. アプリ登録の **[概要** ] ページで、 **アプリケーション (クライアント) ID をコピーします**。 後の手順では、アプリ ID を `{App_to_enrich_ID}` として参照します。 Microsoft Graphでは、**appId** プロパティによって参照されます。

    [Image: アプリケーション ID をコピーする方法を示すスクリーンショット。]

#### 2.2 暗黙的なフローを有効にする

**jwt.ms** テスト アプリケーションでは、暗黙的なフローが使用されます。 *My Test アプリケーション*の登録で暗黙的なフローを有効にします。

重要

Microsoft では、使用可能な最も安全な認証フローを使用することをお勧めします。 この手順でテストに使用される認証フローは、アプリケーションで非常に高いレベルの信頼を必要とするため、他のフローには存在しないリスクが伴います。 この方法は、運用アプリに対するユーザーの認証には使用しないでください ([詳細を参照](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow))。

1. **[管理]** で、 **[認証]** を選択します。
2. [ **暗黙的な許可とハイブリッド フロー**] で、 **ID トークン (暗黙的およびハイブリッド フローに使用)** チェック ボックスをオンにします。
3. **保存**を選びます。

#### 2.3 クレーム マッピング ポリシーに対してアプリを有効にする

カスタム認証拡張機能から返された属性から、トークンにマップされるものを選ぶには、クレーム マッピング ポリシーを使います。 トークンを拡張できるようにするには、アプリケーション登録によるマップされたクレームの受け入れを明示的に有効にする必要があります。

1. *マイ テスト アプリケーション*の登録で、[**管理**] で **[マニフェスト**] を選択します。
2. マニフェストで、 `acceptMappedClaims` 属性を見つけて、値を `true` に設定します。
3. `requestedAccessTokenVersion` を `2` に設定します。
4. **[保存]** を選択して変更を保存します。

次の JSON スニペットでは、これらのプロパティを構成する方法を示します。

```json
{"id": "22222222-0000-0000-0000-000000000000","acceptMappedClaims": true,"requestedAccessTokenVersion": 2,  
    ...
}
```

警告

`acceptMappedClaims`プロパティをマルチテナント アプリの`true`に設定しないでください。これにより、悪意のあるアクターがアプリのクレーム マッピング ポリシーを作成できます。 代わりに [、カスタム署名キーを構成します](https://learn.microsoft.com/ja-jp/graph/application-saml-sso-configure-api#option-2-create-a-custom-signing-certificate)。

## [従業員テナント](#tab/workforce-tenant)
次の手順に進 み、カスタム要求プロバイダーをアプリに割り当てます。

## [外部テナント](#tab/external-tenant)
#### 3.4 アプリをユーザー フローに関連付ける

外部テナントの場合は、アプリをユーザー フローに関連付ける必要があります。 ユーザー フローによって、顧客がアプリケーションにサインインするために使用できる認証方法と、サインアップ中に指定する必要のある情報が定義されます。 ユーザー フローに[マイ テスト](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)*アプリケーションを追加する前に、「アプリケーションをユーザー フロー*に追加する」の手順を完了していることを確認します。

---

### 手順 3: カスタム クレーム プロバイダーをアプリに割り当てる

カスタム認証拡張機能から受け取ったクレームでトークンが発行されるようにするには、カスタム クレーム プロバイダーをアプリケーションに割り当てる必要があります。 これはトークンの対象ユーザーに基づいているため、ID トークンで要求を受け取るにはクライアント アプリケーションにプロバイダーを割り当て、アクセス トークンで要求を受け取るにはリソース アプリケーションにプロバイダーを割り当てる必要があります。 カスタム クレーム プロバイダーは、 **トークン発行開始** イベント リスナーで構成されたカスタム認証拡張機能に依存します。 カスタム クレーム プロバイダーからのクレームのすべてまたはサブセットのどちらを、トークンにマップするかを選択できます。

注

アプリケーションとカスタム拡張機能の間で作成できる一意の割り当ては 250 個のみです。 複数のアプリに同じカスタム拡張機能呼び出しを適用する場合は、[authenticationEventListeners](https://learn.microsoft.com/ja-jp/graph/api/identitycontainer-post-authenticationeventlisteners) Microsoft Graph API を使用して複数のアプリケーションのリスナーを作成することをお勧めします。 これは、Azure ポータルではサポートされていません。

*My Test アプリケーション*をカスタム認証拡張機能に接続するには、次の手順に従います。

## [Azure Portal](#tab/azure-portal)
カスタム認証拡張機能をカスタム クレーム プロバイダー ソースとして割り当てるには、次を行います。

1. Azure ポータルの **Home** ページで、**Microsoft Entra ID** を選択します。
2. **[エンタープライズ アプリケーション**] を選択し、[**管理**] で [**すべてのアプリケーション**] を選択します。 一覧から *[マイ テスト アプリケーション* ] を見つけて選択します。
3. **マイ テスト アプリケーション**の *[概要*] ページで、[**管理**] に移動し、[**シングル サインオン**] を選択します。
4. **属性とクレーム**の下で、**編集**を選択します。

    [Image: アプリのクレームを構成する方法を示すスクリーンショット。]
5. [ **詳細設定** ] メニューを展開します。
6. **[カスタム クレーム プロバイダー] の**横にある [**構成**] を選択します。
7. [ **カスタム クレーム プロバイダー** ] ドロップダウン ボックスを展開し、前に作成した *トークン発行イベント* を選択します。
8. **保存**を選びます。

次に、カスタム クレーム プロバイダーから属性を割り当てます。これは、クレームとしてトークンに発行されている必要があります。

1. [ **新しい要求の追加]** を選択して、新しい要求を追加します。 発行する要求に名前を付けてください (例えば *DateOfBirth*)。
2. [**ソース**] で [**属性**] を選択し、[*ソース属性*] ドロップダウン ボックスから **customClaimsProvider.DateOfBirth** を選択します。

    [Image: アプリにクレーム マッピングを追加する方法を示すスクリーンショット。]
3. **保存**を選びます。
4. このプロセスを繰り返して、 *customClaimsProvider.customRoles*、 *customClaimsProvider.apiVersion* 、 *customClaimsProvider.correlationId* 属性、および対応する名前を追加します。 クレームの名前と属性の名前は一致させることをお勧めします。

## [Microsoft Graph](#tab/microsoft-graph)
まず、トークン発行開始イベントを使用して *My Test アプリケーション* のカスタム認証拡張機能をトリガーするイベント リスナーを作成します。

1. カスタム認証拡張機能を管理するテナントがホーム テナントであるアカウントを使用して [Graph Explorer](https://aka.ms/ge) にサインインします。
2. 次の要求を実行します。 `{App_to_enrich_ID}` を、前に記録した "マイ テスト アプリケーション" のアプリ ID に置き換えます。`{customExtensionObjectId}` を、先ほど記録したカスタム認証拡張機能の ID に置き換えます。

    - *EventListener.ReadWrite.All* の委任されたアクセス許可が必要です。

    ```http
    POST https://graph.microsoft.com/beta/identity/authenticationEventListeners
    Content-type: application/json
    
    {
        "@odata.type": "#microsoft.graph.onTokenIssuanceStartListener",
        "conditions": {
            "applications": {
                "includeAllApplications": false,
                "includeApplications": [
                    {
                        "appId": "{App_to_enrich_ID}"
                    }
                ]
            }
        },
        "priority": 500,
        "handler": {
            "@odata.type": "#microsoft.graph.onTokenIssuanceStartCustomExtensionHandler",
            "customExtension": {
                "id": "{customExtensionObjectId}"
            }
        }
    }
    ```

次に、カスタム クレーム プロバイダーからアプリケーションに発行できるクレームが記述されているクレーム マッピング ポリシーを作成します。

1. 引き続き Graph エクスプローラーで、次の要求を実行します。 *Policy.ReadWrite.ApplicationConfiguration* の委任されたアクセス許可が必要です。

    ```http
    POST https://graph.microsoft.com/v1.0/policies/claimsMappingPolicies
    Content-type: application/json
    
    {
        "definition": [
            "{\"ClaimsMappingPolicy\":{\"Version\":1,\"IncludeBasicClaimSet\":\"true\",\"ClaimsSchema\":[{\"Source\":\"CustomClaimsProvider\",\"ID\":\"DateOfBirth\",\"JwtClaimType\":\"dob\"},{\"Source\":\"CustomClaimsProvider\",\"ID\":\"CustomRoles\",\"JwtClaimType\":\"my_roles\"},{\"Source\":\"CustomClaimsProvider\",\"ID\":\"CorrelationId\",\"JwtClaimType\":\"correlationId\"},{\"Source\":\"CustomClaimsProvider\",\"ID\":\"ApiVersion\",\"JwtClaimType\":\"apiVersion \"},{\"Value\":\"tokenaug_V2\",\"JwtClaimType\":\"policy_version\"}]}}"
        ],
        "displayName": "MyClaimsMappingPolicy",
        "isOrganizationDefault": false
    }
    ```
2. 応答で生成された `ID` を記録します。後で `{claims_mapping_policy_ID}` と呼ばれます。

サービス プリンシパル オブジェクト ID を取得します。

1. Graph エクスプローラーで、次の要求を実行します。 `{App_to_enrich_ID}`を**マイ テスト アプリケーション**の *appId に*置き換えます。

    ```http
    GET https://graph.microsoft.com/v1.0/servicePrincipals(appId='{App_to_enrich_ID}')
    ```

ID の値を記録 **します**。

要求マッピング ポリシーを *マイ テスト アプリケーション*のサービス プリンシパルに割り当てます。

1. Graph エクスプローラーで、次の要求を実行します。 *Policy.ReadWrite.ApplicationConfiguration* と *Application.ReadWrite.All* の委任されたアクセス許可が必要です。

    ```http
    POST https://graph.microsoft.com/v1.0/servicePrincipals/{test_App_Service_Principal_ObjectId}/claimsMappingPolicies/$ref
    Content-type: application/json
    
    {
        "@odata.id": "https://graph.microsoft.com/v1.0/policies/claimsMappingPolicies/{claims_mapping_policy_ID}"
    }
    ```

---

### 手順 4: Azure関数を保護する

カスタム認証拡張機能Microsoft Entraサーバー間フローを使用して、HTTP `Authorization` ヘッダーでAzure関数に送信されるアクセス トークンを取得します。 特に運用環境で関数をAzureに発行する場合は、承認ヘッダーで送信されたトークンを検証する必要があります。

Azure関数を保護するには、次の手順に従って、Microsoft Entra認証を統合し、受信トークンを *Azure Functions 認証イベント API* アプリケーション登録と検証します。 テナントの種類に基づいて、次のいずれかのタブを選択します。

注

Azure関数アプリが、カスタム認証拡張機能が登録されているテナントとは異なるAzure テナントでホストされている場合は、Open ID Connect タブを選択します。

#### 4.1 Microsoft Entra ID プロバイダーの使用

id プロバイダーとしてMicrosoft EntraをAzure関数アプリに追加するには、次の手順に従います。

## [Workforce テナント](#tab/workforce-tenant)
1. [Azure ポータル](https://portal.azure.com)で、以前に発行した関数アプリを見つけて選択します。
2. **[設定]** で **[認証]** を選択します。
3. [ **ID プロバイダーの追加] を選択します**。
4. ID プロバイダーとして **Microsoft** を選択します。
5. テナントの種類として **[Workforce** ] を選択します。
6. **App 登録**の下で、**このディレクトリ内の既存のアプリ登録を選択** を**App 登録の種類**として選択し、カスタム クレーム プロバイダーを登録する際に*Azure Functions 認証イベント API* アプリ登録を作成済みを選択します。
7. 次の発行者 URL ( `https://login.microsoftonline.com/{tenantId}/v2.0`) を入力します。ここで、 `{tenantId}` は従業員テナントのテナント ID です。
8. [ **クライアント アプリケーションの要件**] で、[ **特定のクライアント アプリケーションからの要求を許可する** ] を選択し、「 `99045fe1-7639-4a75-9d4a-577b6ca3810f`」と入力します。
9. [ **テナント要件**] で、[ **特定のテナントからの要求を許可する** ] を選択し、従業員のテナント ID を入力します。
10. [ **認証されていない要求**] で、ID プロバイダーとして **[HTTP 401 Unauthorized** ] を選択します。
11. **[トークン ストア**] オプションの選択を解除します。
12. **Add** を選択して、Azure関数に認証を追加します。

    [Image: ワークフォース テナント内で関数アプリに認証を追加する方法を示すスクリーンショット。]

## [外部テナント](#tab/external-tenant)
1. [Azure ポータル](https://portal.azure.com)で、以前に発行した関数アプリを見つけて選択します。
2. **[設定]** で **[認証]** を選択します。
3. [ **ID プロバイダーの追加] を選択します**。
4. ID プロバイダーとして **Microsoft** を選択します。
5. テナントの種類として **[外部構成** ] を選択します。
6. **App registration** で、**App registration type** の「既存のアプリ登録の詳細を提供」を選択し、カスタム クレーム プロバイダーを登録するときに作成済みの**Azure Functions 認証イベント API** アプリ登録の`client_id`を入力します。
7. **発行者 URL** には、次の URL `https://{domainName}.ciamlogin.com/{tenant_id}/v2.0`を入力します。

    - `{domainName}` は、外部テナントのドメイン名です ( `{domainName}.contoso.com`形式)。
    - `{tenantId}` は、外部テナントのテナント ID です。
8. [ **クライアント アプリケーションの要件**] で、[ **特定のクライアント アプリケーションからの要求を許可する** ] を選択し、「 `99045fe1-7639-4a75-9d4a-577b6ca3810f`」と入力します。
9. [ **テナント要件**] で、[ **特定のテナントからの要求を許可する** ] を選択し、外部テナント ID を入力します。
10. [ **認証されていない要求**] で、ID プロバイダーとして **[HTTP 401 Unauthorized** ] を選択します。
11. **[トークン ストア**] オプションの選択を解除します。
12. **Add** を選択して、Azure関数に認証を追加します。

    [Image: 外部テナントで関数アプリに認証を追加する方法を示すスクリーンショット。]

---

#### 4.2 OpenID Connect ID プロバイダーの使用

Microsoft ID プロバイダーを構成した場合は、この手順をスキップします。 それ以外の場合、Azure関数が、カスタム認証拡張機能が登録されているテナントとは異なるテナントでホストされている場合は、次の手順に従って関数を保護します。

##### クライアント シークレットの作成

1. Azure ポータルの **Home** ページで、**Microsoft Entra ID**&gt;**アプリの登録** を選択します。
2. *Azure Functions認証イベント API*のアプリ登録を、以前に作成したものから選択します。
3. **[証明書とシークレット**&gt;**クライアント シークレット**&gt;**新しいクライアント シークレット**を選択します。
4. シークレットの有効期限を選択するか、カスタム有効期間を指定し、説明を追加して、[ **追加]** を選択します。
5. クライアント アプリケーション コードで使用する **シークレットの値** を記録します。 このページからの移動後は、このシークレットの値は "二度と表示されません"。

##### Azure関数アプリに OpenID Connect ID プロバイダーを追加します。

1. 前に発行した関数アプリを探して選択します。
2. **[設定]** で **[認証]** を選択します。
3. [ **ID プロバイダーの追加] を選択します**。
4. ID プロバイダーとして **OpenID Connect** を選択します。
5. Contoso Microsoft Entra ID。
6. [ **メタデータ] エントリ**で、ドキュメント URL に次の **URL を入力します**。 `{tenantId}`をMicrosoft Entraテナント ID に置き換えます。

    ```http
    https://login.microsoftonline.com/{tenantId}/v2.0/.well-known/openid-configuration
    ```
7. **App registration** で、*Azure Functions 認証イベント API* アプリ登録 以前に作成したアプリケーション ID (クライアント ID) を入力。
8. Azure関数に戻り、**App registration** で、**Client シークレット**を入力します。
9. **[トークン ストア**] オプションの選択を解除します。
10. OpenID Connect ID プロバイダーを追加するには、[ **追加]** を選択します。

### ステップ 5: アプリケーションをテストする

カスタム クレーム プロバイダーをテストするには、次のステップに従います。

## [Workforce テナント](#tab/workforce-tenant)
1. 新しいプライベート ブラウザーを開き、次の URL に移動してサインインします。

    ```http
    https://login.microsoftonline.com/{tenantId}/oauth2/v2.0/authorize?client_id={App_to_enrich_ID}&response_type=id_token&redirect_uri=https://jwt.ms&scope=openid&state=12345&nonce=12345
    ```
2. `{tenantId}` は、テナント ID、テナント名、または検証済みドメイン名の 1 つに置き換えます。 たとえば、「 `contoso.onmicrosoft.com` 」のように入力します。
3. `{App_to_enrich_ID}`を *My Test アプリケーション* クライアント ID に置き換えます。
4. ログインすると、デコードされたトークンが `https://jwt.ms`に表示されます。 Azure関数からの要求がデコードされたトークン (例: `DateOfBirth`) に表示されることを検証します。

## [外部テナント](#tab/external-tenant)
1. 新しいプライベート ブラウザーを開き、次の URL に移動してサインインします。

    ```http
    https://{domainName}.ciamlogin.com/{tenantId}/oauth2/v2.0/authorize?client_id={App_to_enrich_ID}&response_type=id_token&redirect_uri=https://jwt.ms&scope=openid&state=12345&nonce=12345
    ```
2. `{domainName}`をドメイン名に置き換えます (例: `contoso`)。
3. `{tenantId}` は、テナント ID、テナント名、または検証済みドメイン名の 1 つに置き換えます。 たとえば、「 `contoso.onmicrosoft.com` 」のように入力します。
4. `{App_to_enrich_ID}`を *My Test アプリケーション* クライアント ID に置き換えます。
5. 構成したサインイン ユーザー フローを確認し、要求されたアクセス許可を受け入れます。
6. ログインすると、デコードされたトークンが `https://jwt.ms`に表示されます。 Azure関数からの要求がデコードされたトークン (例: `DateOfBirth`) に表示されることを検証します。

---
<!-- /MSL-PAGE -->
