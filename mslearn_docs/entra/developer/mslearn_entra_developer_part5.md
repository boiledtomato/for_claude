# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 5)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 9

---

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-daemon-app-call-api"} -->
## クイック スタート - サンプル デーモン アプリで Web API を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-app-call-api
- Service: identity-platform
- Article date: 2024-11-20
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
- Service: identity-platform
- Article date: 2024-11-19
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
- Service: identity-platform
- Article date: 2024-05-19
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
- Service: identity-platform
- Article date: 2024-10-30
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
- Service: identity-platform
- Article date: 2024-10-30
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

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-native-authentication-android-call-api"} -->
## Microsoft Entra 外部 ID ネイティブ認証 API V1 リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-native-authentication-android-call-api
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

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-native-authentication-android-sign-in"} -->
## Microsoft Entra 外部 ID ネイティブ認証 API V1 リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-native-authentication-android-sign-in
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

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-native-authentication-ios-call-api"} -->
## Microsoft Entra 外部 ID ネイティブ認証 API V1 リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-native-authentication-ios-call-api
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

<!-- MSL-PAGE {"url":"entra/identity-platform/quickstart-native-authentication-ios-sign-in"} -->
## Microsoft Entra 外部 ID ネイティブ認証 API V1 リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-native-authentication-ios-sign-in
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
