# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 2)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 64

---

<!-- MSL-PAGE {"url":"entra/agent-id/sidecar-authenticate-users"} -->
## Auth SDK サイドカーを使用してユーザーを認証する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-authenticate-users
- Summary: アップストリーム クライアントによって送信されたアクセス トークンを検証し、Auth SDK サイドカーを使用してサインインしているユーザーの要求を読み取ります。

アップストリーム クライアントがユーザーをサインインさせ、アクセス トークンをエージェントに送信します。 エージェントは、ユーザーのクレームを使用する前に検証のためにそのトークンをサイドカーに渡すか、On-Behalf-Of (OBO) 交換を実行します。

サイドカーはサインイン用のユーザー インターフェイスを提供しません。 アップストリーム Web、デスクトップ、またはモバイル クライアントで MSAL を使用します。

### Prerequisites

- エージェントの登録と資格情報を含む、 [Auth SDK サイドカーの構成](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities)の完了。
- ユーザーをサインインさせ、エージェントの公開スコープのトークンを要求するアップストリーム クライアント。
- [ [委任されたアクセス許可の構成](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users#configure-the-delegated-permission)] と [ [アップストリーム クライアント アクセスの許可](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users#grant-the-upstream-client-access)] の完了。 これらの登録とMicrosoft Graphの同意手順はサイドカーにも適用されます。その記事の ASP.NET Core コードは使用しないでください。

### 対象を構成する

エージェントの API によって公開されるスコープを登録します。 アップストリーム クライアントは、結果として得られるアクセス トークンがエージェントを対象とするように、そのスコープを要求します。

Microsoft Graphまたは別のリソースに対して発行されたトークンをエージェント API に送信しないでください。

エージェント API の audience と委任されたスコープを検証するようにサイドカーを構成します。

`AzureAd:ClientId`を、ディレクトリ オブジェクト ID ではなく、セットアップ時に記録されたクライアント ID に設定します。 `AzureAd:Scopes` を `access_agent` に設定します。 アップストリーム クライアントは `api://<agent-client-id>/access_agent`を要求します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "<tenant-id>",
    "ClientId": "<agent-client-id>",
    "Scopes": "access_agent"
  }
}
```

ブループリント資格情報を構成するには、同じ `AzureAd` セクションを使用します。 完全なコンテナーと資格情報のセットアップについては、「 [Auth SDK サイドカーの構成](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities)」を参照してください。

### トークンを検証する

完全な受信 Authorization ヘッダーをサイドカーに転送します。

```http
GET /Validate
Authorization: ******
```

応答には、検証済みのプロトコル、トークン、およびクレームが含まれます。 クレームを使用してユーザーを識別し、エージェントの承認ポリシーを適用します。

検証の前にクライアントまたはエージェントによってデコードされたクレームを信頼しないでください。

### サイドカーを呼び出す

返されたクレームを使用する前に、サイドカーで受信 Authorization ヘッダーを検証します。 `protocol`が`Bearer`であり、`oid`および`tid`クレームが空でなく、かつスペース区切りの`access_agent`クレームに`scp`が含まれていることを必須にします。 `tid`と`oid`の組み合わせによって呼び出し元を識別します。 チェックが失敗した場合は要求を拒否し、処理する前にエージェントの承認ポリシーを適用します。

## [Python](#tab/python)
```python
import requests

SIDECAR_URL = "http://localhost:5000"

def validate_caller(inbound_auth_header: str) -> dict:
    """Validate an inbound access token with the sidecar and return the token claims."""
    response = requests.get(
        f"{SIDECAR_URL}/Validate",
        headers={"Authorization": inbound_auth_header},
        timeout=5,
    )

    if response.status_code in (401, 403):
        raise PermissionError("The sidecar rejected the caller's access token.")

    response.raise_for_status()
    result = response.json()

    if result.get("protocol", "").lower() != "bearer":
        raise PermissionError("The validated token used an unexpected protocol.")

    claims = result.get("claims", {})
    object_id = claims.get("oid")
    tenant_id = claims.get("tid")

    if not object_id or not tenant_id:
        raise PermissionError("The validated token doesn't identify a user and tenant.")

    if "access_agent" not in claims.get("scp", "").split():
        raise PermissionError("The caller doesn't have the required delegated scope.")

    return claims

# Call before processing each request:
claims = validate_caller(request.headers.get("Authorization"))
# Use claims["oid"] and claims["tid"] as the stable caller identity.
# Apply the agent's authorization policy before processing the request.
```

## [JavaScript](#tab/javascript)
```javascript
const SIDECAR_URL = "http://localhost:5000";

async function validateCaller(inboundAuthHeader) {
    const response = await fetch(`${SIDECAR_URL}/Validate`, {
        headers: { Authorization: inboundAuthHeader },
    });

    if (response.status === 401 || response.status === 403) {
        throw new Error("The sidecar rejected the caller's access token.");
    }

    if (!response.ok) {
        throw new Error(`Sidecar validation failed with status ${response.status}.`);
    }

    const result = await response.json();

    if (result.protocol?.toLowerCase() !== "bearer") {
        throw new Error("The validated token used an unexpected protocol.");
    }

    const claims = result.claims ?? {};
    const { oid: objectId, tid: tenantId } = claims;

    if (!objectId || !tenantId) {
        throw new Error("The validated token doesn't identify a user and tenant.");
    }

    if (!(claims.scp ?? "").split(" ").includes("access_agent")) {
        throw new Error("The caller doesn't have the required delegated scope.");
    }

    return claims;
}

// Call before processing each request:
const claims = await validateCaller(req.headers.authorization);
// Use claims.oid and claims.tid as the stable caller identity.
// Apply the agent's authorization policy before processing the request.
```

---

共有ネットワーク名前空間のループバックに `SIDECAR_URL` を維持します。 authorization-header プレースホルダーを、エージェントが受け取った完全な `Authorization` ヘッダーに置き換えます。 `access_agent`以外のスコープを使用する場合は、サイドカー構成とヘルパーのスコープ チェックの両方を更新します。

応答には検証済みのトークンも含まれていますが、この例ではそれをデシリアライズしません。 トークンを返したりログに記録したりしないでください。 サイドカーがトークンを拒否する場合は、トークンをローカルでデコードしたり、認証されたユーザーなしで続行したりするのではなく、エージェント要求を拒否します。

トークンがないか無効な場合は `401 Unauthorized` を返し、認証された呼び出し元に必要なスコープまたはアクセスがない場合は `403 Forbidden` を返します。 どちらかの拒否後はダウンストリーム API に進めないでください。

この例では、アプリ専用の所有証明トークンなど、サイドカーが別のプロトコルで検証した資格情報も拒否します。 検証済みのテナント ID とオブジェクト ID を安定したユーザー キーとして使用します。 要求を処理する前に、エージェントの認可ポリシーを適用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/sidecar-call-azure-api-as-agent"} -->
## Auth SDK サイドカーを使用してエージェントとして Azure サービスを呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-call-azure-api-as-agent
- Summary: Auth SDK サイドカーから取得したアプリ専用の Agent ID トークンを使用して、Azure サービスを呼び出します。

自律エージェントが、Microsoft Entraアプリケーション トークンを受け入れるAzure サービスにアクセスする必要がある場合は、このパターンを使用します。

### Prerequisites

- エージェントの登録とクライアント ID を含む、 [Auth SDK サイドカーの構成](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities)の完了。
- 管理者がエージェント ID に Azure ロールを割り当てることができるリソース グループとサブスクリプション。

### アクセスを構成する

1. 対象のリソースグループの範囲で、エージェント ID に Azure の搭載された**閲覧者**のロールを割り当てます。
2. サイドカー内の Azure サービスを、そのリソース スコープに合わせて構成します。 Azure Resource Managerの場合は、`https://management.azure.com/.default`を使用します。
3. サイドカー API 構成名を記録します。

たとえば、Azure Resource Manager は Azure RBAC を使用しています。エージェント ID への **閲覧者** の割り当てによって、読み取りが許可されます。 `/.default` スコープは、Azure Resource Managerのアプリ専用トークンを要求します。Azure ロールまたは追加の OAuth アクセス許可付与ではありません。

### サイドカーを構成する

次のプロファイルは、構成されたクライアント ID を持つAzure Resource Managerのアプリ専用トークンを要求します。

```json
{
  "DownstreamApis": {
    "azure-management": {
      "BaseUrl": "https://management.azure.com/",
      "Scopes": [
        "https://management.azure.com/.default"
      ],
      "RequestAppToken": true
    }
  }
}
```

別のAzure サービスの場合は、ベース URL とスコープを、そのサービスのドキュメントに記載された値に置き換えます。 ブループリントの ID、資格情報、およびコンテナーの構成については、「[Auth SDK サイドカーの構成](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities)」を参照してください。

### リソース グループの読み取り

この例では、Node.js 18 以降と組み込みの Fetch API を使用します。 サイドカーのループバック ネットワーク名前空間を共有するエージェント コンテナーで実行します。 `subscriptionId` と `resourceGroupName` を対象のリソース グループに設定します。

サイドカー要求では、構成されたアプリ専用プロファイルが使用されます。

```http
GET /AuthorizationHeaderUnauthenticated/azure-management
```

```javascript
async function getResourceGroupAsAgent(subscriptionId, resourceGroupName) {
  const tokenResponse = await fetch("http://localhost:5000/AuthorizationHeaderUnauthenticated/azure-management");
  if (!tokenResponse.ok) {
    throw new Error(`Sidecar token request failed (HTTP ${tokenResponse.status}); check the profile and blueprint credential.`);
  }
  const { authorizationHeader } = await tokenResponse.json();

  const url = `https://management.azure.com/subscriptions/${encodeURIComponent(subscriptionId)}/resourceGroups/${encodeURIComponent(resourceGroupName)}?api-version=2021-04-01`;
  const response = await fetch(url, { headers: { Authorization: authorizationHeader } });
  if (!response.ok) {
    throw new Error(`Azure Resource Manager returned HTTP ${response.status}; verify the Agent ID's Reader role at this resource group.`);
  }
  return response.json();
}
```

エージェントから `getResourceGroupAsAgent(subscriptionId, resourceGroupName)` を呼び出します。 要求が成功すると、リソース グループの名前、ID、場所を含む `200 OK` が返されます。 Azure Resource Manager の`403`は、エージェント ID にそのスコープでアクセス権がないことを意味します。このリソース グループのエージェント ID に**Reader**を割り当て、ロールの割り当てが有効になってから再試行してください。 サイドカーが `401`を返す場合は、資格情報と `azure-management` プロファイルを確認します。 ID オーバーライドを渡さないでください。 異なる API オーディエンスごとに個別のトークンを要求します。

[リソース グループ - Get API](https://learn.microsoft.com/ja-jp/rest/api/resources/resource-groups/get?view=rest-resources-2021-04-01&preserve-view=true) では、この要求とその`200 OK`応答について説明しています。 Azure組み込みの[閲覧者ロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles/general#reader)は、割り当てるスコープで読み取り専用アクセス権を付与します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/sidecar-call-custom-api-as-agent"} -->
## Auth SDK サイドカーを使用してカスタム API をエージェントとして呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-call-custom-api-as-agent
- Summary: Auth SDK サイドカーのアプリ専用エージェント ID トークンを使用して、カスタム保護された API を呼び出します。

クラウド エージェントが、サインインしているユーザーなしでスケジュールされた、イベントドリブン、またはその他の自律的な作業を実行する場合は、アプリ専用アクセスを使用します。 この記事ではカスタム API を呼び出しますが、同じサイドカー フローを Azure サービスと Microsoft Graph にも適用できます。

この記事では、アプリケーションのアクセス許可を構成し、サイドカーを使用してアプリ専用の承認ヘッダーを取得するか、API を呼び出します。

### Prerequisites

- エージェントの登録、クライアント ID、資格情報など、「[Auth SDK サイドカーの構成](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities)」の手順が完了済み。
- カスタム API によって公開されるアプリケーションのアクセス許可。

### アクセスを構成する

1. カスタム API でアプリケーションのアクセス許可を公開します。
2. [そのアクセス許可をエージェント ID に付与し、管理者の同意を確認します](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-custom#grant-application-permissions)。 アプリ ロールの割り当てを確認するときは、同意のために共有クライアント ID とエージェント ID のオブジェクト ID を使用します。
3. ベース URL と `api://<api-client-id>/.default` スコープを使用して、サイドカー内の API を構成します。
4. エージェント ID トークンと必要なアプリ ロールを検証するように API を構成します。

### サイドカーを構成する

エージェントは、共有ネットワーク名前空間のループバックを介してサイドカーを呼び出します。 サイドカーは、構成されたクライアント ID と資格情報を使用して、API の Authorization ヘッダーを取得します。

カスタム API のアプリ専用プロファイルを追加します。 サイドカーのセットアップの説明に従って、ID オーバーライドを無効のままにします。

```json
{
  "DownstreamApis": {
    "custom-api": {
      "BaseUrl": "https://api.contoso.com/",
      "Scopes": [
        "api://<custom-api-client-id>/.default"
      ],
      "RequestAppToken": true
    }
  }
}
```

ブループリント ID、資格情報、およびコンテナーの構成については、「 [Auth SDK サイドカーの構成](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities)」を参照してください。

### トークンを取得して API を呼び出す

```http
GET /AuthorizationHeaderUnauthenticated/custom-api
```

返された `authorizationHeader` をカスタム API に送信します。 `AgentIdentity`オーバーライドを渡したり、ブループリント資格情報を API に送信したりしないでください。

API では、トークンの署名、発行者、対象ユーザー、有効期限、エージェント ID クレーム、および必要な `roles` 値の確認が行われる必要があります。

または、 `POST /DownstreamApiUnauthenticated/custom-api` を使用して、構成された API をサイドカーで呼び出します。 ID のオーバーライドは必要ありません。

API 操作が必要なロールで成功し、そのロールのない要求を拒否することを確認します。 トークン応答が成功しただけでは、API 認可が確立されたことにはなりません。 Authorization ヘッダーをログに記録しないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/sidecar-call-custom-api-as-user"} -->
## Auth SDK サイドカーを使用してカスタム API をユーザーとして呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-call-custom-api-as-user
- Summary: Auth SDK サイドカーと On-Behalf-Of フローを使用して、サインインしているユーザーに代わってカスタム API を呼び出します。

アップストリーム クライアントがサインインしているユーザーのエージェントを呼び出し、エージェントがそのユーザーのカスタム API を呼び出す場合は、OAuth On-Behalf-Of (OBO) フローを使用します。

エージェントは最初に受信アクセス トークンを検証し、次に同じ Authorization ヘッダーをサイドカーに転送します。 サイドカーは、構成された資格情報を使用して、そのユーザーのダウンストリーム Authorization ヘッダーを取得します。

### Prerequisites

- アップストリーム クライアントがエージェントを呼び出すことへの同意を含む、「[Auth SDK サイドカーを使用してユーザーを認証する](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-authenticate-users)」の手順を完了済み。
- ダウンストリーム API によって公開される委任されたスコープ。
- エージェントがユーザーに代わってその API を呼び出すことへの同意。

### アクセスを構成する

1. カスタム API 上で委任スコープを公開します。
2. ブループリントの `requiredResourceAccess`でスコープを宣言します。
3. エージェント ID がそのスコープを使用するための[ユーザーまたは管理者の同意を取得](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365)します。
4. サイドカーで API とスコープを構成します。

### サイドカーを構成する

カスタム API の委任されたプロファイルを追加します。

```json
{
  "DownstreamApis": {
    "custom-api": {
      "BaseUrl": "https://api.contoso.com/",
      "Scopes": [
        "api://<custom-api-client-id>/<delegated-scope>"
      ]
    }
  }
}
```

「 [Auth SDK サイドカーの構成](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities)」の説明に従って、共有クライアント ID を使用し、ID オーバーライドを無効のままにします。

### ダウンストリーム トークンを取得する

エージェント API に対して発行されたトークンを転送します。

```http
GET /AuthorizationHeader/custom-api
Authorization: ******
```

返された `authorizationHeader` をカスタム API に送信します。 カスタム API はトークンを検証し、必要なスコープとユーザー認可を適用する必要があります。

カスタム API に受信トークンを直接送信しないでください。 これはダウンストリーム リソースではなく、エージェント向けです。 どちらの Authorization ヘッダーも返したり、ログに記録したりしないでください。

### サイドカーとカスタム API を呼び出す

次の例では、受信ユーザー承認ヘッダーをサイドカーに転送し、ダウンストリーム承認ヘッダーを読み取り、カスタム API を呼び出します。

## [Python](#tab/python)
```python
import requests

SIDECAR_URL = "http://localhost:5000"

inbound_auth_header = "<authorization-header-from-agent-request>"

sidecar_response = requests.get(
    f"{SIDECAR_URL}/AuthorizationHeader/custom-api",
    headers={"Authorization": inbound_auth_header},
    timeout=5,
)

if sidecar_response.status_code in (401, 403):
    raise PermissionError("The sidecar rejected the user token or OBO request.")

sidecar_response.raise_for_status()
authorization_header = sidecar_response.json()["authorizationHeader"]

api_response = requests.get(
    "https://api.contoso.com/user-data",
    headers={"Authorization": authorization_header},
    timeout=10,
)
api_response.raise_for_status()
response_body = api_response.json()
```

## [JavaScript](#tab/javascript)
```javascript
const SIDECAR_URL = "http://localhost:5000";

const inboundAuthHeader = "<authorization-header-from-agent-request>";

const sidecarResponse = await fetch(
    `${SIDECAR_URL}/AuthorizationHeader/custom-api`,
    { headers: { Authorization: inboundAuthHeader } }
);

if (sidecarResponse.status === 401 || sidecarResponse.status === 403) {
    throw new Error("The sidecar rejected the user token or OBO request.");
}

if (!sidecarResponse.ok) {
    throw new Error(`Sidecar request failed with status ${sidecarResponse.status}.`);
}

const { authorizationHeader } = await sidecarResponse.json();

const apiResponse = await fetch("https://api.contoso.com/user-data", {
    headers: { Authorization: authorizationHeader },
});

if (!apiResponse.ok) {
    throw new Error(`API request failed with status ${apiResponse.status}.`);
}

const responseBody = await apiResponse.json();
```

---

`SIDECAR_URL` を共有ネットワーク名前空間内のループバック上で保持します。 authorization-header プレースホルダーを、エージェントが受け取った完全な `Authorization` ヘッダーに置き換えます。 カスタム API の応答コントラクトに従って、`responseBody` を処理します。

サイドカー応答を資格情報として扱います。 ログに記録したり、 `authorizationHeader`を返したりしないでください。

API で委任されたスコープとユーザーのアクセス権が適用されていることを確認します。 OBO が不足している同意を報告する場合は、ダウンストリームの同意とは別にエージェントへのアップストリーム アクセスを確認します。OBO 交換では同意プロンプトを表示できません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/sidecar-call-graph-as-agent"} -->
## Auth SDK サイドカーを使用してエージェントとして Microsoft Graph を呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-call-graph-as-agent
- Summary: Auth SDK サイドカーのアプリ専用エージェント ID トークンを使用して、Microsoft Graph を呼び出します。

自律エージェントがサインイン済みユーザーなしでMicrosoft Graphを呼び出す場合は、アプリケーションのアクセス許可を使用します。

### Prerequisites

- エージェントの登録やクライアント ID など、「[Auth SDK サイドカーの構成](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities)」の手順が完了済み。
- エージェント ID に対する Microsoft Graph のアプリケーション アクセス許可 `Organization.Read.All` への管理者の同意。

### アクセスを構成する

1. エージェント ID に [Microsoft Graph のアプリケーション アクセス許可 `Organization.Read.All`](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-application-permissions-agent-identity) を付与し、管理者の同意を得ます。
2. Microsoft Graph ベース URL と `https://graph.microsoft.com/.default` スコープを使用して、`graph-app` などのサイドカー API を構成します。

アプリケーションのアクセス許可により、テナント全体への広範なアクセスが許可される可能性があります。 シナリオに必要なアクセス許可のみを付与します。

### サイドカーを構成する

構成されたクライアント ID を持つMicrosoft Graphのアプリ専用プロファイルを追加します。

```json
{
  "DownstreamApis": {
    "graph-app": {
      "BaseUrl": "https://graph.microsoft.com/v1.0/",
      "Scopes": [
        "https://graph.microsoft.com/.default"
      ],
      "RequestAppToken": true
    }
  }
}
```

ブループリント IDENTITY、資格情報、およびコンテナーの構成については、「[Auth SDK サイドカーの構成](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities)」を参照してください。

### Microsoft Graph で組織情報を取得する

この例では、Node.js 18 以降の環境と組み込みの Fetch API を使用します。 エージェントから実行します。ユーザー トークンや ID オーバーライドを渡さないでください。

サイドカー要求では、構成されたアプリ専用プロファイルが使用されます。

```http
GET /AuthorizationHeaderUnauthenticated/graph-app
```

```javascript
async function getOrganizationAsAgent() {
  const tokenResponse = await fetch("http://localhost:5000/AuthorizationHeaderUnauthenticated/graph-app");
  if (!tokenResponse.ok) {
    throw new Error(`Sidecar token request failed (HTTP ${tokenResponse.status}); check the profile, credential, and admin consent.`);
  }
  const { authorizationHeader } = await tokenResponse.json();

  const response = await fetch("https://graph.microsoft.com/v1.0/organization?$select=id,displayName", {
    headers: { Authorization: authorizationHeader }
  });
  if (!response.ok) {
    throw new Error(`Microsoft Graph returned HTTP ${response.status}; verify Organization.Read.All is consented for the Agent ID.`);
  }
  return response.json();
}
```

エージェントから `getOrganizationAsAgent()` を呼び出します。 要求が成功すると、 `200 OK` と、その ID と表示名を含む 1 つの組織オブジェクトが返されます。 Graph から `403`が返された場合は、エージェント ID に `Organization.Read.All` が付与され、管理者の同意が最新であることを確認してから、再試行します。 サイドカーが `401`を返す場合は、トークンの取得と `graph-app` プロファイルを確認します。 Authorization ヘッダーをログに記録しないでください。 アプリケーションのアクセス許可の要件については、 [組織の一覧表示 API](https://learn.microsoft.com/ja-jp/graph/api/organization-list) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/sidecar-call-graph-as-user"} -->
## Auth SDK サイドカーを使用してユーザーとしてMicrosoft Graphを呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-call-graph-as-user
- Summary: Auth SDK サイドカーと On-Behalf-Of フローを使用して、委任されたアクセス許可でMicrosoft Graphを呼び出します。

サインインしているユーザーのアクセス権を使用して操作を実行する必要がある場合は、委任されたMicrosoft Graphアクセス許可を使用します。

### Prerequisites

- [Auth SDK サイドカーを使用したユーザー認証](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-authenticate-users)を完了していること (アップストリーム クライアントがエージェントを呼び出すための同意を含む)。
- 操作に必要なMicrosoft Graph委任されたアクセス許可に同意します。

### アクセスを構成する

1. ブループリントでMicrosoft Graph委任されたアクセス許可`User.Read`を宣言します。
2. エージェントの ID について、`User.Read` に関する[ユーザーまたは管理者の同意を得る](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365)。
3. Microsoft Graphベース URL と委任されたスコープを使用して、`graph`などのサイドカー API を構成します。

操作に必要なスコープのみを要求します。

### サイドカーを構成する

Microsoft Graph の委任プロファイルを追加する:

```json
{
  "DownstreamApis": {
    "graph": {
      "BaseUrl": "https://graph.microsoft.com/v1.0/",
      "Scopes": [
        "User.Read"
      ]
    }
  }
}
```

`User.Read`を、操作に必要な委任されたMicrosoft Graphアクセス許可に置き換えます。 「 [Auth SDK サイドカーの構成](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities)」の説明に従って、共有クライアント ID を使用し、ID オーバーライドを無効のままにします。

### サインインしているユーザーのプロファイルを読み取る

この例では、Node.js 18 以降と組み込みの Fetch API を使用します。 エージェント API 用に、サインインしているユーザーに発行されたアクセス トークンを関数に渡します。 `User.Read` は、この要求の最小特権の委任されたアクセス許可です。

サイドカー要求では、構成された委任されたプロファイルと受信したユーザー トークンが使用されます。

```http
GET /AuthorizationHeader/graph
Authorization: Bearer <agent-api-access-token>
```

```javascript
async function getMyGraphProfile(agentApiAccessToken) {
  const tokenResponse = await fetch("http://localhost:5000/AuthorizationHeader/graph", {
    headers: { Authorization: `Bearer ${agentApiAccessToken}` }
  });
  if (!tokenResponse.ok) {
    throw new Error(`Sidecar token request failed (HTTP ${tokenResponse.status}); check the inbound user token and User.Read consent.`);
  }
  const { authorizationHeader } = await tokenResponse.json();

  const response = await fetch("https://graph.microsoft.com/v1.0/me?$select=id,displayName", {
    headers: { Authorization: authorizationHeader }
  });
  if (!response.ok) {
    throw new Error(`Microsoft Graph returned HTTP ${response.status}; verify User.Read consent and the signed-in user's access.`);
  }
  return response.json();
}
```

そのユーザーの要求の処理中に `getMyGraphProfile(agentApiAccessToken)` を呼び出します。 要求が成功すると、そのユーザーの ID と表示名を持つ `200 OK` が返されます。 Graph から `403`が返された場合は、 `User.Read` が同意され、アクセス トークンが想定されるサインイン ユーザーを表していることを確認してから、再試行します。 サイドカーが `401`を返す場合は、受信トークンがエージェント API のアクセス トークンであり、委任された同意が設定されていることを確認します。 同意を変更した後、新しく発行されたエージェント API アクセス トークンを使用して再試行します。 このフローを、アプリ専用トークンや `/AuthorizationHeaderUnauthenticated` に置き換えないでください。Microsoft Graph は、`/me` に対するアプリケーションのアクセス許可をサポートしていません。 委任されたアクセス許可の要件については、[Get a user API](https://learn.microsoft.com/ja-jp/graph/api/user-get) に関するページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/sidecar-control-user-access-agents"} -->
## Auth SDK サイドカーを使用してエージェントへのユーザー アクセスを制御する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-control-user-access-agents
- Summary: アプリ ロールを使用して、Auth SDK サイドカーを使用するエージェントにアクセスできるユーザー、グループ、アプリケーションを制御します。

アプリ ロールは、エージェントにアクセスできるユーザーと、そのユーザーが実行できる操作を定義します。 受信アクセス ロールを定義して割り当て、サイドカーから返された `roles` クレームを確認して適用します。 この記事のユーザー アクセス ヘルパーには、 `Agent.User` ロールと委任されたユーザー スコープが必要です。

単一インスタンスのクラウド ジャーニーでは、この記事の要求で  として `<agent-api-service-principal-object-id>` を使用します。単一インスタンスのブループリントにはブループリント プリンシパルがありません。 高度なフリート ジャーニーでは、代わりにフリートの **ブループリント プリンシパル** を使用します。その割り当てはフリート全体に適用されます。

### Prerequisites

- ブループリントと、エージェント API を表すサービス プリンシパル。
- [アプリ ロールの構成と割り当ての管理アクセス許可と管理者ロール](https://learn.microsoft.com/ja-jp/entra/agent-id/control-user-access-agents#prerequisites)。
- 「[Auth SDK サイドカーを使用してユーザーを認証する](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-authenticate-users)」の説明に従って、サイドカーで受信トークンを検証するエージェント。

### アプリ ロールを定義する

[ASP.NET Core エージェントと同じロール定義手順](https://learn.microsoft.com/ja-jp/entra/agent-id/control-user-access-agents#define-app-roles)を使用します。

- **単一インスタンス:**ブループリントで`Agent.User`を宣言し、同じ GUID と値をエージェント ID サービス プリンシパルに直接発行し、`allowedMemberTypes``["User"]`に設定します。 ブループリントのみの宣言に依存しないでください。
- **フリート:** ブループリント アプリケーションでロールを定義し、そのブループリント プリンシパルを割り当てに使用します。

 続行[する前に、リソース プリンシパルのロールを確認](https://learn.microsoft.com/ja-jp/entra/agent-id/control-user-access-agents#verify-the-role-on-the-resource-principal)します。 下記の`<app-role-id>`用にその GUID を保存します。 ロールの値は、サイドカーによって返されるクレームでエージェントによってチェックされるため、安定している必要があります。

### アプリ ロールの割り当てを要求する

エージェント API サービス プリンシパルに `appRoleAssignmentRequired` を設定します。 プロパティが `true` の場合、Microsoft Entra ID は、割り当てられたユーザーとアプリケーションにのみエージェント API のアクセス トークンを発行します。

```http
PATCH https://graph.microsoft.com/v1.0/servicePrincipals/<agent-api-service-principal-object-id>
Content-Type: application/json
Authorization: Bearer <access-token>

{
  "appRoleAssignmentRequired": true
}
```

詳細については、[Microsoft Graph更新 API リファレンスを参照してください](https://learn.microsoft.com/ja-jp/graph/api/serviceprincipal-update)。

### アプリ ロールを割り当てる

エージェント API サービス プリンシパルでユーザーにアプリ ロールを割り当てます。

```http
POST https://graph.microsoft.com/v1.0/users/<user-object-id>/appRoleAssignments
Content-Type: application/json
Authorization: Bearer <access-token>

{
  "principalId": "<user-object-id>",
  "resourceId": "<agent-api-service-principal-object-id>",
  "appRoleId": "<app-role-id>"
}
```

グループの場合は、グループのアプリ ロールの割り当てを使用して割り当てを作成します。 エージェント API サービス プリンシパルのオブジェクト ID を `resourceId`として使用します。 これらのヘルパーは、サインインしているユーザーを認可します。アプリケーションのみの呼び出し元は認可されません。

### サイドカーを使用してアプリ ロールを強制する

サイドカーが受信トークンを検証した後、その応答にはトークンのクレーム情報が含まれます。 要求を処理する前に、`roles` 要求を確認します。

次のユーザー アクセス ヘルパーには、`Bearer` プロトコル、空でない `oid` および `tid` クレーム、スペース区切りの `access_agent` クレーム内の `scp`、および `roles` 配列の必須値が必要です。 この例で必要なロールとして `Agent.User` を使用します。 これらのヘルパーは、アプリのみの呼び出し元やエージェントの専用ユーザー アカウントを承認しません。

## [Python](#tab/python)
サイドカーの `/Validate` エンドポイントを呼び出し、各要求を処理する前に必要なロールを確認します。

```python
import requests

SIDECAR_URL = "http://localhost:5000"

def validate_and_check_role(inbound_auth_header: str, required_role: str) -> dict:
    """Validate an inbound token and verify the caller has the required app role."""
    response = requests.get(
        f"{SIDECAR_URL}/Validate",
        headers={"Authorization": inbound_auth_header},
        timeout=5,
    )

    if response.status_code in (401, 403):
        raise PermissionError("The sidecar rejected the caller's access token.")

    response.raise_for_status()
    result = response.json()
    claims = result.get("claims", {})
    if (
        result.get("protocol", "").lower() != "bearer"
        or not claims.get("oid")
        or not claims.get("tid")
        or "access_agent" not in claims.get("scp", "").split()
    ):
        raise PermissionError("The caller isn't an authorized user of the agent API.")

    roles = claims.get("roles", [])

    if required_role not in roles:
        raise PermissionError(
            f"The caller doesn't have the required '{required_role}' role."
        )

    return claims
```

個々の要求が処理される前にヘルパーを呼び出します。

```python
claims = validate_and_check_role(
    inbound_auth_header=request.headers.get("Authorization"),
    required_role="Agent.User",
)
# Use claims["oid"] and claims["tid"] as the stable caller identity.
```

## [JavaScript](#tab/javascript)
サイドカーの `/Validate` エンドポイントを呼び出し、各要求を処理する前に必要なロールを確認します。

```javascript
const SIDECAR_URL = "http://localhost:5000";

async function validateAndCheckRole(inboundAuthHeader, requiredRole) {
    const response = await fetch(`${SIDECAR_URL}/Validate`, {
        headers: { Authorization: inboundAuthHeader },
    });

    if (response.status === 401 || response.status === 403) {
        throw new Error("The sidecar rejected the caller's access token.");
    }

    if (!response.ok) {
        throw new Error(`Sidecar validation failed with status ${response.status}.`);
    }

    const result = await response.json();
    const claims = result.claims ?? {};
    if (
        result.protocol?.toLowerCase() !== "bearer" ||
        !claims.oid ||
        !claims.tid ||
        !(claims.scp ?? "").split(" ").includes("access_agent")
    ) {
        throw new Error("The caller isn't an authorized user of the agent API.");
    }

    const roles = claims.roles ?? [];

    if (!roles.includes(requiredRole)) {
        throw new Error(`The caller doesn't have the required '${requiredRole}' role.`);
    }

    return claims;
}
```

各要求を処理する前にヘルパーを呼び出す：

```javascript
const claims = await validateAndCheckRole(
    req.headers.authorization,
    "Agent.User"
);
// Use claims.oid and claims.tid as the stable caller identity.
```

---

ロールチェックが失敗したときに `403 Forbidden` を返します。 トークン自体が見つからないか無効な場合にのみ、 `401 Unauthorized` を返します。 割り当てを変更した後、新しいアクセス トークンを要求します。 トラブルシューティングを行うときは、エージェント API サービス プリンシパルの割り当てを確認し、`roles`からの応答で `/Validate` クレームを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/sidecar-fleet-authenticate-users"} -->
## 認証 SDK サイドカーを使用してユーザーを認証し、フリート内のエージェントに要求をルーティングする - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-fleet-authenticate-users
- Summary: Auth SDK サイドカーを使用してユーザー アクセス トークンを検証し、各要求を共有ランタイムのエージェントにルーティングし、エージェントごとのアクセスを強制します。

ユーザーは、ブループリントの `access_agent` スコープのアクセス トークンを使用してフリート エージェントを呼び出します。 フリート内のすべてのエージェントがそのオーディエンスを共有するため、トークン検証ではユーザーが誰であるかを証明できますが、使用が許可されているのがどのエージェントかを特定することはできません。 ランタイムは、各要求をエージェントにルーティングし、エージェントごとのアクセス制御を自ら実施します。

### Prerequisites

- [Auth SDK サイドカーを使用して、フリート内のエージェントとして API を呼び出す。](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-fleet-call-apis-as-agent)
- スコープ`access_agent`。
- ユーザーをサインインさせ、スコープ `api://<agent-identity-blueprint-client-id>/access_agent`を要求するアップストリーム クライアントです。

### トークンの検証を構成する

トークンの検証は、1 つのエージェントの場合と同じです。 ブループリント クライアント ID と `access_agent` スコープを使用してサイドカーを構成し、各受信トークンを `GET /Validate`で検証します。 詳細については、「 [Auth SDK サイドカーを使用してユーザーを認証する](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-authenticate-users)」を参照してください。 前の記事のフリートの要求ごとの ID オーバーライドと、ローカル サイドカー要求の共有ネットワーク名前空間を保持します。は、単一インスタンスの既定値に置き換えないでください。

フリートを呼び出すことができるユーザーを制限するには、ブループリント プリンシパル [に対するアプリ ロールの割り当てが必要](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-control-user-access-agents) です。 これらのアプリ ロールは、フリート内のすべてのエージェントに適用されます。

### エージェントごとのアクセスを強制する

各エージェントを使用できるユーザーを決定し、その決定をランタイムに格納します。 たとえば、エージェントの所有者が共有するユーザーとグループを記録します。 検証済みの `tid` と `oid` クレームでユーザーを識別します。 ユーザー プリンシパル名または電子メールを安定したキーとして使用しないでください。

### リクエストをエージェントにルーティングする

ランタイムのエージェント ID をルートに配置します。 トークンを検証し、エージェントが存在するかどうかを確認し、エージェントを実行する前にアクセス ポリシーを確認します。 次の例では、ランタイムのエージェントごとのアクセス チェックを実装する `access_policy` オブジェクトを想定しています。

## [Python](#tab/python)
```python
import requests

SIDECAR_URL = "http://localhost:5000"

class AgentNotFound(Exception):
    """Return 404 Not Found to the caller."""

def authorize_agent_request(inbound_auth_header: str, agent_id: str) -> dict:
    response = requests.get(
        f"{SIDECAR_URL}/Validate",
        headers={"Authorization": inbound_auth_header},
        timeout=5,
    )
    if response.status_code in (401, 403):
        raise PermissionError("The sidecar rejected the caller's access token.")
    response.raise_for_status()

    result = response.json()
    claims = result.get("claims", {})
    object_id = claims.get("oid")
    tenant_id = claims.get("tid")
    if (
        result.get("protocol", "").lower() != "bearer"
        or not object_id
        or not tenant_id
    ):
        raise PermissionError("The token isn't a validated user bearer token.")

    scopes = claims.get("scp", "").split()
    if "access_agent" not in scopes:
        raise PermissionError("The token doesn't contain the access_agent scope.")

    if directory.find(agent_id) is None or not access_policy.can_use_agent(
        tenant_id, object_id, agent_id
    ):
        raise AgentNotFound(agent_id)

    return claims

# For a request to POST /agents/{agent_id}/messages:
claims = authorize_agent_request(request.headers.get("Authorization"), agent_id)
```

## [JavaScript](#tab/javascript)
```javascript
const SIDECAR_URL = "http://localhost:5000";

class AgentNotFoundError extends Error {}

async function authorizeAgentRequest(inboundAuthHeader, agentId) {
    const response = await fetch(`${SIDECAR_URL}/Validate`, {
        headers: { Authorization: inboundAuthHeader },
    });
    if (response.status === 401 || response.status === 403) {
        throw new Error("The sidecar rejected the caller's access token.");
    }
    if (!response.ok) {
        throw new Error(`Sidecar validation failed with status ${response.status}.`);
    }

    const { protocol, claims = {} } = await response.json();
    const objectId = claims.oid;
    const tenantId = claims.tid;
    if (protocol?.toLowerCase() !== "bearer" || !objectId || !tenantId) {
        throw new Error("The token isn't a validated user bearer token.");
    }

    const scopes = (claims.scp ?? "").split(" ");
    if (!scopes.includes("access_agent")) {
        throw new Error("The token doesn't contain the access_agent scope.");
    }

    if (!(await directory.find(agentId))
        || !(await accessPolicy.canUseAgent(tenantId, objectId, agentId))) {
        throw new AgentNotFoundError(agentId);
    }

    return claims;
}

// For a request to POST /agents/:agentId/messages:
const claims = await authorizeAgentRequest(req.headers.authorization, req.params.agentId);
```

---

トークンが見つからないか無効な場合に `401 Unauthorized` を返します。 不明なエージェントの場合も、ユーザーが使用できないエージェントの場合も `404 Not Found` を返すことで、呼び出し元はフリート内の他のエージェントを検出できません。 これらのチェックに通った後、要求の処理中に行われるすべてのトークン要求に同じエージェント ID を使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/sidecar-fleet-call-apis-as-agent"} -->
## Auth SDK サイドカーを使用してフリート内のエージェントとして API を呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-fleet-call-apis-as-agent
- Summary: 多くのエージェントをホストする共有ランタイムの Auth SDK サイドカーに対するアプリ専用トークン要求ごとにエージェント ID を選択します。

フリートでは、サイドカーは 1 つのブループリント資格情報で、多くのエージェント向けのアプリ専用トークンを取得します。 エージェント ディレクトリでエージェントの識別情報を検索し、各リクエストの `AgentIdentity` パラメーターに指定します。 それ以外の点では、リクエストは単一のエージェントの場合と同じです。

### Prerequisites

- [Auth SDK サイドカーを使用して、フリートのエージェント ID をプロビジョニング](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-fleet-provision-agent-identities)します。
- 対象 API に対するアプリケーション アクセス許可 ([エージェント ID に付与されているもの](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-application-permissions-agent-identity)、または[ブループリントから継承されたもの](https://learn.microsoft.com/ja-jp/entra/agent-id/set-up-blueprint-agent-fleet#optionally-configure-inheritable-permissions))。

### ランタイム サイドカーを構成する

「[Auth SDK サイドカーの構成](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities)」に記載の説明に従って、ブループリント資格情報を使用してサイドカーを構成します。 `AzureAd:ClientId`をフリートのブループリント クライアント ID に設定します。 単一インスタンスのセットアップとは異なり、フリート ランタイムは `GetAuthorizationHeaderUnauthenticated` を有効にし、各 API のアプリ専用プロファイルを定義する必要があります。

```json
{
  "Sidecar": {
    "AllowOverrides": {
      "GetAuthorizationHeaderUnauthenticated": true
    }
  },
  "DownstreamApis": {
    "custom-api": {
      "BaseUrl": "https://api.contoso.com/",
      "Scopes": [
        "api://<custom-api-client-id>/.default"
      ],
      "RequestAppToken": true
    }
  }
}
```

サイドカーはローカル要求のみを受け入れます。 信頼されたランタイムとそのサイドカーを、Kubernetes ポッドなどの同じネットワーク名前空間に併置します。 Docker Compose の場合は、ランタイム コンテナーで`network_mode: "service:sidecar"`を使用し、`http://sidecar:5000`を呼び出します。`http://localhost:5000`ではありません。 サイドカー ポートを公開しないでください。

オーバーライドを有効にすると、サイドカーに到達できるすべてのプロセスが、フリート内の任意のエージェントのトークンを要求できます。 信頼されたランタイム コードのみがサイドカーに到達する必要があります。 エージェントが信頼されていないコードまたは顧客が指定したコードを実行する場合は、サイドカーのネットワーク名前空間の外部で実行し、エージェント ID を選択するランタイム コードを使用してトークン要求をルーティングします。

### エージェントのトークンを取得する

エージェントの識別情報は、要求またはエージェント出力の値からではなく、必ずランタイム独自のエージェント ID から解決します。

## [Python](#tab/python)
```python
import requests

SIDECAR_URL = "http://localhost:5000"

def authorization_header_for_agent(agent_id: str, api_name: str) -> str:
    registration = directory.find(agent_id)
    if registration is None:
        raise LookupError(f"Agent '{agent_id}' isn't provisioned.")

    response = requests.get(
        f"{SIDECAR_URL}/AuthorizationHeaderUnauthenticated/{api_name}",
        params={"AgentIdentity": registration["agent_identity_id"]},
        timeout=5,
    )
    response.raise_for_status()
    return response.json()["authorizationHeader"]

api_response = requests.get(
    "https://api.contoso.com/data",
    headers={"Authorization": authorization_header_for_agent(agent_id, "custom-api")},
    timeout=10,
)
api_response.raise_for_status()
```

## [JavaScript](#tab/javascript)
```javascript
const SIDECAR_URL = "http://localhost:5000";

async function authorizationHeaderForAgent(agentId, apiName) {
    const registration = await directory.find(agentId);
    if (!registration) {
        throw new Error(`Agent '${agentId}' isn't provisioned.`);
    }

    const params = new URLSearchParams({
        AgentIdentity: registration.agentIdentityId,
    });
    const response = await fetch(
        `${SIDECAR_URL}/AuthorizationHeaderUnauthenticated/${apiName}?${params}`
    );
    if (!response.ok) {
        throw new Error(`Sidecar request failed with status ${response.status}.`);
    }
    const { authorizationHeader } = await response.json();
    return authorizationHeader;
}

const apiResponse = await fetch("https://api.contoso.com/data", {
    headers: { Authorization: await authorizationHeaderForAgent(agentId, "custom-api") },
});
```

---

返された `authorizationHeader` を資格情報として扱い、ログに記録しないでください。

### 特定のリソースを呼び出す

フリートのブループリント クライアント ID とオーバーライド設定を維持しながら、リンクされたリソース記事のスコープとエンドポイントを使用します。 単一インスタンス要求では、 `AgentIdentity`は省略されます。 フリートで、リソースごとに `authorization_header_for_agent` または `authorizationHeaderForAgent` を呼び出して、ディレクトリから選択した ID を指定します。

| Resource | Guidance |
| --- | --- |
| カスタム API | [カスタム API をエージェントとして呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-call-custom-api-as-agent) |
| Azure サービス | [エージェントとしてAzure サービスを呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-call-azure-api-as-agent) |
| Microsoft Graph | [エージェントとしてMicrosoft Graphを呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-call-graph-as-agent) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/sidecar-fleet-call-apis-as-agent-user"} -->
## Auth SDK サイドカーを使用して、フリート内のエージェントのユーザー アカウントとして API を呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-fleet-call-apis-as-agent-user
- Summary: 多くのエージェントをホストする共有ランタイムで、Auth SDK サイドカーへのトークン要求ごとに、エージェント ID とエージェントのユーザー アカウントを選択します。

フリート内の一部のエージェントでは、メールボックスや Teams のメンバーシップなどの Microsoft 365 ワークロードで使用するユーザー オブジェクトが必要です。 これらのエージェントの場合は、エージェント ディレクトリでエージェント ID とそのエージェントのユーザー アカウントの両方を検索し、 `AgentIdentity` パラメーターと `AgentUserId` パラメーターに渡します。

エージェントにエージェントのユーザー アカウントが必要かどうかを判断するには、「[Microsoft 365でエージェントのユーザー アカウントを使用する](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-user-oauth-flow#determine-whether-the-agent-needs-a-user-object)」を参照してください。

### Prerequisites

- 「[Auth SDK サイドカーを使用して、フリート内のエージェントとして API を呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-fleet-call-apis-as-agent)」の手順を完了済み。
- エージェント用に[プロビジョニングされた](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-fleet-provision-agent-identities#provision-an-agent)エージェントのユーザー アカウント。
- 対象 API に対する委任されたアクセス許可 (`Mail.ReadWrite` など) で、[エージェント ID に付与されている](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365)もの、または[ブループリントから継承](https://learn.microsoft.com/ja-jp/entra/agent-id/set-up-blueprint-agent-fleet#optionally-configure-inheritable-permissions)されたもの。
- エージェントのユーザー アカウントが必要とする Microsoft 365 ライセンスとリソース アクセス。 詳細については、[アカウントを構成する](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-call-microsoft-365-as-agent-user#configure-the-account)を参照してください。

### サイドカーを構成する

委任されたMicrosoft Graph プロファイルをランタイム サイドカーに追加します。

```json
{
  "DownstreamApis": {
    "MsGraph": {
      "BaseUrl": "https://graph.microsoft.com/v1.0/",
      "Scopes": [
        "Mail.ReadWrite"
      ]
    }
  }
}
```

`Mail.ReadWrite`を、エージェントが必要とする委任されたアクセス許可に置き換えます。 前の記事の `GetAuthorizationHeaderUnauthenticated` オーバーライドでは、 `AgentUserId` パラメーターについても説明しています。

### エージェントのユーザー アカウントのトークンを取得する

## [Python](#tab/python)
```python
def authorization_header_for_agent_user(agent_id: str, api_name: str) -> str:
    registration = directory.find(agent_id)
    if registration is None or not registration["agent_user_id"]:
        raise LookupError(f"Agent '{agent_id}' doesn't have an agent's user account.")

    response = requests.get(
        f"{SIDECAR_URL}/AuthorizationHeaderUnauthenticated/{api_name}",
        params={
            "AgentIdentity": registration["agent_identity_id"],
            "AgentUserId": registration["agent_user_id"],
        },
        timeout=5,
    )
    response.raise_for_status()
    return response.json()["authorizationHeader"]

graph_response = requests.get(
    "https://graph.microsoft.com/v1.0/me/messages",
    headers={"Authorization": authorization_header_for_agent_user(agent_id, "MsGraph")},
    timeout=10,
)
graph_response.raise_for_status()
```

## [JavaScript](#tab/javascript)
```javascript
async function authorizationHeaderForAgentUser(agentId, apiName) {
    const registration = await directory.find(agentId);
    if (!registration?.agentUserId) {
        throw new Error(`Agent '${agentId}' doesn't have an agent's user account.`);
    }

    const params = new URLSearchParams({
        AgentIdentity: registration.agentIdentityId,
        AgentUserId: registration.agentUserId,
    });
    const response = await fetch(
        `${SIDECAR_URL}/AuthorizationHeaderUnauthenticated/${apiName}?${params}`
    );
    if (!response.ok) {
        throw new Error(`Sidecar request failed with status ${response.status}.`);
    }
    const { authorizationHeader } = await response.json();
    return authorizationHeader;
}

const graphResponse = await fetch("https://graph.microsoft.com/v1.0/me/messages", {
    headers: { Authorization: await authorizationHeaderForAgentUser(agentId, "MsGraph") },
});
```

---

トークンはエージェントのユーザー アカウントを表すので、 `/me` はそのアカウントのデータを返します。 各エージェントは、そのアカウントに付与されたメールボックス、ファイル、およびチームにのみアクセスできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/sidecar-fleet-call-apis-as-user"} -->
## Auth SDK サイドカーを使用してフリート内のユーザーとして API を呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-fleet-call-apis-as-user
- Summary: ルーティング されたエージェントの ID と共に On-Behalf-Of フローを使用して、共有ランタイムの Auth SDK サイドカーを介してサインインしているユーザーの API を呼び出します。

ランタイムがユーザーの要求をエージェントにルーティングした後、エージェントは On-Behalf-Of (OBO) フローを使用してそのユーザーの API を呼び出すことができます。 ユーザーのトークンをサイドカーに転送し、ルーティング されたエージェントの ID を `AgentIdentity` パラメーターに渡します。 ダウンストリーム トークンは、サインインしているユーザーとそのエージェントの両方を表します。

### Prerequisites

- 「[Auth SDK サイドカーを使用して、フリート内のエージェントにユーザーを認証し、要求をルーティングする](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-fleet-authenticate-users)」手順を完了します。
- ターゲット API の委任されたアクセス許可。[エージェントの ID に付与された](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365)、または [ブループリントから継承された](https://learn.microsoft.com/ja-jp/entra/agent-id/set-up-blueprint-agent-fleet#optionally-configure-inheritable-permissions)。

### サイドカーを構成する

各 API の委任されたプロファイルをランタイム サイドカーに追加します。

```json
{
  "Sidecar": {
    "AllowOverrides": {
      "GetAuthorizationHeader": true
    }
  },
  "DownstreamApis": {
    "custom-api-user": {
      "BaseUrl": "https://api.contoso.com/",
      "Scopes": [
        "api://<custom-api-client-id>/<delegated-scope>"
      ]
    }
  }
}
```

単一インスタンスのセットアップに従ってオーバーライドを以前に無効にした場合でも、 `GetAuthorizationHeader` を明示的に有効にします。 それ以外の場合、サイドカーは `AgentIdentity`を無視します。 信頼されたランタイム コードのみが ID オーバーライドを選択して送信する必要があります。

### サインインしているユーザーのトークンを取得する

要求をルーティングし、ユーザーがエージェントにアクセスできることを確認したら、サイドカーを呼び出します。

## [Python](#tab/python)
```python
def authorization_header_for_user(
    inbound_auth_header: str, agent_id: str, api_name: str
) -> str:
    registration = directory.find(agent_id)

    response = requests.get(
        f"{SIDECAR_URL}/AuthorizationHeader/{api_name}",
        params={"AgentIdentity": registration["agent_identity_id"]},
        headers={"Authorization": inbound_auth_header},
        timeout=5,
    )
    if response.status_code in (401, 403):
        raise PermissionError("The sidecar rejected the user token or OBO request.")
    response.raise_for_status()
    return response.json()["authorizationHeader"]

inbound_auth_header = request.headers.get("Authorization")
authorize_agent_request(inbound_auth_header, agent_id)

api_response = requests.get(
    "https://api.contoso.com/user-data",
    headers={
        "Authorization": authorization_header_for_user(
            inbound_auth_header, agent_id, "custom-api-user"
        )
    },
    timeout=10,
)
api_response.raise_for_status()
```

## [JavaScript](#tab/javascript)
```javascript
async function authorizationHeaderForUser(inboundAuthHeader, agentId, apiName) {
    const registration = await directory.find(agentId);

    const params = new URLSearchParams({
        AgentIdentity: registration.agentIdentityId,
    });
    const response = await fetch(
        `${SIDECAR_URL}/AuthorizationHeader/${apiName}?${params}`,
        { headers: { Authorization: inboundAuthHeader } }
    );
    if (response.status === 401 || response.status === 403) {
        throw new Error("The sidecar rejected the user token or OBO request.");
    }
    if (!response.ok) {
        throw new Error(`Sidecar request failed with status ${response.status}.`);
    }
    const { authorizationHeader } = await response.json();
    return authorizationHeader;
}

const inboundAuthHeader = req.headers.authorization;
await authorizeAgentRequest(inboundAuthHeader, req.params.agentId);

const apiResponse = await fetch("https://api.contoso.com/user-data", {
    headers: {
        Authorization: await authorizationHeaderForUser(
            inboundAuthHeader, req.params.agentId, "custom-api-user"
        ),
    },
});
```

---

アクセス チェックに合格したエージェント ID を常に使用します。 ランタイムが別のエージェントの ID を使用した場合、ダウンストリーム API では、ユーザーの代理として誤ったエージェントが動作しているように見えます。 ダウンストリーム API に受信トークンを直接送信せず、どちらの承認ヘッダーもログに記録しないでください。

### 特定のリソースを呼び出す

フリートのブループリント クライアント ID とオーバーライド設定を維持しながら、リンクされたリソース記事のスコープとエンドポイントを使用します。 単一インスタンス要求では、 `AgentIdentity`は省略されます。 フリート リソース要求ごとに、 `authorization_header_for_user` または `authorizationHeaderForUser` を呼び出して、ルーティング されたエージェント ID と受信ユーザー トークンを指定します。

| Resource | Guidance |
| --- | --- |
| カスタム API | [カスタム API をユーザーとして呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-call-custom-api-as-user) |
| Azure サービス | [Azure サービスをユーザーとして呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-call-azure-api-as-user) |
| Microsoft Graph | [ユーザーとしてMicrosoft Graphを呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-call-graph-as-user) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/sidecar-local-development"} -->
## Microsoft Entra ID Auth SDK サイドカーをローカルで実行する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-local-development
- Summary: ホストされている環境にデプロイする前に、Auth SDK サイドカーとサンプル エージェントをローカルで実行します。

公式のサイドカー サンプルを使用して、Microsoft Entra の資格情報をエージェント プロセスに配置することなく、エージェント ID 認証をテストします。 サンプルには、エージェント、Auth SDK サイドカー、保護された天気 API が含まれます。

### 前提条件

- Docker Desktop または別の Docker Compose 環境。
- Microsoft Entra のテナント。
- テナントの有効化、管理者の承認、記録されたクライアント ID とオブジェクト ID を含む、[エージェントの ID の作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent)の完了。
- ブループリントの開発資格情報。

クライアント シークレットは、ローカル テストにのみ使用します。 ホスト型デプロイにはマネージド ID フェデレーションを使用してください。

### サンプルを入手する

[Microsoft Entra エージェント ID サンプル](https://github.com/microsoft/entra-agentid-samples) リポジトリを複製し、`sidecar/dev` ディレクトリを開きます。

[cloud-agent サイドカー構成](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities)でサンプルのコンテナー レイアウトを使用します。 セットアップ中に記録されたクライアント ID とブループリント資格情報を設定し、ID オーバーライドを無効のままにします。 `AgentIdentity`または`AgentUserId`オーバーライドでサンプル フローを使用しないでください。 環境ファイルまたはクライアント シークレットをコミットしないでください。

### サンプルを開始する

[`sidecar/dev`サンプルの手順](https://github.com/microsoft/entra-agentid-samples/tree/dev/sidecar/dev)に従って、コンテナーを起動します。

エージェントは、共有ネットワーク名前空間内の `localhost` を介してサイドカーを呼び出す必要があります。 `sidecar`を使用し、 DNS 名を介して通信する個別のコンテナーは使用しないでください。 サイドカー ポートを公開しないでください。

テストする前に、[正常性チェック](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities#verify-the-sidecar)を使用してサイドカーを確認します。 これは、サイドカーがリクエストを受け入れていることを確認するものであり、資格情報、同意、または API アクセスが正しく構成されていることを確認するものではありません。

### トークン フローを理解する

アプリのみの呼び出しの場合、サイドカーは構成済みのエージェント ID と API プロファイルを使用して、ダウンストリーム リソースのトークンを取得します。 委任された呼び出しの場合、エージェントはサインインしているユーザーのアクセス トークンをサイドカーに送信し、OAuth on-behalf-of フローを使用してダウンストリーム トークンと交換します。 エージェントは、認可ヘッダーを要求することも、サイドカーにダウンストリーム API 呼び出しをプロキシさせることもできます。

### API アクセスのテスト

これらの操作を個別にテストします:

- **アプリのみ:** エージェントは、`AuthorizationHeaderUnauthenticated` クエリ パラメーターを指定せずに、名前付き API に対して `AgentIdentity` を呼び出します。
- **ユーザー委任:** サンプル クライアントはユーザーをサインインさせ、アクセス トークンをエージェントに渡します。 エージェントは、それを OBO のために認証済みサイドカー エンドポイントに転送します。
- **トークンの検証:** 保護された API は、アクセス トークンの署名、発行者、対象者、有効期限、およびエージェント ID クレームを検証します。

アプリ専用トークンにアプリケーションのアクセス許可があり、委任されたトークンに想定されるユーザーとスコープの要求が含まれていることを確認します。

### ホストされている環境に移動する

デプロイ前:

- 開発シークレットをマネージド ID のフェデレーテッド資格情報に置き換えます。
- 共有ネットワーク名前空間のループバックでサイドカー トラフィックを保持します。
- 運用環境のリダイレクト URI と API の対象ユーザーを構成します。
- 開発専用ポートとサンプル資格情報を削除します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/sign-in-audit-logs-agents"} -->
## Microsoft Entra エージェント ID ログ

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-audit-logs-agents
- Summary: エージェント ID に関連付けられている監査アクティビティとサインイン アクティビティが Microsoft Entra ID にどのように記録されるかについて説明します。

AI エージェントの使用状況、機能、スコープが拡大するにつれて、エージェント ID に関連付けられているアクティビティが Microsoft Entra ID にどのように記録されるかを理解することが重要です。 IT 管理者は、監査ログとサインイン ログで使用できる情報と、その情報を使用してエージェントアクティビティを監視する方法を知る必要があります。 監査ログとサインイン ログは、次の種類のシナリオを調査する必要がある場合に役立ちます。

- エージェントまたはエージェント関連トラフィックのログインログ
- エージェント ID またはエージェントのユーザー アカウントがテナント内の操作のイニシエーターまたは実行者である場合の監査ログ

この記事では、エージェント ID アクティビティを Microsoft Entra ID に記録する方法と、Microsoft Entra 管理センターと Microsoft Graph を使用してこれらのログにアクセスする方法について説明します。

### 監査ログ

エージェント アクティビティは、アクティビティの発生元のベース ID の種類でログに記録されます。 現在、監査ログに表示されるエージェント ID の種類は 3 つあり、それぞれが Microsoft Entra ID の既存の ID の種類に関連付けられます。

- **エージェント ID ブループリント**のアクティビティは、*アプリケーション イベント* (たとえば、「アプリケーションの追加」または「アプリケーションの削除」) として表示されます。
- **エージェント ID** のアクティビティは、*サービス プリンシパル イベント*（たとえば、"サービス プリンシパルの追加" や "サービス プリンシパルの更新"）として表示されます。
- **エージェントのユーザー アカウント** アクティビティは、*ユーザー イベント* (「ユーザーの追加」など) として表示されます。

監査イベントにエージェント ID が関係するかどうかを識別するには、`agentType`、`initiatedBy`、および`performedBy`フィールドの`targetResources` プロパティを確認します。 エージェント ID とエージェントのユーザー アカウントは、 `initiatedBy` イベントと `performedBy` イベントの両方で表すことができます。 `notAgentic`以外の値は、エージェントの関与を示します。

#### agentType

`agentType`値は、エージェント ID アクションをさらに明確にしています。 `agentType` プロパティは、監査イベントに関連する ID がエージェント ID、エージェント ID ブループリント、またはエージェントのユーザー アカウントであるかどうかを示します。

`agentType` プロパティは、次のリソースに表示されます。

- `auditAppIdentity`
- `auditUserIdentity`
- `targetResource`
- `auditActivityPerformer`

| 先頭値 | 説明 |
| --- | --- |
| `notAgentic` | アイデンティティはエージェントではありません。 これは、標準のアプリ、ユーザー、またはサービス プリンシパルです。 |
| `agenticApp` | エージェント ID ブループリント。エージェントのテンプレートまたは定義です。 アプリの登録に似ています。 |
| `agenticAppInstance` | エージェント ID。エージェントの特定の実行中のインスタンスです。 サービス プリンシパルに似ています。 |
| `agentIdentityBlueprintPrincipal` | ブループリント プリンシパル自体。これは、ブループリントを表すサービス プリンシパルです。 |
| `agentIDuser` | エージェントのユーザー アカウント。 この ID により、エージェントはユーザーが委任されたアクセス許可を持つユーザーとして機能できます。 |
| `unknownFutureValue` | 進化可能な列挙センチネル値。 使用しないでください。 |

次の表は、これらのエージェントのアクティビティと値がどのようにマップされ、監査ログに表示されるかをまとめたものです。

| エージェント アクション | 監査活動 | エージェントタイプの値 |
| --- | --- | --- |
| エージェント ID ブループリントを作成する | アプリケーションを追加する | `agenticApp` |
| エージェント ID を作成する | サービス プリンシパルの追加 | `agenticAppInstance` |
| エージェントのユーザー アカウントを作成する | ユーザーの追加 | `agentIDuser` |
| エージェント ID ブループリントを更新する | アプリケーションを更新する | `agenticApp` |
| エージェント ID を更新する | サービス プリンシパルの更新 | `agenticAppInstance` |
| エージェント ID ブループリントを削除する | アプリケーションを削除する | `agenticApp` |
| エージェント ID を削除する | サービス プリンシパルを削除する | `agenticAppInstance` |

ヒント

Microsoft Graph応答で `agentIdentityBlueprintPrincipal` 値と `agentIDuser` 値を受信するには、`Prefer: include-unknown-enum-members` 要求ヘッダーを含めます。 これらの値は、 [進化可能な列挙体](https://learn.microsoft.com/ja-jp/graph/best-practices-concept#handling-future-members-in-evolvable-enumerations)の一部です。

#### blueprintId

`blueprintId` プロパティは、エージェントに関連付けられている [agentIdentityBlueprint](https://learn.microsoft.com/ja-jp/graph/api/resources/agentidentityblueprint?view=graph-rest-beta&preserve-view=true) のオブジェクト ID です。 このプロパティを使用して、エージェント ID (インスタンス) をブループリント (テンプレート) に関連付けます。 このプロパティは、 `auditAppIdentity`、 [targetResource](https://learn.microsoft.com/ja-jp/graph/api/resources/targetresource?view=graph-rest-beta&preserve-view=true)、および `auditActivityPerformer`に表示されます。

`blueprintId`とエージェント ID の関係は、アプリの登録とそのサービス プリンシパルの関係に似ています。 複数のエージェント ID で同じブループリントを共有できます。

#### 監査ログ スキーマの変更点

監査ログ スキーマに対する次の変更により、エージェント ID の追跡が有効になります。

- `initiatedBy.app` プロパティでは、既存の`auditAppIdentity`、`agentType`、`blueprintId`、および`appId`プロパティと共に`displayName`と`servicePrincipalId`を含む、`servicePrincipalName` リソースの種類が使用されるようになりました。
- [targetResource](https://learn.microsoft.com/ja-jp/graph/api/resources/targetresource?view=graph-rest-beta&preserve-view=true) リソースの種類に、`agentType`プロパティと`blueprintId`プロパティが含まれるようになりました。
- [auditUserIdentity](https://learn.microsoft.com/ja-jp/graph/api/resources/audituseridentity?view=graph-rest-beta&preserve-view=true) リソースの種類に、`agentType` プロパティが含まれるようになりました。
- 新しい `auditActivityPerformer` リソースの種類は、監査イベントのアクターの `agentType`、 `appId`、および `blueprintId` を提供します。

### サインイン ログ

`agentSignIn`サインイン イベントの種類には、エージェントがアプリであるかアプリのインスタンスであるかなど、エージェントに関するプロパティが含まれます。 エージェントはユーザー委任アクセス許可またはアプリ専用のアクセス許可でサインインできるため、4 つのサインイン ログの種類ごとにサインインが表示される場合があります。

`agentSignIn` サインイン イベントの種類は、Microsoft Entra 管理センターと Microsoft Graph APIで使用できます。

## [Microsoft Entra 管理センター](#tab/microsoft-entra-admin-center)
1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[レポート閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#reports-reader)としてサインインします。
2. **Entra ID**&gt;に移動し、**モニタリングとヘルス**&gt;の**サインイン ログ**を参照します。
3. エージェントのサインインを表示するには、次のフィルター オプションを使用します。
    - **エージェントの種類**: **[エージェント ID ユーザー]**、**[エージェント ID]**、**[エージェント ID ブループリント]** または **[エージェント型ではない]** から選ぶ
    - **[エージェントである]**: **[いいえ]** または **[はい]** から選ぶ

## [Microsoft Graph](#tab/microsoft-graph)
Microsoft Entra エージェント ID ログは、 `/beta` エンドポイントで Microsoft Graph を使用して表示および管理できます。

開始するには、Graph Explorer を使用してサインイン ログのクエリを実行します。

1. [グラフ エクスプローラー](https://developer.microsoft.com/graph/graph-explorer)にサインインします
2. ドロップダウンから HTTP メソッドとして **GET** を選択します。
3. API バージョンを **[ベータ]** に設定します。

#### エージェント ID サインイン イベントを取得する

この要求は、エージェントの種類が `AgentIdentity` であるサービス プリンシパル サインイン イベントに限定されます。 エージェント関連のサインインの種類がすべて取得されるわけではありません。 Microsoft Graph APIでは、サインイン カテゴリ用の個別のイベントの種類のフィルターが文書化されているため、調査する必要があるサインイン フローに一致するフィルターを使用します。 たとえば、サービス プリンシパル カテゴリに対して次の要求を使用します。

```http
GET https://graph.microsoft.com/beta/auditLogs/signIns?$filter=signInEventTypes/any(t: t eq 'servicePrincipal') and agent/agentType eq 'AgentIdentity'
```

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/sign-in-process"} -->
## Microsoft Entra エージェント IDのサインイン手順

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-process
- Summary: 同意ページ、信頼条件、職場アカウントを使用して AI エージェントに安全にアクセスするためのエージェントのアクセス許可を管理する方法など、Microsoft Entra エージェント IDサインイン プロセスについて説明します。

Microsoft Entra エージェント IDを使用する AI エージェントにサインインすると、同意ページにエージェントが要求するアクセス許可が説明されます。 承認する前に、発行元と要求されたアクセス権を確認します。

この記事では、その要求を評価し、承認するかどうかを決定し、エージェントが疑わしいと思われる場合にサポートを受ける方法について説明します。 次の図は、同意ページの例を示しています。

[Image: AI エージェントにサインインするためのサンプル同意ページのスクリーンショット。]

### エージェントにログイン

AI エージェントは、自分またはチームのタスクを実行できるソフトウェアです。 情報を要約したり、問題を監視したり、アラートを送信したり、レビューできる下書きを準備したりする場合があります。 選択または入力を待機する通常のアプリとは異なり、エージェントは承認した制限内で独自に操作できます。

サインインするには、AI エージェントは、エージェント ID を作成して、製品またはサービスをMicrosoftに登録する必要があります。 各 AI エージェントには、一意のエージェント ID があります。

エージェント ID を使用すると、AI エージェントは次のことができます。

- アカウントにサインインして、あなたを識別します。
- 許可するデータとアクションへのアクセスを要求します。

### 同意ページ

エージェントは、組織のデータにアクセスするにはアクセス許可が必要です。 組織のポリシーや過去の承認状況によっては、次のような要求が表示される場合があります:

- **このエージェントを組織に追加します。** これにより、組織でエージェントを使用できるようになります。 エージェントが既に追加されている場合は、もう一度追加する必要はありません。
- **エージェントにデータへのアクセスを許可します。** この要求には、プロファイルや電子メールの読み取りなど、エージェントが必要とする情報またはアクションが一覧表示されます。 要求を許可または拒否できます。 組織で管理者の承認が必要な場合があります。

このページでは、アクセス権を持つアカウントとデータを AI エージェントがどのように使用するかを制御できます。

### エージェントを信頼する

同意ページには、サインインするエージェントの信頼性を評価するのに役立つ情報が含まれています。

- エージェント、製品、またはサービスの名前
- エージェントがMicrosoftパブリッシャーの検証プロセスを完了したかどうか
- エージェントを発行した組織
- エージェントがMicrosoftによってビルドされるかどうか

同意ページの詳細については、[アプリケーションの同意プロセス](https://learn.microsoft.com/ja-jp/entra/identity-platform/application-consent-experience)を参照してください。

**このエージェントに意図的にサインインしなかった場合は、常にアクセスを拒否してください。 慣れていないアプリやエージェントにサインインしないでください。**

### 組織にエージェントを追加する

AI エージェントは、メンバーが承認しない限り、組織に参加できません。 組織にエージェントを追加すると、エージェントは、自分と他の従業員またはメンバーが使用できるようになります。 エージェントは、他のメンバーにサインインし、データと情報へのアクセスを要求できます。

エージェントは、専用のエージェント アカウントを使用して、メールボックスなどのユーザー アカウントを必要とするリソースにアクセスすることもできます。 エージェントを追加しても、アカウントを作成したりリソースにアクセスしたりするための無制限のアクセス許可は付与されません。 アカウントの作成とリソースアクセスは、管理者によって承認されたアクセス許可とポリシーの対象となります。 詳細については、「 [エージェントのユーザー アカウント」](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-users)を参照してください。

**組織にエージェントを追加すべきかどうか不明な場合は、一旦立ち止まって、管理者に連絡してください。**

### エージェントによるデータへのアクセスを許可する

エージェントがデータにアクセスすることを承認するということは、次のことを意味します。

- エージェントは、毎回再度要求することなく、一覧表示されているアクセス許可を使用できます。
- エージェントはバックグラウンドで実行して、自分または組織が構成したタスクを実行できます。

エージェントに無制限のアクセス権は付与されません。 表示された特定の項目のみが取得され、ユーザーまたは管理者が後で追加のアクセス許可を付与しない限り、外部に移動することはできません。

**不明な場合は、一時停止し、エージェントに付与するアクセス許可が安全かどうかを管理者に問い合わせてください**。

### エージェントまたはそのアクセス許可を無効にする

ユーザー (または管理者) は、エージェントまたはそのアクセス許可を削除または無効にすることができます。 詳細については、「 [エンド ユーザー エクスペリエンスでのエージェントの管理」を](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-identities-end-user)参照してください。 グローバル削除の場合、管理者は Microsoft Graph API または PowerShell Microsoft Entra使用してエージェント ID を削除できます。

### 疑わしいエージェントを報告する基準

次の場合にエージェントを報告します。

- 発行元名が間違っているか疑わしいと思われる。
- 説明されているタスクには、アクセス許可が広すぎるように見えます。
- 予期せずメッセージが表示されましたが、最近の変更ではその原因が説明されていません。
- エージェントはデータを誤用しているように見えます。

同意画面の **レポートはこちら** のリンクを使用するか、セキュリティ デスクに通知してください。

### ヘルプが必要ですか?

不明な場合は、承認しないでください。 スクリーンショットをキャプチャし、エージェント名をメモし、ヘルプデスクまたはセキュリティ チームに問い合わせてください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/understand-agent-sso-provisioning-authorization"} -->
## エージェントの SSO、プロビジョニング、認可を理解する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/understand-agent-sso-provisioning-authorization
- Summary: エージェントによる SSO、プロビジョニング、ID-JAG が、サードパーティ製アプリケーションへの ID 認証とアクセスをどのようにサポートしているかを理解します。

AI エージェントは、サードパーティのアプリケーションやサービスにアクセスする必要がますます高まっています。 アプリケーションでは、エージェントの認証、エージェント ID の表現、アクセス許可のプロビジョニング、アクセスの承認にさまざまな方法が使用されます。

Microsoft Entra エージェント IDは、組織がAI エージェントのIDを管理、統制、保護するのに役立ちます。 **Identity Assertion JWT Authorization Grant (ID-JAG)** は、アプリケーション間での委任された認可を可能にします。 現在、アプリケーションがエージェント ID とアクセスをサポートする方法と、今後サポートする予定の内容を理解したいと考えています。

これらの機能をよくご存じの場合は、[Identity Assertion JWT Authorization Grant (ID-JAG) | パートナーおよび顧客向け](https://forms.cloud.microsoft/r/HWqN80MaeS)フォームに直接アクセスしてください。

### エージェントのアイデンティティとアクセスのしくみ

| 能力 | それが何をするか |
| --- | --- |
| **Microsoft Entra エージェント ID** | Microsoft Entraでエージェントの ID を管理します。 |
| **エージェントの SSO と認証** | アプリケーションに対してエージェントを認証します。 |
| **エージェントのプロビジョニング** | 必要に応じて、アプリケーションでエージェントの ID とアクセス許可を作成および管理します。 |
| **ID-JAG** | エージェントがアプリケーションへの委任されたアクセスを取得できるようにします。 |

### Microsoft Entra エージェント ID

Microsoft Entra エージェント IDは、AI エージェントの ID、セキュリティ、ガバナンスの機能を提供します。 Microsoft Entraでエージェント ID を作成しても、アプリケーションに対応する ID は自動的に作成されません。

詳細については、[Microsoft Entra エージェント IDドキュメントを参照してください](https://learn.microsoft.com/ja-jp/entra/agent-id/)。

### エージェントの SSO と認証

認証により、アプリケーションまたは API にアクセスするエージェントの ID が確立されます。 サポートする認証方法は、アプリケーションの ID アーキテクチャによって異なります。

### エージェントのプロビジョニング

一部のアプリケーションでは、アクセスを許可する前に、エージェントがシステムに ID を持っている必要があります。 これらのアプリケーションでは、プロビジョニングによってエージェントの ID とアクセス許可が作成および管理されます。

プロビジョニングでは、SCIM、アプリケーション固有の API、またはその他のメカニズムを使用できます。

Important

ここでのプロビジョニングとは、Microsoft Entra エージェント IDでエージェント ID を作成することではなく、アプリケーションでエージェントがどのように表され、管理されるかを指します。

### ID-JAG

ID-JAG は、ご利用のアプリケーションに対して委任された権限を提供します。 ターゲット アプリケーションの承認サーバーは、許可を検証し、その承認ポリシーを適用し、適切なスコープのアクセス トークンを発行します。

### アプリケーションでサポートされている内容を教えてください

**AI エージェント向け Microsoft Entra 統合の今後の方向性づくりにご協力ください。** 現在、アプリケーションでエージェント ID とアクセスをサポートする方法と、今後サポートする予定の内容をお聞かせください。

[Identity Assertion JWT Authorization Grant (ID-JAG) | パートナーおよび顧客の関心](https://forms.cloud.microsoft/r/HWqN80MaeS) フォームに必要事項を記入し、ご利用のアプリケーションに関する以下の情報を共有してください:

- エージェント認証と SSO 機能
- プロビジョニングアプローチ
- ID-JAG の準備と計画

プロビジョニングと ID-JAG については、それぞれ異なる目的を持つため、別々に質問します。 プロビジョニングでは、必要に応じて、ご利用のアプリケーション内でエージェントの ID とアクセス許可が作成され、管理されます。 ID-JAGは、アプリケーションへの委任された認可を有効にします。 アプリケーションは、他方の機能性をサポートすることなく、いずれかの機能性をサポートできます。

Note

この情報を共有した場合でも、ID-JAG を支援する義務が生じるわけではなく、また、Microsoft がお客様の実装を検証したことを意味するものでもありません。 入力はMicrosoftがパートナーの準備状況を理解し、将来の統合およびテスト計画に反映するのに役立ちます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/what-are-agent-identities"} -->
## エージェント ID とは - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/what-are-agent-identities
- Summary: エージェント ID、エンタープライズ環境での AI エージェントのセキュリティで保護された認証と承認を可能にする特殊な ID コンストラクトについて説明します。

エージェント ID は、AI エージェントに固有の ID と認証機能を提供するMicrosoft Entra ID内の ID アカウントです。 組織が自律 AI システムをデプロイするにつれて、人間のユーザーとアプリケーション向けに設計された ID モデルが不十分であることが証明されます。 エージェント ID は、エンタープライズ規模で動作する AI エージェントの固有の要件に特化して構築された特殊な ID コンストラクトを提供することで、このギャップに対処します。

### エージェントとは

エージェントは、その最も基本的な形式で、その環境/コンテキストを理解し、意思決定を行い、利用可能なツールを使用して自律的にそれらに対処することによって目標を達成しようとするアプリケーションです。 エージェントは、適切な目標または目標を提供された場合、人間の介入の有無にかかわらず行動できます。

エージェントの主なコンポーネントは次のとおりです。

- **モデル**: モデル ベースのエージェントは、エージェントの処理における一元的な意思決定機関として機能する言語モデルを備えています。 モデルは、特定のエージェント アーキテクチャのニーズに基づいて汎用、マルチモーダル、または微調整できます。
- **オーケストレーションレイヤー**: エージェントが情報を取り込み、内部推論を実行し、その推論を使用して次のアクションを通知する循環的なプロセス。 このループは、エージェントが目標または停止ポイントに達するまで続行されます。 複雑さは、単純な決定ルールからチェーンされたロジックまでさまざまです。
- **メモリ**: エージェントにメモリを搭載することで、エージェントはより動的で最新の情報を得ることができ、正確かつ適切な応答が可能になります。 このメモリを使用すると、開発者は、データ変換、モデルの再トレーニング、または微調整を必要とせずに、元の形式でより多くのデータをエージェントに提供できます。 静的な一般的な大規模言語モデル (LLM) とは異なり、最初にトレーニングされた知識のみが保持されます。
- **ツール**: ツールを使用すると、エージェントは自分の環境と対話し、機能を拡張できます。 ツールには、Web 検索、データベース アクセス、API、ファイル システム、または他のソフトウェアとの統合を含めることができます。 各ツールでは、セキュリティ、アクセス許可、およびエラー処理について慎重に検討する必要があります。 ツールを使用することで、エージェントは複雑なタスクを実行したり、情報にアクセスしたり、外部システムを制御したりできるため、より効果的で適応性が高くなります。

エージェント ワークフローの全体または一部は、人間のユーザーとは無関係に、自律的に計画および駆動されます。 エージェント ワークフローには、ユーザーが直接開始するものから自律的に動作するものまで、さまざまな種類があります。 これらのワークフローで使用されるサブコンポーネント、スキル、ツール、または API は、それ自体がエージェントである場合とそうでない場合があります。

### エージェント ID が存在する理由

自律型エンタープライズ システムとしての AI エージェントの登場により、既存の ID モデルでは適切に対処できないセキュリティと運用上の課題が生まれます。 エージェント ID は、次のような AI エージェントによってもたらされる特定のセキュリティの課題に対処するのに役立ちます。

- AI エージェントによって実行される操作と、従業員、顧客、またはワークロード ID によって実行される操作を区別する必要性。
- AI エージェントが複数のシステムにわたって適切なサイズのアクセスを取得できるようにします。
- AIエージェントが最も重要なセキュリティ役割やシステムにアクセスするのを防ぐこと。
- ID 管理を、迅速に作成および破棄される可能性のある多数の AI エージェントにスケーリングします。

### エージェント ID とアプリケーション ID

通常、Microsoft Entra IDのサービス プリンシパルとして表されるアプリケーション ID は、組織によって構築および管理されるサービス用に設計されました。 これらの ID は、長期的な安定性、既知の所有権、およびマネージド ライフサイクルの期待を伝達します。

エージェントは、多くの場合、自動化、Copilot Studioなどのツールのユーザー アクション、または API オーケストレーションによって動的に作成されます。 エージェントは、特定のタスク中に数分存在する場合もあれば、自動化されたワークフローの一部として 1 日に何千回も作成および破棄される場合があります。 既存のアプリケーション ID を使用してこのレベルのダイナミズムを管理すると、運用の複雑さとセキュリティの課題が生まれます。

エージェント ID は、適切なセキュリティ制御を提供しながら、この動的な性質を受け入れます。 組織は、エージェント ID を一括で作成し、すべてのエージェントに一貫性のあるポリシーを適用し、孤立した資格情報やアクセス許可の割り当てを残さずにエージェントを廃止できます。 ID モデルは、永続性ではなく、スケールとエフェメラリティのために設計されています。

### エージェント ID と人間のユーザー ID

人間のユーザー ID は、パスワード、多要素認証、パスキーなど、人間が毎日使用する認証メカニズムに関連付けられています。 人間のユーザーには、メールボックス、チーム、組織階層などのデータが関連付けられています。

エージェント ID は、人間ではなくソフトウェア システムを表します。 ユーザー認証メカニズムは使用しません。 ただし、特定のシナリオでは、エージェントが人間のユーザーであるかのように見えるようにし、動作させる必要があります。 これらのシナリオでは、エージェント ID をエージェントのユーザー アカウント (ペアのエージェント ID と 1 対 1 の関係を維持する特殊なMicrosoft Entraユーザー アカウント) とペアにすることができます。 この区別により、組織は、システムの互換性のために必要な場合にエージェントにユーザー ID を提供できる一方で、AI 主導の運用に対する明確な分離と適切なセキュリティ ポリシーを維持することができます。

### エージェントIDが可能にすることは何か

エージェント ID は、いくつかの主要な機能を有効にすることで、セキュリティで保護されたスケーラブルな AI エージェントのデプロイの基盤を提供します。 他のアカウントと同様に、エージェント ID は、主に組織内のアプリ、Web サービス、およびその他のシステムにアクセスするための手段です。 AI エージェントは、エージェント ID を使用して次のことができます。

- **Web サービスにアクセスする**。 エージェントは、Microsoft Entraからアクセス トークンを要求し、それらのトークンを使用して Web サービスにアクセスできます。 サービスには、Microsoft Graph、組織で構築されたサービス、サード パーティベンダーから購入したサービスなどのMicrosoft サービスを含めることができます。
- **自律アクセス**。 エージェントは、エージェント ID に直接与えられたアクセス権を使用して自律的に動作できます。 アクセス権には、Microsoft Graphアクセス許可、AZURE RBAC ロール、Microsoft Entra ディレクトリ ロール、Microsoft Entra アプリ ロールなどが含まれます。
- **委任されたアクセス**。 エージェントは、ユーザーに与えられたアクセス権を使用して、人間のユーザーに代わって行動できます。 ユーザーは、エージェント ID に委任される権限を制御できます。
- **受信メッセージを認証する**: エージェントは、他のクライアント、ユーザー、エージェントからの要求を受け付けることができます。 これらの要求は、Microsoft Entra IDによって発行されたアクセス トークンを使用してセキュリティで保護できます。これにより、エージェントは呼び出し元を確実に識別し、承認の決定を行うことができます。

### エージェント ID の実際の使用

いくつかのMicrosoft製品では、AI エージェントの認証にエージェント ID が既に使用されています。 2 つの例を次に示します。

- [**Microsoft Entra 条件付きアクセス最適化エージェント**](https://learn.microsoft.com/ja-jp/entra/security-copilot/conditional-access-agent-optimization): テナントでこのエージェントが有効化されると、エージェント ID が割り当てられます。 その後、Microsoft Entra条件付きアクセス最適化エージェントは、そのエージェント ID を使用してMicrosoft Entra システムに対してクエリを実行し、テナントの構成を検査します。 エージェントによって行われたすべてのクエリは、AI エージェントによって実行されたものとして記録されます。 エージェントのアクティビティは、エージェント ID に適用されるすべてのセキュリティ ポリシーの対象となります。 エージェントの ID は、**Agent ID** タブのMicrosoft Entra 管理センターで確認できます。
- [**Copilot Studioに組み込まれているエージェント**](https://learn.microsoft.com/ja-jp/copilot/security/agents-overview): Copilot Studioを使用する組織では、ユーザーはCopilot Studioのローコード ツールを使用して AI エージェントをすばやく作成できます。 AI エージェントが作成されるたびに、エージェントは Microsoft Entra テナント内のエージェント ID を取得します。 エージェントを作成したユーザーは、そのスポンサーとして記録されます。 エージェントは、エージェント ID を使用してユーザーにチャット メッセージを送受信し、SharePointや Dataverse などのさまざまなシステムに接続できます。 これらのエージェントによって実行されるすべての認証は、AI エージェントとしてMicrosoft Entra IDにログインし、Microsoft Entra 管理センターを介して表示できます。

### 始め方

Microsoft Entra エージェント IDは、エージェント ID とエージェント ID ブループリントを作成および管理するためのプラットフォームを提供する、Microsoft Entra内の製品です。 エージェント ID は、すべてのMicrosoft Entraユーザーが使用できます。

[Microsoft Agent 365](https://learn.microsoft.com/ja-jp/microsoft-agent-365/overview) を使用すると、エージェントはMicrosoft 365サービスとエンタープライズ ワークフロー全体で動作できます。これには、ユーザーごとに **Microsoft Agent 365** ライセンスが必要です。 価格の詳細については、「[Microsoft Agent 365 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)を参照してください。

Microsoftセキュリティ機能をエージェントに拡張するには、Microsoft 365 E7 が必要です。 エージェント 365 は Microsoft 365 E7 に含まれており、Microsoft E5/A5/Business Premium (または Microsoft Defender スイート + Microsoft Purview スイート) のアドオンとして使用できます。 詳細については、 [最新の Agent 365 製品条項を参照してください](https://www.microsoft.com/licensing/terms/productoffering/Agent365/EAEAS#clause-2755-h3-1)。

エージェントに認証を追加するには、プラットフォームとホスティング環境の [統合パスを選択](https://learn.microsoft.com/ja-jp/entra/agent-id/choose-agent-integration-path) します。 テナント内にすでに存在する ID を管理するには、[エージェント ID の管理](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-identities-admin)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/what-is-agent-id-platform"} -->
## Microsoft エージェント ID プラットフォームとは - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/what-is-agent-id-platform
- Summary: Microsoft エージェント ID プラットフォーム、AI エージェント専用に設計された包括的な ID、および承認フレームワークについて説明します。 主要な概念には、エージェント レジストリ、認証プロトコル、トークン、クレーム、およびエージェント検出機能が含まれます。

Microsoft エージェント ID プラットフォームは、エンタープライズ環境で動作する AI エージェントによってもたらされる一意の認証、承認、ガバナンスの課題に対処するために構築された ID および承認フレームワークです。

Web サービス用に設計された非エージェント アプリケーション ID や人間向けに設計されたユーザー ID とは異なり、Microsoft エージェント ID プラットフォームは AI エージェント用に構築されています。 このプラットフォームには、AI エージェントが安全に認証し、リソースに適切にアクセスできるようにする特殊なコンポーネントが用意されています。 また、エージェントは他のエージェントを検出し、エンタープライズ レベルのガバナンス フレームワーク内で動作することもできます。

この概要では、Microsoft エージェント ID プラットフォームのコア コンポーネントについて説明します。 ここでは、エンタープライズ環境でのエージェント ID 管理の基盤となる ID コンストラクト、認証メカニズム、トークン システム、検出機能に重点を置いています。

### 始め方

Microsoft Entra エージェント IDは、エージェント ID とエージェント ID ブループリントを作成および管理するためのプラットフォームを提供する、Microsoft Entra内の製品です。 エージェント ID は、すべてのMicrosoft Entraユーザーが使用できます。

[Microsoft Agent 365](https://learn.microsoft.com/ja-jp/microsoft-agent-365/overview) を使用すると、エージェントはMicrosoft 365サービスとエンタープライズ ワークフロー全体で動作できます。これには、ユーザーごとに **Microsoft Agent 365** ライセンスが必要です。 価格の詳細については、「[Microsoft Agent 365 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)を参照してください。

Microsoftセキュリティ機能をエージェントに拡張するには、Microsoft 365 E7 が必要です。 エージェント 365 は Microsoft 365 E7 に含まれており、Microsoft E5/A5/Business Premium (または Microsoft Defender スイート + Microsoft Purview スイート) のアドオンとして使用できます。 詳細については、 [最新の Agent 365 製品条項を参照してください](https://www.microsoft.com/licensing/terms/productoffering/Agent365/EAEAS#clause-2755-h3-1)。

エージェントをビルドまたは接続するには、そのプラットフォームとホスティング環境に基づいて [統合パスを選択](https://learn.microsoft.com/ja-jp/entra/agent-id/choose-agent-integration-path) します。 既存の ID を管理するには、「 [エージェント ID の管理](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-identities-admin)」から始めます。

### プラットフォーム アーキテクチャの概要

Microsoft エージェント ID プラットフォームは、AI エージェントの完全な ID と承認ソリューションを提供するために連携するいくつかの基本的な技術コンポーネントに基づいて構築されています。

- **認証サービス**: OAuth 2.0 および OpenID Connect (OIDC) 標準準拠の認証サービス。エージェントに対してセキュリティで保護された標準ベースの認証が可能です。 このサービスは、エージェントがリソースと API に対する認証に使用するトークンを発行し、アプリケーション専用と委任されたアクセスの両方のシナリオをサポートします。 プラットフォームのコア ID コンストラクトを形成するオブジェクトは、エージェント ID ブループリント、エージェント ID、エージェントのユーザー アカウントの 3 つです。
- **SDK**: 開発者が Microsoft エージェント ID プラットフォームと統合できるようにするソフトウェア開発キット。 SDK はトークン取得とプロトコル処理の複雑さを抽象化するため、エージェントを構築するプラットフォームでは ID 管理をアプリケーションに簡単に組み込むことができます。 Microsoft エージェント ID プラットフォームには、Microsoft Identity Web (.NET) と Microsoft Entra ID 認証 SDK (サイドカー) の 2 つの SDK が含まれています。
- **エージェント管理**: Microsoft Entra 管理センターは、エージェント ID とブループリントの ID 管理ビューを提供します。 Microsoft Agent 365 は、より広範な組織エージェント レジストリを提供します。 使用するエクスペリエンスについては、「 [エージェント レジストリの収束](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-registry-convergence)」を参照してください。

これらの技術コンポーネントは、次のセクションで説明する ID コンストラクトと連携して、完全なプラットフォーム機能を提供します。

### 認証と承認

Microsoft エージェント ID プラットフォームでは、承認に OAuth を使用し、認証に OpenID Connect (OIDC) を使用します。

- **OpenID Connect (OIDC)** を使用すると、エージェントは通信相手の他のエンティティの ID を認証および検証し、セキュリティで保護された信頼関係を確立できます。
- **OAuth 2.0** を使用すると、エージェントは自身またはユーザーに代わってリソースにアクセスすることを承認するアクセス トークンを要求でき、アプリケーション専用と委任されたアクセスの両方のシナリオをサポートします。

詳細については、「 [OAuth プロトコル」](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-oauth-protocols)を参照してください。

トークンは、Microsoft エージェント ID プラットフォームでセキュリティで保護された通信と承認を可能にする基本的なセキュリティ メカニズムです。 プラットフォームでは、特定の運用シナリオ用に設計された複数のトークン フロー パターンがサポートされています。 詳細については、Microsoft エージェント ID プラットフォームの tokens

### 統合と相互運用性

Microsoft エージェント ID プラットフォームは、Microsoft エコシステム以降でシームレスに動作するように設計されています。 次のと統合されます。

- **Microsoft Entra ID**: プラットフォームは、既存の ID インフラストラクチャとポリシーを使用して、エージェント シナリオをサポートするためにMicrosoft Entra ID機能を拡張します。
- **エージェントを作成するプラットフォームとサービス: エージェントを作成**および管理するプラットフォームは、エージェントをセキュリティで保護するために、Microsoft エージェント ID プラットフォームと統合できます。 これには、Copilot StudioやMicrosoft以外のプラットフォーム (Amazon Web Services (AWS) Bedrock、n8n など、OAuth 2.0 と OpenID Connect をサポートするその他のエージェント フレームワークなど、Microsoft所有のプラットフォームが含まれます。 組織は、プラットフォーム固有の資格情報管理を必要とせず、[Microsoft Entra ID認証 SDK (サイドカー)](https://learn.microsoft.com/ja-jp/entra/agent-id/authentication-with-auth-sdk-sidecar) または[ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)を使用して、これらのプラットフォームからエージェントをオンボードできます。
- **拡張Microsoft ID とセキュリティ製品**: 条件付きアクセス、ID 保護、ID ガバナンス、Global Secure Access、およびその他のセキュリティ サービスとの統合により、包括的なエージェント セキュリティが実現されます。

この相互運用性により、エージェントが作成またはデプロイされる場所に関係なく、組織はエージェント ID を一貫して構築、デプロイ、および管理できます。 Microsoft以外のエージェントの統合に関する詳細なガイダンスについては、「[エージェントの統合パスの選択](https://learn.microsoft.com/ja-jp/entra/agent-id/choose-agent-integration-path)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/what-is-microsoft-entra-agent-id"} -->
## Microsoft Entra エージェント ID とは - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/what-is-microsoft-entra-agent-id
- Summary: 組織がエンタープライズ規模で AI エージェント ID を構築、検出、管理、保護できるようにする ID とセキュリティ フレームワークである Microsoft Entra エージェント ID について説明します。

Microsoft Entra エージェント ID は、Microsoft Entra 機能を AI エージェントに拡張する ID とセキュリティ フレームワークです。 組織が支援型、自律型、ユーザー型のエージェントをデプロイする場合、これらの非人間的な ID を認証、承認、管理、保護するための専用の ID コンストラクトが必要です。 Microsoft Entra エージェント ID は、エンタープライズ規模でエージェント ID を管理するための統合プラットフォームを提供することで、これらのニーズに対応します。

[Image: Microsoft Entra エージェント ID が AI エージェント向けに提供する ID 管理、アクセス保護、ガバナンス、コンプライアンス機能を示す図。]

Microsoft Entra エージェント ID は、AI エージェントの ID 管理、アクセス保護、ガバナンス、コンプライアンスをまとめます。

### エージェント ID プラットフォーム

[Microsoft Entra エージェント ID プラットフォーム](https://learn.microsoft.com/ja-jp/entra/agent-id/what-is-agent-id-platform)を使用すると、開発者は AI エージェント用に構築された特殊な ID コンストラクトである [agent ID](https://learn.microsoft.com/ja-jp/entra/agent-id/what-are-agent-identities) を作成および管理できます。 エージェント ID ブループリントは、親子関係を持つ個々のエージェント ID を作成するためのテンプレートとして機能し、多数のエージェント間で一貫したセキュリティ ポリシーを有効にします。 このプラットフォームでは、認証とエージェント間通信のために、OAuth 2.0、モデル コンテキスト プロトコル (MCP)、エージェント間 (A2A) などの標準プロトコルがサポートされています。

Microsoft Entra エージェント IDは、MicrosoftプラットフォームとMicrosoft以外のプラットフォーム上に構築されたエージェントで動作します。 組織は、Microsoft Entra ID認証 SDK (サイドカー) またはワークロード ID フェデレーションを使用して AWS Bedrock や n8n などのプラットフォームから[サードパーティのエージェントを統合](https://learn.microsoft.com/ja-jp/entra/agent-id/choose-agent-integration-path)し、構築された場所に関係なくすべてのエージェントに管理 ID を付与できます。

### エージェントのセキュリティとガバナンス

Microsoft Entra エージェント ID は、既存の Microsoft Entra のセキュリティおよびガバナンス機能をエージェント ID に拡張します。 エージェントは、アダプティブ アクセス ポリシー、リアルタイム リスク検出、ライフサイクル管理、ネットワーク レベルの制御など、ユーザーやワークロードと同じ ID ドリブン保護を受け取ります。 コンプライアンスと監査のために、すべてのエージェント認証とアクティビティがログに記録されます。

エージェントに対してこれらの機能がどのように機能するかの詳細については、以下を参照してください。

- [AI のMicrosoft Entraセキュリティの概要](https://learn.microsoft.com/ja-jp/entra/agent-id/security-for-ai-overview)
- [エージェントの条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/agent-id)
- [エージェントの Identity Protection](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents)
- [エージェントの ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview)
- [エージェントのネットワーク制御](https://learn.microsoft.com/ja-jp/entra/global-secure-access/concept-secure-web-ai-gateway-agents)
- [エージェントのサインインと監査ログ](https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-audit-logs-agents)

### 始め方

Microsoft Entra エージェント IDは、エージェント ID とエージェント ID ブループリントを作成および管理するためのプラットフォームを提供する、Microsoft Entra内の製品です。 エージェント ID は、すべてのMicrosoft Entraユーザーが使用できます。

[Microsoft Agent 365](https://learn.microsoft.com/ja-jp/microsoft-agent-365/overview) を使用すると、エージェントはMicrosoft 365サービスとエンタープライズ ワークフロー全体で動作できます。これには、ユーザーごとに **Microsoft Agent 365** ライセンスが必要です。 価格の詳細については、「[Microsoft Agent 365 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)を参照してください。

Microsoftセキュリティ機能をエージェントに拡張するには、Microsoft 365 E7 が必要です。 エージェント 365 は Microsoft 365 E7 に含まれており、Microsoft E5/A5/Business Premium (または Microsoft Defender スイート + Microsoft Purview スイート) のアドオンとして使用できます。 詳細については、[最新の Agent 365 製品条項を参照してください](https://www.microsoft.com/licensing/terms/productoffering/Agent365/EAEAS#clause-2755-h3-1)。

エージェントをビルドまたは接続するには、 [統合パスを選択します](https://learn.microsoft.com/ja-jp/entra/agent-id/choose-agent-integration-path)。 既存のデプロイを管理するには、まず[エージェント ID を管理する](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-identities-admin)ことから始め、その所有者、スポンサー、アクセス制御を管理します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/whats-new-agent-id"} -->
## Microsoft Entra エージェント IDの新機能

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/whats-new-agent-id
- Summary: Microsoft以外の統合、移行ガイド、エンタープライズ ガバナンスなど、一般提供時のMicrosoft Entra エージェント IDの新機能と更新プログラムについて説明します。

Microsoft Entra エージェント IDが一般公開されました。 このリリースでは、AI エージェントにファースト クラスの ID とアクセス管理が提供され、組織は企業規模でエージェント ID の認証、承認、管理、保護を行うことができます。 Microsoft Entra エージェント IDは、専用の ID コンストラクト、特殊な OAuth フロー、包括的なセキュリティ制御を使用して、ゼロ トラスト原則を AI ワークロードに拡張します。

この記事では、現在使用できる主な機能とドキュメントをまとめます。

### 動的エージェント リスク (プレビュー)

動的エージェント リスクは、Microsoft Entra ID 保護、Microsoft Defender、およびMicrosoft Purviewからの相関信号をエージェントの露出とブラスト半径と組み合わせて、全体的なリスクを評価します。 最新[の危険なエージェント](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents)に関する記事では、エージェントの種類、ライセンスとロール、調査と修復、リスクベースの条件付きアクセス、およびMicrosoft Graphとエクスポートのオプション別の評価範囲について説明します。

### ローカル エージェント認証 (プレビュー)

Microsoft Entra エージェント IDは、OAuth パブリック クライアントとしてローカル エージェントをサポートするようになりました。 エンドポイント デバイスで実行されているエージェントは、クライアント資格情報を格納または提示することなく、PKCE で承認コード フローを使用して、Microsoft Entra ユーザーにサインインし、保護されたサービスへの委任されたアクセスを要求できます。

- [Microsoft Entra IDを使用してローカル エージェントを認証する](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-local-agent) - パブリック クライアント エージェント ID の登録、MSAL の構成、またはクライアント ID として CIMD URL の使用。

### エージェント ID ブループリント インスタンス モード (プレビュー)

エージェント ID ブループリントは、テナントごとに 1 つのエージェント ID または複数のエージェント ID に対して構成できます。 単一インスタンスのブループリントでは、ブループリントに同じ OAuth クライアント ID と、すべてのテナント内の 1 つのエージェント ID が使用されます。 マルチインスタンス ブループリントでは、個別のクライアント ID を持つエージェント ID のフリートを作成できます。

- [エージェント ID ブループリント インスタンス モード](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint#instance-modes-preview) - 2 つのトポロジを比較し、変更できない `isSingleInstance` 設定を構成します。

### クライアント ID メタデータ ドキュメントのサポート (プレビュー)

Microsoft Entra IDはクライアント ID メタデータ ドキュメント (CIMD) をサポートするようになりました。 CIMD を使用すると、OAuth クライアントは、クライアント ID としてパブリック HTTPS メタデータ URL を使用できます。 このモデルにより、MCP クライアントは、すべてのクライアントを事前に Microsoft Entra ID に登録する必要なく、Entra で保護された MCP サーバーに接続できます。

- [Microsoft Entra IDのクライアント ID メタデータ ドキュメント](https://learn.microsoft.com/ja-jp/entra/agent-id/client-id-metadata-documents) - CIMD のしくみ、使用するタイミング、および適用される制限について説明します。
- [クライアント ID のメタデータ ドキュメントを使用するようにクライアントを構成する](https://learn.microsoft.com/ja-jp/entra/agent-id/configure-client-id-metadata-document) - クライアントのメタデータを公開し、委任アクセス トークンを要求します。
- [Microsoft Entra ID で CIMD クライアントを管理する](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-client-id-metadata-document-clients) - CIMD ベースのエージェント ID の追加、承認、監視、無効化、削除。

### 大規模な AI エージェントの管理

Microsoft Entra エージェント IDでは、AI エージェント専用に設計された新しい ID コンストラクトと認証プロトコルが導入されています。 注目すべき更新プログラムは次のとおりです。

- [主要な概念](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts) - コア エージェント ID の概念とその関係をさらに定義するために新しい概念が追加されました。
- [管理関係](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-owners-sponsors-managers) - より深い定義と、エージェント ID、ブループリント、エージェントのユーザー アカウントの所有者、スポンサー、およびマネージャーの違いを明確にしました。
- [設計パターン](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-agent-id-design-patterns) (新規) - エージェント ID デプロイの一般的なアーキテクチャ パターン。
- [ベストプラクティス](https://learn.microsoft.com/ja-jp/entra/agent-id/best-practices-agent-id) (新着) - エージェント ID 管理の推奨アプローチ。
- [エージェント ID アーキテクチャを計画する](https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-plan-agent-identity-architecture) (新規) - 大規模なエージェント ID のデプロイを計画するためのガイダンス。
- [エージェント ID ブループリントを作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint)し、[エージェント ID を作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-identities)する (プレビュー) - 新しい "ウィザード" を使用して、Microsoft Entra 管理センターにエージェント ID ブループリントとエージェント ID を作成します。
- [AI ガイド付きセットアップ](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-id-ai-guided-setup) (新規) - ブループリントの作成、資格情報の構成、およびエージェント ID のプロビジョニングについて説明する AI コーディング エージェントによるオンボードを自動化します。
- [エージェント ID の削除](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-agent-identity-deletion) (新規) - エージェント ID の自動カスケード クリーンアップ プロセスと論理的な削除機能について説明します。
- [Auth SDK (サイドカー) による認証](https://learn.microsoft.com/ja-jp/entra/agent-id/authentication-with-auth-sdk-sidecar) (新規) - エージェント認証のサイドカー パターンの概要。
- [エージェント ID 向けの Microsoft Entra ID Auth SDK (サイドカー) を構成する](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities) - トークン取得用の SDK 構成。
- [ローカル開発用にサイドカーを実行する](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-local-development) (新規) - Auth SDK のローカル開発セットアップ。
- [下流 API でエージェントトークンを検証する](https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-validate-agent-tokens-downstream-api) (新規) - エージェントトークンを受信する API のトークンを検証するためのガイダンス。
- [Amazon Bedrock エージェントをセキュリティで保護する](https://learn.microsoft.com/ja-jp/entra/agent-id/integrate-aws-bedrock-agent) (新規) - エージェント ID を使用して Bedrock エージェントをセキュリティで保護するためのステップ バイ ステップ ガイド。
- [n8n エージェントをセキュリティで保護する](https://learn.microsoft.com/ja-jp/entra/agent-id/integrate-n8n-agent) (新規) - エージェント ID 統合を使用して、Azureに n8n をデプロイします。
- [カスタム アプリ登録の移行](https://learn.microsoft.com/ja-jp/entra/agent-id/migrate-custom-app-registrations-to-agent-id) (新規) - 標準アプリ登録を使用するエージェントを Agent ID に移行します。
- [Copilot Studio エージェントの移行](https://learn.microsoft.com/ja-jp/entra/agent-id/migrate-copilot-studio-agents-to-agent-id) (新規) - Microsoft Copilot Studio エージェントを Agent ID に移動します。

企業全体のエージェント管理を簡略化するために、エージェント レジストリ エクスペリエンスは [Microsoft Agent 365](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/agent-registry) に集約されています。 この変更により、すべてのエージェントを検出して管理する 1 つの場所が顧客に与えられますが、Microsoft Entraはエージェント ID を通じて ID 基盤を提供し続けます。 詳細については、「 [エージェント レジストリと Microsoft Agent 365 の統合](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-registry-convergence)」を参照してください。

### エージェントの ID とライフサイクルを管理する

Microsoft Entra ID ガバナンスは、ライフサイクルとアクセス管理機能をエージェント ID に拡張します。

- [エージェント ID の管理の概要](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview) - Microsoft Entra がエージェント ID のライフサイクルとアクセスを管理する方法の概要。
- [エージェント ID のアクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-access-packages) - ポリシー ベースのアクセス パッケージと、On-Behalf-of (OBO) シナリオと自律 (OBO 以外) シナリオの両方のアクセス許可の割り当てを通じてエージェント アクセスを管理します。
- [スポンサー ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-sponsor-tasks) (新規) - エージェントブループリントとエージェント ID のスポンサーメンテナンスと再割り当てを自動化します。
- [エージェント ID の管理](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-identities-end-user) (新規) - 自分が所有またはスポンサーしているエージェント ID を表示および制御します。
- [エージェント ID スポンサー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates) (新規) - 2 つの新しいライフサイクル ワークフロー テンプレート。マネージャーと共同スポンサーに通知し、エージェント ID スポンサーがロールを変更したり、組織を離れたりしたときにスポンサーシップを自動的に転送して、孤立したエージェントを防ぎます。

### リソースへのエージェント アクセスを保護する

条件付きアクセスと ID 保護機能は、エージェント ID とそのリソースへのアクセスをセキュリティで保護するために、Microsoft Entra エージェント IDを拡張します。

- [エージェントの条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/agent-id) (更新) - 条件付きアクセス ポリシーのガイダンスと詳細なシナリオ、およびエージェント固有のポリシー用の新しいテンプレートが改善されました。
- [リスクの高いエージェント ID のアクセスをブロックする](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-agent-block-high-risk) (新規) - 危険なエージェント ID からのサインインをブロックするための条件付きアクセス テンプレート。
- [自律エージェント アクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-autonomous-agents) (新規) - ユーザー コンテキストのない自律エージェントの条件付きアクセス テンプレート。
- [エージェントによる代理アクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-on-behalf-of-agents) (新規) - ユーザーに代わって動作するエージェントの条件付きアクセス テンプレート。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform"} -->
## Microsoft ID プラットフォームのドキュメント - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform
- Summary: OAuth 2.0 および OpenID Connect (OIDC) で Microsoft Entra を使用して、ビルドするアプリと Web API を保護します。 Microsoft が提供するクイックスタート、チュートリアル、コード サンプル、API リファレンス ドキュメントを使用して、ユーザーのサインインとアクセスの管理を行う方法について説明します。 

Microsoft ID プラットフォームとオープンソースの認証ライブラリを使用して、Microsoft Entra アカウント、Microsoft 個人用アカウント、および Facebook や Google などのソーシャル アカウントでユーザーをサインインさせます。 Web API を保護し、ユーザーと組織のデータを操作するために Microsoft Graph のような保護された API にアクセスします。

概要
[Microsoft ID プラットフォームとは](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-overview)

概念
[認証と承認の基本](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-vs-authorization)

概念
[アプリの種類と認証フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios)

sample
[コード サンプル](https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code)

新機能
[ドキュメントの最新情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/whats-new-docs)

概念
[OAuth 2.0 および OpenID Connect (OIDC)](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols)

概念
[MSAL へのアプリの移行](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-migration)

クイックスタート
[アプリケーションを登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)

### アプリの認証と承認

ID およびアクセス管理 (IAM) のサポートを使用して構築または拡張しているアプリのドキュメントに焦点を当てるには、その種類を選択します。

[シングルページ アプリ (SPA)](https://learn.microsoft.com/ja-jp/entra/identity-platform/index-spa)
コードがダウンロードされ、ブラウザー自体で実行される Web アプリ。

[Web アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/index-web-app)
サーバー上でコードが実行され、ブラウザーがレンダリングするページ データを返す、従来の、つまり "クラシック" web アプリ。

[Web API](https://learn.microsoft.com/ja-jp/entra/identity-platform/index-web-api)
アプリやその他の Web API によってアクセスされる RESTful web サービス。通常は、API によって提供されるデータを操作します。

[デスクトップ アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/index-desktop)
ユーザーのデスクトップ、ラップトップ、またはノート PC でコードを実行するユーザーインターフェイス (UI) を備えたアプリ。

[モバイル アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/index-mobile)
ユーザーの電話、タブレット、またはその他のモバイル デバイスでコードを実行する UI があるアプリ。

[バックグラウンド サービス、デーモン、またはスクリプト](https://learn.microsoft.com/ja-jp/entra/identity-platform/index-service)
サーバー間の通信やスケジュールされたジョブなど、非対話型のタスクを実行する UI を使用しないアプリまたはスクリプト。

### 作業の開始

アプリにコア IAM 機能を追加するためのガイダンスと、アプリの安全性と可用性を保つためのベストプラクティスにすばやくアクセスできます。

#### ユーザーのサインイン

- [シングルページの Web アプリ (SPA)](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-sign-in)
- [Web アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-dotnet-core-sign-in)
- [デスクトップ アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-desktop-app-nodejs-electron-sign-in)
- [モバイル アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-mobile-app-android-sign-in)

#### Web API を保護する

- [Web API を公開するようにアプリを構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-expose-web-apis)
- [保護された Web API の構築](https://learn.microsoft.com/ja-jp/entra/identity-platform/web-api-tutorial-01-register-app)
- [非対話型アプリまたはスクリプトから API を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-api-aspnet-protect-api)

#### アプリをテストおよびデプロイする

- [テスト環境を構築する](https://learn.microsoft.com/ja-jp/entra/identity-platform/test-setup-environment)
- [統合テストを実行する](https://learn.microsoft.com/ja-jp/entra/identity-platform/test-automate-integration-testing)

#### セキュリティと回復性を高めるための構築

- [ゼロ トラスト対応アプリのビルド](https://learn.microsoft.com/ja-jp/entra/identity-platform/zero-trust-for-developers)
- [特権が過剰なアプリを防止する](https://learn.microsoft.com/ja-jp/entra/identity-platform/secure-least-privileged-access)
- [認証の回復性をアプリに組み込む](https://learn.microsoft.com/ja-jp/entra/architecture/resilience-app-development-overview)

### Microsoft 認証ライブラリ

オープンソースの Microsoft Authentication Library (MSAL) は、Microsoft によって構築およびサポートされています。 認証と認可に Microsoft ID プラットフォームを使用するすべてのアプリに対して MSAL をお勧めします。

[。網](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/)

[アンドロイド](https://github.com/AzureAD/microsoft-authentication-library-for-android)

[Angular（アンギュラー）](https://learn.microsoft.com/ja-jp/javascript/api/%40azure/msal-angular/)

[iOS と macOS](https://github.com/AzureAD/microsoft-authentication-library-for-objc)

[ジャワ](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j)

[JavaScript](https://learn.microsoft.com/ja-jp/javascript/api/overview/msal-overview)

[Node.js](https://learn.microsoft.com/ja-jp/javascript/api/%40azure/msal-node/)

[Python（プログラミング言語）](https://learn.microsoft.com/ja-jp/entra/msal/python/)

[反応する](https://learn.microsoft.com/ja-jp/javascript/api/%40azure/msal-react/)

#### パートナーと顧客を認証する

企業間 (B2B) シナリオでパートナー組織のユーザーをサインインさせるか、企業消費者間取引 (B2C) シナリオで顧客向けにカスタムのサインアップおよびサインイン エクスペリエンスを作成します。

- [External Identities のドキュメント](https://learn.microsoft.com/ja-jp/entra/external-id/)

#### Microsoft Graph に接続する

Microsoft Entra ID に格納されている組織、ユーザー、アプリのデータへのプログラムによるアクセス。 アプリから Microsoft Graph を呼び出して、Microsoft Entra のユーザーとグループの作成と管理、プロファイル、予定表、電子メールなどのユーザーのデータの取得と変更を行います。

- [Microsoft Graph API のドキュメント](https://learn.microsoft.com/ja-jp/graph/overview)

#### アプリを管理および販売する

Dropbox、Salesforce、ServiceNow などの既存の SaaS アプリを組織のユーザーが利用できるようにし、シングル サインオン (SSO) を構成し、セキュリティを管理します。 または、Microsoft Entra ID を使用する \*他の\* 組織が使用する自分独自の SaaS アプリを公開することで、独立系ソフトウェア ベンダー (ISV) になります。

- [アプリ管理のドキュメント](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/what-is-application-management)

#### アプリ ユーザーとそのアクセスの管理

組織の SaaS アプリでユーザー ID とそのロールを自動的に作成します。 HR 主導のプロビジョニング、クロスドメイン ID 管理システム (SCIM) など。

- [アプリ ユーザーとロールのプロビジョニングに関するドキュメント](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/access-token-claims-reference"} -->
## アクセス トークン クレームのリファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/access-token-claims-reference
- Summary: Microsoft ID プラットフォームから発行されるアクセス トークンに含まれるクレームの詳細に関するクレームのリファレンス。

アクセス トークンは [JSON Web トークン (JWT)](https://wikipedia.org/wiki/JSON_Web_Token) です。 JWT には、次の要素が含まれます。

- **ヘッダー** - トークンの種類とその署名方法に関する情報を含む、トークンを検証する方法に関する情報を提供します。
- **Payload** - サービスを呼び出そうとしているユーザーまたはアプリケーションに関するすべての重要なデータが含まれます。
- **署名** - トークンの検証に使用される原材料です。

各部分はピリオド (`.`) で区切られ、Base64 で個別にエンコードされます。

クレームは、そこに入力される値が存在する場合にのみ存在します。 アプリケーションは要求の存在に依存することはできません。 例として、`pwd_exp` (すべてのテナントでパスワードを期限切れにする必要があるわけではありません) や、`family_name` (名前のないアプリケーションに代わって、[クライアント資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)フローが使用されます) などがあります。 アクセス トークンには、アクセス評価のための十分な要求が常に含まれます。

Microsoft ID プラットフォームでは、いくつかの要求を使用して、再利用のためにトークンをセキュリティで保護します。 `Opaque` の説明では、これらの要求は一般に公開されないものとして示されています。 これらのクレームはトークンに表示される場合とされない場合があり、新しいものが予告なく追加される場合もあります。

大事な

アプリケーションは、要求が存在するか、特定の順序で、ハード依存関係を取るべきではありません。 新しい機能がサポートされるため、新しい要求を追加したり、要求を省略可能から必須に変更したりできます。

### ヘッダーのクレーム

| 要求 | フォーマット | 説明 |
| --- | --- | --- |
| `typ` | 文字列 - 常に `JWT` | トークンが JWT であることを示します。 |
| `alg` | 糸 | トークンの署名に使用されたアルゴリズム (`RS256` など) を示します。 |
| `kid` | 糸 | トークンの署名を検証するために使用される公開キーの拇印を指定します。 v1.0 と v2.0 のどちらのアクセス トークンでも生成されます。 |
| `x5t` | 糸 | `kid` と同様に機能します (使用方法も値も同じ)。 `x5t` は、互換性のために v1.0 アクセス トークンでのみ出力されるレガシ要求です。 |

### ペイロードのクレーム

| 要求 | フォーマット | 説明 | 認可に関する考慮事項 |
| --- | --- | --- | --- |
| `acrs` | 文字列の JSON 配列 | ベアラーで実行できる操作の認証コンテキスト ID を示します。 認証コンテキスト ID を使用して、アプリケーションとサービス内からステップアップ認証の要求をトリガーできます。 多くの場合、`xms_cc` クレームと共に使用されます。 |  |
| `aud` | 文字列、アプリケーション ID URI、または GUID | トークンの想定されている読者を識別します。 v2.0 トークンでは、この値は常に API のクライアント ID です。 v1.0 トークンでは、これは、クライアント ID、または要求で使用されるリソース URI になります。 値は、クライアントがトークンを要求した方法によって異なります。 | この値は検証の必要があり、値が対象と一致しない場合はトークンを拒否します。 |
| `iss` | 文字列、セキュリティ トークン サービス (STS) URI | トークンを作成して返す STS と、認証されたユーザーの Microsoft Entra テナントを識別します。 発行されたトークンが v2.0 トークンである場合 (`ver` 要求を参照)、URI は `/v2.0` で終了します。 ユーザーが Microsoft アカウントを持つコンシューマー ユーザーであることを示す GUID は `9188040d-6c67-4c5b-b112-36a304b66dad` です。 | アプリケーションでは、要求の GUID 部分を使用して、アプリケーションにサインインできるテナントのセットを制限できます (該当する場合)。 |
| `idp` | 文字列 (通常は STS URI) | トークンのサブジェクトを認証した ID プロバイダーを記録します。 この値は、発行者とテナントが異なるユーザー アカウント (ゲストなど) の場合を除いて、発行者クレームの値と同じです。 要求が存在しない場合は、`iss` の値を使用します。 個人用アカウントが組織のコンテキストで使用されている場合 (たとえば、個人用アカウントが Microsoft Entra テナントに招待された場合)、`idp` 要求は "live.com" または Microsoft アカウント テナント `9188040d-6c67-4c5b-b112-36a304b66dad` を含む STS URI である可能性があります。 この要求は、ゲスト ユーザーが関係するフェデレーション ドメイン シナリオで生成され、常にマネージド ドメイン のシナリオで送信する必要があります。 |  |
| `iat` | int、Unix タイムスタンプ | このトークンの認証がいつ行われたのかを示します。 |  |
| `nbf` | int、Unix タイムスタンプ | JWT を処理できるようになる時間を指定します。 |  |
| `exp` | int、Unix タイムスタンプ | JWT が期限切れになる時間を指定します。この時間より前は、JWT を受け入れて処理できます。 この日時より前でも、リソースがトークンを拒否する場合もありあす。 認証で必要な変更や、トークンが取り消されたときに、拒否が発生する場合があります。 |  |
| `aio` | あいまいな文字列 | Microsoft Entra ID がトークン再利用のためにデータの記録に使用する内部の要求。 リソースでこの要求を使用しないでください。 |  |
| `acr` | 文字列、「`0`」 または 「`1`」、v1.0 トークンにのみ存在する | これはレガシ要求であり、使用しないでください。 |  |
| `amr` | 文字列の JSON 配列 | トークンのサブジェクトの認証方法を識別します。 |  |
| `appid` | 文字列、GUID、v1.0 トークンにのみ存在する | トークンを使用するクライアントのアプリケーションID。 アプリケーションとして識別することもできますが、アプリケーションを使用しているユーザーとして識別することもできます。 アプリケーション ID は通常、アプリケーション オブジェクトを表しますが、Microsoft Entra ID 内のサービス プリンシパル オブジェクトを表すこともできます。 | `appid` は、承認の決定に使用できます。 |
| `azp` | 文字列、GUID、v2.0 トークンにのみ存在する | `appid` に代わるものです。 トークンを使用するクライアントのアプリケーションID。 アプリケーションとして識別することもできますが、アプリケーションを使用しているユーザーとして識別することもできます。 アプリケーション ID は通常、アプリケーション オブジェクトを表しますが、Microsoft Entra ID 内のサービス プリンシパル オブジェクトを表すこともできます。 | `azp` は、承認の決定に使用できます。 |
| `appidacr` | 文字列、「`0`」、「`1`」または 「`2`」、v1.0 トークンにのみ存在する | クライアントの認証方法を示します。 パブリック クライアントの場合、値は "`0`" です。 クライアント ID とクライアント シークレットを使用する場合、値は `1` です。 クライアント証明書を認証に使用する場合、値は `2` です。 |  |
| `azpacr` | 文字列、「`0`」、「`1`」または 「`2`」、v2.0 トークンにのみ存在する | `appidacr` に代わるものです。 クライアントの認証方法を示します。 パブリック クライアントの場合、値は "`0`" です。 クライアント ID とクライアント シークレットを使用する場合、値は `1` です。 クライアント証明書を認証に使用する場合、値は `2` です。 |  |
| `preferred_username` | 文字列、v2.0 トークンにのみ存在する | ユーザーを表すプライマリ ユーザー名です。 この値には、電子メール アドレス、電話番号、または指定された書式のない一般的なユーザー名を指定できます。 この値をユーザー名のヒントとして使用したり、人間が判読できる UI でユーザー名として使用します。 この要求を受け取るには `profile` スコープを使用します。 | この値は変更可能なため、認可の判断には使用しないでください。 |
| `name` | 糸 | トークンのサブジェクトを識別する、人間が判読できる値を提供します。 値は変化する場合があり、変更可能であり、表示のみを目的としています。 この要求を受け取るには `profile` スコープを使用します。 | この値は認可の判断に使用しないでください。 |
| `scp` | 文字列、スコープのスペース区切りリスト | クライアント アプリケーションが同意を要求し、同意を得た、アプリケーションによって公開されているスコープのセット。 ユーザー トークンにのみ含まれます。 事前認証されたスコープを含めることができます。これは、すべてのテナントで許可できない可能性があります。 | アプリケーションでは、これらのスコープがアプリケーションによって公開されている有効なスコープであることを確認し、これらのスコープの値に基づいて認可を決定する必要があります。 |
| `roles` | 文字列の配列、アクセス許可の一覧 | 要求元のアプリケーションまたはユーザーに呼び出しのアクセス許可が付与されている、アプリケーションによって公開されているアクセス許可のセット。 アプリケーション トークンで、このアクセス許可のセットはユーザー スコープの代わりに[クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)で使用されます。 ユーザー トークンで、この値のセットにはターゲット アプリケーションのユーザーに割り当てられたロールが含まれます。 事前認証されたアプリ ロールを含めることができます。これは、すべてのテナントで許可できない可能性があります。 | これらの値はアクセスの管理 (リソースへのアクセスに認可を適用するなど) に使用できます。 |
| `wids` | [RoleTemplateID](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#all-roles) GUID の配列 | [Microsoft Entra 組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#all-roles)に存在するロールのセクションから、このユーザーに割り当てられたテナント全体のロールを示します。 この要求は、`groupMembershipClaims`の  プロパティによって、アプリケーションごとに構成されます。 要求を `All` や `DirectoryRole` に設定します。 | これらの値はアクセスの管理 (リソースへのアクセスに認可を適用するなど) に使用できます。 |
| `groups` | GUID の JSON 配列 | サブジェクトのグループ メンバーシップを表すオブジェクト ID です。 このグループ要求は、`groupMembershipClaims`の  プロパティによって、アプリケーションごとに構成されます。 値が `null` の場合はすべてのグループが除外され、値が `SecurityGroup` の場合はディレクトリ ロールと Active Directory セキュリティ グループのメンバーシップが含まれ、値が `All` の場合はセキュリティ グループと Microsoft 365 配布リストの両方が含まれます。 他のフローでは、ユーザーが属するグループの数が SAML の場合は 150、JWT の場合は 200 を超えた場合、Microsoft Entra ID によって要求ソースに超過要求が追加されます。 要求ソースは、ユーザーのグループのリストを含む Microsoft Graph エンドポイントを参照します。 | これらの値はアクセスの管理 (リソースへのアクセスに認可を適用するなど) に使用できます。 |
| `hasgroups` | ブール値 | 存在する場合、常に `true` であり、ユーザーが 1 つ以上のグループに属しているかどうかを示します。 クライアントが Microsoft Graph API を使用して、ユーザーのグループ (`https://graph.microsoft.com/v1.0/users/{userID}/getMemberObjects`) を決定する必要があることを示します。 |  |
| `groups:src1` | JSON オブジェクト | トークン要求がトークンに対して大きすぎる場合は、ユーザーの完全なグループ リストへのリンクを含めます。 SAML では `groups` 要求の代わりに新しい要求として、JWT では分散要求として使用されます。 **JWT 値の例**: `"groups":"src1"``"_claim_sources`: `"src1" : { "endpoint" : "https://graph.microsoft.com/v1.0/users/{userID}/getMemberObjects" }` |  |
| `sub` | 糸 | トークンに関連付けられているプリンシパル。 たとえば、アプリケーションのユーザーです。 この値は不変であり、再割り当てや再利用をしないでください。 サブジェクトは、特定のアプリケーション ID に一意のペアワイズ識別子です。 1 人のユーザーが 2 つの異なるクライアント ID を使用して 2 つの異なるアプリケーションにサインインすると、そのアプリケーションは、サブジェクト要求に対して 2 つの異なる値を受け取ります。 2 つの異なる値の使用は、アーキテクチャとプライバシーの要件によって異なります。 `oid` 要求 (テナント内のアプリケーション全体で同じまま) もご覧ください。 | トークンを使用してリソースにアクセスする場合など、認可チェックを実行するためにこの値を使用できます。また、データベース テーブルのキーとして使用することもできます。 |
| `oid` | 文字列、GUID | 要求元の不変識別子。これは、ユーザーやサービス プリンシパルの検証済み ID です。 この ID によって、複数のアプリケーションで要求元が一意に識別されます。 同じユーザーにサインインする 2 つの異なるアプリケーションは `oid` 要求で同じ値を受け取ります。 Microsoft Graph などの Microsoft オンライン サービスに対してクエリを実行するときに `oid` を使用できます。 Microsoft Graph は、この ID を、指定されたユーザー アカウントの `id` プロパティとして返します。 `oid` では複数のアプリケーションがプリンシパルを相互に関連付けられるため、ユーザーがこの要求を受け取るには、`profile` スコープを使用します。 1 人のユーザーが複数のテナントに存在する場合、そのユーザーのオブジェクト ID はテナントごとに異なります。 ユーザーは同じ資格情報で各アカウントにログインしますが、アカウントは異なります。 | トークンを使用してリソースにアクセスする場合など、認可チェックを実行するためにこの値を使用できます。また、データベース テーブルのキーとして使用することもできます。 |
| `tid` | 文字列、GUID | ユーザーがサインインしているテナントを表します。 職場または学校アカウントの場合、GUID はユーザーがサインインしている組織の不変のテナント ID です。 個人用 Microsoft アカウント テナント (Xbox、Teams for Life、Outlook のようなサービス) へのサインインの場合、値は `9188040d-6c67-4c5b-b112-36a304b66dad` です。 この要求を受け取るには、アプリケーションが `profile` スコープを要求する必要があります。 | 認可の決定において、この値は他の要求と組み合わせて考慮する必要があります。 |
| `sid` | 文字列、GUID | セッションの一意の識別子を表し、新しいセッションが確立されたときに生成されます。 |  |
| `unique_name` | 文字列、v1.0 トークンにのみ存在する | トークンのサブジェクトを識別する、人が判読できる値を提供します。 | この値はテナント内で異なる場合があり、表示目的でのみ使用します。 |
| `uti` | 糸 | トークン識別子要求。JWT 仕様の `jti` と同等です。 大文字と小文字を区別する一意のトークンごとの識別子。 |  |
| `rh` | あいまいな文字列 | Azure がトークンの再検証に使用する内部要求。 リソースでこの要求を使用しないでください。 |  |
| `ver` | 文字列、`1.0` または `2.0` | アクセス トークンのバージョンを示します。 |  |
| `xms_cc` | 文字列の JSON 配列 | トークンを取得したクライアント アプリケーションがクレームのチャレンジを処理できるかどうかを示します。 多くの場合、`acrs` クレームと共に使用されます。 このクレームは、条件付きアクセスと継続的アクセス評価のシナリオでよく使用されます。 トークンの発行対象であるリソース サーバーまたはサービス アプリケーションで、トークン内のこのクレームの存在を制御します。 アクセス トークン内の `cp1` の値は、クライアント アプリケーションでクレーム チャレンジを処理できることを識別するための信頼できる方法です。 詳細については、「[クレーム チャレンジ、クレーム要求、およびクライアントの機能](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge?tabs=dotnet)」を参照してください。 |  |

注

`roles`、`groups`、`scp`、および `wids` 要求は、リソースがユーザーやアプリケーションを認可する方法を網羅したリストでもなければ、呼び出し元に付与されるアクセス許可を網羅したリストでもありません。 ターゲット リソースは、保護されたリソースへのアクセスを認可するのに別の方法を使用しているかもしれません。

#### グループ超過要求

Microsoft Entra ID では、グループ要求に含まれるオブジェクト ID の数が、HTTP ヘッダーのサイズ制限内に収まるように制限されます。 超過制限 (SAML トークンの場合は 150、JWT トークンの場合は 200) を超えるグループのメンバーにユーザーがなっている場合、Microsoft Entra ID は、グループ要求をトークンに出力しません。 代わりに、Microsoft Graph API に照会してユーザーのグループ メンバーシップを取得するようアプリケーションに指示する超過要求がトークンに追加されます。

```JSON
{
    ...
    "_claim_names": {
        "groups": "src1"
    },
    "_claim_sources": {
        "src1": {
            "endpoint": "[Url to get this user's group membership from]"
        }   
    }
    ...
}
```

超過のシナリオは、`BulkCreateGroups.ps1` フォルダーにある  を使用してテストします。

注

返される URL は、Azure AD Graph の URL (つまり、graph.windows.net) になります。 サービスでは、この URL に依存するのではなく、オプションの要求 (トークンがアプリまたはアプリ+ ユーザー トークンのどちらであるかを識別する) を使用 `idtyp` して、グループの完全な一覧に対してクエリを実行するための Microsoft Graph URL を作成する必要があります。

#### v1.0 の基本要求

v1.0 トークンには、該当する場合は次の要求が含まれますが、v2.0 トークンには既定では含まれません。 v2.0 に対してこれらの要求を使用するために、アプリケーションの要求では[省略可能な要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)が使用されます。

| 要求 | フォーマット | 説明 |
| --- | --- | --- |
| `ipaddr` | 糸 | ユーザーが認証された IP アドレス。 |
| `onprem_sid` | 文字列 ([SID 形式](https://learn.microsoft.com/ja-jp/windows/win32/secauthz/sid-components)) | ユーザーがオンプレミス認証を行った場合、この要求によって SID が提供されます。 レガシ アプリケーションでの承認にこの要求を使用できます。 |
| `pwd_exp` | int、Unix タイムスタンプ | ユーザーのパスワードの有効期限を示します。 |
| `pwd_url` | 糸 | ユーザーがパスワードをリセットできる URL。 |
| `in_corp` | ブーリアン | クライアントが企業ネットワークからサインインしている場合に通知します。 |
| `nickname` | 糸 | ユーザーの別の名前。姓または名とは別の名前です。 |
| `family_name` | 糸 | ユーザー オブジェクトで定義されたユーザーの姓を示します。 |
| `given_name` | 糸 | ユーザー オブジェクトに設定されたユーザーの名を示します。 |
| `upn` | 糸 | ユーザーのユーザー名。 電話番号、電子メール アドレス、または書式なし文字列を指定できます。 表示目的でのみ使用し、再認証のシナリオでユーザー名のヒントを提供します。 |

#### amr 要求

ID は、アプリケーションに関連している可能性のあるさまざまな方法で認証できます。 `amr` 要求は、パスワードと Authenticator アプリの両方を使用した認証用に、複数の項目を格納できる配列 (`["mfa", "rsa", "pwd"]` など) です。

| 値 | 説明 |
| --- | --- |
| `pwd` | パスワード認証。ユーザーの Microsoft パスワードまたはアプリのクライアント シークレット。 |
| `rsa` | [Microsoft Authenticator アプリ](https://aka.ms/AA2kvvu)を使用した認証など、認証が RSA キーの証明に基づいていたことを示します。 この値は、認証にサービス所有の X509 証明書を使用した自己署名 JWT の使用も示します。 |
| `otp` | 電子メールまたはテキスト メッセージを使用したワンタイム パスコード。 |
| `fed` | フェデレーション認証アサーション (JWT や SAML など) の使用を示します。 |
| `wia` | Windows 統合認証 |
| `mfa` | [多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks)の使用を示します。 この要求が存在する場合は、他の認証方法が含まれます。 |
| `ngcmfa` | `mfa` と同等です。特定の高度な資格情報の種類のプロビジョニングに使用されます。 |
| `wiaormfa` | ユーザーが Windows 資格情報または MFA 資格情報を使用して認証されたことを示します。 |
| `none` | 完了した認証がないことを示します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/access-tokens"} -->
## Microsoft ID プラットフォームのアクセス トークン - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens
- Summary: Microsoft ID プラットフォームで使用されるアクセス トークンについて説明します。

アクセス トークンは、認証されたユーザーに代わって特定のリソースへのアクセスを許可する、承認用に設計されたセキュリティ トークンの一種です。 アクセス トークン内の情報は、ビル内の特定のドアのロックを解除するキーと同様に、ユーザーが特定のリソースにアクセスする権限を持っているかどうかを決定します。 トークンを構成するこれらの個々の情報は、クレームと呼ばれます。 そのため、これらは機密性の高い資格情報であり、正しく処理されない場合はセキュリティ リスクを引き起こす可能性があります。 アクセス トークンは、認証の証明として機能する [ID トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)とは異なります。

アクセス トークンにより、クライアントは保護された Web API を安全に呼び出すことができます。 クライアント アプリケーションはアクセス トークンを受け取って使用できますが、それらを不透明な文字列として扱う必要があります。 クライアント アプリケーションは、アクセス トークンの検証を試みることはできません。 リソース サーバーは、アクセス トークンを認可の証明として受け入れる前に検証する必要があります。 トークンの内容は API のみを対象としているため、アクセス トークンは不透明な文字列として扱う必要があります。 検証とデバッグ "*のみ*" を目的として、開発者は https://jwt.ms などのサイトを使用して JWT をデコードできます。 Microsoft API が受信するトークンは、常にデコードできる JWT であるとは限りません。

クライアントは、アクセス トークンと共に返されるトークン応答データを使用して、その内容の詳細を確認する必要があります。 クライアントがアクセス トークンを要求すると、Microsoft ID プラットフォームからは、アプリケーションで使用されるそのアクセス トークンに関する何らかのメタデータも返されます。 この情報には、アクセス トークンの有効期限や、それが有効なスコープが含まれます。 このデータを使用すると、アプリケーションはアクセス トークン自体を解析しなくても、そのアクセス トークンのインテリジェントなキャッシュを実行できます。 この記事では、形式、所有権、有効期間、API がアクセス トークン内のクレームを検証して使用する方法など、アクセス トークンに関する重要な情報について説明します。

注

このページのすべてのドキュメントは、特に記載がある場合を除き、登録された API に対して発行されるトークンにのみ適用されます。 Microsoft が所有する API に対して発行されるトークンには適用されません。また、それらのトークンを使用して、Microsoft ID プラットフォームが、登録された API に対してトークンを発行する方法を検証することもできません。

### トークンの形式

Microsoft ID プラットフォームで使用できるアクセス トークンには、v1.0 と v2.0 の 2 つのバージョンがあります。 これらのバージョンでは、トークン内の要求を決定し、Web API がトークンの内容を制御できるようにします。

Web API では、登録時に次のいずれかのバージョンが既定として選択されます。

- Microsoft Entra 専用アプリケーションの場合は v1.0。 次の例は v1.0 トークンを示しています (キーは変更され、個人情報は削除されており、トークンの検証はできません)。

    ```text
    eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6Imk2bEdrM0ZaenhSY1ViMkMzbkVRN3N5SEpsWSIsImtpZCI6Imk2bEdrM0ZaenhSY1ViMkMzbkVRN3N5SEpsWSJ9.eyJhdWQiOiJlZjFkYTlkNC1mZjc3LTRjM2UtYTAwNS04NDBjM2Y4MzA3NDUiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC9mYTE1ZDY5Mi1lOWM3LTQ0NjAtYTc0My0yOWYyOTUyMjIyOS8iLCJpYXQiOjE1MzcyMzMxMDYsIm5iZiI6MTUzNzIzMzEwNiwiZXhwIjoxNTM3MjM3MDA2LCJhY3IiOiIxIiwiYWlvIjoiQVhRQWkvOElBQUFBRm0rRS9RVEcrZ0ZuVnhMaldkdzhLKzYxQUdyU091TU1GNmViYU1qN1hPM0libUQzZkdtck95RCtOdlp5R24yVmFUL2tES1h3NE1JaHJnR1ZxNkJuOHdMWG9UMUxrSVorRnpRVmtKUFBMUU9WNEtjWHFTbENWUERTL0RpQ0RnRTIyMlRJbU12V05hRU1hVU9Uc0lHdlRRPT0iLCJhbXIiOlsid2lhIl0sImFwcGlkIjoiNzVkYmU3N2YtMTBhMy00ZTU5LTg1ZmQtOGMxMjc1NDRmMTdjIiwiYXBwaWRhY3IiOiIwIiwiZW1haWwiOiJBYmVMaUBtaWNyb3NvZnQuY29tIiwiZmFtaWx5X25hbWUiOiJMaW5jb2xuIiwiZ2l2ZW5fbmFtZSI6IkFiZSAoTVNGVCkiLCJpZHAiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC83MmY5ODhiZi04NmYxLTQxYWYtOTFhYi0yZDdjZDAxMjIyNDcvIiwiaXBhZGRyIjoiMjIyLjIyMi4yMjIuMjIiLCJuYW1lIjoiYWJlbGkiLCJvaWQiOiIwMjIyM2I2Yi1hYTFkLTQyZDQtOWVjMC0xYjJiYjkxOTQ0MzgiLCJyaCI6IkkiLCJzY3AiOiJ1c2VyX2ltcGVyc29uYXRpb24iLCJzdWIiOiJsM19yb0lTUVUyMjJiVUxTOXlpMmswWHBxcE9pTXo1SDNaQUNvMUdlWEEiLCJ0aWQiOiJmYTE1ZDY5Mi1lOWM3LTQ0NjAtYTc0My0yOWYyOTU2ZmQ0MjkiLCJ1bmlxdWVfbmFtZSI6ImFiZWxpQG1pY3Jvc29mdC5jb20iLCJ1dGkiOiJGVnNHeFlYSTMwLVR1aWt1dVVvRkFBIiwidmVyIjoiMS4wIn0.D3H6pMUtQnoJAGq6AHd
    ```
- コンシューマー アカウントをサポートするアプリケーションの場合、v2.0。 次の例は、v2.0 トークンを示しています (キーは変更され、個人情報は削除されており、トークンの検証はできません)。

    ```text
    eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsImtpZCI6Imk2bEdrM0ZaenhSY1ViMkMzbkVRN3N5SEpsWSJ9.eyJhdWQiOiI2ZTc0MTcyYi1iZTU2LTQ4NDMtOWZmNC1lNjZhMzliYjEyZTMiLCJpc3MiOiJodHRwczovL2xvZ2luLm1pY3Jvc29mdG9ubGluZS5jb20vNzJmOTg4YmYtODZmMS00MWFmLTkxYWItMmQ3Y2QwMTFkYjQ3L3YyLjAiLCJpYXQiOjE1MzcyMzEwNDgsIm5iZiI6MTUzNzIzMTA0OCwiZXhwIjoxNTM3MjM0OTQ4LCJhaW8iOiJBWFFBaS84SUFBQUF0QWFaTG8zQ2hNaWY2S09udHRSQjdlQnE0L0RjY1F6amNKR3hQWXkvQzNqRGFOR3hYZDZ3TklJVkdSZ2hOUm53SjFsT2NBbk5aY2p2a295ckZ4Q3R0djMzMTQwUmlvT0ZKNGJDQ0dWdW9DYWcxdU9UVDIyMjIyZ0h3TFBZUS91Zjc5UVgrMEtJaWpkcm1wNjlSY3R6bVE9PSIsImF6cCI6IjZlNzQxNzJiLWJlNTYtNDg0My05ZmY0LWU2NmEzOWJiMTJlMyIsImF6cGFjciI6IjAiLCJuYW1lIjoiQWJlIExpbmNvbG4iLCJvaWQiOiI2OTAyMjJiZS1mZjFhLTRkNTYtYWJkMS03ZTRmN2QzOGU0NzQiLCJwcmVmZXJyZWRfdXNlcm5hbWUiOiJhYmVsaUBtaWNyb3NvZnQuY29tIiwicmgiOiJJIiwic2NwIjoiYWNjZXNzX2FzX3VzZXIiLCJzdWIiOiJIS1pwZmFIeVdhZGVPb3VZbGl0anJJLUtmZlRtMjIyWDVyclYzeERxZktRIiwidGlkIjoiNzJmOTg4YmYtODZmMS00MWFmLTkxYWItMmQ3Y2QwMTFkYjQ3IiwidXRpIjoiZnFpQnFYTFBqMGVRYTgyUy1JWUZBQSIsInZlciI6IjIuMCJ9.pj4N-w_3Us9DrBLfpCt
    ```

`requestedAccessTokenVersion`の  設定に適切な値を指定して、アプリケーションのバージョンを設定します。 `null` および `1` の値では v1.0 トークンになり、`2` の値では v2.0 トークンになります。

### トークンの所有権

アクセス トークン要求には 2 つのパーティが関与します。トークンを要求するクライアントと、トークンを受け入れるリソース (Web API) です。 トークンの対象となるリソース (その*対象ユーザー*) は、トークンの `aud` 要求で定義されます。 クライアントはトークンを使用しますが、それを理解したり解析しようとしたりすることはできません。 リソースはトークンを受け入れます。

Microsoft ID プラットフォームでは、任意のバージョンのエンドポイントからの任意のトークン バージョンの発行がサポートされています。 たとえば、`requestedAccessTokenVersion` の値が `2` の場合、v1.0 エンドポイントを呼び出してそのリソースのトークンを取得するクライアントは、v2.0 アクセス トークンを受け取ります。

リソースは、`aud` 要求を使用するトークンを常に所有し、トークンの詳細を変更できる唯一のアプリケーションになります。

### トークンの有効期間

アクセス トークンの既定の有効期間は、可変です。 発行されると、Microsoft ID プラットフォームはアクセス トークンの既定の有効期間として、60 分から 90 分 (平均で 75 分) の範囲でランダムな値を割り当てます。 このバリエーションによって、期間内にアクセス トークンの要求が分散してサービスの回復性が向上します。これで、Microsoft Entra ID へのトラフィックが 1 時間ごとに急増することを防止します。

条件付きアクセスを使用しないテナントでは、Microsoft Teams や Microsoft 365 などのクライアントに対して、既定のアクセス トークンの有効期間は 2 時間です。

アクセス トークンの有効期間を調整して、クライアント アプリケーションがアプリケーション セッションを期限切れにする頻度と、ユーザーに再認証 (サイレントまたは対話形式) を要求する頻度を制御できます。 既定のアクセス トークンの有効期間のバリエーションをオーバーライドするには、[構成可能なトークンの有効期間 (CTL)](https://learn.microsoft.com/ja-jp/entra/identity-platform/configurable-token-lifetimes) を使用します。

既定のトークンの有効期間のバリエーションを、継続的アクセス評価 (CAE) が有効な組織に適用します。 組織が CTL ポリシーを使用している場合でも、既定のトークンの有効期間のバリエーションを適用します。 有効期間が長いトークンの既定のトークンの有効期間の範囲は、20 時間から 28 時間です。 アクセス トークンの有効期限が切れると、クライアントは更新トークンを使用して新しい更新トークンとアクセス トークンを取得する必要があります。

[条件付きアクセスのサインイン頻度 (SIF)](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-session-lifetime#user-sign-in-frequency) を使用してサインインの頻度を適用する組織は、既定のアクセス トークンの有効期間のバリエーションをオーバーライドすることはできません。 組織が SIF を使用する場合、クライアントの資格情報入力の間隔は、サインイン頻度の間隔から、サインイン頻度に加えて 60 ～ 90 分範囲であるトークンの存続期間までを含む範囲です。

既定のトークンの有効期間のバリエーションがサインイン頻度とどのように連動するかの例を次に示します。 たとえば、組織で 1 時間ごとにサインイン頻度が発生するように設定します。 トークンの有効期間のバリエーションにより、トークンの有効期間の範囲が 60 分から 90 分の場合、実際のサインイン間隔は 1 時間から 2.5 時間の間で発生します。

有効期間が 1 時間のトークンを持つユーザーが、59 分の時点で対話型サインインを実行する場合、そのサインインは SIF しきい値を下回るため、資格情報のプロンプトは表示されません。 新しいトークンの有効期間が 90 分の場合、次の 1 時間半の間、ユーザーに資格情報プロンプトは表示されません。 サイレント更新を実行しようとすると、セッションの長さの合計が サインイン頻度設定の 1 時間を超えたため、Microsoft Entra ID は資格情報プロンプトを要求します。 この例では、SIF 間隔とトークンの有効期間のバリエーションが原因で、資格情報プロンプトの時間差は 2.5 時間になります。

### トークンを検証する

すべてのアプリケーションでトークンを検証する必要はありません。 アプリケーションでトークンを検証する必要があるのは、特定のシナリオのみです。

- Web API は、クライアントから自身に送信されたアクセス トークンを検証する必要があります。 AppId URI の 1 つが `aud` クレームとして含まれるトークンのみを受け入れる必要があります。
- Web アプリは、ユーザーのデータへのアクセスを許可する、またはセッションを確立する前に、ハイブリッド フローでユーザーのブラウザーを使用して自身に送信された ID トークンを検証する必要があります。

前述のシナリオが該当しない場合は、トークンを検証する必要はありません。 ネイティブ、デスクトップ、シングルページ アプリケーションなどのパブリック クライアントは、アプリケーションが ID トークンを検証する利点はありません。これは、アプリケーションが IDP と直接通信し、SSL 保護によって ID トークンが有効であることを確認するためです。 アクセス トークンの検証は Web API での検証を目的としているため、クライアントでアクセス トークンを検証する必要はありません。

API と Web アプリケーションは、アプリケーションに一致する `aud` 要求を含むトークンのみを検証する必要があります。 その他のリソースには、カスタム トークン検証規則がある場合があります。 たとえば、Microsoft Graph のトークンは独自の形式であるため、これらの規則に従って検証することはできません。 別のリソースを対象とするトークンを検証して受け入れることは、[混乱した使節 (Confused Deputy)](https://cwe.mitre.org/data/definitions/441.html) の問題にたとえることができます。

アプリケーションで ID トークンまたはアクセス トークンを検証する必要がある場合は、最初に OpenID 探索ドキュメントの値と突き合わせてトークンの署名と発行者を検証する必要があります。

Microsoft Entra ミドルウェアには、アクセス トークンを検証するための組み込み機能があります。 適切な言語のサンプルを見つけるには、[samples](https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code) を参照してください。 JWT の検証に使用できるサードパーティのオープン ソース ライブラリもいくつか存在します。 認証ライブラリとコード サンプルの詳細については、[認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)に関する記事を参照してください。 Web アプリまたは Web API が ASP.NET または ASP.NET Core で実行されている場合は、検証に対処する Microsoft.Identity.Web を使います。

#### v1.0 トークンと v2.0 トークン

- Web アプリ/API が v1.0 トークン (`ver` クレーム = "1.0") を検証している場合、Web API 用に構成された機関が v2.0 機関だとしても、v1.0 エンドポイント (`https://login.microsoftonline.com/{example-tenant-id}/.well-known/openid-configuration`) から OpenID Connect メタデータ ドキュメントを読み取る必要があります。
- Web アプリ/API が v2.0 トークン (`ver` クレーム = "2.0") を検証している場合、Web API 用に構成された機関が v1.0 機関だとしても、v2.0 エンドポイント (`https://login.microsoftonline.com/{example-tenant-id}/v2.0/.well-known/openid-configuration`) から OpenID Connect メタデータ ドキュメントを読み取る必要があります。

次の例では、アプリケーションが v2.0 アクセス トークンを検証していることを前提としています (したがって、v2.0 バージョンの OIDC メタデータ ドキュメントとキーを参照します)。 v1.0 トークンを検証する場合は、URL の "/v2.0" を削除してください。

#### 発行者を検証する

[OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html#IDTokenValidation) に "発行者識別子 [...] と表示されます。iss (発行者) 要求の値と正確に一致する必要があります。テナント固有のメタデータ エンドポイント ( `https://login.microsoftonline.com/aaaabbbb-0000-cccc-1111-dddd2222eeee/v2.0/.well-known/openid-configuration` や `https://login.microsoftonline.com/contoso.onmicrosoft.com/v2.0/.well-known/openid-configuration`など) を使用するアプリケーションの場合は、これがすべて必要です。

Microsoft Entra ID には、https://login.microsoftonline.com/common/v2.0/.well-known/openid-configuration で利用できるドキュメントのテナントに依存しないバージョンが与えられます。 このエンドポイントは、発行者の値 `https://login.microsoftonline.com/{tenantid}/v2.0` を返します。 アプリケーションでは、このテナントに依存しないエンドポイントを使って、次の変更を加えてすべてのテナントからのトークンを検証できます。

1. トークンの発行者要求がメタデータの発行者の値と正確に一致することを想定するのではなく、アプリケーションは発行者メタデータの `{tenantid}` 値を現在の要求のターゲットであるテナント ID に置き換え、完全一致を確認する必要があります。
2. アプリケーションでは、キーのスコープを制限するために、キー エンドポイントから返される `issuer` プロパティを使う必要があります。

    - `https://login.microsoftonline.com/{tenantid}/v2.0` のような発行者の値を持つキーは、一致するトークン発行者と共に使用できます。
    - `https://login.microsoftonline.com/9188040d-6c67-4c5b-b112-36a304b66dad/v2.0` のような発行者の値を持つキーは、完全一致でのみ使う必要があります。

    Microsoft Entra テナントに依存しないキー エンドポイント (https://login.microsoftonline.com/common/discovery/v2.0/keys) は、次のようなドキュメントを返します。

    ```
    {
      "keys":[
        {"kty":"RSA","use":"sig","kid":"A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u","x5t":"A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u","n":"spv...","e":"AQAB","x5c":["MIID..."],"issuer":"https://login.microsoftonline.com/{tenantid}/v2.0"},
        {"kty":"RSA","use":"sig","kid":"C2dE3fH4iJ5kL6mN7oP8qR9sT0uV1w","x5t":"C2dE3fH4iJ5kL6mN7oP8qR9sT0uV1w","n":"wEM...","e":"AQAB","x5c":["MIID..."],"issuer":"https://login.microsoftonline.com/{tenantid}/v2.0"},
        {"kty":"RSA","use":"sig","kid":"E3fH4iJ5kL6mN7oP8qR9sT0uV1wX2y","x5t":"E3fH4iJ5kL6mN7oP8qR9sT0uV1wX2y","n":"rv0...","e":"AQAB","x5c":["MIID..."],"issuer":"https://login.microsoftonline.com/9188040d-6c67-4c5b-b112-36a304b66dad/v2.0"}
      ]
    }
    ```
3. 標準の発行者要求ではなく、信頼境界として Microsoft Entra テナント ID (`tid`) 要求を使用するアプリケーションでは、テナント ID 要求が guid であり、発行者とテナント ID が一致していることを確認する必要があります。

多くのテナントからのトークンを受け入れるアプリケーションの場合、テナントに依存しないメタデータを使う方が効率的です。

注

Microsoft Entra テナントに依存しないメタデータでは、要求はテナント内で解釈される必要があります。標準の OpenID Connect の場合、要求は発行者内で解釈されます。 つまり、`{"sub":"ABC123","iss":"https://login.microsoftonline.com/aaaabbbb-0000-cccc-1111-dddd2222eeee/v2.0","tid":"aaaabbbb-0000-cccc-1111-dddd2222eeee"}` と `{"sub":"ABC123","iss":"https://login.microsoftonline.com/bbbbcccc-1111-dddd-2222-eeee3333ffff/v2.0","tid":"bbbbcccc-1111-dddd-2222-eeee3333ffff"}` は、`sub` は同じですが、`sub` のようなクレームは発行者/テナントのコンテキスト内で解釈されるため、異なるユーザーを記述しています。

#### 署名を検証

JWT には 3 つのセグメントがあり、`.` 文字で区切られています。 1 番目のセグメントは**ヘッダー**、2 番目は**本文**、3 番目は**署名**です。 署名セグメントを使用して、トークンの信頼性を評価します。

Microsoft Entra ID によって発行されるトークンは、RS256 など、業界標準の非対称暗号化アルゴリズムを使用して署名されます。 JWT のヘッダーには、トークンの署名に使用されたキーと暗号方法に関する情報が含まれます。

```json
{
  "typ": "JWT",
  "alg": "RS256",
  "x5t": "H4iJ5kL6mN7oP8qR9sT0uV1wX2yZ3a",
  "kid": "H4iJ5kL6mN7oP8qR9sT0uV1wX2yZ3a"
}
```

`alg` 要求はトークンの署名に使用されたアルゴリズムを示し、`kid` 要求はトークンの検証に使用された特定の公開キーを示します。

いつでも、Microsoft Entra ID は公開/秘密キー ペアの特定セットのいずれかを使用して、ID トークンに署名できます。 Microsoft Entra ID は定期的に使用可能なキー セットをローテーションするため、このキー変更を自動的に処理するようにアプリケーションを作成します。 Microsoft Entra ID によって使用される公開キーの更新を確認する適切な頻度は、24 時間間隔です。

署名の検証に必要な署名キー データは、次の場所にある [OpenID Connect メタデータのドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc#fetch-the-openid-configuration-document)を使用して入手します。

```
https://login.microsoftonline.com/common/v2.0/.well-known/openid-configuration
```

ヒント

ブラウザーで [URL](https://login.microsoftonline.com/common/v2.0/.well-known/openid-configuration) を試します

次の情報では、メタデータ ドキュメントについて説明します。

- OpenID Connect 認証を実行するために必要なさまざまなエンドポイントの場所などの、いくつかの有効な情報を含む JSON オブジェクトです。
- `jwks_uri` が含まれています。これは、トークンの署名に使用される秘密キーに対応する公開キーのセットの場所を示すものです。 `jwks_uri` にある JSON Web キー (JWK) には、特定の時点で使用されているすべての公開キー情報が含まれます。 [RFC 7517](https://tools.ietf.org/html/rfc7517) では JWK 形式が記述されています。 アプリケーションには、JWT ヘッダーの `kid` 要求を使用し、このドキュメントから、特定のトークンの署名に使用された秘密キーに対応する公開キーを選択できます。 その後、正しい公開キーと指定されたアルゴリズムを使用して、署名の検証を実行できます。

注

`kid` 要求を使用してトークンを検証します。 v1.0 トークンには `x5t` と `kid` の両方の要求が含まれますが、v2.0 トークンには `kid` 要求のみ含まれます。

署名の検証を実行する方法については、このドキュメントでは説明していません。 必要に応じて、署名の検証に役立つオープン ソース ライブラリが多数存在します。 ただし、Microsoft ID プラットフォームには、標準に対する 1 つのトークン署名拡張であるカスタム署名キーがあります。

[要求のマッピング](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization) 機能を使用した結果としてアプリケーションにカスタム署名キーがある場合は、アプリケーション ID を含む `appid` クエリ パラメーターを追加します。 検証には、アプリケーションの署名キー情報を指す `jwks_uri` を使用します。 例: `https://login.microsoftonline.com/{tenant}/.well-known/openid-configuration?appid=00001111-aaaa-2222-bbbb-3333cccc4444` には、`jwks_uri` の `https://login.microsoftonline.com/{tenant}/discovery/keys?appid=00001111-aaaa-2222-bbbb-3333cccc4444` が含まれます。

#### 発行者を検証する

ID トークンを検証する Web アプリ、およびアクセス トークンを検証する Web API は、トークンの発行者 (`iss` クレーム) を次に対して検証する必要があります。

1. アプリケーション構成 (機関) に関連付けられている OpenID connect メタデータ ドキュメントから取得できる発行者。 検証対象のメタデータ ドキュメントは、次の項目に応じて異なります。
    - トークンのバージョン
    - アプリケーションでサポートされているアカウント。
2. トークンのテナント ID (`tid` クレーム)、
3. 署名キーの発行者。

##### シングルテナント アプリケーション

[OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html#IDTokenValidation) には、「発行者識別子 [...] は、`iss`（発行者）クレームの値と正確に一致する必要があります」と記載されています。`https://login.microsoftonline.com/{example-tenant-id}/v2.0/.well-known/openid-configuration` や `https://login.microsoftonline.com/contoso.onmicrosoft.com/v2.0/.well-known/openid-configuration` など、テナント固有のメタデータ エンドポイントを使用するアプリケーションの場合。

シングル テナント アプリケーションは、次をサポートするアプリケーションです。

- 1 つの組織ディレクトリ内のアカウント (**example-tenant-id** のみ): `https://login.microsoftonline.com/{example-tenant-id}`
- 個人用 Microsoft アカウントのみ: `https://login.microsoftonline.com/consumers` (**consumers** はテナント 9188040d-6c67-4c5b-b112-36a304b66dad のニックネーム)

##### マルチテナント アプリケーション

Microsoft Entra ID では、マルチテナント アプリケーションもサポートされています。 これらのアプリケーションでは、次がサポートされます。

- 任意の組織ディレクトリ内のアカウント (任意の Microsoft Entra ディレクトリ): `https://login.microsoftonline.com/organizations`
- 任意の組織ディレクトリ (任意の Microsoft Entra ディレクトリ) 内のアカウント、および個人用 Microsoft アカウント (Skype、Xbox など): `https://login.microsoftonline.com/common`

これらのアプリケーションの場合、Microsoft Entra ID では、`https://login.microsoftonline.com/common/v2.0/.well-known/openid-configuration` と `https://login.microsoftonline.com/organizations/v2.0/.well-known/openid-configuration` のそれぞれで、テナントに依存しない OIDC ドキュメントのバージョンが公開されます。 これらのエンドポイントは発行者の値を返します。これは、`tenantid`: `https://login.microsoftonline.com/{tenantid}/v2.0` でパラメーター化されたテンプレートです。 アプリケーションでは、このテナントに依存しないエンドポイントを使用して、以下の要件を満たすことですべてのテナントからのトークンを検証できます。

- 署名キーの発行者を検証する
- トークン内の発行者クレームがメタデータの発行者の値と正確に一致することを想定するのではなく、アプリケーションは発行者メタデータの `{tenantid}` 値を現在の要求のターゲットであるテナント ID に置き換えて、完全一致 (トークンの `tid` クレーム) をチェックする必要があります。
- `tid` クレームが GUID であり、`iss` クレームが `https://login.microsoftonline.com/{tid}/v2.0` の形式であることを検証します。ここで、`{tid}` は `tid` クレームと完全に同一です。 この検証により、テナントが発行者に関連付けられ、さらに署名キーのスコープに関連付けられることで、信頼チェーンが作成されます。
- クレームのサブジェクトに関連付けられているデータを特定する際に、必ず `tid` クレームを使用します。 つまり、`tid` クレームは、ユーザー データへのアクセスに使用されるキーの一部である必要があります。

[OAuth 2.1 プロファイル (2026-08)](https://learn.microsoft.com/ja-jp/entra/identity-platform/oauth-oidc-protocol-versions) を使用するアプリの場合、`/common`および`/organizations`検出メタデータは、`{tenantid}`プレースホルダーではなく、要求されたパス (`.../common/oauth21/2026-08` など) を返します。 ID トークンと`/keys` エントリは、`{tenantid}` サフィックスを使用して、同じ`/oauth21/2026-08`および`tid`検証規則に従います。

#### 署名キーの発行者を検証する

v2.0 テナントに依存しないメタデータを使用するアプリケーションでは、署名キーの発行者を検証する必要があります。

##### 鍵ドキュメントおよび署名キー発行者

前述のように、OpenID Connect ドキュメントから、アプリケーションはトークンの署名に使用されるキーにアクセスします。 OpenIdConnect ドキュメントの **jwks\_uri** プロパティで公開されている URL にアクセスすることで、対応するキー ドキュメントを取得します。

```json
 "jwks_uri": "https://login.microsoftonline.com/{example-tenant-id}/discovery/v2.0/keys",
```

`{example-tenant-id}` の値は、GUID、ドメイン名、または **common**、\*\*organizations、**consumers** に置き換えることができます。

Azure AD v2.0 によって公開される `keys` ドキュメントには、この署名キーを使用する発行者がキーごとに含まれています。 たとえば、テナントに依存しない "common" キー エンドポイント `https://login.microsoftonline.com/common/discovery/v2.0/keys` は次のようなドキュメントを返します。

```json
{
  "keys":[
    {"kty":"RSA","use":"sig","kid":"A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u","x5t":"A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u","n":"spv...","e":"AQAB","x5c":["MIID..."],"issuer":"https://login.microsoftonline.com/{tenantid}/v2.0"},
    {"kty":"RSA","use":"sig","kid":"C2dE3fH4iJ5kL6mN7oP8qR9sT0uV1w","x5t":"C2dE3fH4iJ5kL6mN7oP8qR9sT0uV1w","n":"wEM...","e":"AQAB","x5c":["MIID..."],"issuer":"https://login.microsoftonline.com/{tenantid}/v2.0"},
    {"kty":"RSA","use":"sig","kid":"E3fH4iJ5kL6mN7oP8qR9sT0uV1wX2y","x5t":"E3fH4iJ5kL6mN7oP8qR9sT0uV1wX2y","n":"rv0...","e":"AQAB","x5c":["MIID..."],"issuer":"https://login.microsoftonline.com/9188040d-6c67-4c5b-b112-36a304b66dad/v2.0"}
  ]
}
```

##### 署名キー発行者の検証

アプリケーションでは、キーのスコープを制限するために、トークンの署名に使用されるキーに関連付けられているキー ドキュメントの `issuer` プロパティを使用する必要があります。

- `https://login.microsoftonline.com/9188040d-6c67-4c5b-b112-36a304b66dad/v2.0` のような GUID を含む発行者の値を持つキーは、トークン内の `iss` クレームと値が完全一致する場合にのみ使用する必要があります。
- `https://login.microsoftonline.com/{tenantid}/v2.0` のようなテンプレート化された発行者値を持つキーは、`iss` プレースホルダーのトークン内の `tid` クレームを置き換えた後、トークン内の `{tenantid}` クレームがこの値と一致する場合にのみ使用してください。

多くのテナントからトークンを受け入れるアプリケーションの場合、テナントに依存しないメタデータを使用する方がより効率的です。

注

Microsoft Entra テナントに依存しないメタデータでは、要求はテナント内で解釈される必要があります。標準の OpenID Connect の場合、要求は発行者内で解釈されます。 つまり、`{"sub":"ABC123","iss":"https://login.microsoftonline.com/{example-tenant-id}/v2.0","tid":"{example-tenant-id}"}` と `{"sub":"ABC123","iss":"https://login.microsoftonline.com/{another-tenand-id}/v2.0","tid":"{another-tenant-id}"}` は、`sub` は同じですが、`sub` のようなクレームは発行者/テナントのコンテキスト内で解釈されるため、異なるユーザーを記述しています。

##### まとめ

発行者と署名キー発行者の検証方法を要約した擬似コードを次に示します。

1. 構成されたメタデータ URL からキーを取り込みます
2. 公開されたキーのいずれかで署名されている場合はトークンをチェックし、そうでない場合は処理を失敗させます
3. kid ヘッダーに基づいて、メタデータ内のキーを特定します。 メタデータ ドキュメントのキーにアタッチされている "issuer" プロパティをチェックします。

    ```c
    var issuer = metadata["kid"].issuer;
    if (issuer.contains("{tenantId}", CaseInvariant)) issuer = issuer.Replace("{tenantid}", token["tid"], CaseInvariant);
    if (issuer != token["iss"]) throw validationException;
    if (configuration.allowedIssuer != "*" && configuration.allowedIssuer != issuer) throw validationException;
    var issUri = new Uri(token["iss"]);
    if (issUri.Segments.Count < 1) throw validationException;
    if (issUri.Segments[1] != token["tid"]) throw validationException;
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/accounts-overview"} -->
## Android での Microsoft ID プラットフォームのアカウントとテナント プロファイル - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/accounts-overview
- Summary: Android 用の Microsoft ID プラットフォーム アカウントの概要

この記事では、Microsoft ID プラットフォームにおける `account` の概要を示します。

Microsoft Authentication Library (MSAL) API では、*ユーザー* という用語が*アカウント* という用語に置き換えられています。 1 つの理由は、ユーザー (人間またはソフトウェア エージェント) が複数のアカウントを持っている場合がある、あるいは使用できるためです。 これらのアカウントは、ユーザー自身の組織、またはユーザーがメンバーになっている他の組織に存在する場合があります。

Microsoft ID プラットフォームのアカウントは、次のもので構成されます。

- 一意の識別子。
- アカウントの所有権/制御を示すために使用される 1 つまたは複数の資格情報。
- 次のような属性で構成される 1 つまたは複数のプロファイル:
    - 画像、名、姓、肩書、オフィス所在地
- アカウントには、権限のソースまたはレコードのシステムがあります。 これは、アカウントが作成され、そのアカウントに関連付けられている資格情報が格納される場所です。 Microsoft ID プラットフォームのようなマルチテナント システムでは、レコードのシステムは、アカウントが作成された `tenant` です。 このテナントは `home tenant` とも呼ばれます。
- Microsoft ID プラットフォームのアカウントには、次のレコードのシステムがあります。
    - Microsoft Entra ID (Azure Active Directory B2C を含む)。
    - Microsoft アカウント (Live)。
- Microsoft ID プラットフォームの外部にあるレコードのシステムからのアカウントは、次のような Microsoft ID プラットフォーム内で表されます。
    - 接続されたオンプレミス ディレクトリ (Windows Server Active Directory) からの ID
    - LinkedIn や GitHub などからの外部 ID。 このような場合、アカウントには、元のレコードのシステムと、Microsoft ID プラットフォーム内のレコードのシステムの両方があります。
- Microsoft ID プラットフォームでは、1 つのアカウントを使用して、複数の組織 (Microsoft Entra テナント) に属しているリソースにアクセスできます。
    - あるレコードのシステム (Microsoft Entra テナント A) からのアカウントで別のレコードのシステム (Microsoft Entra テナント B) のリソースにアクセスできることを記録するには、リソースが定義されているテナントでアカウントを表す必要があります。 これを行うには、システム B でシステム A からのアカウントのローカル レコードを作成します。
    - アカウントの表現である、このローカル レコードは、元のアカウントにバインドされます。
    - MSAL では、このローカル レコードを `Tenant Profile` として公開します。
    - テナント プロファイルには、役職、勤務先所在地、連絡先情報など、ローカル コンテキストに適したさまざまな属性を含めることができます。
- 1 つまたは複数のテナントにアカウントが存在する場合があるため、アカウントに複数のプロファイルが含まれる可能性があります。

注意

MSAL では、Microsoft アカウント システム (Live、MSA) を、Microsoft ID プラットフォーム内の別のテナントとして扱います。 Microsoft アカウント テナントのテナント ID は、`9188040d-6c67-4c5b-b112-36a304b66dad` です

### アカウントの概要図

[Image: アカウントの概要図]

上の図では:

- アカウント `bob@contoso.com` は、オンプレミスの Windows Server Active Directory (元のレコードのオンプレミス システム) に作成されます。
- アカウント `tom@live.com` は Microsoft アカウント テナントに作成されます。
- `bob@contoso.com`では、次の Microsoft Entra テナントの少なくとも 1 つのリソースにアクセスできます。
    - contoso.com (レコードのクラウド システム - レコードのオンプレミス システムにリンクされている)
    - fabrikam.com
    - woodgrovebank.com
    - `bob@contoso.com` 用のテナント プロファイルは、これらの各テナントに存在します。
- `tom@live.com`では、次の Microsoft テナントのリソースにアクセスできます。
    - contoso.com
    - fabrikam.com
    - `tom@live.com` 用のテナント プロファイルは、これらの各テナントに存在します。
- 他のテナントの Tom と Bob に関する情報は、レコードのシステムのものとは異なる場合があります。 役職や勤務先所在地などの属性が異なる場合があります。 各組織 (Microsoft Entra テナント) 内のグループやロールのメンバーである場合があります。 この情報を bob@contoso.com テナント プロファイルと呼びます。

図では、bob@contoso.com および tom@live.com で、異なる Microsoft Entra テナント内のリソースにアクセスすることができます。 詳細については、[Azure portal での Microsoft Entra B2B コラボレーション ユーザーの追加](https://learn.microsoft.com/ja-jp/entra/external-id/add-users-administrator)に関するページを参照してください。

### アカウントとシングル サインオン (SSO)

MSAL トークン キャッシュには、アカウントごとに*単一の更新トークン* が格納されます。 この更新トークンを使用して、複数の Microsoft ID プラットフォーム テナントからのアクセス トークンをサイレントに要求できます。 ブローカーがデバイス上にインストールされている場合、アカウントはブローカーによって管理され、デバイス全体のシングル サインオンが可能になります。

重要

企業-消費者間 (B2C) アカウントと更新トークンの動作は、Microsoft の他の ID プラットフォームとは異なります。 詳細については、「B2C ポリシーとアカウント」を参照してください。

### アカウント ID

MSAL のアカウント ID は、アカウント オブジェクト ID ではありません。 これは、Microsoft ID プラットフォーム内の一意性以外のものを伝えるために解析したり、依存したりすることを目的としたものではありません。

MSAL は、MSAL キャッシュで使用可能なアカウントの有効な識別子を使用してアカウントを検索できます。 たとえば、以下の場合は、各 ID が有効であるため、tom@live.com に対して常に同じアカウント オブジェクトが取得されます。

```java
// The following would always retrieve the same account object for tom@live.com because each identifier is valid

IAccount account = app.getAccount("<tome@live.com msal account id>");
IAccount account = app.getAccount("<tom@live.com contoso user object id>");
IAccount account = app.getAccount("<tom@live.com woodgrovebank user object id>");
```

### アカウントに関するクレームへのアクセス

また、MSAL では、アクセス トークンを要求するだけでなく、常に各テナントから ID トークンを要求します。 これは、常に次のスコープを要求することによって行われます。

- openid（オープンID認証プロトコル）
- プロフィール

ID トークンには要求のリストが含まれます。 `Claims` は、アカウントに関する名前と値のペアであり、要求を行うために使用されます。

前述のように、アカウントが存在する各テナントには、アカウントに関するさまざまな情報が格納される場合があり、役職や勤務先所在地などの属性が含まれますが、これらに限定されるものではありません。

アカウントは複数の組織のメンバーまたはゲストである場合がありますが、MSAL では、アカウントがメンバーとなっているテナントのリストを取得するためにサービスを照会することはありません。 代わりに、MSAL では、行われたトークン要求の結果として、アカウントが存在するテナントのリストが作成されます。

アカウント オブジェクトで公開される要求は、常に、アカウントの 'home tenant'/{authority} からの要求です。 そのアカウントがホーム テナントのトークンの要求に使用されていない場合、MSAL ではアカウント オブジェクトを介して要求を提供できません。 次に例を示します。

```java
// Pseudo Code
IAccount account = getAccount("accountid");

String username = account.getClaims().get("preferred_username");
String tenantId = account.getClaims().get("tid"); // tenant id
String objectId = account.getClaims().get("oid"); // object id
String issuer = account.getClaims().get("iss"); // The tenant specific authority that issued the id_token
```

ヒント

アカウント オブジェクトから利用可能な要求のリストを表示する場合は、「[ID トークン クレーム リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-token-claims-reference)」を参照してください。

ヒント

id\_token に追加の要求を含める場合は、[Microsoft Entra アプリに省略可能な要求を提供する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)に関するページを参照してください

#### テナント プロファイルの要求にアクセスする

他のテナントに示されているアカウントに関する要求にアクセスするには、まず、アカウント オブジェクトを `IMultiTenantAccount` にキャストする必要があります。 アカウントはすべてマルチテナントである場合がありますが、MSAL で利用できるテナント プロファイルの数は、現在のアカウントを使用してトークンを要求したテナントに基づいています。 次に例を示します。

```java
// Pseudo Code
IAccount account = getAccount("accountid");
IMultiTenantAccount multiTenantAccount = (IMultiTenantAccount)account;

multiTenantAccount.getTenantProfiles().get("tenantid for fabrikam").getClaims().get("family_name");
multiTenantAccount.getTenantProfiles().get("tenantid for contoso").getClaims().get("family_name");
```

### B2C ポリシーとアカウント

アカウントの更新トークンは、B2C ポリシー間では共有されません。 そのため、トークンを使用したシングル サインオンを行うことはできません。 これは、シングル サインオンできないことを意味するわけではありません。 シングル サインオンでは、シングル サインオンを有効にするために Cookie を利用できる対話型のエクスペリエンスを使用する必要があることを意味します。

また、MSAL では、異なる B2C ポリシーを使用してトークンを取得する場合、これらが個別のアカウントとして扱われ、それぞれに独自の ID があることを意味します。 アカウントを使用し、`acquireTokenSilent` を使ってトークンを要求する場合は、トークン要求で使用するポリシーに一致するアカウントのリストからアカウントを選択する必要があります。 次に例を示します。

```java
// Get Account For Policy

String policyId = "SignIn";
IAccount signInPolicyAccount = getAccountForPolicyId(app, policyId);

private IAccount getAccountForPolicy(IPublicClientApplication app, String policyId)
{
    List<IAccount> accounts = app.getAccounts();

    foreach(IAccount account : accounts)
   {
        if (account.getClaims().get("tfp").equals(policyId))
        {
            return account;
        }
    }

    return null;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/android-qr-code-pin-authentication"} -->
## Android アプリで QR コードと PIN 認証を設定する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/android-qr-code-pin-authentication
- Summary: Android 用 Microsoft Authentication Library を使用して QR コードと PIN 認証を使用するように Android アプリを構成する方法について説明します。

QR コード認証方法を使用すると、現場担当者は共有デバイス上のアプリにすばやく簡単にサインインできます。 ユーザーは、管理者が提供する一意の QR コードを使用し、PIN を入力してサインインできるため、ユーザー名とパスワードを入力する必要がなくなります。

*login.microsoft.com* で利用できる QR コード Web サインイン エクスペリエンスを使用できます。 このユーザー エントリ ポイントでは、開発者の変更は必要ありません。 ユーザーが [**サインイン オプション**] を選択&gt;**組織にサインイン**&gt;**QR コードでサインイン**します。 サインイン ページにエントリ ポイントを指定することで、QR コードのサインイン エクスペリエンスを最適化し、ユーザーが 2 回クリックする必要がなくなります。 QR コード認証方法を利用するために、アプリ開発者と [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference) は連携して作業します。

- アプリ開発者は、Android 用 Microsoft Authentication Library (MSAL) を使用して、QR コード認証の最適化されたエントリ ポイントをアプリに統合します。
- 認証ポリシー管理者は、Microsoft Entra ID で [認証方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-qr-code) を構成します。

### QR コード認証を使用するようにアプリを構成する

QR コード認証を使用するようにアプリを構成するには、`PreferredAuthMethod` オブジェクトで`AcquireTokenParameters`を QR に設定する必要があります。 次のコード スニペットは、QR コード認証を使用するようにアプリを構成する方法を示しています。

```java
final AcquireTokenParameters acquireTokenParameters = 
    new AcquireTokenParameters.Builder()
    .startAuthorizationFromActivity(activity)
    .withLoginHint(requestOptions.getLoginHint())
     .forAccount(requestOptions.getAccount())
     .withPrompt(requestOptions.getPrompt())
     .withPreferredAuthMethod(PreferredAuthMethod.QR)
     .withCallback(getAuthenticationCallback(callback))
     .build(); 
```

`PreferredAuthMethod`は `PreferredAuthMethod.QR` に設定され、QR コード認証方法を使用することを指定します。 この方法を使用すると、ユーザーは QR コードをスキャンし、自分のピンを入力して認証できます。

`AcquireTokenParameters` オブジェクトを構成したら、`acquireToken` メソッドを呼び出して認証プロセスを開始できます。 次のコード スニペットは、 `AcquireTokenParameters` オブジェクトを使用してトークンを取得する方法を示しています。

```java
// Create the MultipleAccountPublicClientApplication instance with the given configuration
final MultipleAccountPublicClientApplication mpca = new MultipleAccountPublicClientApplication(config);

// Pass the acquireTokenParameters object to the acquireToken function
mpca.acquireToken(acquireTokenParameters);

```

これにより、推奨される QR コード認証方法を含む、指定されたパラメーターを使用してトークン取得プロセスが開始されます。

### 優先する認証方法を取得する

QR コード認証方法は、Microsoft Authenticator アプリ上の [管理対象 Android Enterprise デバイスのアプリ構成ポリシー](https://learn.microsoft.com/ja-jp/mem/intune/apps/app-configuration-policies-use-android) を使用して認証ポリシー管理者によって構成 `preferred_auth_method` 、 `qrpin`と同じ設定になります。

[Image: QR コード認証を構成する方法を示すスクリーンショット。]

`getPreferredAuthMethod` オブジェクトで `mpca` メソッドを呼び出すことで、現在のアカウントの優先認証方法を取得できます。 次のコード スニペットは、現在のアカウントの優先認証方法を取得する方法を示しています。

```java
mpca.getPreferredAuthConfiguration()
```

`getPreferredAuthConfiguration`方法では、Microsoft Authenticator アプリをデバイスにインストールする必要があります。 Microsoft Authenticator アプリがインストールされていない場合、メソッドは `None`を返します。

### カメラの同意プロンプトを表示しない

既定では、QR コードと PIN 認証は、カメラを使用して QR コードをスキャンする必要があるたびに、ユーザーにカメラのアクセス許可を求めます。 ただし、管理者はこの動作を抑制し、カメラのアクセス許可の要求をスキップできます。

[Image: Android QR コードと PIN 認証プロンプトを示すスクリーンショット。]

これは、Microsoft Authenticator アプリの管理対象 Android Enterprise デバイス用のアプリ構成ポリシーを通じて認証ポリシー管理者によって構成され、を`sdm_suppress_camera_consent`に設定する点で、`true`の構成方法と同様です。

この設定が有効な場合:

- OS レベルでカメラのアクセス許可が既に付与されている場合、アプリにはカメラの同意プロンプトは表示されません。
- ユーザーは、アクセス許可要求を繰り返すことなく、よりスムーズな認証エクスペリエンスを実現できます。
- QR コードのスキャン フローは、マネージド デバイスに対してより合理化されます。

この構成は、デバイスが管理され、IT 管理者がカメラのアクセス許可を事前に構成できるエンタープライズ環境で役立ちます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/app-objects-and-service-principals"} -->
## Microsoft Entra ID のアプリケーションとサービス プリンシパル - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals
- Summary: Microsoft Entra ID におけるアプリケーションとサービス プリンシパルの各オブジェクト間のリレーションシップについて説明します。

この記事では、Microsoft Entra ID のアプリケーション登録、アプリケーション オブジェクト、およびサービス プリンシパルの概要、使用方法、相互関係について説明します。 アプリケーションのアプリケーション オブジェクトと対応するサービス プリンシパル オブジェクトの間の関係を示すために、マルチテナントのシナリオ例も紹介します。

### アプリケーションの登録

ID およびアクセス管理の機能を Microsoft Entra ID に委任するには、アプリケーションを Microsoft Entra テナントに登録する必要があります。 アプリケーションを Microsoft Entra ID に登録するとき、アプリケーションの ID 構成を作成します。これによって Microsoft Entra ID との統合が可能になります。 アプリを登録するときに、そのアプリが[シングル テナント](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-and-multi-tenant-apps#who-can-sign-in-to-your-app)か[マルチテナント](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-and-multi-tenant-apps#who-can-sign-in-to-your-app)かを選択し、必要に応じて[リダイレクト URI](https://learn.microsoft.com/ja-jp/entra/identity-platform/reply-url) を設定します。 アプリを登録する手順については、[アプリの登録に関するクイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)を参照してください。

アプリの登録が完了すると、ホーム テナントまたはディレクトリ内に存在するアプリ (アプリケーション オブジェクト) のグローバルに一意なインスタンスが作成されます。 また、アプリにグローバルに一意な ID (アプリまたはクライアント ID) も割り当てられます。 シークレットまたは証明書とスコープを追加してアプリを機能させたり、サインイン ダイアログでアプリのブランド化をカスタマイズしたりすることができます。

アプリケーションを登録すると、ホーム テナントにアプリケーション オブジェクトとサービス プリンシパル オブジェクトが自動的に作成されます。 Microsoft Graph API を使用してアプリケーションを登録または作成する場合、サービス プリンシパル オブジェクトの作成は別の手順です。

### アプリケーション オブジェクト

Microsoft Entra アプリケーションは、その唯一のアプリケーション オブジェクトによって定義されます。アプリケーション オブジェクトは、アプリケーションの登録先の Microsoft Entra テナント (アプリケーションの "ホーム" テナントという) 内にあります。 アプリケーション オブジェクトは、1 つ以上のサービス プリンシパル オブジェクトを作成するためのテンプレートまたはブループリントとして使用されます。 サービス プリンシパルは、アプリケーションが使用されるすべてのテナントに作成されます。 オブジェクト指向プログラミングのクラスと同様に、アプリケーション オブジェクトには、作成されたすべてのサービス プリンシパル (またはアプリケーション インスタンス) に適用されるいくつかの静的プロパティがあります。

アプリケーション オブジェクトでは、アプリケーションの 3 つの側面について説明します。

- サービスがアプリケーションにアクセスするためにトークンを発行する方法
- アプリケーションがアクセスする必要があるリソース
- アプリケーションが実行できるアクション

**Microsoft Entra 管理センター**の [\[アプリの登録\]](https://entra.microsoft.com) ページを使用して、ホーム テナントのアプリケーション オブジェクトを一覧表示し、管理することができます。

[Image: [アプリの登録] ブレード]

アプリケーション オブジェクトのプロパティのスキーマは、Microsoft Graph [Application エンティティ](https://learn.microsoft.com/ja-jp/graph/api/resources/application)によって定義されています。

### サービス プリンシパル オブジェクト

Microsoft Entra テナントによってセキュリティ保護されているリソースにアクセスするには、アクセスを必要とするエンティティをセキュリティ プリンシパルで表す必要があります。 この要件は、ユーザー (ユーザー プリンシパル) とアプリケーション (サービス プリンシパル) の両方に当てはまります。 セキュリティ プリンシパルは、その Microsoft Entra テナント内のユーザー/アプリケーションのアクセス ポリシーとアクセス許可を定義します。 これにより、サインイン時のユーザー/アプリケーションの認証、リソースへのアクセス時の承認などのコア機能を利用できるようになります。

サービス プリンシパルには、次の 3 種類があります。

- **アプリケーション** - この種類のサービス プリンシパルは、単一のテナントまたはディレクトリ内のグローバル アプリケーション オブジェクトのローカル表現、つまりアプリケーション インスタンスです。 この場合、サービス プリンシパルは、アプリケーション オブジェクトから作成された具象インスタンスであり、そのアプリケーション オブジェクトから特定のプロパティが継承されます。 サービス プリンシパルは、アプリケーションが使用される各テナントで作成され、グローバルに一意なアプリ オブジェクトが参照されます。 サービス プリンシパル オブジェクトには、特定のテナント内でアプリが実際に実行できること、アプリにアクセスできるユーザー、アプリからアクセスできるリソースを定義します。

    アプリケーションが (登録または同意によって) テナント内のリソースへのアクセス許可を与えられると、サービス プリンシパル オブジェクトが作成されます。 アプリケーションを登録すると、サービス プリンシパルが自動的に作成されます。 Azure PowerShell、Azure CLI、Microsoft Graph、およびその他のツールを使用して、テナントにサービス プリンシパル オブジェクトを作成することもできます。
- **マネージド ID** - この種類のサービス プリンシパルは、[マネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) を表す目的で使用されます。 マネージド ID により、開発者は資格情報を管理する必要がなくなります。 マネージド ID は、Microsoft Entra 認証をサポートするリソースに接続するときに使う ID をアプリケーションに提供します。 マネージド ID が有効になっている場合、そのマネージド ID を表すサービス プリンシパルがテナントに作成されます。 マネージド ID を表すサービス プリンシパルには、権利やアクセス許可を付与できますが、直接更新したり変更を加えたりすることはできません。 マネージド ID を表すサービス プリンシパルには、(上記のアプリケーションの種類とは異なり) アプリ オブジェクトが関連付けられません。
- **レガシ** - この種類のサービス プリンシパルは、レガシ アプリを表します。これは、アプリの登録前に作成されたアプリ、またはレガシ エクスペリエンスを使用して作成されたアプリです。 レガシ サービス プリンシパルには、資格情報、サービス プリンシパル名、応答 URL など、許可されているユーザーが編集できるプロパティを割り当てることができますが、アプリの登録は関連付けられません。 このサービス プリンシパルは、その作成元のテナントでのみ使用できます。

サービス プリンシパル オブジェクトのプロパティのスキーマは、Microsoft Graph [ServicePrincipal エンティティ](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal)によって定義されています。

Microsoft Entra 管理センターの **[エンタープライズ アプリケーション]** ページを使用して、テナントのサービス プリンシパルを一覧表示および管理することができます。 サービス プリンシパルのアクセス許可、ユーザーが同意したアクセス許可、その同意を行ったユーザー、サインイン情報などを確認できます。

[Image: エンタープライズ アプリ ブレード]

### アプリケーション オブジェクトとサービス プリンシパル間のリレーションシップ

アプリケーション オブジェクトは、すべてのテナントで使用するアプリケーションの "*グローバル*" 表現であり、サービス プリンシパルは、特定のテナントで使用する "*ローカル*" 表現です。 アプリケーション オブジェクトは、対応するサービス プリンシパル オブジェクトの作成に使用するために、一般的な既定のプロパティが*派生*するテンプレートとして機能します。

アプリケーション オブジェクトには以下があります。

- ソフトウェア アプリケーションとの 1 対 1 の関係
- 対応するサービス プリンシパル オブジェクトとの 1 対多のリレーションシップ。

サービス プリンシパルは、テナントによってセキュリティ保護されているリソースにサインインまたはアクセスするための ID を確立できるように、アプリケーションが使用される各テナントで作成する必要があります。 シングルテナント アプリケーションには、アプリケーション登録中に作成され、使用が同意されたサービス プリンシパルが (そのホーム テナントに) 1 つだけあります。 マルチテナント アプリケーションには、そのテナントのユーザーが使用に同意した各テナントで作成されたサービス プリンシパルもあります。

#### アプリに関連するサービス プリンシパルを一覧表示する

アプリケーション オブジェクトに関連するサービス プリンシパルを見つけることができます。

## [ブラウザー](#tab/browser)
Microsoft Entra 管理センターで、アプリケーション登録の概要に移動します。 **[ローカル ディレクトリでのマネージド アプリケーション]** を選びます。

[Image: 概要の [ローカル ディレクトリでのマネージド アプリケーション] オプションを示すスクリーン ショット。]

## [PowerShell](#tab/azure-powershell)
Microsoft Graph PowerShell を使用する:

```azurepowershell
Get-MgServicePrincipal -Filter "appId eq '{AppId}'"
```

## [Azure CLI](#tab/azure-cli)
Azure CLI の使用:

```azurecli
az ad sp list --filter "appId eq '{AppId}'"
```

---

#### アプリケーションの変更と削除の結果

アプリケーション オブジェクトに加えたすべての変更は、アプリケーションのホーム テナント (アプリケーションが登録されたテナント) にだけ存在するサービス プリンシパル オブジェクトにも反映されます。 つまり、アプリケーション オブジェクトを削除すると、そのホーム テナントのサービス プリンシパル オブジェクトも削除されます。 ただし、アプリの登録 UI からそのアプリケーション オブジェクトを復元しても、対応するサービス プリンシパルは復元されません。

完全削除ではなく一時的な中断が必要なアプリケーションの場合は、 [アプリケーションを非アクティブ化](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/deactivate-application-portal)できます。 非アクティブ化により、調査または将来の再アクティブ化のためにアプリケーション オブジェクトとサービス プリンシパルを保持しながら、新しいトークンの発行が防止されます。

アプリケーションとそのサービス プリンシパル オブジェクトの削除と復元について詳しくは、[アプリケーションとサービス プリンシパル オブジェクトの削除と復元](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/delete-recover-faq)に関する記事を参照してください。

### 例

次の図は、**HR アプリ**という名前のサンプル マルチテナント アプリケーションを基に、アプリケーションのアプリケーション オブジェクトと、対応するサービス プリンシパル オブジェクトの間のリレーションシップを表しています。 このサンプル シナリオには、次の 3 つの Microsoft Entra テナントがあります。

- **Adatum** - **HR アプリ**を開発した会社が使用するテナント
- **Contoso** - **HR アプリ**のコンシューマーである Contoso という組織が使用するテナント
- **Fabrikam** - Contoso と同じく **HR アプリ**のコンシューマーである Fabrikam という組織が使用するテナント

[Image: アプリ オブジェクトとサービス プリンシパル オブジェクトの間のリレーションシップ]

このサンプル シナリオの内容:

| 手順 | 説明 |
| --- | --- |
| 1 | アプリケーションとサービス プリンシパル オブジェクトを、アプリケーションのホーム テナント内に作成するプロセスです。 |
| 2 | Contoso と Fabrikam の管理者が同意を終えると、それぞれの会社の Microsoft Entra テナント内にサービス プリンシパル オブジェクトが作成され、それに管理者が付与したアクセス許可が割り当てられます。 HR アプリは、個々のユーザー用として、ユーザーによる同意を許可するように構成/設計することができる点にも注目してください。 |
| 3 | HR アプリケーション (Contoso と Fabrikam) のコンシューマー テナントにそれぞれ独自のサービス プリンシパル オブジェクトが作成されます。 それぞれ実行時におけるアプリケーションのインスタンスの使用を表し、それぞれの管理者によって同意されたアクセス許可によって管理されます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/app-only-access-primer"} -->
## Microsoft ID プラットフォームでのアプリ専用アクセスのシナリオ - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/app-only-access-primer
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
- Summary: 埋め込みネイティブ認証によってアプリケーションがインターフェイスを制御し、Microsoft Entra 外部 ID が認証を制御する方法を理解します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

埋め込みネイティブ認証は、アプリケーションがサインアップ、サインイン、パスワード リセットを提示できる一方で、Microsoft Entra 外部 ID が資格情報を検証し、認証要件を適用する認証アプローチです。 アプリはインターフェイスを制御し、ネイティブ認証 API によって返されるアクション、使用可能なメソッド、およびリンクを処理します。

### API バージョンの範囲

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

構成ガイドと API リファレンスを使用して直接統合するか、文書化された JavaScript、Android、または Apple SDK を使用します。 React Next.js サンプルの [SDK クイック スタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-native-authentication) 、Kotlin の例の [Android ガイド](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-android) 、または Swift の例の [iOS ガイド](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-ios) に従ってください。

JavaScript と TypeScript の場合は、MSAL ブラウザーで V2 SDK API を使用します。 [JavaScript SDK の概要](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-javascript-sdk)では、共有エントリ ポイント、結果の状態、およびエラー処理について説明します。 SDK をインストールしても、テナントでの認証方法は有効になりません。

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

<!-- MSL-PAGE {"url":"entra/identity-platform/concept-native-authentication-cors"} -->
## 組み込みネイティブ認証の CORS の概念 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-cors
- Summary: 埋め込みネイティブ認証と BYO UX Web サイトを使用した SPA の CORS とプロキシの要件、およびネイティブ Android および iOS 呼び出しで CORS が必要ない理由について理解します。

クロスオリジン リソース共有 (CORS) は、ブラウザー コードが別の配信元からの応答を読み取ることができるかどうかを制御します。 埋め込みネイティブ認証と Bring Your Own UX (BYO UX) Web サイトを使用するシングルページ アプリケーション (SPA) には、ネイティブ認証 API へのクロスオリジン呼び出し用のプロキシまたはエッジ CORS ポリシーが必要です。

ネイティブ HTTP トランスポートを介して API を呼び出す Android アプリと iOS アプリでは、CORS または CORS プロキシは必要ありません。 これらは、構成されたサービス機関に直接連絡します。 この記事の要件は、ネイティブ API 呼び出しではなく、ブラウザー要求に適用されます。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

### ブラウザー CORS が適用される理由

通常、ブラウザー アプリとそのテナント認証エンドポイントの配信元は異なります。 クロスオリジン要求の場合、ブラウザーは、アプリケーション コードに応答を公開する前に、サーバーの CORS 応答ヘッダーを確認します。

配信元には、スキーム、ホスト、ポートが含まれます。 親ドメインを共有しても、2 つのオリジンは同じにはなりません。

API の JSON `POST` 要求とパスワード更新 `PUT` 要求には、プレフライト チェックが必要です。 ブラウザーは、認証要求を送信する前に、要求されたメソッドとヘッダーを使用して `OPTIONS` を送信します。 `client-request-id`などのヘッダーもプレフライトをトリガーします。 フォームでエンコードされた OAuth 要求は、同じ統合の一部です。そのメソッドとヘッダーによって、プレフライトが必要かどうかが決まります。

埋め込み Web ビューで実行されている場合でも、ブラウザー コードは CORS の対象となります。 CORS はブラウザーの応答アクセスを管理します。呼び出し元認証と不正使用防止には、個別の制御が必要です。

### プロキシが必要な理由

ネイティブ認証サービスは、API 要求を解析するか、その資格情報アクションを呼び出す前に、 `OPTIONS` を処理します。 空の HTTP `200`を返します。 要求に `Origin`が含まれている場合、サービスはアクションの受け入れられたメソッドをアドバタイズし、要求されたヘッダーを `Access-Control-Allow-Headers`にエコーします。 追加のプレフライト機能フラグは必要ありません。

サービスは、 `Access-Control-Allow-Origin` または `Access-Control-Allow-Credentials`を提供しません。 プロキシまたはエッジは、明示的な許可されたオリジン ポリシーを提供します。 このサービスは、サービスのプリフライト応答を転送したり、検証済みのプリフライトに対してローカルで応答したりすることができます。 外側の HTTP `200` を含む HTML エラー ページは、成功したプリフライト応答ではありません。

プロキシは、API 操作、本文、およびトランザクションの状態を保持します。 アップストリーム `Origin` ヘッダーの転送または省略は実装上の選択肢であり、削除が必須というわけではありません。 選択を一貫して適用し、認可、ネイティブ操作、トークン交換を一緒に確認します。

### サービス権限とプロキシ転送

この記事で説明するブラウザー統合では、埋め込みネイティブ認証と BYO UX サービス API URL では、テナント検証済みのカスタム認証ドメインとテナント GUID が使用されます。

```text
https://<tenant-verified-custom-domain>/<tenant-GUID>
```

たとえば、サービス提供機関は `https://login.contoso.com/aaaabbbb-0000-cccc-1111-dddd2222eeee` である可能性があります。 ローカル トランスポート プレフィックスは代わりに `http://localhost:3001/api` である場合があります。 これらの値は、さまざまな目的に使用されます。

| Value | Purpose |
| --- | --- |
| **サービス認証機関** | テナントの認証サービスを識別します。 このカスタム ドメインとテナント GUID をアップストリーム認証機関として構成し、サービスから返されたリンクをこれに基づいて検証します。 |
| **トランスポート プレフィックス** | ブラウザー向けのプロキシを識別します。 これは、転送用の検証済み API 要求の authority の部分を置き換えることはできますが、サービスの権限やトランザクションを変更することはありません。 |

JavaScript SDK は、返された HAL リンクを `customAuth.authApiProxyUrl`の原点に対して解決し、パスとクエリ文字列を保持します。 プロキシは、最初の OAuth 要求と、返されたリンクからのテナント プレフィックス付きパスの両方を処理する必要があります。

これらのブラウザー統合では、`ciamlogin.com` アドレスをアプリケーションのサービス API オーソリティとして構成しないでください。 検証済みのカスタム ドメインの背後でプラットフォームが管理するオリジン ルーティングを行っても、この要件が免除されるわけではありません。 ネイティブ HTTP トランスポートを使用するブラウザー以外のクライアントでは、カスタム ドメインは必要ありません。 詳細は、[API 権限の構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app#configure-the-api-authority)を参照してください。

### プロキシの要件

リバース プロキシでこれらの設定を構成してください。 API の本文とサービスの状態コードを直接転送します。

| Setting | Configuration |
| --- | --- |
| **アップストリーム機関** | `https://<tenant-verified-custom-domain>/<tenant-GUID>`を固定の宛先として設定します。 カスタム ドメイン エッジの場合は、プラットフォームの文書化されたサービス配信元の構成を使用します。 |
| **ルート** | テナント GUID プレフィックスの下で `/api/v2.0/*`、 `/oauth2/v2.0/authorize-challenge`、および `/oauth2/v2.0/token` を許可します。 |
| **メソッドとプレフライト** | `POST`、パスワード更新`PUT`、および`OPTIONS`を有効にします。 プリフライト処理をローカルで行うか、サービスに転送します。 設定されたメソッドとヘッダーのみを許可し、`Access-Control-Allow-Methods: POST, PUT` を返します。 |
| **ブラウザーのオリジン** | `Access-Control-Allow-Origin`をアプリの正確なオリジン（`https://app.contoso.com`など）に設定します。 エラー応答の場合も含め、`Origin` に一致するリクエストに対してのみ返してください。 |
| **許可されたリクエスト ヘッダー** | `Access-Control-Allow-Headers` を `Content-Type, Accept, client-request-id` に設定します。 Microsoft Authentication Library (MSAL) クライアントでは、`x-client-sku`、`x-client-ver`、`x-client-os`、`x-client-cpu`、`x-client-current-telemetry`、および `x-client-last-telemetry` も許可します。 |
| **公開された応答ヘッダー** | `Access-Control-Expose-Headers` を `Retry-After, client-request-id, x-ms-request-id, x-ms-clitelem` に設定します。 |
| **キャッシュ** | プロキシと CDN のキャッシュを無効にします。 すべての応答に `Cache-Control: no-store` を追加します。 |
| **リダイレクトと失敗** | アップストリームの自動リダイレクトを無効にし、レスポンスの `Location` ヘッダーを削除します。 接続失敗とタイムアウトに対して明示的なプロキシ エラーを返します。 |

[API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication)では、操作固有のメソッド、ヘッダー、要求本文、および応答を定義します。

### プロキシの実装

同じプロキシ コントラクトを満たす、ローカル、テスト、または運用環境向けの実装を選択します。

- [ローカル プロキシ](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-local) は、ローカル ブラウザーの開発とデバッグのためのものです。 共有テスト環境や運用環境には適していません。
- ホストされている非運用環境での統合テスト用の[Azure Functionsプロキシ](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-azure-functions)。 このサンプルは、提供されている本番環境には適していません。
- [Azure Front Door プロキシ](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-front-door) (テナントのカスタム認証ドメインで CORS ポリシーを使用する運用環境向け)。

Warning

パブリックにアクセスできるプロキシは、認証トラフィックを中継したり、リソースを消費したりするために悪用される可能性があります。

お使いの環境におけるこれらのリスクを確認し、デプロイを組織のセキュリティ標準に合わせて調整します。 要件に応じて、認証フローを維持しながら、レート制限、ネットワーク制限、監視、要求と応答のヘッダー ポリシーを検討してください。

[JavaScript SDK クイック スタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-native-authentication)では、カスタム ドメイン エッジで CORS ポリシーを使用します。

Front Door アプローチを運用環境で使用する前に、デプロイを検証し、環境の容量、コスト、アクセス制御、診断の保持、復旧手順を確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/concept-native-authentication-flow"} -->
## ネイティブ認証フローの概念 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-flow
- Summary: Native Authentication API における認証、継続トークン、アクション、メソッドの選択、ポリシーに基づく相互作用について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

ネイティブ認証フローは、応答ドリブン トランザクションです。 Microsoft Entra 外部 IDは、現在の状態、必要なアクション、および許可された操作を返します。 アプリケーションはインターフェイスを提示し、ユーザーの選択またはアプリケーション フロー ロジックを使用して許可される操作を選択します。

### 体験のすべての行程に承認が伴います

最初の承認チャレンジ要求には、アプリケーション ID、要求されたスコープ、および省略可能なクレームが含まれます。 認証が必要な場合、その `401 InsufficientAuthorization` 応答には、後続トークンと体験リンクが含まれます。 この応答は、失敗したパスワード チェックではなく、対話するための招待です。

認証、ネイティブ通信、トークン交換には、構成されたサービス権限の整合性を保って使用してください。 Native Authentication API V2 には、ブラウザー ベースのアプリ (SPA など) のテナント検証済みカスタム ドメインが必要ですが、ネイティブ HTTP トランスポートを使用する iOS アプリや Android アプリなど、ブラウザー以外のクライアントには必要ありません。 この例では、カスタム ドメインとテナント GUID を使用します。 詳細は、[業務と権限](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#operations-and-authority)を参照してください。

サービスが `state: continue` を返した場合、サインイン、新規登録、パスワードのリセットはいずれも認証処理に戻ります。 アプリケーションは、返された `continue` リンクに最新の継続トークンを送信します。 その後、トークン エンドポイントで、結果として得られた認可コードをトークンと交換します。

パスワード検証、アカウントの作成、またはパスワードの更新後、アプリは残りのポリシー要件を処理し、トークンを要求する前に承認を再開します。

これらの認証境界は、組み込みネイティブ認証について説明しています。 BYO UX は、ブラウザーへの引き継ぎと返される完了リンクの間で、共通のネイティブ操作を採用しています。 そのセルフホスト型ページでは、`/authorize-challenge` が開始または再開されません。依存アプリケーションが、元のブラウザー認証フローを完了します。 [認証方法を選択する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-choose-authentication-approach#when-to-use-bring-your-own-ux)を参照してください。

| 限界値 | 要求または応答 |
| --- | --- |
| **承認を開始する** | フォーム でエンコードされた `client_id`、 `scope`、 `response_type=code`、および省略可能な `claims`。 |
| **体験を入力する** | OAuth 応答から最上位の `sign_in`、`sign_up`、または `reset_password` URL と `continuation_token` を取得します。 |
| **Interact** | `continuationToken`、状態、アクション、リンクを含む JSON 要求と HAL 応答。 |
| **認可の再開** | フォーム エンコードされた `continuation_token`。現在の応答で継続が許可されている場合にのみ送信されます。 |
| **リクエスト トークン** | フォーム エンコード方式による認証コード交換。 |

次のシーケンスは、認可境界と応答ドリブンの相互作用ループを示しています。 図の順序をハードコーディングするのではなく、現在の応答に従います。

[!\[認可から応答ドリブンの対話を経てトークン交換に至るネイティブ認証のシーケンス図。\](media/native-authentication-v2/native-authentication-sequence.svg)
 `state: continue` では、アプリケーションは返されたリンクを介して認可を再開し、認可コードを受け取り、そのコードをトークンと交換します。 以前の操作を完了しても、トークンは発行されません。](media/native-authentication-v2/native-authentication-sequence.svg#lightbox)

### 現在の応答はコントロール モデルです

ネイティブ認証の応答が成功するたびに、それまでの対話モデルが置き換えられます。 テナント ポリシー、アプリケーションのユーザー フロー、トランザクションの状態は、アクションを追加、繰り返し、または並べ替えることができます。 アプリは、最新の応答から操作を選択し、返される要件に合わせて画面を整理します。

| 状態またはアクション | クライアントにとっての意味 |
| --- | --- |
| **`interactionRequired`** | 許可された操作によって `action` を処理し、必要に応じてユーザー入力を収集します。 |
| **`continue`** | `_links.continue` をフォローして、認証を続行します。 |
| **`redirect`** | ネイティブ トランザクションを停止します。 この応答には、継続トークンまたはブラウザーの URL なしで、 `state`のみを含めることができます。 設定済みのブラウザー サインインによって、新しい試行が開始されます。 |
| **`discover`** | ユーザーのサインイン ID を取得します。 |
| **`disambiguate`** | `state: interactionRequired` の下にあるアカウントの選択を特定します。 |
| **`collectAttributes`** | 要求されたサインアップ属性を収集します。 |
| **`challenge`** | 選択したメソッドのチャレンジを開始します。 |
| **`verify`** | 要求されたパスワードまたはワンタイム パスコードを送信します。 |
| **`enroll`** | 提示されている方法を選択し、その登録情報を送信します。 |
| **`activate`** | 1 回限りのパスコードを送信して、登録済みメソッドをアクティブにします。 |
| **`update`** | 新しいパスワードを送信します。 |
| **`poll`** | 非同期のパスワード更新を確認します。 |

たとえば、サインインでは、パスワードメソッド、検証アクション、多要素認証 (MFA) 用の電子メールまたは SMS メソッドを返すことができます。 このアプリは、認証を再開する前に、その追加の要素を処理します。

登録時にメールアドレスを入力すると、すぐにパスコードが送信され、`verify` が返されます。 アプリはそのパスコードを収集し、返された検証リンクを使用します。

個々の操作を完了しても、アプリケーションにトークンがあることを意味するわけではありません。 ここで説明するネイティブ ジャーニーでは、`continue` は認可の再開を許可し、後続のコード交換はトークンを取得します。 `completed`状態は、その操作の完了を示します。必ずしもサインインした結果を示したり、別のリンクを含めたりするとは限りません。

### 後続トークンは、次の操作をバインドします

継続トークンは、特定のステージでのトランザクションを表します。 テナント、クライアント、シナリオ、および現在のアクションにバインドされます。 OAuth メッセージには `continuation_token`という名前が付けられます。ネイティブ認証メッセージでは、`continuationToken`という名前が付けられます。

アクティブなトランザクションの最新のトークンのみを保持します。 同じ応答からのリンクとペアリングします。 トランザクションを超えてパース、変更、ログ記録、永続化したり、別のユーザーや体験に使用したりしないでください。 古いトークンを再使用するのではなく、期限切れになったら認可をやり直します。

文書化されている既定の有効期間は、個々の継続トークンに対して 10 分です。 新しいトークンは、一連の流れ全体を延長できる保証にはなりません。 継続トークンとワンタイム パスコードには、個別の有効期間があります。有効期限はサービスの応答に従って処理してください。

メソッド ID と返される URL は不透明です。 ネイティブ認証 API の例では、 `/api/v2.0`を使用します。 返されたリンクに従います。バージョンを置き換えたり、メソッドの種類から URL を構築したりしないでください。 設定された authority origin に対して相対リンクを解決し、資格情報を送信する前に宛先を検証します。

### メソッドの検出はメソッドの登録ではありません

メソッド リソースは、利用可能な認証方法を記述します。 その `type`、マスクされた `hint`、オプションの `isPreferred`、リンクにより、アプリは選択肢を表示し、課題を完了させることができます。 `codeLength` は、返された際のパスコード入力の長さを表します。

`challenge`と`verify`のリンクは、利用可能なメソッドに対して機能します。 メソッドの登録は、独自のアクションと要求コントラクトを使用した個別のポリシー駆動型操作です。 プロファイル属性コレクションにも個別のコントラクトがあります。

インライン メソッドの登録では、`enroll` アクションと `activate` アクションを使用します。 電話での登録では `type: phone` と `channels: ["sms"]` を通知し、メールでの登録では `type: email` を使用します。 アクティベーションにより、資格情報の`verify` リンクではなく、ルート `otp` フィールドのコードが`activate` リンクに送信されます。 登録は MFA 要件を満たすことができるため、別のチャレンジは保証されません。 [認証方法の登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#authentication-method-enrollment)を参照してください。

### ポリシーと属性の相互作用

ユーザー フローは、電子メールのサインアップ方法と要求された属性を決定します。 Email-with-password サインアップでは、パスワード属性が収集されます。 電子メール ワンタイム パスコードサインアップでは、パスワードなしのアカウントが作成され、パスワードは収集されません。

属性記述子には、ラベル、入力型、`validation.validationRegEx`、初期値を含めることができます。 各 `attributeId` をそのまま提出キーとして使用します。 フォームをレンダリングするためにページ グループ化メタデータは必要ありません。 サーバーによる検証が最終的な判断基準となります。 詳細については、[ネイティブ認証のユーザー属性](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-user-attributes)を参照してください。

システム ポリシーによる MFA がサポートされています。 サインアップまたはパスワードのリセット後は、MFA と Conditional Access により、認可が完了するまでに追加の操作が必要になる場合があります。 アプリは、これらの要件をスキップする別個の「サインイン済み」経路を設けるのではなく、引き続き応答を処理します。

### エラーと未対応のインタラクション

OAuth とネイティブ認証のエラーには、それぞれ異なるエンベロープがあります。 ローカライズされたメッセージではなく、処理用の安定したコードを使用します。 診断用に要求識別子とタイムスタンプは安全に保管してください。資格情報の本文やトークンは記録しないでください。

不明な任意のプロパティおよびリンク関係を無視します。 これに対し、不明な必須アクション、必須フィールドの欠落、または不正な形式の応答があると、安全に続行することはできません。 必要な対話を処理できない場合は、ネイティブ操作を停止します。

`invalid_grant`と`web_redirect_required`を含む OAuth エラー、または`state: redirect`を使用したネイティブ応答は、ネイティブ トランザクションを続行できないことを示します。 いずれの応答も、再開可能なブラウザーのハンドオフを確立するものではありません。 個別に構成されたブラウザーでのサインインを提供するか、明確に失敗します。 ネイティブ継続トークンをネイティブ トランザクション内に保持します。

フェデレーション、TOTP、パスキー、電話第 1 要素認証、後操作ステップ アップ、プロファイルまたは資格情報管理の相互運用性は、このネイティブ コントラクトではサポートされていません。 [サポート マトリックスを](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers#methods-and-journeys-by-approach)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/concept-native-authentication-javascript-sdk"} -->
## Microsoft Entra ネイティブ認証 V2 JavaScript SDK の概要 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-javascript-sdk
- Summary: Microsoft Entra ネイティブ認証 V2 JavaScript SDK のシナリオ、セットアップ、結果の状態、エラー処理、V1 移行について説明します。

Microsoft Entra ネイティブ認証 V2 JavaScript SDK は、サインアップ、サインイン、パスワードリセットのための一連の API です。 また、アプリケーションが独自のインターフェイスで各フローを提示する多要素認証 (MFA) もサポートしています。 JavaScript アプリケーションと TypeScript アプリケーションでは、JavaScript 用の Microsoft Authentication Library (MSAL) で`@azure/msal-browser/custom-auth`を通じてこれらの API を使用します。

React Next.js と Angular のサンプルでは、SDK のエントリ ポイント、結果の状態、エラーの種類が共有されます。 固定シーケンスを想定するのではなく、アクティブなフローに対して返される相互作用を処理します。 サンプルを選択する前に、テナント、アプリケーション、およびブラウザートランスポートの前提条件を確認します。

### Prerequisites

- 外部テナントと、ネイティブ認証用に構成されたアプリケーション。 [アプリケーションの構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)を完了します。
- 構成のアプリケーション ID とディレクトリ テナント GUID。
- [ネイティブ認証 CORS の概念](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-cors)に従って構成されたブラウザー トランスポート。
- テストする認証方法用に構成されたユーザー フローとテスト アカウント。

### SDK の可用性とスコープ

ここで説明する JavaScript V2 統合には、MSAL Browser **5.31.0 以降** を使用してください。

[JavaScript のサンプル](https://github.com/Azure-Samples/ms-identity-ciam-native-javascript-samples/tree/c599ab8c02caa0e7fa63232b9745a6db598ca781/typescript/native-auth)では、V1 と V2 の両方を示します。 このドキュメントで使用されるサンプル リビジョンには、React Next.js と Angular の共有結果ハンドラーが含まれています。

### サポートされている SDK シナリオ

SDK は、次のシナリオの状態を公開します。 現在のトランザクションに対して返されたメソッドのみを表示します。SDK の実装は、すべてのテナントまたは体験に対してメソッドが有効であるという保証ではありません。

| Scenario | SDK の動作 |
| --- | --- |
| **サインアップ** | 電子メールの検証、パスワードの収集、および必要なユーザー属性を処理します。 新しいアカウントは、明示的なサインインの状態を返すことができます。 |
| **サインイン** | パスワードまたは電子メール ワンタイム パスコード (OTP) の検証と方法の選択を処理します。 |
| **パスワードのリセット** | サインインの継続前に、アカウントの検証と再発行されたパスワードを処理し、その後に必要な MFA または登録を処理します。 |
| **MFA** | 提供された電子メールまたは SMS の方法の選択と検証を処理します。 |
| **サインアップ中の既存のアカウント** | 既存のアカウントのパスワードまたは電子メール コードを確認し、必要に応じて追加の認証ステップを含むサインインを完了します。 |
| **認証方法の登録** | 提供された電子メールまたは SMS メソッドを登録し、サービスが登録を要求したときに連絡先情報を確認します。 |

### クライアントの初期化と結果の状態

ファクトリ `CustomAuthPublicClientApplication.create(customAuthConfig)` は `ICustomAuthPublicClientApplicationV2`を返します。 V2 エントリ ポイントは、 `signUpV2`、 `signInV2`、および `resetPasswordV2`です。 それぞれが、ユーザー名とオプションのスコープと要求を受け入れます。 返された state が要求した場合にのみ、パスワードを収集します。

各操作は結果を返します。 状態を読み取る前に、 `result.isFailed()` を確認します。 操作を成功させるには、 `result.isState("stateName")` を使用して次の操作を識別します。 次のユーザー アクションのために `result.state` を保持します。

| 返却済み状態 | 次の対話 |
| --- | --- |
| **`passwordRequired`** | `submitPassword(password)` 上で `PasswordRequiredStateV2` を呼び出します。 サインアップには、 `requestedPasswordAttribute` を使用してパスワード フィールドを構成し、プロファイル属性を個別に収集します。 |
| **`codeRequired`** | `submitCode(code)`か`resendCode()`に電話してください。 |
| **`existingAccountPasswordRequired`** | `submitPassword(password)`を使用して、既存のアカウントの現在のパスワードを送信してください。 |
| **`existingAccountCodeRequired`** | `submitCode(code)`または`resendCode()`を使用して、既存のアカウントの電子メール コードを送信または再送信します。 |
| **`attributesRequired`** | 要求された属性を収集し、 `submitAttributes(attributes)`を呼び出します。 |
| **`authMethodSelectionRequired`** | `state.methods`からメソッドを選択し、`selectAuthMethod(method)`を呼び出します。 |
| **`mfaVerificationRequired`** | `submitChallenge(code)`か`resendChallenge()`に電話してください。 |
| **`authMethodRegistrationRequired`** | 返された登録方法を選択し、`selectAuthMethod(method, verificationContact)`を呼び出します。 |
| **`authMethodVerificationRequired`** | `submitChallenge(code)`または`resendChallenge()`で登録用の連絡先を確認します。 |
| **`newPasswordRequired`** | `submitNewPassword(password)`を呼び出します。 |
| **`signInContinuation`** | 引数を指定せずに `signIn()` を呼び出して、元の認可コンテキストのまま続行します。 |
| **`completed`** | `result.data`からアカウント データを読み取り、フローを完了します。 |

既存のアカウントのサインアップは、パスワードまたは電子メール コードを要求する前に `authMethodSelectionRequired` を返すことができます。 提供されている `state.methods` を表示し、 `selectAuthMethod(method)`を呼び出します。 サインアップによって常に新しいアカウントが作成されると想定するのではなく、返された `existingAccountPasswordRequired` または `existingAccountCodeRequired` 状態を処理します。

MFA または登録後の結果を含め、それを開始したフロー内のすべての結果を処理します。 新しいアカウントのサインアップとパスワードのリセットには、明示的なサインイン継続が必要な場合があります。 サインアップ中に既存のアカウントの検証を行うと、直接サインインを完了できます。結果が既に`completed`されている場合は、`signIn()`をもう一度呼び出さないでください。

### 共通のエラー処理

`AuthFlowErrorV2` では、ブラウザーで必要な、無効な入力、無効なユーザー名、アカウントが見つからない、パスワード、コード、チャレンジ、属性のエラーのチェックが提供されます。 プライマリ検証の失敗には `isInvalidCode()` を使用し、MFA または登録検証の失敗には `isInvalidChallenge()` を使用します。

サンプルでは、共有ハンドラーを介してこれらのエラーをマップし、再試行可能なエラーの現在の形式を保持します。 サインアップ ハンドラーは、属性の送信中または新しいアカウント コードの検証中に属性検証エラーが発生した後、サインアップを再開します。 失敗した結果が代替の対話型状態を提供すると想定しないでください。

別の状態からメソッドを呼び出すのではなく、サポートされていない状態のエラーを表示します。 サンプルのバージョンを切り替えるときは、V1 と V2 のアクティブな状態を別々に保ちます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/concept-native-authentication-web-fallback"} -->
## 埋め込みネイティブ認証の Web フォールバックの概要 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-web-fallback
- Summary: サポートされていないネイティブ操作、ブラウザーのサインインの分離、認証の再起動と再開の境界について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

組み込みのネイティブ認証処理では、アプリがネイティブでは実行できない動作が必要になる場合があります。 ブラウザー フォールバックは、事前に構成された別のブラウザー サインインを開始するための復旧手段です。 ネイティブ トランザクションを再開しません。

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
    | **リソース グループ** | *myResourceGroup* | 関数アプリを作成する、既存のリソース グループを選ぶか、新しいリソース グループの名前を選びます。 |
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
    [JsonProperty("@odata.type")]
	public string type { get; set; }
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
{
	"id": "22222222-0000-0000-0000-000000000000",
	"acceptMappedClaims": true,
	"requestedAccessTokenVersion": 2,  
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

---

<!-- MSL-PAGE {"url":"entra/identity-platform/custom-extension-tokenissuancestart-setup"} -->
## Azure Functions で OnTokenIssuanceStart イベント用の REST API を作成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-setup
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
