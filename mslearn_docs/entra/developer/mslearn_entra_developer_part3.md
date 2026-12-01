# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 3)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 24

---

<!-- MSL-PAGE {"url":"entra/identity-platform/custom-extension-tokenissuancestart-setup"} -->
## Azure Functions で OnTokenIssuanceStart イベント用の REST API を作成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-setup
- Service: identity-platform
- Article date: 2025-05-04
- Summary: Azure Functions ライブラリの認証イベント トリガーを使用して、トークン発行開始イベントを使用するトリガー関数を作成する方法について説明します。

::: zone pivot="azure-portal"

この記事では、Azure ポータルでAzure Functionsを使用して、[token 発行開始イベント](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-claims-provider-overview#token-issuance-start-event-listener) を使用して REST API を作成する方法について説明します。 Azure関数アプリと、トークンの追加要求を返すことができる HTTP トリガー関数を作成します。

このビデオでは、カスタム クレーム プロバイダーを使用して外部システムからの要求をセキュリティ トークンMicrosoft Entraマッピングする手順について説明します。

### 前提条件

- [カスタム認証拡張機能の概要](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-overview)で説明されている概念の基本的な理解。
- Azure Functionsを作成できるAzure サブスクリプション。 既存のAzure アカウントをお持ちでない場合は、[無料試用版](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)にサインアップするか、[Visual Studio サブスクリプション](https://visualstudio.microsoft.com/subscriptions/)特典を使用して、[アカウント](https://account.windowsazure.com/Home/Index)を作成します。
- Microsoft Entra ID テナント。 この手順ガイドでは、顧客テナントまたは従業員テナントのいずれかを使用できます。

::: zone-end

::: zone pivot="nuget-library"

この記事では、[Microsoft を使用して、](https://github.com/Azure/azure-sdk-for-net/tree/main/sdk/entra/Microsoft.Azure.WebJobs.Extensions.AuthenticationEvents)[token 発行開始イベント](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-claims-provider-overview#token-issuance-start-event-listener)用の REST API を作成する方法について説明します。Azure。WebJobs.Extensions.AuthenticationEvents NuGet ライブラリを認証用に設定します。 Visual StudioまたはVisual Studio Codeで HTTP トリガー関数を作成し、認証用に構成し、Azure ポータルにデプロイします。この関数は、Azure Functions経由でアクセスできます。

### 前提条件

- [カスタム認証拡張機能の概要](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-overview)で説明されている概念の基本的な理解。
- Azure Functionsを作成できるAzure サブスクリプション。 既存のAzure アカウントをお持ちでない場合は、[無料試用版](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)にサインアップするか、[Visual Studio サブスクリプション](https://visualstudio.microsoft.com/subscriptions/)特典を使用して、[アカウント](https://account.windowsazure.com/Home/Index)を作成します。
- Microsoft Entra ID テナント。 この手順ガイドでは、顧客テナントまたは従業員テナントのいずれかを使用できます。
- 次のいずれかの IDE と構成。
    - Visual Studio に [Visual Studio 用の Azure 開発ワークロード](https://learn.microsoft.com/ja-jp/dotnet/azure/configure-visual-studio) が設定されています。
    - Visual Studio Code、[Azure Functions](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-azurefunctions) 拡張機能が有効になっています。

注

[Microsoft。Azure。WebJobs.Extensions.AuthenticationEvents](https://github.com/Azure/azure-sdk-for-net/tree/main/sdk/entra/Microsoft.Azure.WebJobs.Extensions.AuthenticationEvents) NuGet ライブラリは現在プレビュー段階です。 この記事の手順は変更される可能性があります。 トークン発行開始イベントを実装する一般提供の実装については、Azure ポータルを使用して行うことができます。

::: zone-end

::: zone pivot="azure-portal"

### Azure関数アプリを作成する

Azure ポータルで、HTTP トリガー関数の作成を続行する前に、Azure関数アプリとそれに関連付けられているリソースを作成します。

1. [Azure ポータル](https://portal.azure.com)に少なくとも [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer) および [認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)としてサインインします。
2. Azure ポータル メニューまたは **Home** ページで、**リソースの作成**を選択します。
3. **関数アプリ**を検索して選択し、[**作成**] を選択します。
4. **[関数アプリの作成]** ページで、**[従量課金]** を選択し、**[選択]** を選択します。
5. [ **関数アプリの作成 (従量課金)]** ページの [ **基本** ] タブで、次の表に示すように設定を使用して関数アプリを作成します。

    | 設定 | 提案された値 | 説明 |
    | --- | --- | --- |
    | **Subscription** | あなたのサブスクリプション | 新しい関数アプリを作成するサブスクリプション。 |
    | **[リソース グループ](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/management/overview)** | *myResourceGroup* | 関数アプリを作成する、既存のリソース グループを選ぶか、新しいリソース グループの名前を選びます。 |
    | **関数アプリ名** | グローバルに一意の名前 | 新しい関数アプリを識別する名前。 有効な文字は、`a-z` (大文字と小文字の区別をしない)、`0-9`、および `-`です。 |
    | **コードまたはコンテナー イメージをデプロイする** | Code | コード ファイルまたは Docker コンテナーの発行オプション。 このチュートリアルでは、[ **コード**] を選択します。 |
    | **ランタイム スタック** | .NET | 好みのプログラミング言語。 このチュートリアルでは、**.NET** を選択します。 |
    | **Version** | 8 (LTS) 進行中 | .NET ランタイムのバージョン。 インプロセスは、ポータルで関数の作成と変更ができることを意味します。このガイドでは、これが推奨されます |
    | **Region** | 優先リージョン | 自分の近く、または関数がアクセスできる他のサービスの近くの[リージョン](https://azure.microsoft.com/regions/)を選択します。 |
    | **オペレーティング システム** | Windows | オペレーティング システムは、ランタイム スタックの選択に基づいて、事前に自動的に選択されます。 |

    [Image: 開発環境とテンプレートを選択する方法を示すスクリーンショット。]
6. [ **確認と作成** ] を選択してアプリ構成の選択を確認し、[ **作成**] を選択します。 デプロイには、数分かかります。
7. デプロイが完了したら、[ **リソースに移動** ] を選択して新しい関数アプリを表示します。

### HTTP トリガー関数を作成する

Azure関数アプリが作成されたら、アプリ内に HTTP トリガー関数を作成します。 HTTP トリガーを使用すると、HTTP 要求を使用して関数を呼び出すことができます。これは、Microsoft Entraカスタム認証拡張機能によって参照されます。

1. 関数アプリの **Overview** ページ内で、**Functions** ペインを選択し、**Create in Azure portal** の下にある **Create function** を選択します。
2. [ **関数の作成** ] ウィンドウで、 **HTTP トリガー** 関数の種類を選択し、[ **次へ**] を選択します。
3. **[テンプレートの詳細**] で、[*関数名関数*] プロパティに**「CustomAuthenticationExtensionsAPI**」と入力し、**承認レベル**として **[関数**] を選択します。
4. **を選択して**を作成します。

### 関数を編集する

このコードは、受信 JSON オブジェクトを読み取り、Microsoft Entra ID[JSON オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-claims-provider-reference)を API に送信します。 この例では、関連付け ID の値を読み取ります。 次に、元の`CorrelationId`、Azure関数の`ApiVersion`、Microsoft Entra IDに返される`DateOfBirth`、`CustomRoles`など、カスタマイズされた要求のコレクションが返されます。

1. メニューの [ **開発者**] で、[ **コード + テスト**] を選択します。
2. コード全体を次のスニペットに置き換え、[保存] を選択 **します**。

    ```csharp
    #r "Newtonsoft.Json"
    using System.Net;
    using Microsoft.AspNetCore.Mvc;
    using Microsoft.Extensions.Primitives;
    using Newtonsoft.Json;
    public static async Task<IActionResult> Run(HttpRequest req, ILogger log)
    {
        log.LogInformation("C# HTTP trigger function processed a request.");
        string requestBody = await new StreamReader(req.Body).ReadToEndAsync();
        dynamic data = JsonConvert.DeserializeObject(requestBody);
    
        // Read the correlation ID from the Microsoft Entra request    
        string correlationId = data?.data.authenticationContext.correlationId;
    
        // Claims to return to Microsoft Entra
        ResponseContent r = new ResponseContent();
        r.data.actions[0].claims.CorrelationId = correlationId;
        r.data.actions[0].claims.ApiVersion = "1.0.0";
        r.data.actions[0].claims.DateOfBirth = "01/01/2000";
        r.data.actions[0].claims.CustomRoles.Add("Writer");
        r.data.actions[0].claims.CustomRoles.Add("Editor");
        return new OkObjectResult(r);
    }
    public class ResponseContent{
        [JsonProperty("data")]
        public Data data { get; set; }
        public ResponseContent()
        {
            data = new Data();
        }
    }
    public class Data{
        [JsonProperty("@odata.type")]
        public string odatatype { get; set; }
        public List<Action> actions { get; set; }
        public Data()
        {
            odatatype = "microsoft.graph.onTokenIssuanceStartResponseData";
            actions = new List<Action>();
            actions.Add(new Action());
        }
    }
    public class Action{
        [JsonProperty("@odata.type")]
        public string odatatype { get; set; }
        public Claims claims { get; set; }
        public Action()
        {
            odatatype = "microsoft.graph.tokenIssuanceStart.provideClaimsForToken";
            claims = new Claims();
        }
    }
    public class Claims{
        [JsonProperty(NullValueHandling = NullValueHandling.Ignore)]
        public string CorrelationId { get; set; }
        [JsonProperty(NullValueHandling = NullValueHandling.Ignore)]
        public string DateOfBirth { get; set; }
        public string ApiVersion { get; set; }
        public List<string> CustomRoles { get; set; }
        public Claims()
        {
            CustomRoles = new List<string>();
        }
    }
    ```
3. 上部のメニューから [ **関数 URL の取得**] を選択し、 **URL** 値をコピーします。 この関数 URL は、カスタム認証拡張機能を設定するときに使用できます。

::: zone-end

::: zone pivot="nuget-library"

### Azure Function アプリを作成してビルドする

このステップでは、お使いの IDE を使用して HTTP トリガー関数 API を作成し、必要な NuGet パッケージをインストールし、サンプル コードでコピーします。 プロジェクトをビルドし、関数をローカルで実行して関数の URL を抽出します。

#### アプリケーションを作成する

Azure関数アプリを作成するには、次の手順に従います。

## [Visual Studio](#tab/visual-studio)
1. Visual Studioを開き、**新しいプロジェクトの作成** を選択します。
2. **Azure Functions** を検索して選択し、 **Next** を選択します。
3. *プロジェクトに AuthEventsTrigger* などの名前を付けます。 ソリューション名とプロジェクト名を一致させることをお勧めします。
4. プロジェクトの 場所 を選択します。 **次へ**を選択します。
5. ターゲット フレームワークとして **.NET 8.0 (長期サポート)** を選択します。
6. *[関数*の種類] として **[Http トリガー**] を選択し、その**承認レベル**が *[関数]* に設定されます。 **を選択して**を作成します。
7. **ソリューション エクスプローラー**で、*Function1.cs* ファイルの名前を *AuthEventsTrigger.cs* に変更し、名前変更の提案をそのまま使用します。

## [Visual Studio Code](#tab/visual-studio-code)
1. Visual Studio Codeを開きます。
2. **エクスプローラー** ウィンドウで **[新しいフォルダー]** アイコンを選択し、プロジェクトの新しいフォルダー (*AuthEventsTrigger* など) を作成します。
3. 画面の左側にあるAzure拡張機能アイコンを選択します。 まだサインインしていない場合は、Azure アカウントにサインインします。
4. **Workspace** バーで、**Azure Functions** アイコン &gt;**新しいプロジェクトの作成**を選択します。

    [Image: Visual Studio CodeでAzure関数を追加する方法を示すスクリーンショット。]
5. 上部のバーで、プロジェクトを作成する場所を選択します。
6. 言語として **C#** を選択し、.NET ランタイムとして **.NET 6.0 LTS** を選択します。
7. テンプレートとして **HTTP トリガー** を選択します。
8. プロジェクトの名前 ( *AuthEventsTrigger* など) を指定します。
9. **名前空間として Company.Function** を受け入れ、**AccessRights** を *Function* に設定します。

---

#### NuGet パッケージのインストールとプロジェクトのビルド

プロジェクトを作成したら、必要な NuGet パッケージをインストールし、プロジェクトをビルドする必要があります。

## [Visual Studio](#tab/visual-studio)
1. Visual Studioの上部メニューで、**Project**、**Manage NuGet パッケージ**を選択します。
2. **Browse** タブを選択し、右側のウィンドウで *Microsoft.Azure.WebJobs.Extensions.AuthenticationEvents* を検索して選択します。 **インストール**を選択します。
3. 表示されるポップアップで変更を適用し、承認します。

## [Visual Studio Code](#tab/visual-studio-code)
1. Visual Studio Codeで **Terminal** を開き、プロジェクト フォルダーに移動します。
2. コンソールに次のコマンドを入力して、*Microsoft.Azure.WebJobs.Extensions.AuthenticationEvents* NuGet パッケージをインストールします。

    ```console
    dotnet add package Microsoft.Azure.WebJobs.Extensions.AuthenticationEvents
    ```

---

#### サンプル コードを追加する

関数 API は、トークンに対する追加クレームのソースです。 この記事では、サンプル アプリの値をハードコーディングしています。 運用環境では、外部データ ストアからユーザーに関する情報を取り込むことができます。 既存のプロパティについては、 [WebJobsAuthenticationEventsContext クラス](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.azure.webjobs.extensions.authenticationevents.tokenissuancestart.webjobsauthenticationeventscontext#properties) を参照してください。

*AuthEventsTrigger.cs* ファイルで、ファイルの内容全体を次のコードに置き換えます。

```csharp
using System;
using Microsoft.Azure.WebJobs;
using Microsoft.Extensions.Logging;
using Microsoft.Azure.WebJobs.Extensions.AuthenticationEvents.TokenIssuanceStart;
using Microsoft.Azure.WebJobs.Extensions.AuthenticationEvents;

namespace AuthEventsTrigger
{
    public static class AuthEventsTrigger
    {
        [FunctionName("onTokenIssuanceStart")]
        public static WebJobsAuthenticationEventResponse Run(
            [WebJobsAuthenticationEventsTrigger] WebJobsTokenIssuanceStartRequest request, ILogger log)
        {
            try
            {
                // Checks if the request is successful and did the token validation pass
                if (request.RequestStatus == WebJobsAuthenticationEventsRequestStatusType.Successful)
                {
                    // Fetches information about the user from external data store
                    // Add new claims to the token's response
                    request.Response.Actions.Add(
                        new WebJobsProvideClaimsForToken(
                            new WebJobsAuthenticationEventsTokenClaim("dateOfBirth", "01/01/2000"),
                            new WebJobsAuthenticationEventsTokenClaim("customRoles", "Writer", "Editor"),
                            new WebJobsAuthenticationEventsTokenClaim("apiVersion", "1.0.0"),
                            new WebJobsAuthenticationEventsTokenClaim(
                                "correlationId", 
                                request.Data.AuthenticationContext.CorrelationId.ToString())));
                }
                else
                {
                    // If the request fails, such as in token validation, output the failed request status, 
                    // such as in token validation or response validation.
                    log.LogInformation(request.StatusMessage);
                }
                return request.Completed();
            }
            catch (Exception ex) 
            { 
                return request.Failed(ex);
            }
        }
    }
}
```

#### プロジェクトをローカルで構築して実行する

プロジェクトが作成され、サンプル コードが追加されました。 お使いの IDE を使用して、プロジェクトをローカルでビルドして実行し、ローカル関数の URL を抽出する必要があります。

## [Visual Studio](#tab/visual-studio)
1. 上部のメニューで **[ビルド** ] に移動し、[ **ソリューションのビルド**] を選択します。
2. **F5** キーを押すか、上部のメニューから *AuthEventsTrigger* を選択して関数を実行します。
3. 関数の実行時にポップアップ表示されるターミナルから Function **URL を** コピーします。 これは、カスタム認証拡張機能を設定するときに使用できます。

## [Visual Studio Code](#tab/visual-studio-code)
1. 上部のメニューで、[**実行**] &gt;**[デバッグの開始**] を選択するか**、F5** キーを押して関数を実行します。
2. ターミナルで、表示される **関数の URL を** コピーします。 これは、カスタム認証拡張機能を設定するときに使用できます。

---

### 関数をローカルで実行する (推奨)

Azureにデプロイする前に、関数をローカルでテストすることをお勧めします。 Microsoft Entra ID が REST API に送信する要求を模倣するダミーの JSON 本文を使用できます。 お好みの API テスト ツールを使用して、関数を直接呼び出します。

1. IDE で *local.settings.json* を開き、コードを次の JSON に置き換えます。 ローカル テストの目的で、 `"AuthenticationEvents__BypassTokenValidation"` を `true` に設定できます。

    ```json
    {
      "IsEncrypted": false,
      "Values": {
        "AzureWebJobsStorage": "",
        "AzureWebJobsSecretStorageType": "files",
        "FUNCTIONS_WORKER_RUNTIME": "dotnet",
        "AuthenticationEvents__BypassTokenValidation" : true
      }
    }
    ```
2. 優先する API テスト ツールを使用して、新しい HTTP 要求を作成し、 **HTTP メソッド** を `POST` に設定します。
3. REST API に送信される Microsoft Entra ID のリクエストを模倣する次の JSON 本文を使用します。

    ```json
    {
        "type": "microsoft.graph.authenticationEvent.tokenIssuanceStart",
        "source": "/tenants/aaaabbbb-0000-cccc-1111-dddd2222eeee/applications/00001111-aaaa-2222-bbbb-3333cccc4444",
        "data": {
            "@odata.type": "microsoft.graph.onTokenIssuanceStartCalloutData",
            "tenantId": "aaaabbbb-0000-cccc-1111-dddd2222eeee",
            "authenticationEventListenerId": "11112222-bbbb-3333-cccc-4444dddd5555",
            "customAuthenticationExtensionId": "22223333-cccc-4444-dddd-5555eeee6666",
            "authenticationContext": {
                "correlationId": "aaaa0000-bb11-2222-33cc-444444dddddd",
                "client": {
                    "ip": "127.0.0.1",
                    "locale": "en-us",
                    "market": "en-us"
                },
                "protocol": "OAUTH2.0",
                "clientServicePrincipal": {
                    "id": "aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb",
                    "appId": "00001111-aaaa-2222-bbbb-3333cccc4444",
                    "appDisplayName": "My Test application",
                    "displayName": "My Test application"
                },
                "resourceServicePrincipal": {
                    "id": "aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb",
                    "appId": "00001111-aaaa-2222-bbbb-3333cccc4444",
                    "appDisplayName": "My Test application",
                    "displayName": "My Test application"
                },
                "user": {
                    "companyName": "Casey Jensen",
                    "createdDateTime": "2023-08-16T00:00:00Z",
                    "displayName": "Casey Jensen",
                    "givenName": "Casey",
                    "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
                    "mail": "casey@contoso.com",
                    "onPremisesSamAccountName": "Casey Jensen",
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
4. [ **送信]** を選択すると、次のような JSON 応答が表示されます。

    ```json
    {
        "data": {
            "@odata.type": "microsoft.graph.onTokenIssuanceStartResponseData",
            "actions": [
                {
                    "@odata.type": "microsoft.graph.tokenIssuanceStart.provideClaimsForToken",
                    "claims": {
                        "customClaim1": "customClaimValue1",
                        "customClaim2": [
                            "customClaimString1",
                            "customClaimString2" 
                        ]
                    }
                }
    
            ]
        }
    }
    ```

### 関数をデプロイしてAzureに発行する

この関数は、IDE を使用してAzureにデプロイする必要があります。 関数を発行できるように、Azure アカウントに正しくサインインしていることを確認します。

## [Visual Studio](#tab/visual-studio)
1. ソリューション エクスプローラーでプロジェクトを右クリックし、**Publish** を選択します。
2. **Target** で **Azure** を選択し、 **Next** を選択します。
3. **Azure Function App (Windows)** の**特定のターゲット** を選択し、**Azure Function App (Windows)** を選択してから、**次へ** を選択します。
4. **関数インスタンス**で、[**サブスクリプション名**] ドロップダウンを使用して、新しい関数アプリを作成するサブスクリプションを選択します。
5. 新しい関数アプリを発行する場所を選択し、[ **新規作成**] を選択します。
6. **Function App (Windows)** ページで、次の表に示すように関数アプリの設定を使用し、**Create** を選択します。

    | 設定 | 提案された値 | 説明 |
    | --- | --- | --- |
    | **名前** | グローバルに一意の名前 | 新しい関数アプリを識別する名前。 有効な文字は、`a-z` (大文字と小文字の区別をしない)、`0-9`、および `-`です。 |
    | **Subscription** | あなたのサブスクリプション | 新しい関数アプリが作成されるサブスクリプション。 |
    | **[リソース グループ](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/management/overview)** | *myResourceGroup* | 既存のリソース グループを選択するか、関数アプリを作成する新しいリソース グループに名前を付けます。 |
    | **プランの種類** | 消費量 (サーバーレス) | 関数アプリにどのようにリソースが割り当てられるかを定義するホスティング プラン。 |
    | **場所** | 優先リージョン | 自分の近く、または関数がアクセスできる他のサービスの近くの[リージョン](https://azure.microsoft.com/regions/)を選択します。 |
    | **Azure Storage** | ストレージ アカウント | Functions ランタイムでは、Azureストレージ アカウントが必要です。 [新規] を選択して汎用ストレージ アカウントを構成します。 |
    | **Application Insights** | *既定値* | Azure Monitorの特徴。 これは自動選択です。使用するものを選択するか、新しいものを構成します。 |
7. 関数アプリがデプロイされるまでしばらく待ちます。 ウィンドウが閉じたら、[ **完了]** を選択します。
8. 新しい **発行** ウィンドウが開きます。 上部にある [発行] を選択 **します**。 関数アプリがデプロイされるまで数分待ち、Azure ポータルに表示されます。

## [Visual Studio Code](#tab/visual-studio-code)
1. **Azure**拡張機能アイコンを選択します。 [ **リソース]** で、 **+** アイコンを選択して **リソースを作成します**。
2. Azure で **関数アプリを作成** を選択します。 関数アプリを設定するには、次の設定を使用します。
3. 関数アプリに *AuthEventsTriggerNuGet* などの名前を付けて、 **Enter キー**を押します。
4. **.NET 6 (LTS) In-Process** ランタイム スタックを選択します。
5. 関数アプリの場所 ( *米国東部*など) を選択します。
6. 関数アプリがデプロイされるまで数分待ち、Azure ポータルに表示されます。

---

### Azure関数の認証を構成する

Azure関数の認証を設定するには、次の 3 つの方法があります。

- 環境変数を使用してAzure ポータルで認証を設定する (推奨)
- コードで `WebJobsAuthenticationEventsTriggerAttribute` を使用して認証を設定する
- [Azure アプリ サービスの認証と承認](https://learn.microsoft.com/ja-jp/azure/app-service/configure-authentication-provider-aad?tabs=workforce-tenant)

既定では、コードは環境変数を使用してAzure ポータルで認証用に設定されています。 環境変数を実装する方法を選択するには、次のタブを使用します。または、組み込みの[Azure アプリサービスの認証と承認](https://learn.microsoft.com/ja-jp/azure/app-service/overview-authentication-authorization)を参照してください。 環境変数を設定する場合は、次の値を使用します。

| 名前 | 値 |
| --- | --- |
| *AuthenticationEvents\_\_AudienceAppId* | [トークン発行イベント用のカスタム クレーム プロバイダーの構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-configuration)で設定された、*カスタム認証拡張機能のアプリ ID* |
| *AuthenticationEvents\_\_AuthorityUrl* | • 従業員テナント`https://login.microsoftonline.com/<tenantID>` • 外部テナント `https://<mydomain>.ciamlogin.com/<tenantID>` |
| *AuthenticationEvents\_\_AuthorizedPartyAppId* | `99045fe1-7639-4a75-9d4a-577b6ca3810f` または別の権限を有する当事者 |

## [Azure ポータルで認証を設定する](#tab/azure-portal)
#### 環境変数を使用してAzure ポータルで認証を設定する

1. [Azure ポータル](https://portal.azure.com)に少なくとも [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer) または [認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)としてサインインします。
2. 作成した関数アプリに移動し、[ **設定]** で [ **構成**] を選択します。
3. [ **アプリケーション設定]** で [ **新しいアプリケーション設定** ] を選択し、テーブルとそれに関連付けられている値から環境変数を追加します。
4. [ **保存] を** 選択して、アプリケーション設定を保存します。

## [コードで認証を設定する](#tab/nuget-library)
#### コード内で`WebJobsAuthenticationEventsTriggerAttribute`を使用して認証を設定する

1. IDE で *AuthEventsTrigger.cs* ファイルを開きます。
2. 次のスニペットに示すように、`WebJobsAuthenticationEventsTriggerAttribute`、`AuthorityUrl`、`AudienceAppId`プロパティを含む`AuthorizedPartyAppId`を変更します。

```csharp
    [FunctionName("onTokenIssuanceStart")]
    public static WebJobsAuthenticationEventResponse Run(
        [WebJobsAuthenticationEventsTriggerAttribute(
            AudienceAppId = "Enter custom authentication extension app ID here",
            AuthorityUrl = "Enter authority URI here", 
            AuthorizedPartyAppId = "Enter the Authorized Party App Id here")]WebJobsTokenIssuanceStartRequest request, ILogger log)
```

---

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/custom-extension-troubleshoot"} -->
## カスタム認証拡張機能のトラブルシューティング - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-troubleshoot
- Service: identity-platform
- Article date: 2024-04-10
- Summary: カスタム クレーム プロバイダー API のトラブルシューティングと監視。  ログ記録と Microsoft Entra サインイン ログを使用して、カスタム クレーム プロバイダー API のエラーと問題を見つける方法について説明します。

認証イベントと [カスタム クレーム プロバイダーを](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-claims-provider-overview) 使用すると、外部システムと統合することで、Microsoft Entra 認証エクスペリエンスをカスタマイズできます。 たとえば、カスタム クレーム プロバイダー API を作成し、外部ストアからの要求を含むトークンを受信するように [OpenID Connect アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-configuration) を構成できます。

### エラー時の動作

API 呼び出しが失敗すると、エラーの動作は次のようになります。

- OpenId Connect アプリの場合 - Microsoft Entra ID は、ユーザーをエラーとともにクライアント アプリケーションにリダイレクトします。 トークンは作成されません。
- SAML アプリの場合 - Microsoft Entra ID は、認証エクスペリエンスでユーザーにエラー画面を表示します。 ユーザーはクライアント アプリケーションにリダイレクトされません。

アプリケーションまたはユーザーに送り返されるエラー コードは汎用的です。 トラブルシューティングを行うには、サインイン ログでエラー コードを確認します。

### Logging

カスタム クレーム プロバイダー REST API エンドポイントに関する問題をトラブルシューティングするには、REST API でログ記録を処理する必要があります。 Azure Functions やその他の API 開発プラットフォームには、詳細なログ記録ソリューションが用意されています。 それらのソリューションを使用して、API の動作に関する詳細情報を取得し、API ロジックのトラブルシューティングを行います。

### Microsoft Entra サインイン ログ

REST API ログに加えて [Microsoft Entra サインイン ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-sign-ins) を使用したり、環境診断ソリューションをホストしたりすることもできます。 Microsoft Entra サインイン ログを使用すると、ユーザーのサインインに影響する可能性があるエラーを見つけることができます。Microsoft Entra サインイン ログには、API が Microsoft Entra ID によって呼び出されたときに発生した HTTP 状態、エラー コード、実行時間、再試行回数に関する情報が表示されます。

Microsoft Entra サインイン ログは [Azure Monitor](https://learn.microsoft.com/ja-jp/azure/azure-monitor/) とも統合されます。 アラートと監視を設定し、データを視覚化し、セキュリティ情報イベント管理 (SIEM) ツールと統合できます。 たとえば、エラーの数が選択した特定のしきい値を超えた場合の通知を設定できます。

Microsoft Entraサインイン ログにアクセスするには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. **Entra ID**&gt;**エンタープライズアプリケーション**に移動します。
3. **サインイン ログ** を選択し、次に最新のサインイン ログを選択します。
4. 詳細を確認するには、**認証イベント** タブを選択します。カスタム認証拡張機能の REST API 呼び出しに関する情報が、エラー コードを含めて表示されます。

    [Image: 認証イベント情報を示すスクリーンショット。]

### エラー コードのリファレンス

次の表を使用して、エラー コードを診断します。

| エラー コード | 名前エラー | Description |
| --- | --- | --- |
| 1003000 | EventHandlerUnexpectedError | イベント ハンドラーの処理時に予期しないエラーが発生しました。 |
| 1003001 | CustomExtensionUnexpectedError | カスタム拡張機能 API の呼び出し中に予期しないエラーが発生しました。 |
| 1003002 | CustomExtensionInvalidHTTPStatus | カスタム拡張 API から無効な HTTP 状態コードが返されました。 API から、そのカスタム拡張機能の種類に対して定義されている「受理されました」ステータス コードが返されることを確認します。 |
| 1003003 | CustomExtensionInvalidResponseBody | カスタム拡張機能の応答本文の解析で問題が発生しました。 API 応答本文のスキーマが、そのカスタム拡張機能の種類に対して受け入れ可能であることを確認します。 |
| 1003004 | CustomExtensionThrottlingError | カスタム拡張機能の要求が多すぎます。 この例外は、スロットリングの制限に達したときにカスタム拡張 API 呼び出しに対してスローされます。 |
| 1003005 | CustomExtensionTimedOut | カスタム拡張機能が、許可されたタイムアウト内に応答しませんでした。 カスタム拡張機能の構成済みタイムアウト内に API が応答していることを確認します。 アクセス トークンが無効であることを示している可能性もあります。 REST API を直接呼び出す手順に従います。 |
| 1003006 | CustomExtensionInvalidResponseContentType | カスタム拡張機能の応答コンテンツ タイプが 'application/json' ではありません。 |
| 1003007 | CustomExtensionNullClaimsResponse | カスタム拡張 API が null の要求バッグで応答しました。 |
| 1003008 | CustomExtensionInvalidResponseApiSchemaVersion | カスタム拡張 API が、呼び出されたのと同じ apiSchemaVersion で応答しませんでした。 |
| 1003009 | CustomExtensionEmptyResponse | 予期していないのに、カスタム拡張 API の応答本文が null でした。 |
| 1003010 | CustomExtensionInvalidNumberOfActions | カスタム拡張 API 応答に、そのカスタム拡張機能の種類でサポートされているものとは異なる数のアクションが含まれていました。 |
| 1003011 | CustomExtensionNotFound | イベント リスナーに関連付けられているカスタム拡張機能が見つかりませんでした。 |
| 1003012 | CustomExtensionInvalidActionType | カスタム拡張機能が、そのカスタム拡張機能の種類に対して定義されている無効なアクションの種類を返しました。 |
| 1003014 | CustomExtensionIncorrectResourceIdFormat | カスタム拡張機能のアプリケーション登録マニフェスト内の *identifierUris* プロパティは、"api://{完全修飾ドメイン名}/{appid}" の形式である必要があります。 |
| 1003015 | CustomExtensionDomainNameDoesNotMatch | カスタム拡張機能の targetUrl と resourceId には、同じ完全修飾ドメイン名が必要です。 |
| 1003016 | CustomExtensionResourceServicePrincipalNotFound | カスタム拡張機能の resourceId の appId は、テナント内の実際のサービス プリンシパルに対応している必要があります。 |
| 1003017 | CustomExtensionClientServicePrincipalNotFound | カスタム拡張機能のリソース サービス プリンシパルがテナントに見つかりません。 |
| 1003018 | CustomExtensionClientServiceDisabled | カスタム拡張機能のリソース サービス プリンシパルがテナントで無効になっています。 |
| 1003019 | CustomExtensionResourceServicePrincipalDisabled | カスタム拡張機能のリソース サービス プリンシパルがテナントで無効になっています。 |
| 1003020 | CustomExtensionIncorrectTargetUrlFormat | ターゲット URL の形式が正しくありません。 https で始まる有効な URL である必要があります。 |
| 1003021 | CustomExtensionPermissionNotGrantedToServicePrincipal | サービス プリンシパルには、Microsoft Graph の CustomAuthenticationExtensions.Receive.Payload アプリ ロール (アプリケーションのアクセス許可とも呼ばれます) に関する管理者の同意がありません。これは、アプリがカスタム認証拡張機能の HTTP 要求を受信するために必須です。 |
| 1003022 | CustomExtensionMsGraphServicePrincipalDisabledOrNotFound | MS Graph サービス プリンシパルが無効になっているか、このテナントで見つかりません。 |
| 1003023 | CustomExtensionBlocked | カスタム拡張機能に使用されるエンドポイントは、サービスによってブロックされています。 |
| 1003024 | CustomExtensionResponseSizeExceeded | カスタム拡張機能の応答サイズが上限を超えました。 |
| 1003025 | CustomExtensionResponseClaimsSizeExceeded | カスタム拡張機能応答の要求の合計サイズが上限を超えました。 |
| 1003026 | CustomExtensionNullOrEmptyClaimKeyNotSupported | カスタム拡張 API が、null または空のキーを含む要求で応答しました。 |
| 1003027 | CustomExtensionConnectionError | カスタム拡張 API への接続中にエラーが発生しました。 |

### REST API を直接呼び出してください

REST API は Microsoft Entra アクセス トークンによって保護されています。 次の方法で API をテストできます:

- カスタム認証拡張機能に関連付けられた [アプリケーション登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-configuration#12-grant-admin-consent) を使用したアクセス トークンの取得
- API テスト ツールを使用して API をローカルでテストします。

## [APIテストツール](#tab/api-testing-tools)
1. ローカルでの開発やテストを行うには、*local.settings.json* を開き、その中のコードを以下の JSON に置き換えてください:

    ```json
    {
      "IsEncrypted": false,
      "Values": {
        "AzureWebJobsStorage": "",
        "AzureWebJobsSecretStorageType": "files",
        "FUNCTIONS_WORKER_RUNTIME": "dotnet",
        "AuthenticationEvents__BypassTokenValidation" : false
      }
    }
    ```

    Note

    [Microsoft.Azure.WebJobs.Extensions.AuthenticationEvents](https://github.com/Azure/azure-sdk-for-net/tree/main/sdk/entra/Microsoft.Azure.WebJobs.Extensions.AuthenticationEvents) NuGet パッケージを使用した場合は、ローカル テストの目的で `"AuthenticationEvents__BypassTokenValidation" : true` を必ず設定してください。
2. 優先する API テスト ツールを使用して、新しい HTTP 要求を作成し、 **HTTP メソッド** を `POST` に設定します。
3. Microsoft Entra ID から REST API に送信される要求を模倣する次の JSON 本文を使用します。

    ```json
    {
        "type": "microsoft.graph.authenticationEvent.tokenIssuanceStart",
        "source": "/tenants/aaaabbbb-0000-cccc-1111-dddd2222eeee/applications/00001111-aaaa-2222-bbbb-3333cccc4444",
        "data": {
            "@odata.type": "microsoft.graph.onTokenIssuanceStartCalloutData",
            "tenantId": "aaaabbbb-0000-cccc-1111-dddd2222eeee",
            "authenticationEventListenerId": "11112222-bbbb-3333-cccc-4444dddd5555",
            "customAuthenticationExtensionId": "22223333-cccc-4444-dddd-5555eeee6666",
            "authenticationContext": {
                "correlationId": "aaaa0000-bb11-2222-33cc-444444dddddd",
                "client": {
                    "ip": "127.0.0.1",
                    "locale": "en-us",
                    "market": "en-us"
                },
                "protocol": "OAUTH2.0",
                "clientServicePrincipal": {
                    "id": "aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb",
                    "appId": "00001111-aaaa-2222-bbbb-3333cccc4444",
                    "appDisplayName": "My Test application",
                    "displayName": "My Test application"
                },
                "resourceServicePrincipal": {
                    "id": "aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb",
                    "appId": "00001111-aaaa-2222-bbbb-3333cccc4444",
                    "appDisplayName": "My Test application",
                    "displayName": "My Test application"
                },
                "user": {
                    "companyName": "Casey Jensen",
                    "createdDateTime": "2023-08-16T00:00:00Z",
                    "displayName": "Casey Jensen",
                    "givenName": "Casey",
                    "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
                    "mail": "casey@contoso.com",
                    "onPremisesSamAccountName": "Casey Jensen",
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

    Tip

    Microsoft Entra IDから取得したアクセス トークンを使用している場合は、[**承認**] を選択し、[**ベアラー トークン**] を選択し、Microsoft Entra IDから受け取ったアクセス トークンを貼り付けます。
4. [ **送信]** を選択すると、次のような JSON 応答が表示されます。

    ```json
    {
        "data": {
            "@odata.type": "microsoft.graph.onTokenIssuanceStartResponseData",
            "actions": [
                {
                    "@odata.type": "microsoft.graph.tokenIssuanceStart.provideClaimsForToken",
                    "claims": {
                        "customClaim1": "customClaimValue1",
                        "customClaim2": [
                            "customClaimString1",
                            "customClaimString2" 
                        ]
                    }
                }
    
            ]
        }
    }
    ```

## [アクセス トークンを取得する](#tab/obtain-an-access-token)
アクセス トークンを取得したら、それを HTTP `Authorization` ヘッダーを渡します。 アクセス トークンを取得するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. **Entra ID**&gt;**アプリ登録**に移動します。
3. 以前に*トークン発行イベント用のカスタム要求プロバイダーの設定*で構成した[Azure Functions 認証イベント API](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-configuration#step-1-register-a-custom-authentication-extension)のアプリ登録を選択します。
4. [アプリケーション ID を](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-configuration#12-grant-admin-consent)コピーします。
5. アプリ シークレットを作成していない場合は、次の手順に従います。

    1. **[証明書とシークレット**&gt;**クライアント シークレット**&gt;**新しいクライアント シークレット**を選択します。
    2. クライアント シークレットの説明を追加します。
    3. シークレットの有効期限を選択するか、カスタムの有効期間を指定します。
    4. **追加**を選択します。
    5. クライアント アプリケーション コードで使用する **シークレットの値** を記録します。 このページからの移動後は、このシークレットの値は "二度と表示されません"。
6. メニューから [API の **公開** ] を選択し、 **アプリケーション ID URI** の値をコピーします。 たとえば、`api://contoso.azurewebsites.net/aaaabbbb-0000-cccc-1111-dddd2222eeee` のようにします。
7. 任意の API テスト ツールを開き、新しい HTTP クエリを作成します。
8. **HTTP メソッド**を`POST`に変更します。
9. 次の URL を入力します。 テナントIDを`{tenantID}`に置き換えてください。

    ```http
    https://login.microsoftonline.com/{tenantID}/oauth2/v2.0/token
    ```
10. [**本文**] で **form-data** を選択し、次のキーを追加します。

    | Key | Value |
    | --- | --- |
    | `grant_type` | `client_credentials` |
    | `client_id` | アプリケーションの **クライアント ID** 。 |
    | `client_secret` | アプリケーションの **クライアント シークレット** 。 |
    | `scope` | **アプリケーションのアプリケーション ID URI を**指定し、`.default`を追加します。 たとえば、`api://contoso.azurewebsites.net/aaaabbbb-0000-cccc-1111-dddd2222eeee/.default` のように指定します。 |
11. HTTP クエリを実行し、`access_token` を https://jwt.ms Web アプリにコピーします。
12. `iss`と[、API で構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-configuration#step-4-protect-your-azure-function)した発行者名を比較します。
13. `aud`と[、API で構成した](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-configuration#step-4-protect-your-azure-function)クライアント ID を比較します。

---

### 一般的なパフォーマンスの大幅な向上

最も一般的な問題の 1 つは、カスタム クレーム プロバイダー API が 2 秒以内に応答しないでタイムアウトになることです。 REST API が後続の再試行で応答しない場合、認証は失敗します。 REST API のパフォーマンスを向上させるには、以下の推奨事項に従います。

1. API がダウンストリーム API にアクセスする場合は、すべての実行で新しいトークンを取得する必要はなくなるように、これらの API の呼び出しに使用されるアクセス トークンをキャッシュします。
2. パフォーマンスの問題は、多くの場合、ダウンストリーム サービスに関連しています。 ログ記録を追加します。これにより、ダウンストリーム サービスへの呼び出しの処理時間が記録されます。
3. クラウド プロバイダーを使用して API をホストしている場合は、API を常に "ウォーム" に保つホスティング プランを使用します。 Azure Functions の場合は、 [Premium プランまたは専用プラン](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-scale)を使用できます。
4. 認証の[自動統合テストを実行](https://learn.microsoft.com/ja-jp/entra/identity-platform/test-automate-integration-testing)します。 API テスト ツールを使用して、API のパフォーマンスのみをテストすることもできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/custom-rbac-for-developers"} -->
## アプリケーション開発者向けのカスタム ロールベースのアクセス制御 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-rbac-for-developers
- Service: identity-platform
- Article date: 2023-01-06
- Summary: カスタム RBAC とは何か、およびアプリケーションに実装することが重要な理由について説明します。

ロールベースのアクセス制御 (RBAC) を使用すると、特定のユーザーまたはグループがリソースにアクセスして管理するための特定のアクセス許可を持つことができます。 アプリケーション RBAC は [、Azure ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/overview) と [Microsoft Entra ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/custom-overview#understand-azure-ad-role-based-access-control)とは異なります。 Azure カスタム ロールと組み込みロールはどちらも Azure RBAC の一部であり、Azure リソースの管理に使用されます。 Microsoft Entra RBAC は、Microsoft Entra リソースを管理するために使用されます。 この記事では、アプリケーション固有の RBAC について説明します。 アプリケーション固有の RBAC の実装の詳細については、「 [アプリケーションにアプリ ロールを追加し、トークンで受け取る方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)」を参照してください。

### ロールの定義

RBAC は、アプリケーションで承認を適用するための一般的なメカニズムです。 組織が RBAC を使用する場合、アプリケーション開発者は、個々のユーザーまたはグループを承認するのではなく、ロールを定義します。 管理者は、さまざまなユーザーとグループにロールを割り当てて、コンテンツと機能にアクセスできるユーザーを制御できます。

RBAC は、アプリケーション開発者がリソースとその使用状況を管理するのに役立ちます。 RBAC を使用すると、アプリケーション開発者は、ユーザーがアクセスできるアプリケーションの領域を制御することもできます。 管理者は、ユーザー *割り当て必須* プロパティを使用して、アプリケーションにアクセスできるユーザーを制御できます。 開発者は、アプリケーション内の特定のユーザーと、アプリケーション内でユーザーが実行できる操作を考慮する必要があります。

アプリケーション開発者は、まず、Microsoft Entra 管理センターのアプリケーションの登録セクション内にロール定義を作成します。 ロール定義には、そのロールに割り当てられているユーザーに返される値が含まれます。 開発者は、この値を使用してアプリケーション ロジックを実装し、ユーザーがアプリケーションで実行できることとできないことを判断できます。

### RBAC オプション

アプリケーションにロールベースのアクセス制御承認を含める場合は、次のガイダンスを適用する必要があります。

- アプリケーションの承認ニーズに必要なロールを定義します。
- 認証されたユーザーに関連するロールを適用、格納、および取得します。
- 現在のユーザーに割り当てられているロールに基づいて、アプリケーションの動作を決定します。

ロールが定義されると、Microsoft ID プラットフォームでは、認証されたユーザーのロール情報の適用、格納、取得に使用できるいくつかの異なるソリューションがサポートされます。 これらのソリューションには、アプリ ロール、Microsoft Entra グループ、ユーザー ロール情報のカスタム データストアの使用が含まれます。

開発者は、ロールの割り当てをアプリケーションのアクセス許可として解釈する方法について、独自の実装を柔軟に提供できます。 このアクセス許可の解釈では、アプリケーションまたは関連するライブラリのプラットフォームによって提供されるミドルウェアやその他のオプションを使用できます。 通常、アプリケーションはユーザー ロール情報を要求として受け取り、それらの要求に基づいてユーザーのアクセス許可を決定します。

#### アプリの役割

Microsoft Entra ID を使用すると、アプリケーションの [アプリ ロールを定義](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps) し、それらのロールをユーザーや他のアプリケーションに割り当てることができます。 ユーザーまたはアプリケーションに割り当てるロールは、アプリケーション内のリソースと操作へのアクセスレベルを定義します。

認証されたユーザーまたはアプリケーションに対して Microsoft Entra ID がアクセス トークンを発行すると、アクセス トークンの [`roles`](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-token-claims-reference#payload-claims) 要求にエンティティ (ユーザーまたはアプリケーション) を割り当てたロールの名前が含まれます。 要求でそのアクセス トークンを受け取る Web API などのアプリケーションは、 `roles` 要求の値に基づいて承認の決定を行うことができます。

#### グループ

開発者は [、Microsoft Entra グループ](https://learn.microsoft.com/ja-jp/entra/fundamentals/concept-learn-about-groups) を使用してアプリケーションに RBAC を実装することもできます。この場合、特定のグループ内のユーザーのメンバーシップはロール メンバーシップとして解釈されます。 組織がグループを使用する場合、トークンには [グループ要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-token-claims-reference#payload-claims)が含まれます。 グループ要求は、テナント内のユーザーの割り当てられたすべてのグループの識別子を指定します。

Von Bedeutung

グループを使用する場合、開発者は [超過分](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-token-claims-reference#payload-claims)要求の概念を認識する必要があります。 既定では、ユーザーが超過分の制限を超えるメンバーである場合 (SAML トークンの場合は 150、JWT トークンの場合は 200、暗黙的フローを使用する場合は 6)、Microsoft Entra ID はトークンにグループ要求を出力しません。 代わりに、トークンのコンシューマーが Microsoft Graph API にクエリを実行してユーザーのグループ メンバーシップを取得する必要があることを示す "超過分要求" がトークンに含まれています。 超過分の要求の操作の詳細については、「 [アクセス トークンの要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-token-claims-reference)」を参照してください。 アプリケーションに割り当てられているグループのみを出力できますが、 [グループベースの割り当て](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/assign-user-or-group-access-portal) には Microsoft Entra ID P1 または P2 エディションが必要です。

#### カスタム データ ストア

アプリ ロールとグループの両方に、ユーザーの割り当てに関する情報が Microsoft Entra ディレクトリに格納されます。 開発者が使用できるユーザー ロール情報を管理するもう 1 つのオプションは、カスタム データ ストア内のディレクトリの外部に情報を保持することです。 たとえば、SQL データベース、Azure Table Storage、または Azure Cosmos DB for Table などです。

カスタム ストレージを使用すると、開発者はロールをユーザーに割り当てる方法とその表現方法をカスタマイズして制御できます。 ただし、柔軟性が高いほど、より多くの責任も生まれます。 たとえば、現在、Microsoft Entra ID から返されるトークンにこの情報を含めるメカニズムはありません。 ロール情報がカスタム データ ストアに保持されている場合、アプリケーションはロールを取得する必要があります。 通常、ロールの取得は、アプリケーションの開発に使用されているプラットフォームで使用できるミドルウェアで定義された拡張ポイントを使用して行われます。 開発者は、カスタム データ ストアを適切にセキュリティで保護する必要があります。

### アプローチを選択する

一般に、アプリ ロールが推奨されるソリューションです。 アプリ ロールは最も単純なプログラミング モデルを提供し、RBAC 実装の目的です。 ただし、特定のアプリケーション要件は、別のアプローチがより優れたソリューションであることを示している可能性があります。

開発者は、アプリ ロールを使用して、ユーザーがアプリケーションにサインインできるか、アプリケーションが Web API のアクセス トークンを取得できるかを制御できます。 アプリ ロールは、開発者がアプリケーションで承認のパラメーターを記述および制御する場合に、Microsoft Entra グループよりも優先されます。 たとえば、承認にグループを使用するアプリケーションは、グループ識別子と名前の両方が異なる可能性があり、次のテナントで中断します。 アプリ ロールを使用するアプリケーションは安全なままです。

承認にはアプリロールまたはグループを使用できますが、それらの主な違いは、特定のシナリオに最適なソリューションに影響を与える可能性があります。

| - | アプリ ロール | Microsoft Entra グループ | カスタム データ ストア |
| --- | --- | --- | --- |
| **プログラミング モデル** | **最も単純です**。 これらはアプリケーションに固有であり、アプリケーションの登録で定義されます。 これらはアプリケーションと共に移動します。 | **より複雑です**。 グループ識別子はテナントによって異なり、超過分の要求を考慮する必要がある場合があります。 グループは、アプリケーションに固有のものではなく、Microsoft Entra テナントに固有のものです。 | **最も複雑です**。 開発者は、ロール情報を格納および取得する手段を実装する必要があります。 |
| **ロールの値は Microsoft Entra テナント間で静的です** | イエス | いいえ | 実装によって異なります。 |
| **ロール値は複数のアプリケーションで使用できます** | いいえ (各アプリケーションの登録でロールの構成が重複していない場合)。 | イエス | イエス |
| **ディレクトリ内に格納されている情報** | イエス | イエス | いいえ |
| **情報はトークンを介して配信されます** | はい (ロール要求) | はい (超過分の場合は、 *実行時にグループ要求* を取得する必要がある場合があります) | いいえ (カスタム コードを使用して実行時に取得されます)。 |
| **有効期間**。 | ディレクトリ内のアプリケーション登録に存在します。 アプリケーションの登録が削除されると削除されます。 | ディレクトリ内に存在します。 アプリケーションの登録が削除された場合でも、そのまま残ります。 | カスタム データ ストアに存在します。 アプリケーションの登録に関連付けされていません。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/delegated-access-primer"} -->
## Microsoft ID プラットフォームでの委任されたアクセスのシナリオ - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/delegated-access-primer
- Service: identity-platform
- Article date: 2024-11-07
- Summary: Microsoft ID プラットフォーム エンドポイントで委任されたアクセスを使用するタイミングと方法について説明します。

ユーザーがアプリにサインインし、アプリを使用して Microsoft Graph などの他のリソースにアクセスするときには、まず、ユーザーの代わりにアプリから、このリソースにアクセスするためのアクセス許可を要求する必要があります。 この一般的なシナリオは、委任されたアクセスと呼ばれます。

### 委任されたアクセスを使用する必要がある理由

ユーザーはクラウド サービスから自分のデータにアクセスするために、異なるアプリケーションを使用することがよくあります。 たとえば、OneDrive に格納されているファイルを、お気に入りの PDF リーダー アプリケーションを使用して表示したい場合があります。 もう 1 つの例は、要求のレビュー担当者を簡単に選択できるように同僚に関する共有情報を取得する場合がある、会社の基幹業務アプリケーションが挙げられます。 そうした場合、クライアント アプリケーション、PDF リーダー、または会社の要求承認ツールが、アプリケーションにサインインしたユーザーの代わりにこのデータにアクセスすることの承認を受ける必要があります。

サインインしているユーザーが、アクセスできる自分自身のリソースやリソースを操作できるようにするときは必ず、委任されたアクセスを使用します。 組織全体のポリシーを設定する管理者であっても、受信トレイのメールを削除するユーザーであっても、ユーザー アクションを伴うすべてのシナリオで、委任されたアクセスを使用する必要があります。

[Image: 委任されたアクセスのシナリオを表す図を示します。]

その一方、委任されたアクセスは、自動化など、サインインしたユーザーがいない状態で実行する必要があるシナリオには、通常は適さない選択肢です。 また、データ損失防止やバックアップなど、多くのユーザーのリソースにアクセスする必要のあるシナリオには適さない選択肢である場合があります。 これらの種類の操作には、[アプリケーション専用アクセス](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)の使用を検討してください。

### クライアント アプリとしてのスコープの要求

アクセスするリソース アプリについての特定のスコープ、またはスコープのセットを付与するように、アプリからユーザーに依頼する必要があります。 スコープは、委任されたアクセス許可とも呼ばれます。 これらのスコープは、ユーザーの代わりにアプリで実行したいリソースや操作について記述するものです。 たとえば、最近受信したメール メッセージやチャット メッセージの一覧をアプリで表示する場合は、Microsoft Graph の `Mail.Read` スコープと `Chat.Read` スコープに同意するようユーザーに求めることができます。

アプリからスコープを要求されたら、ユーザーまたは管理者が、要求されたアクセスを付与する必要があります。 Outlook.com や Xbox Live のアカウントなど、Microsoft アカウントを持っているコンシューマー ユーザーは、いつでも自分自身のためにスコープを付与できます。 Microsoft Entra アカウントを持っている組織のユーザーは、組織の設定に応じて、スコープを付与できる場合とできない場合があります。 組織のユーザーがスコープに直接同意できない場合、ユーザーが組織の管理者に、同意するよう依頼する必要があります。

常に最小限の特権の原則に従ってください。アプリで必要でないスコープは要求しないでください。 この原則に従えば、アプリが侵害された場合のセキュリティ リスクを限定するのに役立ち、管理者がアプリにアクセスを付与しやすくなります。 たとえば、アプリで必要なのはユーザーが属するチャットを一覧表示することだけで、チャット メッセージ自体を表示する必要がない場合は、Microsoft Graph のスコープとして `Chat.Read` ではなく、より制限の多い `Chat.ReadBasic` を要求する必要があります。 openID スコープの詳細については、[OpenID スコープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc)に関するページを参照してください。

### リソース サービス用のスコープの設計と発行

API を構築しようとしていて、委任されたアクセスをユーザーに代わって許可したい場合は、他のアプリから要求できるスコープを作成する必要があります。 これらのスコープでは、クライアントから使用できるアクションまたはリソースを記述する必要があります。 スコープの設計時には、開発者のシナリオを考慮に入れる必要があります。

### 自己トークン

このシナリオでは、次のようになります。

- リソース アプリケーションとクライアント アプリケーションは同じです。
- アプリケーションに Web API が登録されていません。
- アプリケーションが自身を公開する委任されたアクセス許可のトークンを要求しています

このトークン要求に対する同意は必要はなく、表示もされません。 さらに、テナント内で作成され、自身にトークンを要求するアプリは、プロファイル データへのアクセス権を既に持っていると推論でき、プロファイル アクセスが自動的に付与されます。

### 委任されたアクセスはどのように機能するか

委任されたアクセスについて最も重要なのは、クライアント アプリとサインインしているユーザーの両方が適切に承認される必要があることです。 スコープの付与では不十分です。 クライアント アプリに適切なスコープがないか、ユーザーがリソースの読み取りまたは変更のために十分な権限を持っていないか、どちらの場合も呼び出しが失敗します。

- **クライアント アプリの承認** - クライアント アプリの承認は、スコープを付与することで行われます。 ユーザーまたは管理者が、何らかのリソースにアクセスするためのスコープをクライアント アプリに付与すると、その許可は Microsoft Entra ID に記録されます。 適切なユーザーの代わりにリソースにアクセスするためにクライアントによって要求される、委任されたすべてのアクセス トークンの `scp` 要求には、それらのスコープの要求値が含まれます。 リソース アプリではこの要求を調べて、その呼び出しの正しいスコープがクライアント アプリに付与されているかどうかを特定します。
- **ユーザーの承認** - ユーザーの承認は、呼び出そうとしているリソースによって行われます。 リソース アプリでは、ユーザー承認のために 1 つ以上のシステムを使用できます。[ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-rbac-for-developers)、所有権/メンバーシップ関係、アクセス制御リスト、その他の確認などです。 たとえば Microsoft Entra ID では、組織のアプリケーションを削除することをユーザーに許可する前に、そのユーザーがアプリの管理ロールまたは一般管理者ロールに割り当てられていることを確認します。しかしまた、すべてのユーザーが、自分が所有するアプリケーションを削除できます。 同様に、SharePoint Online サービスでは、ファイルを開くことをユーザーに許可する前に、そのユーザーがファイルに対する適切な所有者または閲覧者の権限を持っていることを確認します。

### 委任されたアクセスの例 - Microsoft Graph から OneDrive

次の例を確認してください。

Alice は、クライアント アプリを使用して、リソース API の Microsoft Graph によって保護されているファイルを開こうとしています。 ユーザーの承認については、OneDrive サービスによって、そのファイルが Alice のドライブに格納されているかどうかが調べられます。 別のユーザーのドライブに格納されている場合、Alice には他のユーザーのドライブを読み取る権限がないため、Alice の要求は未承認として OneDrive に拒否されます。

クライアント アプリの承認については、呼び出しを行うクライアントに、サインインしているユーザーの代わりの `Files.Read` スコープが付与されているかどうかが、OneDrive によって調べられます。 この場合、サインインしているユーザーは Alice です。 Alice のためにアプリに `Files.Read` が付与されていない場合、この要求も OneDrive によって失敗とされます。

| GET /drives/{id}/files/{id} | クライアント アプリに Alice の`Files.Read`スコープが付与された | クライアント アプリに Alice の`Files.Read`スコープが付与されなかった |
| --- | --- | --- |
| ドキュメントは Alice の OneDrive にあります。 | 200 - アクセスが付与されます。 | 403 - 承認されません。 Alice (またはその管理者) は、ファイルの読み取りをこのクライアントに許可していません。 |
| ドキュメントは別のユーザーの OneDrive にあります\*。 | 403 - 承認されません。 Alice にはこのファイルを読み取る権限がありません。 クライアントに `Files.Read` が付与されている場合でも、Alice のために操作する場合は拒否される必要があります。 | 403 - 承認されません。 Alice にはこのファイルを読み取る権限がありません。また、クライアントには、Alice がアクセス権を持っているファイルの読み取りも許可されません。 |

示した例は、委任された承認の例を示すために簡略化されています。 運用中の OneDrive サービスでは、共有ファイルなど、他の多くのアクセス シナリオがサポートされています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/deploy-web-app-authentication-pipeline"} -->
## パイプラインで App Service 認証を使用して Web アプリをデプロイする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/deploy-web-app-authentication-pipeline
- Service: identity-platform
- Article date: 2023-07-17
- Summary: Azure Pipelines でパイプラインを設定して、Web アプリをビルドして Azure にデプロイし、Azure App Service の組み込み認証を有効にする方法について説明します。 この記事では、Azure リソースの構成、Web アプリケーションのビルドとデプロイ、Microsoft Entra アプリの登録の作成、および Azure Pipelines を使用した App Service の組み込み認証の構成を行う手順について説明します。

この記事では、[Azure Pipelines](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/) でパイプラインを設定して、Web アプリをビルドして Azure にデプロイし、[Azure App Service の組み込み認証](https://learn.microsoft.com/ja-jp/azure/app-service/overview-authentication-authorization)を有効にする方法について説明します。

次の方法について学習します。

- Azure Pipelines でスクリプトを使用して Azure リソースを構成する
- Azure Pipelines を使用して Web アプリケーションをビルドし、App Service にデプロイする
- Azure Pipelines でMicrosoft Entra アプリの登録を作成する
- Azure Pipelines で App Service の組み込み認証を構成する。

### [前提条件]

- アクティブなサブスクリプションを持つ Azure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- Azure DevOps 組織。 [無料で作成できます](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/get-started/pipelines-sign-up)。
    - Microsoft でホストされるエージェントを使用するには、Azure DevOps 組織が Microsoft でホストされている並列ジョブにアクセスできる必要があります。 [並列ジョブを確認し、無料付与を要求する](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/troubleshooting/troubleshooting#check-for-available-parallel-jobs)。
- Microsoft Entra [テナント](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)。
- [GitHub アカウント](https://github.com)と Git の[ローカル セットアップ](https://docs.github.com/en/get-started/quickstart/set-up-git)。
- [.NET 6.0 SDK](https://dotnet.microsoft.com/download/dotnet) の最小要件。

### サンプル ASP.NET Core Web アプリを作成する

サンプル アプリを作成し、GitHub リポジトリにプッシュします。

#### GitHub でリポジトリを作成してクローンする

GitHub で[新しいリポジトリを作成](https://docs.github.com/en/get-started/quickstart/create-a-repo?tool=webui)し、"PipelinesTest" のような名前を指定します。 これを**プライベート**に設定し、 を含む `.gitignore template: VisualStudio` ファイルを追加します。

ターミナル ウィンドウを開き、現在の作業ディレクトリをクローンしたディレクトリの場所に変更します。

```
cd c:\temp\
```

次のコマンドを入力して、リポジトリをクローンします。

```
git clone https://github.com/YOUR-USERNAME/PipelinesTest
cd PipelinesTest
```

#### ASP.NET Core Web アプリを作成する

1. 自分のマシンでターミナル ウィンドウを開き、作業ディレクトリに移動します。 [dotnet new webapp](https://learn.microsoft.com/ja-jp/dotnet/core/tools/dotnet-new#web-options) コマンドを使用して新しい ASP.NET Core Web アプリを作成し、ディレクトリを新しく作成したアプリに変更します。

    ```dotnetcli
    dotnet new webapp -n PipelinesTest --framework net7.0
    cd PipelinesTest
    dotnet new sln
    dotnet sln add .
    ```
2. 同じターミナル セッションから dotnet run コマンドを使用して、アプリケーションをローカルで実行します。

    ```dotnetcli
    dotnet run --urls=https://localhost:5001/
    ```
3. Web アプリが実行されていることを確認するには、Web ブラウザーを開き、`https://localhost:5001` にあるアプリに移動します。

コア Web アプリ ASP.NET テンプレートがページに表示されます。

[Image: ローカルで実行されている Web アプリを示すスクリーン ショット。]

コマンド ラインで *Ctrl + C* キーを押して、Web アプリの実行を停止します。

#### サンプルを GitHub にプッシュする

変更をコミットし、GitHub にプッシュします。

```
git add .
git commit -m "Initial check-in"
git push origin main
```

### Azure DevOps 環境を設定する

Azure DevOps 組織にサインインします (`https://dev.azure.com/{yourorganization}`)。

新しいプロジェクトを作成します。

1. **[新しいプロジェクト]** を選択します。
2. **[プロジェクト名]** を入力します ("PipelinesTest" など)。
3. 可視性に **[プライベート]** を選択します。
4. **を選択して**を作成します。

### 新しいパイプラインを作成する

プロジェクトが作成されたら、パイプラインを追加します。

1. 左側のナビゲーション ウィンドウで、**[パイプライン]** -&gt;**[パイプライン]** を選択し、**[パイプラインの作成]** を選択します。
2. **[GitHub YAML]** を選択します。
3. **[接続]** タブで **[GitHub YAML]** を選択します。 確認を求められたら GitHub の資格情報を入力します。
4. リポジトリの一覧が表示されたら、`PipelinesTest` リポジトリを選択します。
5. Azure Pipelines アプリをインストールするために、GitHub にリダイレクトされる場合があります。 その場合は、**[承認してインストール]** を選択します。
6. **[パイプラインを構成する]** で、**[スタート パイプライン]** を選択します。
7. 基本構成を持つ新しいパイプラインが表示されます。 既定の構成では、Microsoft ホステッド エージェントを使用します。
8. 準備ができたら、[ **保存して実行]** を選択します。 GitHub に変更内容をコミットしてパイプラインを開始するには、[メイン ブランチに直接コミットする] を選択し、もう一度 [保存および実行] を選択します。 "**この実行を続行する前に、リソースにアクセスするためのアクセス許可がこのパイプラインに必要です**" のようなメッセージでアクセス許可を付与するよう求められた場合は、**[表示]** を選択し、プロンプトに従ってアクセスを許可します。

### ビルド ステージとビルド タスクをパイプラインに追加する

機能するパイプラインが作成されたので、Web アプリをビルドするためにビルド ステージとビルド タスクを追加できます。

*azure-pipelines.yml* を更新し、基本のパイプライン構成を次のように置き換えます。

```yml
trigger:
- main

stages:
- stage: Build
  jobs: 
  - job: Build

    pool:
      vmImage: 'windows-latest'

    variables:
      solution: '**/*.sln'
      buildPlatform: 'Any CPU'      
      buildConfiguration: 'Release'      

    steps:
    - task: NuGetToolInstaller@1

    - task: NuGetCommand@2
      inputs:
        restoreSolution: '$(solution)'

    - task: VSBuild@1
      inputs:
        solution: '$(solution)'
        msbuildArgs: '/p:DeployOnBuild=true /p:WebPublishMethod=Package /p:PackageAsSingleFile=true /p:SkipInvalidConfigurations=true /p:DesktopBuildPackageLocation="$(build.artifactStagingDirectory)\WebApp.zip" /p:DeployIisAppPath="Default Web Site"'
        platform: '$(buildPlatform)'
        configuration: '$(buildConfiguration)'
        
    - task: PublishBuildArtifacts@1
      inputs:
        PathtoPublish: '$(Build.ArtifactStagingDirectory)'
        ArtifactName: 'drop'
        publishLocation: 'Container'
```

変更を保存し、パイプラインを実行します。

ステージ `Build` は、Web アプリをビルドするために定義されます。 `steps` セクションの下には、Web アプリをビルドし、ビルド成果物をパイプラインに発行するためのさまざまなタスクが表示されます。

- [NuGetToolInstaller@1](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/tasks/reference/nuget-tool-installer-v1) は、NuGet を取得して PATH に追加します。
- [NuGetCommand@2](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/tasks/reference/nuget-command-v2) は、ソリューション内の NuGet パッケージを復元します。
- [VSBuild@1](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/tasks/reference/vsbuild-v1) は、MSBuild を使用してソリューションをビルドし、アプリのビルド結果 (依存関係を含む) を .zip ファイルとしてフォルダーにパッケージ化します。
- [PublishBuildArtifacts@1](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/tasks/reference/publish-build-artifacts-v1) は、.zip ファイルを Azure Pipelines に発行します。

### サービス接続を作成する

[サービス接続](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/library/service-endpoints)を追加して、パイプラインがリソースを Azure に接続してデプロイできるようにします。

1. **[Project settings]** を選択します。
2. 左側のナビゲーション ウィンドウで、**[サービス接続]** を選択し、**[サービス接続の作成]** を選択します。
3. **[Azure Resource Manager]**、**[次へ]** の順に選択します。
4. **[サービス プリンシパル (自動)]**、**[次へ]** の順に選択します。
5. **スコープ レベル**として **[サブスクリプション]** を選択し、ご使用の Azure サブスクリプションを選択します。 "PipelinesTestServiceConnection" などのサービス接続名を入力し、**[次へ]** を選択します。 サービス接続名は、次の手順で使用されます。

アプリケーションは、パイプラインの ID を提供する Microsoft Entra テナントにも作成されます。 後の手順でアプリの登録の表示名が必要になります。 表示名を確認するには:

1. [アプリケーション開発者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)にサインインします。
2. **Entra ID**&gt;**アプリケーションの登録**&gt;**すべてのアプリケーション**に移動します。
3. アプリの登録の表示名 (形式が `{organization}-{project}-{guid}`) を見つけます。

パイプラインにアクセスするためのアクセス許可をサービス接続に付与します。

1. 左側のナビゲーション ウィンドウで、**[プロジェクト設定]**、**[サービス接続]** の順に選択します。
2. **[PipelinesTestServiceConnection]** サービス接続、**省略記号**、ドロップダウン メニューから **[セキュリティ]** の順に選択します。
3. **[パイプラインのアクセス許可]** セクションで、**[パイプラインを追加します]** を選択し、一覧から **[PipelinesTest]** サービス接続を選択します。

### 変数グループを追加する

次の セクションで作成する `DeployAzureResources` ステージでは、いくつかの値を使用してリソースを作成し、Azure にデプロイします。

- Microsoft Entraテナント ID ([Microsoft Entra 管理センター](https://entra.microsoft.com/)で確認)。
- リソースがデプロイされるリージョンまたは場所。
- リソース グループ名。
- App Service サービス プラン名。
- Web アプリの名前。
- パイプラインを Azure に接続するために使用されるサービス接続の名前。 パイプラインでは、この値は Azure サブスクリプションに使用されます。

[変数グループ](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/library/variable-groups)を作成し、パイプラインで変数として使用する値を追加します。

左側のナビゲーション ウィンドウで **[ライブラリ]** を選択し、新しい**変数グループ**を作成します。 "AzureResourcesVariableGroup" という名前を付けます。

次の変数と値を追加します。

| 変数名 | 値の例 |
| --- | --- |
| 場所 | セントララス |
| TENANTID | {tenant-id} |
| RESOURCEGROUPNAME | パイプラインテストグループ |
| SVCPLANNAME | パイプラインテスト計画 |
| WEBAPPNAMETEST | パイプラインテストウェブアプリ |
| AZURESUBSCRIPTION | パイプラインテストサービス接続 |

**保存** を選択します。

変数グループにアクセスするためのアクセス許可をパイプラインに付与します。 変数グループのページで、**[パイプラインのアクセス許可]** を選択し、パイプラインを追加して、ウィンドウを閉じます。

*azure-pipelines.yml* を更新し、変数グループをパイプラインに追加します。

```yml
variables: 
- group: AzureResourcesVariableGroup
   
trigger:
- main

stages:
- stage: Build
  jobs: 
  - job: Build

    pool:
      vmImage: 'windows-latest'
  
```

変更を保存し、パイプラインを実行します。

### Azure リソースを展開する

次に、Azure リソースをデプロイするパイプラインにステージを追加します。 パイプラインは[インライン スクリプト](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/scripts/powershell)を使用して、App Service インスタンスを作成します。 後の手順では、インライン スクリプトで、App Service 認証用の Microsoft Entra アプリの登録を作成します。 Azure Resource Manager (および Azure パイプライン タスク) ではアプリの登録を作成できないため、Azure CLI bash スクリプトが使用されます。

インライン スクリプトはパイプラインのコンテキストで実行され、スクリプトがアプリの登録を作成できるように [Application.Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator) ロールをアプリに割り当てます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**役割と管理者**に移動します。
3. 組み込みロールの一覧から **[Application Administrator](https://learn.microsoft.com/ja-jp/entra/identity-platform/アプリケーション管理者)**、**[割り当ての追加]** の順に選択します。
4. 表示名でパイプライン アプリの登録を検索します。
5. 一覧からアプリの登録を選択し、**[追加]** を選択します。

*azure-pipelines.yml* を更新してインライン スクリプトを追加します。これにより、Azure にリソース グループが作成され、App Service プランが作成され、App Service インスタンスが作成されます。

```yml
variables: 
- group: AzureResourcesVariableGroup
   
trigger:
- main

stages:
- stage: Build
  jobs: 
  - job: Build

    pool:
      vmImage: 'windows-latest'

    variables:
      solution: '**/*.sln'
      buildPlatform: 'Any CPU'
      buildConfiguration: 'Release'      

    steps:
    - task: NuGetToolInstaller@1

    - task: NuGetCommand@2
      inputs:
        restoreSolution: '$(solution)'

    - task: VSBuild@1
      inputs:
        solution: '$(solution)'
        msbuildArgs: '/p:DeployOnBuild=true /p:WebPublishMethod=Package /p:PackageAsSingleFile=true /p:SkipInvalidConfigurations=true /p:DesktopBuildPackageLocation="$(build.artifactStagingDirectory)\WebApp.zip" /p:DeployIisAppPath="Default Web Site"'
        platform: '$(buildPlatform)'
        configuration: '$(buildConfiguration)'
        
    - task: PublishBuildArtifacts@1
      inputs:
        PathtoPublish: '$(Build.ArtifactStagingDirectory)'
        ArtifactName: 'drop'
        publishLocation: 'Container'  
    
- stage: DeployAzureResources
  displayName: 'Deploy resources to Azure'
  dependsOn: Build
  condition: |
    succeeded()    
  jobs: 
  - job: DeployAzureResources
    pool: 
      vmImage: 'windows-latest'
    steps:
      - task: AzureCLI@2
        inputs:
          azureSubscription: $(AZURESUBSCRIPTION)
          scriptType: 'bash'
          scriptLocation: 'inlineScript'
          inlineScript: |
            # Create a resource group
            az group create --location $LOCATION --name $RESOURCEGROUPNAME
            echo "Created resource group $RESOURCEGROUPNAME"    

            # Create App Service plan
            az appservice plan create -g $RESOURCEGROUPNAME -n $SVCPLANNAME --sku FREE
            echo "Created App Service plan $SVCPLANNAME"
            
            ### Create Test resources
            # create and configure an Azure App Service web app
            az webapp create -g $RESOURCEGROUPNAME -p $SVCPLANNAME -n $WEBAPPNAMETEST -r "dotnet:7"
                        
        name: DeploymentScript
```

変更を保存し、パイプラインを実行します。 [Azure portal](https://portal.azure.com) で、**[リソース グループ]** に移動し、新しいリソース グループと App Service インスタンスが作成されていることを確認します。

### Web アプリを App Service にデプロイする

パイプラインが Azure でリソースを作成するようになったので、次は Web アプリを App Service にデプロイするためのデプロイ ステージです。

*azure-pipelines.yml* を更新して、デプロイ ステージを追加します。

```yml
variables: 
- group: AzureResourcesVariableGroup
   
trigger:
- main

stages:
- stage: Build
  jobs: 
  - job: Build

    pool:
      vmImage: 'windows-latest'

    variables:
      solution: '**/*.sln'
      buildPlatform: 'Any CPU'
      buildConfiguration: 'Release'      

    steps:
    - task: NuGetToolInstaller@1

    - task: NuGetCommand@2
      inputs:
        restoreSolution: '$(solution)'

    - task: VSBuild@1
      inputs:
        solution: '$(solution)'
        msbuildArgs: '/p:DeployOnBuild=true /p:WebPublishMethod=Package /p:PackageAsSingleFile=true /p:SkipInvalidConfigurations=true /p:DesktopBuildPackageLocation="$(build.artifactStagingDirectory)\WebApp.zip" /p:DeployIisAppPath="Default Web Site"'
        platform: '$(buildPlatform)'
        configuration: '$(buildConfiguration)'
        
    - task: PublishBuildArtifacts@1
      inputs:
        PathtoPublish: '$(Build.ArtifactStagingDirectory)'
        ArtifactName: 'drop'
        publishLocation: 'Container'  
    
- stage: DeployAzureResources
  displayName: 'Deploy resources to Azure'
  dependsOn: Build
  condition: |
    succeeded()    
  jobs: 
  - job: DeployAzureResources
    pool: 
      vmImage: 'windows-latest'
    steps:
      - task: AzureCLI@2
        inputs:
          azureSubscription: $(AZURESUBSCRIPTION)
          scriptType: 'bash'
          scriptLocation: 'inlineScript'
          inlineScript: |
            # Create a resource group
            az group create --location $LOCATION --name $RESOURCEGROUPNAME
            echo "Created resource group $RESOURCEGROUPNAME"    

            # Create App Service plan
            az appservice plan create -g $RESOURCEGROUPNAME -n $SVCPLANNAME --sku FREE
            echo "Created App Service plan $SVCPLANNAME"
            
            ### Create Test resources
            # create and configure an Azure App Service web app
            az webapp create -g $RESOURCEGROUPNAME -p $SVCPLANNAME -n $WEBAPPNAMETEST -r "dotnet:7"
            
        name: DeploymentScript

- stage: DeployWebApp
  displayName: 'Deploy the web app'
  dependsOn: DeployAzureResources
  condition: |
    succeeded()    
  
  jobs: 
  - job: DeployWebApp
    displayName: 'Deploy Web App'
    pool: 
      vmImage: 'windows-latest'
    
    steps:
      
    - task: DownloadBuildArtifacts@0
      inputs:
        buildType: 'current'
        downloadType: 'single'
        artifactName: 'drop'
        downloadPath: '$(System.DefaultWorkingDirectory)'
    - task: AzureRmWebAppDeployment@4
      inputs:
        ConnectionType: 'AzureRM'
        azureSubscription: $(AZURESUBSCRIPTION)
        appType: 'webApp'
        WebAppName: '$(WEBAPPNAMETEST)'
        packageForLinux: '$(System.DefaultWorkingDirectory)/**/*.zip'
```

変更を保存し、パイプラインを実行します。

`DeployWebApp` ステージは、いくつかのタスクで定義されます。

- [DownloadBuildArtifacts@1](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/tasks/reference/download-build-artifacts-v1) は、前のステージでパイプラインに発行されたビルド成果物をダウンロードします。
- [AzureRmWebAppDeployment@4](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/tasks/reference/azure-rm-web-app-deployment-v4) は、Web アプリを App Service にデプロイします。

App Service にデプロイされた Web サイトを表示する App Service に移動し、インスタンスの**既定のドメイン** (`https://pipelinetestwebapp.azurewebsites.net`) を選択します。

[Image: 既定のドメイン URL を示すスクリーンショット。]

*pipelinetestwebapp* が App Service に正常にデプロイされました。

[Image: Azure で実行されている Web アプリを示すスクリーンショット。]

### App Service 認証を構成する

パイプラインが Web アプリを App Service にデプロイするようになったので、[App Service 組み込み認証](https://learn.microsoft.com/ja-jp/azure/app-service/overview-authentication-authorization)を構成できます。 `DeployAzureResources` 内のインライン スクリプトを次のように変更します。

1. Web アプリの ID として Microsoft Entra アプリの登録を作成します。 アプリの登録を作成するには、パイプラインを実行するサービス プリンシパルにディレクトリ内のアプリケーション管理者ロールが必要です。
2. アプリからシークレットを取得します。
3. App Service Web アプリのシークレット設定を構成します。
4. App Service Web アプリのリダイレクト URI、ホーム ページ URI、発行者の設定を構成します。
5. Web アプリで他の設定を構成します。

```yml
variables: 
- group: AzureResourcesVariableGroup
   
trigger:
- main

stages:
- stage: Build
  jobs: 
  - job: Build

    pool:
      vmImage: 'windows-latest'

    variables:
      solution: '**/*.sln'
      buildPlatform: 'Any CPU'
      buildConfiguration: 'Release'      

    steps:
    - task: NuGetToolInstaller@1

    - task: NuGetCommand@2
      inputs:
        restoreSolution: '$(solution)'

    - task: VSBuild@1
      inputs:
        solution: '$(solution)'
        msbuildArgs: '/p:DeployOnBuild=true /p:WebPublishMethod=Package /p:PackageAsSingleFile=true /p:SkipInvalidConfigurations=true /p:DesktopBuildPackageLocation="$(build.artifactStagingDirectory)\WebApp.zip" /p:DeployIisAppPath="Default Web Site"'
        platform: '$(buildPlatform)'
        configuration: '$(buildConfiguration)'
        
    - task: PublishBuildArtifacts@1
      inputs:
        PathtoPublish: '$(Build.ArtifactStagingDirectory)'
        ArtifactName: 'drop'
        publishLocation: 'Container'  
    
- stage: DeployAzureResources
  displayName: 'Deploy resources to Azure'
  dependsOn: Build
  condition: |
    succeeded()    
  jobs: 
  - job: DeployAzureResources
    pool: 
      vmImage: 'windows-latest'
    steps:
      - task: AzureCLI@2
        inputs:
          azureSubscription: $(AZURESUBSCRIPTION)
          scriptType: 'bash'
          scriptLocation: 'inlineScript'
          inlineScript: |
            # Create a resource group
            az group create --location $LOCATION --name $RESOURCEGROUPNAME
            echo "Created resource group $RESOURCEGROUPNAME"    

            # Create App Service plan
            az appservice plan create -g $RESOURCEGROUPNAME -n $SVCPLANNAME --sku FREE
            echo "Created App Service plan $SVCPLANNAME"
            
            ### Create Test resources
            # create and configure an Azure App Service web app
            az webapp create -g $RESOURCEGROUPNAME -p $SVCPLANNAME -n $WEBAPPNAMETEST -r "dotnet:7"

            redirectUriTest="https://$WEBAPPNAMETEST.azurewebsites.net/.auth/login/aad/callback"
            homePageUrlTest="https://$WEBAPPNAMETEST.azurewebsites.net"
            issuerTest="https://sts.windows.net/$TENANTID"
            
            # Required resource access.  Access Microsoft Graph with delegated User.Read permissions.
            cat > manifest.json << EOF
            [
                {
                    "resourceAppId": "00000003-0000-0000-c000-000000000000",
                    "resourceAccess": [
                        {
                            "id": "e1fe6dd8-ba31-4d61-89e7-88639da4683d",
                            "type": "Scope"
                        }
                    ]
                }
            ]
            EOF
            
            # Create app registration for App Service authentication
            appIdTest=$(az ad app create --display-name $WEBAPPNAMETEST --sign-in-audience AzureADMyOrg --enable-id-token-issuance true --query appId --output tsv)
            echo "Created app registration $appIdTest"

            # Set identifier URI, homepage, redirect URI, and resource access
            az ad app update --id $appIdTest --identifier-uris api://$appIdTest --web-redirect-uris $redirectUriTest  --web-home-page-url $homePageUrlTest --required-resource-accesses @manifest.json
            echo "Updated app $appIdTest"

            # Get secret from the app for App Service authentication
            secretTest=$(az ad app credential reset --id $appIdTest --query password --output tsv)
            echo "Added secret to app $appIdTest"

            az config set extension.use_dynamic_install=yes_without_prompt
            az extension add --name authV2                      

            az webapp config appsettings set --name $WEBAPPNAMETEST --resource-group $RESOURCEGROUPNAME --slot-settings MICROSOFT_PROVIDER_AUTHENTICATION_SECRET=$secretTest
            echo "Updated settings for web app $WEBAPPNAMETEST"

            az webapp auth microsoft update --name $WEBAPPNAMETEST --resource-group $RESOURCEGROUPNAME --client-id $appIdTest --secret-setting MICROSOFT_PROVIDER_AUTHENTICATION_SECRET --allowed-audiences $redirectUriTest  --issuer $issuerTest
            echo "Updated authentication settings for $WEBAPPNAMETEST"
            
        name: DeploymentScript

- stage: DeployWebApp
  displayName: 'Deploy the web app'
  dependsOn: DeployAzureResources
  condition: |
    succeeded()    
  
  jobs: 
  - job: DeployWebApp
    displayName: 'Depoy Web App'
    pool: 
      vmImage: 'windows-latest'
    
    steps:
      
    - task: DownloadBuildArtifacts@0
      inputs:
        buildType: 'current'
        downloadType: 'single'
        artifactName: 'drop'
        downloadPath: '$(System.DefaultWorkingDirectory)'
    - task: AzureRmWebAppDeployment@4
      inputs:
        ConnectionType: 'AzureRM'
        azureSubscription: $(AZURESUBSCRIPTION)
        appType: 'webApp'
        WebAppName: '$(WEBAPPNAMETEST)'
        packageForLinux: '$(System.DefaultWorkingDirectory)/**/*.zip'
```

変更を保存し、パイプラインを実行します。

### Web アプリへの制限付きアクセスを確認する

アプリへのアクセスが組織内のユーザーに制限されていることを確認するには、自身の App Service に移動し、インスタンスの**既定のドメイン**を選択します: `https://pipelinetestwebapp.azurewebsites.net`。

セキュリティで保護されたサインイン ページが表示されるので、認証されていないユーザーにはサイトへのアクセスが許可されないことを確認できます。 サイトにアクセスするために、組織内のユーザーとしてサインインします。

新しいブラウザーを起動し、個人用アカウントを使用してサインインしてみることで、組織外のユーザーにはアクセス権がないことを確認することもできます。

### リソースをクリーンアップする

Azure リソースと Azure DevOps 環境をクリーンアップして、完了後にリソースに対して課金されないようにします。

#### リソース グループを削除します

メニューから **[リソース グループ]** を選択し、デプロイされた Web アプリが含まれるリソース グループを選択します。

**[リソース グループの削除]** を選択して、リソース グループとすべてのリソースを削除します。

#### パイプラインを無効にする、または Azure DevOps プロジェクトを削除する

GitHub リポジトリを参照するプロジェクトを作成しました。 GitHub リポジトリに変更をプッシュするたびにパイプラインが実行され、無料のビルド時間 (分) またはリソースが消費されます。

##### オプション 1: パイプラインを無効にする

プロジェクトとビルド パイプラインを今後の参照用に保持したい場合は、このオプションを選択します。 必要な場合は、パイプラインを後でもう一度有効にできます。

1. Azure DevOps プロジェクトで、**[パイプライン]** を選択したら、パイプラインを選択します。
2. 右端にある省略記号ボタンを選択し、**[設定]** を選択します。
3. **[無効]** を選択してから、**[保存]** を選択します。 パイプラインによる新しい実行要求は処理されなくなります。

##### オプション 2: プロジェクトを削除する

今後の参照用に DevOps プロジェクトが必要でない場合は、このオプションを選択します。 これにより、Azure DevOps プロジェクトが削除されます。

1. Azure DevOps プロジェクトに移動します。
2. 左下隅にある **[プロジェクトの設定** ] を選択します。
3. **[概要]** で、ページの下部まで下にスクロールしたら、**[削除]** を選択します。
4. テキスト ボックスにプロジェクト名を入力したら、**[削除]** を選択します。

#### Microsoft Entra ID でアプリの登録を削除する

[Microsoft Entra 管理センター](https://entra.microsoft.com/)で、[**Entra ID**&gt;**App registrations**&gt;**All applications**] を選択します。

パイプラインのアプリケーション (表示名の形式が `{organization}-{project}-{guid}`) を選択し、削除します。

Web アプリのアプリケーション (*pipelinetestwebapp*) を選択し、削除します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/developer-glossary"} -->
## Microsoft ID プラットフォームの用語集 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary
- Service: identity-platform
- Article date: 2025-05-12
- Summary: Microsoft ID プラットフォームのドキュメント、Microsoft Entra 管理センター、および Microsoft 認証ライブラリ (MSAL) などの認証 SDK で使用される主な用語について説明します。

この用語集では、Microsoft Identity Platform、Microsoft Entra 管理センター、および Microsoft Graph API の重要な用語について説明します。 セキュリティで保護されたアプリケーションを構築するための OAuth プロトコルと認証の概念について説明します。

### アクセス トークン

承認サーバーによって発行されるセキュリティ トークンの一種。クライアント アプリケーションが、保護されたリソース サーバーにアクセスする目的で使用します。 要求されたレベルのアクセスに関して、[リソース所有者](https://tools.ietf.org/html/rfc7519)がクライアントに付与しているアクセス権限を通常 JSON Web トークン (JWT) の形式で 1 つにまとめたものがこのトークンです。 このトークンは、認証対象に関して当てはまる要求をすべて含んでおり、クライアント アプリケーションが特定のリソースにアクセスする際に一種の資格情報として使用することができます。 また、これを使用すると、リソース所有者がクライアントに資格情報を開示する必要がなくなります。

アクセス トークンは短時間のみ有効で、取り消すことはできません。 承認サーバーは、アクセス トークンが発行されたときに更新トークンを発行することもあります。 更新トークンは、通常、confidential クライアント アプリケーションにのみ提供されます。

表現の対象となる資格情報によっては、アクセス トークンを "User+App" や "App-Only" と呼ぶこともあります。 たとえばクライアント アプリケーションが使用する承認付与には、次のようなタイプがあります。

- "承認コード" 型の承認付与: エンド ユーザーはまず、リソース所有者として認証を行い、リソースにアクセスするための承認をクライアントに委任します。 その後クライアントは、アクセス トークンを取得した時点で認証を行います。 このトークンは、クライアント アプリケーションを承認したユーザーとアプリケーションの両方を表すことから、より具体的に "User+App" トークンと呼ばれることがあります。
- "クライアント資格情報" 型の承認付与: クライアントが行うのは単一の認証のみです。クライアントがリソース所有者の認証/承認なしで機能することから、このトークンは、"App-Only" トークンと呼ばれることがあります。

詳細については、[アクセス トークンのリファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)を参照してください。

### 俳優

クライアント アプリケーションのもう 1 つの用語。 アクターは、サブジェクト (リソース所有者) に代わって行動するパーティです。

### アプリケーション (クライアント) ID

アプリケーション ID (*[クライアント ID](https://datatracker.ietf.org/doc/html/rfc6749#section-2.2)*) は、アプリケーションを Microsoft Entra ID に登録するときにMicrosoft ID プラットフォームがアプリケーションに割り当てる値です。 アプリケーション ID は、ID プラットフォーム内でアプリケーションとその構成を一意に識別する GUID 値です。 アプリケーションのコードにアプリ ID を追加します。認証ライブラリには、アプリケーションの実行時に ID プラットフォームへの要求に値が含まれます。 アプリケーション (クライアント) ID はシークレットではありません。パスワードやその他の資格情報として使用しないでください。

### アプリケーション マニフェスト

アプリケーション マニフェストは、関連する [Application](https://learn.microsoft.com/ja-jp/graph/api/resources/application) と [ServicePrincipal](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal) エンティティを更新するメカニズムとして使用される、アプリケーションの ID 構成の JSON 表現を生成する機能です。 詳細については、「[Microsoft Entra のアプリケーション マニフェストについて](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest)」を参照してください。

### アプリケーション オブジェクト

アプリケーションを登録または更新すると、そのテナントを対象に、アプリケーション オブジェクトおよび対応するサービス プリンシパル オブジェクトの両方が作成または更新されます。 アプリケーション オブジェクトは、アプリケーションの ID 構成をグローバルに (アクセス権を持つすべてのテナントで) *定義* し、対応するサービス プリンシパル オブジェクトが実行時にローカルで (特定のテナント内で) 使用されるように *派生する* テンプレートを提供します。

詳細については、[アプリケーション オブジェクトとサービス プリンシパル オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)に関するページを参照してください。

### アプリケーションの登録

Microsoft Entra ID と統合し、ID とアクセス管理の機能を委任するためには、アプリケーションを Microsoft Entra テナントに登録する必要があります。 アプリケーションを Microsoft Entra ID に登録するとき、アプリケーションに使用する ID 構成を指定します。これによって Microsoft Entra ID との連携が可能となり、次のような機能が使用できるようになります:。

- Microsoft Entra の ID 管理と [OpenID Connect](https://openid.net/specs/openid-connect-core-1_0.html) プロトコル実装を使用したシングル サインオンの強固な管理
- クライアント アプリケーションによる保護されたリソースへの OAuth 2.0 承認サーバーを介したブローカー アクセス
- 同意フレームワークは、リソース所有者の認可に基づきクライアントの保護されたリソースへのアクセスを管理します。

詳細については、「[Microsoft Entra ID を使用したアプリケーションの統合](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)」を参照してください。

### 認証

特定の当事者に対し、本物の資格情報の提示を要求する行為。ID 管理とアクセス制御に必要なセキュリティ プリンシパルの拠り所となります。 たとえば OAuth 2.0 承認付与時には、使用する付与形態に応じて、リソース所有者またはクライアント アプリケーションの役割を果たす当事者が、本物であることを証明する側になります。

### 認可

認証済みのセキュリティ プリンシパルに対し、何かを実行する権限を付与する行為。 Microsoft Entra プログラミング モデルでは、主に次の 2 つのユース ケースが存在します。

- OAuth 2.0 認可付与フローの中で - リソース所有者がクライアント アプリケーションに認可を付与すると、その所有者のリソースにクライアントがアクセスできます。
- クライアントによるリソース アクセス時: リソース サーバー側で実装されます。アクセス トークン内に存在する要求値に基づいてアクセス制御の判断を行います。

### Authorization code (承認コード)

OAuth 2.0 承認コード付与フロー中に、承認エンドポイントによって*クライアント アプリケーション*に提供される有効期間の短い値。4 つの OAuth 2.0 承認許可のいずれか。 *認証コード*とも呼ばれる承認コードは、リソース所有者の認証に応答してクライアント アプリケーションに返されます。 認証コードは、リソース所有者がリソースにアクセスするための承認をクライアント アプリケーションに委任したことを示します。 このフローの中で、承認コードは後で アクセス トークンと引き換えられます。

### Authorization endpoint (承認エンドポイント)

承認サーバーによって実装されるエンドポイントの 1 つ。OAuth 2.0 承認付与フローの過程で承認付与を提供するための、リソース所有者との対話に使用されます。 実際に付与される内容は、使用されている承認付与フローによって異なる場合があります (承認コード、セキュリティ トークンなど)。

詳細については、OAuth 2.0 仕様の[承認付与タイプ](https://tools.ietf.org/html/rfc6749#section-1.3)と[承認エンドポイント](https://tools.ietf.org/html/rfc6749#section-3.1)に関するセクションおよび [OpenIDConnect 仕様](https://openid.net/specs/openid-connect-core-1_0.html#AuthorizationEndpoint)を参照してください。

### 認可付与

リソース所有者の保護されたリソースにアクセスしてよいという承認を表す資格情報。クライアント アプリケーションに対して付与されます。 クライアント アプリケーションは、その種類や要件に応じて、[OAuth 2.0 Authorization Framework によって規定された 4 つの付与タイプ](https://tools.ietf.org/html/rfc6749#section-1.3) ("承認コード付与"、"クライアント資格情報付与"、"暗黙的付与"、"リソース所有者パスワード資格情報付与") のいずれかを使ってアクセス許可を得ることができます。 クライアントに返される資格情報は、使用された承認付与のタイプに応じて、アクセス トークンと承認コード (その後アクセス トークンに交換される) のいずれかになります。

リソース所有者のパスワード資格情報の付与は、他のフローを使用できないシナリオを除いて[使用しない](https://news.microsoft.com/features/whats-solution-growing-problem-passwords-says-microsoft/)でください。 SPA を構築する場合は、 [暗黙的な許可ではなく、PKCE で承認コード フロー](https://devblogs.microsoft.com/identity/migrate-to-auth-code-flow/)を使用します。

### 承認サーバー

[OAuth 2.0 Authorization Framework](https://tools.ietf.org/html/rfc6749#page-6) の定義によれば、リソース所有者を認証し、その承認を得た後にアクセス トークンをクライアントに発行するサーバーをいいます。 クライアント アプリケーションは実行時に、その承認エンドポイントおよびトークン エンドポイントを介し、OAuth 2.0 によって定義された承認付与に従って承認サーバーと対話します。

Microsoft ID プラットフォーム アプリケーション統合の場合、Microsoft Entra アプリケーションと Microsoft サービス API ([Microsoft Graph API](https://developer.microsoft.com/graph) など) に使用する承認サーバー ロールは、Microsoft ID プラットフォームで実装されます。

### 要求

要求は、あるエンティティによって作成されたアサーションを別のエンティティに提供する セキュリティ トークン内の名前と値のペアです。 通常、これらのエンティティはクライアント アプリケーションまたはリソースオーナーであり、リソース サーバーにアサーションを提供します。 要求は、承認サーバーによって認証されたセキュリティ プリンシパルの ID など に関する事実を伝達します。 トークンに存在する要求は、トークンの種類、サブジェクトの認証に使用される資格情報の種類、アプリケーション構成など、いくつかの要因によって異なる場合があります。

詳細については、[Microsoft ID プラットフォーム トークンのリファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)に関するページを参照してください。

### クライアント アプリケーション

"アクター" とも呼ばれます。 [OAuth 2.0 Authorization Framework](https://tools.ietf.org/html/rfc6749#page-6) の定義によれば、リソース所有者に代わって、保護されたリソースを要求するアプリケーションをいいます。 スコープの形式でリソース所有者からアクセス許可を受け取ります。 "クライアント" という言葉の意味には、特定のハードウェア実装上の特性 (アプリケーションがサーバーで実行されるのか、デスクトップで実行されるのか、またはそれ以外のデバイスで実行されるのか、など) は含まれません。

クライアント アプリケーションは、リソース所有者に承認を要求することによって、OAuth 2.0 承認付与フローに参加し、リソース所有者に代わって API やデータにアクセスすることができます。 OAuth 2.0 Authorization Framework では、資格情報の機密維持に対するクライアントの能力に基づき、"confidential" と "public" という [2 種類のクライアントを定義](https://tools.ietf.org/html/rfc6749#section-2.1)しています。 アプリケーションは、Web サーバー上で実行される Web クライアント (confidential)、デバイス上にインストールされるネイティブ クライアント (public)、またはデバイスのブラウザーで実行されるユーザーエージェントベース クライアント (public) を実装できます。

### 同意

リソース所有者からクライアント アプリケーションに承認 (リソース所有者に代わって特定の権限で保護されたリソースにアクセスするための) を付与するプロセス。 クライアントから要求された権限によっては、組織データまたは個人データへのアクセスを許可することへの同意が管理者 (組織データの場合) またはユーザー (個人データの場合) に求められます。 マルチテナント シナリオでは、アプリケーションのサービス プリンシパルも同意ユーザーのテナントに記録されることに注意してください。

詳細については、「[同意フレームワーク](https://learn.microsoft.com/ja-jp/entra/identity-platform/application-consent-experience)」を参照してください。

### ID プロバイダー

ID プロバイダー (IdP) は、アプリケーションに認証サービスを提供しながら、ユーザーの ID 情報を作成、維持、管理するサービスです。 Microsoft Entra のコンテキストでは、ID プロバイダーには、テナントの構成に応じて、Microsoft アカウントや Google や Facebook などのソーシャル ID プロバイダーを含めることができます。 ユーザーがサインインしようとすると、アプリケーションは認証のためにユーザーを適切な ID プロバイダーにリダイレクトします。

### ID トークン

[承認サーバー](https://openid.net/specs/openid-connect-core-1_0.html#IDToken)の承認エンドポイントから提供される OpenID Connectセキュリティ トークン。このトークンには、エンド ユーザーのリソース所有者の認証に関連した要求が格納されます。 ID トークンもアクセス トークンと同様、デジタル署名された [JSON Web トークン (JWT)](https://tools.ietf.org/html/rfc7519) として表現されます。 ただし、アクセス トークンとは異なり、ID トークンの要求は、リソース アクセス (特にアクセス制御) に関連した目的には使用されません。

詳細については、[ID トークンのリファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)を参照してください。

### マネージドアイデンティティ

開発者は資格情報を管理する必要がなくなります。 マネージド ID は、Microsoft Entra 認証をサポートするリソースに接続するときに使用する ID をアプリケーションに提供します。 アプリケーションは、マネージド ID を使用して Microsoft ID プラットフォーム トークンを取得できます。 たとえば、アプリケーションはマネージド ID を使用することで、開発者が安全に資格情報を格納できる Azure キー コンテナーなどのリソースにアクセスしたり、ストレージ アカウントにアクセスしたりできるようになります。 詳細については、[マネージド ID の概要](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)に関するページを参照してください。

### Microsoft ID プラットフォーム

Microsoft ID プラットフォームは、Microsoft Entra ID サービスおよび開発者プラットフォームの進化版です。 これにより、開発者はすべての Microsoft ID にサインインし、Microsoft Graph、その他の Microsoft API、または開発者が作成した API を呼び出すトークンを取得することができます。 これは多彩な機能を備えたプラットフォームであり、認証サービス、ライブラリ、アプリケーションの登録と構成、完全な開発者向けドキュメント、サンプル コード、およびその他の開発者向けコンテンツによって構成されています。 Microsoft ID プラットフォームでは、OAuth 2.0 や OpenID Connect など業界標準のプロトコルがサポートされています。

### マルチテナント アプリケーション

クライアントが登録されたテナントに限らず、任意の Microsoft Entra テナントにプロビジョニングされたユーザーによるサインインと同意を有効にするアプリケーションのクラス。 ネイティブ クライアント アプリケーションは既定ではマルチテナントです。一方、 Web クライアント と Web リソース/API アプリケーションでは、単一テナントまたはマルチテナントのどちらかを選択できます。 一方シングル テナントとして登録される Web アプリケーションの場合は、アプリケーションの登録先と同じテナントにプロビジョニングされたユーザー アカウントからのみサインインが許可されます。

詳細については、 [マルチテナント アプリケーション パターンを使用して Microsoft Entra ユーザーをサインインさせる方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-convert-app-to-be-multi-tenant) を参照してください。

### ネイティブ クライアント

デバイス上にネイティブでインストールされるタイプの クライアント アプリケーション 。 すべてのコードがデバイス上で実行され、機密性を保った状態でプライベートに資格情報を保存することができないため、"public" クライアントと見なされます。 詳細については、[OAuth 2.0 のクライアント タイプとプロファイル](https://tools.ietf.org/html/rfc6749#section-2.1)に関するページを参照してください。

### アクセス許可

クライアント アプリケーションは、アクセス許可要求を宣言することでリソース サーバーへのアクセス権を取得します。 次の 2 種類があります。

- "委任" されたアクセス許可。サインインしたリソース所有者から委任された承認を使用して、スコープに基づくアクセス権を指定します。実行時には、クライアントのアクセス トークンの "scp" 要求としてリソースに提示されます。 これらは、サブジェクトによってアクターに付与されたアクセス許可を示します。
- "アプリケーション" のアクセス許可。クライアント アプリケーションの資格情報/ID を使用してロールベースのアクセス権を指定します。実行時には、クライアントのアクセス トークンの "roles" 要求としてリソースに提示されます。 これらは、テナントによってサブジェクトに付与されたアクセス許可を示します。

これらの要求は 同意 プロセス時にも出現し、管理者またはリソース所有者には、そのテナント内のリソースに対するクライアント アクセスを許可/拒否する機会が与えられます。

アクセス許可要求の構成は、**[API アクセス許可]** ページで、目的の "委任されたアクセス許可" と "アプリケーションのアクセス許可" (後者の場合、グローバル管理者ロールに属している必要がある) を選択することによって行います。 public クライアントは、資格情報を安全に維持できないため、要求できるのは委任されたアクセス許可のみです。一方 confidential クライアントは、委任されたアクセス許可とアプリケーションのアクセス許可のどちらでも要求することができます。 クライアントのアプリケーション オブジェクトは、宣言された権限をその [requiredResourceAccess プロパティ](https://learn.microsoft.com/ja-jp/graph/api/resources/application)に格納します。

### リフレッシュトークン

承認サーバーによって発行されるセキュリティ トークンの種類。 アクセス トークンの有効期限が切れる前に、承認サーバーから新しいアクセス トークンを要求するときに、関連付けられている更新トークンがクライアント アプリケーションに含まれます。 更新トークンは通常、 [JSON Web トークン (JWT)](https://tools.ietf.org/html/rfc7519) として書式設定されます。

アクセス トークンとは異なり、更新トークンは取り消すことができます。 承認サーバーは、取り消された更新トークンを含むクライアント アプリケーションからの要求を拒否します。 承認サーバーが取り消された更新トークンを含む要求を拒否すると、クライアント アプリケーションはリソース所有者の代わりにリソース サーバーにアクセスするアクセス許可を失います。

詳細については、[更新トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/refresh-tokens)に関するセクションをご覧ください。

### リソース所有者

[OAuth 2.0 Authorization Framework](https://tools.ietf.org/html/rfc6749#page-6) の定義によれば、保護されたリソースへのアクセス権を付与することのできるエンティティをいいます。 リソース所有者が人である場合は、"エンド ユーザー" と呼ばれます。 たとえばクライアント アプリケーションは、[Microsoft Graph API](https://developer.microsoft.com/graph) を介してユーザーのメールボックスにアクセスする必要があるとき、そのメールボックスのリソース所有者に権限を要求する必要があります。 "リソース所有者" は、サブジェクトと呼ばれることもあります。

すべてのセキュリティ トークンは、リソース所有者を表します。 トークン内のサブジェクトのクレーム、オブジェクト ID のクレーム、および個人データが表しているのは、リソースの所有者です。 リソース所有者は、委任されたアクセス許可をクライアント アプリケーションにスコープの形式で付与するパーティです。 リソース所有者は、テナントまたはアプリケーション内の拡張されたアクセス許可を示すロールの受信者でもあります。

### リソース サーバー

[OAuth 2.0 Authorization Framework](https://tools.ietf.org/html/rfc6749#page-6) の定義によれば、保護されたリソースのホストとして、アクセス トークンを提示するクライアント アプリケーションからのリソース要求 (保護されたリソースに対する要求) を受理し、応答する機能を備えたサーバーをいいます。 保護されたリソース サーバーまたはリソース アプリケーションと呼ばれることもあります。

リソース サーバーは API を公開しており、そこで保護されているリソースに対しては、OAuth 2.0 Authorization Framework を使用して、スコープとロールを介したアクセスが強制的に適用されます。 たとえば、Microsoft Entra テナント データへのアクセスを提供する [Microsoft Graph API](https://developer.microsoft.com/graph) や、メール、カレンダーなどのデータへのアクセスを提供する Microsoft 365 API があります。

リソース アプリケーションの ID 構成は、クライアント アプリケーションと同様、Microsoft Entra テナントへの 登録 を通じて確立され、アプリケーション オブジェクトとサービス プリンシパル オブジェクトの両方が得られます。 Microsoft Graph API など、Microsoft が提供する一部の API には、プロビジョニング中にすべてのテナントで使用できるサービス プリンシパルが事前登録されています。

### 役割

アプリ ロールは、スコープと同様、リソース サーバーの保護されたリソースへのアクセスを管理するための手段です。 スコープとは異なり、ロールは、ベースラインを超えてサブジェクトに付与されている特権を表します。つまり、自分の電子メールを読み取ることがスコープであり、全員の電子メールを読み取ることができる電子メール管理者であることがロールであるということです。

アプリ ロールでは、2 つの割り当てタイプをサポートできます。"ユーザー" 割り当ては、リソースへのアクセスを必要とするユーザー/グループに対してロールベースのアクセス制御を実装します。これに対して "アプリケーション" 割り当てで実装するのは、アクセスを要求するクライアント アプリケーションの場合と同じです。 アプリ ロールは、ユーザー割り当て可能、アプリ割り当て可能、またはその両方として定義できます。

ロールは、リソースによって定義される文字列 ("経費承認者"、"読み取り専用"、"Directory.ReadWrite.All" など) です。リソースのアプリケーション マニフェストを介して管理され、リソースの [appRoles プロパティ](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal)に格納されます。 ユーザーを "ユーザー" 割り当て可能なロールに割り当てることができ、クライアント アプリケーションのアクセス許可を構成して"アプリケーション" 割り当て可能なロールを要求できます。

Microsoft Graph API によって公開されているアプリケーション ロールの詳しい説明については、[Graph API のアクセス許可スコープ](https://learn.microsoft.com/ja-jp/graph/permissions-reference)に関するページを参照してください。 実装手順の例については、「[Azure ロールの割り当てを追加または削除する](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/role-assignments-portal)」をご覧ください。

### スコープ

スコープは、ロールと同様、リソース サーバーの保護されたリソースへのアクセスを管理するための手段です。 リソースへの委任されたアクセス権を所有者から付与されている[クライアント アプリケーション](https://tools.ietf.org/html/rfc6749#section-3.3)に対し、スコープベースのアクセス制御を実装する目的で使用されます。

スコープは、リソースによって定義される文字列 ("Mail.Read"、"Directory.ReadWrite.All" など) です。リソースのアプリケーション マニフェストを介して管理され、リソースの [oauth2Permissions プロパティ](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal)に格納されます。 クライアント アプリケーションの委任されたアクセス許可は、スコープにアクセスするように構成できます。

推奨される名前付け規則は、"resource.operation.constraint" 形式です。 Microsoft Graph API によって公開されているスコープの詳しい説明については、[Graph API のアクセス許可スコープ](https://learn.microsoft.com/ja-jp/graph/permissions-reference)に関するページを参照してください。 Microsoft 365 サービスによって公開されているスコープについては、[Microsoft 365 API のアクセス許可のリファレンス](https://learn.microsoft.com/ja-jp/graph/permissions-reference)に関するページを参照してください。

### セキュリティ トークン

要求を含んだ署名付きのドキュメント (OAuth 2.0 トークン、SAML 2.0 アサーションなど)。 OAuth 2.0 承認付与の場合、アクセス トークン (OAuth2)、更新トークン、[ID トークン](https://openid.net/specs/openid-connect-core-1_0.html#IDToken)がセキュリティ トークンの種類になります。いずれも [JSON Web トークン (JWT)](https://tools.ietf.org/html/rfc7519) として実装されます。

### サービス プリンシパル オブジェクト

アプリケーションを登録または更新すると、そのテナントを対象に、アプリケーション オブジェクトおよび対応するサービス プリンシパル オブジェクトの両方が作成または更新されます。 アプリケーション オブジェクトは、アプリケーションの ID 構成をグローバルに (関連するアプリケーションがアクセスできるすべてのテナントに対して) "*定義*" します。このオブジェクトをテンプレートとして、対応するサービス プリンシパル オブジェクトが "*生成*" され、実行時にローカル (特定のテナント) で使用されます。

詳細については、[アプリケーション オブジェクトとサービス プリンシパル オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)に関するページを参照してください。

### サインイン

クライアント アプリケーションがエンド ユーザーの認証を開始し、関連する状態を収集するプロセス。セキュリティ トークンを要求すると共に、アプリケーションのセッションをその状態に限定します。 状態には、ユーザー プロファイル情報などのアーティファクトや、トークンの要求から生成される情報が含まれている場合があります。

アプリケーションのサインイン機能は通常、シングル サインオン (SSO) を実装するために使用されます。 また、この機能は、エンド ユーザーが (初回サインイン時に) アプリケーションにアクセスするためのエントリ ポイントとして "サインアップ" 機能の前に実行されることがあります。 サインアップ機能は、ユーザーごとの特別な状態を収集して永続化するために使用され、 ユーザーの同意を必要とする場合があります。

### サインアウト

エンド ユーザーの認証を取り消し、サインインの過程でクライアント アプリケーションのセッションに関連付けられたユーザーの状態を解除するプロセス。

### サブジェクト

リソース所有者とも呼ばれます。

### テナント

Microsoft Entra ディレクトリのインスタンスは、Microsoft Entra テナントと呼ばれます。 次のような機能が用意されています。

- 統合アプリケーションのレジストリ サービス
- ユーザー アカウントや登録済みアプリケーションの認証
- OAuth 2.0S および SAML などの各種プロトコルをサポートするうえで必要な REST エンドポイント (承認エンドポイント、トークン エンドポイントのほか、マルチテナント アプリケーションによって使用される "共通" エンドポイントなど)。

Microsoft Entra テナントはサインアップ時に作成され、Azure サブスクリプションおよび Microsoft 365 サブスクリプションに関連付けられます。これにより、そのサブスクリプションの ID およびアクセス管理機能が提供されます。 Azure サブスクリプション管理者は、追加の Microsoft Entra テナントを作成することもできます。 テナントを利用するための各種方法の詳細については、「[Microsoft Entra テナントを取得する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)」を参照してください。 サブスクリプションと Microsoft Entra テナントの関係と、サブスクリプションの Microsoft Entra テナントへの関連付けまたは追加の方法については、「[Azure サブスクリプションを Microsoft Entra テナントに関連付けるまたは追加する](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-subscriptions-associated-directory)」を参照してください。

テナントは、従業員向けまたは外部向けの用途に対して設定することができます。 選択するテナント構成は、アプリケーションで認証および承認するユーザーの種類によって異なります。 詳細については、「 [従業員と外部テナントでサポートされる機能](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers)」を参照してください。

### トークンエンドポイント

承認サーバーによって実装されるエンドポイントの 1 つ。OAuth 2.0 承認付与をサポートするために使用されます。 付与された承認によっては、クライアントへのアクセス トークン (と関連する "更新" トークン) を取得したり、OpenID Connect プロトコルと共に使用する場合に [ID トークン](https://openid.net/specs/openid-connect-core-1_0.html)を取得したりできます。

### ユーザー エージェント ベースのクライアント

Web サーバーからコードをダウンロードしてユーザー エージェント (Web ブラウザーなど) 内で実行するクライアント アプリケーションの一種。その例としてシングル ページ アプリケーション (SPA) が挙げられます。 すべてのコードがデバイス上で実行され、機密性を保った状態でプライベートに資格情報を保存することができないため、"public" クライアントと見なされます。 詳細については、[OAuth 2.0 のクライアント タイプとプロファイル](https://tools.ietf.org/html/rfc6749#section-2.1)に関するページを参照してください。

### ユーザー フロー (外部テナントのみ)

ユーザー フローは、ユーザーがサインアップまたはサインインするために実行する手順を定義する、定義済みの構成可能なポリシーです。 ユーザー フローは、エンド ユーザーにカスタマイズ可能なエクスペリエンスを提供するために、Microsoft Entra External で使用されます。 これにより、使用する ID プロバイダー、収集される属性、使用可能な UI カスタマイズ オプションなど、ユーザー体験を定義できます。 詳細については、「 [Microsoft Entra External ID でユーザー フローを作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)する」を参照してください。

### ユーザー プリンシパル

サービス プリンシパル オブジェクトはアプリケーション インスタンスを表現するためのセキュリティ プリンシパルです。一方、ユーザー プリンシパル オブジェクトも、セキュリティ プリンシパルのひとつですが、表現の対象となるのはユーザーです。 ユーザー オブジェクトのスキーマは、Microsoft Graph の[`User` リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/user)によって定義されます (姓や名をはじめとするユーザー関連のプロパティ、ユーザー プリンシパル名、ディレクトリ ロール メンバーシップなど)。 これにより、実行時にユーザー プリンシパルを設定するための Microsoft Entra ID のユーザー ID 構成が提供されます。 ユーザー プリンシパルは、シングル サインオン、同意の委任の記録、アクセス制御の意思決定などの際に、認証済みのユーザーを表す目的で使用されます。

### Web クライアント

Web サーバーですべてのコードを実行するクライアント アプリケーションの一種。資格情報をサーバー上に安全に保存することで、*資格情報クライアント*として動作することができます。 詳細については、[OAuth 2.0 のクライアント タイプとプロファイル](https://tools.ietf.org/html/rfc6749#section-2.1)に関するページを参照してください。

### ワークロード識別子

他のサービスやリソースを認証してアクセスするためにソフトウェア ワークロード (アプリケーション、サービス、スクリプト、コンテナーなど) によって使用される ID。 Microsoft Entra では、ワークロード ID はアプリ、サービス プリンシパル、マネージド ID です。 詳細については、[ワークロード ID の概要](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-overview)に関する記事を参照してください。

### ワークロードアイデンティティフェデレーション

(サポートされるシナリオ用に) シークレットを管理することなく、外部のアプリやサービスから Microsoft Entra によって保護されたリソースに安全にアクセスできるようにします。 詳細については、[ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)に関する記事を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/developer-guide-conditional-access-authentication-context"} -->
## Microsoft Entra 条件付きアクセス認証コンテキストに関する開発者ガイド - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-guide-conditional-access-authentication-context
- Service: identity-platform / workforce
- Article date: 2025-09-11
- Summary: Microsoft Entra 条件付きアクセスの認証コンテキストの開発者ガイドとシナリオ

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

[条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)は、あらゆるアプリ、つまり新旧、プライベート、パブリック、オンプレミス、マルチクラウドのアプリへのアクセスに対してポリシーを適用できるようにするゼロ トラスト コントロール プレーンです。 [条件付きアクセス認証コンテキスト](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-cloud-apps#authentication-context)を使用して、それらのアプリ内でさまざまなポリシーを適用できます。

条件付きアクセス認証コンテキスト (認証コンテキスト) を使用すると、アプリ レベルだけでなく、機密データとアクションに対して詳細なポリシーを適用できます。 ゼロ トラスト ポリシーを調整して、最小限の特権アクセスを実現しながら、ユーザーの摩擦を最小限に抑え、ユーザーの生産性とリソースの安全性を高めることができます。 現在、これは、[OpenId Connect](https://openid.net/specs/openid-connect-core-1_0.html) を使用するアプリケーションで利用され、高価値のトランザクションや従業員の個人データの表示など、機密性の高いリソースを保護するために会社で開発された認証用に使用されます。

アプリケーションとサービス内からステップアップ認証をトリガーするには、Microsoft Entra 条件付きアクセス エンジンの認証コンテキスト機能を使用します。 開発者は、アプリケーション内からエンド ユーザーに対して MFA などの強化された強力な認証を選択的に要求できるようになりました。 この機能により、開発者はアプリケーションのほとんどの部分でよりスムーズなユーザー エクスペリエンスを構築できるようになると同時に、より強力な認証制御に基づいて、より安全な操作やデータへのアクセスが保持されます。

### 問題の説明

IT 管理者や規制当局は、ユーザーに追加の認証要素を求めることと、アプリケーションの適切なセキュリティ確保やポリシー順守を実現することとのバランスを取るのにに苦労する傾向があります。 これは、ユーザーの生産性に影響を与える強力なポリシーか、機密性の高いリソースに対して十分な強度を持たないポリシーのどちらかを選択できます。

では、アプリで両方を組み合わせることができた場合はどうでしょうか。 セキュリティレベルが低く、ほとんどのシナリオでプロンプトが少ない機能。 その後、より機密性の高いデータにアクセスしているときに、条件付きでセキュリティ要件をステップアップしますか?

### 一般的なシナリオ

たとえば、ユーザーが多要素認証を使用して SharePoint にサインインできるときに、機密性の高いドキュメントを含む SharePoint のサイト コレクションへのアクセスには、準拠しているデバイスを使用する必要があり、かつ信頼できる IP 範囲からしかアクセスできないようにすることができます。

### 前提条件

**最初に**、認証と許可に [OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc)/ [OAuth 2.0](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) プロトコルを使用して、アプリを Microsoft ID プラットフォームと統合する必要があります。 [Microsoft ID プラットフォームの認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用してアプリケーションを統合し、Microsoft Entra ID でセキュリティ保護することが推奨されます。 アプリと Microsoft ID プラットフォームの統合方法の学習は、[Microsoft ID プラットフォームのドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/)をお読みになることから始めることをお勧めします。 条件付きアクセス認証コンテキスト機能のサポートは、業界標準の [OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc) プロトコルによって提供されるプロトコル拡張機能に基づいて構築されています。 開発者は、[条件付きアクセス認証コンテキスト参照](https://learn.microsoft.com/ja-jp/graph/api/conditionalaccessroot-list-authenticationcontextclassreferences)の**値**と[クレーム要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge)パラメーターを使用して、アプリがポリシーをトリガーして満たすことができるようにします。

**2 番目に**、[条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)では、Microsoft Entra ID P1 ライセンスが必要になります。 ライセンスの詳細については、[Microsoft Entra の価格に関するページ](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing)を参照してください。

**3 番目に**、現時点では、ユーザーがサインインするアプリケーションでのみ使用できます。 それ自体として認証されるアプリケーションはサポートされていません。 Microsoft ID プラットフォームでサポートされている認証アプリの種類とフローについては、「[認証フローとアプリケーションのシナリオ](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios)」ガイドを参照してください。

### 統合手順

サポートされている認証プロトコルを使用して統合され、条件付きアクセス機能を使用できる Microsoft Entra テナントに登録されると、この機能をアプリケーションに統合できます。

Note

この機能の詳細なチュートリアルは、[Use Conditional Access Auth Context in your app for step-up authentication](https://www.youtube.com/watch?v=_iO7CfoktTY) の録画されたセッションでも参照できます。

**最初に**、認証コンテキストを宣言し、テナントで使用できるようにします。 詳しくは、[認証コンテキストの構成](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-cloud-apps#configure-authentication-contexts)に関する記事をご覧ください。

テナントの**認証コンテキスト ID** として値 **C1 から C99** を使用できます。 認証コンテキストの例を次に示します。

- **C1** - 強力な認証が必要
- **C2** – 準拠しているデバイスが必須
- **C3** – 信頼できる場所が必要

条件付きアクセス認証コンテキストを使用するには、条件付きアクセス ポリシーを作成または変更します。 ポリシーの例を次に示します。

- この Web アプリケーションにサインインするすべてのユーザーは、認証コンテキスト ID **C1** の 2FA を正常に完了する必要があります。
- この Web アプリケーションにサインインするすべてのユーザーは、2FA を正常に完了し、認証コンテキスト ID **C3** の定義済みの IP アドレス範囲からアプリにアクセスする必要があります。

Note

条件付きアクセス認証コンテキストの値は、アプリケーションとは別に宣言および管理されます。 アプリケーションが認証コンテキスト ID に強く依存することは推奨されません。 IT 管理者は通常、利用可能なリソースについて理解を深めるので、条件付きアクセス ポリシーを作成します。 同様に、アプリケーションが複数のテナントで使用されている場合、使用される認証コンテキスト ID は異なる可能性があり、場合によっては、まったく使用できない場合もあります。

**2 番目**: 条件付きアクセス認証コンテキストを使用する予定のアプリケーションの開発者は、まず、アプリケーション管理者または IT 管理者に、潜在的に機密性の高いアクションを認証コンテキスト ID にマップする方法を提供することをお勧めします。 手順は大まかに次のとおりです。

1. 認証コンテキスト ID にマップすることができるコード内のアクションを識別します。
2. IT 管理者が、機密性の高いアクションを使用可能な認証コンテキスト ID にマップするために使用できる、アプリの管理ポータル内の画面 (または同等の機能) を作成します。
3. コード サンプル「 [条件付きアクセス認証コンテキストを使用してステップアップ認証を実行する](https://github.com/Azure-Samples/ms-identity-ca-auth-context/blob/main/README.md) 」を参照してください。

以下の手順は、コード ベースで実行する必要がある変更です。 これらの手順は、大まかに以下で構成されています。

- MS Graph にクエリを実行して、[使用可能なすべての認証コンテキスト を一覧表示します](https://learn.microsoft.com/ja-jp/graph/api/conditionalaccessroot-list-authenticationcontextclassreferences)。
- IT 管理者が機密性が高く、高い特権を持つ操作を選択し、使用可能な認証コンテキストに対して条件付きアクセス ポリシーを使用してそれらを割り当てることができるようにします。
- このマッピング情報をデータベースまたはローカル ストアに保存します。

[Image: 認証コンテキストを作成するためのセットアップ フロー]

**3 番目**: アプリケーション (この例では、Web API を想定します) では、保存されたマッピングに対して呼び出しを評価し、その結果に応じて、クライアント アプリの要求チャレンジを発生させる必要があります。 このアクションを準備するには、次の手順を実行します。

1. 機密性が高く、認証コンテキストによって保護されている操作の場合は、前に保存した認証コンテキスト ID マッピングに対して **acrs** 要求の値を評価し、次のコード スニペットに示す[クレーム チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge)を発生させます。
2. 次の図は、ユーザー、クライアント アプリ、Web API の間の相互作用を示しています。

    [Image: ユーザー、Web アプリ、API、Microsoft Entra ID の相互作用を示す図]

    次のコード スニペットは、[条件付きアクセス認証コンテキストを使用したステップアップ認証の実行](https://github.com/Azure-Samples/ms-identity-ca-auth-context/blob/main/README.md)に関するページのコード サンプルです。 API の最初のメソッド `CheckForRequiredAuthContext()` は、以下を実行します。

    - 呼び出されているアプリケーションのアクションにステップアップ認証が必要かどうかを確認します。 そのために、このメソッド用に保存されたマッピングがデータベースにあるかどうかを確認します。
    - このアクションで昇格された認証コンテキストが実際に必要な場合は、既存の一致する認証コンテキスト ID があるか **acrs** 要求を確認します。
    - 一致する認証コンテキスト ID が見つからない場合は、[クレーム チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge#claims-challenge-header-format)が発生します。

    ```csharp
    public void CheckForRequiredAuthContext(string method)
    {
        string authType = _commonDBContext.AuthContext.FirstOrDefault(x => x.Operation == method
                    && x.TenantId == _configuration["AzureAD:TenantId"])?.AuthContextId;
    
        if (!string.IsNullOrEmpty(authType))
        {
            HttpContext context = this.HttpContext;
            string authenticationContextClassReferencesClaim = "acrs";
    
            if (context == null || context.User == null || context.User.Claims == null
                || !context.User.Claims.Any())
            {
                throw new ArgumentNullException("No Usercontext is available to pick claims from");
            }
    
            Claim acrsClaim = context.User.FindAll(authenticationContextClassReferencesClaim).FirstOrDefault(x
                => x.Value == authType);
    
            if (acrsClaim == null || acrsClaim.Value != authType)
            {
                if (IsClientCapableofClaimsChallenge(context))
                {
                    string clientId = _configuration.GetSection("AzureAd").GetSection("ClientId").Value;
                    var base64str = Convert.ToBase64String(Encoding.UTF8.GetBytes("{\"access_token\":{\"acrs\":{\"essential\":true,\"value\":\"" + authType + "\"}}}"));
    
                    context.Response.Headers.Append("WWW-Authenticate", $"Bearer realm=\"\", authorization_uri=\"https://login.microsoftonline.com/common/oauth2/authorize\", client_id=\"" + clientId + "\", error=\"insufficient_claims\", claims=\"" + base64str + "\", cc_type=\"authcontext\"");
                    context.Response.StatusCode = (int)HttpStatusCode.Unauthorized;
                    string message = string.Format(CultureInfo.InvariantCulture, "The presented access tokens had insufficient claims. Please request for claims requested in the WWW-Authentication header and try again.");
                    context.Response.WriteAsync(message);
                    context.Response.CompleteAsync();
                    throw new UnauthorizedAccessException(message);
                }
                else
                {
                    throw new UnauthorizedAccessException("The caller does not meet the authentication  bar to carry our this operation. The service cannot allow this operation");
                }
            }
        }
    }
    ```

    Note

    クレーム チャレンジの形式については、[Microsoft ID プラットフォームのクレーム チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge)に関する記事で説明しています。
3. クライアント アプリケーションで、クレーム チャレンジをインターセプトし、ユーザーを Microsoft Entra ID に再度リダイレクトして、さらにポリシーを評価します。 次のコード スニペットは、[条件付きアクセス認証コンテキストを使用したステップアップ認証の実行](https://github.com/Azure-Samples/ms-identity-ca-auth-context/blob/main/README.md)に関するページのコード サンプルです。

    ```csharp
    internal static string ExtractHeaderValues(WebApiMsalUiRequiredException response)
    {
        if (response.StatusCode == System.Net.HttpStatusCode.Unauthorized && response.Headers.WwwAuthenticate.Any())
        {
            AuthenticationHeaderValue bearer = response.Headers.WwwAuthenticate.First(v => v.Scheme == "Bearer");
            IEnumerable<string> parameters = bearer.Parameter.Split(',').Select(v => v.Trim()).ToList();
            var errorValue = GetParameterValue(parameters, "error");
    
            try
            {
                // read the header and checks if it contains error with insufficient_claims value.
                if (null != errorValue && "insufficient_claims" == errorValue)
                {
                    var claimChallengeParameter = GetParameterValue(parameters, "claims");
                    if (null != claimChallengeParameter)
                    {
                        var claimChallenge = ConvertBase64String(claimChallengeParameter);
    
                        return claimChallenge;
                    }
                }
            }
            catch (Exception ex)
            {
                throw ex;
            }
        }
        return null;
    }
    ```

    Web API の呼び出しで例外を処理します。クレーム チャレンジが提示された場合、ユーザーを再び Microsoft Entra ID にリダイレクトして、さらに処理を行います。

    ```csharp
    try
    {
        // Call the API
        await _todoListService.AddAsync(todo);
    }
    catch (WebApiMsalUiRequiredException hex)
    {
        // Challenges the user if exception is thrown from Web API.
        try
        {
            var claimChallenge =ExtractHeaderValues(hex);
            _consentHandler.ChallengeUser(new string[] { "user.read" }, claimChallenge);
    
            return new EmptyResult();
        }
        catch (Exception ex)
        {
            _consentHandler.HandleException(ex);
        }
    
        Console.WriteLine(hex.Message);
    }
    return RedirectToAction("Index");
    ```
4. (省略可能) クライアントの機能を宣言します。 クライアント機能は、Web API などのリソース プロバイダー (RP) が、クライアント アプリケーションが要求の課題を理解しているかどうかを検出し、それに応じて応答をカスタマイズするのに役立ちます。 この機能は、すべての API クライアントがクレーム チャレンジを処理できるわけではなく、以前の一部のクライアントでは依然として別の応答が必要になる場合に便利であることがあります。 詳細については、「[クライアント機能](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge#client-capabilities)」のセクションを参照してください。

### 注意事項とレコメンデーション

アプリで認証コンテキストの値をハードコーディングしないでください。 アプリは、[MS Graph 呼び出しを使用して](https://learn.microsoft.com/ja-jp/graph/api/resources/authenticationcontextclassreference)、認証コンテキストの読み取りと適用を行う必要があります。 この方法は、[マルチテナント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-convert-app-to-be-multi-tenant)の場合に重要になります。 認証コンテキストの値は Microsoft Entra テナントによって異なり、Microsoft Entra ID Free エディションでは使用できません。 アプリがコードで認証コンテキストのクエリ、設定、使用を行う方法の詳細については、「 [条件付きアクセス認証コンテキストを使用してステップアップ認証を実行する」](https://github.com/Azure-Samples/ms-identity-ca-auth-context/blob/main/README.md)コード サンプルを参照してください。

アプリ自体が条件付きアクセス ポリシーのターゲットになる場合には認証コンテキストを使用しないでください。 この機能は、アプリケーションの一部で、ユーザーが高いレベルの認証を満たす必要がある場合に最適です。

### コード サンプル

- [条件付きアクセス認証コンテキストを使用して、Web アプリで高特権の操作のステップアップ認証を実行する](https://github.com/Azure-Samples/ms-identity-dotnetcore-ca-auth-context-app/blob/main/README.md)
- [条件付きアクセス認証コンテキストを使用して、Web API で高特権の操作のステップアップ認証を実行する](https://github.com/Azure-Samples/ms-identity-ca-auth-context/blob/main/README.md)
- [条件付きアクセス認証コンテキストを使用して、React シングルページ アプリケーションと Express Web API で高特権の操作のステップアップ認証を実行する](https://github.com/Azure-Samples/ms-identity-javascript-react-tutorial/tree/main/6-AdvancedScenarios/3-call-api-acrs)

### 条件付きアクセスの想定される動作における認証コンテキスト [ACR]

### 要求における認証コンテキストの明示的な充足

クライアントは、要求本文の要求を通じて、認証コンテキスト (ACRS) を持つトークンを明示的に要求できます。 ACRS が要求された場合、条件付きアクセスでは、すべてのチャレンジが完了した場合に、要求された ACRS でトークンを発行できます。

### テナントの条件付きアクセスによって認証コンテキストが保護されていない場合の想定される動作

条件付きアクセスは、ACRS 値に割り当てられているすべての条件付きアクセス ポリシーが満たされている場合に、トークンの要求で ACRS を発行できます。 条件付きアクセス ポリシーが ACRS 値に割り当てられていない場合でも、すべてのポリシー要件が満たされているため、要求が発行される可能性があります。

### ACRS が明示的に要求された場合に想定される動作の概要表

| ACRS の要求 | ポリシーの適用 | 制御が満たされているか | 要求に ACRS が追加されたか |
| --- | --- | --- | --- |
| あり | いいえ | あり | あり |
| あり | あり | いいえ | いいえ |
| あり | あり | あり | あり |
| あり | ACRS で構成されたポリシーはない | あり | あり |

### 日和見的な評価による暗黙的な認証コンテキストの充足

リソース プロバイダーは、オプションの "acrs" 要求をオプトインできます。 条件付きアクセスは、Microsoft Entra ID への新しいトークンを取得するためのラウンド トリップを回避するために、日和見的に ACRS をトークン要求に追加しようと試みます。 この評価では、条件付きアクセスによって認証コンテキストのチャレンジを保護するポリシーが既に満たされているかどうかの確認が行われ、満たされている場合はトークン要求に ACRS が追加されます。

Note

各トークンの種類は、個別にオプトインする必要があります (ID トークン、アクセス トークン)。

リソース プロバイダーがオプションの "acrs" 要求をオプトインしない場合、トークンで ACRS を取得する唯一の方法は、トークン要求で明示的に要求することです。 日和見評価の利点は得られません。そのため、必要な ACRS がトークン要求から欠落するたびに、リソース プロバイダーは要求に含まれる新しいトークンを取得するようクライアントに要求します。

### 暗黙的な ACRS の日和見的な評価における認証コンテキストとセッション制御で想定される動作

#### サインイン頻度 (間隔別)

条件付きアクセスは、現在存在するすべての認証要素の認証インスタンスがサインイン頻度の間隔に収まっている場合、ACRS の日和見的な評価における「サインイン頻度 (間隔別)」が満たされていると見なします。 いずれかの認証要素が古い場合、間隔によるサインイン頻度は満たされておらず、ACRS は日和見的にトークンで発行されません。

#### Cloud App Security (CAS)

条件付きアクセスでは、その要求中に CAS セッションが確立された場合、CAS セッション制御は日和見的 ACRS 評価に対して満たされていると見なされます。 たとえば、ある要求が届き、これに何らかの条件付きアクセス ポリシーが適用されて CAS セッションが強制され、さらに CAS セッションを要求する条件付きアクセス ポリシーがあった場合、CAS セッションが強制されるため、日和見的な評価の CAS セッション制御は満たされることになります。

### テナントに認証コンテキストを保護する条件付きアクセス ポリシーが含まれている場合の想定される動作

次の表は、ACRS がオポチュニスティック評価によってトークンのクレームに追加されるすべてのコーナーケースを示しています。

**ポリシー A**: "c1" acrs を要求する際に、ユーザー "Ariel" を除くすべてのユーザーから MFA を要求します。 **ポリシー B**: "c2" または "c3" acrs を要求する際に、ユーザー "Jay" を除くすべてのユーザーをブロックします。

| Flow | ACRS の要求 | ポリシーの適用 | 制御が満たされているか | 要求に ACRS が追加されたか |
| --- | --- | --- | --- | --- |
| Ariel がアクセス トークンを要求する | "c1" | None | はい ("c1" の場合)。 いいえ ("c2" と "c3" の場合) | "c1" (要求済み) |
| Ariel がアクセス トークンを要求する | "c2" | ポリシー B | ポリシー B によってブロックされる | None |
| Ariel がアクセス トークンを要求する | None | None | はい ("c1" の場合)。 いいえ ("c2" と "c3" の場合) | "c1" (ポリシー A から日和見的に追加) |
| Jay がアクセス トークンを要求する (MFA なし) | "c1" | ポリシー A | いいえ | None |
| Jay がアクセス トークンを要求する (MFA あり) | "c1" | ポリシー A | あり | "c1" (要求済み)、"c2" (ポリシー B から日和見的に追加)、"c3" (ポリシー B から日和見的に追加) |
| Jay がアクセス トークンを要求する (MFA なし) | "c2" | None | はい ("c2" と "c3" の場合)。 いいえ ("c1" の場合) | "c2" (要求済み)、"c3" (ポリシー B から日和見的に追加) |
| Jay がアクセス トークンを要求する (MFA あり) | "c2" | None | はい ("c1"、"c2"、"c3" の場合) | "c1" (A からのベスト エフォート)、"c2" (要求済み)、"c3" (ポリシー B から日和見的に追加) |
| Jay がアクセス トークンを要求する (MFA あり) | None | None | はい ("c1"、"c2"、"c3" の場合) | "c1"、"c2"、"c3" がすべて日和見的に追加 |
| Jay がアクセス トークンを要求する (MFA なし) | None | None | はい ("c2" と "c3" の場合)。 いいえ ("c1" の場合) | "c2"、"c3" がすべて日和見的に追加 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/developer-support-help-options"} -->
## Microsoft ID プラットフォーム開発者向けのサポートとヘルプのオプション - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-support-help-options
- Service: identity-platform
- Article date: 2023-05-31
- Summary: Microsoft Entra ID と Microsoft ID プラットフォームのその他のコンポーネントと統合される ID およびアクセス管理 (IAM) ソリューションを構築する際に役立つ情報を入手し、質問の答えを見つける方法について説明します。

ドキュメントに記載されていない問題を解決するために質問する必要がある場合は、専門家にご連絡ください。 ここでは、Microsoft ID プラットフォームと統合するアプリケーションを開発する際に、問題を解決するための推奨事項をいくつか紹介します。

### Azure サポート要求を作成する

[Image: Azure サポート]

さまざまな [Azure サポート オプションを調べて、最も適したプランを選択します](https://azure.microsoft.com/support/plans)。 Microsoft Entra 管理センターでは、サポート リクエストの作成と管理に関する次のオプションを使用できます。

- Azure サポート プランをお持ちの場合は、[こちらからサポート要求をオープン](https://entra.microsoft.com/#view/Microsoft_Azure_Support/NewSupportRequestV3Blade/callerName/ActiveDirectory/issueType/technical)します。
- 外部テナントで Microsoft Entra 外部 ID を使っている場合、現在、サポート リクエスト機能は外部テナントの技術的な問題には使用できません。 ただし、**[新しいサポート リクエスト]** ページの **[フィードバックの提供]** リンクを使用してフィードバックを提供できます。 または、Microsoft Entra ワークフォース テナントに切り替えて、[サポート リクエストを開く](https://entra.microsoft.com/#view/Microsoft_Azure_Support/NewSupportRequestV3Blade/callerName/ActiveDirectory/issueType/technical)ことができます。
- Azure のお客様でない場合は、 [ビジネス向け Microsoft サポート](https://support.serviceshub.microsoft.com/supportforbusiness)を使用してサポート リクエストを開くことができます。

### Microsoft Q&A に質問を投稿する

[Image: Microsoft Q & A]

ID アプリの開発に関する質問については、Microsoft のエンジニア、Azure Most Valuable Professionals (MVP)、およびエキスパー トコミュニティのメンバーから直接回答が得られます。

[Microsoft Q&A](https://learn.microsoft.com/ja-jp/answers/products/) は、Azure のコミュニティ サポートの推奨される情報源です。

Microsoft Q&A を検索しても問題に対する回答が見つからない場合は、新しい質問を送信します。 [質の高い質問](https://learn.microsoft.com/ja-jp/answers/articles/24951/how-to-write-a-quality-question.html)をするときは、次のタグのいずれかを使います。

| コンポーネント/領域 | Tags |
| --- | --- |
| Microsoft Entra 外部 ID/External Identities | [Microsoft Entra 外部 ID](https://aka.ms/microsoftentraexternalid) |
| Microsoft Entra B2B / External Identities | [Microsoft Entra 外部 ID](https://learn.microsoft.com/ja-jp/answers/tags/438/entra-external-id) |
| Azure AD B2C | [Microsoft Entra 外部 ID](https://learn.microsoft.com/ja-jp/answers/tags/438/entra-external-id) |
| その他のすべての Microsoft Entra 領域 | [Microsoft Entra ID](https://learn.microsoft.com/ja-jp/answers/tags/49/azure-active-directory) |
| Azure RBAC | [Azure ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/answers/tags/189/azure-rbac) |
| Azure Key Vault | [Azure Key Vault](https://learn.microsoft.com/ja-jp/answers/tags/5/azure-key-vault) |
| Microsoft Security | [Microsoft Defender for Cloud](https://learn.microsoft.com/ja-jp/answers/tags/392/defender-for-cloud) |
| Microsoft Sentinel | [Microsoft Sentinel](https://learn.microsoft.com/ja-jp/answers/tags/423/microsoft-sentinel) |
| Microsoft Entra Domain Services | [Microsoft Entra Domain Services](https://learn.microsoft.com/ja-jp/answers/tags/222/azure-active-directory-domain) |
| Azure Windows および Linux Virtual Machines | [Azure Virtual Machines](https://learn.microsoft.com/ja-jp/answers/tags/94/azure-virtual-machines) |

### GitHub の issue を作成する

[Image: GitHub イメージ]

Microsoft 認証ライブラリ (MSAL) のいずれかに関するヘルプが必要な場合は、GitHub のリポジトリで問題を開きます。

| MSAL | GitHub の問題の URL |
| --- | --- |
| MSAL for Android | https://github.com/AzureAD/microsoft-authentication-library-for-android/issues |
| MSAL Angular | https://github.com/AzureAD/microsoft-authentication-library-for-js/issues |
| iOS および macOS 用の MSAL | https://github.com/AzureAD/microsoft-authentication-library-for-objc/issues |
| MSAL Java | https://github.com/AzureAD/microsoft-authentication-library-for-java/issues |
| MSAL.js | https://github.com/AzureAD/microsoft-authentication-library-for-js/issues |
| MSAL.NET | https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues |
| MSAL Node | https://github.com/AzureAD/microsoft-authentication-library-for-js/issues |
| MSAL Python | https://github.com/AzureAD/microsoft-authentication-library-for-python/issues |
| MSAL React | https://github.com/AzureAD/microsoft-authentication-library-for-js/issues |

### 更新プログラムと新しいリリースに関する最新情報を入手する

[Image: 最新情報を入手]

- [Azure の更新情報](https://azure.microsoft.com/updates/?category=identity): 重要な製品の更新プログラム、ロードマップ、および発表について確認できます。
- [ドキュメントの最新情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/whats-new-docs): Microsoft ID プラットフォームのドキュメントの最新情報を確認できます。
- [Microsoft Entra ブログ](https://techcommunity.microsoft.com/t5/microsoft-entra-azure-ad-blog/bg-p/Identity): Microsoft Entra ID に関するニュースと情報を取得します。
- [技術コミュニティ](https://techcommunity.microsoft.com/t5/azure-active-directory-identity/bg-p/Identity/): 経験を共有し、エキスパートとの交流を通じて学ぶことができます。

### 製品のアイデアを共有する

Microsoft ID プラットフォームを改善するためのアイデアをお持ちですか? 他のユーザーが送信したアイデアを参照して投票したり、自分のアイデアを送信したりすることができます。

https://feedback.azure.com/d365community/forum/22920db1-ad25-ec11-b6e6-000d3a4f0789
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/enterprise-app-role-management"} -->
## ロール要求を構成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/enterprise-app-role-management
- Service: identity-platform
- Article date: 2023-06-09
- Summary: Microsoft Entra ID でエンタープライズ アプリケーション用の SAML トークン内に発行されるロール要求を構成する方法について説明します。

アプリケーションが承認された後に受け取るアクセス トークンのロール要求をカスタマイズできます。 トークンでカスタム ロールを想定するアプリケーションの場合は、この機能を使用します。 ロールは、必要な数だけ作成できます。

### 前提条件

- テナントが構成されている Microsoft Entra サブスクリプション。 詳細については、「 [クイック スタート: テナントを設定する」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)参照してください。
- テナントに追加されているエンタープライズ アプリケーション。 詳細については、「 [クイック スタート: エンタープライズ アプリケーションを追加する」を](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/add-application-portal)参照してください。
- アプリケーションでシングル サインオン (SSO) が構成されている。 詳細については、「 [エンタープライズ アプリケーションのシングル サインオンを有効にする」を](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/add-application-portal-setup-sso)参照してください。
- ロールに割り当てられているユーザー アカウント。 詳細については、「 [クイック スタート: ユーザー アカウントを作成して割り当てる」を](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/add-application-portal-assign-users)参照してください。

注意

この記事では、API を使用して、サービス プリンシパルでアプリケーション ロールを作成、更新、削除する方法について説明します。 アプリ ロールに新しいユーザー インターフェイスを使用するには、「 [アプリケーションにアプリ ロールを追加し、トークンで受け取る](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)」を参照してください。

### エンタープライズ アプリケーションを見つける

次の手順を実行して、エンタープライズ アプリケーションを見つけます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. **Entra ID**&gt;**Enterprise アプリ**&gt;**すべてのアプリケーション**を参照します。
3. 検索ボックスに既存のアプリケーションの名前を入力し、検索結果からアプリケーションを選択します。
4. アプリケーションを選択したら、概要ペインからオブジェクト ID をコピーします。

### ロールを追加する

Microsoft Graph Explorer を使用してエンタープライズ アプリケーションにロールを追加します。

1. 別のウィンドウで [Microsoft Graph Explorer を](https://developer.microsoft.com/graph/graph-explorer) 開き、テナントの管理者資格情報を使用してサインインします。

    注意

    クラウド アプリケーション管理者とアプリケーション管理者ロールは、このシナリオでは機能しません。特権ロール管理者を使用してください。
2. **[アクセス許可の変更]** を選択し、リスト内のおよび`Application.ReadWrite.All`のアクセス許可に対して `Directory.ReadWrite.All` を選択します。
3. 次の要求の `<objectID>` を、以前に記録したオブジェクト ID に置き換えてからクエリを実行します。

    `https://graph.microsoft.com/v1.0/servicePrincipals/<objectID>`
4. エンタープライズ アプリケーションは、サービス プリンシパルとも呼ばれます。 返されたサービス プリンシパル オブジェクトから **appRoles** プロパティを記録します。 次の例は、一般的な appRoles プロパティを示しています。

    ```json
    {
      "appRoles": [
        {
          "allowedMemberTypes": [
            "User"
          ],
          "description": "msiam_access",
          "displayName": "msiam_access",
          "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
          "isEnabled": true,
          "origin": "Application",
          "value": null
        }
      ]
    }
    ```
5. Graph エクスプローラーで、メソッドを **GET** から **PATCH** に変更します。
6. Graph エクスプローラーの **[要求本文** ] ウィンドウに以前に記録した appRoles プロパティをコピーし、新しいロール定義を追加し、[ **クエリの実行** ] を選択してパッチ操作を実行します。 成功メッセージにより、ロールの作成が確認されます。 次の例は、 *管理者* ロールの追加を示しています。

    ```json
    {
      "appRoles": [
        {
          "allowedMemberTypes": [
            "User"
          ],
          "description": "msiam_access",
          "displayName": "msiam_access",
          "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
          "isEnabled": true,
          "origin": "Application",
          "value": null
        },
        {
          "allowedMemberTypes": [
            "User"
          ],
          "description": "Administrators Only",
          "displayName": "Admin",
          "id": "11bb11bb-cc22-dd33-ee44-55ff55ff55ff",
          "isEnabled": true,
          "origin": "ServicePrincipal",
          "value": "Administrator"
        }
      ]
    }
    ```

    要求本文には、新しいロールに加えて `msiam_access` ロール オブジェクトを含める必要があります。 要求本文に既存のロールを含めなくすると、 **appRoles** オブジェクトから削除されます。 また、組織が必要とする数のロールを追加できます。 SAML 応答の要求値として、これらのロールの値が送信されます。 新しいロールの ID の GUID 値を生成するには、 [オンライン GUID/UUID ジェネレーター](https://www.guidgenerator.com/)などの Web ツールを使用します。 応答の appRoles プロパティには、クエリの要求本文の内容が含まれます。

### 属性の編集

属性を更新して、トークンに含まれるロール要求を定義します。

1. Microsoft Entra 管理センターでアプリケーションを見つけて、左側のメニューで [ **シングル サインオン** ] を選択します。
2. [ **属性と要求** ] セクションで、[編集] を選択 **します**。
3. [ **新しい要求の追加] を選択します**。
4. [ **名前** ] ボックスに、属性名を入力します。 この例では、 **要求名としてロール名** を使用します。
5. **[名前空間**] ボックスは空白のままにします。
6. **ソース属性**の一覧から **user.assignedroles** を選択します。
7. **[保存] を選択します**。 新しい **ロール名** 属性が [ **属性と要求** ] セクションに表示されます。 これで、アプリケーションにサインインするときに、この要求がアクセス トークンに含まれるようになります。

### ロールを割り当てる

より多くのロールでサービス プリンシパルを修正したら、対応するロールにユーザーを割り当てることができます。

1. Microsoft Entra 管理センターで、ロールが追加されたアプリケーションを見つけます。
2. 左側のメニューで [ **ユーザーとグループ** ] を選択し、新しいロールを割り当てるユーザーを選択します。
3. ウィンドウの上部にある **[割り当ての編集]** を選択して、ロールを変更します。
4. [ **選択なし**] を選択し、一覧からロールを選択し、[選択] を **選択します**。
5. [ **割り当て]** を選択して、ユーザーにロールを割り当てます。

### ロールを更新する

既存のロールを更新するには、以下の手順を実行します。

1. [Microsoft Graph エクスプローラー](https://developer.microsoft.com/graph/graph-explorer)を開きます。
2. Graph Explorer サイトに特権ロール管理者としてサインインします。
3. 次の要求にある `<objectID>` を、概要ペインに記載されたアプリケーションのオブジェクト ID に置き換え、クエリを実行します。

    `https://graph.microsoft.com/v1.0/servicePrincipals/<objectID>`
4. 返されたサービス プリンシパル オブジェクトから **appRoles** プロパティを記録します。
5. Graph エクスプローラーで、メソッドを **GET** から **PATCH** に変更します。
6. 以前に記録した appRoles プロパティを Graph エクスプローラーの **[要求本文** ] ウィンドウにコピーし、ロール定義を更新して、[ **クエリの実行** ] を選択してパッチ操作を実行します。

### ロールの削除

既存のロールを削除するには、以下の手順を実行します。

1. [Microsoft Graph エクスプローラー](https://developer.microsoft.com/graph/graph-explorer)を開きます。
2. Graph Explorer サイトに特権ロール管理者としてサインインします。
3. 次の要求にある `<objectID>` を、Azure portal の概要ペインに記載されたアプリケーションのオブジェクト ID に置き換え、クエリを実行します。

    `https://graph.microsoft.com/v1.0/servicePrincipals/<objectID>`
4. 返されたサービス プリンシパル オブジェクトから **appRoles** プロパティを記録します。
5. Graph エクスプローラーで、メソッドを **GET** から **PATCH** に変更します。
6. 以前に記録した appRoles プロパティを Graph エクスプローラーの **[要求本文** ] ウィンドウにコピーし、削除するロールの **IsEnabled** 値を **false** に設定し、[ **クエリの実行** ] を選択してパッチ操作を実行します。 ロールを削除するには、まず無効にする必要があります。
7. ロールが無効になった後、 **appRoles** セクションからそのロール ブロックを削除します。 メソッドを **PATCH** のままにして、[クエリの **実行** ] をもう一度選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/federation-metadata"} -->
## Microsoft Entra フェデレーション メタデータ - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/federation-metadata
- Service: identity-platform
- Article date: 2024-10-01
- Summary: この記事では、Microsoft Entra ID が Microsoft Entra トークンを受け入れるサービスに対して発行するフェデレーション メタデータ ドキュメントについて説明します。

Microsoft Entra ID は、Microsoft Entra ID が発行するセキュリティ トークンを受け入れるように構成されているサービスのフェデレーション メタデータ ドキュメントを発行します。 フェデレーション メタデータ ドキュメントの形式は、「[Web Services Federation Language (WS-Federation) Version 1.2](https://docs.oasis-open.org/wsfed/federation/v1.2/os/ws-federation-1.2-spec-os.html)」で説明されています。これは、[OASIS SAML (Security Assertion Markup Language) v2.0 のメタデータ](https://docs.oasis-open.org/security/saml/v2.0/saml-metadata-2.0-os.pdf)の拡張です。

### テナント固有およびテナント独立のメタデータ エンドポイント

Microsoft Entra ID は、テナント固有およびテナント独立のエンドポイントを発行します。

テナント固有のエンドポイントは、特定のテナント用に設計されています。 テナント固有のフェデレーション メタデータには、テナント固有の発行者とエンドポイントの情報など、テナントに関する情報が含まれます。 単一のテナントにアクセスを制限するアプリケーションでは、テナント固有のエンドポイントを使用します。

テナント独立のエンドポイントは、すべての Microsoft Entra テナントに共通する情報を提供します。 この情報は、 *login.microsoftonline.com* でホストされているテナントに適用され、テナント全体で共有されます。 マルチテナント アプリケーションの場合は、特定のテナントに関連付けられていないため、テナント独立のエンドポイントをお勧めします。

### フェデレーション メタデータ エンドポイント

Microsoft Entra ID は、フェデレーション メタデータを `https://login.microsoftonline.com/<TenantDomainName>/FederationMetadata/2007-06/FederationMetadata.xml`で発行します。

**テナント固有のエンドポイント**の場合、`TenantDomainName` に次の種類のいずれかを指定できます。

- Microsoft Entra テナントの登録済みドメイン名 (例: `contoso.onmicrosoft.com`)。
- `aaaabbbb-0000-cccc-1111-dddd2222eeee`など、ドメインの変更できないテナント ID。

**テナント独立のエンドポイントの場合**、`TenantDomainName` は `common` です。 このドキュメントでは、login.microsoftonline.com でホストされているすべての Microsoft Entra テナントに共通するフェデレーション メタデータの要素のみを示します。

たとえば、テナント固有のエンドポイントは、 `https://login.microsoftonline.com/contoso.onmicrosoft.com/FederationMetadata/2007-06/FederationMetadata.xml`にすることができます。 テナント独立のエンドポイントは、https://login.microsoftonline.com/common/FederationMetadata/2007-06/FederationMetadata.xml です。 ブラウザーにこの URL を入力することで、フェデレーション メタデータ ドキュメントを表示できます。

### フェデレーション メタデータの内容

次のセクションでは、Microsoft Entra ID によって発行されたトークンを使うサービスに必要な情報を提供します。

#### エンティティ ID

`EntityDescriptor` 要素は `EntityID` 属性を含みます。 `EntityID` 属性の値は発行者、つまり、トークンを発行した Security Token Service (STS) を表します。 トークンを受信したときに、発行者を検証することが重要です。

次のメタデータは、`EntityDescriptor` 要素を含む、サンプルのテナント固有の `EntityID` 要素を示しています。

```xml
<EntityDescriptor
xmlns="urn:oasis:names:tc:SAML:2.0:metadata"
ID="_00aa00aa-bb11-cc22-dd33-44ee44ee44ee"
entityID="https://sts.windows.net/00aa00aa-bb11-cc22-dd33-44ee44ee44ee/">
```

テナント独立のエンドポイントのテナント ID を自分のテナント ID に置き換えて、テナント固有の `EntityID` 値を作成することができます。 結果の値は、トークンの発行者と同じになります。 この戦略では、マルチテナント アプリケーションを使用して特定のテナントの発行者を検証できます。

次のメタデータは、テナント独立の `EntityID` 要素のサンプルを示します。 なお、 `{tenant}` はリテラルであり、プレースホルダーではないことに注意してください。

```xml
<EntityDescriptor
xmlns="urn:oasis:names:tc:SAML:2.0:metadata"
ID="="_aaaabbbb-0000-cccc-1111-dddd2222eeee"
entityID="https://sts.windows.net/{tenant}/">
```

#### トークン署名証明書

サービスが Microsoft Entra テナントによって発行されたトークンを受信するとき、トークンの署名は、フェデレーション メタデータ ドキュメントで発行された署名キーによって、検証される必要があります。 フェデレーション メタデータには、テナントでトークンの署名に使用される証明書の公開部分が含まれています。 証明書の未加工のバイト数は、 `KeyDescriptor` 要素にあります。 トークン署名証明書が署名で有効なのは、`use` 属性の値が `signing` の場合だけです。

Microsoft Entra ID によって発行されたフェデレーション メタデータ ドキュメントには、Microsoft Entra ID によって署名証明書の更新が準備されているときなどに、複数の署名キーが含まれている可能性があります。 フェデレーション メタデータ ドキュメントに複数の証明書が含まれている場合、トークンを検証するサービスは、ドキュメント内のすべての証明書をサポートする必要があります。

次のメタデータは、署名キーを含むサンプルの `KeyDescriptor` 要素を示しています。

```xml
<KeyDescriptor use="signing">
<KeyInfo xmlns="https://www.w3.org/2000/09/xmldsig#">
<X509Data>
<X509Certificate>
aB1cD2eF-3gH4i...J5kL6-mN7oP8qR=
</X509Certificate>
</X509Data>
</KeyInfo>
</KeyDescriptor>
```

`KeyDescriptor` 要素は、フェデレーション メタデータ ドキュメントでは、WS-Federation 固有のセクションと SAML 固有のセクションという 2 つの場所にあります。 両方のセクションで発行された証明書は同じになります。

WS-Federation 固有のセクションで、WS-Federation メタデータ リーダーは、`RoleDescriptor` 型を含む `SecurityTokenServiceType` 要素から証明書を読み取ります。

`RoleDescriptor` 要素の例を次に示します。

```xml
<RoleDescriptor xmlns:xsi="https://www.w3.org/2001/XMLSchema-instance" xmlns:fed="https://docs.oasis-open.org/wsfed/federation/200706" xsi:type="fed:SecurityTokenServiceType" protocolSupportEnumeration="https://docs.oasis-open.org/wsfed/federation/200706">
```

SAML に固有のセクションで、WS-Federation メタデータ リーダーは、 `IDPSSODescriptor` 要素から証明書を読み取ります。

`IDPSSODescriptor` 要素の例を次に示します。

```xml
<IDPSSODescriptor protocolSupportEnumeration="urn:oasis:names:tc:SAML:2.0:protocol">
```

テナント固有の証明書とテナント独立の証明書の形式には、違いはありません。

#### WS-Federation エンドポイントの URL

フェデレーション メタデータには、WS-Federation プロトコルで Microsoft Entra ID がシングル サインインとシングル サインアウトに使う URL が含まれています。 このエンドポイントは `PassiveRequestorEndpoint` 要素にあります。

次のメタデータは、テナント固有のエンドポイントに対するサンプルの `PassiveRequestorEndpoint` 要素を示しています。

```xml
<fed:PassiveRequestorEndpoint>
<EndpointReference xmlns="https://www.w3.org/2005/08/addressing">
<Address>
https://login.microsoftonline.com/aaaabbbb-0000-cccc-1111-dddd2222eeee/wsfed
</Address>
</EndpointReference>
</fed:PassiveRequestorEndpoint>
```

テナント独立のエンドポイントの場合は、次の例に示すように、WS-Federation URL は WS-Federation エンドポイントにあります。

```xml
<fed:PassiveRequestorEndpoint>
<EndpointReference xmlns="https://www.w3.org/2005/08/addressing">
<Address>
https://login.microsoftonline.com/common/wsfed
</Address>
</EndpointReference>
</fed:PassiveRequestorEndpoint>
```

#### SAML プロトコル エンドポイントの URL

フェデレーション メタデータには、SAML 2.0 プロトコルで Microsoft Entra ID がシングル サインインとシングル サインアウトに使う URL が含まれています。 これらのエンドポイントは、 `IDPSSODescriptor` 要素にあります。

サインイン URL とサインアウト URL は、`SingleSignOnService` 要素と `SingleLogoutService` 要素にあります。

次のメタデータは、テナント固有のエンドポイントに対するサンプルの `PassiveResistorEndpoint` を示しています。

```xml
<IDPSSODescriptor protocolSupportEnumeration="urn:oasis:names:tc:SAML:2.0:protocol">
…
    <SingleLogoutService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="https://login.microsoftonline.com/contoso.onmicrosoft.com/saml2" />
    <SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="https://login.microsoftonline.com/contoso.onmicrosoft.com/saml2" />
  </IDPSSODescriptor>
```

同様に、次の例に示すように、共通の SAML 2.0 プロトコル エンドポイントのエンドポイントは、テナント独立のフェデレーション メタデータに発行されます。

```xml
<IDPSSODescriptor protocolSupportEnumeration="urn:oasis:names:tc:SAML:2.0:protocol">
…
    <SingleLogoutService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="https://login.microsoftonline.com/common/saml2" />
    <SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="https://login.microsoftonline.com/common/saml2" />
  </IDPSSODescriptor>
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-applications-are-added"} -->
## アプリを Microsoft Entra ID に追加する方法と理由 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-applications-are-added
- Service: identity-platform
- Article date: 2022-10-26
- Summary: Microsoft Entra ID にアプリケーションを追加する意味とその方法

Microsoft Entra ID には、2 つの表現のアプリケーションがあります。

- [アプリケーション オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals#application-object) - 例外がありますが、アプリケーション オブジェクトはアプリケーションの定義と見なすことができます。
- [サービス プリンシパル](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals#service-principal-object) - アプリケーションのインスタンスと見なすことができます。 一般的に、サービス プリンシパルはアプリケーション オブジェクトを参照し、1 つのアプリケーション オブジェクトは複数のディレクトリの複数のプリンシパルによって参照されます。

### アプリケーション オブジェクトの概要とその由来

Microsoft Entra 管理センターで [アプリケーション オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals#application-object) を管理するには、 [アプリの登録エクスペリエンスを](https://entra.microsoft.com/#view/Microsoft_AAD_RegisteredApps/ApplicationsListBlade) 使用します。 アプリケーション オブジェクトは、Microsoft Entra ID に対するアプリケーションについて記述します。アプリケーション オブジェクトはアプリケーションの定義と考えることができます。これにより、サービスは設定に基づいてアプリケーションにトークンを発行する方法を知ることができます。 他のディレクトリ内のサービス プリンシパルをサポートするマルチテナント アプリケーションであっても、アプリケーション オブジェクトはそのホーム ディレクトリにのみ存在します。 アプリケーション オブジェクトには、次のいずれかを含めることができます (ただし、これらに限定されません)。

- 名前、ロゴ、発行元
- リダイレクト URI
- シークレット (アプリケーションの認証に使用される対称キーまたは非対称キー)
- API の依存関係 (OAuth)
- 発行済みの API/リソース/スコープ (OAuth)
- アプリ ロール
- シングル サインオン (SSO) メタデータと構成
- ユーザー プロビジョニングのメタデータと構成
- プロキシのメタデータと構成

アプリケーション オブジェクトは、以下のような複数の経路で作成できます。

- Microsoft Entra 管理センターでのアプリケーションの登録
- Visual Studio を使用して新しいアプリケーションを作成し、Microsoft Entra 認証を使用するように構成する
- 管理者がアプリ ギャラリーからアプリケーションを追加するとき (これによってサービス プリンシパルも作成されます)
- Microsoft Graph API または PowerShell を使用して新しいアプリケーションを作成する
- Azure でのさまざまな開発者エクスペリエンスや、デベロッパー センターでの API エクスプローラー エクスペリエンスなど、その他多数

### サービス プリンシパルの概要とその由来

Microsoft Entra 管理センターで [サービス プリンシパル](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals#service-principal-object) を管理するには、 [Enterprise Applications エクスペリエンスを](https://entra.microsoft.com/#blade/Microsoft_AAD_IAM/StartboardApplicationsMenuBlade/AllApps/menuId/) 使用します。 サービス プリンシパルは、実際には Microsoft Entra ID に接続するアプリケーションを制御するものであり、ディレクトリ内のアプリケーションのインスタンスと考えることができます。 どのアプリケーションでも、最大で 1 つの ("ホーム" ディレクトリに登録されている) アプリケーション オブジェクトと、アプリケーションが動作する各ディレクトリ内のアプリケーションのインスタンスを表す 1 つ以上のサービス プリンシパル オブジェクトを持つことができます。

サービス プリンシパルには、以下を含めることができます。

- アプリケーション ID プロパティを使用したアプリケーション オブジェクトへの参照
- ローカル ユーザーとグループ アプリケーション ロールの割り当ての記録
- ローカル ユーザーとアプリケーションに許可された管理アクセス許可の記録
    - 例: 特定のユーザーの電子メールにアクセスするためのアプリケーションに対するアクセス許可
- 条件付きアクセス ポリシーを含むローカル ポリシーの記録
- アプリケーションの代替ローカル設定の記録
    - 要求変換ルール
    - 属性マッピング (ユーザーのプロビジョニング)
    - ディレクトリ固有のアプリ ロール (アプリケーションがカスタム ロールをサポートする場合)
    - ディレクトリ固有の名前またはロゴ

アプリケーション オブジェクトと同様に、サービス プリンシパルも以下のような複数の経路で作成できます。

- ユーザーが Microsoft Entra ID と統合されたサードパーティ アプリケーションにサインインするとき
    - サインイン中、ユーザーのプロファイルにアプリケーションがアクセスするための許可とその他のアクセス許可を与えるように求められます。 最初のユーザーがそれに同意した時点で、アプリケーションを表すサービス プリンシパルがディレクトリに追加されます。
- ユーザーが Microsoft 365、Microsoft Entra ID、Microsoft Azure などの Microsoft オンライン サービスを使用またはサインインする場合。
    - Microsoft サービスを初めて使用する場合、サービスの配信に使用されるさまざまな Microsoft サービス ID を表す 1 つ以上のサービス プリンシパルがディレクトリに作成される場合があります。 この "Just-In-Time" プロビジョニングは、多くの場合、バックグラウンド プロセスの一部として、いつでも行われる可能性があります。 まれに、作成される Microsoft サービス プリンシパルに、"ディレクトリ 閲覧者" などのディレクトリ ロールが割り当てられることもあります。
    - SharePoint Online などの一部の Microsoft サービスでは、ワークフローを含むコンポーネント間で安全に通信できるようにするために、継続的にサービス プリンシパルが作成されます。
- 管理者がアプリ ギャラリーからアプリケーションを追加するとき (これによって基になるアプリケーション オブジェクトも作成されます)
- [Microsoft Entra アプリケーション プロキシ](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy)を使用するアプリケーションを追加する
- SAML またはパスワード SSO を使用してアプリケーションを SSO 用に接続する
- Microsoft Graph API または PowerShell でプログラムを使用する

### アプリケーション オブジェクトとサービス プリンシパルの相互の関係

アプリケーションには、ホーム ディレクトリ内に 1 つのアプリケーション オブジェクトがあり、そのアプリケーション オブジェクトは、アプリケーションが動作する各ディレクトリ (アプリケーションのホーム ディレクトリを含む) 内の 1 つ以上のサービス プリンシパルから参照されます。

[Image: アプリ オブジェクトとサービス プリンシパルの関係を示します]

上の図では、Microsoft はアプリケーションを発行するために使用する 2 つのディレクトリを内部的に保持しています (左側)。

- 1 つはマイクロソフトのアプリ用 (Microsoft サービス ディレクトリ)
- 1 つは事前に統合されたサードパーティのアプリケーション用 (アプリ ギャラリー ディレクトリ)

Microsoft Entra ID と統合するアプリケーションのパブリッシャー/ベンダーには、発行ディレクトリが必要です (右側の "サービスとしてのソフトウェア (SaaS) ディレクトリ")。

自分で追加するアプリケーション (図では **アプリ (自分のアプリ)** として表されます) には、次のものが含まれます。

- 開発したアプリ (Microsoft Entra ID と統合)
- SSO 用に接続したアプリ
- Microsoft Entra アプリケーション プロキシを使用して発行したアプリ

#### エラーと例外

- すべてのサービス プリンシパルがアプリケーション オブジェクトを逆参照するわけではありません。 Microsoft Entra ID が最初に構築された時点では、アプリケーションに提供されるサービスははるかに限定的であり、サービス プリンシパルはアプリケーション ID を確立するのに十分でした。 元のサービス プリンシパルは、Windows Server Active Directory サービス アカウントとよく似ていました。 このため、最初にアプリケーション オブジェクトを作成しなくても、 [Microsoft Graph PowerShell](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/overview) の使用など、さまざまな経路を通じてサービス プリンシパルを作成することはできます。 Microsoft Graph API では、サービス プリンシパルを作成する前に、アプリケーション オブジェクトが必要です。
- 現在、このような情報の中にはプログラムによって公開されていないものがあります。 次の情報は UI でのみ使用できます。
    - 要求変換ルール
    - 属性マッピング (ユーザーのプロビジョニング)
- サービス プリンシパル オブジェクトおよびアプリケーション オブジェクトの詳細については、Microsoft Graph API のリファレンス ドキュメントを参照してください。
    - [アプリケーション](https://learn.microsoft.com/ja-jp/graph/api/resources/application)
    - [サービス プリンシパル](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal)

### アプリケーションがMicrosoft Entra ID と統合される理由

アプリケーションは、次のような Microsoft Entra ID が提供するサービスを利用するために Microsoft Entra ID に追加されます。

- アプリケーションの認証と承認
- ユーザーの認証と承認
- フェデレーションまたはパスワードを使用するSSO
- ユーザーのプロビジョニングと同期
- ロール ベースのアクセス制御 (RBAC) - ディレクトリを使用して、アプリケーション内でロールに基づく承認チェックを実行するためのアプリケーション ロールを定義します
- OAuth 承認サービス (Microsoft 365 や他の Microsoft アプリケーションによって API/リソースへのアクセスを承認するために使用されます)
- アプリケーションの発行とプロキシ。プライベート ネットワークからインターネットにアプリケーションを発行します。
- ディレクトリ スキーマ拡張属性 - [サービス プリンシパルとユーザー オブジェクトのスキーマを拡張して](https://learn.microsoft.com/ja-jp/entra/identity-platform/schema-extensions) 、Microsoft Entra ID に追加データを格納する

### Microsoft Entra インスタンスにアプリケーションを追加する権限のあるユーザー

既定ではディレクトリ内のすべてのユーザーが、開発しているアプリケーション オブジェクトを登録する権限を持ち、同意によって共有するアプリケーションまたは組織データにアクセスできるアプリケーションを決定できます。 ディレクトリ内で、アプリケーションにサインインし、同意を許可した最初のユーザーの場合、テナントにサービス プリンシパルが作成されます。 それ以外の場合、同意の許可情報は既存のサービス プリンシパルに格納されます。

アプリケーションへの登録と同意をユーザーに許可することは、最初は心配かもいれませんが、以下の点に留意してください。

- アプリケーションは、長い間、登録されたりディレクトリに記録されたりしなくても、ユーザー認証に Windows Server Active Directory を利用することができました。 現在では、いくつのアプリケーションがどのような目的でディレクトリを使用しているかを正確に認識できるようになっています。
- これらの責任をユーザーに委ねることで、管理主導のアプリケーション登録と公開プロセスの必要がなくなります。 Active Directory フェデレーション サービス (ADFS) では、開発者に代わって管理者が証明書利用者としてアプリケーションを追加することが必要な場合がありました。 今では開発者がセルフ サービスできます。
- ユーザーがビジネス目的で組織のアカウントを使用してアプリケーションにサインインするのは良いことです。 後でユーザーが組織を離れると、自動的に使用していたアプリケーションのアカウントにアクセスできなくなります。
- どのようなデータがどのアプリケーションと共有されていたのかについての記録を残すのは良いことです。 データはかつてより移動性が高くなっており、誰がどのデータをどのアプリケーションと共有したかについての明確な記録があると便利です。
- Microsoft Entra ID を OAuth に使用する API 所有者は、そのユーザーがアプリケーションに与えることができるアクセス許可および管理者が同意する必要があるアクセス許可を厳密に決定します。 ユーザーの同意はそのユーザー自身のデータと機能に限定されますが、管理者だけはより大きな範囲とより重要なアクセス許可に同意することができます。
- ユーザーがデータへのアクセスをアプリケーションに追加または許可すると、そのイベントを監査できるので、Microsoft Entra 管理センター内の監査レポートを表示して、アプリケーションがどのようにディレクトリに追加されたかを判断することができます。

それでもディレクトリ内のユーザーが管理者の承認なしにアプリケーションの登録とアプリケーションへのサインインを実行できないようにするには、これらの機能を無効にするように変更できる 2 つの設定があります。

- 組織内のユーザーの同意設定を変更するには、「 [ユーザーがアプリケーションに同意する方法を構成する](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-user-consent)」を参照してください。
- ユーザーが自分のアプリケーションを登録できないようにするには:

    1. Microsoft Entra 管理センターで、 **Entra ID**&gt;**Users**&gt;**User 設定**を参照します。
    2. [ **ユーザーはアプリケーションを登録できます]** を **[いいえ**] に変更します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-add-credentials"} -->
## Microsoft Entra ID でアプリの資格情報を追加および管理する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials
- Service: identity-platform
- Article date: 2026-11-12
- Summary: セキュリティで保護されたアプリ認証のために Microsoft Entra で証明書、クライアント シークレット、およびフェデレーション資格情報を構成する方法について説明します。

機密クライアント アプリケーションを構築する場合、資格情報を効果的に管理することが重要です。 この記事では、Microsoft Entra のアプリ登録にクライアント証明書、フェデレーション ID 資格情報、またはクライアント シークレットを追加する方法について説明します。 これらの資格情報を使用すると、ユーザーの操作なしでアプリケーション自体を安全に認証し、Web API にアクセスできます。

### [前提条件]

[クイック スタート: Microsoft Entra ID にアプリを登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)

外部テナントMicrosoft Entra 外部 IDでは、招待されたユーザーを含むアプリ所有者にアプリケーション開発者ロールを割り当てて、所有しているアプリの登録の資格情報やその他のプロパティを管理する必要があります。 アプリケーション管理者ロールとクラウド アプリケーション管理者ロールは、所有権に関係なく、より広範なアプリケーション管理アクセス許可を提供します。 既定のアクセス許可とアプリケーション管理ロールの詳細については、「 [外部テナントでの既定のユーザーアクセス許可](https://learn.microsoft.com/ja-jp/entra/external-id/customers/reference-user-permissions#default-permissions)」を参照してください。

### アプリケーションに資格情報を追加する

機密クライアント アプリケーションの資格情報を作成する場合:

- アプリケーションを運用環境に移行する前に、クライアント シークレットの代わりに証明書を使用することをお勧めします。 証明書の使用方法の詳細については、 [Microsoft ID プラットフォーム アプリケーション認証証明書の資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials)の手順を参照してください。
- テスト目的で、自己署名証明書を作成し、それに対して認証するようにアプリを構成できます。 ただし、 **運用環境では**、既知の証明機関によって署名された証明書を購入し、 [Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/general/overview) を使用して証明書のアクセスと有効期間を管理する必要があります。

クライアント シークレットの脆弱性の詳細については、「シークレット [ベースの認証からアプリケーションを移行する](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/migrate-applications-from-secrets)」を参照してください。

## [証明書を追加する](#tab/certificate)
*公開キー*と呼ばれることもあります。証明書は、クライアント シークレットよりも安全であると見なされるため、推奨される資格情報の種類です。

1. Microsoft Entra 管理センター の **アプリの登録** でアプリケーションを選びます。
2. **証明書とシークレット**&gt;**Certificates**&gt;**証明書のアップロード**を選択します。
3. アップロードするファイルを選択します。 *.cer*、*.pem*、*.crt* のいずれかのファイル形式である必要があります。
4. [**] を選択し、[**] を追加します。
5. クライアント アプリケーション コードで使用する証明書 **の拇印** を記録します。

    [Image: アプリの登録の [証明書とシークレット] ウィンドウに [証明書] タブが表示されているMicrosoft Entra 管理センターのスクリーンショット。]

## [クライアント シークレットを追加する](#tab/client-secret)
クライアント シークレットは、*アプリケーション パスワード* とも呼ばれ、アプリで自身を識別するために証明書の代わりに使用できる文字列値です。

クライアント シークレットは証明書やフェデレーション資格情報よりも安全性が低いため、運用環境では **使用しないでください** 。 ローカル アプリの開発には便利ですが、運用環境で実行されているアプリケーションの証明書またはフェデレーション資格情報を使用して、セキュリティを強化することが不可欠です。

1. Microsoft Entra 管理センター の **アプリの登録** でアプリケーションを選びます。
2. **[証明書とシークレット**&gt;**クライアント シークレット**&gt;**新しいクライアント シークレット**を選択します。
3. クライアント シークレットの説明を追加します。
4. シークレットの有効期限を選択するか、カスタムの有効期間を指定します。

    - クライアント シークレットの有効期間は、2 年間 (24 か月) 以下に制限されています。 24 か月を超えるカスタムの有効期間を指定することはできません。
    - Microsoft では、有効期限の値は 12 か月未満に設定することをお勧めしています。
5. [**] を選択し、[**] を追加します。
6. クライアント アプリケーション コードで使用するクライアント シークレット **値** を記録します。 このページを終了しても、このシークレット値は *再び表示されません* 。

    [Image: アプリの登録の [証明書とシークレット] ウィンドウの [クライアント シークレット] タブを示す、Microsoft Entra 管理センターのスクリーンショット。]

注

サービス プリンシパルを自動的に作成する Azure DevOps のサービス接続を使用している場合は、クライアント シークレットを直接更新するのではなく、Azure DevOps ポータル サイトで更新する必要があります。 Azure DevOps ポータル サイトからクライアント シークレットを更新する方法については、「Azure [Resource Manager サービス接続のトラブルシューティング](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/release/azure-rm-endpoint#service-principals-token-expired)」を参照してください。

## [フェデレーション資格情報を追加する](#tab/federated-credential)
フェデレーション ID 資格情報は、ワークロード (GitHub Actions、Kubernetes で実行されているワークロード、Azure 以外のコンピューティング プラットフォームで実行されているワークロードなど) が、[ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)を使用してシークレットを管理することなく Microsoft Entra で保護されたリソースにアクセスできるようにする資格情報の一種です。

フェデレーション資格情報を追加するには、次の手順に従います。

1. Microsoft Entra 管理センターの **アプリの登録** でアプリケーションを選択します。
2. **証明書 & シークレット**&gt;**フェデレーション資格情報**&gt;**資格情報の追加** を選択します。

    [Image: アプリの登録の [証明書とシークレット] ウィンドウが表示されているMicrosoft Entra 管理センターのスクリーンショット。]
3. [ **フェデレーション資格情報シナリオ** ] ドロップダウン ボックスで、サポートされているシナリオのいずれかを選択し、対応するガイダンスに従って構成を完了します。

    - 別のテナントのAzure Key Vaultを使用してテナント内のデータを暗号化するための**カスタマー マネージド キー**。
    - **Azure リソースをデプロイする GitHub Actions** で、アプリケーションのトークンを取得し、資産を Azure にデプロイするための [GitHub ワークフローを構成](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust#github-actions)します。
    - **Kubernetes から Azure リソースにアクセス**して、アプリケーションのトークンを取得し、Azure リソースにアクセスするように [Kubernetes サービス アカウント](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust#kubernetes)を構成します。
    - **他の発行者**。これは、アプリケーションのトークンを取得して Azure リソースにアクセスするために、[マネージド ID を信頼](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust#other-identity-providers)するか、外部 [OpenID Connect プロバイダー](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-config-app-trust-managed-identity) によって管理される ID を信頼するようにアプリケーションを構成するためのものです。

フェデレーション資格情報を使用してアクセス トークンを取得する方法の詳細については、 [Microsoft ID プラットフォームと OAuth 2.0 クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow#third-case-access-token-request-with-a-federated-credential)を参照してください。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-add-redirect-uri"} -->
## アプリケーションにリダイレクト URI を追加する方法 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri
- Service: identity-platform
- Article date: 2026-05-14
- Summary: Microsoft Entra でアプリケーションにリダイレクト URI を追加して、認証トークンを安全に処理し、アプリのセキュリティを強化する方法について説明します。

ユーザーをサインインさせるには、アプリケーションで、パラメーターとして指定されたリダイレクト URI を使用して、Microsoft Entra 承認エンドポイントにログイン要求を送信する必要があります。 リダイレクト URI は、Microsoft Entra 認証サーバーが承認コードとアクセス トークンのみを目的の受信者に送信することを保証する重要なセキュリティ機能です。

### [前提条件]

- [クイック スタート: Microsoft Entra ID でアプリを登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)。

### リダイレクト URI を追加する

*リダイレクト URI* は、認証後に Microsoft ID プラットフォームがセキュリティ トークンを送信する場所です。 リダイレクト URI は、Microsoft Entra 管理センターの **Authentication** ページで構成されます。 **Web** アプリケーションと**シングルページ アプリケーションの**場合は、リダイレクト URI を手動で指定します。 **モバイルおよびデスクトップ** プラットフォームの場合は、生成されたリダイレクト URI から選択します。

ターゲット プラットフォームまたはデバイスに基づいて設定を構成するには、次の手順に従います。

1. Microsoft Entra 管理センターの **[アプリの登録]** でアプリケーションを選びます。
2. **[管理]** で、 **[認証]** を選択します。
3. [ **リダイレクト URI 構成** ] タブで、[ **リダイレクト URI の追加]** を選択します。
4. [ **リダイレクト URI を追加するプラットフォームの選択** ] ウィンドウで、アプリケーションの種類 (プラットフォーム) のタイルを選択してその設定を構成します。

    | プラットホーム | 構成設定 | 例 |
    | --- | --- | --- |
    | **ウェブ** | サーバー上で実行される Web アプリの **リダイレクト URI を** 入力します。 **フロント チャネルログアウト URL を**入力することもできます。 | `https://contoso.com/auth-response` または`http://localhost:3000/auth-response` アプリをローカルで実行する場合は〘。 |
    | **シングルページ アプリケーション** | JavaScript、Angular、React.js、Blazor WebAssembly を使用して、クライアント側アプリの **リダイレクト URI を** 入力します。 **フロント チャネルログアウト URL を**入力することもできます。 | `https://contoso.com/auth-response` または`http://localhost:3000/auth-response` アプリをローカルで実行する場合は〘。 |
    | **iOS / macOS** | リダイレクト URI を生成するアプリ **バンドル ID を**入力します。 **ビルド設定**または *Info.plist* の Xcode で見つけます。 | `com.microsoft.identityapp.ciam.MSALiOS`。 |
    | **アンドロイド** | アプリの **パッケージ名**を入力すると、リダイレクト URI が生成されます。 *AndroidManifest.xml* ファイルで見つけます。 また、 **署名ハッシュ**を生成して入力します。 | パッケージ名: • `com.azuresamples.msalandroidapp` 署名には次の内容があります。 • `aB1cD2eF-3gH4iJ5kL6-mN7oP8qR=`。 |
    | **モバイルアプリケーションとデスクトップアプリケーション** | MSAL またはブローカーを使用しないデスクトップ アプリまたはモバイル アプリの場合は、このプラットフォームを選択します。 推奨される **リダイレクト URI を**選択するか、1 つ以上の **カスタム リダイレクト URI を指定します** | `https://login.microsoftonline.com/common/oauth2/nativeclient` |
5. [ **構成] を** 選択して、プラットフォームの構成を完了します。

#### リダイレクトURIの制限

アプリ登録に追加するリダイレクト URI の形式にはいくつかの制限があります。 これらの制限の詳細については、「 [リダイレクト URI (応答 URL) の制限事項と制限](https://learn.microsoft.com/ja-jp/entra/identity-platform/reply-url)事項」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-native-authentication-cors-solution-production-environment"} -->
## Microsoft Entra 外部 ID ネイティブ認証 API V1 リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-solution-production-environment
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

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-native-authentication-cors-solution-test-environment"} -->
## Microsoft Entra 外部 ID ネイティブ認証 API V1 リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-solution-test-environment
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

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-native-authentication-single-page-app-javascript-sdk-set-up-local-cors"} -->
## Microsoft Entra 外部 ID ネイティブ認証 API V1 リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-single-page-app-javascript-sdk-set-up-local-cors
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

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-native-authentication-webview-sso"} -->
## ネイティブ アプリから埋め込み Web ビューで認証する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-webview-sso
- Service: identity-platform
- Article date: 2026-11-13
- Summary: リソース アクセス トークンを使用して、認証済みの埋め込み Web ビューを開き、Microsoft Entra 外部 ID との Web リソース独自のセッションを確立します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

リソース アクセス トークンを使用して、ネイティブ アプリ内で認証済みの Web ページを開きます。 このガイドでは、Microsoft Entra 外部 ID を通じてサインインしたユーザーが、再度のサインインを求められることなく、チームが管理する HTTPS の Web リソース（アプリのリワード ページなど）にアクセスできるようにする方法を説明します。

正常に動作するサインイン フローを備えたネイティブ アプリと、ベアラー トークンを検証できる Web リソースが必要です。 このリソース トークン フローは、埋め込み Web ビューでそのリソースにシングル サインオン (SSO) を提供します。

Important

ネイティブ認証 API V2 はプレビュー段階です。 [ネイティブ認証 API V1](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1) は一般提供されています。 プレビュー機能に適用される法的条件については、[Microsoft Azure プレビューの追加使用条件](https://azure.microsoft.com/support/legal/preview-supplemental-terms/)を参照してください。

埋め込み Web ビューのリソース トークン パターンが一般公開されています。 ネイティブ認証 API のサポート コントラクトとは別に、Web リソースのセッションを確立します。

### 前提条件

- 外部テナントで埋め込みネイティブ認証用に構成されたアプリ。 「[アプリケーション を構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)」を参照してください。
- 動作中のサインイン フローを持つネイティブ アプリ。 [サインイン リファレンスを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-sign-in)。
- 公開された委任されたスコープとサーバー側トークンの検証を含む HTTPS Web リソース。 [Web API の公開に関するページを](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-expose-web-apis#add-a-scope)参照してください。
- ネイティブ アプリがこれらのスコープを要求するためのアクセス許可。 「[Web API へのアクセスを構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-access-web-apis#add-permissions-to-access-your-web-api)」を参照してください。
- 初回リクエストで `Authorization` ヘッダーを送信できる埋め込み Web ビュー。

### ネイティブ認証でサインインする

別の API に対して発行されたトークンを再利用するのではなく、開く予定のリソースへのアクセスを要求します。

1. 最初の `scope` パラメーターで、Web リソースの必要なスコープを指定して認可を開始します。 ページの操作に必要なアクセス許可のみを要求します。
2. サービスによって返されるサインイン アクションを完了します。 返されたリンクに従い、アクティブなトランザクションに最新の継続トークンを使用します。
3. サービスから`state: continue`が返されたら、`_links.continue`をたどって承認を再開してください。
4. 返された承認コードをトークンと交換します。 Web リソースには、`access_token` や継続トークンではなく、レスポンスの `id_token` を使用します。

認可とトークン要求コントラクトについては、[ネイティブ認証 API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication)を参照してください。

既存の V1 統合については、[V1 API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1) と、お使いのプラットフォーム向けの [SDK ライブラリ リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#sdk-references) を参照してください。

次の図は、V1 SDK を使用したリソース トークン フローを示しています。

[Image: SDK を介してサインインし、埋め込み Webview 要求でアクセス トークンを送信するアプリを示すシーケンス図。]

### アクセス トークンを取得する

Web ビューを開く前に、リソースの有効で期限切れでないアクセス トークンを取得します。

1. クライアントでアクセス トークンを解析するのではなく、トークン応答の有効期限メタデータを確認します。
2. アプリに必要なリソースとスコープに対応する有効なトークンがない場合は、ページを読み込む前に、トークンを取得するための承認を完了してください。
3. リクエストを構築するまで、トークンはネイティブ アプリの保護された認証状態のままにします。 ページ スクリプト、診断、または URL では公開しないでください。

アクセス トークンは、ネイティブ クライアントではなく、受信リソースによって検証されます。 「[アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)」を参照してください。

V1 SDK トークンの取得については、プラットフォームの [SDK ライブラリ リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#sdk-references)を使用してください。 制限事項と構成要件で説明されているスコープを要求します。

### 認証を使用して Web ビューを読み込む

意図した Web リソースに初回リクエストでトークンを送信します。 この手順では、Web リソースのセッションを確立します。

1. パス、クエリ、またはフラグメントにトークンを含めずに、Web リソースの HTTPS URL を構築します。
2. `Authorization: Bearer <access-token>`を使用して初期 Webview 要求を作成し、`<access-token>`を Web リソースのアクセス トークンに置き換えます。
3. 埋め込み Web ビューでその要求を読み込みます。
4. ベアラー トークンの送信を目的のリソースに制限します。 ナビゲーションまたはリダイレクトを処理するときに、ヘッダーを関連のない配信元に転送しないでください。

最初の要求にベアラー認証を使用し、検証後にサーバーがアプリケーション セッション Cookie を発行できるようにします。 生のアクセス トークンは、ネイティブ アプリの保護された認証状態に保存します。

### バックエンドでトークンを検証して永続化する

Web リソースによって、セッションの作成前に、アクセス トークンが検証され、要求された操作が許可されます。

#### トークンを検証する

保護されたコンテンツを返す前に、リソースのトークン検証ミドルウェアを使用します。

1. トークンの署名、発行者、有効期間を、リソースの信頼された Microsoft Entra 構成に対して検証します。
2. `aud` クレームが受信側リソースを識別していることを確認します。
3. 要求された操作に必要な委任されたスコープと、データにアクセスするためのユーザーの承認を確認します。
4. 検証または認可に失敗した場合は、リクエストを拒否します。 無効なトークンを使用してセッションを作成しないでください。

対象ユーザーとアクセス許可のチェックについては、「[アクセス トークン要求を検証する](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-validation)」を参照してください。

#### セッションを保持する

後続の Web ビュー ナビゲーション用のサーバー管理セッションを確立します。

1. トークン検証が成功したら、 `Set-Cookie`を介して Web リソースのセッション Cookie を発行します。
2. アプリケーションのナビゲーションに適した `HttpOnly`、 `Secure`、および `SameSite` ポリシーを設定します。 Cookieで認証された操作をクロスサイト リクエスト フォージェリからサーバー側で保護します。
3. その Web リソースに対する以降のリクエストには、セッション Cookie を使用します。 アクセストークンの生値を Cookie に格納しないでください。

### アクセスを検証してサインアウトする

ネイティブ アプリからサインアウトしても、Web リソースのセッションや他のアプリケーションおよびブラウザー セッションは終了しません。 各セッション固有のサインアウト メカニズムを使用して各セッションをクリアします。

リソースの認可と、WebView に保持されているセッションの両方をテストします。

1. ネイティブ アプリにサインインし、Web リソースを開きます。 別のサインイン プロンプトなしで、想定されるユーザーのページが開かれることを確認します。
2. 同じ Web リソース内の別の保護されたページに移動します。 サーバーによって発行されたセッション Cookie がセッションを維持していることを確認します。
3. 期限切れのトークン、別のリソースに対して発行されたトークン、および必要なスコープのないトークンをテストします。 いずれでも、承認されたセッションが確立されていないことを確認します。
4. ネイティブ アプリと Web リソースの両方で、サインアウトして認証状態をクリアします。 保護されたページをもう一度開き、古い Web セッションがアクセスを許可しなくなったことを確認します。
5. アプリケーションとサーバーの診断で、トークン、Cookie、資格情報、個人データが除外されていることを確認します。

### 制限事項と構成要件

トークンの対象ユーザーとアクセス許可では、Web リソースと承認された操作が識別されます。 ネイティブ クライアントとリソースは、個別のアプリ登録を持つことができます。

この統合には、Web リソースのベアラー トークンの検証とセッションの作成を制御する必要があります。

生成された Cookie は、お客様の Web リソースのものです。 ブラウザー全体のMicrosoft Entra セッションを作成したり、プロファイルまたは資格情報管理 API を有効にしたりすることはありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-prepare-app-coop-enforcement"} -->
## Microsoft Entra COOP ポリシー用にアプリを準備する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-prepare-app-coop-enforcement
- Service: identity-platform
- Article date: 2026-09-24
- Summary: Microsoft Entra Cross-Origin-Opener-Policy にアプリとの互換性を確保し、移行中のポリシー適用を管理する方法について説明します。

Cross-Origin-Opener-Policy (COOP) は、トップレベル ドキュメントをクロスオリジン ウィンドウから分離するブラウザーのセキュリティ ポリシーです。 この分離により、悪意のあるページが正当なアプリケーションを開くソーシャル エンジニアリング攻撃を防ぐことができます。 アプリケーションがサインインに移動すると、悪意のあるページがサインイン フローをハイジャックし、アクセスされているアプリケーションについてユーザーに誤解を与える可能性があります。

この記事は、ユーザーが中断することなくサインインし続けることができるように、Microsoft Entra COOP ポリシーとアプリの互換性を保つために役立ちます。 これは、アプリで JavaScript 用 Microsoft Authentication Library (MSAL.js) ポップアップ メソッドまたは同様の SDK を使用する開発者向けです。

### COOP ポリシーがサインインに与える影響

Microsoft Entra COOP ポリシーは、ポップアップ ベースのサインインに依存する新しいアプリケーションの破壊的変更です。 Microsoft Entra は、ポップアップをそのオープナーから切り離します。 この変更により、悪意のあるページが正当なアプリケーションを開き、そのサインイン フローをハイジャックするのを防ぐことができます。

### 新しいアプリの適用タイムラインを確認する

Microsoft Entra COOP ポリシーは、2027 年 1 月 31 日以降に作成された新しいアプリのすべてのMicrosoft Entra Web プロトコルに適用されます。 新しいアプリケーションを作成する場合は、2027 年 1 月 31 日より前に互換性があることを確認してください。

### 認証方法を更新する

推奨される修正は、親ウィンドウ メッセージングを回避するために認証方法を更新して COOP 互換になることです。 MSAL.jsを使用する場合は、サポートされている最新バージョン (v5) にアップグレードします。 MSAL.js v5 では、COOP と互換性のあるウィンドウ通信が使用されます。

移行手順については、「 [MSAL Browser v4 から v5 への移行](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v4-migration)」を参照してください。

1. MSAL.js パッケージを、サポートされている最新バージョン (v5) に更新します。
2. 対話型サインインをテストして、COOP を有効にしてポップアップが正常に完了したことを確認します。

### COOP ポリシーの適用を管理する

MSAL.js v5 にすぐにアップグレードできない場合、または別のライブラリを使用できない場合は、COOP の適用を管理して、既存のフローを一時的に使用し続けます。 COOP と互換性のある認証フローを実装したり、MSAL.js v5 にアップグレードしたりするときに、Microsoft Graphセルフサービス API を使用します。

`coopEnforcement` アプリケーション プロパティを使用すると、サポート要求を開かずに適用をオプトアウトできます。 アプリケーションが COOP 対応になったら、同じプロパティを使用してオプトインします。

Warnung

COOP ポリシーをオプトアウトしても、基になる脆弱性は修正されません。 ポリシーが無効になっている間、アプリケーションは COOP ヘッダーが防ぐのに役立つクロスオリジン攻撃に対して引き続き公開されます。

アプリケーションがサインインにリダイレクトする前に親ウィンドウの関係を切断し、信頼されたサイトのみがサインイン ポップアップを開くことができるようにする場合にのみ、オプトアウトします。 アプリケーションが互換性のあるフローを使用するとすぐに、適用を再度有効にします。

1. Microsoft Graph[を使用してアプリケーション認証の動作を構成](https://learn.microsoft.com/ja-jp/graph/applications-authenticationbehaviors?tabs=http)し、移行中にオプトアウトする手順に従います。
2. COOP と互換性のある認証フローを実装するか、MSAL.js v5 にアップグレードします。
3. アプリケーションの認証フローをテストします。
4. `coopEnforcement` プロパティを使用してオプトバックします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-node-edit-profile-prepare-app"} -->
## プロファイル編集用の Node.js Web アプリケーションを設定する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-edit-profile-prepare-app
- Service: identity-platform
- Article date: 2025-03-16
- Summary: 外部テナントで多要素認証保護を使用してプロファイル編集用の Node.js Web アプリケーションを設定する方法を学習する

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

顧客ユーザーが外部向けアプリに正常にサインインした後、ユーザーによるプロファイルの編集を有効にできます。 顧客ユーザーが [Microsoft Graph API の](https://learn.microsoft.com/ja-jp/graph/api/user-get)`/me` エンドポイントを使って、自分のプロファイルを管理できるようにします。 `/me` エンドポイントを呼び出すにはサインインしているユーザーが必要であり、したがって委任されたアクセス許可が必要です。

ユーザー本人のみが自分のプロフィールに変更を加えられるようにするために、ユーザーは MFA チャレンジを完了する必要があります。

このガイドでは、多要素認証 (MFA) 保護を用いたプロフィール編集をサポートするように Web アプリを設定する方法について学習します。

- アプリでは、条件付きアクセス ポリシーを使用して MFA 要件を有効にします。
- Web アプリのセットアップには、クライアント Web アプリと中間層サービス アプリの 2 つの Web サービスが含まれます。
- ユーザーのサインインで、クライアント Web アプリがユーザーのプロフィールを読み取り表示します。
- 中間層サービス アプリでアクセス トークンが取得され、ユーザーの代理でプロフィールが編集されます。

**更新できるプロパティ**

顧客ユーザーがプロファイルで編集できるフィールドをカスタマイズするには、「*Microsoft Graph API とアクセス許可*」の表の「[プロファイルの更新](https://learn.microsoft.com/ja-jp/entra/external-id/customers/reference-user-permissions#microsoft-graph-apis-and-permissions)」行で示されているプロパティから選びます。

### [前提条件]

- [Node.js Web アプリでユーザーをサインインさせるための外部テナントの設定](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app)に関するチュートリアル シリーズの手順を完了します。 このチュートリアルでは、外部テナントでアプリを登録し、ユーザーをサインインさせる Web アプリを構築する方法が示されています。 ここでは、この Web アプリケーションをクライアント Web アプリと呼びます。
- 「[サンプルの Node.js Web アプリケーションでのユーザーのサインインとプロフィールの編集](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-node-sign-in-edit-profile)」の手順を完了していること。 この記事では、プロフィール編集用に外部テナントを設定する方法を説明しています。

### クライアント Web アプリの更新

次のファイルを Node.js クライアント Web アプリ (*App* ディレクトリ) に追加します。

- *views/gatedUpdateProfile.hbs* および *views/updateProfile.hbs* を作成します。
- *fetch.js* を作成します。

#### アプリ UI コンポーネントを更新する

1. コード エディターで、*App/views/index.hbs* ファイルを開き、次のコード スニペットを使用して**プロフィールの編集**リンクを追加します。

    ```html
    <a href="/users/gatedUpdateProfile">Edit profile</a>
    ```

    更新後、*App/views/index.hbs* ファイルは次のファイルのようになるはずです。

    ```html
    <h1>{{title}}</h1>
    {{#if isAuthenticated }}
    <p>Hi {{username}}!</p>
    <a href="/users/id">View ID token claims</a>
    <br>
    <a href="/users/gatedUpdateProfile">Profile editing</a>
    <br>
    <a href="/auth/signout">Sign out</a>
    {{else}}
    <p>Welcome to {{title}}</p>
    <a href="/auth/signin">Sign in</a>
    {{/if}}
    ```
2. コード エディターで、*App/views/gatedUpdateProfile.hbs* ファイルを開き、次のコードを追加します。

    ```html
    <h1>Microsoft Graph API</h1>
    <h3>/me endpoint response</h3>
    <div style="display: flex; justify-content: left;">
        <div style="size: 400px;">
            <label>Id :</label>
            <label> {{profile.id}}</label>
            <br />
            <label for="email">Email :</label>
            <label> {{profile.mail}}</label>
            <br />
            <label for="userName">Display Name :</label>
            <label> {{profile.displayName}}</label>
            <br />
            <label for="userName">Given Name :</label>
            <label> {{profile.givenName}}</label>
            <br />    
            <label for="userSurname">Surname :</label>
            <label> {{profile.surname}}</label>
            <br />
        </div>
        <div>
            <br />
            <br />
            <a href="/users/updateProfile">
                <button>Edit Profile</button>
            </a>
        </div>
    </div>
    <br />
    <br />
    <a href="/">Go back</a>
    ```

    - このファイルには、[編集可能なユーザーの詳細](https://learn.microsoft.com/ja-jp/entra/external-id/customers/reference-user-permissions#microsoft-graph-apis-and-permissions)を表す HTML フォームが含まれています。
    - ユーザーが表示名を更新するには **[プロフィールの編集]** ボタンを選択する必要があります。ただし、MFA チャレンジをまだ完了していない場合は、それを完了する必要があります。
3. コード エディターで、*App/views/updateProfile.hbs* ファイルを開き、次のコードを追加します。

    ```html
    <h1>Microsoft Graph API</h1>
    <h3>/me endpoint response</h3>
    <div style="display: flex; justify-content: left;">
        <div style="size: 400px;">
            <form id="userInfoForm" action="/users/update" method="POST">
                <label>Id :</label>
                <label> {{profile.id}}</label>
                <br />
                <label>Email :</label>
                <label> {{profile.mail}}</label>
                <br />
                <label for="userName">Display Name :</label>
                <input
                    type="text"
                    id="displayName"
                    name="displayName"
                    value="{{profile.displayName}}"
                />
                <br />
                <label for="userName">Given Name :</label>
                <input
                    type="text"
                    id="givenName"
                    name="givenName"
                    value="{{profile.givenName}}"
                />
                <br />    
                <label for="userSurname">Surname :</label>
                <input
                    type="text"
                    id="surname"
                    name="surname"
                    value="{{profile.surname}}"
                />
                <br />    
                <button type="submit" id="button">Save</button>
            </form>
        </div>
        <br />
    </div>
    <a href="/">Go back</a>
    ```

このファイルには、[編集可能なユーザーの詳細](https://learn.microsoft.com/ja-jp/entra/external-id/customers/reference-user-permissions#microsoft-graph-apis-and-permissions)を表す HTML フォームが含まれていますが、これは顧客ユーザーが MFA チャレンジを完了した後にしか表示されません。

#### アプリの依存関係をインストールする

ターミナルで、次のコマンドを実行し、`axios`、`cookie-parser`、`body-parser`、`method-override` といった Node パッケージをさらにインストールします。

```console
npm install axios cookie-parser body-parser method-override 
```

### 中間層アプリを設定する

このセクションでは、中間層アプリを設定します。

1. *API* ディレクトリを作成します。
2. 中間層アプリ プロジェクトを作成するには、*API* ディレクトリに移動して、次のコマンドを実行します。

    ```console
    npm init -y
    ```
3. *API* ディレクトリで、新しいファイル (*authConfig.js*、*fetch.js*、*index.js*) を作成します。
4. 中間層アプリの依存関係をインストールするには、次のコマンドを実行します。

```console
npm install express express-session axios cookie-parser http-errors @azure/msal-node body-parser uuid 
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-node-edit-profile-update-profile"} -->
## Node.js Web アプリでプロファイルを編集する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-edit-profile-update-profile
- Service: identity-platform
- Article date: 2025-03-14
- Summary: 外部向けの Node.js Web アプリで多要素認証保護を使用してプロファイルを編集する方法について説明します

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事は、Node.js Web アプリにプロファイル編集ロジックを追加する方法を示すシリーズのパート 2 です。 [このシリーズのパート 1](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-edit-profile-prepare-app) では、プロファイル編集用にアプリを設定しました。

この攻略ガイドでは、プロファイル編集のために Microsoft Graph API を呼び出す方法について説明します。

### [前提条件]

- このガイド シリーズの第 2 部「 [プロファイル編集用に Node.js Web アプリケーションを設定する](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-edit-profile-prepare-app)」の手順を完了します。

### クライアント Web アプリを完成させる

このセクションでは、クライアント Web アプリの ID 関連コードを追加します。

#### authConfig.js ファイルを更新する

クライアント Web アプリの *authConfig.js* ファイルを更新します。

1. コード エディターで *App/authConfig.jsファイルを * 開き、 `GRAPH_API_ENDPOINT`、 `GRAPH_ME_ENDPOINT` 、 `editProfileScope`の 3 つの新しい変数を追加します。 次の 3 つの変数を必ずエクスポートしてください。

    ```JavaScript
    //...
    const GRAPH_API_ENDPOINT = process.env.GRAPH_API_ENDPOINT || "https://graph.microsoft.com/";
    // https://learn.microsoft.com/graph/api/user-update?tabs=http
    const GRAPH_ME_ENDPOINT = GRAPH_API_ENDPOINT + "v1.0/me";
    const editProfileScope = process.env.EDIT_PROFILE_FOR_CLIENT_WEB_APP || 'api://{clientId}/EditProfileService.ReadWrite';
    
    module.exports = {
        //...
        editProfileScope,
        GRAPH_API_ENDPOINT,
        GRAPH_ME_ENDPOINT,
        //...
    };
    ```

    - `editProfileScope` 変数は、MFA で保護されたリソース、つまりミッドティア アプリ (EditProfileService アプリ) を表します。
    - `GRAPH_ME_ENDPOINT` は Microsoft Graph API エンドポイントです。
2. `{clientId}` を、先ほど登録した ミッドティア アプリ (EditProfileService アプリ) のアプリケーション (クライアント) ID で置き換えます。

#### クライアント Web アプリでアクセス トークンを取得する

コード エディターで*、App/auth/AuthProvider.jsファイルを*開き、`getToken` クラスの `AuthProvider` メソッドを更新します。

```javascript
    class AuthProvider {
    //...
        getToken(scopes, redirectUri = "http://localhost:3000/") {
            return  async function (req, res, next) {
                const msalInstance = authProvider.getMsalInstance(authProvider.config.msalConfig);
                try {
                    msalInstance.getTokenCache().deserialize(req.session.tokenCache);
    
                    const silentRequest = {
                        account: req.session.account,
                        scopes: scopes,
                    };
                    const tokenResponse = await msalInstance.acquireTokenSilent(silentRequest);
    
                    req.session.tokenCache = msalInstance.getTokenCache().serialize();
                    req.session.accessToken = tokenResponse.accessToken;
                    next();
                } catch (error) {
                    if (error instanceof msal.InteractionRequiredAuthError) {
                        req.session.csrfToken = authProvider.cryptoProvider.createNewGuid();
    
                        const state = authProvider.cryptoProvider.base64Encode(
                            JSON.stringify({
                                redirectTo: redirectUri,
                                csrfToken: req.session.csrfToken,
                            })
                        );
                        
                        const authCodeUrlRequestParams = {
                            state: state,
                            scopes: scopes,
                        };
    
                        const authCodeRequestParams = {
                            state: state,
                            scopes: scopes,
                        };
    
                        authProvider.redirectToAuthCodeUrl(
                            req,
                            res,
                            next,
                            authCodeUrlRequestParams,
                            authCodeRequestParams,
                            msalInstance
                        );
                    }
    
                    next(error);
                }
            };
        }
    }
    //...
```

`getToken` メソッドは、指定したスコープを使用してアクセス トークンを取得します。 `redirectUri` パラメーターは、アプリがアクセス トークンを取得した後のリダイレクト URL です。

#### users.js ファイルを更新する

コード エディターで *、App/routes/users.js* ファイルを開き、次のルートを追加します。

```JavaScript
    //...
    
    var { fetch } = require("../fetch");
    const { GRAPH_ME_ENDPOINT, editProfileScope } = require('../authConfig');
    //...
    
router.get(
  "/gatedUpdateProfile",
  isAuthenticated,
  authProvider.getToken(["User.Read"]), // check if user is authenticated
  async function (req, res, next) {
    const graphResponse = await fetch(
      GRAPH_ME_ENDPOINT,
      req.session.accessToken,
    );
    if (!graphResponse.id) {
      return res 
        .status(501) 
        .send("Failed to fetch profile data"); 
    }
    res.render("gatedUpdateProfile", {
      profile: graphResponse,
    });
  },
);

router.get(
  "/updateProfile",
  isAuthenticated, // check if user is authenticated
  authProvider.getToken(
    ["User.Read", editProfileScope],
    "http://localhost:3000/users/updateProfile",
  ),
  async function (req, res, next) {
    const graphResponse = await fetch(
      GRAPH_ME_ENDPOINT,
      req.session.accessToken,
    );
    if (!graphResponse.id) {
      return res 
        .status(501) 
        .send("Failed to fetch profile data"); 
    }
    res.render("updateProfile", {
      profile: graphResponse,
    });
  },
);

router.post(
  "/update",
  isAuthenticated,
  authProvider.getToken([editProfileScope]),
  async function (req, res, next) {
    try {
      if (!!req.body) {
        let body = req.body;
        fetch(
          "http://localhost:3001/updateUserInfo",
          req.session.accessToken,
          "POST",
          {
            displayName: body.displayName,
            givenName: body.givenName,
            surname: body.surname,
          },
        )
          .then((response) => {
            if (response.status === 204) {
              return res.redirect("/");
            } else {
              next("Not updated");
            }
          })
          .catch((error) => {
            console.log("error,", error);
          });
      } else {
        throw { error: "empty request" };
      }
    } catch (error) {
      next(error);
    }
  },
);
    //...
```

- 顧客ユーザーが `/gatedUpdateProfile` リンクを選択したら、 ルートをトリガーします。 このアプリによって次のことが行われます。

    1. *User.Read* アクセス許可を持つアクセス トークンを取得します。
    2. Microsoft Graph API を呼び出して、サインインしているユーザーのプロファイルを読み取ります。
    3. *gatedUpdateProfile.hbs* UI にユーザーの詳細を表示します。
- ユーザーが表示名を更新するとき、つまり `/updateProfile` ボタンを選択したときに、 ルートをトリガーします。 このアプリによって次のことが行われます。

    1. *editProfileScope* スコープを使用して、中間層アプリ (EditProfileService アプリ) を呼び出します。 ミッドティア アプリ (EditProfileService アプリ) を呼び出すと、ユーザーがまだ MFA チャレンジを完了していない場合は、完了する必要があります。
    2. *updateProfile.hbs* UI にユーザーの詳細を表示します。
- ユーザーが `/update` または **updateProfile.hbs** の *[保存]* ボタンを選択すると、 ルートがトリガーされます。 このアプリによって次のことが行われます。

    1. アプリ セッションのアクセス トークンを取得します。 次のセクションでは、ミッドティア アプリ (EditProfileService アプリ) がアクセス トークンを取得する方法について説明します。
    2. すべてのユーザーの詳細を収集します。
    3. Microsoft Graph API を呼び出して、ユーザーのプロファイルを更新します。

#### fetch.js ファイルを更新する

アプリは、 *App/fetch.js* ファイルを使用して、実際の API 呼び出しを行います。

コード エディターで、 *App/fetch.jsファイルを * 開き、PATCH 操作オプションを追加します。 ファイルを更新すると、結果のファイルは次のコードのようになります。

```JavaScript
var axios = require('axios');
var authProvider = require("./auth/AuthProvider");

/**
 * Makes an Authorization "Bearer" request with the given accessToken to the given endpoint.
 * @param endpoint
 * @param accessToken
 * @param method
 */
const fetch = async (endpoint, accessToken, method = "GET", data = null) => {
    const options = {
        headers: {
            Authorization: `Bearer ${accessToken}`,
        },
    };
    console.log(`request made to ${endpoint} at: ` + new Date().toString());

    switch (method) {
        case 'GET':
            const response = await axios.get(endpoint, options);
            return await response.data;
        case 'POST':
            return await axios.post(endpoint, data, options);
        case 'DELETE':
            return await axios.delete(endpoint + `/${data}`, options);
        case 'PATCH': 
            return await axios.patch(endpoint, ReqBody = data, options);
        default:
            return null;
    }
};

module.exports = { fetch };
```

### ミッドティア アプリを完成させる

このセクションでは、ミッドティア アプリ (EditProfileService アプリ) の ID 関連コードを追加します。

1. コード エディターで *Api/authConfig.js* ファイルを開き、次のコードを追加します。

    ```JavaScript
    require("dotenv").config({ path: ".env.dev" });
    
    const TENANT_SUBDOMAIN =
      process.env.TENANT_SUBDOMAIN || "Enter_the_Tenant_Subdomain_Here";
    const TENANT_ID = process.env.TENANT_ID || "Enter_the_Tenant_ID_Here";
    const REDIRECT_URI =
      process.env.REDIRECT_URI || "http://localhost:3000/auth/redirect";
    const POST_LOGOUT_REDIRECT_URI =
      process.env.POST_LOGOUT_REDIRECT_URI || "http://localhost:3000";
    
    /**
     * Configuration object to be passed to MSAL instance on creation.
     * For a full list of MSAL Node configuration parameters, visit:
     * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/configuration.md
     */
    const msalConfig = {
      auth: {
        clientId:
          process.env.CLIENT_ID ||
          "Enter_the_Edit_Profile_Service_Application_Id_Here", // 'Application (client) ID' of the Edit_Profile Service App registration in Microsoft Entra admin center - this value is a GUID
        authority:
          process.env.AUTHORITY || `https://${TENANT_SUBDOMAIN}.ciamlogin.com/`, // Replace the placeholder with your external tenant name
        clientSecret: process.env.CLIENT_SECRET || "Enter_the_Client_Secret_Here ", // Client secret generated from the app registration in Microsoft Entra admin center
      },
      system: {
        loggerOptions: {
          loggerCallback(loglevel, message, containsPii) {
            console.log(message);
          },
          piiLoggingEnabled: false,
          logLevel: "Info",
        },
      },
    };
    
    const GRAPH_API_ENDPOINT = process.env.GRAPH_API_ENDPOINT || "graph_end_point";
    // Refers to the user that is single user singed in.
    // https://learn.microsoft.com/graph/api/user-update?tabs=http
    const GRAPH_ME_ENDPOINT = GRAPH_API_ENDPOINT + "v1.0/me";
    
    module.exports = {
      msalConfig,
      REDIRECT_URI,
      POST_LOGOUT_REDIRECT_URI,
      TENANT_SUBDOMAIN,
      GRAPH_API_ENDPOINT,
      GRAPH_ME_ENDPOINT,
      TENANT_ID,
    };
    ```

    プレースホルダーを見つけてください。

    - `Enter_the_Tenant_Subdomain_Here`。これを、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。
    - `Enter_the_Tenant_ID_Here`。これを、テナント ID に置き換えます。 テナント ID がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。
    - `Enter_the_Edit_Profile_Service_Application_Id_Here` これを、 [先ほど登録した EditProfileService](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-node-sign-in-edit-profile) のアプリケーション (クライアント) ID 値に置き換えます。
    - `Enter_the_Client_Secret_Here` をクリックし、先ほどコピーした [EditProfileService アプリ シークレット](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-node-sign-in-edit-profile) 値に置き換えます。
    - `graph_end_point`を Microsoft Graph API エンドポイントである`https://graph.microsoft.com/`に置き換えます。
2. コード エディターで Api */fetch.jsファイルを * 開き、 *[Api/fetch.js](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/blob/main/1-Authentication/7-edit-profile-with-mfa-express/Api/fetch.js)* ファイルからコードを貼り付けます。 `fetch` 関数はアクセス トークンとリソース エンドポイントを使用して、実際の API 呼び出しを行います。
3. コード エディターで Api */index.jsファイルを * 開き、 *[Api/index.js](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/blob/main/1-Authentication/7-edit-profile-with-mfa-express/Api/index.js)* ファイルからコードを貼り付けます。

#### acquireTokenOnBehalfOf を使用してアクセス トークンを取得する

*Api/index.js* ファイルでは、中間層アプリ (EditProfileService アプリ) は [acquireTokenOnBehalfOf](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/confidentialclientapplication#@azure-msal-node-confidentialclientapplication-acquiretokenonbehalfof) 関数を使用してアクセス トークンを取得します。この関数を使用して、そのユーザーの代わりにプロファイルを更新します。

```javascript
async function getAccessToken(tokenRequest) {
  try {
    const response = await cca.acquireTokenOnBehalfOf(tokenRequest);
    return response.accessToken;
  } catch (error) {
    console.error("Error acquiring token:", error);
    throw error;
  }
}
```

`tokenRequest` パラメーターは、次のコードに示すように定義されます。

```javascript
    const tokenRequest = {
      oboAssertion: req.headers.authorization.replace("Bearer ", ""),
      authority: `https://${TENANT_SUBDOMAIN}.ciamlogin.com/${TENANT_ID}`,
      scopes: ["User.ReadWrite"],
      correlationId: `${uuidv4()}`,
    };
```

同じファイル *の API/index.js*では、中間層アプリ (EditProfileService アプリ) が Microsoft Graph API を呼び出してユーザーのプロファイルを更新します。

```JavaScript
   let accessToken = await getAccessToken(tokenRequest);
    fetch(GRAPH_ME_ENDPOINT, accessToken, "PATCH", req.body)
      .then((response) => {
        if (response.status === 204) {
          res.status(response.status);
          res.json({ message: "Success" });
        } else {
          res.status(502);
          res.json({ message: "Failed, " + response.body });
        }
      })
      .catch((error) => {
        res.status(502);
        res.json({ message: "Failed, " + error });
      });

```

### アプリをテストする

アプリをテストするには、次の手順に従います。

1. クライアント アプリを実行するには、ターミナル ウィンドウを形成し、 *App* ディレクトリに移動し、次のコマンドを実行します。

    ```Console
    npm start
    ```
2. クライアント アプリを実行するには、ターミナル ウィンドウを形成し、 *API* ディレクトリに移動し、次のコマンドを実行します。

    ```Console
    npm start
    ```
3. ブラウザーを開き、http://localhost:3000. に移動します SSL 証明書エラーが発生した場合は、`.env` ファイルを作成し、次の構成を追加します。

    ```Console
    # Use this variable only in the development environment. 
    # Remove the variable when you move the app to the production environment.
    NODE_TLS_REJECT_UNAUTHORIZED='0'
    ```
4. **[サインイン**] ボタンを選択し、サインインします。
5. サインイン ページで、 **メール アドレス**を入力し、[ **次へ**] を選択し、 **パスワード**を入力して、[ **サインイン**] を選択します。 アカウントをお持ちでない場合は、[アカウントなし] を選択してください **。1 つの** リンクを作成して、サインアップ フローを開始します。
6. プロファイルを更新するには、[ **プロファイル編集** ] リンクを選択します。 次のスクリーンショットのようなページが表示されます。

    [Image: ユーザー更新プロファイルのスクリーンショット。]
7. プロファイルを編集するには、[ **プロファイルの編集]** ボタンを選択します。 MFA チャレンジをまだ完了していない場合、アプリから、完了するように求められます。
8. プロファイルの詳細を変更し、[ **保存]** ボタンを選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-node-sign-in-call-api-call-api"} -->
## Node.js Web アプリケーションで API を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-call-api
- Service: identity-platform
- Article date: 2025-03-16
- Summary: Microsoft Entra External ID からのアクセス トークンを使用して、Node.js Web アプリケーションで保護された API を呼び出す方法について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事では、「 [アクセス トークンの取得](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-sign-in-acquire-access-token#acquire-access-token)」で取得したアクセス トークンを使用して、Node.js クライアント Web アプリから Web API を呼び出す方法について説明します。 Web API は Microsoft Entra 外部 ID によって保護されています。 この記事は、4 部構成のガイド シリーズの 4 番目と最後の部分です。

### 前提条件

- このガイド シリーズの最初のパートの「Node.js Web アプリケーション [で API を呼び出す外部テナントを準備する」](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-tenant)手順を完了します。
- このガイド シリーズの第 2 部「 [Node.js Web アプリケーションで API を呼び出すアプリを準備する」の](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-app)手順を完了します。
- このガイド シリーズの第 3 部の手順を完了して [、Node.js Web アプリの記事のアクセス トークンを取得します](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-sign-in-acquire-access-token) 。

### コードを更新する

1. コード エディターで *、routes/todos.js* ファイルを開き、次のコードを追加します。

    ```javascript
        const express = require('express');
        const router = express.Router();
    
        const toDoListController = require('../controller/todolistController');
        const authProvider = require('../auth/AuthProvider');
        const { protectedResources } = require('../authConfig');
    
        // custom middleware to check auth state
        function isAuthenticated(req, res, next) {
            if (!req.session.isAuthenticated) {
                return res.redirect('/auth/signin'); // redirect to sign-in route
            }
    
            next();
        }        
        // isAuthenticated checks if user is authenticated
        router.get('/',isAuthenticated, authProvider.getToken(protectedResources.toDoListAPI.scopes.read),toDoListController.getToDos);
    
        router.delete('/', isAuthenticated,authProvider.getToken(protectedResources.toDoListAPI.scopes.write),toDoListController.deleteToDo);
    
        router.post('/',isAuthenticated,authProvider.getToken(protectedResources.toDoListAPI.scopes.write),toDoListController.postToDo);
    
        module.exports = router;
    ```

    このファイルには、保護された API でリソースを作成、読み取り、削除するための高速ルートが含まれています。 各ルートでは、そのシーケンスで実行される 3 つのミドルウェア関数が使用されます。

    - `isAuthenticated` は、ユーザーが認証されているかどうかを確認します。
    - `getToken` はアクセス トークンを要求します。 この関数は、「 [アクセス トークンの取得](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-sign-in-acquire-access-token#acquire-access-token)」で前に定義しました。 たとえば、リソースの作成ルート (POST 要求) は、読み取りと書き込みのアクセス許可を持つアクセス トークンを要求します。
    - 最後に、 `postToDo` メソッドまたは `deleteToDo``getToDos` メソッドは、リソースを操作するための実際のロジックを処理します。 これらの関数は、 *コントローラー/todolistController.js* ファイルで定義されています。
2. コード エディターで *コントローラー/todolistController.jsファイルを * 開き、次のコードを追加します。

    ```javascript
        const { callEndpointWithToken } = require('../fetch');
        const { protectedResources } = require('../authConfig');
    
        exports.getToDos = async (req, res, next) => {
            try {
                const todoResponse = await callEndpointWithToken(
                    protectedResources.toDoListAPI.endpoint,
                    req.session.accessToken,
                    'GET'
                );
                res.render('todos', { isAuthenticated: req.session.isAuthenticated, todos: todoResponse.data });
            } catch (error) {
                next(error);
            }
        };
    
        exports.postToDo = async (req, res, next) => {
            try {
                if (!!req.body.description) {
                    let todoItem = {
                        description: req.body.description,
                    };
    
                    await callEndpointWithToken(
                        protectedResources.toDoListAPI.endpoint,
                        req.session.accessToken,
                        'POST',
                        todoItem
                    );
                    res.redirect('todos');
                } else {
                    throw { error: 'empty request' };
                }
            } catch (error) {
                next(error);
            }
        };
    
        exports.deleteToDo = async (req, res, next) => {
            try {
                await callEndpointWithToken(
                    protectedResources.toDoListAPI.endpoint,
                    req.session.accessToken,
                    'DELETE',
                    req.body._id
                );
                res.redirect('todos');
            } catch (error) {
                next(error);
            }
        };
    ```

    これらの各関数は、API を呼び出すために必要なすべての情報を収集します。 次に、 `callEndpointWithToken` 関数に作業を委任し、応答を待機します。 `callEndpointWithToken`関数は、*fetch.js* ファイルで定義されます。 たとえば、API でリソースを作成するために、 `postToDo` 関数はエンドポイント、アクセス トークン、HTTP メソッド、要求本文を `callEndpointWithToken` 関数に渡し、応答を待機します。 次に、ユーザーを *todo.hbs* ビューにリダイレクトして、すべてのタスクを表示します。
3. コード エディターでファイル *fetch.js* 開き、次のコードを追加します。

    ```javascript
        const axios = require('axios');
    
        /**
         * Makes an Authorization "Bearer" request with the given accessToken to the given endpoint.
         * @param endpoint
         * @param accessToken
         * @param method
         */
        const callEndpointWithToken = async (endpoint, accessToken, method, data = null) => {
            const options = {
                headers: {
                    Authorization: `Bearer ${accessToken}`,
                },
            };
    
            switch (method) {
                case 'GET':
                    return await axios.get(endpoint, options);
                case 'POST':
                    return await axios.post(endpoint, data, options);
                case 'DELETE':
                    return await axios.delete(endpoint + `/${data}`, options);
                default:
                    return null;
            }
        };
    
        module.exports = {
            callEndpointWithToken,
        };
    ```

    この関数は、実際の API 呼び出しを行います。 アクセス トークンをベアラー トークンの値として HTTP 要求ヘッダーに含める方法に注目してください。

    ```javascript
        //...        
        headers: {
            Authorization: `Bearer ${accessToken}`,
        }        
        //...
    ```
4. コード エディターで *.env* ファイルを開き、次の構成を追加します。

    ```text
        # Use this variable only in the development environment. 
        # Please remove the variable when you move the app to the production environment.
        NODE_TLS_REJECT_UNAUTHORIZED='0'
    ```

    .env ファイルの `NODE_TLS_REJECT_UNAUTHORIZED='0'` 設定は、自己署名証明書エラーなどの SSL 証明書エラーを無視するように Node.js に指示します。
5. コード エディターで、 `app.js` ファイルを開き、次の手順を実行します。

    1. 次のコードを使用して、todo ルーターを追加します。

        ```javascript
            var todosRouter = require('./routes/todos');
        ```
    2. 次のコードを使用して、todo ルーターを使用します。

        ```javascript
            app.use('/todos', todosRouter); 
        ```

### Web アプリと API の実行とテスト

この時点で、クライアント Web アプリから Web API を呼び出す準備ができました。

1. Web API アプリを起動 [するには、ASP.NET Web API のセキュリティ](https://learn.microsoft.com/ja-jp/entra/external-id/customers/tutorial-protect-web-api-dotnet-core-build-app) 保護に関する記事の手順を使用します。 これで、Web API でクライアント要求を処理する準備ができました。
2. ターミナルで、 `ciam-sign-in-call-api-node-express-web-app`などのクライアント Web アプリが含まれているプロジェクト フォルダーにいることを確認し、次のコマンドを実行します。

    ```console
    npm start
    ```

    クライアント Web アプリが起動します。
3. サンプル [Web アプリと API の実行とテスト](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-node-sign-in-call-api#run-and-test-sample-web-app-and-api) の手順を使用して、クライアント アプリが Web API を呼び出す方法を示します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-app"} -->
## Web API を呼び出す Node.js Web アプリを作成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-app
- Service: identity-platform
- Article date: 2025-03-16
- Summary: Microsoft Entra 外部 ID からのアクセス トークンを使用して保護された API を呼び出す Node.js クライアント Web アプリを準備する方法について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事では、「[チュートリアル: Web API を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app) Node.js Web アプリでユーザーをサインインさせる外部テナントを準備する」で作成したアプリ プロジェクトを準備します。 この記事は、4 部構成のガイド シリーズの第 2 部です。

### 前提 条件

- このガイド シリーズの最初のパートの「Node.js Web アプリケーション [で API を呼び出す外部テナントを準備する」](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-tenant)手順を完了します。

### プロジェクト ファイルを更新する

より多くのファイルを作成し、*fetch.js*、*todolistController.js*、*todos.js*、*todos.hbs*、*.env*を作成し、それらを整理して以下のプロジェクト構造を実現します。

```powershell
    ciam-sign-in-call-api-node-express-web-app/
    ├── .env
    └── server.js
    └── app.js
    └── authConfig.js
    └── fetch.js
    └── package.json
    └── auth/
        └── AuthProvider.js
    └── controller/
        └── authController.js
        └── todolistController.js
    └── routes/
        └── auth.js
        └── index.js
        └── todos.js
        └── users.js
    └── views/
        └── layouts.hbs
        └── error.hbs
        └── id.hbs
        └── index.hbs   
        └── todos.hbs 
    └── public/stylesheets/
        └── style.css
```

### アプリの依存関係をインストールする

ターミナルで、次のコマンドを実行して、さらにノード パッケージ (`axios`、`cookie-parser`、`body-parser`、`method-override`) をインストールします。

```console
    npm install axios cookie-parser body-parser method-override 
```

#### アプリ UI コンポーネントを更新する

1. 最初に、コードエディタで *views/index.hbs* ファイルを開き、次に *[Todolist* の表示] リンクを追加します。

    ```html
        <a href="/todos">View your todolist</a>
    ```

    *views/index.hbs* ファイルは、次のファイルのようになります。

    ```html
        <h1>{{title}}</h1>
        {{#if isAuthenticated }}
        <p>Hi {{username}}!</p>
        <a href="/users/id">View your ID token claims</a>
        <br>
        <a href="/todos">View your todolist</a>
        <br>
        <a href="/auth/signout">Sign out</a>
        {{else}}
        <p>Welcome to {{title}}</p>
        <a href="/auth/signin">Sign in</a>
        {{/if}}
    ```

    *ciam-ToDoList-api*を操作できる UI へのリンクを追加します。 このガイドの後半で、このエンドポイントの高速ルートを定義します。
2. コード エディターでファイル `views/todos.hbs` 開き、次のコードを追加します。

    ```html
        <h1>Todolist</h1>
        <div>
            <form action="/todos" method="POST">
                <input type="text" name="description" class="form-control" placeholder="Enter a task" aria-label="Enter a task"
                    aria-describedby="button-addon">
                <button type="submit" id="button-addon">Add</button>
            </form>
        </div>
        <div class="row" style="margin: 10px;">
            <ol id="todoListItems" class="list-group"> 
                {{#each todos}} 
                <li class="todoListItem" id="todoListItem">
                    <span>{{description}}</span>
                    <form action='/todos?_method=DELETE' method='POST'>
                        <span><input type='hidden' name='_id' value='{{id}}'></span>
                        <span><button type='submit'>Remove</button></span>
                    </form>
                </li> 
                {{/each}} 
            </ol>
        </div>
        <a href="/">Go back</a>
    ```

    このビューを使用すると、ユーザーは API 呼び出しを開始するタスクを実行できます。 たとえば、ユーザーがサインインし、アプリがアクセス トークンを取得した後、ユーザーはフォームを送信することで API アプリにリソース (タスク) を作成できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-tenant"} -->
## Node.js Web アプリで API を呼び出す外部テナントを準備する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-tenant
- Service: identity-platform
- Article date: 2025-03-16
- Summary: 外部テナントを準備してユーザーをサインインさせ、Node.js Web アプリケーションで API を呼び出す方法について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事では、認可のために外部テナントを準備します。 この記事は、4 部構成のガイドの最初の部分です。

### 前提条件

- [「チュートリアル: Microsoft ID プラットフォームを使用してユーザーをサインインさせる Node.js Web アプリを設定する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app)」の手順を完了します。
- [「チュートリアル: 外部テナントに登録されている ASP.NET Web API をセキュリティで保護する」の手順を完了します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/tutorial-protect-web-api-dotnet-core-build-app)。 このチュートリアルを完了したら、顧客のテナントに Web API を登録します。これにより、API のアクセス許可が公開され、アプリケーション ロールが発行されます。 セキュリティで保護された Web API もあります。 この Web API は、クライアント Web アプリケーションから呼び出します。

### idtyp トークン クレームを構成する [オプション]

**idtyp** の省略可能な要求を追加すると、Web API がトークンが **アプリ** トークンなのか **アプリ + ユーザー** トークンなのかを判断するのに役立ちます。 **scp** と**ロール**要求の組み合わせを同じ目的で使用できますが、**idtyp** 要求を使用すると、アプリ トークンとアプリ + ユーザー トークンを区別する最も簡単な方法です。 たとえば、トークンがアプリ専用トークンの場合、この要求の値は *app* です。

アクセス トークンに idtyp 要求を追加するには、 [オプションの要求の構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims?tabs=appui) に関する記事の手順を使用します。

- **[トークンの種類**] で [**アクセス**] を選択します。
- 省略可能な要求の一覧から **idtyp** を選択します。

#### Web アプリに API のアクセス許可を付与する

前提条件から、顧客のテナントにクライアント アプリを登録しました。 また、顧客に Web API アプリを登録しました。 次に、クライアント アプリに API アクセス許可を付与する必要があります。

1. [**アプリの登録**] ページで、作成したアプリケーション (ciam-client-app など) を選択して、**の [概要]** ページを開きます。
2. [**管理**] で **API 許可**を選択します。
3. **[構成されたアクセス許可]** の下で **[アクセス許可の追加]** を選択します。
4. **[所属する組織で使用している API]** タブを選択します。
5. API の一覧で、API (*ciam-ToDoList-api* など) を選択します。
6. **[委任されたアクセス許可]** オプションを選択します。
7. アクセス許可の一覧で **[ToDoList.Read, ToDoList.ReadWrite]** を選択します (必要に応じて検索ボックスを使用します)。
8. **[アクセス許可の追加]** ボタンを選択します。
9. この時点で、アクセス許可が正しく割り当てられました。 ただし、このテナントは顧客のテナントであるため、コンシューマー ユーザー自身がこれらのアクセス許可に同意することはできません。 これに対処するには、管理者がテナント内のすべてのユーザーに代わってこれらのアクセス許可に同意する必要があります。

    1. **[&lt;テナント名&gt; に管理者の同意を与えます]** を選択してから、**[はい]** を選択します。
    2. **[最新の情報に更新]** を選択し、両方のアクセス許可の &lt; に "**&gt;テナント名 に付与されました**" と表示されていることを確認します。
10. **[Configured permissions] (構成されたアクセス許可)** の一覧で**ToDoList.Read** と **ToDoList.ReadWrite** のアクセス許可を一度に 1 つずつ選択し、後で使用するためにアクセス許可の完全な URI をコピーします。 完全なアクセス許可 URI は、`api://{clientId}/{ToDoList.Read}` または `api://{clientId}/{ToDoList.ReadWrite}` のようになります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-node-sign-in-call-api-sign-in-acquire-access-token"} -->
## Node.js Web アプリでアクセス トークンを取得する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-sign-in-acquire-access-token
- Service: identity-platform
- Article date: 2025-03-16
- Summary: 独自の Node.js Web アプリケーションで API を呼び出すためのアクセス トークンを取得する方法について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事では、コードを更新して、Web アプリがアクセス トークンを取得できるようにします。 ノード Web アプリケーションへの認証と承認の追加を簡略化するには、 [Node 用 Microsoft Authentication Library (MSAL)](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) を使用します。 この記事は、4 部構成のガイド シリーズの第 3 部です。

### [前提条件]

- このガイド シリーズの最初のパートの「Node.js Web アプリケーション [で API を呼び出す外部テナントを準備する」](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-tenant)手順を完了します。
- このガイド シリーズの第 2 部「 [Node.js Web アプリケーションで API を呼び出すアプリを準備する」の](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-app)手順を完了します。

### MSAL 構成オブジェクトを更新する

コード エディターでファイル *authConfig.js* 開き、 `protectedResources` オブジェクトを追加してコードを更新します。

```javascript
    //..   
    const toDoListReadScope = process.env.TODOLIST_READ || 'api://Enter_the_Web_Api_Application_Id_Here/ToDoList.Read';
    const toDoListReadWriteScope = process.env.TODOLIST_READWRITE || 'api://Enter_the_Web_Api_Application_Id_Here/ToDoList.ReadWrite';
    
    const protectedResources = {
        toDoListAPI: {
            endpoint: 'https://localhost:44351/api/todolist',
            scopes: {
                read: [toDoListReadScope],
                write: [toDoListReadWriteScope],
            },
        },
    };    
    module.exports = {
        //..
        protectedResources,
        //..
    };
```

*authConfig.js* ファイルで、`Enter_the_Web_Api_Application_Id_Here`を、顧客のテナントに登録した Web API アプリのアプリケーション (クライアント) ID に置き換えます。

`todolistReadScope`変数と`todolistReadWriteScope`変数には、外部テナントで設定した Web API のフル スコープ URL が保持されます。 `protectedResources` オブジェクトをエクスポートしてください。

### アクセス トークンを取得する

コード エディターで*、auth/AuthProvider.jsファイルを*開き、`getToken` クラスの`AuthProvider` メソッドを更新します。

```javascript
    const axios = require('axios');
    class AuthProvider {
    //...
        getToken(scopes) {
            return  async function (req, res, next) {
                const msalInstance = authProvider.getMsalInstance(authProvider.config.msalConfig);
                try {
                    msalInstance.getTokenCache().deserialize(req.session.tokenCache);
    
                    const silentRequest = {
                        account: req.session.account,
                        scopes: scopes,
                    };
    
                    const tokenResponse = await msalInstance.acquireTokenSilent(silentRequest);
    
                    req.session.tokenCache = msalInstance.getTokenCache().serialize();
                    req.session.accessToken = tokenResponse.accessToken;
                    next();
                } catch (error) {
                    if (error instanceof msal.InteractionRequiredAuthError) {
                        req.session.csrfToken = authProvider.cryptoProvider.createNewGuid();
    
                        const state = authProvider.cryptoProvider.base64Encode(
                            JSON.stringify({
                                redirectTo: 'http://localhost:3000/todos',
                                csrfToken: req.session.csrfToken,
                            })
                        );
                        
                        const authCodeUrlRequestParams = {
                            state: state,
                            scopes: scopes,
                        };
    
                        const authCodeRequestParams = {
                            state: state,
                            scopes: scopes,
                        };
    
                        authProvider.redirectToAuthCodeUrl(
                            req,
                            res,
                            next,
                            authCodeUrlRequestParams,
                            authCodeRequestParams,
                            msalInstance
                        );
                    }
    
                    next(error);
                }
            };
        }
    //...
    }
```

- まず、この関数はアクセス トークンをサイレントに (ユーザーに資格情報の入力を求めずに) 取得しようとします。

    ```javascript
    const silentRequest = {
        account: req.session.account,
        scopes: scopes,
    };
    
    const tokenResponse = await msalInstance.acquireTokenSilent(silentRequest);
    ```
- トークンをサイレントに正常に取得した場合は、それをセッションに格納します。 API を呼び出すときに、セッションからトークンを取得します。

    ```javascript
    req.session.accessToken = tokenResponse.accessToken;
    ```
- トークンをサイレントに取得できない (`InteractionRequiredAuthError` 例外などによる) 場合、アクセス トークンを新たに要求します。

注

クライアント アプリケーションがアクセス トークンを受け取ったら、それを不透明な文字列として扱う必要があります。 アクセス トークンは、クライアント アプリケーションではなく API を対象としています。 そのため、クライアント アプリケーションはアクセス トークンの読み取りまたは処理を試行しないでください。 代わりに、API への要求の *Authorization* ヘッダーにアクセス トークン as-is を含める必要があります。 API は、アクセス トークンを解釈し、それを使用してクライアント アプリケーションの要求を認証および承認する役割を担います。
<!-- /MSL-PAGE -->
