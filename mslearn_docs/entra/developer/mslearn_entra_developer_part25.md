# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 25)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 35

---

<!-- MSL-PAGE {"url":"entra/msidweb/call-downstream-apis/agent-identities"} -->
## Microsoft.Identity.Web.AgentIdentities

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/agent-identities
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Web.AgentIdentities NuGet パッケージを使用して、Microsoft Entra ID でエージェント アプリケーションとエージェント ID を認証します。

.NETではないのですか? [Entra SDK コンテナー](https://github.com/AzureAD/microsoft-identity-web/blob/feature/doc-modernization/docs/sidecar/agent-identities.md)のドキュメントについては、Entra SDK コンテナーのサイドカーを参照してください。 コンテナー サイドカーは、任意の言語とプラットフォームでエージェント ID をサポートします。

### エージェントのアイデンティティを理解する

Microsoft。Identity.Web.AgentIdentities NuGet パッケージは、Microsoft Entra IDでのエージェント ID のサポートを提供します。 これにより、アプリケーションは、エージェント アプリケーション、エージェント ID、およびエージェント ユーザー ID のトークンを安全に認証して取得できます。これは、自律エージェント、ユーザーに代わって動作する対話型エージェント、および独自のユーザー ID を持つエージェントに役立ちます。

このパッケージは、[Microsoft.Identity.Web](https://github.com/AzureAD/microsoft-identity-web) ライブラリスイートの一部であり、バージョン 3.10.0 で追加されました。

### 主要な概念を確認する

エージェント ID の操作には、次の概念が不可欠です。

#### エージェント ID ブループリントを定義する

エージェント ID ブループリントには、エージェント ID またはエージェント ユーザー ID に代わって動作するためのアクセス許可を持つ特別なアプリケーション登録が Microsoft Entra にあります。 アプリケーション ID (エージェント ID ブループリント クライアント ID) で表されます。 エージェント ID ブループリントは、資格情報 (通常は FIC+MSI またはクライアント証明書) と、グラフを呼び出すためにそれ自体のトークンを取得するためのアクセス許可を使用して構成されます。 これは、開発するアプリです。 これは機密クライアント アプリケーションであり、通常は Web API です。 管理できる唯一のアクセス許可は、(Microsoft Graphを使用して) エージェント ID を作成/削除することです。

#### エージェント ID を作成する

エージェント アイデンティティは、Microsoft Entra の特別なサービス プリンシパルです。 これは、エージェント ID ブループリントによって作成され、偽装が承認されている ID を表します。 独自の資格情報はありません。 エージェント ID ブループリントは、ユーザーまたはテナント管理者がエージェント ID に対して対応するスコープに同意していれば、エージェント ID に代わってトークンを取得できます。 自律エージェントは、エージェント ID に代わってアプリ トークンを取得します。 ユーザー トークンを使用して呼び出された対話型エージェントは、エージェント ID に代わってユーザー トークンを取得します。

#### エージェント ユーザー ID を作成する

エージェント ユーザー ID は、ユーザーとしても機能するエージェント ID です (独自のメールボックスを持つエージェント ID、またはディレクトリ内のユーザーに報告するエージェント ID と考えてください)。 エージェント アプリケーションは、エージェント ユーザー ID に代わってトークンを取得できます。

#### フェデレーションアイデンティティの資格情報を理解する (FIC)

FIC は、アプリケーションが OpenID Connect (OIDC) トークンを使用して相互に信頼できるようにする、Microsoft Entraの信頼メカニズムです。 エージェント ID のコンテキストでは、FIC を使用して、エージェント アプリケーション ID とエージェント ID、およびエージェント ID とエージェント ユーザー ID の間の信頼を確立します。

#### 詳細情報の検索

Microsoft Entra エージェント ID の詳細については、[Microsoft Entra エージェント ID ドキュメント](https://learn.microsoft.com/ja-jp/entra/agent-id/)を参照してください。

### パッケージをインストールする

次のコマンドを実行して、NuGet パッケージをプロジェクトに追加します。

```bash
dotnet add package Microsoft.Identity.Web.AgentIdentities
```

### エージェント ID を実装する

アプリケーションでエージェント ID を構成して使用するには、次の手順に従います。

#### 1. サービスを構成する

まず、必要なサービスをアプリケーションに登録します。

```csharp
// Add the core Identity Web services
services.AddTokenAcquisition();
services.AddInMemoryTokenCaches();
services.AddHttpClient();

// Add Microsoft Graph integration if needed.
// Requires the Microsoft.Identity.Web.GraphServiceClient package
services.AddMicrosoftGraph();

// Add Agent Identities support
services.AddAgentIdentities();
```

#### 2.エージェント ID ブループリントを構成する

appsettings.jsonを使用して、必要な資格情報を使用してエージェント ID ブループリント アプリケーションを構成します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "agent-application-client-id",

    "ClientCredentials": [
      {
        "SourceType": "StoreWithDistinguishedName",
        "CertificateStorePath": "LocalMachine/My",
        "CertificateDistinguishedName": "CN=YourCertificateName"
      }

      // Or for Federation Identity Credential with Managed Identity:
      // {
      //   "SourceType": "SignedAssertionFromManagedIdentity",
      //   "ManagedIdentityClientId": "managed-identity-client-id"  // Omit for system-assigned
      // }
    ]
  }
}
```

または、必要に応じて、プログラムで構成します。

```csharp
// Configure the information about the agent application
services.Configure<MicrosoftIdentityApplicationOptions>(
    options =>
    {
        options.Instance = "https://login.microsoftonline.com/";
        options.TenantId = "your-tenant-id";
        options.ClientId = "agent-application-client-id";
        options.ClientCredentials = [
            CertificateDescription.FromStoreWithDistinguishedName(
                "CN=YourCertificateName", StoreLocation.LocalMachine, StoreName.My)
        ];
    });
```

資格情報を表すすべての方法については、 https://aka.ms/ms-id-web/credential-description を参照してください。

ASP.NET Coreで、サービスのオーバーライドを使用します。認証スキームの取得を構成します。 OWIN 上で ASP.NET Core アプリケーションを使用している場合は（新しいアプリには推奨されません）、Microsoft.Identity.Web.Owin を使用することもできますし、デーモン アプリケーションを作成することも可能です。

#### 3. エージェント ID を使用する

エージェントのシナリオに基づいて、適切なトークン取得パターンを選択します。

##### エージェント ID のトークンを取得する

これらのパターンを使用して、自律的または対話型のシナリオでエージェント ID のトークンを取得します。

###### 自律エージェントのアプリ トークンを取得する

自律エージェント アプリケーションがエージェント ID の **アプリ専用** トークンを取得するには:

```csharp
// Get the required services from the DI container
IAuthorizationHeaderProvider authorizationHeaderProvider =
    serviceProvider.GetRequiredService<IAuthorizationHeaderProvider>();

// Configure options for the agent identity
string agentIdentity = "agent-identity-guid";
var options = new AuthorizationHeaderProviderOptions()
    .WithAgentIdentity(agentIdentity);

// Acquire an access token for the agent identity
string authHeader = await authorizationHeaderProvider
    .CreateAuthorizationHeaderForAppAsync("https://resource/.default", options);

// The authHeader contains "Bearer " + the access token (or another protocol
// depending on the options)
```

###### 対話型エージェントのユーザー トークンを取得する

対話型エージェント アプリケーションが、Web API を呼び出す **ユーザー** に代わってエージェント ID のユーザー トークンを取得するには、次のようにします。

```csharp
// Get the required services from the DI container
IAuthorizationHeaderProvider authorizationHeaderProvider =
    serviceProvider.GetRequiredService<IAuthorizationHeaderProvider>();

// Configure options for the agent identity
string agentIdentity = "agent-identity-guid";
var options = new AuthorizationHeaderProviderOptions()
    .WithAgentIdentity(agentIdentity);

// Acquire an access token for the agent identity
string authHeader = await authorizationHeaderProvider
    .CreateAuthorizationHeaderForAppAsync(["https://resource/.default"], options);

// The authHeader contains "Bearer " + the access token (or another protocol
// depending on the options)
```

##### エージェント ユーザー ID のトークンを取得する

エージェント アプリケーションがエージェント ユーザー ID に代わってトークンを取得するには、ユーザーの UPN (ユーザー プリンシパル名) または OID (オブジェクト ID) を使用できます。

###### UPN による認証 (ユーザー プリンシパル名)

次の例では、ユーザーの UPN を指定してユーザー トークンを取得します。

```csharp
// Get the required services
IAuthorizationHeaderProvider authorizationHeaderProvider =
    serviceProvider.GetRequiredService<IAuthorizationHeaderProvider>();

// Configure options for the agent user identity using UPN
string agentIdentity = "agent-identity-client-id";
string userUpn = "user@contoso.com";
var options = new AuthorizationHeaderProviderOptions()
    .WithAgentUserIdentity(agentIdentity, userUpn);

// Create a ClaimsPrincipal to enable token caching
ClaimsPrincipal user = new ClaimsPrincipal();

// Acquire a user token
string authHeader = await authorizationHeaderProvider
    .CreateAuthorizationHeaderForUserAsync(
        scopes: ["https://graph.microsoft.com/.default"],
        options: options,
        user: user);

// The user object now has claims including uid and utid. If you use it
// in another call it will use the cached token.
```

###### OID を使用した認証 (オブジェクト ID)

次の例では、ユーザーの OID を指定してユーザー トークンを取得します。

```csharp
// Get the required services
IAuthorizationHeaderProvider authorizationHeaderProvider =
    serviceProvider.GetRequiredService<IAuthorizationHeaderProvider>();

// Configure options for the agent user identity using OID
string agentIdentity = "agent-identity-client-id";
Guid userOid = Guid.Parse("e1f76997-1b35-4aa8-8a58-a5d8f1ac4636");
var options = new AuthorizationHeaderProviderOptions()
    .WithAgentUserIdentity(agentIdentity, userOid);

// Create a ClaimsPrincipal to enable token caching
ClaimsPrincipal user = new ClaimsPrincipal();

// Acquire a user token
string authHeader = await authorizationHeaderProvider
    .CreateAuthorizationHeaderForUserAsync(
        scopes: ["https://graph.microsoft.com/.default"],
        options: options,
        user: user);

// The user object now has claims including uid and utid. If you use it
// in another call it will use the cached token.
```

#### 4. Microsoft Graphとの統合

Microsoft.Identity.Web.AgentIdentities パッケージをインストールすると、エージェント ID のサポートが追加されます。

```bash
dotnet add package Microsoft.Identity.Web.AgentIdentities
```

サービス コレクションにMicrosoft Graphのサポートを追加します。

```bash
services.AddMicrosoftGraph();
```

これで、サービス プロバイダーから `GraphServiceClient` を取得できるようになりました。

##### エージェント ID を使用してMicrosoft Graphを呼び出す

次の例では、エージェント ID を使用Microsoft Graph API を呼び出します。

```csharp
// Get the GraphServiceClient
GraphServiceClient graphServiceClient = serviceProvider.GetRequiredService<GraphServiceClient>();

// Call Microsoft Graph APIs with the agent identity
var applications = await graphServiceClient.Applications
    .GetAsync(r => r.Options.WithAuthenticationOptions(options =>
    {
        options.WithAgentIdentity(agentIdentity);
        options.RequestAppToken = true;
    }));
```

##### エージェント ユーザー ID を使用してMicrosoft Graphを呼び出す

MICROSOFT GRAPHで UPN または OID を使用できます。

```csharp
// Get the GraphServiceClient
GraphServiceClient graphServiceClient = serviceProvider.GetRequiredService<GraphServiceClient>();

// Call Microsoft Graph APIs with the agent user identity using UPN
var me = await graphServiceClient.Me
    .GetAsync(r => r.Options.WithAuthenticationOptions(options =>
        options.WithAgentUserIdentity(agentIdentity, userUpn)));

// Or using OID
var me = await graphServiceClient.Me
    .GetAsync(r => r.Options.WithAuthenticationOptions(options =>
        options.WithAgentUserIdentity(agentIdentity, userOid)));
```

#### 5. ダウンストリーム API との統合

`IDownstreamApi`抽象化を使用して他の API を呼び出すには:

1. Microsoft.Identity.Web.DownstreamApi パッケージをインストールします。このパッケージは IDownstreamApi の抽象化を提供します。

```bash
dotnet add package Microsoft.Identity.Web.DownstreamApi
```

1. ダウンストリーム API のパラメーターを指定して、構成に `DownstreamApis` セクションを追加します。

```json
"AzureAd":{
    // usual config
},
"DownstreamApis":{
   "MyApi":
   {
    "BaseUrl": "https://myapi.domain.com",
    "Scopes": [ "https://myapi.domain.com/read", "https://myapi.domain.com/write" ]
   }
}
```

1. サービス コレクションにダウンストリーム API のサポートを追加します。

```bash
services.AddDownstreamApis(Configuration.GetSection("DownstreamApis"));
```

サービス プロバイダーから `IDownstreamApi` サービスにアクセスし、任意の HTTP 動詞を使用して "MyApi" API を呼び出すようになりました。 次の例では、エージェント ID とエージェント ユーザー ID を使用して API を呼び出す方法を示します。

```csharp
// Get the IDownstreamApi service
IDownstreamApi downstreamApi = serviceProvider.GetRequiredService<IDownstreamApi>();

// Call API with agent identity
var response = await downstreamApi.GetForAppAsync<string>(
    "MyApi",
    options => options.WithAgentIdentity(agentIdentity));

// Call API with agent user identity using UPN
var userResponse = await downstreamApi.GetForUserAsync<string>(
    "MyApi",
    options => options.WithAgentUserIdentity(agentIdentity, userUpn));

// Or using OID
var userResponseByOid = await downstreamApi.GetForUserAsync<string>(
    "MyApi",
    options => options.WithAgentUserIdentity(agentIdentity, userOid));
```

#### 6. Azure SDKとの統合

Azure SDKを呼び出すには、Microsoft.Identity.Web.Azure NuGet パッケージの`MicrosoftIdentityAzureCredential`クラスを使用します。

Microsoft.Identity.Web.Azure パッケージをインストールします。

```bash
dotnet add package Microsoft.Identity.Web.Azure
```

Azure トークン資格情報のサポートをサービス コレクションに追加します。

```bash
services.AddMicrosoftIdentityAzureTokenCredential();
```

これで、サービス プロバイダーから `MicrosoftIdentityTokenCredential` を取得できるようになりました。 このクラスには、 `.WithAgentIdentity()` または `.WithAgentUserIdentity()` メソッドを適用できるメンバー Options があります。

詳細については、[Azure SDK統合](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/azure-sdks)を参照してください。

#### 7. MicrosoftIdentityMessageHandler を使用して HttpClient を構成する

柔軟な認証オプションで HttpClient を直接使用するには、Microsoft.Identity.Web.TokenAcquisition パッケージの `MicrosoftIdentityMessageHandler` を使用します。

注: Microsoft.Identity.Web.TokenAcquisition パッケージは、Microsoft.Identity.Web.AgentIdentities によって既に参照されています。

##### MicrosoftIdentityMessageHandler を使用してエージェント ID を認証する

次の例では、エージェント ID 認証を使用して HttpClient を構成します。

```csharp
// Configure HttpClient with MicrosoftIdentityMessageHandler in DI
services.AddHttpClient("MyApiClient", client =>
{
    client.BaseAddress = new Uri("https://myapi.domain.com");
})
.AddMicrosoftIdentityMessageHandler(options =>
{
    options.Scopes= { "https://myapi.domain.com/.default" }
});

// Usage in your service or controller
public class MyService
{
    private readonly HttpClient _httpClient;

    public MyService(IHttpClientFactory httpClientFactory)
    {
        _httpClient = httpClientFactory.CreateClient("MyApiClient");
    }

    public async Task<string> CallApiWithAgentIdentity(string agentIdentity)
    {
        // Create request with agent identity authentication
        var request = new HttpRequestMessage(HttpMethod.Get, "/api/data")
            .WithAuthenticationOptions(options =>
            {
                options.WithAgentIdentity(agentIdentity);
                options.RequestAppToken = true;
            });

        var response = await _httpClient.SendAsync(request);
        response.EnsureSuccessStatusCode();
        return await response.Content.ReadAsStringAsync();
    }
}
```

##### MicrosoftIdentityMessageHandler を使用してエージェント ユーザー ID を認証する

次の例では、エージェント ユーザー ID で認証された要求を送信します。

```csharp
public async Task<string> CallApiWithAgentUserIdentity(string agentIdentity, string userUpn)
{
    // Create request with agent user identity authentication
    var request = new HttpRequestMessage(HttpMethod.Get, "/api/userdata")
        .WithAuthenticationOptions(options =>
        {
            options.WithAgentUserIdentity(agentIdentity, userUpn);
            options.Scopes.Add("https://myapi.domain.com/user.read");
        });

    var response = await _httpClient.SendAsync(request);
    response.EnsureSuccessStatusCode();
    return await response.Content.ReadAsStringAsync();
}
```

##### HttpClient を手動で構成する

さらに制御できるようにハンドラーを手動で構成することもできます。

```csharp
// Get the authorization header provider
IAuthorizationHeaderProvider headerProvider =
    serviceProvider.GetRequiredService<IAuthorizationHeaderProvider>();

// Create the handler with default options
var handler = new MicrosoftIdentityMessageHandler(
    headerProvider,
    new MicrosoftIdentityMessageHandlerOptions
    {
        Scopes = { "https://graph.microsoft.com/.default" }
    });

// Create HttpClient with the handler
using var httpClient = new HttpClient(handler);

// Make requests with per-request authentication options
var request = new HttpRequestMessage(HttpMethod.Get, "https://graph.microsoft.com/v1.0/applications")
    .WithAuthenticationOptions(options =>
    {
        options.WithAgentIdentity(agentIdentity);
        options.RequestAppToken = true;
    });

var response = await httpClient.SendAsync(request);
```

`MicrosoftIdentityMessageHandler` は、エージェント ID の既存の Microsoft Identity Web 拡張メソッドとの完全な互換性を維持しながら、HttpClient ベースのコードに認証を追加する柔軟で構成可能な方法を提供します。

#### エージェント ID からトークンを検証する

エージェント ID またはエージェント ユーザー ID に対して取得されたトークンを、任意の Web API の場合と同じ方法で検証します。 ただし、次のことも可能です。

- エージェント ID とエージェント ブループリントに対してトークンが発行されたかどうかを確認します。

    ```csharp
    HttpContext.User.GetParentAgentBlueprint()
    ```

    は、トークンがエージェント ID (またはエージェント ユーザー ID) に対して発行された場合、親エージェント ブループリントの ClientId を返します。
- エージェント ユーザー ID に対してトークンが発行されたかどうかを確認します。

    ```csharp
    HttpContext.User.IsAgentUserIdentity()
    ```

これらの 2 つの拡張メソッドは、ClaimsIdentity と ClaimsPrincipal の両方に適用されます。

### 前提条件の確認

エージェント ID を実装する前に、これらの構成手順を完了してください。

#### Microsoft Entra登録の構成

1. **エージェント アプリケーションの構成**:

    - Graph SDK にエージェント アプリケーションを登録する
    - エージェント アプリケーションのクライアント資格情報を追加する
    - エージェント ID を作成するための適切な API アクセス許可 (Application.ReadWrite.All など) を付与する
    - JSON の構成例:

        ```json
        {
          "AzureAd": {
            "Instance": "https://login.microsoftonline.com/",
            "TenantId": "your-tenant-id",
            "ClientId": "agent-application-id",
            "ClientCredentials": [
              {
                "SourceType": "StoreWithDistinguishedName",
                "CertificateStorePath": "LocalMachine/My",
                "CertificateDistinguishedName": "CN=YourCertName"
              }
            ]
          }
        }
        ```
2. **エージェント ID の構成**:

    - エージェントにエージェント ID を作成してもらう
    - エージェント ID が実行する必要がある内容に基づいて適切な API アクセス許可を付与する
3. **ユーザーのアクセス許可**:

    - エージェント ユーザー ID のシナリオでは、適切なユーザーアクセス許可が構成されていることを確認します。

### 認証フローを理解する

内部では、Microsoft.Identity.Web.AgentIdentities パッケージ:

1. フェデレーション ID 資格情報 (FIC) を使用して、エージェント アプリケーションとエージェント ID の間、およびエージェント ID とエージェント ユーザー ID の間の信頼を確立します。
2. `GetFicTokenAsync` メソッドを使用して FIC トークンを取得します。
3. FIC トークンを使用してエージェント ID として認証する
4. エージェント ユーザー ID の場合、MSAL 拡張機能を利用してユーザー トークンの取得を実行します

### 一般的な問題のトラブルシューティング

エージェント ID を使用する場合の一般的な問題と解決策を確認します。

#### 既知の問題を解決する

1. **Missing FIC 構成**: エージェント アプリケーションとエージェント ID の間で Microsoft Entra を使用して、フェデレーション ID 資格情報が適切に構成されていることを確認します。
2. **アクセス許可の問題**: エージェント アプリケーションにエージェント ID を管理するための十分なアクセス許可があること、およびエージェント ID にダウンストリーム API を呼び出すのに十分なアクセス許可があることを確認します。
3. **証明書の問題**: クライアント証明書を使用する場合は、証明書がアプリの登録に登録されていること、正しくインストールされていること、およびエージェント アプリケーション コードからアクセス可能であることを確認します。
4. **トークン取得エラー**: ログ記録を有効にして、トークン取得エラーを診断します。 次のコードは、デバッグ レベルのコンソール ログを構成します。

    ```csharp
    services.AddLogging(builder => {
        builder.AddConsole();
        builder.SetMinimumLevel(LogLevel.Debug);
    });
    ```

### その他のリソースを確認する

- [Microsoft Entra のドキュメント](https://learn.microsoft.com/ja-jp/entra/identity/)
- [Microsoft Identity Web のドキュメント](https://github.com/AzureAD/microsoft-identity-web/wiki)
- [ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)
- [Microsoft Graph SDK のドキュメント](https://learn.microsoft.com/ja-jp/graph/sdks/sdks-overview)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/call-downstream-apis/azure-sdks"} -->
## MicrosoftIdentityTokenCredential でAzure SDKを呼び出す

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/azure-sdks
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: .NET アプリAzure SDK MicrosoftIdentityTokenCredential を使用して、Storage、Key Vault、Service Busなどのクライアントを認証します。

Microsoft.Identity.Webの`MicrosoftIdentityTokenCredential`を使用して、Microsoft Entra IDでAzure SDKクライアント（ストレージ、Key Vault、Service Busなど）を認証します。

### MicrosoftIdentityTokenCredential について

`MicrosoftIdentityTokenCredential` クラスは、Azure SDK `TokenCredential` インターフェイスを実装します。 この統合により、アプリケーション全体で同じ認証構成とトークン キャッシュ インフラストラクチャを使用できます。

#### 特典を確認する

`MicrosoftIdentityTokenCredential` には、次の利点があります。

- **Unified Authentication**: Web アプリ、API、Azure サービスに対して同じ認証構成を使用します
- **トークン キャッシュ**: トークンの自動キャッシュと更新
- **委任されたアプリのアクセス許可**: ユーザー トークンとアプリケーション トークンの両方のサポート
- **エージェント ID**: エージェント ID 機能と互換性がある
- **管理 ID**: Azure マネージド ID とのシームレスな統合

### パッケージのインストール

Azure統合パッケージをインストールします。

```bash
dotnet add package Microsoft.Identity.Web.Azure
```

次に、必要なAzure SDKクライアント パッケージをインストールします。

```bash
# Examples
dotnet add package Azure.Storage.Blobs
dotnet add package Azure.Security.KeyVault.Secrets
dotnet add package Azure.Messaging.ServiceBus
dotnet add package Azure.Data.Tables
```

### ASP.NET Coreを設定する

#### 1. サービスを構成する

次のコードは、認証を登録し、Azureトークン資格情報のサポートをアプリケーションに追加します。

```csharp
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// Add authentication
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

// Add Azure token credential support
builder.Services.AddMicrosoftIdentityAzureTokenCredential();

builder.Services.AddControllersWithViews();

var app = builder.Build();
app.UseAuthentication();
app.UseAuthorization();
app.MapControllers();
app.Run();
```

#### 2. appsettings.json を構成する

Microsoft Entra構成を `appsettings.json` ファイルに追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity"
      }
    ]
  }
}
```

### MicrosoftIdentityTokenCredential を使用する

#### Azure SDK クライアントを導入して使用する

次の例では、`MicrosoftIdentityTokenCredential` を挿入し、Azure Blob Storageと共に使用する方法を示します。 すべてのAzure SDK クライアントにも同じ方法が適用されます。

```csharp
using Azure.Storage.Blobs;
using Microsoft.Identity.Web;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

[Authorize]
public class StorageController : Controller
{
    private readonly MicrosoftIdentityTokenCredential _credential;
    private readonly IConfiguration _configuration;
    
    public StorageController(
        MicrosoftIdentityTokenCredential credential,
        IConfiguration configuration)
    {
        _credential = credential;
        _configuration = configuration;
    }
    
    public async Task<IActionResult> ListBlobs()
    {
        // Create Azure SDK client with credential
        var blobClient = new BlobServiceClient(
            new Uri($"https://{_configuration["StorageAccountName"]}.blob.core.windows.net"),
            _credential);
        
        var container = blobClient.GetBlobContainerClient("mycontainer");
        var blobs = new List<string>();
        
        await foreach (var blob in container.GetBlobsAsync())
        {
            blobs.Add(blob.Name);
        }
        
        return View(blobs);
    }
}
```

### 委任されたアクセス許可を使用する

委任されたアクセス許可を使用して、サインインしているユーザーに代わってAzure サービスを呼び出します。

#### Azure Storageを使用してファイルをアップロードする

次のコントローラーは、委任されたトークンを使用してファイルをAzure Blob Storageにアップロードする方法を示しています。

```csharp
using Azure.Storage.Blobs;
using Microsoft.Identity.Web;

[Authorize]
public class FileController : Controller
{
    private readonly MicrosoftIdentityTokenCredential _credential;
    
    public FileController(MicrosoftIdentityTokenCredential credential)
    {
        _credential = credential;
    }
    
    public async Task<IActionResult> UploadFile(IFormFile file)
    {
        // Credential will automatically acquire delegated token
        var blobClient = new BlobServiceClient(
            new Uri("https://myaccount.blob.core.windows.net"),
            _credential);
        
        var container = blobClient.GetBlobContainerClient("uploads");
        await container.CreateIfNotExistsAsync();
        
        var blob = container.GetBlobClient(file.FileName);
        await blob.UploadAsync(file.OpenReadStream(), overwrite: true);
        
        return Ok($"File {file.FileName} uploaded");
    }
}
```

### アプリケーションのアクセス許可を使用する

ユーザー コンテキストが使用できない場合は、アプリケーションのアクセス許可で Azure サービスを呼び出します。

#### アプリ専用トークンを構成する

`RequestAppToken`を資格情報オプションの`true`に設定して、アプリ専用トークンを取得します。

```csharp
public class AzureService
{
    private readonly MicrosoftIdentityTokenCredential _credential;
    
    public AzureService(MicrosoftIdentityTokenCredential credential)
    {
        _credential = credential;
    }
    
    public async Task<List<string>> ListBlobsAsync()
    {
        // Configure credential for app-only token
        _credential.Options.RequestAppToken = true;
        
        var blobClient = new BlobServiceClient(
            new Uri("https://myaccount.blob.core.windows.net"),
            _credential);
        
        var container = blobClient.GetBlobContainerClient("data");
        var blobs = new List<string>();
        
        await foreach (var blob in container.GetBlobsAsync())
        {
            blobs.Add(blob.Name);
        }
        
        return blobs;
    }
}
```

#### デーモン アプリケーションを作成する

次の例は、アプリ専用のアクセス許可を持つAzure Blob Storageにアクセスするスタンドアロン デーモン アプリケーションを構築する方法を示しています。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;
using Azure.Storage.Blobs;

class Program
{
    static async Task Main(string[] args)
    {
        // Build service provider
        var tokenAcquirerFactory = TokenAcquirerFactory.GetDefaultInstance();
        tokenAcquirerFactory.Services.AddMicrosoftIdentityAzureTokenCredential();
        var sp = tokenAcquirerFactory.Build();
        
        // Get credential
        var credential = sp.GetRequiredService<MicrosoftIdentityTokenCredential>();
        credential.Options.RequestAppToken = true;
        
        // Use with Azure SDK
        var blobClient = new BlobServiceClient(
            new Uri("https://myaccount.blob.core.windows.net"),
            credential);
        
        var container = blobClient.GetBlobContainerClient("data");
        
        await foreach (var blob in container.GetBlobsAsync())
        {
            Console.WriteLine($"Blob: {blob.Name}");
        }
    }
}
```

### エージェント ID を統合する

`MicrosoftIdentityTokenCredential` は、 `Options` プロパティを使用してエージェント ID をサポートします。 次のサービス クラスは、エージェント ID とエージェント ユーザー ID を構成する方法を示しています。

```csharp
using Microsoft.Identity.Web;

public class AgentService
{
    private readonly MicrosoftIdentityTokenCredential _credential;
    
    public AgentService(MicrosoftIdentityTokenCredential credential)
    {
        _credential = credential;
    }
    
    public async Task<List<string>> ListBlobsForAgentAsync(string agentIdentity)
    {
        // Configure for agent identity
        _credential.Options.WithAgentIdentity(agentIdentity);
        _credential.Options.RequestAppToken = true;
        
        var blobClient = new BlobServiceClient(
            new Uri("https://myaccount.blob.core.windows.net"),
            _credential);
        
        var container = blobClient.GetBlobContainerClient("agent-data");
        var blobs = new List<string>();
        
        await foreach (var blob in container.GetBlobsAsync())
        {
            blobs.Add(blob.Name);
        }
        
        return blobs;
    }
    
    public async Task<string> GetSecretForAgentUserAsync(string agentIdentity, Guid userOid, string secretName)
    {
        // Configure for agent user identity
        _credential.Options.WithAgentUserIdentity(agentIdentity, userOid);
        
        var secretClient = new SecretClient(
            new Uri("https://myvault.vault.azure.net"),
            _credential);
        
        var secret = await secretClient.GetSecretAsync(secretName);
        return secret.Value.Value;
    }
}
```

詳細については [、エージェント ID のドキュメント](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/agent-identities) を参照してください。

### FIC とマネージド ID の構成

`MicrosoftIdentityTokenCredential` は、FIC とAzureマネージド ID で動作します。

#### マネージド ID 資格情報の構成

資格情報ソースとしてマネージド ID を使用するには、次の構成を追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity"
      }
    ]
  }
}
```

#### システム割り当てマネージド ID を使用する

Azureにデプロイする際、資格情報はシステム割り当てマネージドIDを自動的に使用します。 次のサービス クラスは、このパターンを示しています。

```csharp
// No additional code needed!
// When deployed to Azure, the credential automatically uses managed identity

public class StorageService
{
    private readonly MicrosoftIdentityTokenCredential _credential;
    
    public StorageService(MicrosoftIdentityTokenCredential credential)
    {
        _credential = credential;
        _credential.Options.RequestAppToken = true;
    }
    
    public async Task<List<string>> ListContainersAsync()
    {
        // Uses managed identity when running in Azure
        var blobClient = new BlobServiceClient(
            new Uri("https://myaccount.blob.core.windows.net"),
            _credential);
        
        var containers = new List<string>();
        await foreach (var container in blobClient.GetBlobContainersAsync())
        {
            containers.Add(container.Name);
        }
        
        return containers;
    }
}
```

#### ユーザー割り当てマネージド ID を使用する

ユーザー割り当てマネージド ID を使用する構成の `ManagedIdentityClientId` を指定します。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity",
        "ManagedIdentityClientId": "user-assigned-identity-client-id"
      }
    ]
  }
}
```

### OWIN 認証を実装する

OWIN を使用 ASP.NET アプリケーションの場合は、Azure トークン資格情報をスタートアップ クラスに登録します。

```csharp
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.OWIN;
using Owin;

public class Startup
{
    public void Configuration(IAppBuilder app)
    {
     app.SetDefaultSignInAsAuthenticationType(CookieAuthenticationDefaults.AuthenticationType);
     app.UseCookieAuthentication(new CookieAuthenticationOptions());

     OwinTokenAcquirerFactory factory = TokenAcquirerFactory.GetDefaultInstance<OwinTokenAcquirerFactory>();

     app.AddMicrosoftIdentityWebApp(factory);
     factory.Services
        .AddMicrosoftIdentityAzureTokenCredential();
      factory.Build();
    }
}
```

### ベスト プラクティスに従う

#### 1. Azure SDK クライアントを再利用する

Azure SDKクライアントはスレッド セーフであるため、要求間で再利用します。 ただし、 `MicrosoftIdentityTokenCredential` はスコープ付きサービスであるため、シングルトンを作成する `AddAzureServices()`では使用できません。

#### 2. 運用環境でマネージド ID を使用する

運用環境では、マネージド ID を使用した証明書なしの認証を優先します。

```csharp
//  Good: Certificateless auth with managed identity
{
  "ClientCredentials": [
    {
      "SourceType": "SignedAssertionFromManagedIdentity"
    }
  ]
}
```

#### 3. Azure SDK例外を処理する

Azure SDK呼び出しを try-catch ブロックでラップして、一般的な障害シナリオを処理します。

```csharp
using Azure;

try
{
    var blob = await blobClient.DownloadAsync();
}
catch (RequestFailedException ex) when (ex.Status == 404)
{
    // Blob not found
}
catch (RequestFailedException ex) when (ex.Status == 403)
{
    // Insufficient permissions
}
catch (RequestFailedException ex)
{
    _logger.LogError(ex, "Azure SDK call failed with status {Status}", ex.Status);
}
```

#### 5. URI の構成を使用する

Azureリソース URI をハードコーディングするのではなく、構成に格納します。

```csharp
//  Bad: Hardcoded URIs
var blobClient = new BlobServiceClient(new Uri("https://myaccount.blob.core.windows.net"), credential);

//  Good: Configuration-driven
var storageUri = _configuration["Azure:Storage:Uri"];
var blobClient = new BlobServiceClient(new Uri(storageUri), credential);
```

### 一般的なエラーのトラブルシューティング

#### "ManagedIdentityCredential 認証に失敗しました" を解決する

**原因**: マネージド ID が有効になっていないか、正しく構成されていません。

**解決策**:

- Azure リソース (App Service、VM など) でマネージド ID を有効にする
- ユーザー割り当て ID の場合は、`ManagedIdentityClientId` を指定します。
- ID に必要な役割が割り当てられていることを確認する

#### "この要求は、この操作を実行する権限がありません" を解決します。

**原因**: Azure RBAC ロールの割り当てがない。

**解決策**:

- マネージド ID またはユーザーに適切なロールを割り当てる
- 例: BLOB 操作の "ストレージ BLOB データ共同作成者"
- ロールの割り当てが反映されるまで最大 5 分待ちます

#### ローカル トークンの取得エラーを修正する

**Cause**: マネージド ID はAzureでのみ機能します。

**解決策**: 別の資格情報ソースをローカルで使用します。

```json
{
  "ClientCredentials": [
    {
      "SourceType": "ClientSecret",
      "ClientSecret": "secret-for-local-dev"
    }
  ]
}
```

#### Azure リソースでスコープ エラーを修正する

**原因**: スコープの形式が正しくありません。

**Solution**: リソース固有のスコープAzure使用します。

- ストレージ: `https://storage.azure.com/user_impersonation` または `.default`
- KeyVault: `https://vault.azure.net/user_impersonation` または `.default`
- Service Bus: `https://servicebus.azure.net/user_impersonation` または `.default`

### 関連コンテンツを調べる

- [.NET 用 Azure SDK ドキュメント](https://learn.microsoft.com/ja-jp/dotnet/azure/sdk/azure-sdk-for-dotnet)
- [マネージドアイデンティティのドキュメント](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)
- [資格情報の構成](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/credentials-overview)
- [エージェント ID](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/agent-identities)
- [ダウンストリーム API の呼び出しの概要](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/overview)

**次の手順**: IDownstreamApi と IAuthorizationHeaderProvider を使用した [カスタム API の呼び出](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/custom-apis) しについて説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/call-downstream-apis/custom-apis"} -->
## カスタム API の呼び出し

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/custom-apis
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Web を使用して、IDownstreamApi、IAuthorizationHeaderProvider、および HttpClient ベースのアプローチを用いてアプリ内で独自の保護された API を呼び出します。

Microsoft。Identity.Web には、独自の保護された API を呼び出すための 3 つの方法 (IDownstreamApi、IAuthorizationHeaderProvider、MicrosoftIdentityMessageHandler) が用意されています。

### アプローチを選択する

カスタム REST API を呼び出すときは、ニーズに応じて次の 3 つの主要なオプションがあります。

| 方法 | 複雑さ | 柔軟性 | ユースケース(事例) |
| --- | --- | --- | --- |
| **IDownstreamApi** | 低 | 中程度 | 構成による標準 REST API |
| **MicrosoftIdentityMessageHandler** | 中程度 | 高 | DI と構成可能なパイプラインを使用した HttpClient |
| **IAuthorizationHeaderProvider** | 高 | 非常に高 | HTTP 要求を完全に制御する |

### 標準シナリオで IDownstreamApi を使用する

`IDownstreamApi` では、トークンの自動取得を使用して REST API を呼び出すための単純な構成駆動型アプローチが提供されます。

#### パッケージをインストールする

DownstreamApi NuGet パッケージをプロジェクトに追加します。

```bash
dotnet add package Microsoft.Identity.Web.DownstreamApi
```

#### API 設定を構成する

appsettings.jsonで API を定義します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "ClientCredentials": [
      {
        "SourceType": "ClientSecret",
        "ClientSecret": "your-client-secret"
      }
    ]
  },
  "DownstreamApis": {
    "MyApi": {
      "BaseUrl": "https://api.example.com",
      "Scopes": ["api://my-api-client-id/read", "api://my-api-client-id/write"],
      "RelativePath": "api/v1",
      "RequestAppToken": false
    },
    "PartnerApi": {
      "BaseUrl": "https://partner.example.com",
      "Scopes": ["api://partner-api-id/.default"],
      "RequestAppToken": true
    }
  }
}
```

#### ASP.NET Coreを設定する

認証とダウンストリーム API サービスを `Program.cs` ファイルに登録します。

```csharp
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// Add authentication
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

// Register downstream APIs
builder.Services.AddDownstreamApis(
    builder.Configuration.GetSection("DownstreamApis"));

builder.Services.AddControllersWithViews();

var app = builder.Build();
app.UseAuthentication();
app.UseAuthorization();
app.MapControllers();
app.Run();
```

#### 基本的な API 操作を実行する

次のコントローラーは、構成されたダウンストリーム API に対する GET、POST、PUT、および DELETE 操作を示しています。

```csharp
using Microsoft.Identity.Abstractions;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

[Authorize]
public class ProductsController : Controller
{
    private readonly IDownstreamApi _api;
    
    public ProductsController(IDownstreamApi api)
    {
        _api = api;
    }
    
    // GET request
    public async Task<IActionResult> Index()
    {
        var products = await _api.GetForUserAsync<List<Product>>(
            "MyApi",
            "products");
        
        return View(products);
    }
    
    // Call downstream API with GET request with query parameters
    public async Task<IActionResult> Details(int id)
    {
        var product = await _api.GetForUserAsync<Product>(
            "MyApi",
            $"products/{id}");
        
        return View(product);
    }
    
    // Call downstream API with POST request
    [HttpPost]
    public async Task<IActionResult> Create([FromBody] Product product)
    {
        var created = await _api.PostForUserAsync<Product, Product>(
            "MyApi",
            "products",
            product);
        
        return CreatedAtAction(nameof(Details), new { id = created.Id }, created);
    }
    
    // Call downstream API with PUT request
    [HttpPut("{id}")]
    public async Task<IActionResult> Update(int id, [FromBody] Product product)
    {
        var updated = await _api.PutForUserAsync<Product, Product>(
            "MyApi",
            $"products/{id}",
            product);
        
        return Ok(updated);
    }
    
    // Call downstream API with DELETE request
    [HttpDelete("{id}")]
    public async Task<IActionResult> Delete(int id)
    {
        await _api.DeleteForUserAsync<Product>(
            "MyApi",
            $"products/{id}");
        
        return NoContent();
    }
}
```

#### 高度な IDownstreamApi オプションを構成する

これらのオプションを使用して、要求ヘッダーのカスタマイズ、構成のオーバーライド、クエリ パラメーターの追加、応答ヘッダーの読み取りを行います。

##### カスタム ヘッダーとオプションを追加する

次の例では、送信要求にカスタム HTTP ヘッダーを追加します。

```csharp
public async Task<IActionResult> GetDataWithHeaders()
{
    var options = new DownstreamApiOptions
    {
        CustomizeHttpRequestMessage = message =>
        {
            message.Headers.Add("X-Custom-Header", "MyValue");
            message.Headers.Add("X-Request-Id", Guid.NewGuid().ToString());
            message.Headers.Add("X-Correlation-Id", HttpContext.TraceIdentifier);
        }
    };
    
    var data = await _api.CallApiForUserAsync<MyData>(
        "MyApi",
        options,
        content: null);
    
    return Ok(data);
}
```

##### 要求ごとに構成をオーバーライドする

次の例では、1 つの要求のベース URL、スコープ、トークンの種類をオーバーライドします。

```csharp
public async Task<IActionResult> CallDifferentEndpoint()
{
    var options = new DownstreamApiOptions
    {
        BaseUrl = "https://alternative-api.example.com",
        RelativePath = "v2/data",
        Scopes = new[] { "api://alternative/.default" },
        RequestAppToken = true
    };
    
    var data = await _api.CallApiForAppAsync<MyData>(
        "MyApi",
        options);
    
    return Ok(data);
}
```

##### クエリ パラメーターを追加する

次の例では、相対パスにクエリ パラメーターを含む検索要求を作成します。

```csharp
public async Task<IActionResult> Search(string query, int page, int pageSize)
{
    var options = new DownstreamApiOptions
    {
        RelativePath = $"search?q={Uri.EscapeDataString(query)}&page={page}&pageSize={pageSize}"
    };
    
    var results = await _api.GetForUserAsync<SearchResults>(
        "MyApi",
        options);
    
    return Ok(results);
}
```

オプションの ExtraQueryParameters ディクショナリを使用することもできます。

##### 応答ヘッダーを処理する

次の例では、応答ヘッダーからレート制限情報を読み取ります。

```csharp
public async Task<IActionResult> GetWithHeaders()
{
    var response = await _api.CallApiAsync<MyData>(
        "MyApi",
        options =>
        {
            options.RelativePath = "data";
        });
    
    // Access response headers
    if (response.Headers.TryGetValues("X-RateLimit-Remaining", out var values))
    {
        var remaining = values.FirstOrDefault();
        _logger.LogInformation("Rate limit remaining: {Remaining}", remaining);
    }
    
    return Ok(response.Content);
}
```

#### IDownstreamApi を使用してアプリ専用トークンを取得する

`GetForAppAsync`を使用して、委任されたユーザーアクセス許可ではなく、アプリケーションのアクセス許可を持つ API を呼び出します。

```csharp
[ApiController]
[Route("api/[controller]")]
public class DataController : ControllerBase
{
    private readonly IDownstreamApi _api;
    
    public DataController(IDownstreamApi api)
    {
        _api = api;
    }
    
    [HttpGet("batch")]
    public async Task<ActionResult> GetBatchData()
    {
        // Call with application permissions
        var data = await _api.GetForAppAsync<BatchData>(
            "MyApi",
            "batch/process");
        
        return Ok(data);
    }
}
```

### HttpClient 統合に MicrosoftIdentityMessageHandler を使用する

`MicrosoftIdentityMessageHandler` は、httpClient パイプラインにMicrosoft Entra認証を自動的に追加します。

#### MicrosoftIdentityMessageHandler を使用するタイミングを特定する

- HTTP 要求をきめ細かく制御する必要がある
- 複数のメッセージ ハンドラーを作成する場合
- 既存の HttpClient ベースのコードと統合している
- 生の HttpResponseMessage にアクセスする必要がある

### MicrosoftIdentityMessageHandler のオーバーロードを設定する

`MicrosoftIdentityMessageHandler` は、HttpClient 要求に認証を追加する `DelegatingHandler` です。 このハンドラーは、トークンの自動取得で完全な HttpClient 機能が必要な場合に使用します。 `AddMicrosoftIdentityMessageHandler` 拡張メソッドを使用すると、自動Microsoft Entra ID認証を使用して HttpClient を柔軟に構成できます。

- **パラメーターなし**: 要求ごとの構成の柔軟性
- **オプション インスタンス**: 事前構成済みのオプション オブジェクトの場合
- **アクション デリゲート**: インライン構成の場合 (最も一般的)
- **IConfiguration**: appsettings.json からの構成用

シナリオに最適なオーバーロードを選択し、ダウンストリーム API 呼び出しの自動認証を利用します。

#### 要求ごとの構成にパラメーターなしのオーバーロードを使用する

このオーバーロードを使用して、要求ごとに認証オプションを構成します。

```csharp
services.AddHttpClient("FlexibleClient")
    .AddMicrosoftIdentityMessageHandler();

// Later, in a service:
var request = new HttpRequestMessage(HttpMethod.Get, "/api/data")
    .WithAuthenticationOptions(options =>
    {
        options.Scopes.Add("https://api.example.com/.default");
    });

var response = await httpClient.SendAsync(request);
```

#### 事前構成済みのオプション インスタンスを渡す

事前構成済みの options オブジェクトがある場合は、このオーバーロードを使用します。

```csharp
var options = new MicrosoftIdentityMessageHandlerOptions
{
    Scopes = { "https://graph.microsoft.com/.default" }
};
options.WithAgentIdentity("agent-application-id");

services.AddHttpClient("GraphClient", client =>
{
    client.BaseAddress = new Uri("https://graph.microsoft.com");
})
.AddMicrosoftIdentityMessageHandler(options);
```

#### アクション デリゲートを使用してインラインで構成する

このオーバーロードは、最も一般的なシナリオであるインライン構成に使用します。

```csharp
services.AddHttpClient("MyApiClient", client =>
{
    client.BaseAddress = new Uri("https://api.example.com");
})
.AddMicrosoftIdentityMessageHandler(options =>
{
    options.Scopes.Add("https://api.example.com/.default");
    options.RequestAppToken = true;
});
```

#### appsettings.json から構成を読み込む

構成ファイルから設定を直接バインドするには、このオーバーロードを使用します。

**appsettings.json:**

```json
{
  "DownstreamApi": {
    "Scopes": ["https://api.example.com/.default"]
  },
  "GraphApi": {
    "Scopes": ["https://graph.microsoft.com/.default", "User.Read"]
  }
}
```

**Program.cs:**

```csharp
services.AddHttpClient("DownstreamApiClient", client =>
{
    client.BaseAddress = new Uri("https://api.example.com");
})
.AddMicrosoftIdentityMessageHandler(
    configuration.GetSection("DownstreamApi"),
    "DownstreamApi");

services.AddHttpClient("GraphClient", client =>
{
    client.BaseAddress = new Uri("https://graph.microsoft.com");
})
.AddMicrosoftIdentityMessageHandler(
    configuration.GetSection("GraphApi"),
    "GraphApi");
```

#### 構成例を確認する

これらの例では、メッセージ ハンドラーの一般的な構成パターンを示します。

##### 単純な Web API クライアントを作成する

次の例では、Weather API クライアントを登録して使用します。

```csharp
// Configure in Program.cs
services.AddHttpClient("WeatherApiClient", client =>
{
    client.BaseAddress = new Uri("https://api.weather.com");
})
.AddMicrosoftIdentityMessageHandler(options =>
{
    options.Scopes.Add("https://api.weather.com/.default");
});

// Use in a controller or service
public class WeatherService
{
    private readonly HttpClient _httpClient;
    
    public WeatherService(IHttpClientFactory factory)
    {
        _httpClient = factory.CreateClient("WeatherApiClient");
    }
    
    public async Task<WeatherForecast> GetForecastAsync(string city)
    {
        var response = await _httpClient.GetAsync($"/forecast/{city}");
        response.EnsureSuccessStatusCode();
        return await response.Content.ReadFromJsonAsync<WeatherForecast>();
    }
}
```

##### 複数の API クライアントを構成する

次の例では、スコープとトークンの種類が異なる 2 つの個別の API クライアントを登録します。

```csharp
// Configure multiple clients in Program.cs
services.AddHttpClient("ApiClient1")
    .AddMicrosoftIdentityMessageHandler(options =>
    {
        options.Scopes.Add("https://api1.example.com/.default");
    });

services.AddHttpClient("ApiClient2")
    .AddMicrosoftIdentityMessageHandler(options =>
    {
        options.Scopes.Add("https://api2.example.com/.default");
        options.RequestAppToken = true;
    });

// Use in a service
public class MultiApiService
{
    private readonly HttpClient _client1;
    private readonly HttpClient _client2;
    
    public MultiApiService(IHttpClientFactory factory)
    {
        _client1 = factory.CreateClient("ApiClient1");
        _client2 = factory.CreateClient("ApiClient2");
    }
    
    public async Task<string> GetFromBothApisAsync()
    {
        var data1 = await _client1.GetStringAsync("/data");
        var data2 = await _client2.GetStringAsync("/data");
        return $"{data1} | {data2}";
    }
}
```

##### appsettings.json から複雑なオプションを読み込む

次の例では、共有構成セクションから複数の API 構成をバインドします。

**appsettings.json:**

```json
{
  "DownstreamApis": {
    "CustomerApi": {
      "Scopes": ["api://customer-api/.default"]
    },
    "OrderApi": {
      "Scopes": ["api://order-api/.default"]
    },
    "InventoryApi": {
      "Scopes": ["api://inventory-api/.default"]
    }
  }
}
```

**Program.cs:**

```csharp
var downstreamApis = configuration.GetSection("DownstreamApis");

services.AddHttpClient("CustomerApiClient", client =>
{
    client.BaseAddress = new Uri("https://customer-api.example.com");
})
.AddMicrosoftIdentityMessageHandler(
    downstreamApis.GetSection("CustomerApi"),
    "CustomerApi");

services.AddHttpClient("OrderApiClient", client =>
{
    client.BaseAddress = new Uri("https://order-api.example.com");
})
.AddMicrosoftIdentityMessageHandler(
    downstreamApis.GetSection("OrderApi"),
    "OrderApi");

services.AddHttpClient("InventoryApiClient", client =>
{
    client.BaseAddress = new Uri("https://inventory-api.example.com");
})
.AddMicrosoftIdentityMessageHandler(
    downstreamApis.GetSection("InventoryApi"),
    "InventoryApi");
```

#### 要求ごとのオプションをオーバーライドする

`WithAuthenticationOptions`拡張メソッドを使用して、要求ごとに既定のオプションをオーバーライドできます。

```csharp
// Configure client with default options
services.AddHttpClient("ApiClient")
    .AddMicrosoftIdentityMessageHandler(options =>
    {
        options.Scopes.Add("https://api.example.com/.default");
    });

// Override for specific requests
public class MyService
{
    private readonly HttpClient _httpClient;
    
    public MyService(IHttpClientFactory factory)
    {
        _httpClient = factory.CreateClient("ApiClient");
    }
    
    public async Task<string> GetSensitiveDataAsync()
    {
        // Override scopes for this specific request
        var request = new HttpRequestMessage(HttpMethod.Get, "/api/sensitive")
            .WithAuthenticationOptions(options =>
            {
                options.Scopes.Clear();
                options.Scopes.Add("https://api.example.com/sensitive.read");
                options.RequestAppToken = true;
            });
        
        var response = await _httpClient.SendAsync(request);
        response.EnsureSuccessStatusCode();
        return await response.Content.ReadAsStringAsync();
    }
}
```

#### 高度なシナリオを実装する

次のセクションでは、エージェント ID、ハンドラーの構成、および自動チャレンジ処理について説明します。

##### エージェントのアイデンティティの構成

アプリケーションが別のアプリケーションの代わりに動作する必要がある場合は、エージェント ID を使用します。

```csharp
services.AddHttpClient("AgentClient")
    .AddMicrosoftIdentityMessageHandler(options =>
    {
        options.Scopes.Add("https://graph.microsoft.com/.default");
        options.WithAgentIdentity("agent-application-id");
        options.RequestAppToken = true;
    });
```

##### 他のハンドラーと共に作成する

パイプライン内の複数のハンドラーを連結して、ログ記録、再試行、またはその他の横断的な問題を追加します。

```csharp
services.AddHttpClient("ApiClient")
    .AddMicrosoftIdentityMessageHandler(options =>
    {
        options.Scopes.Add("https://api.example.com/.default");
    })
    .AddHttpMessageHandler<LoggingHandler>()
    .AddHttpMessageHandler<RetryHandler>();
```

##### WWW-Authenticate の課題に対処する

ハンドラーは、条件付きアクセス シナリオ WWW-Authenticate チャレンジを自動的に処理します。

```csharp
// No additional code needed - automatic handling
services.AddHttpClient("ProtectedApiClient")
    .AddMicrosoftIdentityMessageHandler(options =>
    {
        options.Scopes.Add("https://api.example.com/.default");
    });

// The handler will automatically:
// 1. Detect 401 responses with WWW-Authenticate challenges
// 2. Extract required claims from the challenge
// 3. Acquire a new token with the additional claims
// 4. Retry the request with the new token
```

#### エラーを処理する

次の例では、メッセージ ハンドラーを介して API を呼び出すときに、認証エラーと HTTP エラーを個別にキャッチします。

```csharp
public class MyService
{
    private readonly HttpClient _httpClient;
    private readonly ILogger<MyService> _logger;
    
    public MyService(IHttpClientFactory factory, ILogger<MyService> logger)
    {
        _httpClient = factory.CreateClient("ApiClient");
        _logger = logger;
    }
    
    public async Task<string> GetDataWithErrorHandlingAsync()
    {
        try
        {
            var response = await _httpClient.GetAsync("/api/data");
            response.EnsureSuccessStatusCode();
            return await response.Content.ReadAsStringAsync();
        }
        catch (MicrosoftIdentityAuthenticationException authEx)
        {
            _logger.LogError(authEx, "Authentication failed: {Message}", authEx.Message);
            throw;
        }
        catch (HttpRequestException httpEx)
        {
            _logger.LogError(httpEx, "HTTP request failed: {Message}", httpEx.Message);
            throw;
        }
    }
}
```

### 最大限のコントロールを実現するために IAuthorizationHeaderProvider を使用する

`IAuthorizationHeaderProvider` では、HTTP 要求を完全に制御するために承認ヘッダーに直接アクセスできます。

#### IAuthorizationHeaderProvider を使用するタイミングを特定する

- HTTP 要求の構築を完全に制御する必要がある
- 標準以外の HTTP API と統合している
- DI なしで HttpClient を使用する必要がある
- カスタム HTTP 抽象化を構築している

#### 基本的な操作を実行する

次のコントローラーは、承認ヘッダーを取得し、手動の HTTP 要求にアタッチします。

```csharp
using Microsoft.Identity.Abstractions;

[Authorize]
public class CustomApiController : Controller
{
    private readonly IAuthorizationHeaderProvider _headerProvider;
    private readonly ILogger<CustomApiController> _logger;
    
    public CustomApiController(
        IAuthorizationHeaderProvider headerProvider,
        ILogger<CustomApiController> logger)
    {
        _headerProvider = headerProvider;
        _logger = logger;
    }
    
    public async Task<IActionResult> GetData()
    {
        // Get authorization header (includes "Bearer " prefix)
        var authHeader = await _headerProvider.CreateAuthorizationHeaderForUserAsync(
            scopes: new[] { "api://my-api/read" });
        
        using var client = new HttpClient();
        client.DefaultRequestHeaders.Add("Authorization", authHeader);
        client.DefaultRequestHeaders.Add("X-Custom-Header", "MyValue");
        
        var response = await client.GetAsync("https://api.example.com/data");
        response.EnsureSuccessStatusCode();
        
        var content = await response.Content.ReadAsStringAsync();
        return Content(content, "application/json");
    }
}
```

#### アプリ専用トークンを取得する

`CreateAuthorizationHeaderForAppAsync`を使用して、バックグラウンドまたはデーモンシナリオ用のアプリ専用トークンを取得します。

```csharp
public async Task<IActionResult> GetBackgroundData()
{
    // Get app-only authorization header
    var authHeader = await _headerProvider.CreateAuthorizationHeaderForAppAsync(
        scopes: new[] { "api://my-api/.default" });
    
    using var client = new HttpClient();
    client.DefaultRequestHeaders.Add("Authorization", authHeader);
    
    var response = await client.GetAsync("https://api.example.com/background");
    var data = await response.Content.ReadFromJsonAsync<BackgroundData>();
    
    return Ok(data);
}
```

#### カスタム HTTP ライブラリとの統合

次の例では、サードパーティの HTTP ライブラリで IAuthorizationHeaderProvider を使用します。

```csharp
public async Task<IActionResult> CallWithRestSharp()
{
    var authHeader = await _headerProvider.CreateAuthorizationHeaderForUserAsync(
        scopes: new[] { "api://my-api/read" });
    
    // Example with RestSharp
    var client = new RestClient("https://api.example.com");
    var request = new RestRequest("data", Method.Get);
    request.AddHeader("Authorization", authHeader);
    
    var response = await client.ExecuteAsync<MyData>(request);
    
    return Ok(response.Data);
}
```

#### 詳細設定オプションを構成する

次の例では、明示的なスコープとトークン取得設定を使用して `AuthorizationHeaderProviderOptions` オブジェクトを作成します。

```csharp
public async Task<IActionResult> GetDataWithOptions()
{
    var options = new AuthorizationHeaderProviderOptions
    {
        Scopes = new[] { "api://my-api/read" },
        RequestAppToken = false,
        AcquireTokenOptions = new AcquireTokenOptions
        {
            AuthenticationOptionsName = JwtBearerDefaults.AuthenticationScheme,
            ForceRefresh = false,
            Claims = null
        }
    };
    
    var authHeader = await _headerProvider.CreateAuthorizationHeaderAsync(options);
    
    using var client = new HttpClient();
    client.DefaultRequestHeaders.Add("Authorization", authHeader);
    
    var response = await client.GetAsync("https://api.example.com/data");
    var data = await response.Content.ReadFromJsonAsync<MyData>();
    
    return Ok(data);
}
```

### 方法を比較する

次の条件を使用して、シナリオに最適なアプローチを選択します。

#### IDownstreamApi は、次の場合に使用します。

標準 REST API の呼び出し 構成主導型のアプローチが必要 自動シリアル化/逆シリアル化が必要 最小限のコードが必要 Microsoft.Identity.Web のパターンに従う

**Example:**

```csharp
var product = await _api.GetForUserAsync<Product>("MyApi", "products/123");
```

#### 次の場合に MicrosoftIdentityMessageHandler を使用します。

完全な HttpClient 機能が必要 複数のハンドラーを作成する HttpClientFactory パターンの使用 HttpResponseMessage へのアクセスが必要 既存の HttpClient コードとの統合

**Example:**

```csharp
var response = await _httpClient.GetAsync("api/products/123");
var product = await response.Content.ReadFromJsonAsync<Product>();
```

#### 次の場合に IAuthorizationHeaderProvider を使用します。

HTTP 要求を完全に制御する必要がある カスタム HTTP ライブラリの使用 カスタム抽象化の構築 HttpClientFactory を使用できない 要求を手動で構築する必要がある

**Example:**

```csharp
var authHeader = await _headerProvider.CreateAuthorizationHeaderForUserAsync(scopes);
client.DefaultRequestHeaders.Add("Authorization", authHeader);
```

### エラーを処理する

次のセクションでは、各アプローチのエラー処理パターンを示します。

#### IDownstreamApi エラーの処理

次の例では、同意チャレンジ、HTTP 状態エラー、および一般的な例外をキャッチします。

```csharp
try
{
    var data = await _api.GetForUserAsync<MyData>("MyApi", "data");
}
catch (MicrosoftIdentityWebChallengeUserException ex)
{
    // User needs to consent
    _logger.LogWarning(ex, "Consent required for scopes: {Scopes}", string.Join(", ", ex.Scopes));
    throw; // Let ASP.NET Core handle consent flow
}
catch (HttpRequestException ex) when (ex.StatusCode == System.Net.HttpStatusCode.NotFound)
{
    return NotFound("Resource not found");
}
catch (HttpRequestException ex) when (ex.StatusCode == System.Net.HttpStatusCode.Unauthorized)
{
    return Unauthorized("API returned 401");
}
catch (Exception ex)
{
    _logger.LogError(ex, "API call failed");
    return StatusCode(500, "An error occurred");
}
```

#### MicrosoftIdentityMessageHandler エラーを処理する

次の例では、応答状態コードを調べ、詳細なエラー情報をログに記録します。

```csharp
try
{
    var response = await _httpClient.GetAsync("api/data");
    
    if (!response.IsSuccessStatusCode)
    {
        var error = await response.Content.ReadAsStringAsync();
        _logger.LogError("API returned {StatusCode}: {Error}", response.StatusCode, error);
        return StatusCode((int)response.StatusCode, error);
    }
    
    var data = await response.Content.ReadFromJsonAsync<MyData>();
    return Ok(data);
}
catch (HttpRequestException ex)
{
    _logger.LogError(ex, "HTTP request failed");
    return StatusCode(500, "Failed to call API");
}
```

### ベスト プラクティスに従う

これらのパターンを適用して、信頼性の高い保守可能な API 統合を構築します。

#### 1. タイムアウト値を構成する

要求が無期限にハングするのを防ぐために、明示的なタイムアウトを設定します。

```csharp
builder.Services.AddDownstreamApi("MyApi", options =>
{
    options.BaseUrl = "https://api.example.com";
    options.HttpClientName = "MyApi";
});

builder.Services.AddHttpClient("MyApi", client =>
{
    client.Timeout = TimeSpan.FromSeconds(30);
});
```

#### 2. 型指定されたクライアントを使用する

`IDownstreamApi`を型指定されたクライアント インターフェイスにラップして、テスト可能性とカプセル化を向上させます。

```csharp
public interface IProductApiClient
{
    Task<List<Product>> GetProductsAsync();
    Task<Product> GetProductAsync(int id);
    Task<Product> CreateProductAsync(Product product);
}

public class ProductApiClient : IProductApiClient
{
    private readonly IDownstreamApi _api;
    
    public ProductApiClient(IDownstreamApi api)
    {
        _api = api;
    }
    
    public Task<List<Product>> GetProductsAsync() =>
        _api.GetForUserAsync<List<Product>>("MyApi", "products");
    
    public Task<Product> GetProductAsync(int id) =>
        _api.GetForUserAsync<Product>("MyApi", $"products/{id}");
    
    public Task<Product> CreateProductAsync(Product product) =>
        _api.PostForUserAsync<Product, Product>("MyApi", "products", product);
}

// Register
builder.Services.AddScoped<IProductApiClient, ProductApiClient>();
```

#### 3. ログ要求の詳細

API 呼び出しの期間と結果を追跡して、パフォーマンスのボトルネックを特定します。

```csharp
public async Task<IActionResult> GetDataWithLogging()
{
    _logger.LogInformation("Calling MyApi for data");
    
    var stopwatch = Stopwatch.StartNew();
    
    try
    {
        var data = await _api.GetForUserAsync<MyData>("MyApi", "data");
        
        stopwatch.Stop();
        _logger.LogInformation("API call succeeded in {ElapsedMs}ms", stopwatch.ElapsedMilliseconds);
        
        return Ok(data);
    }
    catch (Exception ex)
    {
        stopwatch.Stop();
        _logger.LogError(ex, "API call failed after {ElapsedMs}ms", stopwatch.ElapsedMilliseconds);
        throw;
    }
}
```

### OWIN のサポートを実装する

アプリケーションが ASP.NET Core ではなくクラシック ASP.NET パイプラインで実行されている場合は、OWIN 統合を使用します。

```csharp
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.OWIN;
using Owin;

public class Startup
{
    public void Configuration(IAppBuilder app)
    {
      OwinTokenAcquirerFactory factory = TokenAcquirerFactory.GetDefaultInstance<OwinTokenAcquirerFactory>();

      app.AddMicrosoftIdentityWebApp(factory);
      factory.Services
        .AddDownstreamApis(factory.Configuration.GetSection("DownstreamAPI"))
        .AddInMemoryTokenCaches();
        factory.Build();
    }
}
```

### 関連コンテンツを調べる

- [Web Apps からの呼び出し](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/from-web-apps)
- [Web API からの呼び出し](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/from-web-apis)
- [Microsoft Graph 統合](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/microsoft-graph)
- [エージェント ID](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/agent-identities)

**次の手順**: デシジョン ツリーとすべてのアプローチの比較に関する [メイン ドキュメント](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/overview) を確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/call-downstream-apis/from-web-apis"} -->
## Web API からダウンストリーム API を呼び出す

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/from-web-apis
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Web を使用し、アプリケーションでオンビヘーフ・オブ (OBO) フローを使って、ASP.NET Core および OWIN Web API からダウンストリーム API を呼び出します。

この記事では、Microsoft.Identity.Web を使用して、ASP.NET Core および OWIN web API からダウンストリーム API を呼び出す方法について説明します。 この記事では **、On-Behalf-Of (OBO) フロー**に焦点を当てています。このフローでは、API がクライアントからトークンを受け取り、それを新しいトークンと交換して別の API を呼び出します。

### 代理フローを理解する

On-Behalf-Of (OBO) フローを使用すると、Web API は API を呼び出したユーザーに代わってダウンストリーム API を呼び出します。 このフローでは、呼び出しチェーン全体でユーザーの ID とアクセス許可が維持されます。

#### OBO フロー図を確認する

次の図は、API、Microsoft Entra ID、およびダウンストリーム API の間の OBO フローのしくみを示しています。

```mermaid
sequenceDiagram
    participant Client as Client App
    participant YourAPI as Your Web API
    participant AzureAD as Microsoft Entra ID
    participant DownstreamAPI as Downstream API

    Client->>YourAPI: 1. Call with access token
    Note over YourAPI: Validate token
    YourAPI->>AzureAD: 2. OBO request with user token
    AzureAD->>AzureAD: 3. Validate & check consent
    AzureAD->>YourAPI: 4. New access token for downstream API
    Note over YourAPI: Cache token for user
    YourAPI->>DownstreamAPI: 5. Call with new token
    DownstreamAPI->>YourAPI: 6. Return data
    YourAPI->>Client: 7. Return processed data
```

### 前提条件の確認

開始する前に、次の準備が整っていることを確認します。

- JWT Bearer 認証で構成された Web API
- ダウンストリーム API への API アクセス許可を使用したアプリの登録
- クライアント アプリには、API を呼び出すアクセス許可が必要です
- ユーザーが API とダウンストリーム API の両方に同意している必要がある

### ASP.NET Coreで実装する

次の手順では、OBO フローを使用してダウンストリーム API を呼び出す ASP.NET Core Web API を構成する方法を示します。

#### 1. 認証を構成する

明示的な認証スキームを使用して JWT Bearer 認証を設定します。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// Add authentication with explicit scheme
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

builder.Services.AddAuthorization();
builder.Services.AddControllers();

var app = builder.Build();

app.UseAuthentication();
app.UseAuthorization();

app.MapControllers();
app.Run();
```

#### 2. appsettings.json を構成する

Microsoft Entra アプリ登録の詳細とダウンストリーム API 構成を `appsettings.json` に追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-api-client-id",
    "ClientCredentials": [
      {
        "SourceType": "ClientSecret",
        "ClientSecret": "your-client-secret"
      }
    ],
    "Audience": "api://your-api-client-id"
  },
  "DownstreamApis": {
    "GraphAPI": {
      "BaseUrl": "https://graph.microsoft.com/v1.0",
      "Scopes": ["https://graph.microsoft.com/.default"]
    },
    "PartnerAPI": {
      "BaseUrl": "https://partnerapi.example.com",
      "Scopes": ["api://partner-api-id/read"]
    }
  }
}
```

#### 3. ダウンストリーム API のサポートを追加する

構成セクションからダウンストリーム API を登録します。

```csharp
using Microsoft.Identity.Web;

builder.Services.AddDownstreamApis(
    builder.Configuration.GetSection("DownstreamApis"));
```

#### 4. API からダウンストリーム API を呼び出す

コントローラーに `IDownstreamApi` を挿入し、それを使用して、ユーザーの代わりにダウンストリーム API を呼び出します。

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Identity.Web;
using Microsoft.Identity.Abstractions;

[Authorize]
[ApiController]
[Route("api/[controller]")]
public class DataController : ControllerBase
{
    private readonly IDownstreamApi _downstreamApi;
    private readonly ILogger<DataController> _logger;

    public DataController(
        IDownstreamApi downstreamApi,
        ILogger<DataController> logger)
    {
        _downstreamApi = downstreamApi;
        _logger = logger;
    }

    [HttpGet("userdata")]
    public async Task<ActionResult<UserData>> GetUserData()
    {
        try
        {
            // Call downstream API using OBO flow
            // Token from incoming request is automatically used
            var userData = await _downstreamApi.GetForUserAsync<UserData>(
                "PartnerAPI",
                "api/users/me");

            return Ok(userData);
        }
        catch (MicrosoftIdentityWebChallengeUserException ex)
        {
            // User needs to consent to downstream API permissions
            _logger.LogWarning(ex, "User consent required for downstream API");
            return Unauthorized(new { error = "consent_required", scopes = ex.Scopes });
        }
        catch (HttpRequestException ex)
        {
            _logger.LogError(ex, "Downstream API call failed");
            return StatusCode(500, "Failed to retrieve data from downstream service");
        }
    }

    [HttpPost("process")]
    public async Task<ActionResult<ProcessResult>> ProcessData([FromBody] DataRequest request)
    {
        // Call downstream API with POST
        var result = await _downstreamApi.PostForUserAsync<DataRequest, ProcessResult>(
            "PartnerAPI",
            "api/process",
            request);

        return Ok(result);
    }
}
```

### トークン キャッシュの構成

デプロイ環境に基づいてトークン キャッシュ戦略を選択します。

#### 開発にメモリ内キャッシュを使用する

次のコードは、開発にのみ適したメモリ内トークン キャッシュを追加します。

```csharp
builder.Services.AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();
```

**警告**: 運用には分散キャッシュを使用します。

#### 運用に分散キャッシュを使用する

複数のインスタンスを含む運用 API の場合は、分散キャッシュを使用します。

```csharp
using Microsoft.Extensions.Caching.StackExchangeRedis;

builder.Services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = builder.Configuration.GetConnectionString("Redis");
    options.InstanceName = "MyWebApi";
});

builder.Services.AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDistributedTokenCaches();
```

#### 他の分散キャッシュ プロバイダーを構成する

分散キャッシュ プロバイダーとして、SQL Server、Cosmos DB、または PostgreSQL を使用することもできます。

```csharp
// SQL Server
builder.Services.AddDistributedSqlServerCache(options =>
{
    options.ConnectionString = builder.Configuration.GetConnectionString("TokenCacheDb");
    options.SchemaName = "dbo";
    options.TableName = "TokenCache";
});

// Cosmos DB
builder.Services.AddCosmosDbTokenCaches(options =>
{
    options.DatabaseId = "TokenCache";
    options.ContainerId = "Tokens";
});

// PostgreSQL (requires Microsoft.Extensions.Caching.Postgres)
builder.Services.AddDistributedPostgresCache(options =>
{
    options.ConnectionString = builder.Configuration.GetConnectionString("PostgresCache");
    options.SchemaName = builder.Configuration["PostgresCache:SchemaName"];
    options.TableName = builder.Configuration["PostgresCache:TableName"];
    options.CreateIfNotExists = builder.Configuration.GetValue<bool>("PostgresCache:CreateIfNotExists");
});
```

### OBO を使用して実行時間の長いプロセスを処理する

実行時間の長いバックグラウンド プロセスでは、ユーザーのトークンの有効期限が切れる可能性があるため、特別な処理が必要です。

#### トークンの有効期限チャレンジを理解する

次の図は、トークンの有効期限が実行時間の長いプロセスに与える影響を示しています。

```mermaid
graph TD
    A[Client calls API] --> B[API receives user token]
    B --> C[API starts long process]
    C --> D{Token expires?}
    D -->|Yes| E[ OBO fails]
    D -->|No| F[ OBO succeeds]

    style E fill:#f8d7da
    style F fill:#d4edda
```

#### セッション キー戦略を選択する

実行時間の長い OBO プロセスでは、 **セッション キー** を使用して、キャッシュされた OBO トークンを特定のバックグラウンド ワークフローに関連付けます。 次の 2 つのオプションがあります。

| 方法 | いつ使用するか |
| --- | --- |
| **明示的なキー** - 独自のキー (たとえば、 `Guid`) を指定します。 | 作業項目の自然な識別子 (プロセス ID、ジョブ ID など) が既にあります。 |
| **`AllocateForMe`** - トークン レイヤーによってキーが自動生成されます | 自然な識別子がない場合、または ID プラットフォームでキーの一意性を管理する必要があります。 SDK は内部で `hash(client_token)` を使用します |

#### 明示的なキーを使用して実行時間の長いプロセスを実装する

次の例は、実行時間の長いバックグラウンド ワークフローに、プロセス ID などの明示的なキーを使用する方法を示しています。

```csharp
[Authorize]
[ApiController]
[Route("api/[controller]")]
public class ProcessingController : ControllerBase
{
    private readonly IDownstreamApi _downstreamApi;
    private readonly IBackgroundTaskQueue _taskQueue;

    public ProcessingController(
        IDownstreamApi downstreamApi,
        IBackgroundTaskQueue taskQueue)
    {
        _downstreamApi = downstreamApi;
        _taskQueue = taskQueue;
    }

    [HttpPost("start")]
    public async Task<ActionResult<ProcessStatus>> StartLongProcess([FromBody] ProcessRequest request)
    {
        var processId = Guid.NewGuid();

        // Queue the long-running task
        _taskQueue.QueueBackgroundWorkItem(async (cancellationToken) =>
        {
            await ProcessDataAsync(processId, request, cancellationToken);
        });

        return Accepted(new ProcessStatus
        {
            ProcessId = processId,
            Status = "Started"
        });
    }

    private async Task ProcessDataAsync(
        Guid processId,
        ProcessRequest request,
        CancellationToken cancellationToken)
    {
        try
        {
            // The cached refresh token allows token acquisition even if original token expired
            var data = await _downstreamApi.GetForUserAsync<ProcessData>(
                "PartnerAPI",
                options => {
                   options.RelativePath = "api/process/data";
                   options.AcquireTokenOptions.LongRunningWebApiSessionKey = processId.ToString()
                },
                cancellationToken: cancellationToken);

            // Process data...
            await Task.Delay(TimeSpan.FromMinutes(5), cancellationToken);

            // Call API again (token may need refresh)
            await _downstreamApi.PostForUserAsync<ProcessData, ProcessResult>(
                "PartnerAPI",
                options => {
                   options.RelativePath = "api/process/complete";
                   options.AcquireTokenOptions.LongRunningWebApiSessionKey = processId.ToString()
                },
                data,
                cancellationToken: cancellationToken);
        }
        catch (Exception ex)
        {
            // Log error and update process status
        }
    }
}
```

#### で実行時間の長いプロセスを実装する `AllocateForMe`

独自のキーを管理する代わりに、 `LongRunningWebApiSessionKey` を特殊な sentinel 値 **`AcquireTokenOptions.LongRunningWebApiSessionKeyAuto`** (文字列 `"AllocateForMe"`) に設定します。 最初の呼び出しでは、トークン取得レイヤーによって一意のセッション キーが自動生成され、同じ `AcquireTokenOptions` インスタンスに書き戻されます。 次に、生成されたキーを読み取り、後続のすべての呼び出しで渡します。

```csharp
[Authorize]
[ApiController]
[Route("api/[controller]")]
public class AutoKeyProcessingController : ControllerBase
{
    private readonly IDownstreamApi _downstreamApi;
    private readonly IBackgroundTaskQueue _taskQueue;

    public AutoKeyProcessingController(
        IDownstreamApi downstreamApi,
        IBackgroundTaskQueue taskQueue)
    {
        _downstreamApi = downstreamApi;
        _taskQueue = taskQueue;
    }

    [HttpPost("start")]
    public async Task<ActionResult<ProcessStatus>> StartLongProcess([FromBody] ProcessRequest request)
    {
        // First call: let the platform allocate a session key
        var options = new DownstreamApiOptions
        {
            RelativePath = "api/process/data",
            AcquireTokenOptions = new AcquireTokenOptions
            {
                // Sentinel value — the platform will replace this with a generated key
                LongRunningWebApiSessionKey = AcquireTokenOptions.LongRunningWebApiSessionKeyAuto  // "AllocateForMe"
            }
        };

        var data = await _downstreamApi.GetForUserAsync<ProcessData>(
            "PartnerAPI",
            optionsOverride => {
                optionsOverride.RelativePath = options.RelativePath;
                optionsOverride.AcquireTokenOptions.LongRunningWebApiSessionKey =
                    options.AcquireTokenOptions.LongRunningWebApiSessionKey;
            });

        // After the call, the platform has replaced the sentinel with the generated key.
        string generatedSessionKey = options.AcquireTokenOptions.LongRunningWebApiSessionKey;
        // generatedSessionKey is now a unique string such as "a1b2c3d4..." — no longer "AllocateForMe".

        // Queue background work using the generated key
        _taskQueue.QueueBackgroundWorkItem(async (cancellationToken) =>
        {
            await ContinueProcessingAsync(generatedSessionKey, data, cancellationToken);
        });

        return Accepted(new ProcessStatus
        {
            SessionKey = generatedSessionKey,
            Status = "Started"
        });
    }

    private async Task ContinueProcessingAsync(
        string sessionKey,
        ProcessData data,
        CancellationToken cancellationToken)
    {
        // Process data...
        await Task.Delay(TimeSpan.FromMinutes(5), cancellationToken);

        // Subsequent calls: reuse the generated session key
        await _downstreamApi.PostForUserAsync<ProcessData, ProcessResult>(
            "PartnerAPI",
            options => {
                options.RelativePath = "api/process/complete";
                options.AcquireTokenOptions.LongRunningWebApiSessionKey = sessionKey;
            },
            data,
            cancellationToken: cancellationToken);
    }
}
```

#### 重要な考慮事項を確認する

実行時間の長い OBO プロセスを実装する場合は、次の点に注意してください。

1. **セッション キーの有効期間**: 生成されたセッション キーを作業項目 (データベース、キュー メッセージなど) と共に格納して、バックグラウンド ワーカーが取得できるようにします。
2. **トークン キャッシュ**: バックグラウンド プロセスに分散キャッシュを使用します。
3. **ユーザー コンテキスト**: バックグラウンド ワーカーは `HttpContext.User`にアクセスできます。
4. **エラー処理**: ユーザーが同意を取り消した場合でも、トークンの有効期限が切れる可能性があります。

### API でエラーを処理する

Web API では、ユーザーを対話型の同意フローにリダイレクトできないため、特定のエラー処理パターンが必要です。

#### MicrosoftIdentityWebChallengeUserException の処理

Web API では、ユーザーを同意にリダイレクトすることはできません。 代わりに、適切なエラー応答を返します。

```csharp
[HttpGet("data")]
public async Task<ActionResult> GetData()
{
    try
    {
        var data = await _downstreamApi.GetForUserAsync<Data>("PartnerAPI", "api/data");
        return Ok(data);
    }
    catch (MicrosoftIdentityWebChallengeUserException ex)
    {
        // Return 401 with consent information
        return Unauthorized(new
        {
            error = "consent_required",
            error_description = "Additional user consent required",
            scopes = ex.Scopes,
            claims = ex.Claims
        });
    }
}
```

#### クライアント アプリでの同意要件の処理

クライアント アプリは 401 応答を処理し、同意をトリガーする必要があります。

```csharp
// Client app code
var response = await httpClient.GetAsync("https://yourapi.example.com/api/data");

if (response.StatusCode == HttpStatusCode.Unauthorized)
{
    var error = await response.Content.ReadFromJsonAsync<ConsentError>();

    if (error?.error == "consent_required")
    {
        // Trigger incremental consent in client app
        // This will redirect user to Microsoft Entra ID for consent
        throw new MsalUiRequiredException(error.error_description, error.scopes);
    }
}
```

#### ダウンストリーム API エラーの処理

ダウンストリーム API エラー応答を、呼び出し元の適切な HTTP 状態コードにマップします。

```csharp
[HttpGet("data")]
public async Task<ActionResult> GetData()
{
    try
    {
        var data = await _downstreamApi.GetForUserAsync<Data>("PartnerAPI", "api/data");
        return Ok(data);
    }
    catch (HttpRequestException ex) when (ex.StatusCode == HttpStatusCode.NotFound)
    {
        return NotFound("Resource not found in downstream service");
    }
    catch (HttpRequestException ex) when (ex.StatusCode == HttpStatusCode.BadRequest)
    {
        return BadRequest("Invalid request to downstream service");
    }
    catch (HttpRequestException ex)
    {
        _logger.LogError(ex, "Downstream API returned {StatusCode}", ex.StatusCode);
        return StatusCode(502, "Downstream service error");
    }
}
```

### OWIN (.NET Framework) での実装

次の手順では、ダウンストリーム API を呼び出す OWIN ベースの Web API を構成する方法を示します。

#### 1. Startup.csを構成する

`Startup` クラスで Microsoft.Identity.Web を使用して OWIN ミドルウェアを設定します。

```csharp
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.OWIN;
using Owin;

public class Startup
{
    public void Configuration(IAppBuilder app)
    {
      OwinTokenAcquirerFactory factory = TokenAcquirerFactory.GetDefaultInstance<OwinTokenAcquirerFactory>();
      app.AddMicrosoftIdentityWebApi(factory);
      factory.Services
        .AddMicrosoftGraph()
        .AddDownstreamApis(factory.Configuration.GetSection("DownstreamAPIs"));
       factory.Build();
    }
}
```

#### 2. コントローラーから API を呼び出す

コントローラーの拡張メソッドを使用して、Graph クライアント、ダウンストリーム API ヘルパー、または承認ヘッダー プロバイダーを取得します。

```csharp
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;
using System.Web.Http;

[Authorize]
public class DataController : ApiController
{
    private readonly IDownstreamApi _downstreamApi;

    public DataController()
    {
      GraphServiceClient graphServiceClient = this.GetGraphServiceClient();
      var me = await graphServiceClient.Me.Request().GetAsync();

      // OR - Example calling a downstream directly with the IDownstreamApi helper (uses the
      // authorization header provider, encapsulates MSAL.NET)
      // downstreamApi won't be null if you added services.AddMicrosoftGraph()
      // in the Startup.auth.cs
      IDownstreamApi downstreamApi = this.GetDownstreamApi();
      var result = await downstreamApi.CallApiForUserAsync("DownstreamAPI");

      // OR - Get an authorization header (uses the token acquirer)
      IAuthorizationHeaderProvider authorizationHeaderProvider =
           this.GetAuthorizationHeaderProvider();
    }

    [HttpGet]
    [Route("api/data")]
    public async Task<IHttpActionResult> GetData()
    {
        var data = await _downstreamApi.GetForUserAsync<Data>(
            "PartnerAPI",
            options => options.RelativePath = "api/data",
            options => options.Scopes = new[] { "api://partner/read" });

        return Ok(data);
    }
}
```

### 複数のダウンストリーム API を呼び出す

API は、1 つの要求で複数のダウンストリーム API を呼び出すことができます。

```csharp
[HttpGet("dashboard")]
public async Task<ActionResult<Dashboard>> GetDashboard()
{
    try
    {
        // Call multiple APIs in parallel
        var userTask = _downstreamApi.GetForUserAsync<User>(
            "GraphAPI", "me");

        var dataTask = _downstreamApi.GetForUserAsync<Data>(
            "PartnerAPI", "api/data");

        var settingsTask = _downstreamApi.GetForUserAsync<Settings>(
            "PartnerAPI", "api/settings");

        await Task.WhenAll(userTask, dataTask, settingsTask);

        return Ok(new Dashboard
        {
            User = userTask.Result,
            Data = dataTask.Result,
            Settings = settingsTask.Result
        });
    }
    catch (Exception ex)
    {
        _logger.LogError(ex, "Failed to retrieve dashboard data");
        return StatusCode(500, "Failed to retrieve dashboard");
    }
}
```

### ベスト プラクティスに従う

これらの推奨事項を適用して、API 間呼び出しの信頼性とセキュリティを向上させます。

#### 運用環境で分散キャッシュを使用する

運用環境のデプロイではメモリ内キャッシュを回避します。 次の例では、2 つの方法を比較します。

```csharp
//  Bad: In-memory cache in production
.AddInMemoryTokenCaches();

//  Good: Distributed cache in production
.AddDistributedTokenCaches();
```

#### ログを設定する

認証とダウンストリーム API イベントをキャプチャするための構造化ログを追加します。

```csharp
builder.Services.AddLogging(config =>
{
    config.AddConsole();
    config.AddApplicationInsights();
    config.SetMinimumLevel(LogLevel.Information);
});
```

#### 適切なタイムアウトを設定する

応答しないダウンストリーム サービスの長時間の待機を防ぐために、HTTP クライアントのタイムアウトを構成します。

```csharp
builder.Services.AddDownstreamApi("PartnerAPI", options =>
{
    options.BaseUrl = "https://partnerapi.example.com";
    options.HttpClientName = "PartnerAPI";
});

builder.Services.AddHttpClient("PartnerAPI", client =>
{
    client.Timeout = TimeSpan.FromSeconds(30);
});
```

#### 受信トークンを検証する

API がトークンを正しく検証していることを確認します。 次のコードは、構成からトークン検証設定をバインドします。

```csharp
builder.Services.AddMicrosoftIdentityWebApi(options =>
{
    builder.Configuration.Bind("AzureAd", options);
});
```

### 一般的なエラーのトラブルシューティング

これらのソリューションを使用して、OBO フローで頻繁に発生する問題を解決します。

#### "AADSTS50013: アサーションが署名の検証に失敗しました" を解決する

**原因**: クライアント シークレットまたは証明書が API のアプリ登録で正しく構成されていません。

**Solution**: appsettings.json のクライアント資格情報がMicrosoft Entra IDアプリの登録と一致することを確認します。

#### "AADSTS65001: ユーザーまたは管理者が同意していません" を解決する

**原因**: ユーザーがダウンストリーム API を呼び出す API に同意していません。

**解決策**: クライアント アプリに適切なエラーを返し、クライアントで同意フローをトリガーします。

#### "AADSTS500133: アサーションがその有効な時間範囲内にない" を解決する方法

**原因**: サーバー間または期限切れのトークン間のクロック スキュー。

**解決策**:

- サーバー クロックを同期する
- トークンの有効期限を確認する
- トークン キャッシュが正常に動作していることを確認する

#### キャッシュされていない OBO トークンを解決する

**原因**: 分散キャッシュが構成されていないか、キャッシュの主要な問題があります。

**解決策**:

- 分散キャッシュ接続の確認
- 受信トークンに `oid` 要求と `tid` 要求が存在することを確認する
- デバッグ ログを有効にしてキャッシュ操作を表示する

#### キャッシュを共有していない複数の API インスタンスを解決する

**原因**: API は、分散キャッシュではなくメモリ内キャッシュを使用します。

**Solution**: 分散キャッシュ (Redis、SQL Server、Cosmos DB) に切り替えます。

**詳細な診断の場合:** 相関 ID、トークン キャッシュ のデバッグ、PII ログの構成、包括的なトラブルシューティング ワークフローについては、「ログ [記録と診断ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/advanced/logging) 」を参照してください。

### 関連コンテンツを調べる

- 長時間プロセス
- [トークン キャッシュ](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/token-cache-overview)
- [Web Apps からの呼び出し](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/from-web-apps)
- [Web API のシナリオ](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/quickstart-webapi)
- [ゲートウェイの背後にある API](https://learn.microsoft.com/ja-jp/entra/msidweb/advanced/api-gateways)
- **[ログ記録と診断](https://learn.microsoft.com/ja-jp/entra/msidweb/advanced/logging)** - 認証とトークンに関する問題のトラブルシューティング
- **[承認ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/authorization)** - RequiredScope とアプリのアクセス許可の検証
- **[カスタマイズ ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/advanced/customization)** - 高度なトークン取得のカスタマイズ

**次の手順**: 特殊な統合パターンを使用した[呼び出しMicrosoft Graph](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/microsoft-graph)または[custom API](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/custom-apis)について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/call-downstream-apis/from-web-apps"} -->
## Web アプリからダウンストリーム API を呼び出す

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/from-web-apps
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Web を使用して、ASP.NET Core Web アプリと OWIN Web アプリからサインインしているユーザーに代わってトークンを取得し、ダウンストリーム API を呼び出します。

このガイドでは、Microsoftを使用して、ASP.NET Coreおよび OWIN Web アプリケーションからダウンストリーム API を呼び出す方法について説明します。Identity.Web。 Web アプリでは、 **サインインしているユーザーに代わってトークンを** 取得し、委任されたアクセス許可を持つ API を呼び出します。

### トークン フローを理解する

ユーザーが Web アプリケーションにサインインすると、代わりにダウンストリーム API (Microsoft Graph、Azure サービス、またはカスタム API) を呼び出すことができます。 Microsoft。Identity.Web は、トークンの取得、キャッシュ、自動更新を処理します。

#### ユーザー トークン フローを確認する

```mermaid
sequenceDiagram
    participant User as User Browser
    participant WebApp as Your Web App
    participant AzureAD as Microsoft Entra ID
    participant API as Downstream API

    User->>WebApp: 1. Access page requiring API data
    Note over WebApp: User already signed in
    WebApp->>AzureAD: 2. Request access token for API<br/>(using user's refresh token)
    AzureAD->>AzureAD: 3. Validate & check consent
    AzureAD->>WebApp: 4. Return access token
    Note over WebApp: Cache token
    WebApp->>API: 5. Call API with token
    API->>WebApp: 6. Return data
    WebApp->>User: 7. Render page with data
```

### 前提条件の確認

開始する前に、環境が次の要件を満たしていることを確認します。

- OpenID Connect 認証で構成された Web アプリ
- ユーザー サインインの動作
- API アクセス許可が構成されたアプリの登録
- ユーザーの同意が得られた（または管理者の同意が与えられた）

### ASP.NET Coreを実装する

#### 1. 認証とトークンの取得を構成する

認証サービスを追加し、 `Program.cs` ファイルでトークンの取得を有効にします。

```csharp
using Microsoft.AspNetCore.Authentication.OpenIdConnect;
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// Add authentication with explicit scheme
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

builder.Services.AddRazorPages()
    .AddMicrosoftIdentityUI();

builder.Services.AddAuthorization(options =>
{
    options.FallbackPolicy = options.DefaultPolicy;
});

var app = builder.Build();

app.UseAuthentication();
app.UseAuthorization();

app.MapRazorPages();
app.Run();
```

#### 2. appsettings.json を構成する

`appsettings.json` で、Microsoft Entra ID アプリの登録とダウンストリーム API の設定を定義します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "CallbackPath": "/signin-oidc",
    "SignedOutCallbackPath": "/signout-callback-oidc",
    "ClientCredentials": [
      {
        "SourceType": "ClientSecret",
        "ClientSecret": "your-client-secret"
      }
    ]
  },
  "DownstreamApis": {
    "GraphAPI": {
      "BaseUrl": "https://graph.microsoft.com/v1.0",
      "Scopes": ["user.read", "mail.read"]
    },
    "MyAPI": {
      "BaseUrl": "https://myapi.example.com",
      "Scopes": ["api://my-api-id/access_as_user"]
    }
  }
}
```

**大事な：** ダウンストリーム API を呼び出す Web アプリの場合は、サインイン構成に加えて **クライアント資格情報** (証明書またはシークレット) が必要です。

#### 3. ダウンストリーム API のサポートを追加する

ダウンストリーム API を登録するには、次のいずれかのオプションを選択します。

**オプション A: 名前付き API を登録する**

次のコードは、構成から複数のダウンストリーム API を登録します。

```csharp
using Microsoft.Identity.Web;

// Register multiple downstream APIs
builder.Services.AddDownstreamApis(
    builder.Configuration.GetSection("DownstreamApis"));
```

**オプション B: Microsoft Graph ヘルパーを使用します**

次のコードは、Microsoft Graph SDK クライアントを構成から登録します。

```csharp
// Install: Microsoft.Identity.Web.GraphServiceClient
builder.Services.AddMicrosoftGraph(builder.Configuration.GetSection("DownstreamApis:GraphAPI"));
```

#### 4. コントローラーからダウンストリーム API を呼び出す

`IDownstreamApi`をコントローラーに挿入し、サインインしているユーザーの代わりに API を呼び出します。

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Identity.Web;
using Microsoft.Identity.Abstractions;

[Authorize]
public class ProfileController : Controller
{
    private readonly IDownstreamApi _downstreamApi;
    private readonly ILogger<ProfileController> _logger;

    public ProfileController(
        IDownstreamApi downstreamApi,
        ILogger<ProfileController> logger)
    {
        _downstreamApi = downstreamApi;
        _logger = logger;
    }

    public async Task<IActionResult> Index()
    {
        try
        {
            // Call downstream API on behalf of user
            var userData = await _downstreamApi.GetForUserAsync<UserData>(
                "MyAPI",
                options => options.RelativePath = "api/profile");

            return View(userData);
        }
        catch (MicrosoftIdentityWebChallengeUserException ex)
        {
            // Incremental consent required
            // Redirect user to consent page
            return Challenge(
                new AuthenticationProperties
                {
                    RedirectUri = "/Profile"
                },
                OpenIdConnectDefaults.AuthenticationScheme);
        }
        catch (HttpRequestException ex)
        {
            _logger.LogError(ex, "Failed to call downstream API");
            return View("Error");
        }
    }
}
```

#### 5. Razor ページからダウンストリーム API を呼び出す

Razor ページ モデルに `IDownstreamApi` を挿入し、API を呼び出します。

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc.RazorPages;
using Microsoft.Identity.Web;
using Microsoft.Identity.Abstractions;

[Authorize]
public class ProfileModel : PageModel
{
    private readonly IDownstreamApi _downstreamApi;

    public UserData UserData { get; set; }

    public ProfileModel(IDownstreamApi downstreamApi)
    {
        _downstreamApi = downstreamApi;
    }

    public async Task OnGetAsync()
    {
        try
        {
            UserData = await _downstreamApi.GetForUserAsync<UserData>(
                "MyAPI",
                options => options.RelativePath = "api/profile");
        }
        catch (MicrosoftIdentityWebChallengeUserException)
        {
            // Handle incremental consent
            // User will be redirected to consent page
            throw;
        }
    }
}
```

### Microsoft Graph を呼び出す

Microsoft Graph API呼び出しの場合は、専用の `GraphServiceClient` を使用します。

#### パッケージをインストールする

Microsoft.Identity.Web 用の Microsoft Graph パッケージをインストールします。

```bash
dotnet add package Microsoft.Identity.Web.GraphServiceClient
```

スタートアップ コードで Graph クライアントを構成します。

```csharp
// Startup configuration
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddMicrosoftGraph(options =>
    {
        options.Scopes = "user.read mail.read";
    })
    .AddInMemoryTokenCaches();
```

#### Graph APIを呼び出す

`GraphServiceClient`をコントローラーに挿入して、Microsoft Graphエンドポイントを呼び出します。

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Graph;

[Authorize]
{
    private readonly GraphServiceClient _graphClient;

    public HomeController(GraphServiceClient graphClient)
    {
        _graphClient = graphClient;
    }

    public async Task<IActionResult> Index()
    {
        // Get current user's profile
        var user = await _graphClient.Me.GetAsync();

        // Get user's emails
        var messages = await _graphClient.Me.Messages
            .GetAsync(config => config.QueryParameters.Top = 10);

        return View(new { User = user, Messages = messages });
    }
}
```

[Microsoft Graph統合の詳細については](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/microsoft-graph)

### Azure SDK クライアントを呼び出す

Azure サービスを呼び出す場合は、`MicrosoftIdentityTokenCredential` を使用します。

#### パッケージをインストールする

必要なAzure SDK パッケージをインストールします。

```bash
dotnet add package Microsoft.Identity.Web.Azure
dotnet add package Azure.Storage.Blobs
```

Microsoft Entra トークン資格情報をスタートアップ コードに登録します。

```csharp
using Microsoft.Identity.Web;

builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

// Add Azure token credential
builder.Services.AddMicrosoftIdentityAzureTokenCredential();
```

#### Azure サービスにアクセスする

トークン資格情報を挿入し、Azure SDKクライアントで使用します。

```csharp
using Azure.Storage.Blobs;
using Microsoft.Identity.Web;

public class StorageController : Controller
{
    private readonly MicrosoftIdentityTokenCredential _credential;

    public StorageController(MicrosoftIdentityTokenCredential credential)
    {
        _credential = credential;
    }

    [Authorize]
    public async Task<IActionResult> ListBlobs()
    {
        var blobClient = new BlobServiceClient(
            new Uri("https://myaccount.blob.core.windows.net"),
            _credential);

        var container = blobClient.GetBlobContainerClient("mycontainer");
        var blobs = new List<string>();

        await foreach (var blob in container.GetBlobsAsync())
        {
            blobs.Add(blob.Name);
        }

        return View(blobs);
    }
}
```

[Azure SDK統合の詳細については](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/azure-sdks)を参照してください>

### IDownstreamApi を使用してカスタム API を呼び出す

独自の REST API の場合、 `IDownstreamApi` は、構成に基づく単純なアプローチを提供します。

#### API を構成する

`appsettings.json`でダウンストリーム API 設定を定義します。

```json
{
  "DownstreamApis": {
    "MyAPI": {
      "BaseUrl": "https://myapi.example.com",
      "Scopes": ["api://my-api-id/access_as_user"],
      "RequestAppToken": false
    }
  }
}
```

#### GET 要求を送信する

省略可能なクエリ パラメーターを使用してダウンストリーム API からデータを取得します。

```csharp
// Simple GET
var data = await _downstreamApi.GetForUserAsync<MyData>(
    "MyAPI",
    options => options.RelativePath = "api/resource");

// GET with query parameters
var results = await _downstreamApi.GetForUserAsync<SearchResults>(
    "MyAPI",
    options =>
    {
        options.RelativePath = "api/search";
        options.QueryParameters = new Dictionary<string, string>
        {
            ["query"] = "test",
            ["limit"] = "10"
        };
    });
```

#### POST 要求を送信する

要求本文を投稿して、ダウンストリーム API に新しいリソースを作成します。

```csharp
var newItem = new CreateItemRequest
{
    Name = "New Item",
    Description = "Item description"
};

var created = await _downstreamApi.PostForUserAsync<CreateItemRequest, CreatedItem>(
    "MyAPI",
    newItem,
    options => options.RelativePath = "api/items");
```

#### PUT 要求と DELETE 要求を送信する

ダウンストリーム API のリソースを更新または削除します。

```csharp
// PUT request
var updated = await _downstreamApi.PutForUserAsync<UpdateRequest, UpdatedItem>(
    "MyAPI",
    updateData,
    options => options.RelativePath = "api/items/123");

// DELETE request
await _downstreamApi.DeleteForUserAsync(
    "MyAPI",
    null,
    options => options.RelativePath = "api/items/123");
```

[カスタム API 呼び出しの詳細](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/custom-apis)

### IAuthorizationHeaderProvider を使用する (詳細)

HTTP 要求を最大限に制御する場合は、 `IAuthorizationHeaderProvider`を使用します。

#### HTTP クライアントを登録する

ダウンストリーム API の名前付き HTTP クライアントを登録します。

```csharp
builder.Services.AddHttpClient("MyAPI", client =>
{
    client.BaseAddress = new Uri("https://myapi.example.com");
});
```

#### カスタム HTTP 要求を作成する

カスタム ヘッダーと承認を使用して HTTP 要求をビルドして送信します。

```csharp
using Microsoft.Identity.Abstractions;

public class CustomApiService
{
    private readonly IAuthorizationHeaderProvider _authProvider;
    private readonly IHttpClientFactory _httpClientFactory;

    public CustomApiService(
        IAuthorizationHeaderProvider authProvider,
        IHttpClientFactory httpClientFactory)
    {
        _authProvider = authProvider;
        _httpClientFactory = httpClientFactory;
    }

    public async Task<MyData> GetDataAsync()
    {
        // Get authorization header
        var authHeader = await _authProvider.CreateAuthorizationHeaderForUserAsync(
            new[] { "api://my-api-id/access_as_user" });

        // Create HTTP request with custom logic
        var client = _httpClientFactory.CreateClient("MyAPI");
        var request = new HttpRequestMessage(HttpMethod.Get, "api/resource");
        request.Headers.Add("Authorization", authHeader);
        request.Headers.Add("X-Custom-Header", "custom-value");

        var response = await client.SendAsync(request);
        response.EnsureSuccessStatusCode();

        return await response.Content.ReadFromJsonAsync<MyData>();
    }
}
```

[カスタム HTTP ロジックの詳細](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/custom-apis#use-iauthorizationheaderprovider-for-maximum-control)

### 増分同意と条件付きアクセスを処理する

ダウンストリーム API を呼び出すときに、ユーザーの操作が必要なシナリオをアプリケーションで処理することが必要になる場合があります。 これは、次の 3 つの主なシナリオで発生します。

1. **増分同意** - 最初に付与されたアクセス許可を超える追加のアクセス許可を要求する
2. **条件付きアクセス** - MFA、デバイス コンプライアンス、場所ポリシーなどのセキュリティ要件を満たす
3. **トークン キャッシュの排除** - アプリケーションの再起動またはキャッシュの有効期限後のトークン キャッシュの再構築

Microsoft。Identity.Web では、最小限のコードでこれらのシナリオを自動的に処理できます。

#### フローを理解する

Microsoft.Identity.Web はユーザーの操作が必要であることを検出すると、`MicrosoftIdentityWebChallengeUserException`をスローします。 フレームワークは、 `[AuthorizeForScopes]` 属性または `MicrosoftIdentityConsentAndConditionalAccessHandler` サービス (Blazor の場合) を介してこれを自動的に処理します。これは次のとおりです。

1. 同意/認証のためにユーザーをMicrosoft Entra IDにリダイレクトします
2. 元の要求 URL を保持します
3. フローを完了した後、ユーザーを目的の宛先に返します。
4. 新しく取得したトークンをキャッシュします

#### 前提条件の確認

同意の自動処理を有効にするには、 `Program.cs` に次の構成が含まれていることを確認します。

```csharp
builder.Services.AddMicrosoftIdentityWebAppAuthentication(builder.Configuration, "AzureAd")
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDownstreamApi("MyAPI", builder.Configuration.GetSection("MyAPI"))
    .AddInMemoryTokenCaches();

// For MVC applications - enables the account controller
builder.Services.AddControllersWithViews()
    .AddMicrosoftIdentityUI();

// Ensure routes are mapped
app.UseAuthentication();
app.UseAuthorization();

app.MapControllers(); // Required for AccountController
```

#### MVC コントローラーに [AuthorizeForScopes] を適用する

コントローラーまたはコントローラーアクションに設定された `[AuthorizeForScopes]` 属性は、追加のアクセス許可が必要になったときにユーザーにチャレンジすることで、 `MicrosoftIdentityWebChallengeUserException` を自動的に処理します。

##### スコープをインラインで宣言する

属性で必要なスコープを直接指定します。

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Identity.Web;
using Microsoft.Identity.Abstractions;

[Authorize]
[AuthorizeForScopes(Scopes = new[] { "user.read" })]
public class ProfileController : Controller
{
    private readonly IDownstreamApi _downstreamApi;

    public ProfileController(IDownstreamApi downstreamApi)
    {
        _downstreamApi = downstreamApi;
    }

    public async Task<IActionResult> Index()
    {
        // AuthorizeForScopes automatically handles consent challenges
        var userData = await _downstreamApi.GetForUserAsync<UserData>(
            "MyAPI",
            options => options.RelativePath = "api/profile");

        return View(userData);
    }

    // Different action requires additional scopes
    [AuthorizeForScopes(Scopes = new[] { "user.read", "mail.read" })]
    public async Task<IActionResult> Emails()
    {
        var emails = await _downstreamApi.GetForUserAsync<EmailList>(
            "GraphAPI",
            options => options.RelativePath = "me/messages");

        return View(emails);
    }
}
```

##### appsettings からスコープを構成する

保守容易性を向上するために、 `appsettings.json` にスコープを格納します。

**appsettings.json:**

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "common",
    "ClientId": "[Your-Client-ID]",
    "ClientCredentials": [
      {
        "SourceType": "ClientSecret",
        "ClientSecret": "[Your-Client-Secret]"
      }
    ]
  },
  "DownstreamApis": {
    "TodoList": {
      "BaseUrl": "https://localhost:5001",
      "Scopes": [ "api://[API-Client-ID]/access_as_user" ]
    },
    "GraphAPI": {
      "BaseUrl": "https://graph.microsoft.com/v1.0",
      "Scopes": [ "https://graph.microsoft.com/Mail.Read", "https://graph.microsoft.com/Mail.Send" ]
    }
  }
}
```

**コントローラー：**

```csharp
[Authorize]
[AuthorizeForScopes(ScopeKeySection = "DownstreamApis:TodoList:Scopes:0")]
public class TodoListController : Controller
{
    private readonly IDownstreamApi _downstreamApi;

    public TodoListController(IDownstreamApi downstreamApi)
    {
        _downstreamApi = downstreamApi;
    }

    public async Task<IActionResult> Index()
    {
        var todos = await _downstreamApi.GetForUserAsync<IEnumerable<TodoItem>>(
            "TodoList",
            options => options.RelativePath = "api/todolist");

        return View(todos);
    }

    [AuthorizeForScopes(ScopeKeySection = "DownstreamApis:GraphAPI:Scopes:0")]
    public async Task<IActionResult> EmailTodos()
    {
        // If user hasn't consented to Mail.Send, they'll be prompted
        await _downstreamApi.PostForUserAsync<EmailMessage, object>(
            "GraphAPI",
            new EmailMessage { /* ... */ },
            options => options.RelativePath = "me/sendMail");

        return RedirectToAction("Index");
    }
}
```

##### ユーザー フローを使用してMicrosoft Entra 外部 IDを構成する

複数のユーザー フローを持つ外部 ID (B2C) アプリケーションの場合は、属性でユーザー フローを指定します。

```csharp
[Authorize]
public class AccountController : Controller
{
    private const string SignUpSignInFlow = "b2c_1_susi";
    private const string EditProfileFlow = "b2c_1_edit_profile";
    private const string ResetPasswordFlow = "b2c_1_reset";

    [AuthorizeForScopes(
        ScopeKeySection = "DownstreamApis:TodoList:Scopes:0",
        UserFlow = SignUpSignInFlow)]
    public async Task<IActionResult> Index()
    {
        var data = await _downstreamApi.GetForUserAsync<UserData>(
            "TodoList",
            options => options.RelativePath = "api/data");

        return View(data);
    }

    [AuthorizeForScopes(
        Scopes = new[] { "openid", "offline_access" },
        UserFlow = EditProfileFlow)]
    public async Task<IActionResult> EditProfile()
    {
        // This triggers the B2C edit profile flow
        return RedirectToAction("Index");
    }
}
```

#### Razor ページに [AuthorizeForScopes] を適用する

ページ モデル クラスに `[AuthorizeForScopes]` を適用します。

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc.RazorPages;
using Microsoft.Identity.Web;
using Microsoft.Identity.Abstractions;

[Authorize]
[AuthorizeForScopes(ScopeKeySection = "DownstreamApis:MyAPI:Scopes:0")]
public class IndexModel : PageModel
{
    private readonly IDownstreamApi _downstreamApi;

    public UserData UserData { get; set; }

    public IndexModel(IDownstreamApi downstreamApi)
    {
        _downstreamApi = downstreamApi;
    }

    public async Task OnGetAsync()
    {
        // Automatically handles consent challenges
        UserData = await _downstreamApi.GetForUserAsync<UserData>(
            "MyAPI",
            options => options.RelativePath = "api/profile");
    }
}
```

#### Blazor サーバーでの同意の処理

Blazor サーバー アプリケーションには、 `MicrosoftIdentityConsentAndConditionalAccessHandler` サービスを使用した明示的な例外処理が必要です。

##### Program.csの構成

スタートアップ コードで Blazor Server の同意ハンドラーを登録します。

```csharp
builder.Services.AddMicrosoftIdentityWebAppAuthentication(builder.Configuration, "AzureAd")
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDownstreamApis("TodoList", builder.Configuration.GetSection("DownstreamApis"))
    .AddInMemoryTokenCaches();

// Register the consent handler for Blazor
builder.Services.AddServerSideBlazor()
    .AddMicrosoftIdentityConsentHandler();
```

##### Blazor コンポーネントを作成する

API 呼び出しを try-catch ブロックでラップし、 `ConsentHandler.HandleException()` を使用して同意チャレンジを処理します。

```c
@page "/todolist"
@using Microsoft.Identity.Web
@using Microsoft.Identity.Abstractions
@using MyApp.Models

@inject MicrosoftIdentityConsentAndConditionalAccessHandler ConsentHandler
@inject IDownstreamApi DownstreamApi

<h3>My Todo List</h3>

@if (todos == null)
{
    <p><em>Loading...</em></p>
}
else
{
    <ul>
        @foreach (var todo in todos)
        {
            <li>@todo.Title</li>
        }
    </ul>
}

@code {
    private IEnumerable<TodoItem> todos;

    protected override async Task OnInitializedAsync()
    {
        await LoadTodosAsync();
    }

    [AuthorizeForScopes(ScopeKeySection = "DownstreamApis:TodoList:Scopes:0")]
    private async Task LoadTodosAsync()
    {
        try
        {
            todos = await DownstreamApi.GetForUserAsync<IEnumerable<TodoItem>>(
                "TodoList",
                options => options.RelativePath = "api/todolist");
        }
        catch (Exception ex)
        {
            // Handles MicrosoftIdentityWebChallengeUserException
            // and initiates user consent/authentication flow
            ConsentHandler.HandleException(ex);
        }
    }

    private async Task AddTodoAsync(string title)
    {
        try
        {
            await DownstreamApi.PostForUserAsync<TodoItem, TodoItem>(
                "TodoList",
                new TodoItem { Title = title },
                options => options.RelativePath = "api/todolist");

            await LoadTodosAsync();
        }
        catch (Exception ex)
        {
            ConsentHandler.HandleException(ex);
        }
    }
}
```

#### 例外を手動で処理する (詳細)

カスタム同意フロー ロジックが必要な場合は、 `MicrosoftIdentityWebChallengeUserException` を明示的に処理します。

```csharp
[Authorize]
public class AdvancedController : Controller
{
    private readonly IDownstreamApi _downstreamApi;
    private readonly ILogger<AdvancedController> _logger;

    public AdvancedController(
        IDownstreamApi downstreamApi,
        ILogger<AdvancedController> logger)
    {
        _downstreamApi = downstreamApi;
        _logger = logger;
    }

    public async Task<IActionResult> SendEmail()
    {
        try
        {
            await _downstreamApi.PostForUserAsync<EmailMessage, object>(
                "GraphAPI",
                new EmailMessage
                {
                    Subject = "Test",
                    Body = "Test message"
                },
                options => options.RelativePath = "me/sendMail");

            return RedirectToAction("Success");
        }
        catch (MicrosoftIdentityWebChallengeUserException ex)
        {
            // Log the consent requirement
            _logger.LogWarning(
                "Consent required for scopes: {Scopes}. Challenging user.",
                string.Join(", ", ex.Scopes));

            // Custom properties for redirect
            var properties = new AuthenticationProperties
            {
                RedirectUri = Url.Action("SendEmail", "Advanced"),
            };

            // Add custom state if needed
            properties.Items["consent_attempt"] = "1";

            return Challenge(properties, OpenIdConnectDefaults.AuthenticationScheme);
        }
        catch (HttpRequestException ex)
        {
            _logger.LogError(ex, "Failed to send email");
            return View("Error");
        }
    }
}
```

#### 条件付きアクセスのシナリオを処理する

条件付きアクセス ポリシーでは、追加の認証要素が必要な場合があります。 処理は、増分同意と同じです。

```csharp
[Authorize]
[AuthorizeForScopes(ScopeKeySection = "DownstreamApis:SecureAPI:Scopes:0")]
public class SecureDataController : Controller
{
    private readonly IDownstreamApi _downstreamApi;

    public SecureDataController(IDownstreamApi downstreamApi)
    {
        _downstreamApi = downstreamApi;
    }

    public async Task<IActionResult> Index()
    {
        // If conditional access requires MFA, AuthorizeForScopes
        // automatically challenges the user
        var sensitiveData = await _downstreamApi.GetForUserAsync<SensitiveData>(
            "SecureAPI",
            options => options.RelativePath = "api/sensitive");

        return View(sensitiveData);
    }
}
```

**一般的な条件付きアクセス トリガー:**

- 多要素認証 (MFA)
- 準拠しているデバイスの要件
- 信頼されたネットワークの場所
- 利用規約への同意
- パスワード変更の要件

#### ベスト プラクティスに従う

同意と条件付きアクセスの処理を実装するときに、これらの推奨事項を適用します。

**`[AuthorizeForScopes]`を使用する**- MVC コントローラーと Razor ページの最も簡単なアプローチ

**構成にスコープを格納する** - `ScopeKeySection = "DownstreamApis:ApiName:Scopes:0"` を使用してスコープを参照する `appsettings.json`

**コントローラー レベルで適用 - コントローラー** に既定のスコープを設定し、特定のアクションでオーバーライドする

**Blazor で例外を処理** する - try-catch と use を使用して API 呼び出しを常にラップする `ConsentHandler.HandleException()`

**例外を再スローする** - `MicrosoftIdentityWebChallengeUserException`をキャッチした場合は、`[AuthorizeForScopes]`が処理できるようにそれを再スローする

**条件付きアクセスのテスト** - アプリが MFA やその他の CA ポリシーを正しく処理するかどうかを確認する

**例外を抑止しない** - 再スローせずにキャッチすると、同意の流れが中断される

**無期限に応答をキャッシュしない** - トークンの有効期限が切れます。再認証の設計

#### 静的アクセス許可と増分同意を比較する

**静的アクセス許可 (管理者の同意)**

すべてのアクセス許可は、アプリの登録中に要求され、テナント管理者によって同意されます。

**長所:**

- ユーザーに同意のプロンプトが表示されない
- ファースト パーティのMicrosoft アプリに必要
- よりシンプルなユーザー エクスペリエンス

**短所:**

- テナント管理者の関与が必要
- 最初から過剰な特権を持つ
- マルチテナント シナリオに対する柔軟性が低い

**環境設定:**

```csharp
// Request all pre-approved scopes for Microsoft Graph
var scopes = new[] { "https://graph.microsoft.com/.default" };

var userData = await _downstreamApi.GetForUserAsync<UserData>(
    "GraphAPI",
    options =>
    {
        options.RelativePath = "me";
        options.Scopes = scopes; // Use .default scope
    });
```

**増分同意 (動的)**

アクセス許可は、実行時に必要に応じて要求されます。

**長所:**

- セキュリティの向上 (最小限の特権の原則)
- ユーザーが実際に使用するものに同意する
- マルチテナント アプリに対して機能します

**短所:**

- 同意プロンプトでユーザーが中断される場合がある
- 処理が必要です `MicrosoftIdentityWebChallengeUserException`

**推薦：** マルチテナント アプリケーションに増分同意を使用する。管理者の同意が保証されているファースト パーティのエンタープライズ アプリに静的アクセス許可を使用する

### トークン キャッシュの構成

Microsoft。Identity.Web は、パフォーマンスを向上させ、Microsoft Entraの呼び出しを減らすためにトークンをキャッシュします。

#### メモリ内キャッシュを使用する (既定)

開発シナリオまたは単一サーバー シナリオ用のメモリ内トークン キャッシュを追加します。

```csharp
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches(); // In-memory cache
```

**次の用途に使用します。**

- 発達
- 単一サーバーの展開
- 小さなユーザー ベース

**Limitations:**

- インスタンス間で共有されない
- アプリの再起動時に失われた
- ユーザーによるメモリ使用量の増加

#### 分散キャッシュを使用する (運用環境に推奨)

実稼働デプロイ用に Redis やSQL Serverなどの分散キャッシュを構成します。

```csharp
// Install: Microsoft.Identity.Web.TokenCache

// Redis
builder.Services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = builder.Configuration["Redis:ConnectionString"];
    options.InstanceName = "MyApp_";
});

builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDistributedTokenCaches();

// SQL Server
builder.Services.AddDistributedSqlServerCache(options =>
{
    options.ConnectionString = builder.Configuration["SqlCache:ConnectionString"];
    options.SchemaName = "dbo";
    options.TableName = "TokenCache";
});

builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDistributedTokenCaches();
```

**次の用途に使用します。**

- マルチサーバー展開 (負荷分散)
- 高可用性のシナリオ
- 大規模なユーザー ベース
- 再起動後の永続キャッシュ

### トークン取得エラーの処理

#### 一般的な例外をキャッチする

次のコードは、最も一般的なトークン取得例外をキャッチして処理する方法を示しています。

```csharp
try
{
    var data = await _downstreamApi.GetForUserAsync<MyData>(
        "MyAPI",
        options => options.RelativePath = "api/resource");
}
catch (MicrosoftIdentityWebChallengeUserException ex)
{
    // User needs to consent or reauthenticate
    _logger.LogWarning($"User consent required: {ex.Message}");
    return Challenge(new AuthenticationProperties { RedirectUri = Request.Path });
}
catch (MsalUiRequiredException ex)
{
    // User interaction required (sign-in again, MFA, etc.)
    _logger.LogWarning($"User interaction required: {ex.Message}");
    return Challenge(OpenIdConnectDefaults.AuthenticationScheme);
}
catch (MsalServiceException ex)
{
    // Service error (Microsoft Entra ID unavailable, etc.)
    _logger.LogError(ex, "Microsoft Entra ID service error");
    return StatusCode(503, "Authentication service temporarily unavailable");
}
catch (HttpRequestException ex)
{
    // Downstream API unreachable
    _logger.LogError(ex, "Downstream API call failed");
    return StatusCode(503, "Downstream service unavailable");
}
```

#### 優雅な劣化を実装する

ダウンストリーム API からオプションのデータを読み込み、呼び出しが失敗したときに既定値にフォールバックします。

```csharp
public async Task<IActionResult> Dashboard()
{
    var model = new DashboardModel();

    // Try to load optional data from downstream API
    try
    {
        model.EnrichedData = await _downstreamApi.GetForUserAsync<EnrichedData>(
            "MyAPI",
            options => options.RelativePath = "api/enriched");
    }
    catch (Exception ex)
    {
        _logger.LogWarning(ex, "Failed to load enriched data, using defaults");
        model.EnrichedData = new EnrichedData { /* defaults */ };
    }

    return View(model);
}
```

### OWIN の実装 (.NET Framework)

.NET Framework 上の OWIN ベースの Web アプリケーションの場合は、次の手順に従います。

#### 1. パッケージをインストールする

必要な NuGet パッケージをインストールします。

```powershell
Install-Package Microsoft.Identity.Web.OWIN
Install-Package Microsoft.Owin.Host.SystemWeb
```

#### 2.スタートアップの構成

OWIN スタートアップ クラスMicrosoft Entra認証とトークン取得を構成します。

```csharp
using Microsoft.Identity.Web;
using Microsoft.Owin.Security;
using Microsoft.Owin.Security.Cookies;
using Owin;

public class Startup
{
    public void Configuration(IAppBuilder app)
    {
        app.SetDefaultSignInAsAuthenticationType(CookieAuthenticationDefaults.AuthenticationType);

        app.UseCookieAuthentication(new CookieAuthenticationOptions());

        app.AddMicrosoftIdentityWebApp(
            Configuration,
            configSectionName: "AzureAd",
            openIdConnectScheme: "OpenIdConnect",
            cookieScheme: CookieAuthenticationDefaults.AuthenticationType,
            subscribeToOpenIdConnectMiddlewareDiagnosticsEvents: true);

        app.EnableTokenAcquisitionToCallDownstreamApi();
        app.AddDistributedTokenCaches();
    }
}
```

#### 3. ダウンストリーム API を呼び出す

トークンを取得し、MVC コントローラーからダウンストリーム API を呼び出します。

```csharp
using Microsoft.Identity.Web;
using System.Threading.Tasks;
using System.Web.Mvc;

[Authorize]
public class ProfileController : Controller
{
    public async Task<ActionResult> Index()
    {
        var downstreamApi = TokenAcquirerFactory.GetDefaultInstance()
            .GetTokenAcquirer()
            .GetDownstreamApi();

        var userData = await downstreamApi.GetForUserAsync<UserData>(
            "MyAPI",
            options => options.RelativePath = "api/profile");

        return View(userData);
    }
}
```

**Note:** OWIN のサポートには、ASP.NET Coreといくつかの違いがあります。 詳細については [、OWIN のドキュメント](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/owin) を参照してください。

### セキュリティのベスト プラクティスに従う

#### スコープの管理

API のアクセス許可を要求する場合は、最小限の特権の原則を適用します。

**するべきこと**

- 必要なスコープのみを要求する
- 高度な機能に増分同意を使用する
- アプリで必要なスコープを文書化する

**してはいけないこと**

- 不要なスコープを事前に要求する
- 正当な理由なしで管理者専用スコープを要求する
- すべてのスコープが付与されると仮定する

#### トークンを安全に処理する

アプリケーションのアクセス トークンを保護するには、次のガイドラインに従います。

**するべきこと**

- Microsoft.Identity.Web にトークン管理を任せる
- 運用環境で分散キャッシュを使用する
- トークン取得エラーを適切に処理する

**してはいけないこと**

- トークンを自分で保存する
- ログ アクセス トークン
- クライアント側コードにトークンを送信する

#### エラーを処理する

認証と API 呼び出しの失敗に対して堅牢なエラー処理を実装します。

**するべきこと**

- 同意例外をキャッチして処理する
- ユーザーに明確なエラー メッセージを提供する
- デバッグのエラーをログに記録する

**してはいけないこと**

- トークン エラーをユーザーに公開する
- API 呼び出しが黙って失敗する
- 認証の例外を無視する

### 一般的な問題のトラブルシューティング

頻繁に発生する認証エラーについては、これらのソリューションを確認してください。

#### 問題: "AADSTS65001: ユーザーまたは管理者が同意していません"

**原因：** ユーザーが必要なスコープに同意していない。

**Solution:**

```csharp
catch (MicrosoftIdentityWebChallengeUserException ex)
{
    // Redirect to consent page
    return Challenge(
        new AuthenticationProperties { RedirectUri = Request.Path },
        OpenIdConnectDefaults.AuthenticationScheme);
}
```

#### 問題: "AADSTS50076: 多要素認証が必要"

**原因：** ユーザーは MFA を完了する必要があります。

**Solution:**

```csharp
catch (MsalUiRequiredException)
{
    // Redirect user to sign in with MFA
    return Challenge(OpenIdConnectDefaults.AuthenticationScheme);
}
```

#### 問題: アプリの再起動後もトークンが保持されない

**原因：** メモリ内キャッシュの使用。

**Solution:** 分散キャッシュ (Redis、SQL Server、または Cosmos DB) に切り替えます。

#### 問題: 401 ダウンストリーム API から承認されていません

**考えられる原因**:

- 要求されたスコープが間違っている
- アプリの登録で付与されていない API アクセス許可
- トークンの有効期限が切れています

**Solution:**

1. API 要件に一致するスコープが appsettings.json にあるかを確認する
2. アプリの登録に API アクセス許可があることを確認する
3. トークンがキャッシュおよび更新されていることを確認する

**詳細な診断の場合:** 相関 ID、トークン キャッシュのデバッグ、包括的なトラブルシューティング パターンについては、「 [ログ記録と診断ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/advanced/logging) 」を参照してください。

### パフォーマンスの最適化

#### トークン キャッシュ戦略を計画する

デプロイ トポロジに一致するキャッシュ戦略を選択します。

- マルチサーバー展開に分散キャッシュを使用する
- 適切なキャッシュの有効期限を構成する
- キャッシュ パフォーマンスを監視する

#### トークン要求を最小限に抑える

Microsoft。Identity.Web はトークンを自動的にキャッシュします。 次の例の両方の呼び出しでは、同じキャッシュされたトークンが再利用されます。

```csharp
// Bad: Multiple token acquisitions
var profile = await _downstreamApi.GetForUserAsync<Profile>(
    "API",
    options => options.RelativePath = "profile");
var settings = await _downstreamApi.GetForUserAsync<Settings>(
    "API",
    options => options.RelativePath = "settings");

// Good: Single token, multiple calls (token is cached)
// Both calls use the same cached token
var profile = await _downstreamApi.GetForUserAsync<Profile>(
    "API",
    options => options.RelativePath = "profile");
var settings = await _downstreamApi.GetForUserAsync<Settings>(
    "API",
    options => options.RelativePath = "settings");
```

#### 並列 API 呼び出しを行う

複数のダウンストリーム API を同時に呼び出して、全体的な待機時間を短縮します。

```csharp
// Call multiple APIs in parallel
var profileTask = _downstreamApi.GetForUserAsync<Profile>(
    "API1",
    options => options.RelativePath = "profile");
var settingsTask = _downstreamApi.GetForUserAsync<Settings>(
    "API2",
    options => options.RelativePath = "settings");

await Task.WhenAll(profileTask, settingsTask);

var profile = profileTask.Result;
var settings = settingsTask.Result;
```

### 関連コンテンツを調べる

関連するシナリオに関する追加のガイダンスを参照してください。

- [ダウンストリーム API の呼び出しの概要](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/overview)
- [Web API からの呼び出し](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/from-web-apis)
- [Microsoft Graph 統合](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/microsoft-graph)
- [トークン キャッシュの概要](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/token-cache-overview)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/call-downstream-apis/graph-service-client"} -->
## GraphServiceClient の使用と移行

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/graph-service-client
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Web.GraphServiceClient を使用して Microsoft Graph API を呼び出し、.NET アプリでレガシーな MicrosoftGraph パッケージから移行します。

Microsoft.Identity.Web 2.12からは、Microsoft Graph SDK 5 に基づく Microsoft.Identity.Web.GraphServiceClient と Microsoft.Identity.Web.GraphServiceClientBeta ライブラリを使用できます。 レガシ Microsoft。Identity.Web.MicrosoftGraph と Microsoft。Identity.Web.MicrosoftGraphBeta パッケージ (Graph SDK 4.x に基づく) は引き続き使用できるため、自分のペースで移行できます。

新しいライブラリでは、簡略化された fluent API と、同じアプリケーションでMicrosoft Graph API と Microsoft Graph Beta API の両方を使用できます。

Microsoft.Identity.Web.MicrosoftGraph 2.x から Microsoft.Identity.Web.GraphServiceClient への移行には、migration ガイドで説明されているように、いくつかのコード変更が必要です。

### GraphServiceClient を設定する

次の手順に従って、アプリケーションMicrosoft Graphサポートを追加します。

1. プロジェクトで Microsoft.Identity.Web.GraphServiceClient を参照してください。

    ```shell
    dotnet add package Microsoft.Identity.Web.GraphServiceClient
    ```
2. スタートアップ メソッドで、サービス コレクションにMicrosoft Graphのサポートを追加します。 既定では、スコープは `User.Read` に設定され、BaseUrl は "https://graph.microsoft.com/v1.0"" です。 それらを変更するには、 `AddMicrosoftGraph` メソッドにデリゲートを渡します (以下を参照)。

    次の名前空間を使用します。

    ```csharp
    using Microsoft.Identity.Web;
    ```

    サービス コレクションにMicrosoft Graphを追加します。

    ```csharp
    services.AddMicrosoftGraph();
    ```

    または、構成ファイルでMicrosoft Graphオプションを説明している場合は、次の手順を実行します。

    ```json
    "AzureAd":
    {
     // more here
    },
    
    "DownstreamApis":
    {
      "MicrosoftGraph":
         {
             // Specify BaseUrl if you want to use Microsoft graph in a national cloud.
             // See https://learn.microsoft.com/graph/deployments#microsoft-graph-and-graph-explorer-service-root-endpoints
             // "BaseUrl": "https://graph.microsoft.com/v1.0",
    
             // Set RequestAppToken this to "true" if you want to request an application token (to call graph on 
             // behalf of the application). The scopes will then automatically
             // be ['https://graph.microsoft.com/.default'].
             // "RequestAppToken": false
    
             // Set Scopes to request (unless you request an app token).
             "Scopes": ["User.Read", "User.ReadBasic.All"]
    
             // See https://aka.ms/ms-id-web/downstreamApiOptions for all the properties you can set.
         }
    }
    ```

    構成に基づいてMicrosoft Graphを追加するコードは次のとおりです。

    ```csharp
    services.AddMicrosoftGraph();
    services.Configure<MicrosoftGraphOptions>(options => 
                                              services.Configuration.GetSection("DownstreamApis:MicrosoftGraph"));
    ```

    または

    ```csharp
    services.AddMicrosoftGraph(options => 
                               services.Configuration.GetSection("DownstreamApis:MicrosoftGraph").Bind(options) );
    ```
3. コントローラーのコンストラクターから GraphServiceClient を挿入します。

    ```csharp
    using Microsoft.Graph;   
    
    public class HomeController : Controller
    {
        private readonly GraphServiceClient _graphServiceClient;
        public HomeController(GraphServiceClient graphServiceClient)
        {
            _graphServiceClient = graphServiceClient;
        }
    }
    ```
4. Microsoft Graph SDK を使用してMicrosoft Graphを呼び出します。 たとえば、現在のユーザーのプロファイルを取得するには、次のようにします。

    ```csharp
    var user = await _graphServiceClient.Me.GetAsync();
    
    ```
5. GetAsync()、PostAsync() などのメソッドの既定のオプションをオーバーライドできます。

    たとえば、現在のユーザーのメール フォルダーを取得するには、より多くのスコープ ("Mail.Read") を要求する必要があります。 アプリが ASP.NET Coreに複数の認証スキームを登録している場合は、適用する認証スキームも指定する必要があります。

    ```csharp
     var mailFolders = await _graphServiceClient.Me.MailFolders.GetAsync(r =>
     {
         r.Options.WithScopes("Mail.Read")
                  .WithAuthenticationScheme(JwtBearerDefaults.AuthenticationScheme);
     });
    ```

    次のように同じコードを記述することもできます。 この方法はより詳細ですが、一度にいくつかのオプションを設定できます。

    ```csharp
     var mailFolders = await _graphServiceClient.Me.MailFolders.GetAsync(r =>
     {
         r.Options.WithAuthenticationOptions(o =>
         {
             // Specify scopes for the request
             o.Scopes = new string[] { "Mail.Read" };
    
             // Specify the ASP.NET Core authentication scheme if needed (in the case
             // of multiple authentication schemes)
             o.AcquireTokenOptions.AuthenticationOptionsName = JwtBearerDefaults.AuthenticationScheme;
         });
     });
    ```

    アプリが自身の代わりにGraph APIを呼び出す場合は、アプリケーション トークンを要求する必要があります。 アプリ トークンを要求するように WithAppOnly を設定します。 たとえば、次のコードは、テナント内のアプリケーションの数を取得します。

    ```charp
    int? appsInTenant = await _graphServiceClient.Applications.Count.GetAsync(
                                                                     r => r.Options.WithAppOnly() );
    ```

    前のコードは、次の詳述版のショートカットです。

    ```charp
    int? appsInTenant = await _graphServiceClient.Applications.Count.GetAsync(r =>
    {
     r.Options.WithAuthenticationOptions(o =>
     {
         // Applications require app permissions, hence an app token
         o.RequestAppToken = true;
     });
    });
    ```

### Microsoft Graph と Microsoft Graph Beta の両方を使用する

両方のパッケージを参照することで、同じアプリケーションで Microsoft Graph と Microsoft Graph Beta の両方を使用できます。

1. Microsoft.Identity.Web.GraphServiceClient および Microsoft.Identity.Web.GraphServiceClientBeta の両方をプロジェクトで参照します。

    ```shell
    dotnet add package Microsoft.Identity.Web.GraphServiceClient
    dotnet add package Microsoft.Identity.Web.GraphServiceClientBeta
    ```
2. スタートアップ メソッドで、Microsoft Graphと Graph Beta をサービス コレクションに追加します。

    ```csharp
    services.AddMicrosoftGraph();
    services.AddMicrosoftGraphBeta();
    ```
3. コントローラーまたは使用する場所では、GraphServiceClient と GraphServiceClientBeta の両方を宣言し、コンストラクターに挿入します。

    ```csharp
    using GraphServiceClient = Microsoft.Graph.GraphServiceClient;
    using GraphBetaServiceClient = Microsoft.Graph.GraphBetaServiceClient;
    ```

    ```csharp
    MyController(GraphServiceClient graphServiceClient, GraphBetaServiceClient graphServiceClient)
    {
     // more here
    }
    ```

### Microsoft.Identity.Web.MicrosoftGraph 2.xからMicrosoft.Identity.Web.GraphServiceClientに移行します。

Microsoft.Identity.Web.GraphServiceClient は、Microsoft.GraphSDK 5.x を基にしています。重大な変更が導入されています。 Request() メソッドはなくなり、このメソッドで有効になっていた Microsoft.Identity.Web.MicrosoftGraph の拡張メソッドは、GetAsync()、GetPost() などのメソッドに移動されました。

Microsoft Graph 4.x コード:

```csharp
var user = await _graphServiceClient.Me.Request().GetAsync();
```

Microsoft.Graph 5.xと共に以下のようになります。

```csharp
var user = await _graphServiceClient.Me.GetAsync();
```

次の段落は、Microsoft.Identity.Web.MicrosoftGraphからMicrosoft.Identity.Web.GraphServiceClientへの移行を支援します。

#### NuGet パッケージを置き換える

古いパッケージを削除し、新しいパッケージを追加します。

1. プロジェクトで Microsoft.Identity.Web.GraphServiceClient を参照してください。

    ```shell
    dotnet remove package Microsoft.Identity.Web.MicrosoftGraph
    dotnet add package Microsoft.Identity.Web.GraphServiceClient
    ```

#### コードを更新する

Microsoft Graph 4.x から Microsoft Graph 5.x への移行に伴う変更に加え、修飾子 `.WithScopes()`、`.WithAppOnly()`、`WithAuthenticationScheme()`、および `.WithAuthenticationOptions()` の場所を変更する必要があります。

##### WithScopes() 呼び出しを更新する

Microsoft。Identity.Web.MicrosoftGraph では、要求で `.WithScopes()` を使用して、Microsoft Graphへの認証のスコープを指定しました。

```csharp
var messages = await _graphServiceClient.Users
                .Request()
                .WithScopes("User.Read.All")
                .GetAsync();
int NumberOfUsers = messages.Count;
```

Microsoft.Identity.Web.GraphServiceClient を使用して、ビルダーのオプションで代わりに `.WithScopes()` を呼び出します。

```csharp
var messages = await _graphServiceClient.Users
                .GetAsync(b => b.Options.WithScopes("User.Read.All"));
int NumberOfUsers = messages.Value.Count;
```

##### WithAppOnly() 呼び出しを更新する

Microsoft。Identity.Web.MicrosoftGraph 2.x では、`.WithAppOnly()` を呼び出してアプリのアクセス許可 (アプリ専用トークンが必要) を指定しました。

```csharp
var messages = await _graphServiceClient.Users
                .Request()
                .WithAppOnly()
                .GetAsync();
int NumberOfUsers = messages.Count;
```

Microsoft.Identity.Web.GraphServiceClient を使用して、ビルダーのオプションで代わりに `.WithAppOnly()` を呼び出してください。

```csharp
var messages = await _graphServiceClient.Users
                .GetAsync(b => b.Options.WithAppOnly() ));
int NumberOfUsers = messages.Value.Count;
```

この方法では、スコープ **["https://graph.microsoft.com/.default""** が使用されます。内部では、すべての事前に承認されたスコープを意味します。 アプリのアクセス許可を必要とする Microsoft Graph APIを呼び出す場合はこれが唯一のオプションであるため、これらのスコープを指定する必要はありません。

##### WithAuthenticationScheme() 呼び出しを更新する

Microsoft.Identity.Web.MicrosoftGraph を ASP.NET Core アプリケーションで使用する場合、`WithAuthenticationScheme()` を呼び出して認証スキームを指定できます。

```csharp
var messages = await _graphServiceClient.Users
                .Request()
                .WithAuthenticationScheme(JwtBearerDefaults.AuthenticationScheme)
                .GetAsync();
int NumberOfUsers = messages.Count;
```

Microsoft.Identity.Web.GraphServiceClient を使用して、ビルダー オプションを介して認証スキームを渡します。

```csharp
var messages = await _graphServiceClient.Users
                .GetAsync(b => b.Options.WithAuthenticationScheme(JwtBearerDefaults.AuthenticationScheme) ));
int NumberOfUsers = messages.Value.Count;
```

Microsoft Graph SDK 4.x から 5.x への移行の詳細については、Microsoft Graph .NET SDK v5 の変更ログとアップグレード ガイド

##### その他の認証オプションを構成する

ビルダー オプションで `.WithAuthenticationOptions()` を使用して、追加の認証パラメーターを設定できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/call-downstream-apis/microsoft-graph"} -->
## Microsoft Graph を呼び出す

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/microsoft-graph
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: ASP.NET Core および OWIN アプリケーションから Microsoft.Identity.Web と Microsoft Graph SDK を使用して Microsoft Graph を呼び出し、Microsoft 365 のデータにアクセスします。

ASP.NET Core および OWIN アプリケーションから Microsoft.Identity.Web と Microsoft Graph SDK を使用して、Microsoft Graph により Microsoft 365 のデータやサービスにアクセスします。

### Microsoft Graph統合について

Microsoft Graphは、Microsoft 365、Windows、Enterprise Mobility + Security間でデータにアクセスするための統合 API エンドポイントを提供します。 Microsoft。Identity.Web は、Microsoft Graphの認証とトークンの取得を簡素化しますが、Microsoft Graph SDK は Graph エンドポイントを呼び出すための fluent 型の API を提供します。

#### Microsoft.Identity.Web.GraphServiceClient を選択します。

次の利点が、Microsoft.Identity.Web.GraphServiceClient を使用して Microsoft Graph を呼び出す際の推奨方法であることを示しています。

- **トークンの自動取得**: ユーザー トークンとアプリ トークンをシームレスに処理します
- **トークン キャッシュ**: パフォーマンスのための組み込みのキャッシュ
- **Fluent API**: タイプ セーフで IntelliSense に対応した Graph 呼び出し
- **増分同意**: 要求時に追加のスコープを要求する
- **複数の認証スキーム**: Web アプリと Web API のサポート
- **v1.0 とベータ版の両方**: 安定したエンドポイントとプレビュー エンドポイントを一緒に使用する

### 必要なパッケージをインストールする

Microsoft Graph SDK 統合パッケージをインストールします。

```bash
dotnet add package Microsoft.Identity.Web.GraphServiceClient
```

Microsoft Graph ベータ API の場合:

```bash
dotnet add package Microsoft.Identity.Web.GraphServiceClientBeta
```

### ASP.NET Coreを設定する

#### 1. サービスを構成する

あなたのアプリケーションにMicrosoft Graphサポートを追加します。

```csharp
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// Add authentication (web app or web API)
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

// Add Microsoft Graph support
builder.Services.AddMicrosoftGraph();

builder.Services.AddControllersWithViews();

var app = builder.Build();
app.UseAuthentication();
app.UseAuthorization();
app.MapControllers();
app.Run();
```

#### 2. appsettings.json を構成する

構成ファイルで Graph オプションを構成します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "ClientSecret": "your-client-secret",
    "CallbackPath": "/signin-oidc"
  },
  "DownstreamApis": {
    "MicrosoftGraph": {
      "BaseUrl": "https://graph.microsoft.com/v1.0",
      "Scopes": ["User.Read", "User.ReadBasic.All"]
    }
  }
}
```

**コードを使用した構成:**

```csharp
builder.Services.AddMicrosoftGraph(options =>
{
    builder.Configuration.GetSection("DownstreamApis:MicrosoftGraph").Bind(options);
});
```

または、コードで直接構成します。

```csharp
builder.Services.AddMicrosoftGraph();
builder.Services.Configure<MicrosoftGraphOptions>(options =>
{
    options.BaseUrl = "https://graph.microsoft.com/v1.0";
    options.Scopes = new[] { "User.Read", "Mail.Read" };
});
```

#### 3. 各国のクラウド サポートを構成する

国内クラウドでMicrosoft Graphを使用するには、構成で BaseUrl を指定します。

```json
{
  "DownstreamApis": {
    "MicrosoftGraph": {
      "BaseUrl": "https://graph.microsoft.us/v1.0",
      "Scopes": ["User.Read"]
    }
  }
}
```

エンドポイント URL については、「[Microsoft Graph デプロイ](https://learn.microsoft.com/ja-jp/graph/deployments#microsoft-graph-and-graph-explorer-service-root-endpoints)」を参照してください。

### GraphServiceClient を使用する

#### GraphServiceClient を挿入する

コンストラクターから `GraphServiceClient` を挿入します。

```csharp
using Microsoft.Graph;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

[Authorize]
public class ProfileController : Controller
{
    private readonly GraphServiceClient _graphClient;
    
    public ProfileController(GraphServiceClient graphClient)
    {
        _graphClient = graphClient;
    }
    
    public async Task<IActionResult> Index()
    {
        // Call Microsoft Graph
        var user = await _graphClient.Me.GetAsync();
        return View(user);
    }
}
```

### 委任されたアクセス許可を使用する (ユーザー トークン)

委任されたアクセス許可を持つサインインユーザーの代わりに Graph を呼び出します。

#### 基本的なユーザー プロファイルを取得する

Microsoft Graphから現在のユーザーのプロファイル情報を取得します。

```csharp
[Authorize]
public class ProfileController : Controller
{
    private readonly GraphServiceClient _graphClient;
    
    public ProfileController(GraphServiceClient graphClient)
    {
        _graphClient = graphClient;
    }
    
    public async Task<IActionResult> Me()
    {
        // Get current user's profile
        var user = await _graphClient.Me.GetAsync();
        
        return View(new UserViewModel
        {
            DisplayName = user.DisplayName,
            Mail = user.Mail,
            JobTitle = user.JobTitle
        });
    }
}
```

#### 増分同意を要求する

アプリケーションで必要なときに、追加のスコープを動的に要求します。

```csharp
[Authorize]
[AuthorizeForScopes("Mail.Read")]
public class MailController : Controller
{
    private readonly GraphServiceClient _graphClient;
    
    public MailController(GraphServiceClient graphClient)
    {
        _graphClient = graphClient;
    }
    
    public async Task<IActionResult> Inbox()
    {
        try
        {
            // Request Mail.Read scope dynamically
            var messages = await _graphClient.Me.Messages
                .GetAsync(r => r.Options.WithScopes("Mail.Read"));
            
            return View(messages);
        }
        catch (MicrosoftIdentityWebChallengeUserException)
        {
            // ASP.NET Core will redirect user to consent
            // thansk to the AuthorizeForScopes attribute.
            throw;
        }
    }
}
```

#### クエリ オプションを適用する

Graph SDK クエリ オプションを使用して、結果をフィルター処理、選択、並べ替えます。

```csharp
public async Task<IActionResult> UnreadMessages()
{
    var messages = await _graphClient.Me.Messages
        .GetAsync(requestConfiguration =>
        {
            requestConfiguration.QueryParameters.Filter = "isRead eq false";
            requestConfiguration.QueryParameters.Select = new[] { "subject", "from", "receivedDateTime" };
            requestConfiguration.QueryParameters.Orderby = new[] { "receivedDateTime desc" };
            requestConfiguration.QueryParameters.Top = 10;
            
            // Request specific scope
            requestConfiguration.Options.WithScopes("Mail.Read");
        });
    
    return View(messages);
}
```

#### 結果を順に見ていく

各ページを反復処理して、Microsoft Graphからのページングされた結果を処理します。

```csharp
public async Task<IActionResult> AllUsers()
{
    var allUsers = new List<User>();
    
    // Get first page
    var users = await _graphClient.Users
        .GetAsync(r => r.Options.WithScopes("User.ReadBasic.All"));
    
    // Add first page
    allUsers.AddRange(users.Value);
    
    // Iterate through remaining pages
    var pageIterator = PageIterator<User, UserCollectionResponse>
        .CreatePageIterator(
            _graphClient,
            users,
            user =>
            {
                allUsers.Add(user);
                return true; // Continue iteration
            });
    
    await pageIterator.IterateAsync();
    
    return View(allUsers);
}
```

### アプリケーションのアクセス許可を使用する (アプリ専用トークン)

ユーザー コンテキストが必要ない場合は、アプリケーションのアクセス許可で Graph を呼び出します。

#### WithAppOnly() を使用して Graph を呼び出す

`WithAppOnly()` メソッドを使用して、アプリケーションのアクセス許可を持つ Graph 呼び出しを行います。

```csharp
[Authorize]
[ApiController]
[Route("api/[controller]")]
public class AdminController : ControllerBase
{
    private readonly GraphServiceClient _graphClient;
    
    public AdminController(GraphServiceClient graphClient)
    {
        _graphClient = graphClient;
    }
    
    [HttpGet("users/count")]
    public async Task<ActionResult<int>> GetUserCount()
    {
        // Get count using app permissions
        var count = await _graphClient.Users.Count
            .GetAsync(r => r.Options.WithAppOnly());
        
        return Ok(count);
    }
    
    [HttpGet("applications")]
    public async Task<ActionResult> GetApplications()
    {
        // List applications using app permissions
        var apps = await _graphClient.Applications
            .GetAsync(r => r.Options.WithAppOnly());
        
        return Ok(apps.Value);
    }
}
```

#### アプリケーション権限を構成する

appsettings.jsonでアプリ トークン要求を指定します。

```json
{
  "DownstreamApis": {
    "MicrosoftGraph": {
      "BaseUrl": "https://graph.microsoft.com/v1.0",
      "RequestAppToken": true
    }
  }
}
```

スコープは自動的に `["https://graph.microsoft.com/.default"]`に設定されます。

#### 詳細なアプリ専用オプションを構成する

明示的なアプリ専用認証オプションをコードで設定します。

```csharp
public async Task<IActionResult> GetApplicationsDetailed()
{
    var apps = await _graphClient.Applications
        .GetAsync(r =>
        {
            r.Options.WithAuthenticationOptions(options =>
            {
                // Request app token explicitly
                options.RequestAppToken = true;
                
                // Scopes automatically become [.default]
                // No need to specify: options.Scopes = new[] { "https://graph.microsoft.com/.default" };
            });
        });
    
    return Ok(apps);
}
```

### 複数の認証スキームを処理する

アプリで複数の認証スキーム (Web アプリ + API など) を使用する場合は、使用するスキームを指定します。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;

[Authorize]
public class ApiDataController : ControllerBase
{
    private readonly GraphServiceClient _graphClient;
    
    public ApiDataController(GraphServiceClient graphClient)
    {
        _graphClient = graphClient;
    }
    
    [HttpGet("profile")]
    public async Task<ActionResult> GetProfile()
    {
        // Specify JWT Bearer scheme
        var user = await _graphClient.Me
            .GetAsync(r => r.Options
                .WithAuthenticationScheme(JwtBearerDefaults.AuthenticationScheme));
        
        return Ok(user);
    }
}
```

#### 詳細なスキーム オプションを構成する

認証スキームとスコープをコードで明示的に設定します。

```csharp
public async Task<ActionResult> GetMailWithScheme()
{
    var messages = await _graphClient.Me.Messages
        .GetAsync(r =>
        {
            r.Options.WithAuthenticationOptions(options =>
            {
                // Specify authentication scheme
                options.AcquireTokenOptions.AuthenticationOptionsName = 
                    JwtBearerDefaults.AuthenticationScheme;
                
                // Specify scopes
                options.Scopes = new[] { "Mail.Read" };
            });
        });
    
    return Ok(messages);
}
```

### v1.0 エンドポイントとベータ エンドポイントの両方を使用する

同じアプリケーションMicrosoft Graph v1.0 と Beta の両方を登録して呼び出します。

#### 1. 両方のパッケージをインストールする

```bash
dotnet add package Microsoft.Identity.Web.GraphServiceClient
dotnet add package Microsoft.Identity.Web.GraphServiceClientBeta
```

#### 2. 両方のサービスを登録する

```csharp
using Microsoft.Identity.Web;

builder.Services.AddMicrosoftGraph();
builder.Services.AddMicrosoftGraphBeta();
```

#### 3. 両方のクライアントを使用する

```csharp
using GraphServiceClient = Microsoft.Graph.GraphServiceClient;
using GraphBetaServiceClient = Microsoft.Graph.Beta.GraphServiceClient;

public class MyController : Controller
{
    private readonly GraphServiceClient _graphClient;
    private readonly GraphBetaServiceClient _graphBetaClient;
    
    public MyController(
        GraphServiceClient graphClient,
        GraphBetaServiceClient graphBetaClient)
    {
        _graphClient = graphClient;
        _graphBetaClient = graphBetaClient;
    }
    
    public async Task<IActionResult> GetData()
    {
        // Use stable v1.0 endpoint
        var user = await _graphClient.Me.GetAsync();
        
        // Use beta endpoint for preview features
        var profile = await _graphBetaClient.Me.Profile.GetAsync();
        
        return View(new { user, profile });
    }
}
```

### バッチ要求を送信する

パフォーマンスを向上させるために、複数の Graph 呼び出しを 1 つの HTTP 要求に結合します。

```csharp
using Microsoft.Graph.Models;

public async Task<IActionResult> GetDashboard()
{
    var batchRequestContent = new BatchRequestContentCollection(_graphClient);
    
    // Add multiple requests to batch
    var userRequest = _graphClient.Me.ToGetRequestInformation();
    var messagesRequest = _graphClient.Me.Messages.ToGetRequestInformation();
    var eventsRequest = _graphClient.Me.Events.ToGetRequestInformation();
    
    var userRequestId = await batchRequestContent.AddBatchRequestStepAsync(userRequest);
    var messagesRequestId = await batchRequestContent.AddBatchRequestStepAsync(messagesRequest);
    var eventsRequestId = await batchRequestContent.AddBatchRequestStepAsync(eventsRequest);
    
    // Send batch request
    var batchResponse = await _graphClient.Batch.PostAsync(batchRequestContent);
    
    // Extract responses
    var user = await batchResponse.GetResponseByIdAsync<User>(userRequestId);
    var messages = await batchResponse.GetResponseByIdAsync<MessageCollectionResponse>(messagesRequestId);
    var events = await batchResponse.GetResponseByIdAsync<EventCollectionResponse>(eventsRequestId);
    
    return View(new DashboardViewModel 
    { 
        User = user,
        Messages = messages.Value,
        Events = events.Value
    });
}
```

### 一般的なグラフ パターンを適用する

これらのパターンを使用して、アプリケーションで頻繁にMicrosoft Graph操作を実行します。

#### ユーザーのマネージャーの取得

サインインしているユーザーのマネージャーをディレクトリから取得します。

```csharp
public async Task<IActionResult> GetManager()
{
    var manager = await _graphClient.Me.Manager.GetAsync();
    
    // Cast to User (manager is DirectoryObject)
    if (manager is User managerUser)
    {
        return View(managerUser);
    }
    
    return NotFound("Manager not found");
}
```

#### ユーザーの写真を取得する

サインインしているユーザーのプロファイル写真をストリームとしてダウンロードします。

```csharp
public async Task<IActionResult> GetPhoto()
{
    try
    {
        var photoStream = await _graphClient.Me.Photo.Content.GetAsync();
        
        return File(photoStream, "image/jpeg");
    }
    catch (ServiceException ex) when (ex.StatusCode == System.Net.HttpStatusCode.NotFound)
    {
        return NotFound("Photo not available");
    }
}
```

#### 電子メールを送信する

サインインしているユーザーの代わりに電子メール メッセージを送信します。

```csharp
public async Task<IActionResult> SendEmail([FromBody] EmailRequest request)
{
    var message = new Message
    {
        Subject = request.Subject,
        Body = new ItemBody
        {
            ContentType = BodyType.Html,
            Content = request.Body
        },
        ToRecipients = new List<Recipient>
        {
            new Recipient
            {
                EmailAddress = new EmailAddress
                {
                    Address = request.ToEmail
                }
            }
        }
    };
    
    await _graphClient.Me.SendMail
        .PostAsync(new SendMailPostRequestBody
        {
            Message = message,
            SaveToSentItems = true
        },
        requestConfiguration =>
        {
            requestConfiguration.Options.WithScopes("Mail.Send");
        });
    
    return Ok("Email sent");
}
```

#### 予定表イベントを作成する

サインインしているユーザーの出席者を含む新しい予定表イベントを作成します。

```csharp
public async Task<IActionResult> CreateEvent([FromBody] EventRequest request)
{
    var newEvent = new Event
    {
        Subject = request.Subject,
        Start = new DateTimeTimeZone
        {
            DateTime = request.StartTime.ToString("yyyy-MM-ddTHH:mm:ss"),
            TimeZone = "UTC"
        },
        End = new DateTimeTimeZone
        {
            DateTime = request.EndTime.ToString("yyyy-MM-ddTHH:mm:ss"),
            TimeZone = "UTC"
        },
        Attendees = request.Attendees.Select(email => new Attendee
        {
            EmailAddress = new EmailAddress { Address = email },
            Type = AttendeeType.Required
        }).ToList()
    };
    
    var createdEvent = await _graphClient.Me.Events
        .PostAsync(newEvent, r => r.Options.WithScopes("Calendars.ReadWrite"));
    
    return Ok(createdEvent);
}
```

#### ユーザーの検索

ディレクトリ内のユーザーを表示名または電子メール アドレスで検索します。

```csharp
public async Task<IActionResult> SearchUsers(string searchTerm)
{
    var users = await _graphClient.Users
        .GetAsync(requestConfiguration =>
        {
            requestConfiguration.QueryParameters.Filter = 
                $"startswith(displayName,'{searchTerm}') or startswith(mail,'{searchTerm}')";
            requestConfiguration.QueryParameters.Select = 
                new[] { "displayName", "mail", "jobTitle" };
            requestConfiguration.QueryParameters.Top = 10;
            
            requestConfiguration.Options.WithScopes("User.ReadBasic.All");
        });
    
    return Ok(users.Value);
}
```

### OWIN のサポートを実装する

OWIN を使用する ASP.NET アプリケーションの場合は、トークン取得ファクトリを構成し、Microsoft Graphサービスを登録します。

```csharp
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.OWIN;
using Owin;

public class Startup
{
    public void Configuration(IAppBuilder app)
    {
      OwinTokenAcquirerFactory factory = TokenAcquirerFactory.GetDefaultInstance<OwinTokenAcquirerFactory>();
      app.AddMicrosoftIdentityWebApi(factory);
      factory.Services
        .AddMicrosoftGraph();
      factory.Build();
    }
}
```

#### 2. コントローラーから API を呼び出す

コントローラーで `GraphServiceClient` インスタンスを取得し、Microsoft Graphを呼び出します。

```csharp
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;
using System.Web.Http;

[Authorize]
public class DataController : ApiController
{
    public DataController()
    {
    }

    public async Task<IHttpActionResult> GetMyProfile()
    {
        GraphServiceClient graphServiceClient = this.GetGraphServiceClient();
        var me = await graphServiceClient.Me.GetAsync();
        return Ok(me);
    }
}
```

### Microsoft.Identity.Web.MicrosoftGraph 2.x から移行します。

古い Microsoft.Identity.Web.MicrosoftGraph パッケージ (SDK 4.x) から移行する場合、以下の重要な変更を確認してください。

#### 1. 古いパッケージを削除して新しいパッケージを追加する

```bash
dotnet remove package Microsoft.Identity.Web.MicrosoftGraph
dotnet add package Microsoft.Identity.Web.GraphServiceClient
```

#### 2. メソッド呼び出しを更新する

`.Request()` メソッドは SDK 5.x で削除されました。

**Before (SDK 4.x):**

```csharp
var user = await _graphClient.Me.Request().GetAsync();

var messages = await _graphClient.Me.Messages
    .Request()
    .WithScopes("Mail.Read")
    .GetAsync();
```

**（SDK 5.x 以降）:**

```csharp
var user = await _graphClient.Me.GetAsync();

var messages = await _graphClient.Me.Messages
    .GetAsync(r => r.Options.WithScopes("Mail.Read"));
```

#### 3. WithScopes() の場所を更新する

**以前:**

```csharp
var users = await _graphClient.Users
    .Request()
    .WithScopes("User.Read.All")
    .GetAsync();
```

**After:**

```csharp
var users = await _graphClient.Users
    .GetAsync(r => r.Options.WithScopes("User.Read.All"));
```

#### 4. WithAppOnly() の場所を更新する

**以前:**

```csharp
var apps = await _graphClient.Applications
    .Request()
    .WithAppOnly()
    .GetAsync();
```

**After:**

```csharp
var apps = await _graphClient.Applications
    .GetAsync(r => r.Options.WithAppOnly());
```

#### 5. WithAuthenticationScheme() の場所を更新する

**以前:**

```csharp
var user = await _graphClient.Me
    .Request()
    .WithAuthenticationScheme(JwtBearerDefaults.AuthenticationScheme)
    .GetAsync();
```

**After:**

```csharp
var user = await _graphClient.Me
    .GetAsync(r => r.Options
        .WithAuthenticationScheme(JwtBearerDefaults.AuthenticationScheme));
```

完全な移行の詳細については、[Microsoft Graph .NET SDK v5 changelog](https://github.com/microsoftgraph/msgraph-sdk-dotnet/blob/dev/docs/upgrade-to-v5.md) を参照してください。

### エラーを処理する

#### ServiceException の処理

`ODataError` と `MicrosoftIdentityWebChallengeUserException` をキャッチして、Graph APIエラーを適切に処理します。

```csharp
using Microsoft.Graph.Models.ODataErrors;

public async Task<IActionResult> GetData()
{
    try
    {
        var user = await _graphClient.Me.GetAsync();
        return Ok(user);
    }
    catch (ODataError ex) when (ex.ResponseStatusCode == 404)
    {
        return NotFound("Resource not found");
    }
    catch (ODataError ex) when (ex.ResponseStatusCode == 403)
    {
        return Forbid("Insufficient permissions");
    }
    catch (MicrosoftIdentityWebChallengeUserException)
    {
        // User needs to consent
        throw;
    }
    catch (Exception ex)
    {
        _logger.LogError(ex, "Graph API call failed");
        return StatusCode(500, "An error occurred");
    }
}
```

### ベスト プラクティスに従う

#### 1. 最小スコープを要求する

必要なスコープのみ要求してください

```csharp
//  Bad: Requesting too many scopes
options.Scopes = new[] { "User.Read", "Mail.ReadWrite", "Calendars.ReadWrite", "Files.ReadWrite.All" };

//  Good: Request only what you need
options.Scopes = new[] { "User.Read" };
```

#### 2. 増分同意を使用する

必要な場合にのみ、追加のスコープを要求します。

```csharp
// Sign-in: Only User.Read
// Later, when accessing mail:
var messages = await _graphClient.Me.Messages
    .GetAsync(r => r.Options.WithScopes("Mail.Read"));
```

#### 3. GraphServiceClient をキャッシュする

GraphServiceClient は再利用しても安全です。 シングルトンとして登録するか、DI から挿入します。

#### 4. select を使用して応答サイズを小さくする

```csharp
//  Bad: Getting all properties
var users = await _graphClient.Users.GetAsync();

//  Good: Select only needed properties
var users = await _graphClient.Users
    .GetAsync(r => r.QueryParameters.Select = 
        new[] { "displayName", "mail", "id" });
```

### 一般的な問題のトラブルシューティング

#### "操作を完了するための特権が不足しています" を解決する

**原因**: アプリに必要な Graph アクセス許可がありません。

**解決策**:

- アプリの登録に必要な API アクセス許可を追加する
- アプリのアクセス許可に必要な管理者の同意
- 委任されたアクセス許可に必要なユーザーの同意

#### "AADSTS65001: ユーザーまたは管理者が同意していません" を解決する

**原因**: ユーザーが要求されたスコープに同意していません。

**解決策**: 同意フローをトリガーするには、 `.WithScopes()` で増分同意を使用します。

#### 写真404エラーを解決する

**原因**: ユーザーにプロフィール写真がありません。

**解決策**: 404 を適切に処理し、既定のアバターを提供します。

#### バッチ要求エラーを解決する

**原因**: バッチ内の個々の要求が個別に失敗する可能性があります。

**解決策**: エラーがないか、各応答をバッチで確認します。

```csharp
var userResponse = await batchResponse.GetResponseByIdAsync<User>(userRequestId);
if (userResponse == null)
{
    // Handle individual request failure
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/call-downstream-apis/migrate-to-downstreamapi"} -->
## DownstreamWebApi から DownstreamApi への移行

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/migrate-to-downstreamapi
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: 非推奨の IDownstreamWebApi から、よりクリーンな API 呼び出しを実現するために改良された Microsoft.Identity.Web の IDownstreamApi インターフェースに移行してください。

### インターフェイスの履歴を確認する

Microsoft。Identity.Web 1.x では、API の呼び出し時に認証の詳細 (トークン取得、承認ヘッダー) を処理するインターフェイスである **IDownstreamWebApi** が導入されました。 インターフェイスが機能要求に基づいて成長するにつれて、要求されたすべてのシナリオをサポートするために破壊的変更が必要になりました。

チームは、既存の API を変更する代わりに、新しいインターフェイス **IDownstreamApi** を構築しました。 古いインターフェイスは非推奨となり、今後の開発はすべて新しい実装に焦点を当てています。 自分のペースで移行できます。

この記事では、以下について説明しています。

- **IDownstreamWebApi** から **IDownstreamApi** に移行する方法
- **IDownstreamWebApi** と **IDownstreamApi の**違い

### IDownstreamWebApi から IDownstreamApi への移行

**IDownstreamWebApi** から Microsoft に移行します。Identity.Web 2.x および **IDownstreamApi**:

1. Microsoft.Identity.Web.DownstreamApi NuGet パッケージへの参照を追加します。
2. アプリケーション初期化コード (通常 **はStartup.cs** または **Program.cs**) で、古い登録呼び出しを置き換えます。

    ```csharp
    .AddDownstreamWebApi("serviceName", Configuration.GetSection("SectionName"))
    ```

    新しい登録呼び出しで次の手順を実行します。

    ```csharp
    .AddDownstreamApi("serviceName", Configuration.GetSection("SectionName"))
    ```
3. ダウンストリーム Web API を表すセクションの構成ファイル (**appsettings.json**) で、 **Scopes** の値を文字列から文字列の配列に変更します。 次の例は、元のスペース区切りの文字列形式を示しています。

    ```json
    "DownstreamApi1": {
        "BaseUrl": "https://myapi.domain.com",
        "Scopes": "https://myapi.domain.com/read  https://myapi.domain.com/write"
    },  
    ```

    新しい配列形式を使用するようにスコープを更新します。

    ```json
    "DownstreamApi1": {
        "BaseUrl": "https://myapi.domain.com",
        "Scopes": [
            "https://myapi.domain.com/read",
            "https://myapi.domain.com/write" 
        ]
    },  
    ```

    Warnung

    スコープを配列に変更することを忘れた場合、IDownstreamApi を使用しようとすると、スコープは null になり、IDownstreamApi はダウンストリーム API への匿名 (認証されていない) 呼び出しを試行し、結果として 401/認証なしになります。
4. コントローラーで次の手順を実行します。

    - `using namespace Microsoft.Identity.Abstractions`を追加する
    - `IDownstreamWebApi` の代わりに`IDownstreamApi` を挿入する
    - `CallWebApiForUserAsync` を `CallApiForUserAsync` に置き換えます。
    - GetForUser、PutForUser、または PostForUser のいずれかのメソッドを使用した場合は、相対パスを表す文字列を、この相対パスを設定するデリゲートに変更します。 次の例は、元の文字列パラメーターアプローチを示しています。

        ```csharp
        Todo value = await _downstreamWebApi.GetForUserAsync<Todo>(ServiceName,
                                                                    $"api/todolist/{id}");
        ```

        相対パスを設定するデリゲートを使用するようにコードを更新します。

        ```csharp
        Todo value = await _downstreamWebApi.GetForUserAsync<Todo>(
              ServiceName,
              options => options.RelativePath = $"api/todolist/{id}";);
        ```

### コード例を確認する

次の例は、動作しているアプリケーションで IDownstreamApi を使用する方法を示しています。

完全な例として、[ASP.NET Core Web アプリの Web API/TodoListController を参照してください。](https://github.com/AzureAD/microsoft-identity-web/pull/2036/files)

### IDownstreamWebApi と IDownstreamApi の比較

次の表は、非推奨の `IDownstreamWebApi` と新しい `IDownstreamApi`の主な違いをまとめたものです。

| 特徴 | IDownstreamWebApi (非推奨) | IDownstreamApi |
| --- | --- | --- |
| **NuGet パッケージ** | Microsoft.Identity.Web.DownstreamWebApi | Microsoft.Identity.Web.DownstreamApi |
| **登録** | `AddDownstreamWebApi()` | `AddDownstreamApi()` |
| **スコープの構成** | スペース区切り文字列 | 文字列の配列 |
| **オプション パターン** | 制限あり | 完全な `Action<DownstreamApiOptions>` デリゲートのサポート |
| **相対パス** | 文字列パラメーター | オプション デリゲートを使用して設定する (`options.RelativePath`) |
| **Serialization** | JSON の手動処理 | `<TInput, TOutput>` ジェネリックを使用した組み込みのシリアル化 |
| **HTTP メソッド** | `GetForUserAsync`、`PostForUserAsync` などです。 | オプションとしての HTTP メソッドと型指定されたヘルパーを組み合わせた統合`CallApiForUserAsync` |
| **アプリのみの呼び出し** | `CallWebApiForAppAsync` | `CallApiForAppAsync` |
| **カスタム HTTP メッセージ** | サポートしていません | `options.CustomizeHttpRequestMessage` デリゲート |
| **複製/上書きオプション** | サポートしていません | デリゲートを使用して呼び出しごとのオプションを上書きする方法 |
| **プロトコルの抽象化** | Microsoftに関連付けられています。Identity.Web | `Microsoft.Identity.Abstractions` (ID ライブラリ間で再利用可能) に基づく |

#### 移行の利点を理解する

`IDownstreamApi`に移行すると、継続的な機能強化とより柔軟な API サーフェスにアクセスできます。

- **`IDownstreamWebApi` は非推奨** であり、新機能やバグ修正は受け取りません。
- **`IDownstreamApi`** は、よりクリーンな API サーフェス、より優れたシリアル化のサポート、および完全なオプションのカスタマイズを提供します。
- 抽象化レイヤー (`Microsoft.Identity.Abstractions`) は、ダウンストリーム API コードが特定の ID ライブラリに緊密に結合されていないことを意味します。

#### 関連コンテンツを調べる

これらのリソースを使用して、ダウンストリーム API の呼び出しの詳細を確認してください。

- [ダウンストリーム API の呼び出しの概要](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/overview)
- [カスタム API を呼び出す](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/custom-apis)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/call-downstream-apis/overview"} -->
## Microsoft.Identity.Web を使用してダウンストリーム API を呼び出す

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/overview
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: ASP.NET Core アプリケーションから Microsoft.Identity.Web を使用してダウンストリーム API を呼び出すための適切なアプローチを選択し、実装する方法について学習します。

Microsoft。Identity.Web には、ASP.NET Core、OWIN、または.NET アプリケーションからダウンストリーム API (Microsoft Graph、Azure サービス、カスタム REST API など) を呼び出すための複数の方法が用意されています。 この記事は、シナリオに適したアプローチを選択し、すぐに開始するのに役立ちます。

### アプローチの選択

このデシジョン ツリーを使用して、シナリオに最適な方法を選択します。

| API の種類/シナリオ | 決定/条件 | 推奨されるクライアント/クラス |
| --- | --- | --- |
| Microsoft Graph | Microsoft Graph API を呼び出す必要がある | GraphServiceClient |
| Azure SDK (ストレージ、KeyVault など) | Azure API を呼び出す必要があります (Azure SDK) | Azure SDK クライアントでの MicrosoftIdentityTokenCredential |
| トークン バインディングを使用したカスタム API | 証明書バインドによるセキュリティの強化 (mTLS PoP) | IDownstreamApi と `ProtocolScheme: "MTLS_POP"` |
| トークン バインディングを使用したカスタム API | HttpClient 統合によるセキュリティの強化 (mTLS PoP) | MicrosoftIdentityMessageHandler `ProtocolScheme: "MTLS_POP"` |
| カスタム API | シンプルで構成可能 | IDownstreamApi |
| カスタム API | HttpClient + デリゲーティングハンドラーの使用 | MicrosoftIdentityMessageHandler |
| カスタム API | HttpClient の使用 | IAuthorizationHeaderProvider |

### 複雑さと柔軟性によるアプローチの比較

次の表は、それぞれのアプローチを、目的のユース ケース、複雑さレベル、および柔軟性によってまとめたものです。

| 方法 | 最適な対象者 | 複雑さ | コンフィギュレーション | 柔軟性 |
| --- | --- | --- | --- | --- |
| **GraphServiceClient** | Microsoft Graph API | 低 | 簡単 | 中程度 |
| **MicrosoftIdentityTokenCredential** | Azure SDK クライアント | 低 | 簡単 | 低 |
| **IDownstreamApi** | 標準パターンを使用する REST API | 低 | JSON + コード | 中程度 |
| **MicrosoftIdentityMessageHandler** | 認証パイプラインを使用した HttpClient | 中程度 | Code | 高 |
| **IAuthorizationHeaderProvider** | カスタム認証ロジック | 高 | Code | 非常に高 |

### トークン取得パターン

Microsoft。Identity.Web では、次の 3 つの主要なトークン取得パターンがサポートされています。

```mermaid
graph LR
    A[Token Acquisition] --> B[Delegated<br/>On behalf of user]
    A --> C[App-Only<br/>Application permissions in all apps]
    A --> D[On-Behalf-Of OBO<br/>in web API]

    B --> B1[Web Apps]
    B --> B2[Daemon acting as user / user agent]
    C --> C1[Daemon Apps]
    C --> C2[Web APIs with app permissions]
    D --> D1[Web APIs calling other APIs]

    style B fill:#cfe2ff
    style C fill:#fff3cd
    style D fill:#f8d7da
```

#### 委任されたアクセス許可 (ユーザー トークン)

サインインしているユーザーの代わりにアプリケーションが動作する場合は、委任されたアクセス許可を使用します。

- **シナリオ**: Web アプリは、サインインしているユーザーと自律エージェントのユーザー ID に代わって API を呼び出します。
- **トークンの種類**: 委任されたアクセス許可を持つアクセス トークン
- **メソッド**: `CreateAuthorizationHeaderForUserAsync()`、 `GetForUserAsync()`

#### アプリケーションのアクセス許可 (アプリ専用トークン)

ユーザーが存在せず、アプリがそれ自体として認証される場合は、アプリケーションのアクセス許可を使用します。

- **シナリオ**: デーモン アプリまたはバックグラウンド サービスが API を呼び出す。 自律エージェントアイデンティティ
- **トークンの種類**: アプリケーションのアクセス許可を持つアクセス トークン
- **メソッド**: `CreateAuthorizationHeaderForAppAsync()`、 `GetForAppAsync()`

#### OBO (代理) フロー

Web API がユーザーの ID を維持しながら別のダウンストリーム API を呼び出す必要がある場合は、OBO フローを使用します。

- **シナリオ**: Web API はユーザー トークンを受け取り、そのユーザーおよび対話型エージェントに代わって別の API を呼び出します。
- **トークンの種類**: OBO フローを使用した新しいアクセス トークン
- **メソッド**: `CreateAuthorizationHeaderForUserAsync()` Web API のコンテキストから

#### トークン バインディング (mTLS PoP)

トークン バインディングでは、アクセス トークンを X.509 証明書に暗号化して結び付けることで、セキュリティの追加レイヤーが追加されます。

- **シナリオ**: [RFC 8705](https://datatracker.ietf.org/doc/html/rfc8705) に従ってトークンが証明書に暗号化的にバインドされるセキュリティ強化
- **トークンの種類**: 証明書バインドを使用したアクセス トークン (`cnf` 要求)
- メソッド: と
- **セキュリティ**: トークンを特定の証明書にバインドすることでトークンの盗難を防ぐ

[mTLS PoP を使用したトークン バインドの詳細](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/token-binding)

### クイック スタート コードの例

次の例では、アプリケーションに適応できるエンドツーエンドのコードを使用した各アプローチを示します。

#### Microsoft Graph (Graph API に推奨)

次の例では、`GraphServiceClient`を登録し、それを使用して、サインインしているユーザーの代わりに、およびアプリ専用の呼び出しとしてMicrosoft Graphを呼び出します。

```csharp
// Installation
// dotnet add package Microsoft.Identity.Web.GraphServiceClient

// Startup configuration
using Microsoft.Identity.Web;

builder.Services.AddMicrosoftGraph();

// Usage in controller
public class HomeController : Controller
{
    private readonly GraphServiceClient _graphClient;

    public HomeController(GraphServiceClient graphClient)
    {
        _graphClient = graphClient;
    }

    public async Task<IActionResult> Profile()
    {
        // Delegated - calls on behalf of signed-in user
        var user = await _graphClient.Me.GetAsync();

        // App-only - requires app permissions
        var users = await _graphClient.Users
            .GetAsync(r => r.Options.WithAppOnly());

        return View(user);
    }
}
```

[Microsoft Graph統合の詳細については](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/microsoft-graph)

[GraphServiceClient の移行と詳細な使用方法](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/graph-service-client)

#### Azure SDK (Azure サービスに推奨)

次の例では、`MicrosoftIdentityTokenCredential` を登録し、Azure Blob Storage クライアントに渡します。

```csharp
// Installation
// dotnet add package Microsoft.Identity.Web.Azure
// dotnet add package Azure.Storage.Blobs

// Startup configuration
using Microsoft.Identity.Web;

builder.Services.AddMicrosoftIdentityAzureTokenCredential();

// Usage
public class StorageService
{
    private readonly MicrosoftIdentityTokenCredential _credential;

    public StorageService(MicrosoftIdentityTokenCredential credential)
    {
        _credential = credential;
    }

    public async Task<List<string>> ListBlobsAsync()
    {
        var blobClient = new BlobServiceClient(
            new Uri("https://myaccount.blob.core.windows.net"),
            _credential);

        var container = blobClient.GetBlobContainerClient("mycontainer");
        var blobs = new List<string>();

        await foreach (var blob in container.GetBlobsAsync())
        {
            blobs.Add(blob.Name);
        }

        return blobs;
    }
}
```

[Azure SDK統合の詳細については](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/azure-sdks)を参照してください>

#### IDownstreamApi (カスタム REST API に推奨)

次の例では、 `appsettings.json` で名前付きダウンストリーム API を構成し、委任されたトークンとアプリ専用トークンの両方で呼び出します。

```csharp
// Installation
// dotnet add package Microsoft.Identity.Web.DownstreamApi

// appsettings.json
{
  "DownstreamApis": {
    "MyApi": {
      "BaseUrl": "https://myapi.example.com",
      "Scopes": ["api://myapi/read", "api://myapi/write"]
    }
  }
}

// Startup configuration
using Microsoft.Identity.Web;

builder.Services.AddDownstreamApis(
    builder.Configuration.GetSection("DownstreamApis"));

// Usage
public class ApiService
{
    private readonly IDownstreamApi _api;

    public ApiService(IDownstreamApi api)
    {
        _api = api;
    }

    public async Task<Product> GetProductAsync(int id)
    {
        // Delegated - on behalf of user
        return await _api.GetForUserAsync<Product>(
            "MyApi",
            $"api/products/{id}"
        );
    }

    public async Task<List<Product>> GetAllProductsAsync()
    {
        // App-only - using app permissions
        return await _api.GetForAppAsync<List<Product>>(
            "MyApi",
            "api/products");
    }
}
```

[IDownstreamApi の詳細](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/custom-apis)

#### mTLS PoP を使用したトークン バインド (セキュリティ強化)

トークン バインドでは、アクセス トークンを X.509 証明書に暗号化的にバインドすることで、セキュリティが強化されます。 トークンがインターセプトされた場合でも、対応する証明書がないと使用できません。

```csharp
// Installation
// dotnet add package Microsoft.Identity.Web.DownstreamApi

// appsettings.json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "ClientCredentials": [
      {
        "SourceType": "StoreWithDistinguishedName",
        "CertificateStorePath": "CurrentUser/My",
        "CertificateDistinguishedName": "CN=YourCertificate"
      }
    ],
    "SendX5c": true
  },
  "SecureApi": {
    "BaseUrl": "https://api.contoso.com/",
    "RelativePath": "api/data",
    "ProtocolScheme": "MTLS_POP",
    "RequestAppToken": true,
    "Scopes": [ "api://your-api/.default" ]
  }
}

// Startup configuration
builder.Services.AddDownstreamApi(
    "SecureApi",
    builder.Configuration.GetSection("SecureApi"));

// Usage
public class SecureApiService
{
    private readonly IDownstreamApi _api;

    public SecureApiService(IDownstreamApi api)
    {
        _api = api;
    }

    public async Task<SecureData> GetSecureDataAsync()
    {
        // Token is bound to certificate - enhanced security
        return await _api.GetForAppAsync<SecureData>("SecureApi");
    }
}
```

**主な利点:**

- **トークン盗難防止**: 盗まれたトークンは証明書なしでは役に立ちません
- **リプレイ攻撃防止**: 異なるクライアントからトークンを再生することはできません
- **ゼロ トラストアラインメント**: クライアントとトークンの間の強力な暗号化バインディング

[トークン バインディング (mTLS PoP) の詳細を確認する](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/token-binding)

#### MicrosoftIdentityMessageHandler (HttpClient 統合用)

次の例では、すべての送信要求に承認ヘッダーが自動的に含まれるように、委任ハンドラーを `HttpClient` に追加します。 ハンドラーは起動時にスコープを登録し、個々の要求でトークン オプションをオーバーライドできます。

```csharp
// Startup configuration
using Microsoft.Identity.Web;

builder.Services.AddHttpClient("MyApiClient", client =>
{
    client.BaseAddress = new Uri("https://myapi.example.com");
})
.AddHttpMessageHandler(sp => new MicrosoftIdentityMessageHandler(
    sp.GetRequiredService<IAuthorizationHeaderProvider>(),
    new MicrosoftIdentityMessageHandlerOptions
    {
        Scopes = new[] { "api://myapi/.default" }
    }));

// Usage
public class ApiService
{
    private readonly HttpClient _httpClient;

    public ApiService(IHttpClientFactory httpClientFactory)
    {
        _httpClient = httpClientFactory.CreateClient("MyApiClient");
    }

    public async Task<Product> GetProductAsync(int id)
    {
        var request = new HttpRequestMessage(HttpMethod.Get, $"api/products/{id}")
            .WithAuthenticationOptions(options =>
            {
                options.RequestAppToken = false; // Use delegated token
                options.scopes = [ "myApi.scopes" ];
            });

        var response = await _httpClient.SendAsync(request);
        response.EnsureSuccessStatusCode();

        return await response.Content.ReadFromJsonAsync<Product>();
    }
}
```

[MicrosoftIdentityMessageHandler の詳細を確認する](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/custom-apis#use-microsoftidentitymessagehandler-for-httpclient-integration)

#### IAuthorizationHeaderProvider (最大の柔軟性)

次の例では、カスタム ヘッダーと共に任意の HTTP 要求にアタッチできるように、承認ヘッダーを直接取得します。

```csharp
// Direct usage for custom scenarios
public class CustomAuthService
{
    private readonly IAuthorizationHeaderProvider _headerProvider;

    public CustomAuthService(IAuthorizationHeaderProvider headerProvider)
    {
        _headerProvider = headerProvider;
    }

    public async Task<string> CallApiAsync()
    {
        // Get auth header (includes "Bearer " + token)
        string authHeader = await _headerProvider
            .CreateAuthorizationHeaderForUserAsync(
                scopes: new[] { "api://myapi/.default" });

        using var client = new HttpClient();
        client.DefaultRequestHeaders.Add("Authorization", authHeader);
        client.DefaultRequestHeaders.Add("X-Custom-Header", "MyValue");

        var response = await client.GetStringAsync("https://myapi.example.com/data");
        return response;
    }
}
```

[IAuthorizationHeaderProvider の詳細を確認する](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/custom-apis#use-iauthorizationheaderprovider-for-maximum-control)

### 構成パターン

Microsoft。Identity.Web では、JSON 構成とコードベースの構成の両方がサポートされています。

#### appsettings.json 構成

次の JSON は、Microsoft Entra ID資格情報と 2 つのダウンストリーム API を登録する一般的な構成を示しています。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity"
      }
    ]
  },
  "DownstreamApis": {
    "MicrosoftGraph": {
      "BaseUrl": "https://graph.microsoft.com/v1.0",
      "Scopes": ["User.Read", "Mail.Read"]
    },
    "MyApi": {
      "BaseUrl": "https://myapi.example.com",
      "Scopes": ["api://myapi/read"]
    }
  }
}
```

Note

デーモン/コンソール アプリの場合は、 `appsettings.json` プロパティを設定します。 **"出力ディレクトリにコピーする" = "新しい場合はコピー"**

[資格情報の構成の詳細](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/credentials-overview)

#### コードベースの構成

次の例に示すように、資格情報とダウンストリーム API 全体をコードで構成することもできます。

```csharp
// Explicit configuration in code
builder.Services.Configure<MicrosoftIdentityApplicationOptions>(options =>
{
    options.Instance = "https://login.microsoftonline.com/";
    options.TenantId = "your-tenant-id";
    options.ClientId = "your-client-id";
    options.ClientCredentials = new[]
    {
        CertificateDescription.FromKeyVault(
            "https://myvault.vault.azure.net",
            "MyCertificate")
    };
});

builder.Services.AddDownstreamApi("MyApi", options =>
{
    options.BaseUrl = "https://myapi.example.com";
    options.Scopes = new[] { "api://myapi/read" };
});
```

### シナリオ固有のガイド

最適な方法は、API の呼び出し元によって異なります。

#### Web アプリの統合

Web アプリは通常、サインインしているユーザーの代わりにダウンストリーム API を呼び出します。

- **プライマリ パターン**: 委任されたアクセス許可 (ユーザーに代わって)
- **トークンの取得**: サインイン中に自動的に発生します
- **特別な考慮事項**: 増分同意、同意エラーの処理

 Web Apps ガイド

#### Web API の統合

Web API は、On-Behalf-Of フローを利用して、受信したユーザートークンをダウンストリーム API 用の新しいトークンと交換します。

- **プライマリ パターン**: オンビハーフオブ (OBO) フロー
- **トークン取得**: 受信したトークンをダウンストリームトークンへ交換します。
- **特別な考慮事項**: 実行時間の長いプロセス、トークン キャッシュ、エージェント ID。

[Web API ガイドを読む](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/from-web-apis)

#### デーモン アプリの統合

デーモン アプリは、サインインしているユーザーなしで自身として認証されます。

- **プライマリ パターン**: アプリケーションのアクセス許可 (アプリのみ)
- **トークンの取得**: クライアント資格情報フロー
- **特別な考慮事項**: ユーザー コンテキストがなく、管理者の同意が必要
- **高度**: 自律エージェント、エージェント ユーザー識別子

[デーモン アプリケーション ガイドを読む](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/daemon-app)

### トークン取得のエラー処理

すべてのトークン取得メソッドは、アプリケーションで処理する必要がある例外をスローできます。 Web アプリでは、 `[AuthorizeForScope(scopes)]` 属性がユーザーの増分同意または再署名を処理します。

次の例は、一般的なトークン取得例外をキャッチして処理する方法を示しています。

```csharp
using Microsoft.Identity.Abstractions;

try
{
    var result = await _api.GetForUserAsync<Data>("MyApi", "api/data");
}
catch (MicrosoftIdentityWebChallengeUserException ex)
{
    // User needs to sign in or consent to additional scopes
    // In web apps, this triggers a redirect to Microsoft Entra ID
    throw;
}
catch (HttpRequestException ex)
{
    // Downstream API returned error
    _logger.LogError(ex, "API call failed");
}
```

#### 一般的なエラー シナリオ

次の表に、最も一般的な例外とその解決方法を示します。

| 例外 | 説明 | ソリューション |
| --- | --- | --- |
| `MicrosoftIdentityWebChallengeUserException` | ユーザーの同意が必要 | 同意のためにMicrosoft Entra IDにリダイレクトします。 AuthorizeForScopes 属性または ConsentHandler クラスを使用する |
| `MsalUiRequiredException` | 対話型認証が必要 | チャレンジを含むWebアプリで処理を行う |
| `MsalServiceException` | Microsoft Entra ID サービス エラー | 構成を確認し、再試行する |
| `HttpRequestException` | ダウンストリーム API エラー | API 固有のエラーを処理する |

### 必要な NuGet パッケージ

シナリオに一致するパッケージを選択します。 次の表に、各パッケージとその使用方法を示します。

| パッケージ | Purpose | いつ使用するか |
| --- | --- | --- |
| **Microsoft.Identity.Web.TokenAcquisition** | トークン取得サービス | コア パッケージ |
| **Microsoft.Identity.Web.DownstreamApi** | IDownstreamApi の抽象化 | REST API の呼び出し |
| **Microsoft.Identity.Web.GraphServiceClient** | Microsoft Graph統合 | Microsoft Graphの呼び出し ([migration guide](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/graph-service-client)) |
| **Microsoft。Identity.Web。Azure** | Azure SDK統合 | Azure サービスの呼び出し |
| **Microsoft。Identity.Web** | ASP.NET Core Web アプリと Web API | ASP.NET Core |
| **Microsoft。Identity.Web.OWIN** | ASP.NET OWIN Web アプリと Web API | OWIN |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/call-downstream-apis/token-binding"} -->
## mTLS Proof-of-Possession (mTLS PoP) を使用したトークン バインディング

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/token-binding
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Webで、mTLS Proof-of-Possession (PoP) トークン バインディングを構成して、アクセス トークンを証明書にバインドし、トークンの盗難を防ぎます。

Note

この機能は現在プライベート プレビュー段階であるため、すべてのクライアントが mTLS PoP 証明書を取得できるわけではありません。

証明書トークン バインド (mTLS PoP - 相互 TLS 所有証明とも呼ばれます) は、アクセス トークンを特定の X.509 証明書に暗号でバインドする高度なセキュリティ機能です。 [RFC 8705](https://datatracker.ietf.org/doc/html/rfc8705) では、このバインディングについて説明します。 このバインディングにより、トークンが傍受された場合でも、攻撃者は対応する秘密キーを所有せずにトークンを使用できなくなります。

#### トークン バインドのしくみを理解する

次の手順では、取得から検証までのトークン バインド フローについて説明します。

1. **トークン取得**: トークン バインドが有効になっているアクセス トークンを要求する場合、Microsoft Identity Web はトークン要求に証明書の拇印を含めます
2. **トークン バインド**: 承認サーバーは、発行されたトークンに証明書の SHA-256 拇印 (`cnf`) を含む`x5t#S256` (確認) 要求を埋め込みます。
3. **API 呼び出し**: クライアントは、ダウンストリーム API を呼び出すときにバインドされたトークンと証明書の両方を提示します
4. **検証**: API は、提示された証明書がトークンの `cnf` 要求の証明書参照と一致することを検証します

```mermaid
sequenceDiagram
    participant Client
    participant EntraID as Microsoft Entra ID
    participant API

    Client->>EntraID: Token request with certificate thumbprint
    EntraID->>Client: Token with cnf claim (bound to certificate)
    Client->>API: MTLS_POP token + Client certificate
    API->>API: Validate token and certificate binding
    API->>Client: Protected resource
```

#### セキュリティ上の利点を確認する

トークン バインディングには、アプリケーションをセキュリティで保護するための次の利点があります。

- **トークン盗難防止**: 盗まれたトークンは、対応する証明書がないと役に立ちません
- **リプレイ攻撃防止**: トークンは異なるクライアントからリプレイできません
- **拡張認証**: "持っているもの" (証明書) と従来の OAuth2 フローを組み合わせたもの
- **ゼロ トラスト アーキテクチャ**: 資格情報を特定のデバイスにバインドすることで、zero trust原則に合わせて調整します

### トークン バインドを構成する

mTLS PoP トークン バインディングを有効にするために、クライアント アプリケーションと API サーバーの両方を設定します。

#### クライアント アプリケーションを構成する

トークン バインディング用にクライアント アプリケーションを構成するには、次の手順を実行します。

##### 1. Microsoft Entra ID設定を構成する

`appsettings.json`で、証明書を含むMicrosoft Entra設定を構成します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "ClientCredentials": [
      {
        "SourceType": "StoreWithDistinguishedName",
        "CertificateStorePath": "CurrentUser/My",
        "CertificateDistinguishedName": "CN=YourCertificate"
      }
    ],
    "SendX5c": true
  }
}
```

##### 2.トークン バインディングを使用してダウンストリーム API を構成する

`MTLS_POP` プロトコル スキームを使用してダウンストリーム API セクションを構成します。

```json
{
  "DownstreamApi": {
    "BaseUrl": "https://api.contoso.com/",
    "RelativePath": "api/data",
    "ProtocolScheme": "MTLS_POP",
    "RequestAppToken": true,
    "Scopes": [ "api://your-api-scope/.default" ]
  }
}
```

**重要な構成プロパティ:**

- `ProtocolScheme`: トークン バインディングを有効にするには、 `"MTLS_POP"` に設定する必要があります
- `RequestAppToken`: `true` する必要があります (トークン バインドは現在、アプリケーション トークンのみをサポートしています)
- `Scopes`: ダウンストリーム API 呼び出しに必要な API スコープ

##### 3. サービスの登録

ダウンストリーム API サービスをアプリケーションのスタートアップ コードに登録します。 次の例は、コンソール アプリと ASP.NET Coreの両方の方法を示しています。

```csharp
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// Option 1: Using TokenAcquirerFactory (for console apps, background services)
var tokenAcquirerFactory = TokenAcquirerFactory.GetDefaultInstance();

tokenAcquirerFactory.Services.AddDownstreamApi(
    "DownstreamApi",
    tokenAcquirerFactory.Configuration.GetSection("DownstreamApi"));

var serviceProvider = tokenAcquirerFactory.Build();

// Option 2: Using ASP.NET Core DI (for web apps, web APIs)
builder.Services.AddAuthentication()
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"));

builder.Services.AddDownstreamApi(
    "DownstreamApi",
    builder.Configuration.GetSection("DownstreamApi"));
```

#### API サーバーを構成する

ダウンストリーム API は、トークンと証明書バインドの両方を検証する必要があります。 完全な例を次に示します。

##### 1. 認証ハンドラーを登録する

```csharp
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// Add standard JWT Bearer authentication
builder.Services.AddMicrosoftIdentityWebApiAuthentication(builder.Configuration);

// Add custom MTLS_POP authentication handler
builder.Services.AddAuthentication()
    .AddScheme<AuthenticationSchemeOptions, MtlsPopAuthenticationHandler>(
        "MTLS_POP",
        options => { });

var app = builder.Build();

app.UseAuthentication();
app.UseAuthorization();

app.MapControllers();
app.Run();
```

##### 2. mTLS PoP 認証ハンドラーを実装する

```csharp
using System.Security.Claims;
using System.Security.Cryptography;
using System.Security.Cryptography.X509Certificates;
using System.Text.Encodings.Web;
using System.Text.Json;
using Microsoft.AspNetCore.Authentication;
using Microsoft.Extensions.Options;
using Microsoft.IdentityModel.JsonWebTokens;
using Microsoft.IdentityModel.Tokens;

public class MtlsPopAuthenticationHandler : AuthenticationHandler<AuthenticationSchemeOptions>
{
    public const string ProtocolScheme = "MTLS_POP";

    public MtlsPopAuthenticationHandler(
        IOptionsMonitor<AuthenticationSchemeOptions> options,
        ILoggerFactory logger,
        UrlEncoder encoder)
        : base(options, logger, encoder)
    {
    }

    protected override async Task<AuthenticateResult> HandleAuthenticateAsync()
    {
        // 1. Extract the MTLS_POP authorization header
        var authHeader = Request.Headers.Authorization.FirstOrDefault();
        if (string.IsNullOrEmpty(authHeader) ||
            !authHeader.StartsWith($"{ProtocolScheme} ", StringComparison.OrdinalIgnoreCase))
        {
            return AuthenticateResult.NoResult();
        }

        var authToken = authHeader.Substring($"{ProtocolScheme} ".Length).Trim();

        try
        {
            // 2. Parse the JWT token
            var handler = new JsonWebTokenHandler();
            var token = handler.ReadJsonWebToken(authToken);

            // 3. Extract the 'cnf' claim
            var cnfClaim = token.Claims.FirstOrDefault(c => c.Type == "cnf");
            if (cnfClaim == null)
            {
                return AuthenticateResult.Fail("Missing 'cnf' claim in MTLS_POP token");
            }

            // 4. Extract certificate thumbprint from cnf claim
            var cnfJson = JsonDocument.Parse(cnfClaim.Value);
            if (!cnfJson.RootElement.TryGetProperty("x5t#S256", out var x5tS256Element))
            {
                return AuthenticateResult.Fail("Missing 'x5t#S256' in cnf claim");
            }

            var expectedThumbprint = x5tS256Element.GetString();

            // 5. Get client certificate from TLS connection
            var clientCert = Context.Connection.ClientCertificate;
            if (clientCert != null)
            {
                var actualThumbprint = GetCertificateThumbprint(clientCert);

                // 6. Validate certificate binding
                if (!string.Equals(actualThumbprint, expectedThumbprint,
                    StringComparison.OrdinalIgnoreCase))
                {
                    return AuthenticateResult.Fail(
                        "Certificate thumbprint mismatch with cnf claim");
                }
            }

            // 7. Create claims principal
            var claims = token.Claims.Select(c => new Claim(c.Type, c.Value)).ToList();
            var identity = new ClaimsIdentity(claims, ProtocolScheme);
            var principal = new ClaimsPrincipal(identity);
            var ticket = new AuthenticationTicket(principal, ProtocolScheme);

            return AuthenticateResult.Success(ticket);
        }
        catch (Exception ex)
        {
            Logger.LogError(ex, "Error validating mTLS PoP token");
            return AuthenticateResult.Fail($"Validation error: {ex.Message}");
        }
    }

    private static string GetCertificateThumbprint(X509Certificate2 certificate)
    {
        using var sha256 = SHA256.Create();
        var hash = sha256.ComputeHash(certificate.RawData);
        return Base64UrlEncoder.Encode(hash);
    }
}
```

### アプリケーションでトークン バインディングを使用する

次の例では、mTLS PoP トークン バインドをさまざまなアプリケーションの種類に統合する方法を示します。

#### コンソールまたはデーモン アプリケーションから API を呼び出す

次の例は、mTLS PoP トークン バインディングを使用してダウンストリーム API を呼び出すコンソールまたはデーモン アプリケーションを示しています。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;

public class Program
{
    public static async Task Main(string[] args)
    {
        // Create and configure token acquirer
        var tokenAcquirerFactory = TokenAcquirerFactory.GetDefaultInstance();

        tokenAcquirerFactory.Services.AddDownstreamApi(
            "SecureApi",
            tokenAcquirerFactory.Configuration.GetSection("SecureApi"));

        var serviceProvider = tokenAcquirerFactory.Build();

        // Get IDownstreamApi instance
        var downstreamApi = serviceProvider.GetRequiredService<IDownstreamApi>();

        // Call API with mTLS PoP token
        var response = await downstreamApi.GetForAppAsync<ApiResponse>("SecureApi");

        Console.WriteLine($"Result: {response?.Data}");
    }
}

public class ApiResponse
{
    public string? Data { get; set; }
}
```

#### ASP.NET Core Web アプリケーションから API を呼び出す

次の例は、mTLS PoP トークン バインディングを使用してダウンストリーム API を呼び出すコントローラーを示しています。

```csharp
using Microsoft.AspNetCore.Mvc;
using Microsoft.Identity.Abstractions;

[ApiController]
[Route("api/[controller]")]
public class DataController : ControllerBase
{
    private readonly IDownstreamApi _downstreamApi;
    private readonly ILogger<DataController> _logger;

    public DataController(
        IDownstreamApi downstreamApi,
        ILogger<DataController> logger)
    {
        _downstreamApi = downstreamApi;
        _logger = logger;
    }

    [HttpGet]
    public async Task<IActionResult> GetSecureData()
    {
        try
        {
            // Call downstream API with mTLS PoP token binding
            var data = await _downstreamApi.GetForAppAsync<SecureData>(
                "SecureApi");

            return Ok(data);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Failed to retrieve secure data");
            return StatusCode(500, "Failed to retrieve data");
        }
    }
}

public class SecureData
{
    public string? Id { get; set; }
    public string? Value { get; set; }
}
```

#### プログラムで DownstreamApiOptions を構成する

次の例では、構成ファイルの代わりに mTLS PoP オプションをコードで直接設定します。

```csharp
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;

public class SecureApiService
{
    private readonly IDownstreamApi _downstreamApi;

    public SecureApiService(IDownstreamApi downstreamApi)
    {
        _downstreamApi = downstreamApi;
    }

    public async Task<T?> CallSecureApiAsync<T>(string endpoint) where T : class
    {
        return await _downstreamApi.GetForAppAsync<T>(
            serviceName: null,
            downstreamApiOptionsOverride: options =>
            {
                options.BaseUrl = "https://api.secure.com";
                options.RelativePath = endpoint;
                options.ProtocolScheme = "MTLS_POP";
                options.RequestAppToken = true;
                options.Scopes = new[] { "api://secure-api/.default" };
            });
    }
}
```

#### トークン バインディングで MicrosoftIdentityMessageHandler を使用する

`MicrosoftIdentityMessageHandler` では、 `AddMicrosoftIdentityMessageHandler` 拡張メソッドを介した mTLS PoP トークン バインドがサポートされています。 `ProtocolScheme`が `"MTLS_POP"` に設定されている場合、ハンドラーはバインドされたトークンを自動的に取得し、mTLS で構成された HTTP クライアントを介して要求を送信します。

##### インライン オプションを構成する

次の例では、インライン mTLS PoP 構成で HTTP クライアントを登録し、サービスでの使用状況を示します。

```csharp
// Program.cs
services.AddHttpClient("MtlsPopClient", client =>
{
    client.BaseAddress = new Uri("https://api.contoso.com");
})
.AddMicrosoftIdentityMessageHandler(options =>
{
    options.Scopes.Add("api://contoso/.default");
    options.ProtocolScheme = "MTLS_POP";
    options.RequestAppToken = true;
});

// Usage in a service
public class SecureApiService
{
    private readonly HttpClient _httpClient;

    public SecureApiService(IHttpClientFactory factory)
    {
        _httpClient = factory.CreateClient("MtlsPopClient");
    }

    public async Task<string> GetSecureDataAsync()
    {
        // Authentication and mTLS certificate binding are automatic
        var response = await _httpClient.GetAsync("/api/secure-data");
        response.EnsureSuccessStatusCode();
        return await response.Content.ReadAsStringAsync();
    }
}
```

##### appsettings.json から構成を読み込む

構成ファイルからトークン バインド設定を読み込むこともできます。

**appsettings.json:**

```json
{
  "DownstreamApis": {
    "SecureApi": {
      "Scopes": ["api://secure-api/.default"],
      "ProtocolScheme": "MTLS_POP",
      "RequestAppToken": true
    }
  }
}
```

**Program.cs**: 次のコードは、構成セクションを使用して HTTP クライアントを登録します。

```csharp
services.AddHttpClient("SecureApiClient", client =>
{
    client.BaseAddress = new Uri("https://secure-api.example.com");
})
.AddMicrosoftIdentityMessageHandler(
    configuration.GetSection("DownstreamApis:SecureApi"),
    "SecureApi");
```

##### 要求ごとのトークン バインドを適用する

要求ごとのオプションは、一部の要求でトークン バインドが必要であり、それ以外の要求では使用されない場合に使用します。

```csharp
services.AddHttpClient("FlexibleClient")
    .AddMicrosoftIdentityMessageHandler();

// In a service:
public async Task<string> CallWithTokenBindingAsync()
{
    var request = new HttpRequestMessage(HttpMethod.Get, "https://api.contoso.com/secure")
        .WithAuthenticationOptions(options =>
        {
            options.Scopes.Add("api://contoso/.default");
            options.ProtocolScheme = "MTLS_POP";
            options.RequestAppToken = true;
        });

    var response = await _httpClient.SendAsync(request);
    response.EnsureSuccessStatusCode();
    return await response.Content.ReadAsStringAsync();
}
```

`MicrosoftIdentityMessageHandler`の詳細については、[カスタム API のドキュメントを参照してください](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/custom-apis#use-microsoftidentitymessagehandler-for-httpclient-integration)。

#### 承認ヘッダー プロバイダーを使用してカスタム HttpClient を作成する

HTTP 要求をより詳細に制御する必要があるシナリオでは、このアプローチを使用します。 次の例では、バインドされた承認ヘッダーを取得し、mTLS で構成された HTTP クライアントを作成します。

```csharp
using Microsoft.Identity.Abstractions;
using System.Net.Http.Headers;

public class CustomApiClient
{
    private readonly IAuthorizationHeaderProvider _authProvider;
    private readonly IHttpClientFactory _httpClientFactory;

    public CustomApiClient(
        IAuthorizationHeaderProvider authProvider,
        IHttpClientFactory httpClientFactory)
    {
        _authProvider = authProvider;
        _httpClientFactory = httpClientFactory;
    }

    public async Task<string> CallApiWithCustomLogicAsync()
    {
        // Create downstream API options for mTLS PoP
        var apiOptions = new DownstreamApiOptions
        {
            BaseUrl = "https://api.contoso.com",
            ProtocolScheme = "MTLS_POP",
            RequestAppToken = true,
            Scopes = new[] { "api://contoso/.default" }
        };

        // Get authorization header with binding certificate info
        var authResult = await (_authProvider as IBoundAuthorizationHeaderProvider)
            ?.CreateBoundAuthorizationHeaderAsync(apiOptions)!;

        if (authResult.IsSuccess)
        {
            // Create HTTP client with certificate binding
            var httpClient = authResult.Value.BindingCertificate != null
                ? CreateMtlsHttpClient(authResult.Value.BindingCertificate)
                : _httpClientFactory.CreateClient();

            // Set authorization header
            httpClient.DefaultRequestHeaders.Authorization =
                AuthenticationHeaderValue.Parse(authResult.Value.AuthorizationHeaderValue);

            // Make API call
            var response = await httpClient.GetAsync(
                $"{apiOptions.BaseUrl}/api/endpoint");

            return await response.Content.ReadAsStringAsync();
        }

        throw new InvalidOperationException("Failed to acquire token");
    }

    private HttpClient CreateMtlsHttpClient(X509Certificate2 certificate)
    {
        var handler = new HttpClientHandler();
        handler.ClientCertificates.Add(certificate);
        return new HttpClient(handler);
    }
}
```

### トークン構造を調べる

次の例は、標準トークンとバインドトークンの違いを示しています。

#### 標準の OAuth2 トークンを比較する

標準の OAuth2 トークンには、証明書のバインド情報が含まれていません。

```json
{
  "aud": "api://your-api",
  "iss": "https://login.microsoftonline.com/tenant-id/",
  "iat": 1234567890,
  "exp": 1234571490,
  "appid": "client-id",
  "tid": "tenant-id"
}
```

#### バインドを使用して mTLS PoP トークンを確認する

mTLS PoP トークンには、トークンを特定の証明書にバインドする `cnf` 要求が含まれます。

```json
{
  "aud": "api://your-api",
  "iss": "https://login.microsoftonline.com/tenant-id/",
  "iat": 1234567890,
  "exp": 1234571490,
  "appid": "client-id",
  "tid": "tenant-id",
  "cnf": {
    "x5t#S256": "buc7x2HxS_hPnVJb9J5mwPr6jCw8Y_2LHDz-gp_-6KM"
  }
}
```

`cnf` (確認) 要求には、Base64Url でエンコードされた証明書の SHA-256 拇印が含まれています。

### 現在の制限事項を理解する

mTLS PoP トークン バインドを実装する前に、次の制約を確認してください。

#### アプリケーション トークンのみをサポートする

トークン バインディングでは現在、 **アプリケーション (アプリ専用) トークンのみがサポートされています**。 委任された (ユーザー) トークンはサポートされていません。

#### プロトコル スキームを設定する

トークン バインディングを有効にするには、 `ProtocolScheme` プロパティを明示的に `"MTLS_POP"` に設定する必要があります。 設定されていない場合は、標準ベアラー認証が使用されます。

#### 証明書の要件を満たす

- 証明書は、`ClientCredentials`を`SendX5c`に設定して`true`で構成する必要があります。
- トークンの取得時に証明書にアクセスできる必要があります

### 一般的な問題のトラブルシューティング

トークン バインディングの問題を診断して解決するには、次のガイダンスを使用します。

#### 一般的な問題を解決

##### 1. "トークンに 'cnf' 要求がありません"

**原因**: トークン バインディングが正しく構成されていないか、トークンが標準ベアラー トークンです。

**解決策**: `ProtocolScheme` が `"MTLS_POP"` に設定され、 `RequestAppToken` が `true`されていることを確認します。

```json
{
  "DownstreamApi": {
    "ProtocolScheme": "MTLS_POP",  // ensure this is set
    "RequestAppToken": true
  }
}
```

##### 2. "証明書の拇印の不一致"

**原因**: API に提示される証明書が、トークンの取得に使用される証明書と一致しません。

**解決策**:

- トークンの取得と API 呼び出しの両方に同じ証明書が使用されていることを確認する
- で証明書の読み込み構成を確認する `ClientCredentials`
- 証明書の有効期限が切れていないか、更新されていないことを確認する

##### 3. "トークン バインドに必要な証明書が見つかりません"

**Cause**: Microsoft Entra設定で証明書が構成されていない。

**解決策**: `ClientCredentials` 構成に証明書を追加し、 `SendX5c` を `true` に設定します。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "StoreWithDistinguishedName",
        "CertificateStorePath": "CurrentUser/My",
        "CertificateDistinguishedName": "CN=YourCertificate"
      }
    ],
    "SendX5c": true  // required for token binding
  }
}
```

##### 4. "トークン バインディングには、有効なアプリ トークンの取得が必要です"

**原因**: `RequestAppToken` が `true` に設定されていません。

**解決策**: `RequestAppToken` をオプションで `true` に設定します。

```csharp
var options = new DownstreamApiOptions
{
    ProtocolScheme = "MTLS_POP",
    RequestAppToken = true,  // must be true
};
```

#### デバッグトークンのバインディング

トークン バインディングの問題を調査するには、次の手法を使用します。

##### 詳細なログ記録を有効にする

Microsoft.Identity.Webのデバッグレベルのログを有効にするために、次の構成を追加します。

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.Identity.Web": "Debug"
    }
  }
}
```

##### トークン要求を検査する

トークン内のすべての要求を一覧表示し、 `cnf` 要求を確認するには、次のコードを使用します。

```csharp
var handler = new JsonWebTokenHandler();
var token = handler.ReadJsonWebToken(tokenString);

foreach (var claim in token.Claims)
{
    Console.WriteLine($"{claim.Type}: {claim.Value}");
}

// Look for 'cnf' claim with x5t#S256
var cnfClaim = token.Claims.FirstOrDefault(c => c.Type == "cnf");
```

##### 証明書の拇印を確認する

次のコードを使用して、比較のために証明書の SHA-256 拇印を計算して表示します。

```csharp
using System.Security.Cryptography;
using System.Security.Cryptography.X509Certificates;
using Microsoft.IdentityModel.Tokens;

var cert = new X509Certificate2("path/to/cert.pfx", "password");
using var sha256 = SHA256.Create();
var hash = sha256.ComputeHash(cert.RawData);
var thumbprint = Base64UrlEncoder.Encode(hash);
Console.WriteLine($"Certificate thumbprint: {thumbprint}");
```

### セキュリティ ガイドラインに従う

トークン バインディングを実装する場合は、次のセキュリティ プラクティスを適用します。

#### 証明書を安全に管理する

- **安全にストアする**: Azure Key Vaultまたはセキュリティで保護された証明書ストアを使用する
- **定期的にローテーション**する: 証明書のローテーション 手順を実装する
- **有効期限の監視**: 証明書の有効期限のアラートを設定する
- **アクセスの制限**: 証明書の秘密キーにアクセスできるユーザーを制限する

#### セキュリティで保護されたネットワーク接続

- **TLS 1.2 以降が必要**: すべての接続で最新の TLS バージョンが使用されていることを確認する
- **証明書の検証**: サーバーに適切な証明書検証を実装する
- **強力な暗号を使用する**: セキュリティで保護された暗号スイートを構成する

#### トークンを安全に処理する

- **有効期間が短い**: 有効期間の短いトークンを使用する (推奨: 1 時間)
- **適切なストレージ**: トークンのログ記録や公開を行わない
- **十分に検証**する: すべての要求、有効期限、バインドを確認する

### ベスト プラクティスに従う

mTLS PoP トークン バインディングをデプロイするときは、次の推奨事項に留意してください。

1. **常に HTTPS を使用**する: mTLS PoP には安全なトランスポートが必要
2. **TPM など、ハードウェアに秘密キーマテリアルを格納する証明書を使用**する: 保護を強化するためにソフトウェア セキュリティ経由でハードウェアを使用する
3. **適切なエラー処理を実装**する: 証明書とトークンのエラーを適切に処理する
4. **証明書の有効期限を監視**する: 証明書の更新を自動化する
5. **環境ごとに個別の証明書を使用**する: 開発、ステージング、運用の証明書
6. **ログ セキュリティ イベント**: トークン バインドエラーと証明書の不一致を追跡する
7. **証明書のローテーションをテスト**する: アプリケーションが証明書の更新を処理することを確認する
8. **構成を文書化**する: 証明書の要件に関する明確なドキュメントを保持する
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/frameworks/aspire"} -->
## .NET Aspire アプリMicrosoft Entra ID認証を追加する

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/aspire
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Webを使用して、Microsoft Entra IDの認証と承認を通じて.NET Aspire分散型アプリケーションをセキュアにする方法を学びましょう。

このガイドでは、**.NET Aspire** **Microsoft Entra ID** 認証と承認を使用して分散アプリケーションをセキュリティで保護する方法について説明します。 以下が対象です。

1. **Blazor Server フロントエンド** (`MyService.Web`): OpenID Connect とトークン取得を使用したユーザー サインイン
2. **Protected API バックエンド** (`MyService.ApiService`): Microsoft.Identity.Web を使用した JWT 検証
3. **エンド ツー エンド フロー**: Blazor がアクセス トークンを取得し、「Aspire」サービス探索を用いて保護された API を呼び出す

このガイドでは、次のコマンドを使用して作成されたアスパイア プロジェクトを使い始めたものとします。

```sh
aspire new aspire-starter --name MyService
```

### 前提条件

- **.NET 9 SDK** 以降
- .NET Aspire CLI - Install Aspire CLI
- **Microsoft Entra テナント** — セットアップについては、Microsoft Entra ID のアプリの登録に関するページを参照してください

ヒント

Aspireを初めて使用しますか? [.NET Aspireの概要](https://learn.microsoft.com/ja-jp/dotnet/aspire/get-started/aspire-overview)を参照してください。

### 2 フェーズ ワークフローを理解する

このガイドは、2 段階のアプローチに従います。

| Phase | 何が起きるか | 結果 |
| --- | --- | --- |
| **フェーズ 1** | プレースホルダー値を使用して認証コードを追加する | アプリがビルドされるが、実行できない |
| **フェーズ 2** | Microsoft Entraアプリの登録をプロビジョニングする | 実際の認証を使用してアプリを実行する |

### Microsoft Entra IDにアプリを登録する

アプリでユーザーを認証するには、Microsoft Entraに 2 つのアプリ登録が必要です。

| アプリの登録 | Purpose | キー構成 |
| --- | --- | --- |
| **API** (`MyService.ApiService`) | 受信トークンを検証します | アプリ ID URI、 `access_as_user` スコープ |
| **Web アプリ** (`MyService.Web`) | ユーザーのサインイン、トークンの取得 | リダイレクト URI、クライアント シークレット、API のアクセス許可 |

アプリの登録が既に構成されている場合は、 `appsettings.json`に次の値が必要です。

- **TenantId** — Microsoft Entra テナント ID
- **API ClientId** — API アプリ登録のアプリケーション (クライアント) ID
- **API アプリ ID URI** — 通常は `api://<api-client-id>` ( `Audiences` と `Scopes`で使用)
- **Web App ClientId** — Web アプリ登録のアプリケーション (クライアント) ID
- **クライアント シークレット** (または証明書) - Web アプリの資格情報 (appsettings.jsonではなく、ユーザー シークレットに格納)
- **スコープ** - Web アプリが要求するスコープ (たとえば、 `api://<api-client-id>/.default` や `api://<api-client-id>/access_as_user`

#### 手順 1: API を登録する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)&gt;**Identity**&gt;**Applications**&gt;**アプリの登録** に移動します。
2. **[新規登録]**を選択します。
    - **名前:**`MyService.ApiService`
    - **サポートされているアカウントの種類:** この組織ディレクトリ内のアカウントのみ (シングル テナント)
    - **登録** を選択します。
3. [**API の公開]** に移動します&gt;アプリケーション ID URI の横に**追加**します。
    - 既定値 (`api://<client-id>`) をそのまま使用するか、カスタマイズします。
    - [ **スコープの追加] を**選択します。
        - **スコープ名:**`access_as_user`
        - **同意できるユーザー:** 管理者とユーザー
        - **管理者の同意の表示名:** MyService API にアクセスする
        - **管理者の同意の説明:** サインインしているユーザーの代わりに、アプリが MyService API にアクセスできるようにします。
        - **[スコープの追加]** を選択します。
4. **アプリケーション (クライアント) ID を**コピーします。これは、両方の`appsettings.json` ファイルに必要です。

詳細については、「 [クイック スタート: Web API を公開するようにアプリを構成する」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-expose-web-apis)参照してください。

#### 手順 2: Web アプリを登録する

1. **アプリの登録**&gt;**New registration**に移動します。
    - **名前:**`MyService.Web`
    - **サポートされているアカウントの種類:** この組織のディレクトリ内のアカウントのみ
    - **リダイレクト URI:** **[Web**] を選択し、アプリの URL + を入力します`/signin-oidc`
        - ローカル開発の場合: `https://localhost:7001/signin-oidc` (実際のポートの `launchSettings.json` を確認してください)
    - **登録** を選択します。
2. **[認証**&gt;**追加 URI** に移動して、(`launchSettings.json` から) すべての開発 URL を追加します。
3. **[証明書とシークレット**&gt;**クライアント シークレット**&gt;**新しいクライアント シークレット**] に移動します。
    - 説明と有効期限を追加します。
    - シークレットの値をすぐにコピーします。再び表示されることはありません。
4. **API のアクセス許可**に移動します&gt;**アクセス許可の追加**&gt;**マイ API。**
    - `MyService.ApiService` を選択します。
    - [アクセス許可 `access_as_user`&gt;**追加]** を選択します。
    - [ **テナント] の [管理者の同意を付与]** を選択します (または、最初の使用時にユーザーにプロンプトが表示されます)。
5. Web アプリのの`appsettings.json`コピーします。

注

一部の組織では、クライアント シークレットが許可されていません。 別の方法については、「 [証明書の資格情報](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificates) 」または [「証明書なしの認証」](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificateless)を参照してください。

詳細については、「 [クイック スタート: アプリケーションを登録する」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)参照してください。

#### 手順 3: 構成を更新する

アプリの登録を作成した後、 `appsettings.json` ファイルを更新します。

**API (`MyService.ApiService/appsettings.json`):**

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "YOUR_TENANT_ID",
    "ClientId": "YOUR_API_CLIENT_ID",
    "Audiences": ["api://YOUR_API_CLIENT_ID"]
  }
}
```

**Web アプリ (`MyService.Web/appsettings.json`):**

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "YOUR_TENANT_ID",
    "ClientId": "YOUR_WEB_CLIENT_ID",
    "CallbackPath": "/signin-oidc",
    "ClientCredentials": [
      { "SourceType": "ClientSecret" }
    ]
  },
  "WeatherApi": {
    "Scopes": ["api://YOUR_API_CLIENT_ID/.default"]
  }
}
```

**シークレットを安全に格納します。**

```powershell
cd MyService.Web
dotnet user-secrets set "AzureAd:ClientCredentials:0:ClientSecret" "YOUR_SECRET_VALUE"
```

| 価値 | 検索する場所 |
| --- | --- |
| `TenantId` | Microsoft Entra 管理センター &gt; の概要 &gt; テナント ID |
| `API ClientId` | アプリの登録 &gt; MyService.ApiService &gt; アプリケーション (クライアント) ID |
| `Web ClientId` | アプリの登録 &gt; MyService.Web &gt; アプリケーション（クライアント）ID |
| `Client Secret` | 手順 2 で作成 (作成時に直ちにコピー) |

注

アスパイア スターター テンプレートは、`WeatherApiClient` プロジェクトに`MyService.Web` クラスを自動的に作成します。 この型指定された HttpClient は、保護された API の呼び出しを示すために、このガイド全体で使用されます。 このクラスは自分で作成する必要はありません。これはテンプレートの一部です。

### すばやく開始する

このセクションでは、認証を追加するための要約されたリファレンスを示します。 詳細なチュートリアルについては、 パート 1 と パート 2 を参照してください。

#### API (`MyService.ApiService`)

Microsoft.Identity.Web NuGet パッケージをインストールします。

```powershell
dotnet add package Microsoft.Identity.Web
```

Microsoft Entra構成を `appsettings.json` に追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "<tenant-id>",
    "ClientId": "<api-client-id>",
    "Audiences": ["api://<api-client-id>"]
  }
}
```

`Program.cs`で認証と承認を登録します。

```csharp
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"));
builder.Services.AddAuthorization();
// ...
app.UseAuthentication();
app.UseAuthorization();
// ...
app.MapGet("/weatherforecast", () => { /* ... */ }).RequireAuthorization();
```

#### Web アプリ (`MyService.Web`)

Microsoft.Identity.Web NuGet パッケージをインストールします。

```powershell
dotnet add package Microsoft.Identity.Web
```

Microsoft Entra構成を `appsettings.json` に追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "<tenant-id>",
    "ClientId": "<web-client-id>",
    "CallbackPath": "/signin-oidc",
    "ClientCredentials": [{ "SourceType": "ClientSecret" }]
  },
  "WeatherApi": { "Scopes": ["api://<api-client-id>/.default"] }
}
```

`Program.cs`で認証、トークン取得、およびダウンストリーム API クライアントを構成します。

```csharp
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

builder.Services.AddCascadingAuthenticationState();
builder.Services.AddScoped<BlazorAuthenticationChallengeHandler>();

builder.Services.AddHttpClient<WeatherApiClient>(client =>
    client.BaseAddress = new("https+http://apiservice"))
    .AddMicrosoftIdentityMessageHandler(builder.Configuration.GetSection("WeatherApi"));
// ...
app.UseAuthentication();
app.UseAuthorization();
app.MapGroup("/authentication").MapLoginAndLogout();
```

`MicrosoftIdentityMessageHandler`はトークンを自動的に取得してアタッチし、同意と条件付きアクセスのチャレンジ`BlazorAuthenticationChallengeHandler`処理します。

Important

ログイン ボタンの `UserInfo.razor` を作成することを忘れないでください。 詳細については、「 Blazor UI コンポーネントの追加 」を参照してください。

注

`BlazorAuthenticationChallengeHandler`および`LoginLogoutEndpointRouteBuilderExtensions`はMicrosoft.Identity.Web (v3.3.0以降)で提供されます。 ファイルのコピーは必要ありません。

### 変更するファイルを識別する

次の表に、各プロジェクトで変更するファイルの一覧を示します。

| プロジェクト | File | Changes |
| --- | --- | --- |
| **ApiService** | `Program.cs` | JWT Bearer 認証、承認ミドルウェア |
|  | `appsettings.json` | Microsoft Entra構成 |
|  | `.csproj` | `Microsoft.Identity.Web`を追加する |
| **ウェブ** | `Program.cs` | OIDC 認証、トークンの取得、BlazorAuthenticationChallengeHandler |
|  | `appsettings.json` | Microsoft Entra構成、ダウンストリーム API スコープ |
|  | `.csproj` | `Microsoft.Identity.Web` の追加 (v3.3.0 以降) |
|  | `Components/UserInfo.razor` | ログイン ボタン UI (新しいファイル) |
|  | `Components/Layout/MainLayout.razor` | UserInfo コンポーネントを含める |
|  | `Components/Routes.razor` | 保護されたページ用のAuthorizeRouteView |
|  | API を呼び出すページ | ChallengeHandler で試す/キャッチする |

### 認証フローを理解する

次の図は、Blazor フロントエンド、Microsoft Entra、保護された API の相互作用を示しています。

```mermaid
flowchart LR
  A[User Browser] -->|1 Login OIDC| B[Blazor Server<br/>MyService.Web]
  B -->|2 Redirect| C[Microsoft Entra ID]
  C -->|3 auth code| B
  B -->|4 exchange auth code| C
  C -->|5 tokens| B
  B -->|6 cookie + session| A
  B -->|7 HTTP + Bearer token| D[ASP.NET API<br/>MyService.ApiService<br/>Microsoft.Identity.Web]
  D -->|8 Validate JWT| C
  D -->|9 Weather data| B
```

1. **ユーザーが Blazor アプリにアクセス** →認証されていない→に [ログイン] ボタンが表示されます。
2. **ユーザーはログインを選択** → `/authentication/login`にリダイレクトします → OIDC チャレンジ → Microsoft Entra.
3. **ユーザーがサインイン** → Microsoft Entraは、確立された `/signin-oidc` → Cookie にリダイレクトします。
4. **ユーザーが天気ページに移動する**と、Blazor が`WeatherApiClient.GetAsync()`を呼び出します。
5. **`MicrosoftIdentityMessageHandler`** は要求をインターセプトし、キャッシュからトークンを取得し (または自動的に更新)、 `Authorization: Bearer <token>` ヘッダーをアタッチします。
6. **API がリクエストを受信** → Microsoft.Identity.Web が JWT を検証 → データを返します。
7. **Blazor は気象データをレンダリングします**。

### ソリューション構造を確認する

アスパイア スターター テンプレートでは、次のプロジェクト レイアウトが作成されます。

```
MyService/
├── MyService.AppHost/           # Aspire orchestration
├── MyService.ApiService/        # Protected API (Microsoft.Identity.Web)
├── MyService.Web/               # Blazor Server (Microsoft.Identity.Web)
├── MyService.ServiceDefaults/   # Shared defaults
└── MyService.Tests/             # Tests
```

### パート 1: Microsoftを使用して API バックエンドをセキュリティで保護する。Identity.Web

このセクションでは、Microsoft Entraによって発行された JWT ベアラー トークンを検証するように API プロジェクトを構成します。

#### Microsoft.Identity.Web パッケージを追加します

次のコマンドを実行して、Microsoft.Identity.Web NuGet パッケージをインストールします。

```powershell
cd MyService.ApiService
dotnet add package Microsoft.Identity.Web
```

#### Microsoft Entra設定を構成する

Microsoft Entra構成を `MyService.ApiService/appsettings.json` に追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "<your-tenant-id>",
    "ClientId": "<your-api-client-id>",
    "Audiences": [
      "api://<your-api-client-id>"
    ]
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

主なプロパティ:

- **`ClientId`**: MICROSOFT ENTRA API アプリ登録 ID
- **`TenantId`**: Microsoft Entra テナント ID、マルチテナントの場合は `"organizations"`、任意の Microsoft アカウント の場合は `"common"`
- **`Audiences`**: 有効なトークン対象ユーザー (通常はアプリ ID URI)

#### API Program.csの更新

JWT Bearer 認証を追加し、エンドポイントを保護するために、 `MyService.ApiService/Program.cs` の内容を次のコードに置き換えます。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

builder.AddServiceDefaults();

// Add Microsoft.Identity.Web JWT Bearer authentication
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"));

builder.Services.AddProblemDetails();
builder.Services.AddOpenApi();
builder.Services.AddAuthorization();

var app = builder.Build();

app.UseExceptionHandler();
app.UseAuthentication();
app.UseAuthorization();

if (app.Environment.IsDevelopment())
{
    app.MapOpenApi();
}

string[] summaries = ["Freezing", "Bracing", "Chilly", "Cool", "Mild",
    "Warm", "Balmy", "Hot", "Sweltering", "Scorching"];

app.MapGet("/", () =>
    "API service is running. Navigate to /weatherforecast to see sample data.");

app.MapGet("/weatherforecast", () =>
{
    var forecast = Enumerable.Range(1, 5).Select(index =>
        new WeatherForecast
        (
            DateOnly.FromDateTime(DateTime.Now.AddDays(index)),
            Random.Shared.Next(-20, 55),
            summaries[Random.Shared.Next(summaries.Length)]
        ))
        .ToArray();
    return forecast;
})
.WithName("GetWeatherForecast")
.RequireAuthorization();

app.MapDefaultEndpoints();
app.Run();

record WeatherForecast(DateOnly Date, int TemperatureC, string? Summary)
{
    public int TemperatureF => 32 + (int)(TemperatureC / 0.5556);
}
```

主な変更:

- JWT ベアラートークン認証を登録する `AddMicrosoftIdentityWebApi`
- `app.UseAuthentication()`と`app.UseAuthorization()`ミドルウェアを追加する
- 保護されたエンドポイントに `.RequireAuthorization()` を適用する

#### 保護された API をテストする

API が認証されていない要求を拒否し、有効なトークンを受け入れることを確認します。

トークンなしで要求を送信する:

```powershell
curl https://localhost:<PORT>/weatherforecast
# Expected: 401 Unauthorized
```

有効なトークンを使用して要求を送信します。

```powershell
curl -H "Authorization: Bearer <TOKEN>" https://localhost:<PORT>/weatherforecast
# Expected: 200 OK with weather data
```

### パート 2: 認証用に Blazor フロントエンドを構成する

Blazor Server アプリでは、**Microsoft.Identity.Web** を使用します。

- OIDC を使用してユーザーをサインインさせる
- API を呼び出すアクセス トークンを取得する
- 送信 HTTP 要求にトークンをアタッチする

#### Microsoft.Identity.Web パッケージを追加します

次のコマンドを実行して、Microsoft.Identity.Web NuGet パッケージをインストールします。

```powershell
cd MyService.Web
dotnet add package Microsoft.Identity.Web
```

#### Microsoft Entra設定を構成する

Microsoft Entra構成とダウンストリーム API スコープを `MyService.Web/appsettings.json` に追加します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "Domain": "<your-tenant>.onmicrosoft.com",
    "TenantId": "<tenant-guid>",
    "ClientId":  "<web-app-client-id>",
    "CallbackPath": "/signin-oidc",
    "ClientCredentials": [
      {
        "SourceType": "ClientSecret",
        "ClientSecret": "<your-client-secret>"
      }
    ]
  },
  "WeatherApi": {
    "Scopes": [ "api://<api-client-id>/.default" ]
  },
  "Logging": {
    "LogLevel":  {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning"
    }
  },
  "AllowedHosts": "*"
}
```

構成の詳細:

- **`ClientId`**: Web アプリ登録 ID (API ID ではない)
- **`ClientCredentials`**: トークンを取得するための Web アプリの資格情報。 複数の資格情報の種類をサポートします。 運用対応オプションについては、「 [資格情報の概要」](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/credentials-overview) を参照してください。
- **`Scopes`**: API のアプリ ID URI とサフィックス `/.default` 一致する必要があります

Warnung

運用環境では、クライアント シークレットの代わりに証明書またはマネージド ID を使用します。 推奨される方法については、「 [証明書なしの認証](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificateless) 」を参照してください。

#### Web アプリのProgram.csを更新する

OIDC 認証、トークン取得、およびダウンストリーム API クライアントを構成するために、 `MyService.Web/Program.cs` の内容を次のコードに置き換えます。

```csharp
using Microsoft.AspNetCore.Authentication.OpenIdConnect;
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;
using MyService.Web;
using MyService.Web.Components;

var builder = WebApplication.CreateBuilder(args);

builder.AddServiceDefaults();

// Authentication + Microsoft Identity Web
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

builder.Services.AddCascadingAuthenticationState();

// Blazor components
builder.Services.AddRazorComponents().AddInteractiveServerComponents();

// Blazor authentication challenge handler for incremental consent and Conditional Access
builder.Services.AddScoped<BlazorAuthenticationChallengeHandler>();

builder.Services.AddOutputCache();

// Downstream API client with MicrosoftIdentityMessageHandler
builder.Services.AddHttpClient<WeatherApiClient>(client =>
{
    // Aspire service discovery: resolves "apiservice" at runtime
    client.BaseAddress = new("https+http://apiservice");
})
.AddMicrosoftIdentityMessageHandler(builder.Configuration.GetSection("WeatherApi"));

var app = builder.Build();

if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Error", createScopeForErrors: true);
    app.UseHsts();
}

app.UseHttpsRedirection();
app.UseAuthentication();
app.UseAuthorization();
app.UseAntiforgery();
app.UseOutputCache();

app.MapStaticAssets();
app.MapRazorComponents<App>()
   .AddInteractiveServerRenderMode();

// Login/Logout endpoints with incremental consent support
app.MapGroup("/authentication").MapLoginAndLogout();

app.MapDefaultEndpoints();
app.Run();
```

重要なポイント:

- **`AddMicrosoftIdentityWebApp`**: OIDC 認証を構成します
- **`EnableTokenAcquisitionToCallDownstreamApi`**: ダウンストリーム API のトークン取得を有効にします。
- **`AddScoped<BlazorAuthenticationChallengeHandler>`**: Blazor サーバーでの増分同意と条件付きアクセスを処理します
- **`AddMicrosoftIdentityMessageHandler`**: ベアラー トークンを HttpClient 要求に自動的にアタッチします
- **`https+http://apiservice`**: Aspire のサービスディスカバリにより実際の API URL が解決されます。
- **ミドルウェアの順序**: エンドポイント `UseAuthentication()` → `UseAuthorization()` →

`AddMicrosoftIdentityMessageHandler`拡張機能では、複数の構成パターンがサポートされています。

**オプション 1: appsettings.json からの構成 (前述)**

```csharp
.AddMicrosoftIdentityMessageHandler(builder.Configuration.GetSection("WeatherApi"));
```

**オプション 2: アクション デリゲートを使用したインライン構成**

```csharp
.AddMicrosoftIdentityMessageHandler(options =>
{
    options.Scopes.Add("api://<api-client-id>/.default");
});
```

**オプション 3: 要求ごとの構成 (パラメーターなし)**

```csharp
.AddMicrosoftIdentityMessageHandler();

// Then in your service, configure per-request:
var request = new HttpRequestMessage(HttpMethod.Get, "/weatherforecast")
    .WithAuthenticationOptions(options =>
    {
        options.Scopes.Add("api://<api-client-id>/.default");
    });
var response = await _httpClient.SendAsync(request);
```

#### Blazor UI コンポーネントを追加する

Important

この手順は頻繁に忘れ去られています。 UserInfo コンポーネントがないと、ユーザーはサインインする方法がありません。

`BlazorAuthenticationChallengeHandler`および`LoginLogoutEndpointRouteBuilderExtensions`は、**Microsoft.Identity.Web v3.3.0以降**に含まれています。 パッケージを参照すると自動的に使用できます。ファイルのコピーは必要ありません。

**`MyService.Web/Components/UserInfo.razor`を作成します。**

```razor
@using Microsoft.AspNetCore.Components.Authorization

<AuthorizeView>
    <Authorized>
        <span class="nav-item">Hello, @context.User.Identity?.Name</span>
        <form action="/authentication/logout" method="post" class="nav-item">
            <AntiforgeryToken />
            <input type="hidden" name="returnUrl" value="/" />
            <button type="submit" class="btn btn-link nav-link">Logout</button>
        </form>
    </Authorized>
    <NotAuthorized>
        <a href="/authentication/login?returnUrl=/" class="nav-link">Login</a>
    </NotAuthorized>
</AuthorizeView>
```

**レイアウトに追加:**`<UserInfo />`に`MainLayout.razor`を含めます。

```razor
@inherits LayoutComponentBase

<div class="page">
    <div class="sidebar">
        <NavMenu />
    </div>

    <main>
        <div class="top-row px-4">
            <UserInfo />
        </div>

        <article class="content px-4">
            @Body
        </article>
    </main>
</div>
```

#### AuthorizeRouteView の Routes.razor を更新する

`RouteView`を`AuthorizeRouteView`の`Components/Routes.razor`に置き換えます。

```razor
@using Microsoft.AspNetCore.Components.Authorization

<Router AppAssembly="typeof(Program).Assembly">
    <Found Context="routeData">
        <AuthorizeRouteView RouteData="routeData" DefaultLayout="typeof(Layout.MainLayout)">
            <NotAuthorized>
                <p>You are not authorized to view this page.</p>
                <a href="/authentication/login">Login</a>
            </NotAuthorized>
        </AuthorizeRouteView>
        <FocusOnNavigate RouteData="routeData" Selector="h1" />
    </Found>
</Router>
```

#### API を呼び出すページで例外を処理する

Blazor サーバーでは、条件付きアクセスと同意のために明示的な例外処理が必要です。 アプリが事前に認証され、すべてのスコープを事前に要求していない限り、ダウンストリーム API を呼び出すすべてのページで `MicrosoftIdentityWebChallengeUserException` を処理する必要があります。

次の `Weather.razor` 例は、適切な例外処理を示しています。

```razor
@page "/weather"
@attribute [Authorize]

@using Microsoft.AspNetCore.Authorization
@using Microsoft.Identity.Web

@inject WeatherApiClient WeatherApi
@inject BlazorAuthenticationChallengeHandler ChallengeHandler

<PageTitle>Weather</PageTitle>

<h1>Weather</h1>

@if (!string.IsNullOrEmpty(errorMessage))
{
    <div class="alert alert-warning">@errorMessage</div>
}
else if (forecasts == null)
{
    <p><em>Loading...</em></p>
}
else
{
    <table class="table">
        <thead>
            <tr>
                <th>Date</th>
                <th>Temp. (C)</th>
                <th>Summary</th>
            </tr>
        </thead>
        <tbody>
            @foreach (var forecast in forecasts)
            {
                <tr>
                    <td>@forecast.Date.ToShortDateString()</td>
                    <td>@forecast.TemperatureC</td>
                    <td>@forecast.Summary</td>
                </tr>
            }
        </tbody>
    </table>
}

@code {
    private WeatherForecast[]? forecasts;
    private string? errorMessage;

    protected override async Task OnInitializedAsync()
    {
        if (!await ChallengeHandler.IsAuthenticatedAsync())
        {
            await ChallengeHandler.ChallengeUserWithConfiguredScopesAsync("WeatherApi:Scopes");
            return;
        }

        try
        {
            forecasts = await WeatherApi.GetWeatherAsync();
        }
        catch (Exception ex)
        {
            // Handle incremental consent / Conditional Access
            if (!await ChallengeHandler.HandleExceptionAsync(ex))
            {
                errorMessage = $"Error loading weather data: {ex.Message}";
            }
        }
    }
}
```

このパターンは次のように動作します。

1. `IsAuthenticatedAsync()` は、API 呼び出しを行う前にユーザーがサインインしているかどうかを確認します。
2. `HandleExceptionAsync()` は `MicrosoftIdentityWebChallengeUserException` (または InnerException) をキャッチします。
3. チャレンジ例外の場合、ユーザーは必要な要求またはスコープで再認証するようにリダイレクトされます。
4. チャレンジ例外でない場合、 `HandleExceptionAsync` は `false` を返して、エラーを自分で処理できるようにします。

#### クライアント シークレットをユーザー シークレットに格納する

.NET シークレット マネージャーを使用して、開発中にクライアント シークレットを安全に格納します。

注意事項

シークレットをソース管理にコミットしないでください。

ユーザー シークレットを初期化し、クライアント シークレットを格納します。

```powershell
cd MyService.Web
dotnet user-secrets init
dotnet user-secrets set "AzureAd:ClientCredentials:0:ClientSecret" "<your-client-secret>"
```

次に、 `appsettings.json` を更新して、ハードコーディングされたシークレットを削除します。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "ClientSecret"
      }
    ]
  }
}
```

Microsoft。Identity.Web では、複数の資格情報の種類がサポートされています。 運用に関しては、[資格情報の概要](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/credentials-overview)を参照してください。

### 実装を確認する

このチェックリストを使用して、必要なすべての手順を完了したことを確認します。

#### API プロジェクト

- [ ] `Microsoft.Identity.Web` パッケージを追加しました
- [ ] `appsettings.json` セクションで`AzureAd`を更新しました
- [ ] で `Program.cs` を更新しました `AddMicrosoftIdentityWebApi`
- [ ] 保護されたエンドポイントに `.RequireAuthorization()` を追加しました

#### Web/Blazor プロジェクト

- [ ] `Microsoft.Identity.Web` パッケージ (v3.3.0 以降) を追加しました
- [ ] `appsettings.json`セクションと`AzureAd` セクションで`WeatherApi`を更新しました
- [ ] OIDC、トークン取得で `Program.cs` を更新しました
- [ ] 追加 `AddScoped<BlazorAuthenticationChallengeHandler>()`
- [ ] 作成した `Components/UserInfo.razor` (ログイン ボタン)
- `MainLayout.razor`を更新し`<UserInfo />`を含めた
- [ ] で `Routes.razor` を更新しました `AuthorizeRouteView`
- [ ] API を呼び出すすべてのページに、 `ChallengeHandler` で try/catch を追加しました
- [ ] ユーザー シークレットに格納されているクライアント シークレット

#### 検証

- [ ] `dotnet build` 成功
- [ ] Microsoft Entra 管理センターで作成されたアプリの登録
- [ ] `appsettings.json` には実際の GUID があります (プレースホルダーなし)

### テストとトラブルシューティング

実装が完了したら、アプリケーションを実行し、エンドツーエンドの認証フローを確認します。

#### アプリケーションを実行する

Web プロジェクトと API プロジェクトの両方を起動するために、アスパイア AppHost を起動します。

```powershell
# From solution root
dotnet restore
dotnet build

# Launch AppHost (starts both Web and API)
dotnet run --project .\MyService.AppHost\MyService.AppHost.csproj
```

#### 認証フローをテストする

1. Blazor Web UI →ブラウザーを開きます (URL については、アスパイア ダッシュボードを確認してください)。
2. [Login → Microsoft Entra でサインインします。
3. **[天気]** ページに移動します。
4. (保護された API からの) 気象データの読み込みを確認します。

#### 一般的な問題を解決

次の表に、頻繁に発生する問題とその解決策を示します。

| 問題点 | ソリューション |
| --- | --- |
| **API 呼び出しの 401** | `appsettings.json`のスコープが API のアプリ ID URI と一致するかどうかを確認する |
| **OIDC リダイレクトが失敗する** | リダイレクト URI に `/signin-oidc` を Microsoft Entra に追加する |
| **トークンがアタッチされていない** | `AddMicrosoftIdentityMessageHandler`で`HttpClient`が確実に呼び出されるようにしてください。 |
| **サービスの検出が失敗する** | `AppHost.cs`両方のプロジェクトの参照を確認し、それらが実行中であることを確認する |
| **AADSTS65001** | 管理者の同意が必要 - Microsoft Entra 管理センターで同意を付与する |
| **ログインボタンなし** | `UserInfo.razor`が存在し、`MainLayout.razor`に含まれることを確認する |
| **同意ループ** | `HandleExceptionAsync`で try/catch がすべての API 呼び出しページにあることを確認する |

#### MSAL ログを有効にする

認証の問題のトラブルシューティングを行うときは、詳細な MSAL ログを有効にして、トークン取得の詳細を表示します。 次のログ レベルを `appsettings.json`に追加します。

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning",
      "Microsoft.Identity": "Debug",
      "Microsoft.IdentityModel": "Debug"
    }
  }
}
```

Warnung

非常に詳細な場合があるため、運用環境でデバッグ ログを無効にします。

#### トークンを検査する

トークンの問題をデバッグするには、 https://jwt.ms で JWT をデコードし、次のことを確認します。

- **`aud` (対象ユーザー):** API のクライアント ID またはアプリ ID URI と一致します
- **`iss` (発行者):**お客様のテナントと一致します (`https://login.microsoftonline.com/<tenant-id>/v2.0`)
- **`scp` (スコープ):**必要なスコープが含まれています
- **`exp` (有効期限):** トークンの有効期限が切れていない

### 一般的なシナリオを調べる

以降のセクションでは、追加のユース ケース用に基本実装を拡張する方法を示します。

#### Blazor ページを保護する

認証を必要とするページに `[Authorize]` 属性を追加します。

```razor
@page "/weather"
@attribute [Authorize]
```

または、 `Program.cs`で承認ポリシーを定義します。

```csharp
// Program.cs
builder.Services.AddAuthorization(options =>
{
    options.AddPolicy("AdminOnly", policy => policy.RequireRole("Admin"));
});
```

```razor
@attribute [Authorize(Policy = "AdminOnly")]
```

#### API でスコープを検証する

次の `RequireScope`をチェーンして、API が特定のスコープを持つトークンのみを受け入れるようにします。

```csharp
app.MapGet("/weatherforecast", () =>
{
    // ... implementation
})
.RequireAuthorization()
.RequireScope("access_as_user");
```

#### アプリ専用トークンの使用 (サービス間)

ユーザー コンテキストのないデーモン シナリオまたはサービス間呼び出しの場合は、 `RequestAppToken` を `true` に設定します。

```csharp
builder.Services.AddHttpClient<WeatherApiClient>(client =>
{
    client.BaseAddress = new("https+http://apiservice");
})
.AddMicrosoftIdentityMessageHandler(options =>
{
    options.Scopes.Add("api://<api-client-id>/.default");
    options.RequestAppToken = true;
});
```

#### 運用環境で証明書なしの資格情報を使用する

Azureでの運用環境のデプロイでは、クライアント シークレットの代わりにマネージド ID を使用します。 `ClientCredentials` セクションを次のように構成します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "<tenant-guid>",
    "ClientId":  "<web-app-client-id>",
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity",
        "ManagedIdentityClientId": "<user-assigned-mi-client-id>"
      }
    ]
  }
}
```

詳細については、「 [証明書なしの認証](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/certificateless)」を参照してください。

#### API からダウンストリーム API を代理で呼び出す

API がユーザーの代わりに別のダウンストリーム API を呼び出す必要がある場合は、 `Program.cs`で代理トークンの取得を有効にします。

```csharp
// MyService.ApiService/Program.cs
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

builder.Services.AddDownstreamApi("GraphApi", builder.Configuration.GetSection("GraphApi"));
```

ダウンストリーム API 構成を `appsettings.json`に追加します。

```json
{
  "GraphApi": {
    "BaseUrl": "https://graph.microsoft.com/v1.0",
    "Scopes": [ "User.Read" ]
  }
}
```

次に、エンドポイントからダウンストリーム API を呼び出します。

```csharp
{
    var user = await downstreamApi.GetForUserAsync<JsonElement>("GraphApi", "me");
    return user;
}).RequireAuthorization();
```

詳細については、「 [ダウンストリーム API の呼び出し」を](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/overview)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/frameworks/aspnet-framework"} -->
## ASP.NET フレームワークと.NET Standard サポート

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/aspnet-framework
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Webを.NET Frameworkおよび.NET StandardアプリにOWINミドルウェアまたはMSAL.NETトークンキャッシュパッケージを使用して統合します。

Microsoft。Identity.Web は、Microsoft Entra ID認証を .NET Framework および .NET Standard アプリケーションに拡張します。 この記事は、シナリオに適したパッケージと統合パターンを選択するのに役立ちます。

### シナリオを選択する

アプリケーションの種類に一致する統合パターンを選択します。 Microsoft Entraでは、Web アプリとバックグラウンド サービス用のさまざまなパッケージが提供されます。

#### MSAL.NET および Microsoft.Identity.Web パッケージ

**コンソール アプリ、デーモン サービス、および Web 以外の.NET Framework アプリケーションの場合**

Microsoft.Identity.Web.TokenCache と Microsoft.Identity.Web.Certificate パッケージを MSAL.NET と共に使用します。

- トークン キャッシュのシリアル化 (SQL Server、Redis、Cosmos DB、PostgreSQL)
- KeyVault、証明書ストア、またはファイル システムからの証明書の読み込み
- コンソール アプリケーションとデーモン サービス
- .NET Standard 2.0 ライブラリ

**[MSAL.NET とMicrosoft.Identity.Web ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/msal-dotnet-framework)**

#### ASP.NET MVC/Web API の OWIN 統合

**ASP.NET MVCおよび Web API アプリケーションの場合**

Microsoft.Identity.Web.OWIN パッケージを使用して、フル機能の Web 認証を行います。

- トークンの自動取得のための TokenAcquirerFactory
- Microsoft Graphおよびダウンストリーム API に簡単にアクセスするためのコントローラー拡張機能
- 分散トークン キャッシュのサポート
- 段階的同意処理

**[OWIN 統合ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/owin)**

### 統合オプションの比較

次の表は、2 つの統合アプローチの主な違いをまとめたものです。

| 特徴 | MSAL.NET + TokenCache/Certificate | OWIN 統合 |
| --- | --- | --- |
| **パッケージ** | Microsoft.Identity.Web.TokenCacheMicrosoft.Identity.Web.Certificate | Microsoft.Identity.Web.OWIN |
| **ターゲット** | コンソールアプリ、デーモン、ワーカーサービス | ASP.NET MVC、ASP.NET Web API |
| **認証** | 手動 MSAL.NET 構成 | 自動 OWIN ミドルウェア |
| **トークンの取得** | マニュアルに`IConfidentialClientApplication` | コントローラー拡張機能を使った自動操作 |
| **トークン キャッシュ** | すべてのプロバイダー (SQL、Redis、Cosmos、PostgreSQL) | すべてのプロバイダー (SQL、Redis、Cosmos、PostgreSQL) |
| **証明書の読み込み** | KeyVault（キー保管庫）、ストア（保存）、ファイル、Base64（ベース64） | MSAL.NET 構成を使用する |
| **Microsoft Graph** | 手動 `GraphServiceClient` セットアップ | `this.GetGraphServiceClient()` |
| **ダウンストリーム API** | トークンを使用した手動 HTTP 呼び出し | `this.GetDownstreamApi()` |
| **段階的同意** | 手動チャレンジ処理 | 自動 `MsalUiRequiredException` |

### 利用可能なパッケージを確認する

Microsoft。Identity.Web 1.17+、ASP.NET Core以外の環境でMicrosoft ID ライブラリを使用できます。 次のパッケージは、.NET Framework と .NET Standard ワークロードを対象にしています。

#### 利用可能なパッケージ

| パッケージ | Purpose | ターゲット アプリケーション |
| --- | --- | --- |
| **Microsoft。Identity.Web.TokenCache** | MSAL.NET のトークン キャッシュ シリアライザー | コンソール、デーモン、ワーカー サービス |
| **Microsoft.Identity.Web.Certificate** | 証明書の読み込みユーティリティ | コンソール、デーモン、ワーカー サービス |
| **Microsoft。Identity.Web.OWIN** | OWIN ミドルウェアの統合 | ASP.NET MVC、ASP.NET Web API |

#### パッケージの利点を理解する

これらのパッケージは、ASP.NET Coreを必要とせずに、一般的な認証タスクを簡略化します。

| 特徴 | 給付金 |
| --- | --- |
| **トークン キャッシュのシリアル化** | メモリ内、SQL Server、Redis、Cosmos DB、PostgreSQL 用の再利用可能なキャッシュ アダプター |
| **証明書ヘルパー** | KeyVault、ファイル システム、または証明書ストアからの証明書の読み込みの簡略化 |
| **OWIN 統合** | ASP.NET MVC/Web API のシームレスな認証 |
| **.NET Standard 2.0** | .NET Framework 4.7.2 以降、.NET Core、.NET 5 以降と互換性があります |
| **最小依存関係** | ASP.NET Core依存関係のない対象パッケージ |

### サンプル アプリケーションを調べる

これらのサンプルは、独自の実装の開始点として使用します。

#### MSAL.NET サンプル

- [ConfidentialClientTokenCache](https://github.com/Azure-Samples/active-directory-dotnet-v1-to-v2/tree/master/ConfidentialClientTokenCache) - トークン キャッシュを含むコンソール アプリ
- [active-directory-dotnetcore-daemon-v2](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2) - KeyVault からの証明書を含むデーモン

#### OWIN のサンプル

- [ms-identity-aspnet-webapp-openidconnect](https://github.com/Azure-Samples/ms-identity-aspnet-webapp-openidconnect) - Microsoft.Identity.Web.OWIN を使用した ASP.NET MVC
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/frameworks/msal-dotnet-framework"} -->
## .NET Framework で Microsoft.Identity.Web を使用した MSAL.NET

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/msal-dotnet-framework
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.WebとMSAL.NETを使用して、.NET Framework アプリでのトークン キャッシュと証明書の読み込みを構成し、認証を効率化します。

このガイドでは、.NET Framework、.NET Standard 2.0、およびクラシック .NET アプリケーション (.NET 4.7.2 以降) で、MSAL.NET と共に Microsoft.Identity.Web のトークン キャッシュおよび証明書パッケージを使用する方法を説明します。

### 概要を理解する

**Microsoft.Identity.Web 1.17+** 以降では、非 ASP.NET Core 環境で MSAL.NET と共に Microsoft.Identity.Web ユーティリティ パッケージを使用できます。

#### パッケージの利点を特定する

| 特徴 | 給付金 |
| --- | --- |
| **トークン キャッシュのシリアル化** | メモリ内、SQL Server、Redis、Cosmos DB、PostgreSQL 用の再利用可能なキャッシュ アダプター |
| **証明書ヘルパー** | KeyVault、ファイル システム、または証明書ストアからの証明書の読み込みの簡略化 |
| **クレーム拡張** | `ClaimsPrincipal`操作のためのユーティリティ メソッド |
| **.NET Standard 2.0** | .NET Framework 4.7.2 以降、.NET Core、.NET 5 以降と互換性があります |
| **最小依存関係** | ASP.NET Core依存関係のない対象パッケージ |

#### サポートされているシナリオを確認する

次のシナリオは、対象となるユーティリティ パッケージでサポートされています。

- **.NET Framework コンソール アプリケーション** (デーモン シナリオ)
- **Desktop Applications** (.NET Framework)
- **Worker Services** (.NET Framework)
- **.NET Standard 2.0 ライブラリ** (クロスプラットフォーム互換性)
- **Non-web MSAL.NET アプリケーション**

注

ASP.NET MVC/Web API アプリケーションについては、代わりに [OWIN 統合](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/owin)を参照してください。

### パッケージの選択

シナリオに一致するパッケージを選択します。

#### MSAL.NET のコア パッケージを特定する

| パッケージ | Purpose | 依存関係 | .NET ターゲット |
| --- | --- | --- | --- |
| **Microsoft。Identity.Web.TokenCache** | トークン キャッシュ シリアライザー、 `ClaimsPrincipal` 拡張機能 | 最小限 | .NET Standard 2.0 |
| **Microsoft.Identity.Web.Certificate** | 証明書の読み込みユーティリティ | 最小限 | .NET Standard 2.0 |

#### パッケージをインストールする

プロジェクトにパッケージを追加するには、次のいずれかの方法を使用します。

**パッケージ マネージャー Console:**

```powershell
# Token cache serialization
Install-Package Microsoft.Identity.Web.TokenCache

# Certificate management
Install-Package Microsoft.Identity.Web.Certificate
```

**.NET CLI:**

```bash
dotnet add package Microsoft.Identity.Web.TokenCache
dotnet add package Microsoft.Identity.Web.Certificate
```

### コア パッケージの制限事項について

コア `Microsoft.Identity.Web` パッケージには、次のような依存関係 ASP.NET Core (`Microsoft.AspNetCore.*`) が含まれています。

- ASP.NET Framework と互換性がありません
- パッケージ サイズを不必要に増やす
- 依存関係の競合を引き起こす

** .NET Framework および .NET Standard のシナリオでは**ターゲット パッケージを使用してください。

### トークン キャッシュのシリアル化を構成する

#### トークン キャッシュ アダプターについて

Microsoft。Identity.Web は、MSAL.NET の `IConfidentialClientApplication` とシームレスに連携するトークン キャッシュ アダプターを提供します。

#### トークン キャッシュを使用して機密クライアントを構築する

次の例では、機密クライアント アプリケーションを作成し、メモリ内トークン キャッシュをアタッチします。

```csharp
using Microsoft.Identity.Client;
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.TokenCacheProviders;

public class MsalAppBuilder
{
    private static IConfidentialClientApplication _app;

    public static IConfidentialClientApplication BuildConfidentialClientApplication()
    {
        if (_app == null)
        {
            string clientId = ConfigurationManager.AppSettings["AzureAd:ClientId"];
            string clientSecret = ConfigurationManager.AppSettings["AzureAd:ClientSecret"];
            string tenantId = ConfigurationManager.AppSettings["AzureAd:TenantId"];

            // Create the confidential client application
            _app = ConfidentialClientApplicationBuilder.Create(clientId)
                .WithClientSecret(clientSecret)
                .WithTenantId(tenantId)
                .WithAuthority(AzureCloudInstance.AzurePublic, tenantId)
                .Build();

            // Add token cache serialization (choose one option below)
            _app.AddInMemoryTokenCache();
        }

        return _app;
    }
}
```

#### トークン キャッシュ オプションの選択

デプロイ シナリオに最適なキャッシュ プロバイダーを選択します。

##### インメモリ トークン キャッシュを構成する

次の例では、単純なメモリ内キャッシュを追加します。

```csharp
using Microsoft.Identity.Web.TokenCacheProviders;

_app.AddInMemoryTokenCache();
```

**サイズ制限付きメモリ キャッシュ** (Microsoft。Identity.Web 1.20 以降):

```csharp
using Microsoft.Extensions.Caching.Memory;

_app.AddInMemoryTokenCache(services =>
{
    // Configure memory cache options
    services.Configure<MemoryCacheOptions>(options =>
    {
        options.SizeLimit = 5000000;  // 5 MB limit
    });
});
```

**特性**:

- 高速アクセス
- 外部依存関係なし
- プロセス間で共有されない
- アプリの再起動時に失われた

**ユース ケース:** 単一インスタンスコンソール アプリ、デスクトップ アプリケーション

##### 分散インメモリ トークン キャッシュを構成する

マルチインスタンス環境用の分散メモリ内キャッシュを追加するには、次のコードを使用します。

```csharp
_app.AddDistributedTokenCaches(services =>
{
    // Requires: Microsoft.Extensions.Caching.Memory (NuGet)
    services.AddDistributedMemoryCache();
});
```

**特性**:

- アプリ インスタンス間で共有
- 負荷分散シナリオに適しています
- 追加の NuGet パッケージが必要
- アプリの再起動時に引き続き失われる

**ユース ケース:** 受け入れ可能なトークンの再取得を使用するマルチインスタンス サービス

##### SQL Server のトークン キャッシュを構成する

永続的な分散SQL Server キャッシュを追加するには、次のコードを使用します。

```csharp
using Microsoft.Extensions.Caching.SqlServer;

_app.AddDistributedTokenCaches(services =>
{
    // Requires: Microsoft.Extensions.Caching.SqlServer (NuGet)
    services.AddDistributedSqlServerCache(options =>
    {
        options.ConnectionString = ConfigurationManager.ConnectionStrings["TokenCache"].ConnectionString;
        options.SchemaName = "dbo";
        options.TableName = "TokenCache";

        // IMPORTANT: Set expiration above token lifetime
        // Access tokens typically expire after 1 hour
        options.DefaultSlidingExpiration = TimeSpan.FromMinutes(90);
    });
});
```

次の SQL を実行して、必要なキャッシュ テーブルを作成します。

```sql
-- Create the cache table
CREATE TABLE [dbo].[TokenCache] (
    [Id] NVARCHAR(449) NOT NULL,
    [Value] VARBINARY(MAX) NOT NULL,
    [ExpiresAtTime] DATETIMEOFFSET NOT NULL,
    [SlidingExpirationInSeconds] BIGINT NULL,
    [AbsoluteExpiration] DATETIMEOFFSET NULL,
    PRIMARY KEY ([Id])
);

-- Create index for performance
CREATE INDEX [Index_ExpiresAtTime] ON [dbo].[TokenCache] ([ExpiresAtTime]);
```

**特性**:

- 再起動後も永続的
- 複数のインスタンス間で共有
- 信頼性と拡張性
- SQL Serverセットアップが必要

**ユース ケース:** 運用デーモン サービス、スケジュールされたタスク、マルチインスタンス ワーカー

##### Redis トークン キャッシュを構成する

次のコードを使用して、高パフォーマンスの Redis 分散キャッシュを追加します。

```csharp
using StackExchange.Redis;
using Microsoft.Extensions.Caching.StackExchangeRedis;

_app.AddDistributedTokenCaches(services =>
{
    // Requires: Microsoft.Extensions.Caching.StackExchangeRedis (NuGet)
    services.AddStackExchangeRedisCache(options =>
    {
        options.Configuration = ConfigurationManager.AppSettings["Redis:ConnectionString"];
        options.InstanceName = "TokenCache_";
    });
});
```

次の例は、運用対応の Redis 構成を示しています。

```csharp
services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = ConfigurationManager.AppSettings["Redis:ConnectionString"];
    options.InstanceName = "MyDaemonApp_";

    // Optional: Configure Redis options
    options.ConfigurationOptions = new ConfigurationOptions
    {
        AbortOnConnectFail = false,
        ConnectTimeout = 5000,
        SyncTimeout = 5000
    };
});
```

**特性**:

- 非常に高速
- インスタンス間で共有
- 永続的 (Redis 永続化が有効になっている場合)
- Redis サーバーが必要

**ユース ケース:** 大量のデーモン アプリ、分散システム、マイクロサービス

##### Cosmos DB トークン キャッシュを構成する

グローバル分散 Cosmos DB キャッシュを追加するには、次のコードを使用します。

```csharp
using Microsoft.Extensions.Caching.Cosmos;

_app.AddDistributedTokenCaches(services =>
{
    // Requires: Microsoft.Extensions.Caching.Cosmos (preview)
    services.AddCosmosCache(options =>
    {
        options.ContainerName = "TokenCache";
        options.DatabaseName = "IdentityCache";
        options.ClientBuilder = new CosmosClientBuilder(
            ConfigurationManager.AppSettings["CosmosConnectionString"]);
        options.CreateIfNotExists = true;
    });
});
```

**特性**:

- グローバル分散
- 高可用性
- 自動スケーリング
- Redis よりも待機時間が長い
- コストの増加

**ユース ケース:** グローバル デーモン サービス、geo 分散アプリケーション

##### PostgreSQL トークン キャッシュを構成する

分散 PostgreSQL キャッシュを追加するには、次のコードを使用します。

```csharp
_app.AddDistributedTokenCaches(services =>
{
    // Requires: Microsoft.Extensions.Caching.Postgres (NuGet)
    services.AddDistributedPostgresCache(options =>
    {
        options.ConnectionString = ConfigurationManager.ConnectionStrings["PostgresCache"].ConnectionString;
        options.SchemaName = ConfigurationManager.AppSettings["PostgresCache:SchemaName"];
        options.TableName = ConfigurationManager.AppSettings["PostgresCache:TableName"];
        options.CreateIfNotExists = bool.Parse(
            ConfigurationManager.AppSettings["PostgresCache:CreateIfNotExists"] ?? "true");

        // Set expiration above token lifetime.
        // Access tokens typically expire after 1 hour.
        options.DefaultSlidingExpiration = TimeSpan.FromMinutes(90);
    });
});
```

**特性**:

- 再起動後も永続的
- 複数のインスタンス間で共有
- 使い慣れた SQL セマンティクス
- Azure Database for PostgreSQLで動作します
- PostgreSQL サーバーが必要です

**ケース:**アプリケーションはプライマリ データベースとして PostgreSQL を既に使用しているか、Azure Database for PostgreSQLを使用してAzureホストされているサービスを使用します

#### 完全なデーモン アプリケーションを構築する

次の例は、クライアント資格情報とSQL Server トークン キャッシュを使用してトークンを取得する完全なデーモン アプリケーションを示しています。

```csharp
using Microsoft.Identity.Client;
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.TokenCacheProviders;
using System;
using System.Threading.Tasks;

namespace DaemonApp
{
    class Program
    {
        private static IConfidentialClientApplication _app;

        static async Task Main(string[] args)
        {
            // Build confidential client with token cache
            _app = BuildConfidentialClient();

            // Acquire token for app-only access
            string[] scopes = new[] { "https://graph.microsoft.com/.default" };

            try
            {
                var result = await _app.AcquireTokenForClient(scopes)
                    .ExecuteAsync();

                Console.WriteLine($"Token acquired successfully!");
                Console.WriteLine($"Token source: {result.AuthenticationResultMetadata.TokenSource}");
                Console.WriteLine($"Expires on: {result.ExpiresOn}");

                // Use token to call API
                await CallProtectedApi(result.AccessToken);
            }
            catch (MsalServiceException ex)
            {
                Console.WriteLine($"Error acquiring token: {ex.ErrorCode}");
                Console.WriteLine($"CorrelationId: {ex.CorrelationId}");
            }
        }

        private static IConfidentialClientApplication BuildConfidentialClient()
        {
            var app = ConfidentialClientApplicationBuilder
                .Create(ConfigurationManager.AppSettings["ClientId"])
                .WithClientSecret(ConfigurationManager.AppSettings["ClientSecret"])
                .WithTenantId(ConfigurationManager.AppSettings["TenantId"])
                .Build();

            // Add SQL Server token cache for persistence
            app.AddDistributedTokenCaches(services =>
            {
                services.AddDistributedSqlServerCache(options =>
                {
                    options.ConnectionString = ConfigurationManager
                        .ConnectionStrings["TokenCache"].ConnectionString;
                    options.SchemaName = "dbo";
                    options.TableName = "TokenCache";
                    options.DefaultSlidingExpiration = TimeSpan.FromMinutes(90);
                });
            });

            return app;
        }

        private static async Task CallProtectedApi(string accessToken)
        {
            // Your API call logic
        }
    }
}
```

### 証明書の管理

#### 証明書の読み込みについて

Microsoft。Identity.Web は、クライアント資格情報フローのさまざまなソースからの証明書の読み込みを簡略化します。

#### DefaultCertificateLoader を使用して証明書を読み込む

次の例では、Azure Key Vaultから証明書を読み込み、機密クライアント アプリケーションを作成する方法を示します。

```csharp
using Microsoft.Identity.Web;
using Microsoft.Identity.Client;

public class CertificateHelper
{
    public static IConfidentialClientApplication CreateAppWithCertificate()
    {
        string clientId = ConfigurationManager.AppSettings["AzureAd:ClientId"];
        string tenantId = ConfigurationManager.AppSettings["AzureAd:TenantId"];

        // Define certificate source
        var certDescription = CertificateDescription.FromKeyVault(
            keyVaultUrl: "https://my-keyvault.vault.azure.net",
            keyVaultCertificateName: "MyCertificate"
        );

        // Load certificate
        ICertificateLoader certificateLoader = new DefaultCertificateLoader();
        certificateLoader.LoadIfNeeded(certDescription);

        // Create confidential client with certificate
        var app = ConfidentialClientApplicationBuilder.Create(clientId)
            .WithCertificate(certDescription.Certificate)
            .WithTenantId(tenantId)
            .Build();

        // Add token cache
        app.AddInMemoryTokenCache();

        return app;
    }
}
```

#### 証明書ソースの選択

##### Azure Key Vaultからの読み込み

コンテナーの URL と証明書名を指定して、Azure Key Vaultに格納されている証明書を読み込みます。

```csharp
var certDescription = CertificateDescription.FromKeyVault(
    keyVaultUrl: "https://my-keyvault.vault.azure.net",
    keyVaultCertificateName: "MyApplicationCert"
);

ICertificateLoader loader = new DefaultCertificateLoader();
loader.LoadIfNeeded(certDescription);

var app = ConfidentialClientApplicationBuilder.Create(clientId)
    .WithCertificate(certDescription.Certificate)
    .WithTenantId(tenantId)
    .Build();
```

**前提条件:**

- Key Vault アクセス権を持つマネージド ID またはサービス プリンシパル
- `Azure.Identity` NuGet パッケージ
- Key Vaultのアクセス許可: 証明書に対する`Get`

##### 証明書ストアからの読み込み

識別名を使用して、Windows証明書ストアから証明書を読み込みます。

```csharp
var certDescription = CertificateDescription.FromStoreWithDistinguishedName(
    distinguishedName: "CN=MyApp.contoso.com",
    storeName: StoreName.My,
    storeLocation: StoreLocation.CurrentUser
);

ICertificateLoader loader = new DefaultCertificateLoader();
loader.LoadIfNeeded(certDescription);

var app = ConfidentialClientApplicationBuilder.Create(clientId)
    .WithCertificate(certDescription.Certificate)
    .WithTenantId(tenantId)
    .Build();
```

拇印で証明書を見つけることもできます。

```csharp
var certDescription = CertificateDescription.FromStoreWithThumbprint(
    thumbprint: "ABCDEF1234567890ABCDEF1234567890ABCDEF12",
    storeName: StoreName.My,
    storeLocation: StoreLocation.LocalMachine
);
```

##### ファイル システムからの読み込み

ローカル ファイル システム上の PFX ファイルから証明書を読み込みます。

```csharp
var certDescription = CertificateDescription.FromPath(
    path: @"C:\Certificates\MyAppCert.pfx",
    password: ConfigurationManager.AppSettings["Certificate:Password"]
);

ICertificateLoader loader = new DefaultCertificateLoader();
loader.LoadIfNeeded(certDescription);

var app = ConfidentialClientApplicationBuilder.Create(clientId)
    .WithCertificate(certDescription.Certificate)
    .WithTenantId(tenantId)
    .Build();
```

**セキュリティに関する注意:** パスワードをハードコーディングしないでください。 セキュリティで保護された構成を使用します。

##### Base64 でエンコードされた文字列から読み込む

構成に格納されている Base64 でエンコードされた文字列から証明書を読み込みます。

```csharp
string base64Cert = ConfigurationManager.AppSettings["Certificate:Base64"];

var certDescription = CertificateDescription.FromBase64Encoded(
    base64EncodedValue: base64Cert,
    password: ConfigurationManager.AppSettings["Certificate:Password"]  // Optional
);

ICertificateLoader loader = new DefaultCertificateLoader();
loader.LoadIfNeeded(certDescription);
```

#### App.config からの証明書の読み込みを構成する

App.config ファイルで証明書の設定を定義し、実行時に読み込みます。

**App.config:**

```xml
<appSettings>
  <add key="AzureAd:ClientId" value="your-client-id" />
  <add key="AzureAd:TenantId" value="your-tenant-id" />

  <!-- Option 1: KeyVault -->
  <add key="Certificate:SourceType" value="KeyVault" />
  <add key="Certificate:KeyVaultUrl" value="https://my-vault.vault.azure.net" />
  <add key="Certificate:KeyVaultCertificateName" value="MyCert" />

  <!-- Option 2: Store -->
  <!--
  <add key="Certificate:SourceType" value="StoreWithThumbprint" />
  <add key="Certificate:CertificateThumbprint" value="ABCD..." />
  <add key="Certificate:CertificateStorePath" value="CurrentUser/My" />
  -->
</appSettings>

<connectionStrings>
  <add name="TokenCache"
       connectionString="Data Source=(localdb)\MSSQLLocalDB;Initial Catalog=TokenCache;Integrated Security=True;" />
</connectionStrings>
```

構成に基づいて証明書を読み込むには、次のヘルパー メソッドを使用します。

```csharp
public static CertificateDescription GetCertificateFromConfig()
{
    string sourceType = ConfigurationManager.AppSettings["Certificate:SourceType"];

    return sourceType switch
    {
        "KeyVault" => CertificateDescription.FromKeyVault(
            ConfigurationManager.AppSettings["Certificate:KeyVaultUrl"],
            ConfigurationManager.AppSettings["Certificate:KeyVaultCertificateName"]
        ),

        "StoreWithThumbprint" => CertificateDescription.FromStoreWithThumbprint(
            ConfigurationManager.AppSettings["Certificate:CertificateThumbprint"],
            StoreName.My,
            StoreLocation.CurrentUser
        ),

        _ => throw new ConfigurationErrorsException("Invalid certificate source type")
    };
}
```

### サンプル アプリケーションを調べる

これらのサンプルを確認して、動作する実装を確認します。

#### 公式のMicrosoftサンプルを確認する

次の表に、トークン キャッシュと証明書の読み込みを示す公式サンプルを示します。

| サンプル | プラットフォーム | 説明 |
| --- | --- | --- |
| [ConfidentialClientTokenCache](https://github.com/Azure-Samples/active-directory-dotnet-v1-to-v2/tree/master/ConfidentialClientTokenCache) | コンソール (.NET Framework) | トークン キャッシュのシリアル化パターン |
| [active-directory-dotnetcore-daemon-v2](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2) | コンソール (.NET Core) | Key Vaultからの証明書の読み込み |

### ベスト プラクティスに従う

これらのパターンを適用して、信頼性の高いセキュリティで保護されたアプリケーションを構築します。

#### 推奨されるパターンに従う

**1. IConfidentialClientApplication にシングルトン パターンを使用します。**

1 つのインスタンスを作成し、アプリケーション全体で再利用します。

```csharp
private static IConfidentialClientApplication _app;

public static IConfidentialClientApplication GetApp()
{
    if (_app == null)
    {
        _app = ConfidentialClientApplicationBuilder.Create(clientId)
            .WithClientSecret(clientSecret)
            .WithTenantId(tenantId)
            .Build();

        _app.AddDistributedTokenCaches(/* ... */);
    }

    return _app;
}
```

**2. 適切なトークン キャッシュの有効期限を設定します。**

不要な再取得を防ぐために、トークンの有効期間を超えるスライディング有効期限を構成します。

```csharp
// Access tokens typically expire after 1 hour
// Set cache expiration ABOVE token lifetime
options.DefaultSlidingExpiration = TimeSpan.FromMinutes(90);
```

**3. セキュリティで保護された証明書ストレージを使用します。**

証明書をAzure Key Vaultまたは適切にセキュリティで保護された証明書ストアに格納します。

```csharp
// Azure Key Vault (production)
var cert = CertificateDescription.FromKeyVault(keyVaultUrl, certName);

// Certificate store with proper permissions
var cert = CertificateDescription.FromStoreWithThumbprint(
    thumbprint, StoreName.My, StoreLocation.LocalMachine);
```

**4. 適切なエラー処理を実装します。**

MSAL 例外をキャッチし、トラブルシューティングのために関連付け ID をログに記録します。

```csharp
try
{
    var result = await app.AcquireTokenForClient(scopes).ExecuteAsync();
}
catch (MsalServiceException ex)
{
    logger.Error($"Token acquisition failed. CorrelationId: {ex.CorrelationId}, ErrorCode: {ex.ErrorCode}");
    throw;
}
```

**5. 運用には分散キャッシュを使用します。**

分散キャッシュは、インスタンス間でトークンを共有し、再起動後も保持されます。

```csharp
// Correct for daemon services
app.AddDistributedTokenCaches(services =>
{
    services.AddDistributedSqlServerCache(/* ... */);
});
```

#### 一般的な間違いを避ける

**1. 新しい IConfidentialClientApplication インスタンスを繰り返し作成しないでください。**

```csharp
// Wrong - creates new instance every time
public void AcquireToken()
{
    var app = ConfidentialClientApplicationBuilder.Create(clientId).Build();
    // ...
}

// Correct - use singleton
private static readonly IConfidentialClientApplication _app = BuildApp();
```

**2. シークレットをハードコーディングしないでください。**

```csharp
// Wrong
.WithClientSecret("supersecretvalue123")

// Correct
.WithClientSecret(ConfigurationManager.AppSettings["AzureAd:ClientSecret"])
```

**3. マルチインスタンス サービスにはメモリ内キャッシュを使用しないでください。**

```csharp
// Wrong for services with multiple instances
app.AddInMemoryTokenCache();

// Correct - use distributed cache
app.AddDistributedTokenCaches(services =>
{
    services.AddDistributedSqlServerCache(/* ... */);
});
```

**4. 証明書の検証を無視しないでください。**

```csharp
// Wrong - skips validation
ServicePointManager.ServerCertificateValidationCallback = (sender, cert, chain, errors) => true;

// Correct - validate certificates properly
```

### ADAL.NET からの移行

主な違いを確認し、MSAL.NET を Microsoft.Identity.Web とともに使用するようコードを更新してください。

#### 主な違いを理解する

| 特徴 | ADAL.NET (非推奨) | MSAL.NET + Microsoft。Identity.Web |
| --- | --- | --- |
| **スコープ** | リソースベース (`https://graph.microsoft.com`) | スコープベース (`https://graph.microsoft.com/.default`) |
| **トークン キャッシュ** | 手動によるシリアル化が必要 | 拡張メソッドを使用した組み込みアダプター |
| **証明書** | X509Certificate2 の手動読み込み | `DefaultCertificateLoader` 複数のソースがある場合 |
| **機関** | 建設時に固定 | 要求ごとにオーバーライドできます |

#### 移行の例を比較する

**ADAL.NET (Old):**

```csharp
AuthenticationContext authContext = new AuthenticationContext(authority);
ClientCredential credential = new ClientCredential(clientId, clientSecret);
AuthenticationResult result = await authContext.AcquireTokenAsync(resource, credential);
```

**MSAL.NET とMicrosoft。Identity.Web (新規):**

```csharp
var app = ConfidentialClientApplicationBuilder.Create(clientId)
    .WithClientSecret(clientSecret)
    .WithTenantId(tenantId)
    .Build();

app.AddInMemoryTokenCache();  // Add token cache

string[] scopes = new[] { "https://graph.microsoft.com/.default" };
AuthenticationResult result = await app.AcquireTokenForClient(scopes).ExecuteAsync();
```

### 関連コンテンツを調べる

これらのリソースを使用して、関連するシナリオの詳細を確認してください。

- [デーモン アプリケーション](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/daemon-app)
- [OWIN の統合](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/owin)
- [ASP.NET Framework の概要](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/aspnet-framework)
- [資格情報の概要](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/credentials-overview)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/frameworks/owin"} -->
## OWIN と Microsoft.Identity.Web の統合

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/owin
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft.Identity.Web.OWIN を .NET Framework 4.7.2 以降での ASP.NET MVC および Web API アプリに組み込んで、最新の認証とトークン管理に対応させます。

Microsoft.Identity.Web.OWIN パッケージを使用して、.NET Framework 4.7.2 以降の ASP.NET MVC および Web API アプリケーションにモダン認証を追加します。

### OWIN 統合について

**Microsoft.Identity.Web.OWIN** パッケージは、Microsoft.Identity.Webの強力な機能を Microsoft Entra IDを使用する OWIN ミドルウェアを備えた ASP.NET MVC および Web API アプリケーションに提供します。

#### 主な利点を確認する

次の表は、パッケージの主な機能と利点をまとめたものです。

| 特徴 | 給付金 |
| --- | --- |
| **TokenAcquirerFactory** | キャッシュを使用したトークンの自動取得 |
| **コントローラー拡張機能** | `GraphServiceClient`への容易なアクセスおよび`IDownstreamApi` |
| **分散トークン キャッシュ** | SQL Server、Redis、Cosmos DB、PostgreSQL の組み込みサポート |
| **トークンの自動更新** | トークンの更新を透過的に処理する |
| **段階的同意** | シームレスな同意フローの統合 |

#### サポートされているシナリオを確認する

Microsoft。Identity.Web.OWIN では、次のアプリケーションの種類とシナリオがサポートされています。

- **ASP.NET MVC Web アプリケーション** (.NET Framework 4.7.2 以降)
- **ASP.NET Web API** (.NET Framework 4.7.2 以降)
- **ハイブリッド アプリ** (MVC + Web API)
- **コントローラーからのMicrosoft Graph**の呼び出し
- 自動認証**を使用したダウンストリーム API の呼び出し**

### パッケージをインストールする

Microsoft.Identity.Web.OWIN NuGet パッケージをお好みの方法でインストールします。

**パッケージ マネージャー コンソール**で次のコマンドを実行します。

```powershell
Install-Package Microsoft.Identity.Web.OWIN
```

または、**.NET CLI** で次のコマンドを実行します。

```bash
dotnet add package Microsoft.Identity.Web.OWIN
```

**依存関係は自動的に含まれます。**

- Microsoft.Identity.Web.TokenAcquisition
- Microsoft.Identity.Web.TokenCache
- Microsoft。Owin
- System.web

### アプリケーションの構成

Microsoft Entraおよびダウンストリーム API に接続するようにアプリケーション設定を構成します。

#### Web.config の構成

`Web.config` ファイルに、次のMicrosoft Entraとダウンストリーム API の設定を追加します。

```xml
<configuration>
  <appSettings>
    <!-- Microsoft Entra ID Configuration -->
    <add key="AzureAd:Instance" value="https://login.microsoftonline.com/" />
    <add key="AzureAd:TenantId" value="your-tenant-id" />
    <add key="AzureAd:ClientId" value="your-client-id" />
    <add key="AzureAd:ClientSecret" value="your-client-secret" />
    <add key="AzureAd:RedirectUri" value="https://localhost:44368/" />
    <add key="AzureAd:PostLogoutRedirectUri" value="https://localhost:44368/" />

    <!-- Microsoft Graph Configuration -->
    <add key="DownstreamApi:MicrosoftGraph:BaseUrl" value="https://graph.microsoft.com/v1.0" />
    <add key="DownstreamApi:MicrosoftGraph:Scopes" value="user.read" />

    <!-- Custom Downstream API Configuration -->
    <add key="DownstreamApi:TodoListService:BaseUrl" value="https://localhost:44351" />
    <add key="DownstreamApi:TodoListService:Scopes" value="api://todo-api-client-id/.default" />
  </appSettings>

  <connectionStrings>
    <!-- Optional: SQL Server Token Cache -->
    <add name="TokenCache"
         connectionString="Data Source=(localdb)\MSSQLLocalDB;Initial Catalog=TokenCache;Integrated Security=True;" />
  </connectionStrings>
</configuration>
```

#### appsettings.json の構成 (代替)

次の例に示すように、 `appsettings.json` ファイルに設定を格納することもできます。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "ClientSecret": "your-client-secret",
    "RedirectUri": "https://localhost:44368/",
    "PostLogoutRedirectUri": "https://localhost:44368/"
  },
  "DownstreamApi": {
    "MicrosoftGraph": {
      "BaseUrl": "https://graph.microsoft.com/v1.0",
      "Scopes": "user.read"
    },
    "TodoListService": {
      "BaseUrl": "https://localhost:44351",
      "Scopes": "api://todo-api-client-id/.default"
    }
  }
}
```

### スタートアップ クラスを設定する

認証ミドルウェア、トークン取得、およびダウンストリーム API サービスをスタートアップ クラスに登録します。

#### App\_Start/Startup.Auth.csの構成

次のコードは、Microsoft.Identity.Web.OWIN を使用した完全なセットアップを示しています。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Configuration;
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.OWIN;
using Microsoft.Identity.Web.TokenCacheProviders.Distributed;
using Microsoft.Owin.Security;
using Microsoft.Owin.Security.Cookies;
using Microsoft.Owin.Security.OpenIdConnect;
using Owin;
using System;
using System.Configuration;
using System.Web;

namespace MyMvcApp
{
    public partial class Startup
    {
        public void ConfigureAuth(IAppBuilder app)
        {
            // Set default authentication type
            app.SetDefaultSignInAsAuthenticationType(CookieAuthenticationDefaults.AuthenticationType);

            // Configure cookie authentication
            app.UseCookieAuthentication(new CookieAuthenticationOptions
            {
                CookieName = "MyApp.Auth",
                ExpireTimeSpan = TimeSpan.FromHours(1),
                SlidingExpiration = true
            });

            // Configure OpenID Connect authentication
            app.UseOpenIdConnectAuthentication(
                new OpenIdConnectAuthenticationOptions
                {
                    ClientId = ConfigurationManager.AppSettings["AzureAd:ClientId"],
                    Authority = $"https://login.microsoftonline.com/{ConfigurationManager.AppSettings["AzureAd:TenantId"]}",
                    RedirectUri = ConfigurationManager.AppSettings["AzureAd:RedirectUri"],
                    PostLogoutRedirectUri = ConfigurationManager.AppSettings["AzureAd:PostLogoutRedirectUri"],

                    Scope = "openid profile email offline_access",
                    ResponseType = "code id_token",

                    TokenValidationParameters = new TokenValidationParameters
                    {
                        ValidateIssuer = true,
                        NameClaimType = "preferred_username"
                    },

                    Notifications = new OpenIdConnectAuthenticationNotifications
                    {
                        AuthenticationFailed = context =>
                        {
                            context.HandleResponse();
                            context.Response.Redirect("/Error?message=" + context.Exception.Message);
                            return Task.FromResult(0);
                        }
                    }
                });

            // Configure Microsoft Identity Web services
            var services = CreateOwinServiceCollection();

            // Add token acquisition
            services.AddTokenAcquisition();

            // Add Microsoft Graph support
            services.AddMicrosoftGraph();

            // Add downstream API support
            services.AddDownstreamApi("MicrosoftGraph", services.BuildServiceProvider()
                .GetRequiredService<IConfiguration>().GetSection("DownstreamApi:MicrosoftGraph"));

            services.AddDownstreamApi("TodoListService", services.BuildServiceProvider()
                .GetRequiredService<IConfiguration>().GetSection("DownstreamApi:TodoListService"));

            // Configure token cache (choose one option)
            ConfigureTokenCache(services);

            // Build service provider
            var serviceProvider = services.BuildServiceProvider();

            // Create and register token acquirer factory
            var tokenAcquirerFactory = TokenAcquirerFactory.GetDefaultInstance();
            tokenAcquirerFactory.Build(serviceProvider);

            // Add OWIN token acquisition middleware
            app.Use<OwinTokenAcquisitionMiddleware>(tokenAcquirerFactory);
        }

        private IServiceCollection CreateOwinServiceCollection()
        {
            var services = new ServiceCollection();

            // Add configuration from appsettings.json and/or Web.config
            IConfiguration configuration = new ConfigurationBuilder()
                .AddJsonFile("appsettings.json", optional: true)
                .AddInMemoryCollection(new Dictionary<string, string>
                {
                    ["AzureAd:Instance"] = ConfigurationManager.AppSettings["AzureAd:Instance"],
                    ["AzureAd:TenantId"] = ConfigurationManager.AppSettings["AzureAd:TenantId"],
                    ["AzureAd:ClientId"] = ConfigurationManager.AppSettings["AzureAd:ClientId"],
                    ["AzureAd:ClientSecret"] = ConfigurationManager.AppSettings["AzureAd:ClientSecret"],
                    ["DownstreamApi:MicrosoftGraph:BaseUrl"] = ConfigurationManager.AppSettings["DownstreamApi:MicrosoftGraph:BaseUrl"],
                    ["DownstreamApi:MicrosoftGraph:Scopes"] = ConfigurationManager.AppSettings["DownstreamApi:MicrosoftGraph:Scopes"],
                })
                .Build();

            services.AddSingleton(configuration);

            return services;
        }

        private void ConfigureTokenCache(IServiceCollection services)
        {
            // Option 1: In-memory cache (development)
            services.AddDistributedTokenCaches(cacheServices =>
            {
                cacheServices.AddDistributedMemoryCache();
            });

            // Option 2: SQL Server cache (production)
            /*
            services.AddDistributedTokenCaches(cacheServices =>
            {
                cacheServices.AddDistributedSqlServerCache(options =>
                {
                    options.ConnectionString = ConfigurationManager.ConnectionStrings["TokenCache"].ConnectionString;
                    options.SchemaName = "dbo";
                    options.TableName = "TokenCache";
                    options.DefaultSlidingExpiration = TimeSpan.FromMinutes(90);
                });
            });
            */

            // Option 3: Redis cache (production, high-scale)
            /*
            services.AddDistributedTokenCaches(cacheServices =>
            {
                cacheServices.AddStackExchangeRedisCache(options =>
                {
                    options.Configuration = ConfigurationManager.AppSettings["Redis:ConnectionString"];
                    options.InstanceName = "MyMvcApp_";
                });
            });
            */
        }
    }
}
```

### コントローラーを統合する

パッケージによって提供される拡張メソッドを使用して、コントローラーからMicrosoft Graphおよびダウンストリーム API にアクセスします。

#### MVC コントローラーを統合する

次の例は、コントローラー拡張メソッドを使用してMicrosoft Graphにアクセスする方法を示しています。

```csharp
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.OWIN;
using Microsoft.Graph;
using System.Threading.Tasks;
using System.Web.Mvc;

namespace MyMvcApp.Controllers
{
    [Authorize]
    public class HomeController : Controller
    {
        // GET: Home/Index
        public async Task<ActionResult> Index()
        {
            try
            {
                // Access Microsoft Graph using extension method
                var graphClient = this.GetGraphServiceClient();
                var user = await graphClient.Me.GetAsync();

                ViewBag.UserName = user.DisplayName;
                ViewBag.Email = user.Mail ?? user.UserPrincipalName;
                ViewBag.JobTitle = user.JobTitle;

                return View();
            }
            catch (MsalUiRequiredException)
            {
                // Incremental consent required
                return new ChallengeResult();
            }
            catch (Exception ex)
            {
                return View("Error", new ErrorViewModel { Message = ex.Message });
            }
        }

        // GET: Home/Profile
        public async Task<ActionResult> Profile()
        {
            var graphClient = this.GetGraphServiceClient();

            // Get user profile
            var user = await graphClient.Me
                .GetAsync(requestConfig => requestConfig.QueryParameters.Select = new[] { "displayName", "mail", "jobTitle", "department" });

            return View(user);
        }

        // GET: Home/Photo
        public async Task<ActionResult> Photo()
        {
            var graphClient = this.GetGraphServiceClient();

            try
            {
                // Get user photo
                var photoStream = await graphClient.Me.Photo.Content.GetAsync();
                return File(photoStream, "image/jpeg");
            }
            catch (ServiceException ex) when (ex.StatusCode == System.Net.HttpStatusCode.NotFound)
            {
                return File(Server.MapPath("~/Content/images/default-user.png"), "image/png");
            }
        }
    }
}
```

#### Web API コントローラーを統合する

次の例は、ApiController 拡張メソッドを使用してダウンストリーム API を呼び出す方法を示しています。

```csharp
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.OWIN;
using Microsoft.Identity.Abstractions;
using System.Threading.Tasks;
using System.Web.Http;

namespace MyWebApi.Controllers
{
    [Authorize]
    [RoutePrefix("api/todos")]
    public class TodoController : ApiController
    {
        // GET: api/todos
        [HttpGet]
        [Route("")]
        public async Task<IHttpActionResult> GetTodos()
        {
            try
            {
                // Call downstream API using extension method
                var downstreamApi = this.GetDownstreamApi();

                var todos = await downstreamApi.GetForUserAsync<List<TodoItem>>(
                    "TodoListService",
                    options =>
                    {
                        options.RelativePath = "api/todolist";
                    });

                return Ok(todos);
            }
            catch (MsalUiRequiredException)
            {
                return Unauthorized();
            }
            catch (HttpRequestException ex)
            {
                return InternalServerError(ex);
            }
        }

        // POST: api/todos
        [HttpPost]
        [Route("")]
        public async Task<IHttpActionResult> CreateTodo([FromBody] TodoItem todo)
        {
            var downstreamApi = this.GetDownstreamApi();

            var createdTodo = await downstreamApi.PostForUserAsync<TodoItem, TodoItem>(
                "TodoListService",
                todo,
                options =>
                {
                    options.RelativePath = "api/todolist";
                });

            return Created($"api/todos/{createdTodo.Id}", createdTodo);
        }
    }
}
```

### Microsoft Graph を呼び出す

`GraphServiceClient`を使用して、コントローラーからMicrosoft Graphデータを操作します。

#### Microsoft Graph クライアントを設定する

Microsoft Graph クライアントは、次の呼び出しで `Startup.Auth.cs` で既に構成されています。

```csharp
services.AddMicrosoftGraph();
```

#### コントローラーで GraphServiceClient を使用する

次の例は、MVC コントローラーでの一般的なMicrosoft Graph操作を示しています。

```csharp
[Authorize]
public class GraphController : Controller
{
    public async Task<ActionResult> MyProfile()
    {
        var graphClient = this.GetGraphServiceClient();
        var user = await graphClient.Me.GetAsync();

        return View(user);
    }

    public async Task<ActionResult> MyManager()
    {
        var graphClient = this.GetGraphServiceClient();
        var manager = await graphClient.Me.Manager.GetAsync();

        return View(manager);
    }

    public async Task<ActionResult> MyDirectReports()
    {
        var graphClient = this.GetGraphServiceClient();
        var directReports = await graphClient.Me.DirectReports.GetAsync();

        return View(directReports.Value);
    }

    public async Task<ActionResult> SendEmail([FromBody] EmailMessage message)
    {
        var graphClient = this.GetGraphServiceClient();

        var email = new Message
        {
            Subject = message.Subject,
            Body = new ItemBody
            {
                ContentType = BodyType.Text,
                Content = message.Body
            },
            ToRecipients = new[]
            {
                new Recipient
                {
                    EmailAddress = new EmailAddress
                    {
                        Address = message.To
                    }
                }
            }
        };

        await graphClient.Me.SendMail.PostAsync(new SendMailPostRequestBody
        {
            Message = email
        });

        return RedirectToAction("Index");
    }
}
```

### ダウンストリーム API を呼び出す

コントローラーからのトークンの自動取得を使用してダウンストリーム API を登録して呼び出します。

#### ダウンストリーム API を構成する

次のコードを使用して、 `Startup.Auth.cs` のダウンストリーム API を登録します。

```csharp
services.AddDownstreamApi("TodoListService", configuration.GetSection("DownstreamApi:TodoListService"));
```

`Web.config`に対応する設定を追加します。

```xml
<add key="DownstreamApi:TodoListService:BaseUrl" value="https://localhost:44351" />
<add key="DownstreamApi:TodoListService:Scopes" value="api://todo-api-client-id/.default" />
```

#### コントローラーで IDownstreamApi を使用する

次の例は、MVC コントローラーからダウンストリーム API に対して CRUD 操作を実行する方法を示しています。

```csharp
[Authorize]
public class TodoController : Controller
{
    // GET all todos
    public async Task<ActionResult> Index()
    {
        var downstreamApi = this.GetDownstreamApi();

        var todos = await downstreamApi.GetForUserAsync<List<TodoItem>>(
            "TodoListService",
            options =>
            {
                options.RelativePath = "api/todolist";
            });

        return View(todos);
    }

    // GET specific todo
    public async Task<ActionResult> Details(int id)
    {
        var downstreamApi = this.GetDownstreamApi();

        var todo = await downstreamApi.GetForUserAsync<TodoItem>(
            "TodoListService",
            options =>
            {
                options.RelativePath = $"api/todolist/{id}";
            });

        return View(todo);
    }

    // POST new todo
    [HttpPost]
    public async Task<ActionResult> Create(TodoItem todo)
    {
        var downstreamApi = this.GetDownstreamApi();

        var createdTodo = await downstreamApi.PostForUserAsync<TodoItem, TodoItem>(
            "TodoListService",
            todo,
            options =>
            {
                options.RelativePath = "api/todolist";
            });

        return RedirectToAction("Index");
    }

    // PUT update todo
    [HttpPost]
    public async Task<ActionResult> Edit(int id, TodoItem todo)
    {
        var downstreamApi = this.GetDownstreamApi();

        await downstreamApi.CallApiForUserAsync(
            "TodoListService",
            options =>
            {
                options.HttpMethod = HttpMethod.Put;
                options.RelativePath = $"api/todolist/{id}";
                options.RequestBody = todo;
            });

        return RedirectToAction("Index");
    }

    // DELETE todo
    [HttpPost]
    public async Task<ActionResult> Delete(int id)
    {
        var downstreamApi = this.GetDownstreamApi();

        await downstreamApi.CallApiForUserAsync(
            "TodoListService",
            options =>
            {
                options.HttpMethod = HttpMethod.Delete;
                options.RelativePath = $"api/todolist/{id}";
            });

        return RedirectToAction("Index");
    }
}
```

### サンプル アプリケーションを調べる

次のサンプルを使用して Microsoft.Identity.Web.OWIN の動作を確認してください。

#### 公式のMicrosoftサンプルを確認する

次の表は、Microsoft.Identity.Web.OWIN の統合を示す公式サンプルをリストしています。

| サンプル | 説明 |
| --- | --- |
| [ms-identity-aspnet-webapp-openidconnect](https://github.com/Azure-Samples/ms-identity-aspnet-webapp-openidconnect) | Microsoft.Identity.Web.OWINを使用したASP.NET MVCアプリケーション |
| 重要ファイル | `App_Start/Startup.Auth.cs`、`Controllers/HomeController.cs` |

次のコマンドを使用してサンプルを複製して実行します。

```bash
git clone https://github.com/Azure-Samples/ms-identity-aspnet-webapp-openidconnect
cd ms-identity-aspnet-webapp-openidconnect
# Update Web.config with your Microsoft Entra app registration
# Run in Visual Studio
```

### ベスト プラクティスに従う

Microsoft.Identity.Web.OWINを使用してアプリケーションを構築する際には、これらの推奨されるパターンを適用して、一般的な間違いを回避してください。

#### 推奨されるパターンを適用する

**1. 運用環境で分散キャッシュを使用する:**

```csharp
//  Production
services.AddDistributedTokenCaches(cacheServices =>
{
    cacheServices.AddDistributedSqlServerCache(options =>
    {
        options.ConnectionString = ConfigurationManager.ConnectionStrings["TokenCache"].ConnectionString;
        options.SchemaName = "dbo";
        options.TableName = "TokenCache";
        options.DefaultSlidingExpiration = TimeSpan.FromMinutes(90);
    });
});
```

**2. 増分同意を適切に処理します。**

```csharp
try
{
    var graphClient = this.GetGraphServiceClient();
    var user = await graphClient.Me.GetAsync();
}
catch (MsalUiRequiredException)
{
    // User needs to consent to additional scopes
    return new ChallengeResult();
}
```

**3. トラブルシューティングに関連付け ID を使用します。**

```csharp
var downstreamApi = this.GetDownstreamApi();
var correlationId = Guid.NewGuid();

var result = await downstreamApi.GetForUserAsync<Todo>(
    "TodoListService",
    options =>
    {
        options.RelativePath = $"api/todolist/{id}";
        options.TokenAcquisitionOptions = new TokenAcquisitionOptions
        {
            CorrelationId = correlationId
        };
    });
```

**4. 適切なエラー処理を実装します。**

```csharp
try
{
    // Call API
}
catch (MsalUiRequiredException)
{
    return new ChallengeResult();
}
catch (HttpRequestException ex)
{
    logger.Error($"API call failed: {ex.Message}");
    return View("Error");
}
```

#### 一般的な間違いを避ける

**1. Web ファームにメモリ内キャッシュを使用しないでください。**

```csharp
//  Wrong for load-balanced scenarios
services.AddDistributedTokenCaches(cacheServices =>
{
    cacheServices.AddDistributedMemoryCache();
});

//  Correct
services.AddDistributedTokenCaches(cacheServices =>
{
    cacheServices.AddDistributedSqlServerCache(/* ... */);
});
```

**2. 構成をハードコードしないでください。**

```csharp
//  Wrong
ClientId = "your-client-id-here"

//  Correct
ClientId = ConfigurationManager.AppSettings["AzureAd:ClientId"]
```

**3. トークンの有効期限を無視しないでください。**

```csharp
//  Microsoft.Identity.Web.OWIN handles this automatically
// No manual token refresh needed!
```

### 一般的な問題のトラブルシューティング

セットアップと実行時に発生する一般的な問題については、次の解決策を確認してください。

#### 一般的な問題を解決

**問題 1: "IAuthorizationHeaderProvider が見つかりません"**

**ソリューション：**`OwinTokenAcquirerFactory`が`Startup.Auth.cs`に登録されていることを確認します。

```csharp
var tokenAcquirerFactory = TokenAcquirerFactory.GetDefaultInstance();
tokenAcquirerFactory.Build(serviceProvider);
app.Use<OwinTokenAcquisitionMiddleware>(tokenAcquirerFactory);
```

**問題 2: "GraphServiceClient が見つかりません"**

**ソリューション：**`AddMicrosoftGraph()`に`Startup.Auth.cs`を追加します。

```csharp
services.AddMicrosoftGraph();
```

**問題 3: トークン キャッシュが保持されない**

**ソリューション：** 分散キャッシュの構成を確認します。

```csharp
services.AddDistributedTokenCaches(cacheServices =>
{
    cacheServices.AddDistributedSqlServerCache(options =>
    {
        // Ensure connection string is correct
        options.ConnectionString = ConfigurationManager.ConnectionStrings["TokenCache"].ConnectionString;
    });
});
```

### 関連コンテンツを調べる

関連する機能とシナリオの詳細を確認します。

- [MSAL.NET とMicrosoft。Identity.Web](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/msal-dotnet-framework)
- [ASP.NET Framework の概要](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/aspnet-framework)
- [認可](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/authorization)
- [ダウンストリーム API の呼び出し](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/overview)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/getting-started/daemon-app"} -->
## デーモン アプリケーションとエージェント ID に関する Microsoft.Identity.Web

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/daemon-app
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoftを使用して保護された API を呼び出すデーモン アプリケーション、バックグラウンド サービス、自律エージェントを構築する方法について説明します。Identity.Web。

この記事では、Microsoftを使用してデーモン アプリケーション、バックグラウンド サービス、自律エージェントを構築します。Identity.Web。 これらのアプリケーションは、ユーザーの操作なしで実行され、 **アプリケーション ID** (クライアント資格情報) または **エージェント ID を**使用して認証されます。

### サポートされているシナリオを理解する

Microsoft。Identity.Web では、次の 3 種類の非対話型アプリケーションがサポートされています。

| **シナリオ** | **認証の種類** | **トークンの種類** | **ユースケース(事例)** |
| --- | --- | --- | --- |
| **Standard デーモン** | クライアント資格情報 (シークレット/証明書) | アプリ専用アクセス トークン | バックグラウンド サービス、スケジュールされたジョブ、データ処理 |
| **自律エージェント** | クライアント資格情報を使用するエージェント識別 | エージェントのアプリ専用アクセス トークン | Copilotエージェント、自律的にエージェントIDを代理して動作するサービス。 (通常、保護された Web API の場合) |
| **エージェント ユーザー ID** | エージェント ユーザー ID | クライアント資格情報を持つエージェント ユーザー ID | エージェント ユーザー ID に代わって動作する自律サービス。 (通常、保護された Web API の場合) |

### 概要

#### 前提条件

開始する前に、以下の項目があることを確認します:

- .NET 8.0 以降
- Microsoft Entra で、**クライアント資格情報**（クライアントシークレットまたは証明書）を使用してアプリを登録する
- エージェント シナリオの場合: Microsoft Entra テナントで設定されたエージェントの識別情報

#### パッケージをインストールする

必要な NuGet パッケージをプロジェクトに追加します。

```bash
dotnet add package Microsoft.Identity.Web
dotnet add package Microsoft.Extensions.Hosting
```

#### 構成方法を選択する

Microsoft。Identity.Web には、デーモン アプリケーションを構成する 2 つの方法があります。

##### オプション 1: TokenAcquirerFactory (単純なシナリオに推奨)

**次の場合に最適です。** クイック プロトタイプ、コンソール アプリ、テスト、単純なデーモン サービス。

次のコードでは、`TokenAcquirerFactory`を作成し、ダウンストリーム API とMicrosoft Graphを構成し、Graph APIを呼び出します。

```csharp
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;

// Get the token acquirer factory instance
var tokenAcquirerFactory = TokenAcquirerFactory.GetDefaultInstance();

// Configure downstream API and Microsoft Graph (optional)
tokenAcquirerFactory.Services.AddDownstreamApis(
    tokenAcquirerFactory.Configuration.GetSection("DownstreamApis"))
    .AddMicrosoftGraph();

var serviceProvider = tokenAcquirerFactory.Build();

// Call Microsoft Graph
var graphClient = serviceProvider.GetRequiredService<GraphServiceClient>();
var users = await graphClient.Users.GetAsync();
```

**長所:**

- 最小定型コード
- 自動的に読み込まれる `appsettings.json`
- 単純なシナリオに最適
- 1 行の初期化

**欠点：**

- 並列 (シングルトン) で実行されているテストには適していません

##### オプション 2: Full ServiceCollection (運用環境に推奨)

**次の場合に最適です。** 運用アプリケーション、複雑なシナリオ、依存関係の挿入、テスト可能性。

次のコードでは、.NET 汎用ホストを使用して、認証、トークン取得、キャッシュ、およびバックグラウンド サービスを構成します。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Identity.Web;

var host = Host.CreateDefaultBuilder(args)
    .ConfigureServices((context, services) =>
    {
        // Configure authentication
        services.Configure<MicrosoftIdentityApplicationOptions>(
            context.Configuration.GetSection("AzureAd"));

        // Add token acquisition (true = singleton lifetime)
        services.AddTokenAcquisition(true);

        // Add token cache (in-memory for development)
        services.AddInMemoryTokenCaches();

        // Add HTTP client for API calls
        services.AddHttpClient();

        // Add Microsoft Graph (optional)
        services.AddMicrosoftGraph();

        // Add your background service
        services.AddHostedService<DaemonWorker>();
    })
    .Build();

await host.RunAsync();
```

**長所:**

- 構成プロバイダーを完全に制御する
- コンストラクターの挿入によるテスト性の向上
- ASP.NET Core ホスティング モデルとの統合
- 複雑なシナリオ (複数の認証スキーム) をサポートします
- 運用対応アーキテクチャ
- 並列テスト実行をサポートします (テストごとに分離されたサービス プロバイダー)

注

`true`で`AddTokenAcquisition(true)`パラメーターは、サービスがシングルトン (アプリの有効期間の**単一**インスタンス) として登録されていることを意味します。 Web アプリケーションでスコープ付き有効期間に `false` を使用します。

>
> **推薦：** プロトタイプとシングルスレッド テストの `TokenAcquirerFactory` から始めます。 運用アプリケーションをビルドするとき、または並列テストを実行する場合は、完全な `ServiceCollection` パターンに移行します。

### 標準デーモン アプリケーションを構成する

標準デーモン アプリケーションは **、クライアント資格情報 (クライアント** シークレットまたは証明書) を使用して認証し、API を呼び出す **アプリ専用アクセス トークン** を取得します。

#### 認証設定を構成する

**appsettings.json** ファイルに次の構成を追加します。 クライアント シークレットまたは証明書 (運用環境に推奨) を使用できます。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",

    "ClientSecret": "your-client-secret",

    "ClientCredentials": [
      // Option 1: Client Secret
      {
        "SourceType": "ClientSecret",
        "ClientSecret": "your-client-secret",
      },
      // Option 2: Certificate (recommended for production)
      {
        "SourceType": "StoreWithDistinguishedName",
        "CertificateStorePath": "CurrentUser/My",
        "CertificateDistinguishedName": "CN=DaemonAppCert"
      }
      // More options: https://aka.ms/ms-id-web/client-credentials
    ]
  }
}
```

**大事な：** 出力ディレクトリにコピーするように `appsettings.json` を設定します。 `.csproj` ファイルに次を追加します。

```xml
<ItemGroup>
  <None Update="appsettings.json">
    <CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>
  </None>
</ItemGroup>
```

ASP.NET Coreアプリケーションはこのファイルを自動的にコピーしますが、デーモン アプリ (および OWIN アプリ) はコピーしません。

#### サービス構成を設定する

次の**Program.cs** コードは、Microsoft Identity オプション、トークン取得、キャッシング、ホストされたバックグラウンド サービスを登録します。

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Identity.Web;

var host = Host.CreateDefaultBuilder(args)
    .ConfigureServices((context, services) =>
    {
        IConfiguration configuration = context.Configuration;

        // Configure Microsoft Identity options
        services.Configure<MicrosoftIdentityApplicationOptions>(
            configuration.GetSection("AzureAd"));

        // Add token acquisition (true = singleton)
        services.AddTokenAcquisition(true);

        // Add token cache
        services.AddInMemoryTokenCaches(); // For development
        // services.AddDistributedTokenCaches(); // For production

        // Add HTTP client
        services.AddHttpClient();

        // Add Microsoft Graph SDK (optional)
        services.AddMicrosoftGraph();

        // Add your background service
        services.AddHostedService<DaemonWorker>();
    })
    .Build();

await host.RunAsync();
```

#### Microsoft Graph を呼び出す

次の **DaemonWorker.cs** クラスでは、Graph SDK を使用して、定期的なスケジュールでユーザーを一覧表示します。

```csharp
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using Microsoft.Graph;
using Microsoft.Identity.Abstractions;

public class DaemonWorker : BackgroundService
{
    private readonly GraphServiceClient _graphClient;
    private readonly ILogger<DaemonWorker> _logger;

    public DaemonWorker(
        GraphServiceClient graphClient,
        ILogger<DaemonWorker> logger)
    {
        _graphClient = graphClient;
        _logger = logger;
    }

    protected override async Task ExecuteAsync(CancellationToken stoppingToken)
    {
        while (!stoppingToken.IsCancellationRequested)
        {
            try
            {
                // Call Microsoft Graph with app-only permissions
                var users = await _graphClient.Users
                    .GetAsync(cancellationToken: stoppingToken);

                _logger.LogInformation($"Found {users?.Value?.Count} users");
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error calling Microsoft Graph");
            }

            await Task.Delay(TimeSpan.FromMinutes(5), stoppingToken);
        }
    }
}
```

#### IAuthorizationHeaderProvider を使用する

HTTP 呼び出しをより詳細に制御するには、 `IAuthorizationHeaderProvider` を使用して承認ヘッダーを手動で作成します。

```csharp
using Microsoft.Identity.Abstractions;

public class DaemonService
{
    private readonly IAuthorizationHeaderProvider _authProvider;
    private readonly HttpClient _httpClient;

    public DaemonService(
        IAuthorizationHeaderProvider authProvider,
        IHttpClientFactory httpClientFactory)
    {
        _authProvider = authProvider;
        _httpClient = httpClientFactory.CreateClient();
    }

    public async Task<string> CallApiAsync()
    {
        // Get authorization header for app-only access
        string authHeader = await _authProvider
            .CreateAuthorizationHeaderForAppAsync(
                scopes: "https://graph.microsoft.com/.default");

        // Add to HTTP request
        _httpClient.DefaultRequestHeaders.Clear();
        _httpClient.DefaultRequestHeaders.Add("Authorization", authHeader);

        var response = await _httpClient.GetStringAsync(
            "https://graph.microsoft.com/v1.0/users");

        return response;
    }
}
```

[ダウンストリーム API の呼び出し](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/overview)を参照して、Microsoft Identity Web がダウンストリーム API を呼び出す方法のすべてについて学んでください。

### 自律エージェントの構成 (エージェント ID)

自律エージェントは **、エージェント ID を** 使用してアプリ専用トークンを取得します。 このパターンは、Copilotシナリオや自律サービスに役立ちます。

注

Microsoftでは、ダウンストリーム API を呼び出すエージェントは、エージェントがアプリ トークンを取得した場合でも、保護された Web API 内からそうすることをお勧めします。

#### エージェント サービスを構成する

次のコードでは、インメモリ構成を使用して、認証、トークン取得、およびエージェント ID のサポートを設定します。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Configuration;
using Microsoft.Identity.Web;

var services = new ServiceCollection();

// Configuration
var configuration = new ConfigurationBuilder()
    .AddInMemoryCollection(new Dictionary<string, string?>
    {
        ["AzureAd:Instance"] = "https://login.microsoftonline.com/",
        ["AzureAd:TenantId"] = "your-tenant-id",
        ["AzureAd:ClientId"] = "your-agent-app-client-id",
        ["AzureAd:ClientCredentials:0:SourceType"] = "StoreWithDistinguishedName",
        ["AzureAd:ClientCredentials:0:CertificateStorePath"] = "CurrentUser/My",
        ["AzureAd:ClientCredentials:0:CertificateDistinguishedName"] = "CN=YourCert"
    })
    .Build();

services.AddSingleton<IConfiguration>(configuration);

// Configure Microsoft Identity
services.Configure<MicrosoftIdentityApplicationOptions>(
    configuration.GetSection("AzureAd"));

services.AddTokenAcquisition(true);
services.AddInMemoryTokenCaches();
services.AddHttpClient();
services.AddMicrosoftGraph();

// Add agent identities support
services.AddAgentIdentities();

var serviceProvider = services.BuildServiceProvider();
```

#### エージェント ID を使用してトークンを取得する

エージェント サービスを構成した後、`IAuthorizationHeaderProvider` または Microsoft Graph SDK を使用してトークンを取得します。

```csharp
using Microsoft.Identity.Abstractions;
using Microsoft.Graph;

// Your agent identity GUID
string agentIdentityId = "d84da24a-2ea2-42b8-b5ab-8637ec208024";

// Option 1: Using IAuthorizationHeaderProvider
IAuthorizationHeaderProvider authProvider =
    serviceProvider.GetRequiredService<IAuthorizationHeaderProvider>();

var options = new AuthorizationHeaderProviderOptions()
    .WithAgentIdentity(agentIdentityId);

string authHeader = await authProvider.CreateAuthorizationHeaderForAppAsync(
    scopes: "https://graph.microsoft.com/.default",
    options);

// Option 2: Using Microsoft Graph SDK
GraphServiceClient graphClient =
    serviceProvider.GetRequiredService<GraphServiceClient>();

var applications = await graphClient.Applications.GetAsync(request =>
{
    request.Options.WithAuthenticationOptions(authOptions =>
    {
        authOptions.WithAgentIdentity(agentIdentityId);
    });
});
```

#### 完全な自律エージェントの例を確認する

次のクラスは、エージェント ID トークンの取得とGraph API呼び出しを再利用可能なサービスにラップします。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Configuration;
using Microsoft.Graph;
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;

public class AutonomousAgentService
{
    private readonly GraphServiceClient _graphClient;
    private readonly IAuthorizationHeaderProvider _authProvider;
    private readonly string _agentIdentityId;

    public AutonomousAgentService(
        string agentIdentityId,
        IServiceProvider serviceProvider)
    {
        _agentIdentityId = agentIdentityId;
        _graphClient = serviceProvider.GetRequiredService<GraphServiceClient>();
        _authProvider = serviceProvider.GetRequiredService<IAuthorizationHeaderProvider>();
    }

    public async Task<string> GetAuthorizationHeaderAsync()
    {
        var options = new AuthorizationHeaderProviderOptions()
            .WithAgentIdentity(_agentIdentityId);

        return await _authProvider.CreateAuthorizationHeaderForAppAsync(
            "https://graph.microsoft.com/.default",
            options);
    }

    public async Task<IEnumerable<Application>> ListApplicationsAsync()
    {
        var apps = await _graphClient.Applications.GetAsync(request =>
        {
            request.Options.WithAuthenticationOptions(options =>
            {
                options.WithAgentIdentity(_agentIdentityId);
            });
        });

        return apps?.Value ?? Enumerable.Empty<Application>();
    }
}
```

### エージェント ユーザー ID の構成

エージェント ユーザー ID を使用すると、エージェントは委任されたアクセス許可を持つ **エージェント ユーザーに代わって** 動作できます。 このパターンは、独自のメールボックスまたはその他のユーザー スコープ リソースを必要とするエージェントに使用します。

#### 前提条件

エージェント ユーザー ID を使用するには、次のものが必要です。

- Microsoft Entra IDに登録されているエージェント ブループリント
- エージェント識別子が作成され、エージェント アプリケーションにリンクされました
- エージェント ID に関連付けられているエージェント ユーザー ID

#### エージェント ユーザー サービスを構成する

次のコードでは、証明書資格情報を使用してエージェント アプリケーション ID を構成し、必要なサービスを登録します。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Identity.Web;
using System.Security.Cryptography.X509Certificates;

var services = new ServiceCollection();

// Configure agent application
services.Configure<MicrosoftIdentityApplicationOptions>(options =>
{
    options.Instance = "https://login.microsoftonline.com/";
    options.TenantId = "your-tenant-id";
    options.ClientId = "your-agent-app-client-id";

    // Use certificate for agent authentication
    options.ClientCredentials = new[]
    {
        CertificateDescription.FromStoreWithDistinguishedName(
            "CN=YourCertificate",
            StoreLocation.CurrentUser,
            StoreName.My)
    };
});

// Add services (true = singleton)
services.AddSingleton<IConfiguration>(new ConfigurationBuilder().Build());
services.AddTokenAcquisition(true);
services.AddInMemoryTokenCaches();
services.AddHttpClient();
services.AddMicrosoftGraph();
services.AddAgentIdentities();

var serviceProvider = services.BuildServiceProvider();
```

#### エージェント ID を使用してユーザー トークンを取得する

ターゲット ユーザーは UPN またはオブジェクト ID で識別できます。

##### ユーザー名（UPN）による

```csharp
using Microsoft.Identity.Abstractions;
using Microsoft.Graph;

string agentIdentityId = "your-agent-identity-id";
string userUpn = "user@yourtenant.onmicrosoft.com";

// Get authorization header
IAuthorizationHeaderProvider authProvider =
    serviceProvider.GetRequiredService<IAuthorizationHeaderProvider>();

var options = new AuthorizationHeaderProviderOptions()
    .WithAgentUserIdentity(
        agentApplicationId: agentIdentityId,
        username: userUpn);

string authHeader = await authProvider.CreateAuthorizationHeaderForUserAsync(
    scopes: new[] { "https://graph.microsoft.com/.default" },
    options);

// Or use Microsoft Graph SDK
GraphServiceClient graphClient =
    serviceProvider.GetRequiredService<GraphServiceClient>();

var me = await graphClient.Me.GetAsync(request =>
{
    request.Options.WithAuthenticationOptions(options =>
        options.WithAgentUserIdentity(agentIdentityId, userUpn));
});
```

##### ユーザー オブジェクト ID による

```csharp
string agentIdentityId = "your-agent-identity-id";
Guid userObjectId = Guid.Parse("user-object-id");

var options = new AuthorizationHeaderProviderOptions()
    .WithAgentUserIdentity(
        agentApplicationId: agentIdentityId,
        userId: userObjectId);

string authHeader = await authProvider.CreateAuthorizationHeaderForUserAsync(
    scopes: new[] { "https://graph.microsoft.com/.default" },
    options);

// With Graph SDK
var me = await graphClient.Me.GetAsync(request =>
{
    request.Options.WithAuthenticationOptions(options =>
        options.WithAgentUserIdentity(agentIdentityId, userObjectId));
});
```

#### ClaimsPrincipal を使用してトークンをキャッシュする

パフォーマンスを向上させるには、 `ClaimsPrincipal` インスタンスを渡してユーザー トークンをキャッシュします。 最初の呼び出しでは、プリンシパルに `uid` 要求と `utid` 要求が設定されます。後続の呼び出しでは、キャッシュされたトークンが再利用されます。

```csharp
using System.Security.Claims;
using Microsoft.Identity.Abstractions;

// First call - creates cache entry
ClaimsPrincipal userPrincipal = new ClaimsPrincipal();

string authHeader = await authProvider.CreateAuthorizationHeaderForUserAsync(
    scopes: new[] { "https://graph.microsoft.com/.default" },
    options,
    userPrincipal);

// ClaimsPrincipal now has uid and utid claims for caching
bool hasUserId = userPrincipal.HasClaim(c => c.Type == "uid");
bool hasTenantId = userPrincipal.HasClaim(c => c.Type == "utid");

// Subsequent calls - uses cache
authHeader = await authProvider.CreateAuthorizationHeaderForUserAsync(
    scopes: new[] { "https://graph.microsoft.com/.default" },
    options,
    userPrincipal); // Reuse the same principal
```

#### テナントをオーバーライドする

マルチテナント シナリオでは、実行時にテナントをオーバーライドできます。 これは、アプリが `"common"` で構成されているが、特定のテナントをターゲットにする必要がある場合に便利です。

```csharp
var options = new AuthorizationHeaderProviderOptions()
    .WithAgentUserIdentity(agentIdentityId, userUpn);

// Override tenant (useful when app is configured with "common")
options.AcquireTokenOptions.Tenant = "specific-tenant-id";

string authHeader = await authProvider.CreateAuthorizationHeaderForUserAsync(
    scopes: new[] { "https://graph.microsoft.com/.default" },
    options);

// With Graph SDK
var me = await graphClient.Me.GetAsync(request =>
{
    request.Options.WithAuthenticationOptions(options =>
    {
        options.WithAgentUserIdentity(agentIdentityId, userUpn);
        options.AcquireTokenOptions.Tenant = "specific-tenant-id";
    });
});
```

#### 完全なエージェント ユーザー ID の例を確認する

次のクラスは、エージェント ユーザー ID を使用してユーザー プロファイルと承認ヘッダーを取得するメソッドを提供します。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Graph;
using Microsoft.Identity.Abstractions;
using System.Security.Claims;

public class AgentUserService
{
    private readonly IAuthorizationHeaderProvider _authProvider;
    private readonly GraphServiceClient _graphClient;
    private readonly string _agentIdentityId;

    public AgentUserService(
        string agentIdentityId,
        IServiceProvider serviceProvider)
    {
        _agentIdentityId = agentIdentityId;
        _authProvider = serviceProvider.GetRequiredService<IAuthorizationHeaderProvider>();
        _graphClient = serviceProvider.GetRequiredService<GraphServiceClient>();
    }

    public async Task<User> GetUserProfileAsync(string userUpn)
    {
        var me = await _graphClient.Me.GetAsync(request =>
        {
            request.Options.WithAuthenticationOptions(options =>
                options.WithAgentUserIdentity(_agentIdentityId, userUpn));
        });

        return me!;
    }

    public async Task<User> GetUserProfileByIdAsync(Guid userObjectId)
    {
        var me = await _graphClient.Me.GetAsync(request =>
        {
            request.Options.WithAuthenticationOptions(options =>
                options.WithAgentUserIdentity(_agentIdentityId, userObjectId));
        });

        return me!;
    }

    public async Task<string> GetAuthHeaderForUserAsync(
        string userUpn,
        ClaimsPrincipal? cachedPrincipal = null)
    {
        var options = new AuthorizationHeaderProviderOptions()
            .WithAgentUserIdentity(_agentIdentityId, userUpn);

        return await _authProvider.CreateAuthorizationHeaderForUserAsync(
            scopes: new[] { "https://graph.microsoft.com/.default" },
            options,
            cachedPrincipal ?? new ClaimsPrincipal());
    }
}
```

### 再利用可能なサービス構成を作成する

#### 拡張メソッドを定義する

アプリケーション全体でエージェント ID 構成をカプセル化する再利用可能な拡張メソッドを作成します。

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.TokenCacheProviders.InMemory;

public static class ServiceCollectionExtensions
{
    public static IServiceProvider ConfigureServicesForAgentIdentities(
        this IServiceCollection services,
        IConfiguration configuration)
    {
        // Add configuration
        services.AddSingleton(configuration);

        // Configure Microsoft Identity options
        services.Configure<MicrosoftIdentityApplicationOptions>(
            configuration.GetSection("AzureAd"));

        services.AddTokenAcquisition(true);

        // Add token caching
        services.AddInMemoryTokenCaches();

        // Add HTTP client
        services.AddHttpClient();

        // Add Microsoft Graph (optional)
        services.AddMicrosoftGraph();

        // Add agent identities support
        services.AddAgentIdentities();

        return services.BuildServiceProvider();
    }
}
```

#### 拡張メソッドを使用する

拡張メソッドを呼び出して、1 行でサービスを構成します。

```csharp
var services = new ServiceCollection();
var configuration = new ConfigurationBuilder()
    .AddJsonFile("appsettings.json")
    .Build();

var serviceProvider = services.ConfigureServicesForAgentIdentities(configuration);
```

### API の呼び出し

このセクションでは、3 つの認証パターンをそれぞれ使用して API を呼び出す方法を示します。

#### Microsoft Graph を呼び出す

次の例では、標準デーモン、自律エージェント、およびエージェント ユーザー ID としてMicrosoft Graphを呼び出す方法を示します。

```csharp
using Microsoft.Graph;

GraphServiceClient graphClient =
    serviceProvider.GetRequiredService<GraphServiceClient>();

// Standard daemon (app-only)
var users = await graphClient.Users.GetAsync();

// Autonomous agent (app-only with agent identity)
var apps = await graphClient.Applications.GetAsync(request =>
{
    request.Options.WithAuthenticationOptions(options =>
    {
        options.WithAgentIdentity("agent-identity-id");
        options.RequestAppToken = true;
    });
});

// Agent user identity (delegated with user context)
var me = await graphClient.Me.GetAsync(request =>
{
    request.Options.WithAuthenticationOptions(options =>
        options.WithAgentUserIdentity("agent-identity-id", "user@tenant.com"));
});
```

#### IDownstreamApi を使用してカスタム API を呼び出す

`IDownstreamApi`を使用して、次の 3 つの認証パターンのいずれかで独自の保護された API を呼び出します。

```csharp
using Microsoft.Identity.Abstractions;

IDownstreamApi downstreamApi =
    serviceProvider.GetRequiredService<IDownstreamApi>();

// Standard daemon
var result = await downstreamApi.GetForAppAsync<ApiResponse>(
    serviceName: "MyApi",
    options => options.RelativePath = "api/data");

// With agent identity
var result = await downstreamApi.GetForAppAsync<ApiResponse>(
    serviceName: "MyApi",
    options =>
    {
        options.RelativePath = "api/data";
        options.WithAgentIdentity("agent-identity-id");
    });

// Agent user identity
var result = await downstreamApi.GetForUserAsync<ApiResponse>(
    serviceName: "MyApi",
    options =>
    {
        options.RelativePath = "api/data";
        options.WithAgentUserIdentity("agent-identity-id", "user@tenant.com");
    });
```

#### 手動の HTTP 呼び出しを行う

HTTP 要求を完全に制御する必要がある場合は、 `IAuthorizationHeaderProvider` を直接使用します。

```csharp
using Microsoft.Identity.Abstractions;

IAuthorizationHeaderProvider authProvider =
    serviceProvider.GetRequiredService<IAuthorizationHeaderProvider>();

HttpClient httpClient = new HttpClient();

// Standard daemon
string authHeader = await authProvider.CreateAuthorizationHeaderForAppAsync(
    "https://graph.microsoft.com/.default");

httpClient.DefaultRequestHeaders.Add("Authorization", authHeader);
var response = await httpClient.GetStringAsync("https://graph.microsoft.com/v1.0/users");

// With agent identity
var options = new AuthorizationHeaderProviderOptions()
    .WithAgentIdentity("agent-identity-id");

authHeader = await authProvider.CreateAuthorizationHeaderForAppAsync(
    "https://graph.microsoft.com/.default",
    options);

// Agent user identity
var userOptions = new AuthorizationHeaderProviderOptions()
    .WithAgentUserIdentity("agent-identity-id", "user@tenant.com");

authHeader = await authProvider.CreateAuthorizationHeaderForUserAsync(
    new[] { "https://graph.microsoft.com/.default" },
    userOptions);
```

### トークン キャッシュの構成

環境に基づいてキャッシュ戦略を選択します。

#### 開発: メモリ内キャッシュ

ローカルの開発とテストには、メモリ内キャッシュを使用します。

```csharp
services.AddInMemoryTokenCaches();
```

#### プロダクション: 分散キャッシュ

運用環境では、分散キャッシュを使用して、アプリの再起動とスケールアウト インスタンス間でトークンを保持します。

##### SQL Server

SQL Server テーブルにトークンを格納します。

```csharp
services.AddDistributedSqlServerCache(options =>
{
    options.ConnectionString = configuration["ConnectionStrings:TokenCache"];
    options.SchemaName = "dbo";
    options.TableName = "TokenCache";
});
services.AddDistributedTokenCaches();
```

##### Redis

Redis を使用して、高パフォーマンスの分散トークン キャッシュを行います。

```csharp
services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = configuration["Redis:ConnectionString"];
    options.InstanceName = "TokenCache_";
});
services.AddDistributedTokenCaches();
```

##### Cosmos DB

グローバル分散トークン キャッシュには Cosmos DB を使用します。

```csharp
services.AddCosmosDbTokenCaches(options =>
{
    options.CosmosDbConnectionString = configuration["CosmosDb:ConnectionString"];
    options.DatabaseId = "TokenCache";
    options.ContainerId = "Tokens";
});
```

**詳細情報:**[トークン キャッシュの構成](https://learn.microsoft.com/ja-jp/entra/msidweb/authentication/token-cache-overview)

### Azureサンプルを調べる

Microsoftでは、デーモン アプリのパターンを示すサンプルを提供します。

#### サンプル リポジトリ

**[active-directory-dotnetcore-daemon-v2](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2)**

このリポジトリには、複数のシナリオが含まれています。

| **サンプル** | **説明** | **リンク** |
| --- | --- | --- |
| **1-Call-MSGraph** | クライアント資格情報を使用したデーモンによるMicrosoft Graphの基本的な呼び出し | [サンプルを表示](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/tree/master/1-Call-MSGraph) |
| **2-Call-OwnApi** | 独自の保護された Web API を呼び出すデーモン | [サンプルを表示](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/tree/master/2-Call-OwnApi) |
| **3-Using-KeyVault** | 証明書ストレージにAzure Key Vaultを使用するデーモン | [サンプルを表示](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/tree/master/3-Using-KeyVault) |
| **4-マルチテナント** | マルチテナント デーモン アプリケーション | [サンプルを表示](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/tree/master/4-Multi-Tenant) |
| **5-Call-MSGraph-ManagedIdentity** | Azureでマネージド ID を使用するデーモン | [サンプルを表示](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/tree/master/5-Call-MSGraph-ManagedIdentity) |

#### サンプル パターンと運用パターンを比較する

Azure サンプルでは、**`TokenAcquirerFactory.GetDefaultInstance()`**を使ってわかりやすくします。これは、**simple コンソール アプリ、プロトタイプ、テスト**に推奨されるアプローチです。 このガイドでは、両方のパターンを示します。

**TokenAcquirerFactory パターン (Azure サンプル):**

```csharp
// Simple, perfect for prototypes and tests
var tokenAcquirerFactory = TokenAcquirerFactory.GetDefaultInstance();
tokenAcquirerFactory.Services.AddDownstreamApi("MyApi", ...);
var serviceProvider = tokenAcquirerFactory.Build();
```

**Full ServiceCollection パターン (運用アプリ):**

```csharp
// More control, testable, follows DI best practices
var services = new ServiceCollection();
services.AddTokenAcquisition(true); // true = singleton
services.Configure<MicrosoftIdentityApplicationOptions>(...);
var serviceProvider = services.BuildServiceProvider();
```

**使用するタイミング:**

- を使用する: コンソール アプリ、迅速プロトタイプ、単体テスト、単純なデーモン サービス
- `ServiceCollection`

どちらの方法も完全にサポートされ、運用環境に対応しています。 アプリケーションの複雑さと統合のニーズに基づいて選択します。

### 一般的なエラーのトラブルシューティング

#### AADSTS700016: アプリケーションが見つかりません

**原因：** 無効な `ClientId` またはアプリケーションがテナントに登録されていません。

**Solution:** 構成の `ClientId` がMicrosoft Entra アプリの登録と一致するかどうかを確認します。

#### AADSTS7000215: クライアント シークレットが無効です

**原因：** クライアント シークレットが正しくない、期限切れ、または構成されていない。

**Solution:**

- Azure ポータルのシークレットが構成と一致するかどうかを確認する
- シークレットの有効期限を確認する
- 運用環境での証明書の使用を検討する

#### AADSTS700027: クライアント アサーションに無効な署名が含まれています

**原因：** 証明書が見つからない、期限切れ、秘密キーにアクセスできない。

**Solution:**

- 証明書が正しい証明書ストアにインストールされていることを確認する
- 証明書の識別名が構成と一致するかどうかを確認する
- アプリケーションに秘密キーを読み取るアクセス許可があることを確認する
- [証明書構成ガイドを](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/msal-dotnet-framework#manage-certificates)参照してください

#### AADSTS650052: アプリがサービスにアクセスする必要がある

**原因：** 必要な API アクセス許可が付与されていないか、管理者の同意がありません。

**Solution:**

1. Azure ポータル → アプリの登録 → アプリ → API のアクセス許可
2. 必要なアクセス許可を追加する (例: `User.Read.All` for Microsoft Graph)
3. [管理者の同意を付与する] ボタンをクリックします

#### エージェント ID エラー

##### AADSTS50105: サインインしているユーザーがロールに割り当てられない

**原因：** エージェント ID が正しく構成されていないか、アプリケーションに割り当てされていません。

**Solution:**

- Microsoft Entra IDにエージェント ID が存在するかどうかを確認する
- エージェント ID がアプリケーションにリンクされていることを確認する
- エージェント ID に必要なアクセス許可があることを確認する

##### トークンが取得されましたが、アクセス許可が間違っています

**原因：** エージェント ユーザー ID を使用するが、アプリのアクセス許可を要求する、またはその逆。

**Solution:**

- **アプリ専用トークンの場合**、`CreateAuthorizationHeaderForAppAsync`と`WithAgentIdentity`を使用する。
- **委任されたトークン**の場合: `CreateAuthorizationHeaderForUserAsync`と一緒に`WithAgentUserIdentity`を使用する
- API のアクセス許可がトークンの種類と一致していることを確認する (アプリケーションと委任)

#### トークン キャッシュの問題

**問題：** トークンはキャッシュされないため、毎回新しい取得が強制されます。

**Solution:**

- エージェント ユーザー ID の場合: 呼び出し間で同じ `ClaimsPrincipal` インスタンスを再利用する
- 分散キャッシュ接続を確認する (Redis/SQL を使用している場合)
- デバッグ ログを有効にしてキャッシュ操作を表示する

**詳細な診断:**[ログ記録と診断ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/advanced/logging)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/getting-started/packages"} -->
## Microsoft。Identity.Web NuGet パッケージ

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/packages
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoftで使用可能な NuGet パッケージについて説明します。Identity.Web と、アプリケーション シナリオに適したパッケージを選択する方法。

Microsoft。Identity.Web は、Microsoft ID プラットフォームと統合されるアプリケーションへの認証と承認の追加を簡略化する NuGet パッケージのセットです。 各パッケージは特定のシナリオを対象としているため、アプリケーションに必要なものだけをインストールします。 この記事では、使用可能なパッケージについて説明し、適切なパッケージを選択するのに役立ちます。

### コア パッケージ

これらのパッケージは、認証とトークン管理の基本的な機能を提供します。

| パッケージ | 説明 |
| --- | --- |
| **Microsoft。Identity.Web** | ASP.NET Core Web アプリと Web API のメイン パッケージ。 サインイン、トークン検証、ダウンストリーム API の呼び出しを有効にします。 |
| **Microsoft。Identity.Web.UI** | サインインコントローラーやサインアウト コントローラー、ビューなど、ASP.NET Core Web アプリの UI コンポーネントを提供します。 |
| **Microsoft.Identity.Web.TokenAcquisition** | 機密クライアント アプリケーション (ASP.NET Core および .NET SDK) でのトークン取得のための上位レベルの API。 トークン管理を自動的に処理します。 |
| **Microsoft。Identity.Web.TokenCache** | MSAL.NET 機密クライアント アプリケーション用のトークン キャッシュ シリアライザー。 メモリ内、分散、およびセッション ベースのキャッシュをサポートします。 |

### 資格情報管理パッケージ

これらのパッケージは、さまざまな認証資格情報の種類を処理します。

| パッケージ | 説明 |
| --- | --- |
| **Microsoft.Identity.Web.Certificate** | Azure Key Vaultおよびローカル ストアからの証明書の読み込みを含む、MSAL.NET の証明書管理機能。 |
| **Microsoft.Identity.Web.Certificateless** | マネージド ID やワークロード ID フェデレーションなどの証明書なしの認証シナリオ。 |

### ダウンストリーム API と統合パッケージ

これらのパッケージは、保護された API を呼び出し、Azure サービスと統合するのに役立ちます。

| パッケージ | 説明 |
| --- | --- |
| **Microsoft.Identity.Web.DownstreamApi** | 自動トークン管理を使用して機密クライアント アプリケーションからダウンストリームで保護された API を呼び出すための上位レベルのインターフェイス。 |
| **Microsoft。Identity.Web。Azure** | `TokenCredential` 実装を提供することで、ASP.NET Core Web アプリと Web API がMicrosoft ID プラットフォームでAzure SDKを使用できるようにします。 |
| **Microsoft。Identity.Web.OWIN** | .NET Framework 上 ASP.NET Web アプリ (OWIN/Katana) と Web API がMicrosoft ID プラットフォームを使用できるようにします。 |

### Microsoft Graph パッケージ

これらのパッケージは、Microsoft 365 サービスを呼び出すためのMicrosoft Graphとの統合を提供します。

| パッケージ | 説明 |
| --- | --- |
| **Microsoft.Identity.Web.GraphServiceClient** | Microsoft Graph の統合には Graph SDK v5 以降を使用します。 新しいプロジェクトに推奨されます。 |
| **Microsoft。Identity.Web.GraphServiceClientBeta** | Microsoft Graph SDK v5以降を用いた Microsoft Graph のベータ版統合。 プレビュー機能にアクセスするには、このパッケージを使用します。 |
| **Microsoft。Identity.Web.MicrosoftGraph** | Graph SDK v4 を使用して Microsoft Graph と統合します。 新しいプロジェクトでは`GraphServiceClient`パッケージを使用してください。 |
| **Microsoft。Identity.Web.MicrosoftGraphBeta** | Microsoft Graph のベータ版統合を Graph SDK v4 を使用して行います。 |

### 高度なシナリオ パッケージ

これらのパッケージは、特殊な認証シナリオをサポートします。

| パッケージ | 説明 |
| --- | --- |
| **Microsoft。Identity.Web.Diagnostics** | 認証の問題をトラブルシューティングするための診断とログのサポート。 |
| **Microsoft.Identity.Web.OidcFIC** | クラウド フェデレーション アイデンティティ資格情報 (FIC) のプロバイダー実装。 クラウド間認証シナリオを有効にします。 |
| **Microsoft.Identity.Web.AgentIdentities** | エージェントのアイデンティティ・シナリオ用のヘルパーメソッドで、自律エージェントの構築やコパイロットの統合を含みます。 |

### 適切なパッケージを選択する

アプリケーション シナリオに一致するパッケージをインストールするには、次の例を使用します。

#### ユーザーをサインインする Web アプリケーション

Microsoft Entra IDを使用してユーザーをサインインさせる ASP.NET Core Web アプリの場合は、コア パッケージと UI パッケージをインストールします。

```bash
dotnet add package Microsoft.Identity.Web
dotnet add package Microsoft.Identity.Web.UI
```

#### 保護された Web API

認証された呼び出し元からのトークンを検証する ASP.NET Core Web API の場合は、コア パッケージをインストールします。

```bash
dotnet add package Microsoft.Identity.Web
```

#### デーモン アプリケーションとバックグラウンド サービス

ユーザーの操作なしでトークンを取得するデーモン アプリまたはバックグラウンド サービスの場合は、トークン取得パッケージをインストールします。

```bash
dotnet add package Microsoft.Identity.Web.TokenAcquisition
```

#### Microsoft Graphの呼び出し

新しいプロジェクトの場合は、Graph SDK v5 パッケージを使用します。

```bash
dotnet add package Microsoft.Identity.Web.GraphServiceClient
```

プロジェクトで Graph SDK v4 を使用している場合は、代わりに以前の統合パッケージをインストールします。

```bash
dotnet add package Microsoft.Identity.Web.MicrosoftGraph
```

#### Azure SDKの使用

Microsoft ID プラットフォーム Azure SDKクライアントを認証するには、Azure統合パッケージをインストールします。

```bash
dotnet add package Microsoft.Identity.Web.Azure
```

#### カスタム ダウンストリーム API の呼び出し

自動トークン管理で独自の保護された API を呼び出すには、ダウンストリーム API パッケージをインストールします。

```bash
dotnet add package Microsoft.Identity.Web.DownstreamApi
```

#### エージェントと副操縦のシナリオ

自律エージェントまたは副次的な統合を構築する場合は、エージェント ID パッケージをインストールします。

```bash
dotnet add package Microsoft.Identity.Web.AgentIdentities
```

#### OWIN アプリケーション (.NET Framework)

.NET Framework (OWIN/Katana) 上の ASP.NET Web アプリと Web API の場合は、OWIN パッケージをインストールします。

```bash
dotnet add package Microsoft.Identity.Web.OWIN
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/getting-started/quickstart-webapi"} -->
## クイック スタート: ASP.NET Core Web API を保護する

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/quickstart-webapi
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: ASP.NET Core Web API を Microsoft Entra ID と Microsoft.Identity.Web を用いて保護し、ベアラートークンを検証する方法を学びましょう。

このクイック スタートでは、Microsoft.Identity.Web を使用して Microsoft Entra ID により ASP.NET Core Web API を保護します。 ベアラー トークンを検証し、承認された呼び出し元へのアクセスを制限する認証ミドルウェアを追加します。

Azure サブスクリプションをお持ちでない場合は、開始する前に [無料アカウント](https://azure.microsoft.com/free/?WT.mc_id=A261C142F) を作成してください。

### 前提条件

- [.NET 9 SDK](https://dotnet.microsoft.com/download/dotnet/9.0)
- Microsoft Entra ID テナント。 アカウントがない場合は、[無料アカウントを作成](https://azure.microsoft.com/free/?WT.mc_id=A261C142F)してください。
- API のアプリ登録

### オプション 1: テンプレートから作成する (最速)

ASP.NET Core テンプレートと組み込みのMicrosoft Entra認証を使用して、保護された API プロジェクトをスキャフォールディングします。

#### 1.プロジェクトを作成する

次のコマンドを実行して、単一組織認証を使用して新しい Web API プロジェクトを作成し、プロジェクト ディレクトリに移動します。

```bash
dotnet new webapi --auth SingleOrg --name MyWebApi
cd MyWebApi
```

#### 2.アプリの登録を構成する

`appsettings.json` のプレースホルダーの値を、Microsoft Entra アプリの登録の詳細に置き換えます。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-api-client-id"
  }
}
```

#### 3. API を実行する

アプリケーションを起動します。

```bash
dotnet run
```

これで API が `https://localhost:5001`で保護されるようになりました。

**完了!** 要求には有効なアクセス トークンが必要になりました。

### オプション 2: 既存の Web API に追加する

ASP.NET Core Web API が既にある場合は、次の手順でMicrosoft Entra認証を追加します。

#### 1. NuGet パッケージをインストールする

プロジェクトに Microsoft.Identity.Web NuGet パッケージを追加します。

```bash
dotnet add package Microsoft.Identity.Web
```

#### 2. `Program.cs`で認証を構成する

アプリのスタートアップ パイプラインに認証サービスと承認サービスを登録します。 次のコードは、Microsoft Entra検証を使用して JWT ベアラー認証を構成します。

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// Add authentication
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
                .AddMicrosoftIdentityWebApi(builder.Configuration, "AzureAd");

// Add authorization
builder.Services.AddAuthorization();

builder.Services.AddControllers();

var app = builder.Build();

app.UseHttpsRedirection();

app.UseAuthentication(); //  Add authentication middleware
app.UseAuthorization();

app.MapControllers();

app.Run();
```

#### 3. 設定を追加する `appsettings.json`

テナントとアプリケーションの詳細を含むMicrosoft Entra構成セクションを追加します。 トークン検証の問題のトラブルシューティングに役立つ、`Microsoft.Identity.Web` のログ レベルを `Information` に設定します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-api-client-id"
  },
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.Identity.Web": "Information"
    }
  }
}
```

#### 4. API エンドポイントを保護する

有効なアクセス トークンを必要とするコントローラーまたはアクションに `[Authorize]` 属性を適用します。

**すべてのエンドポイントに対して認証を要求する:**

次のコントローラーは、すべてのアクションに対して有効なアクセス トークンを必要とし、ユーザー要求にアクセスする方法を示しています。

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

[Authorize] //  Require valid access token
[ApiController]
[Route("api/[controller]")]
public class WeatherForecastController : ControllerBase
{
    [HttpGet]
    public IEnumerable<WeatherForecast> Get()
    {
        // Access user information
        var userId = User.FindFirst("oid")?.Value;
        var userName = User.Identity?.Name;

        return Enumerable.Range(1, 5).Select(index => new WeatherForecast
        {
            Date = DateOnly.FromDateTime(DateTime.Now.AddDays(index)),
            TemperatureC = Random.Shared.Next(-20, 55),
            Summary = "Protected data"
        });
    }
}
```

**特定のスコープが必要です。**

`[RequiredScope]`属性を使用して、個々のアクションにきめ細かなアクセス許可を適用します。

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Identity.Web;

[Authorize]
[ApiController]
[Route("api/[controller]")]
public class TodoController : ControllerBase
{
    [HttpGet]
    [RequiredScope("access_as_user")] //  Require specific scope
    public IActionResult GetAll()
    {
        return Ok(new[] { "Todo 1", "Todo 2" });
    }

    [HttpPost]
    [RequiredScope("write")] //  Different scope for write operations
    public IActionResult Create([FromBody] string item)
    {
        return Created("", item);
    }
}
```

#### 5. 実行とテスト

アプリケーションを起動し、認証されていない要求が拒否されることを確認します。

```bash
dotnet run
```

Postman や curl などのツールを使用してテストします。 認証されていない要求は、次の `401 Unauthorized`を返します。

```bash
curl -H "Authorization: Bearer YOUR_ACCESS_TOKEN" https://localhost:5001/api/weatherforecast
```

**成功しました!** これで、API によってベアラー トークンが検証されるようになりました。

### アプリの登録のセットアップ

API でトークンを検証するには、Microsoft Entraアプリの登録が必要です。 Azure ポータルで次の手順に従います。

#### 1. API を登録する

1. Azure ポータル
2. **Microsoft Entra ID**&gt;の**アプリ登録**&gt;の**新しい登録**に移動します。
3. 名前を入力します (例: "My Web API")
4. **シングル テナント**を選択する (API で最も一般的)
5. API にリダイレクト URI は必要ありません
6. **[登録]** をクリックします。

#### 2. API スコープを公開する

API を呼び出すときにクライアント アプリが要求できるアクセス許可 (スコープ) を定義します。

1. API アプリの登録で、[API の**公開**] に移動します
2. [**スコープの追加]** をクリックする
3. 既定のアプリケーション ID URI をそのまま使用するか、カスタマイズします (例: `api://your-api-client-id`)
4. スコープを追加します。
    - **スコープ名:**`access_as_user`
    - **同意できるユーザー:** 管理者とユーザー
    - **管理者の同意の表示名:** "Access My Web API"
    - **管理者の同意の説明:** "サインインしているユーザーの代わりにアプリが Web API にアクセスできるようにする"
5. [**スコープの追加]** をクリックする

#### 3. アプリケーション ID をメモする

アプリ登録の概要ページから **アプリケーション (クライアント) ID を** コピーします。 この値は`appsettings.json`の`ClientId`にあります。

### クライアント アプリの登録を作成する (テスト用)

保護された API をテストするには、トークンを取得して API を呼び出す別のクライアント アプリケーションを登録します。

#### 1. クライアント アプリケーションを登録する

1. **Microsoft Entra ID**&gt;**アプリの登録** で、別の登録を作成します
2. 名前を付けます (例: "My API Client")
3. アカウントの種類の選択
4. リダイレクト URI の追加: `https://localhost:7000/signin-oidc` (Web アプリの場合)
5. **[登録]** をクリックします。

#### 2. API のアクセス許可を付与する

定義したスコープで API を呼び出すアクセス許可をクライアント アプリケーションに付与します。

1. クライアント アプリの登録で、**API のアクセス許可**に移動します
2. [**アクセス許可の追加]** をクリックします&gt;**マイ API**
3. API 登録を選択する
4. `access_as_user`スコープを確認する
5. [**アクセス許可の追加]** をクリックする
6. [ **管理者の同意を付与]** をクリックします (必要な場合)

#### 3. クライアント シークレットを作成する (機密クライアントの場合)

クライアント アプリが (ブラウザーやモバイル デバイスではなく) サーバー上で実行されている場合は、認証用のクライアント シークレットを作成します。

1. **証明書とシークレット**に移動します
2. [**新しいクライアント シークレット**] をクリックする
3. 説明と有効期限を追加する
4. **[追加]** をクリックします。
5. **シークレット値をすぐにコピー** します。もう一度表示することはできません

### 保護された API をテストする

認証された要求を送信して、API がトークンを正しく検証することを確認します。

#### Postman の使用

トークンを取得して API を呼び出すように、Postman で OAuth 2.0 認証を設定します。

1. Postman で新しい要求を作成する
2. OAuth 2.0 認証を設定します。
    - **許可の種類:** 承認コード (ユーザー コンテキストの場合) またはクライアント資格情報 (アプリ コンテキストの場合)
    - **認証 URL:**`https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/authorize`
    - **アクセス トークン URL:**`https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/token`
    - **クライアント ID:** クライアント アプリのクライアント ID
    - **クライアント シークレット:** クライアント アプリのシークレット
    - **スコープ:**`api://your-api-client-id/access_as_user`
3. [**Get New Access Token]\(新しいアクセス トークンの取得\**) を
4. トークンを使用して API を呼び出す

#### コードの使用 (C# の例)

次の例では、MSAL.NET を使用して、クライアント資格情報フローを使用してトークンを取得し、保護された API を呼び出します。

```csharp
// In a console app or client application
using Microsoft.Identity.Client;

var app = ConfidentialClientApplicationBuilder
    .Create("client-app-id")
    .WithClientSecret("client-secret")
    .WithAuthority("https://login.microsoftonline.com/{tenant-id}")
    .Build();

var result = await app.AcquireTokenForClient(
    new[] { "api://your-api-client-id/.default" }
).ExecuteAsync();

var accessToken = result.AccessToken;

// Use the token to call your API
using var client = new HttpClient();
client.DefaultRequestHeaders.Authorization =
    new AuthenticationHeaderValue("Bearer", accessToken);

var response = await client.GetAsync("https://localhost:5001/api/weatherforecast");
```

### 一般的な構成オプション

Microsoft。Identity.Web では、さまざまなシナリオで複数の構成パターンがサポートされています。

#### 構成で特定のスコープを要求する

`[RequiredScope]`属性を使用する代わりに、`appsettings.json`で必要なスコープをグローバルに構成できます。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-api-client-id",
    "Scopes": "access_as_user"
  }
}
```

#### 複数のテナントからのトークンを受け入れる

任意のMicrosoft Entra テナントからトークンを受け入れるには、`TenantId` を `common` に設定します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "common",
    "ClientId": "your-api-client-id"
  }
}
```

#### トークンの検証を構成する

API がダウンストリーム API (Microsoft Graph など) を呼び出す場合は、トークンの取得を有効にして、トークン キャッシュを構成します。

```csharp
builder.Services.AddMicrosoftIdentityWebApiAuthentication(builder.Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi() // If your API calls other APIs
    .AddInMemoryTokenCaches();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/getting-started/quickstart-webapp"} -->
## クイック スタート: ASP.NET Core Web アプリでユーザーをサインインする

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/quickstart-webapp
- Service: msal / microsoft-identity-web
- Article date: 2026-04-28
- Summary: Microsoft Identity.Web を使用して Microsoft Entra ID サインインを ASP.NET Core の web アプリに追加する方法を学びます。 テンプレートから新しいプロジェクトを作成するか、既存のアプリに認証を追加します。

このクイックスタートでは、Microsoft.Identity.Web を使用してMicrosoft Entra IDでユーザーをサインインさせるASP.NET Core Webアプリを作成します。 テンプレートから新しいプロジェクトをスキャフォールディングするか、既存のアプリに認証を追加できます。

Microsoft Entra テナントがない場合は、開始する前に、[free アカウント](https://azure.microsoft.com/free/?WT.mc_id=A261C142F)を作成します。

### 前提条件

- [.NET 9 SDK](https://dotnet.microsoft.com/download/dotnet/9.0)
- Microsoft Entra ID テナント
- Microsoft Entra テナントでのアプリの登録。 作成する必要がある場合は、「 アプリケーションの登録」を参照してください。

### テンプレートからプロジェクトを作成する

最も早く開始する方法は、認証が事前に構成された新しいプロジェクトをスキャフォールディングすることです。

次のコマンドを実行して、単一組織認証を使用して新しい Web アプリを作成し、プロジェクト ディレクトリに移動します。

```bash
dotnet new webapp --auth SingleOrg --name MyWebApp
cd MyWebApp
```

テンプレートは、Microsoft.Identity.Web が既に構成されたプロジェクトを生成します。 アプリの登録の詳細のみを指定する必要があります。

`appsettings.json`開き、プレースホルダーの値をアプリ登録の**アプリケーション (クライアント) ID** と**ディレクトリ (テナント) ID に**置き換えます。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id",
    "CallbackPath": "/signin-oidc"
  }
}
```

アプリケーションを起動して、サインインが機能することを確認します。

```bash
dotnet run
```

`https://localhost:5001`に移動し、[サインイン] を選択**します**。 Microsoftサインイン プロンプトが表示された場合、構成は正しいです。

### 既存の Web アプリに認証を追加する

既存の ASP.NET Core アプリがある場合は、Microsoft Entra サインインを追加するために次の手順に従ってください。

#### NuGet パッケージのインストール

Microsoft.Identity.Web ライブラリを追加します。 `Microsoft.Identity.Web` パッケージは認証を処理し、`Microsoft.Identity.Web.UI` は事前構築済みのサインインとサインアウトの UI コンポーネントを提供します。

```bash
dotnet add package Microsoft.Identity.Web
dotnet add package Microsoft.Identity.Web.UI
```

#### 認証サービスを構成する

`Program.cs`を開き、認証サービスを追加します。 次のコードは、OpenID Connect 認証をMicrosoft Entraに登録し、ダウンストリーム API 呼び出しのトークン取得を有効にして、サインイン/サインアウト UI を追加します。

```csharp
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.UI;

var builder = WebApplication.CreateBuilder(args);

// Add authentication
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
                .AddMicrosoftIdentityWebApp(builder.Configuration, "AzureAd")
                .EnableTokenAcquisitionToCallDownstreamApi() // Optional: if calling APIs
                .AddInMemoryTokenCaches(); // For production, use distributed cache

// Add Razor Pages or MVC
builder.Services.AddRazorPages()
    .AddMicrosoftIdentityUI(); // Adds sign-in/sign-out UI

var app = builder.Build();

// Configure middleware
if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Error");
    app.UseHsts();
}

app.UseHttpsRedirection();
app.UseStaticFiles();
app.UseRouting();

app.UseAuthentication(); //  Add authentication middleware
app.UseAuthorization();

app.MapRazorPages();
app.MapControllers();

app.Run();
```

#### Microsoft Entra構成の追加

`appsettings.json`を開き、`AzureAd` セクションを追加します。 プレースホルダーの値をアプリ登録の **アプリケーション (クライアント) ID に**置き換えます。 `TenantId`をアプリの適切な対象ユーザーに設定します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "common",
    "ClientId": "your-client-id-from-app-registration",
    "CallbackPath": "/signin-oidc"
  },
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.Identity.Web": "Information"
    }
  }
}
```

`TenantId`値によって、サインインできるアカウントが決まります。

| 価値 | 承認済みアカウント |
| --- | --- |
| `common` | 職場/学校アカウントと個人用Microsoft アカウント |
| `organizations` | 職場/学校アカウントのみ |
| `consumers` | 個人用 Microsoft アカウントのみ |
| `<your-tenant-id>` | シングルテナント — 貴社のみ |

#### ページを保護する

サインインが必要なページまたはコントローラーに `[Authorize]` 属性を追加します。

Razor Pages の場合、 `[Authorize]` 属性は認証されていないユーザーをサインイン ページにリダイレクトします。 サインイン後、`Name` オブジェクトを通じて、`preferred_username`や`User`などのユーザー要求を使用できるようになります。

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc.RazorPages;

[Authorize] //  Require authentication
public class IndexModel : PageModel
{
    public void OnGet()
    {
        var userName = User.Identity?.Name;
        var userEmail = User.FindFirst("preferred_username")?.Value;
    }
}
```

MVC コントローラーの場合、同じ `[Authorize]` 属性がコントローラーまたはアクション レベルで適用されます。

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

[Authorize] //  Require authentication
public class HomeController : Controller
{
    public IActionResult Index()
    {
        var userName = User.Identity?.Name;
        return View();
    }
}
```

#### サインインリンクとサインアウト リンクを追加する

ユーザーがサインインおよびサインアウトできるように、ナビゲーション リンクをレイアウトに追加します。`MicrosoftIdentity` エリア ルートは、`Microsoft.Identity.Web.UI` パッケージによって提供されます。 次の Razor マークアップは、ユーザーの認証状態に基づいて **、条件付きでサインアウト** または **サインイン** をレンダリングします。

```html
<ul class="navbar-nav">
    @if (User.Identity?.IsAuthenticated == true)
    {
        <li class="nav-item">
            <span class="nav-link">Hello @User.Identity.Name!</span>
        </li>
        <li class="nav-item">
            <a class="nav-link" asp-area="MicrosoftIdentity" asp-controller="Account" asp-action="SignOut">Sign out</a>
        </li>
    }
    else
    {
        <li class="nav-item">
            <a class="nav-link" asp-area="MicrosoftIdentity" asp-controller="Account" asp-action="SignIn">Sign in</a>
        </li>
    }
</ul>
```

#### 実行してテストする

アプリケーションを起動して、認証が機能することを確認します。

```bash
dotnet run
```

`https://localhost:5001` に移動します。 **[サインイン**] リンクが表示されます。 これを選択して、Microsoftサインイン フローが正常に完了したことを確認します。

### アプリケーションの登録

アプリの登録がまだない場合は、次の手順に従って、Azure ポータルで作成します。

1. Azure portal にサインインします。
2. **Microsoft Entra ID**&gt;**アプリの登録**&gt;**New registration** に移動します。
3. 表示名 ("My Web App" など) を入力します。
4. サポートされているアカウントの種類を選択します。
    - **シングル テナント** - 組織内のユーザーのみ
    - **マルチテナント** - 任意の組織のユーザー
    - **マルチテナント + 個人用** — すべてのMicrosoft アカウント
5. [ **リダイレクト URI**] で、プラットフォームを **Web** に設定し、「 `https://localhost:5001/signin-oidc`」と入力します。
6. **登録**を選択します。
7. 概要ページで、 **アプリケーション (クライアント) ID** と **ディレクトリ (テナント) ID をコピーします**。 これらの値は、`ClientId`の `TenantId` フィールドと`appsettings.json` フィールドに必要です。

#### オプション設定を構成する

シナリオでは、これらの追加設定が必要になる場合があります。

**ID トークンの発行を有効にする** — 一部のハイブリッド認証シナリオでは、承認エンドポイントから直接 ID トークンを発行する必要があります。 承認コード フロー (Microsoft.Identity.Web によって使用される) は推奨される方法です。 シナリオで特に必要な場合にのみ、この設定を有効にします。

1. アプリの登録で、[ **認証**] に移動します。
2. [ **暗黙的な許可とハイブリッド フロー**] で、[ **ID トークン**] を選択します。
3. **保存**を選びます。

Note

暗黙的な許可フローは、レガシ フローです。 Microsoftでは、すべての新しいアプリケーションに対して PKCE を使用した承認コード フローが推奨されます。 詳細については、[Microsoft ID プラットフォーム ドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)を参照してください。

**フロントエンド チャネル ログアウト URL の構成** — ユーザーがMicrosoft Entraからサインアウトしたときにアプリからサインアウトされることを確認します。

1. アプリの登録で、[ **認証**] に移動します。
2. **[Front-channel logout URL**] に「`https://localhost:5001/signout-oidc`」と入力します。
3. **保存**を選びます。

### 一般的なエラーのトラブルシューティング

サインイン中に問題が発生した場合は、次の一般的なエラーを確認してください。

| エラー | 原因 | ソリューション |
| --- | --- | --- |
| AADSTS50011: 応答アドレスが登録されていません | コードとアプリの登録の間のリダイレクト URI の不一致 | アプリ登録のリダイレクト URI が `CallbackPath` と一致することを確認します (既定では`/signin-oidc` ) |
| AADSTS700016: アプリケーションが見つかりません | 構成の `ClientId` が正しくありません | の`appsettings.json`アプリの登録と一致することを確認します |
| 権限設定エラー | `Instance`または`TenantId`がないか無効です。 | `Instance`を`https://login.microsoftonline.com/`に設定し、`TenantId`が有効であることを確認します |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msidweb/overview"} -->
## Microsoft Identity Web の概要

- Source: https://learn.microsoft.com/ja-jp/entra/msidweb/overview
- Service: msal / microsoft-identity-web
- Article date: 2026-04-19
- Summary: Microsoft Identity Web を使用して、Web アプリ、Web API、デーモン アプリケーションに認証と承認を追加する方法について説明します。

Microsoft。Identity.Web は、Microsoft Entra IDなど、Microsoft ID プラットフォームと統合されるアプリケーションへの認証と承認の追加を簡略化するライブラリのセットです。 以下がサポートされています。

- **[.NET Aspire](https://learn.microsoft.com/ja-jp/entra/msidweb/frameworks/aspire)** 分散アプリケーション
- **ASP.NET Core** Web アプリケーションと Web API
- .NET Framework 上の **OWIN** アプリケーション
- **.NET** デーモン アプリケーションとバックグラウンド サービス

ユーザーをサインインする Web アプリ、トークンを検証する Web API、保護された API を呼び出すバックグラウンド サービスのいずれを構築する場合でも、Microsoft。Identity.Web は、認証の複雑さを自動的に処理します。

### Microsoft Identity Web を使用する理由

Microsoft。Identity.Web は定型コードを減らし、一般的な ID シナリオに対して組み込みのベスト プラクティスを提供します。 主な機能は次のとおりです。

- **簡素化された認証** - ユーザーのサインインとトークンの検証のための最小限の構成
- **Downstream API 呼び出し**- 自動トークン管理を使用して、Microsoft Graph、Azure SDK、または独自の保護された API を呼び出します
    - **トークンの取得** - ユーザーまたはアプリケーションに代わってトークンを取得する
    - **トークン キャッシュ管理** - Redis、SQL Server、Cosmos DB、PostgreSQL での分散キャッシュのサポート
- **複数の資格情報の種類** - 証明書、マネージド ID、および証明書レス認証のサポート
- **自動承認ヘッダー** - API を呼び出すときに認証が透過的に処理される

使用可能なすべてのパッケージの概要と使用するタイミングについては、 [NuGet](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/packages) パッケージを参照してください。

#### 自動認証を使用して API を呼び出す

トークンを手動で管理しなくても、保護された API を呼び出すことができます。 Microsoft。Identity.Web では、次の統合パターンがサポートされています。

- **Microsoft Graph** - トークンの自動取得で `GraphServiceClient` を使用する
- **Azure SDK** - Microsoft.Identity.Webと統合された`TokenCredential`実装を使用します。
- **独自の API** - シームレスな API 呼び出しに `IDownstreamApi` または `IAuthorizationHeaderProvider` を使用する
- **エージェント ID** - 自動資格情報処理を使用してマネージド ID またはサービス プリンシパルに代わって API を呼び出す

認証ヘッダーは要求に自動的に追加され、トークンは透過的に取得およびキャッシュされます。 詳細については、ダウンストリーム API、[デーモン アプリケーション](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/overview)、および[エージェント ID ガイド](https://learn.microsoft.com/ja-jp/entra/msidweb/getting-started/daemon-app)の[呼び出](https://learn.microsoft.com/ja-jp/entra/msidweb/call-downstream-apis/agent-identities)しを参照してください。

### 構成方法

Microsoft.Identity.Web は設定ファイルを通じて、またはプログラムによって構成できます。 どちらの方法でも、すべての認証シナリオがサポートされます。

#### ファイル別の構成 (推奨)

`appsettings.json`で認証を構成します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "your-tenant-id",
    "ClientId": "your-client-id"
  }
}
```

Important

デーモン アプリとコンソール アプリケーションの場合は、 `appsettings.json` ファイルが出力ディレクトリにコピーされていることを確認します。 Visual Studioで、**出力ディレクトリにコピー** プロパティを **最新の場合はコピー** または **常にコピー** に設定するか、次の内容を `.csproj` に追加します。

```xml
<ItemGroup>
  <None Update="appsettings.json">
    <CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>
  </None>
</ItemGroup>
```

#### コードによる構成

または、アプリケーションのスタートアップ コードで認証を直接構成します。

```csharp
builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApp(options =>
    {
        options.Instance = "https://login.microsoftonline.com/";
        options.TenantId = "your-tenant-id";
        options.ClientId = "your-client-id";
    });
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id"} -->
## Microsoft Entra ワークロード ID のドキュメント - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id
- Service: entra-workload-id
- Article date: 2023-03-22
- Summary: アプリとサービスなど、デジタル ワークロードの ID を管理し、セキュリティで保護する方法について説明します。

Microsoft Entra ワークロード ID は、アプリやサービスなど、デジタル ワークロードの ID を管理して、セキュリティで保護するのに役立ちます。

### ワークロード ID の概要

#### 概要

- [ワークロード ID とは](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-overview)
- [ライセンス プランに関してよく寄せられる質問](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-faqs)

### アプリの正常性状態をチェックし、リスクを緩和する

#### 攻略ガイド

- [未使用のアプリケーションを削除する](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/recommendation-remove-unused-apps)
- [アプリから未使用の資格情報を削除する](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/recommendation-remove-unused-credential-from-apps)
- [期限切れ間近のアプリケーションの資格情報を更新する](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/recommendation-renew-expiring-application-credential)

### シークレットを管理せずにワークロードを接続する

#### 概要

- [ワークロード ID フェデレーションとは](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)

#### video

- [ワークロード ID フェデレーションを使用する理由の説明](https://learn-video.azurefd.net/vod/player?id=4b15d772-e6de-4347-b8f6-d943c200667a)

#### 攻略ガイド

- [外部 ID プロバイダーを信頼するようにアプリを構成する](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust)
- [外部 ID プロバイダーを信頼するようにマネージド ID を構成する](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust-user-assigned-managed-identity)

### アプリで認証方法を使う方法のベスト プラクティスを適用する

#### 概要

- [アプリケーションの認証方法 API](https://learn.microsoft.com/ja-jp/graph/api/resources/applicationauthenticationmethodpolicy)

### 危険なワークロード ID をセキュリティで保護する

#### 概要

- [ワークロード ID をセキュリティで保護する](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-workload-identity-risk)

### マネージド ID を信頼するようにアプリケーションを構成する

#### 攻略ガイド

- [マネージド ID を信頼するようにアプリケーションを構成する (プレビュー)](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-config-app-trust-managed-identity)

### 条件付きアクセス ポリシーをサービス プリンシパルに適用する

#### 攻略ガイド

- [ワークロード ID 用の条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/workload-identity)

### 条件付きアクセスの場所とリスク ポリシーのリアルタイム適用を有効にする

#### 攻略ガイド

- [ワークロード ID の継続的アクセス評価](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-continuous-access-evaluation-workload)

### 脅威を阻止し、ワークロード ID に対するリスクを軽減する

#### 攻略ガイド

- [Microsoft Entra ID 保護](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-workload-identity-risk)

### サービス プリンシパルとアプリケーション特権ディレクトリ ロールをレビューする

#### 攻略ガイド

- [サービス プリンシパルのアクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/troubleshoot-revoked-credentials"} -->
## 失効したアプリケーション資格情報のトラブルシューティング - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/troubleshoot-revoked-credentials
- Service: entra-workload-id
- Article date: 2026-10-22
- Summary: 失効した資格情報エラーを解決し、tokenRevocations を検査し、Microsoft がアプリケーション資格情報を取り消したかどうかを判断します。

資格情報が取り消されたためにアプリケーションがトークンを取得できない場合、Microsoft Entra セキュリティ トークン サービス (STS) は、これらのエラーのいずれかを返すことができます。

| エラー コード | 名前エラー | エラー メッセージ |
| --- | --- | --- |
| AADSTS700027 | `InvalidClientAssertionRevokedKeysProvided` | {X} 用に提供されたクライアント アサーションは、取り消されたキーを使用しています。 有効なクライアント アサーションを指定してください。 |
| AADSTS7005003 | `InvalidClientSecretRevokedKeysProvided` | アプリ '{X}' に指定されたクライアント シークレット キーが取り消されています。 有効なクライアント シークレットを指定してください。 |
| AADSTS7005004 | `InvalidClientAssertionRevokedKeysProvided` | {X} 用に提供されたクライアント アサーションは、取り消されたキーを使用しています。 有効なクライアント アサーションを指定してください。 |
| AADSTS7005005 | `FederatedIdentityCredentialRevoked` | アプリケーション '{X}' に指定された ID '{Y}' のフェデレーション資格情報が取り消されました。 |
| AADSTS7005006 | `TokenRevocationBlocksIssuance` | {X} はこのリクエストのトークン発行をブロックしました。 |

これらのメッセージでは、 `{X}` はアプリケーションのアプリケーション (クライアント) ID、 `{Y}` はフェデレーション ID 資格情報 ID です。 メッセージとコードを一致させます。`AADSTS700027` は、他のクライアント アサーションの検証エラーを示すこともできます。

Important

失効した資格情報エラーは、それ自体では、Microsoft がその資格情報を失効させたことを意味するものではありません。 十分なアクセス許可を持つアプリケーション所有者と管理者は、資格情報を取り消すこともできます。 設定済みの `tokenRevocations` コレクションでは、失効を実行したユーザーも特定されません。 この記事のチェックに従って、ソースを判断します。

### 資格情報が取り消された理由を理解する

テナント管理者またはMicrosoftは認証情報を取り消すことができます。 Microsoft は、脅威アクターによって資格情報が侵害されたことを検出した後、テナント内の資格情報を取り消すことができます。 これには、脅威アクターが既存の資格情報を盗むか、サービス プリンシパルまたはアプリケーション オブジェクトに資格情報を追加することが含まれます。

`tokenRevocations` プロパティは、アプリケーションまたはサービス プリンシパルの失効を記録します。 資格情報を取り消す場合、次の影響があります。

- 失効した資格情報は、新しいトークンを取得するためのクライアント資格情報として使用できなくなりました。
- 一部の Microsoft リソースでは、資格情報を使用して既に発行されたトークンは、有効期限が切れる前に無効化されます。
- その他のリソースの場合、資格情報を使用して既に発行されているトークンは、有効期限が切れるまで引き続き機能し、最大で 24 時間かかることがあります。 失効した資格情報は、置換トークンを取得できません。

失効によってすべてのリソースへのアクセスがすぐに終了するとは考えないでください。 侵害と、アプリケーションがアクセスできるリソースを調査します。

### アプリケーションとサービス プリンシパルの両方を確認する

Microsoft Graph を使用して、影響を受けるテナントの両方のオブジェクトの種類について `tokenRevocations` を読み取ります。 テナントには、アプリケーション オブジェクトのみ、サービス プリンシパル オブジェクトのみ、または同じアプリケーション ID に対する両方のオブジェクトが含まれている場合があります。 取り消しは、どちらのオブジェクトにも記録できます。 背景については、「 [アプリケーション オブジェクトとサービス プリンシパル オブジェクト」](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)を参照してください。

影響を受けるオブジェクトを読み取る権限を持つアカウントを使用します。 次の要求では、Microsoft Graph `/beta` エンドポイントを使用します。

1. エラーからアプリケーション (クライアント) ID を記録し、失敗したトークン要求の対象となったテナントを確認します。
2. `{appId}`は、オブジェクト ID ではなく、そのアプリケーション (クライアント) ID に置き換えます。 アプリケーション オブジェクトの失効のクエリを実行します。

    ```http
    GET https://graph.microsoft.com/beta/applications(appId='{appId}')/tokenRevocations
    ```
3. 同じアプリケーション ID を使用して、サービス プリンシパル オブジェクトの失効に対してクエリを実行します。

    ```http
    GET https://graph.microsoft.com/beta/servicePrincipals(appId='{appId}')/tokenRevocations
    ```
4. 両方の応答を確認してください。 最初の応答で一致するものが見つかる場合でも、各失効を含むオブジェクトを記録しておきます。

Tip

これらのリクエストは[Graph Explorer](https://developer.microsoft.com/graph/graph-explorer)で実行できます。 承認されたアカウントを使用して、影響を受けるテナントにサインインします。サインインしていないサンプル テナントには構成が表示されません。 **GET** と **beta** を選択し、`{appId}` を置き換えた要求 URL を貼り付けて、**[クエリの実行]** を選択します。 サインインしたアカウントには適切なアクセス権が必要であり、Graph Explorer には、必要な Microsoft Graph のアクセス許可への同意が必要です。 詳細については、「[Use Graph Explorer](https://learn.microsoft.com/ja-jp/graph/graph-explorer/graph-explorer-overview)」を参照してください。

#### 応答を解釈する

成功した応答には、 `value` 配列が含まれています。 空でない配列は、オブジェクトに失効エントリがあることを意味します。 たとえば、この説明的な応答は、取り消されたクライアント シークレットを示しています。 関連のないフィールドは省略されます。

```json
{
  "value": [
    {
      "@odata.type": "#microsoft.graph.passwordCredentialRevocation",
      "id": "11111111-2222-3333-4444-555555555555",
      "auditDetails": {
        "reason": "Compromised credential",
        "fromDateTime": "2026-10-22T12:00:00Z",
        "issuedBy": "0e0fb671-b107-448b-a273-9d0ded7627a7"
      },
      "credential": {
        "id": "aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"
      }
    }
  ]
}
```

資格情報に影響する失効について、次のフィールドを確認してください。

| Field | 注目すべきポイント |
| --- | --- |
| `id` | 失効 ID。 失効を削除する必要がある場合は、この値を保存してください。 それは、アプリケーション ID でも資格情報 ID でもありません。 |
| `credential.id` | 影響を受ける認証情報の ID。 フェデレーション ID 資格情報エラーの場合は、エラー メッセージの `{Y}` と比較します。 |
| `auditDetails.issuedBy` | 発行者の識別子。 次のセクションのチェックを使用して、Microsoft が失効を発行したかどうかを判断します。 |
| `auditDetails.reason` | 失効に関する任意の自由記述のコンテキスト。 テキストは異なる場合があり、誰が発行したかの証明ではありません。 |
| `auditDetails.fromDateTime` | 失効の監査の詳細に記録されたタイムスタンプ。 これを使用して、対応する監査イベントを見つけるのに役立ちます。 |

他の応答を次のように処理します。

- 空の `"value": []` は、そのオブジェクトに対して失効が返されなかったことを意味します。 引き続き他のオブジェクト タイプを確認します。
- オブジェクトが見つからない応答は、オブジェクトの種類がテナントに存在しないことを意味する可能性があります。 テナントとアプリケーション ID を確認し、他のオブジェクトの種類を確認します。
- 認可エラーは、失効情報が存在しないことを意味するものではありません。 結論を出す前に、アクセスまたは同意の問題を解決してください。
- 応答に `@odata.nextLink` が含まれている場合は、それに従って残りのエントリを調べます。

どちらのオブジェクトにも一致する失効が存在しない場合は、失敗した要求によって使用されたアプリケーション ID、テナント、および資格情報を確認してください。 次に説明する証拠がない限り、失敗を Microsoft のせいにしないでください。

### Microsoft が資格情報を取り消したかどうかを確認する

次のいずれかのチェックで、Microsoft によって開始された失効が確認されます。 両方を一致させる必要はありません。

#### 失効情報の発行者を確認する

一致する失効で `auditDetails.issuedBy` を調査します。 次の値と等しい場合は、Microsoft は資格情報を取り消しました。

```text
0e0fb671-b107-448b-a273-9d0ded7627a7
```

前のセクションの応答例には、この値が含まれています。 監査ログを使用してアクターを調査することもできます。

#### テナント監査ログを確認する

影響を受けるオブジェクトの失効を記録した更新を探します。

1. 影響を受けるテナントの[Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[レポート閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#reports-reader)としてサインインします。
2. **Entra ID**&gt;**監視と健康**&gt;**監査ログ**に移動します。
3. 失効を含むように日付範囲を設定します。 影響を受けるオブジェクトの **アプリケーションの更新** または **サービス プリンシパルの更新** アクティビティを探します。
4. イベントを開き、そのターゲット、変更されたプロパティ、およびイニシエーターを確認します。 **Azure Active Directory Protection Services** によって開始された対応する失効更新は、Microsoft が資格情報を取り消したことを意味します。

イベントが対象オブジェクトと失効に関連していることを確認します。関連のない更新ではありません。 イベントが見つからない場合は、時間範囲とテナントの [監査ログの保持期間](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/reference-reports-data-retention)を確認します。 監査履歴がないだけでは、誰が資格情報を取り消したかは特定できません。

### アプリケーション アクセスを復元する

アクセスを復元する前に、セキュリティ チームと資格情報および承認されていない変更を調査してください。 Microsoft がそれを取り消した場合は、その失効は資格情報が侵害されたことを示すものとして扱います。

推奨される復旧方法は、侵害された認証情報を置き換え、置き換え後の認証情報を使用するようにワークロードを更新することです。 侵害された資格情報は失効したままにし、脅威アクターが追加した認証情報またはアクセスを削除します。 アプリケーション資格情報のセットアップについては、「 [アプリケーション資格情報の追加と管理](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials)」を参照してください。

#### 失効を削除する

調査で失効が正しくなかったと判断され、証明書が安全に使用できる場合は、失効を解除できます。 影響を受けるオブジェクトの失効を管理するためのアクセス許可が必要です。

Warning

失効を削除すると、その他が有効であれば、その資格情報を再び使用できるようになります。 資格情報をローテーションしたり、脅威アクターのコピーを削除したりすることはありません。 サインイン エラーを解決するためだけに、侵害された認証情報の失効を解除しないでください。

1. 調査のために失効の詳細を保存します。 エントリを含むオブジェクト、およびそのエントリの最上位レベルの `id`を識別します。
2. `{appId}`をアプリケーション (クライアント) ID に置き換え、`{revocationId}`をその失効 ID に置き換えます。 エントリを含むオブジェクトのリクエストを使用します。

    アプリケーション オブジェクトの失効の場合:

    ```http
    DELETE https://graph.microsoft.com/beta/applications(appId='{appId}')/tokenRevocations/{revocationId}
    ```

    サービス プリンシパル オブジェクトの失効の場合:

    ```http
    DELETE https://graph.microsoft.com/beta/servicePrincipals(appId='{appId}')/tokenRevocations/{revocationId}
    ```

    これらのリクエストには、リクエスト本文は必要ありません。 削除するエントリのみを削除します。関係のない失効を消去しないでください。
3. 前の `GET` 要求を繰り返して、選択したエントリが消えたことを確認し、資格情報に影響を与える残りの失効があるかどうかを確認します。 1 つのオブジェクトからエントリを削除しても、もう一方のオブジェクトからエントリは削除されません。
4. 目的の資格情報を使用してトークンの取得を再試行します。 それでも失敗する場合は、新しいエラーと残っている失効項目を確認してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identities-faqs"} -->
## Microsoft Entra ワークロード ID に関してよくあるご質問 - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-faqs
- Service: entra-workload-id
- Article date: 2025-03-18
- Summary: Microsoft Entra ワークロード ID のライセンス プラン、特徴、機能について説明します。

[Microsoft Entra ワークロード ID](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-overview) は、**Free** と **Microsoft Entra ワークロード ID Premium** の 2 つのエディションでご利用いただけます。 ワークロード ID の無料エディションは、[Azure](https://azure.microsoft.com/) や [Power Platform](https://powerplatform.microsoft.com/) などの商用オンライン サービスのサブスクリプションに含まれています。 ワークロード ID Premium オファリングは、Microsoft の担当者、[オープン ボリューム ライセンス プログラム](https://www.microsoft.com/licensing/how-to-buy/how-to-buy)、[クラウド ソリューション プロバイダー プログラム](https://learn.microsoft.com/ja-jp/azure/lighthouse/concepts/cloud-solution-provider)から入手できます。 Azure と Microsoft 365 の利用者は、ワークロード ID Premium をオンラインで購入できます。

詳細については、「[ワークロード ID とは](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-overview)」を参照してください。

注

ワークロード ID Premium はスタンドアロン製品であり、他の Premium 製品プランには含まれません。 すべてのサブスクライバーには、ワークロード ID Premium 機能を使うためのライセンスが必要です。

詳しくは、[ワークロード ID の価格](https://www.microsoft.com/security/business/identity-access/microsoft-entra-workload-identities#office-StandaloneSKU-k3hubfz)に関するページをご覧ください。

このドキュメントでは、Microsoft Entra ワークロード ID についてお客様から最もよく寄せられる質問にお答えします。

[Microsoft Entra ワークロード ID](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-overview) (ワークロード ID Premium) は通常、Microsoft の担当者、オープン ボリューム ライセンス プログラム、クラウド ソリューション プロバイダー プログラムから入手できます。 Azure と Office 365 の利用者は、これをオンラインで購入できます。 ワークロード ID Premium は、スタンドアロンの Stock Keeping Unit (SKU) (ワークロード ID あたり 3 ドル/月) であり、別の SKU の一部ではありません。

無料機能には、Azure、Power Platform などの商用オンライン サービスのサブスクリプションが付属しています。 たとえば、マネージド ID や、ワークロード ID フェデレーションです。

### ワークロード ID Premium の機能はどのようなもので、どれが無料ですか?

| 機能 | 説明 | Free | Premium |
| --- | --- | --- | --- |
| **認証と権限承認** |  |  |  |
| ワークロード ID の作成、読み取り、更新、削除 | サービス間アクセスをセキュリティで保護するための ID を作成および更新します | はい | はい |
| ワークロード ID とトークンを認証して、リソースにアクセスします | Microsoft Entra ID を使用してリソース アクセスを保護する | はい | はい |
| ワークロード ID のサインイン アクティビティと監査証跡 | ワークロード ID の動作を監視および追跡します | はい | はい |
| **マネージド ID** | 資格情報の処理を行わずに、Azure で Microsoft Entra ID を使用する | はい | はい |
| ワークロード アイデンティティ フェデレーション | Microsoft Entra の保護されたリソースにアクセスするために、外部 ID プロバイダー (IdP) によってテストされたワークロードを使用します | はい | はい |
| **ライフサイクル管理** |  |  |  |
| アプリケーション管理ポリシー | IT 管理者は、アプリの構成方法に関するベスト プラクティスを適用できます | はい | はい |
| サービス プロバイダー によって割り当てられた特権ロールのアクセス レビュー | 影響が大きいアクセス許可を持つワークロード ID を注意深く監視します |  | はい |
| アプリの健康に関する推奨事項 | 未使用または非アクティブなワークロード ID とそのリスク レベルを特定します。 修復ガイドラインを取得します。 |  | はい |
| **Microsoft Entra 条件付きアクセス** |  |  |  |
| ワークロード ID 用の条件付きアクセス ポリシー | ワークロードがリソースにアクセスするための条件 (IP 範囲など) を定義します。 マネージド ID は対象としません。 |  | はい |
| **Microsoft Entra ID Protection** |  |  |  |
| ワークロード識別子の保護 | 侵害されたワークロード ID を検出して修復します |  | はい |

### ワークロード ID Premium プランはいくらですか?

[Microsoft Entra ワークロード ID Premium](https://www.microsoft.com/security/business/identity-access/microsoft-entra-workload-identities#office-StandaloneSKU-k3hubfz) は、1 ワークロード ID あたり 3 ドル/月です。

注

「[ワークロード ID 用の条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/workload-identity)」をご確認ください。

### ライセンスはいくつ必要ですか? Microsoft アプリケーションとマネージド ID を含むすべてのワークロード ID についてライセンスが必要ですか?

ライセンスが必要なのは、Premium 機能の対象になるワークロード ID のみです。 一覧表示されているライセンス エンタープライズ アプリとサービス プリンシパルは、Microsoft Entra 管理センターで、[ワークロード ID] ランディング ページの最初のカテゴリに表示されます。 エンタープライズ アプリとサービス プリンシパルのサブセットに Premium 機能を使用するには、要件に合わせて調整された必要なライセンスを調達してください。 マネージド ID に対して[アクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review)を使うと、例外が発生します。 グラフ内のマネージド ID の数に基づいてライセンスを取得してください。

シングルテナント アプリケーションのワークロード ID には条件付きアクセスを使用できます。 [ID 保護](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-workload-identity-risk)は、エンタープライズ アプリ/サービス プリンシパルのシングルテナント アプリケーションとマルチテナント アプリケーションを保護します。 Microsoft アプリとマネージド ID は、条件付きアクセスと ID 保護の対象ではありません。 アクセス レビューは、特権ロールに割り当てられたサービス プリンシパル (マネージド ID を含む) に適用されます。 この機能には、レビュー担当者に対する Microsoft Entra ID P2 ライセンスと、アクセス レビューのサービス プリンシパルに対するワークロード ID Premium ライセンスが必要です。

### ワークロード ID Premium プランを購入するにはどうすればよいですか?

Azure または Microsoft 365 の現行または新規のサブスクリプションが必要です。 資格情報を使って [Microsoft Entra 管理センター](https://entra.microsoft.com/)にサインインして、ワークロード ID ライセンスを購入してください。

### ライセンスには、個々のワークロード ID の割り当てが必要ですか?

いいえ。ライセンスの割り当ては必要ありません。 テナント内の 1 つのライセンスにより、すべてのワークロード ID ですべての機能を利用できるようになります。

### ワークロード ID に割り当てられたライセンスを追跡するにはどうすればよいですか?

残念ながら、その情報を追跡するためのダッシュボードは提供されていません。 **[分析情報とレポート]** 領域で、ワークロード ID を対象とする有効な条件付きアクセス ポリシーを追跡できます。

[Image: [サービス プリンシパルのサインイン] の [影響の概要] のスクリーンショット。]

### ワークロード ID Premium を無料で試用できますか?

はい。 [90 日間の無料試用版](https://entra.microsoft.com/#view/Microsoft_Azure_ManagedServiceIdentity/WorkloadIdentitiesBlade)を入手できます。 モダン チャネルでは、30 日間の試用版を入手できます。 [Microsoft Azure Government](https://azure.microsoft.com/global-infrastructure/government/) クラウドでは無料試用版を利用できません。

### Azure Government クラウドではワークロード ID Premium プランを利用できますか?

はい。 Azure Government クラウドのお客様の場合は、アカウント マネージャーにお問い合わせください。

### Microsoft Entra ID P1、P2、ワークロード ID Premium のライセンスを 1 つのテナントで使用できますか?

はい。1 つのテナントにライセンスを混在させることができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identities-federated-credential-mutable-subjects"} -->
## フェデレーション ID 資格情報の変更可能なサブジェクト - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-federated-credential-mutable-subjects
- Service: entra-workload-id
- Article date: 2026-07-28
- Summary: 変更可能な OIDC サブジェクト クレームによって Microsoft Entra のフェデレーション ID 資格情報がサブジェクトの再利用にさらされる仕組みと、不変クレームがそのリスクを軽減する方法について説明します。

変更可能なサブジェクトは、外部発行者が変更または再利用できる名前から構築される OpenID Connect (OIDC) サブジェクト (`sub`) 要求値です。 Microsoft Entra のフェデレーション ID 資格情報は、外部発行元のトークン内のクレーム、特に `sub` クレームを照合することで、信頼関係を確立します。 そのサブジェクトが変更可能な値から派生した場合、同じ識別子が後で別のワークロードに属している可能性があるため、信頼関係があいまいになる可能性があります。

この記事では、サブジェクトを変更可能にする理由、変更可能なサブジェクトによって発生するセキュリティ リスク、およびフェデレーション ID 資格情報が意図したワークロードのみを信頼し続けるために、不変のサブジェクトに信頼を固定する方法について説明します。

### 件名を変更可能にする内容

サブジェクトは、発行者が変更またはリサイクルできる値から派生した場合に変更可能です。 次のような例がよく見られます。

- 名前が変更、転送、または削除され、同じ名前で再作成されたプロジェクトまたはリポジトリ。
- 名前が変更され、後で再利用されるグループ、名前空間、または組織ハンドル。
- 安定した内部 ID ではなく、ユーザー名に基づくユーザー識別子。

これに対し、変更できない識別子は変更またはリサイクルできません。 元のリソースまたはワークロードに永続的に固定された状態が維持されます。 発行者が不変識別子を公開している場合は、それらの値を信頼の基点とします。

### 変更可能なサブジェクトのセキュリティ リスク

変更可能なサブジェクトに対する信頼を照合すると、フェデレーション ID 資格情報が 2 つの関連するリスクに公開されます。

#### サブジェクトのリサイクル

主なリスクは、サブジェクトのリサイクルです。 次のように展開できます。

1. 管理者は、名前ベースのサブジェクトを信頼するフェデレーション ID 資格情報を作成します。
2. 元のリソースが削除、名前変更、または転送されます。
3. 識別子が再び使用可能になります。
4. 別のパーティがその識別子を取得します。
5. パーティーのトークンによって、既存のフェデレーション ID 資格情報と一致するサブジェクトが生成されるようになりました。
6. パーティは、元のワークロードのみを対象としたアクセス権を取得します。

#### 未解決のフェデレーション ID 資格情報

孤立したフェデレーション ID 資格情報とは、信頼していたワークロードがすでに存在しなくなった後も、構成された状態のまま残っている資格情報のことです。 孤立した認証情報は、特にサブジェクトの再利用に対して脆弱です。信頼されている名前が再び使用可能になっている可能性があるため、別のワークロードのトークンでも照合条件を満たしてしまうことがあります。

### フェデレーション ID 資格情報の推奨される管理方法

テナント管理者は信頼するユーザーを決定し、Microsoft Entraはその信頼を正確に表現するメカニズムを提供します。 信頼体制を強化するには、次のプラクティスに従います。

- **変更できないサブジェクトを優先します。** 発行者が不変のサブジェクトを公開している場合は、名前ではなくそのサブジェクトに一致するように、フェデレーション ID 資格情報または柔軟なフェデレーション ID 資格情報を構成してください。
- **不要な資格情報を削除します。** ワークロードが存在しなくなったフェデレーション ID 資格情報を削除します。
- **定期的に確認します。** フェデレーション ID 資格情報を定期的に監査して、それらが意図したワークロードにまだ対応していること、および一致した値が不変であることを確認します。
- **最小権限の適用範囲を限定します。** ワークロードに必要なアクセス許可のみを付与して、不一致が影響を受けないようにします。

### 不変のサブジェクトに信頼を固定する

サブジェクトのリサイクルに抵抗する最も強い方法は、不変のサブジェクトを信頼することです。 一部の発行者は、名前ではなく安定した内部 ID から構築された `sub` 要求をワークロードに提示できます。 発行者がこのオプションをサポートしている場合は、変更できないサブジェクトと一致するようにフェデレーション ID 資格情報を構成します。

変更できないサブジェクトは、次の 2 つの方法で照合できます。

- 標準のフェデレーション ID 資格情報は、 `sub` 値と正確に一致します。
- [柔軟なフェデレーション ID 資格情報は](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-flexible-federated-identity-credentials)、複数の分岐やタグなどの場合にワイルドカードをサポートする要求照合式を使用して、`sub`要求と一致します。

### GitLab: 変更できないサブジェクトを使用する

GitLab は、以前は変更可能なサブジェクトを生成し、変更できないオプションを提供する発行者の例です。 既定では、GitLab はプロジェクト パスから `sub` 要求をビルドします。これは名前ベースで変更可能です。

```json
{
  "iss": "https://gitlab.com",
  "sub": "project_path:acme-group/billing-service:ref_type:branch:ref:main"
}
```

グループまたはプロジェクト パスの名前を変更、転送、または再利用できるため、 `project_path` を持つサブジェクトは、サブジェクトのリサイクルに公開されます。

GitLab では、次の 2 つの方法でこのリスクが軽減されます。

- **プラットフォーム保護。** 以前に削除または名前変更された別のプロジェクトに名前空間パスが属していた場合、GitLab は CI ID トークンの発行をブロックします。
- **変更できないサブジェクト。** GitLab を使用すると、プロジェクトは、`project_id`ではなく、変更できない`project_path`を導く主題を提示できます。 これを有効にするには、GitLab Projects API を使用して `ci_id_token_sub_claim_components` を `["project_id", "ref_type", "ref"]` などの値に設定します。 次に、件名にプロジェクト ID が付きます。

```json
{
  "iss": "https://gitlab.com",
  "sub": "project_id:57382910:ref_type:branch:ref:main"
}
```

GitLab の件名は、 `project_path` または `project_id`でリードしますが、両方をリードすることはありません。 `project_id`は 1 回割り当てられ、再利用されないため、パスが後で名前変更または再利用された場合でも、元のプロジェクトに結び付けられたサブジェクトが続きます。

プロジェクトが変更できないサブジェクトを提示した後、Microsoft Entraの信頼をそのサブジェクトに固定します。 柔軟なフェデレーション ID 資格情報は、変更できないサブジェクトと一致し、ワイルドカードを使用してすべてのブランチとタグをカバーできます。

```json
{
  "name": "gitlab-billing-service-immutable",
  "issuer": "https://gitlab.com",
  "claimsMatchingExpression": {
    "value": "claims['sub'] matches 'project_id:57382910:*'",
    "languageVersion": 1
  },
  "audiences": ["api://AzureADTokenExchange"]
}
```

#### GitLab: 必要な変更できない要求を柔軟なフェデレーション ID 資格情報に追加する

GitLab の場合、柔軟なフェデレーション ID 資格情報は、 `sub` 要求と、次の 1 つ以上の追加要求と一致する必要があります。

- `project_id` は、ジョブを実行するプロジェクトを識別します。
- `namespace_id` は、プロジェクトの名前空間を識別します。
- `user_id` は、ジョブを実行するユーザーを識別します。

これらの追加の要求は、 `sub` が `project_path` または `project_id`で始まるかどうかに関係なく必要です。 目的の信頼境界を表す要求を含めます。

次の資格情報は、変更できないプロジェクトのサブジェクトと一致し、プロジェクトと名前空間を個別に検証します。

```json
{
  "name": "gitlab-billing-service-immutable",
  "issuer": "https://gitlab.com",
  "claimsMatchingExpression": {
    "value": "claims['sub'] matches 'project_id:57382910:*' and claims['project_id'] eq '57382910' and claims['namespace_id'] eq '<namespace-id>'",
    "languageVersion": 1
  },
  "audiences": ["api://AzureADTokenExchange"]
}
```

特定のユーザーが実行するジョブに対する信頼を制限するには、 `user_id`とも一致します。

```json
{
  "name": "gitlab-billing-service-user",
  "issuer": "https://gitlab.com",
  "claimsMatchingExpression": {
    "value": "claims['sub'] matches 'project_id:57382910:*' and claims['project_id'] eq '57382910' and claims['namespace_id'] eq '<namespace-id>' and claims['user_id'] eq '<user-id>'",
    "languageVersion": 1
  },
  "audiences": ["api://AzureADTokenExchange"]
}
```

プレースホルダーの値を GitLab ID トークンの ID に置き換えます。 GitLab には、すべての ID トークンに `project_id`、 `namespace_id`、および `user_id` が含まれています。

#### Azure CLIを使用して柔軟なフェデレーション ID 資格情報を作成する

Azure CLIを使用して柔軟なフェデレーション ID 資格情報を作成するには、資格情報本文を`credential.json`などのファイルに保存し、`az rest`を使用してMicrosoft Graphに投稿します。

```azurecli
az rest --method POST \
  --uri "https://graph.microsoft.com/beta/applications/<app-object-id>/federatedIdentityCredentials" \
  --headers "Content-Type=application/json" \
  --body "@credential.json"
```

`<app-object-id>`をアプリ登録のオブジェクト ID に置き換えます。 Microsoft Graphは、要求が成功したときに、`claimsMatchingExpression`値を含む、作成された資格情報を返します。

GitLab サブジェクトとMicrosoft Entra資格情報を構成するには、次のリソースを参照してください。

- [GitLab: クラウド サービスに接続する](https://docs.gitlab.com/ci/cloud_services/)
- [GitLab: プロジェクト ID をサブジェクトとして使用する](https://docs.gitlab.com/ci/cloud_services/#use-the-project-id-as-the-subject)
- [GitLab: プロジェクトを更新する](https://docs.gitlab.com/api/projects/#update-a-project)
- [柔軟なフェデレーション ID 資格情報を設定する](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-set-up-flexible-federated-identity-credential)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identities-flexible-federated-identity-credentials"} -->
## 柔軟なフェデレーション ID 資格情報 (プレビュー) - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-flexible-federated-identity-credentials
- Service: entra-workload-id
- Article date: 2026-09-18
- Summary: Microsoft Entra ワークロード ID	 の柔軟なフェデレーション ID 資格情報が、アプリケーションおよびユーザー割り当てマネージド ID とどのように機能するかについて説明します。

柔軟なフェデレーション ID 資格情報は、既存のフェデレーション ID 資格情報モデルを強化する Microsoft Entra ワークロード ID の高度な機能です。 この記事では、これらの資格情報のしくみ、その利点、および現在の制限について説明します。

柔軟なフェデレーション ID 資格情報を使用すると、受信 `subject` 要求を照合し、カスタム要求を含めることができるように制限された式言語を使用できるため、ワークロード ID フェデレーションでの管理オーバーヘッドとアドレススケールの制限を減らすことができます。 Microsoft Entra を使用して外部ワークロードの認証を効率化する場合、このガイドでは、この強力な機能を使用するために必要な分析情報と手順について説明します。

### 柔軟なフェデレーション ID 資格情報を使用する理由

ワークロード ID フェデレーション内でフェデレーション ID 資格情報の現在の動作では、フェデレーション ID 資格情報の定義済みの 、、および  を、Microsoft Entra に送信されるトークンに含まれる 、、および  と比較するときに、明示的な照合が必要です。 特定のアプリケーションまたはユーザー割り当てマネージド ID の現在の制限である 20 のフェデレーション ID 資格情報と組み合わせると、スケール制限にすぐに達する可能性があります。

柔軟なフェデレーション ID 資格情報は、着信 `subject` 要求と照合するときに制限付き式言語を使用できるようにすることで、既存のフェデレーション ID 資格情報モデルを拡張します。 また、フェデレーション ID 資格情報に許可されている特定のカスタム要求を含めることにより、フェデレーション ID 資格情報承認モデルを `subject`、`issuer`、および `audience` 要求を超えて拡張することもできます。

柔軟なフェデレーション ID 資格情報は、Microsoft Entra で外部ワークロードを認証しようとしたときの管理オーバーヘッドを軽減し、ワークロード ID フェデレーション実装のスケール制限に対処するのに役立ちます。

### 柔軟なフェデレーションID資格情報はどのように機能しますか？

柔軟なフェデレーション ID 資格情報では、フェデレーション ID 資格情報によって提供されるベースライン機能は変更されません。 これらの信頼関係は、外部 IdP のトークンをアプリケーションまたはユーザー割り当てマネージド ID によって信頼する必要があることを示すために引き続き使用されます。 代わりに、以前は複数のフェデレーション ID 資格情報を 1 つの柔軟なフェデレーション ID 資格情報で管理する必要があるシナリオを有効にすることで、フェデレーション ID 資格情報の機能を拡張します。 いくつかの例を次に示します。

- さまざまなワークフローを含む GitHub リポジトリ。それぞれが異なるブランチで実行されている (または複数のブランチで使用されている)。 以前は、ワークフローを実行できるブランチごとに一意のフェデレーション ID 資格情報が必要でした。 柔軟なフェデレーション ID 資格情報を使用すると、このシナリオを 1 つのフェデレーション ID 資格情報で管理できます。
- Terraform Cloud `run_phases` プラン。それぞれに一意のフェデレーション ID 資格情報が必要です。 柔軟なフェデレーション ID 資格情報を使用すると、1 つの柔軟なフェデレーション ID 資格情報で管理できます。
- GitHub のカスタム `job_workflow_ref` 要求に対してワイルドカードを使用できる再利用可能な GitHub Actions ワークフロー。

手記

現在、柔軟なフェデレーション ID 資格情報のサポートは、GitHub、GitLab、Terraform Cloud で発行されたトークンに対して照合するために提供されています。 アプリケーション オブジェクトとユーザー割り当てマネージド ID に対して柔軟なフェデレーション ID 資格情報を構成できます。

### サポートされている ID リソース

柔軟なフェデレーション ID 資格情報は、アプリケーションとユーザー割り当てマネージド ID でサポートされます。

### 柔軟なフェデレーション ID 資格情報の言語構造

柔軟なフェデレーション ID 資格情報式は、要求の参照、演算子、および比較の 3 つの部分で構成されます。 各パーツの内訳については、次の表を参照してください。

| 名前 | 説明 | 例 |
| --- | --- | --- |
| クレームの検索 | クレームの参照は、`claims['<claimName>']` のパターンに従わなければなりません | `claims['sub']` |
| オペレーター | 演算子の部分は、クレームルックアップと比較対象から1つのスペースで区切られた演算子名だけである必要があります。 | `matches` |
| 比較対照値 | 比較対象には、ルックアップで指定された要求を比較する対象が含まれています。これは単一引用符内に含まれている必要があります | `'repo:contoso/contoso-repo:ref:refs/heads/*'` |

まとめると、GitHub の柔軟なフェデレーション ID 資格情報式の例は、次のような JSON オブジェクトになります。 GitHub式は、`sub`と少なくとも 1 つの変更できない要求と一致する必要があります。

```json
"claims['sub'] matches 'repo:contoso/contoso-repo:ref:refs/heads/*' and claims['repository_id'] eq '456789'"
```

### 柔軟なフェデレーテッドID認証表現言語の機能

柔軟なフェデレーションアイデンティティ資格情報は、現在、有効化された発行者全体で少数のオペレーターの使用をサポートしています。 一重引用符は、柔軟なフェデレーション ID 資格情報式言語内でエスケープ文字として解釈されます。

| オペレーター | 説明 | 例 |
| --- | --- | --- |
| `matches` | 指定した要求に対して、単一文字 (`?`で示される) および複数文字 (`*`で示される) ワイルドカード照合の使用を有効にします。 | • `"claims['sub'] matches 'repo:contoso/contoso-repo:ref:refs/heads/*' and claims['repository_id'] eq '456789'"`• `"claims['sub'] matches 'repo:contoso/contoso-repo-*:ref:refs/heads/????' and claims['repository_owner_id'] eq '123456'"` |
| `eq` | 指定した要求に対して明示的に照合するために使用されます | • `"claims['sub'] eq 'repo:contoso/contoso-repo:ref:refs/heads/main' and claims['repository_id'] eq '456789'"` |
| `and` | 複数の要求に対して式を組み合わせるブール演算子 | • `"claims['sub'] eq 'repo:contoso/contoso-repo:ref:refs/heads/main' and claims['repository_id'] eq '456789' and claims['job_workflow_ref'] matches 'foo-org/bar-repo/.github/workflows/*@refs/heads/main'"` |

### 発行者 URL、サポートされているクレーム、およびプラットフォームごとの演算子

使用しているプラットフォームに応じて、さまざまな発行者の URL、要求、および演算子を実装する必要があります。 次のタブを使用して、選択したプラットフォームを選択します。

## [GitHub](#tab/github)
サポートされている発行者 URL: `https://token.actions.githubusercontent.com`

GitHubの場合、柔軟なフェデレーション ID 資格情報は、`sub`要求と、次の変更できない要求のいずれかまたは両方と一致する必要があります。

- `repository_id` は、ワークフローが実行されるリポジトリを識別します。
- `repository_owner_id` はリポジトリの所有者を識別します。

これらの要求は、 `sub` が名前ベースの形式、カスタマイズされた形式、または変更できない形式を使用しているかどうかに関係なく必要です。 `repository_id`を使用して、資格情報をリポジトリにバインドします。 また、リポジトリが特定の所有者と一緒に残る必要がある場合も、 `repository_owner_id` と一致します。

要求ごとにサポートされる要求と演算子:

- 要求 `sub` では、演算子の `eq` と `matches` がサポートされます
- 要求 `job_workflow_ref` では、演算子の `eq` と `matches` がサポートされます
- 要求 `repository_id` は演算子をサポートします `eq`
- 要求 `repository_owner_id` は演算子をサポートします `eq`

手記

2026 年 7 月 15 日以降、GitHubは、作成、名前変更、または転送されるリポジトリに変更できない形式を自動的に適用します。 既存のリポジトリは、オプトインするまで名前ベースの形式を保持します。 詳細については、GitHub変更ログの [OIDC トークンGitHub Actions変更できないサブジェクト要求](https://github.blog/changelog/2026-04-23-immutable-subject-claims-for-github-actions-oidc-tokens/)を参照してください。

## [GitLab](#tab/gitlab)
サポートされている発行者 URL: `https://gitlab.com`、`https://gitlab.example.com`、`https://gitlab.example.ca`。`example` は任意の文字列にすることができます。

GitLab で変更可能なサブジェクトを使用する場合、柔軟なフェデレーション ID 資格情報式は、 `sub` と `project_id` 要求と一致する必要があります。

要求ごとにサポートされる要求と演算子:

- 要求 `sub` では、演算子の `eq` と `matches`がサポートされます。
- 要求 `project_id` では、演算子の `eq`がサポートされます。

## [Terraform Cloud](#tab/terraformcloud)
サポートされている発行者 URL: `https://app.terraform.io`、`https://app.eu.terraform.io`

要求ごとにサポートされる要求と演算子:

- 要求 `sub` では、演算子の `eq` と `matches` がサポートされます

---

### Azure CLI、Azure PowerShell、Terraform プロバイダー

明示的な柔軟なフェデレーション ID 資格情報のサポートは、Azure CLI、Azure PowerShell、または Terraform プロバイダー内にはまだ存在しません。 これらのツールのいずれかを使用して柔軟なフェデレーション ID 資格情報を構成しようとすると、エラーが表示されます。 さらに、Microsoft Graph または Azure portal を使用して柔軟なフェデレーション ID 資格情報を構成し、これらのツールのいずれかでその柔軟なフェデレーション ID 資格情報を読み取ろうとすると、エラーが表示されます。

Azure CLI の `az rest` メソッドを使用して、柔軟なフェデレーション ID 資格情報の作成と管理のために REST API 要求を行うことができます。

#### Application

```bash
az rest --method post \
    --url https://graph.microsoft.com/beta/applications/{objectId}/federatedIdentityCredentials
    --body "{'name': 'FlexFic1', 'issuer': 'https://token.actions.githubusercontent.com', 'audiences': ['api://AzureADTokenExchange'], 'claimsMatchingExpression': {'value': 'claims[\'sub\'] matches \'repo:contoso/contoso-repo:ref:refs/heads/*\' and claims[\'repository_id\'] eq \'456789\'', 'languageVersion': 1}}"
```

#### ユーザー指定のマネージド ID

ユーザー割り当てマネージド ID には、Azure Resource Manager のフェデレーション ID 資格情報リソースを使用します。

```azurecli
az rest --method put \
    --url "https://management.azure.com/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.ManagedIdentity/userAssignedIdentities/{identityName}/federatedIdentityCredentials/{credentialName}?api-version=2025-01-31-preview" \
    --body "{'properties': {'issuer': 'https://token.actions.githubusercontent.com', 'audiences': ['api://AzureADTokenExchange'], 'claimsMatchingExpression': {'value': 'claims[\'sub\'] matches \'repo:contoso/contoso-repo:ref:refs/heads/*\' and claims[\'repository_id\'] eq \'456789\'', 'languageVersion': 1}}}"
```

### 柔軟なフェデレーション ID 資格情報のプロパティ

- `audiences`: 外部トークンに表示できる対象ユーザー。 このフィールドは必須であり、Microsoft Entra ID の `api://AzureADTokenExchange` に設定する必要があります。 受信トークンの `aud` 要求で、Microsoft ID プラットフォームが受け入れる必要がある内容が記載されています。 この値は、外部 ID プロバイダーの Microsoft Entra ID を表し、ID プロバイダー間で固定値はありません。このトークンの対象ユーザーとして機能するには、IdP に新しいアプリケーション登録を作成する必要がある場合があります。
- `issuer`: 外部 ID プロバイダーの URL。 交換する外部トークンの `issuer` 要求と一致する必要があります。
- `subject`: 外部 ID プロバイダー内の外部ソフトウェア ワークロードの識別子。 対象ユーザーの値と同様に、各 IdP では独自の GUID、場合によってはコロンで区切られた識別子、場合によっては任意の文字列が使用されるため、固定形式はありません。 ここでの値は、Microsoft Entra ID に提示されるトークン内の `sub` 要求と一致する必要があります。 `subject` が定義されている場合は、`claimsMatchingExpression` を null に設定する必要があります。
- `name`: 資格情報を識別する一意の文字列。 アプリケーションの場合、このプロパティは代替キーであり、 [GET](https://learn.microsoft.com/ja-jp/graph/api/federatedidentitycredential-get) および [UPSERT](https://learn.microsoft.com/ja-jp/graph/api/federatedidentitycredential-upsert) 操作を使用して資格情報を参照するために使用できます。 ユーザー割り当てマネージド ID の場合、資格情報名は Azure Resource Manager リソース パスの一部です。
- `claimsMatchingExpression`: `value` と `languageVersion`の 2 つのプロパティを含む新しい複合型。 値を使用して式を定義し、`languageVersion` を使用して、使用される柔軟なフェデレーション ID 資格情報式言語 (FFL) のバージョンを定義します。 `languageVersion` は常に 1 に設定する必要があります。 `claimsMatchingExpression` が定義されている場合は、`subject` を null に設定する必要があります。

アプリケーションの場合、これらのプロパティはMicrosoft Graph `federatedIdentityCredentials` リソースの一部です。 ユーザー割り当てマネージド ID の場合、Azure Resource Managerは、`Microsoft.ManagedIdentity`フェデレーション ID 資格情報リソースを介してプロパティを受け入れて返します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identities-github-immutable-subjects"} -->
## GitHub Actions のフェデレーション資格情報をイミュータブルなサブジェクトに移行する - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-github-immutable-subjects
- Service: entra-workload-id
- Article date: 2026-07-28
- Summary: 変更可能なサブジェクトからGitHubの変更できないサブジェクト形式にGitHub ActionsのMicrosoft Entraフェデレーション ID 資格情報を移行する方法について説明します。

Microsoft Entra フェデレーション ID 資格情報は、GitHub が発行する OpenID Connect (OIDC) トークン内のサブジェクト (`sub`) クレームを照合することで、GitHub Actions ワークフローとの信頼関係を確立します。 GitHubの元のサブジェクトはリポジトリと所有者の名前から作成され、名前の変更、転送、または再利用が可能です。 名前ベースのサブジェクトを信頼するフェデレーション ID 資格情報は、 *サブジェクトのリサイクル*に公開され、後で別のリポジトリまたは所有者が資格情報に一致するトークンを生成します。 このリスクの詳細については、 [フェデレーション ID 資格情報の変更可能なサブジェクト](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-federated-credential-mutable-subjects)を参照してください。

GitHubでは、変更できないリポジトリと所有者 ID を埋め込む不変のサブジェクト形式が提供されるようになりました。 この記事では、ダウンタイムなしで既存のフェデレーション ID 資格情報をその形式に移行する方法について説明します。不変サブジェクトの新しい資格情報を作成し、GitHubで変更できないサブジェクトを有効にし、ワークフローを検証してから、古い資格情報を削除します。

### 変更できないサブジェクト形式を理解する

GitHubの元のサブジェクトは名前ベースです。 たとえば、`main` リポジトリの `contoso/payments-api` ブランチで実行されているワークフローでは、次の件名が生成されます。

```text
repo:contoso/payments-api:ref:refs/heads/main
```

変更できない形式では名前が保持されますが、変更できない所有者 ID とリポジトリ ID が追加され、 `@` シンボルで区切られます。

```text
repo:<owner>@<owner_id>/<repo>@<repo_id>:ref:refs/heads/main
```

所有者 ID とリポジトリ ID は 1 回割り当てられ、再利用されないため、リポジトリの名前変更、転送、再作成は変更されません。 変更できないサブジェクトを信頼するフェデレーション ID 資格情報は、元のリポジトリにバインドされたままです。

Note

変更できないサブジェクトは、GitHub.com に適用されます。 GitHub Enterprise Server では使用できません。

### 変更できないリポジトリと所有者 ID を取得する

変更できないサブジェクトをビルドするには、GitHubから数値の所有者 ID とリポジトリ ID を取得します。 これらの ID は、GitHubの OIDC 設定と REST API を通じて使用できます。

名前と ID を組み合わせて、変更できないサブジェクトを形成します。 たとえば、所有者 `contoso` が ID `5544123` を持ち、リポジトリ `payments-api` に ID `821093847`がある場合、 `main` ブランチの変更できないサブジェクトは次のようになります。

```text
repo:contoso@5544123/payments-api@821093847:ref:refs/heads/main
```

### 変更できないサブジェクトのフェデレーション ID 資格情報を作成する

既存のサブジェクトと共に、変更できないサブジェクトの新しいフェデレーション ID 資格情報を作成します。 両方の資格情報を設定したままにすると、変更を検証しながらワークフローを実行し続けることができます。

作成した変更できないサブジェクトを使用して、資格情報本文を `credential.json` などのファイルに保存します。

```json
{
  "name": "payments-api-main-immutable",
  "issuer": "https://token.actions.githubusercontent.com",
  "subject": "repo:contoso@5544123/payments-api@821093847:ref:refs/heads/main",
  "audiences": ["api://AzureADTokenExchange"]
}
```

Azure CLIを使用して資格情報を作成します。

```azurecli
az ad app federated-credential create \
  --id <application-object-id> \
  --parameters ./credential.json
```

`<application-object-id>`をアプリ登録のオブジェクト ID に置き換えます。 異なるブランチや環境など、ワークフローが提示するサブジェクトごとに 1 つの資格情報を作成します。

#### 柔軟なフェデレーション ID 資格情報に必要な要求を追加する

GitHubの場合、柔軟なフェデレーション ID 資格情報は、`sub`要求と、次の追加要求のいずれかまたは両方と一致する必要があります。

- `repository_id` は、ワークフローが実行されるリポジトリを識別します。
- `repository_owner_id` はリポジトリの所有者を識別します。

これらの追加の要求は、 `sub` が名前ベースの形式、カスタマイズされた形式、または変更できない形式を使用しているかどうかに関係なく必要です。 目的の信頼境界を表す要求を含めます。

次の資格情報は、変更できないサブジェクトと一致し、リポジトリを個別に検証します。

```json
{
  "name": "github-repository-immutable",
  "issuer": "https://token.actions.githubusercontent.com",
  "claimsMatchingExpression": {
    "value": "claims['sub'] matches 'repo:octo-org@123456/octo-repo@456789:*' and claims['repository_id'] eq '456789'",
    "languageVersion": 1
  },
  "audiences": ["api://AzureADTokenExchange"]
}
```

リポジトリを特定の所有者と一緒に残す必要がある場合は、 `repository_owner_id`とも一致します。

```json
{
  "name": "github-repository-owner-immutable",
  "issuer": "https://token.actions.githubusercontent.com",
  "claimsMatchingExpression": {
    "value": "claims['sub'] matches 'repo:octo-org@123456/octo-repo@456789:*' and claims['repository_id'] eq '456789' and claims['repository_owner_id'] eq '123456'",
    "languageVersion": 1
  },
  "audiences": ["api://AzureADTokenExchange"]
}
```

この例の値を、GitHub OIDC トークンの ID に置き換えます。 GitHubは、トークン内の個別の要求として`repository_id`と`repository_owner_id`を提供します。

### GitHubで変更できないサブジェクトを有効にする

リポジトリまたは組織の OIDC 設定から、変更できないサブジェクト形式にリポジトリを選択します。 GitHubには、UI コントロールと API コントロールの両方と、ワークフローが出力するサブジェクトを示すプレビュー エンドポイントが用意されているため、値を信頼する前に確認できます。 現在の手順については、[GitHub OpenID Connect リファレンスを参照してください](https://docs.github.com/en/actions/reference/security/oidc)。

オプトインした後、GitHubは、一致するように資格情報を構成した変更できないサブジェクトを使用するトークンを発行します。

Note

2026 年 7 月 15 日以降、GitHubは、作成、名前変更、または転送されるリポジトリに変更できない形式を自動的に適用します。 既存のリポジトリは、オプトインするまで名前ベースの形式を保持します。 詳細については、GitHub変更ログの [OIDC トークンGitHub Actions変更できないサブジェクト要求](https://github.blog/changelog/2026-04-23-immutable-subject-claims-for-github-actions-oidc-tokens/)を参照してください。

### 古い資格情報を検証して削除する

新しい資格情報が設定され、変更できないサブジェクトGitHub出力されたら、ワークフローが動作することを確認してから、古い資格情報を削除します。

1. GitHub Actions ワークフローを実行し、新しい資格情報を使用してMicrosoft Entraに対して認証されることを確認します。
2. 変更できないサブジェクトに対してワークフローが成功したら、変更可能な資格情報が残されないように、古い名前ベースの資格情報を削除します。

    ```azurecli
    az ad app federated-credential delete \
      --id <application-object-id> \
      --federated-credential-id <old-credential-id>
    ```

    `<application-object-id>`をアプリ登録のオブジェクト ID に置き換え、`<old-credential-id>`古い名前ベースの資格情報の ID に置き換えます。

古い資格情報を削除すると、未解決の変更可能なサブジェクト信頼が削除され、移行が完了します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identities-overview"} -->
## ワークロードアイデンティティー - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-overview
- Service: entra-workload-id
- Article date: 2026-05-08
- Summary: Microsoft Entra でワークロード ID を使用する際の概念およびサポートされるシナリオについて説明します。

ワークロード ID とは、他のサービスやリソースを認証してアクセスするためにソフトウェア ワークロード (アプリケーション、サービス、スクリプト、コンテナーなど) に割り当てる ID です。 この用語は業界全体で一貫していませんが、通常、ワークロード ID は、一部のシステムでソフトウェア エンティティを認証するために必要になるものです。 たとえば、GitHub Actions から Azure サブスクリプションにアクセスするには、それらのサブスクリプションにアクセスできるワークロード ID がアクションに必要です。 ワークロード ID は、Amazon S3 バケットへの読み取り専用アクセスを持つ EC2 インスタンスにアタッチされた AWS サービス ロールである場合もあります。

Microsoft Entra では、ワークロード ID はアプリケーション、サービス プリンシパル、マネージド ID です。

[アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)は、アプリケーション オブジェクトによって定義される抽象エンティティ (テンプレート) です。 アプリケーション オブジェクトは、すべてのテナントにわたって使用するためのアプリケーションの*グローバル*な表現です。 アプリケーション オブジェクトでは、トークンの発行方法、アプリケーションがアクセスする必要があるリソース、アプリケーションが実行できるアクションが記述されます。

[サービス プリンシパル](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)は、特定のテナント内のグローバル アプリケーション オブジェクトの*ローカル*表現、つまりアプリケーション インスタンスです。 アプリケーション オブジェクトは、アプリケーションが使用されるすべてのテナントで、サービス プリンシパル オブジェクトを作成するためのテンプレートとして使用されます。 サービス プリンシパル オブジェクトには、特定のテナント内でアプリが実際に実行できること、アプリにアクセスできるユーザー、アプリからアクセスできるリソースを定義します。

[マネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) は、開発者が資格情報を管理する必要をなくす特別な種類のサービス プリンシパルです。

Microsoft Entra ID のワークロード ID を使用するいくつかの方法を次に示します:

- 管理者またはユーザーの同意に基づいて Web アプリが Microsoft Graph にアクセスできるようにするアプリ。 このアクセスは、ユーザーの代わりに行われることも、アプリケーションの代わりに行われることもあります。
- Azure Key Vault や Azure Storage などの Azure リソースへのアクセス権を持つサービスをプロビジョニングするために開発者が使用するマネージド ID。
- CI/CD パイプラインで Web アプリを GitHub から Azure App Service にデプロイできるようにするために、開発者が使用するサービス プリンシパル。

### ワークロード ID、その他のマシン ID、人間の ID

大まかに言えば、ID には人間の ID と機械/人間以外の ID の 2 種類があります。 ワークロード ID とデバイス ID は、マシン (または人間以外) の ID と呼ばれるグループを構成します。 ワークロード ID はソフトウェア ワークロードを表し、デバイス ID はデスクトップ コンピューター、モバイル、IoT センサー、IoT マネージド デバイスなどのデバイスを表します。 マシン ID は、従業員 (社内労働者、現場従業員) や外部ユーザー (顧客、コンサルタント、ベンダー、パートナー) などの人々を表す人間の ID とは異なります。

[Image: さまざまな種類のマシンおよび人間の ID を示す図。]

### ワークロード ID をセキュリティで保護する必要性

重要なタスクを完了するために、ソリューションはますます人間以外のエンティティに依存しており、人間以外の ID の数は劇的に増えています。 最近のサイバー攻撃は、敵対者が人間の ID よりも人間以外の ID を標的にする傾向が強くなっていることを示しています。

人間のユーザーは、通常、幅広いリソースにアクセスするために使用される 1 つの ID を持っています。 人間のユーザーとは異なり、ソフトウェア ワークロードでは複数の資格情報を処理して異なるリソースにアクセスする場合があり、それらの資格情報を安全に格納する必要があります。 また、ワークロード ID がいつ作成されるかや、いつ取り消されるかを追跡することは困難です。 ワークロード ID のセキュリティ保護は困難なため、企業にはアプリケーションやサービスが悪用されたり侵害されたりするリスクがあります。

[Image: ワークロード ID のセキュリティ保護の問題点を示す図。]

現在市販されているほとんどの ID およびアクセス管理ソリューションは、ワークロード ID ではなく、人間の ID のセキュリティ保護にのみ焦点を当てています。 Microsoft Entra のワークロード ID は、ワークロード ID をセキュリティで保護するときにこれらの問題を解決するのに役立ちます。

### 主なシナリオ

ワークロード ID を使用できる方法は次のとおりです。

アダプティブ ポリシーを使用してアクセスをセキュリティで保護する:

- [ワークロード ID の条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/workload-identity)を使用して、組織が所有するサービス プリンシパルに条件付きアクセス ポリシーを適用します。
- [ワークロード ID の継続的アクセス評価](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-continuous-access-evaluation-workload)を使用して、条件付きアクセスの場所とリスクのポリシーをリアルタイムで適用できるようにします。
- [アプリのカスタム セキュリティ属性](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/custom-security-attributes-apps)を管理します

侵害された ID をインテリジェントに検出する:

- [Microsoft Entra ID 保護](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-workload-identity-risk)を使用して、リスク (漏洩した資格情報など) を検出し、脅威を阻止し、ワークロード ID に対するリスクを軽減します。

ライフサイクル管理を単純化する:

- [マネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) を使用して、Azure で実行されるワークロードのシークレットを管理する必要なしに、Microsoft Entra で保護されたリソースにアクセスします。
- GitHub Actions、Kubernetes で実行されているワークロード、または Azure の外部のコンピューティング プラットフォームで実行されているワークロードなど、サポートされているシナリオに[ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)を使用してシークレットを管理する必要なしに、Microsoft Entra で保護されたリソースにアクセスします。
- [サービス プリンシパルのアクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review)を使用して、Microsoft Entra ID の特権ディレクトリ ロールに割り当てられたサービス プリンシパルとアプリケーションを確認します。

### AI ワークロードのエージェント ID

AI エージェント (ユーザーまたは組織に代わって推論、決定、アクションを実行する自律的なソフトウェア システム) は、固有のセキュリティ要件を持つマシン ID の個別のカテゴリを表します。 事前に定義されたロジックを実行する従来のワークロードとは異なり、AI エージェントは動的な決定を行い、動作を調整します。これには、より強力なガバナンス制御を備えた専用の ID コンストラクトが必要です。

[Microsoft Entra エージェント ID](https://learn.microsoft.com/ja-jp/entra/agent-id/what-is-microsoft-entra-agent-id) は、エージェント ID を介してこれらのコンストラクトを提供します。 エージェント ID は、強制された人間のスポンサーシップ、プロビジョニングから非アクティブ化までのライフサイクル ガバナンス、および特定の種類のすべてのエージェント インスタンスに対して一元化されたセキュリティ ポリシーを適用する大規模な管理を提供します。 詳細については、「[Microsoft Entra AI のセキュリティの概要](https://learn.microsoft.com/ja-jp/entra/agent-id/security-for-ai-overview)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identities-set-up-flexible-federated-identity-credential"} -->
## 柔軟なフェデレーション ID 資格情報を設定する (プレビュー) - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-set-up-flexible-federated-identity-credential
- Service: entra-workload-id
- Article date: 2026-09-18
- Summary: Azure ポータルまたは REST API を使用して、アプリケーションまたはユーザー割り当てマネージド ID の柔軟なフェデレーション ID 資格情報を構成する方法について説明します。

この記事では、アプリケーションまたはユーザー割り当てマネージド [ID の柔軟なフェデレーション ID 資格情報](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-flexible-federated-identity-credentials) を設定する方法について説明します。 Azure ポータル、アプリケーションのMicrosoft Graph、またはユーザー割り当てマネージド ID のAzure Resource Managerを使用できます。 開始する前に、「 前提条件」の要件を確認してください。

### 前提条件

- アクティブなサブスクリプションを持つ Azure アカウント。 まだお持ちでない場合は、[無料のアカウントを作成します](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- アプリケーションの場合は、 [アプリの登録を作成します](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)。 外部ソフトウェア ワークロードの対象となるAzure リソースへのアクセス権をアプリケーションに付与します。
- マネージド ID の場合は、 [ユーザー割り当てマネージド ID を作成します](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/how-manage-user-assigned-managed-identities)。

### 資格情報のプロパティを理解する

| **財産** | **説明** |
| --- | --- |
| **対象ユーザー** | 外部トークンに表示できる対象ユーザー。 このフィールドは必須であり、Microsoft Entra ID の `api://AzureADTokenExchange` に設定する必要があります。 受信トークンの `aud` 要求で、Microsoft ID プラットフォームが受け入れる必要がある内容を示します。 これはお使いの外部 ID プロバイダー内の Microsoft Entra ID を表す値であり、ID プロバイダー間で固定の値はありません。このトークンの対象ユーザーとして機能するには、IdP に新しいアプリケーション登録の作成が必要になる場合があります。 |
| **発行者** | 外部 ID プロバイダーの URL。 交換する外部トークンの `issuer` 要求と一致する必要があります。 |
| **subject** | 外部 ID プロバイダー内の外部ソフトウェア ワークロードの識別子。 対象ユーザーの値と同様に、各 IdP では独自の GUID、場合によってはコロンで区切られた識別子、場合によっては任意の文字列が使用されるため、固定形式はありません。 ここでの値は、Microsoft Entra ID に提示されるトークン内の `sub` 要求と一致する必要があります。 サブジェクトが定義されている場合は、claimsMatchingExpression を null に設定する必要があります。 |
| **名前** | 資格情報を識別する一意の文字列。 アプリケーションの場合、このプロパティは代替キーであり、GET 操作を通じて資格情報を参照するために使用できます。 ユーザー割り当てマネージド ID の場合、資格情報名は Azure Resource Manager リソース パスの一部です。 |
| **claimsMatchingExpression** | value と languageVersion の 2 つのプロパティを含む新しい複合型。 値を使用して式を定義し、languageVersion を使用して、使用される柔軟なフェデレーション ID 資格情報式言語 (FFL) のバージョンを定義します。 languageVersion は常に 1 に設定する必要があります。 claimsMatchingExpression が定義されている場合は、subject を null に設定する必要があります。 |

### 柔軟なフェデレーション ID 資格情報を設定する

GitHubの場合、柔軟なフェデレーション ID 資格情報は、`sub`要求と、次の変更できない要求のいずれかまたは両方と一致する必要があります。

- `repository_id` は、ワークフローが実行されるリポジトリを識別します。
- `repository_owner_id` はリポジトリの所有者を識別します。

これらの要求は、 `sub` が名前ベースの形式、カスタマイズされた形式、または変更できない形式を使用しているかどうかに関係なく必要です。

GitLab で変更可能なサブジェクトを使用する場合、柔軟なフェデレーション ID 資格情報式は、 `sub` と `project_id` 要求と一致する必要があります。

## [アプリケーション - Azure ポータル](#tab/application-portal)
Azure ポータルで資格情報を作成するには:

- Microsoft Entra ID に移動し、フェデレーション ID 資格情報を構成するアプリケーションを選択します。
- 左側のナビゲーション ウィンドウで、[**証明書] [& シークレット] [**] を選択します。
- **フェデレーション資格** タブで、**+ 資格情報の追加**を選択します。
- 表示される[資格情報の追加] ウィンドウで、[フェデレーション資格情報のシナリオ]の横にあるドロップダウンメニューから、[その他の発行者]を選択します。
- [ **アカウントの接続**] で、外部 ID プロバイダーの **発行者**URL を入力します。 例えば：
    - GitHub:`https://token.actions.githubusercontent.com`
    - GitLab: `https://gitlab.example.com`
    - Terraform Cloud: `https://app.terraform.io`
- **[値]** に、使用する要求照合式を入力します。 たとえば、GitHubに「`claims['sub'] matches 'repo:contoso/contoso-repo:ref:refs/heads/*' and claims['repository_id'] eq '456789'`」と入力します。
- [ 追加] を選択して資格情報を保存します。

## [アプリケーション - Microsoft Graph](#tab/application-graph)
Microsoft Graph エクスプローラーを使用して資格情報を作成するには:

- [Microsoft Graph Explorer](https://developer.microsoft.com/graph/graph-explorer) を開きます。
- [ **要求** ] セクションに、アプリケーションに対応する URL を入力します: `https://graph.microsoft.com/beta/applications/{objectId}/federatedIdentityCredentials`。
- 次の要求本文を追加します。

    ```json
    {
      "audiences": [
        "api://AzureADTokenExchange"
      ],
      "issuer": "https://token.actions.githubusercontent.com",
      "name": "MyFlexibleFIC",
      "claimsMatchingExpression": {
        "value": "claims['sub'] matches 'repo:contoso/contoso-repo:ref:refs/heads/*' and claims['repository_id'] eq '456789'",
        "languageVersion": 1
      }
    }
    ```
- **[クエリの実行]** を選択して、フェデレーション ID 資格情報を作成します。

## [マネージド ID - Azure ポータル](#tab/managed-identity-portal)
Azure ポータルでユーザー割り当てマネージド ID の資格情報を作成するには:

- [Azure ポータル](https://portal.azure.com)で、資格情報を構成するユーザー割り当てマネージド ID を開きます。
- [ **設定]** で、[ **フェデレーション資格情報**] を選択します。
- **資格情報の追加**を選択します。
- **フェデレーション資格情報のシナリオでは**、[**その他の発行者**] を選択します。
- 外部 ID プロバイダーの **発行者**URL を入力します。 例えば：
    - GitHub:`https://token.actions.githubusercontent.com`
    - GitLab: `https://gitlab.example.com`
    - Terraform Cloud: `https://app.terraform.io`
- [ **値]** に、要求照合式を入力します。 たとえば、「`claims['sub'] matches 'repo:contoso/contoso-repo:ref:refs/heads/*' and claims['repository_id'] eq '456789'`」と入力します。
- [ 追加] を選択して資格情報を保存します。

## [マネージド ID - ARM REST](#tab/managed-identity-rest)
ユーザー割り当てマネージド ID の `Microsoft.ManagedIdentity/userAssignedIdentities/federatedIdentityCredentials` リソースの下に資格情報を作成します。

```http
PUT https://management.azure.com/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.ManagedIdentity/userAssignedIdentities/{identityName}/federatedIdentityCredentials/{credentialName}?api-version=2025-01-31-preview
Content-Type: application/json

{
  "properties": {
    "issuer": "https://token.actions.githubusercontent.com",
    "audiences": [
      "api://AzureADTokenExchange"
    ],
    "claimsMatchingExpression": {
      "value": "claims['sub'] matches 'repo:contoso/contoso-repo:ref:refs/heads/*' and claims['repository_id'] eq '456789'",
      "languageVersion": 1
    }
  }
}
```

要求には、 `subject` または `claimsMatchingExpression`が含まれている必要がありますが、両方を含む必要はありません。

---

### 柔軟なフェデレーション ID 資格情報のその他の例

柔軟なフェデレーション ID 資格情報では、GitHub、GitLab、Terraform Cloud など、さまざまな発行者を使用できます。 次のタブを使用して、これらの発行者ごとに柔軟なフェデレーション ID 資格情報を設定します。

## [GitHub](#tab/github)
この例では、`job_workflow_ref`要求の式を使用して、GitHubの柔軟なフェデレーション ID 資格情報を設定する方法を示します。 GitHub OpenID Connect (OIDC) トークンから数値の`repository_id`と`repository_owner_id`の値を取得します。 `repository_id`を使用して、資格情報をリポジトリにバインドします。

```json
{
  "audiences": [
    "api://AzureADTokenExchange"
  ],
  "name": "MyGitHubFlexibleFIC",
  "issuer": "https://token.actions.githubusercontent.com",
  "claimsMatchingExpression": {
    "value": "claims['sub'] matches 'repo:contoso/contoso-repo:ref:refs/heads/*' and claims['repository_id'] eq '456789' and claims['job_workflow_ref'] matches 'contoso/contoso-prod/.github/workflows/*.yml@refs/heads/main'",
    "languageVersion": 1
  }
}
```

リポジトリを特定の所有者と一緒に残す必要がある場合は、 `repository_owner_id`とも一致します。

```json
{
  "audiences": [
    "api://AzureADTokenExchange"
  ],
  "name": "MyGitHubOwnerFlexibleFIC",
  "issuer": "https://token.actions.githubusercontent.com",
  "claimsMatchingExpression": {
    "value": "claims['sub'] matches 'repo:contoso/contoso-repo:ref:refs/heads/*' and claims['repository_id'] eq '456789' and claims['repository_owner_id'] eq '123456' and claims['job_workflow_ref'] matches 'contoso/contoso-prod/.github/workflows/*.yml@refs/heads/main'",
    "languageVersion": 1
  }
}
```

## [GitLab](#tab/gitlab)
GitLab ID トークンから数値 `project_id` 値を取得します。 `sub`要求が変更可能な`project_path`形式を使用する場合は、この変更できない要求を含めます。

```json
{
  "audiences": [
    "api://AzureADTokenExchange"
  ],
  "name": "MyGitLabFlexibleFIC",
  "issuer": "https://gitlab.example.com",
  "claimsMatchingExpression": {
    "value": "claims['sub'] matches 'project_path:contoso/contoso-project:ref_type:branch:ref:main' and claims['project_id'] eq '57382910'",
    "languageVersion": 1
  }
}
```

## [Terraform Cloud](#tab/terraform-cloud)
次の例は、指定したワークスペース内の任意の実行フェーズに対する Terraform Cloud の実行と一致します。

```json
{
  "audiences": [
    "api://AzureADTokenExchange"
  ],
  "name": "MyTfcFlexibleFIC",
  "issuer": "https://app.terraform.io",
  "claimsMatchingExpression": {
    "value": "claims['sub'] matches 'organization:contoso:project:contoso-proj:workspace:wrk-1:run_phase:*'",
    "languageVersion": 1
  }
}
```

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identity-federation"} -->
## ワークロード ID フェデレーション - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation
- Service: entra-workload-id
- Article date: 2025-04-09
- Summary: ワークロード識別フェデレーションにより、シークレットを管理することなく、外部ソフトウェア ワークロードから Microsoft Entra で保護されたリソースに安全にアクセスできるようにする方法について説明します。

ワークロード ID フェデレーションによって、シークレットを管理せずに Microsoft Entra で保護されたリソースに安全にアクセスできるようにする方法について説明します。 この記事では、その利点とサポートされるシナリオの概要について説明します。

ワークロード ID フェデレーションは、GitHub Actions、Kubernetes で実行されているワークロード、Azure の外部のコンピューティング プラットフォームで実行されているワークロードなどのシナリオで使用できます。

### ワークロード ID フェデレーションを使用する理由

ワークロード ID フェデレーションを使用する理由については、こちらのビデオをご覧ください。

通常、ソフトウェア ワークロード (アプリケーション、サービス、スクリプト、コンテナーベースのアプリケーションなど) では、リソースの認証とアクセス、または他のサービスとの通信を行う際に ID が必要になります。 これらのワークロードが Azure で実行されると、 [マネージド ID を](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) 使用でき、Azure プラットフォームによって資格情報が管理されます。 Azure の外部で実行されているソフトウェア ワークロード、または Azure で実行されているが、ID にアプリの登録を使用するソフトウェア ワークロードの場合は、アプリケーション資格情報 (シークレットまたは証明書) を使用して、Microsoft Entra で保護されたリソース (Azure、Microsoft Graph、Microsoft 365、サード パーティのリソースなど) にアクセスする必要があります。 これらの資格情報はセキュリティ上のリスクをもたらすため、安全に保管し、定期的にローテーションする必要があります。 また、資格情報の有効期限が切れると、サービスのダウンタイムのリスクも発生します。

ワークロード ID フェデレーションを使用して、GitHub や Google などの外部 ID プロバイダー (IdP) からのトークンを信頼するように、Microsoft Entra ID で [ユーザー割り当てマネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/how-manage-user-assigned-managed-identities) または [アプリ登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals) を構成します。 Microsoft Entra ID のユーザー割り当てマネージド ID またはアプリの登録は、オンプレミスの Kubernetes や GitHub Actions ワークフローなどで実行されているソフトウェア ワークロードの ID になります。 その信頼関係が作成されると、外部のソフトウェア ワークロードは、外部 IdP からの信頼されたトークンを Microsoft ID プラットフォームからのアクセス トークンと交換します。 ソフトウェア ワークロードは、そのアクセス トークンを使用して、ワークロードにアクセス権が付与されている Microsoft Entra で保護されたリソースにアクセスします。 資格情報を手動で管理するメンテナンスの負担がなくなり、シークレットが漏洩するリスクや、証明書の有効期限が切れるリスクが排除されます。

### サポートされるシナリオ

ワークロード ID フェデレーションを使用して Microsoft Entra で保護されたリソースにアクセスする場合、次のシナリオがサポートされます。

- 任意の Kubernetes クラスター (Azure Kubernetes Service (AKS)、アマゾン ウェブ サービスの EKS、Google Kubernetes Engine (GKE)、またはオンプレミス) で実行されているワークロード。 Microsoft Entra ID のユーザー割り当てマネージド ID またはアプリと Kubernetes ワークロードの間に信頼関係を確立します ( [ワークロード ID の概要](https://learn.microsoft.com/ja-jp/azure/aks/workload-identity-overview)を参照)。
- Github Actions まず、Microsoft Entra ID の [ユーザー割り当てマネージド ID](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust-user-assigned-managed-identity) または [アプリケーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust) と、Microsoft Entra [管理センター](https://entra.microsoft.com) の GitHub リポジトリ、または Microsoft Graph を使用して、信頼関係を構成します。 次に、Microsoft ID プロバイダーからアクセス トークンを取得し、Azure リソースにアクセスするように [GitHub Actions ワークフローを構成](https://learn.microsoft.com/ja-jp/azure/developer/github/connect-from-azure) します。
- アプリ ID を使用して Azure コンピューティング プラットフォームで実行されているワークロード。 まず、ユーザー割り当てマネージド ID を Azure VM または App Service に割り当てます。 その後、アプリとユーザーに割り当てられた ID の間に信頼関係を構築します。
- Google Cloud。 まず、Microsoft Entra ID のユーザー割り当てマネージド ID またはアプリと Google Cloud の ID との間に信頼関係を構成します。 次に、Google Cloud で実行中のソフトウェア ワークロードを構成して、Microsoft ID プロバイダーからアクセス トークンを取得し、Microsoft Entra で保護されたリソースにアクセスできるようにします。 「[チュートリアル: Microsoft Entra IDを使用して Google Cloud ワークロード ID をフェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-google-cloud)する」を参照してください。
- アマゾン ウェブ サービス (AWS) で実行されているワークロード。 まず、[IAM Outbound Identity Federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_getting_started.html) を使用して、Microsoft Entra ID 内のユーザー割り当てマネージド ID またはアプリと AWS アカウントの間の信頼関係を構成します。次に、AWS で実行されるソフトウェア ワークロードを構成して、まず IAM Outbound Identity Federation から JWT を取得し、次に [IAM Outbound Identity Federation から取得した JWT をフェデレーション資格情報として使用して](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_getting_started.html) Microsoft ID プロバイダーにアクセス トークンを要求し、最後に Microsoft が発行したアクセス トークンを使用して Microsoft Entra で保護されたリソースにアクセスします。
- Azure の外部のコンピューティング プラットフォームで実行されているその他のワークロード。 Microsoft Entra ID の [ユーザー割り当てマネージド ID](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust-user-assigned-managed-identity) または [アプリケーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust) と、コンピューティング プラットフォームの外部 IdP との間に信頼関係を構成します。 そのプラットフォームによって発行されたトークンを使用して Microsoft ID プラットフォームで認証し、Microsoft エコシステム内で API を呼び出すことができます。 [クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow#third-case-access-token-request-with-a-federated-credential)を使用して Microsoft ID プラットフォームからアクセス トークンを取得し、格納されている証明書を使用して自分で作成するのではなく、ID プロバイダーの JWT を渡します。
- SPIFFE と SPIRE は、プラットフォームとクラウド ベンダーにデプロイされたソフトウェア ワークロードに ID を提供するためのプラットフォームに依存しないオープン ソース標準のセットです。 まず、Microsoft Entra ID のユーザー割り当てマネージド ID またはアプリと外部ワークロードの SPIFFE ID との間に信頼関係を構成します。 次に、外部ソフトウェア ワークロードを構成して、Microsoft ID プロバイダーからアクセス トークンを取得し、Microsoft Entra で保護されたリソースにアクセスできるようにします。 [「チュートリアル: SPIFFE/SPIRE ワークロード ID をMicrosoft Entra IDとフェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-spiffe-spire)する」を参照してください。
- Azure Pipelines でサービス接続を作成する。 ワークロード ID フェデレーションを使用して [Azure Resource Manager サービス接続を作成](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/library/connect-to-azure#create-an-azure-resource-manager-service-connection-using-workload-identity-federation)します。

注

Microsoft Entra ID で発行されたトークンは、フェデレーション ID フローには使用されない場合があります。 フェデレーション ID 資格情報フローでは、Microsoft Entra ID によって発行されたトークンはサポートされていません。

### 動作方法

Microsoft Entra ID で、外部 IdP と [ユーザー割り当てマネージド ID](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust-user-assigned-managed-identity) または [アプリケーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust) の間に信頼関係を作成します。 フェデレーション ID 資格情報は、外部 IdP からのどのトークンをアプリケーションかマネージド IDで信頼する必要があるかを示すために使用されます。 次のいずれかでフェデレーション ID を構成します。

- ユーザー割り当てマネージドIDの管理には、[Microsoft Entra 管理センター](https://entra.microsoft.com)、Azure CLI、Azure PowerShell、Azure SDK、および Azure Resource Manager (ARM) テンプレートを利用します。 外部ワークロードは、シークレットを管理する必要なく、アクセス トークンを使用して、Microsoft Entra で保護されたリソースにアクセスします (サポートされているシナリオの場合)。 [信頼関係を構成する手順](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust-user-assigned-managed-identity)は、シナリオと外部 IdP によって異なります。
- [Microsoft Entra 管理センター](https://entra.microsoft.com)または Microsoft Graph におけるアプリ登録について。 この構成により、Azure の外部でシークレットを管理しなくても、アプリケーションのアクセス トークンを取得できます。 詳細については、 [外部 ID プロバイダーを信頼するようにアプリを構成する](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust) 方法と、アプリと [ユーザー割り当てマネージド ID](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-config-app-trust-managed-identity) の間の信頼を構成する方法について説明します。

注

このシナリオが承認されるには、フェデレーション ID 資格情報 `issuer`、`subject`、`audience` の各値が、外部 IdP によって Microsoft Entra ID に送信されるトークンに指定された対応する `issuer`、`subject`、`audience` の各値と一致する (大文字と小文字は区別される) 必要があります。 この変更に関する詳細については、「 [認証の新機能](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-breaking-changes)」を参照してください。

ただし、外部トークンをアクセス トークンに交換するワークフローは、すべてのシナリオで同じです。 次の図は、外部トークンをアクセス トークンと交換した後で Microsoft Entra で保護されたリソースにアクセスするワークロードの一般的なワークフローを示しています。

[Image: アクセス トークンと交換され、Azure にアクセスする外部トークンを示す図]

1. 外部ワークロード (GitHub Actions ワークフローなど) が、外部 IdP (GitHub など) のトークンを要求します。
2. 外部 IdP が、外部ワークロードにトークンを発行します。
3. 外部ワークロード (GitHub ワークフローでのサインイン アクションなど) は、 [トークンを Microsoft ID プラットフォームに送信](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow#third-case-access-token-request-with-a-federated-credential) し、アクセス トークンを要求します。
4. Microsoft ID プラットフォームは、 [ユーザー割り当てマネージド ID](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust-user-assigned-managed-identity) または [アプリ登録](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust) の信頼関係を確認し、外部 IdP の OpenID Connect (OIDC) 発行者 URL に対して外部トークンを検証します。
5. 確認が得られると、Microsoft ID プラットフォームが外部ワークロードにアクセス トークンを発行します。
6. 外部ワークロードが、Microsoft ID プラットフォームのアクセス トークンを使用して、Microsoft Entra で保護されたリソースにアクセスします。 たとえば、GitHub Actions ワークフローが、アクセス トークンを使用して Web アプリを Azure App Service に発行します。

この Microsoft ID プラットフォームには、外部 IdP の OIDC エンドポイントからダウンロードされた最初の 100 個の署名キーのみが格納されます。 この外部 IdP によって 100 個を超える署名キーが公開される場合、ワークロード ID フェデレーションを使用すると、エラーが発生することがあります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identity-federation-block-using-azure-policy"} -->
## Azure Policy を使用してワークロード ID フェデレーションをブロックする - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-block-using-azure-policy
- Service: entra-workload-id
- Article date: 2023-03-09
- Summary: 組み込みの Azure Policy を使用して、ユーザー割り当てマネージド ID のワークロード ID フェデレーションをブロックする方法について説明します。 外部ワークロードから Microsoft Entra で保護されたリソースに誰もアクセスできないように、マネージド ID でのフェデレーション ID 資格情報の使用を管理します。

この記事では、Azure Policy を使用して、ユーザー割り当てマネージド ID でのフェデレーション ID 資格情報の作成をブロックする方法について説明します。 フェデレーション ID 資格情報の作成をブロックすることで、すべてのユーザーが [ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation) を使用して Microsoft Entra で保護されたリソースにアクセスできないようにすることができます。 [Azure Policy](https://learn.microsoft.com/ja-jp/azure/governance/policy/overview) は、特定のビジネス ルールを Azure リソースに適用し、そのリソースのコンプライアンスを評価するのに役立ちます。

許可されていないリソースの種類の組み込みポリシーを使用して、ユーザー割り当てマネージド ID でのフェデレーション ID 資格情報の作成をブロックできます。

### ポリシー割り当てを作成する

サブスクリプションまたはリソース グループでのフェデレーション ID 資格情報の作成をブロックする許可されていないリソースの種類のポリシー割り当てを作成するには:

1. [Azure portal](https://portal.azure.com) にサインインします。
2. Azure portal で **[ポリシー** ] に移動します。
3. **[定義**] ウィンドウに移動します。
4. **[検索**] ボックスで、[許可されていないリソースの種類] を検索し、返されたアイテムの一覧で *[許可されていないリソースの種類*] ポリシーを選択します。 [Image: [Azure Policy Definitions](Azure ポリシー定義) ペインの検索結果を示すスクリーンショット。]
5. ポリシーを選択すると、[ **定義** ] タブが表示されます。
6. [ **割り当て** ] ボタンをクリックして割り当てを作成します。 [Image: [ポリシー定義] ウィンドウを示すスクリーンショット。]
7. [**基本**] タブで、[**サブスクリプション**] を設定して **[スコープ**] に入力し、必要に応じて**リソース グループ**を設定します。
8. [**パラメーター**] タブで、[**許可されていないリソースの種類**] の一覧から **userAssignedIdentities/federatedIdentityCredentials** を選択します。 **[確認と作成]** を選択します。 [Image: [パラメーター] タブを示すスクリーンショット。]
9. [ **作成**] を選択して割り当てを適用します。
10. **[定義**] の横にある [**割り当て**] タブで課題を表示します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identity-federation-config-app-trust-managed-identity"} -->
## マネージド ID を信頼するようにアプリケーションを構成する - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-config-app-trust-managed-identity
- Service: entra-workload-id
- Article date: 2025-06-06
- Summary: Microsoft Entra ID でマネージド ID を信頼するようにアプリケーションを構成する方法について説明します。

この記事では、マネージド ID を信頼するように Microsoft Entra アプリケーションを構成する方法について説明します。 その後、アプリ シークレットを使用または管理しなくても、Microsoft Entra で保護されたリソースにアクセスできるアクセス トークンとマネージド ID トークンを交換できます。

### [前提条件]

- アクティブなサブスクリプションを持つ Azure アカウント。 [アカウントを無料で作成します](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- この Azure アカウントには、 [アプリケーション資格情報を更新](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/custom-available-permissions#microsoftdirectoryapplicationscredentialsupdate)するためのアクセス許可が必要です。 以下のいずれの Microsoft Entra ロールにも、必要なアクセス許可が含まれています。
    - [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)
    - [アプリケーション開発者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)
    - [クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)
- [Azure リソースのマネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) の概念の理解。
- ワークロードをホストする Azure コンピューティング リソース (仮想マシンや Azure App Service など) に割り当てられた[ユーザー割り当てマネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/how-manage-user-assigned-managed-identities?pivots=identity-mi-methods-azp#create-a-user-assigned-managed-identity)。
- Microsoft Entra ID での [アプリの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)。 このアプリの登録は、マネージド ID と同じテナントに属している必要があります
    - 別のテナントのリソースにアクセスする必要がある場合は、アプリの登録がマルチテナント アプリケーションであり、他のテナントにプロビジョニングされている必要があります。 他の [テナントにマルチテナント アプリを追加する方法について説明します](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/grant-admin-consent)。
- アプリの登録には、Microsoft Entra で保護されたリソース (Azure、Microsoft Graph、Microsoft 365 など) へのアクセス権が付与されている必要があります。 このアクセスは、 [API のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-access-web-apis#add-permissions-to-access-microsoft-graph) または [委任されたアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-access-web-apis#delegated-permission-to-microsoft-graph)を使用して付与できます。

### 重要な考慮事項と制限事項

フェデレーション ID 資格情報を作成、更新、または削除するには、アクションを実行するアカウントに [、アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)、 [アプリケーション開発者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)、 [クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)、またはアプリケーション所有者ロールが必要です。 フェデレーション ID 資格情報を [更新するには、microsoft.directory/applications/credentials/update アクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/custom-available-permissions#microsoftdirectoryapplicationscredentialsupdate) が必要です。

アプリケーションまたはユーザー割り当てマネージド ID には、最大 20 個のフェデレーション ID 資格情報を追加できます。

フェデレーション ID 資格情報を構成する場合、いくつかの重要な情報を提供する必要があります。

- *発行者*、 *サブジェクト* は、信頼関係を設定するために必要な重要な情報です。 Azure ワークロードが Microsoft ID プラットフォームに Entra アプリ アクセス トークンのマネージド ID トークンの交換を要求すると、フェデレーション ID 資格情報の *発行者* と *サブジェクト* の値が、マネージド ID トークンで指定された `issuer` および `subject` 要求に対してチェックされます。 検証チェックに合格すると、Microsoft ID プラットフォームは外部ソフトウェア ワークロードにアクセス トークンを発行します。
- *issuer* は、Microsoft Entra テナントの機関 URL の URL です (形式: `https://login.microsoftonline.com/{tenant}/v2.0`)。 Microsoft Entra アプリとマネージド ID の両方が同じテナントに属している必要があります。 `issuer` 要求の値に先頭または末尾の空白がある場合、トークン交換はブロックされます。
- `subject`: これは、Azure ワークロードに割り当てられているマネージド ID の **オブジェクト (プリンシパル) ID** の大文字と小文字が区別される GUID です。 ターゲット リソースが別のクラウドにある場合でも、マネージド ID はアプリ登録と同じテナントに存在する必要があります。 フェデレーション ID 資格情報構成の `subject` がマネージド ID のプリンシパル ID と正確に一致しない場合、Microsoft ID プラットフォームはトークン交換を拒否します。
- *対象ユーザー* は、マネージド ID トークンの `aud` 要求に表示される値を指定します (必須)。 ターゲット クラウドに応じて、値は次のいずれかである必要があります。

    - **Microsoft Entra ID グローバル サービス**: `api://AzureADTokenExchange`
    - **米国政府の Microsoft Entra ID**: `api://AzureADTokenExchangeUSGov`
    - **21Vianet が運営する Microsoft Entra China**: `api://AzureADTokenExchangeChina`

    重要

    *別のテナント*内のリソースへのアクセスがサポートされています。 *別のクラウド*内のリソースへのアクセスはサポートされていません。 他のクラウドへのトークン要求は失敗します。

    重要

    *発行者*に誤った情報を誤って追加した場合、フェデレーション ID 資格情報を設定する*件名*または*対象ユーザー*は、エラーなしで正常に作成されます。 このエラーは、トークン交換が失敗するまで明らかになりません。
- *name* は、フェデレーテッドIDの資格情報における一意の識別子です。 (必須)このフィールドには 3 ~ 120 文字の文字制限があり、URL フレンドリである必要があります。 英数字、ダッシュ、またはアンダースコア文字がサポートされており、最初の文字は英数字のみである必要があります。 作成後は変更できません。
- *description* は、フェデレーション ID 資格情報のユーザー指定の説明です (省略可能)。 説明は、Microsoft Entra ID によって検証またはチェックされません。 このフィールドの文字数は 600 文字です。

フェデレーション ID 資格情報プロパティ値では、ワイルドカード文字はサポートされていません。

### アプリケーションでフェデレーション ID 資格情報を構成する

このセクションでは、マネージド ID を信頼するように既存のアプリケーションでフェデレーション ID 資格情報を構成します。 次のタブを使用して、既存のアプリケーションでフェデレーション ID 資格情報を構成する方法を選択します。

## [Microsoft Entra 管理センター](#tab/microsoft-entra-admin-center)
1. [Microsoft Entra 管理センター](https://entra.microsoft.com/)にサインインします。 アプリケーションが登録されているテナントに存在することを確認します。
2. **Entra ID**&gt;**App 登録**に移動し、メイン ウィンドウでアプリケーションを選択します。
3. [ **管理**] で、[ **証明書とシークレット**] を選択します。
4. [フェデレーション資格情報] タブを選択し、[ **資格情報の追加]** を選択します。

    [Image: [フェデレーション資格情報] タブが強調表示されている Microsoft Entra 管理センターの [証明書とシークレット] ウィンドウのスクリーンショット。]
5. **[フェデレーション資格情報のシナリオ**] ドロップダウンから [**マネージド ID] を**選択し、次の表に従って値を入力します。

    | フィールド | 説明 | 例 |
    | --- | --- | --- |
    | 発行者 | マネージド ID トークンを発行する Microsoft Entra ID 機関の OAuth 2.0/OIDC 発行者 URL。 この値には、現在の Entra テナント発行者が自動的に設定されます。 | `https://login.microsoftonline.com/{tenantID}/v2.0` |
    | マネージド ID の選択 | このリンクをクリックして、フェデレーション ID 資格情報として機能するマネージド ID を選択します。 User-Assigned マネージド ID は資格情報としてのみ使用できます。 | *msi-webapp1* |
    | 説明 (省略可能) | フェデレーション ID 資格情報に関するユーザー提供の説明。 | *ワークロード UAMI をアプリの資格情報として信頼する* |
    | 聴衆 | 外部トークンに表示する必要がある対象ユーザーの値。 | 次のいずれかの値に設定する必要があります。 • **Entra ID グローバル サービス**: *api://AzureADTokenExchange*• **米国政府の Entra ID**: *api://AzureADTokenExchangeUSGov*• **21Vianetが運営するエントラID中国**: *api://AzureADTokenExchangeChina* |

    [Image: Microsoft Entra 管理センターの資格情報ウィンドウのスクリーンショット。]

## [Azure CLI](#tab/azure-cli)
任意の IDE でターミナルを開き、次のコマンドを実行して、アプリにフェデレーション ID 資格情報を作成します。

```CLI
az ad app federated-credential create --id 00001111-aaaa-2222-bbbb-3333cccc4444 --parameters credential.json
```

`id` パラメーターは、アプリケーション ID (オブジェクト ID) を指定します。 `parameters` パラメーターは、フェデレーション ID 資格情報の構成を JSON 形式で指定します。

これは、 *credential.json*の内容の例です。 `subject` GUID をマネージド ID のオブジェクト (プリンシパル) ID に置き換え、`{tenantID}`をアプリケーションのテナント ID に置き換えます。 対象ユーザーの値は、次のいずれかの値に設定する必要があります。 • **Entra ID グローバル サービス**: *api://AzureADTokenExchange*• **米国政府の Entra ID**: *api://AzureADTokenExchangeUSGov*• **21Vianetが運営するエントラID中国**: *api://AzureADTokenExchangeChina*

```json
{
    "name": "msi-webapp1",
    "issuer": "https://login.microsoftonline.com/{tenantID}/v2.0",
    "subject": "00001111-aaaa-2222-bbbb-3333cccc4444",
    "description": "Trust the workload's UAMI to impersonate the App",
    "audiences": [
        "api://AzureADTokenExchange"
    ]
}
```

## [PowerShell](#tab/powershell)
任意の IDE で PowerShell ターミナルを開き、次のコマンドを実行して、アプリにフェデレーション ID 資格情報を作成します。 `Subject` GUID をマネージド ID のオブジェクト (プリンシパル) ID に置き換え、`{tenantID}`をアプリケーションのテナント ID に置き換えます。

対象ユーザーの値は、次のいずれかの値に設定する必要があります。 • **Entra ID グローバル サービス**: *api://AzureADTokenExchange*• **米国政府の Entra ID**: *api://AzureADTokenExchangeUSGov*• **21Vianetが運営するエントラID中国**: *api://AzureADTokenExchangeChina*

```Powershell
New-AzADAppFederatedCredential -ApplicationObjectId $appObjectId -Audience api://AzureADTokenExchange -Issuer 'https://login.microsoftonline.com/{tenantID}/v2.0' -Name 'MyMsiFic' -Subject 'aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb'
```

## [API](#tab/api)
任意の IDE でターミナルを開き、次のコマンドを実行して、アプリにフェデレーション ID 資格情報を作成します。 `subject`値をマネージド ID のオブジェクト (プリンシパル) ID に設定し、アプリケーションのテナント ID で`{tenantID}`します。

対象ユーザーの値は、次のいずれかの値に設定する必要があります。 • **Entra ID グローバル サービス**: *api://AzureADTokenExchange*• **米国政府の Entra ID**: *api://AzureADTokenExchangeUSGov*• **21Vianetが運営するエントラID中国**: *api://AzureADTokenExchangeChina*

```bash
az rest --method POST --uri 'https://graph.microsoft.com/applications/{app_registration_id}/federatedIdentityCredentials' --body '{"name":"MyMsiFicTest","issuer":"https://login.microsoftonline.com/{tenantID}/v2.0","subject":"{Managed_Identity_Principal_ID}","description":"Trust the workloads UAMI to impersonate the App","audiences":["api://AzureADTokenExchange"]}'
```

## [Bicep](#tab/bicep)
この例では、Bicep を使用して FIC を作成し、アプリが割り当てられたマネージド ID を信頼できるようにする方法を示します。 プレースホルダーを適切な値に置き換えます。

```Bicep
extension 'br:mcr.microsoft.com/bicep/extensions/microsoftgraph/v1.0:1.0.0'

param myWorkloadManagedIdentity string = '[MANAGED-IDENTITY-NAME]'
param applicationDisplayName string = '[APPLICATION-DISPLAYNAME]'
param applicationName string = '[APPLICATION-UNIQUE-NAME]'

resource myManagedIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' existing = {
  name: myWorkloadManagedIdentity
}

resource myApp 'Microsoft.Graph/applications@v1.0' = {
  displayName: applicationDisplayName
  uniqueName: applicationName

  resource myMsiFic 'federatedIdentityCredentials@v1.0' = {
    name: '${myApp.uniqueName}/msiAsFic'
    description: 'Trust the workloads UAMI to impersonate the App'
    audiences: [
       'api://AzureADTokenExchange'
    ]
    issuer: '${environment().authentication.loginEndpoint}${tenant().tenantId}/v2.0'
    subject: myManagedIdentity.properties.principalId
  }
}
```

---

### アクセス トークンを要求するようにアプリケーション コードを更新する

次のコード スニペットは、マネージド ID トークンを取得し、それを Entra アプリケーションの資格情報として使用する方法を示しています。 サンプルは、ターゲット リソースが Entra アプリケーションと同じテナント内にある場合と、別のテナントにある場合の両方で有効です。

#### Azure ID クライアント ライブラリ

次のコード サンプルは、Azure Key Vault シークレットへのアクセスを示していますが、Microsoft Entra によって保護されている任意のリソースにアクセスするように調整できます。

## [.NET](#tab/dotnet)
```csharp
using Azure.Core;
using Azure.Identity;
using Azure.Security.KeyVault.Secrets;

// Audience value must be one of the below values depending on the target cloud:
// - Entra ID Global cloud: api://AzureADTokenExchange
// - Entra ID US Government: api://AzureADTokenExchangeUSGov
// - Entra ID China operated by 21Vianet: api://AzureADTokenExchangeChina
string miAudience = "api://AzureADTokenExchange";

// Create an assertion with the managed identity access token, so that it can be
// exchanged for an app token. Client ID is passed here. Alternatively, either
// object ID or resource ID can be passed.
ManagedIdentityCredential miCredential = new(
    ManagedIdentityId.FromUserAssignedClientId("<YOUR_MI_CLIENT_ID>"));
TokenRequestContext tokenRequestContext = new([$"{miAudience}/.default"]);
ClientAssertionCredential clientAssertionCredential = new(
    "<YOUR_RESOURCE_TENANT_ID>",
    "<YOUR_APP_CLIENT_ID>",
    async _ =>
        (await miCredential
            .GetTokenAsync(tokenRequestContext)
            .ConfigureAwait(false)).Token
);

// Create a new SecretClient using the assertion
SecretClient client = new(
    new Uri("https://testfickv.vault.azure.net/"), 
    clientAssertionCredential);

// Retrieve the secret
KeyVaultSecret secret = client.GetSecret("<SECRET_NAME>");
```

## [進む](#tab/go)
```go
package main

import (
  "context"
  "log"

  "github.com/Azure/azure-sdk-for-go/sdk/azcore/policy"
  "github.com/Azure/azure-sdk-for-go/sdk/azidentity"
  "github.com/Azure/azure-sdk-for-go/sdk/security/keyvault/azsecrets"
)

func main() {
  // Audience value must be one of the below values depending on the target cloud:
  // - Entra ID Global cloud: api://AzureADTokenExchange
  // - Entra ID US Government: api://AzureADTokenExchangeUSGov
  // - Entra ID China operated by 21Vianet: api://AzureADTokenExchangeChina
  azScopes := []string{"api://AzureADTokenExchange/.default"}

  // Client ID is passed here. Alternatively, either object ID or resource ID can be passed.
  mic, err := azidentity.NewManagedIdentityCredential(
    &azidentity.ManagedIdentityCredentialOptions{
      ID: azidentity.ClientID("<YOUR_MI_CLIENT_ID>"),
    },
  )
  if err != nil {
    log.Fatal("error constructing managed identity credential: ", err)
  }

  getAssertion := func(ctx context.Context) (string, error) {
    tk, err := mic.GetToken(ctx, policy.TokenRequestOptions{Scopes: azScopes})
    return tk.Token, err
  }
  cred, err := azidentity.NewClientAssertionCredential("<YOUR_TENANT_ID>", "<YOUR_APP_CLIENT_ID>", getAssertion, nil)
  if err != nil {
    log.Fatal("error constructing client assertion credential: ", err)
  }

  client := azsecrets.NewClient("https://testfickv.vault.azure.net", cred, nil)resp, err := client.GetSecret(context.TODO(), "<SECRET_NAME>", "", nil)if err != nil {	// TODO: handle error}
}
```

## [ジャワ](#tab/java)
```java
import com.azure.core.credential.TokenRequestContext;
import com.azure.core.credential.*;
import com.azure.identity.*;
import com.azure.security.keyvault.secrets.SecretClient;
import com.azure.security.keyvault.secrets.SecretClientBuilder;
import com.azure.security.keyvault.secrets.models.KeyVaultSecret;

import reactor.core.publisher.Mono;

public class KeyVaultFIC {
  // Audience value must be one of the below values depending on the target cloud:
  // - Entra ID Global cloud: api://AzureADTokenExchange
  // - Entra ID US Government: api://AzureADTokenExchangeUSGov
  // - Entra ID China operated by 21Vianet: api://AzureADTokenExchangeChina
  private static final String MI_AUDIENCE = "api://AzureADTokenExchange";

  public static void main(String[] args) throws Exception {
    ClientAssertionCredential clientAssertionCredential = new ClientAssertionCredentialBuilder()
        .tenantId("<YOUR_TENANT_ID>")
        .clientId("<YOUR_APP_CLIENT_ID>")
        .clientAssertion(() -> getTokenUsingManagedIdentity(MI_AUDIENCE).block())
        .build();

    SecretClient secretClient = new SecretClientBuilder()
        .vaultUrl("https://testfickv.vault.azure.net")
        .credential(clientAssertionCredential)
        .buildClient();

    KeyVaultSecret secret = secretClient.getSecret("<SECRET_NAME>");
  }

  private static Mono<String> getTokenUsingManagedIdentity(String audience) {
    // Client ID is passed here. Alternatively, either object ID or resource ID can be passed.
    ManagedIdentityCredential managedIdentityCredential = new ManagedIdentityCredentialBuilder()
        .clientId("<YOUR_MI_CLIENT_ID>")
        .build();
    TokenRequestContext requestContext = new TokenRequestContext()
        .addScopes(audience + "/.default");

    return managedIdentityCredential
        .getToken(requestContext)
        .map(accessToken -> accessToken.getToken());
  }
}
```

## [Node.js](#tab/js)
```typescript
import { ManagedIdentityCredential, ClientAssertionCredential, TokenCredential } from "@azure/identity";
import { SecretClient } from "@azure/keyvault-secrets";

// Audience value must be one of the below values depending on the target cloud:
// - Entra ID Global cloud: api://AzureADTokenExchange
// - Entra ID US Government: api://AzureADTokenExchangeUSGov
// - Entra ID China operated by 21Vianet: api://AzureADTokenExchangeChina
const MI_AUDIENCE: string = "api://AzureADTokenExchange";

async function getAccessToken(credential: TokenCredential, audience: string[]): Promise<string> {
    const accessToken = await credential.getToken(audience);
    const token = accessToken?.token;
    if (!token)
        throw new Error(`Failed to obtain valid access token, received ${token}`);
    return token;
}

const main = async () => {
    // Client ID is passed here. Alternatively, either object ID or resource ID can be passed.
    const managedIdentityCredential = new ManagedIdentityCredential(
    {
        clientId: "<YOUR_MI_CLIENT_ID>"
    });
    const clientAssertionCredential = new ClientAssertionCredential(
        "<YOUR_TENANT_ID>",
        "<YOUR_APP_CLIENT_ID>",
        () => getAccessToken(managedIdentityCredential, [`${MI_AUDIENCE}/.default`]));
    const client = new SecretClient("https://testfickv.vault.azure.net", clientAssertionCredential);

    try {
        const secret = await client.getSecret("<SECRET_NAME>");
        console.log("Found the secret from Key Vault");
    } catch (error) {
        console.error("Failed to retrieve secret:", error);
        throw error;
    }
};

main();
```

## [パイソン](#tab/python)
```python
from azure.identity import ManagedIdentityCredential, ClientAssertionCredential
from azure.keyvault.secrets import SecretClient

# Audience value must be one of the below values depending on the target cloud:
# - Entra ID Global cloud: api://AzureADTokenExchange
# - Entra ID US Government: api://AzureADTokenExchangeUSGov
# - Entra ID China operated by 21Vianet: api://AzureADTokenExchangeChina
MI_AUDIENCE = "api://AzureADTokenExchange"

def get_managed_identity_token(credential, audience):
    return credential.get_token(audience).token

# Client ID is passed here. Alternatively, either object ID or resource ID can be passed.
managed_identity_credential = ManagedIdentityCredential(client_id="<YOUR_MI_CLIENT_ID>")

client_assertion_credential = ClientAssertionCredential(
    "<YOUR_RESOURCE_TENANT_ID>",
    "<YOUR_APP_CLIENT_ID>",
    lambda: get_managed_identity_token(managed_identity_credential, f"{MI_AUDIENCE}/.default"))

client = SecretClient(
    vault_url="https://testfickv.vault.azure.net",
    credential=client_assertion_credential)
retrieved_secret = client.get_secret("<SECRET_NAME>")
```

---

#### Microsoft.Identity.Web

**Microsoft.Identity.Web** では、appsettings.jsonの `ClientCredentials` セクションを*設定して、*`SignedAssertionFromManagedIdentity`を使用して、構成されたマネージド ID を資格情報としてコードで使用できるようにすることができます。

```JSON
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "ClientId": "YOUR_APPLICATION_ID",
    "TenantId": "YOUR_TENANT_ID",
    
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity",
        "ManagedIdentityClientId": "YOUR_USER_ASSIGNED_MANAGED_IDENTITY_CLIENT_ID",
        "TokenExchangeUrl": "api://AzureADTokenExchange/.default"
      }
    ]
  }
}
```

#### MSAL (.NET)

**MSAL** では、[ManagedClientApplication](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/managed-identity) クラスを使用してマネージド ID トークンを取得できます。 このトークンは、機密クライアント アプリケーションを構築するときにクライアント アサーションとして使用できます。

```csharp
using Microsoft.Identity.Client;
using Microsoft.Identity.Client.AppConfig;
using Azure.Storage.Blobs;
using Azure.Core;
using Azure.Storage.Blobs.Models;

internal class Program
{
  static async Task Main(string[] args)
  {
      string storageAccountName = "YOUR_STORAGE_ACCOUNT_NAME";
      string containerName = "CONTAINER_NAME";

      string appClientId = "YOUR_APP_CLIENT_ID";
      string resourceTenantId = "YOUR_RESOURCE_TENANT_ID";
      Uri authorityUri = new($"https://login.microsoftonline.com/{resourceTenantId}");
      string miClientId = "YOUR_MI_CLIENT_ID";
      string audience = "api://AzureADTokenExchange/.default";

      // Get mi token to use as assertion
      var miAssertionProvider = async (AssertionRequestOptions _) =>
      {
            var miApplication = ManagedIdentityApplicationBuilder
                .Create(ManagedIdentityId.WithUserAssignedClientId(miClientId))
                .Build();

            var miResult = await miApplication.AcquireTokenForManagedIdentity(audience)
                .ExecuteAsync()
                .ConfigureAwait(false);
            return miResult.AccessToken;
      };

      // Create a confidential client application with the assertion.
      IConfidentialClientApplication app = ConfidentialClientApplicationBuilder.Create(appClientId)
        .WithAuthority(authorityUri, false)
        .WithClientAssertion(miAssertionProvider)
        .WithCacheOptions(CacheOptions.EnableSharedCacheOptions)
        .Build();

        // Get the federated app token for the storage account
        string[] scopes = [$"https://{storageAccountName}.blob.core.windows.net/.default"];
        AuthenticationResult result = await app.AcquireTokenForClient(scopes).ExecuteAsync().ConfigureAwait(false);

        TokenCredential tokenCredential = new AccessTokenCredential(result.AccessToken);
        var containerClient = new BlobContainerClient(
            new Uri($"https://{storageAccountName}.blob.core.windows.net/{containerName}"),
            tokenCredential);

        await foreach (BlobItem blob in containerClient.GetBlobsAsync())
        {
            // TODO: perform operations with the blobs
            BlobClient blobClient = containerClient.GetBlobClient(blob.Name);
            Console.WriteLine($"Blob name: {blobClient.Name}, URI: {blobClient.Uri}");
        }
    }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identity-federation-considerations"} -->
## アプリのワークロード ID フェデレーションに関する考慮事項 - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-considerations
- Service: entra-workload-id
- Article date: 2024-02-28
- Summary: アプリでフェデレーション ID 資格情報を作成する場合の重要な考慮事項と制限事項。

この記事では、Microsoft Entra アプリとユーザー割り当て済みマネージド ID でのフェデレーション ID 資格情報の使用に関する重要な考慮事項、制限事項、制約事項について説明します。

フェデレーション ID 資格情報によって有効になるシナリオの詳細については、[ワークロード ID フェデレーションの概要](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)に関する記事を参照してください。

### フェデレーション ID 資格情報に関する一般的な考慮事項

*適用対象: アプリケーションとユーザー割り当てマネージド ID*

アプリ登録を作成してシークレットまたは証明書を追加するアクセス許可があれば、だれでもフェデレーション ID 資格情報をアプリに追加できます。 ただし、**Microsoft Entra 管理センター**の  ブレードで &gt; スイッチが **[いいえ]** に設定されている場合は、アプリ登録を作成することも、フェデレーション ID 資格情報を構成することもできません。 フェデレーション ID 資格情報を代わりに構成してくれる管理者を探してください (アプリケーション管理者ロールまたはアプリケーション所有者ロールを持つ担当者)。

フェデレーション ID 資格情報を使用しても、Microsoft Entra テナントのサービス プリンシパル オブジェクト クォータは消費されません。

アプリケーションまたはユーザー割り当てマネージド ID に、最大 20 個のフェデレーション ID 資格情報を追加できます。

フェデレーション ID 資格情報を構成する場合に指定する重要な情報がいくつかあります。

- *issuer*と*subject*は、信頼関係を設定するために必要な重要な情報です。 `issuer` と `subject` の組合せは、アプリで一意である必要があります。 外部ソフトウェア ワークロードが Microsoft ID プラットフォーム に対してアクセス トークンの外部トークンの交換を要求すると、フェデレーション ID 資格情報の *subject* と *subject* の値が、外部トークンで指定された`issuer`および`subject`要求に対してチェックされます。 その検証チェックに合格するとMicrosoft ID プラットフォームは外部ソフトウェア ワークロードにアクセス トークンを発行します。
- *issuer* は、外部 ID プロバイダーの URL であり、交換される外部トークンの要求と `issuer` 一致する必要があります。 必須です。 `issuer` 要求の値に先頭または末尾の空白がある場合、トークン交換はブロックされます。 このフィールドの文字数制限は 600 文字です。
- *subject*は、外部 ソフトウェア ワークロードの識別子であり、交換される外部トークンの要求と `sub` (`subject`) 一致する必要があります。 *subject*には固定形式はありません。各 IdP は独自の GUID (場合によってはコロンで区切られた識別子、もしくは任意の文字列) が使用されます。 このフィールドの文字数制限は 600 文字です。

    重要

    *subject* の設定値は、GitHub ワークフローの構成と完全に一致する必要があります。 そうしないと、Microsoft ID プラットフォームは、受信した外部トークンを確認し、アクセス トークンとの交換を拒否します。 エラーは発生しませんが、交換はエラーなしで失敗します。

    重要

    誤って *subject* 設定に正しくない外部ワークロード情報を追加した場合でも、フェデレーション ID 資格情報はエラーなしで正常に作成されます。 エラーは、トークンの交換が失敗するまで明らかになりません。
- *audiences* は、外部トークンに指定できる対象ユーザーの一覧を示します。 必須です。 1 つの対象ユーザーの値を追加する必要があり、この値には 600 文字の制限があります。 推奨値は "api://AzureADTokenExchange" です。 これは、Microsoft ID プラットフォームが受信トークンの `aud` 要求で受け入れる必要があるものを示しています。
- *name* は、フェデレーション ID 資格情報の一意識別子です。 必須です。 このフィールドの文字数は 3 から 120 文字に制限され、URL に対応している必要があります。 英数字、ダッシュ、またはアンダースコア文字がサポートされており、最初の文字は英数字でなければなりません。 作成後は変更できません。
- *description* は、フェデレーション ID 資格情報のユーザー提供の説明です。 省略可能。 この説明は Microsoft Entra ID によって検証および確認されません。 このフィールドには、600 文字の制限があります。

フェデレーション ID 資格情報のプロパティ値では、ワイルドカード文字はサポートされていません。

### サポートされていないリージョン (ユーザー割り当て済みマネージド ID)

*適用対象: ユーザー割り当てマネージド ID*

現在、次のリージョンで作成されたユーザー割り当てマネージド ID では、フェデレーション ID 資格情報の作成は**サポートされていません**。

- マレーシア南部

これらのリージョンで、ユーザー割り当て ID でフェデレーション ID 資格情報を作成する操作のサポートは、段階的にロールアウトされます。このリージョンでフェデレーション ID 資格情報を使う必要があるリソースの場合、それを実現するには、サポートされているリージョンで作成されたユーザー割り当てマネージド ID を利用します。

### サポートされている署名アルゴリズムと発行者

*適用対象: アプリケーションとユーザー割り当てマネージド ID*

ワークロード ID フェデレーションを使用したトークン交換でサポートされるのは、RS256 アルゴリズムを使用して署名されたトークンを提供する発行者のみです。 他のアルゴリズムで署名されたトークンの交換は、機能する可能性はありますが、テストされていません。

### フェデレーション資格情報の変更が反映されるまでの時間

*適用対象: アプリケーションとユーザー割り当てマネージド ID*

フェデレーション ID 資格情報を最初に構成した後、それがリージョン全体に反映されるまでには時間がかかります。 フェデレーション ID 資格情報を構成した数分後に行われたトークン要求は、キャッシュが古いデータを含むディレクトリに設定されるため、失敗する可能性があります。 この時間枠の間は、承認要求が失敗し、次のエラー メッセージが返される場合があります。`AADSTS70021: No matching federated identity record found for presented assertion.`

この問題を回避するには、フェデレーション ID 資格情報を追加した後、承認サービスのすべてのノードでレプリケーションが完了するように、しばらく待ってからトークンを要求してください。 また、トークン要求の再試行ロジックを追加することもお勧めします。 トークンが正常に取得された後でも、要求ごとに再試行が行われるようにしてください。 最終的には、データが完全にレプリケートされた後、エラーの発生率が減少します。

### 同時更新はサポートされていない (ユーザー割り当て済みマネージド ID)

*適用対象: ユーザー割り当てマネージド ID*

同じユーザー割り当て済みマネージド ID で複数のフェデレーション ID 資格情報を作成すると、コンカレンシー検出ロジックが同時にトリガーされ、要求が失敗して 409 競合 HTTP 状態コードが返されます。

[Terraform Provider for Azure (Resource Manager)](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs) バージョン 3.40.0 では、複数のフェデレーション ID 資格情報を同時ではなく順番に作成する[更新プログラム](https://github.com/hashicorp/terraform-provider-azurerm/pull/20003)を導入しています。 3.40.0 より前のバージョンでは、複数のフェデレーション ID が作成されると、パイプラインでエラーが発生するおそれがあります。 複数のフェデレーション ID 資格情報が順番に作成されるように、[Terraform Provider for Azure (Resource Manager) v3.40.0](https://github.com/hashicorp/terraform-provider-azurerm/tree/main) 以降を使用することをお勧めします。

自動化または Azure Resource Manager テンプレート (ARM テンプレート) を使用して、同じ親 ID の下にフェデレーション ID 資格情報を作成する場合は、フェデレーション資格情報を順番に作成してください。 異なるマネージド ID にフェデレーション ID 資格情報を並行して作成することは、制限なしで実行できます。

フェデレーション ID 資格情報がループでプロビジョニングされている場合は、["mode": "serial"](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/templates/copy-resources#serial-or-parallel) を設定することで、*それらを順次にプロビジョニング*できます。

*dependsOn* プロパティを使用して、複数の新しいフェデレーション ID 資格情報を順番にプロビジョニングすることもできます。 次の Azure Resource Manager テンプレート (ARM テンプレート) の例では、"dependsOn" プロパティを使用して、ユーザー割り当て済みマネージド ID に対して 3 つの新しいフェデレーション ID 資格情報を順番に作成しています。

```json
{
    "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentTemplate.json#",
    "contentVersion": "1.0.0.0",
    "parameters": {
        "userAssignedIdentities_parent_uami_name": {
            "defaultValue": "parent_uami",
            "type": "String"
        }
    },
    "variables": {},
    "resources": [
        {
            "type": "Microsoft.ManagedIdentity/userAssignedIdentities",
            "apiVersion": "2022-01-31-preview",
            "name": "[parameters('userAssignedIdentities_parent_uami_name')]",
            "location": "eastus"
        },
        {
            "type": "Microsoft.ManagedIdentity/userAssignedIdentities/federatedIdentityCredentials",
            "apiVersion": "2022-01-31-preview",
            "name": "[concat(parameters('userAssignedIdentities_parent_uami_name'), '/fic01')]",
            "dependsOn": [
                "[resourceId('Microsoft.ManagedIdentity/userAssignedIdentities', parameters('userAssignedIdentities_parent_uami_name'))]"
            ],
            "properties": {
                "issuer": "https://kubernetes-oauth.azure.com",
                "subject": "fic01",
                "audiences": [
                    "api://AzureADTokenExchange"
                ]
            }
        },
        {
            "type": "Microsoft.ManagedIdentity/userAssignedIdentities/federatedIdentityCredentials",
            "apiVersion": "2022-01-31-preview",
            "name": "[concat(parameters('userAssignedIdentities_parent_uami_name'), '/fic02')]",
            "dependsOn": [
                "[resourceId('Microsoft.ManagedIdentity/userAssignedIdentities', parameters('userAssignedIdentities_parent_uami_name'))]",
                "[resourceId('Microsoft.ManagedIdentity/userAssignedIdentities/federatedIdentityCredentials', parameters('userAssignedIdentities_parent_uami_name'), 'fic01')]"
            ],
            "properties": {
                "issuer": "https://kubernetes-oauth.azure.com",
                "subject": "fic02",
                "audiences": [
                    "api://AzureADTokenExchange"
                ]
            }
        },
        {
            "type": "Microsoft.ManagedIdentity/userAssignedIdentities/federatedIdentityCredentials",
            "apiVersion": "2022-01-31-preview",
            "name": "[concat(parameters('userAssignedIdentities_parent_uami_name'), '/fic03')]",
            "dependsOn": [
                "[resourceId('Microsoft.ManagedIdentity/userAssignedIdentities', parameters('userAssignedIdentities_parent_uami_name'))]",
                "[resourceId('Microsoft.ManagedIdentity/userAssignedIdentities/federatedIdentityCredentials', parameters('userAssignedIdentities_parent_uami_name'), 'fic02')]"
            ],
            "properties": {
                "issuer": "https://kubernetes-oauth.azure.com",
                "subject": "fic03",
                "audiences": [
                    "api://AzureADTokenExchange"
                ]
            }
        }
    ]
}
```

### Azure ポリシー

*適用対象: アプリケーションとユーザー割り当てマネージド ID*

次の ARM テンプレートの例のように、deny [Azure Policy](https://learn.microsoft.com/ja-jp/azure/governance/policy/overview) を使用できます。

```json
{
"policyRule": {
            "if": {
                "field": "type",
                "equals": "Microsoft.ManagedIdentity/userAssignedIdentities/federatedIdentityCredentials"
            },
            "then": {
                "effect": "deny"
            }
        }
}
```

### スロットルの制限

*適用対象: ユーザー割り当てマネージド ID*

次の表は、ユーザー割り当て済みマネージド ID の REST API への要求に関する制限事項について説明したものです。 スロットルの制限を超えると、HTTP 429 エラーが発生します。

| 操作 | Microsoft Entra テナントあたりの 1 秒あたりの要求数 | サブスクリプションあたりの要求数/秒 | リソースあたりの要求数/秒 |
| --- | --- | --- | --- |
| [作成または更新](https://learn.microsoft.com/ja-jp/rest/api/managedidentity/2022-01-31-preview/user-assigned-identities/create-or-update)要求 | 10 | 2 | 0.25 |
| [取得](https://learn.microsoft.com/ja-jp/rest/api/managedidentity/2022-01-31-preview/user-assigned-identities/get)要求 | 30 | 10 | 0.5 |
| [リソース グループ別の一覧表示](https://learn.microsoft.com/ja-jp/rest/api/managedidentity/2022-01-31-preview/user-assigned-identities/list-by-resource-group)または[サブスクリプション別の一覧表示](https://learn.microsoft.com/ja-jp/rest/api/managedidentity/2022-01-31-preview/user-assigned-identities/list-by-subscription)要求 | 15 | 5 | 0.25 |
| [削除](https://learn.microsoft.com/ja-jp/rest/api/managedidentity/2022-01-31-preview/user-assigned-identities/delete)要求 | 10 | 2 | 0.25 |

### エラー

*適用対象: アプリケーションとユーザー割り当てマネージド ID*

フェデレーション ID 資格情報の作成、更新、取得、一覧表示、または削除時には、次のエラー コードが返されることがあります。

| HTTP コード | エラー メッセージ | コメント |
| --- | --- | --- |
| 405 | 要求の形式が予期しないものでした。フェデレーション ID 資格情報のサポートは有効になっていません。 | フェデレーション ID 資格情報は、このリージョンでは有効になっていません。 "現在サポートされているリージョン" を参照してください。 |
| 400 | フェデレーション ID 資格情報には、対象ユーザーを 1 人だけ指定する必要があります。 | 現在、フェデレーション ID 資格情報では、1 人の対象ユーザー "api://AzureADTokenExchange" がサポートされています。 |
| 400 | HTTP 本文のフェデレーション ID 資格情報に空のプロパティがあります | フェデレーション ID 資格情報のプロパティはすべて必須です。 |
| 400 | フェデレーション ID 資格情報名 "{ficName}" が無効です。 | 英数字、ダッシュ、アンダースコア、3 ～ 120 個までの記号。 先頭に使用できるのは英数字のみです。 |
| 404 | 親のユーザー割り当て済み ID が存在しません。 | フェデレーション ID 資格情報のリソース パスで、ユーザー割り当て済み ID 名を確認してください。 |
| 400 | このマネージド ID には、発行者とサブジェクトの組み合わせが既に存在します。 | これは制約です。 ユーザー割り当て済み ID に関連付けられているすべてのフェデレーション ID 資格情報を一覧表示して、既存のフェデレーション ID 資格情報を検索してください。 |
| 409 | Conflict | 同じユーザー割り当て済み ID のフェデレーション ID 資格情報リソースへの同時書き込み要求が拒否されました。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identity-federation-create-trust"} -->
## アプリと外部 ID プロバイダーの間に信頼関係を作成する - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust
- Service: entra-workload-id
- Article date: 2024-12-13
- Summary: Microsoft Entra ID のアプリと外部 ID プロバイダーの間に信頼関係を設定します。 これにより、Azure の外部にあるソフトウェア ワークロードは、シークレットや証明書を使用せずに Microsoft Entra で保護されたリソースにアクセスできます。

この記事では、Microsoft Entra ID でアプリケーションのフェデレーション ID 資格情報を管理する方法について説明します。 フェデレーション ID 資格情報は、アプリケーションと外部 ID プロバイダー (IdP) の間に信頼関係を作成します。

その後、外部 IdP からのトークンを Microsoft ID プラットフォームからのアクセス トークンと交換するように外部ソフトウェア ワークロードを構成できます。 外部ワークロードは、(サポートされているシナリオで) シークレットを管理しなくても、Microsoft Entra で保護されたリソースにアクセスできます。 トークン交換ワークフローの詳細については、ワークロード ID フェデレーション参照してください。

この記事では、Microsoft Entra ID でアプリケーションのフェデレーション ID 資格情報を作成、一覧表示、削除する方法について説明します。

### 重要な考慮事項と制限事項

フェデレーション ID 資格情報を作成、更新、または削除するには、アクションを実行するアカウントがアプリケーションの所有者であるか、[アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)、[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)、[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)、またはハイブリッド ID 管理者 のいずれかの Entra ロールを持っている必要があります。 フェデレーション ID 資格情報を更新するには、[microsoft.directory/applications/credentials/update アクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/custom-available-permissions#microsoftdirectoryapplicationscredentialsupdate) が必要です。

アプリケーションまたはユーザー割り当てマネージド ID には、最大 20 個のフェデレーション ID 資格情報を追加できます。

フェデレーション ID 資格情報を構成する場合、いくつかの重要な情報を提供する必要があります。

- 発行者  と *サブジェクト* は、信頼関係を設定するために必要な重要な情報です。 `issuer` と `subject` の組み合わせは、アプリで一意である必要があります。 外部ソフトウェア ワークロードが外部トークンをアクセス トークンと交換するように Microsoft ID プラットフォームに要求すると、フェデレーション ID 資格情報の *発行者* と *サブジェクト* 値が、外部トークンで指定された `issuer` および `subject` 要求に対してチェックされます。 検証チェックに合格すると、Microsoft ID プラットフォームは外部ソフトウェア ワークロードにアクセス トークンを発行します。
- *発行者* は外部 ID プロバイダーの URL であり、交換される外部トークンの `issuer` 要求と一致する必要があります。 必須。 `issuer` 要求の値に先頭または末尾の空白がある場合、トークン交換はブロックされます。 このフィールドの文字数は 600 文字です。
- *サブジェクト* は外部ソフトウェア ワークロードの識別子であり、交換される外部トークンの `sub` (`subject`) 要求と一致する必要があります。 *件名* は、各 IdP が独自の形式 (場合によっては GUID、コロンで区切られた識別子、場合によっては任意の文字列) を使用する場合があるため、固定形式ではありません。 このフィールドの文字数は 600 文字です。

    重要

    *サブジェクト* 設定値は、GitHub ワークフロー構成の構成と完全に一致している必要があります。 それ以外の場合、Microsoft ID プラットフォームは受信した外部トークンを確認し、アクセス トークンの交換を拒否します。 エラーは発生しません。交換はエラーなしで失敗します。

    重要

    誤って *サブジェクトに誤った外部ワークロード情報を追加した場合* フェデレーション ID 資格情報の設定はエラーなしで正常に作成されます。 このエラーは、トークン交換が失敗するまで明らかになりません。
- 対象ユーザー  外部トークンに表示できる対象ユーザーを一覧表示します。 必須。 1 つの対象ユーザー値 (600 文字の制限あり) を追加する必要があります。 推奨値は "api://AzureADTokenExchange" です。 受信トークンの `aud` 要求で、Microsoft ID プラットフォームが受け入れる必要がある内容が記載されています。
- *名前* は、フェデレーション ID 資格情報の一意の識別子です。 必須。 このフィールドには 3 ~ 120 文字の文字制限があり、URL フレンドリである必要があります。 英数字、ダッシュ、またはアンダースコア文字がサポートされています。最初の文字は英数字のみである必要があります。 作成後は変更できません。
- *説明* は、フェデレーション ID 資格情報のユーザー指定の説明です。 随意。 説明は、Microsoft Entra ID によって検証またはチェックされません。 このフィールドの文字数は 600 文字です。

フェデレーション ID 資格情報プロパティ値では、ワイルドカード文字はサポートされていません。

サポートされているリージョン、フェデレーション資格情報の更新、サポートされている発行者などを伝達する時間の詳細については、「[フェデレーション ID 資格情報の重要な考慮事項と制限事項」](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-considerations)を参照してください。

::: zone pivot="identity-wif-apps-methods-azp"

### 前提 条件

- Microsoft Entra ID で[アプリ登録を作成](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)するか、[マネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) を作成する。 外部ソフトウェア ワークロードの対象となる Azure リソースへのアクセス権をアプリに付与します。
- 次の手順で必要な (アプリケーション (クライアント) ID ではなく) アプリのオブジェクト ID を見つけます。 アプリのオブジェクト ID は、[Microsoft Entra 管理センター](https://entra.microsoft.com)にあります。 アプリの登録の一覧に移動し、アプリの登録を選択します。 **概要**では、**オブジェクト ID**を見つけることができます。
- 次のステップで必要となる外部 IdP とソフトウェア ワークロードの サブジェクトおよび 発行者の 情報を取得してください。

### アプリでフェデレーション ID 資格情報を構成する

#### GitHub Actions

GitHub アクションのフェデレーション ID を追加するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)のアプリ登録エクスペリエンスでアプリの登録を見つけます。 左側のナビゲーション ウィンドウで証明書 & シークレットを選択し、[フェデレーション資格情報] タブ 選択し、[資格情報の追加] 選択します。
2. **[フェデレーション資格情報シナリオ]** ドロップダウン ボックスで、**[Azure リソースをデプロイする GitHub Actions]** を選択します。
3. GitHub Actions ワークフローの **Organization** と **Repository** を指定します。
4. エンティティの種類、環境 、ブランチ、Pull request、またはタグを選択し、値を指定します。 値は、[GitHub ワークフロー](https://docs.github.com/actions/using-workflows/workflow-syntax-for-github-actions#on)の構成と正確に一致している必要があります。 パターン マッチングは、ブランチとタグではサポートされていません。 プッシュ時ワークフローが多数のブランチまたはタグに対して実行される場合は、環境を指定します。 詳細については、の例を参照してください。
5. フェデレーション資格情報に**名前**を追加します。
6. **発行者**、**対象ユーザー**、および **サブジェクト識別子** フィールドは、入力した値に基づいて自動的に入力されます。
7. **[** の追加] を選択して、フェデレーション資格情報を構成します。

    [Image: サンプル値を示す [資格情報の追加] ウィンドウのスクリーンショット。]

GitHub ワークフローには、Microsoft Entra アプリケーション登録の次の値を使用します。

- `AZURE_CLIENT_ID`: **アプリケーション (クライアント) ID**
- `AZURE_TENANT_ID`: **ディレクトリ (テナント) ID**

    次のスクリーンショットは、アプリケーション ID とテナント ID をコピーする方法を示しています。

    [Image: Microsoft Entra 管理センターからアプリケーション ID とテナント ID をコピーする方法を示すスクリーンショット。]

##### エンティティ型の例

###### ブランチの例

メイン ブランチのプッシュまたはプル要求イベントによってトリガーされるワークフローの場合:

```yml
on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]
```

**Branch** の **エンティティ型の** と、"main" の **GitHub ブランチ名** 指定します。

###### 環境の例

"production" という名前の環境に関連付けられているジョブの場合:

```yml
on:
  push:
    branches:
      - main

jobs:
  deployment:
    runs-on: ubuntu-latest
    environment: production
    steps:
      - name: deploy
        # ...deployment-specific steps
```

**環境** の **エンティティの種類** と、**GitHub 環境名** "production" を指定します。

###### タグの例

たとえば、"v2" という名前のタグへのプッシュによってトリガーされるワークフローの場合は、次のようになります。

```yml
on:
  push:
    # Sequence of patterns matched against refs/heads
    branches:
      - main
      - 'mona/octocat'
      - 'releases/**'
    # Sequence of patterns matched against refs/tags
    tags:
      - v2
      - v1.*
```

**タグ** の **エンティティ型** と、**GitHub タグ名** "v2" を指定します。

###### Pull request の例

pull request イベントによってトリガーされるワークフローの場合は、**pull request** の**エンティティ型**を指定します

#### Kubernetes

[Microsoft Entra 管理センター](https://entra.microsoft.com)のアプリ登録エクスペリエンスでアプリの登録を見つけます。 左側のナビゲーション ウィンドウで証明書 & シークレットを選択し、[フェデレーション資格情報] タブ 選択し、[資格情報の追加] 選択します。

ドロップダウン メニューから、Azure リソース シナリオにアクセスする Kubernetes を選択します。

**クラスター発行者の URL**、**名前空間の**、**サービス アカウント名の**、**名前の** フィールドを入力します。

- **クラスター発行者 URL** は、マネージド クラスターの [OIDC 発行者 URL](https://learn.microsoft.com/ja-jp/azure/aks/use-oidc-issuer) か、セルフマネージド クラスターの [OIDC 発行者 URL](https://azure.github.io/azure-workload-identity/docs/installation/self-managed-clusters/oidc-issuer.html) です。
- **サービス アカウント名** は、ポッドで実行されるプロセスの ID を提供する Kubernetes サービス アカウントの名前です。
- **名前空間** は、サービス アカウントの名前空間です。
- **名前** はフェデレーション資格情報の名前であり、後で変更することはできません。

#### その他の ID プロバイダー

[Microsoft Entra 管理センター](https://entra.microsoft.com)のアプリ登録エクスペリエンスでアプリの登録を見つけます。 左側のナビゲーション ウィンドウで証明書 & シークレットを選択し、[フェデレーション資格情報] タブ 選択し、[資格情報の追加] 選択します。

ドロップダウン メニューから **その他の発行者** シナリオを選択します。

次のフィールドを指定します (例として Google Cloud で実行されているソフトウェア ワークロードを使用)。

- **名前** はフェデレーション資格情報の名前であり、後で変更することはできません。
- **サブジェクト識別子**: 外部 ID プロバイダーによって発行されたトークンの `sub` 要求と一致する必要があります。 Google Cloud を使用するこの例では、*サブジェクト* は、使用する予定のサービス アカウントの一意の ID です。
- **発行者**: 外部 ID プロバイダーによって発行されたトークンの `iss` 要求と一致する必要があります。 OIDC Discovery 仕様に準拠する URL。Microsoft Entra ID では、この発行者 URL を使用して、トークンの検証に必要なキーをフェッチします。 Google Cloud の場合、*発行者の* は `https://accounts.google.com`です。

### アプリでフェデレーション ID 資格情報を一覧表示する

[Microsoft Entra 管理センター](https://entra.microsoft.com)のアプリ登録エクスペリエンスでアプリの登録を見つけます。 左側のナビゲーション ウィンドウで証明書 & シークレットを選択し、フェデレーション資格情報タブを選択します。アプリで構成されているフェデレーション資格情報が一覧表示されます。

### アプリからフェデレーション ID 資格情報を削除する

[Microsoft Entra 管理センター](https://entra.microsoft.com)のアプリ登録エクスペリエンスでアプリの登録を見つけます。 左側のナビゲーション ウィンドウで証明書 & シークレットを選択し、フェデレーション資格情報タブを選択します。アプリで構成されているフェデレーション資格情報が一覧表示されます。

フェデレーション ID 資格情報を削除するには、資格情報の [削除] アイコン 選択します。

### フレキシブル フェデレーション ID 資格情報を設定する (プレビュー)

1. Microsoft Entra ID に移動し、フェデレーション ID 資格情報を構成するアプリケーションを選択します。
2. 左側のナビゲーション ウィンドウで、**[証明書とシークレット]** を選択します。
3. **[フェデレーション資格情報]** タブで、**[+ 資格情報の追加]** を選択します。
4. **表示される [資格情報の追加]** ウィンドウで、[フェデレーション資格情報シナリオ] の横にあるドロップダウンメニューから、[その他の発行者] を選択します。
5. **値の**に、使用するクレーム照合式を入力してください。

::: zone-end

::: zone pivot="identity-wif-apps-methods-azcli"

### 前提 条件

- まだ Azure アカウントをお持ちでない場合は、続行する前に無料アカウント にサインアップ 。

- [Azure Cloud Shell](https://learn.microsoft.com/ja-jp/azure/cloud-shell/overview)で Bash 環境を使用します。 詳細については、「[Azure Cloud Shell の概要](https://learn.microsoft.com/ja-jp/azure/cloud-shell/quickstart)」を参照してください。

- CLI リファレンス コマンドをローカルで実行する場合、Azure CLI を[インストール](https://learn.microsoft.com/ja-jp/cli/azure/install-azure-cli)します。 Windows または macOS で実行している場合は、Docker コンテナーで Azure CLI を実行することを検討してください。 詳細については、「[Docker コンテナー](https://learn.microsoft.com/ja-jp/cli/azure/run-azure-cli-docker)で Azure CLI を実行する方法」を参照してください。

    - ローカル インストールを使用している場合は、[az login](https://learn.microsoft.com/ja-jp/cli/azure/reference-index#az-login) コマンドを使用して Azure CLI にサインインします。 認証プロセスを完了するには、ターミナルに表示される手順に従います。 その他のサインイン オプションについては、「 [Azure CLI を使用した Azure への認証](https://learn.microsoft.com/ja-jp/cli/azure/authenticate-azure-cli)」を参照してください。
    - メッセージが表示されたら、最初に使用するときに Azure CLI 拡張機能をインストールします。 拡張機能の詳細については、「[Azure CLI で拡張機能を使用および管理する](https://learn.microsoft.com/ja-jp/cli/azure/azure-cli-extensions-overview)」を参照してください。
    - az version実行して、インストールされているバージョンと依存ライブラリを見つけます。 最新バージョンにアップグレードするには、az upgrade実行します。

- [Microsoft Entra ID でアプリ登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) を作成します。 外部ソフトウェア ワークロードの対象となる Azure リソースへのアクセス権をアプリに付与します。
- 次の手順で必要な、アプリのオブジェクト ID、アプリ (クライアント) ID、または識別子 URI を見つけます。 これらの値は、Microsoft Entra 管理センターにあります。 登録済みアプリケーションの一覧に移動し、アプリの登録を選択します。 **概要**-&gt;**Essentials**で、次の手順で必要な **オブジェクト ID**、**アプリケーション (クライアント) ID**、または **アプリケーション ID URI** 値を取得します。
- 次のステップで必要となる外部 IdP とソフトウェア ワークロードの サブジェクトおよび 発行者の 情報を取得してください。

### アプリでフェデレーション ID 資格情報を構成する

[az ad app federated-credential create](https://learn.microsoft.com/ja-jp/cli/azure/ad/app/federated-credential) コマンドを実行して、アプリに新しいフェデレーション ID 資格情報を作成します。

`id` パラメーターは、アプリケーションの識別子 URI、アプリケーション ID、またはオブジェクト ID を指定します。 `parameters` パラメーターは、フェデレーション ID 資格情報を作成するためのパラメーターを JSON 形式で指定します。

#### GitHub Actions の例

*名* は、フェデレーション ID 資格情報の名前を指定します。

*発行者* は、GitHub OIDC プロバイダー (`https://token.actions.githubusercontent.com/`) へのパスを識別します。 この発行者は、Azure アプリケーションによって信頼されます。

*サブジェクト* は、GitHub Actions ワークフローの GitHub 組織、リポジトリ、環境を識別します。 GitHub Actions ワークフローが、GitHub トークンをアクセス トークンと交換するように Microsoft ID プラットフォームに要求すると、フェデレーション ID 資格情報の値が、指定された GitHub トークンに対してチェックされます。 Azure がアクセス トークンを付与する前に、要求はここで定義されている条件と一致している必要があります。

- 環境に関連付けられているジョブの場合: `repo:< Organization/Repository >:environment:< Name >`
- 環境に関連付けられていないジョブの場合は、ワークフローのトリガーに使用される ref パスに基づいてブランチ/タグの ref パスを含めます:`repo:< Organization/Repository >:ref:< ref path>`。 たとえば、`repo:n-username/ node_express:ref:refs/heads/my-branch` や `repo:n-username/ node_express:ref:refs/tags/my-tag`などです。
- pull request イベントによってトリガーされるワークフローの場合: `repo:< Organization/Repository >:pull-request`。

```azurecli
az ad app federated-credential create --id 00001111-aaaa-2222-bbbb-3333cccc4444 --parameters credential.json
("credential.json" contains the following content)
{
    "name": "Testing",
    "issuer": "https://token.actions.githubusercontent.com",
    "subject": "repo:octo-org/octo-repo:environment:Production",
    "description": "Testing",
    "audiences": [
        "api://AzureADTokenExchange"
    ]
}
```

#### Kubernetes の例

*発行者* は、サービス アカウントの発行者 URL (マネージド クラスターの [OIDC 発行者 URL](https://learn.microsoft.com/ja-jp/azure/aks/use-oidc-issuer) またはセルフマネージド クラスターの [OIDC 発行者 URL](https://azure.github.io/azure-workload-identity/docs/installation/self-managed-clusters/oidc-issuer.html)) です。

*サブジェクト* は、サービス アカウントに発行されたトークンのサブジェクト名です。 Kubernetes では、サブジェクト名に次の形式が使用されます: `system:serviceaccount:<SERVICE_ACCOUNT_NAMESPACE>:<SERVICE_ACCOUNT_NAME>`.

*名* はフェデレーション資格情報の名前であり、後で変更することはできません。

*対象ユーザー* には、外部トークンに表示できる対象ユーザーが一覧表示されます。 このフィールドは必須です。 推奨値は `api://AzureADTokenExchange`です。

```azurecli
az ad app federated-credential create --id 00001111-aaaa-2222-bbbb-3333cccc4444 --parameters credential.json
("credential.json" contains the following content)
{
    "name": "Kubernetes-federated-credential",
    "issuer": "https://aksoicwesteurope.blob.core.windows.net/aaaabbbb-0000-cccc-1111-dddd2222eeee/",
    "subject": "system:serviceaccount:erp8asle:pod-identity-sa",
    "description": "Kubernetes service account federated credential",
    "audiences": [
        "api://AzureADTokenExchange"
    ]
}
```

#### その他の ID プロバイダーの例

アプリでフェデレーション ID 資格情報を構成し、他の外部 ID プロバイダーとの信頼関係を作成できます。 次の例では、例として Google Cloud で実行されているソフトウェア ワークロードを使用します。

- `name` はフェデレーション資格情報の名前であり、後で変更することはできません。
- `id`: アプリのオブジェクト ID、アプリケーション (クライアント) ID、または識別子 URI。
- `subject`: 外部 ID プロバイダーによって発行されたトークン内の `sub` 要求と一致する必要があります。 Google Cloud を使用するこの例では、*サブジェクト* は、使用する予定のサービス アカウントの一意の ID です。
- `issuer`: 外部 ID プロバイダーによって発行されたトークン内の `iss` 要求と一致する必要があります。 OIDC Discovery 仕様に準拠する URL。Microsoft Entra ID では、この発行者 URL を使用して、トークンの検証に必要なキーをフェッチします。 Google Cloud の場合、*発行者の* は `https://accounts.google.com`です。
- `audiences`: 外部トークンに表示できる対象ユーザーを一覧表示します。 このフィールドは必須です。 推奨値は "api://AzureADTokenExchange" です。

```azurecli
az ad app federated-credential create --id 00001111-aaaa-2222-bbbb-3333cccc4444 --parameters credential.json
("credential.json" contains the following content)
{
    "name": "GcpFederation",
    "issuer": "https://accounts.google.com",
    "subject": "112633961854638529490",
    "description": "Test GCP federation",
    "audiences": [
        "api://AzureADTokenExchange"
    ]
}
```

### アプリでフェデレーション ID 資格情報を一覧表示する

[az ad app federated-credential list](https://learn.microsoft.com/ja-jp/cli/azure/ad/app/federated-credential) コマンドを実行して、アプリのフェデレーション ID 資格情報を一覧表示します。

`id` パラメーターは、アプリケーションの識別子 URI、アプリケーション ID、またはオブジェクト ID を指定します。

```azurecli
az ad app federated-credential list --id 00001111-aaaa-2222-bbbb-3333cccc4444
```

### アプリでフェデレーション ID 資格情報を取得する

[az ad app federated-credential show](https://learn.microsoft.com/ja-jp/cli/azure/ad/app/federated-credential) コマンドを実行して、アプリでフェデレーション ID 資格情報を取得します。

`id` パラメーターは、アプリケーションの識別子 URI、アプリケーション ID、またはオブジェクト ID を指定します。

`federated-credential-id` は、フェデレーション ID 資格情報の ID または名前を指定します。

```azurecli
az ad app federated-credential show --id 00001111-aaaa-2222-bbbb-3333cccc4444 --federated-credential-id c79f8feb-a9db-4090-85f9-90d820caa0eb
```

### アプリからフェデレーション ID 資格情報を削除する

[az ad app federated-credential delete](https://learn.microsoft.com/ja-jp/cli/azure/ad/app/federated-credential) コマンドを実行して、フェデレーション ID 資格情報をアプリから削除します。

`id` パラメーターは、アプリケーションの識別子 URI、アプリケーション ID、またはオブジェクト ID を指定します。

`federated-credential-id` は、フェデレーション ID 資格情報の ID または名前を指定します。

```azurecli
az ad app federated-credential delete --id 00001111-aaaa-2222-bbbb-3333cccc4444 --federated-credential-id c79f8feb-a9db-4090-85f9-90d820caa0eb
```

::: zone-end

::: zone pivot="identity-wif-apps-methods-powershell"

### 前提 条件

- サンプル スクリプトを実行するには、次の 2 つのオプションがあります。
    - [Azure Cloud Shell](https://learn.microsoft.com/ja-jp/azure/cloud-shell/overview) を使用します。これは、コード ブロックの右上隅にある **[試してみる]** ボタンから開くことができます。
    - 次のセクションで説明するように、Azure PowerShell を使用してローカルでスクリプトを実行します。
- [Microsoft Entra ID でアプリ登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) を作成します。 外部ソフトウェア ワークロードの対象となる Azure リソースへのアクセス権をアプリに付与します。
- 次の手順で必要な (アプリケーション (クライアント) ID ではなく) アプリのオブジェクト ID を見つけます。 アプリのオブジェクト ID は、[Microsoft Entra 管理センター](https://entra.microsoft.com)にあります。 登録済みアプリケーションの一覧に移動し、アプリの登録を選択します。 **概要**-&gt;**Essentials**で、**オブジェクト ID**を見つけます。
- 次のステップで必要となる外部 IdP とソフトウェア ワークロードの サブジェクトおよび 発行者の 情報を取得してください。

#### Azure PowerShell をローカルで構成する

Cloud Shell を使用する代わりに、この記事で Azure PowerShell をローカルで使用するには:

1. Azure PowerShell の最新バージョン まだインストールしていない場合はインストールします。
2. Azure にサインインします。

    ```azurepowershell
    Connect-AzAccount
    ```
3. [最新バージョンの PowerShellGet](https://learn.microsoft.com/ja-jp/powershell/gallery/powershellget/install-powershellget)をインストールします。

    ```azurepowershell
    Install-Module -Name PowerShellGet -AllowPrerelease
    ```

    次の手順でこのコマンドを実行した後、現在の PowerShell セッションから `Exit` する必要がある場合があります。
4. この記事のフェデレーション ID 資格情報操作を実行するには、`Az.Resources` モジュールのプレリリース バージョンをインストールします。

    ```azurepowershell
    Install-Module -Name Az.Resources -AllowPrerelease
    ```

### アプリでフェデレーション ID 資格情報を構成する

[New-AzADAppFederatedCredential](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/new-azadappfederatedcredential) コマンドレットを実行して、アプリケーションに新しいフェデレーション ID 資格情報を作成します。

#### GitHub Actions の例

- *ApplicationObjectId*: 以前に Microsoft Entra ID に登録したアプリケーション (クライアント) ID ではなく、アプリのオブジェクト ID。
- *発行者* は、GitHub を外部トークン発行者として識別します。
- *サブジェクト*は、GitHub Actions ワークフローの GitHub 組織、リポジトリ、環境を識別します。 GitHub Actions ワークフローが、GitHub トークンをアクセス トークンと交換するように Microsoft ID プラットフォームに要求すると、フェデレーション ID 資格情報の値が、指定された GitHub トークンに対してチェックされます。
    - 環境に関連付けられているジョブの場合: `repo:< Organization/Repository >:environment:< Name >`
    - 環境に関連付けられていないジョブの場合は、ワークフローのトリガーに使用される ref パスに基づいてブランチ/タグの ref パスを含めます:`repo:< Organization/Repository >:ref:< ref path>`。 たとえば、`repo:n-username/ node_express:ref:refs/heads/my-branch` や `repo:n-username/ node_express:ref:refs/tags/my-tag`などです。
    - pull request イベントによってトリガーされるワークフローの場合: `repo:< Organization/Repository >:pull-request`。
- *名前* はフェデレーション資格情報の名前であり、後で変更することはできません。
- *対象ユーザー* には、外部トークンに表示できる対象ユーザーが一覧表示されます。 このフィールドは必須です。 推奨値は `api://AzureADTokenExchange`です。

```azurepowershell
New-AzADAppFederatedCredential -ApplicationObjectId $appObjectId -Audience api://AzureADTokenExchange -Issuer 'https://token.actions.githubusercontent.com/' -Name 'GitHub-Actions-Test' -Subject 'repo:octo-org/octo-repo:environment:Production'
```

#### Kubernetes の例

- *ApplicationObjectId*: 以前に Microsoft Entra ID に登録したアプリケーション (クライアント) ID ではなく、アプリのオブジェクト ID。
- *発行者* は、サービス アカウントの発行者 URL (マネージド クラスターの [OIDC 発行者 URL](https://learn.microsoft.com/ja-jp/azure/aks/use-oidc-issuer) またはセルフマネージド クラスターの [OIDC 発行者 URL](https://azure.github.io/azure-workload-identity/docs/installation/self-managed-clusters/oidc-issuer.html)) です。
- *サブジェクト* は、サービス アカウントに発行されたトークンのサブジェクト名です。 Kubernetes では、サブジェクト名に次の形式が使用されます: `system:serviceaccount:<SERVICE_ACCOUNT_NAMESPACE>:<SERVICE_ACCOUNT_NAME>`.
- *名前* はフェデレーション資格情報の名前であり、後で変更することはできません。
- *対象ユーザー* では、外部トークンの `aud` 要求に含まれる可能性のある対象ユーザーが列挙されています。

```azurepowershell
New-AzADAppFederatedCredential -ApplicationObjectId $appObjectId -Audience api://AzureADTokenExchange -Issuer 'https://aksoicwesteurope.blob.core.windows.net/aaaabbbb-0000-cccc-1111-dddd2222eeee/' -Name 'Kubernetes-federated-credential' -Subject 'system:serviceaccount:erp8asle:pod-identity-sa'
```

#### その他の ID プロバイダーの例

次のパラメーターを指定します (例として Google Cloud で実行されているソフトウェア ワークロードを使用)。

- *ObjectID*: 以前に Microsoft Entra ID に登録したアプリのオブジェクト ID (アプリケーション (クライアント) ID ではありません)。
- *名前* はフェデレーション資格情報の名前であり、後で変更することはできません。
- *サブジェクト*: 外部 ID プロバイダーによって発行されたトークンの `sub` 要求と一致する必要があります。 Google Cloud を使用するこの例では、*サブジェクト* は、使用する予定のサービス アカウントの一意の ID です。
- *発行者*: 外部 ID プロバイダーによって発行されたトークンの `iss` 要求と一致する必要があります。 OIDC Discovery 仕様に準拠する URL。Microsoft Entra ID では、この発行者 URL を使用して、トークンの検証に必要なキーをフェッチします。 Google Cloud の場合、*発行者の* は `https://accounts.google.com`です。
- *Audiences*: 外部トークン内の `aud` 要求と一致する必要があります。 セキュリティ上の理由から、Microsoft Entra ID 用のトークンに対して一意の値を選択する必要があります。 推奨値は "api://AzureADTokenExchange" です。

```azurepowershell
New-AzADAppFederatedCredential -ApplicationObjectId $appObjectId -Audience api://AzureADTokenExchange -Issuer 'https://accounts.google.com' -Name 'GcpFederation' -Subject '112633961854638529490'
```

### アプリでフェデレーション ID 資格情報を一覧表示する

[Get-AzADAppFederatedCredential](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/get-azadappfederatedcredential) コマンドレットを実行して、アプリケーションのフェデレーション ID 資格情報を一覧表示します。

```azurepowershell
Get-AzADApplication -ObjectId $app | Get-AzADAppFederatedCredential
```

### アプリでフェデレーション ID 資格情報を取得する

[Get-AzADAppFederatedCredential](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/get-azadappfederatedcredential) コマンドレットを実行して、アプリケーションから ID によるフェデレーション ID 資格情報を取得します。

```azurepowershell
Get-AzADAppFederatedCredential -ApplicationObjectId $appObjectId -FederatedCredentialId $credentialId
```

### アプリからフェデレーション ID 資格情報を削除する

[Remove-AzADAppFederatedCredential](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/remove-azadappfederatedcredential) コマンドレットを実行して、アプリケーションからフェデレーション ID 資格情報を削除します。

```azurepowershell
Remove-AzADAppFederatedCredential -ApplicationObjectId $appObjectId -FederatedCredentialId $credentialId
```

::: zone-end

::: zone pivot="identity-wif-apps-methods-rest"

### 前提 条件

[Microsoft Entra ID でアプリ登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) を作成します。 外部ソフトウェア ワークロードの対象となる Azure リソースへのアクセス権をアプリに付与します。

次の手順で必要な (アプリケーション (クライアント) ID ではなく) アプリのオブジェクト ID を見つけます。 アプリのオブジェクト ID は、[Microsoft Entra 管理センター](https://entra.microsoft.com)にあります。 登録済みアプリケーションの一覧に移動し、アプリの登録を選択します。 **概要**-&gt;**Essentials**で、**オブジェクト ID**を見つけます。

次のステップで必要となる外部 IdP とソフトウェア ワークロードの サブジェクトおよび 発行者の 情報を取得してください。

Microsoft Graph エンドポイント () は、アプリケーションで federatedIdentityCredentials作成、更新、削除するための REST API を公開します。 Azure Cloud Shell起動し、テナントにサインインして AZ CLI から Microsoft Graph コマンドを実行します。

### アプリでフェデレーション ID 資格情報を構成する

#### GitHub Actions

次のメソッドを実行して、アプリ (アプリのオブジェクト ID で指定) の[新しいフェデレーション ID 資格情報を作成](https://learn.microsoft.com/ja-jp/graph/api/application-post-federatedidentitycredentials)します。 `issuer` は、GitHub を外部トークン発行者として識別します。 `subject` は、GitHub Actions ワークフローの GitHub 組織、リポジトリ、環境を識別します。 GitHub Actions ワークフローが、GitHub トークンをアクセス トークンと交換するように Microsoft ID プラットフォームに要求すると、フェデレーション ID 資格情報の値が、指定された GitHub トークンに対してチェックされます。

```azurecli
az rest --method POST --uri 'https://graph.microsoft.com/applications/00001111-aaaa-2222-bbbb-3333cccc4444/federatedIdentityCredentials' --body '{"name":"Testing","issuer":"https://token.actions.githubusercontent.com","subject":"repo:octo-org/octo-repo:environment:Production","description":"Testing","audiences":["api://AzureADTokenExchange"]}'
```

そして、あなたは応答を得ます:

```azurecli
{
  "@odata.context": "https://graph.microsoft.com/$metadata#applications('00001111-aaaa-2222-bbbb-3333cccc4444')/federatedIdentityCredentials/$entity",
  "audiences": [
    "api://AzureADTokenExchange"
  ],
  "description": "Testing",
  "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
  "issuer": "https://token.actions.githubusercontent.com",
  "name": "Testing",
  "subject": "repo:octo-org/octo-repo:environment:Production"
}
```

スニペットでは、パラメーターは次のとおりです。

- `name`: Azure アプリケーションの名前。
- `issuer`: GitHub OIDC プロバイダーへのパス: `https://token.actions.githubusercontent.com`。 この発行者は、Azure アプリケーションによって信頼されます。
- `subject`: Azure がアクセス トークンを付与する前に、要求はここで定義されている条件と一致する必要があります。
    - 環境に関連付けられているジョブの場合: `repo:< Organization/Repository >:environment:< Name >`
    - 環境に関連付けられていないジョブの場合は、ワークフローのトリガーに使用される ref パスに基づいてブランチ/タグの ref パスを含めます:`repo:< Organization/Repository >:ref:< ref path>`。 たとえば、`repo:n-username/ node_express:ref:refs/heads/my-branch` や `repo:n-username/ node_express:ref:refs/tags/my-tag`などです。
    - pull request イベントによってトリガーされるワークフローの場合: `repo:< Organization/Repository >:pull-request`。
- `audiences` 外部トークンに表示できる対象ユーザーが一覧表示されます。 このフィールドは必須です。 推奨値は "api://AzureADTokenExchange" です。

#### Kubernetes の例

次の方法を実行して、アプリでフェデレーション ID 資格情報を構成し、Kubernetes サービス アカウントとの信頼関係を作成します。 次のパラメーターを指定します。

- `issuer` は、サービス アカウントの発行者 URL (マネージド クラスターの [OIDC 発行者 URL](https://learn.microsoft.com/ja-jp/azure/aks/use-oidc-issuer) またはセルフマネージド クラスターの [OIDC 発行者 URL](https://azure.github.io/azure-workload-identity/docs/installation/self-managed-clusters/oidc-issuer.html)) です。
- `subject` は、サービス アカウントに発行されたトークンのサブジェクト名です。 Kubernetes では、サブジェクト名に次の形式が使用されます: `system:serviceaccount:<SERVICE_ACCOUNT_NAMESPACE>:<SERVICE_ACCOUNT_NAME>`.
- `name` はフェデレーション資格情報の名前であり、後で変更することはできません。
- `audiences` 外部トークンに表示できる対象ユーザーが一覧表示されます。 このフィールドは必須です。 推奨値は "api://AzureADTokenExchange" です。

```azurecli
az rest --method POST --uri 'https://graph.microsoft.com/applications/00001111-aaaa-2222-bbbb-3333cccc4444/federatedIdentityCredentials' --body '{"name":"Kubernetes-federated-credential","issuer":"https://aksoicwesteurope.blob.core.windows.net/aaaabbbb-0000-cccc-1111-dddd2222eeee/","subject":"system:serviceaccount:erp8asle:pod-identity-sa","description":"Kubernetes service account federated credential","audiences":["api://AzureADTokenExchange"]}'
```

そして、あなたは応答を得ます:

```azurecli
{
  "@odata.context": "https://graph.microsoft.com/$metadata#applications('00001111-aaaa-2222-bbbb-3333cccc4444')/federatedIdentityCredentials/$entity",
  "audiences": [
    "api://AzureADTokenExchange"
  ],
  "description": "Kubernetes service account federated credential",
  "id": "51ecf9c3-35fc-4519-a28a-8c27c6178bca",
  "issuer": "https://aksoicwesteurope.blob.core.windows.net/aaaabbbb-0000-cccc-1111-dddd2222eeee/",
  "name": "Kubernetes-federated-credential",
  "subject": "system:serviceaccount:erp8asle:pod-identity-sa"
}
```

#### その他の ID プロバイダーの例

次のメソッドを実行して、アプリでフェデレーション ID 資格情報を構成し、外部 ID プロバイダーとの信頼関係を作成します。 次のパラメーターを指定します (例として Google Cloud で実行されているソフトウェア ワークロードを使用)。

- *名前* はフェデレーション資格情報の名前であり、後で変更することはできません。
- *ObjectID*: 以前に Microsoft Entra ID に登録したアプリのオブジェクト ID (アプリケーション (クライアント) ID ではありません)。
- *サブジェクト*: 外部 ID プロバイダーによって発行されたトークンの `sub` 要求と一致する必要があります。 Google Cloud を使用するこの例では、*サブジェクト* は、使用する予定のサービス アカウントの一意の ID です。
- *発行者*: 外部 ID プロバイダーによって発行されたトークンの `iss` 要求と一致する必要があります。 OIDC Discovery 仕様に準拠する URL。Microsoft Entra ID では、この発行者 URL を使用して、トークンの検証に必要なキーをフェッチします。 Google Cloud の場合、*発行者の* は "https://accounts.google.com"" です。
- 対象ユーザー  外部トークンに表示できる対象ユーザーを一覧表示します。 このフィールドは必須です。 推奨値は "api://AzureADTokenExchange" です。

```azurecli
az rest --method POST --uri 'https://graph.microsoft.com/applications/<ObjectID>/federatedIdentityCredentials' --body '{"name":"GcpFederation","issuer":"https://accounts.google.com","subject":"112633961854638529490","description":"Testing","audiences":["api://AzureADTokenExchange"]}'
```

そして、あなたは応答を得ます:

```azurecli
{
  "@odata.context": "https://graph.microsoft.com/$metadata#applications('00001111-aaaa-2222-bbbb-3333cccc4444')/federatedIdentityCredentials/$entity",
  "audiences": [
    "api://AzureADTokenExchange"
  ],
  "description": "Testing",
  "id": "51ecf9c3-35fc-4519-a28a-8c27c6178bca",
  "issuer": "https://accounts.google.com"",
  "name": "GcpFederation",
  "subject": "112633961854638529490"
}
```

### アプリでフェデレーション ID 資格情報を一覧表示する

次のメソッドを実行して、アプリのフェデレーション ID 資格情報 (アプリのオブジェクト ID で指定) を 一覧表示します。

```azurecli
az rest -m GET -u 'https://graph.microsoft.com/applications/00001111-aaaa-2222-bbbb-3333cccc4444/federatedIdentityCredentials'
```

次のような応答が表示されます。

```azurecli
{
  "@odata.context": "https://graph.microsoft.com/$metadata#applications('00001111-aaaa-2222-bbbb-3333cccc4444')/federatedIdentityCredentials",
  "value": [
    {
      "audiences": [
        "api://AzureADTokenExchange"
      ],
      "description": "Testing",
      "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
      "issuer": "https://token.actions.githubusercontent.com/",
      "name": "Testing",
      "subject": "repo:octo-org/octo-repo:environment:Production"
    }
  ]
}
```

### アプリでフェデレーション ID 資格情報を取得する

次のメソッドを [実行して、アプリのフェデレーション アイデンティティ資格](https://learn.microsoft.com/ja-jp/graph/api/federatedidentitycredential-get) を取得します (アプリのオブジェクト ID によって指定)。

```azurecli
az rest -m GET -u 'https://graph.microsoft.com/applications/00001111-aaaa-2222-bbbb-3333cccc4444//federatedIdentityCredentials/00aa00aa-bb11-cc22-dd33-44ee44ee44ee'
```

次のような応答が表示されます。

```azurecli
{
  "@odata.context": "https://graph.microsoft.com/$metadata#applications('00001111-aaaa-2222-bbbb-3333cccc4444')/federatedIdentityCredentials",
  "value": {
      "@odata.context": "https://graph.microsoft.com/$metadata#applications('00001111-aaaa-2222-bbbb-3333cccc4444')/federatedIdentityCredentials/$entity",
      "@odata.id": "https://graph.microsoft.com/v2/3d1e2be9-a10a-4a0c-8380-7ce190f98ed9/directoryObjects/$/Microsoft.DirectoryServices.Application('00001111-aaaa-2222-bbbb-3333cccc4444')/federatedIdentityCredentials('00001111-aaaa-2222-bbbb-3333cccc4444')/00001111-aaaa-2222-bbbb-3333cccc4444",
    "audiences": [
        "api://AzureADTokenExchange"
      ],
      "description": "Testing",
      "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
      "issuer": "https://token.actions.githubusercontent.com/",
      "name": "Testing",
      "subject": "repo:octo-org/octo-repo:environment:Production"
    }
}
```

### アプリからフェデレーション ID 資格情報を削除する

次のメソッドを実行して、フェデレーション ID 資格情報 をアプリ (アプリのオブジェクト ID で指定) から 削除します。

```azurecli
az rest -m DELETE  -u 'https://graph.microsoft.com/applications/00001111-aaaa-2222-bbbb-3333cccc4444/federatedIdentityCredentials/00aa00aa-bb11-cc22-dd33-44ee44ee44ee'
```

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identity-federation-create-trust-user-assigned-managed-identity"} -->
## User-Assigned マネージド ID と外部 ID プロバイダー間の信頼を作成する - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust-user-assigned-managed-identity
- Service: entra-workload-id
- Article date: 2025-05-12
- Summary: ユーザー割り当てマネージド ID と外部 ID プロバイダー間の信頼を設定して、シークレットや証明書なしで Microsoft Entra リソースにアクセスします。

この記事では、Microsoft Entra ID のユーザー割り当てマネージド ID でフェデレーション ID 資格情報を管理する方法について説明します。 フェデレーション ID 資格情報は、ユーザー割り当てマネージド ID と外部 ID プロバイダー (IdP) の間に信頼関係を作成します。 システム割り当てマネージド ID でのフェデレーション ID 資格情報の構成はサポートされていません。

外部 IdP を信頼するようにユーザー割り当てマネージド ID を構成した後、外部 IdP からのトークンを Microsoft ID プラットフォームからのアクセス トークンと交換するように外部ソフトウェア ワークロードを構成します。 外部ワークロードは、シークレットを管理する必要なく、アクセス トークンを使用して、Microsoft Entra で保護されたリソースにアクセスします (サポートされているシナリオの場合)。 トークン交換ワークフローの詳細については、[ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)に関する記事をお読みください。

この記事では、ユーザー割り当てマネージド ID でフェデレーション ID 資格情報を作成、一覧表示、削除する方法について説明します。

### 重要な考慮事項と制限事項

アプリケーションまたはユーザー割り当てマネージド ID に、最大 20 個のフェデレーション ID 資格情報を追加できます。

フェデレーション ID 資格情報を構成する場合に指定する重要な情報がいくつかあります。

- *issuer*と*subject*は、信頼関係を設定するために必要な重要な情報です。 `issuer` と `subject` の組合せは、アプリで一意である必要があります。 外部ソフトウェア ワークロードが Microsoft ID プラットフォーム に対してアクセス トークンの外部トークンの交換を要求すると、フェデレーション ID 資格情報の *subject* と *subject* の値が、外部トークンで指定された`issuer`および`subject`要求に対してチェックされます。 その検証チェックに合格するとMicrosoft ID プラットフォームは外部ソフトウェア ワークロードにアクセス トークンを発行します。
- *issuer* は、外部 ID プロバイダーの URL であり、交換される外部トークンの要求と `issuer` 一致する必要があります。 必須です。 `issuer` 要求の値に先頭または末尾の空白がある場合、トークン交換はブロックされます。 このフィールドの文字数制限は 600 文字です。
- *subject*は、外部 ソフトウェア ワークロードの識別子であり、交換される外部トークンの要求と `sub` (`subject`) 一致する必要があります。 *subject*には固定形式はありません。各 IdP は独自の GUID (場合によってはコロンで区切られた識別子、もしくは任意の文字列) が使用されます。 このフィールドの文字数制限は 600 文字です。

    重要

    *subject* の設定値は、GitHub ワークフローの構成と完全に一致する必要があります。 そうしないと、Microsoft ID プラットフォームは、受信した外部トークンを確認し、アクセス トークンとの交換を拒否します。 エラーは発生しませんが、交換はエラーなしで失敗します。

    重要

    誤って *subject* 設定に正しくない外部ワークロード情報を追加した場合でも、フェデレーション ID 資格情報はエラーなしで正常に作成されます。 エラーは、トークンの交換が失敗するまで明らかになりません。
- *audiences* は、外部トークンに指定できる対象ユーザーの一覧を示します。 必須です。 1 つの対象ユーザーの値を追加する必要があり、この値には 600 文字の制限があります。 推奨値は "api://AzureADTokenExchange" です。 これは、Microsoft ID プラットフォームが受信トークンの `aud` 要求で受け入れる必要があるものを示しています。
- *name* は、フェデレーション ID 資格情報の一意識別子です。 必須です。 このフィールドの文字数は 3 から 120 文字に制限され、URL に対応している必要があります。 英数字、ダッシュ、またはアンダースコア文字がサポートされており、最初の文字は英数字でなければなりません。 作成後は変更できません。
- *description* は、フェデレーション ID 資格情報のユーザー提供の説明です。 省略可能。 この説明は Microsoft Entra ID によって検証および確認されません。 このフィールドには、600 文字の制限があります。

フェデレーション ID 資格情報のプロパティ値では、ワイルドカード文字はサポートされていません。

サポートされているリージョン、フェデレーション資格情報更新プログラムを反映する時間、サポートされている発行者などについては、[フェデレーション ID 資格情報に関する重要な考慮事項と制限事項](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-considerations)に関するページを参照してください。

::: zone pivot="identity-wif-mi-methods-azp"

### 前提条件

- Azure リソースのマネージド ID の基本点な事柄については、[概要](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)に関するセクションを参照してください。 [システム割り当てマネージド ID とユーザー割り当てマネージド ID の違い](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview#managed-identity-types)を必ず確認してください。
- まだ Azure アカウントを持っていない場合は、[無料のアカウントにサインアップ](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)してから先に進んでください。
- 以下の手順で必要になる、外部 IdP およびソフトウェア ワークロードの情報を取得します。
- ユーザー割り当てマネージド ID を作成し、フェデレーション ID 資格情報を構成するには、お使いのアカウントに[共同作成者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#contributor)または[所有者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#owner)ロールが割り当てられている必要があります。
- [ユーザー割り当てマネージド ID を作成する](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/how-manage-user-assigned-managed-identities?pivots=identity-mi-methods-azp#create-a-user-assigned-managed-identity)
- ユーザー割り当てマネージド ID の名前を見つけます。この ID は、次の手順で必要になります。

### ユーザー割り当てマネージド ID でフェデレーション ID 資格情報を構成する

[Microsoft Azure portal](https://portal.azure.com)で、作成したユーザー割り当てマネージド ID に移動します。 左側ナビゲーション バーの **[設定]** で、**[フェデレーション資格情報]** を選択し、**[資格情報の追加]** を選択します。

**[フェデレーション資格情報のシナリオ]** ドロップダウン ボックスで、シナリオを選択します。

#### Azure リソースをデプロイする GitHub Actions

GitHub アクションにフェデレーション ID を追加するには、次の手順に従います。

1. **[エンティティ型]** で **[環境]**、**[Branch](https://learn.microsoft.com/ja-jp/entra/workload-id/ブランチ)**、**[Pull Request]**、または **[タグ]** を選択し、値を指定します。 値は、 [GitHub ワークフロー](https://docs.github.com/actions/using-workflows/workflow-syntax-for-github-actions#on)の構成と完全に一致する必要があります。 詳細については、 例を参照してください。
2. フェデレーション資格情報の **[名前]** を追加します。
3. **[発行者]**、**[Audiences](https://learn.microsoft.com/ja-jp/entra/workload-id/対象)**、および **[Subject identifier](https://learn.microsoft.com/ja-jp/entra/workload-id/サブジェクト識別子)** フィールドには、入力した値に基づいて自動的に値が設定されます。
4. **[追加]** を選び、フェデレーション資格情報を構成します。

GitHub ワークフローには、Microsoft Entra マネージド ID から次の値を使用します:

- `AZURE_CLIENT_ID`: マネージド ID **クライアント ID**
- `AZURE_SUBSCRIPTION_ID`: **サブスクリプション ID**

    次のスクリーンショットは、マネージド ID とサブスクリプション ID をコピーする方法を示しています。

    [Image: Azure portal からマネージド ID とサブスクリプション ID をコピーする方法を示すスクリーンショット。]
- `AZURE_TENANT_ID`: **ディレクトリ (テナント) ID**[Microsoft Entra テナント ID を見つける方法](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/tenant-management-read-tenant-name) について説明します。

##### エンティティ型の例

###### ブランチの例

メイン ブランチでプッシュまたはプル要求イベントによってトリガーされるワークフローの場合:

```yml
on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]
```

**ブランチ**の**エンティティ型**と、**GitHub ブランチ名** "main" を指定します。

###### 環境の例

"Production" という名前の環境に関連付けられているジョブの場合:

```yml
on:
  push:
    branches:
      - main

jobs:
  deployment:
    runs-on: ubuntu-latest
    environment: production
    steps:
      - name: deploy
        # ...deployment-specific steps
```

**環境**の**エンティティ型**と、**GitHub 環境名** "production" を指定します。

###### タグの例

たとえば、"v2" という名前のタグへのプッシュによってトリガーされるワークフローの場合は、次のようになります。

```yml
on:
  push:
    # Sequence of patterns matched against refs/heads
    branches:
      - main
      - 'mona/octocat'
      - 'releases/**'
    # Sequence of patterns matched against refs/tags
    tags:
      - v2
      - v1.*
```

**タグ**の**エンティティ型**と、**GitHub タグ名** "v2" を指定します。

###### プル要求の例

プル要求イベントによってトリガーされるワークフローの場合は、**プル要求**の**エンティティ型**を指定します

#### Azure リソースにアクセスする Kubernetes

**[クラスター発行者の URL]**、**[名前空間]**、**[サービス アカウント名]**、**[名前]** の各フィールドに入力します。

- **[クラスター発行者の URL]** は、マネージド クラスターの [OIDC Issuer URL](https://learn.microsoft.com/ja-jp/azure/aks/use-oidc-issuer) または自己管理型クラスターの [OIDC Issuer URL](https://azure.github.io/azure-workload-identity/docs/installation/self-managed-clusters/oidc-issuer.html) です。
- **[サービス アカウント名]** は、Kubernetes サービス アカウントの名前であり、ポッドで実行されるプロセスの ID を提供するものです。
- **[名前空間]** は、サービス アカウントの名前空間です。
- **[名前]** はフェデレーション資格情報の名前です。これを後で変更することはできません。

**[追加]** を選び、フェデレーション資格情報を構成します。

#### その他

ドロップダウン メニューから **[Other issuer] (その他の発行者)** のシナリオを選択します。

次のフィールドを指定します (例として、Google Cloud で実行されているソフトウェア ワークロードを使用しています)。

- **[名前]** はフェデレーション資格情報の名前です。これを後で変更することはできません。
- **サブジェクト識別子**: 外部 ID プロバイダーによって発行されたトークン内の `sub` 要求と一致する必要があります。 Google Cloud を使用しているこの例では、*subject* は、使用する予定のサービス アカウントの一意の ID です。
- **発行者**: 外部 ID プロバイダーによって発行されたトークン内の `iss` 要求と一致する必要があります。 OIDC Discovery 仕様に準拠する URL です。Microsoft Entra ID では、この発行者 URL を使用して、トークンを検証するために必要なキーをフェッチします。 Google Cloud の場合、*issuer* は "https://accounts.google.com" です。

**[追加]** を選び、フェデレーション資格情報を構成します。

### ユーザー割り当てマネージド ID のフェデレーション ID 資格情報を一覧表示する

[Microsoft Azure portal](https://portal.azure.com)で、作成したユーザー割り当てマネージド ID に移動します。 左側ナビゲーション バーの **[設定]** で、**[フェデレーション資格情報]** を選択します。

そのユーザー割り当てマネージド ID で構成されたフェデレーション ID 資格情報が一覧表示されます。

### ユーザー割り当てマネージド ID からフェデレーション ID 資格情報を削除する

[Microsoft Azure portal](https://portal.azure.com)で、作成したユーザー割り当てマネージド ID に移動します。 左側ナビゲーション バーの **[設定]** で、**[フェデレーション資格情報]** を選択します。

そのユーザー割り当てマネージド ID で構成されたフェデレーション ID 資格情報が一覧表示されます。

特定のフェデレーション ID 資格情報を削除するには、資格情報の **[削除]** アイコンを選択します。

::: zone-end

::: zone pivot="identity-wif-mi-methods-azcli"

### 前提条件

- Azure リソースのマネージド ID の基本点な事柄については、[概要](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)に関するセクションを参照してください。 [システム割り当てマネージド ID とユーザー割り当てマネージド ID の違い](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview#managed-identity-types)を必ず確認してください。
- まだ Azure アカウントを持っていない場合は、[無料のアカウントにサインアップ](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)してから先に進んでください。
- 以下の手順で必要になる、外部 IdP およびソフトウェア ワークロードの情報を取得します。
- ユーザー割り当てマネージド ID を作成し、フェデレーション ID 資格情報を構成するには、お使いのアカウントに[共同作成者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#contributor)または[所有者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#owner)ロールが割り当てられている必要があります。
- [ユーザー割り当てマネージド ID を作成する](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/how-manage-user-assigned-managed-identities?pivots=identity-mi-methods-azcli#create-a-user-assigned-managed-identity-1)
- ユーザー割り当てマネージド ID の名前を見つけます。この ID は、次の手順で必要になります。

- [Azure Cloud Shell](https://learn.microsoft.com/ja-jp/azure/cloud-shell/overview) で Bash 環境を使用します。 詳細については、「[Azure Cloud Shell の概要](https://learn.microsoft.com/ja-jp/azure/cloud-shell/quickstart)」を参照してください。

- CLI リファレンス コマンドをローカルで実行する場合、Azure CLI を[インストール](https://learn.microsoft.com/ja-jp/cli/azure/install-azure-cli)します。 Windows または macOS で実行している場合は、Docker コンテナーで Azure CLI を実行することを検討してください。 詳細については、「[Docker コンテナーで Azure CLI を実行する方法](https://learn.microsoft.com/ja-jp/cli/azure/run-azure-cli-docker)」を参照してください。

    - ローカル インストールを使用する場合は、[az login](https://learn.microsoft.com/ja-jp/cli/azure/reference-index#az-login) コマンドを使用して Azure CLI にサインインします。 認証プロセスを完了するには、ターミナルに表示される手順に従います。 その他のサインイン オプションについては、「 [Azure CLI を使用した Azure への認証](https://learn.microsoft.com/ja-jp/cli/azure/authenticate-azure-cli)」を参照してください。
    - 初回使用時にインストールを求められたら、Azure CLI 拡張機能をインストールします。 拡張機能の詳細については、「[Azure CLI で拡張機能を使用および管理する](https://learn.microsoft.com/ja-jp/cli/azure/azure-cli-extensions-overview)」を参照してください。
    - [az version](https://learn.microsoft.com/ja-jp/cli/azure/reference-index#az-version) を実行し、インストールされているバージョンおよび依存ライブラリを検索します。 最新バージョンにアップグレードするには、[az upgrade](https://learn.microsoft.com/ja-jp/cli/azure/reference-index#az-upgrade) を実行します。

### ユーザー割り当てマネージド ID でフェデレーション ID 資格情報を構成する

[az identity federated-credential create](https://learn.microsoft.com/ja-jp/cli/azure/identity/federated-credential#az-identity-federated-credential-create) コマンドを実行して、ユーザー割り当てマネージド ID (名前で指定) の新しいフェデレーション ID 資格情報を作成します。 *name*、*issuer*、*subject* とその他のパラメーターを指定します。

```azurecli
az login

# set variables
location="centralus"
subscription="{subscription-id}"
rg="fic-test-rg"

# user assigned identity name
uaId="fic-test-ua"

# federated identity credential name
ficId="fic-test-fic-name"

# create prerequisites if required.
# otherwise make sure that existing resources names are set in variables above
az account set --subscription $subscription
az group create --location $location --name $rg
az identity create --name $uaId --resource-group $rg --location $location --subscription $subscription

# Create/update a federated identity credential
az identity federated-credential create --name $ficId --identity-name $uaId --resource-group $rg --issuer 'https://aks.azure.com/issuerGUID' --subject 'system:serviceaccount:ns:svcaccount' --audiences 'api://AzureADTokenExchange'
```

### ユーザー割り当てマネージド ID のフェデレーション ID 資格情報を一覧表示する

[az identity federated-credential list](https://learn.microsoft.com/ja-jp/cli/azure/identity/federated-credential#az-identity-federated-credential-list) コマンドを実行して、ユーザー割り当てマネージド ID で構成されたすべてのフェデレーション ID 資格情報を読み取ります。

```azurecli
az login

# Set variables
rg="fic-test-rg"

# User assigned identity name
uaId="fic-test-ua"

# Read all federated identity credentials assigned to the user-assigned managed identity
az identity federated-credential list --identity-name $uaId --resource-group $rg
```

### ユーザー割り当てマネージド ID でフェデレーション ID 資格情報を取得する

[az identity federated-credential show](https://learn.microsoft.com/ja-jp/cli/azure/identity/federated-credential#az-identity-federated-credential-show) コマンドを実行して、フェデレーション ID 資格情報 (ID 別) を表示します。

```azurecli
az login

# Set variables
rg="fic-test-rg"

# User assigned identity name
uaId="fic-test-ua"

# Federated identity credential name
ficId="fic-test-fic-name"

# Show the federated identity credential
az identity federated-credential show --name $ficId --identity-name $uaId --resource-group $rg
```

### ユーザー割り当てマネージド ID からフェデレーション ID 資格情報を削除する

[az identity federated-credential delete](https://learn.microsoft.com/ja-jp/cli/azure/identity/federated-credential#az-identity-federated-credential-delete) コマンドを実行して、既存のユーザー割り当て ID のフェデレーション ID 資格情報を削除します。

```azurecli
az login

# Set variables
# in Linux shell remove $ from set variable statement
$rg="fic-test-rg"

# User assigned identity name
$uaId="fic-test-ua"

# Federated identity credential name
$ficId="fic-test-fic-name"

az identity federated-credential delete --name $ficId --identity-name $uaId --resource-group $rg
```

::: zone-end

::: zone pivot="identity-wif-mi-methods-powershell"

### 前提条件

- Azure リソースのマネージド ID の基本点な事柄については、[概要](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)に関するセクションを参照してください。 [システム割り当てマネージド ID とユーザー割り当てマネージド ID の違い](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview#managed-identity-types)を必ず確認してください。
- まだ Azure アカウントを持っていない場合は、[無料のアカウントにサインアップ](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)してから先に進んでください。
- 以下の手順で必要になる、外部 IdP およびソフトウェア ワークロードの情報を取得します。
- ユーザー割り当てマネージド ID を作成し、フェデレーション ID 資格情報を構成するには、お使いのアカウントに[共同作成者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#contributor)または[所有者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#owner)ロールが割り当てられている必要があります。
- サンプル スクリプトを実行するには、次の 2 つのオプションがあります。
    - [Azure Cloud Shell](https://learn.microsoft.com/ja-jp/azure/cloud-shell/overview) を使用します。これは、コード ブロックの右上隅にある **[試してみる]** ボタンから開くことができます。
    - Azure PowerShell を使用して、スクリプトをローカルで実行します。次のセクションの説明を参照してください。
- [ユーザー割り当てマネージド ID を作成する](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/how-manage-user-assigned-managed-identities?pivots=identity-mi-methods-powershell#list-user-assigned-managed-identities-2)
- ユーザー割り当てマネージド ID の名前を見つけます。この ID は、次の手順で必要になります。

#### ローカルで Azure PowerShell を構成する

このアーティクルのために、Cloud Shell を使わずにMicrosoft Azure PowerShell をローカルで使用するには、次の手順に従います。

1. [最新バージョンの Azure PowerShell](https://learn.microsoft.com/ja-jp/powershell/azure/install-azure-powershell) をインストールします (まだインストールしていない場合)。
2. Azure にサインインします。

    ```azurepowershell
    Connect-AzAccount
    ```
3. [PowerShellGet の最新バージョン](https://learn.microsoft.com/ja-jp/powershell/gallery/powershellget/install-powershellget)をインストールします。

    ```azurepowershell
    Install-Module -Name PowerShellGet -AllowPrerelease
    ```

    次の手順のために、このコマンドを実行した後、現在の PowerShell セッションを `Exit` 終了する必要があるかもしれません。
4. `Az.ManagedServiceIdentity` モジュールをインストールして、この記事のユーザー割り当てマネージド ID 操作を実行します。

    ```azurepowershell
    Install-Module -Name Az.ManagedServiceIdentity
    ```

### ユーザー割り当てマネージド ID でフェデレーション ID 資格情報を構成する

[New-AzFederatedIdentityCredentials](https://learn.microsoft.com/ja-jp/powershell/module/az.managedserviceidentity/new-azfederatedidentitycredential) コマンドを実行して、ユーザー割り当てマネージド ID (名前で指定) の新しいフェデレーション ID 資格情報を作成します。 *name*、*issuer*、*subject* とその他のパラメーターを指定します。

```azurepowershell
New-AzFederatedIdentityCredentials -ResourceGroupName azure-rg-test -IdentityName uai-pwsh01 `
    -Name fic-pwsh01 -Issuer "https://kubernetes-oauth.azure.com" -Subject "system:serviceaccount:ns:svcaccount"
```

### ユーザー割り当てマネージド ID のフェデレーション ID 資格情報を一覧表示する

[Get-AzFederatedIdentityCredentials](https://learn.microsoft.com/ja-jp/powershell/module/az.managedserviceidentity/get-azfederatedidentitycredential) コマンドを実行して、ユーザー割り当てマネージド ID で構成されたすべてのフェデレーション ID 資格情報を読み取ります。

```azurepowershell
Get-AzFederatedIdentityCredentials -ResourceGroupName azure-rg-test -IdentityName uai-pwsh01
```

### ユーザー割り当てマネージド ID でフェデレーション ID 資格情報を取得する

[Get-AzFederatedIdentityCredentials](https://learn.microsoft.com/ja-jp/powershell/module/az.managedserviceidentity/get-azfederatedidentitycredential) コマンドを実行して、フェデレーション ID 資格情報 (名前別) を表示します。

```azurepowershell
Get-AzFederatedIdentityCredentials -ResourceGroupName azure-rg-test -IdentityName uai-pwsh01 -Name fic-pwsh01
```

### ユーザー割り当てマネージド ID からフェデレーション ID 資格情報を削除する

[Remove-AzFederatedIdentityCredentials](https://learn.microsoft.com/ja-jp/powershell/module/az.managedserviceidentity/remove-azfederatedidentitycredential) コマンドを実行して、既存のユーザー割り当て ID のフェデレーション ID 資格情報を削除します。

```azurepowershell
Remove-AzFederatedIdentityCredentials -ResourceGroupName azure-rg-test -IdentityName uai-pwsh01 -Name fic-pwsh01
```

::: zone-end

::: zone pivot="identity-wif-mi-methods-arm"

### 前提条件

- Azure リソースのマネージド ID の基本点な事柄については、[概要](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)に関するセクションを参照してください。 [システム割り当てマネージド ID とユーザー割り当てマネージド ID の違い](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview#managed-identity-types)を必ず確認してください。
- まだ Azure アカウントを持っていない場合は、[無料のアカウントにサインアップ](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)してから先に進んでください。
- 以下の手順で必要になる、外部 IdP およびソフトウェア ワークロードの情報を取得します。
- ユーザー割り当てマネージド ID を作成し、フェデレーション ID 資格情報を構成するには、お使いのアカウントに[共同作成者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#contributor)または[所有者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#owner)ロールが割り当てられている必要があります。
- [ユーザー割り当てマネージド ID を作成する](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/how-manage-user-assigned-managed-identities?pivots=identity-mi-methods-arm#create-a-user-assigned-managed-identity-3)
- ユーザー割り当てマネージド ID の名前を見つけます。この ID は、次の手順で必要になります。

### テンプレートの作成と編集

Resource Manager テンプレートを使用すると、Azure リソース グループによって定義された新しいリソースまたは変更されたリソースをデプロイできます。 ローカルとポータル ベースの両方を含むテンプレートの編集やデプロイでは、次のような複数のオプションが使用できます。 次の操作を行います。

- [Microsoft Azure Marketplace からのカスタム テンプレート](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/templates/deploy-portal#deploy-resources-from-custom-template)を使用し、最初からテンプレートを作成したり、既存の共通テンプレートまたは[クイックスタート テンプレート](https://azure.microsoft.com/resources/templates/)に基づいてテンプレートを作成したりします。
- テンプレートをエクスポートして、既存のリソース グループから派生させます。 [元のデプロイ](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/management/manage-resource-groups-portal#export-resource-groups-to-templates)または[デプロイの現在の状態](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/management/manage-resource-groups-portal#export-resource-groups-to-templates)からエクスポートできます。
- ローカルの [JSON エディター (VS Code など)](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/templates/quickstart-create-templates-use-the-portal) を使用してから、PowerShell または Azure CLI を使用してアップロードおよびデプロイします。
- Visual Studio の [Azure リソース グループ プロジェクト](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/templates/create-visual-studio-deployment-project)を使用して、テンプレートを作成およびデプロイします。

### ユーザー割り当てマネージド ID でフェデレーション ID 資格情報を構成する

フェデレーション ID 資格情報と親ユーザー割り当て ID は、以下のテンプレートを使用して作成または更新できます。 [Azure portal](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/templates/quickstart-create-templates-use-the-portal) から [ARM テンプレートをデプロイ](https://portal.azure.com)できます。

すべてのテンプレート パラメーターが必須です。

フェデレーション ID 資格情報名の長さは、3 - 120 文字に制限されています。 使用できるのは、英数字、ダッシュ、アンダースコアです。 先頭に使用できるのは英数字のみです。

フェデレーション ID 資格情報には、対象ユーザーを 1 人だけ指定する必要があります。 対象ユーザーはトークン交換中に検証されます。 既定値として "api://AzureADTokenExchange" を使用します。

一覧表示、取得、削除の操作は、テンプレートでは使用できません。 これらの操作については、Azure CLI を参照してください。 既定では、すべての子フェデレーション ID 資格情報が並行して作成されます。これにより、コンカレンシー検出ロジックがトリガーされ、HTTP 競合を示す状態コード 409 でデプロイが失敗します。 これらを順番に作成するには、*dependsOn* プロパティを使用して依存関係のチェーンを指定します。

どの自動処理でも、同じ親 ID の下にフェデレーション ID 資格情報が順番に作成されるようにしてください。 異なるマネージド ID にフェデレーション ID 資格情報を並行して作成することは、制限なしで実行できます。

```json
{

    "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentTemplate.json#",
    "contentVersion": "1.0.0.0",
    "variables": {},
    "parameters": {
        "location": {
            "type": "string",
            "defaultValue": "westcentralus",
            "metadata": {
                "description": "Location for identities resources. FIC should be enabled in this region."
            }
        },
        "userAssignedIdentityName": {
            "type": "string",
            "defaultValue": "FIC_UA",
            "metadata": {
                "description": "Name of the User Assigned identity (parent identity)"
            }
        },
        "federatedIdentityCredential": {
            "type": "string",
            "defaultValue": "testCredential",
            "metadata": {
                "description": "Name of the Federated Identity Credential"
            }
        },
        "federatedIdentityCredentialIssuer": {
            "type": "string",
            "defaultValue": "https://aks.azure.com/issuerGUID",
            "metadata": {
                "description": "Federated Identity Credential token issuer"
            }
        },
        "federatedIdentityCredentialSubject": {
            "type": "string",
            "defaultValue": "system:serviceaccount:ns:svcaccount",
            "metadata": {
                "description": "Federated Identity Credential token subject"
            }
        },
        "federatedIdentityCredentialAudience": {
            "type": "string",
            "defaultValue": " api://AzureADTokenExchange",
            "metadata": {
                "description": "Federated Identity Credential audience. Single value is only supported."
            }
        }
    },
    "resources": [
        {
            "type": "Microsoft.ManagedIdentity/userAssignedIdentities",
            "apiVersion": "2018-11-30",
            "name": "[parameters('userAssignedIdentityName')]",
            "location": "[parameters('location')]",
            "tags": {
                "firstTag": "ficTest"
            },
            "resources": [
                {
                    "type": "Microsoft.ManagedIdentity/userAssignedIdentities/federatedIdentityCredentials",
                    "apiVersion": "2022-01-31-PREVIEW",
                    "name": "[concat(parameters('userAssignedIdentityName'), '/', parameters('federatedIdentityCredential'))]",
                    "dependsOn": [
                      "[resourceId('Microsoft.ManagedIdentity/userAssignedIdentities', parameters('userAssignedIdentityName'))]"
                    ],
                    "properties": {
                        "issuer": "[parameters('federatedIdentityCredentialIssuer')]",
                        "subject": "[parameters('federatedIdentityCredentialSubject')]",
                        "audiences": [
                            "[parameters('federatedIdentityCredentialAudience')]"
                        ]
                    }
                }
            ]
        }
    ]
}
```

::: zone-end

::: zone pivot="identity-wif-mi-methods-rest"

### 前提条件

- Azure リソースのマネージド ID の基本点な事柄については、[概要](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)に関するセクションを参照してください。 [システム割り当てマネージド ID とユーザー割り当てマネージド ID の違い](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview#managed-identity-types)を必ず確認してください。
- まだ Azure アカウントを持っていない場合は、[無料のアカウントにサインアップ](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)してから先に進んでください。
- 以下の手順で必要になる、外部 IdP およびソフトウェア ワークロードの情報を取得します。
- ユーザー割り当てマネージド ID を作成し、フェデレーション ID 資格情報を構成するには、お使いのアカウントに[共同作成者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#contributor)または[所有者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#owner)ロールが割り当てられている必要があります。
- この記事で取り上げるすべてのコマンドは、クラウドでもローカルでも実行できます。
    - クラウドで実行するには、[Azure Cloud Shell](https://learn.microsoft.com/ja-jp/azure/cloud-shell/overview) を使用します。
    - ローカルで実行するには、[curl](https://curl.se/download.html) と [Azure CLI](https://learn.microsoft.com/ja-jp/cli/azure/install-azure-cli) をインストールします。
- [ユーザー割り当てマネージド ID を作成する](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/how-manage-user-assigned-managed-identities?pivots=identity-mi-methods-rest#create-a-user-assigned-managed-identity-4)
- ユーザー割り当てマネージド ID の名前を見つけます。この ID は、次の手順で必要になります。

### ベアラー アクセス トークンを取得する

1. ローカルで実行している場合は、Azure CLI を使用して Azure にサインインします。

    ```
    az login
    ```
2. [az account get-access-token](https://learn.microsoft.com/ja-jp/cli/azure/account#az-account-get-access-token) を使用してアクセス トークンを取得します。

    ```azurecli
    az account get-access-token
    ```

### ユーザー割り当てマネージド ID でフェデレーション ID 資格情報を構成する

指定したユーザー割り当てマネージド ID で[フェデレーション ID 資格情報を作成または更新](https://learn.microsoft.com/ja-jp/rest/api/managedidentity/2022-01-31-preview/federated-identity-credentials/create-or-update)します。

```bash
curl 'https://management.azure.com/subscriptions/<SUBSCRIPTION ID>/resourceGroups/<RESOURCE GROUP>/provider
s/Microsoft.ManagedIdentity/userAssignedIdentities/<USER ASSIGNED IDENTITY NAME>/federatedIdenti
tyCredentials/<FEDERATED IDENTITY CREDENTIAL NAME>?api-version=2022-01-31-preview' -X PUT -d '{"properties": "{ "properties": { "issuer": "<ISSUER>", "subject": "<SUBJECT>", "audiences": [ "api://AzureADTokenExchange" ] }}"}' -H "Content-Type: application/json" -H "Authorization: Bearer <ACCESS TOKEN>"
```

```http
PUT https://management.azure.com/subscriptions/<SUBSCRIPTION ID>/resourceGroups/<RESOURCE GROUP>/providers/Microsoft.ManagedIdentity/userAssignedIdentities/<USER ASSIGNED IDENTITY NAME>/federatedIdentityCredentials/<FEDERATED IDENTITY CREDENTIAL NAME>?api-version=2022-01-31-preview

{
 "properties": {
 "issuer": "https://oidc.prod-aks.azure.com/IssuerGUID",
 "subject": "system:serviceaccount:ns:svcaccount",
 "audiences": [
 "api://AzureADTokenExchange"
 ]
 }
}
```

**要求ヘッダー**

| 要求ヘッダー | 説明 |
| --- | --- |
| *Content-Type*（コンテンツの種類） | 必須です。 `application/json` を設定します。 |
| *承認* | 必須です。 有効な `Bearer` アクセス トークンを設定します。 |

**要求本文**

| 名前 | 説明 |
| --- | --- |
| プロパティ.対象ユーザー | 必須です。 発行されたトークンに表示できる対象ユーザーの一覧。 |
| プロパティ.発行者 | 必須です。 信頼する発行者の URL。 |
| プロパティ.サブジェクト | 必須です。 外部 ID の識別子。 |

### ユーザー割り当てマネージド ID のフェデレーション ID 資格情報を一覧表示する

指定したユーザー割り当てマネージド ID の[すべてのフェデレーション ID 資格情報を一覧表示](https://learn.microsoft.com/ja-jp/rest/api/managedidentity/2022-01-31-preview/federated-identity-credentials/list)します。

```bash
curl 'https://management.azure.com/subscriptions/<SUBSCRIPTION ID>/resourceGroups/<RESOURCE GROUP>/providers/Microsoft.ManagedIdentity/userAssignedIdentities/<USER ASSIGNED IDENTITY NAME>/<RESOURCE NAME>/federatedIdentityCredentials?api-version=2022-01-31-preview' -H "Content-Type: application/json" -X GET -H "Authorization: Bearer <ACCESS TOKEN>"
```

```http
GET
https://management.azure.com/subscriptions/<SUBSCRIPTION ID>/resourceGroups/<RESOURCE GROUP>/providers/Microsoft.ManagedIdentity/userAssignedIdentities/<USER ASSIGNED IDENTITY NAME>/<RESOURCE NAME>/federatedIdentityCredentials?api-version=2022-01-31-preview
```

**要求ヘッダー**

| 要求ヘッダー | 説明 |
| --- | --- |
| *Content-Type*（コンテンツの種類） | 必須です。 `application/json` を設定します。 |
| *承認* | 必須です。 有効な `Bearer` アクセス トークンを設定します。 |

### ユーザー割り当てマネージド ID でフェデレーション ID 資格情報を取得する

指定したユーザー割り当てマネージド ID の[フェデレーション ID 資格情報を取得](https://learn.microsoft.com/ja-jp/rest/api/managedidentity/2022-01-31-preview/federated-identity-credentials/get)します。

```bash
curl 'https://management.azure.com/subscriptions/<SUBSCRIPTION ID>/resourceGroups/<RESOURCE GROUP>/providers/Microsoft.ManagedIdentity/userAssignedIdentities/<USER ASSIGNED IDENTITY NAME>/<RESOURCE NAME>/federatedIdentityCredentials/<FEDERATED IDENTITY CREDENTIAL RESOURCENAME>?api-version=2022-01-31-preview' -X GET -H "Content-Type: application/json" -H "Authorization: Bearer <ACCESS TOKEN>"
```

```http
GET
https://management.azure.com/subscriptions/<SUBSCRIPTION ID>/resourceGroups/<RESOURCE GROUP>/providers/Microsoft.ManagedIdentity/userAssignedIdentities/<USER ASSIGNED IDENTITY NAME>/<RESOURCE NAME>/federatedIdentityCredentials/<FEDERATED IDENTITY CREDENTIAL RESOURCENAME>?api-version=2022-01-31-preview
```

**要求ヘッダー**

| 要求ヘッダー | 説明 |
| --- | --- |
| *Content-Type*（コンテンツの種類） | 必須です。 `application/json` を設定します。 |
| *承認* | 必須です。 有効な `Bearer` アクセス トークンを設定します。 |

### ユーザー割り当てマネージド ID からフェデレーション ID 資格情報を削除する

指定したユーザー割り当てマネージド ID の[フェデレーション ID 資格情報を削除](https://learn.microsoft.com/ja-jp/rest/api/managedidentity/2022-01-31-preview/federated-identity-credentials/delete)します。

```bash
curl 'https://management.azure.com/subscriptions/<SUBSCRIPTION ID>/resourceGroups/<RESOURCE GROUP>/providers/Microsoft.ManagedIdentity/userAssignedIdentities/<USER ASSIGNED IDENTITY NAME>/<RESOURCE NAME>/federatedIdentityCredentials/<FEDERATED IDENTITY CREDENTIAL RESOURCENAME>?api-version=2022-01-31-preview' -X DELETE -H "Content-Type: application/json" -H "Authorization: Bearer <ACCESS TOKEN>"
```

```http
DELETE
https://management.azure.com/subscriptions/<SUBSCRIPTION ID>/resourceGroups/<RESOURCE GROUP>/providers/Microsoft.ManagedIdentity/userAssignedIdentities/<USER ASSIGNED IDENTITY NAME>/<RESOURCE NAME>/federatedIdentityCredentials/<FEDERATED IDENTITY CREDENTIAL RESOURCENAME>?api-version=2022-01-31-preview
```

**要求ヘッダー**

| 要求ヘッダー | 説明 |
| --- | --- |
| *Content-Type*（コンテンツの種類） | 必須です。 `application/json` を設定します。 |
| *承認* | 必須です。 有効な `Bearer` アクセス トークンを設定します。 |

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identity-federation-google-cloud"} -->
## Google Cloud ワークロード ID のフェデレーション - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-google-cloud
- Service: entra-workload-id
- Article date: 2026-08-12
- Summary: ワークロード ID フェデレーションを構成して、Google Cloud ワークロードが Google トークンを Microsoft Entra トークンと交換し、シークレットなしでAzureリソースに到達するようにします。

Google Cloud で実行されるサービスは、通常、Azureリソースに到達できるように、保存されたMicrosoft Entraアプリケーション シークレットを使用してMicrosoft Entra IDを認証します。 そのシークレットを保護してローテーションする必要があり、シークレットを交換する前に有効期限が切れるとサービスが停止します。

ワークロード ID フェデレーションによって、その格納されているシークレットが削除されます。 Google が発行する ID トークンを Google クラウド サービス アカウントに信頼するようにMicrosoft Entra アプリケーションを構成し、サービスは資格情報を格納するのではなく、Google が発行したトークンをMicrosoft Entraアクセス トークンと交換します。

このチュートリアルでは、Google クラウド サービス アカウントを識別し、Microsoft Entra アプリケーションとフェデレーションし、ワークロードが Azure Blob Storage などのAzure リソースを呼び出すために使用するMicrosoft Entra アクセス トークンに対して Google が発行した ID トークンを交換します。

このチュートリアルには、完了した 1 つのシナリオに合った 3 つのシーケンシャル パーツがあります。 各パーツは、その前のパーツの出力に依存します。

このチュートリアルでは、次の操作を行います。

- Google クラウド サービス アカウントを特定し、その一意の ID を取得します。
- Google が発行したトークンを信頼するようにMicrosoft Entra アプリケーションを構成します。
- Microsoft Entraアクセス トークンの Google ID トークンをExchangeし、Azure リソースにアクセスします。

次の図は、ワークロード ID フェデレーション フローを示しています。ワークロードは、外部 ID プロバイダーからトークンを取得し、アクセス トークンのMicrosoft ID プラットフォームと交換し、そのアクセス トークンを使用してAzure リソースに到達します。 このチュートリアルでは、外部 ID プロバイダーは Google Cloud であり、トークンは Google が発行した ID トークンです。

[Image: 外部ワークロード、ID プロバイダー、Microsoft ID プラットフォーム、およびAzure間のワークロード ID フェデレーション フローの図。]

### Prerequisites

- Microsoft Entra テナントとAzure サブスクリプション。 Azure サブスクリプションをお持ちでない場合は、開始する前に [無料アカウント](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) を作成してください。
- Google Cloud プロジェクトと、アプリ エンジンやコンピューティング エンジンなどのサービス アカウントの ID トークンを取得できる Google クラウド サービスで実行されるワークロード。
- **IAM と管理者**でサービスアカウントを表示するアクセス許可を持つ Google Cloud コンソールへのアクセス。
- Azure CLI (`az`) コマンド ライン ツールがインストールされ、テナントに到達するように構成されています。 Microsoft Entra 管理センターのMicrosoft Entra手順を完了することもできます。
- フェデレーション ID 資格情報をアプリ登録またはマネージド ID に追加するアクセス許可。 フェデレーション資格情報をアプリ登録に追加するには、アカウントがアプリの所有者であるか、 [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)、 [アプリケーション開発者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)、クラウド [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator) のいずれかのロールを保持しているか、 `microsoft.directory/applications/credentials/update` アクセス許可を持っている必要があります。

### パート 1: Google クラウド サービス アカウントを識別する

Google Cloud ワークロードには、Google がトークンを発行できる ID が必要です。 Google クラウド サービス アカウントは、この ID を提供します。 Google Cloud プロジェクトの既定のサービス アカウントを使用するか、ワークロード専用のサービス アカウントを作成します。

Google は、 `sub` (サブジェクト) 要求がサービス アカウントの一意の ID であり、 `iss` (発行者) 要求が `https://accounts.google.com`されているサービス アカウントの ID トークンを発行します。 パート 2 のMicrosoft Entra アプリケーションで信頼を構成するには、両方の値を使用します。

1. Google Cloud コンソールで、 **IAM と管理者**&gt;**Service アカウント**に移動します。
2. ワークロードを実行するサービス アカウントを選択します。
3. サービス アカウントの詳細で、その **一意の ID を** 見つけて値をコピーします。 この値は、Google がサービス アカウントに対して発行するトークンの `sub` 要求です。

一意の ID を `<service-account-unique-id>`として記録します。 パート 2 では、フェデレーション ID 資格情報のサブジェクトとして使用します。

### パート 2: Google トークンを信頼するようにMicrosoft Entra アプリケーションを構成する

このパートでは、Microsoft Entra アプリケーションにフェデレーション ID 資格情報を追加して、Microsoft Entra IDが Google がサービス アカウントに対して発行する ID トークンを信頼できるようにします。 フェデレーション ID 資格情報には、次の 3 つの入力が必要です。

- `subject`: Google 発行トークンの `sub` 要求 (サービス アカウントの一意の ID、 `<service-account-unique-id>`) と一致する必要があります。
- `issuer`: `iss` 要求と一致する必要があります。 Google Cloud の場合、この値は `https://accounts.google.com`。 発行者は、発行者の URL を使用してトークンを検証するキーをフェッチするため、Microsoft Entra ID 発行者は OpenID Connect 検出仕様に準拠する必要があります。
- `audiences`: `aud` 要求と一致する必要があります。 Microsoft推奨値`api://AzureADTokenExchange`使用します。

Microsoft Entra アプリケーションでは、限られた数のフェデレーション ID 資格情報がサポートされます。 現在の制限とその他の制限については、 [フェデレーション ID 資格情報の重要な考慮事項と制限](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-considerations)を参照してください。

1. 次の内容を含む `credential.json` という名前のファイルを作成します。 `<service-account-unique-id>`を、パート 1 でコピーした一意の ID に置き換えます。

    ```json
    {
      "name": "AccessFromGoogle",
      "issuer": "https://accounts.google.com",
      "subject": "<service-account-unique-id>",
      "audiences": ["api://AzureADTokenExchange"],
      "description": "Federated credential for a Google Cloud workload"
    }
    ```
2. フェデレーション ID 資格情報をアプリの登録に追加します。 `<your-app-id>`をアプリ登録のアプリケーション (クライアント) ID に置き換えます。

    ```azurecli
    az ad app federated-credential create --id <your-app-id> --parameters credential.json
    ```

Microsoft Entra 管理センターにフェデレーション資格情報を追加することもできます。 アプリの登録に移動しアプリCertificates&secretsFederated 資格情報資格情報を追加して、その他の発行者シナリオを選択します。 発行者として `https://accounts.google.com` を指定し、サブジェクトとしてサービス アカウントの一意の ID を指定します。 詳細な手順については、「 [外部 ID プロバイダーを信頼するようにアプリを構成する」を](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust)参照してください。

アプリの登録ではなく、ユーザー割り当てマネージド ID で資格情報を構成するには、次のコマンドを使用します。 マネージド ID の所有者ロールまたは共同作成者ロールが必要です。 詳細な手順については、「 [外部 ID プロバイダーを信頼するようにユーザー割り当てマネージド ID を構成する」を](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust-user-assigned-managed-identity)参照してください。

```azurecli
az identity federated-credential create \
    --name AccessFromGoogle \
    --identity-name <your-identity-name> \
    --resource-group <your-resource-group> \
    --issuer https://accounts.google.com \
    --subject <service-account-unique-id> \
    --audience api://AzureADTokenExchange
```

ストレージ アカウントでのロールの割り当てなど、ワークロードが呼び出すAzure リソースへのアクセス権をアプリまたはマネージド ID に付与します。

### パート 3: Microsoft Entra アクセス トークンの Google トークンをExchangeする

このパートでは、ワークロードはサービス アカウントの Google 発行 ID トークンを取得し、Azure リソースの呼び出しに使用するMicrosoft Entra アクセス トークンと交換します。

アプリ エンジンやコンピューティング エンジンなどの Google クラウド サービスは、Google メタデータ サーバーからサービス アカウントの ID トークンを要求します。 Google が署名キーを管理するため、ワークロードに保存されたキーは必要ありません。

1. メタデータ サーバーに Google ID トークンを要求します。 要求の対象ユーザーは、フェデレーション ID 資格情報 ( `api://AzureADTokenExchange`) で構成した対象ユーザーと一致する必要があります。 次の Node.js スニペットはトークンを要求し、文字列として返します。 概念はどの言語でも同じです。

    ```javascript
    async function getGoogleIdToken() {
      const endpoint =
        "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/identity?audience=api://AzureADTokenExchange";
      const headers = { "Metadata-Flavor": "Google" };
      const response = await fetch(endpoint, { method: "GET", headers });
      return response.text();
    }
    ```
2. Azure Identity SDK の`ClientAssertionCredential`を使用して、Microsoft Entra アクセス トークンの Google ID トークンをExchangeします。 `ClientAssertionCredential` は、フェデレーション アサーション (この場合は Google ID トークン) を返すコールバックを受け取ります。 Microsoft Entraテナント ID を`tenantId`として指定し、アプリ登録のアプリケーション (クライアント) ID を`clientId`として指定します。

    ```javascript
    import { ClientAssertionCredential } from "@azure/identity";
    
    const credential = new ClientAssertionCredential(tenantId, clientId, getGoogleIdToken);
    ```
3. 任意のAzure SDK クライアントで資格情報を使用します。 たとえば、Azure Blob Storageを呼び出すには、次のようにします。

    ```javascript
    const { BlobServiceClient } = require("@azure/storage-blob");
    
    const blobClient = new BlobServiceClient(blobUrl, credential);
    ```

クライアントがトークンを必要とする場合は、コールバックを呼び出して新しい Google ID トークンをフェッチし、アクセス トークンのMicrosoft ID プラットフォームと Google トークンを交換し、結果のアクセス トークンをキャッシュします。 `ClientAssertionCredential`はコールバックを介してフェデレーション アサーションを提供するため、ワークロードはシークレットを格納しません。

`ClientAssertionCredential`は、.NET、Java、JavaScript、Python、Go など、Azure ID SDK 全体で使用できます。 MSAL ライブラリは、トークン交換を低レベルで制御する必要がある場合にも、クライアント アサーションをサポートします。

Google Cloud ワークロードは、保存されたシークレットなしで保護されたリソースMicrosoft Entraアクセスできるようになりました。

### リソースをクリーンアップする

このチュートリアルで作成したリソースが不要になった場合は、継続的な料金が発生しないように、リソースを削除します。

- アプリの登録からフェデレーション ID 資格情報を削除します。

    ```azurecli
    az ad app federated-credential delete \
        --id <your-app-id> \
        --federated-credential-id AccessFromGoogle
    ```
- このチュートリアル用に専用の Google Cloud サービス アカウントを作成した場合は、Google Cloud コンソールの **[IAM] > [管理者**&gt;**サービス アカウント**] で削除します。
- 追加したロールの割り当てを削除して、アプリまたはマネージド ID にAzureリソースへのアクセス権を付与します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/workload-id/workload-identity-federation-spiffe-spire"} -->
## SPIFFE/SPIRE ワークロード ID のフェデレーション - Microsoft Entra Workload ID

- Source: https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-spiffe-spire
- Service: entra-workload-id
- Article date: 2026-08-12
- Summary: SPIFFE/SPIRE ワークロードが JWT-SVID をMicrosoft Entra トークンと交換し、シークレットなしでAzureリソースに到達できるように、ワークロード ID フェデレーションを構成します。

SPIFFE (Secure Production Identity Framework for Everyone) は、ソフトウェア ワークロードにプラットフォームに依存しない ID (SPIFFE ID と呼ばれる) を提供する一連のオープンソース標準です。 ワークロードは、SVID と呼ばれる有効期間の短い資格情報を提示することで、その ID を証明します。 SPIRE は、SPIFFE 標準の参照実装です。

Azure外部で実行されるワークロードは、通常、保護してローテーションする必要がある保存されたシークレットまたは証明書で認証され、置き換える前に有効期限が切れると停止する可能性があります。 ワークロード ID フェデレーションでは、その保存された資格情報が削除されます。シークレットを保持する代わりに、ワークロードは既存の SPIFFE ID を提示し、それをMicrosoft Entra トークンと交換します。

このチュートリアルでは、Kubernetes クラスターで SPIRE を設定し、サンプル ワークロードに SPIFFE ID を指定し、その ID をMicrosoft Entra IDとフェデレーションします。 信頼関係が整った後、ワークロードは SPIFFE JWT-SVID をMicrosoft Entraアクセス トークンと交換し、シークレットや証明書を格納せずに、Azure Blob StorageなどのAzure リソースを呼び出します。

このチュートリアルには、1 つの完成したシナリオに合った 4 つのシーケンシャル パーツがあります。 各パーツは、その前のパーツの出力に依存します。

このチュートリアルでは、次の操作を行います。

- kubernetes クラスターで、JWT-SVID および OIDC 検出のサポートを使用して SPIRE をデプロイします。
- サンプル ワークロードをデプロイし、SPIFFE ID を割り当てます。
- SPIFFE ID を信頼するようにMicrosoft Entra アプリケーションを構成します。
- Microsoft Entra アクセス トークンの SPIFFE JWT-SVID をExchangeし、Azure リソースにアクセスします。

次の図は、ワークロード ID フェデレーション フローを示しています。ワークロードは、外部 ID プロバイダーからトークンを取得し、アクセス トークンのMicrosoft ID プラットフォームと交換し、そのアクセス トークンを使用してAzure リソースに到達します。 このチュートリアルでは、外部 ID プロバイダーは SPIRE であり、トークンは SPIFFE JWT-SVID です。

[Image: ワークロード ID フェデレーション フローの図: ワークロードは外部トークンをMicrosoft ID プラットフォームと交換してAzureアクセスします。]

### Prerequisites

- Microsoft Entra テナントとAzure サブスクリプション。 Azure サブスクリプションをお持ちでない場合は、開始する前に [無料アカウント](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) を作成してください。
- SPIRE サーバー、SPIRE エージェント、OIDC 検出プロバイダーをホストできる Kubernetes クラスター。 クラスターは、外部 IP アドレスを介してサービスを公開する必要があります。
- OIDC 検出エンドポイント用に制御する登録済みドメイン名と、その DNS レコードを管理する機能。 このチュートリアルでは、OIDC 検出ドメインのプレースホルダー `oidc.contoso.com` を使用します。
- サンプル ワークロード イメージを保持するコンテナー レジストリ。 このチュートリアルでは、レジストリ名のプレースホルダー `<your-registry>` を使用します。
- `kubectl`、`docker`、Azure CLI (`az`) コマンド ライン ツールがインストールされ、クラスター、レジストリ、テナントに到達するように構成されています。
- フェデレーション ID 資格情報をアプリ登録またはマネージド ID に追加するアクセス許可。 フェデレーション資格情報をアプリ登録に追加するには、アカウントがアプリの所有者であるか、 [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)、 [アプリケーション開発者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)、クラウド [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator) のいずれかのロールを保持しているか、 `microsoft.directory/applications/credentials/update` アクセス許可を持っている必要があります。

このチュートリアルでは、SPIFFE 信頼ドメイン `example.org`を使用します。 `example.org` は、SPIRE の公式クイック スタート全体で使用される信頼ドメインの例です。実際のデプロイでは、それを独自の信頼ドメインに置き換えます。 次の手順 (`server-configmap-oidc.yaml`、 `agent-configmap.yaml`など) で参照される SPIRE 構成ファイルは、SPIRE 配置マニフェストから取得されます。 SPIRE サーバー、エージェント、OIDC 検出プロバイダーの構成を、現在の公式 [の SPIRE ドキュメント](https://spiffe.io/docs/latest/) と Kubernetes クイック スタートに基づいて、ノード構成証明とイメージのバージョンを最新の状態に保ちます。

### パート 1: JWT と OIDC 検出のサポートを使用して SPIRE をデプロイする

このパートでは、SPIRE サーバー、SPIRE エージェント、および OIDC 検出プロバイダーを展開します。 OIDC 検出プロバイダーは、標準の OpenID Connect 検出ドキュメントと JWKS エンドポイントを発行して、Microsoft Entra IDが SPIFFE JWT-SVID を検証できるようにします。

1. 環境に合わせて SPIRE 構成ファイルをカスタマイズします。

    - `server-configmap-oidc.yaml`: OIDC 検出ドメインの FQDN ( `oidc.contoso.com` など) とクラスター名を設定します。
    - `agent-configmap.yaml`: クラスター名を設定します。
    - `oidc-ingress.yaml`: OIDC 検出 FQDN を設定します。
    - `oidc-dp-configmap.yaml`: OIDC 検出 FQDN、連絡先メール、および `set_key_use = true`を設定します。

    Important

    SPIRE OIDC 検出プロバイダーは、`oidc-dp-configmap.yaml`で`set_key_use = true`を設定するときに、発行された署名キーに `"use": "sig"` パラメーターを追加できます。 OIDC 探索ドキュメントの JWKS の署名キーに対してこのパラメーターが必要Microsoft Entra IDので、有効にします。

    Important

    Microsoft Entra IDは、トークンが RS256 アルゴリズムで署名されている外部発行者をサポートします。 SPIRE の問題 JWT-SVIDs 既定で EC (ES256) で署名されているため、MICROSOFT IDENTITY PLATFORMがトークンを受け入れるように、サーバー CA `jwt_key_type`を RSA キーの種類に設定するなどして、RS256 署名された JWT-SVIDs を発行するように SPIRE サーバー証明機関を構成します。 詳細については、 [フェデレーション ID 資格情報の重要な考慮事項と制限](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-considerations)に関するサポートされている署名アルゴリズムと発行者のガイダンスを参照してください。
2. SPIRE サーバーをデプロイします。

    ```bash
    kubectl apply -f spire-namespace.yaml
    kubectl apply -f server-account.yaml -f spire-bundle-configmap.yaml -f server-cluster-role.yaml
    kubectl apply -f server-configmap-oidc.yaml -f server-statefulset.yaml -f server-service.yaml
    ```
3. SPIRE エージェントをデプロイします。

    ```bash
    kubectl apply -f agent-account.yaml -f agent-cluster-role.yaml
    kubectl apply -f agent-configmap.yaml -f agent-daemonset.yaml
    ```
4. SPIRE ポッドが実行されていることを確認します。 `spire-server-0` ポッドとノードごとに 1 つの`spire-agent-*` ポッドが必要です。すべてが`Running`状態です。

    ```bash
    kubectl get pods -n spire
    ```
5. SPIRE サーバーがエージェントを信頼できるように、エージェント ノード ID を登録します。 `<your-cluster-name>`をクラスター名に置き換えます。

    ```bash
    kubectl exec -n spire spire-server-0 -- /opt/spire/bin/spire-server entry create \
      -spiffeID spiffe://example.org/ns/spire/sa/spire-agent \
      -selector k8s_sat:cluster:<your-cluster-name> \
      -selector k8s_sat:agent_ns:spire \
      -selector k8s_sat:agent_sa:spire-agent -node
    ```
6. SPIRE OIDC 検出プロバイダーをデプロイします。 `set_key_use` オプションをサポートする現在のプロバイダー イメージを使用して、公開されたキーに公式[の SPIRE OIDC 検出プロバイダーのドキュメント](https://github.com/spiffe/spire/tree/main/support/oidc-discovery-provider)に従って、`"use": "sig"`が含まれるようにします。

    ```bash
    kubectl apply -f oidc-account.yaml -f oidc-dp-configmap.yaml
    kubectl apply -f oidc-ingress.yaml -f oidc-service.yaml
    kubectl apply -f oidc-deployment.yaml
    ```
7. OIDC プロバイダー ID を登録します。

    ```bash
    kubectl exec -n spire spire-server-0 -- /opt/spire/bin/spire-server entry create \
      -spiffeID spiffe://example.org/oidc-discovery \
      -parentID spiffe://example.org/ns/spire/sa/spire-agent \
      -selector k8s:ns:spire -selector k8s:sa:spire-oidc
    ```
8. OIDC 探索サービスは、外部 IP アドレスを持つ `LoadBalancer` として実行されます。 OIDC 検出ドメインの DNS `A` レコードをその外部 IP アドレスでポイントします。
9. 検出エンドポイントが解決されることを確認します。 探索ドキュメントには、 `issuer`、 `jwks_uri`、および `id_token_signing_alg_values_supported` の値が一覧表示され、JWKS には署名キーが一覧表示されます。

    - `https://oidc.contoso.com/.well-known/openid-configuration`
    - `https://oidc.contoso.com/keys`

    の JWKS 内の各キーにが含まれていることを確認します。 Microsoft Entra ID署名キーに対してこのパラメーターが必要です。

### パート 2: サンプル ワークロードをデプロイし、SPIFFE ID を割り当てる

このパートでは、サンプル ワークロードをビルドしてデプロイし、その Kubernetes 名前空間とサービス アカウントに基づいて SPIFFE ID を割り当てます。

1. サンプル ワークロード コンテナー イメージをビルドし、レジストリにプッシュします。 `<your-registry>`をレジストリ名に置き換えます。

    ```bash
    docker build -f deployment/docker/dockerfile -t spiffe-demo .
    docker tag spiffe-demo <your-registry>.azurecr.io/spiffe-demo:v1
    az acr login -n <your-registry>.azurecr.io
    docker push <your-registry>.azurecr.io/spiffe-demo:v1
    ```
2. `deployment.yaml`を編集してイメージ (`<your-registry>.azurecr.io/spiffe-demo:v1` など) を参照し、ワークロードをデプロイします。

    ```bash
    kubectl apply -f demo-namespace.yaml
    kubectl apply -f serviceaccount.yaml
    kubectl apply -f deployment.yaml
    kubectl apply -f service.yaml
    ```
3. 名前空間とサービス アカウントに基づいて、ワークロードに SPIFFE ID を割り当てます。

    ```bash
    kubectl exec -n spire spire-server-0 -- /opt/spire/bin/spire-server entry create \
      -spiffeID spiffe://example.org/ns/demo-spiffe/sa/demo-sa \
      -parentID spiffe://example.org/ns/spire/sa/spire-agent \
      -selector k8s:ns:demo-spiffe -selector k8s:sa:demo-sa
    ```

これで、ワークロードに SPIFFE ID `spiffe://example.org/ns/demo-spiffe/sa/demo-sa`。 この値は、パート 3 でフェデレーション ID 資格情報のサブジェクトとして使用し、Microsoft Entra アプリケーションを構成します。

### パート 3: SPIFFE ID を信頼するようにMicrosoft Entra アプリケーションを構成する

このパートでは、Microsoft Entra IDがワークロードの SPIFFE ID に対して発行されたトークンを信頼できるように、フェデレーション ID 資格情報を Microsoft Entra アプリ登録に追加します。 フェデレーション ID 資格情報には、次の 3 つの入力が必要です。

- **発行者**: OIDC 検出 URL ( `https://oidc.contoso.com`など)。
- **subject**: ワークロードの SPIFFE ID、 `spiffe://example.org/ns/demo-spiffe/sa/demo-sa`。
- **対象ユーザー**: `["api://AzureADTokenExchange"]`。

1. 次の内容を含む `credential.json` という名前のファイルを作成します。 発行者とサブジェクトの値を独自の値に置き換えます。

    ```json
    {
      "name": "AccessUsingSpiffe",
      "issuer": "https://oidc.contoso.com",
      "subject": "spiffe://example.org/ns/demo-spiffe/sa/demo-sa",
      "audiences": ["api://AzureADTokenExchange"],
      "description": "Federated credential for SPIFFE workload"
    }
    ```
2. フェデレーション ID 資格情報をアプリの登録に追加します。 `<your-app-id>`をアプリのオブジェクト ID に置き換えます。

    ```azurecli
    az ad app federated-credential create --id <your-app-id> --parameters credential.json
    ```

また、**その他の発行者**シナリオを選択し、OIDC 検出 URL を発行者として指定し、SPIFFE ID をサブジェクトとして指定することで、Microsoft Entra 管理センターにフェデレーション資格情報を追加することもできます。 詳細な手順については、「 [外部 ID プロバイダーを信頼するようにアプリを構成する」を](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust)参照してください。 アプリの登録ではなく、ユーザー割り当てマネージド ID の資格情報を構成するには、「 [外部 ID プロバイダーを信頼するようにユーザー割り当てマネージド ID を構成する」を](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust-user-assigned-managed-identity)参照してください。

ストレージ アカウントでのロールの割り当てなど、ワークロードが呼び出すAzure リソースへのアクセス権をアプリまたはマネージド ID に付与します。

### パート 4: Microsoft Entra アクセス トークンの JWT-SVID をExchangeする

このパートでは、ワークロードが SPIFFE JWT-SVID をフェッチし、Microsoft Entra アクセス トークンと交換します。これは、Azure リソースの呼び出しに使用されます。

SPIFFE は、ワークロードがローカル SPIRE エージェントから SSD をフェッチするために使用するワークロード API を定義します。 Microsoft Entra IDを識別するために、ワークロードは対象ユーザーの`api://AzureADTokenExchange`で JWT-SVID をフェッチします。 この対象ユーザーは、パート 3 の Microsoft Entra アプリ登録で構成したフェデレーション ID 資格情報の対象ユーザーと一致する必要があります。

1. SPIFFE ワークロード API から JWT-SVID をフェッチします。 次の例示スニペットは、 `api://AzureADTokenExchange` 対象ユーザーの JWT-SVID を要求し、SVID 文字列を返します。 この概念は、SPIFFE ワークロード API クライアントを持つすべての言語で同じです。

    ```javascript
    async function getSpiffeJwt() {
      const svid = await workloadApiClient.fetchJwtSvid({
        audience: ["api://AzureADTokenExchange"],
      });
      return svid.token;
    }
    ```
2. Azure Identity SDK の`ClientAssertionCredential`を使用して、Microsoft Entra トークンの JWT-SVID をExchangeします。 `ClientAssertionCredential` は、フェデレーション アサーション (この場合は JWT-SVID) を返すコールバックを受け取ります。

    ```javascript
    import { ClientAssertionCredential } from "@azure/identity";
    
    const credential = new ClientAssertionCredential(tenantId, clientId, getSpiffeJwt);
    ```
3. 任意のAzure SDK クライアントで資格情報を使用します。 たとえば、Azure Blob Storageを呼び出すには、次のようにします。

    ```javascript
    const { BlobServiceClient } = require("@azure/storage-blob");
    
    const blobClient = new BlobServiceClient(blobUrl, credential);
    ```

クライアントがトークンを必要とする場合は、コールバックを呼び出して新しい JWT-SVID をフェッチし、JWT-SVID をMicrosoft ID プラットフォームとアクセス トークンと交換し、結果のアクセス トークンをキャッシュします。 `ClientAssertionCredential`はコールバックを介してフェデレーション アサーションを提供するため、ワークロードはシークレットを格納しません。

`ClientAssertionCredential`は、.NET、Java、JavaScript、Python、Go など、Azure ID SDK 全体で使用できます。 MSAL ライブラリは、トークン交換を低レベルで制御する必要がある場合にも、クライアント アサーションをサポートします。

SPIFFE/SPIRE ワークロードは、シークレットが格納されていないMicrosoft Entra保護されたリソースにアクセスできるようになりました。

### リソースをクリーンアップする

このチュートリアルで作成したリソースが不要になった場合は、継続的な料金が発生しないように、リソースを削除します。

- クラスターから SPIRE ワークロードとデモ ワークロードを削除します。

    ```bash
    kubectl delete namespace demo-spiffe
    kubectl delete namespace spire
    ```
- OIDC 検出ドメイン用に作成した DNS `A` レコードを削除します。
- レジストリからコンテナー イメージを削除し、このチュートリアルでのみ作成した場合はクラスターを削除します。
- アプリの登録からフェデレーション ID 資格情報を削除します。

    ```azurecli
    az ad app federated-credential delete --id <your-app-id> --federated-credential-id AccessUsingSpiffe
    ```
<!-- /MSL-PAGE -->
