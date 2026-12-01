# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 22)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 97

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/token-cache-serialization"} -->
## トークン キャッシュのシリアル化 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization
- Service: msal / msal-dotnet
- Article date: 2024-05-20
- Summary: .NET (MSAL.NET) のMicrosoft Authentication Libraryを使用したトークン キャッシュのシリアル化とカスタム シリアル化について説明します。

Microsoft Authentication Library (MSAL) は[、トークンを取得](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-acquire-cache-tokens)した後、そのトークンをキャッシュします。 パブリック クライアント アプリケーション (デスクトップ アプリとモバイル アプリ) は、別の方法でトークンを取得する前に、キャッシュからトークンを取得しようとする必要があります。 機密クライアント アプリケーションの取得方法は、キャッシュ自体を管理します。 この記事では、MSAL.NET でのトークン キャッシュの既定のシリアル化とカスタムシリアル化について説明します。

### まとめ

推奨事項は次のとおりです。

- モバイル アプリを作成する場合、キャッシュは MSAL によって既に事前に構成されています。
- デスクトップ アプリケーションを記述するときは、 [デスクトップ アプリ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization?tabs=desktop)で説明されているようにクロスプラットフォーム トークン キャッシュを使用します。
- 新しい機密クライアント アプリケーション ([Web アプリ](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-web-app-call-api-overview)、[Web API](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-web-api-call-api-overview)、または [サービス間またはデーモン アプリ](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-daemon-overview)) を作成するときは、高水準 API として [Microsoft.Identity.Web](https://learn.microsoft.com/ja-jp/entra/msidweb/) を使用します。 ASP.NET Core、ASP.NET クラシックとの統合を提供し、スタンドアロンでも動作します。
- MSAL.NET を直接利用する既存の機密クライアント アプリケーションは、引き続きこれを行うことができます。
- [Web アプリ](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-web-app-call-api-overview)と [Web API では](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-web-api-call-api-overview)、制約付きメモリ キャッシュと組み合わせて[分散トークン キャッシュ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization?tabs=aspnet#distributed-caches) (Redis、SQL Server、Azure Cosmos DBなど) を使用する必要があります。
- 保存時の暗号化は、必要に応じて [ASP.NET Core Data Protection](https://learn.microsoft.com/ja-jp/aspnet/core/security/data-protection/introduction) を使用して構成できます。
- [Web アプリ](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-web-app-call-api-overview) は、セッション Cookie に依存する場合もあります。ただし、Cookie サイズのため、このオプションは推奨されません。
- [サービス間アプリとデーモン アプリ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization?tabs=aspnet#distributed-caches) は、メモリ キャッシュのみに依存できます。 アプリが多数のテナントにサービスを提供している場合は、削除ポリシーを構成します。
- マネージド ID トークンはメモリ内でのみキャッシュされます。

## [Microsoft.Identity.Web を使用する機密クライアント](#tab/aspnetcore)
[Microsoft.Identity.Web.TokenCache](https://www.nuget.org/packages/Microsoft.Identity.Web.TokenCache) NuGet パッケージは、[Microsoft.Identity.Web](https://github.com/AzureAD/microsoft-identity-web) ライブラリ内でトークン キャッシュのシリアル化を提供します。 ライブラリは、ASP.NET Coreと ASP.NET Classic の両方との統合を提供し、その抽象化を使用して他の Web アプリまたは API フレームワークを駆動できます。

Note

次の例は、ASP.NET Core用です。 ASP.NET の場合、コードは同様です。参照実装については、[`ms-identity-aspnet-wepapp-openidconnect` Web アプリのサンプル](https://github.com/Azure-Samples/ms-identity-aspnet-webapp-openidconnect/blob/archive/WebApp/App_Start/Startup.Auth.cs)を参照してください。

| 拡張メソッド | 説明 |
| --- | --- |
| [AddInMemoryTokenCaches](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.web.microsoftidentityappcallswebapiauthenticationbuilder.addinmemorytokencaches) | トークンの格納と取得のためにメモリ内に一時キャッシュを作成します。 メモリ内トークン キャッシュは他のキャッシュの種類よりも高速ですが、そのトークンはアプリケーションの再起動の間に保持されず、キャッシュ サイズを制御することはできません。 メモリ内キャッシュは、アプリの再起動の間にトークンを保持する必要がないアプリケーションに適しています。 サービス、デーモン、 [AcquireTokenForClient](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokenforclientparameterbuilder) (クライアント資格情報付与) を使用する他のサービスなどのコンピューター間認証シナリオに参加するアプリでメモリ内トークン キャッシュを使用します。 メモリ内トークン キャッシュは、サンプル アプリケーションやローカル アプリ開発時にも適しています。 Microsoft。Identity.Web バージョン 1.19.0 以降では、すべてのアプリケーション インスタンスでメモリ内トークン キャッシュが共有されます。 |
| [AddSessionTokenCaches](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.web.microsoftidentityappcallswebapiauthenticationbuilderextension.addsessiontokencaches) | トークン キャッシュはユーザー セッションにバインドされます。 このオプションは、ID トークンに多くの要求が含まれている場合は理想的ではありません。これは、Cookie が大きすぎるためです。 |
| `AddDistributedTokenCaches` | トークン キャッシュは、ASP.NET Core `IDistributedCache`実装に対するアダプターです。 これにより、分散メモリ キャッシュ、Redis キャッシュ、分散 NCache、またはSQL Server キャッシュのいずれかを選択できます。 `IDistributedCache`実装の詳細については、「[分散メモリ キャッシュ](https://learn.microsoft.com/ja-jp/aspnet/core/performance/caching/distributed)」を参照してください。 |

#### メモリ内トークン キャッシュ

ASP.NET Core アプリケーションの [Startup](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.aspnetcore.hosting.startupbase.configureservices) クラスの [ConfigureServices](https://learn.microsoft.com/ja-jp/aspnet/core/fundamentals/startup) メソッドでメモリ内キャッシュを使用するコードの例を次に示します。

```csharp
using Microsoft.Identity.Web;

public class Startup
{
 const string scopesToRequest = "user.read";
  
  public void ConfigureServices(IServiceCollection services)
  {
   // code before
   services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
           .AddMicrosoftIdentityWebApp(Configuration)
             .EnableTokenAcquisitionToCallDownstreamApi(new string[] { scopesToRequest })
                .AddInMemoryTokenCaches();
   // code after
  }
  // code after
}
```

`AddInMemoryTokenCaches` は、アプリ専用トークンを要求する場合に運用環境に適しています。 ユーザー トークンを使用する場合は、分散トークン キャッシュの使用を検討してください。

トークン キャッシュ構成コードは、ASP.NET Core Web アプリと Web API の間で似ています。

#### 分散トークン キャッシュ

考えられる分散キャッシュの例を次に示します。

```csharp
// or use a distributed Token Cache by adding
   services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
           .AddMicrosoftIdentityWebApp(Configuration)
             .EnableTokenAcquisitionToCallDownstreamApi(new string[] { scopesToRequest }
               .AddDistributedTokenCaches();

// Distributed token caches have a L1/L2 mechanism.
// L1 is in memory, and L2 is the distributed cache
// implementation that you will choose below.
// You can configure them to limit the memory of the 
// L1 cache, encrypt, and set eviction policies.
services.Configure<MsalDistributedTokenCacheAdapterOptions>(options => 
  {
    // Optional: Disable the L1 cache in apps that don't use session affinity
    //                 by setting DisableL1Cache to 'true'.
    options.DisableL1Cache = false;
    
    // Or limit the memory (by default, this is 500 MB)
    options.L1CacheOptions.SizeLimit = 1024 * 1024 * 1024; // 1 GB

    // You can choose if you encrypt or not encrypt the cache
    options.Encrypt = false;

    // And you can set eviction policies for the distributed
    // cache.
    options.SlidingExpiration = TimeSpan.FromHours(1);
  });

// Then, choose your implementation of distributed cache
// -----------------------------------------------------

// good for prototyping and testing, but this is NOT persisted and it is NOT distributed - do not use in production
services.AddDistributedMemoryCache();

// Or a Redis cache
// Requires the Microsoft.Extensions.Caching.StackExchangeRedis NuGet package
services.AddStackExchangeRedisCache(options =>
{
 options.Configuration = "localhost";
 options.InstanceName = "SampleInstance";
});

// You can even decide if you want to repair the connection
// with Redis and retry on Redis failures. 
services.Configure<MsalDistributedTokenCacheAdapterOptions>(options => 
{
  options.OnL2CacheFailure = (ex) =>
  {
    if (ex is StackExchange.Redis.RedisConnectionException)
    {
      // action: try to reconnect or something
      return true; //try to do the cache operation again
    }
    return false;
  };
});

// Or even a SQL Server token cache
// Requires the Microsoft.Extensions.Caching.SqlServer NuGet package
services.AddDistributedSqlServerCache(options =>
{
 options.ConnectionString = _config["DistCache_ConnectionString"];
 options.SchemaName = "dbo";
 options.TableName = "TestCache";
});

// Or an Azure Cosmos DB cache
// Requires the Microsoft.Extensions.Caching.Cosmos NuGet package
services.AddCosmosCache((CosmosCacheOptions cacheOptions) =>
{
    cacheOptions.ContainerName = Configuration["CosmosCacheContainer"];
    cacheOptions.DatabaseName = Configuration["CosmosCacheDatabase"];
    cacheOptions.ClientBuilder = new CosmosClientBuilder(Configuration["CosmosConnectionString"]);
    cacheOptions.CreateIfNotExists = true;
});
```

詳細については、以下を参照してください:

- [分散キャッシュ暗号化とその他の詳細オプション](https://github.com/AzureAD/microsoft-identity-web/wiki/L1-Cache-in-Distributed-%28L2%29-Token-Cache)
- [L2 キャッシュの削除を処理する](https://github.com/AzureAD/microsoft-identity-web/wiki/Handle-L2-cache-eviction)
- [Docker で Redis Cache を設定する](https://github.com/AzureAD/microsoft-identity-web/wiki/Set-up-a-Redis-cache-in-Docker)
- [Troubleshooting](https://github.com/AzureAD/microsoft-identity-web/wiki/Token-Cache-Troubleshooting)

分散キャッシュの使用方法は、[フェーズ 2-2 トークン キャッシュ](https://learn.microsoft.com/ja-jp/aspnet/core/tutorials/first-mvc-app/)の [ASP.NET Core Web アプリのチュートリアル](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/tree/master/2-WebApp-graph-user/2-2-TokenCache)で紹介されています。

## [MSAL.NET を使用する機密クライアント](#tab/msal)
.NET の機密クライアントでは、MSAL.NET に基づく [Microsoft.Identity.Web](https://learn.microsoft.com/ja-jp/entra/msidweb/) の使用が推奨されます。これは、より高レベルの API で複雑なシナリオ（ゲスト ユーザー、継続的アクセス評価、Proof-of-Possession トークンなど）に標準で対応できるためです。 AZURE API にアクセスする必要があるアプリケーションでは、MSAL を内部的に活用する[Azure SDK](https://azure.github.io/azure-sdk/)を使用する必要があります。

MSAL.NET を直接使用している場合は、次の資料が関連します。

#### 使用可能なキャッシュ テクノロジ

- 削除なしのメモリ キャッシュ
- 削除を含むメモリ キャッシュ
- 分散キャッシュとメモリ キャッシュの組み合わせ

##### 削除なしのメモリ キャッシュ

`.WithCacheOptions(CacheOptions.EnableSharedCacheOptions)`を使用して、多くの (100,000 を超える) テナントを対象としない`AcquireTokenForClient`サービス間アプリケーションを構築します。

Important

このオプションを使用してキャッシュのサイズを制御する方法はありません。 Web サイト、Web API、またはマルチテナント サービス間アプリを構築する場合は、 `Memory cache with eviction` セクションを参照してください。

```csharp
    // Create the confidential client application
    app= ConfidentialClientApplicationBuilder.Create(clientId)
       // Alternatively to the certificate, you can use .WithClientSecret(clientSecret)
       .WithCertificate(cert)
       .WithLegacyCacheCompatibility(false)
       .WithCacheOptions(CacheOptions.EnableSharedCacheOptions)
       .WithAuthority(authority)
       .Build();
```

`WithCacheOptions(CacheOptions.EnableSharedCacheOptions)` は、MSAL クライアント アプリケーション インスタンス間で共有される内部 MSAL トークン キャッシュを作成します。 トークン キャッシュの共有は、トークン キャッシュのシリアル化を使用するよりも高速ですが、内部メモリ内トークン キャッシュには削除ポリシーがありません。 既存のトークンは更新されますが、ユーザー、テナント、リソースごとにトークンをフェッチすると、それに応じてキャッシュが拡張されます。

#### 削除を含むメモリ キャッシュ

プロジェクトで[Microsoft.Identity.Web.TokenCache](https://www.nuget.org/packages/Microsoft.Identity.Web.TokenCache) NuGet パッケージを参照します。

次のコードは、削除を使用してメモリ内キャッシュを追加する方法を示しています。

```CSharp
using Microsoft.Identity.Web;
using Microsoft.Identity.Client;
using Microsoft.Extensions.DependencyInjection;

public static async Task<AuthenticationResult> GetTokenAsync(string clientId, X509Certificate cert, string authority, string[] scopes)
 {
     // Create the confidential client application
     app= ConfidentialClientApplicationBuilder.Create(clientId)       
       .WithCertificate(cert)
       .WithLegacyCacheCompatibility(false)
       .WithAuthority(authority)
       .Build();

     // Add a static in-memory token cache and set an eviction policy
     app.AddInMemoryTokenCache(services =>
     {
         // Configure the memory cache options
         services.Configure<MemoryCacheOptions>(options =>
         {
              options.SizeLimit = 500 * 1024 * 1024; // in bytes (500 MB)
         });
      });
  }
```

#### 分散キャッシュ

`app.AddDistributedTokenCache`を使用する場合、トークン キャッシュは.NET `IDistributedCache`実装に対するアダプターです。 そのため、SQL Server キャッシュ、Redis キャッシュ、Azure Cosmos DB キャッシュ、または [IDistributedCache](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.extensions.caching.distributed.idistributedcache?view=dotnet-plat-ext-6.0&preserve-view=true) インターフェイスを実装するその他のキャッシュのいずれかを選択できます。

テスト目的では、`services.AddDistributedMemoryCache()`のメモリ内実装である `IDistributedCache` を使用できます。

SQL Server キャッシュのコードを次に示します。

```csharp
     // SQL Server token cache
     app.AddDistributedTokenCache(services =>
     {
      services.AddDistributedSqlServerCache(options =>
      {
       
       // Requires to reference Microsoft.Extensions.Caching.SqlServer
       options.ConnectionString = @"Data Source=(localdb)\MSSQLLocalDB;Initial Catalog=TestCache;Integrated Security=True;Connect Timeout=30;Encrypt=False;TrustServerCertificate=False;ApplicationIntent=ReadWrite;MultiSubnetFailover=False";
       options.SchemaName = "dbo";
       options.TableName = "TestCache";

       // You don't want the SQL token cache to be purged before the access token has expired. Usually
       // access tokens expire after 1 hour (but this can be changed by token lifetime policies), whereas
       // the default sliding expiration for the distributed SQL database is 20 mins. 
       // Use a value above 60 mins (or the lifetime of a token in case of longer-lived tokens)
       options.DefaultSlidingExpiration = TimeSpan.FromMinutes(90);
      });
     });
```

Redis Cache のコードを次に示します。

```csharp
    // Redis token cache
    app.AddDistributedTokenCache(services =>
    {
      // Requires to reference Microsoft.Extensions.Caching.StackExchangeRedis
       services.AddStackExchangeRedisCache(options =>
       {
         options.Configuration = "localhost";
         options.InstanceName = "Redis";
       });

      // You can even decide if you want to repair the connection
      // with Redis and retry on Redis failures. 
      services.Configure<MsalDistributedTokenCacheAdapterOptions>(options => 
      {
        options.OnL2CacheFailure = (ex) =>
        {
          if (ex is StackExchange.Redis.RedisConnectionException)
          {
            // action: try to reconnect or something
            return true; //try to do the cache operation again
          }
          return false;
        };
      });
    });
```

Azure Cosmos DB キャッシュのコードを次に示します。

```csharp
      // Azure Cosmos DB token cache
      app.AddDistributedTokenCache(services =>
      {
        // Requires to reference Microsoft.Extensions.Caching.Cosmos
        services.AddCosmosCache((CosmosCacheOptions cacheOptions) =>
        {
          cacheOptions.ContainerName = Configuration["CosmosCacheContainer"];
          cacheOptions.DatabaseName = Configuration["CosmosCacheDatabase"];
          cacheOptions.ClientBuilder = new CosmosClientBuilder(Configuration["CosmosConnectionString"]);
          cacheOptions.CreateIfNotExists = true;
        });
       });
```

分散キャッシュの詳細については、以下を参照してください。

- [分散キャッシュ暗号化と高度なオプション](https://github.com/AzureAD/microsoft-identity-web/wiki/L1-Cache-in-Distributed-%28L2%29-Token-Cache)
- [L2 キャッシュの削除を処理する](https://github.com/AzureAD/microsoft-identity-web/wiki/Handle-L2-cache-eviction)
- [Docker で Redis Cache を設定する](https://github.com/AzureAD/microsoft-identity-web/wiki/Set-up-a-Redis-cache-in-Docker)
- [Troubleshooting](https://github.com/AzureAD/microsoft-identity-web/wiki/Token-Cache-Troubleshooting)

#### レガシ トークン キャッシュの無効化

MSAL には、レガシ Microsoft Authentication Library (ADAL) キャッシュとの対話を可能にするために特別に内部コードがいくつかあります。 MSAL と ADAL がサイド バイ サイドで使用されていない場合、レガシ キャッシュは使用されず、関連するレガシ コードは不要です。 MSAL [4.25.0 では](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/releases/tag/4.25.0) 、従来の ADAL キャッシュ コードを無効にし、キャッシュの使用パフォーマンスを向上させる機能が追加されました。 レガシ キャッシュを無効にする前と無効にした後のパフォーマンス比較については、[pull request 2309 GitHub](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/pull/2309)参照してください。

次のコードのように、アプリケーション ビルダーで `.WithLegacyCacheCompatibility(false)` を呼び出します。

```csharp
var app = ConfidentialClientApplicationBuilder.Create(clientId).WithClientSecret(clientSecret).WithLegacyCacheCompatibility(false).Build();
```

#### Samples

- 次のサンプルは ASP.NET Web アプリです: [OpenID Connect を使用してユーザーを Microsoft ID プラットフォームにサインインさせる](https://github.com/Azure-Samples/ms-identity-aspnet-webapp-openidconnect)。

## [デスクトップ アプリ](#tab/desktop)
デスクトップ アプリケーションでは、クロスプラットフォーム トークン キャッシュを使用することをお勧めします。 MSAL.NET は、[Microsoft.Identity.Client.Extensions.MSAL](https://www.nuget.org/packages/Microsoft.Identity.Client.Extensions.Msal) という名前の別個のライブラリで、クロスプラットフォームのトークン キャッシュを提供しています。

##### NuGet パッケージの参照設定

[Microsoft.Identity.Client.Extensions.Msal](https://www.nuget.org/packages/Microsoft.Identity.Client.Extensions.Msal/) NuGet パッケージをプロジェクトに追加します。

##### トークン キャッシュの構成

次の例は、クロスプラットフォーム トークン キャッシュを使用する方法を示しています。

```csharp
 var storageProperties =
     new StorageCreationPropertiesBuilder(Config.CacheFileName, Config.CacheDir)
     .WithLinuxKeyring(
         Config.LinuxKeyRingSchema,
         Config.LinuxKeyRingCollection,
         Config.LinuxKeyRingLabel,
         Config.LinuxKeyRingAttr1,
         Config.LinuxKeyRingAttr2)
     .WithMacKeyChain(
         Config.KeyChainServiceName,
         Config.KeyChainAccountName)
     .Build();

 IPublicClientApplication pca = PublicClientApplicationBuilder.Create(clientId)
    .WithAuthority(Config.Authority)
    .WithRedirectUri("http://localhost")  // make sure to register this redirect URI for the interactive login 
    .Build();

// This hooks up the cross-platform cache into MSAL
var cacheHelper = await MsalCacheHelper.CreateAsync(storageProperties );
cacheHelper.RegisterCache(pca.UserTokenCache);    
```

##### プレーンテキスト フォールバック モード

クロスプラットフォーム トークン キャッシュを使用すると、暗号化されていないトークンを ACL で制限されたプレーンテキスト ファイルに格納できます。 これは、保存データの暗号化が失敗する場合に役立ちます。こうした失敗は、環境要因により時折発生します。 プレーンテキスト フォールバック モードは、次のコード パターンを使用して使用できます。

```csharp
storageProperties =
    new StorageCreationPropertiesBuilder(
        Config.CacheFileName + ".plaintext",
        Config.CacheDir)
    .WithUnprotectedFile()
    .Build();

var cacheHelper = await MsalCacheHelper.CreateAsync(storageProperties).ConfigureAwait(false);
```

## [モバイル アプリ](#tab/mobile)
MSAL.NET は、既定でメモリ内トークン キャッシュを提供します。 MAUI モバイル ターゲットでは、シリアル化が既定で提供されます。

## [独自のキャッシュを書き込む](#tab/custom)
独自のトークン キャッシュ シリアライザーを記述する場合、MSAL.NET は、.NET Framework と .NET Core サブプラットフォームでカスタム トークン キャッシュのシリアル化を提供します。 キャッシュにアクセスされたときに、イベントが発火します。 アプリは、キャッシュをシリアル化または逆シリアル化するかどうかを選択できます。

ユーザーを処理する機密クライアント アプリケーション (ユーザーをサインインして Web API を呼び出す Web アプリ、ダウンストリーム Web API を呼び出す Web API) には、多くのユーザーが存在する可能性があります。 ユーザーは並行して処理されます。 セキュリティとパフォーマンス上の理由から、ユーザーごとに 1 つのキャッシュをシリアル化することをお勧めします。 シリアル化イベントは、処理されたユーザーの ID に基づいてキャッシュ キーを計算し、そのユーザーのトークン キャッシュをシリアル化または逆シリアル化します。

カスタム シリアル化はモバイル プラットフォームでは使用できないことに注意してください。 MSAL では、これらのプラットフォームのセキュリティで保護されたパフォーマンスの高いシリアル化メカニズムが既に定義されています。 ただし、.NETデスクトップ アプリケーションと .NET Core アプリケーションには、さまざまなアーキテクチャがあります。 また、MSAL は汎用シリアル化メカニズムを実装できません。

たとえば、Web サイトが Redis Cache にトークンを格納することを選択したり、デスクトップ アプリが暗号化されたファイルにトークンを格納したりする場合があります。 そのため、シリアル化はすぐには提供されません。 .NET デスクトップまたは .NET Core で永続的なトークン キャッシュを使用するには、シリアル化をカスタマイズします。

トークン キャッシュのシリアル化では、次のクラスとインターフェイスが使用されます。

- `ITokenCache` は、さまざまな形式 (MSAL 2.x および MSAL 3.x) でキャッシュをシリアル化または逆シリアル化するためのトークン キャッシュのシリアル化要求とメソッドをサブスクライブするイベントを定義します。
- `TokenCacheCallback` は、シリアル化を処理できるようにイベントに渡されるコールバックです。 これらは、 `TokenCacheNotificationArgs`型の引数を使用して呼び出されます。
- `TokenCacheNotificationArgs` は、アプリケーションの `ClientId` 値と、トークンが使用可能なユーザーへの参照のみを提供します。

[Image: トークン キャッシュのシリアル化のクラスを示す図。]

Important

MSAL.NET はトークン キャッシュを作成します。 アプリケーションの`IToken`と`UserTokenCache`のプロパティを呼び出すときに、`AppTokenCache` キャッシュを提供します。 インターフェイスを自分で実装することは想定されていません。

カスタム トークン キャッシュのシリアル化を実装する場合は、 `BeforeAccess` イベントと `AfterAccess` イベント (またはその `Async` の種類) に対応する必要があります。 `BeforeAccess` デリゲートはキャッシュの逆シリアル化を担当し、`AfterAccess`はキャッシュのシリアル化を担当します。 これらのイベントの一部は BLOB を格納または読み込みます。BLOB は、イベント引数を介して任意のストレージに渡されます。

戦略は、 [パブリック クライアント アプリケーション](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-client-applications) (デスクトップ) または [機密](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-client-applications) クライアント アプリケーション (Web アプリ、Web API、デーモン アプリ) のトークン キャッシュのシリアル化を記述するかどうかによって異なります。

#### Web アプリまたは Web API のカスタム トークン キャッシュ (機密クライアント アプリケーション)

機密クライアント アプリケーション用に独自のトークン キャッシュ シリアライザーを作成する場合は、[Microsoft.Identity.Web.MsalAbstractTokenCacheProvider](https://github.com/AzureAD/microsoft-identity-web/blob/master/src/Microsoft.Identity.Web.TokenCache/MsalAbstractTokenCacheProvider.cs) を継承し、`WriteCacheBytesAsync` メソッドと `ReadCacheBytesAsync` メソッドをオーバーライドすることをお勧めします。

トークン キャッシュ シリアライザーの例は、Microsoftで提供されています[。Identity.Web/TokenCacheProviders](https://github.com/AzureAD/microsoft-identity-web/blob/master/src/Microsoft.Identity.Web.TokenCache)。

#### デスクトップまたはモバイル アプリのカスタム トークン キャッシュ (パブリック クライアント アプリケーション)

v2.x 以降のバージョン MSAL.NET、パブリック クライアントのトークン キャッシュをシリアル化するためのオプションがいくつか用意されています。 キャッシュは、MSAL.NET 形式にのみシリアル化できます (統合形式のキャッシュは、MSAL とプラットフォーム間で共通です)。 ADAL.NET 3.x、ADAL.NET 5.x、および MSAL.NET の間でシングル サインオン状態を共有するようにトークン キャッシュのシリアル化をカスタマイズする方法については、[active-directory-dotnet-v1-to-v2](https://github.com/Azure-Samples/active-directory-dotnet-v1-to-v2) サンプルの一部で説明します。

##### 単純なトークン キャッシュのシリアル化 (MSAL のみ)

次のコードは、デスクトップ アプリケーション用のトークン キャッシュのカスタム シリアル化の単純な実装の例です。 ここでは、ユーザー トークン キャッシュは、アプリケーションと同じフォルダー内のファイルです。

アプリケーションをビルドしたら、 `TokenCacheHelper.EnableSerialization()` メソッドを呼び出し、アプリケーションの `UserTokenCache` プロパティを渡すことによってシリアル化を有効にします。

```csharp
app = PublicClientApplicationBuilder.Create(ClientId)
    .Build();
TokenCacheHelper.EnableSerialization(app.UserTokenCache);
```

`TokenCacheHelper` ヘルパー クラスは次のように定義されます。

```csharp
static class TokenCacheHelper
 {
  public static void EnableSerialization(ITokenCache tokenCache)
  {
   tokenCache.SetBeforeAccess(BeforeAccessNotification);
   tokenCache.SetAfterAccess(AfterAccessNotification);
  }

  /// <summary>
  /// Path to the token cache. Note that this could be something different, for instance, for MSIX applications:
  /// private static readonly string CacheFilePath =
  /// $"{Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData)}\{AppName}\msalcache.bin";
  /// </summary>
  public static readonly string CacheFilePath = System.Reflection.Assembly.GetExecutingAssembly().Location + ".msalcache.bin3";

  private static readonly object FileLock = new object();

  private static void BeforeAccessNotification(TokenCacheNotificationArgs args)
  {
   lock (FileLock)
   {
    args.TokenCache.DeserializeMsalV3(File.Exists(CacheFilePath)
            ? ProtectedData.Unprotect(File.ReadAllBytes(CacheFilePath),
                                      null,
                                      DataProtectionScope.CurrentUser)
            : null);
   }
  }

  private static void AfterAccessNotification(TokenCacheNotificationArgs args)
  {
   // if the access operation resulted in a cache update
   if (args.HasStateChanged)
   {
    lock (FileLock)
    {
     // reflect changes in the persistent store
     File.WriteAllBytes(CacheFilePath,
                         ProtectedData.Protect(args.TokenCache.SerializeMsalV3(),
                                                 null,
                                                 DataProtectionScope.CurrentUser)
                         );
    }
   }
  }
 }
```

パブリック クライアント アプリケーション向けの、製品品質のファイル ベースのトークン キャッシュ シリアライザーは、[Microsoft.Identity.Client.Extensions.Msal](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/tree/main/src/client/Microsoft.Identity.Client.Extensions.Msal) オープンソース ライブラリで利用できます（Windows、Mac、Linux で実行されるデスクトップ アプリケーション用）。 これは、次の NuGet パッケージからアプリケーションに含めることができます: [Microsoft。Identity.Client.Extensions.Msal](https://www.nuget.org/packages/Microsoft.Identity.Client.Extensions.Msal/)。

---

### キャッシュ ヒット率とキャッシュ パフォーマンスを監視する

MSAL は、 [AuthenticationResult.AuthenticationResultMetadata](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.authenticationresultmetadata) オブジェクトの一部として重要なメトリックを公開します。 これらのメトリックをログに記録して、アプリケーションの正常性を評価できます。

| Metric | Meaning | アラームをトリガーするタイミング |
| --- | --- | --- |
| `DurationTotalInMs` | ネットワーク呼び出しとキャッシュを含む、MSAL で費やされた合計時間。 | 全体的な待機時間が長い場合のアラーム (&gt; 1 秒)。 値はトークン ソースによって異なります。 キャッシュから: 1 つのキャッシュ アクセス。 Microsoft Entra IDから: 2 つのキャッシュ アクセスと 1 つの HTTP 呼び出し。 最初の呼び出し (プロセスごと) は、1 つの余分な HTTP 呼び出しのために時間がかかります。 |
| `DurationInCacheInMs` | トークン キャッシュの読み込みまたは保存に費やされた時間。これはアプリ開発者によってカスタマイズされます (たとえば、Redis に保存)。 | スパイク時のアラーム。 |
| `DurationInHttpInMs` | Microsoft Entra IDへの HTTP 呼び出しの作成に費やされた時間。 | スパイク時のアラーム。 |
| `TokenSource` | トークンのソース。 トークンはキャッシュからはるかに高速に取得されます (たとえば、約 100 ミリ秒と約 700 ミリ秒)。 キャッシュ ヒット率を監視およびアラームするために使用できます。 | `DurationTotalInMs` で使用します。 |
| `CacheRefreshReason` | ID プロバイダーからアクセストークンを取得する理由。 | `TokenSource` で使用します。 |

### サイズの近似値

トークン キャッシュを使用する場合は、キャッシュの潜在的なサイズ (特に高可用性および分散アプリケーションの場合) を考慮することが重要です。 ユーザーがログインすると、サイズが約 7 KB の各ユーザーのキャッシュ エントリが表示されます。 複数のダウンストリーム API を呼び出す場合、サイズは大きくなります。 サービス間認証の場合、各テナントとダウンストリーム API のキャッシュ エントリが約 2 KB のサイズになります。

詳細な見積もりを次に示します。

#### アプリケーション フロー (`AcquireTokenForClient`、 `AcquireTokenForManagedIdentity`)

- アクセス トークンのみがキャッシュされます。 永続化した場合、1トークンあたり約2～3KB。 *アプリ クライアント ID* \* テナント \* ダウンストリーム リソースごとに 1 つのトークンがあります。 たとえば、1000 テナントにサービスを提供し、Graph と SharePoint のトークンを必要とするマルチテナント アプリでは、3 KB \* 1000 \* 2 つまり約 6 MB が使用されます。

#### ダウンストリーム Web API を呼び出す Web サイト (`AcquireTokenByAuthCode`)

- **アクセス トークン** – 4 KB; *アプリ クライアント ID* \* ユーザー \* テナント \* ダウンストリーム リソースごとに 1 つのトークン。
- **更新トークン** – 2 KB; *クライアント アプリ ID* \* ユーザーごとに 1 つのトークン。
- **ID トークン** – 2 KB; *クライアント アプリ ID* あたり 1 トークン \* ユーザー \* そのユーザーがログインするテナントの数。

Note

この用途では、MSAL を直接使用するのではなく、[`Microsoft.Identity.Web`](https://www.nuget.org/packages/Microsoft.Identity.Web/) で提供される、より高レベルの API を使用することを強くお勧めします。 キャッシュに関する考慮事項は同じです。

#### 他の Web API を呼び出す Web API (`AcquireTokenOnBehalfOf`)

Web サイトのシナリオと同じですが、ユーザーごとにではなく、セッションごとに 1 つのノードが存在します。 既定では、MSAL はアップストリーム アサーションをハッシュすることによってセッションを識別しますが、これは変更できます。 [実行時間の長い OBO プロセス](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/on-behalf-of-flow#long-running-obo-processes)を参照してください。

Note

この目的には、MSAL を直接使用するのではなく、[`Microsoft.Identity.Web`](https://www.nuget.org/packages/Microsoft.Identity.Web/) の高レベル API を使用することを強くお勧めします。 キャッシュに関する考慮事項は同じです。

### トークン キャッシュの種類

MSAL.NET は、**ユーザー**と**アプリケーション**の 2 種類のトークン キャッシュで動作します。

この **アプリケーション** のアクセス トークンを保持するアプリケーション トークン キャッシュ。 [AcquireTokenForClient](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplication.acquiretokenforclient#microsoft-identity-client-confidentialclientapplication-acquiretokenforclient%28system-collections-generic-ienumerable%28%28system-string%29%29%29) を呼び出すときは、サイレントモードで維持および更新されます。

**ユーザー トークン キャッシュ**には、MSAL.NET がやり取りするアカウントの ID トークン、アクセス トークン、および更新トークンが保持されます。 [AcquireTokenSilent](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.clientapplicationbase.acquiretokensilent#microsoft-identity-client-clientapplicationbase-acquiretokensilent%28system-collections-generic-ienumerable%28%28system-string%29%29-microsoft-identity-client-iaccount%29) を呼び出すときに必要に応じて、サイレントモードで使用および更新されます。 これは、アプリケーション キャッシュのみを使用する [AcquireTokenForClient](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplication.acquiretokenforclient#microsoft-identity-client-confidentialclientapplication-acquiretokenforclient%28system-collections-generic-ienumerable%28%28system-string%29%29%29) を除き、各トークン取得メソッドによって更新されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/resources/handling-pii"} -->
## MSAL.NET における個人を特定できる情報の取り扱い - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/resources/handling-pii
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL が個人を特定できる情報と見なす内容について説明します。

### データの分類

Microsoftは、次の[データ分類](https://www.microsoft.com/trust-center/privacy/customer-data-definitions)を定義します。 MSAL ライブラリは、わかりやすくするために、ログ記録用の 1 つの PII (個人を特定できる情報) 有効化フラグを公開します。 この単一フラグは、データ分類ドキュメントの対象となるすべてのカテゴリを結合します。

### ログ記録の方法

MSAL.NET がログを記録する方法の詳細については、「[MSAL.NET のログ記録](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/msal-logging)」を参照してください。 具体的には、個人を特定できる情報 (PII) を含むデータをログに記録するには、[WithLogging(IIdentityLogger, Boolean)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.baseabstractapplicationbuilder-1.withlogging#microsoft-identity-client-baseabstractapplicationbuilder-1-withlogging%28microsoft-identitymodel-abstractions-iidentitylogger-system-boolean%29)を使用するときに`enablePiiLogging` フラグを使用する必要があります。

Note

`enablePiiLogging`を使用すると、MSAL 例外メッセージに表示される PII に影響します。[これには、Web アカウント マネージャー (WAM) の使用](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam)に起因するものも含まれます。 また、UPN、名前、電子メールなど、エンド ユーザーを特定できる情報 (EUII) についても説明します。

### MSAL がログに記録しない内容

- アクセス トークン、ID トークン、更新トークン、MSAL によって生成されたクライアント アサーションを含むトークン。
- MSAL はユーザー名とパスワードフローの間にのみパスワードを与えられるので、パスワード。 MSAL は、ユーザーがブラウザーで入力したパスワードにアクセスできません。
- 承認コード。
- PKCE コード。
- トークンまたは認証コードが含まれている可能性があるため、 `/authorize` または `/token` エンドポイントからのネットワーク応答が成功しました。
- ネットワーク要求にはパスワードが含まれている可能性があるためです。
- 証明書の秘密キー。

### MSAL が PII と見なす内容

- ユーザー名。
- ログイン ヒント。
- ID トークン要求。名前、アドレス、またはその他のユーザーの詳細が含まれます。 MSAL では ID トークンのみが解析され、アクセス トークンや更新トークンは検索されません。
- ログイン ヒントが含まれている可能性があるため、承認 URI。
- オブジェクト ID (つまり、要求 `oid` )。

### MSAL が PII と見なさないもの

- テナント ID、ディレクトリ ID、ディレクトリ名 (例: `contoso.onmicrosoft.com`) など、組織またはテナント (ユーザーではない) に関連する ID。
- 権限。
- スコープとリソース名。
- クライアント (アプリケーション) ID。
- オブジェクト ID やクライアント ID などのサービス プリンシパルの詳細。
- 例外メッセージとスタック トレース (Microsoft Entra IDからのエラー コードを含む)。
- 要求と応答以外の HTTP の詳細 (HTTP 状態コードやペイロード サイズなど)。
- 相関 ID。
- OS 名、.NET プラットフォーム バージョンなどのランタイムの詳細。
- クラス名、メソッド名などの内部 API の詳細。
- アルゴリズム名 (RSA など) や OIDC 定数などの要求の詳細。
- キー ID 以外の証明書の拇印。

### 例外での PII

MSAL は、PII を含まない例外メッセージを生成します。 [MsalException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalexception)MSAL によって生成されるか、Microsoft Entra IDから渡されたインスタンスには PII が含まれていないと見なされます。

一部のフレームワーク例外には PII が含まれている場合がありますが、これはまれです (たとえば、 `PathInvalidException` にユーザー名が含まれている場合があります)。 MSAL は、PII を含む可能性があるフレームワーク例外をログに記録しないように注意します。

### 組織を特定できる情報

MSAL では、組織を特定できる情報 (OII) をログに記録できます。これは、公式のデータ分類に従って、組織を特定できる情報は PII とは見なされないためです。 OII には、テナント ID、サービス プリンシパルのオブジェクト ID、スコープ名などのデータが含まれます。 アプリケーション開発者は、このログ データの宛先を引き続き制御します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/resources/known-issues"} -->
## MSAL.NET に関する既知の問題 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/resources/known-issues
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: デバイスコンプライアンスエラー、AndroidActivityNotFound 例外、ビルドの問題など、既知の問題に関するガイドで MSAL.NET のトラブルシューティングを行います。

MSAL は、いくつかの種類の例外をスローします。 [例外](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/)を参照してください。

### Confidential Client

[高可用性](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/high-availability)に関するガイドをお読みください。

### パブリック クライアント

#### Windows 10でのデバイス コンプライアンスエラー

ユーザーは対話形式でログインできず、次の場合に "デバイスが準拠していません" というエラーが表示されます。

- テナント管理者が"デバイスを準拠としてマークする必要がある" 条件付きアクセス ポリシーを有効にしました
- アプリがパブリック クライアント フローを呼び出している (つまり、Web サイトではなくリッチ クライアント アプリ)
- アプリは、ADAL または MSAL で使用できる埋め込みブラウザー コントロールを使用しています (これは、.NET Framework アプリの既定値です)

##### 緩和策

- 推奨される方法は、 [WAM](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam) を使用することです。
- システム (既定の OS) ブラウザーを使用するように MSAL を構成することもできます。 詳細については、「[Web ブラウザーの使用 (MSAL.NET)](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-web-browsers#how-to-use-the-default-os-browser)」を参照してください。 Microsoft Edgeブラウザーと Chrome ブラウザーの両方が、デバイス ポリシーを満たすことができる。
- ADAL を使用している場合は、 [**MSAL に移行します**](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-migration)。 ADAL の軽減策はありません。

#### Android

Android では、デバイスにタブ付きのブラウザーがない場合、 `AndroidActivityNotFound` 例外がスローされます。 [MSAL.NET の使用Xamarin Android システム ブラウザーに関する考慮事項を](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-system-browser-android-considerations#known-issues)参照してください

#### iOS

[iOS に関する考慮事項Xamarin](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-xamarin-ios-considerations#known-issues-with-ios-12-and-authentication)参照してください。

#### デスクトップ

デスクトップ アプリでは、埋め込みブラウザーと組み合わせて長い Facebook ID (B2C 経由) を使用すると、 `StateMismatchError` 例外がスローされます。 詳細については、 [ドキュメントを参照](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/understanding-statemismatcherror)してください。

### ビルドの問題

動作: `Microsoft.Windows.SDK.Contracts.targets(4,5): error : Must use PackageReference` のようなエラーがスローされます

バージョン 4.23 以降では、MSAL 参照 `Microsoft.Windows.SDK.Contracts`。 NuGet でこの参照を解決できるのは、MSAL を使用するアプリケーションが、レガシ `packages.config` メカニズムではなく、`<PackageReference>`として参照している場合のみです。 これを修正する方法の詳細については、 [#2247](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues/2247) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/resources/region-discovery-troubleshooting"} -->
## リージョン検出のトラブルシューティング - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/resources/region-discovery-troubleshooting
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: Microsoft Entra IDのリージョン STS (ESTS-Regional) のトラブルシューティングを行います。 ファースト パーティ アプリのサービス間フローとオプトイン プロセスについて説明します。

Microsoft Entra IDには、リージョン STS (ESTS-Regional) のサポートが追加されています。 現在、ファースト パーティ アプリに対してのみオプトインを使用して使用できるのは、サービス間フロー (client\_credentials/ AcquireTokenForClient) のみです。

詳細については [、内部ガイダンス](https://aka.ms/msal/estsr/guidance)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/resources/semantic-versioning-api-change-management"} -->
## セマンティック バージョン管理と API 変更管理 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/resources/semantic-versioning-api-change-management
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: ライブラリ リリースのバージョン管理に関する MSAL.NET 戦略

MSAL.NET では、オープンソース プロジェクトの業界標準である[セマンティック バージョン管理](https://semver.org/)が採用されています。

セマンティック バージョン管理の仕様に従って、重大な変更 (互換性のない変更) はメジャー バージョンのバンプでのみリリースされます。 その場合は、 [リリース ノート](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/releases)でその変更を文書化します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/resources/telemetry-overview"} -->
## MSAL.NET テレメトリの概要 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/resources/telemetry-overview
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: Microsoft Entra トークン エンドポイント要求に対する MSAL.NET のテレメトリ機能について説明します。 クライアント側の状態、エラー追跡、SDK API の使用メタデータについて説明します。

MSAL.NET は、要求時のクライアント側の状態に関する基本的なテレメトリをMicrosoft Entra トークン エンドポイントに送信します。 テレメトリ データは、Microsoft Entra IDによってログに記録されます。 このテレメトリは、オープンソース SDK に追加のテレメトリ パイプライン依存関係を導入することなく、ファースト パーティとサード パーティの両方のアプリの正常性を可視化します。

MSAL.NET は、このテレメトリを収集して、より優れたサービスを提供するために、サーバー側の障害またはライブラリの回帰を事前に検出します。

基本的なライブラリ テレメトリには、次のものが含まれます。

- 要求時のクライアント側の状態。 クライアント アプリの要求プロンプト、キャッシュされたトークンがない、アクセスの期限切れなど、要求の実行の理由が表示されます。
- 失敗した前の要求のエラー。
- 要求に使用された API やパラメーターなど、SDK API の使用メタデータ。

Important

個人を特定できる情報 (PII) または組織を特定できる情報 (OII) の処理方法の詳細については、「[MSAL.NET での個人を特定できる情報の取り扱い](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/resources/handling-pii)」を参照してください。

### データ

トークン エンドポイントに対する MSAL 要求には、2 つの追加ヘッダーがあります。

- 現在の要求ヘッダー: `x-client-current-telemetry`
    - 現在の要求には、現在のパブリック API 要求に関する情報が含まれます。
- 最後の要求ヘッダー: `x-client-last-telemetry`
    - 最後の要求には、以前の要求の失敗に関する情報が含まれています。

現在の要求と最後の要求は、トークン エンドポイントの呼び出しに追加されます。

#### 現在の要求の例

現在の要求は、サーバー側の問題やライブラリの回帰を可能な限りお客様にほとんど影響を与えない状態で事前に検出するのに役立つテレメトリで使用されます。 現在の要求ヘッダー形式の例を [次に示します](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/blob/3d9cb46d824820a580b7f826a71ecd5beb8131a8/src/client/Microsoft.Identity.Client/TelemetryCore/Http/HttpTelemetryManager.cs#L108)。

#### 最後の要求の例

失敗した要求は、サーバー側の問題やライブラリの回帰を可能な限りお客様にほとんど影響を与えない状態で事前に検出するために、テレメトリで使用されます。 最後の要求ヘッダー形式の例を [次に示します](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/blob/3d9cb46d824820a580b7f826a71ecd5beb8131a8/src/client/Microsoft.Identity.Client/TelemetryCore/Http/HttpTelemetryManager.cs#L51)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/resources/troubleshooting"} -->
## MSAL.NET のトラブルシューティング - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/resources/troubleshooting
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: 包括的なガイドで MSAL.NET の問題のトラブルシューティングを行います。 Microsoftの公式サイトで、JavaScript エラー、リージョンの自動検出エラーなどを修正する方法について説明します。

WAM の使用に関する問題については、「 [Web アカウント マネージャー」を](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam)参照してください。

### 埋め込みブラウザーでの JavaScript エラー

#### 症状:

認証に使用されるウィンドウでブラウザーを起動するデスクトップ アプリケーションを使用しています。

また、次のいずれかの問題があります。

- Javascript エラーが発生し、ナビゲーションがブロックされます。
- を示すメッセージ `browser is not up-to-date or is not supported`

#### 考えられる原因

WebView1 (WebBrowser) コントロールは、Windows上の MSAL によって使用されます。 既定では、IE7 に相当する非常に古いエンジンが使用されます。これは、特に独自の ADFS サーバーまたはカスタム MFA プロバイダーを使用している場合に中断されます。

#### 長期的な修正

WIN 10 以降と Win Server 2019 以降で使用できる [WAM](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam) を使用してログインに移動します。

#### 対処法

上記が不可能な場合、これを処理する別の方法は、埋め込みブラウザーに新しいバージョンの IE を強制的に適用することです。 レジストリ プロパティがあり、内部ブラウザーで IE11 エミュレーションを有効にします。

これは `ssms.exe`用ですが、アプリに置き換えることができます。

```powershell
New-ItemProperty -path 'HKLM:\SOFTWARE\Microsoft\Internet Explorer\Main\FeatureControl\FEATURE_BROWSER_EMULATION' -name 'Ssms.exe' -value '11000' -PropertyType 'DWord'
```

あなたは同様に追加された Powershell.exe/Powershell\_ISE.exe のためにそれをしなければならないかもしれません

### リージョンの自動検出エラー

#### 症状:

リージョン エンドポイントではなく、グローバル ESTS エンドポイントにヒットします。

#### 考えられる原因

1. アプリがデプロイされるAzure環境は、リージョンの検出をサポートしていません (たとえば、IMDS サービスが使用できない、REGION\_NAME変数Azureチームによって設定されていません)。
2. IMDS 呼び出しはタイムアウトまたは失敗します。 現在、応答を最大 2 秒間待機するように設定されています。

#### 問題をデバッグする方法

自動検出は、トークンを取得する最初の呼び出しの前に 1 回だけ発生します。 パフォーマンス上の理由から、結果はメモリに格納され、自動検出は再試行されません。 そのため、自動検出が失敗する理由を理解するには、アプリケーションの起動時にログをキャプチャする必要があります。

1. ヒットしたエンドポイントを理解するには、 `AuthenticationResult.AuthenticationResultMetadata.TokenEndpoint` と `AuthenticationResult.AuthenticationResultMetadata.RegionDetails`を監視します。 リージョン化されたエンドポイントは、 `<region>.login.microsoft.com/<tenant>/oauth2/v2.0/token`形式です。
2. MSAL に詳細ログを追加します。 ログの詳細については、 [ドキュメントを参照してください](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/msal-logging)。 パフォーマンスに影響を与えるので、運用環境で長時間詳細ログを実行しないでください。
3. サービスを再起動します。

サービスを再起動し、ログをキャプチャします。 `AuthenticationResult.AuthenticationResultMetadata.RegionDetails`を調べて、自動検出に失敗したかどうかを確認します。 MSAL チームにログを送信します。

### GetAccountAsync はクラウド シナリオでアカウントを返しません

#### 症状:

- `AcquireTokenX().WithAuthority()`を使用してソブリン クラウドのトークンを取得するアプリケーションを構築しています。
- 特定のアカウント ID のアカウントを取得しようとすると、アプリケーションのメソッド `GetAccountAsync` は null を返します。

#### ソリューション

アプリケーションをビルドするときは、テナントがまだわからない場合でも、トークンを取得する機関と同じクラウドの機関を必ず使用してください。

#### 説明

`ConfidentialClientApplicaiton` オブジェクトを作成するときに、権限を指定しない場合、既定では `https://login.microsoftonline.com/common` になります。 その後、要求レベルでこれをオーバーライドします。 これは、トークンを取得する場合に適しています。 問題は、 `app.GetAccountsAsync()`を呼び出すときに、MSAL は環境 (パブリック クラウド、Fairfax など) でフィルター処理する必要がありますが、この情報がないため、既定の (パブリック クラウド) を使用するためです。 したがって、すべてのアカウントが Fairfax であるため、 `GetAccountsAsync()` は 0 個のアカウントを返します。

これを解決するには、テナントがわからない場合でも (たとえば、`common`を使用する)、`ConfidentialClientApplicationBuilder`に`WithAuthority`を追加するだけです。これは、要求レベルでオーバーライドするためです。 ただし、アプリ オブジェクトは適切なクラウドに関連付ける必要があります。

### 証明書にアクセスするときに Null ポインター例外がスローされる

#### 症状:

指定された証明書を MSAL が使用しようとすると、Null ポインター例外がスローされます。

#### ソリューション

コードで、MSAL に提供される証明書インスタンスが途中で破棄されていないことを確認します。 これは、証明書インスタンスが `using` ブロック内で使用され、スコープ外になると破棄されるときに発生する可能性があります。

### `Keyset does not exist` 例外

#### 症状:

MSAL が指定された証明書を使用しようとすると、 `Keyset does not exist` 暗号化例外がスローされます。

#### ソリューション

考えられる解決策の 1 つは、指定された証明書に秘密キーがあり、それを表示するための適切なアクセス許可が実行中のアプリケーションに与えられていることを確認することです。

もう 1 つのシナリオは、アプリが App Service または Azure Function インスタンスにデプロイされ、証明書がローテーションされる場合です。 App Service の既定の動作では、キー コンテナーと共に証明書ストアから古い証明書を削除し、新しい証明書をインストールします。 アプリが古い証明書インスタンスをキャッシュしている場合は、ローテーションのために古い証明書が削除されても、コードでキャッシュが使用されている場合があります。 そのため、キャッシュされた証明書が削除されたキー コンテナーにアクセスしようとすると、"Keyset not found" エラーが発生します。

アプリ設定 `WEBSITE_RECYCLE_ON_CERT_ROTATION` を `1` に設定します。これにより、証明書のローテーション後にワーカー プロセスが確実にリサイクルされます。 上記のアプリ設定を設定しない場合、または何らかの理由で (リサイクルが可用性に影響する重いアプリでのリサイクルを最小限に抑える必要がある場合など) は、アプリ設定 `WEBSITE_DELAY_CERT_DELETION` を使用して `1`できます。 この設定を使用して、証明書を検索するときに適切な証明書を選択する必要があります (たとえば、有効期限が最新の証明書を探すなど)。

この設定が存在する場合、証明書のローテーション時に、ローテーションの前に開始されたワーカー プロセス (および古い証明書へのハンドルがある可能性があります) が終了するまで、古い証明書を保持します。 この設定では、緊急証明書のローテーション シナリオ (アプリで古い証明書が侵害される可能性があるため、できるだけ早く使用を停止する) 場合は、ワーカー プロセスのリサイクルを強制する必要があることに注意してください (これを行う最も簡単な方法は、サイト再起動 API またはポータルの再起動ボタンを使用することです)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/go"} -->
## Go のMicrosoft Authentication Library (MSAL) - Microsoft Authentication Library for Go

- Source: https://learn.microsoft.com/ja-jp/entra/msal/go
- Service: entra-id
- Article date: 2025-02-11
- Summary: Go のMicrosoft Authentication Library (MSAL) の使用の概要。

Note

Go 用Microsoft Authentication Library (MSAL) は、MSAL ライブラリ ファミリに新たに追加されています。 お客様の関心を評価し、コミュニティからフィードバックを収集するために、運用準備完了プレビューで利用できるようになりました。 ライブラリの改善に役立つすべての共同作成者 ( [ライブラリ リポジトリの投稿ガイドライン](https://github.com/AzureAD/microsoft-authentication-library-for-go/blob/main/CONTRIBUTING.md)を参照) を歓迎します。

Go のMicrosoft Authentication Library (MSAL) は[、開発者向け Microsoft ID プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-overview)の一部です。 これにより、Microsoft ID ([Azure AD](https://azure.microsoft.com/services/active-directory/) と [Microsoft アカウント](https://account.microsoft.com)) を使用してユーザーまたはアプリにサインインし、Microsoft Graphや[Microsoft ID プラットフォーム](https://graph.microsoft.io/)に登録されている独自の API などの API を呼び出すトークンを取得できます。 業界標準の OAuth2 プロトコルと OpenID Connect プロトコルを使用して構築されています。

最新のコードは、[ライブラリ GitHub リポジトリの `dev`](https://github.com/AzureAD/microsoft-authentication-library-for-go) ブランチにあります。

### Installation

#### Go の設定

Go をインストールするには、 [このリンク](https://golang.org/dl/)を参照してください。

#### MSAL Go のインストール

```bash
go get -u github.com/AzureAD/microsoft-authentication-library-for-go/
```

### 使用方法

MSAL Go を使用する前に、[アプリケーションをMicrosoft ID プラットフォームに登録する必要があります](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/quickstart-v2-register-an-app)。

#### パブリック サーフェス

ライブラリのパブリック API は、次の `apps` の下のディレクトリにあります。

- `confidential` - 機密アプリケーション API
- `public` - パブリック アプリケーション API
- `cache` - 資格情報の永続化キャッシュ ストレージを提供するために実装できるキャッシュ インターフェイス
- `managedidentity` - マネージド ID API

MSAL Go を使用してトークンを取得するには、この一般的な 3 つのステップ パターンに従います。 他のトークン取得フローには若干の違いがある可能性があります。 基本的な例を次に示します。

1. MSAL は [、パブリック クライアント アプリケーションと機密クライアント アプリケーションを分離します](https://tools.ietf.org/html/rfc6749#section-2.1)。 そのため、 `PublicClientApplication` と `ConfidentialClientApplication` のインスタンスを作成し、アプリケーションの有効期間を通じてこれを使用します。

    - パブリック クライアントの初期化:

    ```go
    publicClientApp, err := public.New("client_id", public.WithAuthority("https://login.microsoftonline.com/Enter_The_Tenant_Name_Here"))
    ```

    - 機密クライアントの初期化:

    ```go
    // Initializing the client credential
    cred, err := confidential.NewCredFromSecret("client_secret")
    if err != nil {
        return nil, fmt.Errorf("could not create a cred from a secret: %w", err)
    }
    confidentialClientApp, err := confidential.New("client_id", cred, confidential.WithAuthority("https://login.microsoftonline.com/Enter_The_Tenant_Name_Here"))
    ```

    マネージド ID アプリケーションを使用する場合は、[マネージド ID](https://learn.microsoft.com/ja-jp/entra/msal/go/advanced/managed-identity) を参照してください
2. MSAL にはメモリ内キャッシュがパッケージ化されています。 キャッシュの利用は省略可能ですが、強くお勧めします。

    ```go
    var userAccount public.Account
    accounts := publicClientApp.Accounts()
    if len(accounts) > 0 {
        // Assuming the user wanted the first account
        userAccount = accounts[0]
        // found a cached account, now see if an applicable token has been cached
        result, err := publicClientApp.AcquireTokenSilent(context.Background(), []string{"your_scope"}, public.WithSilentAccount(userAccount))
        accessToken := result.AccessToken
    }
    ```

    キャッシュに適切なトークンがない場合、またはこの手順をスキップすることを選択した場合は、トークンを取得する要求Azure AD に送信します。 トークンを取得する方法は、アプリケーションの種類とシナリオに基づいて異なります。 ここでは、プレースホルダー フローを示します。

    ```go
    result, err := publicClientApp.AcquireTokenByOneofTheActualMethods([]string{"your_scope"}, ...(other parameters depending on the function))
    if err != nil {
        log.Fatal(err)
    }
    accessToken := result.AccessToken
    ```

さまざまなシナリオのさまざまなアプリケーションの種類で MSAL Go を使用する方法に関する [開発者サンプル アプリ](https://github.com/AzureAD/microsoft-authentication-library-for-go/tree/main/apps/tests/devapps) を表示できます。

### リリース

ライブラリ リリースの完全な一覧については、ライブラリ のソース コード リポジトリの「 [リリース](https://github.com/AzureAD/microsoft-authentication-library-for-go/releases) 」セクションを参照してください。

### コミュニティのヘルプとサポート

[Stack Overflow](https://stackoverflow.com/questions/tagged/azure-ad-msal) を使用して、この SDK を含むAzure Active Directoryとその SDK のサポートについてコミュニティと連携します。 Stack Overflow について質問することを強くお勧めします。 また、既存の質問を参照して、以前に問題が発生した人がいるかどうかを確認することもできます。 質問するときは、 `azure-ad-msal` タグを使用してください。

バグが見つかるか、機能要求がある場合は、[ [問題](https://github.com/AzureAD/microsoft-authentication-library-for-go/issues) ] セクションで新しい問題を開いてください。

### フィードバックを送信

ライブラリに関するフィードバックがある場合は、GitHubに関する機能要求と[バグ レポートを](https://github.com/AzureAD/microsoft-authentication-library-for-go/issues)送信してください。

### セキュリティ ライブラリ

このライブラリは、ユーザーがサービスにサインインしてアクセスする方法を制御します。 可能であれば、アプリで最新バージョンのライブラリを使用することをお勧めします。 [セマンティック バージョン管理を](http://semver.org/)使用するため、アプリの更新に関連するリスクを制御できます。 たとえば、常に最新のマイナー バージョン番号 (x.y.x など) をダウンロードすると、最新のセキュリティと機能の強化が保証されますが、API サーフェスは変わりません。 最新バージョンとリリース ノートは、GitHubの [\[リリース\] タブで](https://github.com/AzureAD/microsoft-authentication-library-for-go/releases)いつでも確認できます。

### セキュリティ レポート

ライブラリまたはサービスに関するセキュリティの問題が見つかる場合は、できるだけ詳細に secure@microsoft.com するように報告してください。 提出物は、Microsoft 報奨金プログラムを通じて [報奨金](https://aka.ms/bugbounty) の対象となる場合があります。 GitHubの問題やその他のパブリック サイトにセキュリティの問題を投稿しないでください。 情報をお受け取り次第、お客様に連絡いたします。 [このページ](https://www.microsoft.com/msrc/technical-security-notifications)にアクセスし、セキュリティ アドバイザリ アラートをサブスクライブすることで、セキュリティ インシデントが発生した場合の通知を受け取ることをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/go/advanced/managed-identity"} -->
## MSAL GO でのマネージド ID - Microsoft Authentication Library for Go

- Source: https://learn.microsoft.com/ja-jp/entra/msal/go/advanced/managed-identity
- Service: entra-id
- Article date: 2025-02-11
- Summary: MSAL GO アプリケーションでAzureマネージド ID を使用する方法。

Note

この機能は、MSAL for Go バージョン [`1.3.1`](https://github.com/AzureAD/microsoft-authentication-library-for-go/releases/tag/v1.3.1)以降で使用できます。

開発者にとって一般的な課題は、サービス間の通信をセキュリティで保護するために使用されるシークレット、資格情報、証明書、およびキーの管理です。 Azureの[マネージド ID](https://learn.microsoft.com/ja-jp/azure/active-directory/managed-identities-azure-resources/overview) により、開発者がこれらの資格情報を手動で処理する必要がなくなります。 MSAL for Go では、次のようなAzureインフラストラクチャ内で実行されているアプリケーションで使用する場合、マネージド ID サービスを介したトークンの取得がサポートされます。

- [Azure VM](https://azure.microsoft.com/free/virtual-machines/)
- [Azure Arc](https://learn.microsoft.com/ja-jp/azure/azure-arc/overview)

完全な一覧については、[マネージド ID を使用して他のサービスにアクセスできる](https://learn.microsoft.com/ja-jp/azure/active-directory/managed-identities-azure-resources/managed-identities-status)サービスAzureを参照してください。

### どの SDK を使用するか - Azure SDK または MSAL?

MSAL ライブラリは、OAuth2 プロトコルと OIDC プロトコルに近い下位レベルの API を提供します。

MSAL for Go と [Azure SDK for Go](https://learn.microsoft.com/ja-jp/azure/developer/go/) の両方で、マネージド ID を使用してトークンを取得できます。 内部的には、Azure SDKは GO 用の MSAL を使用し、`DefaultAzureCredential`と`ManagedIdentityCredential`抽象化を介して上位レベルの API を提供します。

アプリケーションで前述の SDK のいずれかを既に使用している場合は、引き続き同じ SDK を使用します。 新しいアプリケーションを作成し、他のAzure リソースを呼び出す予定の場合は、Azure SDKを使用します。 Azure SDKでは、アプリがローカル対応 API (`DefaultAzureCredential` など) を使用できるようにすることで、マネージド ID が存在しないマシンでのテストを有効にすることで、開発者エクスペリエンスが簡単になります。 Microsoft Graphや独自の Web API などの他のダウンストリーム Web API を呼び出す必要がある場合は、MSAL の使用を検討してください。

### マネージド ID の使用方法

**システム割り当てとユーザー割り当て**の 2 種類のマネージド ID を開発者が使用できます。 違いの詳細については、 [マネージド ID の種類](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview#managed-identity-types) に関する記事を参照してください。 MSAL for Go では、両方のトークンの取得がサポートされています。 それぞれの簡単な概要は次のとおりです。

**システム割り当て** - Azureによって作成および管理され、リソースのライフサイクルに関連付けられます。 リソースが削除されると、システム割り当て ID も削除されます**ユーザー割り当て** - Azureのスタンドアロン リソースとして作成されます。 特定のリソースに関連付けされていません。 複数のリソースに割り当て、個別に管理できます。 同じ ID とアクセス許可を共有する複数のリソースが必要な場合に便利です

MSAL for Go のマネージド ID を使用する前に、開発者は、Azure CLIまたはAzure portalで使用するリソースに対して有効にする必要があります。

### Azure リソースの作成

Azure portalを使用してサンプルを手動で実行するために必要なリソースを作成したり、[Azure CLI](https://portal.azure.com/#home)または powershell Azureを使用してサンプルを実行する方法を簡単かつ簡潔に説明するために必要なリソースを作成するには、「[マネージド ID を使用した Go のAzure SDKを使用した認証](https://learn.microsoft.com/ja-jp/azure/developer/go/azure-sdk-authentication-managed-identity?tabs=azure-cli)」の手順に従います。

### 簡単スタート

マネージド ID の動作をすばやく開始して確認するには、次のいずれかのサンプルを使用できます。

>
> [マネージド ID の使用のサンプル](https://github.com/Azure-Samples/msal-managed-identity/tree/main/src/go)

### 例示

ユーザー割り当て ID とシステム割り当て ID の両方について、開発者は [`managedidentity.go`](https://github.com/AzureAD/microsoft-authentication-library-for-go/blob/c5febcbae287a26a0cfedd45f4edeaf3c41ad7dc/apps/managedidentity/managedidentity.go#L107) で `New` 関数を使用でき

#### システム割り当てのマネージド ID

システム割り当てマネージド ID の場合は、`SystemAssigned()`関数に`New`を渡します

```go
mi.New(mi.SystemAssigned())
```

[AcquireToken](https://github.com/AzureAD/microsoft-authentication-library-for-go/blob/c5febcbae287a26a0cfedd45f4edeaf3c41ad7dc/apps/managedidentity/managedidentity.go#L216) は、任意のオプションと共に、 `https://management.azure.com`などのトークンを取得するリソースをコンテキストと共に呼び出します。

```go
miClient, err := mi.New(mi.SystemAssigned())
if err != nil {
    log.Fatalf("failed to create a new managed identity client: %v", err)
    return
}

accessToken, err := miClient.AcquireToken(context.Background(), "https://vault.azure.net")
if err != nil {
    log.Fatalf("failed to acquire token: %v", err)
    return
}
```

#### ユーザー割り当て済みマネージド ID

ユーザー割り当てマネージド ID の場合、開発者は、 [`New`](https://github.com/AzureAD/microsoft-authentication-library-for-go/blob/c5febcbae287a26a0cfedd45f4edeaf3c41ad7dc/apps/managedidentity/managedidentity.go#L107)を作成するときに、クライアント ID、完全なリソース識別子、またはマネージド ID のオブジェクト ID を渡す必要があります。

システム割り当てマネージド ID と同様に、 [`AcquireToken`](https://github.com/AzureAD/microsoft-authentication-library-for-go/blob/c5febcbae287a26a0cfedd45f4edeaf3c41ad7dc/apps/managedidentity/managedidentity.go#L216) はリソースと共に呼び出され、 `https://management.azure.com`などのトークンを取得します。

```go
miClient, err := mi.New(mi.UserAssignedClientID("my-client-id"))
miClient, err := mi.New(mi.UserAssignedObjectID("my-object-id"))
miClient, err := mi.New(mi.UserAssignedResourceID("my-resource-id"))

accessToken, err := miClient.AcquireToken(context.Background(), "https://vault.azure.net")
if err != nil {
    log.Fatalf("failed to acquire token: %v", err)
    return
}
```

### Caching

既定では、MSAL for Go はメモリ内キャッシュをサポートしています。MSAL では、分散キャッシュを使用する際のセキュリティ上の問題により、マネージド ID のキャッシュ拡張機能はサポートされません。 マネージド ID に対して取得されたトークンはAzure リソースに属しているため、分散キャッシュを使用すると、キャッシュを共有する他のAzure リソースに公開される可能性があります。

### トラブルシューティングとエラー処理

MSAL のエラーは、アプリ開発者がトラブルシューティングを行い、エンド ユーザーには表示しないことを目的としています。

MSAL からのエラーを処理する方法の詳細については、[error_design.md](https://learn.microsoft.com/ja-jp/entra/msal/go/error-design) を参照してください。 返されたエラー (マネージド ID サービスから発生) には、軽減策の手順を実行するのに役立つアクション可能なコンテキストが含まれています。

#### 潜在的なエラー

マネージド ID サービスから返される可能性のあるエラーの詳細については、[エラー コードの一覧](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/go/design"} -->
## Microsoft Authentication Library for Go デザイン ガイド - Microsoft Authentication Library for Go

- Source: https://learn.microsoft.com/ja-jp/entra/msal/go/design
- Service: entra-id
- Article date: 2026-04-29
- Summary: Go のMicrosoft Authentication Libraryの設計ガイドライン。

### 一般的な構造

パブリック サーフェス

```bash
apps/ - Contains all our code
  confidential/ - The confidential application API
  public/ - The public application API
  cache/ - The cache interface that can be implemented to provide persistence cache storage of credentials
```

内部構造

```bash
apps/
  internal/
    client/ - Shared package for common calls that Public and Confidential apps share
    json/ - Our own json encoder/decoder for special needs
    shared/ - Holds types that need to be in multiple packages and can't be moved into a single one due to import cycles
    requests/ - The pacakge to communicate to services to get tokens
```

#### Go の特別な内部/ディレクトリの使用

Go では、 `internal/` という名前のディレクトリには、同じ場所にルート化された他のパッケージのみが使用する必要があるパッケージが含まれています。 これは公式の [Go ドキュメント](https://golang.org/doc/go1.4#internalpackages)で説明されています。

たとえば、パッケージ `.../a/b/c/internal/d/e/f` は、 `.../a/b/c`をルートとするディレクトリ ツリー内のコードによってのみインポートできます。 `.../a/b/g`またはその他のリポジトリ内のコードでインポートすることはできません。

この機能は、内部パッケージを使用しているものを明確にするために非常に自由に使用します。 例えば次が挙げられます。

```bash
apps/internal/base - Only can be used by packages defined at apps/
apps/internal/base/internal/storage - Only can be use by package client
```

### パブリック API

パブリック API は、 `apps/`にカプセル化されます。 `apps/` には、ユーザーに関心のある 3 つのパッケージがあります。

- `public/` - パブリック アプリケーション クライアントについて説明します。 これらは、コマンド ライン インターフェイス アプリなど、ユーザーのコンピューター上で実行されるアプリです。
- `confidential/` - 機密アプリケーション クライアントについて説明します。 これらは、サーバー上で実行されるアプリです。Web アプリ、ユーザーのトークンを取得する Web API、および自身の代わりにトークンを取得する Web API (サービス間通信)
- `cache/` - これにより、MSAL クライアントの永続キャッシュを作成するために実装する必要があるインターフェイスが提供されます。

### 内部構造

このセクションでは、 `internal/`について説明します。

#### JSON の処理

JSON は、アプリで特別に処理する必要があります。 基本は、構造体に含まれていないフィールドを受け取った場合、下位互換性と将来の互換性を確保するために、それらを削除することはできません。

これを処理するには、これを処理する独自のカスタム `json` パッケージを使用します。

#### バックエンド通信

バックエンドへの通信は、 `requests/` パッケージを介して行われます。 `oauth.Token` は、すべての通信のクライアントです。

`oauth.Token` は、 `ops/` クライアントにカプセル化された REST 呼び出しを介して通信します。

### 機能の追加

これは、MSAL に新しい機能を追加する一般的な方法です。

- `ops.REST` に REST 呼び出しを追加
- より高レベルの操作を`oauth.Token`に追加する
- `app/\<client\>` にロジックを追加し、`oauth.Token` 経由でサービスにアクセスします。

### 他のクライアントとの顕著な違い

#### 機密アプリケーションでは、1 つの大きなキャッシュなしで複数のユーザーを処理する必要があります

MSAL キャッシュの設計は、かなり単純です。 これらの設計上の決定事項と、異なる言語の複数のアプリケーションがキャッシュを共有できることは、キャッシュを簡単に変更できないことを意味します。

`confidential.Client`のキャッシュコンテンツ全体は、外部キャッシュとの間で送受信されるほぼすべてのアクションで読み取られ、書き込まれます。

スケーリングの問題を防ぐために、機密クライアントがユーザーごとに必要であることは、ユーザーには明らかではありません。

現時点では MSAL キャッシュの設計を変更できないため、ユーザーごとに `confidential.Client` を行う必要があることを明確にする必要があります。

#### x509.Certificate と CertFromPEM() 関数の使用

このパッケージの元のバージョンでは、証明書に基づいて承認を行うために拇印と秘密キーを使用しました。 しかし、拇印を取得する本当の方法はありませんでした。

拇印は OAuth 仕様で定義されており、追跡する必要がありました。 x509 証明書の DER でエンコードされた ASN1 バイトからの SHA-1 ハッシュです。

ユーザーが x509 を必要としていたため、ユーザーに `x509.Certificate` オブジェクトを提供してもらうよう移動しました。

内部向けにフィンガープリント生成機能を実装しました。 秘密キーも必要であり、取得するのは簡単ではないため、`CertFromPEM()`と秘密キーを抽出する`x509.Certificate`関数を追加しました。 暗号化された PEM がサポートされました。

Note

なお、Key Vault では項目が PKCS12 と PEM 形式で保存されます。

### Logging

エラーについては、 [エラーの設計](https://learn.microsoft.com/ja-jp/entra/msal/go/error-design)を参照してください。

このライブラリでは、個人を特定できる情報 (PII) は記録されません。 PII の定義については、「 [顧客データ定義](https://www.microsoft.com/trust-center/privacy/customer-data-definitions)」を参照してください。 MSAL Go では、Web サイトに記載されている 3 つのデータ カテゴリはログに記録されません。

ライブラリは、テナント ID、機関、クライアント ID など、組織に関連する情報のほか、要求の関連付け ID、HTTP 状態コード、その他の一般化可能なメタデータなど、ユーザーに関連付けられない情報をログに記録する場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/go/error-design"} -->
## Go 向け Microsoft Authentication Library のエラー設計 - Microsoft Authentication Library for Go

- Source: https://learn.microsoft.com/ja-jp/entra/msal/go/error-design
- Service: entra-id
- Article date: 2026-04-29
- Summary: Go のMicrosoft Authentication Libraryのエラー設計ガイドライン。

### 経歴

MSAL のエラーは、アプリ開発者がトラブルシューティングを行い、エンド ユーザーには表示しないことを目的としています。

#### MSAL エラーの目的

- ユーザーに診断を提供し、バグやクライアントの構成ミスを追跡するために使用できるチケットを提供する
- 一時的で再試行可能なエラーを検出する
- プログラムが応答できる特定のエラー (登録の必要性をユーザーに通知する) をユーザーが特定できるようにする

#### Go エラー処理と他の言語

ほとんどの最新言語では、例外ベースのエラーが使用されます。 簡単に言うと、例外は「スロー」され、上位スタック内のどこかのルーチンでキャッチされなければ、最終的にプログラムをクラッシュさせます。

Go では例外は使用されません。代わりに、複数の戻り値に依存します。そのうちの 1 つは組み込みのエラー インターフェイス型です。 何を行うかはユーザーが決める必要があります。

#### Go カスタム エラーの種類

Go でエラーを作成するには、 `errors.New()` または `fmt.Errorf()` を使用して "エラー" を作成します。

カスタム エラーは、複数の方法で作成できます。 より堅牢な方法の 1 つは、単にエラー インターフェイスを満たすことです。

```go
type MyCustomErr struct {
  Msg string
}
func (m MyCustomErr) Error() string { // This implements "error"
  return m.Msg
}
```

### クライアント側エラーの実装

クライアント側のエラーは、構成の誤りや、回復不可能な無効な引数の受け渡しを示します。 再試行はできません。

これらのエラーは、 `errors.New()` または `fmt.Errorf()`によって作成される標準的な Go エラーです。 行の下にカスタム エラーが必要な場合は、それを紹介できますが、現時点では、エラー メッセージは問題の内容を明確にする必要があります。

### サーバー側エラーの実装

サービス側エラーは、外部 RPC が HTTP エラー コードで応答するか、エラーを含むメッセージを返したときに発生します。

これらのエラーは一時的なもの (遅くしてください) または永続的 (HTTP 404) である可能性があります。 診断目標を提供するには、これらのエラーを他のエラーと区別する機能が必要です。

現在の実装には、サーバーからのエラーをキャプチャする特殊化された型が含まれています。

```go
// CallErr represents an HTTP call error. Has a Verbose() method that allows getting the
// http.Request and Response objects. Implements error.
type CallErr struct {
    Req  *http.Request
    Resp *http.Response
    Err  error
}

// Errors implements error.Error().
func (e CallErr) Error() string {
    return e.Err.Error()
}

// Verbose prints a versbose error message with the request or response.
func (e CallErr) Verbose() string {
    e.Resp.Request = nil // This brings in a bunch of TLS stuff we don't need
    e.Resp.TLS = nil     // Same
    return fmt.Sprintf("%s:\nRequest:\n%s\nResponse:\n%s", e.Err, prettyConf.Sprint(e.Req), prettyConf.Sprint(e.Resp))
}
```

ユーザーは、常に最も簡潔なエラーを受け取ります。 Go エラー パッケージを使用して、サーバー側のエラーであるかどうかを確認できます。

```go
var callErr CallErr
if errors.As(err, &callErr) {
  ...
}
```

指定したエラーから最も詳細なメッセージを取得できる `Verbose()` 関数を提供します。

```go
fmt.Println(errors.Verbose(err))
```

さらに差別化が必要な場合は、診断目標を達成するために、 `CallErr` の上に Go エラー ラッピングを使用するカスタム エラーを追加できます (一時的なエラーによる呼び出しを再試行するタイミングの検出など)。

`CallErr` は、(すべての HTTP リクエストを処理する) comm パッケージから常に送出され、次のようなものです。

```go
return nil, errors.CallErr{
    Req:  req,
    Resp: reply,
    Err:  fmt.Errorf("http call(%s)(%s) error: reply status code was %d:\n%s", req.URL.String(), req.Method, reply.StatusCode, ErrorResponse), //ErrorResponse is the json body extracted from the http response
    }
```

### 今後の決定

呼び出しを再試行する機能には、一元的な責任が必要です。 ユーザーが実行しているか、クライアントが実行しています。

ユーザーが責任を負う必要がある場合は、エラー パッケージに `CanRetry()` 関数が含まれます。この関数は、ユーザーに提供されたエラーが再試行可能かどうかをユーザーに通知します。 これは、HTTP エラー コードと、返されたエラーの種類に基づいています。 サーバーが待機する時間を返した場合は、スリープ時間も含まれます。

それ以外の場合は、内部的にこれを行い、再試行は私たちに任されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/go/packages/cache"} -->
## cache パッケージ - Microsoft Authentication Library for Go

- Source: https://learn.microsoft.com/ja-jp/entra/msal/go/packages/cache
- Service: entra-id
- Article date: 2026-04-29
- Summary: パッケージ キャッシュを使用すると、サード パーティは、分散システムまたは複数のローカル アプリケーション アクセス用にトークン データをキャッシュするための外部ストレージを実装できます。

```go
import "github.com/AzureAD/microsoft-authentication-library-for-go/apps/cache"
```

パッケージ `cache` を使用すると、サード パーティは、分散システムまたは複数のローカル アプリケーション アクセス用にトークン データをキャッシュするための外部ストレージを実装できます。

格納および抽出されたデータは、キャッシュ全体を表します。 そのため、ユーザーごとに 1 つの msal インスタンスをお勧めします。 このデータは不透明と見なされ、渡される形式で実装者に保証はありません。

### 型 ExportHints

ExportHints は、データを格納するための提案です。

```go
type ExportHints struct {
    // PartitionKey is a suggested key for partitioning the cache
    PartitionKey string
}
```

### type ExportReplace

ExportReplace は、メモリ内キャッシュ データのエクスポートと置換を行います。 nil Context をサポートしたり、渡した結果を定義したりすることはありません。 タイムアウトのないコンテキストは、実装者によって指定された既定のタイムアウトを受け取る必要があります。 再試行は、実装内で実装する必要があります。

```go
type ExportReplace interface {
    // Replace replaces the cache with what is in external storage. Implementors should honor
    // Context cancellations and return context.Canceled or context.DeadlineExceeded in those cases.
    Replace(ctx context.Context, cache Unmarshaler, hints ReplaceHints) error
    // Export writes the binary representation of the cache (cache.Marshal()) to external storage.
    // This is considered opaque. Context cancellations should be honored as in Replace.
    Export(ctx context.Context, cache Marshaler, hints ExportHints) error
}
```

### 型 Marshaler

マーシャラーは、内部キャッシュ内のデータを格納可能なバイト列にマーシャリングします。

```go
type Marshaler interface {
    Marshal() ([]byte, error)
}
```

### 型 ReplaceHints

ReplaceHints は、データの読み込みに関するヒントです。

```go
type ReplaceHints struct {
    // PartitionKey is a suggested key for partitioning the cache
    PartitionKey string
}
```

### 型 Serializer

シリアライザーは、キャッシュをバイナリまたはバイナリからキャッシュにシリアル化できます。

```go
type Serializer interface {
    Marshaler
    Unmarshaler
}
```

### 型 Unmarshaler

Unmarshaler は、ストレージ メディアから内部キャッシュにデータをアンマーシャリングし、上書きします。

```go
type Unmarshaler interface {
    Unmarshal([]byte) error
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/go/packages/confidential"} -->
## confidential Package - Microsoft Authentication Library for Go

- Source: https://learn.microsoft.com/ja-jp/entra/msal/go/packages/confidential
- Service: entra-id
- Article date: 2026-04-29
- Summary: パッケージ機密は、機密アプリケーションの認証用のクライアントを提供します。

```go
import "github.com/AzureAD/microsoft-authentication-library-for-go/apps/confidential"
```

パッケージ `confidential` は、"機密" アプリケーションの認証用のクライアントを提供します。 "機密" アプリケーションは、サーバー上で実行されるアプリとして定義されます。 アクセスが困難であると見なされ、そのためアプリケーション シークレットを保持できます。 機密クライアントは、構成時のシークレットを保持できます。

### func AutoDetectRegion

```go
func AutoDetectRegion() string
```

AutoDetectRegion は、Azureリージョン トークン サービスのリージョンを自動検出するように MSAL Go に指示します。

### func CertFromPEM

```go
func CertFromPEM(pemData []byte, password string) ([]*x509.Certificate, crypto.PrivateKey, error)
```

CertFromPEM は、[NewCredFromCert] で使用するために PEM ファイル (.pem または.key) を変換します。 ファイルには、公開証明書と秘密キーが含まれている必要があります。 PEM ブロックが暗号化されていて、パスワードが空の文字列でない場合は、パスワードを使用して PEM ブロックの暗号化を解除しようとします。 複数の証明書は、ルートからリーフに署名する TLS などのユース ケースの証明書チェーンが原因です。

### func WithChallenge

```go
func WithChallenge(challenge string) interface {
    AcquireByAuthCodeOption
    options.CallOption
}
```

WithChallengeを使用すると、のための課題を提供することができます.AcquireTokenByAuthCode() 呼び出し。

### func WithClaims

```go
func WithClaims(claims string) interface {
    AcquireByAuthCodeOption
    AcquireByCredentialOption
    AcquireOnBehalfOfOption
    AcquireSilentOption
    AuthCodeURLOption
    options.CallOption
}
```

WithClaims は、条件付きアクセス ポリシーで必要な要求など、トークンを要求する追加の要求を設定します。 AD Azureが以前の要求の要求チャレンジを返した場合は、このオプションを使用します。 引数はデコードする必要があります。 このオプションは、任意のトークン取得方法に対して有効です。

### func WithDomainHint

```go
func WithDomainHint(domain string) interface {
    AuthCodeURLOption
    options.CallOption
}
```

WithDomainHint は、IdP ドメインdomain\_hint認証 URL のクエリ パラメーターとして追加します。

### func WithLoginHint

```go
func WithLoginHint(username string) interface {
    AuthCodeURLOption
    options.CallOption
}
```

WithLoginHint は、ログイン プロンプトにユーザー名を事前に設定します。

### func WithSilentAccount

```go
func WithSilentAccount(account Account) interface {
    AcquireSilentOption
    options.CallOption
}
```

WithSilentAccount は、AcquireTokenSilent() 呼び出し中に渡されたアカウントを使用します。

### func WithTenantID

```go
func WithTenantID(tenantID string) interface {
    AcquireByAuthCodeOption
    AcquireByCredentialOption
    AcquireOnBehalfOfOption
    AcquireSilentOption
    AuthCodeURLOption
    options.CallOption
}
```

WithTenantID は、1 つの認証のテナントを指定します。 [新規] のテナント セットとは異なる場合があります。 このオプションは、任意のトークン取得方法に対して有効です。

### type Account

```go
type Account = shared.Account
```

### type AcquireByAuthCodeOption

AcquireByAuthCodeOption は AcquireTokenByAuthCode のオプションによって実装されます

```go
type AcquireByAuthCodeOption interface {
    // contains filtered or unexported methods
}
```

### 型 AcquireByCredentialOption

AcquireByCredentialOption は AcquireTokenByCredential のオプションによって実装されます

```go
type AcquireByCredentialOption interface {
    // contains filtered or unexported methods
}
```

### 型 AcquireOnBehalfOfOption

AcquireOnBehalfOfOption は AcquireTokenOnBehalfOf のオプションによって実装されます

```go
type AcquireOnBehalfOfOption interface {
    // contains filtered or unexported methods
}
```

### type AcquireSilentOption

AcquireSilentOption は AcquireTokenSilent のオプションによって実装されます

```go
type AcquireSilentOption interface {
    // contains filtered or unexported methods
}
```

### type AssertionRequestOptions

AssertionRequestOptions には、クライアント アサーション要求に必要な情報があります

```go
type AssertionRequestOptions = exported.AssertionRequestOptions
```

### type AuthCodeURLOption

AuthCodeURLOption は AuthCodeURL のオプションによって実装されます

```go
type AuthCodeURLOption interface {
    // contains filtered or unexported methods
}
```

### type AuthResult

AuthResult には、1 つのトークン取得操作の結果が含まれています。 詳細については、以下を参照してください。 https://aka.ms/msal-net-authenticationresult

```go
type AuthResult = base.AuthResult
```

### type Client

クライアントは、パッケージ ドキュメントで定義されている機密アプリケーションの認証クライアントの表現です。サービス ユーザーごとに新しいクライアントを作成する必要があります。 詳細については、 [MSAL クライアント アプリケーション](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-client-applications)に関するドキュメントを参照してください。

```go
type Client struct {
    // contains filtered or unexported fields
}
```

#### func New

```go
func New(authority, clientID string, cred Credential, options ...Option) (Client, error)
```

New は Client のコンストラクターです。 authority は、"https://login.microsoftonline.com/&lt;テナント&gt;" などのトークン機関の URL です。 クライアントが AD FS に直接接続する場合は、テナントに "adfs" を使用します。 clientID は、アプリケーションのクライアント ID ("アプリケーション ID" とも呼ばれます) です。

#### func (クライアント) アカウント

```go
func (cca Client) Account(ctx context.Context, accountID string) (Account, error)
```

Account は、指定された homeAccountID を持つトークン キャッシュ内のアカウントを取得します。

#### func (クライアント) AcquireTokenByAuthCode

```go
func (cca Client) AcquireTokenByAuthCode(ctx context.Context, code string, redirectURI string, scopes []string, opts ...AcquireByAuthCodeOption) (AuthResult, error)
```

AcquireTokenByAuthCode は、承認コードを使用して、機関からセキュリティ トークンを取得する要求です。 指定されたリダイレクト URI は、承認コードが要求されたときに使用されたものと同じ URI である必要があります。

オプション: [WithChallenge]、[WithClaims]、[WithTenantID]

#### func (クライアント) AcquireTokenByCredential

```go
func (cca Client) AcquireTokenByCredential(ctx context.Context, scopes []string, opts ...AcquireByCredentialOption) (AuthResult, error)
```

AcquireTokenByCredential は、クライアント資格情報の付与を使用して、機関からセキュリティ トークンを取得します。

オプション: [WithClaims]、[WithTenantID]

#### func (クライアント) AcquireTokenOnBehalfOf

```go
func (cca Client) AcquireTokenOnBehalfOf(ctx context.Context, userAssertion string, scopes []string, opts ...AcquireOnBehalfOfOption) (AuthResult, error)
```

AcquireTokenOnBehalfOf は、中間層アプリのアクセス トークンを使用してアプリのセキュリティ トークンを取得します。 [On Behalf Flow のドキュメントを参照してください](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-oauth2-on-behalf-of-flow)。

オプション: [WithClaims]、[WithTenantID]

#### func (クライアント) AcquireTokenSilent

```go
func (cca Client) AcquireTokenSilent(ctx context.Context, scopes []string, opts ...AcquireSilentOption) (AuthResult, error)
```

AcquireTokenSilent は、キャッシュから、または更新トークンを使用してトークンを取得します。

オプション: [WithClaims]、[WithSilentAccount]、[WithTenantID]

#### func (クライアント) AuthCodeURL

```go
func (cca Client) AuthCodeURL(ctx context.Context, clientID, redirectURI string, scopes []string, opts ...AuthCodeURLOption) (string, error)
```

AuthCodeURL は、承認コードの取得に使用される URL を作成します。 ユーザーは CreateAuthorizationCodeURLParameters を呼び出して渡す必要があります。

オプション: [WithClaims]、[WithDomainHint]、[WithLoginHint]、[WithTenantID]

#### func (クライアント) RemoveAccount

```go
func (cca Client) RemoveAccount(ctx context.Context, account Account) error
```

RemoveAccount はアカウントをサインアウトし、トークン キャッシュからアカウントを忘れる。

### type Credential

資格情報は、機密クライアント フローで使用される資格情報を表します。

```go
type Credential struct {
    // contains filtered or unexported fields
}
```

#### func NewCredFromAssertionCallback

```go
func NewCredFromAssertionCallback(callback func(context.Context, AssertionRequestOptions) (string, error)) Credential
```

NewCredFromAssertionCallback は、アプリケーションを認証するアサーションを取得するコールバックを呼び出す資格情報を作成します。 コールバックはスレッド セーフである必要があります。

#### func NewCredFromCert

```go
func NewCredFromCert(certs []*x509.Certificate, key crypto.PrivateKey) (Credential, error)
```

NewCredFromCert は、[CertFromPEM] によって返される証明書または証明書チェーンと RSA 秘密キーから資格情報を作成します。

例 (Pem)

```go
package main

import ("fmt""log""os"
"github.com/AzureAD/microsoft-authentication-library-for-go/apps/confidential"
)

func main() {b, err := os.ReadFile("key.pem")if err != nil {	log.Fatal(err)}
// This extracts our public certificates and private key from the PEM file. If it is// encrypted, the second argument must be password to decode.certs, priv, err := confidential.CertFromPEM(b, "")if err != nil {	log.Fatal(err)}
cred, err := confidential.NewCredFromCert(certs, priv)if err != nil {	log.Fatal(err)}fmt.Println(cred) // Simply here so cred is used, otherwise won't compile.
}
```

#### func NewCredFromSecret

```go
func NewCredFromSecret(secret string) (Credential, error)
```

NewCredFromSecret はシークレットから資格情報を作成します。

#### func NewCredFromTokenProvider

```go
func NewCredFromTokenProvider(provider func(context.Context, TokenProviderParameters) (TokenProviderResult, error)) Credential
```

NewCredFromTokenProvider は、アクセス トークンを提供する関数から資格情報を作成します。 この関数はコンカレンシー セーフである必要があります。 これは、Azure SDKが MSI トークンをキャッシュすることを許可することのみを目的としています。 トークン プロバイダーはすべての認証ロジックを実装する必要があるため、一般的にアプリケーションには役立ちません。

### type オプション

オプションは New() の省略可能な引数です。

```go
type Option func(o *clientOptions)
```

#### func WithAzureRegion

```go
func WithAzureRegion(val string) Option
```

WithAzureRegion では、自動検出リージョンの region(preferred) または Confidential.AutoDetectRegion() が設定されます。 [Azure サイトで定義されている](https://azure.microsoft.com/global-infrastructure/geographies/)リージョン名。 リージョン名の詳細については、 https://aka.ms/region-map を参照してください。 リージョンの値は、サービスがデプロイされているリージョンの短いリージョン名にする必要があります。 たとえば、"centralus" は米国中部リージョンの短い名前です。 すべての認証フローでリージョン トークン サービスを使用できるわけではありません。 サービス間 (クライアント資格情報フロー) トークンは、リージョン サービスから取得できます。 テナント レベルでの構成が必要です。 自動検出は、限られた数のAzure成果物 (VM、Azure関数) で動作します。 自動検出が失敗した場合は、リージョン以外のエンドポイントが使用されます。 無効なリージョン名が指定されている場合、リージョン以外のエンドポイントが使用されるか、トークン要求が失敗する可能性があります。

#### func WithCache

```go
func WithCache(accessor cache.ExportReplace) Option
```

WithCache には、認証データを外部で管理されたキャッシュに読み書きするアクセサーが用意されています。

#### func WithClientCapabilities

```go
func WithClientCapabilities(capabilities []string) Option
```

WithClientCapabilities を使用すると、"CP1" などの 1 つ以上のクライアント機能を構成できます

#### func WithHTTPClient

```go
func WithHTTPClient(httpClient ops.HTTPClient) Option
```

WithHTTPClient を使用すると、カスタム HTTP クライアントを設定できます。

#### func WithInstanceDiscovery

```go
func WithInstanceDiscovery(enabled bool) Option
```

機関の検証を無効にする場合 (プライベート クラウド のシナリオをサポートするため) に WithInstanceDiscovery を false に設定する

#### func WithX5C

```go
func WithX5C() Option
```

WithX5C では、サブジェクト名発行者認証を有効にするために x5c claim (証明書の公開キー) を STS に送信するかどうかを指定します。

### 型 TokenProviderParameters

TokenProviderParameters は、トークン プロバイダーに渡される認証パラメーターです

```go
type TokenProviderParameters = exported.TokenProviderParameters
```

### 型 TokenProviderResult

TokenProviderResult は、カスタム トークン プロバイダーによって返される認証結果です

```go
type TokenProviderResult = exported.TokenProviderResult
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/go/packages/errors"} -->
## errors パッケージ - Microsoft Authentication Library for Go

- Source: https://learn.microsoft.com/ja-jp/entra/msal/go/packages/errors
- Service: entra-id
- Article date: 2026-04-29
- Summary: Microsoft Authentication Library for Go のエラーを処理するように設計されたパッケージ。

```go
import "github.com/AzureAD/microsoft-authentication-library-for-go/apps/errors"
```

### func As

```go
func As(err error, target interface{}) bool
```

ターゲットと一致するエラー チェーン内の最初のエラーが見つかると、その場合はターゲットをそのエラー値に設定し、true を返します。 それ以外の場合は false を返します。

### func Is

```go
func Is(err, target error) bool
```

エラー チェーン内のエラーがターゲットと一致するかどうかを報告します。

### func New

```go
func New(text string) error
```

New はエラーに相当します。New()。

### func Verbose

```go
func Verbose(err error) string
```

詳細は、エラー メッセージに含まれる最も詳細なエラーを出力します。

### Type CallErr

CallErr は HTTP 呼び出しエラーを表します。 http を取得できる Verbose() メソッドがあります。要求オブジェクトと応答オブジェクト。 エラーを実装します。

```go
type CallErr struct {
    Req *http.Request
    // Resp contains response body
    Resp *http.Response
    Err  error
}
```

#### func (CallErr) エラー

```go
func (e CallErr) Error() string
```

エラーはエラーを実装します。Error().

#### func (CallErr) Verbose

```go
func (e CallErr) Verbose() string
```

Verbose は、要求または応答と共に versbose エラー メッセージを出力します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/go/packages/public"} -->
## パブリック パッケージ - Microsoft Authentication Library for Go

- Source: https://learn.microsoft.com/ja-jp/entra/msal/go/packages/public
- Service: entra-id
- Article date: 2026-04-29
- Summary: パッケージ パブリックは、パブリック アプリケーションの認証用のクライアントを提供します。

```go
import "github.com/AzureAD/microsoft-authentication-library-for-go/apps/public"
```

パッケージ `public` は、"パブリック" アプリケーションの認証用のクライアントを提供します。 "パブリック" アプリケーションは、クライアント デバイス (android、ios、windows、linux、...) で実行されるアプリとして定義されます。これらのデバイスは "信頼されていません" であり、認証が必要な Web API を介してリソースにアクセスします。

### func WithChallenge

```go
func WithChallenge(challenge string) interface {
    AcquireByAuthCodeOption
    options.CallOption
}
```

WithChallenge を使用すると、.AcquireTokenByAuthCode() 呼び出し。

### func WithClaims

```go
func WithClaims(claims string) interface {
    AcquireByAuthCodeOption
    AcquireByDeviceCodeOption
    AcquireByUsernamePasswordOption
    AcquireInteractiveOption
    AcquireSilentOption
    AuthCodeURLOption
    options.CallOption
}
```

WithClaims は、条件付きアクセス ポリシーで必要な要求など、トークンを要求する追加の要求を設定します。 AD Azureが以前の要求の要求チャレンジを返した場合は、このオプションを使用します。 引数はデコードする必要があります。 このオプションは、任意のトークン取得方法に対して有効です。

### func WithDomainHint

```go
func WithDomainHint(domain string) interface {
    AcquireInteractiveOption
    AuthCodeURLOption
    options.CallOption
}
```

WithDomainHint は、IdP ドメインdomain\_hint認証 URL のクエリ パラメーターとして追加します。

### func WithLoginHint

```go
func WithLoginHint(username string) interface {
    AcquireInteractiveOption
    AuthCodeURLOption
    options.CallOption
}
```

WithLoginHint は、ログイン プロンプトにユーザー名を事前に設定します。

### func WithRedirectURI

```go
func WithRedirectURI(redirectURI string) interface {
    AcquireInteractiveOption
    options.CallOption
}
```

WithRedirectURI は、対話型認証で使用されるローカル サーバーのポートを設定します (例: http://localhost:port. ポート以外のすべての URI コンポーネントは無視されます。

### func WithSilentAccount

```go
func WithSilentAccount(account Account) interface {
    AcquireSilentOption
    options.CallOption
}
```

WithSilentAccount は、AcquireTokenSilent() 呼び出し中に渡されたアカウントを使用します。

### func WithTenantID

```go
func WithTenantID(tenantID string) interface {
    AcquireByAuthCodeOption
    AcquireByDeviceCodeOption
    AcquireByUsernamePasswordOption
    AcquireInteractiveOption
    AcquireSilentOption
    AuthCodeURLOption
    options.CallOption
}
```

WithTenantID は、1 つの認証のテナントを指定します。 [WithAuthority] によって [新規] に設定されているテナントとは異なる場合があります。 このオプションは、任意のトークン取得方法に対して有効です。

### type Account

```go
type Account = shared.Account
```

### type AcquireByAuthCodeOption

AcquireByAuthCodeOption は AcquireTokenByAuthCode のオプションによって実装されます

```go
type AcquireByAuthCodeOption interface {
    // contains filtered or unexported methods
}
```

### type AcquireByDeviceCodeOption

AcquireByDeviceCodeOption は AcquireTokenByDeviceCode のオプションによって実装されます

```go
type AcquireByDeviceCodeOption interface {
    // contains filtered or unexported methods
}
```

### type AcquireByUsernamePasswordOption

Warning

AcquireTokenByUsernamePassword は、セキュリティ 上のリスクのため非推奨になりました。 Microsoft では、より安全な認証フローを使用することをお勧めします。 [ROPC から移行](https://aka.ms/msal-ropc-migration)する方法に関する公式ガイダンスに従ってください。

AcquireByUsernamePasswordOption は AcquireTokenByUsernamePassword のオプションによって実装されます

```go
type AcquireByUsernamePasswordOption interface {
    // contains filtered or unexported methods
}
```

### type AcquireInteractiveOption

AcquireInteractiveOption は AcquireTokenInteractive のオプションによって実装されます

```go
type AcquireInteractiveOption interface {
    // contains filtered or unexported methods
}
```

### type AcquireSilentOption

AcquireSilentOption は AcquireTokenSilent のオプションによって実装されます

```go
type AcquireSilentOption interface {
    // contains filtered or unexported methods
}
```

### type AuthCodeURLOption

AuthCodeURLOption は AuthCodeURL のオプションによって実装されます

```go
type AuthCodeURLOption interface {
    // contains filtered or unexported methods
}
```

### type AuthResult

AuthResult には、1 つのトークン取得操作の結果が含まれています。 詳細については、以下を参照してください。 https://aka.ms/msal-net-authenticationresult

```go
type AuthResult = base.AuthResult
```

### type Client

クライアントは、パッケージ ドキュメントで定義されているパブリック アプリケーションの認証クライアントの表現です。詳細については、 [MSAL クライアント アプリケーションに関するドキュメントを参照してください](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-client-applications)。

```go
type Client struct {
    // contains filtered or unexported fields
}
```

#### func New

```go
func New(clientID string, options ...Option) (Client, error)
```

New は Client のコンストラクターです。

#### func (クライアント) アカウント

```go
func (pca Client) Accounts(ctx context.Context) ([]Account, error)
```

アカウントは、トークン キャッシュ内のすべてのアカウントを取得します。 キャッシュにアカウントがない場合、返されるスライスは空です。

#### func (クライアント) AcquireTokenByAuthCode

```go
func (pca Client) AcquireTokenByAuthCode(ctx context.Context, code string, redirectURI string, scopes []string, opts ...AcquireByAuthCodeOption) (AuthResult, error)
```

AcquireTokenByAuthCode は、承認コードを使用して、機関からセキュリティ トークンを取得する要求です。 指定されたリダイレクト URI は、承認コードが要求されたときに使用されたものと同じ URI である必要があります。

オプション: [WithChallenge]、[WithClaims]、[WithTenantID]

#### func (クライアント) AcquireTokenByDeviceCode

```go
func (pca Client) AcquireTokenByDeviceCode(ctx context.Context, scopes []string, opts ...AcquireByDeviceCodeOption) (DeviceCode, error)
```

AcquireTokenByDeviceCode は、デバイス コードを取得し、そのコードを使用してトークンを取得することで、機関からセキュリティ トークンを取得します。 ユーザーは AcquireTokenDeviceCodeParameters インスタンスを作成して渡す必要があります。

オプション: [WithClaims]、[WithTenantID]

#### func (Client) AcquireTokenByUsernamePassword

Warning

この API は、セキュリティ リスクのため非推奨となりました。より安全なフローを使用してください。 移行 [ガイダンスについては、このガイド](https://aka.ms/msal-ropc-migration) に従ってください。

```go
func (pca Client) AcquireTokenByUsernamePassword(ctx context.Context, scopes []string, username, password string, opts ...AcquireByUsernamePasswordOption) (AuthResult, error)
```

AcquireTokenByUsernamePassword は、ユーザー名/パスワード認証を使用して、機関からセキュリティ トークンを取得します。 注: このフローは推奨されません。

オプション: [WithClaims]、[WithTenantID]

#### func (クライアント) AcquireTokenInteractive

```go
func (pca Client) AcquireTokenInteractive(ctx context.Context, scopes []string, opts ...AcquireInteractiveOption) (AuthResult, error)
```

AcquireTokenInteractive は、既定の Web ブラウザーを使用してアカウントを選択して、機関からセキュリティ トークンを取得します。 [対話型フローと非対話型フローに関するドキュメント](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-authentication-flows#interactive-and-non-interactive-authentication)を参照してください。

オプション: [WithDomainHint]、[WithLoginHint]、[WithRedirectURI]、[WithTenantID]

#### func (クライアント) AcquireTokenSilent

```go
func (pca Client) AcquireTokenSilent(ctx context.Context, scopes []string, opts ...AcquireSilentOption) (AuthResult, error)
```

AcquireTokenSilent は、キャッシュから、または更新トークンを使用してトークンを取得します。

オプション: [WithClaims]、[WithSilentAccount]、[WithTenantID]

#### func (クライアント) AuthCodeURL

```go
func (pca Client) AuthCodeURL(ctx context.Context, clientID, redirectURI string, scopes []string, opts ...AuthCodeURLOption) (string, error)
```

AuthCodeURL は、承認コードの取得に使用される URL を作成します。

オプション: [WithClaims]、[WithDomainHint]、[WithLoginHint]、[WithTenantID]

#### func (クライアント) RemoveAccount

```go
func (pca Client) RemoveAccount(ctx context.Context, account Account) error
```

RemoveAccount はアカウントをサインアウトし、トークン キャッシュからアカウントを忘れる。

### type DeviceCode

DeviceCode は、2 番目のデバイスで入力する必要があるデバイス コード フローの最初のステージ (コードを含む) の結果を提供し、そのコードが入力されて検証された後に AuthenticationResult を取得するメソッドを提供します。

```go
type DeviceCode struct {
    // Result holds the information about the device code (such as the code).
    Result DeviceCodeResult
    // contains filtered or unexported fields
}
```

#### func (DeviceCode) AuthenticationResult

```go
func (d DeviceCode) AuthenticationResult(ctx context.Context) (AuthResult, error)
```

AuthenticationResult は、ユーザーが 2 番目のデバイスでコードを入力すると、AuthenticationResult を取得します。 それまでは、 .AcquireTokenByDeviceCode() コンテキストが取り消されるか、トークンの有効期限が切れます。

### type DeviceCodeResult

```go
type DeviceCodeResult = accesstokens.DeviceCodeResult
```

### type オプション

オプションは、New コンストラクターの省略可能な引数です。

```go
type Option func(o *clientOptions)
```

#### func WithAuthority

```go
func WithAuthority(authority string) Option
```

WithAuthority を使用すると、カスタム権限を設定できます。 これは有効な https URL である必要があります。

#### func WithCache

```go
func WithCache(accessor cache.ExportReplace) Option
```

WithCache には、外部で管理されているキャッシュに対して認証データの読み取りと書き込みを行うアクセサーが用意されています。

#### func WithClientCapabilities

```go
func WithClientCapabilities(capabilities []string) Option
```

WithClientCapabilities を使用すると、"CP1" などの 1 つ以上のクライアント機能を構成できます

#### func WithHTTPClient

```go
func WithHTTPClient(httpClient ops.HTTPClient) Option
```

WithHTTPClient を使用すると、カスタム HTTP クライアントを設定できます。

#### func WithInstanceDiscovery

```go
func WithInstanceDiscovery(enabled bool) Option
```

機関の検証を無効にする場合 (プライベート クラウド のシナリオをサポートするため) に WithInstanceDiscovery を false に設定する
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java"} -->
## Java 用 Microsoft Authentication Library - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java
- Service: msal / msal-java
- Article date: 2025-03-27
- Summary: Java 用 Microsoft Authentication Library (通常は MSAL Javaまたは MSAL4J に短縮) を使用すると、アプリケーションをMicrosoft ID プラットフォームと統合できます。

Java 用 Microsoft Authentication Library (MSAL Java または MSAL4J) は、アプリケーションを[Microsoft ID プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-overview)と統合します。 これにより、Microsoft ID (Microsoft Entra ID、Microsoft アカウント、AZURE AD B2C アカウント) を使用してユーザーまたはアプリにサインインし、[Microsoft Graphや独自](https://graph.microsoft.io/)の API などのMICROSOFT API を呼び出すトークンを取得できます。 MSAL Javaでは、業界標準の OAuth2 プロトコルと OpenID Connect プロトコルが使用されます。

### Overview

1. [MSAL4J を使用する理由](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/why-use-msal4j)
2. **前提条件**: MSAL4J を使用する前に、[アプリケーションをMicrosoft Entra IDに登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)する必要があります。
3. MSAL4J の使用を開始するには、 [クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/client-applications)をインスタンス化して構成します。
4. MSAL4J を使用して [トークンを取得する](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/acquiring-tokens) 方法について説明します。
5. [堅牢なエンタープライズ対応アプリケーションのベスト プラクティスに](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/best-practices-enterprise)従います。
6. 一般的な問題と既知のバグについては [、FAQ](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/faq) を参照してください。

### MSAL Java シナリオ

MSAL4J は、アプリケーションが保護された API にアクセスするためのトークンを取得するために使用できます。 トークンは、デスクトップ アプリケーション、Web アプリケーション、Web API、ブラウザーのないデバイス (IoT デバイスなど) で実行されているアプリケーションなど、さまざまな **種類のアプリケーション**によって取得できます。 MSAL4J では、アプリケーションは次のように分類されます。

- **パブリック クライアント アプリケーション (デスクトップとモバイル)**。 これらの種類のアプリでは、アプリ シークレットを安全に格納できません。
- **機密クライアント アプリケーション (Web アプリ、Web API、デーモン アプリケーション)。** これらの種類のアプリは、Microsoft Entra IDに登録されたシークレットを安全に格納します。

上記のインスタンス化と構成の詳細については、「 [クライアント アプリケーション」トピックを](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/client-applications) 参照してください。

MSAL4J では、ユーザー名またはアプリケーション自体の名前 (ユーザーなし) でトークンを取得できます。 後者の場合は、機密クライアント アプリケーションを使用する必要があります。

MSAL4J は、さまざまなオペレーティング システム (Windows、Linux、macOS) で実行されているアプリケーションで使用できます。

MSAL4J でサポートされる主なシナリオ:

- [ユーザーをサインインさせる Web アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-app-sign-user-overview)
- [ユーザーにサインインし、ユーザーの名前で Web API を呼び出す Web アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-app-call-api-overview)
- [サインインしているユーザーの名前で Web API を呼び出すデスクトップ アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-overview)
- [ユーザーなしで Web API を呼び出すデスクトップ/サービス デーモン アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-overview)
- [ブラウザーのないアプリケーション、またはユーザーの名前で API を呼び出す IOT アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token?tabs=java#command-line-tool-without-web-browser)

探しているシナリオが見つかりませんか? MSAL ライブラリ全体で [サポートされているシナリオとプラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios#scenarios-and-supported-platforms-and-languages) を確認してください。

### リリース

GitHubの [MSAL Java リリースを](https://github.com/AzureAD/microsoft-authentication-library-for-java/releases)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/aad-b2c"} -->
## MSAL4J を使用してソーシャル ID を持つユーザーをサインインさせる - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/aad-b2c
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: MSAL4J を使用すると、AZURE AD B2C を使用して、ソーシャル ID を持つユーザーにサインインできます。

MSAL4J を使用して、[Azure Active Directory B2C (Azure AD B2C](https://aka.ms/aadb2c)) を使用して、ソーシャル ID でユーザーをサインインさせることができます。 Azure AD B2C は、ポリシーの概念を中心に構築[されています](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/custom-policy-overview)。 MSAL4J では、ポリシーの指定が機関の提供に変換されます。クライアント アプリケーションをインスタンス化する場合は、機関の構成でポリシーを指定する必要があります

### B2C テナントおよびポリシーに対する権限

一般に、使用する権限は `https://login.microsoftonline.com/tfp/{tenant}/{policyName}` です。ここで、次のとおりです。

- `tenant`は、Azure AD B2C テナントの名前です
- `policyName` 適用するポリシーの名前 (サインイン/サインアップの `b2c_1_susi` など)。

Note

Azure AD B2C チームの現在のガイダンスは、`b2clogin.com`を機関として使用することです。 たとえば、「 `https://{your-tenant-name}.b2clogin.com/tfp/{your-tenant-ID}/{policyname}` 」のように入力します。 詳細については、「[Azure Active Directory B2C のリダイレクト URL を b2clogin.com に設定](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/b2clogin)する」を参照してください。

### ユーザー名とパスワードのフローの制限事項

Microsoftでは、リソース所有者のパスワード資格情報 (ROPC) (ユーザー名とパスワード のフローとも呼ばれます) を使用しないことをお勧めします。 ほとんどのシナリオでは、より安全な代替手段が利用でき、推奨されます。 このフローでは、アプリケーションに非常に高い信頼が必要であり、他のフローに存在しないリスクが伴います。 このフローは、より安全なフローが実行可能ではない場合にのみ使用してください。 この許可の使用を避けたい理由の詳細については、[パスワードを過去のものにするためにMicrosoftが取り組んでいる理由を](https://news.microsoft.com/features/whats-solution-growing-problem-passwords-says-microsoft/)参照してください。

MSAL4J でユーザー名とパスワードのフローを使用している場合は、次の制限事項に注意してください。

- フローはローカル アカウントでのみ機能し、電子メールまたはユーザー名を使用して Azure AD B2C に登録します。 このフローは、B2C (Facebook、Google など) でサポートされている ID プロバイダーのいずれかにフェデレーションする場合は機能しません。
- 現時点では、MSAL から ROPC フローを実装するときに B2C から返される `id_token` はありません。 つまり、アカウント オブジェクトを作成できないため、キャッシュにはアカウントもユーザーも存在しません。 このシナリオでは、 [`acquireTokenSilently`](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.abstractclientapplicationbase#com-microsoft-aad-msal4j-abstractclientapplicationbase-acquiretokensilently%28com-microsoft-aad-msal4j-silentparameters%29) フローは機能しません。 ただし、ROPC には UI が表示されないため、ユーザー エクスペリエンスには影響しません。

### アプリケーションのインスタンス化

機密クライアント アプリケーションの場合:

```java
 ConfidentialClientApplication cca = ConfidentialClientApplication.builder(APP_ID, credential)
    .b2cAuthority(B2C_AUTHORITY)
    .build();
```

パブリック クライアント アプリケーションの場合:

```java
PublicClientApplication pca = new PublicClientApplication.Builder(APP_ID)
    .b2cAuthority(B2C_AUTHORITY)
    .build();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/authorization-code-url-builder"} -->
## 承認コード URL ビルダー - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/authorization-code-url-builder
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: Oauth2 承認コード フローを実行する場合、最初の手順は、ユーザーを認証する承認エンドポイントにユーザーを誘導し、ID プロバイダーが認証コードで応答することです。

Oauth2 承認コード フローを実行する場合、最初の手順は、ユーザーを認証する承認エンドポイントにユーザーを誘導し、ID プロバイダーが認証コードで応答することです。 その後、認証コードを使用して、MSALs [`PublicClientApplication.acquireToken(AuthorizationCodeParameters)`](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.abstractclientapplicationbase#com-microsoft-aad-msal4j-abstractclientapplicationbase-acquiretoken%28com-microsoft-aad-msal4j-authorizationcodeparameters%29) または [`ConfidentialClientApplication.acquireToken(AuthorizationCodeParameters)`](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.abstractclientapplicationbase#com-microsoft-aad-msal4j-abstractclientapplicationbase-acquiretoken%28com-microsoft-aad-msal4j-authorizationcodeparameters%29)を呼び出すことによってトークンを引き換えることができます。

### 承認 URL ビルダー

MSAL4J 1.4 の時点で、OAuth2 承認コード フローの最初の手順で使用される承認コード URL の作成に使用できるヘルパー メソッド ( [`getAuthorizationRequestUrl`](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.abstractclientapplicationbase#com-microsoft-aad-msal4j-abstractclientapplicationbase-getauthorizationrequesturl%28com-microsoft-aad-msal4j-authorizationrequesturlparameters%29)) が追加されました。

```java
PublicClientApplication publicClientApplication =
        PublicClientApplication
                .builder(CLIENT_ID)
                .authority(AUTHORITY)
                .build();

AuthorizationRequestUrlParameters parameters =
        AuthorizationRequestUrlParameters
                .builder(interactiveRequestParameters.redirectUri().toString(),
                        interactiveRequestParameters.scopes())
                .codeChallenge(verifier)
                .codeChallengeMethod("S256")
                .state(state);
                .build();

URL authorizationCodeUrl = publicClientApplication.getAuthorizationRequestUrl(parameters);
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/best-practices-enterprise"} -->
## エンタープライズのベスト プラクティス - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/best-practices-enterprise
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: 堅牢でエンタープライズ対応のアプリケーションを構築するには、MSAL Javaを使用する際に最適なパターンとプラクティスに従う必要があります。

堅牢でエンタープライズ対応のアプリケーションを構築するには、追加のガードレールをいくつか実装する必要があります。 開発者は次のことを行うことをお勧めします。

- トークンを取得する場合と、保護された Web API を呼び出すときの両方で、例外を処理します。 特に、テナント管理者が Multi Factor Authentication (MFA) を適用するように[条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview) ポリシーを設定しているMicrosoft Entra テナントでアプリケーションを実行する場合は、「[例外](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/exceptions)」で説明されている要求チャレンジを処理する必要があります。
- [ログ記録](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/msal-logging-java)を有効にして、ユーザーのプライバシーを尊重しながらアプリケーションのトラブルシューティングを行い、GDPR などのプライバシー規制に準拠し続けます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/configure-http-client"} -->
## カスタム HTTP クライアントを構成する - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/configure-http-client
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: MSAL を使用すると、きめ細かな構成をサポートするための独自の HTTP クライアントを提供できます。

MSAL を使用すると、きめ細かな構成をサポートするための独自の HTTP クライアントを提供できます。 カスタム Http クライアントを使用するには、 `IHttpClient`を実装する必要があります。 このクラスは、 `HttpClientAdapter`クラスで実装する必要があります `send`。このクラスは、MSAL によって構成された `HttpRequest` を受け取り、それを実行し、実行結果と共に `IHttpResponse` を構築します。

```java
class OkHttpClientAdapter implements IHttpClient{

    private OkHttpClient client;

    OkHttpClientAdapter(){

        // You can configure OkHttpClient 
        this.client = new OkHttpClient();  
    }

    @Override
    public IHttpResponse send(HttpRequest httpRequest) throws IOException {
        
        // Map URL, headers, and body from MSAL's HttpRequest to OkHttpClient request object  
        Request request = buildOkRequestFromMsalRequest(httpRequest);

        // Execute Http request with OkHttpClient
        Response okHttpResponse= client.newCall(request).execute();
     
        // Map status code, headers, and response body from OkHttpClient's Response object to MSAL's IHttpResponse
        return buildMsalResponseFromOkResponse(okHttpResponse);
    }
}
```

`HttpClientAdapter`を実装したら、それを使用するクライアント アプリケーションで設定できます。

```java
IHttpClient httpClient = new OkHttpClientAdapter();
PublicClientApplication pca = PublicClientApplication.builder(
        APP_ID).
        authority(AUTHORITY).
        httpClient(httpClient).
        build();
```

これで、すべての HTTP 要求が `httpClient`経由でルーティングされるようになります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/deployment-instructions-for-msal-java-samples"} -->
## MSAL Java サンプルの展開手順 - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/deployment-instructions-for-msal-java-samples
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: MSAL Javaは、多数の Web およびアプリケーション サーバーにデプロイできます。 ビルドとデプロイの正確な手順は環境と既存のセットアップによって異なりますが、一般的な Web/アプリ サーバーで MSAL Java サンプルを実行する手順を次に示します。

MSAL Javaは、多数の Web およびアプリケーション サーバーにデプロイできます。 ビルドとデプロイの正確な手順は環境と既存のセットアップによって異なりますが、一般的な Web/アプリ サーバーで MSAL Java サンプルを実行する手順を次に示します。

### Maven を使用して .war ファイルをビルドする

すべてのサンプルは Maven を使用してビルドできます。 プロジェクトの pom.xml ファイルが含まれているディレクトリに移動し (通常、サンプルを実行する場合はメイン README と同じです)、次の Maven コマンドを実行します。

`mvn clean package`

これにより、さまざまな Web/アプリ サーバーで実行できる .war ファイルが生成されます

パッケージをビルドする前に、ほとんどのサンプルの構成ファイルと README 命令で既定のリダイレクト URL として `http://localhost:8080` または `https://localhost:8443` が使用されることに注意してください。 これらのポートは、IDE から直接実行する場合は Apache Tomcat と組み込みのアプリ サーバーで機能しますが、Weblogic、JBoss、Websphere などの一部のエンタープライズ アプリ サーバーでは、異なる既定のポートが使用されます。 これらのサーバーでサンプルを実行するには、特定のファイルと、そのサンプルのAzure アプリ登録で構成を変更する必要があります。以下の手順には、これらの変更を行う場所と既定のポートが含まれます。

### Apache Tomcat での実行

(これらの手順では、Tomcat がシステムにインストールされていることを前提としています)

Tomcat でサンプルを実行するには:

1. Tomcat のインストールで、アプリケーションをホストするアドレスの `<connector>` エントリが tomcat/conf/server.xml にあることを確認します

    - 既定では、サンプルは、authentication.properties ファイルの app.homePage 値で定義されているように、 `http://localhost:8080` または `https://localhost:8443`に接続することを想定しています
2. Maven で生成した .war ファイルを Tomcat インストールの /webapps/ ディレクトリにコピーし、Tomcat サーバーを起動します
3. Tomcat が起動したら、ブラウザーを開き、手順 1 で定義した任意の URL に移動すると、アプリケーションにアクセスできるようになります。

### WebLogic での実行

(これらの手順では、WebLogic をインストールし、いくつかのサーバー ドメインを設定していることを前提としています)

WebLogic にデプロイする前に、サンプル自体で構成を変更し、パッケージを (再) ビルドする必要があります。

1. このサンプルには、クライアント ID、テナント、リダイレクト URL などを構成した `application.properties` または `authentication.properties` ファイルがある可能性があります。
2. 上記のファイルでは、webLogic の URL/ポートへの `localhost:8080` または `localhost:8443` への変更された参照が実行されます。既定では、次のようになります。 `localhost:7001`
3. また、Azure アプリの登録でも同じ変更を行う必要があります。ここで、[認証] タブの [リダイレクト URI] として設定します。

Web コンソールを使用してサンプルを WebLogic にデプロイするには:

1. DOMAIN\_NAME\bin\startWebLogic.cmd を使用して WebLogic サーバーを起動する
2. ブラウザーで WebLogic Web コンソールに移動します。 `http://localhost:7001/console`
3. [Domain Structure &gt; Deployments] に移動し、[インストール] をクリックし、[ファイルのアップロード] をクリックして、Maven でビルドした .war ファイルを見つけます。
4. [この展開をアプリケーションとしてインストールする] を選択し、[次へ] をクリックし、[完了]、[保存] の順にクリックします。

    - 既定の設定のほとんどは、サンプルの構成/Azure アプリの登録で設定した "リダイレクト URI" に一致するようにアプリケーションに名前を付ける必要がある点、つまりリダイレクト URI が`http://localhost:7001/msal4j-servlet-auth`場合は、アプリケーションに "msal4j-サーブレット-auth" という名前を付ける必要がある点を除けば問題ありません。
5. ドメイン構造 &gt; 展開に戻り、アプリケーションを起動する
6. アプリケーションが起動したら、 `http://localhost:7001/{whatever you named the application}/`に移動すると、アプリケーションにアクセスできるようになります。

### JBoss EAP での実行

JBoss にデプロイする前に、サンプル自体で構成を変更し、パッケージを (再) ビルドする必要があります。

1. このサンプルには、クライアント ID、テナント、リダイレクト URL などを構成した `application.properties` または `authentication.properties` ファイルがある可能性があります。
2. 上記のファイルで、`localhost:8080` または `localhost:8443` への参照を、JBoss が使用する URL/ポートに変更してください。既定では `localhost:9990` です。
3. また、Azure アプリの登録でも同じ変更を行う必要があります。ここで、[認証] タブの [リダイレクト URI] として設定します。

Web コンソールを使用してサンプルを JBoss EAP にデプロイするには:

1. %JBOSS\_HOME%\bin\standalone.bat を使用して JBoss サーバーを起動する
2. ブラウザーで JBoss Web コンソールに移動します。 `http://localhost:9990`
3. [デプロイ] に移動し、[追加] をクリックし、ビルドした .war をアップロードします
4. 既定の設定のほとんどは、サンプルの構成/Azure アプリの登録で設定した "リダイレクト URI" に一致するようにアプリケーションに名前を付ける必要がある点、つまりリダイレクト URI が`http://localhost:9990/msal4j-servlet-auth/`場合は、アプリケーションに "msal4j-サーブレット-auth" という名前を付ける必要がある点を除けば問題ありません。
5. アップロードした .war ファイルを選択し、[En/Disable] をクリックし、[確認] をクリックしてアプリケーションを起動します
6. アプリケーションが起動したら、 `http://localhost:9990/{whatever you named the application}/`に移動すると、アプリケーションにアクセスできるようになります。

### Websphere での実行

(これらの手順では、Websphere をインストールし、いくつかのサーバーを設定していることを前提としています)Websphere にデプロイする前に、サンプル自体で構成を変更し、パッケージを (再) ビルドする必要があります。

1. このサンプルには、クライアント ID、テナント、リダイレクト URL などを構成した `application.properties` または `authentication.properties` ファイルがある可能性があります。
2. 上記のファイルで、`localhost:8080` または `localhost:8443` への参照を、Websphere が実行される URL/ポートに変更しました。既定では `localhost:9080` です。
3. また、Azure アプリの登録でも同じ変更を行う必要があります。ここで、[認証] タブの [リダイレクト URI] として設定します。

Websphere の統合ソリューション コンソールを使用してサンプルをデプロイします。

1. [アプリケーション] タブで、[新しいアプリケーション]、[新しいエンタープライズ アプリケーション] の順に選択します。
2. 構築した .war を選択し、[Web モジュールのコンテキスト ルートのマップ] インストール手順に移動するまで [次へ] をクリックします (他の既定の設定は問題ありません)
3. コンテキスト ルートの場合は、サンプル構成/Azure アプリ登録で設定した "リダイレクト URI" のポート番号の後と同じ値に設定します。つまり、リダイレクト URI が`http://localhost:9080/msal4j-servlet-auth/`場合、コンテキスト ルートは単に 'msal4j-サーブレット-auth' である必要があります
4. [完了] をクリックし、アプリケーションのインストールが完了したら、[アプリケーション] タブの [Websphere エンタープライズ アプリケーション] セクションに移動します。
5. アプリケーションの一覧からインストールした .war を選択し、[開始] をクリックして展開します
6. デプロイが完了したら、 `http://localhost:9080/{whatever you set as the context root}` に移動すると、アプリケーションが表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/exceptions"} -->
## MSAL Javaの例外 - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/exceptions
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: 例外を処理するときは、例外の種類自体と ErrorCode メンバーを使用して例外を区別できます。

例外を処理するときは、例外の種類自体と ErrorCode メンバーを使用して例外を区別できます。 例外には、 `MsalClientException`、 `MsalServiceException`、 `MsalInteractionRequiredException`の 3 種類があり、これらはすべて `MsalException`から継承されます。

- **MsalClientException** は、ライブラリまたはデバイス側でエラーが発生したときにスローされます。
- **MsalServiceException** は、STS サービスからエラー応答が返されたときか、別のネットワーク エラーが発生したときにスローされます。
- 認証を成功させるために UI 操作が必要な場合、**MsalInteractionRequiredException** がスローされます。

### MsalServiceException

MsalServiceException は、STS に要求を返した HTTP ヘッダーを公開します。 ユーザーは、次の方法でアクセスできます。 `MsalServiceException.headers()`

### MsalInteractionRequiredException

`AcquireTokenSilently()`の呼び出し時に MSAL4J から返される一般的な状態コードの 1 つが`InvalidGrantError`。 この状態コードは、アプリケーションが認証ライブラリをもう一度呼び出す必要があることを意味しますが、対話型モード (パブリック クライアント アプリケーションには AuthorizationCodeParameters または DeviceCodeParameters を使用)。 これは、認証トークンを発行する前に追加のユーザー操作が必要であるためです。

AcquireTokenSilently が失敗するほとんどの場合、トークン キャッシュに要求に一致するトークンがないためです。 アクセス トークンは 1 時間で期限切れになり、AcquireTokenSilently は更新トークンに基づいて新しいトークンをフェッチしようとします (OAuth2 の用語では、これは "更新トークン" フローです)。 このフローは、テナント管理者がより厳格なログイン ポリシーを構成する場合など、さまざまな理由で失敗する可能性もあります。

この操作は、ユーザーにアクションを実行してもらうことを目的としています。 これらの条件の中には、ユーザーが簡単に解決できる条件 (たとえば、1 回のクリックで使用条件に同意する) と、現在の構成で解決できない条件があります (たとえば、該当するマシンは特定の企業ネットワークに接続する必要があります)。

MSAL は、 `reason` フィールドを公開します。このフィールドを読んでユーザー エクスペリエンスを向上させることができます。たとえば、パスワードの有効期限が切れたことをユーザーに伝えたり、一部のリソースを使用するために同意する必要があることをユーザーに伝えたりすることができます。 サポートされている値は、InteractionRequiredExceptionReason 列挙型の一部です。

| 理由 | Meaning | 推奨される処理 |
| --- | --- | --- |
| BasicAction | 対話型認証フロー中にユーザーの操作によって条件を解決できます | 対話型パラメーターを使用して acquireToken を呼び出す |
| 追加アクション | 条件は、対話型認証フローの外部で、システムとの追加の修復操作によって解決できます。 | 対話型パラメーターを指定して acquireToken を呼び出し、修復アクションを説明するメッセージを表示します。 呼び出し元のアプリケーションでは、ユーザーが修復アクションを完了する可能性が低い場合に、additional\_actionを必要とするフローを非表示にすることができます。 |
| MessageOnly | 現時点では、条件を解決できません。 対話型認証フローを起動すると、条件を説明するメッセージが表示されます。 | 対話型パラメーターを使用して acquireToken を呼び出し、条件を説明するメッセージを表示します。 acquireTokenCall は、ユーザーがメッセージを読んでウィンドウを閉じた後、UserCanceled エラーを返します。 呼び出し元のアプリケーションは、ユーザーがメッセージの恩恵を受ける可能性が低い場合にmessage\_onlyになるフローを非表示にすることを選択できます。 |
| 同意が必要です | ユーザーの同意がないか、取り消されています。 | すべての acquireToken を対話型パラメーターで呼び出して、ユーザーが同意できるようにします。 |
| UserPasswordExpired | ユーザーのパスワードの有効期限が切れています。 | ユーザーがパスワードをリセットできるように、対話型パラメーターを使用して acquireToken を呼び出す |
| 同意が必要です | ユーザーの同意がない、または取り消された | ユーザーがパスワードをリセットできるように、対話型パラメーターを使用して acquireToken を呼び出す |
| なし | 詳細は提供されません。 条件は、対話型認証フロー中にユーザーの操作によって解決される場合があります。 | 対話型パラメーターを使用して acquireToken を呼び出す |

### コード例

```java
IAuthenticationResult result;
try {
    PublicClientApplication application = PublicClientApplication
            .builder("clientId")
            .b2cAuthority("authority")
            .build();

    SilentParameters parameters = SilentParameters
            .builder(Collections.singleton("scope"))
            .build();

    result = application.acquireTokenSilently(parameters).join();
}
catch (Exception ex){
    if(ex instanceof MsalInteractionRequiredException){
        // AcquireToken by either AuthorizationCodeParameters or DeviceCodeParameters
    } else{
        // Log and handle exception accordingly
    }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/instance-discovery"} -->
## 独自のインスタンス検出メタデータの提供 - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/instance-discovery
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: MSAL4J は、acquireToken() または GetAccount() API 呼び出しの前にインスタンス検出を実行します。 このリクエストは、トークン キャッシュで使用される OpenID メタデータ エンドポイントや認証機関のエイリアスなどを取得するために使用されます（これらの詳細は重要ではありません。MSAL4J が開発者に代わって抽象化しているためです）。

### Context

MSAL4J は、 `acquireToken()` または `GetAccount()` API 呼び出しの前にインスタンス検出を実行します。 このリクエストは、トークン キャッシュで使用される OpenID メタデータ エンドポイントや認証局エイリアスなどを取得するために使用されます（これらの詳細は重要ではありません。MSAL4J が開発者から隠蔽しているためです）。

MSAL4J は、毎回このネットワーク呼び出しを行う必要がないように、このメタデータをメモリ内にキャッシュします。 このシナリオでは、最初の API 呼び出しによってネットワーク要求が行われ、データがキャッシュされ、MSAL はプロセスの有効期間中、キャッシュされたデータを引き続き使用します。

アプリケーションが操作ごとに新しいプロセスを作成するシナリオ (一部の CLI ツールなど) では、メモリ内キャッシュではデータ インスタンス検出データを使用できません。また、ライブラリは常にネットワーク呼び出しを行う必要があります。 特定のアプリケーションでは、この動作はパフォーマンス上の理由から望ましくない可能性があります。特に、アプリケーションが `acquireTokenSilently()` または `getAccounts()`の呼び出しを行っている場合は、トークンまたはアカウントが既にクライアント上にあり、インスタンス検出要求が待機時間の最大の原因となります。

### 対処法

このシナリオが該当するアプリケーションがある場合は、MSAL4J クライアント アプリケーション オブジェクトの作成時にインスタンス検出応答データを渡すことができます。 MSAL4J は、ネットワーク呼び出しを行う代わりに、このデータを使用します。

これを行うには、次の手順を実行します。

`https://{host}/common/discovery/instance?api-version=1.1&authorization_endpoint={authorizeEndpoint}` に対して HTTP GET リクエストを送信する

`{host}` - あなたの権威のホスト。 たとえば、login.microsoftonline.com

`{authorizeEndpoint}` - 承認エンドポイント

例えば- `https://login.microsoftonline.com/common/discovery/instance?api-version=1.1&authorization_endpoint=https://login.microsoftonline.com/organizations/oauth2/v2.0/authorize`

これにより、次のような JSON 形式の BLOB が返されます。

```json
{
  "tenant_discovery_endpoint": "https://login.microsoftonline.com/common/.well-known/openid-configuration",
  "api-version": "1.1",
  "metadata": [
    {
      "preferred_network": "login.microsoftonline.com",
      "preferred_cache": "login.windows.net",
      "aliases": [
        "login.microsoftonline.com",
        "login.windows.net",
        "login.microsoft.com",
        "sts.windows.net"
      ]
    },
    {
      "preferred_network": "login.partner.microsoftonline.cn",
      "preferred_cache": "login.partner.microsoftonline.cn",
      "aliases": [
        "login.partner.microsoftonline.cn",
        "login.chinacloudapi.cn"
      ]
    },
    {
      "preferred_network": "login.microsoftonline.de",
      "preferred_cache": "login.microsoftonline.de",
      "aliases": [
        "login.microsoftonline.de"
      ]
    },
    {
      "preferred_network": "login.microsoftonline.us",
      "preferred_cache": "login.microsoftonline.us",
      "aliases": [
        "login.microsoftonline.us",
        "login.usgovcloudapi.net"
      ]
    },
    {
      "preferred_network": "login-us.microsoftonline.com",
      "preferred_cache": "login-us.microsoftonline.com",
      "aliases": [
        "login-us.microsoftonline.com"
      ]
    }
  ]
}
```

その後、この情報を格納し、 `PublicClientApplication` または `ConfidentialClientApplication` オブジェクトをビルドするときに渡すことができます。

```java
String instanceDiscoveryResponse = readResource(
        "/aad_instance_discovery_response.json");

PublicClientApplication app = PublicClientApplication.builder("client_id")
        .instanceDiscoveryMetadata(instanceDiscoveryResponse)
        .build();
```

次の点に注意してください。

- 渡されるデータは有効な JSON である必要があります
- この機能を使用する場合、お客様はデータを格納し、適切に更新する責任を負います
- MSAL はこのデータを既にキャッシュしています。 これにより、アプリケーションが操作ごとに新しいプロセスを作成するシナリオの待機時間のみが短縮されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/integrated-windows-authentication"} -->
## 統合 Windows 認証 - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/integrated-windows-authentication
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: デスクトップまたはモバイル アプリケーションがWindows上で実行され、Windows ドメインに接続されているコンピューター (Active Directoryまたは参加Microsoft Entra) で実行されている場合は、統合Windows認証 (IWA) を使用してトークンをサイレントで取得できます。

デスクトップまたはモバイル アプリケーションがWindows上で実行され、Windows ドメインに接続されているコンピューター (Active Directoryまたは参加Microsoft Entra) で実行されている場合は、統合Windows認証 (IWA) を使用してトークンをサイレントで取得できます。 アプリケーションを使用するときに UI は必要ありません。

```java
final String AUTHORITY;
final String APP_ID;
String userName;
List<String> scopes;

PublicClientApplication app = PublicClientApplication.builder(APP_ID)
        .authority(AUTHORITY)
        .build();

IntegratedWindowsAuthenticationParameters parameters =
        IntegratedWindowsAuthenticationParameters.builder(scope, userName).build();

IAuthenticationResult future = app.acquireToken(parameters).get();
```

#### 制約

- *フェデレーション*\* ユーザーのみ。つまり、認証がオンプレミス機関 (ADFS など) にフェデレーションされている場合、またはシームレス SSO が有効になっている [ハイブリッド シナリオ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/whatis-hybrid-identity) 。 ユーザーがMicrosoft Entra IDに直接存在する純粋なクラウド テナントでは、Active Directoryバッキングなしでは、このフローを使用できません。
- IWA は MFA (多要素認証) をバイパスしません。 MFA が構成されている状況では、MFA チャレンジが必要な場合に IWA が失敗する可能性があります。これは、MFA でユーザーの操作が必要になるためです。

>
> これは難しいです。 IWA は非対話型ですが、2FA にはユーザーの対話機能が必要です。 ID プロバイダーが 2FA の実行を要求するタイミングは制御しません。テナント管理者は実行します。 私たちの観察から、2FAは、あなたが別の国/地域からログインするとき、VPN経由で企業ネットワークに接続されていない場合、時にはVPN経由で接続されている場合でも必要です。 決定論的な一連のルールを想定しないでください。Microsoft Entra IDは AI を使用して、2FA が必要かどうかを継続的に学習します。 IWA が失敗した場合は、ユーザー プロンプトにフォールバックする必要があります

- `PublicApplication`で渡される権限は、次のようにする必要があります。

    - テナント指定（`https://login.microsoftonline.com/{tenant}/` の形式。ここで、`tenant` はテナント ID を表す GUID、またはテナントに関連付けられたドメインのいずれかです。）
    - 任意の職場および学校アカウントの場合 (`https://login.microsoftonline.com/organizations/`)

>
> Microsoft の個人用アカウントはサポート対象外です（/common または /consumers テナントは使用できません）
- 統合Windows認証はサイレント フローであるため、

    - アプリケーションのユーザーは、アプリケーションの使用に以前に同意している必要があります
    - または、テナント管理者が、アプリケーションを使用するためにテナント内のすべてのユーザーに以前に同意している必要があります。
    - これは、次のことを意味します。
        - 開発者が自分用に Azure portal 上の **[許可]** ボタンをクリックしておきます。
        - または、テナント管理者が、アプリケーションの登録の **[API アクセス許可**] タブにある **{tenant domain} に対する管理者の同意の付与/取り消**しボタンを押しました
        - または、ユーザーがアプリケーションに同意する方法を提供している
        - または、テナント管理者がアプリケーションに同意する方法を提供している
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/managed-identity"} -->
## MSAL Javaを使用したマネージド ID - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/managed-identity
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: MSAL Java アプリケーションでAzureマネージド ID を使用する方法。

Note

この機能は、[MSAL Java](https://github.com/AzureAD/microsoft-authentication-library-for-java/releases/tag/v1.15.0) バージョン 1.15.0 以降で使用できます

開発者にとって一般的な課題は、サービス間の通信をセキュリティで保護するために使用されるシークレット、資格情報、証明書、およびキーの管理です。 Azureの[マネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) により、開発者がこれらの資格情報を手動で処理する必要がなくなります。 MSAL Javaでは、次のような、Azure インフラストラクチャ内で実行されているアプリケーションで使用する場合、マネージド ID サービスを介したトークンの取得がサポートされます。

- [Azure App Service](https://azure.microsoft.com/products/app-service/) (API バージョン `2019-08-01` 以降)
- [Azure VM](https://azure.microsoft.com/free/virtual-machines/)
- [Azure Arc](https://learn.microsoft.com/ja-jp/azure/azure-arc/overview)
- [Azure クラウド シェル](https://learn.microsoft.com/ja-jp/azure/cloud-shell/overview)
- [Azure Service Fabric](https://learn.microsoft.com/ja-jp/azure/service-fabric/service-fabric-overview)

完全な一覧については、[マネージド ID を使用して他のサービスにアクセスできる](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/managed-identities-status)サービスAzureを参照してください。

### どの SDK を使用するか - Azure SDK または MSAL?

MSAL ライブラリは、OAuth2 プロトコルと OIDC プロトコルに近い下位レベルの API を提供します。

MSAL Javaと[Azure SDK](https://learn.microsoft.com/ja-jp/azure/developer/java/sdk/overview)の両方で、マネージド ID 経由でトークンを取得できます。 内部的には、Azure SDKは MSAL Javaを使用します。 [DefaultAzureCredential](https://learn.microsoft.com/ja-jp/java/api/com.azure.identity.defaultazurecredential)と[ManagedIdentityCredential](https://learn.microsoft.com/ja-jp/java/api/com.azure.identity.managedidentitycredential)抽象化を使用して、より高いレベルの API を提供します。

アプリケーションでいずれかの SDK が既に使用されている場合は、引き続き同じ SDK を使用します。 新しいアプリケーションを作成し、他のAzure リソースを呼び出す予定の場合は、Azure SDKを使用します。この SDK では、マネージド ID が存在しないプライベート開発者マシンでアプリを実行できるようにすることで、開発者エクスペリエンスが向上します。 Microsoft Graphや独自の Web API などの他のダウンストリーム Web API を呼び出す必要がある場合は、MSAL の使用を検討してください。

### 簡単スタート

Azure Managed Identity をすぐに使い始めて実際の動作を確認するには、このためにチームが用意したサンプルのいずれかを使用できます。

### マネージド ID の使用方法

開発者が使用できるマネージド ID には、**システム割り当てとユーザー割り当ての** 2 種類があります。 違いの詳細については、 [マネージド ID の種類](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview#managed-identity-types) に関する記事を参照してください。 MSAL Javaでは、両方を使用したトークンの取得がサポートされています。 [MSAL Javaログ](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/msal-logging-java)記録を使用すると、要求と関連するメタデータを追跡できます。

MSAL Javaのマネージド ID を使用する前に、開発者は、Azure CLIまたはAzure portalを通じて使用するリソースに対して有効にする必要があります。

### 例示

ユーザー割り当て ID とシステム割り当て ID の両方で、開発者は [ManagedIdentityApplication.Builder](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.managedidentityapplication.builder) クラスを使用できます。

#### システム割り当てのマネージド ID

システム割り当てマネージド ID の場合、開発者は、 [IManagedIdentityApplication](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.imanagedidentityapplication)のインスタンスを作成するときに追加情報を渡す必要はありません。これは、割り当てられた ID に関する関連メタデータが自動的に推論されるためです。

[acquireTokenForManagedIdentity(ManagedIdentityParameters parameters)](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.imanagedidentityapplication#com-microsoft-aad-msal4j-imanagedidentityapplication-acquiretokenformanagedidentity%28com-microsoft-aad-msal4j-managedidentityparameters%29) は、 `https://management.azure.com`などのトークンを取得するためにリソースと共に呼び出されます。

```java
ManagedIdentityApplication miApp = ManagedIdentityApplication
                .builder(ManagedIdentityId.systemAssigned())
                .build();
                
ManagedIdentityParameters parameters = ManagedIdentityParameters.builder(resource).build();
                
IAuthenticationResult result = miApp.acquireTokenForManagedIdentity(parameters).get();
    
```

#### ユーザー割り当て済みマネージド ID

ユーザー割り当てマネージド ID の場合、開発者は、 [IManagedIdentityApplication](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.imanagedidentityapplication)を作成するときに、クライアント ID、完全なリソース識別子、またはマネージド ID のオブジェクト ID を渡す必要があります。

システム割り当てマネージド ID の場合と同様に、 [acquireTokenForManagedIdentity(ManagedIdentityParameters parameters)](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.imanagedidentityapplication#com-microsoft-aad-msal4j-imanagedidentityapplication-acquiretokenformanagedidentity%28com-microsoft-aad-msal4j-managedidentityparameters%29) はリソースと共に呼び出され、 `https://management.azure.com`などのトークンを取得します。

```java
ManagedIdentityApplication miApp = ManagedIdentityApplication
                .builder(ManagedIdentityId.userAssignedClientId(CLIENT_ID))
                .build();
                
 ManagedIdentityParameters parameters = ManagedIdentityParameters.builder(resource).build();
               
 IAuthenticationResult result = miApp.acquireTokenForManagedIdentity(
                ManagedIdentityParameters.builder(resource)
                        .build()).get();
```

### Caching

既定では、MSAL Javaではメモリ内キャッシュがサポートされます。 MSAL では、分散キャッシュを使用する際のセキュリティ上の懸念があるため、マネージド ID のキャッシュ拡張はサポートされていません。 マネージド ID 用に取得されたトークンはAzure リソースに属しているため、分散キャッシュを使用すると、キャッシュを共有する他のAzure リソースに公開される可能性があります。

### Troubleshooting

失敗した要求の場合、エラー応答には、さらに診断とログ分析に使用できる関連付け ID が含まれています。 MSAL Javaで生成されるか、MSAL に渡される関連付け ID は、MSAL Javaマネージド ID トークン取得エンドポイントに関連付け ID を渡すことができないので、サーバー エラー応答で返される関連付け ID とは異なることに注意してください。

#### 潜在的なエラー

##### `MsalServiceException`エラー コード: `managed_identity_failed_response` エラー メッセージ: Microsoft Entra トークンのフェッチ中に予期しないエラーが発生しました

この例外は、トークンを取得しようとしているリソースがサポートされていないか、間違ったリソース ID 形式を使用して提供されていることを意味する可能性があります。 正しいリソース ID 形式の例としては、 `https://management.azure.com/.default`、 `https://management.azure.com`、 `https://graph.microsoft.com`などがあります。

##### `MsalServiceException` エラー コード: `managed_identity_unreachable_network`。

この例外は、MSAL Javaがマネージド ID のトークンの取得をサポートしていないリソースを使用しているか、マネージド ID のトークンを取得するエンドポイントが到達できない開発マシンからサンプル コードを実行している可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/migrate-adal-msal-java"} -->
## ADAL から MSAL への移行ガイド (MSAL4j) - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/migrate-adal-msal-java
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: Azure Active Directory認証ライブラリ (ADAL) Java アプリを Microsoft Authentication Library (MSAL) に移行する方法について説明します。

この記事では、Azure Active Directory認証ライブラリ (ADAL) を使用するアプリケーションを Microsoft Authentication Library (MSAL) に移行するために必要な変更について説明します。

Java 用 Microsoft Authentication Library (MSAL4J) と Azure AD Authentication Library for Java (ADAL4J) の両方を使用して、Microsoft Entra エンティティを認証し、Microsoft Entra IDからトークンを要求します。 これまで、ほとんどの開発者は、Azure AD (v1.0) と協力して、Azure AD 認証ライブラリ (ADAL) を使用してトークンを要求することで、職場や学校アカウントなどのさまざまな ID で認証してきました。

MSAL には、次の利点があります。

- 新しい Microsoft ID プラットフォーム を使用しているため、Microsoft Entra ID、Microsoft アカウント、Azure AD Business to Consumer (Azure AD B2C) を介したソーシャル アカウントとローカル アカウント、さらに Microsoft Entra 外部 ID を介したソーシャルまたはローカルの顧客アカウントなど、より幅広い種類の Microsoft ID を認証できます。
- ユーザーは最高のシングル サインオン エクスペリエンスを実現します。
- アプリケーションで増分同意を有効にしたり、条件付きアクセスなどの新機能をサポートしたりできます。

Java用の MSAL は、Microsoft ID プラットフォームで使用することをお勧めする認証ライブラリです。 ADAL4J には新しい機能は実装されません。 今後の取り組みはすべて、MSAL の改善に重点を置いて行っています。

MSAL の詳細については、[Microsoft Authentication Libraryの概要を](https://learn.microsoft.com/ja-jp/entra/msal/java/)参照してください。

### スコープであり、リソースではない

ADAL4J はリソースのトークンを取得し、Javaの MSAL はスコープのトークンを取得します。 Java クラスの多くの MSAL には、スコープ パラメーターが必要です。 このパラメーターは、要求される必要なアクセス許可とリソースを宣言する文字列の一覧です。 スコープの例については、[Microsoft Graphのスコープ](https://learn.microsoft.com/ja-jp/graph/permissions-reference)を参照してください。

`/.default` スコープ サフィックスをリソースに追加すると、アプリを ADAL から MSAL に移行するのに役立ちます。 たとえば、 `https://graph.microsoft.com`のリソース値の場合、同等のスコープ値は `https://graph.microsoft.com/.default`。 リソースが URL 形式ではなく、フォームのリソース ID `XXXXXXXX-XXXX-XXXX-XXXXXXXXXXXX`場合でも、スコープ値を `XXXXXXXX-XXXX-XXXX-XXXXXXXXXXXX/.default`として使用できます。

さまざまな種類のスコープの詳細については、[Microsoft ID プラットフォームのアクセス許可と同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)、および [v1.0 トークンを受け入れる Web API のスコープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-v1-app-scopes)に関する記事を参照してください。

### コア クラス

ADAL4J では、 `AuthenticationContext` クラスは、機関を介したセキュリティ トークン サービス (STS) または承認サーバーへの接続を表します。 ただし、Java用の MSAL は、クライアント アプリケーションを中心に設計されています。 クライアント アプリケーションを表す `PublicClientApplication` と `ConfidentialClientApplication` という 2 つの異なるクラスが用意されています。 後者の `ConfidentialClientApplication`は、デーモン アプリのアプリケーション識別子などのシークレットを安全に保持するように設計されたアプリケーションを表します。

次の表は、ADAL4J 関数がJava関数の新しい MSAL にどのようにマップされるかを示しています。

| ADAL4J メソッド | MSAL4J メソッド |
| --- | --- |
| acquireToken(String resource, ClientCredential credential, AuthenticationCallback callback) | [ClientCredentialParameters](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.clientcredentialparameters) |
| acquireToken(String resource, ClientAssertion assertion, AuthenticationCallback callback) | [ClientCredentialParameters](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.clientcredentialparameters) |
| acquireToken(String resource, AsymmetricKeyCredential credential, AuthenticationCallback callback) | [ClientCredentialParameters](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.clientcredentialparameters) |
| acquireToken(String resource, String clientId, String username, String password, AuthenticationCallback callback) | [UserNamePasswordParameters](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.usernamepasswordparameters) |
| acquireToken(String resource, String clientId, String username, String password=null, AuthenticationCallback callback) | [IntegratedWindowsAuthenticationParameters](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.integratedwindowsauthenticationparameters) |
| acquireToken(String resource, UserAssertion userAssertion, ClientCredential credential, AuthenticationCallback callback) | [OnBehalfOfParameters](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.onbehalfofparameters) |
| acquireTokenByAuthorizationCode() | [AuthorizationCodeParameters](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.authorizationcodeparameters) |
| acquireDeviceCode() と acquireTokenByDeviceCode() | [DeviceCodeFlowParameters](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.devicecodeflowparameters) |
| acquireTokenByRefreshToken() | [SilentParameters](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.silentparameters) |

### IUser の代わりに IAccount

ADAL4J がユーザーを処理しました。 ユーザーは 1 つの人間またはソフトウェア エージェントを表しますが、Microsoft ID システムに 1 つ以上のアカウントを持つことができます。 たとえば、ユーザーが複数のMicrosoft Entra ID、AZURE AD B2C、または個人アカウントMicrosoft持っている場合があります。

Java用の MSAL は、`IAccount` インターフェイスを介してアカウントの概念を定義します。 これは ADAL4J からの破壊的変更です。 これは、同じユーザーが複数のアカウントを持つ可能性があり、おそらく異なるMicrosoft Entraディレクトリに存在する可能性があるという事実をキャプチャします。 MSAL for Javaは、ホーム アカウント情報が提供されるため、ゲスト シナリオでより適切な情報を提供します。

### キャッシュの永続化

ADAL4J にはトークン キャッシュのサポートがありませんでした。 msAL for Java では[、トークン キャッシュ](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-acquire-cache-tokens)が追加され、可能な場合は期限切れのトークンを自動的に更新し、可能な場合はユーザーに資格情報を提供するための不要なプロンプトが表示されないようにすることで、トークンの有効期間の管理を簡略化できます。

### 共通機関

v1.0 では、`https://login.microsoftonline.com/common`機関を使用する場合、ユーザーは任意のMicrosoft Entra アカウント (任意の組織) でサインインできます。

v2.0 で`https://login.microsoftonline.com/common`機関を使用する場合、ユーザーは任意のMicrosoft Entra組織、またはMicrosoft個人アカウント (MSA) でサインインできます。 Javaの MSAL では、ログインを任意のMicrosoft Entra アカウントに制限する場合は、`https://login.microsoftonline.com/organizations`機関 (ADAL4J と同じ動作) を使用します。 権限を指定するには、`authority` クラスをインスタンス化するときに、[PublicClientApplication.Builder](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.publicclientapplication.builder) メソッドで `PublicClientApplication` パラメーターを設定します。

### v1.0 トークンと v2.0 トークン

v1.0 エンドポイント (ADAL によって使用) は、v1.0 トークンのみを出力します。

(MSAL によって使用される) v2.0 エンドポイントは、v1.0 トークンと v2.0 トークンを出力できます。 Web API のアプリケーション マニフェストのプロパティを使用すると、開発者は受け入れられるトークンのバージョンを選択できます。 `accessTokenAcceptedVersion`のリファレンス ドキュメントのを参照してください。

v1.0 および v2.0 トークンの詳細については、[アクセス トークンMicrosoft Entra](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)参照してください。

### ADAL から MSAL への移行

ADAL4J では、更新トークンが公開されました。これにより、開発者はトークンをキャッシュできます。 その後、 `AcquireTokenByRefreshToken()` を使用して、ユーザーが接続されなくなったときにユーザーの代わりにダッシュボードを更新する実行時間の長いサービスの実装などのソリューションを有効にします。

Javaの MSAL では、セキュリティ上の理由から更新トークンは公開されません。 代わりに、MSAL がトークンの更新を処理します。

Java用の MSAL には、ADAL4J で取得した更新トークンを `ClientApplication`: [RefreshTokenParameters](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.refreshtokenparameters)に移行できる API があります。 このメソッドを使用すると、以前に使用した更新トークンと、必要なスコープ (リソース) を指定できます。 更新トークンは新しいトークンと交換され、アプリケーションで使用するためにキャッシュされます。

次のコード スニペットは、機密クライアント アプリケーションの単純な移行コード スニペットを示しています。

```java
String rt = GetCachedRefreshTokenForSignedInUser(); // Get refresh token from where you have them stored
Set<String> scopes = Collections.singleton("SCOPE_FOR_REFRESH_TOKEN");

RefreshTokenParameters parameters = RefreshTokenParameters.builder(scopes, rt).build();

PublicClientApplication app = PublicClientApplication.builder(CLIENT_ID) // ClientId for your application
                .authority(AUTHORITY)  //plug in your authority
                .build();

IAuthenticationResult result = app.acquireToken(parameters);
```

`IAuthenticationResult`はアクセス トークンと ID トークンを返しますが、新しい更新トークンはキャッシュに格納されます。 アプリケーションには、次の `IAccount`も含まれるようになります。

```java
Set<IAccount> accounts =  app.getAccounts().join();
```

現在キャッシュ内にあるトークンを使用するには、次を呼び出します。

```java
SilentParameters parameters = SilentParameters.builder(scope, accounts.iterator().next()).build();
IAuthenticationResult result = app.acquireToken(parameters);
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/msal-error-handling-java"} -->
## MSAL4J でエラーと例外を処理する - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/msal-error-handling-java
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: MSAL4J アプリケーションでエラーと例外、条件付きアクセス要求チャレンジ、再試行を処理する方法について説明します。

この記事では、さまざまな種類のエラーの概要と、それらを処理するための推奨事項について説明します。

### MSAL エラー処理の基本

Microsoft Authentication Library (MSAL) の例外は、エンド ユーザーに表示されるのではなく、アプリ開発者がトラブルシューティングを行うために使用されます。 例外メッセージはローカライズされません。

例外とエラーを処理する場合は、例外の種類自体とエラー コードを使用して例外を区別できます。 エラー コードの一覧については、[認証と承認のエラー コードMicrosoft Entra](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes)参照してください。

サインイン エクスペリエンス中に、同意、条件付きアクセス (多要素認証、デバイス管理、場所ベースの制限など)、トークンの発行と引き換え、およびユーザー プロパティに関するエラーが発生する場合があります。

次のセクションでは、アプリのエラー処理の詳細について説明します。

### Javaの MSAL でのエラー処理

MSAL for Javaには、`MsalClientException`、`MsalServiceException`、`MsalInteractionRequiredException`の 3 種類の例外があります。これらはすべて`MsalException`から継承されます。

- `MsalClientException` は、ライブラリまたはデバイスに対してローカルとなるエラーの発生時にスローされます。
- `MsalServiceException` は、セキュリティで保護されたトークン サービス (STS) がエラー応答を返すか、別のネットワーク エラーが発生したときにスローされます。
- `MsalInteractionRequiredException` は、認証を成功させるために UI との対話が必要な場合にスローされます。

#### MsalServiceException

`MsalServiceException` は、要求で返された HTTP ヘッダーを STS に公開します。 `MsalServiceException.headers()` 経由でアクセスします

#### MsalInteractionRequiredException

`AcquireTokenSilently()`の呼び出し時に MSAL からJavaに返される一般的な状態コードの 1 つが`InvalidGrantError`。 これは、認証トークンを発行する前に、追加のユーザー操作が必要であることを意味します。 アプリケーションは認証ライブラリをもう一度呼び出す必要がありますが、パブリック クライアント アプリケーションの `AuthorizationCodeParameters` または `DeviceCodeParameters` を送信して対話型モードで呼び出す必要があります。

ほとんどの場合、 `AcquireTokenSilently` が失敗するのは、トークン キャッシュに要求に一致するトークンがないためです。 アクセス トークンは 1 時間で期限切れになり、 `AcquireTokenSilently` は更新トークンに基づいて新しいトークンを取得しようとします。 OAuth2 の用語では、これは更新トークン フローです。 このフローは、テナント管理者がより厳格なログイン ポリシーを構成する場合など、さまざまな理由で失敗する場合もあります。

このエラーが発生するいくつかの条件は、ユーザーが簡単に解決できます。 たとえば、使用条件に同意する必要がある場合や、マシンが特定の企業ネットワークに接続する必要があるため、現在の構成で要求を満たすことはできません。

MSAL では、 `reason` フィールドが公開されており、ユーザー エクスペリエンスを向上させるために使用できます。 たとえば、 `reason` フィールドを使用すると、パスワードの有効期限が切れたことをユーザーに伝えたり、一部のリソースを使用するために同意する必要があることをユーザーに通知したりすることができます。 サポートされている値は、 `InteractionRequiredExceptionReason` 列挙型の一部です。

| 理由 | Meaning | 推奨される処理 |
| --- | --- | --- |
| `BasicAction` | 条件は、対話型認証フロー中にユーザーの操作によって解決できます。 | 対話型パラメーターを使用して `acquireToken` を呼び出します。 |
| `AdditionalAction` | 条件は、対話型認証フローの外部にあるシステムとの追加の修復操作によって解決できます。 | 対話型パラメーターを使用して `acquireToken` を呼び出し、実行する修復アクションを説明するメッセージを表示します。 呼び出し元のアプリは、ユーザーが修復アクションを完了する可能性が低い場合に、追加のアクションを必要とするフローを非表示にすることを選択できます。 |
| `MessageOnly` | 現時点では、条件を解決できません。 対話型認証フローを起動して、条件を説明するメッセージを表示します。 | 対話型パラメーターを使用して `acquireToken` を呼び出して、条件を説明するメッセージを表示します。 `acquireToken` は、ユーザーがメッセージを読み取ってウィンドウを閉じた後に、 `UserCanceled` エラーを返します。 ユーザーがメッセージの恩恵を受ける可能性が低い場合、アプリはメッセージを生成するフローを非表示にすることを選択できます。 |
| `ConsentRequired` | ユーザーの同意がないか、取り消されています。 | ユーザーが同意できるように、対話型パラメーターを使用して `acquireToken` を呼び出します。 |
| `UserPasswordExpired` | ユーザーのパスワードの有効期限が切れています。 | ユーザーが自分のパスワードをリセットできるように、対話型パラメーターを使用して `acquireToken` を呼び出します。 |
| `None` | 詳細については、以下を参照してください。 この条件は、対話型認証フロー中にユーザーの操作によって解決される場合があります。 | 対話型パラメーターを使用して `acquireToken` を呼び出します。 |

#### コード例

```java
IAuthenticationResult result;
try {
    PublicClientApplication application = PublicClientApplication
            .builder("clientId")
            .b2cAuthority("authority")
            .build();

    SilentParameters parameters = SilentParameters
            .builder(Collections.singleton("scope"))
            .build();

    result = application.acquireTokenSilently(parameters).join();
}
catch (Exception ex){
    if(ex instanceof MsalInteractionRequiredException){
        // AcquireToken by either AuthorizationCodeParameters or DeviceCodeParameters
    } else{
        // Log and handle exception accordingly
    }
}
```

### 条件付きアクセスと要求の課題

トークンをサイレントで取得すると、アクセスしようとしている API で [条件付きアクセス要求チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-conditional-access-dev-guide) (MFA ポリシーなど) が必要な場合、アプリケーションでエラーが発生する可能性があります。

このエラーを処理するパターンは、MSAL を使用して対話形式でトークンを取得することです。 これにより、ユーザーにプロンプトが表示され、必要な条件付きアクセス ポリシーを満たす機会が提供されます。

条件付きアクセスを必要とする API を呼び出すときに、API からエラーのクレーム チャレンジを受け取る場合があります。 たとえば、条件付きアクセス ポリシーでマネージド デバイス (Intune) を使用する場合、エラーは [AADSTS53000 のようになります。このリソースや同様のリソースにアクセスするには、デバイスを管理する必要があります](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes) 。 この場合、取得トークン呼び出しで要求を渡して、ユーザーが適切なポリシーを満たすように求めることができます。

### エラーと例外の後の再試行

MSAL を呼び出すときに、独自の再試行ポリシーを実装する必要があります。 MSAL では、Microsoft Entra サービスへの HTTP 呼び出しが行われ、エラーが発生することがあります。 たとえば、ネットワークがダウンしたり、サーバーが過負荷になったりする可能性があります。

#### HTTP 429

サービス トークン サーバー (STS) が多すぎる要求でオーバーロードされると、HTTP エラー 429 が返され、 `Retry-After` 応答フィールドで再試行できるまでの時間に関するヒントが返されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/msal-java-get-remove-accounts-token-cache"} -->
## トークン キャッシュからアカウントを取得および削除する (MSAL4j) - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/msal-java-get-remove-accounts-token-cache
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: Java 用 Microsoft Authentication Libraryを使用してトークン キャッシュからアカウントを表示および削除する方法について説明します。

MSAL for Javaでは、既定でメモリ内トークン キャッシュが提供されます。 メモリ内トークン キャッシュは、アプリケーションの実行期間中保持されます。

### キャッシュ内のアカウントを確認する

次の例に示すように、 `PublicClientApplication.getAccounts()` を呼び出すことで、キャッシュ内のアカウントを確認できます。

```java
PublicClientApplication pca = new PublicClientApplication.Builder(
                labResponse.getAppId()).
                authority(TestConstants.ORGANIZATIONS_AUTHORITY).
                build();

Set<IAccount> accounts = pca.getAccounts().join();
```

### キャッシュからアカウントを削除する

キャッシュからアカウントを削除するには、削除する必要があるアカウントを見つけて、次の例に示すように `PublicClientApplication.removeAccount()` を呼び出します。

```java
Set<IAccount> accounts = pca.getAccounts().join();

IAccount accountToBeRemoved = accounts.stream().filter(
                x -> x.username().equalsIgnoreCase(
                        UPN_OF_USER_TO_BE_REMOVED)).findFirst().orElse(null);

pca.removeAccount(accountToBeRemoved).join();
```

### 詳細情報

Javaに MSAL を使用している場合は、[MSAL でのJavaのカスタム トークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/msal-java-token-cache-serialization)について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/msal-java-token-cache-serialization"} -->
## カスタム トークン キャッシュのシリアル化 (MSAL4j) - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/msal-java-token-cache-serialization
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: MSAL for Javaのトークン キャッシュをシリアル化する方法について説明します

アプリケーションのインスタンス間でトークン キャッシュを保持するには、シリアル化ロジックをカスタマイズする必要があります。 トークン キャッシュのシリアル化に関連するJavaクラスとインターフェイスは次のとおりです。

- [ITokenCache](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.itokencache): セキュリティ トークン キャッシュを表すインターフェイス。
- [ITokenCacheAccessAspect](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.itokencacheaccessaspect) : アクセスの前後にコードを実行する操作を表すインターフェイス。 `@Override`*beforeCacheAccess* と *afterCacheAccess* には、キャッシュのシリアル化とデシリアル化を担当するロジックを実装します。
- [ITokenCacheAccessContext](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.itokencacheaccesscontext) : トークン キャッシュにアクセスするコンテキストを表すインターフェイス。

トークン キャッシュのカスタム シリアル化の単純な実装を次に示します。

Warning

以下のサンプル コードではキャッシュ ストレージのライフサイクル全体が示されないため、運用環境にコピーして貼り付けないことを強くお勧めします。 トークン キャッシュのセキュリティとアクセスの要件を認識していることを確認します。

```java
static class TokenPersistence implements ITokenCacheAccessAspect {
String data;

TokenPersistence(String data) {
        this.data = data;
}

@Override
public void beforeCacheAccess(ITokenCacheAccessContext iTokenCacheAccessContext) {
        iTokenCacheAccessContext.tokenCache().deserialize(data);
}

@Override
public void afterCacheAccess(ITokenCacheAccessContext iTokenCacheAccessContext) {
        data = iTokenCacheAccessContext.tokenCache().serialize();
}
```

```java
// Loads cache from file
String dataToInitCache = readResource(this.getClass(), "/cache_data/serialized_cache.json");

ITokenCacheAccessAspect persistenceAspect = new TokenPersistence(dataToInitCache);

// By setting *TokenPersistence* on the PublicClientApplication, MSAL will call *beforeCacheAccess()* before accessing the cache and *afterCacheAccess()* after accessing the cache. 
PublicClientApplication app = 
PublicClientApplication.builder("my_client_id").setTokenCacheAccessAspect(persistenceAspect).build();
```

### 詳細情報

[Javaの MSAL を使用してトークン キャッシュからアカウントを取得および削除する](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/msal-java-get-remove-accounts-token-cache)方法について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/msal-logging-java"} -->
## Javaの MSAL でのエラーと例外のログ記録 - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/msal-logging-java
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: JAVAの MSAL でエラーと例外をログに記録する方法について説明します

Microsoft Authentication Library (MSAL) アプリは、問題の診断に役立つログ メッセージを生成します。 アプリでは、数行のコードでログ記録を構成し、詳細レベルと個人データと組織データをログに記録するかどうかをカスタム制御できます。 MSAL ログの実装を作成し、ユーザーが認証の問題がある場合にログを送信する方法を提供することをお勧めします。

### ログ記録のレベル

MSAL には、いくつかのレベルのログの詳細が用意されています。

- `LogAlways`: このログ レベルでは、レベル のフィルター処理は行われません。 すべてのレベルのログ メッセージがログに記録されます。
- `Critical`: 回復不能なアプリケーションまたはシステムのクラッシュ、または直ちに注意が必要な致命的な障害を示すログ。
- `Error`: 問題が発生し、エラーが生成されたことを示します。 問題のデバッグと特定に使用されます。
- `Warning`: エラーや失敗は必ずしも発生していませんが、診断と問題の特定を目的としています。
- `Informational`: MSAL は、必ずしもデバッグを目的としていない情報目的のイベントをログに記録します。
- `Verbose` (既定値): MSAL は、ライブラリの動作の詳細をログに記録します。

Note

すべての MSAL SDK ですべてのログ レベルを使用できるわけではありません。

### 個人データと組織データ

既定では、MSAL ロガーは機密性の高い個人データや組織データをキャプチャしません。 ライブラリには、個人データと組織データのログ記録を有効にするオプションが用意されています (これを行う場合)。

次のセクションでは、アプリケーションの MSAL エラー ログの詳細について説明します。

### Java ログ記録用の MSAL

Java用 MSAL を使用すると、アプリで既に使用しているログ ライブラリを使用できます。これは、[Java用の簡易ログ ファサード (SLF4J)](https://www.slf4j.org/) と互換性がある限りです。 Java用の MSAL では、[java.util.logging](https://docs.oracle.com/javase/7/docs/api/java/util/logging/package-summary.html)、[Logback](https://logback.qos.ch/)、[Log4j](https://logging.apache.org/log4j/2.x/) など、さまざまなログ フレームワークの単純な抽象化として SLF4J が使用されます。 SLF4J を使用すると、ユーザーはデプロイ時に目的のログ 記録フレームワークをプラグインし、デプロイ時に自動的に Logback にバインドできます。 MSAL ログがコンソールに書き込まれます。 この記事では、Spring Boot Web アプリケーションで logback フレームワークを使用して MSAL4J ログを有効にする方法について説明します。

1. ログを実装するには、`logback`に`pom.xml` パッケージを含めます。

    ```xml
    <dependency>
        <groupId>ch.qos.logback</groupId>
        <artifactId>logback-classic</artifactId>
        <version>1.2.3</version>
    </dependency>
    ```
2. `resources` フォルダーに移動し、`logback.xml`という名前のファイルを追加し、次のコードを挿入します。 これにより、コンソールにログが追加されます。 アペンダー `class` を変更して、任意のファイル、データベース、または任意のアペンダーにログを書き込むことができます。

    ```xml
    <?xml version="1.0" encoding="UTF-8"?>
    <configuration>
        <appender name="STDOUT" class="ch.qos.logback.core.ConsoleAppender">
            <encoder>
                <pattern>%d{HH:mm:ss.SSS} [%thread] %-5level %logger{36} - %msg%n</pattern>
            </encoder>
        </appender>
        <root level="debug">
            <appender-ref ref="STDOUT" />
        </root>    
    </configuration>
    ```
3. `logging.config` プロパティを、main メソッドの前の`logback.xml` ファイルの場所に設定します。 `MsalWebSampleApplication.java`に移動し、次のコードを `MsalWebSampleApplication` パブリック クラスに追加します。

    ```java
    @SpringBootApplication
    public class MsalWebSampleApplication {
    
        static { System.setProperty("logging.config", "C:\Users\<your path>\src\main\resources\logback.xml"); }
        public static void main(String[] arrgs) {
            // Console.log("main");
            // System.console().printf("Hello");
            // System.out.printf("Hello %s!%n", "World");
            System.out.printf("%s%n", "Hello World");
            SpringApplication.run(MsalWebSampleApplication.class, args);
        }
    }
    ```

テナントでは、Web アプリと Web API に対して個別のアプリ登録が必要になります。 アプリの登録と Web API スコープの公開については、ユーザーを [認証して Web API を呼び出す Web アプリの](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-app-call-api-overview)シナリオの手順に従います。

他のログ 記録フレームワークにバインドする方法については、 [SLF4J のドキュメントを参照してください](https://www.javadoc.io/doc/org.slf4j/slf4j-api/latest/index.html)。

#### 個人と組織の情報

既定では、MSAL ログは個人または組織のデータをキャプチャまたはログに記録しません。 次の例では、個人または組織のデータのログ記録は既定でオフになっています。

```java
PublicClientApplication app2 = PublicClientApplication.builder(PUBLIC_CLIENT_ID)
        .authority(AUTHORITY)
        .build();
```

クライアント アプリケーション ビルダーで `logPii()` を設定して、個人および組織のデータ ログを有効にします。 個人または組織のデータログを有効にする場合、アプリは機密性の高いデータを安全に処理し、規制要件に準拠する責任を負う必要があります。

次の例では、個人または組織のデータのログ記録が有効になっています。

```java
PublicClientApplication app2 = PublicClientApplication.builder(PUBLIC_CLIENT_ID)
        .authority(AUTHORITY)
        .logPii(true)
        .build();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/service-to-service-calls"} -->
## サービス間認証 - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/service-to-service-calls
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: Web API は、ユーザー アサーションを利用して、ユーザーの名前でトークンを取得できます。

Web API は、ユーザー アサーションを利用して、ユーザーの名前でトークンを取得できます。 Web API はユーザー操作を行うことができないため、Web API ("Web API #1" という名前) がユーザーの名前で別の Web API ("Web API #2" という名前) を呼び出す必要がある場合は、 [On Behalf Of OAuth 2.0 フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow)を使用する必要があります。

このフローは機密クライアント フローであるため、最初の Web API はクライアント資格情報 (クライアント シークレットまたは証明書) と `UserAssertion`を提供します。 最初の Web API はベアラー トークンを受け取り、それをMicrosoft Entra IDに送信します。これを`UserAssertion`に埋め込んで、ダウンストリームの 2 番目の Web API に別のトークンを要求します。

```java
// This is the confidential client application representing Web Api #1
ConfidentialClientApplication cca =
        ConfidentialClientApplication.builder(clientId, ClientCredentialFactory.create(CLIENT_SECRET)).
                authority(AUTHORITY).
                build();

// Create an UserAssertion with the access token received from the client application 
UserAssertion userAssertion = new UserAssertion(accessToken);

AuthenticationResult result =
        cca.acquireToken(
                OnBehalfOfParameters.builder(
                        Scope,             
                        userAssertion).
                        build()).
                        get();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/support-for-adfs"} -->
## ADFS のサポート - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/support-for-adfs
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: Windows Server の Active Directory フェデレーション サービス (AD FS) (AD FS) を使用すると、開発しているアプリケーションに OpenID Connect と OAuth 2.0 ベースの認証と承認を追加できます。

Windows Server の Active Directory フェデレーション サービス (AD FS) (AD FS) を使用すると、開発しているアプリケーションに OpenID Connect と OAuth 2.0 ベースの認証と承認を追加できます。 これらのアプリケーションは、AD FS に対してユーザーを直接認証できます。 詳細については、「 [開発者向け AD FS シナリオ」を](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/ad-fs-development)参照してください。

通常、AD FS に対して認証する方法は 2 つあります。

- MSAL はMicrosoft Entra IDに接続し、AD FS にフェデレーションします。
- MSAL は AD FS 機関に直接接続します。

MSAL4J では、これらの両方のフローがサポートされています。

### MSAL はMicrosoft Entra IDに接続し、AD FS にフェデレーションします

MSAL4J は、マネージド ユーザー (Microsoft Entra ID で管理されているユーザー) またはフェデレーション ユーザー (AD FS などの別の ID プロバイダーによって管理されているユーザー) をサインインさせるMicrosoft Entra IDへの接続をサポートしています。 MSAL4J は、ユーザーがフェデレーションされているという事実を知りません。 それについては、Microsoft Entra ID と通信します。

この場合に使用する権限は、通常の機関 (機関ホスト名 + テナント、共通、または組織) です。

#### フェデレーション ユーザーのトークンを対話形式で取得する

AuthorizationCodeParameters または DeviceCodeParameters を使用して AcquireToken を呼び出すと、ユーザー エクスペリエンスは通常次のようになります。

1. ユーザーが自分のアカウント ID を入力します。
2. Microsoft Entra IDには、"組織のページに移動する" というメッセージが簡単に表示されます。 ユーザーは、ID プロバイダーのサインイン ページにリダイレクトされます。 サインイン ページは通常、組織のロゴでカスタマイズされます。
3. このフェデレーション シナリオでサポートされている AD FS のバージョンは、AD FS v2、AD FS v3 (Windows Server 2012 R2)、AD FS v4 (AD FS 2016) です。

### MSAL が AD FS 機関に直接接続する

MSAL4J は、AD FS 2019 で直接認証するためのサポートを提供します。 この場合、クライアントの初期化時に、MSAL4J に ADFS 固有の機関 URL を指定できます。 権限の値は、 `https://adfs.contoso.com/adfs`のようになります。

### IntegratedWindowsAuthenticationParameters または UsernamePasswordParameters を使用した AcquireToken によるトークンの取得

IntegratedWindowsAuthenticationParameters または UsernamePasswordParameters で AcquireToken を使用してトークンを取得する場合、MSAL4J はユーザー名に基づいて連絡する ID プロバイダーを取得します。 MSAL4J は、ID プロバイダーに接続した後に SAML トークンを受け取ります。 その後、MSAL4J は JWT を取得するために、SAML トークンをユーザー アサーションとして（on-behalf-of フローと同様に）Microsoft Entra ID に提示します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/telemetry"} -->
## テレメトリの構成 - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/telemetry
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: コールバックを登録して、実行している認証フローからテレメトリを取得できます。

コールバックを登録して、実行している認証フローからテレメトリを取得できます。 コールバックを登録するには、まずテレメトリ イベントを受け取るメソッドを定義します。 テレメトリ イベントは、 `List<HashMap<String, String>>` として返送されます。

```java
public class Telemetry {
    private static List<HashMap<String,String>> eventsReceived = new ArrayList<>();

    public static class MyTelemetryConsumer {

        Consumer<List<HashMap<String, String>>> telemetryConsumer =
                (List<HashMap<String, String>> telemetryEvents) -> {
                    eventsReceived.addAll(telemetryEvents);
                    System.out.println("Received " + telemetryEvents.size() + " events");
                    telemetryEvents.forEach(event -> {
                        System.out.print("Event Name: " + event.get("event_name"));
                        event.entrySet().forEach(entry -> System.out.println("   " + entry));
                    });
                };
     }
}
```

次に、テレメトリ コンシューマーをクライアント アプリケーションに登録します。

```java
PublicClientApplication app = PublicClientApplication.builder(APP_ID)
        .authority(AUTHORITY)
        .telemetryConsumer(new MyTelemetryConsumer().telemetryConsumer)
        .build();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/advanced/using-wam-and-the-msal4jbrokers-package"} -->
## MSAL Javaでの Web アカウント マネージャーの使用 - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/using-wam-and-the-msal4jbrokers-package
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: Web アカウント マネージャー (WAM) は、認証ブローカーとして機能する Windows 10+ コンポーネントであり、ユーザーは外部 ID プロバイダーとMicrosoftで簡単に認証できます。

[Web アカウント マネージャー](https://learn.microsoft.com/ja-jp/windows/uwp/security/web-account-manager) (WAM) は、認証ブローカーとして機能する Windows 10+ コンポーネントであり、ユーザーは外部 ID プロバイダーとMicrosoftで簡単に認証できます。 MSAL Javaは、Java アプリケーションからネイティブ API にアクセスしようとする手間を省くために、アプリで WAM の使用を簡単に開始するための簡単な API を提供します。

### 開始する前に

まず、Azure portalを使用して Web アカウント マネージャーを使用するようにアプリケーションを構成する必要があります。 そのためには、アプリケーションに [WAM 互換のリダイレクト URI が](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-wam#redirect-uri)必要です。

次に、メインの `msal4j` パッケージに加えて、プロジェクトには新しい依存関係 [msal4j-brokers](https://mvnrepository.com/artifact/com.microsoft.azure/msal4j-brokers) が必要になります。 このパッケージには、MSAL Javaがユーザーに代わってネイティブ WAM API にアクセスするために必要なすべてのものが含まれています。

### アプリケーションでブローカーを有効にする方法

プロジェクトに依存関係として `msal4j` して `msal4j-brokers` すると、次の 2 つの重要なクラスと 1 つの重要なパラメーターを見つけることができます。

- msal4j における IBroker は、MSAL Java に既にあるものと同様の acquireToken API を備えたインターフェイスです
- `msal4j-brokers` 内の[Broker](https://github.com/AzureAD/microsoft-authentication-library-for-java/blob/dev/msal4j-brokers/src/main/java/com/microsoft/aad/msal4jbrokers/Broker.java)。これは IBroker を実装し、WAM とやり取りする基盤となるコードへのアクセスを提供します。
- msal4j の  ビルダーの`PublicClientApplication` パラメーター。これを使用して、使用する IBroker 実装を MSAL Java指定できます。

アプリケーションで WAM の使用を開始するには、単に `Broker` のインスタンスを `broker` の `PublicClientApplication` パラメーターに渡す必要があります。

```java
//Create broker, indicating that you want it to be used when the app is running on a Windows OS
Broker broker = new Broker.Builder().supportWindows(true).build();

PublicClientApplication pca = PublicClientApplication.builder(clientId)
        .authority(authority)
        .broker(broker) //Add the broker when creating your PublicClientApplication
        .build();
```

そして、それはそれです。 ブローカーが設定されると、MSAL Javaの既存の acquireToken API のいずれかを呼び出すたびに、指定したブローカー (この場合は WAM 用) の使用が試行されます。

### Limitations

すべてのプラットフォームが WAM をサポートしているわけではありません。現在、MSAL Javaでは Windows 上の WAM のみがサポートされています。 WAM がサポートされていない OS でアプリケーションが実行されている場合、MSAL Javaは警告をログに記録し、従来の認証フローにフォールバックします。

さらに、WAM では特定のシナリオのみがサポートされます。 現在サポートされているのはパブリック クライアント シナリオのみで、これらの認証フローに対してのみサポートされています。

| 認証フロー | サポートされている | メモ |
| --- | --- | --- |
| 静か | はい | キャッシュされたトークンを取得する既存の MSAL Java動作と、既定の OS アカウントを使用してサイレント サインインを試行する新しい動作の両方をサポートします |
| Interactive | はい | WAM は現在、ブラウザー タブを開くのではなく、ユーザーが資格情報を入力できる UI ウィンドウをポップアップ表示し、そのウィンドウをユーザーに適切に表示するには、要求の一部としてアプリケーションの [ウィンドウ ハンドルを指定](https://github.com/AzureAD/microsoft-authentication-library-for-java/blob/7b64feac207fb67aeaa21e1bb19d2a3d37f1c359/msal4j-sdk/src/main/java/com/microsoft/aad/msal4j/InteractiveRequestParameters.java#L103) する必要があります。 アプリケーションがコンソール ベースの場合は、ウィンドウ ハンドルを検出できる必要があります。ただし、アプリケーションに複数のカスタム UI 要素が含まれている場合は、問題を回避するためにウィンドウ ハンドルを指定する必要があります (他のウィンドウの背後にポップアップが表示される、関連のない UI 要素がブロックされるなど)。 |
| ユーザー名/パスワード | はい | このフローは、近い将来 MSAL Javaで非推奨になる可能性があり、msal4j-brokers では既に非推奨としてマークされています |

### ログ記録と例外

MSAL Java の API は単純ですが、基になる機能は、いくつかのJavaおよびネイティブ パッケージによって処理されます。

例外とエラーは、このチェーンのどの部分からも発生する可能性があります。ただし、MSAL Javaは、可能な限りログと例外にコンテキストを追加しようとします。

MSAL Javaは、操作するネイティブ API からログを転送して WAM にアクセスすることもできます。この動作は切り替えることができます。

```java
Broker broker = ...;

//Allow MSAL to forward all logs from WAM
broker.enableBrokerLogging(true);

//Allow PII to appear in WAM logs
broker.enableBrokerPIILogging(true);
```

既定では、MSAL Javaはこれらのログを転送しないため、非常に詳細になり、デバッグ時に主に役立ちます。

### 追加の詳細

注: このセクションは WAM または msal4j-brokers を使用するために必要ではなく、関係するすべてのコンポーネントで明確さと背景を追加することを目的としたものです。

ブローカーを有効にする API は非常に単純ですが、この機能を提供するために多くのパッケージが使用されます。

- [msal4j-brokers](https://mvnrepository.com/artifact/com.microsoft.azure/msal4j-brokers) - 基本的に、msal4j と javamsalruntime の間の薄いレイヤー。msal4j からの要求と javamsalruntime からの結果の間の変換を処理することを意味します
- [javamsalruntime](https://mvnrepository.com/artifact/com.microsoft.azure/javamsalruntime) - [JNA](https://mvnrepository.com/artifact/com.microsoft.azure/javamsalruntime) を使用してネイティブ コードを呼び出し、Javaクラスと変数を C#/C++ に変換し、その逆を行うJava プロジェクト
- MSALRuntime - WAM とその他の多くの機能、および最終的には他の認証ブローカーにアクセスするための API を提供する C++/C# プロジェクト。 このプロジェクトは、javamsalruntime が JNA を介して呼び出す dll パッケージを生成し、msal4j ブローカーがサポートできるシナリオの最終的な決定者です
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/build/fiddler"} -->
## MSAL Javaでの Fiddler の使用 - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/build/fiddler
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: MSAL4J を Fiddler などのプロキシと共に使用して、要求と応答をデバッグできます。

MSAL4J を [Fiddler](https://www.telerik.com/fiddler) などのプロキシと共に使用して、要求と応答をデバッグできます。

### 1. キーストア ファイルを設定する

- Fiddler から、ツール -&gt; オプション -&gt; HTTPS -&gt; アクション ボタンを使用してFiddlerRoot.cerをデスクトップにエクスポートします
- 管理者としてコマンド プロンプトを開く
- JDK の keytool を実行してキーストアを作成する

`<JDK_HOME>\bin\keytool.exe -import -file C:\Users\<username>\Desktop\FiddlerRoot.cer^ -keystore FiddlerKeystore -alias Fiddler`

- キーストアのパスワードを入力します。 後で必要になるので、このことを忘れないでください。

### 2a. IntelliJ を設定する

- IntelliJ で、実行/デバッグ構成を開きます
- "Fiddler Trace" という名前の新しいデバッグ構成を作成する
- 次の VM オプションを追加します。

`-DproxySet=true -DproxyHost=127.0.0.1 -DproxyPort=8888 -Djavax.net.ssl.trustStorePassword="yourpassword" -Djavax.net.ssl.trustStore="path\to\keystore\FiddlerKeystore"`

#### 2b. Eclipse を設定する

- Eclipse で、[Run -&gt; Run Configurations]\(実行-実行構成\) を開きます
- 使用する実行構成を選択します
- [引数] タブを選択する
- 次の引数を追加します。

`-DproxySet=true -DproxyHost=127.0.0.1 -DproxyPort=8888 -Djavax.net.ssl.trustStore="path\to\keystore\FiddlerKeystore" -Djavax.net.ssl.trustStorePassword="yourpassword"`
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/build/known-issues"} -->
## 既知の問題 - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/build/known-issues
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: このページでは、MSAL4J が依存している依存関係やサービスに見られる問題など、MSAL4J の外部に存在する既知の問題と、それらの問題が解決されるまで使用する可能性のある回避策について説明します。

このページでは、MSAL4J が依存している依存関係やサービスに見られる問題など、MSAL4J の外部に存在する既知の問題と、それらの問題が解決されるまで使用する可能性のある回避策について説明します。

### B2C

#### B2C 使用時にアクセス トークンが見つからない

原因: MSAL4J には、 [OpenID Connect](https://openid.net/specs/openid-connect-core-1_0.html#TokenResponse) と [OAuth 2.0](https://tools.ietf.org/html/rfc6749#section-4.1.4) の仕様に従って、承認サーバーが有効な要求への応答で常にアクセス トークンを返すという前提があります。 ただし、カスタム スコープが要求に含まれている場合にのみ B2C サービスが [アクセス トークンを返](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/openid-connect#get-a-token) すので、特定の B2C フロー シナリオでは MSAL4J で例外が発生します。

回避策: B2C 側でこの問題が解決されるまでは、トークン要求にカスタム スコープを含めることで、MSAL4J の例外を回避できます。 B2C ドキュメントでは、アプリケーション [のクライアント ID をスコープとして使用することをお勧めします](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/openid-connect#get-a-token) 。

詳細については [、この問題](https://github.com/AzureAD/microsoft-authentication-library-for-java/issues/140) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/build/maven"} -->
## Maven を使用したビルド - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/build/maven
- Service: msal / msal-java
- Article date: 2024-01-27
- Summary: maven を使用してビルドできるようにするには、Javaと Maven の作業インストールが必要です。

maven を使用してビルドできるようにするには、[Java](https://www.oracle.com/technetwork/java/javase/downloads/index.html)と Maven の作業インストールが必要[です](https://maven.apache.org/download.cgi)。

Javaと Maven を正常にインストールしたら、microsoft-authentication-library-for-java リポジトリを複製します。

シェルまたはコマンド ラインから:

- `$ git clone https://github.com/AzureAD/microsoft-authentication-library-for-java.git`
- `$ cd microsoft-authentication-library-for-java`

次に、以下を実行します。

- `mvn clean`
- `mvn package`

これで、 `msal4j-x.x.x.jar`を含む "ターゲット" ディレクトリが作成されます。

インストールするには、次のコマンドを実行します。

- `mvn install -DskipITs`

### テストの実行

プロジェクトのテスト スイートを実行するには、次のコマンドを実行します。

- `mvn test`
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/getting-started/acquiring-tokens"} -->
## トークンを取得する - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/acquiring-tokens
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: 一般にトークンを取得する方法は、アプリケーションの種類 (パブリック クライアント アプリケーション (デスクトップ/モバイル) または機密クライアント アプリケーション (Web アプリ、Web API、Windows サービスなどのデーモン アプリケーション) によって異なります。

[Javaシナリオの MSAL](https://learn.microsoft.com/ja-jp/entra/msal/java/#msal-java-scenarios) で説明したように、トークンを取得する方法は多数あります。 一部では、Web ブラウザーを介したユーザー操作が必要です。 一部はユーザーの操作を必要としません。

一般にトークンを取得する方法は、アプリケーションの種類 (パブリック クライアント アプリケーション (デスクトップ/モバイル) または機密クライアント アプリケーション (Web アプリ、Web API、Windows サービスなどのデーモン アプリケーション) によって異なります。

### 前提条件

MSAL4J でトークンを取得する前に、[クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/client-applications)をインスタンス化してください

### トークンの取得方法

各トークン取得方法の MSAL4J コード使用法の詳細については、以下のトピックに従ってください。

#### パブリック クライアント アプリケーション

- [システム ブラウザーを使用して対話形式でトークンを](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/acquiring-tokens-interactively)取得する
- [ユーザーが承認](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/acquiring-tokens-with-authorization-codes)要求 URL を使用してサインインした後、承認コードによってトークンを取得します。
- [ユーザー名とパスワード](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token?tabs=java#username--password)を使用してトークンを取得することもできます。(このフローは非推奨になりました)
- Windowsマシンで実行され、ドメインまたはMicrosoft Entra IDに参加しているアプリケーションの場合は、[統合Windows認証 (IWA)](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/integrated-windows-authentication) を利用して、トークンをサイレントで取得できます。
- 最後に、Web ブラウザーがないデバイスで実行されているアプリケーションの場合は、 [デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/device-code-flow)を通じてトークンを取得できます。これにより、ユーザーに URL とコードが提供されます。 ユーザーは別のデバイス上の Web ブラウザーに移動し、コードを入力してサインインした後、Microsoft Entra IDブラウザーのないデバイスにトークンを返します。

#### 機密クライアント アプリケーション

- ユーザーではなく、**クライアント資格情報**を使用して、[アプリケーション自体として](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/client-credentials)トークンを取得します。 たとえば、ユーザーをバッチ処理し、同期ツールなどの特定のユーザーを処理しないアプリなどです。
- Web Apps または Web API が**ユーザーに代わって別のダウンストリーム Web API を呼び出す**場合は、[On Behalf Of フロー](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/service-to-service-calls)を使用して、ユーザー アサーション（たとえば SAML や JWT トークン）に基づくトークンを取得します。
- **ユーザーの名前の Web アプリの場合**は、承認要求 URL を介してユーザーがサインインできるようにした後、承認 [コード](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-app-call-api-acquire-token?tabs=java) によってトークンを取得します。 これは通常、OpenID Connect を使用してユーザーがサインインできるアプリケーションで使用されるメカニズムですが、この特定のユーザーの Web API にアクセスしたいと考えています。

### MSAL4J はトークンをキャッシュします

パブリック クライアント アプリケーションと社外秘クライアント アプリケーションの両方で、MSAL はトークン キャッシュを保持し、アプリケーションは他の手段の前に最初にキャッシュからトークンを取得する必要があります ( [クライアント資格情報](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/client-credentials)の場合は、キャッシュ自体を調べます)。 トークンの取得に [推奨されるパターン](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token?tabs=java) を見てみましょう。

キャッシュを利用できるようにするには、アプリケーションで [トークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/msal-java-token-cache-serialization)をカスタマイズする必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/getting-started/acquiring-tokens-interactively"} -->
## MSAL Javaで対話形式でトークンを取得する - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/acquiring-tokens-interactively
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: MSAL Javaでは、システム OS ブラウザーを使用してパブリック クライアントで対話形式でトークンを取得できます。

### システム ブラウザー

MSAL では、システム ブラウザーを使用してパブリック クライアントで対話形式でトークンを取得できます。 既定では、MSAL は別のプロセスとしてシステム ブラウザーを起動し、ユーザーを承認 URL に誘導し、承認応答をインターセプトします。 対話型要求の パラメーターを構成することで、ブラウザー ウィンドウを開く方法や承認後にユーザーに表示される内容など、`SystemBrowserOptions`できます。

MSAL は `http://localhost:port` をリッスンし、ユーザーの認証が完了したときに機関が送信するコードをインターセプトします。 MSAL は、ユーザーが移動したかどうか、または単にブラウザーを閉じるかどうかを検出できません。 この手法を使用するアプリでは、タイムアウトを定義することをお勧めします。 パスワードの変更または 2FA の実行を求めるメッセージが表示される場合は、少なくとも数分のタイムアウトを考慮することをお勧めします。

### 既定の OS ブラウザーを使用する方法

アプリの登録時に、リダイレクト URI として `http://localhost` を構成します。 B2C の場合は、特定のポート `http://locahost:port`を登録する必要があります。

```java
PublicClientApplication publicClientApplication =
        PublicClientApplication
                .builder(CLIENT_ID)
                .authority(AUTHORITY)
                .build();

InteractiveRequestParameters parameters = InteractiveRequestParameters
        .builder(new URI("http://localhost"))
        .scopes(scope)
        .build();

IAuthenticationResult result = publicClientApplication.acquireToken(parameters).join();
```

### エクスペリエンスのカスタマイズ

MSAL は、既定のシステム ブラウザー (使用可能な場合) をユーザー コンピューターで開こうとします。 独自の実装を提供することで、このロジックをカスタマイズできます。 `OpenBrowserAction`

- `OpenBrowserAction` を実装する
- カスタムアクションを `SystemBrowserOptions` に渡す

```java
class CustomOpenBrowserAction implements OpenBrowserAction {
    @Override
    public void openBrowser(URL url){
            //Custom logic to open URL 
    }
}

SystemBrowserOptions options =  
        SystemBrowserOptions
                .builder()
                .openBrowserAction(new CustomOpenBrowserAction())
                .build();
```

認証後にユーザーに表示される HTML メッセージをカスタマイズしたり、認証後にユーザーをリダイレクトする URL を指定したりすることもできます。

```java
SystemBrowserOptions options =  
        SystemBrowserOptions
                .builder()
                .htmlMessageSuccess("CUSTOM_HTML_HERE")
                .htmlMessageError("CUSTOM_HTML_HERE")
                .build();
// OR

SystemBrowserOptions options =
        SystemBrowserOptions
                .builder()
                .browserRedirectSuccess(new URI("http://localhost:port"))
                .browserRedirectError(new URI ("http://localhost:port"))
                .build();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/getting-started/acquiring-tokens-with-authorization-codes"} -->
## 承認コードを使用してトークンを取得する - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/acquiring-tokens-with-authorization-codes
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: 認証コード フローは、認証時にユーザーが Microsoft Entra STS と対話する必要がある場合に適しています。

認証コード フローは、認証時にユーザーが Microsoft Entra STS と対話する必要がある場合に適しています。 このようなケースの 1 つは、ユーザーが OpenID Connect を使用して Web アプリケーション (Web サイト) にログインする場合です。 Web アプリケーションは、Web API のトークンを取得するために使用できる承認コードを受け取ります。

承認コードの要求は開発者に委任されます。 承認コードを要求する方法については、承認 [コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)を参照してください。 ユーザーが資格情報を入力する承認コード URL を作成するには、[承認コード URL ビルダー](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/authorization-code-url-builder)を使用できます。

### コードスニペット

```java
PublicClientApplication pca = new PublicClientApplication.Builder(APP_ID)
        .authority(AUTHORITY)
        .build();

IAuthenticationResult result = pca.acquireToken(AuthorizationCodeParameters
        .builder(authCode, new URI(REPLY_URL))
        .scopes(scope)
        .build())
        .get();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/getting-started/acquiring-tokens-with-username-and-password"} -->
## ユーザー名とパスワードを使用してトークンを取得する - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/acquiring-tokens-with-username-and-password
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: MSAL4J では、パブリック クライアント アプリケーションのユーザー名とパスワード のフローがサポートされます。

Warning

セキュリティ リスクのため、リソース所有者パスワード資格情報 (ROPC) フローは非推奨になりました。 Microsoft では、より安全な認証フローを使用することをお勧めします。 [ROPC から移行](https://aka.ms/msal-ropc-migration)する方法に関する公式ガイダンスに従ってください。

MSAL4J では、パブリック クライアント アプリケーションのユーザー名とパスワード のフローがサポートされます。 一般に、Microsoftは、他のフローよりも安全性が低いため、ユーザーに使用するよう勧めるものではありません。また、条件付きアクセスと互換性がありません。これは、リソースに条件付きアクセスが必要な場合、トークンを取得するための呼び出しは、対話型フローではないことを考えると失敗します (STS には、複数要素認証を行う必要があることをユーザーに伝えるダイアログを表示する機会がありません)。

Windowsドメイン参加済みマシンでトークンをサイレントモードで取得するための推奨フローは、[統合Windows認証です](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/integrated-windows-authentication)。 それ以外の場合は、[デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/device-code-flow)を使用することもできます

Note

これは場合によっては便利ですが (DevOps シナリオ)、独自の UI を提供する対話型シナリオでユーザー名/パスワードを使用する場合は、そこから離れる方法を実際に検討する必要があります。 ユーザー名/パスワードを使用すると、次のような多くのことがあきらめられます。

- 現代のアイデンティティの中核原則: パスワードはフィッシングされ、リプレイされる。 これは、インターセプトできる共有シークレットのこの概念があるためです。 これはパスワードレスと互換性がありません。
- MFA を実行する必要があるユーザーはサインインできません (操作がないため)
- ユーザーはシングル サインオンを実行できません

```java
final String AUTHORITY;
final String APP_ID;
String userName;
String password;
List<String> scopes;

PublicClientApplication pca = new PublicClientApplication.Builder(APP_ID).
        authority(AUTHORITY).
        build();

UserNamePasswordParameters paramaters = 
                UserNamePasswordParameters.builder(
                    scopes,
                    userName,
                    password.toCharArray()).build();

IAuthenticationResult result = pca.acquireToken(parameters).get();
```

この許可の使用を避けたい理由の詳細については、パスワードを[過去のものにするためにMicrosoftが取り組んでいる](https://news.microsoft.com/features/whats-solution-growing-problem-passwords-says-microsoft/)理由について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/getting-started/client-applications"} -->
## クライアント アプリケーション - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/client-applications
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: MSAL Javaを使用してクライアント アプリケーションの構成を開始する方法。

### アプリケーションをインスタンス化する

#### 前提条件

MSAL4J を使用してアプリをインスタンス化する前に、次の手順を実行します。

1. 使用可能なクライアント アプリケーションの種類 ( [パブリック クライアント アプリケーションと機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications)) について説明します。
2. アプリケーションをMicrosoft Entra IDに[登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)する必要があります。 したがって、次のことが分かります。
    - その `clientID` (GUID を表す文字列)
    - アプリケーションの ID プロバイダー URL (インスタンスという名前) とサインイン対象ユーザー。 これら 2 つのパラメーターは、総称して機関と呼ばれます。
    - おそらく、自分の組織専用の基幹業務アプリケーション (シングルテナント アプリケーションとも呼ばれます) を作成している場合の `TenantID`
    - 機密クライアント アプリ、そのアプリケーション シークレット (`clientSecret` 文字列) または証明書の場合
    - Web アプリの場合は、ID プロバイダーがセキュリティ トークンを使用してアプリケーションに連絡する `redirectUri` も設定します。

#### パブリック クライアント アプリケーションをインスタンス化する

```java
String PUBLIC_CLIENT_ID;
String AUTHORITY;

PublicClientApplication app = 
    PublicClientApplication
        .builder(PUBLIC_CLIENT_ID)
        .authority(AUTHORITY)
        .build();
```

#### Confidential Client アプリケーションをインスタンス化する

[クライアント資格情報](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/client-credentials)の説明に従って、シークレットまたは証明書が必要です。

シークレットがある場合:

```java
String PUBLIC_CLIENT_ID;
String AUTHORITY;
String CLIENT_SECRET;

IClientCredential credential = ClientCredentialFactory.createFromSecret(CLIENT_SECRET);
ConfidentialClientApplication app = 
    ConfidentialClientApplication
        .builder(PUBLIC_CLIENT_ID, credential)
        .authority(AUTHORITY)
        .build();
```

証明書がある場合:

```java
String PUBLIC_CLIENT_ID;
String AUTHORITY;
PrivateKey PRIVATE_KEY;  
X509Certificate PUBLIC_KEY;

IClientCredential credential = ClientCredentialFactory.createFromCertificate(PRIVATE_KEY, PUBLIC_KEY);
ConfidentialClientApplication app = 
    ConfidentialClientApplication
        .builder(PUBLIC_CLIENT_ID, credential)
        .authority(AUTHORITY)
        .build();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/getting-started/client-credentials"} -->
## MSAL Javaのクライアント資格情報 - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/client-credentials
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: MSAL Javaでは、アプリケーション シークレットと証明書という 2 種類のクライアント資格情報がサポートされています。

MSAL4J には、次の 3 種類のクライアント シークレットがあります。

- アプリケーション シークレット
- 証明書
- クライアント アサーション

### MSAL4J のアプリケーション シークレットを使用したクライアント資格情報

Microsoft Entra IDを使用して機密クライアント アプリケーションを登録すると、クライアント シークレット (アプリケーション パスワードの一種) が生成されます。 クライアントが独自の名前でトークンを取得する場合、次のようになります。

- `IClientCredential`を使用して`ClientCredentialFactory`を作成し、文字列にする必要があるクライアント シークレットを渡します。

```java
String CLIENT_SECRET; 
IClientCredential credential = ClientCredentialFactory.createFromSecret(CLIENT_SECRET)
```

### 証明書を使用したクライアント資格情報

この場合、アプリケーションがMicrosoft Entra IDに登録されると、証明書の公開キーがアップロードされます。 クライアント アプリケーションがトークンを取得しようとする場合は

- `IClientCredential`を使用して`ClientCredentialFactory`を作成し、公開キーと秘密キーの両方または pkcs12 の InputStream を渡します

```java
PrivateKey privateKey;  
X509Certificate publicKey;  
IClientCredential credential = ClientCredentialFactory.createFromCertificate(privateKey, publicKey)
```

または

```java
InputStream inputStream;  
String password;  
IClientCredential credential = ClientCredentialFactory.create(inputStream, password)
```

- 次に、機密クライアント アプリケーションを作成し、クライアント資格情報を渡します。

```java
ConfidentialClientApplication app =
                    ConfidentialClientApplication.builder(
                        CLIENT_ID,
                        credential)
                .build();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/getting-started/device-code-flow"} -->
## デバイス コード フロー - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/device-code-flow
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: Microsoft Entra ID による対話型認証には Web ブラウザーが必要です。 ただし、Web ブラウザーを提供しないデバイスやオペレーティング システムの場合、デバイス コード フローを使用すると、ユーザーは別のデバイス (別のコンピューターや携帯電話など) を使用して対話形式でサインインできます。

Microsoft Entra ID による対話型認証には Web ブラウザーが必要です。 ただし、Web ブラウザーを提供しないデバイスやオペレーティング システムの場合、デバイス コード フローを使用すると、ユーザーは別のデバイス (別のコンピューターや携帯電話など) を使用して対話形式でサインインできます。 アプリケーションは、デバイス コード フローを使用して、特にこれらのデバイス/OS 用に設計された 2 段階のプロセスを通じてトークンを取得します。 このようなアプリケーションの例としては、IoT で実行されているアプリケーションや、Command-Line ツール (CLI) などがあります。

一般的なデバイス コード フローは、次の手順に従います。

1. ユーザー認証が必要な場合は常に、アプリによってユーザーのコードが提供されます。 ユーザーは、インターネットに接続されたスマートフォンなどの別のデバイスを使用して URL (たとえば、 `https://microsoft.com/devicelogin`) に移動し、コードを入力するように求められます。 これにより、Web ページは通常の認証エクスペリエンスを通じてユーザーを誘導します。これには、必要に応じて同意プロンプトと多要素認証が含まれます。
2. 認証が成功すると、コマンド ライン アプリはバック チャネルを介して必要なトークンを受け取り、それらを使用して必要な Web API 呼び出しを実行します。

### 制約

- デバイス コード フローは、パブリック クライアント アプリケーションでのみ使用できます
- `PublicClientApplication`で渡される権限は、次のいずれかのオプションとして構成する必要があります。
    - `https://login.microsoftonline.com/{tenant}/` の形式のテナント。ここで、`tenant` はテナント ID を表す GUID、またはテナントに関連付けられたドメインのいずれかです。
    - すべての勤務先または学校のアカウント (`https://login.microsoftonline.com/organizations/`)

>
> Microsoft個人アカウントは、Azure AD v2.0 エンドポイントでまだサポートされていません (`/common`または`/consumers`テナントを使用することはできません)。

### コードスニペット

```java
PublicClientApplication app = PublicClientApplication.builder(PUBLIC_CLIENT_ID)
        .authority(AUTHORITY)
        .build();

Consumer<DeviceCode> deviceCodeConsumer = (DeviceCode deviceCode) -> {
    System.out.println(deviceCode.message());
};

CompletableFuture<IAuthenticationResult> future = app.acquireToken(
        DeviceCodeFlowParameters.builder(scope, deviceCodeConsumer).build());

future.handle((res, ex) -> {
    if(ex != null) {
        System.out.println("message - " + ex.getMessage());
        return "Unknown!";
    }
    System.out.println("Access Token - " + res.accessToken());
    System.out.println("ID Token - " + res.idToken());
    return res;
});

future.join();
```

### 追加情報

デバイス コード フローの詳細を確認する場合:

- [OAuth 標準 - デバイスフロー](https://tools.ietf.org/html/draft-ietf-oauth-device-flow-07#section-3.4)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/getting-started/faq"} -->
## よく寄せられる質問 - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/faq
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: MSAL Javaについてよく寄せられる質問がいくつかあります。

### MSAL4J スコープ

#### MSAL の主な機能は何ですか?

クライアント アプリケーションが保護されたリソースにアクセスするためのセキュリティ トークン サービス (STS) からトークンを取得する。

#### MSAL4J とは

MSAL は、多くのプログラミング言語とプラットフォームで使用できます。 MSAL4J は、Java仮想マシン上で実行されるすべてのアプリケーションで使用するように設計されています。

#### トークンの取得に関して MSAL はどのような標準プロトコルに従いますか?

MSAL は、OAuth2 プロトコルのカスタム バージョンを実装しています。 また、一部の特定のシナリオでは、内部的に他のプロトコル (WS-Trustなど) を使用する場合があります。

#### MSAL は、OAuth2 プロトコルを使用したトークン取得用の一般的なライブラリですか?

No. MSAL は、Microsoft Entra ID、Active Directory フェデレーション サービス (AD FS) (ADFS)、および B2C Azure Active Directory用のクライアント ライブラリです。 一般的な OAuth2 プロトコル 仕様の拡張機能と見なされ、他の STS ではサポートされていない、ADAL に必要な "リソース" などのカスタム概念がいくつかあります。

### APIの拡大

#### コンストラクターに false を渡して権限の検証をオフにする必要がありますか?

どの種類の当局者と話をするかによって異なります。 ADFS の場合、ADFS は現在機関の検証をサポートしていないため、false を渡す必要があります。 Microsoft Entra IDの場合でも、false を渡すオプションがありますが、特に第三者から権限のアドレスを取得する場合は true にすることをお勧めします (例: 401 チャレンジ)。 これは、アプリケーションとユーザーが悪意のあるエンドポイントにリダイレクトされて資格情報を入力しないように保護するためです。

#### AcquireToken のどのオーバーロードを呼び出すべきですか?

使用するクライアント アプリケーションの種類と、トークンが必要なシナリオによって異なります。 [トークンの取得](https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/acquiring-tokens)に関する記事に記載されているガイダンスを参照してください。

### Debugging

#### MSAL を使用できない一般的な理由は何ですか?

MSAL の問題には、さまざまな理由が考えられます。 一般的な原因は次のとおりです。

1. コンピューターに接続の問題があります。
2. アプリケーション/ユーザーが Microsoft Entra ID または ADFS で正しく構成されていません。
3. タスクに不適切な API を使用しています (MSAL には、AcquireToken メソッドに似たオーバーロードがいくつかあります)。
4. MSAL にバグがあります。 はい。これは常に可能です。 上記のどの項目もエラーの原因でないと確信している場合は、Microsoft に報告してください。バグが存在する場合は調査および修正します。

#### ADAL で問題を診断するために使用できるツールは何ですか?

使用できる診断ツールがいくつかあります。

1. MSAL サンプル: 最初の最適なツールは、MSAL と共に公開されたサンプルのセットです ([ライブラリ リポジトリ内](https://github.com/AzureAD/microsoft-authentication-library-for-java/tree/dev/msal4j-sdk/src/samples)と[、AzureSamples GitHub組織](https://github.com/AzureSamples)で利用可能なサンプルが投稿されています)。 アプリケーションに最も近いサンプルを見つけて、コンピューター上でダウンロードして実行してみてください。 サンプルが正常に動作する場合は、アプリケーション内のサンプル アプリと同じ手順に従う必要があります。
2. MSAL 診断ログ: ログ記録を有効にすることができます。 これにより、MSAL の内部ステップに関する情報を含むいくつかのログが書き込まれます。 ログを分析して問題を見つけることができます。 また、MSAL チームに問い合わせる場合は、分析に役立つログを送信する必要があります。 MSAL ログを有効にする方法の手順については[、公式ドキュメントを参照してください](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/msal-logging-java)。
3. ネットワーク トレース: MSAL がサーバーと行うすべての http 通信を記録するために [Fiddler などのツールを使用](https://learn.microsoft.com/ja-jp/entra/msal/java/build/fiddler) します。 Fiddler の使用は、Windowsデスクトップ コンピューターでは特に簡単です。 問題の診断に関与している場合は、ネットワーク トレース ファイルを MSAL チームと共有してください。

#### MSAL からどのような種類のエラーが例外として返され、どのような種類がユーザーに報告されますか?

ほとんどのエラーは、例外の形式で MSAL から返されます。ただし、MSAL がブラウザー コントロールにエラーを表示するケースは限られています。 これらのケースは、クライアントを検証できない場合や、機関サーバーに到達できない場合に発生します。

#### MSAL には、内部に何らかの再試行ロジックがありますか?

No. 操作が失敗した場合、MSAL は例外を介してエラーを報告します。 例外には、エラー コードと、機関からエラーが返された場合の状態コードも含まれます。 このような場合は、例外の状態コード (主に応答の http 状態コードを反映) を調べて、再試行するかどうかを決定するのは開発者の仕事です。 通常、502 は再試行を保証する状態コードです。

### MSAL リリースモデル

#### MSAL はどのくらいの頻度で新しいバージョンをリリースしますか?

事前に決定されたスケジュールはありません。 Microsoft では、バグを修正し、お客様のブロックを解除するために、サービス リリースを非常に定期的に公開しようとします。 メジャー リリースには通常時間がかかり、メジャー バージョンの一般提供前にいくつかのプレビュー バージョンがリリースされます。

#### MSAL バージョンの互換性モデルは何ですか?

目標は、メジャー バージョン内で下位互換性を維持することです。 そのため、バグの修正やサービス リリースの新機能の追加のみを試みます (マイナー バージョンが増加します)。 ただし、メジャー バージョン間の互換性の保証はありません。 特定のプラットフォームまたはシナリオのサポートを追加または削除する場合があるため、運用環境のコードに切り替える前に、変更の範囲を完全に理解し、新しいバージョンを完全にテストすることをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/getting-started/using-the-acquired-token-to-call-a-protected-web-api"} -->
## 取得したトークンを使用して保護された API を呼び出す - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/using-the-acquired-token-to-call-a-protected-web-api
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: MSAL4J で取得したトークンを使用して、セキュリティで保護された API を呼び出す方法。

### トークンの使用

トークンを取得することはそれ自体の目標ではありません。 これは、保護された API を呼び出すために必要な手順です。 トークンは、Web API にアクセスするために使用する必要があります。 これを行う方法は、Authorization ヘッダーを "Bearer" に設定し、その後にスペースを続けてアクセス トークンを設定することです。

### アクセス トークンを使用して保護された Web API を呼び出す

次のコードは、HttpURLConnection を使用して Web API を直接呼び出す方法を示しています。 アクセス トークン (DocumentDb など) のみを必要とし、ヘッダーの詳細を管理するライブラリを使用することもできます。 実際には、使用するライブラリに応じてコードが変更される場合があります。

```java
HttpURLConnection conn = (HttpURLConnection) url.openConnection();
conn.setRequestProperty("Authorization", "Bearer " + accessToken);
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/java/getting-started/why-use-msal4j"} -->
## MSAL4J を使用する理由 - Microsoft Authentication Library for Java

- Source: https://learn.microsoft.com/ja-jp/entra/msal/java/getting-started/why-use-msal4j
- Service: msal / msal-java
- Article date: 2024-02-27
- Summary: MSAL4J を使用してユーザーを認証するタイミングを決定します。

Java 用 Microsoft Authentication Library (msAL for Javaまたは MSAL4J) を使用すると、開発者は**セキュリティで保護された Web API を呼び出すために[トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary#security-token)を取得できます**。 これらの Web API には、Microsoft Graph、他のMicrosoft API、サード パーティの Web API、または独自の Web API が含まれます。

### 複数のアプリケーション アーキテクチャ

MSAL for Javaでは、次のようなすべての可能なアプリケーション トポロジがサポートされます。

- ユーザーの名前で API (Microsoft Graph など) を呼び出す[ネイティブ クライアント](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary#native-client) (デスクトップ アプリケーション)。
- デーモン/サービスまたは [Web クライアント](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary#web-client)（Web アプリ/Web API）が、ユーザーに代わって、またはユーザーなしで、Microsoft Graph などの他の API を呼び出す。

MSAL4J は、JavaScript でのみサポートされている [ユーザー エージェント ベースのクライアント](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary#user-agent-based-client)をサポートしていません。

サポートされているシナリオの詳細については、 [入門セクションを](https://learn.microsoft.com/ja-jp/entra/msal/java/#msal-java-scenarios)参照してください。

### 汎用ライブラリに対する MSAL4J の値

MSAL4J はトークン取得ライブラリです。 シナリオに応じて、トークンを取得するさまざまな方法が提供され、多数のプラットフォームで一貫した API が提供されます。

また、次の方法で値を追加します。

- **トークン キャッシュ**を維持し、有効期限が近づくと**トークンを自動的に更新**します。
- アプリケーションでサインインする**対象ユーザー** (組織、複数の組織、職場と学校、Microsoftの個人アカウント、Azure AD B2C を使用したソーシャル ID、ソブリン クラウドと国内クラウドのユーザー) を指定するのに役立ちます。
- アクション可能な例外、ログ記録、テレメトリを公開することで、アプリの**トラブルシューティングに役立ちます**。

### トークンの取得

MSAL4J はトークンの取得に使用されます。 Web API の保護には使用されません。 Microsoft Entra IDを使用した Web API の保護に関心がある場合は、次のリソースを確認してください。

- [Microsoft Entra ID 向け Spring Starter](https://learn.microsoft.com/ja-jp/azure/developer/java/spring-framework/spring-boot-starter-for-azure-active-directory-developer-guide?tabs=SpringCloudAzure4x)
- [トークンの手動検証](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens#validating-tokens)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript"} -->
## JavaScript 用のMicrosoft認証ライブラリの概要 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: JavaScript 用のMicrosoft認証ライブラリの概要

JavaScript 用 Microsoft Authentication Libraryを使用すると、クライアント側とサーバー側の JavaScript アプリケーションの両方で、職場と学校のアカウント、Microsoft個人用アカウント (MSA)、ソーシャル ID プロバイダーなどの[Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-overview)を使用してユーザーを認証できます。Azure [AD B2C](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/active-directory-b2c-overview#identity-providers) サービスを通じて、Facebook、Google、LinkedIn、Microsoft アカウントなど。 また、アプリがトークンを取得して、[Microsoft Graph](https://www.microsoft.com/enterprise)などの[Microsoft Cloud](https://graph.microsoft.com) サービスにアクセスすることもできます。

### コア ライブラリとラッパー ライブラリ

[`lib`](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib) フォルダーには、開発中の MSAL.js ライブラリのソース コードが含まれています。 また、ライブラリの **インストール** に関するすべての詳細は、それぞれの README.md ファイルにも表示されます。

- [Node.js用Microsoft認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/initialize-public-client-application) (v5.0.6):JavaScript アプリケーションのMicrosoft ID プラットフォームで認証とトークンの取得を可能にする [Node.jsライブラリ。](https://nodejs.org/en/) 次の OAuth 2.0 プロトコルを実装し、 [OpenID に準拠しています](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc)。 [GitHubのソースを](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node/)参照してください。

    - [PKCE](https://oauth.net/2/grant-types/authorization-code/) を使用[した承認コードの付与](https://oauth.net/2/pkce/)
    - [デバイス コードの付与](https://oauth.net/2/grant-types/device-code/)
    - [更新トークンの付与](https://oauth.net/2/grant-types/refresh-token/)
    - [クライアントクレデンシャルグラント](https://oauth.net/2/grant-types/client-credentials/)
    - [サイレント フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-acquire-cache-tokens#acquiring-tokens-silently-from-the-cache)
    - [On-Behalf-Of フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow)
    - [対話型フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)
    - [マネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)
- [JavaScript 用 Microsoft Authentication Library](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/about-msal-browser) (v5.4.0): JavaScript アプリケーションのMicrosoft ID プラットフォームでの認証とトークンの取得を可能にする、ブラウザー ベースのフレームワークに依存しないブラウザー ライブラリ。 PKCE を使用して OAuth 2.0 [承認コード フローを](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)実装し、 [OpenID に準拠しています](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc)。 [GitHubのソースを](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-browser/)参照してください。
- **MSAL での[ネイティブ認証](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication)のサポート**: MSAL JS は、アプリケーションが Web アプリケーションでエンド ツー エンドのカスタマイズ可能なフローを使用してネイティブ エクスペリエンスを実装できるようにするネイティブ認証 API を提供します。 ネイティブ認証を使用すると、ユーザーはデザイン要素、ロゴの配置、レイアウトなど、ユーザー インターフェイスを完全にカスタマイズして、一貫性のあるブランド化された外観を確保できます。 ネイティブ認証機能は、[顧客の外部 ID](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication) の SPA で使用できます
- [React 用 Microsoft Authentication Library](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/getting-started) (v5.0.6): React を使用するアプリ用 msal-browser ライブラリのラッパー。 [GitHubのソースを](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-react/)参照してください。
- [Angular 用 Microsoft Authentication Library](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/initialization) (v5.1.1): Angular フレームワークを使用するアプリ用の msal-browser ライブラリのラッパー。 [GitHubのソースを](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-angular/)参照してください。
- [ノードのMicrosoft認証拡張機能: ノード](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/extensions/msal-node-extensions/)のMicrosoft認証拡張機能は、クライアント アプリケーションがクロスプラットフォーム トークン キャッシュのシリアル化と永続化を実行するためのセキュリティで保護されたメカニズムを提供します。 ノード用 Microsoft Authentication Library (MSAL) に対する追加のサポートが提供されます。

#### v5 の新機能

MSAL.js v5 には、いくつかの主要な機能が導入されています。

- **クロスオリジン -Opener-Policy (COOP) のサポート**: 厳密な COOP ヘッダーを持つ環境でポップアップ認証フローを有効にします。
- **モデル コンテキスト プロトコル (MCP) 認証**: AI エージェントとツールの統合のための認証フローをサポートします。
- **ネストされたアプリ認証 (NAA):**`createNestablePublicClientApplication`を使用して、Microsoft 365 ホスト アプリ内で実行されるアプリの認証を有効にします。
- **localStorage AES-GCM 暗号化**: セキュリティを強化するために、AES-GCM を使用して localStorage 内のトークン キャッシュを暗号化します。
- **ファクトリ関数**: `createStandardPublicClientApplication` または `createNestablePublicClientApplication` を使用して、非同期構成で MSAL を初期化します。
- **プラットフォーム ブローカー (WAM) 統合**: `allowPlatformBroker`構成オプションを使用して、Windows Authentication Manager (WAM) ブローカー認証を有効にします。

MSAL JavaScript v5.x への移行ガイドについては、次を参照してください。

- [MSAL Browser v4 から v5 への移行](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v4-migration)
- [MSAL Node v3 から v5 への移行](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/v5-migration)
- [MSAL Angular v4 から v5 へのアップグレード](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/v4-v5-upgrade-guide)
- [MSAL React 移行ガイド](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/migration-guide)

#### 長期サポート (LTS) 対象ライブラリ

次の表に、各 MSAL.js ライブラリのアクティブバージョンと LTS バージョンを示します。

| Library | アクティブなバージョン | LTS のバージョン |
| --- | --- | --- |
| msal-browser | v5.x | v2.x |
| msal-node | v5.x | v1.x |
| msal-react | v5.x | v1.x |
| msal-angular | v5.x | v2.x |

[`msal-lts` ブランチ](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts)でホストされている LTS ライブラリは、アクティブな開発ではなくなりましたが、引き続き重要なセキュリティ バグ修正のサポートを受けています。

Note

`msal-lts` ブランチには、アクティブなサポートから移行された msal-browser の v3.x と v4.x も含まれています。

- [JavaScript 用 Microsoft Authentication Library v2.x](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/lib/msal-browser)
- [Node.js v1.x 向け Microsoft Authentication Library](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/lib/msal-node)
- [React 用 Microsoft Authentication Library v1.x](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/lib/msal-react)
- [Angular 用 Microsoft Authentication Library v2.x](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/lib/msal-angular)

### パッケージ構造

プラットフォームごとにさまざまなパッケージが用意されています。 パッケージと、パッケージが実装するさまざまな認証フローの関係は、以下のパッケージ構造で確認できます。

[Image: MSAL JavaScript パッケージ構造図のスクリーンショット。]

### Samples

この[`code samples`](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples)では、ID プラットフォームでの JavaScript 用のMicrosoft認証ライブラリの使用方法を示します。 各コード サンプルには、プロジェクトをビルドし (該当する場合)、サンプル アプリケーションを実行する方法を説明する `README.md` ファイルが含まれています。

JavaScript およびその他の言語、フレームワーク、プラットフォームを対象とするサンプルの完全な一覧については、[Microsoft ID プラットフォームコード サンプル](https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code)を参照してください。

ネイティブ認証機能の場合、 [サンプル アプリ](https://github.com/Azure-Samples/ms-identity-ciam-native-javascript-samples/tree/main/typescript/native-auth) は React および Angular Web アプリケーションでネイティブ認証を使用する方法を示しています。 各コード サンプルには、プロジェクトをビルドしてサンプル アプリケーションを実行する方法を説明する `README.md` ファイルが含まれています。 現在のネイティブ認証 API はクロスオリジン リソース共有 (CORS) をサポートしていません。サンプル アプリはローカル プロキシを使用して実行されます。

### パッケージのバージョン管理

すべてのライブラリは、 [セマンティック バージョン管理に](https://semver.org)従います。 最新バージョンの各ライブラリを使用して、最新のセキュリティ パッチとバグ修正を確実に行うことをお勧めします。

### セキュリティ レポート

ライブラリまたはサービスでセキュリティの問題が見つかる場合は、できるだけ詳しく[Microsoft Security Response Center (MSRC) に報告してください](https://aka.ms/report-security-issue)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/avoid-page-reloads"} -->
## ページの再読み込みを回避する (MSAL.js) - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/avoid-page-reloads
- Service: msal / msal-angular
- Article date: 2019-05-29
- Summary: JavaScript 用 Microsoft Authentication Library (MSAL.js) を使用してトークンをサイレント モードで取得および更新するときに、ページの再読み込みを回避する方法について説明します。

JavaScript 用 Microsoft Authentication Library (MSAL.js) は、非表示の`iframe`要素を使用して、バックグラウンドでトークンを自動的に取得および更新します。 Microsoft Entra IDは、トークン要求で指定された登録済みの`redirect_uri`にトークンを返します (既定では、これはアプリのルート ページです)。 応答は 302 であるため、 `redirect_uri` に対応する HTML が `iframe`に読み込まれます。 通常、アプリの `redirect_uri` はルート ページであり、これにより再読み込みされます。

また、アプリのルート ページに移動する際に認証が必要な場合は、入れ子になった `iframe` 要素や `X-Frame-Options: deny` エラーが発生する可能性があります。

MSAL.js Microsoft Entra IDによって発行された 302 を無視できず、返されたトークンを処理する必要があるため、`redirect_uri`が`iframe`に読み込まれるのを防ぐことはできません。

アプリ全体の再読み込みまたはこれに起因するその他のエラーを回避するには、次の回避策に従ってください。

### iframe に別の HTML を指定する

config の `redirect_uri` プロパティを、認証を必要としない単純なページに設定します。 Microsoft Entra 管理センターに登録されている`redirect_uri`と一致していることを確認する必要があります。 ユーザーがログイン プロセスを開始し、ログインが完了した後に正確な場所にリダイレクトされるときに、MSAL によってスタート ページが保存されるため、これはユーザーのログイン エクスペリエンスには影響しません。

### メイン アプリ ファイルでの初期化

アプリの初期化、ルーティング、その他のものを定義する 1 つの中央 JavaScript ファイルが存在するようにアプリが構成されている場合は、アプリが `iframe` に読み込まれているかどうかに基づいて、アプリ モジュールを条件付きで読み込むことができます。 例えば次が挙げられます。

AngularJS の場合: app.js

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

Angular では: app.module.ts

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

MsalComponent:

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

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/configuration"} -->
## MSAL Angular の構成 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/configuration
- Service: msal / msal-angular
- Article date: 2026-03-06
- Summary: MsalGuardConfiguration、MsalInterceptorConfiguration、ブラウザー設定を使用して MSAL Angular を構成する方法について説明します

Angular 用の MSAL は、複数の方法で構成できます。 この記事では、MSAL Angular で使用可能な構成オプション (静的および動的アプローチを含む) について説明し、認証をアプリに統合するためのコード サンプルを提供します。 このガイドを使用して、アプリケーションの要件に最も適した構成方法を選択し、ユーザーにシームレスなサインイン エクスペリエンスを提供します。

### 構成オプション

`@azure/msal-angular` は、次の 3 つの構成オブジェクトを受け入れます。

1. [構成](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#configuration): これは、コア `@azure/msal-browser` ライブラリに使用されるのと同じ構成オブジェクトです。 すべての構成オプションについては、 [こちらをご覧ください](https://azuread.github.io/microsoft-authentication-library-for-js/ref/types/_azure_msal_browser.Configuration.html)。
2. [`MsalGuardConfiguration`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/msal.guard.config.ts): Angular ガード専用の一連のオプション。
3. [`MsalInterceptorConfiguration`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/msal.interceptor.config.ts): Angular インターセプター専用のオプションのセット。

#### Angular 固有の設定

- `interactionType`は、`MsalGuardConfiguration`と`MsalInterceptorConfiguration`で指定する必要があり、`Popup`または`Redirect`に設定できます。
- `protectedResourceMap`の`MsalInterceptorConfiguration` オブジェクトは、ルートを保護するために使用されます。
- オプションの `authRequest` オブジェクトは、 `MsalGuardConfiguration` および `MsalInterceptorConfiguration` で指定して、追加のオプションを設定できます。
- 省略可能な `loginFailedRoute` 文字列は、 `MsalGuardConfiguration`に設定できます。 ログインが必要で失敗した場合、Msal Guard はこのルートにリダイレクトされます。

MSAL Angular v1 の構成、使用方法、および相違点の詳細については、 [MsalInterceptor](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/msal-interceptor) と [MsalGuard](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/msal-guard) のドキュメントを参照してください。

#### リダイレクトの構成

リダイレクトを使用する場合は、 `MsalRedirectComponent` をインポートし、 `AppComponent` でブートストラップすることをお勧めします。 詳細については、 [リダイレクトのドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/redirects) を参照してください。

**メモ：** MSAL v3.x の時点で、アプリケーション オブジェクトの初期化が必要になりました。 詳細については、 [v2-v3 アップグレード ガイド](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/v2-v3-upgrade-guide) を参照してください。 MSAL Angular v5 へのアップグレードの詳細については、 [v4-v5 アップグレード ガイド](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/v4-v5-upgrade-guide)を参照してください。

### MsalModule.forRoot

`MsalModule` クラスには、`app.module.ts` ファイルで呼び出すことができる静的メソッドが含まれています。

```typescript
import { NgModule } from "@angular/core";
import { HTTP_INTERCEPTORS } from "@angular/common/http";
import { AppComponent } from "./app.component";
import { MsalModule, MsalService, MsalGuard, MsalInterceptor, MsalBroadcastService, MsalRedirectComponent } from "@azure/msal-angular";
import { PublicClientApplication, InteractionType, BrowserCacheLocation } from "@azure/msal-browser";

@NgModule({
  imports: [
    MsalModule.forRoot(
      new PublicClientApplication({
        // MSAL Configuration
        auth: {
          clientId: "clientid",
          authority: "https://login.microsoftonline.com/common/",
          redirectUri: "http://localhost:4200/",
          postLogoutRedirectUri: "http://localhost:4200/",
        },
        cache: {
          cacheLocation: BrowserCacheLocation.LocalStorage,
        },
        system: {
          loggerOptions: {
            loggerCallback: () => {},
            piiLoggingEnabled: false,
          },
        },
      }),
      {
        interactionType: InteractionType.Popup, // MSAL Guard Configuration
        authRequest: {
          scopes: ["user.read"],
        },
        loginFailedRoute: "/login-failed",
      },
      {
        interactionType: InteractionType.Redirect, // MSAL Interceptor Configuration
        protectedResourceMap,
      }
    ),
  ],
  providers: [
    {
      provide: HTTP_INTERCEPTORS,
      useClass: MsalInterceptor,
      multi: true,
    },
    MsalGuard,
  ],
  bootstrap: [AppComponent, MsalRedirectComponent],
})
export class AppModule {}
```

### ファクトリ プロバイダー

また、ファクトリ プロバイダーを介して構成オプションを指定することもできます。

```typescript
import { MsalModule, MsalService, MsalInterceptor, MsalInterceptorConfiguration, MsalGuard, MsalGuardConfiguration, MsalBroadcastService, MsalRedirectComponent } from "@azure/msal-angular";
import { IPublicClientApplication, PublicClientApplication, InteractionType, BrowserCacheLocation } from "@azure/msal-browser";

export function MSALInstanceFactory(): IPublicClientApplication {
  return new PublicClientApplication({
    auth: {
      clientId: "00001111-aaaa-2222-bbbb-3333cccc4444",
      redirectUri: "http://localhost:4200",
      postLogoutRedirectUri: "http://localhost:4200",
    },
    cache: {
      cacheLocation: BrowserCacheLocation.LocalStorage,
    },
  });
}

export function MSALInterceptorConfigFactory(): MsalInterceptorConfiguration {
  const protectedResourceMap = new Map<string, Array<string>>();
  protectedResourceMap.set("https://graph.microsoft.com/v1.0/me", ["user.read"]);

  return {
    interactionType: InteractionType.Redirect,
    protectedResourceMap,
  };
}

export function MSALGuardConfigFactory(): MsalGuardConfiguration {
  return {
    interactionType: InteractionType.Redirect,
    authRequest: {
      scopes: ["user.read"],
    },
    loginFailedRoute: "./login-failed",
  };
}

@NgModule({
  imports: [MsalModule],
  providers: [
    {
      provide: HTTP_INTERCEPTORS,
      useClass: MsalInterceptor,
      multi: true,
    },
    {
      provide: MSAL_INSTANCE,
      useFactory: MSALInstanceFactory,
    },
    {
      provide: MSAL_GUARD_CONFIG,
      useFactory: MSALGuardConfigFactory,
    },
    {
      provide: MSAL_INTERCEPTOR_CONFIG,
      useFactory: MSALInterceptorConfigFactory,
    },
    MsalGuard,
    MsalBroadcastService,
    MsalService,
  ],
  bootstrap: [AppComponent, MsalRedirectComponent],
})
export class AppModule {}
```

### platformBrowserDynamic

MSAL Angular を動的に構成する必要がある場合 (たとえば、API から返された値に基づいて)、 `platformBrowserDynamic`を使用できます。 `platformBrowserDynamic` はプラットフォーム ファクトリであり、アプリケーションをブートストラップするために使用され、構成オプションを取り込むことが可能です。 `platformBrowserDynamic` は、Angular アプリケーションのセットアップ時に既に存在している必要があります。

`@azure/msal-angular`と json ファイルを使用して`platformBrowserDynamic`を動的に構成する方法の例を次に示します。

`app.module.ts`

```typescript
import { MsalModule, MsalInterceptor, MsalService } from "@azure/msal-angular";

@NgModule({
  imports: [MsalModule],
  providers: [
    {
      provide: HTTP_INTERCEPTORS,
      useClass: MsalInterceptor,
      multi: true,
    },
    MsalService,
  ],
  bootstrap: [AppComponent],
})
export class AppModule {}
```

`main.ts`

```typescript
import { enableProdMode } from "@angular/core";
import { platformBrowserDynamic } from "@angular/platform-browser-dynamic";

import { AppModule } from "./app/app.module";
import { environment } from "./environments/environment";
import { MSAL_INSTANCE, MSAL_GUARD_CONFIG, MSAL_INTERCEPTOR_CONFIG } from "@azure/msal-angular";
import { PublicClientApplication, Configuration } from "@azure/msal-browser";

if (environment.production) {
  enableProdMode();
}

function loggerCallback(logLevel: LogLevel, message: string) {
  console.log("MSAL Angular: ", message);
}

fetch("/assets/configuration.json")
  .then((response) => response.json())
  .then((json) => {
    platformBrowserDynamic([
      {
        provide: MSAL_INSTANCE,
        useValue: new PublicClientApplication({
          auth: json.msal.auth,
          cache: json.msal.cache,
          system: {
            loggerOptions: {
              loggerCallback,
              logLevel: LogLevel.Info,
              piiLoggingEnabled: false,
            },
          },
        }),
      },
      {
        provide: MSAL_GUARD_CONFIG,
        useValue: {
          interactionType: json.guard.interactionType,
          authRequest: json.guard.authRequest,
          loginFailedRoute: json.guard.loginFailedRoute,
        } as MsalGuardConfiguration,
      },
      {
        provide: MSAL_INTERCEPTOR_CONFIG,
        useValue: {
          interactionType: json.interceptor.interactionType,
          protectedResourceMap: new Map(json.interceptor.protectedResourceMap),
        } as MsalInterceptorConfiguration,
      },
    ])
      .bootstrapModule(AppModule)
      .catch((err) => console.error(err));
  });
```

`src/assets/configuration.json`

```json
{
  "msal": {
    "auth": {
      "clientId": "clientid",
      "authority": "https://login.microsoftonline.com/common/",
      "redirectUri": "http://localhost:4200/",
      "postLogoutRedirectUri": "http://localhost:4200/",
      "navigateToLoginRequestUrl": true
    },
    "cache": {
      "cacheLocation": "localStorage",
      "storeAuthStateInCookie": true
    }
  },
  "guard": {
    "interactionType": "redirect",
    "authRequest": {
      "scopes": ["user.read"]
    },
    "loginFailedRoute": "/login-failed"
  },
  "interceptor": {
    "interactionType": "redirect",
    "protectedResourceMap": [["https://graph.microsoft.com/v1.0/me", ["user.read"]]]
  }
}
```

### ファクトリ プロバイダーとAPP\_INITIALIZERを使用した動的構成

MSAL Angular を動的に構成するには、APP\_INITIALIZERでファクトリ プロバイダーを使用できます。

`src/app/config.service.ts`

```typescript
import { Injectable } from "@angular/core";
import { HttpClient, HttpBackend } from "@angular/common/http";
import { map } from "rxjs/operators";

@Injectable({
  providedIn: "root",
})
export class ConfigService {
  private settings: any;
  private http: HttpClient;

  constructor(private readonly httpHandler: HttpBackend) {
    this.http = new HttpClient(httpHandler);
  }

  init(endpoint: string): Promise<boolean> {
    return new Promise<boolean>((resolve, reject) => {
      this.http
        .get(endpoint)
        .pipe(map((result) => result))
        .subscribe(
          (value) => {
            this.settings = value;
            resolve(true);
          },
          (error) => {
            reject(error);
          }
        );
    });
  }

  getSettings(key?: string | Array<string>): any {
    if (!key || (Array.isArray(key) && !key[0])) {
      return this.settings;
    }

    if (!Array.isArray(key)) {
      key = key.split(".");
    }

    let result = key.reduce((account: any, current: string) => account && account[current], this.settings);

    return result;
  }
}
```

`src/app/msal-config-dynamic.module.ts`

```typescript
import { InjectionToken, NgModule, APP_INITIALIZER } from "@angular/core";
import { IPublicClientApplication, PublicClientApplication, LogLevel } from "@azure/msal-browser";
import { MsalGuard, MsalInterceptor, MsalBroadcastService, MsalInterceptorConfiguration, MsalModule, MsalService, MSAL_GUARD_CONFIG, MSAL_INSTANCE, MSAL_INTERCEPTOR_CONFIG, MsalGuardConfiguration } from "@azure/msal-angular";
import { HTTP_INTERCEPTORS } from "@angular/common/http";
import { ConfigService } from "./config.service";

const AUTH_CONFIG_URL_TOKEN = new InjectionToken<string>("AUTH_CONFIG_URL");

export function initializerFactory(env: ConfigService, configUrl: string): any {
  const promise = env.init(configUrl).then((value) => {
    console.log("finished getting configurations dynamically.");
  });
  return () => promise;
}

export function loggerCallback(logLevel: LogLevel, message: string) {
  console.log(message);
}

export function MSALInstanceFactory(config: ConfigService): IPublicClientApplication {
  return new PublicClientApplication({
    auth: config.getSettings("msal").auth,
    cache: config.getSettings("msal").cache,
    system: {
      loggerOptions: {
        loggerCallback,
        logLevel: LogLevel.Info,
        piiLoggingEnabled: false,
      },
    },
  });
}

export function MSALInterceptorConfigFactory(config: ConfigService): MsalInterceptorConfiguration {
  const protectedResourceMap = new Map<string, Array<string>>(config.getSettings("interceptor").protectedResourceMap);

  return {
    interactionType: config.getSettings("interceptor").interactionType,
    protectedResourceMap,
  };
}

export function MSALGuardConfigFactory(config: ConfigService): MsalGuardConfiguration {
  return {
    interactionType: config.getSettings("guard").interactionType,
    authRequest: config.getSettings("guard").authRequest,
    loginFailedRoute: config.getSettings("guard").loginFailedRoute,
  };
}

@NgModule({
  providers: [],
  imports: [MsalModule],
})
export class MsalConfigDynamicModule {
  static forRoot(configFile: string) {
    return {
      ngModule: MsalConfigDynamicModule,
      providers: [
        ConfigService,
        { provide: AUTH_CONFIG_URL_TOKEN, useValue: configFile },
        { provide: APP_INITIALIZER, useFactory: initializerFactory, deps: [ConfigService, AUTH_CONFIG_URL_TOKEN], multi: true },
        {
          provide: MSAL_INSTANCE,
          useFactory: MSALInstanceFactory,
          deps: [ConfigService],
        },
        {
          provide: MSAL_GUARD_CONFIG,
          useFactory: MSALGuardConfigFactory,
          deps: [ConfigService],
        },
        {
          provide: MSAL_INTERCEPTOR_CONFIG,
          useFactory: MSALInterceptorConfigFactory,
          deps: [ConfigService],
        },
        MsalService,
        MsalGuard,
        MsalBroadcastService,
        {
          provide: HTTP_INTERCEPTORS,
          useClass: MsalInterceptor,
          multi: true,
        },
      ],
    };
  }
}
```

`src/app/app.module.ts`

```typescript
import { BrowserModule } from "@angular/platform-browser";
import { BrowserAnimationsModule } from "@angular/platform-browser/animations";
import { NgModule } from "@angular/core";

import { MatButtonModule } from "@angular/material/button";
import { MatToolbarModule } from "@angular/material/toolbar";
import { MatListModule } from "@angular/material/list";

import { AppRoutingModule } from "./app-routing.module";
import { AppComponent } from "./app.component";
import { HomeComponent } from "./home/home.component";
import { ProfileComponent } from "./profile/profile.component";

import { HttpClientModule } from "@angular/common/http";
import { MsalRedirectComponent } from "@azure/msal-angular";
import { DetailComponent } from "./detail/detail.component";
import { MsalConfigDynamicModule } from "./msal-config-dynamic.module";

@NgModule({
  declarations: [AppComponent, HomeComponent, ProfileComponent, DetailComponent],
  imports: [BrowserModule, BrowserAnimationsModule, AppRoutingModule, MatButtonModule, MatToolbarModule, MatListModule, HttpClientModule, MsalConfigDynamicModule.forRoot("assets/configuration.json")],
  providers: [],
  bootstrap: [AppComponent, MsalRedirectComponent],
})
export class AppModule {}
```

`src/assets/configuration.json`

```json
{
  "msal": {
    "auth": {
      "clientId": "clientid",
      "authority": "https://login.microsoftonline.com/common/",
      "redirectUri": "http://localhost:4200/",
      "postLogoutRedirectUri": "http://localhost:4200/",
      "navigateToLoginRequestUrl": true
    },
    "cache": {
      "cacheLocation": "localStorage",
      "storeAuthStateInCookie": true
    }
  },
  "guard": {
    "interactionType": "redirect",
    "authRequest": {
      "scopes": ["user.read"]
    },
    "loginFailedRoute": "/login-failed"
  },
  "interceptor": {
    "interactionType": "redirect",
    "protectedResourceMap": [["https://graph.microsoft.com/v1.0/me", ["user.read"]]]
  }
}
```

#### MsalGuard - 動的認証要求

**MsalGuard** では、実行時に **authRequest** を動的に変更することもできます。 これにより、ルートに対して別の機関を選択したり、 **RouterStateSnapshot** に基づいてスコープを動的に追加することができます。

```js
export function MSALGuardConfigFactory(): MsalGuardConfiguration {
  return {
    interactionType: InteractionType.Redirect,
    authRequest: (authService, state) => {
      return {
        scopes: state.root.url.some((x) => x.path === "calendar") ? ["user.read", "	Calendars.Read"] : ["user.read"],
      };
    },
    loginFailedRoute: "./login-failed",
  };
}
```

### スタンドアロン コンポーネントを使用した Angular アプリの構成

スタンドアロン コンポーネントを使用する Angular アプリケーションは、上記の ファイル内の`app.config.ts`と共に使用でき、ブートストラップのために`main.ts`にインポートされます。

使用については、 [Angular スタンドアロン サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples/angular-standalone-sample) を参照してください。

```ts
// app.config.ts
import { ApplicationConfig, importProvidersFrom } from "@angular/core";
import { provideRouter } from "@angular/router";
import { routes } from "./app.routes";
import { BrowserModule } from "@angular/platform-browser";
import { provideHttpClient, withInterceptorsFromDi, HTTP_INTERCEPTORS, withFetch, withInterceptors } from "@angular/common/http";
import { provideNoopAnimations } from "@angular/platform-browser/animations";
import { IPublicClientApplication, PublicClientApplication, InteractionType, BrowserCacheLocation, LogLevel } from "@azure/msal-browser";
import { MsalInterceptor, MSAL_INSTANCE, MsalInterceptorConfiguration, MsalGuardConfiguration, MSAL_GUARD_CONFIG, MSAL_INTERCEPTOR_CONFIG, MsalService, MsalGuard, MsalBroadcastService } from "@azure/msal-angular";

export function loggerCallback(logLevel: LogLevel, message: string) {
  console.log(message);
}

export function MSALInstanceFactory(): IPublicClientApplication {
  return new PublicClientApplication({
    auth: {
      clientId: "clientid",
      authority: "https://login.microsoftonline.com/common/",
      redirectUri: "/",
      postLogoutRedirectUri: "/",
    },
    cache: {
      cacheLocation: BrowserCacheLocation.LocalStorage,
    },
    system: {
      allowPlatformBroker: false, // Disables WAM Broker
      loggerOptions: {
        loggerCallback,
        logLevel: LogLevel.Info,
        piiLoggingEnabled: false,
      },
    },
  });
}

export function MSALInterceptorConfigFactory(): MsalInterceptorConfiguration {
  const protectedResourceMap = new Map<string, Array<string>>();
  protectedResourceMap.set("https://graph.microsoft.com/v1.0/me", ["user.read"]);

  return {
    interactionType: InteractionType.Redirect,
    protectedResourceMap,
  };
}

export function MSALGuardConfigFactory(): MsalGuardConfiguration {
  return {
    interactionType: InteractionType.Redirect,
    authRequest: {
      scopes: ["user.read"],
    },
    loginFailedRoute: "/login-failed",
  };
}

export const appConfig: ApplicationConfig = {
  providers: [
    provideRouter(routes),
    importProvidersFrom(BrowserModule),
    provideNoopAnimations(),
    provideHttpClient(withInterceptorsFromDi(), withFetch()),
    {
      provide: HTTP_INTERCEPTORS,
      useClass: MsalInterceptor,
      multi: true,
    },
    {
      provide: MSAL_INSTANCE,
      useFactory: MSALInstanceFactory,
    },
    {
      provide: MSAL_GUARD_CONFIG,
      useFactory: MSALGuardConfigFactory,
    },
    {
      provide: MSAL_INTERCEPTOR_CONFIG,
      useFactory: MSALInterceptorConfigFactory,
    },
    MsalService,
    MsalGuard,
    MsalBroadcastService,
  ],
};
```

```ts
// main.ts
import { bootstrapApplication } from "@angular/platform-browser";
import { appConfig } from "./app/app.config";
import { AppComponent } from "./app/app.component";

bootstrapApplication(AppComponent, appConfig).catch((err) => console.error(err));
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/errors"} -->
## MSAL Angular のエラー - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/errors
- Service: msal / msal-angular
- Article date: 2025-05-21
- Summary: MSAL Angular で発生するエラーへの対処方法について説明します

### BrowserAuthErrors

#### インタラクション進行中

**エラー メッセージ**: 相互作用は現在進行中です。 対話型 API を呼び出す前に、この操作が完了していることを確認してください。

このエラーは、ある対話型 API (`loginPopup`、`loginRedirect`、`acquireTokenPopup`、`acquireTokenRedirect`) が呼び出されたときに、別の対話型 API がまだ進行中だった場合に発生します。 login API と acquireToken API は非同期であるため、別の約束を呼び出す前に、結果として得られる約束が解決されていることを確認する必要があります。

`@azure/msal-angular`では、これが発生する可能性がある 2 つの一般的なシナリオがあります。

1. アプリケーションがリダイレクトを正しく処理していません。 このエラーは、アプリまたはユーザーが対話型 API を呼び出そうとしたときに発生します。
2. アプリケーションは、他の場所で既に相互作用が進行中かどうかを最初に確認することなく、上記のいずれかの API を呼び出しています。

リダイレクトは、`MsalRedirectComponent`を使用するか、`handleRedirectObservable()`を呼び出して**処理する必要があります**。 これら 2 つの方法のいずれかでリダイレクトを明示的に処理しないと、上記のエラーが発生します。 両方の方法の詳細については、リダイレクトに関するドキュメント [を参照](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/redirects) してください。

さらに、監視可能な `inProgress$` をサブスクライブし、 `InteractionStatus.None`のフィルター処理を行った後で、対話を行う必要があります。 別の操作が進行中の間の操作はサポートされていないため、上記のエラーが発生します。 `InteractionStatus.None`の確認は、これが発生しないことを確認する方法です。 詳細については [、イベントドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/events#the-inprogress-observable) を参照してください。

このエラーの詳細については、 [`@azure/msal-browser` エラードキュメント](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/errors.md) を参照してください。

 ❌ 次の例では、別のコンポーネントが進行中の対話型 API 呼び出しをすでに開始している場合、このエラーが発生します。

```javascript
import { Component, OnInit } from '@angular/core';
import { MsalService, MsalBroadcastService, InteractionStatus } from '@azure/msal-angular';
import { filter } from 'rxjs/operators';

@Component()
export class ExampleComponent implements OnInit {

  constructor(
    private msalBroadcastService: MsalBroadcastService,
    private authService: MsalService
  ) {}

  ngOnInit(): void {
    this.authService.loginRedirect();
  }
```

✔️ 前の例を修正するには、 `loginRedirect`を呼び出す前に、他の操作が進行中でないことを確認します。

```javascript
import { Component, OnInit } from '@angular/core';
import { InteractionStatus } from '@azure/msal-browser';
import { MsalService, MsalBroadcastService } from '@azure/msal-angular';
import { filter } from 'rxjs/operators';

@Component()
export class ExampleComponent implements OnInit {

  constructor(
    private msalBroadcastService: MsalBroadcastService,
    private authService: MsalService
  ) {}

  ngOnInit(): void {
    this.msalBroadcastService.inProgress$
      .pipe(
        filter((status: InteractionStatus) => status === InteractionStatus.None),
      )
      .subscribe(() => {
        this.authService.loginRedirect();
      })
  }
```

##### トラブルシューティングの手順

- [詳細ログを有効に](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/configuration.md#using-the-config-object) し、イベントの順序をトレースします。 別の API が解決される前に対話型 API が呼び出されていないことを確認します。
- リダイレクト フローを使用する場合は、 `MsalRedirectComponet` が正しくブートストラップされているか、リダイレクト先のすべてのページで `handleRedirectObservable` が呼び出されていることを確認します。

このエラーが発生する原因がわからない場合は、[issue を作成し](https://github.com/AzureAD/microsoft-authentication-library-for-js/issues/new/choose)、次の情報を共有する準備をしてください。

- 詳細ログ
- 問題の再現に使用できるサンプル アプリやコード スニペット
- ページを更新します。 エラーは消えませんか?
- 新しいタブでアプリケーションを開きます。エラーは消えませんか?
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/events"} -->
## MSAL Angular のイベント - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/events
- Service: msal / msal-angular
- Article date: 2026-03-15
- Summary: MsalBroadcastService を使用して MSAL Angular の認証イベントをサブスクライブして処理する方法について説明します

ここで開始する前に、 [アプリケーション オブジェクトを初期化](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/initialization)する方法を理解していることを確認してください。

`@azure/msal-angular` は、認証と MSAL に関連するイベントを出力する `@azure/msal-browser`によって公開されるイベント システムを使用します。また、UI の更新やエラー メッセージの表示などにも使用できます。

### アプリでのイベントの消費

`@azure/msal-angular`のイベントは、`MsalBroadcastService`によって管理され、`msalSubject$`で監視可能な`MsalBroadcastService`をサブスクライブすることによって使用できます。

アプリケーションで生成されたイベントを使用する方法の例を次に示します。

```javascript
import { MsalBroadcastService } from '@azure/msal-angular';
import { EventMessage, EventType } from '@azure/msal-browser';

export class AppComponent implements OnInit, OnDestroy {
  private readonly _destroying$ = new Subject<void>();

  constructor(
    //...
    private msalBroadcastService: MsalBroadcastService
  ) {}

  ngOnInit(): void {
    this.msalBroadcastService.msalSubject$
      .pipe(
        // Optional filtering of events.
        filter((msg: EventMessage) => msg.eventType === EventType.LOGIN_SUCCESS), 
        takeUntil(this._destroying$)
      )
      .subscribe((result: EventMessage) => {
        // Do something with the result
      });
  }

  ngOnDestroy(): void {
    this._destroying$.next(null);
    this._destroying$.complete();
  }
}
```

コンパイル エラーを防ぐために、 `result.payload` を特定の型としてキャストする必要がある場合があることに注意してください。 ペイロードの種類はイベントによって異なります。 [こちらの](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/events.md)ドキュメントで確認できます。

```javascript
ngOnInit(): void {
  this.msalBroadcastService.msalSubject$
    .pipe(
      filter((msg: EventMessage) => msg.eventType === EventType.LOGIN_SUCCESS),
    )
    .subscribe((result: EventMessage) => {
      // Casting payload as AuthenticationResult to access account
      const payload = result.payload as AuthenticationResult;
      this.authService.instance.setActiveAccount(payload.account);
    });
}
```

イベントを使用する完全な例については、 [こちらの](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/samples/msal-angular-samples/angular-modules-sample/src/app/home/home.component.ts)サンプルを参照してください。

### イベントの表

`EventMessage`によって現在出力されているイベントの完全なテーブル (説明や関連するペイロードを含む) など、`@azure/msal-browser` オブジェクトの詳細については、[こちらの](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/events.md)ドキュメントを参照してください。

### イベントでのエラーの処理

`EventError`の`EventMessage`は`AuthError | Error | null`として定義されているため、エラーは、その上の特定のプロパティにアクセスする前に、正しい型として検証する必要があります。

TypeScript エラーを回避するためにエラーを `AuthError` にキャストする方法の次の例を参照してください。

```javascript
import { MsalBroadcastService } from '@azure/msal-angular';
import { EventMessage, EventType } from '@azure/msal-browser';

export class AppComponent implements OnInit, OnDestroy {
  private readonly _destroying$ = new Subject<void>();

  constructor(
    //...
    private msalBroadcastService: MsalBroadcastService
  ) {}

  ngOnInit(): void {
    this.msalBroadcastService.msalSubject$
      .pipe(
        // Optional filtering of events
        filter((msg: EventMessage) => msg.eventType === EventType.LOGIN_FAILURE), 
        takeUntil(this._destroying$)
      )
      .subscribe((result: EventMessage) => {
        if (result.error instanceof AuthError) {
          // Do something with the error
        }
      });
  }

  ngOnDestroy(): void {
    this._destroying$.next(null);
    this._destroying$.complete();
  }
}
```

エラー処理の例は、 [MSAL Angular B2C サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/samples/msal-angular-samples/angular-b2c-sample/src/app/app.component.ts#L129)でも確認できます。

### タブとウィンドウ間でログに記録された状態を同期する

ユーザーが別のタブまたはウィンドウでアプリにログインまたはログアウトするときに UI を更新する場合は、 `ACCOUNT_ADDED` と `ACCOUNT_REMOVED` イベントをサブスクライブできます。 ペイロードは、追加または削除された `AccountInfo` オブジェクトになります。

```javascript
import { MsalService, MsalBroadcastService } from '@azure/msal-angular';
import { EventMessage, EventType } from '@azure/msal-browser';

export class AppComponent implements OnInit, OnDestroy {
  private readonly _destroying$ = new Subject<void>();

  constructor(
    //...
    private authService: MsalService,
    private msalBroadcastService: MsalBroadcastService
  ) {}

  ngOnInit(): void {
    this.authService.instance.enableAccountStorageEvents(); // Register the storage listener that will be emitting the events
    this.msalBroadcastService.msalSubject$
      .pipe(
        // Optional filtering of events
        filter((msg: EventMessage) => msg.eventType === EventType.ACCOUNT_ADDED || msg.eventType === EventType.ACCOUNT_REMOVED), 
        takeUntil(this._destroying$)
      )
      .subscribe((result: EventMessage) => {
        if (this.authService.msalInstance.getAllAccounts().length === 0) {
          // Account logged out in a different tab, redirect to homepage
          window.location.pathname = "/";
        } else {
          // Update UI to show user is signed in. result.payload contains the account that was logged in
        }
      });
  }

  ngOnDestroy(): void {
    this._destroying$.next(null);
    this._destroying$.complete();
  }
}
```

完全な例は、 [サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/samples/msal-angular-samples/angular-modules-sample/src/app/app.component.ts)でも確認できます。

### inProgress$ Observable

監視可能な `inProgress$` は `MsalBroadcastService`によっても処理され、特に相互作用が完了したことを確認するために、アプリケーションが対話の状態を知る必要があるときにサブスクライブする必要があります。 ユーザー アカウントを含む関数の前に、対話の状態が `InteractionStatus.None` されていることを確認することをお勧めします。

最後の、つまり最新の `InteractionStatus` も、`inProgress$` Observable をサブスクライブした際に利用できることに注意してください。

その使用については、次の例を参照してください。 完全な例は、 [サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/samples/msal-angular-samples/angular-modules-sample/src/app/home/home.component.ts#L29)でも確認できます。 対話状態の完全な一覧 [については、こちらをご覧ください](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/src/utils/BrowserConstants.ts#L87)。

```js
import { Component, OnInit, Inject, OnDestroy } from '@angular/core';
import { MsalBroadcastService} from '@azure/msal-angular';
import { InteractionStatus } from '@azure/msal-browser';
import { Subject } from 'rxjs';
import { filter, takeUntil } from 'rxjs/operators';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent implements OnInit, OnDestroy {
  private readonly _destroying$ = new Subject<void>();

  constructor(
    private msalBroadcastService: MsalBroadcastService
  ) {}

  ngOnInit(): void {
    this.msalBroadcastService.inProgress$
      .pipe(
        // Filtering for all interactions to be completed
        filter((status: InteractionStatus) => status === InteractionStatus.None),
        takeUntil(this._destroying$)
      )
      .subscribe(() => {
        // Do something related to user accounts or UI here
      })
  }

  ngOnDestroy(): void {
    this._destroying$.next(null);
    this._destroying$.complete();
  }
}

```

### オプションの `MsalBroadcastService` 構成

`MsalBroadcastService`は、必要に応じて、サブスクライブ時に過去のイベントを再生するように構成できます。 既定では、 `MsalBroadcastService` のサブスクライブ後に生成されるイベントを使用できます。 サブスクリプションより前のイベントが必要な場合があります。 `MsalBroadcastService`の構成を指定し、`eventsToReplay` パラメーターを数値に設定することで、サブスクリプションでその数の過去のイベントを使用できるようになります。

イベントの再生の詳細については、ReplaySubjects の RxJS ドキュメント [を参照してください](https://rxjs.dev/api/index/class/ReplaySubject)。

`MsalBroadcastService`は、app.module.ts ファイルで次のように構成できます。

```typescript
// app.module.ts
import { NgModule } from '@angular/core';
import { HTTP_INTERCEPTORS } from '@angular/common/http';
import { AppComponent } from './app.component';
import { MsalModule, MsalService, MsalGuard, MsalInterceptor, MsalBroadcastService, MsalRedirectComponent, MSAL_BROADCAST_CONFIG } from "@azure/msal-angular"; // Import MsalBroadcastService and MSAL_BROADCAST_CONFIG here
import { PublicClientApplication, InteractionType, BrowserCacheLocation } from "@azure/msal-browser";

@NgModule({
    imports: [
        MsalModule.forRoot( new PublicClientApplication({ // MSAL Configuration
            auth: {
                clientId: "clientid",
                authority: "https://login.microsoftonline.com/common/",
                redirectUri: "http://localhost:4200/",
                postLogoutRedirectUri: "http://localhost:4200/",
                navigateToLoginRequestUrl: true
            },
            cache: {
                cacheLocation : BrowserCacheLocation.LocalStorage,
            },
            system: {
                loggerOptions: {
                    loggerCallback: () => {},
                    piiLoggingEnabled: false
                }
            }
        }), {
            interactionType: InteractionType.Popup, // MSAL Guard Configuration
            authRequest: {
              scopes: ['user.read']
            },
            loginFailedRoute: "/login-failed" 
        }, {
            interactionType: InteractionType.Redirect, // MSAL Interceptor Configuration
            protectedResourceMap
        })
    ],
    providers: [
        {
            provide: HTTP_INTERCEPTORS,
            useClass: MsalInterceptor,
            multi: true
        },
        {
          provide: MSAL_BROADCAST_CONFIG, // Add configuration to providers here
          useValue: {
            eventsToReplay: 2 // Set how many events you want to replay when subscribing
          }
        },
        MsalGuard,
        MsalBroadcastService // Ensure the MsalBroadcastService is provided
    ],
    bootstrap: [AppComponent, MsalRedirectComponent]
})
export class AppModule {}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/initialization"} -->
## MSAL Angular の初期化 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/initialization
- Service: msal / msal-angular
- Article date: 2026-03-15
- Summary: MsalModule をインポートし、アプリ モジュールで PublicClientApplication を構成して、MSAL Angular を初期化する方法について説明します

`@azure/msal-angular`を使用する前に、[アプリケーションをMicrosoft Entra IDに登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)して`clientId`を取得します。

### アプリ モジュールに MSAL モジュールを含め、初期化する

app.module.tsに `MsalModule` をインポートします。 MSAL モジュールを初期化するには、アプリケーションの clientId を渡します。アプリケーションの登録から取得します。

```js
import { NgModule } from '@angular/core';
import { HTTP_INTERCEPTORS, HttpClientModule } from '@angular/common/http';
import { AppComponent } from './app.component';
import { MsalModule, MsalService, MsalGuard, MsalInterceptor, MsalBroadcastService, MsalRedirectComponent } from "@azure/msal-angular";
import { PublicClientApplication, InteractionType, BrowserCacheLocation } from "@azure/msal-browser";

@NgModule({
    imports: [
        MsalModule.forRoot( new PublicClientApplication({ // MSAL Configuration
            auth: {
                clientId: "Your client ID",
                authority: "Your authority",
                redirectUri: "Your redirect Uri",
            },
            cache: {
                cacheLocation : BrowserCacheLocation.LocalStorage,
            },
            system: {
                loggerOptions: {
                    loggerCallback: () => {},
                    piiLoggingEnabled: false
                }
            }
        }), {
            interactionType: InteractionType.Redirect, // MSAL Guard Configuration
        }, {
            interactionType: InteractionType.Redirect, // MSAL Interceptor Configuration
        })
    ],
    providers: [
        {
            provide: HTTP_INTERCEPTORS,
            useClass: MsalInterceptor,
            multi: true
        },
        MsalService,
        MsalGuard,
        MsalBroadcastService
    ],
    bootstrap: [AppComponent, MsalRedirectComponent]
})
export class AppModule {}
```

### アプリケーション内のルートをセキュリティで保護する

ルート定義に `canActivate: [MsalGuard]` を追加して、アプリケーション内の特定のルートをセキュリティで保護するための認証を追加します。 親ルートまたは子ルートに追加します。 ユーザーがこれらのルートにアクセスすると、ライブラリはユーザーに認証を求めます。

追加のインターフェイスの使用など、構成と考慮事項の詳細については、 [`MsalGuard` ドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/msal-guard) を参照してください。

`MsalGuard`で定義されたルートの例を次に示します。

```js
import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';
import { HomeComponent } from './home/home.component';
import { ProfileComponent } from './profile/profile.component';
import { MsalGuard } from '@azure/msal-angular';

const routes: Routes = [
    {
        path: 'profile',
        component: ProfileComponent,
        canActivate: [MsalGuard]
    },
    {
        path: '',
        component: HomeComponent
    },
];

@NgModule({
    imports: [RouterModule.forRoot(routes)],
    exports: [RouterModule]
})
export class AppRoutingModule { }
```

### Web API 呼び出しのトークンを取得する

`@azure/msal-angular` では、次のように http インターセプター (`MsalInterceptor`) を `app.module.ts` に追加できます。 `MsalInterceptor`はトークンを取得し、`protectedResourceMap`に基づいて API 呼び出し内のすべての Http 要求に追加します。 構成と使用の詳細については、 [MsalInterceptor のドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/msal-interceptor) を参照してください。

```js
import { NgModule } from '@angular/core';
import { HTTP_INTERCEPTORS } from '@angular/common/http';
import { AppComponent } from './app.component';
import { MsalModule, MsalService, MsalGuard, MsalInterceptor, MsalBroadcastService, MsalRedirectComponent } from "@azure/msal-angular";
import { PublicClientApplication, InteractionType, BrowserCacheLocation } from "@azure/msal-browser";

@NgModule({
    imports: [
        MsalModule.forRoot( new PublicClientApplication({ // MSAL Configuration
            auth: {
                clientId: "Your client ID",
                authority: "Your authority",
                redirectUri: "Your redirect Uri",
            },
            cache: {
                cacheLocation : BrowserCacheLocation.LocalStorage,
            },
            system: {
                loggerOptions: {
                    loggerCallback: () => {},
                    piiLoggingEnabled: false
                }
            }
        }), {
            interactionType: InteractionType.Redirect, // MSAL Guard Configuration
        }, {
            interactionType: InteractionType.Redirect, // MSAL Interceptor Configuration
            protectedResourceMap: new Map([
                ['https://graph.microsoft.com/v1.0/me', ['user.read']],
                ['https://api.myapplication.com/users/*', ['customscope.read']],
                ['http://localhost:4200/about/', null] 
            ])
        })
    ],
    providers: [
        {
            provide: HTTP_INTERCEPTORS,
            useClass: MsalInterceptor,
            multi: true
        },
        MsalService,
        MsalGuard,
        MsalBroadcastService
    ],
    bootstrap: [AppComponent, MsalRedirectComponent]
})
export class AppModule {}
```

`MsalInterceptor`の使用は省略可能です。 代わりに acquireToken API を使用してトークンを明示的に取得することもできます。

`MsalInterceptor`は便宜上提供されており、すべてのユース ケースに適合しない場合があることに注意してください。 `MsalInterceptor`で対処されていない特定のニーズがある場合は、独自のインターセプターを記述します。

### イベントを購読する

MSAL は、認証と MSAL に関連するイベントを出力するイベント システムを提供します。 イベントを使用するには、コンポーネントまたはサービスのコンストラクターに `MsalBroadcastService` を追加します。

#### 1. イベントを購読する方法

```js
import { EventMessage, EventType } from '@azure/msal-browser';
import { filter } from 'rxjs/operators';

this.msalBroadcastService.msalSubject$
    .pipe(
        filter((msg: EventMessage) => msg.eventType === EventType.LOGIN_SUCCESS)
    )
    .subscribe((result) => {
        // do something here
    });
```

#### 2. 利用可能なイベント

MSAL で使用できるイベントの一覧については、 [`@azure/msal-browser` イベントのドキュメントを参照してください。](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/events.md)

#### 3. サブスクライブを解除する

サブスクリプションの解除は重要です。 コンポーネントに `ngOnDestroy()` を実装してサブスクリプションを解除します。

```js
import { EventMessage, EventType } from '@azure/msal-browser';
import { filter, Subject, takeUntil } from 'rxjs';

private readonly _destroying$ = new Subject<void>();

this.msalBroadcastService.msalSubject$
    .pipe(
        filter((msg: EventMessage) => msg.eventType === EventType.LOGIN_SUCCESS),
        takeUntil(this._destroying$)
    )
    .subscribe((result) => {
        this.checkAccount();
    });

ngOnDestroy(): void {
    this._destroying$.next(null);
    this._destroying$.complete();
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/logging"} -->
## MSAL Angular でのログ記録 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/logging
- Service: msal / msal-angular
- Article date: 2025-05-21
- Summary: MSAL Angular でのログ記録について説明します

ロガー定義には、次のプロパティがあります。

1. correlationId
2. logLevel
    - logLevel には、 `Error`、 `Warning`、 `Info`、 `Trace`、および `Verbose`
3. piiLoggingEnabled

次に示すように、アプリでログ記録を有効にすることができます。

```js
import { LogLevel, PublicClientApplication } from '@azure/msal-browser';

export function loggerCallback(logLevel, message) {
    console.log(message);
}

@NgModule({
    imports: [ 
        MsalModule.forRoot(new PublicClientApplication({
            auth: {
                clientId: 'Your client ID',
            },
            system: {
                loggerOptions: {
                    loggerCallback,
                    piiLoggingEnabled: true,
                    logLevel: LogLevel.Info
                }
            }
        }))
    ]
})
```

`logger`は、`MsalService.setLogger()`を使用して動的に設定することもできます。

```js
this.authService.setLogger(new Logger({
    loggerCallback: (logLevel, message, piiEnabled) => {
        console.log('MSAL Logging: ', message);
    },
    piiLoggingEnabled: false,
    logLevel: LogLevel.Info
}));
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/msal-guard"} -->
## MSAL Guard を使用してルートを保護する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/msal-guard
- Service: msal / msal-angular
- Article date: 2026-03-15
- Summary: MsalGuard を使用してルートを保護し、MSAL Angular アプリケーションで認証を要求する方法について説明します

MSAL Angular には、 `MsalGuard`、ルートを保護するために使用できるクラスが用意されており、保護されたルートにアクセスする前に認証が必要です。 このドキュメントでは、 `MsalGuard`を使用する場合の構成と考慮事項について詳しく説明します。

`MsalGuard` は、ユーザー エクスペリエンスを向上させるために使用できる便利なクラスですが、セキュリティに依存すべきではありません。 攻撃者はクライアント側のガードを回避する可能性があり、ユーザーがアクセスしてはならないデータがサーバーから返されないようにする必要があります。

また、特定のニーズに対応するルート ガードが必要な場合もあります。 `MsalGuard`がこれらのすべてのニーズを満たしていない場合は、独自のガードを記述することをお勧めします。

### Configurations

#### *app.module.ts* と *app-routing.module.ts* での `MsalGuard` の設定

`MsalGuard` は、設定とともに、*app.module.ts* 内でアプリケーションのプロバイダーとして追加できます。 インポートでは、MSAL のインスタンスと、2 つの Angular 固有の構成オブジェクトが取り込まれます。 2 番目の引数は、[`MsalGuardConfiguration`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/msal.guard.config.ts)の値、省略可能な`interactionType`、および省略可能な`authRequest`を含む`loginFailedRoute` オブジェクトです。

`MsalGuard`は、app-routing.module.ts内のルートを保護するために使用*されます*。 次のコード サンプルでは、`MsalGuard` ルートに`Profile`を追加する方法を示します。 `Profile` ルートを保護することは、ユーザーが [`Login`] ボタンを使用してサインインしない場合でも、`Profile` ルートにアクセスしようとしたり、[`Profile`] ボタンをクリックしようとした場合でも、`MsalGuard`は、`Profile` ページを表示する前に、ポップアップまたはリダイレクトを使用してユーザーに認証を求めるメッセージを表示することを意味します。

構成は次のようになります。 アプリ用に MSAL Angular を構成する他の方法については [、構成ドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/configuration) を参照してください。ルーティングの `MsalConfiguration` オブジェクトとインターフェイスの詳細については、以下のセクションを参照してください。

```javascript
// app.module.ts
import { NgModule } from '@angular/core';
import { HTTP_INTERCEPTORS, HttpClientModule } from "@angular/common/http";
import { MsalModule, MsalRedirectComponent, MsalGuard } from '@azure/msal-angular'; // Import MsalInterceptor
import { InteractionType, PublicClientApplication } from '@azure/msal-browser';
import { AppComponent } from './app.component';
import { AppRoutingModule } from './app-routing.module';

@NgModule({
    declarations: [
        AppComponent,
    ],
    imports: [
        MsalModule.forRoot( new PublicClientApplication({
            // MSAL Configuration
        }), {
            // MSAL Guard Configuration
            interactionType: InteractionType.Redirect,
            authRequest: {
                scopes: ['user.read']
            },
            loginFailedRoute: '/login-failed'
        }, {
            // MSAL Interceptor Configurations
        }),
        AppRoutingModule
    ],
    providers: [
        // ...
        MsalGuard
    ],
    bootstrap: [AppComponent, MsalRedirectComponent]
})
export class AppModule { }
```

```javascript
// app-routing.module.ts
import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';
import { HomeComponent } from './home/home.component';
import { ProfileComponent } from './profile/profile.component';
import { MsalGuard } from '@azure/msal-angular';

const routes: Routes = [
    {
        path: 'profile',
        component: ProfileComponent,
        canActivate: [MsalGuard]
    },
    {
        path: '',
        component: HomeComponent
    },
];

@NgModule({
    imports: [RouterModule.forRoot(routes)],
    exports: [RouterModule]
})
export class AppRoutingModule { }
```

#### 相互作用の種類

対話の種類を設定すると、 `MsalGuard` が対話形式でログインを求める方法が決まります。 `InteractionType`は`@azure/msal-browser`からインポートし、`Popup`または`Redirect`に設定できます。

#### オプションの authRequest

省略可能な `authRequest` は、必須ではない高度な機能です。 ただし、スコープに対して事前に同意を得ることができるように、`authRequest`を使用して`MsalGuardConfiguration`に`scopes`を設定することをお勧めします。 `scopes`の同意が事前に同意されていない場合は、スコープを段階的に取得できます。 これにより、同意ダイアログがアプリ ユーザーに複数回表示される可能性があります。

必要なスコープに事前に同意することは、上記のコードサンプルと当社の[サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples)で示されています。

要求オブジェクトに使用できるパラメーターはすべて、 [`PopupRequest`](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/popuprequest) と [`RedirectRequest`](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/redirectrequest)で確認できます。

#### ログインに失敗したルート

`loginFailedRoute`文字列は、`MsalGuardConfiguration`に設定できます。 ログインが必要で失敗した場合、 `MsalGuard` はこのルートにリダイレクトされます。

[構成](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/samples/msal-angular-samples/angular-modules-sample/src/app/app.module.ts#L66)と[アプリ ルーティング モジュール](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/samples/msal-angular-samples/angular-modules-sample/src/app/app-routing.module.ts#L20)で実装する例については、Angular のサンプルを参照してください。

基本型の違いにより、 `CanLoad` インターフェイスを使用する Angular 9 アプリケーションでは、障害時のリダイレクトは使用できません。

#### Interfaces

`canActivate`に加えて、`MsalGuard`では`canActivateChild`と`canLoad`も実装され、これらは*app-routing.module.ts*のルート定義に追加できます。 これらは、 [以前の MSAL Angular v2 Angular 11 サンプル アプリケーション](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/samples/msal-angular-v2-samples/angular11-sample-app/src/app/app-routing.module.ts)と以下で使用されています。 インターフェイスの詳細については、 [Angular のドキュメント](https://angular.io/api/router)を参照してください。

```js
const routes: Routes = [
    {
        path: 'profile',
        canActivateChild: [MsalGuard],
        children: [
        {
            path: '',
            component: ProfileComponent
        },
        {
            path: 'detail',
            component: DetailComponent
        }
        ]
    },
    { 
        path: 'lazyLoad', 
        loadChildren: () => import('./lazy/lazy.module').then(m => m.LazyModule),
        canLoad: [MsalGuard]
    },
];
```

### MSAL Guard を使用する場合の考慮事項

#### ホーム ページでの MSAL Guard の使用

最初のページで `MsalGuard` を設定することをお勧めします。ユーザーがアプリケーションにアクセスしたときにログインするように求めるメッセージが表示される場合です。 `login`の`ngOnInit`で`app.component.ts`を呼び出すことはお勧めしません。これにより、リダイレクトのループが発生する可能性があるためです。

その他の推奨事項は、ルーティング戦略によって異なります。以下のセクションで確認できます。

#### パス ルーティングでの MSAL Guard の使用

Angular アプリで `PathLocationStrategy` とリダイレクトを使用する場合は、リダイレクト専用のルートを使用することをお勧めします。これにより、ループを防ぐことができます。 このルートは `redirectUri`でもあり、 `MsalGuard`によって保護されないようにする必要があります。

```javascript
const routes: Routes = [
    {
        path: 'profile',
        component: ProfileComponent,
        canActivate: [MsalGuard]
    },
    {
        // Dedicated route for redirects
        path: 'auth', 
        component: MsalRedirectComponent
    },
    {
        path: '',
        component: HomeComponent
    }
];
```

アプリにアクセスしたときにユーザーをログインするには、 `PathLocationStrategy`を使用するときは、次のことをお勧めします。

- 初期ページでの `MsalGuard` の設定
- `redirectUri`を`'http://localhost:4200/auth'`に設定します
- `'auth'` パスをルートに追加し、`MsalRedirectComponent`をコンポーネントとして設定します (このルートは`MsalGuard`で保護しないでください)。
- `MsalRedirectComponent`がブートストラップされていることを確認する
- オプション: すべてのルートを保護する場合は、すべてのルートに `MsalGuard` を追加する

[Angular Modules サンプルでは、](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples/angular-modules-sample)`PathLocationStrategy`を使用し、`MsalGuard`でルートを保護する方法を示します。

#### ハッシュ ルーティングでの MSAL Guard の使用

Angular アプリで`HashLocationStrategy`を使用する場合は、app-routing.module.tsでプレースホルダー ルート (`/code` など) を*設定することを強*くお勧めします。これにより、Microsoft Entra IDがハッシュで認証コードの応答を返すときに Angular ルーターがトリガーされないようにします。そうせずに認証を完了する際に問題が発生する可能性があるためです。 これらのプレースホルダー ルートは、 `MsalGuard`によって保護されるべきではありません。また、ページ読み込み時に対話をトリガーしたり、保護された API 呼び出しを行ったりするコンポーネントを指すべきではありません。

```javascript
const routes: Routes = [
  {
    path: 'profile',
    component: ProfileComponent,
    canActivate: [MsalGuard]
  },
  {
    // Needed for hash routing
    path: 'code',
    component: HomeComponent
  },
  {
    path: '',
    component: HomeComponent
  }
];
```

MSAL 構成の `redirectUri` もホーム ページに設定する必要があります。

アプリにアクセスしたときにユーザーをログインするには、 `HashLocationStrategy`を使用するときは、次のことをお勧めします。

- 初期ページでの `MsalGuard` の設定
- プレースホルダー ルートに `MsalGuard` を設定しない (例: `/code`、 `/error`)
- `MsalRedirectComponent`がブートストラップされていることを確認する
- 必要に応じて、すべてのルートを保護する場合は、残りのすべてのルートに `MsalGuard` を追加します

を使用し、`HashLocationStrategy`でルートを保護する方法を示す、`MsalGuard`を参照してください。

### msal-angular v1 から v2 への変更

- **構成**: `MsalAngularConfiguration` は非推奨となり、機能しなくなりました。 `MsalGuard`の構成は、`MsalGuardConfiguration`を使用して行われるようになりました。
- **インターフェイス**: `MsalGuard`は、`CanActivateChild`に加えて`CanLoad`と`CanActivate`を実装するようになりました。 詳細については、 `Interfaces` に関する上記のセクションを参照してください。
- **失敗時のリダイレクト**: `MsalGuard` 構成に、構成できる `loginFailedRoute` が含まれるようになりました。 詳細については、 `loginFailedRoute` 上のセクションを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/msal-interceptor"} -->
## MSAL インターセプターの使用 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/msal-interceptor
- Service: msal / msal-angular
- Article date: 2026-03-15
- Summary: MsalInterceptor を使用して、Angular の HTTP 要求にトークンを自動的に取得してアタッチする方法について説明します

MSAL Angular には、既知の保護されたリソースに対して Angular `Interceptor` クライアントを使用する送信要求のトークンを自動的に取得する`http` クラスが用意されています。 このドキュメントでは、 `MsalInterceptor`の構成と使用について詳しく説明します。

`MsalInterceptor` API の代わりに`acquireTokenSilent`を直接使用することをお勧めしますが、`MsalInterceptor`の使用は省略可能であることに注意してください。 代わりに acquireToken API を使用してトークンを明示的に取得することもできます。

`MsalInterceptor`は便宜上提供されており、すべてのユース ケースに適合しない場合があることに注意してください。 `MsalInterceptor`で対処されていない特定のニーズがある場合は、独自のインターセプターを記述することをお勧めします。

### コンフィギュレーション

#### *app.module.ts* での `MsalInterceptor` の設定

`MsalInterceptor` は、設定とともに、*app.module.ts* 内でアプリケーションのプロバイダーとして追加できます。 インポートでは、MSAL のインスタンスと、2 つの Angular 固有の構成オブジェクトが取り込まれます。 3 番目の引数は [`MsalInterceptorConfiguration`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/msal.interceptor.config.ts) オブジェクトであり、 `interactionType`、 `protectedResourceMap`、および省略可能な `authRequest`の値が含まれます。

構成は次のようになります。 アプリ用に MSAL Angular を構成する他の方法については、 [構成ドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/configuration) を参照してください。

```javascript
import { NgModule } from '@angular/core';
import { HTTP_INTERCEPTORS, HttpClientModule } from "@angular/common/http";
import { AppComponent } from './app.component';
import { MsalModule, MsalRedirectComponent, MsalGuard, MsalInterceptor } from '@azure/msal-angular'; // Import MsalInterceptor
import { InteractionType, PublicClientApplication } from '@azure/msal-browser';

@NgModule({
    declarations: [
        AppComponent,
    ],
    imports: [
        MsalModule.forRoot( new PublicClientApplication({
            // MSAL Configuration
        }), {
            // MSAL Guard Configuration
        }, {
            // MSAL Interceptor Configurations
            interactionType: InteractionType.Redirect,
            protectedResourceMap: new Map([ 
                ['Enter_the_Graph_Endpoint_Here/v1.0/me', ['user.read']]
            ])
        })
    ],
    providers: [
        {
            provide: HTTP_INTERCEPTORS, // Provides as HTTP Interceptor
            useClass: MsalInterceptor,
            multi: true
        },
        MsalGuard
    ],
    bootstrap: [AppComponent, MsalRedirectComponent]
})
export class AppModule { }
```

#### 相互作用の種類

`MsalInterceptor`はトークンをサイレントで取得するように設計されていますが、サイレント要求が失敗した場合は、対話形式でトークンの取得にフォールバックします。 `InteractionType`は`@azure/msal-browser`からインポートし、`Popup`または`Redirect`に設定できます。

```javascript
{
    interactionType: InteractionType.Redirect,
    protectedResourceMap: new Map([ 
        ['Enter_the_Graph_Endpoint_Here/v1.0/me', ['user.read']]
    ])
}
```

#### 保護されたリソース マップ

保護されたリソースと対応するスコープは、`protectedResourceMap`構成の`MsalInterceptor`として提供されます。

`protectedResourceMap` コレクションに指定する URL は、大文字と小文字が区別されます。 リソースごとに、アクセス トークンで返されるように要求されているスコープを追加します。

例えば次が挙げられます。

- `["user.read"]` 向け Microsoft Graph
- `["<Application ID URL>/scope"]` カスタム Web API の場合 (つまり、 `api://<Application ID>/access_as_user`)

リソースのスコープは、次の方法で指定できます。

1. スコープの配列。HTTP メソッドに関係なく、そのリソースに対するすべての HTTP 要求に追加されます。

```javascript
{
    interactionType: InteractionType.Redirect,
    protectedResourceMap: new Map<string, Array<string> | null>([
        ["https://graph.microsoft.com/v1.0/me", ["user.read", "profile"]],
        ["https://myapplication.com/user/*", ["customscope.read"]]
    ]),
}
```

1. 特定の HTTP メソッドに対してのみスコープをアタッチする `ProtectedResourceScopes`の配列。

```javascript
{
    interactionType: InteractionType.Redirect,
    protectedResourceMap: new Map<string, Array<string|ProtectedResourceScopes> | null>([
        ["https://graph.microsoft.com/v1.0/me", ["user.read"]],
        ["http://myapplication.com", [
            {
                httpMethod: "POST",
                scopes: ["write.scope"]
            }
        ]]
    ])
}
```

リソースのスコープには、文字列と `ProtectedResourceScopes`の組み合わせを含めることができます。 次の例では、 `GET` 要求にはスコープ `"all.scope"` と `"read.scope"`が含まれますが、 `PUT` 要求には `"all.scope"`があります。

```javascript
{
    interactionType: InteractionType.Redirect,
    protectedResourceMap: new Map<string, Array<string|ProtectedResourceScopes> | null>([
        ["http://myapplication.com", [
            "all.scope",
            {
                httpMethod: "GET",
                scopes: ["read.scope"]
            },
            {
                httpMethod: "POST",
                scopes: ["info.scope"]
            }
        ]]
    ])
}
```

1. リソースが保護されず、トークンを取得しないことを示す、 `null`のスコープ値。 `protectedResourceMap`に含まれていないリソースは、既定では保護されません。 保護されていない特定のリソースを指定すると、リソース上の一部のルートを保護する場合や保護されないルートがある場合に便利です。 `protectedResourceMap`の順序が重要であるため、同様のベース URL またはワイルドカードの前に null リソースを配置する必要があることに注意してください。

```javascript
{
    interactionType: InteractionType.Redirect,
    protectedResourceMap: new Map<string, Array<string> | null>([
        ["https://graph.microsoft.com/v1.0/me", ["user.read", "profile"]],
        ["https://myapplication.com/unprotected", null],
        ["https://myapplication.com/unprotected/post", [{ httpMethod: 'POST', scopes: null }]],
        ["https://myapplication.com", ["custom.scope"]]
    ]),
}
```

`protectedResourceMap`に関するその他の注意事項:

- **ワイルドカード**: `protectedResourceMap` では、ワイルドカードに `*` を使用できます。 ワイルドカードを使用する場合、 `protectedResourceMap`で複数の一致するエントリが見つかった場合は、見つかった最初の一致が ( `protectedResourceMap`の順序に基づいて) 使用されます。
- **相対パス**: アプリケーションに相対リソース パスがある場合は、 `protectedResourceMap`に相対パスを指定する必要があります。 これは、ngx-translate で発生する可能性のある問題にも当てはまります。 `protectedResourceMap`の相対パスは、アプリによっては先頭のスラッシュが必要な場合と必要ない場合があり、両方を試す必要がある場合があることに注意してください。

#### 厳密な照合 (`strictMatching`)

msal-angular v5 では、 `protectedResourceMap` エントリの URL コンポーネント パターン マッチングでは、既定で厳密な一致セマンティクスが使用されます。 この動作は、`strictMatching`の `MsalInterceptorConfiguration` フィールドによって制御されます。

Important

アプリケーション `protectedResourceMap` キーを動的に設定し (たとえば、環境ファイル、 `APP_INITIALIZER`、JSON 構成から)、それらのキーがサブパスやワイルドカードのないベース URL である場合、厳密な照合により、 `Authorization` ヘッダーが自動的にアタッチされない可能性があります。 これにより、 **ビルド時エラーがなく、要求ごとの警告も発生しない 401 エラーが発生します。 `strictMatching` が明示的に構成されていない場合は、1 回限りの初期化警告になります**。 詳細については、 厳密な照合のトラブルシューティング を参照してください。

##### 厳密な照合の変更点

| Behavior | レガシ (`strictMatching: false`) | Strict (v5 の既定値) |
| --- | --- | --- |
| メタ文字エスケープ | `.` およびその他の正規表現メタ文字はエスケープ **されません** 。正規表現演算子として機能する | すべてのメタ文字 (`.`を含む) は**リテラル**として扱われます |
| アンカー設定 | パターンは文字列内の任意の場所と一致する可能性があります | パターンは **完全な文字列** と一致する必要があります (`^…$`) |
| ホストワイルドカード (`*`) | `*` を含む任意の文字シーケンスに一致します。 `.` | `*`は、を含`.`文字シーケンスと一致します (ワイルドカードは 1 つの DNS ラベル内に留まる) |
| パス/検索/ハッシュ ワイルドカード (`*`) | `*` 任意の文字シーケンスに一致します | `*` 任意の文字シーケンスと一致します (変更なし) |
| `?` 文字 | 基になる正規表現に渡される | **リテラル**として扱われます`?` (ワイルドカードではなく、URL クエリ文字列区切り記号) |

厳密に一致する場合 (v5 の既定値):

- `*.contoso.com` のようなパターンは `app.contoso.com` には一致しますが、`a.b.contoso.com` には**一致しません**（ワイルドカードはドット区切りをまたぐことはできません）。
- `https://graph.microsoft.com/v1.0/me`のようなパターンは、その正確な URL にのみ一致します。

##### 一般的なエラー パターン

次の `protectedResourceMap` キー パターンは従来の一致では機能しますが、厳密な一致では警告なしに失敗します。

| キーパターン | 送信リクエスト URL | 厳密な照合の結果 | 修正 |
| --- | --- | --- | --- |
| `https://api.example.com` | `https://api.example.com/v1/users` | 一致しません — キーはパス `/` に解決されますが、リクエストのパスは `/v1/users` です | `https://api.example.com/*` |
| `https://api.example.com/` | `https://api.example.com/v1/users` | 一致なし — 末尾のスラッシュはパターンを正確に固定します `/` | `https://api.example.com/*` |
| `environment.apiConfig.uri` (例: `https://api.example.com`) | `https://api.example.com/v1/users` | 一致なし - 上記と同じ | ``${environment.apiConfig.uri}/*`` |

##### v5 での既定の動作 (構成は必要ありません)

厳密な照合は既定で有効になっています。 追加の構成は必要ありません。

```javascript
{
    interactionType: InteractionType.Redirect,
    protectedResourceMap: new Map([
        ["https://*.contoso.com/api", ["contoso.scope"]],
        ["https://graph.microsoft.com/v1.0/me", ["user.read"]]
    ])
    // strictMatching defaults to true in v5
}
```

##### 従来の照合を無効にする

パターンが v4 の緩い一致に依存している場合は、レガシ動作を一時的に保持するように `strictMatching: false` を設定できます。

Note

従来の一致 (`strictMatching: false`) は下位互換性のために提供されており、今後のメジャー バージョンでは削除される可能性があります。 厳密な一致を使用するように、 `protectedResourceMap` パターンを更新することをお勧めします。

```javascript
{
    interactionType: InteractionType.Redirect,
    protectedResourceMap: new Map([
        ["https://*.contoso.com/api", ["contoso.scope"]],
        ["https://graph.microsoft.com/v1.0/me", ["user.read"]]
    ]),
    strictMatching: false  // Use legacy matching for backwards compatibility
}
```

##### 環境駆動型構成のガイダンス

`protectedResourceMap` キーが Angular `environment` 値 (`environment.apiConfig.uri` など) を参照している場合は、それらの値が**正確なパス** (`https://graph.microsoft.com/v1.0/me` など) か**ベア ベース URL** (`https://api.example.com` など) であるかを確認します。 厳密なパスは厳密な一致で正しく機能し、特別な処理は必要ありません。

```javascript
export function MSALInterceptorConfigFactory(): MsalInterceptorConfiguration {
  const protectedResourceMap = new Map<string, Array<string>>();
  // environment.apiConfig.uri is an exact path (e.g. "https://graph.microsoft.com/v1.0/me")
  // — strict matching works correctly
  protectedResourceMap.set(environment.apiConfig.uri, environment.apiConfig.scopes);

  return {
    interactionType: InteractionType.Redirect,
    protectedResourceMap,
  };
}
```

環境の値がベア ベース URL で、サブパスと一致する必要がある場合は、 `/*` ワイルドカードを追加します。

```javascript
  // environment.apiConfig.uri is a base URL (e.g. "https://api.example.com")
  // Append /* to match all sub-paths
  protectedResourceMap.set(`${environment.apiConfig.uri}/*`, environment.apiConfig.scopes);
```

キーシェイプがビルド時に認識されない真に **動的な** 構成 (たとえば、 `APP_INITIALIZER`、 `fetch`経由で読み込まれた JSON、 `platformBrowserDynamic`) の場合は、 `strictMatching: false` を一時的な安全な既定値として設定します。 コード例については、「 修正オプション-オプション B 」を参照してください。

##### 厳密な照合のトラブルシューティング

###### Symptoms

- API 要求は、 v5 にアップグレードした後 (または 5.0.x → 5.1.x などの v5 マイナー バージョン間) に `@azure/msal-angular` を返します。
- `Authorization: Bearer <token>` ヘッダーが送信 HTTP 要求に**含まれていない**。
- ビルド時またはランタイム エラーは報告されません。エラーは **サイレントです**。
- この問題は、API ベース URL が開発と異なる特定の環境 (ステージング/運用など) でのみ発生する可能性があります。

###### 修正オプション

**オプション A: 厳密な照合を使用するようにキーを更新する (推奨)**

厳密な一致規則に一致する正確なパスまたはワイルドカードを使用するように、 `protectedResourceMap` キーを更新します。 厳密な照合の方が安全で予測しやすいため、この方法をお勧めします。

```javascript
{
    interactionType: InteractionType.Redirect,
    protectedResourceMap: new Map([
        // Exact path — matches only this URL
        ["https://graph.microsoft.com/v1.0/me", ["user.read"]],
        // Wildcard — matches all sub-paths of the API
        ["https://api.example.com/v1/*", ["api.scope"]]
    ])
    // strictMatching defaults to true — no need to set it
}
```

**オプション B: `strictMatching: false` を設定する (動的構成のフォールバック)**

`protectedResourceMap` キーが実行時に動的に読み込まれ (`APP_INITIALIZER`、JSON 構成、`platformBrowserDynamic`など)、正確なパスやワイルドカードが含まれていることを保証できない場合は、`strictMatching: false`を一時的な安全な既定値として設定します。

```javascript
{
    interactionType: InteractionType.Redirect,
    protectedResourceMap: new Map([
        [config.apiUri, config.apiScopes]
    ]),
    // Dynamic keys may be base URLs without wildcards.
    // Remove once keys are migrated to exact paths or wildcard patterns.
    strictMatching: false
}
```

Note

従来の一致 (`strictMatching: false`) は下位互換性のために提供されており、今後のメジャー バージョンでは削除される可能性があります。

###### 実行時警告

`MsalInterceptor`が明示的に構成されていない場合、初期化中に MSAL ロガーを介して `strictMatching`が出力されます。 この警告が表示された場合は、上記の修正オプションに従ってください。

#### オプションの authRequest

`authRequest`で設定できるオプションの`MsalInterceptorConfiguration`の詳細については、[こちらのマルチテナント ドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/multi-tenant#dynamic-auth-request)を参照してください。

### msal-angular v1 から v2 への変更

Note

MSAL Angular v1 の`unprotectedResourceMap`の`MsalAngularConfiguration`は非推奨となり、機能しなくなりました。

- `protectedResourceMap` は `MsalInterceptorConfiguration` オブジェクトに移動され、 `Map<string, Array<string|ProtectedResourceScopes>>`として渡すことができます。 `MsalAngularConfiguration` は非推奨となり、機能しなくなりました。
- すべてのルートを保護するためにルート ドメインを `protectedResourceMap` に配置することはサポートされなくなりました。 代わりにワイルドカード マッチングを使用してください。

スコープを構成する方法の詳細については、 [FAQ](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/FAQ.md) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/multi-tenant"} -->
## マルチテナント アプリケーションのサポート - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/multi-tenant
- Service: msal / msal-angular
- Article date: 2025-05-21
- Summary: MSAL Angular でのマルチテナント アプリケーションのサポートの詳細

既定では、MSAL は、構成で指定されていない場合に、権限内のテナントを "共通" に設定するため、アプリケーションのマルチテナント サポートがあります。これにより、すべてのMicrosoft アカウントがアプリケーションに対して認証できるようになります。 マルチテナントの動作に関心がない場合は、次に示すように、`authority`で MSAL をインスタンス化するときに、`app.module.ts`構成プロパティを設定する必要があります。

```js
@NgModule({
  imports: [
    MsalModule.forRoot({ // MSAL Configuration
      auth: {
        clientId: 'CLIENT_ID_HERE',
        authority: 'https://login.microsoftonline.com/TENANT_ID_HERE',
        redirectUri: 'http://localhost:4200',
        postLogoutRedirectUri: 'http://localhost:4200'
      },
      // Additional configuration here
    });
  ]
})
export class AppModule {}
```

マルチテナント認証を許可し、すべてのMicrosoft アカウントユーザーにアプリケーションの使用を許可しない場合は、ログインが許可されているテナントのみにトークン発行者をフィルター処理する独自の方法を指定する必要があります。

### テナントの変更

次に示すように、関連するコンポーネントで MSAL の新しいインスタンスをインスタンス化することで、テナントを動的に設定することもできます。

```js
import { PublicClientApplication } from '@azure/msal-browser';
import { MsalService } from '@azure/msal-angular';

@Component({})
export class AppComponent implements OnInit {
  constructor(
    private authService: MsalService
  ) {}

  ngOnInit(): void {
    this.authService.instance = new PublicClientApplication({
      auth: {
        clientId: 'CLIENT_ID_HERE',
        authority: 'https://login.microsoftonline.com/TENANT_ID_HERE',
        redirectUri: 'http://localhost:4200',
        postLogoutRedirectUri: 'http://localhost:4200'
      }
    });
  }
```

### 動的認証リクエスト

既定では、MsalGuard と MsalInterceptor は構成で設定された静的プロパティを使用します。どちらも、認証に使用されるパラメーターを動的に変更できるように、 `authRequest`のメソッドを使用して構成することもできます。

#### MsalInterceptor - 動的認証要求 (マルチテナント トークン)

`organizations`または`common`がテナントとして使用されている場合は、すべてのトークンがユーザーのホーム テナントに対して要求されます。 ただし、これは望ましい結果ではない可能性があります。 ユーザーがゲストとして招待された場合、トークンは間違った機関から取得されている可能性があります。

`authRequest` のをメソッドに設定すると、認証要求を動的に変更できます。 たとえば、ゲスト ユーザーを使用するときに、アカウントのホーム テナントに基づいて権限を設定できます。 `authRequest`のプロパティは変更できますが、常に次のように`originalAuthRequest`を拡張する必要があります。

```js
export function MSALInterceptorConfigFactory(): MsalInterceptorConfiguration {
  const protectedResourceMap = new Map<string, Array<string>>();
  protectedResourceMap.set("https://graph.microsoft.com/v1.0/me", ["user.read"]);
  
  return {
    interactionType: InteractionType.Popup,
    protectedResourceMap,
    authRequest: (msalService, httpReq, originalAuthRequest) => {
      return {
        ...originalAuthRequest,
        authority: `https://login.microsoftonline.com/${originalAuthRequest.account?.tenantId ?? 'organizations'}`
      };
    }
  };
}
...

@NgModule({
  declarations: [...],
  imports: [...],
  providers: [
    ...
    {
      provide: MSAL_INTERCEPTOR_CONFIG,
      useFactory: MSALInterceptorConfigFactory
    }
  ]
});

```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/performance"} -->
## クライアント側ナビゲーションにルーターを使用するように MSAL を構成する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/performance
- Service: msal / msal-angular
- Article date: 2025-05-21
- Summary: クライアント側ナビゲーションにルーターのナビゲーション機能を使用するように MSAL Angular を構成する方法

既定では、MSAL.js アプリケーション内の 1 つのページから別のページに移動する必要がある場合は、 `window.location`再割り当てされ、フレーム全体がもう一方のページにリダイレクトされ、アプリケーションが再レンダリングされます。 Angular Router を使用している場合は、ルーターが "クライアント側" ナビゲーションを有効にし、必要に応じてページの部分のみを表示または非表示にするため、これは望ましくない可能性があります。

現在、MSAL.js がアプリケーション内のあるページから別のページに移動するシナリオがあります。 アプリケーションで次 **のすべてを** 実行している場合は、引き続きお読みください。

- アプリケーションがポップアップ フローではなくリダイレクト フローを使用してログインしている
- `PublicClientApplication` が `auth.navigateToLoginRequestUrl: true` で構成されている (既定)
- アプリケーションには、共有の`redirectUri`を使用して`loginRedirect`/`acquireTokenRedirect`を呼び出す可能性があるページがあります。つまり、`http://localhost` を redirectUri として使用して、`http://localhost/protected` から `loginRedirect` を呼び出します。

アプリケーションで上記のすべての処理を行っている場合は、MSAL が使用するメソッドをオーバーライドして、 `MsalCustomNavigationClient` をインポートし、 `setNavigationClient`を呼び出します。

**注**: セキュリティ修正のため、`MsalCustomNavigationClient`が true に設定され、リダイレクトを処理している場合、`Router`は Angular `navigateToLoginRequestUrl`を使用してクライアント側を移動しません。 これは、今後のリリースで対処される既知の問題です。

### 実装例

次の例では、Angular `Router`を使用するときにこれを実装する方法を示します。 Angular Router の詳細については、 [こちらを](https://angular.io/guide/router)参照してください。Angular 用にこれを実装する完全なサンプル アプリ [については、こちらを参照してください](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/samples/msal-angular-v2-samples/angular10-sample-app)。

```javascript
import { Component, OnInit, Inject } from '@angular/core';
import { Router } from '@angular/router';
import { Location } from '@angular/common';
import { MsalService, MsalBroadcastService, MSAL_GUARD_CONFIG, MsalGuardConfiguration, MsalCustomNavigationClient } from '@azure/msal-angular';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent implements OnInit, OnDestroy {

  constructor(
    @Inject(MSAL_GUARD_CONFIG) private msalGuardConfig: MsalGuardConfiguration,
    private authService: MsalService,
    private msalBroadcastService: MsalBroadcastService,
    private router: Router,
    private location: Location
  ) {
    const customNavigationClient = new MsalCustomNavigationClient(this.authService, this.router, this.location);
    this.authService.instance.setNavigationClient(customNavigationClient);
  }

  ngOnInit(): void {
    // Additional code
  }
}

```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/public-apis"} -->
## MSAL Angular で一般的に使用されるパブリック API - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/public-apis
- Service: msal / msal-angular
- Article date: 2025-05-21
- Summary: MSAL Angular で一般的に使用されるパブリック API

ここで開始する前に、 [アプリケーション オブジェクトを初期化](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/initialization)する方法を理解していることを確認してください。

MSAL のログイン API は、サインインしているユーザーの [ID トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)と交換できる`authorization code`を取得します。一方、追加のリソースのスコープと、アプリが API を安全に呼び出せるように、ユーザーが同意したスコープを含む[アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)を取得します。 [ID トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)の詳細を確認します。

### パブリック API

`@azure/msal-angular` では、構成と共に次のものが公開されます。 プロパティとメソッドについては、ライブラリ参照を [参照](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_angular.html) してください。

1. [`MsalService`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/msal.service.ts/)
2. [`MsalGuard`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/msal.guard.ts/)
    - [`MsalGuardConfiguration`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/msal.guard.config.ts/)
3. [`MsalInterceptor`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/msal.interceptor.ts/)
    - [`MsalInterceptorConfiguration`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/msal.interceptor.config.ts/)
4. [`MsalBroadcastService`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/msal.broadcast.service.ts/)
5. [`MsalModule`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/msal.module.ts/)

Angular オブザーバブルを使用したログイン関数と取得トークン関数は、 [IMsalService](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/IMsalService.ts/) にあります。

`@azure/msal-angular` また、次の情報も公開します。

1. [`MsalRedirectComponent`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/msal.redirect.component.ts): リダイレクトの処理に使用されます。 詳細については、 [リダイレクトドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/redirects) を参照してください。
2. [`MsalCustomNavigationClient`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/src/msal.navigation.client.ts): クライアント側のナビゲーションに使用されます。 詳細については、 [パフォーマンスに関するドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/performance) を参照してください。

`@azure/msal-browser`のその他の関数については、[`IPublicClientApplication`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/src/app/IPublicClientApplication.ts)に対応するドキュメント[を参照してください](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/login-user.md)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/redirects"} -->
## MSAL Angular でのリダイレクトの使用 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/redirects
- Service: msal / msal-angular
- Article date: 2026-03-06
- Summary: MSAL Angular でリダイレクトを使用する方法について説明します

MSAL でリダイレクトを使用する場合は、または`MsalRedirectComponent`でリダイレクトを処理する`handleRedirectObservable`。

以下の Angular スタンドアロン コンポーネントで MSAL Angular を使用するための具体的なガイダンスが追加されていることに注意してください。

1. `MsalRedirectComponent`
2. `handleRedirectObservable`を手動で購読
3. スタンドアロン コンポーネントを使用したリダイレクト

### 1. `MsalRedirectComponent`: 専用の `handleRedirectObservable` コンポーネント

Note

この方法は、Angular スタンドアロン コンポーネントと互換性がありません。 詳細なガイダンスについては、 以下のスタンドアロン コンポーネントでのリダイレクト に関するセクションを参照してください。

これは、リダイレクトを処理するための推奨されるアプローチです。

- `@azure/msal-angular` には、アプリケーションにインポートできる専用のリダイレクト コンポーネントが用意されています。 `MsalRedirectComponent`をインポートし、これをアプリケーションの`AppComponent`と共に`app.module.ts`にブートストラップすることをお勧めします。これは、コンポーネントが手動で`handleRedirectObservable()`サブスクライブしなくてもすべてのリダイレクトを処理するためです。
- リダイレクト後に機能 (ユーザー アカウント機能、UI の変更など) を実行したいページは、`InteractionStatus.None` でフィルターした `inProgress$` Observable をサブスクライブする必要があります。 これにより、関数の実行時に進行中の相互作用が発生しないようにします。 最後の、つまり最新の `InteractionStatus` も、`inProgress$` Observable をサブスクライブした際に利用できることに注意してください。 相互作用のチェックの詳細については、 [イベント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/events#the-inprogress-observable) に関するドキュメントを参照してください。
- `MsalRedirectComponent`を使用しない場合は、以下の方法で説明するとおり、`handleRedirectObservable()`を使ってリダイレクトを**必ず**自分で処理する必要があります。
- このアプローチの例については [、Angular モジュールのサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/samples/msal-angular-samples/angular-modules-sample/src/app/app.module.ts#L110) を参照してください。

msal.redirect.component.ts

```js
// This component is part of @azure/msal-angular and can be imported and bootstrapped
import { Component, OnInit } from "@angular/core";
import { MsalService } from "./msal.service.ts";

@Component({
  selector: 'app-redirect', // Selector to be added to index.html
  template: ''
})
export class MsalRedirectComponent implements OnInit {
  
  constructor(private authService: MsalService) { }
  
  ngOnInit(): void {    
      this.authService.handleRedirectObservable().subscribe();
  }
  
}

```

index.html

```js
<body>
  <app-root></app-root>
  <app-redirect></app-redirect> <!-- Selector for additional bootstrapped component -->
</body>
```

app.module.ts

```js
import { BrowserModule } from '@angular/platform-browser';
import { BrowserAnimationsModule } from '@angular/platform-browser/animations';
import { NgModule } from '@angular/core';

import { MatButtonModule } from '@angular/material/button';
import { MatToolbarModule } from '@angular/material/toolbar';
import { MatListModule } from '@angular/material/list';

import { AppRoutingModule } from './app-routing.module';
import { AppComponent } from './app.component';
import { HomeComponent } from './home/home.component';
import { ProfileComponent } from './profile/profile.component';

import { HTTP_INTERCEPTORS, HttpClientModule } from '@angular/common/http';
import { IPublicClientApplication, PublicClientApplication, InteractionType, BrowserCacheLocation, LogLevel } from '@azure/msal-browser';
import { MsalGuard, MsalInterceptor, MsalBroadcastService, MsalInterceptorConfiguration, MsalModule, MsalService, MSAL_GUARD_CONFIG, MSAL_INSTANCE, MSAL_INTERCEPTOR_CONFIG, MsalGuardConfiguration, MsalRedirectComponent } from '@azure/msal-angular'; // Redirect component imported from msal-angular

export function loggerCallback(logLevel: LogLevel, message: string) {
  console.log(message);
}

export function MSALInstanceFactory(): IPublicClientApplication {
  return new PublicClientApplication({
    auth: {
      clientId: '00001111-aaaa-2222-bbbb-3333cccc4444',
      redirectUri: 'http://localhost:4200',
      postLogoutRedirectUri: 'http://localhost:4200'
    },
    cache: {
      cacheLocation: BrowserCacheLocation.LocalStorage,
    },
    system: {
      loggerOptions: {
        loggerCallback,
        logLevel: LogLevel.Info,
        piiLoggingEnabled: false
      }
    }
  });
}

export function MSALInterceptorConfigFactory(): MsalInterceptorConfiguration {
  const protectedResourceMap = new Map<string, Array<string>>();
  protectedResourceMap.set('https://graph.microsoft.com/v1.0/me', ['user.read']);

  return {
    interactionType: InteractionType.Redirect,
    protectedResourceMap
  };
}

export function MSALGuardConfigFactory(): MsalGuardConfiguration {
  return { interactionType: InteractionType.Redirect };
}

@NgModule({
  declarations: [
    AppComponent,
    HomeComponent,
    ProfileComponent
  ],
  imports: [
    BrowserModule,
    BrowserAnimationsModule,
    AppRoutingModule,
    MatButtonModule,
    MatToolbarModule,
    MatListModule,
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
  bootstrap: [AppComponent, MsalRedirectComponent] // Redirect component bootstrapped here
})
export class AppModule { }

```

app.component.ts

```js
import { Component, OnInit, Inject, OnDestroy } from '@angular/core';
import { MsalBroadcastService, InteractionStatus } from '@azure/msal-angular';
import { Subject } from 'rxjs';
import { filter, takeUntil } from 'rxjs/operators';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})

export class AppComponent implements OnInit, OnDestroy {
  private readonly _destroying$ = new Subject<void>();

  constructor(
    private msalBroadcastService: MsalBroadcastService
  ) {}

  ngOnInit(): void {
    this.msalBroadcastService.inProgress$
      .pipe(
        filter((status: InteractionStatus) => status === InteractionStatus.None),
        takeUntil(this._destroying$)
      )
      .subscribe(() => {
        // Do user account/UI functions here
      })
  }
```

### 2. `handleRedirectObservable` を手動で購読する

これは推奨される方法ではありませんが、`MsalRedirectComponent`をブートストラップできない場合は、次のようにを使用してリダイレクトを処理`handleRedirectObservable`。

- `handleRedirectObservable()` は、リダイレクトが発生する可能性のある **すべての** ページでサブスクライブする必要があります。 MSAL Guard によって保護されたページでは、リダイレクトは MSAL Guard で処理されるため、`handleRedirectObservable()` を購読する必要はありません。
- ユーザー アカウントに関連するアクションへのアクセスまたは実行は、 `handleRedirectObservable()` が完了するまで実行しないでください。それまでは完全に設定されない可能性があるためです。 さらに、 `handleRedirectObservables()` の進行中に対話型 API が呼び出されると、 `interaction_in_progress` エラーが発生します。 相互作用のチェックの詳細については[イベント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/events#the-inprogress-observable)に関するドキュメント、 エラーの詳細については`interaction_in_progress`に関するドキュメントを参照してください。
- このアプローチの例については [、MSAL Angular モジュールのサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/samples/msal-angular-samples/angular-modules-sample/src/app/app.component.ts) を参照してください。

home.component.ts ファイルの例:

```js
import { Component, OnInit } from '@angular/core';
import { MsalBroadcastService, MsalService } from '@azure/msal-angular';
import { AuthenticationResult } from '@azure/msal-browser';

@Component({
  selector: 'app-home',
  templateUrl: './home.component.html',
  styleUrls: ['./home.component.css']
})
export class HomeComponent implements OnInit {

  constructor(private authService: MsalService) { }

  ngOnInit(): void {
    this.authService.handleRedirectObservable().subscribe({
      next: (result: AuthenticationResult) => {
        // Perform actions related to user accounts here
      },
      error: (error) => console.log(error)
    });
  }

}
```

#### `handleRedirectObservable` のオプション

`handleRedirectObservable` は、次のプロパティを持つ省略可能な `HandleRedirectPromiseOptions` オブジェクトを受け取ります。

| 財産 | タイプ | 説明 |
| --- | --- | --- |
| `hash` | `string` | 現在の URL ハッシュの代わりに処理する省略可能なハッシュ。 |
| `navigateToLoginRequestUrl` | `boolean` | リダイレクトの処理後に元の要求 URL に移動するかどうかを指定します。 既定値は `true` です。 自分でナビゲーションを処理する場合は、 `false` に設定します。 |

使用例:

```js
// Basic usage - processes redirect and navigates to original URL
this.authService.handleRedirectObservable().subscribe();

// Disable automatic navigation after redirect
this.authService.handleRedirectObservable({ navigateToLoginRequestUrl: false }).subscribe({
  next: (result: AuthenticationResult) => {
    if (result) {
      // Handle navigation yourself
      this.router.navigate(['/home']);
    }
  }
});

// Process a specific hash
this.authService.handleRedirectObservable({ hash: '#code=...' }).subscribe();
```

Note

ハッシュ文字列を `handleRedirectObservable(hash)` に直接渡すことは非推奨です。 代わりに options オブジェクトを使用します: `handleRedirectObservable({ hash: "#..." })`。

### 3. スタンドアロン コンポーネントを使用したリダイレクト

スタンドアロン コンポーネントを使用する Angular アプリケーションの多くは `MsalRedirectComponent`をブートストラップできないため、 `handleRedirectObservable` 直接サブスクライブする必要があります。 `app.component.ts` ファイルでサブスクライブすることをお勧めします。

- アプリケーション アーキテクチャによっては、他の領域でも `handleRedirectObservable()` をサブスクライブする必要があります。
- 進行中の相互作用の確認は引き続き適用されます。相互作用のチェックの詳細については、 [イベント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/events#the-inprogress-observable) に関するドキュメントを参照してください。
- このアプローチの例については、 [Angular スタンドアロン](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/samples/msal-angular-samples/angular-standalone-sample) サンプルを参照してください。

`app.component.ts` ファイルの例:

```js
import { Component, OnInit, Inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { MsalService, MsalBroadcastService, MSAL_GUARD_CONFIG, MsalGuardConfiguration } from '@azure/msal-angular';

@Component({
    selector: 'app-root',
    templateUrl: './app.component.html',
    styleUrls: ['./app.component.css'],
    standalone: true,
    imports: [CommonModule, RouterModule]
})
export class AppComponent implements OnInit {

  constructor(
    @Inject(MSAL_GUARD_CONFIG) private msalGuardConfig: MsalGuardConfiguration,
    private authService: MsalService,
    private msalBroadcastService: MsalBroadcastService
  ) {}

  ngOnInit(): void {
    this.authService.handleRedirectObservable().subscribe();
  }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/ssosilent"} -->
## ssoSilent() を使用したサイレント ログイン - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/ssosilent
- Service: msal / msal-angular
- Article date: 2025-05-21
- Summary: 'ssoSilent()' API を使用してトークンをサイレントで取得する方法について説明します

認証サーバーとのセッションが既に存在する場合は、 `ssoSilent()` API を使用して、対話なしでトークンの要求を行うことができます。

### ユーザーヒント付き

ユーザーのサインイン情報が既にある場合は、これを API に渡してパフォーマンスを向上させ、承認サーバーが正しいアカウント セッションを探すようにすることができます。 トークンをサイレントモードで正常に取得するために、次のいずれかを要求オブジェクトに渡すことができます。

- `account` (アカウント API を使用して取得できます)
- `sid`(`idTokenClaims` オブジェクトの`account`から取得できます)
- `login_hint` (アカウント オブジェクト `username` プロパティまたは ID トークンの `upn` 要求から取得できます)

アカウントを渡すと、トークン要求で sid が検索され、loginHint (指定されている場合) またはアカウント ユーザー名にフォールバックします。

```js
const silentRequest: SsoSilentRequest = {
    scopes: ["User.Read", "Mail.Read"],
    loginHint: "user@contoso.com"
};

this.authService.ssoSilent(silentRequest)
    .subscribe({
        next: (result) => console.log("Success!"), // Handle result
        error: (error) => console.log(error) // Handle error
    });
```

### ユーザー ヒントなし

ユーザーに関する十分な情報がない場合は、`ssoSilent`、、または`account`を渡`sid`、`login_hint` API の使用を試みることができます。

```javascript
const silentRequest = {
    scopes: ["User.Read", "Mail.Read"]
};
```

ただし、アプリケーションが 1 つのブラウザー セッションで複数のユーザーのコード パスを持っている場合、またはユーザーがその 1 つのブラウザー セッションに対して複数のアカウントを持っている場合は、サイレント サインイン エラーが発生する可能性が高くなります。 承認サーバーによって複数のアカウント セッションが見つかった場合、次のエラーが表示されることがあります。

```txt
InteractionRequiredAuthError: interaction_required: AADSTS16000: Either multiple user identities are available for the current request or selected account is not supported for the scenario.
```

これは、サーバーがサインインするアカウントを決定できなかったことを示し、アカウントを選択するには、上記のパラメーター (`account`、 `login_hint`、 `sid`) または対話型サインインのいずれかが必要になります。

### エラーの処理

ssoSilent() が失敗した場合は、対話形式でログインしてこのエラーを処理することをお勧めします。 アプリケーションの `app.component.ts`で使用されている ssoSilent() の例を次に示します。

```js
import { Component, OnInit } from '@angular/core';
import { MsalService } from '@azure/msal-angular';
import { SilentRequest, SsoSilentRequest } from '@azure/msal-browser';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent implements OnInit {

  constructor(
    private authService: MsalService,
  ) {}

  ngOnInit(): void {
    const silentRequest: SsoSilentRequest = {
      scopes: ["User.Read"],
      loginHint: "user@contoso.com"
    }

    this.authService.ssoSilent(silentRequest)
      .subscribe({
        next: (result: AuthenticationResult) => {
          console.log("SsoSilent succeeded!"); // Handle result
        }, 
        error: (error) => {
          this.authService.loginRedirect(); // Handle error by logging in interactively
        }
      });
  }
}

```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/universal-ssr"} -->
## MSAL Angular を使用した Angular Universal SSR - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/universal-ssr
- Service: msal / msal-angular
- Article date: 2026-03-15
- Summary: SSR アプリケーション用 Angular Universal および MSAL Angular を使用してサーバー側レンダリングを構成する方法について説明します

Angular Universal は、 `@azure/msal-angular`で最小限サポートされます。 `@azure/msal-angular`は`@azure/msal-browser`用のラッパー ライブラリであり、`window` オブジェクトや`location` オブジェクトなどのブラウザー専用グローバル オブジェクトを使用します。Angular Universal を使用する場合、`@azure/msal-angular`のすべての機能を使用できるわけではありません。 ログインとトークンの取得はサーバー側ではサポートされていませんが、Angular Universal はアプリを中断することなく `@azure/msal-angular` で使用できます。

既存のアプリケーションで Angular Universal をインストールする方法、および[ブラウザー専用グローバル オブジェクト](https://angular.io/guide/universal)の詳細については、[Angular ドキュメント](https://angular.io/guide/universal#working-around-the-browser-apis)の手順を参照してください。

Note

MSAL Angular では、サーバー側およびプリレンダリング機能は正式にはサポートされていません。 MSAL Angular で SSR を使用すると、アプリが壊れる可能性があります。

Angular Universal で `@azure/msal-angular` を使用するには、次の調整を行います。

1. ブラウザー専用オブジェクトへの参照を削除します。 [Angular Modules サンプルには、](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples/angular-modules-sample)サーバー側をレンダリングするために削除する必要がある関連する行の横にコメントがあります。 Angular Universal を使用している場合、これらの行を削除してもサンプル アプリには影響しません。

    ```ts
    this.isIframe = window !== window.parent && !window.opener; // Remove this line to use Angular Universal
    ```
2. または、ブラウザー専用グローバル オブジェクトを使用する行の前にチェックを追加することもできます。

    ```ts
    if (typeof window !== "undefined") {
        this.isIframe = window !== window.parent && !window.opener;
    }
    ```
3. `MsalInterceptor`は現在ブラウザー専用オブジェクトを使用するため、アプリによって行われた HTTP 呼び出しにも同じチェックを追加する必要があります。 これは、今後の修正で対処される予定です。 *古い MSAL Angular v2 Angular 11 サンプル アプリ*の[profile.component.ts](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/samples/msal-angular-v2-samples/angular11-sample-app)の次の例を参照してください。

    ```ts
    export class ProfileComponent implements OnInit {
    profile!: ProfileType;
    
        constructor(
            private http: HttpClient
        ) { }
    
        ngOnInit() {
            // This check is added to ensure HTTP calls are made client-side
            if (typeof window !== "undefined") {
                this.getProfile();
            }
        }
    
        getProfile() {
            this.http.get(GRAPH_ENDPOINT)
                .subscribe(profile => {
                    this.profile = profile;
                });
        }
    }
    ```
4. アプリでハッシュ ルーティングが使用されていないことを確認します。 [古い MSAL Angular v2 Angular 11 サンプル アプリ](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/samples/msal-angular-v2-samples/angular11-sample-app)の既定のルーティング戦略はハッシュ ルーティングであるため、`useHash`が`false`でに設定されていることを確認します。

    ```ts
    @NgModule({
        imports: [RouterModule.forRoot(routes, {
            useHash: false,
            initialNavigation: 'enabled'
        })],
        exports: [RouterModule]
    })
    export class AppRoutingModule { }
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/v0-v1-upgrade-guide"} -->
## MSAL Angular v0 から v1 へのアップグレード - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/v0-v1-upgrade-guide
- Service: msal / msal-angular
- Article date: 2025-05-21
- Summary: MSAL Angular v0 を使用してアプリケーションを V1 にアップグレードする方法について説明します

MSAL Angular v1 では、Angular ラッパーが最新バージョンの MSAL コアに対応し、さらに Angular（6 以降）および rxjs（6）を標準でサポートします。

このガイドでは、既存のアプリケーションを `@azure/msal-angular@0.x` から `@azure/msal-angular@1.0.0` に移行するために必要な変更について説明します。

変更の詳細な一覧については、 [CHANGELOG](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/CHANGELOG.md) を参照してください。

MSAL Angular v1 のドキュメント [については、こちらをご覧ください](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/lib/msal-angular/docs/v1-docs/)。

### Installation

MSAL Angular に対する最初の基本的な変更は、コア `msal` パッケージが通常の依存関係ではなく、 [代わりにピアの依存関係](https://nodejs.org/en/blog/npm/peer-dependencies/)であるということです。 つまり、アプリケーションには、MSAL Angular に依存するのではなく、通常の依存関係として `msal` も含める必要があります。 これにより、アプリケーションで最新バージョンの `msal` を使用するか (推奨)、最新バージョンの MSAL Angular 自体を引き続き使用しながら、カスタム バージョン/範囲を選択できます。 ただし、ピアの依存関係に対して提供される semver 範囲を満たすバージョンを提供する必要があります。そうしないと、MSAL Angular が意図したとおりに機能しない可能性があります。

ステップ:

1. `msal`と`@azure/msal-angular`: `npm install msal@beta @azure/msal-angular@beta`をインストールします。

### MSAL.js v1 の破壊的変更

`msal@1` には、 `msal@0.2.x`からの破壊的変更が多数含まれています。 これらの多くはアプリケーションから抽象化する必要がありますが、コードの変更が必要になるものがいくつかあります。

#### MsalModule.forRoot が 2 つの引数を受け取るようになりました。

以前は、MSAL Angular は、 `MsalModule.forRoot()`を介して 1 つの構成オブジェクトを受け入れていました。 `msal@1`に合わせ、MSAL Angular の柔軟性を高めるために、これはコア ライブラリ用とラッパー用の 2 つのオブジェクトに分割されています。

ステップ:

1. 最初の引数は、`Configuration`に渡す`msal`です。
2. 2 番目の引数は、[`MsalAngularConfiguration object`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-angular-v1/lib/msal-angular/src/msal-angular.configuration.ts)、`consentScopes`、`popUp`、および`extraQueryParameters`の値を含む`protectedResourceMap`です。 `unprotectedResources` は非推奨となりました。

これらの構成オブジェクトを渡す方法の例については、 [サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/samples/msal-angular-samples/angular6-sample-app/src/app/app.module.ts) を参照してください。

#### AOT モード エラーの軽減策

新しい `msal` 構成オブジェクトは、 `system.logger` と `framework.protectedResourceMap`の関数を受け取ります。これは、 `aot` モードで実行すると正しく機能しません。 次の 2 つの回避策を使用できるようになりました。

1. `protectedResourceMap` は `MsalAngularConfiguration` オブジェクトに移動され、 `[string, string[]][]` または `Map`として渡すことができます。 `framework.protectedResourceMap` は引き続き機能しますが、非推奨となりました。 使用方法については、 [更新されたサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/samples/msal-angular-samples/angular6-sample-app/src/app/app.module.ts) を参照してください。
2. `logger``MsalService.setLogger()`を使用して動的に設定できるようになりました。 使用方法については、 [更新されたサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/samples/msal-angular-samples/angular6-sample-app/src/app/app.component.ts) を参照してください。

#### その他の重大な変更

- `acquireToken`メソッドと`login` メソッドは、パラメーターとして 1 つの`AuthenticationParameters` オブジェクトを受け取るようになりました。
- `getUser()` は `getAccount()` になりました。
- ブロードキャスト イベントで、文字列だけでなくオブジェクトが出力されるようになりました。
- `Redirect` メソッドを使用するアプリケーションでは、`handleRedirectCallback` メソッドを実装する必要があります (また、ページの読み込みごとに実行する必要があります)。これによって、リダイレクト操作の結果がキャプチャされます。 実装方法の例については、 [Angular](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/samples/msal-angular-samples/angular6-sample-app/src/app/app.component.ts) サンプルを参照してください。

### Angular 6+ と rxjs@6

MSAL Angular では、アプリケーションが `@angular/core@>=6`、 `@angular/common@>=6`、 `rxjs@6`でビルドされていることが想定されるようになりました。 また、 `rxjs-compat` は不要になりました。

ステップ:

1. Angular と rxjs の新しいバージョンをインストールします。 `npm install @angular/core @angular/common rxjs`
2. `rxjs-compat`をアンインストールします (他のライブラリでは必要ない場合)。`npm uninstall rxjs-compat`

### Samples

Angular 6、7、8、9 の基本的なサンプル アプリケーションをまとめています。 これらのサンプルは、基本的な構成と使用方法を示しており、段階的に改善および追加されます。 また、より多くのシナリオやユース ケース用のサンプルを追加する予定です。

- [Angular 6](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/samples/msal-angular-samples/angular6-sample-app)
- [Angular 7](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/samples/msal-angular-samples/angular7-sample-app)
- [Angular 8](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/samples/msal-angular-samples/angular8-sample-app)
- [Angular 9](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/samples/msal-angular-samples/angular9-sample-app)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/v1-v2-upgrade-guide"} -->
## MSAL Angular v1 から v2 へのアップグレード - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/v1-v2-upgrade-guide
- Service: msal / msal-angular
- Article date: 2025-05-21
- Summary: MSAL Angular v1 を使用してアプリケーションを V2 にアップグレードする方法について説明します

MSAL Angular v2 では、Angular 用ラッパーが最新バージョンの MSAL Common に対応し、さらに Angular（9～12）および rxjs（6）の最新バージョンを追加設定なしでサポートします。

このガイドでは、既存のアプリケーションを `@azure/msal-angular` v1 から v2 に移行するために必要な変更について説明します。

MSAL Angular v2 のドキュメントについては、 [こちらをご覧ください](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/lib/msal-angular/docs/v2-docs/)。

### Installation

MSAL Angular v2 の最初の基本的な変更は、コア `msal` パッケージを使用しなくなったが、 `@azure/msal-browser` パッケージを [ピア依存関係](https://nodejs.org/en/blog/npm/peer-dependencies/)としてラップすることです。

まず、現在使用されている MSAL の以前のバージョンをすべてアンインストールします。

`@azure/msal-browser`と`@azure/msal-angular`をインストールするには:

```
npm install @azure/msal-browser @azure/msal-angular@latest
```

### `@azure/msal-browser@2` での破壊的変更

`@azure/msal-browser@2` には、 `msal@1.x`からの破壊的変更が多数含まれています。 これらの多くはアプリケーションから抽象化する必要がありますが、コードの変更が必要になるものがいくつかあります。

#### MsalModule.forRoot が 3 つの引数を受け取るようになった

以前 `@azure/msal-angular` 、 `MsalModule.forRoot()`を介して 2 つの構成オブジェクトを受け入れ、1 つはコア ライブラリ用、1 つは `@azure/msal-angular`用です。 これは、MSAL のインスタンスと、2 つの Angular 固有の構成オブジェクトを取り込むよう変更されました。

1. 最初の引数は MSAL インスタンスです。 これは、MSAL をインスタンス化するファクトリとして、または構成で MSAL のインスタンスを渡すことによって提供できます。
2. 2 番目の引数は [`MsalGuardConfiguration`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/lib/msal-angular/src/msal.guard.config.ts) オブジェクトであり、 `interactionType` と省略可能な `authRequest` と省略可能な `loginFailedRoute`を指定します。
3. 3 番目の引数は [`MsalInterceptorConfiguration`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/lib/msal-angular/src/msal.interceptor.config.ts) オブジェクトであり、 `interactionType`、 `protectedResourceMap`、および省略可能な `authRequest`の値が含まれます。 `unprotectedResourceMap` は非推奨となりました。

詳細については、[構成ドキュメント](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/lib/msal-angular/docs/v2-docs/configuration.md)および[MsalInterceptor](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/lib/msal-angular/docs/v2-docs/msal-interceptor.md)と[MsalGuard](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/lib/msal-angular/docs/v2-docs/msal-guard.md)に関する個別のドキュメントを参照してください。 これらの構成オブジェクトを渡す方法の例については、 [更新されたサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/samples/msal-angular-v2-samples/angular10-sample-app/src/app/app.module.ts) も参照してください。

#### Logger

- `logger` は、`logger` のインスタンスではなく、`system.loggerOptions` 配下の、`loggerCallback`、`piiLoggingEnabled`、`logLevel` を含む MSAL インスタンスの構成で設定されるようになりました。 `logger`は、`MsalService.setLogger()`を使用して動的に設定することもできます。 使用の詳細と[`logger documentation`](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/lib/msal-angular/docs/v2-docs/logging.md)については、を参照してください。

#### API の変更

- `acquireToken`メソッドと`login` メソッドは、異なる要求オブジェクトをパラメーターとして受け取るようになりました。 詳細については、 [msal.service.ts](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/lib/msal-angular/src/msal.service.ts) を参照してください。
- ブロードキャスト イベントは、文字列だけでなく、 `EventMessage` オブジェクトを出力するようになりました。 実装方法の例については、 [Angular](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/samples/msal-angular-v2-samples/angular10-sample-app/src/app/app.component.ts) サンプルを参照してください。
- `Redirect`メソッドを使用するアプリケーションでは、`MsalRedirectComponent`とブートストラップを、すべてのリダイレクトを処理するapp.component.ts内の`AppComponent`と共にインポートする必要があります。 アプリケーションでこれを行うことができない場合は、 `handleRedirectObservable` メソッドを実装する必要があります (また、すべてのページ読み込み時に実行する必要があります)。これにより、リダイレクト操作の結果がキャプチャされます。 詳細については、 [リダイレクトのドキュメント](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/msal-lts/lib/msal-angular/docs/v2-docs/redirects.md) を参照してください。

#### MSAL インターセプター

- 現在のの構成と v1 と v2 の違いの詳細については、`MsalInterceptor`を参照してください。

#### MSAL Guard

- 現在のの構成と v1 と v2 の違いの詳細については、`MsalGuard`を参照してください。

#### Accounts

- アカウント情報を取得する前に、監視可能な `inProgress$` をサブスクライブし、 `InteractionStatus.None` をフィルター処理することをお勧めします。 これにより、アカウント情報を取得する前にすべての操作が完了します。 この使用例については、 [サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/samples/msal-angular-v2-samples/angular10-sample-app/src/app/app.component.ts#L27) を参照してください。
- アカウントを取得するときは、MSAL インスタンスで使用できる `getAccountByHomeId()` と `getAccountByLocalId()`を使用することをお勧めします。 `getAccount()` は現在 `getAccountByUsername()`されていますが、信頼性が低く、便宜上のみであるため、セカンダリの選択肢にする必要があります。
- `getAllAccounts()` は、MSAL インスタンスでも使用できます。 アカウントの方法の詳細については、に関する`@azure/msal-browser`を参照してください。
- さらに、 `getActiveAccount()` と `setActiveAccount()`を使用してアクティブなアカウントを取得および設定できるようになりました。 詳細については、 [FAQ](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/lib/msal-angular/docs/v2-docs/FAQ.md#how-do-i-get-and-set-active-accounts) を参照してください。

### Angular 9+ と rxjs@6

MSAL Angular では、アプリケーションが `@angular/core@>=9`、 `@angular/common@>=9`、 `rxjs@6`でビルドされていることが想定されるようになりました。 MSAL Angular v1 と同様に、 `rxjs-compat` は必要ありません。

ステップ:

1. Angular と rxjs の新しいバージョンをインストールします。 `npm install @angular/core @angular/common rxjs`
2. `rxjs-compat`をアンインストールします (他のライブラリでは必要ない場合)。`npm uninstall rxjs-compat`

### Samples

Angular 9、10、11、12 の基本的なサンプル アプリケーションをまとめています。 これらのサンプルは、基本的な構成と使用方法を示しており、段階的に改善および追加されます。

MSAL Angular v2 サンプルの一覧と、示されている機能については、 [こちらを](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/msal-lts/samples/msal-angular-v2-samples/README.md) 参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/v2-v3-upgrade-guide"} -->
## MSAL Angular v2 から v3 へのアップグレード - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/v2-v3-upgrade-guide
- Service: msal / msal-angular
- Article date: 2026-03-15
- Summary: 重大な変更や Angular 15 以上の要件など、アプリケーションを MSAL Angular v2 から v3 に移行する方法について説明します

MSAL Angular v3 では、Angular ラッパーが最新バージョンの MSAL Browser に対応し、さらに Angular 15、16、17、18 および rxjs 7 を標準でサポートします。

このガイドでは、既存のアプリケーションを `@azure/msal-angular` v2 から v3 に移行するために必要な変更について説明します。

`@azure/msal-angular` v1 から移行する場合は、まず [v1-v2 移行ガイド](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/v1-v2-upgrade-guide)を参照して MSAL v2 に移行してください。

ブラウザーのサポートやその他の重要な変更については、 [MSAL Browser Migration Doc](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-browser/docs/v2-migration.md) も参照してください。

### `@azure/msal-angular@3` での破壊的変更

#### 初期化

##### リダイレクトを使用するアプリケーション

MSAL v3.x では、アプリケーション オブジェクトの初期化が必要になりました。 初期化は `MsalRedirectComponent` および `handleRedirectObservable` API に組み込まれており、リダイレクト戦略を実装したアプリケーションは変更を加える必要はありません。 アプリケーションでスタンドアロン コンポーネントを使用している場合は、追加の変更が必要になる場合があります。

アプリケーションでの [リダイレクトの](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/redirects) 処理の詳細については、リダイレクトのガイドを参照してください。

##### ポップアップを使用するアプリケーション

初期化は `MsalRedirectComponent` と `handleRedirectObservable`に組み込まれているため、ポップアップのみを使用するアプリケーションでは、 `MsalRedirectComponent` をブートストラップするか、 `handleRedirectObservable` を手動で呼び出してアプリケーション オブジェクトを初期化する必要もあります。

設定の詳細については [、リダイレクトのガイド](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/redirects) を参照してください。

#### `allowNativeBroker` フラグ

構成では、 `allowNativeBroker` フラグが既定でオンになりました。 B2C 機関を使用している場合は、次のように無効にすることができます。

```js
export function MSALInstanceFactory(): IPublicClientApplication {
    return new PublicClientApplication({
        auth: {
            ...
        },
        cache: {
            ...
        },
        system: {
            allowNativeBroker: false, // Disables native brokering support
        }
    });
}
```

### Angular 15、16、17、18、rxjs@7

MSAL Angular は、次の機能を使用してアプリケーションがビルドされることを想定するようになりました。

- `@angular/core@15` または `@angular/core@16`、あるいは `@angular/core@17` または `@angular/core@18`
- `@angular/common@15` または `@angular/common@16`、あるいは `@angular/common@17` または `@angular/common@18`
- `rxjs@7`

この変更により、MSAL Angular v3 は以前のバージョンの Angular および RxJS と下位互換性がないため、アプリケーションの更新が必要になる場合があります。 [Angular Update Guide](https://update.angular.io/) に従って、アプリケーションを Angular 15、16、17、または 18 に更新してください。

MSAL Angular v2 と同様に、 `rxjs-compat` は必要ありません。

### Samples

次の開発者サンプルが利用可能になりました。

- [Angular 15 サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/v3-lts/samples/msal-angular-v3-samples/angular15-sample-app)
- [Angular 16 サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/v3-lts/samples/msal-angular-v3-samples/angular16-sample-app)
- [B2C を使用した Angular 16 サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/v3-lts/samples/msal-angular-v3-samples/angular-b2c-sample-app)
- [Angular スタンドアロン コンポーネントを使用した Angular 16 サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/v3-lts/samples/msal-angular-v3-samples/angular-standalone-sample)
- [Angular 17 スタンドアロン サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/v3-lts/samples/msal-angular-v3-samples/angular17-standalone-sample)
- [Angular 18 スタンドアロン サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/v3-lts/samples/msal-angular-v3-samples/angular18-standalone-sample)

サンプルは基本的な構成と使用方法を示しており、改善され、増分的に追加される場合があります。

MSAL Angular v3 サンプルの一覧と、示されている機能については、 [こちらを](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/v3-lts/samples/msal-angular-v3-samples/README.md) 参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/v3-v4-upgrade-guide"} -->
## MSAL Angular v3 から v4 へのアップグレード - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/v3-v4-upgrade-guide
- Service: msal / msal-angular
- Article date: 2026-03-06
- Summary: セキュリティ更新プログラムや Angular 19 のサポートなど、Angular アプリケーションを MSAL Angular v3 から v4 にアップグレードする方法について説明します。

MSAL Angular v4 には、MSAL Browser のセキュリティ更新プログラムが含まれており、Angular 19 のサポートが既存の Angular 15-18 サポートに追加されています。

ブラウザーのサポートとその他の重要な変更については、 [MSAL Browser v3 移行ガイド](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/v3-migration.md) を参照してください。

### `@azure/msal-angular@4` の変更点

#### ローカル ストレージの使用

ローカル ストレージの暗号化に関連する MSAL Browser の変更により、初期化が完了していること、および対話状態が `None` されていることを確認してから、アカウント API を呼び出してください。

```js
this.msalBroadcastService.inProgress$
    .pipe(
        filter(
            (status: InteractionStatus) => status === InteractionStatus.None
        ),
        takeUntil(this._destroying$)
    )
    .subscribe(() => {
        this.loginDisplay = this.authService.instance.getAllAccounts().length > 0;
    });
```

### Samples

次の開発者サンプルが利用可能になりました。

- [Angular B2C サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples/angular-b2c-sample)
- [Angular スタンドアロン サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples/angular-standalone-sample)

サンプルは基本的な構成と使用方法を示しており、改善され、増分的に追加される場合があります。

現在の MSAL Angular サンプルと示されている機能の一覧については、 [こちらを](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples) 参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/angular/v4-v5-upgrade-guide"} -->
## MSAL Angular v4 から v5 へのアップグレード - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/v4-v5-upgrade-guide
- Service: msal / msal-angular
- Article date: 2026-03-15
- Summary: 破壊的変更や移行ガイダンスなど、Angular アプリケーションを MSAL Angular v4 から v5 にアップグレードする方法について説明します。

MSAL Angular v5 には Angular 19 の最小バージョンが必要であり、Angular 15、16、17、18 のサポートが削除されます。

基になる ライブラリでのブラウザーのサポートとその他の重要な変更については、`@azure/msal-browser`を参照してください。

### `@azure/msal-angular@5` での破壊的変更

#### `protectedResourceMap` の厳密な照合

msal-angular v5 では、 `protectedResourceMap` エントリの URL パターン マッチングでは、既定で厳密な照合セマンティクスが使用されます。 厳密一致では、パターンのメタ文字はリテラルとして扱われ、一致対象は URL コンポーネント全体に限定され、ドット区切りをまたがないホストのワイルドカード ルールが適用されます。 v4 構成が緩やかな一致動作に依存している場合は、厳密な一致に合わせて `protectedResourceMap` パターンを更新するか、レガシ動作を一時的に保持するように `strictMatching` を `false` に設定します。 詳細については、 [MSAL Interceptor のドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/msal-interceptor#strict-matching-strictmatching) を参照してください。

Warning

この変更は、v5 のマイナー アップグレードにも影響する可能性があります。 当初採用した v5 のマイナーバージョン（例: 5.0.x）では strict matching がまだデフォルトでなかった場合、strict matching がデフォルトになっている後続の v5 のマイナーバージョン（例: 5.1.x）にアップグレードすると、気付かないうちにトークンのアタッチが機能しなくなる可能性があります。 主な症状はまったく同じです: **401 エラー** — `strictMatching` が明示的に設定されていない場合に実行時警告が出力されるようになりましたが、一致失敗自体は依然として通知されず、`Authorization` ヘッダーも付与されなくなりました。

##### クイック チェックリスト

1. **`protectedResourceMap` キーを確認します。** ワイルドカードやサブパスのないベア ベース URL ( `https://api.example.com` など) のキーは、要求をその URL のサブパスと照合しなくなります。 [一般的な障害パターンを](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/msal-interceptor#common-failure-patterns)参照してください。
2. **正確なパスまたはワイルドカードを使用するようにキーを更新します。** 各キーは、アプリケーションが要求した正確な URL と一致するか、 `/*` ワイルドカード サフィックスを使用してサブパスに一致させる必要があります。 [修正オプション](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/msal-interceptor#fix-options)を参照してください。
3. **キーが実行時に動的に読み込まれる場合は**、 `strictMatching: false` を一時的な安全な既定値として設定します。 [環境駆動型構成のガイダンスを参照してください](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/msal-interceptor#guidance-for-environment-driven-configurations)。

##### 環境駆動型 `protectedResourceMap`

`protectedResourceMap` キーが Angular `environment` ファイル、`APP_INITIALIZER`、JSON 構成、または`platformBrowserDynamic`から取得される場合は、移行中に`strictMatching: false`を安全な既定値として設定します。

```javascript
export function MSALInterceptorConfigFactory(): MsalInterceptorConfiguration {
  const protectedResourceMap = new Map<string, Array<string>>();
  protectedResourceMap.set(environment.apiConfig.uri, environment.apiConfig.scopes);

  return {
    interactionType: InteractionType.Redirect,
    protectedResourceMap,
    // TODO: Remove once protectedResourceMap keys are updated to use
    // exact paths or wildcard patterns (e.g. "https://api.example.com/*").
    strictMatching: false,
  };
}
```

すべてのキーを正確なパスまたはワイルドカードに移行したら、 `strictMatching: false` を削除 (または `true`に設定) して、より厳密で安全な照合動作の恩恵を受けます。 詳細については [、環境駆動型構成のガイダンス](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/msal-interceptor#guidance-for-environment-driven-configurations) を参照してください。

#### `logout()` の削除

`logout()` は削除されました。 代わりに、`logoutRedirect()` タグまたは `logoutPopup()` タグを使用してください。

```typescript
// BEFORE (v4)
this.authService.logout();

// AFTER (v5)
this.authService.logoutRedirect();
// or
this.authService.logoutPopup();
```

### `@azure/msal-angular@5` のその他の変更点

#### `inject(TOKEN)` の構文

`MSAL_INSTANCE`、`MSAL_GUARD_CONFIG`、`MSAL_INTERCEPTOR_CONFIG`、および `MSAL_BROADCAST_CONFIG` は、`inject(TOKEN)` 構文をサポートするために、文字列ではなく型として解決されるようになりました。 この変更により、明示的な入力なしでアプリケーションで TypeScript エラーが発生する可能性があります。

#### `handleRedirectObservable()` のオプション

`handleRedirectObservable()`では、オプションの`HandleRedirectPromiseOptions` オブジェクトが受け入れられました。これには、`navigateToLoginRequestUrl`の構成から移動された`@azure/msal-browser@5` オプションが含まれます。 詳細については、 [リダイレクトのドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/redirects#handleredirectobservable-options) を参照してください。

```typescript
// BEFORE (msal-browser v4 configuration)
const msalConfig = {
  auth: {
    clientId: 'your-client-id',
    navigateToLoginRequestUrl: false // This option has moved
  }
};

// AFTER (msal-angular v5)
this.authService.handleRedirectObservable({
  navigateToLoginRequestUrl: false
}).subscribe();
```

Note

ハッシュ文字列を `handleRedirectObservable(hash)` に直接渡すことは非推奨です。 代わりに options オブジェクトを使用します: `handleRedirectObservable({ hash: "#..." })`。

### Samples

次の開発者サンプルが利用可能になりました。

- [Angular B2C サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples/angular-b2c-sample)
- [Angular モジュールのサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples/angular-modules-sample)
- [Angular スタンドアロン サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples/angular-standalone-sample)

現在の MSAL Angular サンプルと示されている機能の一覧については、 [こちらを](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples) 参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/about-msal-browser"} -->
## MSAL ブラウザーについて - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/about-msal-browser
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: JavaScript アプリケーションで MSAL Browser を使用する方法について説明します

JavaScript 用の MSAL ライブラリを使用すると、クライアント側の JavaScript アプリケーションは、[Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-overview)の職場および学校アカウント、Microsoft個人アカウント (MSA) とソーシャル ID プロバイダー (Facebook、Google、LinkedIn、Microsoft アカウントなど) を使用して、[Azure AD を使用してユーザーを認証できます。B2C](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/overview#identity-providers) サービス。 また、アプリがトークンを取得して、[Microsoft Graph](https://www.microsoft.com/enterprise)などの[Microsoft Cloud](https://graph.microsoft.com) サービスにアクセスすることもできます。

`@azure/msal-browser` パッケージでは、PKCE を使用した OAuth 2.0 承認コード フローを使用した JavaScript シングルページ アプリケーションでの認証が有効になります。 暗黙的なフローはサポートされていません。 現在のバージョンは v5.x MSAL.js です。 古いバージョンを使用している場合は、アップグレードの [移行ガイド](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v4-migration) を参照してください。

### Prerequisites

- `@azure/msal-browser` は、 [Single-Page アプリケーション のシナリオ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-overview)で使用することを意図しています。
- `@azure/msal-browser`を使用する前に、構成の有効なを取得し、アプリがリダイレクト トラフィックを受け入れるルートを登録するには、Microsoft Entra IDに`clientId`を登録する必要があります。

### 主要な機能

MSAL Browser には、シングルページ アプリケーションに対して次の機能が用意されています。

- [ポップアップ フローまたはリダイレクト フローを使用してユーザーをサインインさせる](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/login-user)
- [キャッシュから、または更新を介してトークンをサイレントモードで取得する](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/acquire-token)
- [Cross-Origin-Opener-Policy（COOP）ポップアップフローのサポート](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/login-user)
- [モデル コンテキスト プロトコル (MCP) 認証](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/mcp)
- [プラットフォーム ブローカー (WAM) を介したデバイス バインド トークン](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/device-bound-tokens)
- [localStorage 内の AES-GCM で暗号化されたトークンキャッシュ](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/caching)
- [所有証明 (PoP) トークン](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/access-token-proof-of-possession)
- [タブとアプリケーション間でのシングル サインオン](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/single-sign-on)
- Microsoft 365 アプリ向けの入れ子式アプリ認証 (NAA)

### Installation

#### npm経由

```javascript
npm install @azure/msal-browser
```

### Samples

[`msal-browser-samples` フォルダー](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples)には、ライブラリのサンプル アプリケーションが含まれています。

サンプルを実行する手順の詳細については、VanillaJSTestApp2.0 フォルダーの [`README.md` ファイル](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/samples/msal-browser-samples/VanillaJSTestApp2.0/Readme.md) を参照してください。

チュートリアルに基づくより高度なサンプルについては、GitHubの[Azureサンプル](https://github.com/Azure-Samples)領域を参照してください。

- [Express.js Web API を呼び出す JavaScript SPA](https://github.com/Azure-Samples/ms-identity-javascript-tutorial/tree/main/3-Authorization-II/1-call-api)
- [On-Behalf-Of フローを使用して Express.js Web API 経由で Microsoft Graph を呼び出す JavaScript SPA](https://github.com/Azure-Samples/ms-identity-javascript-tutorial/tree/main/4-AdvancedGrants/1-call-api-graph)
- [Azure App ServiceとAzure Storageのデプロイ に関するチュートリアル](https://github.com/Azure-Samples/ms-identity-javascript-tutorial/tree/main/5-Deployment)

### フレームワークラッパー

Angular や React などのフレームワークを使用している場合は、ラッパー ライブラリの 1 つを使用することに興味があるかもしれません。

- Angular: [`@azure/msal-angular` (現在: v5.1.1)](https://learn.microsoft.com/ja-jp/entra/msal/javascript/angular/initialization)
- React: [`@azure/msal-react` (現在: v5.0.6)](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/getting-started)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/access-token-proof-of-possession"} -->
## 所有証明で保護されたアクセス トークンの取得 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/access-token-proof-of-possession
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: アクセス トークン所有証明 (AT PoP) を使用して、MSAL.js ブラウザー アプリケーションでトークンを暗号化的にバインドする方法について説明します

ブラウザーに格納されている OAuth 2.0 アクセス トークンの "トークンリプレイ" に対する保護を強化するために、MSAL は `Access Token Proof-of-Posession` 認証スキームを提供します。 `Access Token Proof-of-Possession`( `AT PoP`) は、アクセス トークンを要求元のブラウザーおよびクライアント アプリケーションに暗号でバインドする認証スキームです。つまり、別のアプリケーションまたはデバイスから使用することはできません。

`AT PoP`がエンド ツー エンドで動作し、目的のセキュリティ アップグレードを提供するためには、アクセス トークンを発行する**承認サービス**と、アクセスを提供する**リソース サーバー**の両方が`AT PoP`をサポートする必要があることを理解しておくことが重要です。

### ベアラー アクセス トークンとバインド (PoP) アクセス トークン

#### ベアラー アクセス トークン

MSAL v2 API によって返される標準的な [認証結果](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_common.html#authenticationresult) には、 `accessToken` プロパティが含まれています。 既定の `Bearer` 認証スキームで使用する場合、 `accessToken` プロパティの値は、承認サーバーによって提供されるアクセス トークン シークレットです。 この成果物は MSAL によってキャッシュされ、リソース要求に、要求の `Authorization` ヘッダーのベアラー トークンとして追加する必要があります。

ベアラー アクセス トークンの使用例:

```typescript
// Using the Bearer scheme (default), acquireTokenRedirect returns an AuthenticationResult object containing the Bearer access token secret
const { accessToken } = await myMSALObj.acquireTokenRedirect(popTokenRequest);

// The bearer token secret is appended to the Authorization header
const headers = new Headers();
const authHeader = `Bearer ${accessToken}`; // The Bearer label is used in this header
headers.append("Authorization", authHeader);
```

#### バインドされたアクセス トークン

A.K.A `PoP Token` または `Signed HTTP Request`。 MSAL トークン要求で `POP` 認可スキームが有効になっている場合でも、認可サーバーは引き続き、`Bearer` アクセス トークンのように見える JSON Web Token のアクセス トークン シークレットを提供し、それも MSAL によってキャッシュされます。 主な違いは、 `POP` スキームを使用する場合、そのアクセス トークン シークレットは非対称暗号化キーペアを介してユーザーのブラウザーにバインドされることです。

アクセス トークン シークレットは新しい JSON Web トークンにラップされます。このトークンは、 `HMAC` (ハッシュベースのメッセージ認証コード) ハッシュ アルゴリズムと、MSAL が生成、格納、管理するキーペアの秘密キーを使用して署名されます。 署名された JWT は、`AuthorizationResult` プロパティの下の`accessToken` オブジェクトに追加され、呼び出された MSAL v2 API から返されます。

クライアント アプリケーションは、返された認証結果を受け取ると、認証結果から`accessToken`値を抽出し、`Authorization` ラベルの代わりに `PoP` ラベルを使用して、PoP で保護されたリソース要求の`Bearer` ヘッダーに追加できます。

**注: 署名された JWT (署名済み HTTP 要求または SHR と呼ばれます) は、MSAL によってキャッシュされることはありません。 MSAL v2 API が呼び出されるたびに、MSAL はキャッシュから有効な生アクセス トークン シークレットを取得するか、承認サーバーから新しいアクセス トークンを要求します。 その後、MSAL は、そのアクセス トークンに署名し、認証結果で返します。**

バインド (PoP) アクセス トークンの使用例:

```typescript
// Using the POP scheme (default), acquireTokenRedirect returns an AuthenticationResult object containing the Signed HTTP Request (PoP Token)
const { accessToken } = await myMSALObj.acquireTokenRedirect(popTokenRequest);

// The SHR is appended to the Authorization header
const headers = new Headers();
const authHeader = `PoP ${accessToken}`; // The PoP label is used in this header
headers.append("Authorization", authHeader);
```

### PoP トークン要求の作成

承認サービスとリソース サーバーがアクセス トークン バインドをサポートすることを確認したら、アクセス トークン PoP 固有の属性を含むトークン要求オブジェクトを構築することで、バインドされたアクセス トークンを取得するように MSAL 認証および承認要求オブジェクトを構成できます。 要求オブジェクトでは次の属性はすべて省略可能ですが、 **所有証明を有効にするには authorizationScheme を手動で "pop" に設定する必要があります**。

#### AT PoP リクエスト パラメーター

| 名前 | 説明 | 必須 |
| --- | --- | --- |
| `authenticationScheme` | MSAL が `Bearer` または `PoP` トークンを取得する必要があるかどうかを示します。 既定値は `Bearer` です。 | **必須** |
| `resourceRequestMethod` | 署名されたトークンを使用する要求の HTTP メソッドのすべて大文字の名前 (`GET`、 `POST`、 `PUT`など) | **必須** |
| `resourceRequestUri` | アクセス トークンが発行されている保護されたリソースの URL | **必須** |
| `shrClaims` | SignedHTTPRequest に追加するカスタム クライアント要求を含む文字列化された JSON オブジェクト。 詳細については、 [カスタム SHR 要求](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/shr-client-claims.md) のドキュメントを参照してください。 | *オプション* |
| `shrNonce` | Base64URL が文字列としてエンコードされた、サーバーによって生成された署名付きタイムスタンプ。 この nonce は、PoP トークンの事前生成を可能にするために、クロック スキュー攻撃とタイムトラベル攻撃を軽減するために使用されます。 詳細については、 [SHR サーバー Nonce](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/shr-server-nonce.md) のドキュメントを参照してください。 | *オプション* |

*注: このドキュメントでは、`shrNonce`に`SignedHttpRequest`を追加する方法を示しますが、サーバー nonce 取得パターンは範囲外です。 サーバーで生成されたノンスの取得方法の詳細については、[SHR Server Nonce dcoumentation](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/shr-server-nonce.md#acquiring-a-server-nonce)を参照してください。*

#### トークン リダイレクト要求の取得の例

```typescript
const popTokenRequest = {
    scopes: ["User.Read"],
    authenticationScheme: msal.AuthenticationScheme.POP,
    resourceRequestMethod: "POST",
    resourceRequestUri: "YOUR_RESOURCE_ENDPOINT",
    shrClaims: "{\"shrClaim1\": \"claimValue\"}",
    shrNonce: "NONCE_ACQUIRED_FROM_RESOURCE_SERVER"
}

```

要求が構成され、 `POP` が `authenticationScheme`として設定されたら、 `acquireTokenRedirect` MSAL v2 API に送信できます。

```typescript
const response = await myMSALObj.acquireTokenRedirect(popTokenRequest);

// Once a Pop Token has been acquired, it can be added on the authorization header of a resource request
const headers = new Headers();
const authHeader = `${response.tokenType} ${response.accessToken}`;

headers.append("Authorization", authHeader);

const options = {
    method: popTokenRequest.resourceRequestMethod,
    headers: headers
};

// After the request has been built and the POP access token has bee appended, the request can be executed using an API like "fetch"
fetch(endpoint, options)
    .then(response => response.json())
    .then(response => callback(response, endpoint))
    .catch(error => console.log(error));
});
```

#### トークンをサイレントに取得するリクエストの例

PoP アクセス トークンをサイレントモードで取得するには、対話型の `acquireToken` API と同じ変更がトークン要求構成に必要です。

```typescript
const silentPopTokenRequest = {
    scopes: ["User.Read"],
    authenticationScheme: msal.AuthenticationScheme.POP, // Default is "BEARER"
    resourceRequestMethod: "POST",
    resourceRequestUri: "YOUR_RESOURCE_ENDPOINT",
    shrClaims: "{\"shrClaim1\": \"claimValue\"}",
    shrNonce: "NONCE_ACQUIRED_FROM_RESOURCE_SERVER"
}

// Try to acquire token silently
const { accessToken } = await myMSALObj.acquireTokenSilent(silentPopTokenRequest).catch(async (error) => {
        console.log("Silent token acquisition failed.");
        if (error instanceof msal.InteractionRequiredAuthError) {
            // Fallback to interaction if silent call fails
            console.log("Acquiring token using redirect");
            myMSALObj.acquireTokenRedirect(silentPopTokenRequest);
        } else {
            console.error(error);
        }
    });

// Once a Pop Token has been acquired, it can be added on the authorization header of a resource request
const headers = new Headers();
const authHeader = `PoP ${accessToken}`;

headers.append("Authorization", authHeader);

const options = {
    method: popTokenRequest.resourceRequestMethod,
    headers: headers
};

// After the request has been built and the POP access token has bee appended, the request can be executed using an API like "fetch"
fetch(endpoint, options)
    .then(response => response.json())
    .then(response => callback(response, endpoint))
    .catch(error => console.log(error));
});
```

### PoP キー管理

所有証明認証スキームは、非対称暗号化キーペアに依存して、アクセス トークンをユーザーのブラウザーにバインドします。 MSAL Browser は、最初に承認サービスからアクセス トークンを要求するときにこのキーペアを生成し、 [IndexedDB](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API) を使用して格納します。 この暗号化キーペアは、バインドされたアクセス トークンがサイレントで要求されるたびに、 `SHR` に署名するために使用されます。

バインドされたアクセス トークンを更新した場合、MSAL は期限切れのバインドされたアクセス トークンを要求したときに生成された暗号化キーペアを削除し、新しいアクセス トークンの新しい暗号化キーペアを生成し、キーストアに新しいキーペアを格納します。

### 高度な機能: アプリケーションで管理される暗号化キーペア

Warning

[所有証明プロトコル](https://oauth.net/2/dpop/)に精通しており、独自の暗号化キーペアを生成するための特定の要件がある場合を除き、この機能を使用することはお勧めしません。 ほとんどの場合、このドキュメントの残りの部分で説明されているように PoP の使用をお勧めします。

独自の暗号化キーペアを生成することを選択した場合、この機能により、アプリケーションは `popKid` を要求パラメーターとして指定できます。 MSAL JS は、トークン発行者がトークンに `cnf` を埋め込むが、 *発行されたトークンを符号なし*で返すようにします。 対象のリソースに転送される前にアクセストークンに署名するのは、アプリケーションの責任です。

また、この動作を利用する場合は、を除く残りの `authenticationScheme`が設定されていないことを確認してください。

#### アクセス トークンが非同期的に保存される理由

たとえば、ほとんどの MSAL 資格情報とキャッシュ 項目 ( `ID Tokens` など) は、同期的に格納および削除できます。 これは、これらのキャッシュ項目は `localStorage` または `sessionStorage` (同期的に操作できます) に格納され、非同期アクセス制限を持つ他の格納された項目には依存関係がないためです。

他のキャッシュ項目とは異なり、 `Access Tokens` は非同期的にキャッシュに保存されます。 その理由は、アクセス トークンが暗号化キーペアにバインドされ、 `IndexedDB`に格納されている場合、アクセス トークンを置き換える場合にも、暗号化キーペアを置き換える必要があるということです。 `IndexedDB`へのキーの削除と書き込みが非同期操作であることを考えると、アクセス トークンを保存するプロセスは、必然的に拡張機能によって非同期になります。

### コードサンプル

- [JavaScript SPA による PoP トークンの取得](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples/VanillaJSTestApp2.0/app/pop)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/accounts"} -->
## MSAL ブラウザーのアカウント - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/accounts
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: MSAL Browser でアカウント API を使用してキャッシュされたアカウント オブジェクトを管理およびフィルター処理する方法について説明します

これは、キャッシュされたアカウントにアクセスするための次の API を提供する、 `@azure/msal-browser` ライブラリのプラットフォーム固有のアカウントに関するドキュメントです。

- `getAllAccounts()`: 現在キャッシュ内にあるすべてのアカウントを返します。 特定のアカウント セットを返すオプションのフィルターをサポートします。 アプリケーションは、トークンをサイレントモードで取得するアカウントを選択する必要があります。
- `getAccount()`: 渡されたフィルターに一致する最初のキャッシュされたアカウントを返します。 アカウントがキャッシュから読み取られる順序は任意であり、フィルター処理された一覧の最初のアカウントが、 `getAccount`の 2 つの呼び出しで同じになることは保証されません。 以下で説明するように、フィルター属性の数を増やすと、より正確な一致が提供されます。

### Account Filter オブジェクト

[AccountFilter](https://azuread.github.io/microsoft-authentication-library-for-js/ref/types/_azure_msal_common.AccountFilter.html) 型のドキュメントには、アカウントをフィルター処理するために使用および結合できるプロパティが一覧表示されています。

Note

通常、単一アカウント フィルター属性は、キャッシュされたアカウント オブジェクトを一意に識別することは保証されません。 `homeAccountId` + `localAccountId`など、繰り返されない属性の組み合わせを追加すると、検索を絞り込むことができます。

Note

`realm` がキャッシュに `tenantId` 。

次の `getAccountBy` API は非推奨となりました。 代わりに、適切なフィルター オブジェクトで `getAccount()` を使用してください。

- `getAccountByHomeId()`: 代わりに `getAccount({ homeAccountId })` を使用します。
- `getAccountByLocalId()`: 代わりに `getAccount({ localAccountId })` を使用します。
- `getAccountByUsername()`: 代わりに `getAccount({ username })` を使用します。

これらの API の使用例を次に示します。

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
            // Add account selection code here
            homeAccountId = ...
        } else if (currentAccounts.length === 1) {
            homeAccountId = currentAccounts[0].homeAccountId; // Single account scenario
        }
    }
}
```

次に、 `homeAccountId`、 `localAccountId`、 `username` などのアカウント プロパティを使用して、トークンをサイレントで取得する前に、キャッシュされたアカウントを検索できます。

```javascript
// This method attempts silent token acquisition and falls back on acquireTokenPopup
async function getTokenPopup(request, homeAccountId) {
    // In this case, accounts are filtered by homeAccountId, but more attributes can be added to refine the search and increase the precision of the account filter
    const accountFilter = {
        homeAccountId: homeAccountId,
    };
    request.account = myMSALObj.getAccount(accountFilter);
    return await myMSALObj.acquireTokenSilent(request).catch(async (error) => {
        // Handle error
        return await myMSALObj.acquireTokenPopup(request);
    });
}
```

#### ログイン ヒントによるフィルター処理

`@azure/msal-browser@3.2.0`時点では、すべてのログイン ヒント値を使用してアカウントを検索およびフィルター処理できます。 ログイン ヒントでフィルター処理するために、MSAL は、`AccountFilter` オブジェクトの`loginHint`値を次のアカウント属性 (優先順位順) と比較して一致を検索します。

- `login_hint` ID トークン要求
- `username` account プロパティ
- `upn` ID トークン要求

Note

上記のすべての属性は、 `loginHint` プロパティとしてアカウント フィルターに渡すことができます。 アカウント フィルターでは、 `username` 属性も `username`として受け入れ、よりパフォーマンスの高い検索が生成されます。

##### `login_hint`要求の使用

```javascript
const accountFilter = {
    loginHint: previouslyObtainedIdTokenClaims.login_hint;
};
request.account = myMSALObj.getAccount(accountFilter);
return await myMSALObj.acquireTokenSilent(request).catch(async (error) => {
    // Handle error
    return await myMSALObj.acquireTokenPopup(request);
});
```

##### 'username' の使用

Note

`username`値は、`username`または`loginHint`として`AccountFilter` オブジェクトに含めることができます。 これは、 `username` 要求が、トークン サービスがログイン ヒントとして受け入れる 3 つの値 ( `login_hint` および `upn` ID トークン要求と共) のいずれかであるためです。 アプリケーションで問題の値が `username`であることが確実な場合は、 `AccountFilter.username` プロパティとして設定すると、検索パフォーマンスが向上します。 `username`値を `loginHint` として設定できることは、アプリケーションがログイン ヒントを利用し、その値が`username`、`login_hint`、または`upn`要求から取得されたかどうかに関するコンテキストを保持しない場合に便利です。

`username`を次のように渡す`loginHint`

```javascript
const accountUsername = userProfile.username;
const accountFilter = {
    loginHint: accountUsername;
};
request.account = myMSALObj.getAccount(accountFilter);
return await myMSALObj.acquireTokenSilent(request).catch(async (error) => {
    // Handle error
    return await myMSALObj.acquireTokenPopup(request);
});
```

`username`を次のように渡す`username`

```javascript
const accountUsername = userProfile.username;
const accountFilter = {
    username: accountUsername;
};
request.account = myMSALObj.getAccount(accountFilter);
return await myMSALObj.acquireTokenSilent(request).catch(async (error) => {
    // Handle error
    return await myMSALObj.acquireTokenPopup(request);
});
```

##### `upn`要求の使用

```javascript
const accountFilter = {
    loginHint: previouslyObtainedIdTokenClaims.upn;
};
request.account = myMSALObj.getAccount(accountFilter);
return await myMSALObj.acquireTokenSilent(request).catch(async (error) => {
    // Handle error
    return await myMSALObj.acquireTokenPopup(request);
});
```

### アクティブ なアカウント API

`@azure/msal-browser` ライブラリには、現在 "アクティブ" であり、トークン要求に使用する必要があるアカウントを追跡するのに役立つ便利な API が 2 つ用意されています。

- `getActiveAccount()`: 現在アクティブなアカウントを返します。
- `setActiveAccount()`: アカウント オブジェクトを受け取り、アクティブなアカウントとして設定します。

トークンの取得に使用するアカウントはアプリによって異なりますが、使用するアカウントを決定したら、選択したアカウント オブジェクトで `setActiveAccount()` API を呼び出すだけです。 個々の要求で別のアカウントが指定されていない場合、 `acquireToken`、 `login` 、または `ssoSilent` の呼び出しでは、既定でアクティブ なアカウントが使用されるようになりました。 現在アクティブなアカウントをクリアするには、 `setActiveAccount(null)`を呼び出すことができます。

```javascript
function login() {
    return myMsalObj.loginPopup().then((response) => {
        // After a successful login set the active account to be the user that just logged in
        myMsalObj.setActiveAccount(response.account);
    });
}

function getAccessToken() {
    // Providing an account in the token request is not required if there is an active account set
    return myMsalObj.acquireTokenSilent({ scopes: ["User.Read"] });
}
```

注: バージョン 2.16.0 以降、アクティブなアカウントは、 `PublicClientApplication` インスタンスで構成されたキャッシュの場所に格納されます。 以前のバージョンを使用している場合、アクティブなアカウントはメモリ内に格納されるため、ページの読み込みごとにリセットする必要があります。

#### 入れ子になったアプリ認証

NAA アプリケーションの場合、 `setActiveAccount()` と `getActiveAccount()` は NO-OP API です。 ユーザーはアクティブなアカウントを設定して取得できますが、NAA アプリケーションには常に *1 つの* アカウントが必要であり、アカウントはホスト アプリケーションによって `accountContext`で提供されるため、アクティブに無視されます。 今後、ハブ全体で複数のアカウントがサポートされる場合、この動作は変わると予想されます。

### メモ

- 現在の msal-browser の既定の [サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples/VanillaJSTestApp2.0/) には、動作する単一アカウントのシナリオがあります。
- 複数のアカウントのシナリオがある場合は、 [サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples/VanillaJSTestApp2.0/app/default/auth.js) ( `handleResponse()`) を変更して、キャッシュされたすべてのアカウントを一覧表示し、特定のアカウントを選択してください。
- アプリケーションが`username`に基づいてアカウントを取得する場合は、`getAccount()` API で`username` フィルターを使用する前に、(特定のユーザーの`login` API の応答から) `username`を保存する必要があります。
- `getAllAccounts()` は、複数の対話型トークン要求を行い、ユーザーが 2 つ以上の対話で異なるアカウントを選択した場合、複数のアカウントを返します。 最初の操作の後にアカウントの選択画面をMicrosoft Entra ID表示するには、対話型の acquireToken またはログイン API に`prompt: "select_account"`または`prompt: "login"`を渡す必要がある場合があります。
- アカウント API はローカル アカウントの状態を返し、必ずしもサーバーの状態を反映しているわけではありません。 以前に MSAL.js を使用してこのアプリにサインインしたアカウントが返され、サーバー セッションがまだアクティブな場合とそうでない場合があります。
- 異なるドメインでホストされている 2 つのアプリは、ブラウザー ストレージがドメインごとにセグメント化されているため、アカウントの状態を共有しません。
- `getAllAccounts()` は順序付けされておらず、複数の呼び出しで同じ順序になることは保証されていません
- acquireToken またはログイン API の呼び出しが成功するたびに、1 つのアカウントが返されます
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/acquire-token"} -->
## アクセス トークンの取得と使用 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/acquire-token
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: アクセス トークンを取得して使用する方法について説明します

アクセス トークンを取得する前に、 [アプリケーション オブジェクトを初期化](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/initialization)する方法を理解しておく必要があります。 また、 [アクセス トークンとリソース](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/resources-and-scopes)の関係を理解することも重要です。

MSAL では、ライブラリによって提供される `acquireToken*` メソッドを使用して、アプリが呼び出す必要がある API のアクセス トークンを取得できます。 `acquireToken*`メソッドは、[OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)を使用したトークンの取得に関連する 2 つの手順を抽象化します。

1. `authorization code` を取得するために Microsoft Entra ID に要求します。
2. ユーザーが同意したスコープを含む [アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens) のコードを交換する

### アクセス トークンの取得

#### 相互作用の種類を選択する

と`acquireTokenRedirect`の違いがわからない場合は、`acquireTokenPopup`参照してください。

#### 要求オブジェクトを準備する

`acquireToken*` API に要求オブジェクトを渡す必要があります。 このオブジェクトを使用すると、要求で異なるパラメーターを使用できます。 要求オブジェクトのパラメーターの詳細については、 [こちらを](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/request-response-object) 参照してください。 スコープは、すべての `acquireToken*` 呼び出しに必要です。

#### キャッシュを確認する

MSAL は [キャッシュ](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/caching) を使用して、スコープ、リソース、機関などの特定のパラメーターに基づいてトークンを格納し、必要に応じてキャッシュからトークンを取得します。 また、有効期限が切れたときに、それらのトークンのサイレント更新を実行することもできます。 MSAL は、 `acquireTokenSilent` メソッドを使用してこの機能を公開します。

`ssoSilent` API または `login*` API のいずれかを使用してログインすると、キャッシュには一連の ID、アクセス トークン、および更新トークンが含まれます。 アクセス トークンが必要になるたびに、 `acquireTokenSilent` を呼び出す必要があります。失敗した場合は、代わりに対話型 API を呼び出します。 `acquireTokenSilent` はキャッシュ内で有効なトークンを検索し、有効期限が近づいているか、存在しない場合は、キャッシュされた更新トークンを使用して自動的に更新を試みます。 詳細については、`acquireTokenSilent`こちらを参照[してください](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/token-lifetimes#token-renewal)。

##### Popup

```javascript
var request = {
    scopes: ["User.Read"],
};

msalInstance.acquireTokenSilent(request).then(tokenResponse => {
    // Do something with the tokenResponse
}).catch(async (error) => {
    if (error instanceof InteractionRequiredAuthError) {
        // fallback to interaction when silent call fails
        return msalInstance.acquireTokenPopup(request);
    }

    // handle other errors
})
```

##### リダイレクト

```javascript
var request = {
    scopes: ["User.Read"],
};

msalInstance.acquireTokenSilent(request).then(tokenResponse => {
    // Do something with the tokenResponse
}).catch(error => {
    if (error instanceof InteractionRequiredAuthError) {
        // fallback to interaction when silent call fails
        return msalInstance.acquireTokenRedirect(request)
    }

    // handle other errors
});
```

### アクセス トークンの使用

アクセス トークンを取得したら、次に示すように、トークンを取得したリソースへの要求の`Authorization`として、 ヘッダーに含める必要があります。

```JavaScript
var headers = new Headers();
var bearer = "Bearer " + tokenResponse.accessToken;
headers.append("Authorization", bearer);
var options = {
        method: "GET",
        headers: headers
};
var graphEndpoint = "https://graph.microsoft.com/v1.0/me";

fetch(graphEndpoint, options)
    .then(resp => {
        //do something with response
    });
```

### MSAL トークン取得のベスト プラクティス

エラー、パフォーマンス ヒット、および使いやすさの問題を回避するために、MSAL でトークンを取得するためのベスト プラクティスを次に示します。 特定のシナリオでは、これらの例外が提供される場合があります。

#### 1 つの PublicClientApplication インスタンスを使用する

アプリケーションごとに 1 つの `PublicClientApplication` をインスタンス化し、アプリ全体で同じインスタンスを使用します。 これにより、MSAL が常に実行している内容 ( [MSAL イベント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/events)を参照) に関する信頼できるソースが 1 つ存在することが保証され、個別のアプリ オブジェクトが並列の対話型要求やキャッシュ競合を発生させる可能性がなくなり、アプリが中断されたり、パフォーマンスが低下したり、ユーザー エクスペリエンスが妨げられたりする可能性があります。

#### 常に約束が解決されるのを待つ

すべての MSAL `acquireToken*` と `login*` API は非同期操作を実行し、promise を返します。 ユーザー情報のレンダリング、保護された API の呼び出し、他の MSAL API の呼び出しなど、認証状態またはトークンに依存する他のタスクを実行する前に、これらの約束が解決されるまで常に待つ必要があります。

#### まずサイレント リクエストを試し、次に対話型リクエストを試します

トークンを要求するときは、常に最初に `acquireTokenSilent` を使用し、必要に応じて対話型トークンの取得にフォールバックします (たとえば、 `InteractionRequiredAuthError` がスローされたとき)。

複数のサイレント リクエストを同時に実行できます。 2 つ以上のサイレント要求が同時に行われると、(必要に応じて) 1 つの要求のみがネットワークに送信されますが、それらの要求が同じ要求パラメーター (スコープなど) に対するものである限り、すべてが応答を受け取ります。

同時対話型要求は許可 **されません** 。 2 つ以上の対話型要求が同時に行われると、最初の要求のみが対話を開始し、残りは [エラー interaction_in_progress](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/errors.md#interaction_in_progress) 失敗します。 このエラーと考えられる解決方法を理解して、アプリケーションでエラーが発生しないようにすることをお勧めします。

#### リソースごとに 1 つのトークン要求を行う

一度に 1 つのリソースに対してのみアクセス トークンを要求できます ( [リソースとスコープを](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/resources-and-scopes)参照)。 必要に応じて、要求オブジェクトの `extraScopesToConsent` パラメーターを使用して、複数のリソースに必要なスコープ (アクセス許可) にユーザーの同意を求めることができます。 以前に同意したスコープのアクセス トークンは、サイレントで取得できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/caching"} -->
## MSAL.js でのキャッシュ - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/caching
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: MSAL.js でのトークン キャッシュ メカニズム、キャッシュ ストレージ オプション、トークン ライフサイクル管理について説明します

MSAL は、トークンを取得すると、将来の使用のためにトークンをキャッシュします。 MSAL は、トークンの有効期間の管理と自動更新を行います。 `acquireTokenSilent()` API は、特定のアカウントのアクセス トークンをキャッシュから取得し、必要に応じて更新します。

### キャッシュ ストレージ

キャッシュ ストレージの場所は、MSAL のインスタンス化に使用される構成オブジェクトを使用して構成できます。

```typescript
import { PublicClientApplication, BrowserCacheLocation } from "@azure/msal-browser";

const pca = new PublicClientApplication({
    auth: {
        clientId: "Enter_the_Application_Id_Here", // e.g. "00001111-aaaa-2222-bbbb-3333cccc4444" (guid)
        authority: "https://login.microsoftonline.com/Enter_the_Tenant_Info_Here", // e.g. "common" or your tenantId (guid),
        redirectUri: "/"
    },
    cache: {
       cacheLocation: BrowserCacheLocation.SessionStorage // "sessionStorage"
    }
});
```

既定では、MSAL は、すべての最新のブラウザーでサポートされている [Web Storage API](https://developer.mozilla.org/docs/Web/API/Web_Storage_API) を使用して、IdP から取得したさまざまな認証成果物をブラウザー ストレージに格納します。 したがって、MSAL には、 `sessionStorage` (既定) と `localStorage`の 2 つの永続的ストレージ方法が用意されています。 さらに、MSAL には `memoryStorage` オプションが用意されており、ブラウザー ストレージへのキャッシュの保存をオプトアウトできます。

| キャッシュの場所 | クリアされた日時 | ウィンドウ/タブ間で共有 | サポートされているリダイレクト フロー |
| --- | --- | --- | --- |
| `sessionStorage` | ウィンドウ/タブを閉じる | No | はい |
| `localStorage` | ブラウザーを閉じる (ユーザーが選択した場合を除き、サインインしたままにする) | はい | はい |
| `memoryStorage` | ページの更新/ナビゲーション | No | No |

Note

ウィンドウ/タブの閉じるか、ページの更新/ナビゲーションが原因でセッションとメモリ ストレージの認証状態が失われる可能性があります。ただし、セッション Cookie の有効期限が切れていない限り、ユーザーは IdP とのアクティブなセッションを保持し、プロンプトなしで再認証できる可能性があります。

異なるストレージの場所を選択すると、ユーザー エクスペリエンスの向上とセキュリティの強化のトレードオフが反映されます。 上の表に示すように、ローカル ストレージでは可能な限り最適なユーザー エクスペリエンスが得られますが、メモリ ストレージはブラウザー ストレージに機密情報が格納されないので最高のセキュリティを提供します。 詳細については、 以下のセキュリティ と キャッシュされたアーティファクトに関する セクションを参照してください。

#### LocalStorage のメモ

v4 以降では、 `localStorage` キャッシュの場所を使用している場合、ユーザーがサインイン中に [サインインしたままにする] を選択しない限り、認証アーティファクトは暗号化されます。 使用される暗号化アルゴリズムは、[HKDF](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/encrypt#aes-gcm) を使用してキーを派生させる [AES-GCM](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/deriveKey#hkdf) です。 基本キーは、 `msal.cache.encryption`というタイトルのセッション Cookie に格納されます。

この Cookie は、ブラウザー インスタンス (タブではない) が閉じられたときに自動的に削除されるため、セッションが終了した後に認証アーティファクトを復号化できなくなります。 これらの有効期限が切れた認証アーティファクトは、次回 MSAL が初期化されるときに削除され、ユーザーは再認証が必要になる場合があります。 `localStorage`の場所では、引き続きすべてのユーザーにクロスタブ キャッシュ永続化が提供されますが、"サインインしたままにする" (KMSI) を選択したユーザーのブラウザー セッション間でのみ保持されます。

Important

この暗号化の目的は、追加のセキュリティを提供 **せず** 、認証アーティファクトの永続化を減らすことです。 悪意のあるアクターがブラウザー ストレージにアクセスできる場合は、キーにアクセスすることも、キャッシュをまったく必要とせずに、ユーザーに代わってトークンを要求することもできます。 アプリケーションが XSS 攻撃に対して脆弱でないことを確認するのは、お客様の責任です。 詳細については、 セキュリティ セクションを参照してください。

#### Cookie の保存領域

Note

MSAL.js v4 では、一時的な認証成果物の Cookie ストレージは非推奨です。 このセクションは、MSAL.js v3 以前を引き続き使用しているアプリケーションに対して保持されます。

MSAL Browser は、一時的な認証成果物を格納するために Cookie を使用するように構成できます。 このオプションを使用すると、リダイレクトベースのログイン フロー中にローカル/セッション ストレージをクリアする可能性があるブラウザー (Internet Explorer、プライベート モードの Firefox など) をサポートできます。 このオプションを選択すると、トークン自体は引き続きブラウザーまたはメモリ ストレージに格納されることに注意してください。 詳細については、 [構成](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/configuration#cache-config-options) を参照してください。

#### セキュリティ

アプリケーションにクロスサイト スクリプティング (XSS) と関連する脆弱性がない限り、セッション/ローカル ストレージは安全であると考えられます。 XSS に対するアプリケーションのセキュリティ保護については、 [OWASP XSS 防止チート シート](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) を参照してください。 それでも問題が解決しない場合は、代わりに `memoryStorage` オプションを使用することをお勧めします。

### キャッシュ済みアーティファクト

優れた UX を維持しながら効率的なトークンの取得を簡単にするために、MSAL は API 呼び出しに起因するさまざまな成果物をキャッシュします。 MSAL キャッシュ内のエンティティの概要を次に示します。

- **永続的なアーティファクト**（要求の後も存続する - 関連項目: [トークンの有効期間](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/token-lifetimes)）
    - アクセス トークン
    - id トークン
    - 更新トークン
    - accounts
- **一時的なアーティファクト**（リクエストの存続期間に限定）
    - リクエスト メタデータ（例: state、nonce、authority）
    - エラー
    - 相互作用の状態
- **テレメトリ**
    - 以前の失敗した要求
    - パフォーマンス データ

Note

一時キャッシュ エントリは、常にセッション ストレージまたはメモリに格納されます。 セッション ストレージが使用できない場合、MSAL はメモリ ストレージにフォールバックします。

Note

承認コードはメモリにのみ格納され、トークンに引き換えた後に破棄されます。

### temporaryCacheLocation のオーバーライド

Note

`temporaryCacheLocation`構成オプションは、MSAL.js v4 では非推奨です。 このセクションは、MSAL.js v3 以前を引き続き使用しているアプリケーションに対して保持されます。

Warning

`temporaryCacheLocation`のオーバーライドは、特に`localStorage`を選択する場合は注意して行う必要があります。 複数のタブ/ウィンドウでの操作はサポートされておらず、予期せず `interaction_in_progress` エラーが発生する可能性があります。 これはエスケープ ハッチであり、完全にサポートされている機能ではありません。

新しいウィンドウまたはタブで認証が成功した後にユーザーがリダイレクトされるシナリオで既定の構成で MSAL.js を使用すると、PKCE フローを使用した OAuth 2.0 承認コードが中断されます。 この場合、認証状態 (コード検証ツールとチャレンジ) が格納されている元のウィンドウまたはタブは失われ、認証フローは失敗します。

このシナリオを処理するには、`localStorage`構成プロパティをオーバーライドすることで、`temporaryCacheLocation`をキャッシュの場所として使用するように MSAL を構成します。 これにより、コード検証ツールとチャレンジをブラウザーの `localStorage`に格納できます。これは、複数のタブとウィンドウに保持されます。

### MSAL.js のアップグレードとロールバック中のキャッシュの永続化

新しい要件、機能、バグ修正をサポートするために、MSAL.js キャッシュされた成果物の形状を変更する必要がある場合があります。 多くの場合、これらの変更は、アプリケーションが新しいバージョンにアップグレードされたときや古いバージョンにロールバックしたときに、ユーザーのブラウザーに存在するキャッシュを引き続き使用できるように、下位互換性のある方法で行われます。 ただし、これは常に可能であるとは限らないので、キャッシュの複数のコピーが同時に存在する状態になる可能性があります。1 つは現在のバージョンの MSAL.js 実行で使用され、もう 1 つはアップグレード前に使用されたバージョンによって書き込まれたものになります。 これは、必要に応じてアプリケーションが正常にロールバックできるようにするために行われます。 アップグレードの大部分では、MSAL.js は既存のキャッシュを新しい形式に移行し、シームレスなアップグレード エクスペリエンスを実現します。 v3 から v4 へのアップグレードなど、まれなケースでは、セキュリティまたはプライバシーの要件が原因でこれが不可能になる可能性があり、これにより常にメジャー バージョンのバンプが発生します。

重大なキャッシュ変更が行われると、古いキャッシュは、必要に応じてロールバックできるように、既定で 5 日間保持されます。 古いキャッシュが保持される時間の長さは、`cacheRetentionDays`の`PublicClientApplication` キャッシュ構成を使用して構成できます。 キャッシュがその時間内にアクティブに使用されていない場合は、次回 MSAL.js が初期化されるときにクリアされます。 さらに、ロールバックする必要がない場合は、この値を `0` に設定して、新しいバージョンの MSAL.jsにアップグレードすると、古いキャッシュを常にすぐに削除する必要があることを示します。 逆に、アップグレードのロールアウト期間が長い場合は、これを長い値に設定することもできます。

Note

アクセス トークンと更新トークンは、構成された `cacheRetentionDays` にまだ到達していない場合でも、有効期限が切れると削除されます。 ブラウザー ストレージがストレージ クォータに達した場合、有効なアクセス トークンはいつでも削除される可能性があります。 ストレージ クォータに達すると、アクセス トークンは最初に削除されます。最初に、以前のバージョンの MSAL.js によって書き込まれたエントリから始まり、現在のバージョンの MSAL.jsによって書き込まれたエントリに移動します。

```javascript
const config = {
    auth: {
        clientId: "<your-client-id>"
    },
    cache: {
        cacheLocation: "localStorage",
        cacheRetentionDays: 0 // Set this to the number of days you want old cache to be preserved in the event a rollback is needed (Default 5 days)
    }
}

const pca = new PublicClientApplication(config);
await pca.initialize();
```

### 注釈

- キャッシュ内のエンティティの直接使用に依存するビジネス ロジックを持つアプリはお勧めしません。 代わりに、トークンを取得したりアカウントを取得したりする必要がある場合は、適切な MSAL API を使用してください。
- 所有証明 (PoP) トークンの暗号化に使用されるキーは、 [IndexedDB API](https://developer.mozilla.org/docs/Web/API/IndexedDB_API) とメモリ ストレージの組み合わせを使用して格納されます。 詳細については、 [アクセス トークンの所有証明](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/access-token-proof-of-possession#pop-key-management)に関するページを参照してください。

### 詳細情報

- [Microsoft Authentication Libraryを使用してトークンを取得してキャッシュする](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-acquire-cache-tokens)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/cdn-usage"} -->
## MSAL ブラウザーの CDN 使用法 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/cdn-usage
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: @azure/msal-browser の CDN の使用状況について説明します

npm に加えて、`msal`はMicrosoftホストされる CDN から使用できます。

***メモ：*** MSAL.js v3 以降では、 `msal-browser` は CDN でホストされなくなります。 CDN から `msal-browser` を使用する場合は、npm から `msal-browser` をダウンロードし、アップグレードする前に次のいずれかの方法を選択する必要があります。

1. ESM ビルドを利用する（推奨）
2. ダウンロードしたパッケージから `lib/msal-browser.js` または `lib/msal-browser.min.js` を抽出し、アプリで静的資産として提供するか、独自の CDN でホストします

### ベスト プラクティス

- MSAL.js v2 の最新バージョンを使用します。
- 本番環境では圧縮版ビルドを使用し、開発時には非圧縮版ビルドを使用します。
- サード パーティの CDN ではなく、Microsoft CDN を使用します。
- ユーザーに最も近い CDN リージョンを使用します。
- ページのレンダリングをブロックしないようにするには、 `async` 属性または `defer` 属性を使用します。
- `integrity`属性を使用して、CDN ビルドの整合性を確保します。
- IE11 のサポートには Promise ポリフィルが必要です (IE11 のサポートに関する[詳細情報](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples/VanillaJSTestApp2.0/app/ie11-sample) )。

### 基本的な使用方法

```html
<script type="text/javascript" src="https://alcdn.msauth.net/browser/2.35.0/js/msal-browser.min.js"></script>
```

### 非最小化ビルド

圧縮版ビルドに加えて、各バージョンの非圧縮版ビルドも利用できます（`msal-browser.min.js` の代わりに `msal-browser.js` として）

```html
<!-- Replace <version> with desired version, e.g. 2.3.0 -->
<script type="text/javascript" src="https://alcdn.msauth.net/browser/<version>/js/msal-browser.js"></script>
```

### 代替リージョン

Microsoftでは、米国西部とヨーロッパ北部の 2 つの異なるリージョンでホストされている CDN ビルドが提供されます。

| CDN ドメイン | リージョン | 例 |
| --- | --- | --- |
| `alcdn.msauth.net` | 米国西部 | `https://alcdn.msauth.net/browser/<version>/js/msal-browser.min.js` |
| `alcdn.msftauth.net` | 北ヨーロッパ | `https://alcdn.msftauth.net/browser/<version>/js/msal-browser.min.js` |

#### CDN フォールバック

万が一、CDN ビルドが破損しているか、CDN 自体にアクセスできない場合、アプリケーションは他の CDN リージョンをフォールバックとして使用できます。

```html
<script type="text/javascript" src="https://alcdn.msauth.net/browser/2.3.0/js/msal-browser.min.js"></script>
<script type="text/javascript">
    if(typeof msal === 'undefined')document.write(unescape("%3Cscript src='https://alcdn.msftauth.net/browser/2.3.0/js/msal-browser.min.js' type='text/javascript' %3E%3C/script%3E"));
</script>
```

**注:**`document.write`を使用するこの方法は、特定の状況で特定のブラウザーでブロックされる可能性があります。 詳細については、 [こちらをご覧ください](https://www.chromestatus.com/feature/5718547946799104)。

### サブリソースの整合性

[MDN から](https://developer.mozilla.org/docs/Web/Security/Subresource_Integrity):

>
> サブリソース整合性 (SRI) はセキュリティ機能であり、ブラウザーは、フェッチするリソース (CDN からなど) が予期しない操作なしで配信されることを確認できます。 これは、フェッチされたリソースが一致する必要がある暗号化ハッシュを提供できるようにすることで機能します。

>
> コンテンツ配信ネットワーク (CDN) を使用して、複数のサイト間で共有されるスクリプトやスタイルシートなどのファイルをホストすることで、サイトのパフォーマンスを向上させ、帯域幅を節約できます。 ただし、CDN を使用すると、攻撃者が CDN の制御を取得した場合、攻撃者は任意の悪意のあるコンテンツを CDN 上のファイルに挿入 (またはファイルを完全に置き換える) 可能性があるため、その CDN からファイルをフェッチするすべてのサイトを攻撃する可能性もあるというリスクもあります。

>
> サブリソースの整合性を使用すると、このような攻撃のリスクを軽減できます。たとえば、Web アプリケーションまたは Web ドキュメントのフェッチ (CDN または任意の場所から) のファイルが、サード パーティがそれらのファイルに追加コンテンツを挿入することなく、それらのファイルに対して他の種類の変更を加えることなく確実に配信されるようにすることができます。

アプリケーションと、ブラウザーに格納される認証アーティファクト (アクセス トークンなど) をセキュリティで保護するために、MSAL.js の CDN ビルドで SRI ハッシュ MSAL.js を使用することを強くお勧めします。

#### MSAL.js SRI ハッシュの例

```html
<script
    type="text/javascript"
    src="https://alcdn.msauth.net/browser/2.3.0/js/msal-browser.min.js"
    integrity="sha384-o+Sncs5XJ3NEAeriM/FV8YGZrh7mZk4GfNutRTbYjsDNJxb7caCLeqiDabistgwW"
    crossorigin="anonymous"></script>
```

#### SRI ハッシュ に関する注意事項

- 各ハッシュは、MSAL.js v2 のバージョンに固有であり、変更されません。
- SRI ハッシュの使用は、MSAL.js CDN ビルドでは省略可能です。
- `integrity`属性を v2 CDN ビルド MSAL.js 使用する場合は、`crossorigin`属性を `"anonymous"` に設定する必要があります。
- CDN ビルドが侵害されたと思われる場合は、すぐに [お知らせください](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/SECURITY.md#reporting-a-vulnerability) 。

#### SRI ハッシュ履歴

| バージョン | ビルド | SRI ハッシュ |
| --- | --- | --- |
| 2.35.0 | msal-browser.js | `sha384-+8A1rifuHuJxJgQn6UCxGgmo6Q2SvIeEAqtPOsXCpi0DpqZLtuDhxxnqjJZw/1ve` |
| 2.35.0 | msal-browser.min.js | `sha384-PARf28kmic36Ve+O3DnUerRXFtOQ7ZDqRDGpLcbljly5/N39T2OV3kt3QsWOKeAX` |
| 2.34.0 | msal-browser.js | `sha384-8TkGQjPkLg+rgblWRah3ZvrUIkKL7iDl8aYUAd/8xqSzwSpmOAtEPkE7eLQvs+Ru` |
| 2.34.0 | msal-browser.min.js | `sha384-oSX3mlcV2SGDE+ZhNgvgqV1xrCHF5lBDuFj1qGUIuCYg/OZzhuJmMSvXOuh1waW2` |
| 2.33.0 | msal-browser.js | `sha384-xfWQjvZ0VzT5Zvno0SgkPatOmGBEbU8nBL9PyHta/UR299kguq6f5AdiT7i4njhQ` |
| 2.33.0 | msal-browser.min.js | `sha384-sIyEdUUBfHyE7nRpvFHA2odaB/z+HNe9frVsvOKkncXSRPnyek6HeakhZhNdJLrj` |
| 2.32.2 | msal-browser.js | `sha384-FiPubKXaL8pr5mOhDJ06p9BG501EIJFxOxYWUfqLiUeSGIF2SWo8cWI3QnQEZ1FN` |
| 2.32.2 | msal-browser.min.js | `sha384-y1IcCD+XmMR+nTJWafnzQJt1pwQU6CT7CvoixQpAYX2LlSu0NG7KmE5KXnarCJLy` |
| 2.32.1 | msal-browser.js | `sha384-8M9Qh0U/bSYzHACsgrp8pVFDoPDH5C1Cm39aGMGXpQ2XzxnyMZbbQnnu8nEnj6vp` |
| 2.32.1 | msal-browser.min.js | `sha384-UrQz8fjd/68UVLcPZl2ZTrABZEfujnPqnuQt7CV6903eSw62F3KEsOwGudSw2A9Q` |
| 2.32.0 | msal-browser.js | `sha384-zT0cfnNK2YXRh/ickIdCtkvP0wUCA0jH2jgHuXuErJIDc2UXBt3iwS5eJaW0ZXVG` |
| 2.32.0 | msal-browser.min.js | `sha384-MkuKIg4TRd71anKVt5q1+USEhZ2N2tVOTgDwlOuysviT1CanXfuWB2P4B2X4jSXj` |
| 2.31.0 | msal-browser.js | `sha384-BO4qQ2RTxj2akCJc7t6IdU9aRg6do4LGIkVVa01Hm33jxM+v2G+4q+vZjmOCywYq` |
| 2.31.0 | msal-browser.min.js | `sha384-1vMI1nswvByekU8FrM4tFu+iue2XqjisDCQmalPH2vWX53szbpaLAQA/rI1p9mjz` |
| 2.30.0 | msal-browser.js | `sha384-o4ufwq3oKqc7IoCcR08YtZXmgOljhTggRwxP2CLbSqeXGtitAxwYaUln/05nJjit` |
| 2.30.0 | msal-browser.min.js | `sha384-HC34/sGr6mESU7p33Bo1s3lWvYOdfDnu05vmaJFpSvHZbTUdKWIOxIn5SuZnqafp` |
| 2.29.0 | msal-browser.js | `sha384-L8LyrNcolaRZ4U+N06atid1fo+kBo8hdlduw0yx+gXuACcdZjjquuGZTA5uMmUdS` |
| 2.29.0 | msal-browser.min.js | `sha384-CirgUajm2J/qIZ/u+TqkKMfxFdAhX0Q5UDQ0lJR0cMZam8SP6WASMDgG6ZuH9YU2` |
| 2.28.3 | msal-browser.js | `sha384-OnQxm8gBWqXtcrgb4TGKgQsKvNFDAVRb/LYrQ4SkYg6nYK+vg9oC/OF6+KRmqwGn` |
| 2.28.3 | msal-browser.min.js | `sha384-LTsAmgDln/CC82A+RiT/7SX65gRIMoqFU6jclq+TzHTa3ydfY6ex6J3LO1pyLC1/` |
| 2.28.2 | msal-browser.js | `sha384-bTszrDBNEw/vuvCJ58o9obswP5dg379zO8MJx53LyZCsKsSnrErje1LM+6Bk8Lkl` |
| 2.28.2 | msal-browser.min.js | `sha384-203jB5A+1LERtg89ajpErgNu5XzbM4Hye182KOJTVuHD19rezlVuwnwQ3WVbhZVF` |
| 2.28.1 | msal-browser.js | `sha384-M6geA+l92SitR/WGDtbiK0tt/MAv3qimyNK2vaOatn2c+OrHVbwYaG85IIlSq7eY` |
| 2.28.1 | msal-browser.min.js | `sha384-ei8xVSyFPTuRnbO1sdYy5qJT6Kd9neBfVG8AjZySEwdMG1GhCThbceSqxJnx0Ci3` |
| 2.28.0 | msal-browser.js | `sha384-q8S4bw8Wfzedv3LPXdOP0+IKu+LqXg4l9xZaOwTp3h40FYMw6YeO/6FX+aG6vgXx` |
| 2.28.0 | msal-browser.min.js | `sha384-dKtQ/y8SrxV+8eZsQnb3vQpwWP57fRau9cbe4FbFK6B+VSC5SaWTM9w6lwQdNhKG` |
| 2.27.0 | msal-browser.js | `sha384-CsXI9QUbEXvbc1SIiLQ1/sUNkZZfkQSamJ2YU4g/yDKQNDyn8D2HTgR1ww7QV5+U` |
| 2.27.0 | msal-browser.min.js | `sha384-IlUQkOwOI6mWk8GNIWu8hpPE1sasxSg3gGjZo0dncq6IhHsTlH51mp5mhFYS5po1` |
| 2.26.0 | msal-browser.js | `sha384-fitpJWrpyl840mvd9nBFLGulqR4BJzvim0fzrXQKdsVh2AQzE4rTTJ0o5o+x+dRK` |
| 2.26.0 | msal-browser.min.js | `sha384-VdtLJ4gW9+dszXDbJEzdUFYI+xq4hXfOGntgGlDve3qz/5WEzWjLeN1voiro74af` |
| 2.25.0 | msal-browser.js | `sha384-zezf4cRFK/02dUQFQjo+qA3OjwpHtgizVgd4wMyxG2bWNy2TxzKe1CqIyBYWRJxF` |
| 2.25.0 | msal-browser.min.js | `sha384-dDqLsp/gmQFrDNIjpyKi23AtweUuA2Hn3wnwxOr+IwWGC8Zock5gcEwvLAkvvXh/` |
| 2.24.0 | msal-browser.js | `sha384-NcVVwcZIMSdYk9wbu0m7mElxxmQMIMRVSXXkF53lT+d41bXftjpIs8neU7xry4ch` |
| 2.24.0 | msal-browser.min.js | `sha384-U+uxTX8q39oAXjbZ8Bp9eTNwAmwyS8Sq7afx4SiEUFTt4LRIEbZDcMmVE0K85Vze` |
| 2.23.0 | msal-browser.js | `sha384-dvhiAjRHm++5woziYGV/JQSredPVb/p0VCATrsE/Upv4VmhLrKo6MWW218QofKIG` |
| 2.23.0 | msal-browser.min.js | `sha384-QxXqndv+Kkjr1gNW8SQUIE2zG/UT8lHYvf6HYdAAUj56xs9utgJNWyknd0O1CrUl` |
| 2.22.1 | msal-browser.js | `sha384-cKDVz4ain64nzHeJR0vejySPl0i8A6c7YfJI5ehEDQDoA5SSlb/zoLAFvXTQvTQS` |
| 2.22.1 | msal-browser.min.js | `sha384-nCTmWvEOevLDR1A0WzHvi1PbktdL8pPPACO2UYs9NPp+TCEz0hE0c8JmMxRlNSjh` |
| 2.22.0 | msal-browser.js | `sha384-B46pTTVe+0LfqOtym4Ys6NnTk47DzGHgn83hf4JBDIUfgiZlYFaywZqzEYQYCg4b` |
| 2.22.0 | msal-browser.min.js | `sha384-JmIjzXWxZ0+8Zd5wAsqkE9EKmxRx1ikmsnABsK9yFAbMmjOv9kSK4j560FLjkCxn` |
| 2.21.0 | msal-browser.js | `sha384-928QQ3wSVfsx4ZV1MR0896l8lK21YX1xWK3gSl8AW/lMEAZ2GeYqvFkm/VPzgn4y` |
| 2.21.0 | msal-browser.min.js | `sha384-s/NxjjAgw1QgpDhOlVjTceLl4axrp5nqpUbCPOEQy1PqbFit9On6uw2XmEF1eq0s` |
| 2.20.0 | msal-browser.js | `sha384-Ky1dhcw3VPMuZV6VlVBcQBtWHs5Ry8rkG2LGdxdEOoaApfNShXhD3OQTgN3klUN5` |
| 2.20.0 | msal-browser.min.js | `sha384-WV/465aYIrPn7bcKutSAFz+3JedxtCaRXxYu5EEjgGKPaOz7gjN06C8tBoGEmlZm` |
| 2.19.0 | msal-browser.js | `sha384-qMZg1SlV+Gm/R5MbEArouisSUHYzmBo05auTya2W3UOOr2Mlr2UvzzP1+nw5zc01` |
| 2.19.0 | msal-browser.min.js | `sha384-VK+6hHt27itNFksZdEeXofJXdAhmlizHbC/a1TUUJm/Yq6gOuAjXKkiiCaGbFsnd` |
| 2.18.0 | msal-browser.js | `sha384-PERHHiF9DdKG6zSfxaBeyaXmEbHrKvJjvab6BjfKeufVnfveKzZLHGB6m213V4tT` |
| 2.18.0 | msal-browser.min.js | `sha384-h9/gGcqbtmiQLu/34PC5wXvlxf+ugeTXcotRfHcjAIwyIB7UzyxcfNBcz3ONQiTz` |
| 2.17.0 | msal-browser.js | `sha384-LgNKCUpBSQJW+dWsseosd8ZZ7GNGiO+9SbgDBYyfqFkGJGg29VAzMQDYjK76r7o5` |
| 2.17.0 | msal-browser.min.js | `sha384-nPvMTGGQIdPr+oK09URmAR99LAk9PEVLJE+RJfjIH/QADFbVgGlF9tFdVbgSYC+c` |
| 2.16.1 | msal-browser.js | `sha384-JNwcxoC2tyQMQnFA7pCGC8h4BSIlWY9ytKZv0tVvvFzlqsCj77gw9sa+0FlM5c0F` |
| 2.16.1 | msal-browser.min.js | `sha384-bPBovDNeUf0pJstTMwF5tqVhjDS5DZPtI1qFzQI9ooDIAnK8ZCYox9HowDsKvz4i` |
| 2.16.0 | msal-browser.js | `sha384-W29UmqhBlCkSR5sC6sGVNkUpnNBI2hYRwB0/3wiCixcjzpXRLyByZbNOrx+xPiR/` |
| 2.16.0 | msal-browser.min.js | `sha384-h/D+9sV4N/CFwWR6G+dv+dkByf17RfGMJZl5f9noj9QamUJdw6BW3xZPAVSWyG4A` |
| 2.15.0 | msal-browser.js | `sha384-dFzMiVGB5HpWZ+5w5VSif6jhWfNeplSw9ACYmQKZcY2azuT9kCxVWVI9HyfGdkHV` |
| 2.15.0 | msal-browser.min.js | `sha384-/weuqUPkC0P9JxnstihEV1GHdWrheU9Qo3MbdTuxxKJM8l/cSTE5zGP5VBIM4TZN` |
| 2.14.2 | msal-browser.js | `sha384-SeRoSpLefUsASd6PTJsFeKDwITzOJ6gxSmsl+Z9Fl/hY2PAn/rKcw3WzoaBGc4my` |
| 2.14.2 | msal-browser.min.js | `sha384-ggh+EF1aSqm+Y4yvv2n17KpurNcZTeYtUZUvhPziElsstmIEubyEB6AIVpKLuZgr` |
| 2.14.1 | msal-browser.js | `sha384-RRV2T1wXStSmpELGRUont/dBMwIOD45UU7pk2qP7msfNC5dBalYUq+7cO02NPSj1` |
| 2.14.1 | msal-browser.min.js | `sha384-U3GjPGP2DZIb7AJBXk4B2quSe+7i4Dos1SqrcBwXPUkgnEZtnUBobrvAGXxpH6Cj` |
| 2.14.0 | msal-browser.js | `sha384-BiEwq81GpEOSES/Zj2TjBInBOQjHki/s0Si4VLT6JK2XoFX0cJK6HjII3W3eJ7DS` |
| 2.14.0 | msal-browser.min.js | `sha384-WBY8oVVrEdSaZOKwHzdAhKjmFK8vz2bpQt90XIIBsBFJI8JtGteFQn6ngXmA3n9h` |
| 2.13.1 | msal-browser.js | `sha384-7hwr87O1w6buPsX92CwuRaz/wQzachgOEq+iLHv0ESavynv6rbYwKImSl7wUW3wV` |
| 2.13.1 | msal-browser.min.js | `sha384-2Vr9MyareT7qv+wLp1zBt78ZWB4aljfCTMUrml3/cxm0W81ahmDOC6uyNmmn0Vrc` |
| 2.13.0 | msal-browser.js | `sha384-8WE3wV17rmapJTrZubql1Rziv4aZmDrlb7F3iZbiQEuOT7nmK8UH39MN2cEIOWQy` |
| 2.13.0 | msal-browser.min.js | `sha384-vDONqKCGNcmVCJ/YQ6YHzbrhwKdihAE08TkDEHBZjgjqRYz5itQb7Rdst5Oy5GB+` |
| 2.12.1 | msal-browser.js | `sha384-QMpSjAFJzgh/J1zBL23Xx95KfVI1n9Je9GmB3byJbZ0/hj8o9CJTmxOK/BPZivil` |
| 2.12.1 | msal-browser.min.js | `sha384-cZM20w+KzsO/N+6IGI+U1e2zsBS1ciCc6VdEC5SZ1/pHGyvcpE6D2uk0XcFwgb1q` |
| 2.12.0 | msal-browser.js | `sha384-WqJE0XrCKXbaCrjTk1+pq6qArRvxmGqf6YUBgoqwCz4WDXJFCW2hZZN0HMLE7/XB` |
| 2.12.0 | msal-browser.min.js | `sha384-eD9W7ukFmFKtgjDgCWa6WpkuqKjQ5Q/EP686z9/t2DK93dQtdIx8LAhMc9Mjy3hA` |
| 2.11.2 | msal-browser.js | `sha384-Zr4eBs1XVPlVMD5df2RNBeFhTy62Z8nN//v8dOR8pAgf6iI9rBTuvRZJSGjGjOCQ` |
| 2.11.2 | msal-browser.min.js | `sha384-MkT8/EXqCzh7OVmmpVdg5H2Fhpbt9uNrQM7UMbTg+v8fJVcfQ0BWf16siodTYgF6` |
| 2.11.1 | msal-browser.js | `sha384-LIpmPPrsEE7hCBPf0k4nn8zf9h8Z1i69YnG8TmRLTnaMDI6B2nGzLIh/c51BHgpN` |
| 2.11.1 | msal-browser.min.js | `sha384-wgFLXq8mfWaFslz/C51m2NvUX7aBENCLEqRi9BNL+23HBfWkeFCGfvqaPGmAbrzC` |
| 2.11.0 | msal-browser.js | `sha384-4PutheeyrGgwghN7WV8QaHBshN673W9fDW3PDP0Zw1Wm9CVZIuU2RFSWfcxEWAR0` |
| 2.11.0 | msal-browser.min.js | `sha384-mxc9xXB8zELCYWdhT4JCez24AMsgk+uN7e991ek2TrQy9rBPVlUiuppobVCuja8S` |
| 2.10.0 | msal-browser.js | `sha384-h4/puysjUElY8ygLCfA1sWMW/y1DsRmX02pAa6Om71bq6qS/w9PzLjby6YTkgH6W` |
| 2.10.0 | msal-browser.min.js | `sha384-UiyYbBRwVt3gTqaQfkEn8ceYV1cB9KAofImJ8nOc/vdqHATCuzgGZhxWgkhPBjNe` |
| 2.9.0 | msal-browser.js | `sha384-+akJUidBAUlm36Zv/ib9eOD+CZDJ67/yVEPaDV9aNw7164awXZbuEjLnsxDXuQO1` |
| 2.9.0 | msal-browser.min.js | `sha384-MUSnn9XLYFUDadNpWJyizBT8WbNR2FGs9zcvZG1GbEwFSK59dFTUESMnAtN6Edgg` |
| 2.8.0 | msal-browser.js | `sha384-Mjsbb/z4VVY/1KEUcSY4zG2SObmLbGdEQp1a6qJ8x4Qkd8HqhBmkigPO1LO+ZKC8` |
| 2.8.0 | msal-browser.min.js | `sha384-b/qP1MqDbgDE3TTcBfXi4/r9pcSjPbT1lTVl5Q71LhQMpn95C4bDE8+83ImeSE+l` |
| 2.7.0 | msal-browser.js | `sha384-5Fqyq1ncNYhL2mXCdWAFXkf2wWtKeA0mXYp++ryAX1lowD0ctAHFdity37L/ULXh` |
| 2.7.0 | msal-browser.min.js | `sha384-isB7RsMD9bXfK4BK9pJHfTyTfQMM/KQ/1a58J/PVsDFbto29TgNxOP3ZyrhRyiTV` |
| 2.6.1 | msal-browser.js | `sha384-kHVR+hnKKUXpL5UEI3dgmdIKZgopBagC1RdQytFqglEGROvOSAGJRkaFWfu8VsSx` |
| 2.6.1 | msal-browser.min.js | `sha384-ry0iBug2qnSSs0YiS8IfxgvYZvgsCCXiplbiwrf9tQWkpCFMcezBMuLDbVtYrKIl` |
| 2.6.0 | msal-browser.js | `sha384-MOtTwBzAcbzhOnPuklGgFJINWfT6ekHPIhI0GkJdUihkt/AtO/ttlrT93yen631k` |
| 2.6.0 | msal-browser.min.js | `sha384-sGG/3pGinkV/9X/+VrbuRSSJmOaYKq9Bdyet6ICHajSN8wSG9DpJHda6vls5BkUd` |
| 2.5.2 | msal-browser.js | `sha384-ZOWQBoErNmfc9sfHh6PXYc9NZ+02cf5d+wdsnvfKHSEyQ2x+YSWaf12KInVhfurI` |
| 2.5.2 | msal-browser.min.js | `sha384-A9ludGsBPhx3Ec8zLyd3vZEqJrRbvD6fJWpasbzAFyaaa/AMR6rtCUtbUmP07rsj` |
| 2.5.1 | msal-browser.js | `sha384-MFZe/UOLz61FRpO06noy2uBkJEZUaxccyYYwrSrwBOEY59Fi0GxyRzPiiZKLvvkC` |
| 2.5.1 | msal-browser.min.js | `sha384-/cOXpDxWc4bzFZUDf49Sp31Im+bSjki6UxTPadEDitHw0277qGX5teCOdieziPZh` |
| 2.5.0 | msal-browser.js | `sha384-JtZbGQvK0HbNDG42cgeg3XxEllLbMW8aAiSCXoLdW7iJhkdC7v4Kzqvl4LWOSiFF` |
| 2.5.0 | msal-browser.min.js | `sha384-+sjqS/ee1BeZqojCMFh8gGTbZ0ATgrA/rEIANI0l0Y6QdA+MDwmXLhj3JGvHueL7` |
| 2.4.1 | msal-browser.js | `sha384-4Equw/X3Wp2XPnMSCbe2OQQRE/8MzlwepR53zKGbAz/6eO//yRXOcn3LKf1MnBWS` |
| 2.4.1 | msal-browser.min.js | `sha384-vazVaX5+cCJf+t0Dzdb8CxX9jLLvWuSZqEI2lBSMeLUBPQovS4IlwFQI6epI2tJD` |
| 2.4.0 | msal-browser.js | `sha384-Bz0kggjHC0kxcxxtRzWgjaF0JGsmHuO1atz26xKETeu5WgdarvGmr9Pr/f/pKtrq` |
| 2.4.0 | msal-browser.min.js | `sha384-tBRIK0qPn8yxGmyhpgVsVIFaJNa0EDL62hp+zvDu1vtT1bIqWU6HiYexMhtk52bP` |
| 2.3.1 | msal-browser.js | `sha384-khe4Bq8VcpAsK8zAycaYefEMHsLny9P/kgPF9Jy1afhFNZ4EODmrdq//+LFp1mWV` |
| 2.3.1 | msal-browser.min.js | `sha384-d6fJLwOshjtqjJPGMQ4XgIKOvx46EBeyiPxTBaNJlj0GWqXKCh09qA6SgpAPnqD8` |
| 2.3.0 | msal-browser.js | `sha384-ILJg8BOvXQwFGYEbkLVLYTYoNpTT7tP905UubLu2AqwksVdddAu5z9k3e6gMhqc5` |
| 2.3.0 | msal-browser.min.js | `sha384-o+Sncs5XJ3NEAeriM/FV8YGZrh7mZk4GfNutRTbYjsDNJxb7caCLeqiDabistgwW` |
| 2.2.1 | msal-browser.js | `sha384-M6zl9i1upj9LPj3zSUn/IejJwPyUCewu0+RD444XuWQiRomvb2ZUwanqc0c2XfCy` |
| 2.2.1 | msal-browser.min.js | `sha384-8LDT8A5GReznR7uR2KGWc1Ep/kTc0ErU3yVBKJMOmAMoSf+hMonk3y3BceQ1rvF6` |
| 2.2.0 | msal-browser.js | `sha384-DDogsvdm1j1csBm8TKIenLTaFJA+x0KjwdW0CAx6ZW8+5EOqSIasS3OKZ0aiq3RV` |
| 2.2.0 | msal-browser.min.js | `sha384-ywaKEa0KdH8yiwoKS+2hRMenFDilyhT/K0r3WTXBzUQj+RNlYGnLeecytOEdgHpR` |
| 2.1.0 | msal-browser.js | `sha384-M9bRB06LdiYadS+F9rPQnntFCYR3UJvtb2Vr4Tmhw9WBwWUfxH8VDRAFKNn3VTc/` |
| 2.1.0 | msal-browser.min.js | `sha384-EmYPwkfj+VVmL1brMS1h6jUztl4QMS8Qq8xlZNgIT/luzg7MAzDVrRa2JxbNmk/e` |
| 2.0.2 | msal-browser.js | `sha384-rQvomuvjVybeTxLQIpbtb6lqFsDuJparCjjUJZjRZjVDNzGRloXbPj9qbgf9YM/d` |
| 2.0.2 | msal-browser.min.js | `sha384-zHGbJmHXAWMXaREIK7qFkrJCcU2ktJd8G9DAp49Q+y/+H6ArVhvFUW5IbyTzbNnn` |
| 2.0.1 | msal-browser.js | `sha384-knPh00kvaT+k3+4TCD5S2ORDNVc2I3RVbqI/ksbTlpdSBh8ZnyAPxW2kkTSG0+mT` |
| 2.0.1 | msal-browser.min.js | `sha384-fbyYRj8H9iJU/JyncEbzW6WgVOaR5C+PU1dHsRBg2Ag2Q14F4IB8+T8BdknwjRQ8` |
| 2.0.0 | msal-browser.js | `sha384-BqIcDtzVkr3wRGsSrk+iJJNm9GSdUsP0I2MplbnhPPc+I1l1d+dkKbcnqgNddGWX` |
| 2.0.0 | msal-browser.min.js | `sha384-n3aacu1eFuIAfS3ZY4WGIZiQG/skqpT+cbeqIwLddpmMWcxWZwYdt+F0PgKyw+m9` |
| 2.0.0-beta.4 | msal-browser.js | `sha384-7sxY2tN3GMVE5jXH2RL9AdbO6s46vUh9lUid4yNCHJMUzDoj+0N4ve6rLOmR88yN` |
| 2.0.0-beta.4 | msal-browser.min.js | `sha384-j9+OYwF1QFM1A8/DNvWKqvTw+bc5alOXQ7IA2WvGAcLLLpN/tK9XRTbJtlTiSFJI` |
| 2.0.0-beta.3 | msal-browser.js | `sha384-iKgpFzdbMAsg695JG+EmHleQe5gRjoAAixuMf0jfM7pCOVuGqhyBuXO1Ai71fixx` |
| 2.0.0-beta.3 | msal-browser.min.js | `sha384-X2nv+6ViZGj+UCfGAbimHAXpBEAi0RA6GWuqCckbMLU5jVr8uDjf6pGUvTkq7wME` |
| 2.0.0-beta.2 | msal-browser.js | `sha384-CEQpk7EG1PVKCHHdoQzDdR5uU7nJ1PLlcdx1s7vi8Ta/Pndhr04imhqCUkZGimOj` |
| 2.0.0-beta.2 | msal-browser.min.js | `sha384-O3n9nwTefR6cSLikBQsCDYke2pWL5YWluwvp0RgGe+VK2eU0+RJC1cmMow5jD1OE` |
| 2.0.0-beta.0 | msal-browser.js | `sha384-r7Qxfs6PYHyfoBR6zG62DGzptfLBxnREThAlcJyEfzJ4dq5rqExc1Xj3TPFE/9TH` |
| 2.0.0-beta.0 | msal-browser.min.js | `sha384-OV4a42kPPZv7IxRWcyqoLn9Ohs0g1WXejuNceZxAE9usAfLVFBcdre9yqo4I03VN` |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/configuration"} -->
## 認証構成オプション - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/configuration
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: 認証フローの動作をカスタマイズするために使用できる構成オプションについて説明します

ここで開始する前に、 [アプリ オブジェクトを初期化](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/initialization)する方法を理解していることを確認してください。

MSAL ライブラリには、認証フローの動作をカスタマイズするために使用できる一連の構成オプションがあります。 これらのオプションは、 `PublicClientApplication` オブジェクトのコンストラクターで、または [要求 API](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/request-response-object) の一部として設定できます。 ここでは、 `PublicClientApplication` コンストラクターに渡すことができる構成オブジェクトについて説明します。

### config オブジェクトの使用

構成オブジェクトは次の構造を持ち、 `PublicClientApplication` コンストラクターに渡すことができます。 必要な構成パラメーターは、アプリケーションのクライアント ID のみです。 それ以外はすべて省略可能ですが、テナントとアプリケーション モデルによっては必要になる場合があります。

```javascript
const msalConfig = {
    auth: {
        clientId: "enter_client_id_here",
        authority: "https://login.microsoftonline.com/common",
        knownAuthorities: [],
        cloudDiscoveryMetadata: "",
        redirectUri: "enter_redirect_uri_here",
        postLogoutRedirectUri: "enter_postlogout_uri_here",
        navigateToLoginRequestUrl: true,
        clientCapabilities: ["CP1"],
    },
    cache: {
        cacheLocation: "sessionStorage",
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
        protocolMode: "AAD"
    },
    telemetry: {
        application: {
            appName: "My Application",
            appVersion: "1.0.0",
        },
    },
};

const msalInstance = new PublicClientApplication(msalConfig);
```

### 構成オプション

#### 認証構成オプション

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `clientId` | アプリケーションのアプリ ID。 Azure portal アプリの登録ウィンドウで確認できます | UUID/GUID | ありません。 MSAL でアクションを実行するには、このパラメーターが必要です。 |
| `authority` | 認証と承認に使用するテナントの URI。 通常、次の形式をとります。 `https://{uri}/{tenantid}` | テナントを含む URI 形式の文字列 - `https://{uri}/{tenantid}` | `https://login.microsoftonline.com/common` |
| `knownAuthorities` | 有効であることがわかっている URI の配列。 B2C シナリオで使用されます。 | URI 形式の文字列の配列 | 空の配列 `[]` |
| `cloudDiscoveryMetadata` | クラウド検出応答を含む文字列。 Microsoft Entraシナリオで使用されます。 | 文字列 | 空の文字列 `""` |
| `authorityMetadata` | .well-known/openid-configuration エンドポイント応答を含む文字列。 | 文字列 | 空の文字列 `""` |
| `redirectUri` | 承認コードの応答の送信先となる URI。 ここで指定する場所には、応答を処理するために MSAL ライブラリが必要です。 | 絶対 URI 形式または相対 URI 形式の文字列 | ログイン要求ページ (認証要求を行ったページの`window.location.href` ) |
| `postLogoutRedirectUri` | logout() 呼び出しが行われた後にリダイレクトされる URI。 | 絶対 URI 形式または相対 URI 形式の文字列。 ログアウト後のリダイレクトを無効にするには、 `null` を渡します。 | ログイン要求ページ (認証要求を行ったページの`window.location.href` ) |
| `navigateToLoginRequestUrl` | `true`場合は、承認コードの応答を処理する前に、元の要求の場所に戻ります。 `redirectUri`が元の要求の場所と同じ場合は、このフラグを false に設定する必要があります。 | boolean | `true` |
| `clientCapabilities` | `xms_cc`要求の一部としてすべてのネットワーク要求に追加する機能の配列 | 文字列の配列 | [] |
| `azureCloudOptions` | 開発者が特定のクラウド機関に既定で設定するための定義済みの Azure クラウド オプションのセット。 | [AzureCloudOptions](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_common.html#azurecloudoptions) | `AzureCloudInstance.None` |
| `skipAuthorityMetadataCache` | 権限の初期化中にローカル メタデータ キャッシュを使用するかどうかを選択するフラグ。 メタデータ キャッシュは、権限メタデータが指定されていない場合、およびメタデータのネットワーク呼び出しが行われる前に使用されます。 | boolean | `false` |
| `onRedirectNavigate` | URL MSAL が渡されたコールバックは、リダイレクト フロー内に移動します。 コールバックで `false` を返すると、ナビゲーションが停止します。 | 関数- `(url: string) => boolean \| void` | `undefined` |
| `instanceAware` | STS がトークンを取得する場所を指定するために追加のパラメーターを返す必要があるかどうかを示すフラグ。 | boolean | `false` |
| `isMcp` | `true`場合は、すべてのトークン要求で`resource` パラメーターが必要です。 モデル コンテキスト プロトコル (MCP) フローに使用されます。 | boolean | `false` |

#### キャッシュ構成オプション

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `cacheLocation` | ブラウザーでのトークン キャッシュの場所。 | 次のいずれかである必要がある文字列値: `"sessionStorage"`、 `"localStorage"`、 `"memoryStorage"` | `sessionStorage` |
| `temporaryCacheLocation` | (**非推奨**)ブラウザーでの一時キャッシュの場所。 このオプションは、特定のエッジ ケースに対してのみ変更する必要があります。 詳細については、 [キャッシュを](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/caching#cached-artifacts)参照してください。 | 次のいずれかである必要がある文字列値: `"sessionStorage"`、 `"localStorage"`、 `"memoryStorage"` | `sessionStorage` |
| `storeAuthStateInCookie` | (**非推奨**)true の場合は、ブラウザーのキャッシュと同様に、Cookie にキャッシュ項目を格納します。 以前は、Internet Explorer互換性のために使用されていました。 | boolean | `false` |
| `secureCookies` | (**非推奨**)true で `storeAuthStateInCookie` も有効になっている場合、MSAL はブラウザー Cookie に `Secure` フラグを追加して、HTTPS 経由でのみ送信できるようにします。 | boolean | `false` |
| `cacheMigrationEnabled` | true の場合、古いバージョンの MSAL のキャッシュ エントリは、起動時に最新のキャッシュ スキーマに準拠するように更新されます。 アプリケーションが新しいバージョンの MSAL.jsに最近更新されていない場合は、これを安全にオフにすることができます。 古いキャッシュ エントリが移行されない場合、アカウントまたはトークンを取得しようとしたときにキャッシュ ミスが発生する可能性があり、影響を受けるユーザーは最新の状態に戻るために再認証が必要になる場合があります。 | boolean | `true``localStorage`を使用する場合は`false`それ以外の場合 |
| `claimsBasedCachingEnabled` | `true`場合、要求された要求文字列のハッシュを含むキーの下にアクセス トークンがキャッシュされるため、異なる要求または不足している要求で同じトークン要求が行われると、キャッシュ ミスと新しいネットワーク トークン要求が発生します。 `false`に設定すると、トークンは要求なしでキャッシュされますが、要求を含むすべての要求はネットワークに移動し、以前にキャッシュされたトークンを同じスコープで上書きします。 | boolean | `false` |

Note

`temporaryCacheLocation` オプションは、MSAL Browser の最新バージョンでは非推奨となり、今後のメジャー リリースで削除される可能性があります。 新しい実装では、このオプションに依存しないでください。

Note

MSAL Browser の最新バージョンでは、 `storeAuthStateInCookie` オプションと `secureCookies` オプションは非推奨になりました。 これらのオプションは、主にInternet Explorer互換性のために使用されていましたが、これはサポートされなくなりました。 今後のメジャー リリースで削除される可能性があります。

詳細については、 [MSAL でのキャッシュ](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/caching) を参照してください。

#### システム構成オプション

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `loggerOptions` | ロガーの構成オブジェクト。 | 以下を参照 してください。 | 以下を参照 してください。 |
| `windowHashTimeout` | ポップアップ操作が解決されるまで待機するタイムアウト (ミリ秒)。 | integer (ミリ秒) | `60000` |
| `iframeHashTimeout` | iframe 操作の解決を待機するタイムアウト (ミリ秒単位)。 | integer (ミリ秒) | `6000` |
| `loadFrameTimeout` | iframe/popup 操作の解決を待機するタイムアウト (ミリ秒単位)。 指定した場合は、 `windowHashTimeout` と `iframeHashTimeout`の既定値を設定します。 | integer (ミリ秒) | `undefined` |
| `navigateFrameWait ` | iframe がウィンドウに読み込まれるのを待機するまでのミリ秒単位の遅延。 | integer (ミリ秒) | IE または Edge: `500`、その他すべてのブラウザーで次の手順を実行します。 `0` |
| `asyncPopups` | (**非推奨** — 代わりに `navigatePopups` を使用してください。)ポップアップを非同期的に開くかどうかを設定します。 `false`に設定すると、何も発生する前に空白のポップアップが開きます。 `true`に設定すると、ネットワーク要求を行うときにポップアップが開きます。 | boolean | `false` |
| `navigatePopups` | ポップアップを開いて後で移動するかどうかを設定します。 `true`に設定すると、空白のポップアップが開き、ログイン ドメインに移動します。 `false`に設定すると、ポップアップがログイン ドメインに直接開かれます。 これは、デスクトップ アプリやプログレッシブ Web アプリなど、`about:blank`がサポートされていないシナリオの`false`に設定できます。 | boolean | `true` |
| `allowRedirectInIframe` | 既定では、MSAL では、アプリケーションが iframe 内にあるときにリダイレクト操作を開始することはできません。 このチェックを削除するには、このフラグを `true` に設定します。 | boolean | `false` |
| `cryptoOptions` | ブラウザーでの暗号化操作の構成オブジェクト。 | 暗号化構成オプションを参照してください | 暗号化構成オプションを参照してください |
| `pollIntervalMilliseconds` | 認証中のポップアップ URL ハッシュのポーリングの間隔 (ミリ秒単位)。 | integer (ミリ秒) | `30` |
| `protocolMode` | 使用するプロトコル モードを表す列挙型。 `"AAD"`場合、MSAL は OIDC 準拠の AAD v2 エンドポイントで機能します。`"OIDC"`場合は、他の OIDC 準拠エンドポイントで機能します。 | 文字列 | `"AAD"` |

##### Logger 構成オプション

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `loggerCallback` | MSAL ステートメントのログ記録を処理するコールバック関数。 | 関数- `loggerCallback: (level: LogLevel, message: string, containsPii: boolean): void` | 上記を参照してください。 |
| `piiLoggingEnabled` | true の場合、個人を特定できる情報 (PII) がログに含まれます。 | boolean | `false` |

##### 暗号化構成オプション

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `useMsrCrypto` | ブラウザーで使用可能な場合に [MSR Crypto](https://github.com/microsoft/MSR-JavaScript-Crypto) を使用するかどうか (およびその他の暗号化インターフェイスは使用できません)。 | boolean | `false` |
| `entropy` | MSR Crypto のシード処理に使用される暗号的に強力なランダム値 (ノードから `crypto.randomBytes(48)` など)。 エントロピの 48 ビットをお勧めします。 `useMsrCrypto`が有効な場合は必須。 | `Uint8Array` | `undefined` |

#### テレメトリ構成オプション

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `application` | MSAL.js を使用するアプリケーションのテレメトリ オプション | 以下を参照 してください | 以下を参照 してください |
| `client` | テレメトリ パフォーマンス クライアント インスタンス | [IPerformanceClient](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-common/src/telemetry/performance/IPerformanceClient.ts) | [StubPerformanceClient](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-common/src/telemetry/performance/StubPerformanceClient.ts) |

##### アプリケーション テレメトリ

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `appName` | アプリケーションの一意の文字列名 | 文字列 | 空の文字列 "" |
| `appVersion` | MSAL を使用したアプリケーションのバージョン | 文字列 | 空の文字列 "" |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/device-bound-tokens"} -->
## Windowsで WAM を使用してデバイス バインド トークンを取得する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/device-bound-tokens
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: Windowsで Web アカウント マネージャー (WAM) を使用してデバイス バインド トークンを取得する方法について説明します

MSAL.js では、Windows上の Web アカウント マネージャー (WAM) からトークンを取得できます。 これらのトークンは、取得されたデバイスにバインドされ、ブラウザーの localStorage または sessionStorage にキャッシュされません。

### サポートされている環境

この機能は現在、次の環境でのみサポートされています。

- この機能をサポートするWindows ビルドを実行しているマシン (詳細については、この記事を参照してください)
- Chrome または Edge ブラウザー、または Teams
- Chrome または Edge を使用している場合は[、Windows アカウント拡張機能](https://chrome.google.com/webstore/detail/windows-accounts/ppnbnpeolgkicgegkbkbjmhlideopiji) (バージョン 1.0.5 以降) がインストールされます
- アプリは `https` 上でホストされている必要があります

さらに、この機能は現在、職場および学校アカウントでのみサポートされています

### MSAL.js で機能を有効にする

MSAL.js でこの機能を有効にするには、次のように構成オブジェクトで `allowPlatformBroker` フラグを true に設定します。

```javascript
const msalConfig = {
    auth: {
        clientId: "insert-clientId"
    },
    system: {
        allowPlatformBroker: true
    }
};
```

さらに、他の MSAL.js API を呼び出す前に、新しい `initialize` API を呼び出して待機する必要があります。

```javascript
const pca = new PublicClientApplication(msalConfig);

// Initialize will establish a connection with the browser extension, if present
await pca.initialize();

// Call handleRedirectPromise, after initialization is complete
await pca.handleRedirectPromise();

// After initialize and handleRedirectPromise have completed, you may call any of the other APIs as you would without this feature
pca.acquireTokenSilent();
```

この新機能をサポートするために、他の変更は必要ありません。 サポートされている環境からアプリにアクセスするすべてのユーザーは、デバイスバインドトークンを取得できるようになります。 サポートされていない環境のユーザーは、従来の Web ベースのフローを通じて引き続きトークンを取得します。

作業サンプル[については、こちらを参照してください](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples/VanillaJSTestApp2.0/app/wamBroker)。

### WAM を使用してトークンを取得するときの違い

WAM を使用してトークンを取得する場合、動作が少し異なる場合があります。

- すべてのキャッシュ関連の構成は、MSAL のローカル キャッシュにのみ適用されます。 ネイティブ ブローカーは、ブラウザー ストレージの代わりに使用される独自の、より安全なキャッシュを制御し、そのキャッシュ動作の構成をサポートしていません。 つまり、 `forceRefresh`、 `cacheLookupPolicy` 、 `storeInCache`などの要求パラメーターの値に関係なく、キャッシュされたトークンを受け取る可能性があります。 さらに、ネイティブ ブローカーから受信したトークンは、PublicClientApplication で構成した内容に関係なく、ローカルまたはセッション ストレージに格納 *されません* 。
- WAM がユーザーに対話を求める必要がある場合は、システム プロンプトが開きます。 このプロンプトは、使い慣れたブラウザー ポップアップ ウィンドウとは少し異なります。
- WAM プロンプトでアカウントを切り替えることはサポートされておらず、この場合、MSAL.js はエラー (エラー コード: user\_switch) をスローします。 このエラーをキャッチし、シナリオに適した方法で処理するのはアプリの責任です (たとえば、エラー ページの表示、新しいアカウントでの再試行、元のアカウントでの再試行など)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/errors"} -->
## MSAL JS の一般的なエラー - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/errors
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: MSAL JS の一般的なエラーについて説明します

### BrowserConfigurationAuthErrors

#### スタブ化されたパブリック クライアント アプリケーションが呼び出されました

**エラー メッセージ**: パブリック クライアント アプリケーションのスタブ インスタンスが呼び出されました。 msal-react を使用する場合は、プロバイダーなしでコンテキストが使用されていないことを確認してください。

[msal-react エラーを](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-react/docs/errors.md)確認する

### BrowserAuthErrors

#### インタラクション進行中

**エラー メッセージ**: 相互作用は現在進行中です。 対話型 API を呼び出す前に、この操作が完了していることを確認してください。

このエラーは、ある対話型 API (`loginPopup`、`loginRedirect`、`acquireTokenPopup`、`acquireTokenRedirect`) が呼び出されたときに、別の対話型 API がまだ進行中だった場合に発生します。 login API と acquireToken API は非同期であるため、別の約束を呼び出す前に、結果として得られる約束が解決されていることを確認する必要があります。

##### `loginPopup`または`acquireTokenPopup`

これらの API から返された Promise が、別の API を呼び出す前に解決されていることを確認します。

 ❌次の例では、`acquireTokenPopup` が呼び出された時点では `loginPopup` がまだ進行中であるため、このエラーが発生します。

```javascript
const request = { scopes: ["openid", "profile"] };
loginPopup();
acquireTokenPopup(request);
```

✔️ これを解決するには、別の API を呼び出す前にすべての対話型 API が解決されていることを確認する必要があります。

```javascript
const request = { scopes: ["openid", "profile"] };
await msalInstance.loginPopup();
await msalInstance.acquireTokenPopup(request);
```

##### `loginRedirect`または`acquireTokenRedirect`

リダイレクト API を使用する場合は、リダイレクトから戻るときに `handleRedirectPromise` を呼び出す必要があります。 これにより、サーバーからのトークン応答が適切に処理され、一時キャッシュ エントリがクリーンアップされます。 このエラーは、アプリケーションが`loginRedirect`または`acquireTokenRedirect`を呼び出す前に、`handleRedirectPromise`が完了する機会がない場合にスローされます。

 ❌次の例では、`loginRedirect`が 2 回目に呼び出された時点で、`handleRedirectPromise`は以前の`loginRedirect`呼び出しからの応答をまだ処理しているため、このエラーがスローされます。

```javascript
msalInstance.handleRedirectPromise();

const accounts = msalInstance.getAllAccounts();
if (accounts.length === 0) {
    // No user signed in
    msalInstance.loginRedirect();
}
```

✔️ 解決するには、対話型 API を呼び出す前に、 `handleRedirectPromise` が解決されるのを待つ必要があります。

```javascript
await msalInstance.handleRedirectPromise();

const accounts = msalInstance.getAllAccounts();
if (accounts.length === 0) {
    // No user signed in
    msalInstance.loginRedirect();
}
```

または、次の方法を使用します。

```javascript
msalInstance
    .handleRedirectPromise()
    .then((tokenResponse) => {
        if (!tokenResponse) {
            const accounts = msalInstance.getAllAccounts();
            if (accounts.length === 0) {
                // No user signed in
                msalInstance.loginRedirect();
            }
        } else {
            // Do something with the tokenResponse
        }
    })
    .catch((err) => {
        // Handle error
        console.error(err);
    });
```

**メモ：**`loginRedirect`ではないページから`acquireTokenRedirect`または`redirectUri`を呼び出す場合は、`handleRedirectPromise` ページとリダイレクトを開始したページの両方で`redirectUri`が呼び出され、待機されていることを確認する必要があります。 これは、 `redirectUri` ページが最初に `loginRedirect` 呼び出したページへのリダイレクトを開始し、そのページがトークン応答を処理するためです。

##### ラッパーライブラリ

ラッパー ライブラリ (React または Angular) のいずれかを使用している場合は、このエラーが発生する可能性がある追加の理由から、これらの特定のライブラリのエラー ドキュメントを参照してください。

- [msal-react エラー](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-react/docs/errors.md#interaction_in_progress)
- [msal-angular エラー](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/docs/v2-docs/errors.md#interaction_in_progress)

ラッパー ライブラリを使用していないが、アプリケーションが同時対話型要求をトリガーする可能性があることを懸念している場合は、トークン取得メソッドで対話を呼び出す前に、他の対話が進行中かどうかを確認する必要があります。 これを実現するには、 [MSAL Events API](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/events) を介して現在の MSAL 相互作用状態を出力するグローバル アプリケーション状態またはブロードキャスト サービスなどを実装します。

 ❌次の例では、`acquireTokenPopup` ブロック内のが、現時点で別の操作が行われているかどうかを確認しないため、このエラーがスローされます。

```javascript
async function myAcquireToken(request) {
    const msalInstance = getMsalInstance(); // get the msal application instance

    const tokenRequest = {
        account: msalInstance.getActiveAccount() || null;
        ...request
    };

    let tokenResponse;

    try {
        // attempt silent acquisition first
        tokenResponse = await msalInstance.acquireTokenSilent(tokenRequest);
    } catch (error) {
        if (error instanceof InteractionRequiredAuthError) {
            try {
                tokenResponse = await msalInstance.acquireTokenPopup(tokenRequest);
            } catch (err) {
                console.log(err);
                // handle other errors
            }
        }

        console.log(error);
        // handle other errors
    }

    return tokenResponse;
};

const request = {
    scopes: ["User.Read"]
};

myAcquireToken(request);
myAcquireToken(request);
```

✔️ 解決するには、他の対話型 API を呼び出す前に、対話状態が `None` されるのを待つ必要があります。

```javascript
async function myAcquireToken(request) {
    const msalInstance = getMsalInstance(); // get the msal application instance

    const tokenRequest = {
        account: msalInstance.getActiveAccount() || null;
        ...request
    };

    let tokenResponse;

    try {
        // attempt silent acquisition first
        tokenResponse = await msalInstance.acquireTokenSilent(tokenRequest);
    } catch (error) {
        if (error instanceof InteractionRequiredAuthError) {
            // check for any interactions
            if (myGlobalState.getInteractionStatus() !== InteractionStatus.None) {
                // throw a new error to be handled in the caller below
                throw new Error("interaction_in_progress");
            } else {
                // no interaction, invoke popup flow
                tokenResponse = await msalInstance.acquireTokenPopup(tokenRequest);
            }
        }

        console.log(error);
        // handle other errors
    }

    return tokenResponse;
};

async function myInteractionInProgressHandler() {
    /**
     * "myWaitFor" method polls the interaction status via getInteractionStatus() from
     * the application state and resolves when it's equal to "None".
     */
    await myWaitFor(() => myGlobalState.getInteractionStatus() === InteractionStatus.None);

    // wait is over, call myAcquireToken again to re-try acquireTokenSilent
    return (await myAcquireToken(tokenRequest));
};

const request = {
    scopes: ["User.Read"]
};

myAcquireToken(request).catch((e) => myInteractionInProgressHandler());
myAcquireToken(request).catch((e) => myInteractionInProgressHandler());
```

##### トラブルシューティングの手順

- [詳細ログを有効に](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/configuration.md#using-the-config-object) し、イベントの順序をトレースします。 `handleRedirectPromise`が呼び出され、`login`または `acquireToken` API が呼び出される前に返されることを確認します。

このエラーが発生する原因がわからない場合は、[issue を作成し](https://github.com/AzureAD/microsoft-authentication-library-for-js/issues/new/choose)、次の情報を共有する準備をしてください。

- 詳細ログ
- 問題の再現に使用できるサンプル アプリやコード スニペット
- ページを更新します。 エラーは消えませんか?
- 新しいタブでアプリケーションを開きます。エラーは消えませんか?

#### block\_iframe\_reload

**エラー メッセージ**: MSAL が認証応答を検出したため、iframe 内で要求がブロックされました。

このエラーは、`ssoSilent` または `acquireTokenSilent` を呼び出したときに、`redirectUri` として使用しているページが login または acquireToken 関数を呼び出そうとすると発生します。 これに対して推奨される軽減策は、サイレント API を呼び出すときに MSAL を実装しない空白のページに `redirectUri` を設定するためです。 また、非表示の iframe ではページをレンダリングする必要がないため、パフォーマンスを向上させるという利点もあります。

✔️ これは要求ごとに行うことができます。次に例を示します。

```javascript
msalInstance.acquireTokenSilent({
    scopes: ["User.Read"],
    redirectUri: "http://localhost:3000/blank.html",
});
```

この新しい `redirectUri` をアプリ登録に登録する必要があります。

この目的で専用の `redirectUri` を使用しない場合は、代わりに、サイレント API によって使用される非表示の iframe 内でレンダリングされるときに、 `redirectUri` が MSAL API を呼び出そうとしないようにする必要があります。

#### monitor\_window\_timeout

**エラー メッセージ**:

- タイムアウトのため、iframe でのトークンの取得に失敗しました。

このエラーは、`ssoSilent`、`acquireTokenSilent`、`acquireTokenPopup`、または `loginPopup` を呼び出したときに発生することがあり、その理由はいくつかあります。 最も一般的なものは次のとおりです。

1. `redirectUri`として使用するページは、ハッシュを削除または操作しています
2. `redirectUri`として使用するページは、自動的に別のページに移動します。
3. ID プロバイダーにより制限されています
4. ID プロバイダーが`redirectUri`にリダイレクトしませんでした。

**重要**: アプリケーションでルーター ライブラリ (React Router、Angular Router など) を使用している場合は、MSAL トークンの取得の進行中にハッシュまたは自動リダイレクトが削除されないことを確認してください。 可能であれば、 `redirectUri` ページがルーターをまったく呼び出さない場合に最適です。

##### redirectUri ページによって発生する問題

サイレント呼び出しを行うと、場合によっては iframe が開き、ID プロバイダーの承認ページに移動します。 ID プロバイダーがユーザーを承認すると、ハッシュ フラグメント内の承認コードまたはエラー情報を使用して iframe が `redirectUri` にリダイレクトされます。 最初に要求を行ったフレームまたはウィンドウで実行されている MSAL インスタンスは、この応答ハッシュを抽出して処理します。 `redirectUri` がこのハッシュを削除または操作している場合、または MSAL がこのハッシュを抽出する前に別のページに移動した場合、このタイムアウト エラーが発生します。

✔️ この問題を解決するには、 `redirectUri` として使用するページが、少なくともポップアップまたは iframe に読み込まれるときに、これらの処理を実行しないようにする必要があります。 これらの処理が発生しないように、サイレント フローとポップアップ フローの `redirectUri` として空白のページを使用することをお勧めします。

これは要求ごとに行うことができます。次に例を示します。

```javascript
msalInstance.acquireTokenSilent({
    scopes: ["User.Read"],
    redirectUri: "http://localhost:3000/blank.html",
});
```

この新しい `redirectUri` をアプリ登録に登録する必要があります。

**Angular と React に関する注意事項:**

- `@azure/msal-angular`を使用している場合は、`redirectUri` ページを`MsalGuard`で保護しないでください。
- `@azure/msal-react` を使用している場合、`redirectUri` ページでは `MsalAuthenticationComponent` をレンダリングせず、`useMsalAuthentication` フックも使用しないでください。

##### ID プロバイダーによって発生する問題

##### Throttling

このエラーがスローされる最も一般的な理由の 1 つは、アプリケーションがループでスタックしたり、短時間でトークン要求が多すぎたりしたことです。 この場合、ID プロバイダーは短時間、後続のリクエストを制限することがあり、その結果、`redirectUri` にリダイレクトされなくなり、最終的にこのエラーが発生します。

✔️ スロットリングに起因する問題を解決するには、次の 2 つの方法があります。

1. 再試行する前に、しばらくの間要求を停止してください。
2. `acquireTokenPopup`や`acquireTokenRedirect`などの対話型 API を呼び出します。

###### X-Frame-Options 拒否

ID プロバイダーがアプリケーションへのリダイレクトに失敗した場合も、このエラーが発生する可能性があります。 サイレント シナリオでは、このエラーに X-Frame-Options: Deny エラーが伴うことがあります。これは、ID プロバイダーがエラー メッセージを表示しようとしているか、またはユーザーの操作を必要としていることを示しています。

✔️ X-Frame-Options エラーには通常、URL が含まれており、この URL を新しいタブで開くと、何が起こっているかを識別するのに役立つ場合があります。 対話が必要な場合は、代わりに対話型 API を使用することを検討してください。 エラーが表示されている場合は、エラーに対処します。

一部の B2C フローでは、ユーザーの操作を必要とするため、このエラーが発生することが想定されます。 これらのフローは次のとおりです。

- パスワードのリセット
- プロファイルの編集
- サインアップ
- 構成方法に応じた一部のカスタム ポリシー

###### ネットワーク待機時間

ID プロバイダーが時間内にアプリケーションにリダイレクトしないもう 1 つの考えられる理由は、ネットワーク待機時間が増える可能性があります。

✔️ 既定のタイムアウトは約 10 秒であり、ほとんどの場合は十分ですが、ID プロバイダーがリダイレクトに時間がかかっている場合は、 `iframeHashTimeout`、 `windowHashTimeout` 、または `loadFrameTimeout` 構成パラメーターを使用して MSAL 構成でこのタイムアウトを増やすことができます。

```javascript
const msalConfig = {
    auth: {
        clientId: "your-client-id",
    },
    system: {
        windowHashTimeout: 9000, // Applies just to popup calls - In milliseconds
        iframeHashTimeout: 9000, // Applies just to silent calls - In milliseconds
        loadFrameTimeout: 9000, // Applies to both silent and popup calls - In milliseconds
    },
};
```

#### hash\_empty\_error

**エラー メッセージ**:

>
> ハッシュ値は空であるため、処理できません。 redirectUri でハッシュがクリアされていないことを確認してください。

このエラーは、redirectUri として使用するページがハッシュを削除している場合、または別のページに自動リダイレクトしているときに発生します。 これは最も一般的に、アプリケーションが別のルートに移動し、ハッシュをドロップするルーターを実装する場合に発生します。

このエラーを解決するには、ルーターの対象ではない専用の redirectUri ページを使用することをお勧めします。 サイレント呼び出しとポップアップ呼び出しの場合は、空白のページを使用することをお勧めします。 これが不可能な場合は、MSAL トークンの取得の進行中にルーターが移動しないことを確認してください。 これを行うには、アプリケーションがサイレント呼び出しでは iframe 内に、ポップアップ呼び出しではポップアップ内に読み込まれているかどうかを検出するか、リダイレクト呼び出しでは `handleRedirectPromise` を待つことで実行できます。

#### ハッシュに既知のプロパティが含まれていません

**エラー メッセージ**:

>
> ハッシュに既知の固有値が含まれていません。 redirectUri でハッシュが変更されていないことを確認してください。

上記の hash_empty_error については、説明を参照してください。 このエラーの根本原因は似ていますが、ハッシュが削除されるのではなく変更されています。

#### ネイティブ プラットフォームからトークンを取得できません

**エラー メッセージ**:

- ネイティブ プラットフォームからトークンを取得できません。

このエラーは、`acquireTokenByCode`ではなく`nativeAccountId`を使用して `code` API を呼び出し、ネイティブ ブローカーからトークンを取得しない環境でアプリが実行されている場合にスローされます。 前提条件の一覧については、 [デバイス バインド トークン](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/device-bound-tokens.md)に関するドキュメントを参照してください。

#### ネイティブ接続が確立されていません

**エラー メッセージ**:

- ネイティブ プラットフォームへの接続が確立されていません。 互換性のあるブラウザー拡張機能をインストールし、initialize() を実行してください。

このエラーは、ユーザーがネイティブブローカーでサインインしているものの、ネイティブブローカーへの接続が現在確立されていない場合に発生します。 これが発生する理由としては次のようなことが考えられます。

- Windows アカウント拡張機能がアンインストールまたは無効になりました
- `initialize`API が呼び出されていないか、別の MSAL API を呼び出す前に待機されていません

#### 未初期化のパブリック クライアント アプリケーション

**エラー メッセージ**:

- 他の MSAL API を呼び出す前に、initialize 関数を呼び出して待機する必要があります。

このエラーは、`login` API が呼び出される前に、`acquireToken`、`handleRedirectPromise`、または`initialize` API が呼び出されたときにスローされます。 トークンの取得を試みる前に、 `initialize` API を呼び出して待機する必要があります。

 ❌次の例では、初期化が完了する前に `handleRedirectPromise` が呼び出されるため、このエラーがスローされます。

```javascript
const msalInstance = new PublicClientApplication({
    auth: {
        clientId: "your-client-id",
    },
    system: {
        allowNativeBroker: true,
    },
});

await msalInstance.handleRedirectPromise(); // This will throw
msalInstance.acquireTokenSilent(); // This will also throw
```

✔️ 解決するには、他の MSAL API を呼び出す前に、 `initialize` が解決されるまで待つ必要があります。

```javascript
const msalInstance = new PublicClientApplication({
    auth: {
        clientId: "your-client-id",
    },
    system: {
        allowNativeBroker: true,
    },
});

await msalInstance.initialize();
await msalInstance.handleRedirectPromise(); // This will no longer throw this error since initialize completed before this was invoked
msalInstance.acquireTokenSilent(); // This will also no longer throw this error
```

### Other

msal でスローされないエラー (サーバー エラーなど)

#### [url] へのアクセスは、CORS ポリシーによってブロックされました

このエラーは、MSAL.js v2.x で発生し、**Azure portal**での**アプリの登録**中に不適切な構成が原因で発生します。 特に、App Registration の **Authentication** ブレードで、`redirectUri` が種類: `Single-page application` として登録されていることを確認してください。 正常に完了すると、次の緑色のチェックマークが表示されます。

>
> リダイレクト URI は、PKCE を使用した承認コード フローの対象となります。

[Image: 画像]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/events"} -->
## MSAL ブラウザーのイベント - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/events
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: MSAL Browser イベント API を使用して認証イベントを処理し、アプリケーション UI を更新する方法について説明します

バージョン 2.4 以降の Msal-Browser (`@azure/msal-browser`) では、コア ライブラリとラッパー ライブラリのユーザーが使用できるイベント API が提供されるようになりました。 これらのイベントは認証と MSAL の処理に関連しており、アプリケーションで UI の更新やエラー メッセージの表示などを行うために使用できます。

### イベントの外観

```javascript
export type EventMessage = {
    eventType: EventType;
    interactionType: InteractionType | null;
    payload: EventPayload;
    error: EventError;
    timestamp: number;
};
```

`EventMessage`のペイロードとエラーは次のように定義されます。

```javascript
export type EventPayload = PopupRequest | RedirectRequest | SilentRequest | SsoSilentRequest | EndSessionRequest | AuthenticationResult | PopupEvent | null;

export type EventError = AuthError | Error | null;
```

### msal-browser でのイベントの生成方法

Msal-browser には、保護された関数 `emitEvent`があり、主要な API でイベントを出力します。 現在出力されているイベントの一覧については、次の表を参照してください。

msal-browser がペイロードまたはエラーを含むイベントを生成する方法の例を次に示します。

```javascript
this.emitEvent(EventType.LOGIN_SUCCESS, InteractionType.Redirect, result);

this.emitEvent(EventType.LOGIN_FAILURE, InteractionType.Redirect, null, e);
```

### イベント API の使用方法

Msal-browser は、コールバック関数を受け取る `addEventCallback` 関数をエクスポートし、出力されたイベントを処理するために使用できます。

アプリケーションで生成されたイベントを使用する方法の例を次に示します。

```javascript
const callbackId = msalInstance.addEventCallback((message: EventMessage) => {
    // Update UI or interact with EventMessage here
    if (message.eventType === EventType.LOGIN_SUCCESS) {
        console.log(message.payload);
     }
});
```

イベント コールバックを追加すると、ID が返されます。この ID は、msal-browser によってエクスポートされた `removeEventCallback` 関数を使用して、必要に応じてコールバックを削除するために使用できます。

```javascript
msalInstance.removeEventCallback(callbackId);
```

#### エラーの処理

`EventError`の定義方法により、イベントで生成されたエラーを処理するには、出力されたエラーの特定のプロパティにアクセスする前に、エラーが正しい型であることを検証する必要があります。 エラーは、 `AuthError` にキャストすることも、 `AuthError`のインスタンスであることを確認することもできます。

出力されたイベントを使用してエラーをキャストする例を次に示します。

```javascript
const callbackId = msalInstance.addEventCallback((message: EventMessage) => {
    // Update UI or interact with EventMessage here
    if (message.eventType === EventType.LOGIN_FAILURE) {
        if (message.error instanceof AuthError) {
            // Do something with the error
        }
     }
});
```

#### イベントからの対話状態の取得

[getInteractionStatusFromEvent](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/eventmessageutils) API を使用して、イベントから現在の対話状態を取得できます。

進行中の対話がない場合にメッセージを表示する例を次に示します。

```javascript
const callbackId = msalInstance.addEventCallback((message: EventMessage) => {
    const status = EventMessageUtils.getInteractionStatusFromEvent(message);

    // Update UI or interact with EventMessage here
    if (status === InteractionStatus.None) {
        console.log(message.payload);
    }
});
```

### タブとウィンドウ間でログに記録された状態を同期する

ユーザーがアプリにログインまたはログアウトするとき、または別のタブまたはウィンドウでアクティブなアカウントを変更するときに UI を更新する場合は、 `LOGIN_SUCCESS`、 `LOGOUT_SUCCESS`、および `ACTIVE_ACCOUNT_CHANGED` イベントをサブスクライブできます。

- アカウントの追加と削除の場合、ペイロードは追加または削除された `AccountInfo` オブジェクトになります。
- アクティブなアカウントの更新の場合、ペイロードはありません

```javascript
msalInstance.addEventCallback((message: EventMessage) => {
    if (message.eventType === EventType.LOGIN_SUCCESS) {
        // Update UI with new account
    } else if (message.eventType === EventType.LOGOUT_SUCCESS) {
        // Update UI with account logged out
    } else if (message.eventType === EventType.ACTIVE_ACCOUNT_CHANGED) {
        const accountInfo = msalInstance.getActiveAccount();
        // Update UI with new active account info
    }
});
```

### イベントの表

これらは、msal-browser によって現在生成されているイベントです。

| イベントの種類 | 説明 | 相互作用の種類 | ペイロード | エラー |
| --- | --- | --- | --- | --- |
| `LOGIN_START` | LoginPopup または loginRedirect が呼び出される | `Popup` または `Redirect` | [PopupRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#popuprequest) または [RedirectRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#redirectrequest) |  |
| `LOGIN_SUCCESS` | 正常にログインしました | `Popup` または `Redirect` | [AccountInfo](https://azuread.github.io/microsoft-authentication-library-for-js/ref/types/_azure_msal_common.AccountInfo.html) |  |
| `LOGIN_FAILURE` | ログイン時のエラー | `Popup` または `Redirect` |  | [AuthError](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/autherror) またはエラー |
| `ACQUIRE_TOKEN_START` | AcquireTokenPopup または acquireTokenRedirect または acquireTokenSilent が呼び出される | `Popup` または `Redirect` または `Silent` | [PopupRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#popuprequest) または [RedirectRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#redirectrequest) または [SilentRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#silentrequest) |  |
| `ACQUIRE_TOKEN_SUCCESS` | キャッシュまたはネットワークからトークンを正常に取得しました | `Popup` または `Redirect` または `Silent` | [AuthenticationResult](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_common.html#authenticationresult) |  |
| `ACQUIRE_TOKEN_FAILURE` | トークンを取得するときのエラー | `Popup` または `Redirect` または `Silent` |  | [AuthError](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/autherror) またはエラー |
| `ACQUIRE_TOKEN_NETWORK_START` | ネットワークからのトークンの取得の開始 | `Silent` |  |  |
| `SSO_SILENT_START` | SsoSilent API の呼び出し | `Silent` | [SsoSilentRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#ssosilentrequest) |  |
| `SSO_SILENT_SUCCESS` | SsoSilent succeeded | `Silent` | [AuthenticationResult](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_common.html#authenticationresult) |  |
| `SSO_SILENT_FAILURE` | SsoSilent failed | `Silent` |  | [AuthError](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/autherror) またはエラー |
| `HANDLE_REDIRECT_START` | HandleRedirectPromise の呼び出し | `Redirect` |  |  |
| `HANDLE_REDIRECT_END` | HandleRedirectPromise が完了しました | `Redirect` |  |  |
| `LOGOUT_START` | 呼び出されたログアウト | `Redirect` または `Popup` | [EndSessionRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#endsessionrequest) または [EndSessionPopupRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#endsessionpopuprequest) |  |
| `LOGOUT_END` | ログアウトが完了しました | `Redirect` または `Popup` |  |  |
| `LOGOUT_SUCCESS` | ログアウトの成功 | `Redirect` または `Popup` | [EndSessionRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#endsessionrequest) または [EndSessionPopupRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#endsessionpopuprequest) |  |
| `LOGOUT_FAILURE` | ログアウトに失敗しました | `Redirect` または `Popup` |  | [AuthError](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/autherror) またはエラー |
| `ACTIVE_ACCOUNT_CHANGED` | 別のタブまたはウィンドウで変更されたアクティブなアカウント フィルター | N/a | N/a | N/a |
| `INITIALIZE_START` | 呼び出された初期化関数 | N/a | N/a | N/a |
| `INITIALIZE_END` | 関数の初期化が完了しました | N/a | N/a | N/a |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/handle-errors-and-exceptions"} -->
## MSAL.js におけるエラーと例外の処理 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/handle-errors-and-exceptions
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: MSAL.js アプリケーションでエラーと例外、条件付きアクセス要求チャレンジ、再試行を処理する方法について説明します。

この記事では、さまざまな種類のエラーの概要と、一般的なサインイン エラーを処理するための推奨事項について説明します。

### MSAL エラー処理の基本

Microsoft Authentication Library (MSAL) の例外は、エンド ユーザーに表示されるのではなく、アプリ開発者がトラブルシューティングを行うために使用されます。 例外メッセージはローカライズされません。

例外とエラーを処理する場合は、例外の種類自体とエラー コードを使用して例外を区別できます。 エラー コードの一覧については、[認証と承認のエラー コードMicrosoft Entra](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes)参照してください。

サインイン エクスペリエンス中に、同意、条件付きアクセス (MFA、デバイス管理、場所ベースの制限)、トークンの発行と利用、およびユーザー プロパティに関するエラーが発生する場合があります。

次のセクションでは、アプリのエラー処理の詳細について説明します。

### MSAL.js でのエラー処理

MSAL.js は、さまざまな種類の一般的なエラーを抽象化して分類するエラー オブジェクトを提供します。 また、エラー メッセージなど、エラーの特定の詳細にアクセスして適切に処理するためのインターフェイスも提供します。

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

エラー クラスを拡張すると、次のプロパティにアクセスできます。

- `AuthError.message`: `errorMessage`と同じです。
- `AuthError.stack`: スローされたエラーのスタック トレースです。

#### エラーの種類

次のエラーの種類を使用できます。

- `AuthError`: MSAL.js ライブラリの基本エラー クラス。予期しないエラーにも使用されます。
- `ClientAuthError`: クライアント認証に関する問題を示すエラー クラス。 ライブラリから発生するほとんどのエラーは ClientAuthErrors です。 これらのエラーは、ログインが既に進行中の場合のログイン メソッドの呼び出し、ユーザーによるログインの取り消しなどが原因です。
- `ClientConfigurationError`:特定のユーザー構成パラメーターが正しくないか見つからないときに、要求が行われる前にスローされる、`ClientAuthError` を拡張するエラー クラス。
- `ServerError`: Error クラスは、認証サーバーによって送信されたエラー文字列を表します。 これらのエラーは、無効な要求形式またはパラメーター、またはサーバーがユーザーの認証または承認を妨げるその他のエラーである可能性があります。
- `InteractionRequiredAuthError`: Error クラスは、対話型呼び出しを必要とするサーバー エラーを表すために `ServerError` を拡張します。 このエラーは、ユーザーが認証/承認のために資格情報または同意を提供するためにサーバーと対話する必要がある場合に、 `acquireTokenSilent` によってスローされます。 エラー コードには、 `"interaction_required"`、 `"login_required"`、および `"consent_required"`が含まれます。

リダイレクト方法 (`loginRedirect`、 `acquireTokenRedirect`) を使用した認証フローでのエラー処理の場合は、次のように、 `handleRedirectPromise()` メソッドを使用してリダイレクト後に成功または失敗して呼び出されるリダイレクトの約束を処理する必要があります。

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

ポップアップ エクスペリエンス (`loginPopup`、 `acquireTokenPopup`) のメソッドは promise を返すので、promise パターン (`.then` と `.catch`) を使用して、次のように処理できます。

```javascript
myMSALObj.acquireTokenPopup(request).then(
    function (response) {
        // success response
    }).catch(function (error) {
        console.log(error);
    });
```

#### 対話を必要とするエラー

`acquireTokenSilent`などのトークンを取得する非対話型メソッドを使用しようとするとエラーが返されますが、MSAL では警告なしでは実行できませんでした。

次のような原因が考えられます。

- サインインする必要がある
- 同意する必要がある
- 多要素認証エクスペリエンスを使用する必要があります。

修復では、 `acquireTokenPopup` や `acquireTokenRedirect`などの対話型メソッドを呼び出します。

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

### 条件付きアクセスと要求の課題

トークンをサイレントで取得すると、アクセスしようとしている API で MFA ポリシーなどの [条件付きアクセス要求チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-conditional-access-dev-guide) が必要な場合、アプリケーションでエラーが発生する可能性があります。

このエラーを処理するパターンは、MSAL を使用して対話形式でトークンを取得することです。 これにより、ユーザーにプロンプトが表示され、必要な条件付きアクセス ポリシーを満たす機会が提供されます。

場合によっては、条件付きアクセスが必要な API を呼び出す際に、API から返されるエラー内でクレーム チャレンジを受け取ることがあります。 たとえば、条件付きアクセス ポリシーでマネージド デバイス (Intune) を使用する場合、エラーは [AADSTS53000 のようになります。このリソースや同様のリソースにアクセスするには、デバイスを管理する必要があります](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes) 。 この場合、取得トークン呼び出しで要求を渡して、ユーザーが適切なポリシーを満たすように求めることができます。

MSAL.jsを使用して ( `acquireTokenSilent` を使用して) トークンをサイレントに取得すると、アクセスしようとしている API で MFA ポリシーなどの [条件付きアクセス要求チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-conditional-access-dev-guide) が必要な場合、アプリケーションでエラーが発生する可能性があります。

このエラーを処理するパターンは、次の例のように、 `acquireTokenPopup` や `acquireTokenRedirect` などの MSAL.js でトークンを取得するための対話型呼び出しを行います。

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

トークンを対話形式で取得すると、ユーザーにプロンプトが表示され、必要な条件付きアクセス ポリシーを満たす機会が与えられます。

条件付きアクセスを必要とする API を呼び出すと、API からエラーの要求チャレンジを受け取ることができます。 この場合、エラーで返された要求を`claims`の  パラメーターに渡して、適切なポリシーを満たすことができます。

詳細については、 [アプリケーションで継続的アクセス評価が有効な API を使用する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-resilience-continuous-access-evaluation) を参照してください。

#### 他のフレームワークの使用

ID プラットフォームで登録されたシングル ページ アプリケーション (SPA) に Tauri などのツールキットを使用することは、実稼働アプリでは認識されません。 SPA では、運用アプリの `https` で始まる URL と、ローカル開発用の `http://localhost` のみがサポートされます。 `tauri://localhost`などのプレフィックスは、ブラウザー アプリには使用できません。 この形式は、ブラウザー アプリとは異なり機密コンポーネントがあるため、モバイル アプリまたは Web アプリでのみサポートできます。

### エラーと例外の後の再試行

MSAL を呼び出すときに、独自の再試行ポリシーを実装する必要があります。 MSAL では、Microsoft Entra サービスへの HTTP 呼び出しが行われ、エラーが発生することがあります。 たとえば、ネットワークがダウンしたり、サーバーが過負荷になったりする可能性があります。

#### HTTP 429

サービス トークン サーバー (STS) が多すぎる要求でオーバーロードされると、HTTP エラー 429 が返され、Retry-After 応答フィールドで再試行できるまでの時間に関するヒントが返されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/iframe-usage"} -->
## iframed アプリでの MSAL の使用 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/iframe-usage
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: iframed アプリで MSAL を使用する方法について説明します

既定では、MSAL は、アプリが iframe 内にレンダリングされるときに**、Microsoft Entra ID**認証エンドポイントへのフルフレーム リダイレクトを防止します。つまり、IdP とのユーザー操作に[リダイレクト API を](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/initialization#redirect-apis)使用することはできません。

- **この**制限は、Microsoft Entra IDは**、クリックジャッキング攻撃**を防ぐための手段である**エラー**をスローすることによって、ユーザーの操作 (`X-FRAME OPTIONS SET TO DENY`、[同意](https://html.spec.whatwg.org/multipage/browsing-the-web.html#the-x-frame-options-header)、[ログアウト](https://owasp.org/www-community/attacks/Clickjacking)など) を必要とするプロンプトを iframe に表示することを拒否するためです。
- 代わりに、ユーザー操作が必要な場合は MSAL の [ポップアップ API](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/initialization#popup-apis) に依存し、ユーザー操作を回避できる場合はサイレント API (`ssoSilent()`、 `acquireTokenSilent()`) に依存する必要があります。
- 同様に、[サインアウトには logoutPopup()](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/logout#logoutpopup) API を使用する必要があります (:warning: アプリで v2.13 より前のバージョンの`msal-browser`を使用している場合は、`logout()` API をアップグレードして置き換えてください。Microsoft Entra IDへのフル フレーム リダイレクトが試行されるためです)。
- [ポップアップ API を](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/initialization#popup-apis)使用する場合は、親アプリによって課される[サンドボックス制限を](https://html.spec.whatwg.org/multipage/origin.html#sandboxing)考慮する必要があります。 特に、親アプリは、iframe がサンドボックス化されるときに `allow-popups` フラグを設定する必要があります。

**Azure AD B2C** には、iframe でカスタム ログイン UI をレンダリングできる[埋め込みサインイン エクスペリエンス](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/embedded-login)が用意されています。 MSAL では既定で iframe でのリダイレクトが禁止されるため、この機能を利用するには [allowRedirectInIframe](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/configuration#system-config-options) 構成オプションを **true** に設定する必要があります。 上記の制限により、**Microsoft Entra ID**上のアプリでこのオプションを有効にすることはお勧めしません。

### ブラウザーの制限

iframe 内のMicrosoft Entraセッション Cookie は[サード パーティの Cookie](https://developer.mozilla.org/docs/Web/HTTP/Cookies#third-party_cookies) と見なされるため、特定のブラウザー (**シークレット モードの** **Safari** や *Chrome* など) は、既定でこれらの Cookie をブロックまたはクリアします。 IdP のセッション Cookie にアクセスできないため、iframed アプリの **シングル サインオン** エクスペリエンスに影響します (「 シングル サインオン」を参照)。

さらに、 **Chrome** でサード パーティの Cookie が無効になっている場合、iframed MSAL アプリはローカルまたはセッション ストレージにアクセスできません。 この場合、MSAL はメモリ内ストレージにフォールバックします。

### 単一サインイン

**親アプリから iframe に埋め込まれたアプリに [アカウント ヒント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/login-user#silent-login-with-ssosilent) を渡すと、**[同一オリジン](https://developer.mozilla.org/docs/Web/Security/Same-origin_policy)**および**[クロスオリジン](https://developer.mozilla.org/docs/Web/Security/Same-origin_policy#cross-origin_script_api_access)の iframe に埋め込まれたアプリと親アプリの間で、[シングル サインオン](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-sso)を実現できます。

#### 同一オリジンのアプリ

同じ配信元の Iframed アプリと親アプリは、同じ MSAL.js キャッシュ インスタンスにアクセスでき、両方のアプリがキャッシュに [ローカル ストレージ](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/caching#cache-storage) を使用するように MSAL を構成している場合、プロンプトなしでサインインできます。 詳細については、「[MSAL.jsでのシングル サインオン」](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-sso)を参照してください。

#### クロスオリジンを使用するアプリ

クロスオリジンの Iframed アプリと親アプリでは、 [ssoSilent()](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/login-user#silent-login-with-ssosilent) API を使用してシングル サインオンを実現できます。 これを行うには、親アプリが **アカウント**、 **loginHint** (ユーザー名) または **セッション ID** (sid) を iframed アプリに渡す必要があります。

アプリは、上記のパラメーターなしで `ssoSilent` の使用を試みることができます。 ただし、ユーザーのセッションに関する情報を提供せずにを使用する場合は、`ssoSilent`があることに注意してください。

iframed アプリと親アプリの間のクロスオリジン通信には、いくつかの選択肢を検討できます。

- 親アプリで iframe のソースにクエリ文字列を追加し、後で子で取得できます。

```javascript
// Create the main myMSALObj instance
// configuration parameters are located at authConfig.js
const myMSALObj = new msal.PublicClientApplication({
    auth: {
        clientId: "ENTER_CLIENT_ID",
        authority: "https://login.microsoftonline.com/ENTER_TENANT_ID",
        redirectUri: "/redirect", // set to a blank page for handling auth code response via popups
    },
    cache: {
        cacheLocation: "localStorage", // set your cache location to local storage
    },
});

window.onload = () => {
    
    const urlParams = new URLSearchParams(window.location.search);
    const sid = urlParams.get("sid");

    // attempt SSO
    myMSALObj.ssoSilent({
        sid: sid
    }).then((response) => {
        // do something with response
    }).catch(error => {
        // handle errors
    });
}
```

- 親アプリで [postMessage()](https://html.spec.whatwg.org/multipage/web-messaging.html#dom-window-postmessage-options-dev) API を使用し、子アプリのメッセージ イベントをリッスンできます。

```javascript
// Create the main myMSALObj instance
// configuration parameters are located at authConfig.js
const myMSALObj = new msal.PublicClientApplication({
    auth: {
        clientId: "ENTER_CLIENT_ID",
        authority: "https://login.microsoftonline.com/ENTER_TENANT_ID",
        redirectUri: "/redirect", // set to a blank page for handling auth code response via popups
    },
    cache: {
        cacheLocation: "localStorage", // set your cache location to local storage
    },
});

const parentDomain = "http://localhost:3001";

window.addEventListener("message", (event) => {
    // check the origin of the data
    if (event.origin === parentDomain) {
        const sid = event.data;

        // attempt SSO
        myMSALObj.ssoSilent({
            sid: sid
        }).then((response) => {
            // do something with response
        }).catch(error => {
            // handle errors
        });
    }
});
```

### エラー処理

`ssoSilent()`が失敗した場合は、エラーをキャッチして処理する必要があります。 具体的には次のとおりです。

- [InteractionRequiredError](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/interactionrequiredautherror): 同意が必要な場合、ユーザーが MFA などを実行する必要がある場合にスローされます。このエラーは、多くの場合、対話型 API を開始するだけで処理できます。
- [BrowserAuthError](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/browserautherror): *アカウント ヒント* が指定されていない場合や無効な場合、ポップアップがブロックされている場合などにスローされます。`errorCode` を確認し、これらに適切に対処する必要があります。

```javascript
    myMSALObj.ssoSilent({
        sid: sid
    }).then((response) => {
            // do something with response
        }).catch(error => {
            if (error instanceof msal.InteractionRequiredAuthError) {
                myMSALObj.loginPopup()
                    .then((response) => {
                        // do something with response
                    });
            } else if (error instanceof msal.BrowserAuthError) {
                if (error.errorCode === "silent_sso_error") {
                    // e.g. username is null
                }
                if (error.errorCode === "popup_window_error") {
                    // e.g. popups are blocked
                }
            } else {
                console.log(error);
            }
        });
```

### ユーザー操作

ユーザーの操作を必要とする IdP との通信を最小限に抑える場合、または何らかの理由でポップアップに問題がある場合は、いくつかのオプションを検討できます。

- [管理者の同意を付与します](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-admin-consent)。 これにより、ユーザーが初めてサインインするときに、アプリで必要なアクセス許可に対する同意プロンプトが表示されなくなります。
- [クライアント アプリを事前に承認](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest#preauthorizedapplications-attribute)します。 これにより、クライアント アプリによって呼び出されたときに、Web API に必要なアクセス許可に対する同意プロンプトが表示されなくなります。

### シングル サインアウト

[MSAL.js をフロント チャネル ログアウト URI](https://openid.net/specs/openid-connect-backchannel-1_0.html) と共に使用して、iframed アプリと親アプリの間*でシングル サインアウト*効果を実現できます。 たとえば、ユーザーが親アプリからログアウトするときに、ユーザーが iframed アプリから自動的にログアウトするようにする場合は、iframed アプリのフロント チャネル ログアウトを有効にする必要があります。 これを行うには、「 [フロント チャネル ログアウト URI を構成する方法](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/logout#front-channel-logout)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/initialization"} -->
## MSAL ブラウザーの初期化 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/initialization
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: PublicClientApplication と構成オプションを使用して JavaScript アプリケーションで MSAL.js を初期化する方法について説明します

MSAL Browser を初期化する前に、まず[アプリケーションをMicrosoft Entra 管理センターに登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)して、アプリケーション (クライアント) ID を取得します。

### CreatePCA パターン

MSAL.js は、アプリの`CreatePCA`の種類を選択できる`PublicClientApplication` パターンを提供します。 現在のオプションには、 `Standard` 構成と `Nestable` 構成が含まれます。 今後、より多くの構成が導入される予定です。

#### 標準構成

シングルページ アプリケーションで MSAL.js を使用している場合は、msal-browser をインポートして、`IPublicClientApplication`を含む`createStandardPublicClientApplication` インスタンスを作成します。 この関数は、標準構成で `PublicClientApplication` インスタンスを作成します。

```javascript
import * as msal from "@azure/msal-browser";

const pca = msal.createStandardPublicClientApplication({
    auth: {
        clientId: "ENTER_CLIENT_ID",
        authority: "https://login.microsoftonline.com/ENTER_TENANT_ID",
    },
});
```

#### ネストされたアプリ構成

アプリがハブ SDK (MetaOS フレームワークで実行されている SPA またはデスクトップ アプリケーション) にその認証を委任する iframed 入れ子になったアプリの場合は、msal-browser をインポートして、`IPublicClientApplication`を使用して`createNestablePublicClientApplication` インスタンスを作成します。 この関数は、NAA 構成を使用して `PublicClientApplication` インスタンスを作成します。

```javascript
import * as msal from "@azure/msal-browser";

const nestablePca = msal.createNestablePublicClientApplication({
    auth: {
        clientId: "ENTER_CLIENT_ID",
        authority: "https://login.microsoftonline.com/ENTER_TENANT_ID",
    },
});
```

Important

入れ子になったアプリ認証をオプトインする前に、次のガイダンスを確認してください。

- `createNestablePublicClientApplication` 入れ子になったアプリ ブリッジが使用できない場合、または入れ子になったアプリ認証をサポートするようにハブが構成されていない場合は、 `createStandardPublicClientApplication` にフォールバックします。
- アプリケーションを入れ子になったアプリにする必要がない場合は、代わりに `createStandardPublicClientApplication` を使用する必要があります。
- NAA アプリでは、特定のアカウント参照 API はサポートされていません。 詳細については、「 [アクティブなアカウント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/accounts#active-account-apis)」を参照してください。

### PublicClientApplication オブジェクトの初期化

MSAL.jsを使用するには、 `PublicClientApplication` オブジェクトをインスタンス化する必要があります。 アプリケーションの `client id` (`appId`) を指定する必要があります。

#### オプション 1

`PublicClientApplication` オブジェクトをインスタンス化し、後で初期化します。 `initialize`関数は非同期であり、他の MSAL.js API を呼び出す前に解決する必要があります。

```javascript
import { PublicClientApplication } from "@azure/msal-browser";

const msalConfig = {
    auth: {
        clientId: 'your_client_id'
    }
};

const msalInstance = new PublicClientApplication(msalConfig);
await msalInstance.initialize();
```

#### 方法 2

初期化された`createPublicClientApplication` オブジェクトを返す`PublicClientApplication`静的メソッドを呼び出します。 この関数は非同期であることに注意してください。

```javascript
import { PublicClientApplication } from "@azure/msal-browser";

const msalConfig = {
    auth: {
        clientId: 'your_client_id'
    }
};

const msalInstance = await PublicClientApplication.createPublicClientApplication(msalConfig);
```

### (省略可能)権限の構成

既定では、MSAL は `common` テナントで構成されます。これは、(B2C ではなく) 個人アカウントを許可するマルチテナント アプリケーションおよびアプリケーションに使用されます。

```javascript
const msalConfig = {
    auth: {
        clientId: 'your_client_id',
        authority: 'https://login.microsoftonline.com/common/'
    }
};
```

アプリケーションの対象が単一テナントである場合は、以下のようにテナント ID を含む authority を指定する必要があります。

```javascript
const msalConfig = {
    auth: {
        clientId: 'your_client_id',
        authority: 'https://login.microsoftonline.com/{your_tenant_id}'
    }
};
```

アプリケーションで `"https://login.live.com"` や IdentityServer などの OIDC 準拠の別の機関を使用している場合は、 `knownAuthorities` フィールドに指定し、 `protocolMode` を `"OIDC"` に設定する必要があります。

```javascript
const msalConfig = {
    auth: {
        clientId: 'your_client_id',
        authority: 'https://login.live.com',
        knownAuthorities: ["login.live.com"],
    },
    system: {
        protocolMode: "OIDC",
    }
};
```

Note

`protocolMode`構成オプションは、Microsoft Entra ID固有の変更を有効にするかどうかを MSAL に指示し、次の動作を変更します。

- 認証局メタデータ（`v2.4.0`以降）:
    - `OIDC`に設定すると、権限メタデータをフェッチするときに、ライブラリは権限パスに`/v2.0/`を含めません。
    - `AAD` (既定値) に設定すると、権限メタデータをフェッチするときに、ライブラリは権限パスに`/v2.0/`を含めます。

### （任意）リダイレクト URI を設定する

既定では、MSAL は、リダイレクト URI を実行中の現在のページに設定するように構成されています。 MSAL を実行しているページとは異なるページで承認コードを受け取る場合は、構成でこれを設定できます。

```javascript
const msalConfig = {
    auth: {
        clientId: 'your_client_id',
        authority: 'https://login.microsoftonline.com/{your_tenant_id}',
        redirectUri: 'https://contoso.com'
    }
};
```

使用するリダイレクト URI は、ポータルの登録で構成する必要があります。 [ログイン](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/login-user) API [と要求 API を](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/acquire-token)使用して、要求ごとのリダイレクト URI を設定することもできます。

### (省略可能)追加の構成

MSAL には、ここで確認できる追加の構成オプション [があります](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/configuration)。

### 0 個以上の利用可能なアカウントでのアプリ起動の処理

次のフロー図は、1 つのアカウント (または複数のアカウント) が SSO に使用できる場合に、不要な認証プロンプトを回避するのに役立ちます。

[Image: ブート フローのMSAL.js 図]

### 相互作用の種類の選択

ブラウザーでは、アプリケーションからユーザーにログイン画面を表示する方法が 2 つあります。

- 現在のページからポップアップ ウィンドウを表示する
- ブラウザー ウィンドウをログイン サーバーにリダイレクトする

#### ポップアップ API群

- `loginPopup`
- `acquireTokenPopup`

ポップアップ API では、ポップアップ内の認証フローが終了して指定されたリダイレクト URI に戻ったときに解決する ES6 Promise を使用するか、コードに問題がある場合やポップアップがブロックされた場合は拒否します。

##### RedirectUri に関する考慮事項

ポップアップ API を使用する場合、 `redirectUri` は MSAL リダイレクト ブリッジを実装する専用ページを指す必要があります。 このページでは、認証応答を処理し、メイン アプリケーションに通信します。

リダイレクト ページの設定に関する詳細なガイダンスについては、「 [RedirectUri の考慮事項](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/login-user#redirecturi-considerations)」を参照してください。

```javascript
msalInstance.loginPopup({
    redirectUri: "http://localhost:3000/redirect",
});
```

#### リダイレクト API

- `loginRedirect`
- `acquireTokenRedirect`

注: `msal-angular` または `msal-react`を使用している場合、リダイレクトは異なる方法で処理されます。詳細については、 [`msal-angular` リダイレクトドキュメント](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/docs/redirects.md) と [`msal-react` FAQ](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-react/FAQ.md#how-do-i-handle-the-redirect-flow-in-a-react-app) が表示されます。

リダイレクト API は、基本的な情報をキャッシュした後にブラウザー ウィンドウをリダイレクトする非同期 (つまり、promise を返す) `void` 関数です。 リダイレクト API を使用する場合は、API を **正しく処理するために `handleRedirectPromise()` を呼び出す必要があることに**注意してください。 次の関数を使用して、このトークン交換が完了したときにアクションを実行できます。

```javascript
msalInstance.handleRedirectPromise().then((tokenResponse) => {
    // Check if the tokenResponse is null
    // If the tokenResponse !== null, then you are coming back from a successful authentication redirect.
    // If the tokenResponse === null, you are not coming back from an auth redirect.
}).catch((error) => {
    // handle error, either in the library or coming back from the server
});
```

これにより、ページの再読み込み時にトークンを取得することもできます。 使用方法の詳細については、 [onPageLoad サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples/VanillaJSTestApp2.0/app/onPageLoad/) を参照してください。

1 つのアプリケーションで両方の対話の種類を使用することはお勧めしません。

Note

`handleRedirectPromise` 必要に応じて、処理するハッシュ値を受け入れます。既定値は `window.location.hash` の現在の値です。 このパラメーターは、 `window.location.hash` の現在の値に、処理する必要があるリダイレクト応答が含まれていないシナリオでのみ指定する必要があります。 **ほぼすべてのシナリオで、アプリケーションでこのパラメーターを明示的に指定する必要はありません。**
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/known-issues-ie-edge-browsers"} -->
## Internet Explorerに関する問題Microsoft Edge (MSAL.js) - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/known-issues-ie-edge-browsers
- Service: msal / msal-js
- Article date: 2020-05-18
- Summary: Internet ExplorerブラウザーとMicrosoft EdgeブラウザーでJavaScript 用 Microsoft Authentication Library (MSAL.js) を使用する場合の問題を把握する方法について説明します。

### セキュリティ ゾーンによる問題

IE とMicrosoft Edgeでの認証に関する複数の問題の報告がありました (*Microsoft Edge ブラウザーバージョンが 40.15063.0.0 に*更新された以降)。 これらは追跡中であり、Microsoft Edge チームに通知しています。 Microsoft Edgeは解決策で動作しますが、頻繁に発生する問題と、実装可能な回避策について説明します。

#### 原因

これらの問題のほとんどの原因は次のとおりです。 セッション ストレージとローカル ストレージは、Microsoft Edge ブラウザーのセキュリティ ゾーンによってパーティション分割されます。 この特定のバージョンのMicrosoft Edgeでは、アプリケーションがゾーン間でリダイレクトされると、セッション ストレージとローカル ストレージがクリアされます。 具体的には、通常のブラウザー ナビゲーションでセッション ストレージがクリアされ、セッションとローカル ストレージの両方がブラウザーの InPrivate モードでクリアされます。 MSAL.js セッション ストレージに特定の状態を保存し、認証フロー中にこの状態を確認します。 セッション ストレージがクリアされると、この状態は失われ、エクスペリエンスが壊れます。

#### 課題

- **認証中の無限リダイレクト ループとページ の再読み込み**。 ユーザーがMicrosoft Edgeでアプリケーションにサインインすると、ユーザーはMicrosoft Entraログイン ページからリダイレクトされ、無限のリダイレクト ループでスタックし、ページの再読み込みが繰り返されます。 通常、これはセッション ストレージ内の `invalid_state` エラーを伴います。
- **無限取得トークン ループとAADSTS50058 エラー**。 Microsoft Edgeで実行されるアプリケーションがリソースのトークンを取得しようとすると、取得トークン呼び出しの無限ループでアプリケーションがスタックする可能性があります。 ネットワーク トレースのMicrosoft Entra IDから次のエラーが返されます。

    `Error :login_required; Error description:AADSTS50058: A silent sign-in request was sent but no user is signed in. The cookies used to represent the user's session were not sent in the request to Azure AD. This can happen if the user is using Internet Explorer or Edge, and the web app sending the silent sign-in request is in different IE security zone than the Azure AD endpoint (login.microsoftonline.com)`
- **ポップアップ ウィンドウを使用して認証を行うと、ポップアップ ウィンドウが閉じなかったり、スタックしたりすることはありません**。 Microsoft Edgeまたは IE (InPrivate) のポップアップ ウィンドウを介して認証する場合、資格情報を入力してサインインした後、セキュリティ ゾーン間で複数のドメインがナビゲーションに関係している場合、ポップアップ ウィンドウは閉じられません。ポップアップ ウィンドウ`MSAL.js`ハンドルが失われるためです。
- **tauri のプレフィックスが付いたリダイレクト URL を使用してログインすることはできません**。 リダイレクト URI に対してサポートされているスキームは、実稼働アプリ用に `https:` され、ローカル開発用に `http://localhost` のみです。 モバイルまたはデスクトップ アプリケーションに対して、 `tauri://localhost`などの別のスキームを使用しようとすると、次のエラー メッセージが表示されます。 このエラーは、SPA のバックエンドの設計方法の結果として発生します。

    `AADSTS90023: Cross-origin token redemption is permitted only for the 'Single-Page Application' client-type or 'Native' client-type with origin registered in AllowedOriginForNativeAppCorsRequestInOAuthToken allow list.`

#### 更新: MSAL.js 0.2.3 で利用可能な修正プログラム

認証リダイレクト ループの問題の修正プログラムは [、MSAL.js 0.2.3](https://github.com/AzureAD/microsoft-authentication-library-for-js/releases) でリリースされました。 この修正プログラムを利用するには、MSAL.js 構成でフラグ `storeAuthStateInCookie` を有効にします。 既定では、このフラグは false に設定されています。

`storeAuthStateInCookie` フラグが有効になっている場合、MSAL.js はブラウザーの Cookie を使用して、認証フローの検証に必要な要求の状態を格納します。

Note

この修正プログラムは、 `msal-angular` ラッパーと `msal-angularjs` ラッパーではまだ使用できません。 この修正プログラムは、ポップアップ ウィンドウの問題には対処しません。

##### その他の回避策

これらの回避策を採用する前に、問題が特定のバージョンの Microsoft Edge ブラウザーでのみ発生していることをテストし、他のブラウザーで動作することを確認してください。

1. これらの問題を回避するための最初の手順として、認証フローのリダイレクトに関連するアプリケーション ドメインおよびその他のサイトが、ブラウザーのセキュリティ設定に信頼済みサイトとして追加されていることを確認します。 これにより、リダイレクトが同じセキュリティ ゾーンに属することが保証されます。 そのためには、次の手順に従います。

    - **Internet Explorer**開き、右上隅にある**設定** (歯車アイコン) をクリックします
    - **インターネット オプションの**選択
    - [ **セキュリティ** ] タブを選択する
    - [ **信頼済みサイト** ] オプションで、[ **サイト** ] ボタンをクリックし、表示されるダイアログ ボックスに URL を追加します。
2. 前述のように、通常のナビゲーション中にセッション ストレージのみがクリアされるため、代わりにローカル ストレージを使用するように MSAL.js を構成できます。 これは、MSAL の初期化中に `cacheLocation` 構成パラメーターとして設定できます。

これらの回避策では、セッションとローカル ストレージの両方がクリアされるため、InPrivate の参照に関する問題は解決されません。

### ポップアップ ブロックによる問題

多[要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks)中に 2 つ目のポップアップが発生した場合など、IE またはMicrosoft Edgeでポップアップがブロックされる場合があります。 ポップアップ ウィンドウを 1 回または常に許可するアラートがブラウザーに表示されます。 許可を選ぶと、ブラウザーがポップアップ ウィンドウを自動的に開き、そのウィンドウの `null` ハンドルを返します。 その結果、ライブラリにはウィンドウのハンドルがないため、ポップアップ ウィンドウを閉じる方法はありません。 ポップアップ ウィンドウが自動的に開かないため、ポップアップ ウィンドウを許可するように求められた場合、Chrome でも同じ問題は発生しません。

**回避策**として、開発者は、この問題を回避するために、アプリの使用を開始する前に IE とMicrosoft Edgeでポップアップを許可する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/logging"} -->
## アプリケーションでログ記録を有効にする - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/logging
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: ログ レベルとコールバックを使用して MSAL.js ログを有効にして構成し、診断情報を収集する方法について説明します

アプリケーションの MSAL JS ログを有効にするために必要な手順を次に示します。

1. MSAL [構成](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/configuration) オブジェクトでは、ログ記録を有効にして msal js ログを収集できます。 さまざまなレベルのログ記録を有効にし、必要に応じて適切なレベルを選択できます。
2. ロガー オプションは次のように設定できます。この例では、 `LogLevel.Trace`

```javascript

import { PublicClientApplication, LogLevel } from "@azure/msal-browser";

const msalConfig = {
    auth: {
        ...
    },
    cache: {
        ...
    },
    system: {
        loggerOptions: {
            logLevel: LogLevel.Trace,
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
                        console.log(message);
                        return;
                }    
            }
        }
    },

    ...
}

const msalInstance = new PublicClientApplication(msalConfig);      

```

サンプルの使用例は [、ここで](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/samples/msal-browser-samples/VanillaJSTestApp2.0/app/default/authConfig.js#:%7E:text=logLevel%3A%20msal.LogLevel.Trace%2C)アクセスできます。

1. これらのログを表示するには、ブラウザーコンソールで適切なログ レベルが有効になっていることを確認します。たとえば、ブラウザーがこれらを読み込むには、"verbose" を有効にする必要がある場合があります。

    [Image: ブラウザー コンソール]

### ログ レベルと PII 設定をオーバーライドする

以下は、MSAL ログ レベルと PII 設定をオーバーライドして、開発環境以外のエラーのトラブルシューティングを行う手順です。

#### セッション ストレージに移動する

1. ブラウザー開発者ツールを開く
    - Edge、Chrome、Firefox のブラウザー: F12 キーを押します
    - Safari: Safari の環境設定 (`Safari Menu`&gt;`Preferences`) に移動し、 `Advanced Tab` を選択して `Show features for web developers`を有効にします。 そのメニューが有効になると、開発者コンソールが表示されます。 `Develop`&gt;`Show Javascript Console`
2. `Session Storage`に移動します。
    - [Edge](https://learn.microsoft.com/ja-jp/microsoft-edge/devtools-guide-chromium/storage/sessionstorage)
    - [クロム](https://developer.chrome.com/docs/devtools/storage/sessionstorage)
    - [Firefox](https://firefox-source-docs.mozilla.org/devtools-user/storage_inspector/local_storage_session_storage)
    - Safariで`Storage`タブに移動し、`Session Storage`を展開します
3. ターゲット ドメインの選択

#### ログ レベルをオーバーライドする

`msal.browser.log.level``Session Storage`キーを追加し、その値を目的のログ レベル (`Verbose` など) に設定し、ページを更新してサインイン操作を再試行します。

#### PII ログ設定をオーバーライドする

`msal.browser.log.pii`キーを`Session Storage`に追加し、その値を`true`または`false`に設定し、ページを更新してサインイン操作を再試行します。

### キャプチャされたログを取得する

1. コンソール タブに移動します。
    - [Edge](https://learn.microsoft.com/ja-jp/microsoft-edge/devtools-guide-chromium/console)
    - [クロム](https://developer.chrome.com/docs/devtools/console)
    - [Firefox](https://firefox-source-docs.mozilla.org/devtools-user/browser_console)
    - Safari: JavaScript コンソールを開き、`Console` に移動します
2. 共有する前に、ログを確認して機密データが含まれていないことを確認してください
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/login-user"} -->
## ユーザーのサインイン - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/login-user
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: ポップアップメソッドとリダイレクトメソッドを使用して MSAL.js を使用してユーザーをサインインさせ、承認コードとトークンを取得する方法について説明します

ここで開始する前に、 [アプリケーション オブジェクトを初期化](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/initialization)する方法を理解していることを確認してください。

MSAL のログイン API は、サインインしているユーザーについて、[ID token](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens) と交換できる `authorization code` を取得します。また、追加のリソースに対するスコープへの同意とともに、ユーザーが同意したスコープを含む [access token](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens) を取得し、これによりアプリは API を安全に呼び出すことができます。

### 相互作用の種類の選択

と`loginRedirect`の違いがわからない場合は、`loginPopup`参照してください。

### ユーザーにログインする

ログイン API に要求オブジェクトを渡す必要があります。 このオブジェクトを使用すると、要求で異なるパラメーターを使用できます。 要求オブジェクトのパラメーターの詳細については、 [こちらを](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/request-response-object) 参照してください。

ログイン要求の場合、すべてのパラメーターは省略可能であるため、空のオブジェクトを送信できます。

- Popup

```javascript
try {
    const loginResponse = await msalInstance.loginPopup({});
} catch (err) {
    // handle error
}
```

- リダイレクト

```javascript
try {
    msalInstance.loginRedirect({});
} catch (err) {
    // handle error
}
```

または、一連の [スコープ](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/resources-and-scopes) を送信して、次の内容に事前に同意することもできます。

- Popup

```javascript
var loginRequest = {
    scopes: ["user.read", "mail.send"] // optional Array<string>
};

try {
    const loginResponse = await msalInstance.loginPopup(loginRequest);
} catch (err) {
    // handle error
}
```

- リダイレクト

```javascript
var loginRequest = {
    scopes: ["user.read", "mail.send"] // optional Array<string>
};

try {
    msalInstance.loginRedirect(loginRequest);
} catch (err) {
    // handle error
}
```

### アカウント API

ログイン呼び出しが成功したら、 `getAllAccounts()` 関数を使用して、現在サインインしているユーザーに関する情報を取得できます。

```javascript
const myAccounts: AccountInfo[] = msalInstance.getAllAccounts();
```

アカウント情報がわかっている場合は、 `getAccount()` API を使用してアカウント情報を取得することもできます。

```javascript
const username = "test@contoso.com";
const myAccount: AccountInfo = msalInstance.getAccount({ username });

const homeAccountId = "userid.hometenantid"; // Best to retrieve the homeAccountId from an account object previously obtained through msal
const myAccount: AccountInfo = msalInstance.getAccount({ homeAccountId });
```

Note

`username`によるフィルター処理は便宜上提供されており、`homeAccountId`に基づく検索よりも信頼性が低いと見なす必要があります。 可能な場合は、`homeAccountId` を使用します。

B2C シナリオでは、`emails` API で `idTokens` フィルターを使用するために、`username`で`getAccount()`要求を返すように B2C テナントを構成する必要があります。

これらの API は、次のシグネチャを持つアカウント オブジェクトまたはアカウント オブジェクトの配列を返します。

```javascript
{
    // home account identifier for this account object
    homeAccountId: string;
    // Entity who issued the token represented as a full host of it (e.g. login.microsoftonline.com)
    environment: string;
    // Full tenant or organizational id that this account belongs to
    tenantId: string;
    // preferred_username claim of the id_token that represents this account.
    username: string;
};
```

### ssoSilent() を使用したサイレント ログイン

認証サーバーとのセッションが既に存在する場合は、ssoSilent() API を使用して、対話なしでトークンの要求を行うことができます。

#### ユーザーヒント付き

ユーザーのサインイン情報が既にある場合は、これを API に渡してパフォーマンスを向上させ、承認サーバーが正しいアカウント セッションを探すようにすることができます。 トークンをサイレントモードで正常に取得するために、次のいずれかを要求オブジェクトに渡すことができます。

[`login_hint`オプションの ID トークン要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims#v10-and-v20-optional-claims-set) (`ssoSilent`として`loginHint`に提供) を利用することをお勧めします。これは、サイレント (および対話型) 要求の最も信頼性の高いアカウント ヒントであるためです。

- `account` (アカウント [API](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/accounts) のいずれかを使用して取得できます)
- `sid`(`idTokenClaims` オブジェクトの`account`から取得できます)
- `login_hint`(次の方法で取得できます)
    - アカウント オブジェクトの `loginHint` プロパティとして (推奨)
    - アカウント オブジェクトの `login_hint` ID トークン要求として (推奨)
    - アカウント オブジェクトの `username` プロパティとして (推奨されません)
    - アカウント オブジェクトの `upn` ID トークン要求として (推奨されません)

Note

`username`プロパティと`upn`プロパティは、実際の`login_hint`要求の代わりに部分的にサポートされていますが、推奨されません。 使用可能な場合は、 `loginHint` または `idTokenClaims.login_hint` アカウントのプロパティを使用します。

アカウントを渡すと、まず `login_hint` のオプションの ID トークン クレーム (推奨) を探し、次に `sid` のオプションの id トークン クレームを探し、最後に `loginHint` (指定されている場合) またはアカウントのユーザー名にフォールバックします。

```javascript
const account = msalInstance.getAllAccounts()[0];

const silentRequest = {
    scopes: ["User.Read", "Mail.Read"],
    loginHint: account.loginHint, // alternatively, account.idTokenClaims.login_hint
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

#### ユーザー ヒントなし

ユーザーに関する十分な情報がない場合は、`ssoSilent`、、または`account`を渡`sid`、`login_hint` API の使用を試みることができます。

```javascript
const silentRequest = {
    scopes: ["User.Read", "Mail.Read"]
};
```

ただし、アプリケーションが 1 つのブラウザー セッションで複数のユーザーのコード パスを持っている場合、またはユーザーがその 1 つのブラウザー セッションに対して複数のアカウントを持っている場合は、サイレント サインイン エラーが発生する可能性が高くなります。 承認サーバーによって複数のアカウント セッションが見つかった場合、次のエラーが表示されることがあります。

```txt
InteractionRequiredAuthError: interaction_required: AADSTS16000: Either multiple user identities are available for the current request or selected account is not supported for the scenario.
```

これは、サーバーがサインインするアカウントを判断できなかったことを示し、アカウントを選択するには、上記のパラメーター (`account`、 `login_hint`、 `sid`) または対話型サインインのいずれかが必要になります。

Warning

`ssoSilent`を使用すると、サービスは非表示の埋め込み iframe にリダイレクト URI ページを読み込もうとします。 アプリのリダイレクト URI ページ応答に存在するコンテンツ セキュリティ ポリシーと HTTP ヘッダー値 ( `X-FRAME-OPTIONS: DENY` や `X-FRAME-OPTIONS: SAMEORIGIN`など) は、アプリが iframe に読み込まれるのを防ぎ、サイレント SSO を効果的にブロックする可能性があります。 `ssoSilent`を使用する場合は、リダイレクト URI がそのようなポリシーを実装していないページを指していることを確認します。

### RedirectUri に関する考慮事項

**すべての認証フローに** 、MSAL リダイレクト ブリッジを実装する専用のリダイレクト ページが必要になりました。 これは、COOP (クロスオリジン -Opener-Policy) ヘッダーをサポートし、ポップアップ/iframe ウィンドウとメイン アプリケーション間の安全な通信を可能にするために必要です。

#### リダイレクト ページの設定

`redirectUri`は、リダイレクト ブリッジ スクリプトを読み込む専用ページを指す必要があります。 このページは次のとおりである必要があります:

1. **リダイレクト ブリッジ スクリプトを読み込む** - このスクリプトはメイン ウィンドウとの通信を処理します
2. **ブリッジ スクリプトを除く JavaScript を含まない** - リダイレクト ページでは、ブリッジ スクリプトのみを実行する必要があります
3. **ルーティング ロジックを含まない** - ハッシュ処理を妨げる可能性のあるルーター ライブラリを回避する
4. **アプリ登録に登録する** - URI は、Azure ポータルに登録されているものと正確に一致する必要があります

**リダイレクト ページの例 (Vite や Webpack などのバンドルを使用する場合):**

```html
<!DOCTYPE html>
<html>
<head>
    <title>Redirect</title>
</head>
<body>
    <p>Processing authentication...</p>
    <script type="module">
        import { broadcastResponseToMainFrame } from "@azure/msal-browser/redirect-bridge";

        broadcastResponseToMainFrame();
    </script>
</body>
</html>
```

Note

`@azure/msal-browser/redirect-bridge`指定子は、バンドル (Vite、Webpack など) によって解決する必要があります。ブラウザーが直接フェッチできる URL ではありません。 フレームワーク固有の手順については、 [リダイレクト ブリッジのセットアップ ガイド](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/redirect-bridge.md)を参照してください。

#### コンフィギュレーション

`redirectUri` は、MSAL の構成でグローバルに設定することも、リクエストごとに設定することもできます。

**グローバル構成:**

```javascript
const msalConfig = {
    auth: {
        clientId: "your-client-id",
        authority: "https://login.microsoftonline.com/common",
        redirectUri: "http://localhost:3000/redirect"
    }
};

const msalInstance = new PublicClientApplication(msalConfig);
```

**要求ごとの構成:**

```javascript
msalInstance.loginPopup({
    scopes: ["user.read"],
    redirectUri: "http://localhost:3000/redirect"
});
```

詳細と完全なサンプル実装については、次を参照してください。

- [React ルーターのサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/react-router-sample)
- [高速サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples/ExpressSample)

### ポップアップ `interaction_in_progress` エラーの処理

ポップアップ フローの場合は、 `overrideInteractionInProgress` フラグを使用して保留中の対話を取り消し、新しい操作を開始できます。 これは、ユーザーがポップアップを取り消したか、操作が失敗した回復シナリオに役立ちます。

Note

この機能は **ポップアップ フローでのみ使用でき** 、 **リダイレクト フローではサポートされていません**。 COOP (Cross-Origin-Opener-Policy) ヘッダーを使用すると、従来の `window.opener` 接続が切断され、ポップアップ ウィンドウが BroadcastChannel 経由でのみメイン フレームと通信できるようになります。

Important

これを `true` に設定すると、保留中のポップアップ認証要求は強制的に取り消されますが、開いているポップアップは閉じ **られません** 。

**`true`に設定する場合:**

- 別のポップアップ操作が現在進行中の場合、強制的に取り消されますが、開いているポップアップは閉じられません
- 保留中の対話が `interaction_in_progress_cancelled` エラーで拒否される
- 新しいポップアップ フローはすぐに続行されます

**有効なユース ケース:**

- ユーザーがポップアップをキャンセルしたエラーからの復旧 (認証を完了せずにポップアップが閉じられました)
- カスタム エラー復旧フローの実装
- ポップアップ操作の失敗後に "再試行" メカニズムを提供する

**既定：**`false`

#### 重要: ボタン クリック時にのみ使用する

 エラーをキャッチするときに`interaction_in_progress`。 オーバーライドは、明示的なユーザー アクション ([再試行] ボタンのクリックなど) **によってのみ** トリガーする必要があります。 インタラクションを自動的にオーバーライドすると、次の問題が発生する可能性があります。

- 複数の認証フロー間の競合状態
- 正当な認証試行の予期しないキャンセル
- 認証フローの開始と停止が予期せず行われ、ユーザー エクスペリエンスが低下する
- 正常な認証応答に至らない、開いたままのポップアップが多数ある

#### 例: ユーザーによってトリガーされた再試行による適切なエラー処理

視覚的なフィードバックを使用した完全な実装については、次を参照してください。

- [Express Sample](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples/ExpressSample) — カスタム CSS を使用した JavaScript の実装を示します
- [React Router サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/react-router-sample) — Material-UI コンポーネントを使用した React の実装を示します

どちらのサンプルも次の例を示しています。

- ポップアップ認証中に表示される警告メッセージ
- エラーが発生したときに明確な説明を含むモーダル/ダイアログ `interaction_in_progress` 再試行する
- ユーザーによってトリガーされる再試行の適切な状態管理
- 運用対応 UI コンポーネント

```typescript
// State to track if user wants to retry
let userWantsRetry = false;

// Button click handler
async function handleLoginClick() {
    try {
        const loginRequest = {
            scopes: ["user.read"]
        };

        // If user explicitly clicked retry, override the existing interaction
        if (userWantsRetry) {
            loginRequest.overrideInteractionInProgress = true;
            userWantsRetry = false; // Reset flag
        }

        const response = await msalInstance.loginPopup(loginRequest);
        // Handle successful login
    } catch (error) {
        if (error.errorCode === 'interaction_in_progress') {
            // Show retry button to user - DO NOT automatically retry
            showRetryButton();
        } else {
            // Handle other errors
            console.error(error);
        }
    }
}

// Retry button click handler
function handleRetryClick() {
    userWantsRetry = true; // Set flag for next login attempt
    handleLoginClick(); // User explicitly requested retry
}
```

#### 例: ユーザーによってトリガーされた再試行を含む React コンポーネント

```jsx
function LoginButton() {
    const { instance } = useMsal();
    const [showRetry, setShowRetry] = useState(false);
    const [retryRequested, setRetryRequested] = useState(false);

    const handleLogin = async () => {
        try {
            const loginRequest = {
                scopes: ["user.read"],
                // Only override if user clicked the retry button
                overrideInteractionInProgress: retryRequested
            };

            setRetryRequested(false); // Reset retry flag

            const response = await instance.loginPopup(loginRequest);
            setShowRetry(false);
        } catch (error) {
            if (error.errorCode === 'interaction_in_progress') {
                // Show retry button - let user decide whether to retry
                setShowRetry(true);
            } else {
                console.error(error);
            }
        }
    };

    const handleRetry = () => {
        setRetryRequested(true); // User explicitly requested retry
        handleLogin();
    };

    return (
        <div>
            <button onClick={handleLogin}>Login</button>
            {showRetry && (
                <button onClick={handleRetry}>
                    Retry Login (Cancel Pending)
                </button>
            )}
        </div>
    );
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/logout"} -->
## ユーザーのサインアウト - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/logout
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: リダイレクトまたはポップアップを使用してローカル キャッシュと ID サーバー セッションをクリアして、MSAL.js を使用してユーザーをサインアウトする方法について説明します

ここから始める前に、[ログイン](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/login-user)、[トークンの取得、トークンの](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/acquire-token)[有効期間の管理](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/token-lifetimes)方法を理解しておく必要があります。

### ログアウト

MSAL のログアウト プロセスには 2 つの手順があります。

1. MSAL キャッシュをクリアします。
2. ID サーバー上のセッションをクリアします。

`PublicClientApplication` オブジェクトは、これらのアクションを実行する 2 つの API を公開します。

```javascript
msalInstance.logoutRedirect();
msalInstance.logoutPopup();
```

これらの API は、ユーザーおよびセッション データのトークン キャッシュをクリアし、ブラウザー ウィンドウまたはポップアップ ウィンドウをサーバーのログアウト ページに移動します。 次の条件が満たされている限り、サーバーはサインアウトするアカウントを選択し、 `postLogoutRedirectUri` にリダイレクトするようにユーザーに求めます。

1. URI は、アプリ登録の応答 URL として登録されます
2. URI は、`PublicClientApplication` 設定またはログアウト リクエストの `postLogoutRedirectUri` として指定されます
3. ユーザーが ID プロバイダーとのアクティブなセッションを持っている
4. (MSA シナリオ)アプリの登録時にフロント チャネルログアウト URL が構成されている

上記のいずれかの条件が満たされていない場合、ページ (またはポップアップ ウィンドウ) は ID プロバイダーのログアウト ページに残ります。

**大事な：** このログアウト ナビゲーションが何らかの方法で中断された場合、MSAL キャッシュはクリアされる可能性がありますが、セッションは引き続きサーバー上に保持される可能性があります。 アプリケーションに戻る前に、ナビゲーションが完全に完了していることを確認します。

```javascript
const msalConfig = {
    auth: {
        clientId: 'your_client_id',
        authority: 'https://login.microsoftonline.con/{your_tenant_id}',
        redirectUri: 'https://contoso.com',
        postLogoutRedirectUri: 'https://contoso.com/homepage'
    }
};
```

### オブジェクトを要求する

各ログアウト API に構成オプションを指定して、動作をカスタマイズできます。

- [logoutRedirect リクエスト](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#endsessionrequest)
- [logoutPopup リクエスト](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#endsessionpopuprequest)

### logoutRedirect

`logoutRedirect`を使用すると、ユーザー トークンのローカル キャッシュがクリアされ、ウィンドウがサーバーのサインアウト ページにリダイレクトされます。 `logoutRedirect`によって返される約束は解決されるとは思われませんが、リダイレクトが開始される前に他のコードの実行をブロックする必要がある場合は、それを待つことができます。

動作をカスタマイズするための[構成オプション](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#endsessionrequest)を指定できます。

```javascript
const currentAccount = msalInstance.getAccount({ homeAccountId });
await msalInstance.logoutRedirect({
    account: currentAccount,
    postLogoutRedirectUri: "https://contoso.com/loggedOut"
});
```

#### サーバーのサインアウトのスキップ

Warning

サーバーのサインアウトをスキップすると、ユーザーのセッションはサーバー上でアクティブなままになり、資格情報を再度指定せずにアプリケーションにサインインし直すことができます。

アプリケーションでローカル ログアウトのみを実行する場合は、要求の `onRedirectNavigate` パラメーターにコールバックを指定し、コールバックから false を返すことができます。

```javascript
msalInstance.logoutRedirect({
    onRedirectNavigate: (url) => {
        // Return false if you would like to stop navigation after local logout
        return false;
    }
});
```

### logoutPopup

`logoutPopup` API によって、サーバーのサインアウト ページがポップアップで開き、アプリケーションが現在の状態を維持できるようになります。 このため、ポップアップを使用してログアウトする場合は、 `logoutRedirect` に関するいくつかの追加の考慮事項があります。

- `logoutPopup` が返す Promise は、ポップアップが閉じた後に解決されることが想定されています
- `postLogoutRedirectUri` は、サインアウトが完了したときに MSAL がポップアップを閉じることができるようにするために **必要** です
- `postLogoutRedirectUri` は、メイン フレームではなくポップアップ ウィンドウで開きます。 ログアウト後に最上位レベルのアプリをリダイレクトする必要がある場合は、ログアウト要求で `mainWindowRedirectUri` パラメーターを使用できます。

動作をカスタマイズするための[構成オプション](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#endsessionpopuprequest)を指定できます。

```javascript
const currentAccount = msalInstance.getAccount({ homeAccountId });
await msalInstance.logoutPopup({
    account: currentAccount,
    postLogoutRedirectUri: "https://contoso.com/loggedOut",
    mainWindowRedirectUri: "https://contoso.com/homePage",
    popupWindowAttributes: {
        popupSize: {
            height: 100,
            width: 100
        },
        popupPosition: {
            top: 100,
            left: 100
        }
    }
});
```

### 確認なしでログアウト

クライアント アプリケーションで ID トークンに対して [login_hintオプションの要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims#v10-and-v20-optional-claims-set) が有効になっている場合は、ID トークンの `login_hint` 要求を利用して、 `logoutRedirect` または `logoutPopup`を使用しているときに"サイレント" またはプロンプトなしのログアウトを実行できます。 プロンプトなしのログアウトを実現するには、次の 2 つの方法があります。

#### オプション 1: MSAL がアカウントの ID トークン要求からlogin\_hintを自動的に解析できるようにする

最初の最も簡単なオプションは、ログアウト API へのセッションを終了するアカウント オブジェクトを指定することです。 MSAL は、アカウントの ID トークンで `login_hint` 要求が使用可能かどうかを確認し、アカウント ピッカー プロンプトをスキップする `logout_hint` として、その要求をエンド セッション要求に自動的に追加します。

```javascript
const currentAccount = msalInstance.getAccount({ homeAccountId });
// The account's ID Token must contain the login_hint optional claim to avoid the account picker
await msalInstance.logoutRedirect({ account: currentAccount});
```

#### オプション 2: ログアウト要求で logoutHint オプションを手動で設定する

または、 `logoutHint`を手動で設定する場合は、アプリで `login_hint` 要求を抽出し、ログアウト要求の `logoutHint` として設定できます。

```javascript
const currentAccount = msalInstance.getAccount({ homeAccountId });

// Extract login hint to use as logout hint
const logoutHint = currentAccount.idTokenClaims.login_hint;
await msalInstance.logoutPopup({ logoutHint: logoutHint });
```

***注: 選択した API (リダイレクト/ポップアップ) に応じて、アプリは引き続きリダイレクトまたはポップアップを開いてサーバー セッションを終了します。違いは、ユーザーがサーバーのアカウント ピッカー プロンプトを表示したり、操作したりする必要がないということです。***

### フロントチャネル ログアウト

Microsoft Entra IDおよび Azure AD B2C では[、OAuth フロント チャネル ログアウト機能](https://openid.net/specs/openid-connect-frontchannel-1_0.html)がサポートされています。これにより、ユーザーがログアウトを開始したときに、すべてのアプリケーションでシングル サインアウトが可能になります。 MSAL.jsでこの機能を利用するには、次の手順に従います。

1. アプリケーションで、専用のログアウト ページを作成します。 このページ **では** 、ページの読み込み時にトークンを取得するなど、他の機能を実行しないでください (詳細については、以下を参照してください)。 このページは非表示の iframe に読み込まれ、Microsoft Entra IDおよび MSA ユーザーの場合は、`iss`および`sid`クエリ パラメーターが含まれます。
2. Microsoft Entra 管理センター で、アプリケーションの [**認証**] ページに移動し、手順 1 のページを [**Front-channel logout URL**] に登録します。 このページは、 `https`経由で読み込む必要があることに注意してください。

#### フロント チャネル ログアウト ページの要件

フロント チャネル ログアウトに使用されるページは、次のように作成する必要があります。

1. ページの読み込み時に、MSAL `logoutRedirect` API を自動的に呼び出します。
2. `PublicClientApplication`構成で、`system.allowRedirectInIframe`を `true` に設定します。
3. `logout`を呼び出すときは、iframe のログアウト ページへのリダイレクトを禁止することをお勧めします (上記を参照)。

例：

```typescript
const msal = new PublicClientApplication({
    auth: {
        clientId: "my-client-id"
    },
    system: {
        allowRedirectInIframe: true
    }
})

// Automatically on page load
msal.logoutRedirect({
    onRedirectNavigate: () => {
        // Return false to stop navigation after local logout
        return false;
    }
});
```

ユーザーが別のアプリケーションからログアウトすると、アプリケーションのフロント チャネル ログアウト URL が非表示の iframe に読み込まれ、MSAL.js はキャッシュをクリアしてシングル サインアウトを完了します。

Note

フロント チャネル ログアウトは、ブラウザー間で常にサポートされるとは限りません。 Chromium 対応 [ストレージ パーティション分割](https://privacysandbox.google.com/cookies/storage-partitioning) と Firefox では、フロント チャネル ログアウトを実行するための [同様の標準](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/State_Partitioning) 制限アプリケーションがサポートされています。 このトピックに関する Entra の公式ドキュメントについては、「 [サード パーティの Cookie を使用しないフロント チャネル ログアウトの制限事項](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-third-party-cookies-spas#limitations-on-front-channel-logout-without-third-party-cookies)」を参照してください。

#### フロントチャネル ログアウトのサンプル

次のサンプルは、MSAL.jsを使用してフロント チャネル ログアウトを実装する方法を示しています。

- MSAL Angular v2: [Angular 11 サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-v2-samples/angular11-sample-app)
- MSAL React: [React ルーターのサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/react-router-sample)

### Events

アプリの異なる部分で、`logoutRedirect` または `logoutPopup` によって返される Promise に直接アクセスせずにログアウト状態の変化に反応する必要がある場合は、[イベント API](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/events.md) を使用できます。

ログアウトが成功または失敗したとき、および `logoutPopup`を使用しているときにポップアップが開かれると、イベントが生成されます。

### 重要な注意事項

- ログアウト API に渡されたアカウントがない場合、または EndSessionRequest オブジェクトがない場合は、すべてのアカウントからログアウトされます。
- アカウントがログアウト API に渡された場合、MSAL はそのアカウントに関連するトークンのみをクリアします。
- サーバーサインアウトは便利な機能であり、ベスト エフォートで行われます。 ログアウト API は、サーバーのサインアウトが成功したかどうかに関係なく、ローカル アプリケーション キャッシュが正常にクリアされている限り、正常に解決されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/mcp"} -->
## MSAL Browser で MCP フローを使用する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/mcp
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: MSAL Browser でモデル コンテキスト プロトコル (MCP) フローを有効にして、MCP アプリケーションと入れ子になったアプリ認証のリソース スコープ トークンを取得する方法について説明します。

[モデル コンテキスト プロトコル (MCP)](https://modelcontextprotocol.io/) は、AI アプリケーションが外部ツール、データ ソース、およびサービスと安全に接続できるようにするオープン標準です。 MSAL Browser では、すべてのトークン要求に `resource` パラメーターが含まれるように強制し、そのリソースによってキー指定されたアクセス トークンをキャッシュすることで、MCP フローがサポートされます。

Note

MCP フローは、 `PublicClientApplication` を使用する標準ブラウザー アプリケーションと、 `createNestablePublicClientApplication` を使用した入れ子になったアプリ認証 (NAA) アプリケーションの両方でサポートされています。

サーバー側の実装については、 [MSAL ノード MCP フローを](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/mcp)参照してください。

### Prerequisites

- [Microsoft ID プラットフォームにアプリケーションを登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)
- `@azure/msal-browser` プロジェクトに v5 以降がインストールされている

### MCP の有効化

`PublicClientApplication` の作成時に、`auth` 構成で `isMcp: true` を設定します:

```javascript
const msalConfig = {
    auth: {
        clientId: "your-client-id",
        authority: "https://login.microsoftonline.com/common",
        isMcp: true,
    },
};

const pca = new msal.PublicClientApplication(msalConfig);
```

NAA アプリケーションの場合は、 `createNestablePublicClientApplication`で同じ構成を使用します。

```javascript
const pca = await msal.createNestablePublicClientApplication(msalConfig);
```

### リソース パラメーター

`isMcp`が`true`である場合、すべてのトークン要求には**必ず**`resource` パラメーターを含める必要があります。 省略すると、`resource_parameter_required` エラーになります。

```javascript
const tokenRequest = {
    scopes: ["User.Read"],
    resource: "https://example.microsoft.com",
};
```

Important

`resource` パラメーターを要求オブジェクトに直接設定します。 `resource` プロパティと同時に、`extraQueryParameters` または `extraParameters` 経由で渡さないでください。`misplaced_resource_parameter` エラーがスローされます。

次の例は、 `resource` パラメーターを設定する正しい方法と正しくない方法を示しています。

```javascript
// Correct
const request = {
    scopes: ["User.Read"],
    resource: "https://example.microsoft.com",
};

// Wrong — resource in both locations
const request = {
    scopes: ["User.Read"],
    resource: "https://example.microsoft.com",
    extraQueryParameters: { resource: "https://example.microsoft.com" },
};
```

### リソース単位のキャッシュ

`isMcp`が有効になっている場合、アクセス トークンは関連付けられているリソースと共にキャッシュされます。 この動作は、サイレント トークンの取得に影響します。

- **キャッシュ ヒット**: 同じスコープ **と** リソースに対してキャッシュされたアクセス トークンが存在する場合は、キャッシュから返されます。
- **キャッシュ ミス**: 要求されたリソースがキャッシュされたトークンと一致しない場合、MSAL はネットワークにフォールバックして、要求されたリソースの新しいトークンを取得します。

```javascript
// First request — acquires token from network
const token1 = await pca.acquireTokenSilent({
    scopes: ["User.Read"],
    resource: "https://resource-a.microsoft.com",
    account: account,
});

// Same resource — returns cached token
const token2 = await pca.acquireTokenSilent({
    scopes: ["User.Read"],
    resource: "https://resource-a.microsoft.com",
    account: account,
});

// Different resource — falls back to network
const token3 = await pca.acquireTokenSilent({
    scopes: ["User.Read"],
    resource: "https://resource-b.microsoft.com",
    account: account,
});
```

### エラー処理

2 つのエラーは、MCP フローに固有です。

| エラー コード | 説明 |
| --- | --- |
| `resource_parameter_required` | `isMcp` は `true` ですが、要求に `resource` パラメーターは含まれません。 |
| `misplaced_resource_parameter` | `resource` プロパティと `resource` または `extraQueryParameters` の両方で`extraParameters`が見つかりました。 1 つだけを使用します。 |

両方のエラーは `ClientAuthError` としてスローされます。 詳細については、 [エラーのドキュメントを参照してください](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/errors)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/migrate-adal-js-to-msal-js"} -->
## JavaScript アプリケーションを ADAL.js から MSAL.js に移行する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/migrate-adal-js-to-msal-js
- Service: msal / msal-js
- Article date: 2024-05-20
- Summary: Active Directory認証ライブラリ (ADAL) ではなく、認証と承認に Microsoft Authentication Library (MSAL) を使用するように既存の JavaScript アプリケーションを更新する方法。

[JavaScript 用 Microsoft Authentication Library](https://github.com/AzureAD/microsoft-authentication-library-for-js) (MSAL.js, `msal-browser`) 2.x は、Microsoft ID プラットフォーム上の JavaScript アプリケーションで使用することをお勧めする認証ライブラリです。 この記事では、ADAL.js を使用しているアプリを MSAL.js 2.x に移行するために必要な変更について説明します。

Note

MSAL.js 1.x ではなく MSAL.js 2.x を強くお勧めします。 認証コードの付与フローがより安全になり、サードパーティーの Cookie をブロックするために Safari などのブラウザーに実装されているプライバシー対策に関係なく、シングルページ アプリケーションが良好なユーザー エクスペリエンスを維持できるなどの利点があります。

### Prerequisites

- アプリ登録ポータルで **Platform** / **Reply URL Type** を **シングルページ アプリケーション** に設定する必要があります ( **Web** など、アプリ登録に他のプラットフォームが追加されている場合は、リダイレクト URI が重複しないようにする必要があります。参照: [リダイレクト URI の制限](https://learn.microsoft.com/ja-jp/entra/identity-platform/reply-url))
- あなたのアプリをInternet Explorerで実行するには、MSAL.js が依存する ES6 機能（例えば、Promise）に対するポリフィルを提供する必要があります。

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

### MSAL を初期化する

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

Note

v2.0 で `https://login.microsoftonline.com/common` 機関を使用する場合、ユーザーは任意のMicrosoft Entra組織または個人の Microsoft アカウント (MSA) でサインインできるようになります。 MSAL.jsでは、ログインを任意のMicrosoft Entra アカウント (ADAL.jsと同じ動作) に制限する場合は、代わりに `https://login.microsoftonline.com/organizations` を使用します。

### MSAL を構成する

[AuthenticationContext](https://github.com/AzureAD/azure-activedirectory-library-for-js/wiki/Config-authentication-context) の初期化時に使用される [ADAL.jsの構成オプション](https://github.com/AzureAD/azure-activedirectory-library-for-js/wiki/Config-authentication-context#authenticationcontext)の一部は、MSAL.jsでは非推奨ですが、いくつかの新しいオプションが導入されています。 [使用可能なオプションの完全な一覧を](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/configuration.md)参照してください。 重要なのは、 `clientId`を除くこれらのオプションの多くは、トークンの取得中にオーバーライドできるため、 *要求ごとに* 設定できます。 たとえば、トークンの取得時に初期化時に設定した機関 URI とは異なる **機関 URI** または **リダイレクト URI を** 使用できます。

さらに、構成オプションでログイン エクスペリエンス (ポップアップ ウィンドウを使用するか、ページをリダイレクトするかなど) を指定する必要もなくなりました。 代わりに、`MSAL.js`は、`loginPopup` インスタンスを介して`loginRedirect`メソッドと`PublicClientApplication` メソッドを公開します。

### ログ記録を有効にする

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
| `login` | N/a | Deprecated. `loginPopup`または`loginRedirect`を使用する |
| `logOut` | N/a | Deprecated. `logoutPopup`または`logoutRedirect`を使用する |
| N/a | `loginPopup` |  |
| N/a | `loginRedirect` |  |
| N/a | `logoutPopup` |  |
| N/a | `logoutRedirect` |  |
| N/a | `getAccountByHomeId` | ホーム ID (oid + テナント ID) を使用してアカウントをフィルター処理します |
| N/a | `getAccountLocalId` | ローカル ID を使用してアカウントをフィルター処理します (ADFS に役立ちます) |
| N/a | `getAccountUsername` | ユーザー名を使用してアカウントをフィルター処理します (存在する場合) |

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

ADAL.jsと同様に、MSAL.js は [、Web Storage API](https://developer.mozilla.org/docs/Web/API/Web_Storage_API) を使用して、トークンやその他の認証成果物をブラウザー ストレージにキャッシュします。 `sessionStorage` オプション (構成を参照) を使用することをお勧めします。ユーザーが取得したトークンを格納する方が安全ですが、`localStorage`ではタブとユーザー セッション間で[シングル サインオン](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/single-sign-on)が提供されるためです。

重要な点は、キャッシュに直接アクセスすることは想定されていないということです。 その代わり、適切な MSAL.js の API を使用して、アクセス トークンやユーザー アカウントなどの認証成果物を取得する必要があります。

### 更新トークンを使用してトークンを更新する

ADAL.js は、セキュリティ上の理由から更新トークンを返さない [OAuth 2.0 暗黙的フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform//v2-oauth2-implicit-grant-flow)を使用します (更新トークンの有効期間はアクセス トークンよりも長いため、悪意のあるアクターの手では危険です)。 そのため、ADAL.js の場合、ユーザーが何度も認証を求められないように、トークンの更新に非表示のフレームが使用されています。 ADAL.js または MSAL.js v1.0 を使用している場合は、暗黙的な許可フローよりも安全な PKCE を使用して承認コード フローを利用するために、MSAL.js v2.0 以降への移行を検討してください。

PKCE をサポートする認証コード フローの場合、MSAL.js 2.x を使用するアプリは、ID トークンとアクセス トークンと共に更新トークンを受け取ります。更新にこれを使用することができます。 更新トークンの使用方法は抽象化されており、開発者がそれに関するロジックを構築することは想定されていません。 その代わり、更新トークンを使用したトークンの更新は、MSAL によって自動的に管理されます。 ADAL.js を使用した以前のトークン キャッシュは MSAL.js に転送できません。これは、トークン キャッシュのスキーマが変更され、ADAL.js で使用されているスキーマとは互換性がないためです。

### エラーと例外を処理する

MSAL.jsを使用する場合、発生する可能性がある最も一般的なエラーの種類は、 `interaction_in_progress` エラーです。 このエラーは、ある対話型 API (`loginPopup`、`loginRedirect`、`acquireTokenPopup`、`acquireTokenRedirect`) が呼び出されたときに、別の対話型 API がまだ進行中だった場合に発生します。 `login*` API と `acquireToken*` API は*非同期*であるため、別の約束を呼び出す前に、結果として得られる約束が解決されていることを確認する必要があります。

もう 1 つの一般的なエラーは `interaction_required`です。 多くの場合、このエラーは対話型トークン取得のプロンプトを開始するだけで解決されます。 たとえば、アクセスしようとしている Web API に [条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview) ポリシーが設定されている場合、ユーザーは [多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks) (MFA) を実行する必要があります。 その場合、`interaction_required`または`acquireTokenPopup`をトリガーして`acquireTokenRedirect`エラーを処理すると、ユーザーに MFA の入力を求められます。これにより、ユーザーはそのエラーをフルフィルできるようになります。

さらに、発生する可能性があるもう 1 つの一般的なエラーは `consent_required`です。これは、保護されたリソースのアクセス トークンを取得するために必要なアクセス許可がユーザーによって同意されていない場合に発生します。 `interaction_required`と同様に、`consent_required` エラーの解決策は、多くの場合、`acquireTokenPopup`または`acquireTokenRedirect`を使用して、対話型のトークン取得プロンプトを開始します。

詳細については、以下を参照してください。 [一般的な MSAL.js エラーとその処理方法](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/errors.md)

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

次のスニペットは、Microsoft ID プラットフォームを使用してユーザーを認証するシングルページ アプリケーションに必要な最小限のコードを示しています。このスニペットでは、最初に ADAL.js を使用して Microsoft Graph のアクセストークンを取得し、その後に MSAL.js を使用します。

| ADAL.js の使用 | MSAL.js の使用 |
| --- | --- |
| ```html<br><br><head><br>    <meta charset="UTF-8"><br>    <meta http-equiv="X-UA-Compatible" content="IE=edge"><br>    <meta name="viewport" content="width=device-width, initial-scale=1.0"><br>    <script type="text/javascript" src="https://alcdn.msauth.net/lib/1.0.18/js/adal.min.js"></script><br></head><br><br><body><br>    <div><br>        <p id="welcomeMessage" style="visibility: hidden;"></p><br>        <button id="loginButton">Login</button><br>        <button id="logoutButton" style="visibility: hidden;">Logout</button><br>        <button id="tokenButton" style="visibility: hidden;">Get Token</button><br>    </div><br>    <script><br>        // DOM elements to work with<br>        var welcomeMessage = document.getElementById("welcomeMessage");<br>        var loginButton = document.getElementById("loginButton");<br>        var logoutButton = document.getElementById("logoutButton");<br>        var tokenButton = document.getElementById("tokenButton");<br><br>        // if user is logged in, update the UI<br>        function updateUI(user) {<br>            if (!user) {<br>                return;<br>            }<br><br>            welcomeMessage.innerHTML = 'Hello ' + user.profile.upn + '!';<br>            welcomeMessage.style.visibility = "visible";<br>            logoutButton.style.visibility = "visible";<br>            tokenButton.style.visibility = "visible";<br>            loginButton.style.visibility = "hidden";<br>        };<br><br>        // attach logger configuration to window<br>        window.Logging = {<br>            piiLoggingEnabled: false,<br>            level: 3,<br>            log: function (message) {<br>                console.log(message);<br>            }<br>        };<br><br>        // ADAL configuration<br>        var adalConfig = {<br>            instance: 'https://login.microsoftonline.com/',<br>            clientId: "ENTER_CLIENT_ID_HERE",<br>            tenant: "ENTER_TENANT_ID_HERE",<br>            redirectUri: "ENTER_REDIRECT_URI_HERE",<br>            cacheLocation: "sessionStorage",<br>            popUp: true,<br>            callback: function (errorDesc, token, error, tokenType) {<br>                if (error) {<br>                    console.log(error, errorDesc);<br>                } else {<br>                    updateUI(authContext.getCachedUser());<br>                }<br>            }<br>        };<br><br>        // instantiate ADAL client object<br>        var authContext = new AuthenticationContext(adalConfig);<br><br>        // handle redirect response or check for cached user<br>        if (authContext.isCallback(window.location.hash)) {<br>            authContext.handleWindowCallback();<br>        } else {<br>            updateUI(authContext.getCachedUser());<br>        }<br><br>        // attach event handlers to button clicks<br>        loginButton.addEventListener('click', function () {<br>            authContext.login();<br>        });<br><br>        logoutButton.addEventListener('click', function () {<br>            authContext.logOut();<br>        });<br><br>        tokenButton.addEventListener('click', () => {<br>            authContext.acquireToken(<br>                "https://graph.microsoft.com",<br>                function (errorDesc, token, error) {<br>                    if (error) {<br>                        console.log(error, errorDesc);<br><br>                        authContext.acquireTokenPopup(<br>                            "https://graph.microsoft.com",<br>                            null, // extraQueryParameters<br>                            null, // claims<br>                            function (errorDesc, token, error) {<br>                                if (error) {<br>                                    console.log(error, errorDesc);<br>                                } else {<br>                                    console.log(token);<br>                                }<br>                            }<br>                        );<br>                    } else {<br>                        console.log(token);<br>                    }<br>                }<br>            );<br>        });<br>    </script><br></body><br><br></html><br><br>``` | ```html<br><br><head><br>    <meta charset="UTF-8"><br>    <meta http-equiv="X-UA-Compatible" content="IE=edge"><br>    <meta name="viewport" content="width=device-width, initial-scale=1.0"><br>    <script type="text/javascript" src="https://alcdn.msauth.net/browser/2.34.0/js/msal-browser.min.js"></script><br></head><br><br><body><br>    <div><br>        <p id="welcomeMessage" style="visibility: hidden;"></p><br>        <button id="loginButton">Login</button><br>        <button id="logoutButton" style="visibility: hidden;">Logout</button><br>        <button id="tokenButton" style="visibility: hidden;">Get Token</button><br>    </div><br>    <script><br>        // DOM elements to work with<br>        const welcomeMessage = document.getElementById("welcomeMessage");<br>        const loginButton = document.getElementById("loginButton");<br>        const logoutButton = document.getElementById("logoutButton");<br>        const tokenButton = document.getElementById("tokenButton");<br><br>        // if user is logged in, update the UI<br>        const updateUI = (account) => {<br>            if (!account) {<br>                return;<br>            }<br><br>            welcomeMessage.innerHTML = `Hello ${account.username}!`;<br>            welcomeMessage.style.visibility = "visible";<br>            logoutButton.style.visibility = "visible";<br>            tokenButton.style.visibility = "visible";<br>            loginButton.style.visibility = "hidden";<br>        };<br><br>        // MSAL configuration<br>        const msalConfig = {<br>            auth: {<br>                clientId: "ENTER_CLIENT_ID_HERE",<br>                authority: "https://login.microsoftonline.com/ENTER_TENANT_ID_HERE",<br>                redirectUri: "ENTER_REDIRECT_URI_HERE",<br>            },<br>            cache: {<br>                cacheLocation: "sessionStorage"<br>            },<br>            system: {<br>                loggerOptions: {<br>                    loggerCallback(loglevel, message, containsPii) {<br>                        console.log(message);<br>                    },<br>                    piiLoggingEnabled: false,<br>                    logLevel: msal.LogLevel.Verbose,<br>                }<br>            }<br>        };<br><br>        // instantiate MSAL client object<br>        const pca = new msal.PublicClientApplication(msalConfig);<br><br>        // handle redirect response or check for cached user<br>        pca.handleRedirectPromise().then((response) => {<br>            if (response) {<br>                pca.setActiveAccount(response.account);<br>                updateUI(response.account);<br>            } else {<br>                const account = pca.getAllAccounts()[0];<br>                updateUI(account);<br>            }<br>        }).catch((error) => {<br>            console.log(error);<br>        });<br><br>        // attach event handlers to button clicks<br>        loginButton.addEventListener('click', () => {<br>            pca.loginPopup().then((response) => {<br>                pca.setActiveAccount(response.account);<br>                updateUI(response.account);<br>            })<br>        });<br><br>        logoutButton.addEventListener('click', () => {<br>            pca.logoutPopup().then((response) => {<br>                window.location.reload();<br>            });<br>        });<br><br>        tokenButton.addEventListener('click', () => {<br>            const account = pca.getActiveAccount();<br><br>            pca.acquireTokenSilent({<br>                account: account,<br>                scopes: ["User.Read"]<br>            }).then((response) => {<br>                console.log(response);<br>            }).catch((error) => {<br>                if (error instanceof msal.InteractionRequiredAuthError) {<br>                    pca.acquireTokenPopup({<br>                        scopes: ["User.Read"]<br>                    }).then((response) => {<br>                        console.log(response);<br>                    });<br>                }<br><br>                console.log(error);<br>            });<br>        });<br>    </script><br></body><br><br></html><br><br>``` |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/migrate-spa-implicit-to-auth-code"} -->
## JavaScript シングルページ アプリを暗黙的な許可から承認コード フローに移行する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/migrate-spa-implicit-to-auth-code
- Service: msal / msal-js
- Article date: 2024-05-22
- Summary: MSAL.js 1.x を使用して JavaScript SPA を更新し、暗黙的な許可フローを MSAL.js 2.x に更新する方法と、PKCE と CORS をサポートする承認コード フロー。

JavaScript 用 Microsoft Authentication Library (MSAL.js) v2.0 では、PKCE および CORS を使用した承認コード フローが、Microsoft ID プラットフォーム上のシングルページ アプリケーションに対してサポートされます。 暗黙的な許可を使用して MSAL.js 1.x アプリケーションを MSAL.js 2.0 以降 (以降は *2.x*) に移行し、PKCE を使用した承認コード フローを移行するには、以下のセクションの手順に従います。

MSAL.js 2.x では、暗黙的な許可フローではなく、ブラウザーで承認コード フローをサポートすることで、MSAL.js 1.x が向上します。 MSAL.js 2.x では、暗黙的フローはサポート **されません** 。

### 移行の手順

アプリケーションを MSAL.js 2.x と認証コード フローに更新するには、次の 3 つの主要な手順があります。

1. アプリ登録リダイレクト URI を **Web** プラットフォームから**シングルページ アプリケーション** プラットフォームに切り替えます。
2. コードを MSAL.js 1.x から **2.x** に更新します。
3. 登録を共有するすべてのアプリケーションが PKCE を使用して MSAL.js 2.x および認証コード フローに更新されている場合は、アプリの登録で 暗黙的な許可 を無効にします。

以降のセクションでは、各手順についてさらに詳しく説明します。

### リダイレクト URI を SPA プラットフォームに切り替える

Tip

この記事の手順は、開始元のポータルによって若干異なる場合があります。

アプリケーションの既存のアプリ登録を引き続き使用する場合は、Microsoft Entra 管理センターを使用して、登録のリダイレクト URI を SPA プラットフォームに更新します。 これにより、登録を使用するアプリに対する PKCE と CORS のサポートによる承認コード フローが可能になります (それでも、v2.x を MSAL.js するようにアプリケーションのコードを更新する必要があります)。

**Web** プラットフォーム リダイレクト URI で現在構成されているアプリの登録については、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Identity**&gt;**Applications**&gt;アプリの登録 に移動**し、アプリケーション**を選択して、[**認証**] を選択します。
3. [**リダイレクト URI] の** [**Web** プラットフォーム] タイルで、URI を移行する必要があることを示す警告バナーを選択します。
4. アプリケーションで 2.x MSAL.js 使用するリダイレクト URI *のみを* 選択し、[ **構成**] を選択します。

これらのリダイレクト URI が **シングルページ アプリケーション** プラットフォーム タイルに表示され、承認コード フローでの CORS のサポートと、これらの URI に対する PKCE が有効であることが示されます。

既存の登録のリダイレクト URI を更新する代わりに、 [新しいアプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-app-registration) 登録を作成することもできます。

### コードを MSAL.js 2.x に更新する

MSAL 1.x では、次のように UserAgentApplication を初期化してアプリケーション インスタンスを作成しました。

```javascript
// MSAL 1.x
import * as msal from "msal";

const msalInstance = new msal.UserAgentApplication(config);
```

MSAL 2.x では、代わりに [PublicClientApplication][msal-js-publicclientapplication]: を初期化します。

```javascript
// MSAL 2.x
import * as msal from "@azure/msal-browser";

const msalInstance = new msal.PublicClientApplication(config);
```

MSAL 2.x をアプリケーションに追加する手順については、「[チュートリアル: ユーザーをサインインさせ、認証コード フローを使用して JavaScript シングルページ アプリ (SPA) から Microsoft Graph APIを呼び出す」](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-javascript-auth-code)を参照してください。

コードに加える必要があるその他の変更については、GitHubの[移行ガイド](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v1-migration)を参照してください。

### 暗黙的な許可設定を無効にする

このアプリ登録とそのクライアント ID を使用するすべての運用アプリケーションを MSAL 2.x と承認コード フローに更新したら、アプリ登録の **[認証** ] メニューの下にある暗黙的な許可設定をオフにする必要があります。

アプリの登録で暗黙的な許可設定をオフにすると、登録とそのクライアント ID を使用するすべてのアプリケーションに対して暗黙的フローが無効になります。

すべてのアプリケーションを MSAL.js 2.x と [PublicClientApplication][msal-js-publicclientapplication] に更新する前に、暗黙的な許可フローを無効に**しないでください**。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/mip-logging"} -->
## MSAL.js でのエラーと例外のログ記録 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/mip-logging
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: MSAL.js でエラーと例外をログに記録する方法について説明します

この記事では、さまざまな種類のエラーの概要と、一般的なサインイン エラーを処理するための推奨事項について説明します。

### MSAL エラー処理の基本

Microsoft Authentication Library (MSAL) の例外は、エンド ユーザーに表示されるのではなく、アプリ開発者がトラブルシューティングを行うために使用されます。 例外メッセージはローカライズされません。

例外とエラーを処理する場合は、例外の種類自体とエラー コードを使用して例外を区別できます。 エラー コードの一覧については、[認証と承認のエラー コードMicrosoft Entra](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes)参照してください。

サインイン エクスペリエンス中に、同意、条件付きアクセス (MFA、デバイス管理、場所ベースの制限)、トークンの発行と利用、およびユーザー プロパティに関するエラーが発生する場合があります。

次のセクションでは、アプリのエラー処理の詳細について説明します。

### MSAL.js でログ記録を構成する

`PublicClientApplication` インスタンスを作成するための構成中に loggerOptions オブジェクトを渡して、MSAL.js (JavaScript) のログ記録を有効にします。 必要な構成パラメーターは、アプリケーションのクライアント ID のみです。 それ以外はすべて省略可能ですが、テナントとアプリケーション モデルによっては必要になる場合があります。

loggerOptions オブジェクトには、次のプロパティがあります。

- `loggerCallback`: カスタムの方法で MSAL ステートメントのログ記録を処理するために開発者が提供できるコールバック関数。 ログのリダイレクト方法に応じて、 `loggerCallback` 関数を実装します。 loggerCallback 関数の形式は次のとおりです。 ` (level: LogLevel, message: string, containsPii: boolean): void`
    - サポートされているログ レベルは、 `Error`、 `Warning`、 `Info`、および `Verbose`です。 既定値は `Info` です。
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

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/mip-pass-custom-state"} -->
## 認証要求でカスタム状態を渡す (MSAL.js) - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/mip-pass-custom-state
- Service: msal / msal-js
- Article date: 2026-01-28
- Summary: JavaScript 用 Microsoft Authentication Library (MSAL.js) を使用して、認証要求でカスタム状態パラメーター値を渡す方法について説明します。

OAuth 2.0 で定義されている *状態* パラメーターは認証要求に含まれており、クロスサイト要求フォージェリ攻撃を防ぐためにトークン応答にも返されます。 既定では、JavaScript 用 Microsoft Authentication Library (MSAL.js) は、ランダムに生成された一意の *状態* 認証要求のパラメーター値を渡します。

状態パラメーターを使用して、リダイレクト前にアプリの状態の情報をエンコードすることもできます。 このパラメーターへの入力として、アプリ内のユーザーの状態への参照 (ページまたはビューの識別子など) を渡すことができます。 MSAL.js ライブラリを使用すると、[Request](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#redirectrequest) オブジェクトの状態パラメーターとしてカスタム状態を渡すことができます。

Important

セキュリティとプライバシーのために、状態パラメーターに URL やその他の機密データを直接配置しないでください。 代わりに、localStorage や sessionStorage などのブラウザー ストレージに格納されているデータに対応するキーまたは識別子を使用します。 この方法により、アプリは認証後に必要なデータを安全に参照できます。 たとえば、実際の URL を sessionStorage に格納し、状態パラメーターにストレージ キーのみを渡すことができます。

例えば次が挙げられます。

```javascript
import {PublicClientApplication} from "@azure/msal-browser";

const myMsalObj = new PublicClientApplication({
    clientId: "ENTER_CLIENT_ID_HERE"
});

let loginRequest = {
    scopes: ["user.read"],
    state: "state_key"
}

myMSALObj.loginRedirect(loginRequest);
```

渡された状態は、要求の送信時に MSAL.js によって設定された一意の GUID に追加されます。 応答が返されると、MSAL.js 状態の一致を確認し、[Response](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_common.html#authenticationresult) オブジェクトで渡されたカスタムを `state`として返します。

詳細については、MSAL.jsを使用 [したシングルページ アプリケーション (SPA) の構築](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-overview) に関するページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/navigation"} -->
## ウィンドウ ナビゲーションのインターセプトまたはオーバーライド - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/navigation
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: ウィンドウ ナビゲーションをインターセプトまたはオーバーライドする方法について説明します

既定では、 `msal-browser` は `window.location.assign` と `window.location.replace` を使用して、外部リダイレクトから戻った後にアプリケーションを外部 URL (サインインページやサインアウト ページ、内部 URL など) やアプリ内の他のページにリダイレクトします。 ただし、既定の動作を独自の動作でオーバーライドしたい場合もあります。 たとえば、React や Angular などのフレームワークでは、SPA 全体を再読み込みすることなく、クライアント側のナビゲーションを処理するさまざまな API が提供されます。 `msal-browser` では、独自のカスタム実装を提供するために、 `INavigationClient` インターフェイスと `NavigationClient` の既定の実装の両方が公開されます。

### 独自の実装を作成する

インターフェイスには、次の 2 つのメソッドが含まれています。

- `navigateInternal` - アプリ内のページ間をリダイレクトするときに呼び出されます 。たとえば、 `redirectUri` からログインを開始したページにリダイレクトする場合などです。
- `navigateExternal` - Microsoft Entra のサインイン プロンプトなど、アプリ外部の URL にリダイレクトするときに呼び出されます

`INavigationClient`を実装することで、両方のカスタム実装を提供することを選択できます。

```javascript
class CustomNavigationClient implements INavigationClient {
    async navigateInternal(url, options) {
        // Your custom logic
    }

    async navigateExternal(url, options) {
        // Your custom logic
    }
}
```

または、1 つのメソッドをオーバーライドするだけで済む場合は、既定の `NavigationClient`を拡張できます。

```javascript
class CustomNavigationClient extends NavigationClient {
    async navigateInternal(url, options) {
        // Your custom logic
    }

    // navigateExternal will use the default
}
```

**メモ：**`navigateInternal`の独自の実装を提供する場合は、認証フローが壊れる可能性がある別のドメインに移動しないでください。 これは、同じドメイン上のページへのナビゲーションにのみ使用することを目的としています。

#### 関数パラメーター

- `url`: MSAL.js が遷移先として指定する URL。 これは絶対 URL になります。 相対 URL が必要な場合は、これを解析する必要があります。
- `options`: 次のような便利なナビゲーションに関する追加情報が含まれます。ナビゲーションを呼び出そうとしている関数の ApiId、推奨されるタイムアウト値、およびこのナビゲーションをブラウザー履歴に追加する必要があるかどうか。 これらの値を使用する必要はありませんが、便宜上提供されます。

#### 戻り値

どちらの関数も非同期であり、boolean 値に解決される Promise `true`/`false` を返す必要があります。 ほとんどの場合、 `true`を返す必要があります。

次の場合に `true` を返します。

- この関数により、ページが別のページに完全にリダイレクトされます 。たとえば、Microsoft Entraサインイン ページに移動したり、ウィンドウ オブジェクトを再割り当てしたりします。
- 関数によって、直接または間接的に `PublicClientApplication` が再初期化されるか、 `handleRedirectPromise` が再実行されます

次の場合 `false` 返します。

- この関数では、URL を抽出して別のウィンドウに移動する場合など、ページがリダイレクトまたは再読み込みされることはありません
- この関数は、クライアント側ナビゲーションを呼び出して、 `PublicClientApplication` を再初期化しないページの一部を再レンダリングするか、 `handleRedirectPromise` を再度呼び出します。

### `PublicClientApplication` へのカスタム実装を提供する

カスタム クラスを記述したら、 `PublicClientApplication`に渡す構成でインスタンスを指定します。

```javascript
const navigationClient = new CustomNavigationClient();

const config: Configuration = {
    auth: {
        clientId: "your-client-id"
    },
    system: {
        navigationClient: navigationClient
    }
};

const msalInstance = new PublicClientApplication(config);
```

React や Angular のように、初期化後にカスタム クラスを指定する必要がある場合があります。 これを行うには、 `setNavigationClient` API を呼び出します。

```javascript
const config: Configuration = {
    auth: {
        clientId: "your-client-id"
    }
};

const msalInstance = new PublicClientApplication(config);
const navigationClient = new CustomNavigationClient();
msalInstance.setNavigationClient(navigationClient);
```

### 例示

カスタム `NavigationClient` を提供するエンド ツー エンドの例を確認したい場合は、 [React サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples)を確認してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/performance"} -->
## MSAL.js でのパフォーマンスの測定 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/performance
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: MSAL.js アプリケーションでのトークン取得の認証パフォーマンスとテレメトリを測定および監視する方法について説明します

MSAL.js の認証フローのパフォーマンスを測定するアプリケーションは、手動で行ったり、ライブラリ自体によって実行されるパフォーマンス測定を使用したりできます。 パフォーマンス測定を使用するには、 [テレメトリ構成オプション](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/configuration#telemetry-config-options) でパフォーマンス クライアントを設定し、パフォーマンス コールバックを追加する必要があります。

#### テレメトリ パフォーマンス クライアントを設定する

```javascript
import { PublicClientApplication, BrowserPerformanceClient } from "@azure/msal-browser";

const msalConfig = {
    auth: {
        ...
    },
    cache: {
        ...
    },
    system: {
        ...
    }
}

const msalInstance = new PublicClientApplication({
    ...msalConfig,
    telemetry: {
        client: new BrowserPerformanceClient(msalConfig)
    }
});
msalInstance.initialize();
```

#### パフォーマンス コールバックを追加する

アプリケーションは、ライブラリによって取得されたパフォーマンス測定を受信するコールバックを登録できます。 これらの測定には、最上位レベルの API のエンド ツー エンドの測定値と、重要な内部 API の測定値が含まれます。

**MSFT ファースト パーティ アプリケーションの場合の注意**: このテレメトリをキャプチャするために既にインストルメント化されている `@azure/msal-browser` の内部ビルドを公開します。 詳細については、お問い合わせください。

##### 例

```typescript
const msalInstance = new PublicClientApplication(config);

msalInstance.addPerformanceCallback((events: PerformanceEvent[]) => {
    events.forEach(event => {
        console.log(event);
    });
});
```

イベントの例:

```typescript
const event: PerformanceEvent = {
    correlationId: "aaaa0000-bb11-2222-33cc-444444dddddd",durationMs: 1873,endPageVisibility: "hidden",fromCache: false,name: "acquireTokenSilent",startPageVisibility: "visible",startTimeMs: 1636414041888,success: true,
    silentCacheClientAcquireTokenDurationMs: 0,
    silentRefreshClientAcquireTokenDurationMs: 150,
    silentIframeClientAcquireTokenDurationMs: 0
    cryptoOptsGetPublicKeyThumbprintDurationMs: 200,
    cryptoOptsSignJwtDurationMs: 8,
    clientId: "00001111-aaaa-2222-bbbb-3333cccc4444",
    authority: "https://login.microsoftonline.com/common",
    libraryName: "@azure/msal-browser-1p",
    libraryVersion: "5.0.0",
    appName: "my-application",
    appVersion: "1.0.0"
}
```

`PerformanceEvents`オブジェクトの詳細については、[こちらをご覧ください](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-common/src/telemetry/performance/PerformanceEvent.ts)。 注目すべきプロパティの一覧を次に示します。

| **Property** | タイプ | 説明 |
| --- | --- | --- |
| `name` | `string` | 通常、操作の名前は、最上位レベルの API 名 ( `acquireTokenSilent`、 `acquireTokenByCode`、 `ssoSilent`など) と一致します。 |
| `durationMs` | `number` | 操作のエンド ツー エンドの期間 (ミリ秒単位)。 |
| `success` | `boolean` | 操作が成功したかどうか。 |
| `fromCache` | `boolean` | 操作がキャッシュから結果を取得したかどうか。 |
| `correlationId` | `string` | 操作に使用される関連付け ID (要求ごとに一意であることが望ましい)。 |
| `libraryVersion` | `string` | 操作に使用 MSAL.js のバージョン。 |
| `authority` | `string` | 操作に使用される権限。 |
| `<internalFunctionName>DurationMs` | `number` | 内部操作の時間 (ミリ秒単位)。 |

#### removePerformanceCallback

`addPerformanceCallback` API はコールバック ID を返します。コールバック ID は、アプリケーションが`PublicClientApplication.removePerformanceCallback`に渡して、パフォーマンス イベントの受信からそのコールバックの登録を解除できます。 コールバックが正常に削除されたかどうかを示すブール値が返されます。

##### 例

```typescript
const msalInstance = new PublicClientApplication(config);

const callbackId: string = msalInstance.addPerformanceCallback((events: PerformanceEvent[]) => {
    events.forEach(event => {
        console.log(event);
    });
});

const removed: boolean = msalInstance.removePerformanceCallback(callbackId);
```

#### ブラウザーのパフォーマンスの測定

ブラウザーのパフォーマンス測定は、パフォーマンスのオーバーヘッドが大きいため、既定では無効になっています。 ブラウザーのパフォーマンス タイムラインに報告されるパフォーマンス測定を有効にするアプリケーションでは、次のことが必要です。

1. ブラウザー開発者ツールを開く
    - Edge、Chrome、Firefox のブラウザー: F12 キーを押します
    - Safari: Safari の環境設定 (`Safari Menu`&gt;`Preferences`) に移動し、 `Advanced Tab` を選択して `Show features for web developers`を有効にします。 そのメニューが有効になると、開発者コンソールが表示されます。 `Develop`&gt;`Show Javascript Console`
2. `Session Storage`に移動します。
    - [Edge](https://learn.microsoft.com/ja-jp/microsoft-edge/devtools-guide-chromium/storage/sessionstorage)
    - [クロム](https://developer.chrome.com/docs/devtools/storage/sessionstorage)
    - [Firefox](https://firefox-source-docs.mozilla.org/devtools-user/storage_inspector/local_storage_session_storage)
    - Safariで`Storage`タブに移動し、`Session Storage`を展開します
3. ターゲット ドメインの選択
4. `msal.browser.performance.enabled`キーを`Session Storage`に追加し、その値を `1` に設定し、ページを更新して、ブラウザーのパフォーマンス タイムラインを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/prompt-behavior"} -->
## MSAL.js を使用したプロンプト動作 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/prompt-behavior
- Service: msal / msal-js
- Article date: 2019-04-24
- Summary: JavaScript 用 Microsoft Authentication Library (MSAL.js) を使用してプロンプトの動作をカスタマイズする方法について説明します。

MSAL.js では、ログインまたはトークン要求メソッドの一部としてプロンプト値を渡すことができます。 アプリケーションのシナリオに基づいて、要求**オブジェクト**で prompt パラメーターを設定することで、要求の[Microsoft Entraプロンプト](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_common.html#commonauthorizationurlrequest)動作をカスタマイズできます。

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

次のプロンプト値は、Microsoft ID プラットフォームで認証するときに使用できます。

| パラメーター | Behavior |
| --- | --- |
| `login` | ユーザーがその要求に対して資格情報を入力するように強制し、シングル サインオンを否定します。 |
| `none` | ユーザーに対話型プロンプトが表示されないようにします。 シングル サインオンを使用してサイレント モードで要求を完了できない場合、Microsoft ID プラットフォームは*login\_required*または*interaction\_requiredエラーを*返します。 |
| `consent` | ユーザーがサインインした後に OAuth 同意ダイアログをトリガーし、ユーザーにアプリへのアクセス許可の付与を求めます。 |
| `select_account` | セッション内のすべてのアカウントを一覧表示するアカウント選択エクスペリエンスまたは別のアカウントを完全に選択するオプションを提供することで、シングル サインオンを中断します。 |
| `create` | 外部ユーザーがアカウントを作成できるようにするサインアップ ダイアログをトリガーします。 詳細については、「[セルフサービス サインアップ](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-overview)」を参照してください。 |

MSAL.js は、サポートされていないプロンプト値に対して `invalid_prompt` エラーをスローします。

```console
invalid_prompt_value: Supported prompt values are 'login', 'select_account', 'consent', 'create' and 'none'. Please see here for valid configuration options: https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_common.html#commonauthorizationurlrequest Given value: my_custom_prompt
```

### 既定のプロンプト値

次に、MSAL.js が使用する既定のプロンプト値を示します。

| MSAL.js メソッド | 既定のプロンプト | 許可されるプロンプト |
| --- | --- | --- |
| `loginPopup` | N/a | Any |
| `loginRedirect` | N/a | Any |
| `ssoSilent` | `none` | N/A (無視) |
| `acquireTokenPopup` | N/a | Any |
| `acquireTokenRedirect` | N/a | Any |
| `acquireTokenSilent` | `none` | N/A (無視) |

Note

**プロンプト**はプロトコル レベルのパラメーターであり、必要な認証動作を ID プロバイダーに通知します。 MSAL.js 動作には影響せず、MSAL.js はサービスが最終的に要求を処理する方法を制御できません。 ほとんどの状況では、Microsoft Entra IDは要求を尊重しようとします。 これが不可能な場合は、エラー応答を返すか、指定されたプロンプト値を完全に無視する可能性があります。

### prompt=none を使用する対話型リクエスト

通常、サイレント要求を行う必要がある場合は、サイレント MSAL.js メソッド (`ssoSilent`、`acquireTokenSilent`) を使用し、対話型メソッド (`loginPopup`、`acquireTokenRedirect`) を使用してlogin\_requiredまたはinteraction\_requiredエラーを処理します。

ただし、プロンプト値 `none` を対話型の MSAL.js メソッドと共に使用してサイレント認証を実現できる場合もあります。 たとえば、一部のブラウザーではサードパーティの Cookie 制限があるため、Microsoft Entra IDを使用したアクティブなユーザー セッションにもかかわらず、`ssoSilent`要求は失敗します。 解決策として、`none`などの対話型要求に`loginPopup`プロンプト値を渡すことができます。 MSAL.js はその後、Microsoft Entra ID へのポップアップ ウィンドウを開き、Microsoft Entra ID は既存のセッション Cookie を利用してプロンプト値に従います。 この場合、ユーザーには簡単なポップアップ ウィンドウが表示されますが、資格情報の入力を求めるメッセージは表示されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/redirect-bridge"} -->
## MSAL Browser でリダイレクト ブリッジ ページを設定する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/redirect-bridge
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: Angular、Vite、Webpack、Next.js、Express など、さまざまなフレームワークにわたって MSAL Browser v5 のリダイレクト ブリッジ ページを設定する方法について説明します。

このガイドでは、MSAL Browser v5 で導入されたリダイレクト ブリッジ ページを設定するためのフレームワーク固有の手順について説明します。 リダイレクト ブリッジが必要な理由の背景については、 [v4 から v5 への移行ガイドを](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v4-migration#cross-origin-opener-policy-coop-support)参照してください。

Warning

リダイレクト ブリッジ ページは、ヘッダーと共に提供`Cross-Origin-Opener-Policy`。 ブリッジ ページは、IdP が OAuth フローを完了した後に認証応答を受信する中継局です。 ブリッジ ページに COOP ヘッダーが設定されている場合、ブラウザーは、通信チャネルをメイン アプリケーションに切り替える参照コンテキスト グループスワップを実行します。ブリッジが解決するように設計されている正確な問題を再導入します。

Important

新しいリダイレクト ブリッジ ページを指すように`redirectUri`を更新した後、**Entra ID アプリ**登録のリダイレクト URI も更新[する必要があります](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app#add-a-redirect-uri)。 URI は、パス、プロトコル、ポートなど、 **正確に** 一致する必要があります。 アプリの登録を更新しないと、 `redirect_uri_mismatch` エラーが発生します。

### Angular

1. **リダイレクト ブリッジ コンポーネント (**`src/app/redirect/redirect.component.ts`) を作成します。

```typescript
import { Component, OnInit } from "@angular/core";
import { broadcastResponseToMainFrame } from "@azure/msal-browser/redirect-bridge";

@Component({
    selector: "app-redirect",
    standalone: true,
    template: "<p>Processing authentication...</p>",
})
export class RedirectComponent implements OnInit {
    ngOnInit(): void {
        broadcastResponseToMainFrame().catch((error: Error) => {
            console.error("Error broadcasting response to main frame:", error);
        });
    }
}
```

1. ルーティング構成**に`/redirect`ルートを追加**します。 リダイレクト ルートは`MsalGuard`にある必要があり、リダイレクト ページは、`MsalInterceptor`をトリガーする API 呼び出しを行わない (または MSAL API を呼び出す) ようにする必要があります。

```typescript
import { RedirectComponent } from "./redirect/redirect.component";

const routes: Routes = [
    { path: "redirect", component: RedirectComponent },
    // ... your other routes
];
```

1. **ビルドにコンポーネントが含まれていることを確認します。** Angular ルート コンポーネントを使用する場合、 `angular.json` アセットの変更は必要ありません。Angular CLI によってコンポーネントが自動的にバンドルされます。 ルーティング コンポーネントではなく静的 `redirect.html` を使用する場合は、それを assets 配列に追加します。

```jsonc
// angular.json
{
    "projects": {
        "your-app": {
            "architect": {
                "build": {
                    "options": {
                        "assets": [
                            { "glob": "**/*", "input": "public" },
                            "src/redirect.html" // ← Add redirect bridge page
                        ]
                    }
                }
            }
        }
    }
}
```

>
> **サンプル：**[angular-standalone-sample](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples/angular-standalone-sample) と [angular-modules-sample を](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples/angular-modules-sample)参照してください。

### Vite

Vite では、ビルド出力に別のエントリ ポイントとして `redirect.html` が含まれるように、マルチページ構成が必要です。

1. **`redirect.html` を作成します**（`index.html` の隣のプロジェクト ルート内）:

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Redirect</title>
</head>
<body>
    <p>Processing authentication...</p>
    <script type="module">
        import { broadcastResponseToMainFrame } from "@azure/msal-browser/redirect-bridge";

        broadcastResponseToMainFrame().catch((error) => {
            console.error("Error broadcasting response:", error);
        });
    </script>
</body>
</html>
```

1. **`vite.config.ts`を更新**して、2番目のエントリとしてリダイレクトページを追加します:

```typescript
import { defineConfig } from "vite";
import { resolve } from "path";

export default defineConfig({
    build: {
        rollupOptions: {
            input: {
                main: resolve(__dirname, "index.html"),
                redirect: resolve(__dirname, "redirect.html"), // ← Redirect bridge entry
            },
        },
    },
});
```

開発中 (`vite dev`)、リダイレクト ページは自動的に `/redirect.html`で提供されます。 実稼働ビルドでは、Rollup によって出力ディレクトリに `index.html` と `redirect.html` の両方が出力されます。

>
> **サンプル：**[react-router-sample](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/react-router-sample)、[typescript-sample](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/typescript-sample)、および [b2c-sample](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/b2c-sample) を参照してください。

### Webpack

Webpack には、専用のエントリ ポイントと、リダイレクト ページの `HtmlWebpackPlugin` インスタンスが必要です。

1. **作成`src/redirect.html`**:

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Redirect</title>
</head>
<body>
    <p>Processing authentication...</p>
    <!-- The redirect script bundle will be injected by HtmlWebpackPlugin (see redirect.js entry). -->
</body>
</html>
```

1. **作成 `src/redirect.js`**（Webpack のエントリポイント）:

```javascript
import { broadcastResponseToMainFrame } from "@azure/msal-browser/redirect-bridge";

broadcastResponseToMainFrame().catch((error) => {
    console.error("Error broadcasting response:", error);
});
```

1. **更新`webpack.config.js`**:

```javascript
const HtmlWebpackPlugin = require("html-webpack-plugin");

module.exports = {
    entry: {
        main: "./src/index.js",
        redirect: "./src/redirect.js", // ← Redirect bridge entry
    },
    plugins: [
        new HtmlWebpackPlugin({
            filename: "index.html",
            template: "./src/index.html",
            chunks: ["main"],
        }),
        new HtmlWebpackPlugin({
            filename: "redirect.html",
            template: "./src/redirect.html",
            chunks: ["redirect"], // ← Only include the redirect chunk
        }),
    ],
};
```

### Next.js

Next.js ページは自動的にルートになるため、リダイレクト ブリッジはページ コンポーネントです。 **セットアップは、ページ ルーター**と**アプリ ルーター**の間で異なります。

#### Pages Router (`pages/`)

1. **作成 `pages/redirect.js`**:

```jsx
import { useEffect } from "react";
import { broadcastResponseToMainFrame } from "@azure/msal-browser/redirect-bridge";

export default function Redirect() {
    useEffect(() => {
        broadcastResponseToMainFrame().catch((error) => {
            console.error("Error broadcasting response to main frame:", error);
        });
    }, []);

    return <p>Processing authentication...</p>;
}
```

1. **`MsalProvider`でリダイレクトページを除外する**`_app.js`:

```jsx
// pages/_app.js
import { useRouter } from "next/router";
import { MsalProvider } from "@azure/msal-react";

function MyApp({ Component, pageProps }) {
    const router = useRouter();

    // The redirect page must NOT be wrapped in MsalProvider
    if (router.pathname === "/redirect") {
        return <Component {...pageProps} />;
    }

    return (
        <MsalProvider instance={msalInstance}>
            <Component {...pageProps} />
        </MsalProvider>
    );
}
```

#### アプリ ルーター (`app/`)

1. **`app/redirect/page.js`の作成**— クライアント コンポーネント (`"use client"`) である必要があります。

```jsx
"use client";

import { useEffect } from "react";
import { broadcastResponseToMainFrame } from "@azure/msal-browser/redirect-bridge";

export default function Redirect() {
    useEffect(() => {
        broadcastResponseToMainFrame().catch((error) => {
            console.error("Error broadcasting response to main frame:", error);
        });
    }, []);

    return <p>Processing authentication...</p>;
}
```

1. **ルート レイアウトで `MsalProvider` からリダイレクト ルートを除外します。**`app/layout.js` が子要素を `MsalProvider` で囲む場合は、そのラップ処理をスキップするリダイレクトルート用に別のレイアウトを作成してください。

```jsx
// app/redirect/layout.js — no MsalProvider wrapper
export default function RedirectLayout({ children }) {
    return <>{children}</>;
}
```

これにより、実行前に MSAL が認証応答ハッシュを処理できなくなります。

いずれのルーターにも `next.config.js` 変更は必要ありません。Next.js はページを自動的に処理します。

>
> **サンプル：** ページ ルーターの例については、 [nextjs-sample](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/nextjs-sample) を参照してください。

### Express.js/Node.js バックエンド

Express.js (または静的ファイルを提供する Node.js バックエンド) を使用する場合は、COOP ヘッダー **なしで** リダイレクト ページを提供するようにサーバーを構成します。

```javascript
const express = require("express");
const path = require("path");
const app = express();

// Serve the redirect bridge page WITHOUT COOP headers
app.get("/redirect", (req, res) => {
    res.sendFile(path.join(__dirname, "public", "redirect.html"));
});

// Set COOP headers for all other routes
app.use((req, res, next) => {
    res.setHeader("Cross-Origin-Opener-Policy", "same-origin");
    next();
});

app.use(express.static(path.join(__dirname, "public")));
```

>
> **サンプル：**[HybridSample](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples/HybridSample) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/request-response-object"} -->
## 要求オブジェクトと応答オブジェクト - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/request-response-object
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: 認証フローのカスタマイズに使用できる構成オプションについて説明します

MSAL Browser ライブラリには、認証フローの動作をカスタマイズするために使用できる一連の構成オプションがあります。 これらのオプションの一部は [、 `PublicClientApplication` オブジェクトのコンストラクター](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/configuration)で設定でき、そのほとんどは要求ごとに設定できます。 次の表では、login API と acquireToken API に渡すことができる構成オブジェクトと、応答を表す返されるオブジェクトについて詳しく説明します。

| API | Request オブジェクト | Response オブジェクト |
| --- | --- | --- |
| `acquireTokenPopup` | [PopupRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#popuprequest) | [AuthenticationResult](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#authenticationresult) |
| `acquireTokenRedirect` | [RedirectRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#redirectrequest) | [AuthenticationResult](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#authenticationresult) ( `handleRedirectPromise` 経由) |
| `acquireTokenSilent` | [SilentRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#silentrequest) | [AuthenticationResult](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#authenticationresult) |
| `loginPopup` | [PopupRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#popuprequest) | [AuthenticationResult](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#authenticationresult) |
| `loginRedirect` | [RedirectRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#redirectrequest) | [AuthenticationResult](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#authenticationresult) ( `handleRedirectPromise` 経由) |
| `logoutRedirect` | [EndSessionRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#endsessionrequest) | `void` |
| `logoutPopup` | [EndSessionPopupRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#endsessionpopuprequest) | `void` |
| `ssoSilent` | [SsoSilentRequest](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#ssosilentrequest) | [AuthenticationResult](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#authenticationresult) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/resources-and-scopes"} -->
## リソースとスコープ - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/resources-and-scopes
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: リソースへのアクセスとトークン要求に含まれるスコープについて説明します

Microsoft ID プラットフォームでは、*スコープ中心の*モデルを使用してリソースにアクセスします。 ここでは、*リソース*とは、**アクセス トークン**の受信者 ([MS Graph API](https://learn.microsoft.com/ja-jp/graph/overview)や独自の Web API など) を指し、*スコープ* ("アクセス許可" *とも呼ばれる*) は**、アクセス トークン**が権限を付与するリソースの任意の側面を指します。

**アクセストークン** の要求は、**MSAL.js** では *リソースごと、スコープごと* になるように設計されています。 これは、スコープでリソース**A**に対して要求された`scp1`が存在することを意味します。

- は、スコープ を使用してリソース `scp2` にアクセスするために使用できません。
- は、どのスコープのリソース **B** にもアクセスするために使用できません。

**アクセス トークン**の目的の受信者は、`aud`要求によって表されます。`aud`要求の値がリソース [APP ID URI](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-protected-web-api-app-registration) と一致しない場合、トークンは無効と見なす必要があります。 同様に、 **アクセス トークン** が付与するアクセス許可は、 `scp` 要求によって表されます。 詳細については、「 [アクセス トークン要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens#payload-claims) 」を参照してください。

### 既定のスコープ

既定では、MSAL.js はすべての要求に `openid`、 `profile` 、および `offline_access` スコープを追加します。 これらのスコープは、更新トークンと、アカウント オブジェクトにユーザーの情報を設定するために使用される ID トークン要求を受け取るために必要です。

### 複数のリソースの操作

複数のリソースにアクセスする必要がある場合は、それぞれに対して個別のトークン要求を開始します。

```javascript
// "User.Read" stands as shorthand for "graph.microsoft.com/User.Read"
const graphToken = await msalInstance.acquireTokenSilent({
     scopes: [ "User.Read" ]
});
const customApiToken = await msalInstance.acquireTokenSilent({
     scopes: [ "api://<myCustomApiClientId>/My.Scope" ]
});
```

同じリソースに対して複数のスコープ (MS Graph APIの、`User.Read`、`User.Write``Calendar.Read`要求**できること**に注意してください。

```javascript
const graphToken = await msalInstance.acquireTokenSilent({
     scopes: [ "User.Read", "User.Write", "Calendar.Read" ] // all MS Graph API scopes
});
```

トークン要求で複数のリソース *を誤って* 渡した場合、受け取るトークンは最初のリソースに対してのみ発行されます。

```javascript
// you will only receive a token for MS GRAPH API's "User.Read" scope here
const myToken = await msalInstance.acquireTokenSilent({
     scopes: [ "User.Read", "api://<myCustomApiClientId>/My.Scope" ]
});
```

### 動的スコープと段階的な同意

**Microsoft Entra ID**では、アプリケーション登録に直接設定されたスコープ (*アクセス許可*) は**静的スコープ**と呼ばれます。 コード内でのみ定義されている他のスコープは、 **動的スコープ**と呼ばれます。 これは、**MSAL.jsのログイン** (*loginPopup*、*loginRedirect*) および **acquireToken** (つまり *acquireTokenPopup*、*acquireTokenRedirect*、*acquireTokenSilent*) メソッドに影響**します。 ** 以下を検討してください。

```javascript
 const loginRequest = {
      scopes: [ "openid", "profile", "User.Read" ]
 };
 const tokenRequest = {
      scopes: [ "Mail.Read" ]
 };
 // will return an ID Token and an Access Token with scopes: "openid", "profile" and "User.Read"
 msalInstance.loginPopup(loginRequest);
 // will fail and fallback to an interactive method prompting a consent screen
 // after consent, the received token will be issued for "openid", "profile" ,"User.Read" and "Mail.Read" combined
 msalInstance.acquireTokenSilent(tokenRequest);
```

上記のコード スニペットでは、ユーザーが認証し、スコープがされた **ID トークン**と`User.Read`を受け取ると、同意を求められます。 後で、の`User.Read`を要求した場合、再び同意を求められるわけではありません (つまり、*トークンをサイレントで*取得できます)。

一方、ユーザーは認証段階で`Mail.Read`に同意しなかったため、スコープの`Mail.Read`を要求するときに同意を求められます。 受信したトークンには、(その特定のリソースに対して) 以前に同意したすべてのスコープが含まれるため、 *増分同意*という用語が含まれます。

少し異なるケースを考えてみましょう。

```javascript
 const loginRequest = {
      scopes: [ "openid", "profile", "User.Read" ],
      extraScopesToConsent: [ "api://<myCustomApiClientId>/My.Scope"]
 };
 const tokenRequest = {
      scopes: [ "Mail.Read" ]
 };
 const anotherTokenRequest = {
      scopes: [ "api://<myCustomApiClientId>/My.Scope" ]
 }
 // will return an ID Token and an Access Token with scopes: "openid", "profile" and "User.Read"
 msalInstance.loginPopup(loginRequest);
 // will fail with InteractionRequiredError due to lack of consent for "Mail.Read" scope. You should fallback to an interactive method in this case.
 msalInstance.acquireTokenSilent(tokenRequest);
 // will succeed and return an Access Token with scope "api://<myCustomApiClientId>/My.Scope"
 msalInstance.acquireTokenSilent(anotherTokenRequest);
```

上記のコード スニペットでは、ユーザーが `User.Read` スコープと `api://<myCustomApiClientId>/My.Scope` スコープの両方に同意した場合でも、**リソースごとのスコープ**の原則に従って MS **Graph API**の*アクセス トークン*のみを受け取ります。 ただし、 `api://<myCustomApiClientId>/My.Scope`に既に同意しているため、後でそのリソース/スコープの **アクセス トークン** を *サイレント モード* で取得できます。

### 同意の有効期間

Microsoft Entra IDでは、同意はアプリケーションの有効期間を超えて存続します。 つまり、リソース **のアクセス トークン** を要求すると、その時点で要求されたスコープに関係なく、そのリソースに対して以前に同意したすべてのスコープが返されます。 つまり、今日`User.Read`と`Mail.Read`に同意し、明日アプリケーションの新しいインスタンスを実行して、**アクセストークン**を`User.Read`についてのみ要求した場合でも、**両方の**`User.Read`と`Mail.Read`に対して発行されたトークンを引き続き受け取ることになります。 詳細については、「 [アクセス許可と同意」](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/shr-client-claims"} -->
## カスタム署名付き HTTP 要求要求 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/shr-client-claims
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: MSAL.js で所有証明トークンを使用して、署名済み HTTP 要求 (SHR) にカスタム クライアント要求を追加する方法について説明します

アクセス トークンの Proof-of-Possesion の機能強化として、MSAL Browser はカスタム クライアント要求を `Signed HTTP Request` ( `PoP Token`とも呼ばれます) に挿入する方法を提供します。 これらのカスタム SHR 要求は、 `POP` 認証スキームを使用する任意のトークン要求に追加できます。

MSAL Browser では、最初の`Signed HTTP Request` 要求と競合する可能性があるカスタム要求名を許可するのではなく、のペイロードに特定の形式があることを考えると、カスタム クライアント要求を文字列として渡すことができます。この要求は、`JWT`という要求の値として署名済み HTTP 要求`client_claims`に追加されます。 通常、この文字列はカスタム要求を含むシリアル化されたオブジェクトですが、MSAL は文字列を解析または検証しません。

MSAL が `Signed HTTP Requests` キャッシュしない (アクセス トークン シークレットがキャッシュされ、 `acquireTokenSilent` が呼び出されるたびに SHR ペイロードがビルドされ、Just-In-Time に署名される) 場合、カスタム クライアント要求もキャッシュ **されません** 。 つまり、結果の`acquireTokenSilent`に要求を追加するには、すべての`SignedHTTPRequest`呼び出しにも要求を渡す必要があります。

`Signed HTTP Request`が`PoP Token`としてリソース サーバーに送信されると、リソース サーバーは、署名されたペイロードの検証と、`client_claims`の抽出と解析を行います。

### 使用方法

SHR のカスタム クライアント要求は、 `shrClaims`として任意のトークン要求オブジェクトに渡すことができます。 カスタム SHR 要求はアクセス トークンの所有証明スキームの拡張機能であるため、トークン要求の `authenticationScheme` が `POP`に設定されている場合にのみ使用されることに注意してください。

#### トークン リダイレクト要求の取得の例

```javascript
const popTokenRequest = {
    scopes: ["User.Read"],
    authenticationScheme: msal.AuthenticationScheme.POP,
    resourceRequestMethod: "POST",
    resourceRequestUri: "YOUR_RESOURCE_ENDPOINT",
    shrClaims: "{\"nonce\": \"AQAA123456\",\"local_nonce\": \"AQAA7890\"}"
}
```

要求が構成され、 `POP` が `authenticationScheme`として設定されたら、 `acquireTokenRedirect` MSAL Browser API に送信できます。

```javascript
const response = await myMSALObj.acquireTokenRedirect(popTokenRequest);
```

応答には、`accessToken`を含む `Signed HTTP Request` というプロパティが含まれます。 公開キーを使用して検証すると、SHR の JWT ペイロードは次のようになります。

```javascript
{
    at: ...,
    ts: ...,
    m: "POST",
    u: "YOUR_RESOURCE_ENDPOINT",
    nonce: ...,
    p: ...,
    q: ...,
    client_claims: "{\"nonce\": \"AQAA123456\",\"local_nonce\": \"AQAA7890\"}"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/shr-server-nonce"} -->
## SHR サーバー ナンス - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/shr-server-nonce
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: SHR Server Nonce について学習する

アクセス トークンの Proof-of-Possesion の機能強化として、MSAL Browser は、サーバー生成の署名付きタイムスタンプ ( **サーバー nonce**) を `Signed HTTP Request` ( `PoP Token`とも呼ばれます) に挿入する方法を提供します。 このサーバーで生成された nonce は、 `POP` 認証スキームを使用する任意のトークン要求に追加できます。

[MSAL がキャッシュしない](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/access-token-proof-of-possession.md#bound-access-token)場合`Signed HTTP Requests`サーバーの nonces もキャッシュ**されません**。 つまり、結果の`acquireTokenSilent` オブジェクトにサーバー nonce を追加するには、すべての`SignedHttpRequest`呼び出しにサーバー nonce を渡す必要があります。

`Signed HTTP Request`が`PoP Token`としてリソース サーバーに送信されると、リソース サーバーは、署名されたペイロードの検証と、`shrNonce`の抽出と検証を行います。

### 使用方法

取得すると、SPR のサーバー生成 nonces を任意のトークン要求オブジェクトに`shrNonce`として渡すことができます。 SHR サーバー nonce はアクセス トークンの所有証明スキームの拡張機能であるため、トークン要求の `authenticationScheme` が `POP`に設定されている場合にのみ使用されることに注意してください。

#### トークン取得リクエストの例

```javascript
const popTokenRequest = {
    scopes: ["User.Read"],
    authenticationScheme: msal.AuthenticationScheme.POP,
    resourceRequestMethod: "POST",
    resourceRequestUri: "YOUR_RESOURCE_ENDPOINT",
    shrNonce: "eyJhbGciOiJIUzI1NiIsImtpZCI6IktJRCIsInR5cCI6IkpXVCJ9.eyJ0cyI6IjE2MjU2NzI1MjkifQ.rA5ho63Lbdwo8eqZ_gUtQxY3HaseL0InIVwdgf7L_fc" // Sample Base64URL encoded server nonce value
}
```

要求が構成され、 `POP` が `authenticationScheme`として設定されたら、任意の loginXXX または acquireTokenXXX API に渡すことができます。

```javascript
const response = await myMSALObj.acquireTokenSilent(popTokenRequest);
```

応答には、`accessToken`を含む `Signed HTTP Request` というプロパティが含まれます。 公開キーを使用して検証すると、SHR の JWT ペイロードは次のようになります。

```javascript
{
    at: ...,
    ts: ...,
    m: "POST",
    u: "YOUR_RESOURCE_ENDPOINT",
    nonce: "eyJhbGciOiJIUzI1NiIsImtpZCI6IktJRCIsInR5cCI6IkpXVCJ9.eyJ0cyI6IjE2MjU2NzI1MjkifQ.rA5ho63Lbdwo8eqZ_gUtQxY3HaseL0InIVwdgf7L_fc",
    p: ...,
    q: ...,
    client_claims: "{\"nonce\": \"AQAA123456\",\"local_nonce\": \"AQAA7890\"}"
}
```

### SignedHttpRequest Nonce 属性

PoP トークン要求内で構成できる`shrNonce`値は、`nonce`で返される`SignedHttpRequest`の`AuthenticationResult`属性に割り当てられます。 ただし、SHR 内の `nonce` 属性は、 `shrNonce` 値を使用して手動で構成されていない場合は空になりません。 次の一覧では、`nonce`で`SignedHttpRequest`値が設定されるロジック (優先順位順) について説明します。

1. 認証要求の `shrNonce` が `null` または `undefined`されていない場合、MSAL はその値を SHR の `nonce` プロパティに割り当てます
2. `shrNonce`が`null`または`undefined`の場合、MSAL はランダムな GUID 文字列を生成し、SHR の `nonce` プロパティに割り当てます。

### サーバーナンスの取得

クライアント アプリケーションが最初にサーバー生成 nonce を取得して更新する方法は、クライアント アプリケーションが対話しているリソース サーバーによって異なる場合があります。 MSAL Browser が最適化されているサーバー nonce の取得と更新のフローの概要を次に示します。 nonce 取得フローが異なる場合でも、サーバー nonce は、以下の 「使用法 」セクションの説明に従って、クライアント アプリケーションによるトークン要求に常に手動で追加されます。

#### 初期ナンスの取得

1. サーバーによって生成された nonce を取得する最初の手順は、リソースに対して承認された要求を行います。 この承認された要求では、 `PoP Token` が `Authorization` ヘッダーに追加されますが、 `PoP Token` には有効な nonce は含まれません。

```javascript

let shrNonce = null; // Globally scoped variable

// 1. Configure PoP Token Request without a valid SHR Nonce
const popTokenRequest = {
    scopes: ["User.Read"],
    authenticationScheme: msal.AuthenticationScheme.POP,
    resourceRequestMethod: "POST",
    resourceRequestUri: "YOUR_RESOURCE_ENDPOINT"
    shrNonce: shrNonce // SHR Nonce is invalid as null string at this point
};

 // Get PoP token to make authenticated request
const shr = await publicClientApplication.acquireTokenSilent(popTokenRequest);

// Set up PoP Resource request
const reqHeaders = new Headers();
const authorizationHeader = `PoP ${shr}`;

headers.append("Authorization", authorizationHeader);

const options = {
    method: method,
    headers: headers
};
```

1. 要求が設定され、 `SHR` が Authorization ヘッダーに追加されると、要求がリソースに `POST`されます。 この時点で、 `PoP Token`/`SHR`に有効なサーバー nonce がない場合、リソースは `401 Unauthorized` HTTP エラーで応答する必要があります。このエラーには、最初の有効なサーバー nonce を含む `WWW-Authenticate` ヘッダーがチャレンジの 1 つとして含まれます。

```typescript
// Make call to resource with SHR
return fetch(resourceEndpointData.endpoint, options)
    .then(response => response.json())
    .then(response => {
        // At this point, the response will be a 401 Error, so ignore the success case for now
    })
    .catch(error => {
        // This error will be a `401 Unauthorized` error, containing a WWW-Authenticate header with an error message such as "nonce_missing" or "nonce_malformed"
        // The correct way to handle this scenario is shown in the following step.
});
```

1. MSAL は、上記の `WWW-Authenticate` ヘッダーからサーバー nonce を抽出するために、 `AuthenticationHeaderParser` クラスを公開します。これには、 `getShrNonce` API が含まれています。このクラスには、サーバー nonce が入っている認証ヘッダーからサーバー nonce を解析します。

```typescript
import { PublicClientApplication, AuthenticationHeaderParser } from "@azure/msal-browser";

...

// Make call to resource with SHR
return fetch(resourceEndpointData.endpoint, options)
    .then(response => response.json())
    .then(response => {
        if (response.status === 200 && response.headers.get("Authentication-Info")) {
            // At this point, the response will be a 401 Error, so ignore the success case for now
        }
        // Check if error is 401 unauthorized and WWW-Authenticate header is included
        else if (response.status === 401 && response.headers.get("WWW-Authenticate")) {
            lastResponseHeaders = response.headers;
            const authHeaderParser = new AuthenticationHeaderParser(response.headers);
            shrNonce = authHeaderParser.getShrNonce(); // Null is replaced with valid nonce from WWW-Authenticate header
        } else {
            // Deal with other errors as necessary
        }
    }); 
});
```

#### 有効なナンスの使用と更新

1. `shrNonce`が初めて取得されたので、有効な nonce を含め、`PoP Token`を再度要求でき、承認されたリソース要求を正常に完了できます。 `200 OK`成功した応答には、`nextnonce` チャレンジを持つ `Authentication-Info` ヘッダーが含まれるようになりました。これは、`WWW-Authenticate` ナンス と同じ方法で MSAL によって解析できます。

```typescript
import { PublicClientApplication, AuthenticationHeaderParser } from "@azure/msal-browser";

// 1. Configure PoP Token Request without a valid SHR Nonce
const popTokenRequest = {
    scopes: ["User.Read"],
    authenticationScheme: msal.AuthenticationScheme.POP,
    resourceRequestMethod: "POST",
    resourceRequestUri: "YOUR_RESOURCE_ENDPOINT"
    shrNonce: shrNonce // SHR Nonce is now a valid server-generated nonce
};

 // Get PoP token to make authenticated request
const shr = await publicClientApplication.acquireTokenSilent(popTokenRequest);

// Set up PoP Resource request
const reqHeaders = new Headers();
const authorizationHeader = `PoP ${shr}`;

headers.append("Authorization", authorizationHeader);

const options = {
    method: method,
    headers: headers
};

// Make call to resource with SHR
return fetch(resourceEndpointData.endpoint, options)
    .then(response => response.json())
    .then(response => {
         if (response.status === 200 && response.headers.get("Authentication-Info")) {
             /** NEW **/
            // 200 OK if nonce was valid
            lastResponseHeaders = response.headers;
            const authHeaderParser = new AuthenticationHeaderParser(response.headers);
            shrNonce = authHeaderParser.getShrNonce(); // Previous nonce (possibly expired) is replaced with the nextnonce generated by the server
        }
        // Check if error is 401 unauthorized and WWW-Authenticate header is included
        else if (response.status === 401 && response.headers.get("WWW-Authenticate")) {
           /** SAME AS BEFORE **/
            lastResponseHeaders = response.headers;
            const authHeaderParser = new AuthenticationHeaderParser(response.headers);
            shrNonce = authHeaderParser.getShrNonce(); // Null is replaced with valid nonce from WWW-Authenticate header
        } else {
            // Deal with other errors as necessary
        }
    });
});
```

#### 統合型ナンス取得サイクル

次のスクリプトは、サーバー nonce を継続的に取得および更新する必要がある `PoP Token` 要求を処理するための推奨される方法を提案しています。

```typescript
/**
 * Application script
 */

import { PublicClientApplication, AuthenticationHeaderParser } from "@azure/msal-browser";
const publicClientApplication = new PublicClientApplication(msalConfig);

// Initialize header map to keep track of the "last" response's headers.
let lastResponseHeaders: HttpHeaders = null;
// Call the PoP API endpoint 
const { responseBody, lastResponseHeaders } = await callPopResource(publicClientApplication, resourceEndpointData, lastResponseHeaders);

/**
 * End Application script
 */

/**
 * Source Code: 
 * This method is responsible for getting data from a PoP-protected API. It is called at the bottom of the 
 * demo code in the application script.
 */
const async callPopResource(
    publicClientApplication: PublicClientApplication,
    resourceEndpointData: ResourceEndpointData,
    lastResponseHeaders: HttpHeaders): ResponseBody {
    
    // Get headers from last response's headers
    const headerParser = new AuthenticationHeaderParser(lastResponseHeaders);
    let shrNonce: string | null;
    
    try {
        shrNonce = headerParser.getShrNonce(); // Will return 
    } catch (e) {
        // If the lastResponse headers are null, .getShrNonce will throw (by design)
        shrNonce = null;
    }

    // Build PoP request as usual, adding the server nonce
    const popTokenRequest = {
        account: CURRENT_ACCOUNT,
        scopes: resourceEndpointData.POP_RESOURCE_SCOPES,
        authenticationScheme: AuthenticationScheme.POP,
        resourceRequestUri: resourceEndpointData.RESOURCE_URI,
        resourceRequestMethod: resourceEndpointData.METHOD,
        shrClaims: resourceEndpointData.CUSTOM_CLAIMS_STRING,
        shrNonce: shrNonce || undefined // Will be undefined on the first call, shrNonce should be valid on subsequent calls
    }

    // Get pop token to make authenticated request
    const shr = await publicClientApplication.acquireTokenSilent(popTokenRequest);

    // PoP Resource request
    const reqHeaders = new Headers();
    const authorizationHeader = `PoP ${shr}`; //Create Authorization header

    headers.append("Authorization", authorizationHeader); // Add Authorization header to request headers

    const options = {
        method: method,
        headers: headers
    };

    // Make call to resource with SHR
    return fetch(resourceEndpointData.endpoint, options)
        .then(response => response.json())
        .then(response => {
            if (response.status === 200 && response.headers.get("Authentication-Info")) {
                lastResponseHeaders = response.headers;
                const authHeaderParser = new AuthenticationHeaderParser(response.headers);
                shrNonce = authHeaderParser.getShrNonce(); // Previous nonce (possibly expired) is replaced with the nextnonce generated by the server
            }
            // Check if error is 401 unauthorized and WWW-Authenticate header is included
            else if (response.status === 401 && response.headers.get("WWW-Authenticate")) {
            /** SAME AS BEFORE **/
                lastResponseHeaders = response.headers;
                const authHeaderParser = new AuthenticationHeaderParser(response.headers);
                shrNonce = authHeaderParser.getShrNonce(); // Null is replaced with valid nonce from WWW-Authenticate header
            } else {
                // Deal with other errors as necessary
            }
        });
    });
}
```
<!-- /MSL-PAGE -->
