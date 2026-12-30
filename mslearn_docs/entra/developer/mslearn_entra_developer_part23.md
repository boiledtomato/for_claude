# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 23)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 81

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/signed-http-request"} -->
## 署名付きHTTPリクエスト - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/signed-http-request
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: 署名された Http 要求を使用する方法について説明します

MSAL.js は、MSAL.jsから帯域外で取得されるペイロード (トークンなど`SignedHttpRequest`作成するのに役立つ便利な クラスを提供します。 これにより、アプリケーションは、独自のペイロードに対して [アクセス トークンの所有証明](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/access-token-proof-of-possession) に使用するのと同じ暗号化とキャッシュ MSAL.js を利用できます。

注: `SignedHttpRequest` クラスは、組み込みのアクセス トークン所有証明機能を使用できない高度なユース ケースを対象としています。 これらのユース ケースの例には、MSAL.jsから帯域外で取得されたMicrosoft Entra IDまたは MSA アクセス トークン、およびワークロード アクセス トークンが含まれています。

### Requirements

`SignedHttpRequest` API を使用するには、アプリケーションで次の手順を実行する必要があります。

1. ペイロードを発行するサーバーに返された公開キーの拇印を転送します。そのサーバーは、署名されたペイロード内に拇印を埋め込む必要があります。 これは通常、署名された JWT です。
2. ペイロードと元の公開キーの拇印を MSAL に返します。
3. SHR が意図されているリソース サーバーは、SHR と内部ペイロードをデコードして検証する方法を理解する必要があります。

#### Microsoft Entra パラメーター

Microsoft Entra IDまたは MSA によって発行されたトークンの場合、アプリケーションはトークン要求に追加のクエリ パラメーターを含める必要があります。

- `req_cnf` : 公開キーの拇印を含む Base64 でエンコードされた文字列。
- `token_type`: 所有証明フローであることを示す `pop` に設定します。

### Sample

#### アプリケーションの使用状況

##### api.ts

```typescript
import { SignedHttpRequest } from "@azure/msal-browser";

const resourceRequestUri = "https://api.contoso.com/my-api";
const resourceRequestMethod = "GET";

// Instantiate the token binding class. There may be configuration options possible in the future.
const signedHttpRequest = new SignedHttpRequest({
    resourceRequestUri, 
    resourceRequestMethod
});

// Use MSAL to generate and cache the keys, and return the public key thumbprint to the app.
const publicKeyThumbprint = await signedHttpRequest.generatePublicKeyThumbprint();

// Application acquires the payload to the be signed, providing the public key.
// This payload can be cached by the application, if desired.
const payload = await fetchAccessTokenWithoutMsal(publicKeyThumbprint);

// Application invokes custom business logic to acquire nonce (optional)
const nonce = await fetchServerNonce();

// Use MSAL to generate the pop token for the payload.
// This popToken should be used immediately and not be cached by the application.
const popToken = await signedHttpRequest.signRequest(payload, publicKeyThumbprint, { nonce });

// Initiate http request using pop token
const headers = new Headers();
headers.append("Authorization", `PoP ${popToken}`);

const options = {
    method: resourceRequestMethod,
    headers
};

const response = await fetch(resourceRequestUri, options);
const json = await response.json();

// Delete keys from cache
await signedHttpRequest.removeKeys(publicKeyThumbprint);

```

#### サーバー ナンス

`SignedHttpRequest` API は、サーバー ナンス経由などを含む、SHR 内のカスタム クレームを設定できるようになります。 サーバー ノンスを取得するには、次の手順を実行します。

1. 公開キーの拇印を生成し、バインドされたペイロードを取得します。
2. nonce 値を指定せずに `SignedHttpRequest.signRequest()` を呼び出します。 これにより、ライブラリによって生成された `nonce` 要求 (現在は guid) を含む SHR が生成されます。
3. リソース サーバーに対して SHR を使用してネットワーク要求を呼び出します。
4. リソース サーバーは、ヘッダーで使用するエラーと新しい `nonce` 値で応答します。
5. アプリケーションはこのヘッダーを解析し、 `SignedHttpRequest.signRequest()`を再び取り込む必要があります。今回は解析された `nonce` 値を渡します (将来的には、MSAL はヘッダーを解析するためのヘルパー関数を提供します)。
6. SHR を使用してネットワーク要求をリソース サーバーに再び取り込みます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/single-sign-on"} -->
## シングル サインオン (MSAL.js) - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/single-sign-on
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: JavaScript 用 Microsoft Authentication Library (MSAL.js) を使用したシングル サインオン エクスペリエンスの構築について説明します。

シングル サインオン (SSO) を使用すると、ユーザーが資格情報を要求される回数を減らすことで、よりシームレスなエクスペリエンスを実現できます。 ユーザーは資格情報を 1 回入力します。確立されたセッションは、同じデバイス上の他のアプリケーションが、それ以上のプロンプトを表示せずに再利用できます。

Microsoft Entra IDでは、ユーザーが初めて認証するときにセッション Cookie を設定することで SSO を有効にします。 MSAL.js では、アプリケーション ドメインごとにブラウザー ストレージにユーザーの ID トークンとアクセス トークンもキャッシュされます。 セッション Cookie と Microsoft Authentication Library (MSAL) キャッシュMicrosoft Entra 2 つのメカニズムは互いに独立していますが、連携して SSO 動作を提供します。

### 同じアプリのブラウザー タブ間の SSO

ユーザーがアプリケーションを複数のタブで開き、そのうちの 1 つにサインインすると、プロンプトが表示されることなく、他のタブで開いている同じアプリにサインインできます。 これを行うには、次の例に示すように、MSAL.js 構成オブジェクトの *cacheLocation* を `localStorage` に設定する必要があります。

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

この場合、異なるブラウザー タブ内のアプリケーション インスタンスは同じ MSAL キャッシュを使用するため、それらの間で認証状態が共有されます。 ユーザーが別のブラウザー タブまたはウィンドウからログインするときに、アプリケーション インスタンスを更新するために MSAL イベントを使用することもできます。 詳細については、「[ログに記録された状態をタブとウィンドウ間で同期する](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/events.md#syncing-logged-in-state-across-tabs-and-windows)」を参照してください。

### 異なるアプリ間の SSO

ユーザーが認証を行うと、ブラウザーの Microsoft Entra ドメインにセッション Cookie が設定されます。 MSAL.js は、このセッション Cookie に依存して、異なるアプリケーション間でユーザーに SSO を提供します。 特に、MSAL.js は、ユーザーをサインインさせ、対話なしでトークンを取得する `ssoSilent` メソッドを提供します。 ただし、ユーザーが Microsoft Entra ID とのセッションで複数のユーザー アカウントを持っている場合は、サインインするアカウントを選択するように求められます。 そのため、 `ssoSilent` 方法を使用して SSO を実現するには、2 つの方法があります。

#### ユーザーヒント付き

パフォーマンスを向上させ、承認サーバーが正しいアカウント セッションを探すようにするには、 `ssoSilent` メソッドの要求オブジェクトで次のいずれかのオプションを渡して、トークンをサイレントで取得できます。

- `login_hint`は、ID トークン内の `account` オブジェクトのユーザー名プロパティまたは `upn` 要求から取得できます。 アプリが B2C でユーザーを認証している場合は、「[ID トークンでユーザー名を出力するように B2C ユーザー フローを構成する](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/FAQ.md#why-is-getaccountbyusername-returning-null-even-though-im-signed-in)」を参照してください
- `account` オブジェクトの `idTokenClaims` から取得できるセッション ID、`sid`。
- `account`1 つの[アカウント メソッド](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/login-user.md#account-apis)を使用して取得できます。

サイレント要求と対話型要求のための最も信頼性の高いアカウント ヒントであるため、`login_hint`[オプションの ID トークン クレーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims-reference#v10-and-v20-optional-claims-set)を`ssoSilent`に提供される`loginHint`として使用することをお勧めします。

##### ログイン ヒントの使用

`login_hint`オプションのクレームは、サインインしようとしているユーザー アカウントに関するヒントを Microsoft Entra ID に提供します。 対話型認証要求時に通常表示されるアカウント選択プロンプトをバイパスするには、次のように `loginHint` を指定します。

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

この例では、 `loginHint` にはユーザーの電子メールまたは UPN が含まれています。これは、対話型トークン要求時にヒントとして使用されます。 アプリケーション間でヒントを渡して、アプリケーション A がユーザーのサインイン、`loginHint`の読み取り、アプリケーション B への要求と現在のテナント コンテキストの送信を容易にするサイレント SSO を容易にすることができます。Microsoft Entra IDは、サインイン フォームの事前入力またはアカウント選択プロンプトのバイパスを試み、指定されたユーザーの認証プロセスを直接続行します。

`login_hint`要求の情報が既存のユーザーと一致しない場合は、アカウントの選択を含む標準的なサインイン エクスペリエンスを実行するようにリダイレクトされます。

##### セッション ID の使用

セッション ID を使用するには、[`sid`を省略可能な要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)としてアプリの ID トークンに追加します。 `sid`要求を使用すると、アプリケーションはアカウント名やユーザー名に関係なく、ユーザーのMicrosoft Entra セッションを識別できます。 `sid`などの省略可能な要求を追加する方法については、「[省略可能な要求をアプリに提供する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)。 MSAL.jsの `ssoSilent` で行うサイレント認証要求でセッション ID (SID) を使用します。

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

ユーザー アカウント情報がわかっている場合は、 `getAccountByUsername()` または `getAccountByHomeId()` メソッドを使用してユーザー アカウントを取得することもできます。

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

#### ユーザー ヒントなし

次のコードに示すように、`ssoSilent`、`account`、または`sid`を渡さずに、`login_hint` メソッドの使用を試みることができます。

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

ただし、アプリケーションが 1 つのブラウザー セッションに複数のユーザーを持っている場合、またはユーザーがその 1 つのブラウザー セッションに対して複数のアカウントを持っている場合は、サイレント サインイン エラーが発生する可能性があります。 複数のアカウントが使用可能な場合、次のエラーが表示されることがあります。

```txt
InteractionRequiredAuthError: interaction_required: AADSTS16000: Either multiple user identities are available for the current request or selected account is not supported for the scenario.
```

このエラーは、サインインするアカウントをサーバーが判断できなかったことを示し、前の例のパラメーター (`account`、 `login_hint`、 `sid`) のいずれか、またはアカウントを選択するための対話型サインインが必要であることを示します。

### 使用する場合の考慮事項 `ssoSilent`

#### リダイレクト URI (応答 URL)

パフォーマンスを向上させ、問題を回避するには、 `redirectUri` を、MSAL を使用しない空白のページまたはその他のページに設定します。

- アプリケーション ユーザーがポップアップ メソッドとサイレント メソッドのみを使用する場合は、`redirectUri`構成オブジェクトに`PublicClientApplication`を設定します。
- アプリケーションでリダイレクト メソッドも使用する場合は、要求ごとに `redirectUri` を設定します。

#### サード パーティの Cookie

`ssoSilent`は、非表示の iframe を開き、Microsoft Entra IDで既存のセッションを再利用しようとします。 これは、Safari などのサードパーティの Cookie をブロックするブラウザーでは機能せず、対話エラーが発生します。

```txt
InteractionRequiredAuthError: login_required: AADSTS50058: A silent sign-in request was sent but no user is signed in. The cookies used to represent the user's session were not sent in the request to Azure AD
```

エラーを解決するには、ユーザーが `loginPopup()` または `loginRedirect()`を使用して対話型認証要求を作成する必要があります。 場合によっては、プロンプト値 **none** を対話型の MSAL.js メソッドと共に使用して SSO を実現できます。 詳細については、 [prompt=none を使用した対話型要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-prompt-behavior#interactive-requests-with-promptnone) を参照してください。 ユーザーのサインイン情報が既にある場合は、 `loginHint` または省略可能なパラメーター `sid` 渡して、特定のアカウントにサインインできます。

### prompt=login での SSO の否定

認証サーバーとのアクティブなセッションにもかかわらず、ユーザーに資格情報の入力を求めるMicrosoft Entra ID場合は、MSAL.js要求で**ログイン** プロンプト パラメーターを使用できます。 詳細については、 [プロンプトの動作MSAL.js](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-prompt-behavior) 参照してください。

### ADAL.js と MSAL.js の間で認証状態を共有する

MSAL.js は、Microsoft Entra認証シナリオの機能と ADAL.js の同等性をもたらします。 ADAL.js から MSAL.js への移行を簡単にし、アプリ間で認証状態を共有するために、ライブラリは、ADAL.js キャッシュ内のユーザーのセッションを表す ID トークンを読み取ります。 ADAL.jsから移行するときにこれを利用するには、ライブラリがトークンのキャッシュに `localStorage` を使用していることを確認する必要があります。 初期化時に MSAL.js 構成と ADAL.js 構成の両方で`cacheLocation`するように`localStorage`を設定します。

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

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/ssh-certificates"} -->
## SSH 証明書 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/ssh-certificates
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: SSH 証明書を取得して使用する方法について説明します

MSAL Browser は、`Bearer`および`PoP`アクセス トークンに加えて、ユーザーが SSH プロトコルを介してリモートで Linux Virtual Machines Azureアクセスできるようにするエフェメラル SSH 証明書の取得をサポートしています。 このドキュメントでは、これらの SSH 証明書を取得するときに MSAL の `acquireToken` API の推奨される使用パターンについて説明します。

### SSH 証明書の取得

#### 前提条件

MSAL は、要求されている SSH 証明書の取得、キャッシュ、更新 (または "更新") を処理します。 次のアクションは、クライアント アプリケーションの責任です。

- SSH 証明書が署名するための RSA キーペアの生成
- キーペアを安全に保存する
- 前述のキーペアから公開鍵とその一意のキー ID を取得し、使用される MSAL `acquireToken` API に提供すること
- クライアント アプリケーションの AzureAD アプリ登録で必要なリソース、スコープ、アクセス許可を有効にする
- SSH 証明書を使用して、対象のリソースに対して承認された要求を行う

#### SSH 証明書要求

SSH 証明書を取得するには、次のパラメーターを認証要求に追加する必要があります。

| パラメーター | 価値 | 説明 |
| --- | --- | --- |
| `authenticationScheme` | `ssh-cert` (`AuthenticationScheme.SSH`) | 要求の認証スキームは、要求する資格情報の種類を MSAL に指示します。 オプションは `Bearer`、`pop`、`ssh-cert` です。 MSAL には、これらのオプションを一覧表示する `AuthenticationScheme` 列挙型が用意されています。 |
| `sshJwk` | JSON Web キー形式の文字列化された RSA 公開キー | SSH JWK は、アプリケーションが生成する RSA キーの公開キー コンポーネントのシリアル化 (文字列化) バージョンです。 |
| `sshKid` | `sshJwk` RSA キーを一意に識別する文字列。 | SSH キー ID は、MSAL がアプリケーションの代わりに取得する SSH 証明書を一意に識別して照合するために使用されます。 |

MSAL では、問題の RSA キーの秘密キー コンポーネネットは使用されません。 必要に応じて秘密キーを安全に格納および取得するのは、クライアント アプリケーションの責任です。

##### トークン リダイレクト要求の取得の例

```typescript
// Configure SSH Key Data
const sshKeyData = {
    key: PUBLIC_KEY_JWK, // Replace with your SSH Public Key in JSON Web Key object format
    keyId: "PUBLIC_KEY_ID" // Replace with the SSH Public Key's unique ID
};

// Configure SSH Certificate Request
const sshCertificateRequest = {
    scopes: ["SAMPLE_SSH_SCOPE"], // Replace with your resource's scope
    authenticationScheme: msal.AuthenticationScheme.SSH,
    sshJwk: JSON.stringify(sshKeyData.key),
    sshKid: sshKeyData.keyId
}
```

*注: `authenticationScheme` を `AuthenticationScheme.SSH` に設定すると、 `sshJwk` 属性と `sshKid` 属性が必須になり、いずれかを省略した場合、要求は `ClientConfigurationError` で失敗します。*

要求が構成され、 `SSH` が `authenticationScheme`として設定されたら、 `acquireToken` MSAL v2 API に送信できます。

```typescript
// The SSH Certificate will be the string value contained in the accessToken property of the AuthenticationResult object
const { accessToken } = await myMSALObj.acquireTokenRedirect(sshCertificateRequest);
```

##### トークンをサイレントに取得するリクエストの例

SSH 証明書をサイレント モードで取得するには、対話型の `acquireToken` API と同じトークン要求構成の変更が必要です。

```typescript
// Configure SSH Key Data
const sshKeyData = {
    key: PUBLIC_KEY_JWK, // Replace with your SSH Public Key in JSON Web Key object format
    keyId: "PUBLIC_KEY_ID" // Replace with the SSH Public Key's unique ID
};

// Configure SSH Certificate Request
const silentSshCertificateRequest = {
    scopes: ["SAMPLE_SSH_SCOPE"], // Replace with your resource's scope
    authenticationScheme: msal.AuthenticationScheme.SSH,
    sshJwk: JSON.stringify(sshKeyData.key),
    sshKid: sshKeyData.keyId
}

// Try to acquire certificate silently
const { accessToken } = await myMSALObj.acquireTokenSilent(silentSshTokenRequest).catch(async (error) => {
        console.log("Silent token acquisition failed.");
        if (error instanceof msal.InteractionRequiredAuthError) {
            // Fallback to interaction if silent call fails
            console.log("Acquiring SSH Certificate using redirect");
            myMSALObj.acquireTokenRedirect(silentSshCertificateRequest);
        } else {
            console.error(error);
        }
    });
```

### コードサンプル

- [JavaScript SPA による SSH 証明書の取得](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples/VanillaJSTestApp2.0/app/ssh)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/testing"} -->
## ブラウザー環境でのアプリケーションのテスト - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/testing
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: ユニット、統合、E2E テスト用の loadExternalTokens API を使用して、MSAL.js ブラウザー アプリケーションをテストする方法について説明します

### The loadExternalTokens() API

MSAL Browser バージョン 2.17.0 以降では、 `loadExternalTokens()` API が追加されました。これにより、ID、アクセス、および更新トークンを MSAL キャッシュに読み込むことができます。これにより、 `acquireTokenSilent()`を使用してフェッチできます。

**注: これは、ブラウザー環境でのテストのみを目的とした高度な機能です。 アプリケーションのキャッシュにトークンを読み込むと、アプリが中断する可能性があります。 さらに、 `loadExternalTokens()` API を単体テストと統合テストで使用することをお勧めします。 E2E テストについては、代わりに [TestingSample](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples/TestingSample) を参照してください。**

`loadExternalTokens()` API は、MSAL キャッシュへのカスタム 読み込みトークンをアプリに容易にするパブリック API です。

```js
await loadExternalTokens(
    config,
    silentRequest,
    serverResponse,
    loadTokenOptions,
);
```

`loadExternalTokens()` は、型 `SilentRequest`の要求、 `ExternalTokenResponse`型の応答、および型 `LoadTokenOptions`のオプションを受け取ります。

`@azure/msal-browser`からインポートできる、それぞれの型定義を参照してください。

- [`SilentRequest`](https://azuread.github.io/microsoft-authentication-library-for-js/ref/types/_azure_msal_browser.SilentRequest.html)
- [`ExternalTokenResponse`](https://azuread.github.io/microsoft-authentication-library-for-js/ref/types/_azure_msal_browser.ExternalTokenResponse.html)
- [`LoadTokenOptions`](https://azuread.github.io/microsoft-authentication-library-for-js/ref/types/_azure_msal_browser.LoadTokenOptions.html)

### トークンの読み込み

キャッシュには ID、アクセス、および更新トークンの任意の組み合わせを指定できますが、少なくとも、 `loadExternalTokens` API では、トークンの関連付けとキャッシュを適切に識別するために、次のいずれかの入力パラメーターセットが必要です。

- `SilentRequest`を含む オブジェクト(OR)
- 権限を持つ`SilentRequest`オブジェクトと、`clientInfo`を持つ`LoadTokenOptions`オブジェクト、または
- 権限を持つ `SilentRequest` オブジェクトと、その権限を持つサーバー応答オブジェクト `client_info`
- 権限を持つ `SilentRequest` オブジェクトと、その権限を持つサーバー応答オブジェクト `id_token`

次の例は、トークンを個別に読み込む方法を示していますが、1 つの要求に 1 つ、2 つ、または 3 つすべてを指定できます。

#### ID トークンの読み込み

上記のパラメーターに加えて、ID トークンを読み込むには次の情報を提供します。

1. `id_token` フィールドを含むサーバー応答

また、上記の情報に基づいて、アカウントもキャッシュに設定されます。

以下のコード例を参照してください。

```ts
const config: Configuration = {
    auth: { clientId: "your-client-id" },
};

const silentRequest: SilentRequest = {
    account: {
        homeAccountId: "your-home-account-id",
        environment: "login.microsoftonline.com",
        tenantId: "your-tenant-id",
        username: "test@contoso.com",
        localAccountId: "your-local-account-id",
    },
};

const serverResponse: ExternalTokenResponse = {
    id_token: "id-token-here",
};

const loadTokenOptions: LoadTokenOptions = {};

const pca = new PublicClientApplication(config);
await loadExternalTokens(
    config,
    silentRequest,
    serverResponse,
    loadTokenOptions
);

// OR

const config: Configuration = {
    auth: { clientId: "your-client-id" },
};

const silentRequest: SilentRequest = {
    scopes: [],
    authority: "https://login.microsoftonline.com/your-tenant-id",
};

const serverResponse: ExternalTokenResponse = {
    id_token: "id-token-here",
};

const loadTokenOptions: LoadTokenOptions = {
    clientInfo: "client-info-here",
};

const pca = new PublicClientApplication(config);
await loadExternalTokens(
    config,
    silentRequest,
    serverResponse,
    loadTokenOptions
);

// OR

const config: Configuration = {
    auth: { clientId: "your-client-id" },
};

const silentRequest: SilentRequest = {
    scopes: [],
    authority: "https://login.microsoftonline.com/your-tenant-id",
};

const serverResponse: ExternalTokenResponse = {
    id_token: "id-token-here",
    client_info: "client-info-here",
};

const loadTokenOptions: LoadTokenOptions = {};

const pca = new PublicClientApplication(config);
await loadExternalTokens(
    config,
    silentRequest,
    serverResponse,
    loadTokenOptions
);
```

#### アクセス トークンの読み込み

上記のパラメーターに加えて、アクセス トークンを読み込むには次の情報を提供します。

1. `access_token`、`expires_in`、`token_type`、および`scope`を含むサーバー応答

以下のコード例を参照してください。

```ts
const config: Configuration = {
    auth: { clientId: "your-client-id" },
};

const silentRequest: SilentRequest = {
    scopes: ["User.Read", "email"],
    account: {
        homeAccountId: "your-home-account-id",
        environment: "login.microsoftonline.com",
        tenantId: "your-tenant-id",
        username: "test@contoso.com",
        localAccountId: "your-local-account-id",
    },
};

const serverResponse: ExternalTokenResponse = {
    token_type: AuthenticationScheme.BEARER, // "Bearer"
    scope: "User.Read email",
    expires_in: 3599,
    access_token: "access-token-here",
};

const loadTokenOptions: LoadTokenOptions = {
    extendedExpiresOn: 6599,
};

const pca = new PublicClientApplication(config);
await loadExternalTokens(
    config,
    silentRequest,
    serverResponse,
    loadTokenOptions
);
```

#### 更新トークンの読み込み

上記のパラメーターに加えて、更新トークンを読み込むには次の情報を提供します。

1. `refresh_token`を含むサーバー応答(必要に応じて)`refresh_token_expires_in`

以下のコード例を参照してください。

```ts
const config: Configuration = {
    auth: { clientId: "your-client-id" },
};

const silentRequest: SilentRequest = {
    scopes: [],
    account: {
        homeAccountId: "your-home-account-id",
        environment: "login.microsoftonline.com",
        tenantId: "your-tenant-id",
        username: "test@contoso.com",
        localAccountId: "your-local-account-id",
    },
};

const serverResponse: ExternalTokenResponse = {
    refresh_token: "refresh-token-here",
    refresh_token_expires_in: "86399",
};

const loadTokenOptions: LoadTokenOptions = {};

const pca = new PublicClientApplication(config);

await loadExternalTokens(
    config,
    silentRequest,
    serverResponse,
    loadTokenOptions
);
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/token-lifetimes"} -->
## トークンの有効期間を管理する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/token-lifetimes
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: MSAL.js でトークンの有効期間と ID トークン、アクセス トークン、更新トークンの自動更新を管理する方法について説明します

ここから始める前に、 [ログイン](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/login-user) して [トークンを取得](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/acquire-token)する方法を理解していることを確認してください。

MSAL.jsを使用するときは、ユーザーのトークンを取得することの影響と、これらのトークンの有効期間を管理する方法を理解する必要があります。

### トークンの有効期間と有効期限

Microsoft ID プラットフォームによって発行されたアクセス、ID、またはセキュリティ アサーション マークアップ言語 (SAML) トークンのトークン[の有効期間](https://learn.microsoft.com/ja-jp/entra/identity-platform/configurable-token-lifetimes)を構成できます。 情報の一部を以下にまとめます。

#### ID トークン

ID トークンはアカウントとクライアントの特定の組み合わせにバインドされ、通常はユーザーに関するプロファイル情報が含まれます。 通常、Web アプリケーションのユーザー セッションの有効期間は、ID トークン セッションの有効期間 (既定では 24 時間) の有効期間と一致します。 [トークンの有効期間の構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/configurable-token-lifetimes)について詳しくは、こちらをご覧ください。

#### アクセス トークン

ブラウザーのアクセス トークンの既定の推奨有効期限は 1 時間です。 この 1 時間後、期限切れのトークンを使用したベアラー呼び出しはすべて拒否されます。 このトークンは、このトークンで取得された更新トークンを使用して、サイレントモードで更新できます。 [トークンの有効期間の構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/configurable-token-lifetimes)について詳しくは、こちらをご覧ください。

#### 更新トークン

Single-Page アプリケーションに与えられる更新トークンは、限られた時間の更新トークンです (通常、取得時から 24 時間)。 これは、調整不可で、スライドしないウィンドウの有効期間です。 更新トークンを使用してアクセス トークンを更新するたびに、更新されたアクセス トークンを使用して新しい更新トークンがフェッチされます。 この新しい更新トークンの有効期間は、元の更新トークンの残りの有効期間と同じです。 更新トークンの有効期限が切れると、新しい承認コード フローを開始して承認コードを取得し、それを新しいトークン セットと交換する必要があります。

注: 新しい更新トークンが取得されると、msal.js はキャッシュされた更新トークンを新しい更新トークンに置き換えますが、古い更新トークンはサーバーによって無効にされず、有効期限が切れるまでアクセス トークンを取得するために引き続き使用できます。

### トークンの更新

`PublicClientApplication` オブジェクトは、期限切れでないトークンをサイレントモードで取得することを目的として、`acquireTokenSilent`という API を公開します。 これは、いくつかの手順で行われます。

1. 特定の `scopes`、 `client id`、 `authority`、または `homeAccountIdentifier`のトークン キャッシュにトークンが既に存在するかどうかを確認します。
2. 指定されたパラメーターにトークンが存在する場合は、1 つの一致を取得し、有効期限を確認します。
3. アクセス トークンの有効期限が切れていない場合、MSAL は関連するトークンを含む応答を返します。
4. アクセス トークンの有効期限が切れているが、更新トークンがまだ有効な場合、MSAL は指定された更新トークンを使用して新しいトークンのセットを取得し、応答を返します。
5. 更新トークンの有効期限が切れている場合、MSAL は非表示の iframe を使用してアクセス トークンをサイレント モードで取得しようとします。 これにより、アカウントの要求オブジェクトの sid またはユーザー名が使用され、ユーザーのセッションに関するヒントが取得されます。 この非表示の iframe 呼び出しが失敗した場合、MSAL はサーバーからエラーを `InteractionRequiredAuthError`として渡し、新しいトークン セットを取得するための承認コードを取得するように求めます。 これを行うには、 `PublicClientApplication` オブジェクトで login または acquireToken API 呼び出しを実行します。 セッションがまだアクティブな場合、サーバーはユーザー プロンプトなしでコードを送信します。 それ以外の場合、ユーザーは資格情報を入力する必要があります。

 メソッドに設定できる構成パラメーターの詳細については、`acquireTokenSilent`に関する記事を参照してください。

#### ユーザーのセッションの途中で対話型の中断を回避する

場合によっては、必要に応じて、ユーザーのセッションの開始時に対話を事前に呼び出して、ユーザーがトークンをサイレントモードで取得し、さらに中断することなくアプリケーションを使用できるようにすることができます。 もちろん、これは、アプリケーションが初めて読み込まれるたびに対話を呼び出すことによって実現できます。ただし、ユーザーエクスペリエンスが低下し、ユーザーが以前のセッションまたは別のウィンドウ/タブからトークンを既に持っている場合はパフォーマンスが低下します。代わりに、いくつかの要求パラメーターを使用して、 `acquireTokenSilent` を使用して、任意の長さの間、キャッシュがサイレントモードで返すために必要なトークンを持っていることを確認できます。

`acquireTokenSilent`が有効なトークンを最低 1 時間返すことができるようにするには、次のようにします。

- `acquireTokenSilent`要求パラメーターを `forceRefresh` に設定して、ページ読み込み時に`true`を呼び出します。 これにより、キャッシュがスキップされ、以降の呼び出しでキャッシュから提供できる新しいトークンが取得されます。
- 後続の呼び出しでは `forceRefresh` 設定を解除するか、明示的に `false` して、トークンをキャッシュから提供できるようにします

`acquireTokenSilent`が、最大 24 時間の任意の長さの有効なトークンを返すことができるようにするには、次のようにします。

- `acquireTokenSilent`要求パラメーターを `forceRefresh` に設定し、`true` パラメーターを対話なしの目的の時間 (秒単位) に設定して、ページ読み込み時に`refreshTokenExpirationOffsetSeconds`を呼び出します
- 後続の呼び出しでは、 `forceRefresh` を残し、 `refreshTokenExpirationOffsetSeconds` 設定を解除して、キャッシュからトークンを確実に処理できるようにします。

たとえば、次の 2 時間、ユーザーがトークンをサイレントモードで取得できるようにする場合は、次のようにします。

```javascript
var request = {
    scopes: ["Mail.Read"],
    account: currentAccount,
    forceRefresh: true,
    refreshTokenExpirationOffsetSeconds: 7200 // 2 hours * 60 minutes * 60 seconds = 7200 seconds
};

const tokenResponse = await msalInstance.acquireTokenSilent(request).catch(async (error) => {
    if (error instanceof InteractionRequiredAuthError) {
        // fallback to interaction when silent call fails
        await msalInstance.acquireTokenRedirect(request);
    }
});
```

注: 更新トークンの有効期限がまだ切れていない場合でも、トークンをサイレントで取得できる保証はありません。 上記のパターンは、不便な時に相互作用を最小限に抑えるためのベスト エフォートの試みですが、必要な時間内に必要な相互作用の可能性を排除することはできません。 さらに、すべての ID プロバイダーが更新トークンの有効期限を返すわけではありません。このような場合、 `refreshTokenExpirationOffsetSeconds` 要求パラメーターは評価されません。

#### キャッシュ参照ポリシー

キャッシュ参照ポリシーは、必要に応じて要求に提供できます。 キャッシュ参照ポリシーは次のとおりです。

- `CacheLookupPolicy.Default` - `acquireTokenSilent` は、キャッシュからアクセス トークンの取得を試みます。 アクセス トークンの有効期限が切れているか、見つからない場合は、更新トークンを使用して新しいトークンを取得します。 最後に、更新トークンの有効期限が切れている場合、 `acquireTokenSilent` は、新しいアクセス トークン、ID トークン、および更新トークンを自動的に取得しようとします。
- `CacheLookupPolicy.AccessToken` - `acquireTokenSilent` では、キャッシュ内のアクセス トークンのみが検索されます。 アクセス トークンまたは更新トークンの更新を試行しません。
- `CacheLookupPolicy.AccessTokenAndRefreshToken` - `acquireTokenSilent` は、キャッシュからアクセス トークンの取得を試みます。 アクセス トークンの有効期限が切れているか、見つからない場合は、更新トークンを使用して新しいトークンが取得されます。 更新トークンの有効期限が切れている場合、更新されず、 `acquireTokenSilent` は失敗します。
- `CacheLookupPolicy.RefreshToken` - `acquireTokenSilent` はキャッシュからアクセス トークンを取得しようとせず、キャッシュされた更新トークンを新しいアクセス トークンと交換しようとします。 更新トークンの有効期限が切れている場合、更新されず、 `acquireTokenSilent` は失敗します。
- `CacheLookupPolicy.RefreshTokenAndNetwork` - `acquireTokenSilent` は、アクセス トークンのキャッシュを検索しません。 キャッシュされた更新トークンを使用してネットワークに直接移動します。 更新トークンの有効期限が切れている場合は、更新が試行されます。 これは、 `forceRefresh: true`の設定と同じです。
- `CacheLookupPolicy.Skip` - `acquireTokenSilent` は、アクセス トークンと更新トークンの両方の更新を試みます。 キャッシュ内では検索されません。 サード パーティの Cookie がブラウザーによってブロックされている場合、これは常に失敗します。

#### コード スニペット

##### Popup

```javascript
var username = "test@contoso.com";
var currentAccount = msalInstance.getAccount({ username });
var silentRequest = {
    scopes: ["Mail.Read"],
    account: currentAccount,
    forceRefresh: false,
    cacheLookupPolicy: CacheLookupPolicy.Default // will default to CacheLookupPolicy.Default if omitted
};

var request = {
    scopes: ["Mail.Read"],
    loginHint: currentAccount.username // For v1 endpoints, use upn from idToken claims
};

const tokenResponse = await msalInstance.acquireTokenSilent(silentRequest).catch(async (error) => {
    if (error instanceof InteractionRequiredAuthError) {
        // fallback to interaction when silent call fails
        return await msalInstance.acquireTokenPopup(request).catch(error => {
            if (error instanceof InteractionRequiredAuthError) {
                // fallback to interaction when silent call fails
                return msalInstance.acquireTokenRedirect(request)
            }
        });
    }
});
```

##### リダイレクト

```javascript
var username = "test@contoso.com";
var currentAccount = msalInstance.getAccount({ username });
var silentRequest = {
    scopes: ["Mail.Read"],
    account: currentAccount,
    forceRefresh: false,
    cacheLookupPolicy: CacheLookupPolicy.Default // will default to CacheLookupPolicy.Default if omitted
};

var request = {
    scopes: ["Mail.Read"],
    loginHint: currentAccount.username // For v1 endpoints, use upn from idToken claims
};

const tokenResponse = await msalInstance.acquireTokenSilent(silentRequest).catch(error => {
    if (error instanceof InteractionRequiredAuthError) {
        // fallback to interaction when silent call fails
        return msalInstance.acquireTokenRedirect(request)
    }
});
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/use-ie-browser"} -->
## Internet Explorerに関する問題 (MSAL.js) - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/use-ie-browser
- Service: msal / msal-js
- Article date: 2021-12-01
- Summary: Internet Explorer ブラウザーで JavaScript 用 Microsoft Authentication Library (MSAL.js) を使用します。

Internet Explorerとの互換性を高めるために、[JavaScript ES5](https://262.ecma-international.org/5.1/) のJavaScript 用 Microsoft Authentication Library (MSAL.js) を生成しますが、アプリケーションの開発時に考慮すべき点は他にもあります。

### Internet Explorerでアプリを実行する

Internet Explorerでは、MSAL.jsに必要な JavaScript Promise のネイティブ サポートがありません。

Internet Explorer アプリで JavaScript Promise をサポートするには、MSAL.jsを参照する前に Promise ポリフィルを参照してください。

```html
<script
  src="https://cdnjs.cloudflare.com/ajax/libs/bluebird/3.3.4/bluebird.min.js"
  class="pre"
></script>
```

### Internet Explorerで実行されているアプリケーションのデバッグ

#### 本番環境での実行

エンド ユーザーがポップアップを受け入れた場合、アプリケーションを運用環境 (Azure Web アプリなど) にデプロイしても正常に動作します。 Internet Explorer 11 でテストしました。

#### ローカルでの実行

アプリケーションをローカルでデバッグするには、デバッグ セッション中にInternet Explorerの*保護モード*を一時的に無効にします。

1. Internet Explorerで、[**ツール**&gt;&gt;**[セキュリティ**] タブ&gt;**Internet** ゾーンを選択します。
2. **[保護モードを有効にする (Internet Explorerの再起動が必要)]** チェック ボックスをオフにします。
3. [**OK] を**選択してInternet Explorerを再起動します。

デバッグが完了したら、前の手順に従い、保護**モードを有効にする (Internet Explorerを再起動する必要があります)** チェック ボックスをオンにします (オフではなく)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/v1-migration"} -->
## MSAL v1.x から MSAL v2.x への移行 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v1-migration
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: MSAL v1.x から MSAL v2.x に移行する方法について説明します

MSAL を初めて使用する場合は、 [ここから](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/initialization)始める必要があります。 MSAL v1.x から来ている場合は、このガイドに従って、MSAL v2.x を使用するようにコードを更新できます

### 1. アプリケーションの登録を更新する

テナントのMicrosoft Entra 管理センターに移動し、アプリの登録を確認します。 MSAL 2.x の [新しい登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-app-registration#create-the-app-registration) を作成することも、MSAL 1.x に使用している登録の [既存の登録を更新](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-app-registration#redirect-uri-msaljs-20-with-auth-code-flow) することもできます。

### 2. `msal-browser` パッケージをプロジェクトに追加する

npm を使用して、次のコマンドを使用します。

```javascript
npm install @azure/msal-browser
```

### 3. コードを更新する

MSAL 1.x では、次のようにアプリケーション インスタンスを作成しました。

```javascript
import * as msal from "msal";

const msalInstance = new msal.UserAgentApplication(config);
```

MSAL 2.x では、新しい `PublicClientApplication` オブジェクトを使用するようにこれを更新できます。

```javascript
import * as msal from "@azure/msal-browser";

const msalInstance = new msal.PublicClientApplication(config);
```

渡される構成オブジェクトには、いくつかの小さな違いがある場合があります。 `UserAgentApplication` オブジェクトにさらに高度な構成を渡す場合は、新しいアプリ オブジェクト構成オプションの詳細については、[こちらを](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/configuration)参照してください。

要求と応答のオブジェクトシグネチャが変更されました。 `acquireTokenSilent` 対話型 API とは別のオブジェクト署名が作成されました。 要求 API の構成の詳細については、 [こちらを](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/request-response-object) 参照してください。

MSAL 1.x のほとんどの API は、変更なしで MSAL 2.x に引き継がれたものです。 一部の関数は削除されました。

- `handleRedirectCallback`
- `urlContainsHash`
- `getCurrentConfiguration`
- `getLoginInProgress`
- `getAccount`
- `getAccountState`
- `isCallback`

MSAL 2.x では、MSAL が応答から承認コードを解析するとすぐにトークン交換が実行されるため、ハッシュからの応答の処理は非同期操作です。 このため、MSAL は、リダイレクト呼び出しを実行するときに、MSAL によって完全に処理されたときに解決される promise を返す `handleRedirectPromise` 関数を提供します。 リダイレクト メソッドを使用する場合、 `redirectUri` として使用されるページは、応答が処理され、リダイレクトから戻るときにトークンがキャッシュされるように、 `handleRedirectPromise` を実装する必要があります。

```javascript
const myMSALObj = new msal.PublicClientApplication(msalConfig); 

// Register Callbacks for Redirect flow
myMSALObj.handleRedirectPromise().then((tokenResponse) => {
    let accountObj = null;
    if (tokenResponse !== null) {
        accountObj = tokenResponse.account;
        const id_token = tokenResponse.idToken;
        const access_token = tokenResponse.accessToken;
    } else {
        const currentAccounts = myMSALObj.getAllAccounts();
        if (!currentAccounts || currentAccounts.length === 0) {
            // No user signed in
            return;
        } else if (currentAccounts.length > 1) {
            // More than one user signed in, find desired user with getAccountByUsername(username)
        } else {
            accountObj = currentAccounts[0];
        }
    }
    
    const username = accountObj.username;
   
}).catch((error) => {
    handleError(error);
});

function signIn() {
    myMSALObj.loginRedirect(loginRequest);
}

async function getTokenRedirect(request) {
    return await myMSALObj.acquireTokenSilent(request).catch(error => {
        this.logger.info("silent token acquisition fails. acquiring token using redirect");
        // fallback to interaction when silent call fails
        return myMSALObj.acquireTokenRedirect(request)
    });
}
```

`loginPopup`、`acquireTokenPopup`、または`acquireTokenSilent`の呼び出し中に、約束が解決されるのを待つことができます。

```javascript
const myMSALObj = new msal.PublicClientApplication(msalConfig); 

async function signIn(method) {
    try {
        const loginResponse = await myMSALObj.loginPopup(loginRequest);
    } catch (err) {
        handleError(error);
    }

    const currentAccounts = myMSALObj.getAllAccounts();
    if (!currentAccounts || currentAccounts.length === 0) {
        // No user signed in
        return;
    } else if (currentAccounts.length > 1) {
        // More than one user signed in, find desired user with getAccountByUsername(username)
    } else {
        accountObj = currentAccounts[0];
    }
}

async function getTokenPopup(request) {
    return await myMSALObj.acquireTokenSilent(request).catch(async (error) => {
        this.logger.info("silent token acquisition fails. acquiring token using popup");
        // fallback to interaction when silent call fails
        return await myMSALObj.acquireTokenPopup(request).catch(error => {
            handleError(error);
        });
    });
}
```

使用方法の詳細については、 [ログイン](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/login-user) と [トークンの取得](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/acquire-token) に関するドキュメントを参照してください。

リフレッシュ トークンがトークン応答の一部として返されるようになり、ライブラリでユーザーの操作や iframe を使用せずにアクセス トークンを更新するために使用されます。 トークンの更新の詳細については、 [トークンの有効期間](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/token-lifetimes) に関するドキュメントを参照してください。

他のすべての API は、以前と同様に機能する必要があります。 [MSAL](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples/VanillaJSTestApp2.0) 2.0 の動作例については、既定のサンプルを参照することをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/v2-migration"} -->
## MSAL v2.x から MSAL v3.x への移行 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v2-migration
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: MSAL v2.x から MSAL v3.x に移行する方法について説明します

MSAL を初めて使用する場合は、 [ここから](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/initialization)始める必要があります。

MSAL v1.x から来ている場合は、最初に [このガイド](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v1-migration) を確認して MSAL v2.x に移行してから、次の手順に従う必要があります。

MSAL v2.x から来ている場合は、このガイドに従って、MSAL v3.x を使用するようにコードを更新できます。

### 破壊的な変更

#### アプリケーションのインスタンス化

MSAL v2.x では、次のようにアプリケーション インスタンスを作成しました。

```javascript
import { PublicClientApplication } from "@azure/msal-browser";

const msalConfig = {
    auth: {
        clientId: 'your_client_id'
    }
};

const msalInstance = new PublicClientApplication(msalConfig);
```

MSAL v3.x では、アプリケーション オブジェクトも初期化する必要があります。 自由に使用できるオプションがいくつかあります。

##### オプション 1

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

##### 方法 2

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

#### 要求ベースのキャッシュ

MSAL v2.x では、要求に要求を追加すると、要求された要求文字列のハッシュが既定でトークン キャッシュ キーに追加されます。 これは、MSAL 2.x が既定で要求に基づいてトークンをキャッシュして照合することを意味します。 MSAL v3.x では、この動作は既定ではなくなりました。 MSAL v3.x の既定の動作は、トークンが以前にキャッシュされていて、まだ有効であるかどうかに関係なく、要求が要求されるたびにトークンを更新するためにネットワークに移動することです。 次に、ネットワークに移動した後、要求のないサイレント要求が後で実行された場合に備えて、受信したトークンによってキャッシュされたトークンが上書きされます。 MSAL v3.x でクレーム ベースのキャッシュを有効にして MSAL v2.x と同じ動作を維持するには、クライアント アプリケーション構成オブジェクトで true に設定された `cacheOptions.claimsBasedCachingEnabled` 構成フラグを使用する必要があります。

```typescript
const msalConfig = {
    auth: {
        ...
    },
    ...
    cache: {
        claimsBasedCachingEnabled: true
    }
}

const msalInstance = new msal.PublicClientApplication(msalConfig);
await msalInstance.initialize();
```

他のすべての API は、MSAL v2.x と下位互換性があります。 [MSAL](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-browser-samples/VanillaJSTestApp2.0) v3.0 の動作例については、既定のサンプルを参照することをお勧めします。

#### 暗号

MSAL v3.x は、ネイティブ ブラウザー暗号化 API `window.msCrypto`を優先して、IE11 ネイティブ暗号化`window.msrCrypto`と Microsoft Research JavaScript Cryptography Library (MSR crypto) `window.crypto`のサポートを削除します。 MSR 暗号化に使用された `config.system.cryptoOptions` 暗号化オプションもサポートされなくなりました。

### 主な変更

#### ブラウザーのサポート

MSAL.js は、次のブラウザーをサポートしなくなりました。

- IE 11
- Edge (レガシ)

#### パッケージの依存関係

TypeScript のバージョンが `3.8.3` から `4.9.5` に更新されました。

#### コンパイラ オプション

モジュール/ターゲット バージョンがそれぞれ `es6`/`es5` から `es2020`/`es2020` にバンプされました。

#### CDN

MSAL.js は CDN でホストされなくなりました。 詳細については [、このドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/cdn-usage) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/v3-migration"} -->
## MSAL Browser v3 から v4 への移行 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v3-migration
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: loadExternalTokens の非同期変更やプラットフォーム ブローカーの名前変更など、ブラウザー アプリケーションを MSAL Browser v3 から v4 に移行する方法について説明します。

Note

v4 から v5 に移行する場合は、「 [MSAL Browser v4 から v5 への移行](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v4-migration)」を参照してください。

MSAL を初めて使用する場合は、「 [アプリケーションの初期化](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/initialization)」から始める必要があります。

MSAL v2 から移行する場合は、まず [MSAL Browser v2 から v3 への移行](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v2-migration) を確認して MSAL v3 に移行し、その後で次の手順に従ってください。

MSAL v3 から来ている場合は、このガイドに従って、MSAL v4 を使用するようにコードを更新できます。

### API の破壊的変更

#### loadExternalTokens API が非同期になりました

[`loadExternalTokens` API](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/testing) は非同期になり、Promise を返します。 この API を使用している場合は、その結果を使用する前に Promise が解決されるのを待つようにコードを更新する必要があります。

```js
const msalTokenCache = myMSALObj.getTokenCache();

// v3
const authenticationResult = msalTokenCache.loadExternalTokens(
    silentRequest,
    serverResponse,
    loadTokenOptions
);

// v4 change this to:
const authenticationResult = await msalTokenCache.loadExternalTokens(
    silentRequest,
    serverResponse,
    loadTokenOptions
);
```

#### allowNativeBroker の名前が allowPlatformBroker に変更された

`allowNativeBroker`構成パラメーターの名前が `allowPlatformBroker` に変更されました。 デバイスバインド トークンを使用している場合は、この機能を引き続き使用するように構成を更新する必要があります。 動作や既定値に対するその他の変更はありません。 [デバイス バインド トークン](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/device-bound-tokens)のプラットフォーム ブローカーの詳細を確認します。

```js
// v3
const msalConfig = {
    auth: {
        clientId: "insert-clientId"
    },
    system: {
        allowNativeBroker: true
    }
};

// v4 change this to:
const msalConfig = {
    auth: {
        clientId: "insert-clientId"
    },
    system: {
        allowPlatformBroker: true
    }
};
```

### 動作の破壊的変更

次の変更ではコードを変更する必要はありませんが、ライブラリの動作の変更に関する FYI としてここに記載されています。

#### LocalStorage 暗号化

v4 以降では、`localStorage` キャッシュの場所を使用している場合、認証成果物は [HKDF](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/encrypt#aes-gcm) を使用して [AES-GCM](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/deriveKey#hkdf) で暗号化され、キーが派生します。 基本キーは、 `msal.cache.encryption`というタイトルのセッション Cookie に格納されます。

この Cookie は、ブラウザー インスタンス (タブではない) が閉じられると自動的に削除されるため、セッションが終了した後に認証アーティファクトを復号化できなくなります。 これらの有効期限が切れた認証アーティファクトは、次回 MSAL が初期化されるときに削除され、ユーザーは再認証が必要になる場合があります。 `localStorage`の場所は引き続きクロスタブ キャッシュの永続化を提供しますが、ブラウザー セッション間では保持されません。

Important

この暗号化の目的は、追加のセキュリティを提供 **せず** 、認証アーティファクトの永続化を減らすことです。 悪意のあるアクターがブラウザー ストレージにアクセスできる場合は、キーにアクセスすることも、キャッシュをまったく必要とせずに、ユーザーに代わってトークンを要求することもできます。 アプリケーションが XSS 攻撃に対して脆弱でないことを確認するのは、お客様の責任です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/v4-migration"} -->
## MSAL Browser v4 から v5 への移行 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v4-migration
- Service: msal / msal-js
- Article date: 2026-03-15
- Summary: COOP のサポート、localStorage 暗号化、API の変更など、ブラウザー アプリケーションを MSAL Browser v4 から v5 に移行する方法について説明します。

MSAL を初めて使用する場合は、 [ここから](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/initialization)始める必要があります。

MSAL v2 から来ている場合は、最初に [このガイド](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v2-migration) を確認して MSAL v3 に移行する必要があります。 MSAL v3 から来ている場合は、最初に [このガイド](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v4-migration) を確認して MSAL v4 に移行してから、次の手順に従う必要があります。

MSAL v4 から来ている場合は、このガイドに従って、MSAL v5 を使用するようにコードを更新できます。

### API の破壊的変更

#### SignedHttpRequest.removeKeys 戻り値の型が変更されました

`removeKeys` クラスの`SignedHttpRequest`関数は、`Promise<void>`ではなく`Promise<boolean>`を返すようになりました。 Promise 正常な解決は、以前の `true` の戻り値に相当するようになりました。 エラーが発生した場合、`false` を返す代わりにエラーとしてスローされるようになりました。

```javascript
// BEFORE
const shr = new SignedHttpRequest(shrParameters, shrOptions);
const result = await shr.removeKeys(thumbprint);
if (result) {
    // do something on success
} else {
    // do something on failure
}

// AFTER
const shr = new SignedHttpRequest(shrParameters, shrOptions);
await shr
    .removeKeys(thumbprint)
    .then(() => {
        // do something on success
    })
    .catch((e) => {
        // do something on failure
        console.log(e);
    });
```

#### TokenCache と loadExternalTokens

[loadExternalTokens](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/testing#the-loadexternaltokens-api) の MSAL JS API が変更されました。 それらの変更を次に示します。

- `TokenCache` オブジェクトと `getTokenCache()` が削除されました
- `loadExternalTokens()` API は別のエクスポートになり、パラメーターとして`Configuration`が必要になりました

```js
// BEFORE

const pca = new PublicClientApplication(config);
await pca
    .getTokenCache()
    .loadExternalTokens(silentRequest, serverResponse, loadTokenOptions);

//AFTER

await loadExternalTokens(
    config,
    silentRequest,
    serverResponse,
    loadTokenOptions
);
```

#### `handleRedirectPromise` API シグネチャが変更されました

以前は、 `PublicClientApplication.handleRedirectPromise` 省略可能なハッシュ パラメーターを使用しました。 `HandleRedirectPromiseOptions`と呼ばれる新しいオプションの種類が導入されました。 MSAL Browser v5 の時点では、 `HandleRedirectPromiseOptions` 型の省略可能なオブジェクトが、 `handleRedirectPromise()` 受け入れる唯一のパラメーターです。

```javascript
// BEFORE
const hash = window.location.hash; // Arbitrary example value
pca.handleRedirectPromise(hash);

// AFTER
pca.handleRedirectPromise({
    hash: window.location.hash, // Option nested inside a `HandleRedirectPromiseOptions` object
    navigateToLoginRequestUrl: true, // Additional option
});
```

#### `PublicClientApplication` の一部の機能の削除

`PublicClientApplication`の次の関数は削除されました。

1. `enableAccountStorageEvents()` と `disableAccountStorageEvents()`: アカウント ストレージ イベントが常に有効になりました。 これらの関数呼び出しは必要なくなりました。
2. `getAccountByHomeId()`、 `getAccountByLocalId()`、 `getAccountByUsername()`: 代わりに `getAccount()` を使用します。

    ```typescript
    // BEFORE
    const account1 = accountManager.getAccountByHomeId(yourHomeAccountId);
    const account2 = accountManager.getAccountByLocalId(yourLocalAccountId);
    const account3 = accountManager.getAccountByUsername(yourUsername);
    
    // AFTER
    const account1 = accountManager.getAccount({
        homeAccountId: yourHomeAccountId,
    });
    const account2 = accountManager.getAccount({
        localAccountId: yourLocalAccountId,
    });
    const account3 = accountManager.getAccount({ username: yourUsername });
    ```
3. `logout()`: 代わりに `logoutRedirect()` または `logoutPopup()` を使用します。

#### `startPerformanceMeasurement()` の削除

`startPerformanceMeasurement()` は削除されました。 代わりに、`startMeasurement()` を使用してください。

#### `PublicClientNext` の削除

`PublicClientNext` クラスとその静的メソッド`createPublicClientApplication()`は、MSAL v5 で削除されました。 アプリケーションの要件に応じて、次のいずれかの代替手段を使用する必要があります。

- **`PublicClientApplication`**: これは、標準のシングルアプリ シナリオに使用します。 これが既定で最も一般的な使用方法です。
- **`createNestablePublicClientApplication`**: 入れ子になったアプリ (NAA) をサポートする必要がある場合に使用します。 入れ子になったアプリ ブリッジが使用できない場合、または入れ子になったアプリ認証をサポートするようにハブが構成されていない場合、この関数は自動的に標準の PublicClientApplication にフォールバックします。 詳細については、[入れ子になったアプリの構成](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/initialization#nested-app-configuration)を参照してください。
- **`createStandardPublicClientApplication`**: これを使用して、標準 (NAA 以外) の PublicClientApplication インスタンスをインスタンス化して初期化します。

##### 移行の例

```typescript
// BEFORE (using PublicClientNext)
import { PublicClientNext } from "@azure/msal-browser";

const pca = PublicClientNext.createPublicClientApplication(config);
```

```typescript
// AFTER (standard usage)
import { PublicClientApplication } from "@azure/msal-browser";

const pca = new PublicClientApplication(config);
await pca.initialize();
```

```typescript
// AFTER (nested app support)
import { createNestablePublicClientApplication } from "@azure/msal-browser";

const pca = await createNestablePublicClientApplication(config);
```

```typescript
// AFTER (standard)
import { createStandardPublicClientApplication } from "@azure/msal-browser";

const pca = await createStandardPublicClientApplication(config);
```

ほとんどのアプリケーションでは、 `PublicClientNext.createPublicClientApplication(config)` を `new PublicClientApplication(config)` に置き換える必要があります。 以前に `supportsNestedAppAuth` 構成オプションを使用していた場合は、代わりに `createNestablePublicClientApplication(config)` に移行します。

#### PublicClientApplication.createPublicClientApplication 静的関数の削除

`createPublicClientApplication`の`PublicClientApplication`静的関数は削除され、個別にエクスポートされた`createStandardPublicClientApplication`に置き換えられました。

##### 移行の例

```typescript
// BEFORE
import { PublicClientApplication } from "@azure/msal-browser";

const pca = await PublicClientApplication.createPublicClientApplication(config);
```

```typescript
// AFTER
import { createStandardPublicClientApplication } from "@azure/msal-browser";

const pca = await createStandardPublicClientApplication(config);
```

### 構成の変更

#### BrowserAuthOptions の変更

1. `skipAuthorityMetadataCache` パラメーターが Configuration の BrowserAuthOptions から削除されました。
2. `protocolMode` パラメーターは、Configuration の BrowserAuthOptions ではなく SystemOptions に移動されました。
3. `supportsNestedAppAuth` パラメーターは削除されました。 入れ子になったアプリの `createNestablePublicClientApplication` API を代わりに使用します。 入れ子になったアプリの詳細 [については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/initialization#nested-app-configuration)。
4. `navigateTologinRequestUrl` パラメーターは Configuration の BrowserAuthOptions から削除されました。代わりに、`handleRedirectPromise`の呼び出しのパラメーターとして options オブジェクト内で指定できるようになりました。

    ```typescript
    pca.handleRedirectPromise({ navigateToLoginRequestUrl: false });
    ```
5. `encodeExtraQueryParams` パラメーターは削除されました。 追加のクエリ パラメーターはすべてエンコードされます。
6. `supportsNestedAppAuth` パラメーターは削除されました。 `createNestablePublicClientApplication()` を代わりに使用します。

    ```typescript
        // BEFORE
        const pca = new PublicClientApplication({
            auth: {
                clientId: "your-client-id",
                authority: "https://login.microsoftonline.com/common"
                supportsNestedAppAuth: true
            },
        });
    
        // AFTER
        const pca = await createNestablePublicClientApplication({
            auth: {
                clientId: "your-client-id",
                authority: "https://login.microsoftonline.com/common"
            }
        });
    ```
7. `OIDCOptions` パラメーターは、`ResponseMode`ではなく`ServerResponseType`を受け取るようになりました。 `ResponseMode.QUERY`ではなく、`ServerResponseType.QUERY`や`ResponseMode.FRAGMENT`の代わりに`ServerResponseType.FRAGMENT`を使用してください。

#### CacheOptions の変更

次のパラメーターは MSAL Browser v4 で非推奨となり、v5 の `CacheOptions` から削除されました。

1. `temporaryCacheLocation`
2. `claimsBasedCachingEnabled` - アクセス トークンは、要求された要求に基づいて格納されなくなりました。
3. `storeAuthStateInCookie`
4. `secureCookies` - すべての Cookie が HTTPS 経由でのみ安全に送信されるようになりました。
5. `cacheMigrationEnabled`

#### システム オプション

1. `protocolMode` パラメーターは、Configuration の`SystemOptions`から`BrowserAuthOptions`に移動されました。 オプションや機能に変更はありません。
2. `navigateFrameWait` パラメーターは削除されました。 これは以前、MSAL.jsでサポートされなくなった古いブラウザーで必要とされていました。
3. `iframeHashTimeout`パラメーターと `windowHashTimeout` パラメーターは、それぞれ `iframeBridgeTimeout` および `popupBridgeTimeout` に置き換えられました。 これらのタイムアウトは、BroadcastChannel API 経由でリダイレクト ブリッジからの応答を待機する時間を制御するようになりました。

##### `asyncPopups`

`asyncPopups` パラメーターの名前が `navigatePopups` で `SystemOptions` に変更され、オプションが逆になります。 ポップアップを開いて後で移動するかどうかを設定します。 true に設定すると、空白のポップアップが開き、ログイン ドメインに移動します。 false に設定すると、ポップアップがログイン ドメインに直接開かれます。 これは、デスクトップ アプリやプログレッシブ Web アプリなど、 `about:blank` がサポートされていないシナリオでは false に設定できます。

Important

既定では、 `navigatePopups` は `true` に設定されます。 以前 `asyncPopups` を使用していた場合は、 `navigatePopups` に変更し、構成を元に戻す必要があります。

詳細については、 [構成に関するドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/configuration#system-config-options) を参照してください。

### 要求時の変更

#### `onRedirectNavigate` パラメーターの削除

`onRedirectNavigate` パラメーターは、今後の オブジェクト`Configuration`、`RedirectRequest`および`EndSessionRequest` オブジェクトから削除されます。 使用する必要がある場合は、msal 構成で設定してください。

#### 追加の要求パラメーターの統合

次の要求パラメーターが削除されました。

- `authorizePostBodyParams`
- `tokenBodyParameters`
- `tokenQueryParameters`

追加の要求パラメーターを簡略化するには、新しい `extraParameters` 要求オプションで汎用の追加パラメーターを使用する必要があります。 リクエストで `extraParameters` が設定されている場合、それらは、リクエストで構成されている `httpMethod`（既定値は `GET`）に応じて、URL のクエリ文字列またはリクエスト本文内のすべてのトークンサービス呼び出しで送信されます。 **URL クエリ文字列に含まれている必要がある追加のパラメーターを送信するには、 `extraQueryParameters` 引き続き使用できます。**

Note

追加のパラメーターを `extraQueryStringParameters` にするか、 `extraParameters`に入れるのかわからない場合は、 `extraParameters`に入る可能性が最も高くなります。

##### v4（以前の）リクエストの例:

```javascript
// Example of a GET request with extra parameters
const authRequest = {
    scopes: ["SAMPLE_SCOPE"],
    extraQueryParamters: {
        "dc": "DC_VALUE" // This was sent on the query string on GET /authorize
    },
    tokenBodyParameters: {
        "extra_parameters_assertion": "ASSERTION_VALUE" // This was sent on the POST body to /token
    },
    tokenQueryParamters: {
        "slice": "SLICE_VALUE" // This was sent on the query string on POST /token
    }
}

// Example of a POST request with extra parameters
const authRequest = {
    scopes: ["SAMPLE_SCOPE"],
    httpMethod: "POST", // default is "GET" -> Determines method for "/authorize" call. Calls to "/token" are always POST
    extraQueryParamters: {
        "dc": "DC_VALUE" // This was sent on the query string on POST /authorize
    },
    authorizePostBodyParameters: {
        "extra_parameters_assertion": "ASSERTION_VALUE", // This was sent on the body on POST /authorize
    }
    tokenBodyParameters: {
        "extra_parameters_assertion": "ASSERTION_VALUE" // This was sent on the POST body to /token
    },
    tokenQueryParamters: {
        "slice": "SLICE_VALUE" // This was sent on the query string on POST /token
    }
}
```

##### v5 リクエストの例

```javascript
// Example of a GET request with extra parameters
const authRequest = {
    scopes: ["SAMPLE_SCOPE"],
    extraQueryParamters: {
        // Will be sent in query string to /authorize and /token
        "dc": "DC_VALUE",
        "slice": "SLICE_VALUE"
    },
    extraParameters: {
        "extra_parameters_assertion": "ASSERTION_VALUE", // Will be sent in query string to /authorize and in body to /token
    },
};

// Example of a POST request with extra parameters
const authRequest = {
    scopes: ["SAMPLE_SCOPE"],
    httpMethod: "POST", // default is "GET" -> Determines method for "/authorize" call. Calls to "/token" are always POST
    extraQueryParamters: {
        // Will be sent in query string to /authorize and /token
        "dc": "DC_VALUE",
        "slice": "SLICE_VALUE"
    },
    extraParameters: {
        extra_parameter_assertion: "assertion_value", // Will be sent in post body to /authorize and /token
    },
};
```

Note

MSAL によって、 `extraParameters` を URL 文字列にエンコードする必要があると判断された場合、 `extraParameters` は同じ名前のパラメーターを上書きする方法で `extraQueryParams` とマージされます。 このような場合、 `extraParameters` のパラメーターの値は、 `extraQueryParams`の値よりも優先されます。

#### Cross-Origin-Opener-Policy (COOP) 対応

MSAL Browser v5 には、クロスオリジンOpener-Policy (COOP) の組み込みサポートが導入されています。これにより、参照コンテキストを分離することでセキュリティが強化されます。 認証サービス (Microsoft Entra IDまたは Azure AD B2C) が COOP ヘッダーを返すと、従来のポップアップおよびサイレント iframe 認証フローが制限されます。 MSAL v5 には、COOP 対応環境での認証を処理するためのリダイレクト ブリッジ メカニズムが用意されています。

Note

Microsoft Entra ID (以前のAzure AD) では、COOP が既定で有効になっています。 Azure AD B2C の場合、COOP の可用性は、バックエンド構成と使用されている認証エンドポイントによって異なります。

##### 変更された内容

認証サービスの応答 ( `Cross-Origin-Opener-Policy: same-origin` など) に COOP ヘッダーが存在する場合、認証ウィンドウがメイン アプリケーション ウィンドウと通信できないため、従来のポップアップおよびサイレント iframe 認証フローは失敗します。 MSAL v5 は、リダイレクト ブリッジ パターンを導入することでこれを解決します。

**すべての認証フロー** (`acquireTokenSilent()`、 `ssoSilent()`、 `loginPopup()`、 `loginRedirect()`) でリダイレクト ブリッジが使用されるようになりました。 リダイレクト ブリッジは、フローに基づいて認証応答を異なる方法で処理します。

- **ポップアップ フローとサイレント フロー**: リダイレクト ブリッジは、BroadcastChannel API を使用してメイン アプリケーション ウィンドウに認証応答をブロードキャストします
- **リダイレクト フロー**: リダイレクト ブリッジは、URL の認証応答を使用してリダイレクトを開始したアプリケーションのページに戻ります

##### しくみ

1. **メイン アプリケーション**: アプリケーションは、`loginPopup()`、`ssoSilent()`、または `loginRedirect()` を使用して認証を開始します
2. **リダイレクト**: MSAL は、機関ページへのポップアップ/iframe/ウィンドウを開きます
3. **認証フロー**: 機関ページが OAuth フローを完了し、認証応答を受け取ります
4. **応答処理**: リダイレクト ページでは、次の新しい `broadcastResponseToMainFrame()`関数が使用されます。
    - **ポップアップ/サイレント フロー**の場合: BroadcastChannel API を使用してメイン ウィンドウに応答をブロードキャストします
    - **リダイレクト フロー**の場合: 認証応答で`acquireTokenRedirect`が開始されたページに移動します
5. **トークンの取得**: メイン アプリケーションが応答を受け取り、トークンの取得を完了します

##### 移行の手順

###### 1. リダイレクト ブリッジ ページを設定する

`broadcastResponseToMainFrame()`から`@azure/msal-browser/redirect-bridge`を呼び出すページを作成します。 このページは COOP ヘッダーと共に提供 **しないでください** 。

セットアップはビルド システムによって異なります。 **[リダイレクト ブリッジのセットアップ ガイド Framework-Specific](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/redirect-bridge)** 参照してください。

| フレームワーク | Approach |
| --- | --- |
| [角度](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/redirect-bridge#angular) | ルート コンポーネント + 省略可能な `angular.json` アセット |
| [Vite](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/redirect-bridge#vite) | 複数ページ `rollupOptions.input` |
| [Webpack](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/redirect-bridge#webpack) | 別個のエントリ + `HtmlWebpackPlugin` |
| [Next.js](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/redirect-bridge#nextjs) | `MsalProvider` から除外されるページコンポーネント |
| CRA (React アプリの作成) | 静的 `public/redirect.html` ページ |
| [Express.js](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/redirect-bridge#expressjs--nodejs-backend) | サーバー側 COOP ヘッダーの除外 |

「**リダイレクト URI に関する考慮事項** |  | [」も参照してください](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Cross-Origin-Opener-Policy)。

###### 2. MSAL 構成を更新する

`redirectUri`を新しいリダイレクト ブリッジ ページにポイントします。

```javascript
const msalConfig = {
    auth: {
        clientId: "{your-client-id}",
        authority: "https://login.microsoftonline.com/common",
        redirectUri: "https://{your-app-home-page}/redirect",
    },
};
```

Important

また、**Entra ID アプリの登録**でリダイレクト URI を更新[する必要があります](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app#add-a-redirect-uri)。 URI は、パス、プロトコル、ポートなど、 **正確に** 一致する必要があります。 これを行わないと、 `redirect_uri_mismatch` エラーが発生します。

### 動作の破壊的変更

#### イベントの種類と InteractionStatus の変更

イベントの種類と InteractionStatus を統合し、発生した API ではなく、何が起こったかを反映しました。

1. `SSO_SILENT` および `ACQUIRE_TOKEN_BY_CODE` イベントは、 `ACQUIRE_TOKEN` イベント (`START`/`SUCCESS`/`FAILURE` バリアント) に置き換えられました
2. `ACCOUNT_ADDED``ACCOUNT_REMOVED`は、それぞれ`LOGIN_SUCCESS`と`LOGOUT_SUCCESS`に置き換えられました。
3. `LOGIN_START``LOGIN_FAILURE`は、それぞれ`ACQUIRE_TOKEN_START`と`ACQUIRE_TOKEN_FAILURE`に置き換えられました。
4. `LOGIN_SUCCESS`のペイロードが`AccountInfo` オブジェクトになりました。
5. ログインが成功すると、 `LOGIN_SUCCESS` イベントと `ACQUIRE_TOKEN_SUCCESS` イベントの両方が出力されるようになりました。

##### `LOGIN_SUCCESS` ペイロードの種類の移行

イベント コールバックで現在 `LOGIN_SUCCESS` ペイロードを `AuthenticationResult` にキャストしている場合は、`LOGIN_SUCCESS` には `AccountInfo` を使用するように更新し、`ACQUIRE_TOKEN_SUCCESS` には `AuthenticationResult` を使用してください。

```typescript
// BEFORE (v4-style assumption)
import {
    EventType,
    AuthenticationResult,
} from "@azure/msal-browser";

pca.addEventCallback((event) => {
    if (event.eventType === EventType.LOGIN_SUCCESS) {
        const result = event.payload as AuthenticationResult;
        setAccount(result.account); // Will silently fail in v5 where payload is AccountInfo, not AuthenticationResult
    }
});
```

```typescript
// AFTER (v5-safe handling)
import {
    EventType,
    AuthenticationResult,
    AccountInfo,
} from "@azure/msal-browser";

pca.addEventCallback((event) => {
    if (event.eventType === EventType.LOGIN_SUCCESS) {
        const account = event.payload as AccountInfo;
        setAccount(account);
    }

    if (event.eventType === EventType.ACQUIRE_TOKEN_SUCCESS) {
        const result = event.payload as AuthenticationResult;
        setAccessToken(result.accessToken);
    }
});
```

#### エラー メッセージ形式の変更

バンドル サイズを小さくするために、エラー メッセージがバンドルから移動されました。 エラーがスローされると、 `message` プロパティは、説明的なエラー メッセージではなく、エラー ドキュメントへの汎用リンクを返すようになりました。

```javascript
// BEFORE (v4)
error.message = "Token request cannot be made without authorization code or refresh token.";

// AFTER (v5)
error.message = "See https://aka.ms/msal.js.errors#request_cannot_be_made for details";
```

`errorCode` プロパティは変更されず、特定のエラーを識別するために引き続き使用できます。 エラーの詳細な説明については、 [エラーのドキュメントを参照してください](https://aka.ms/msal.js.errors)。

Important

アプリケーションが `error.message` プロパティの解析または表示に依存している場合は、代わりに `errorCode` を使用するようにエラー処理コードを更新するか、ユーザーをドキュメント リンクに誘導する必要があります。

##### エラー処理コードの更新

**ユーザーにエラーを表示する場合**は、`errorCode`を直接表示するのではなく、`error.message`をわかりやすいメッセージにマップします。

```javascript
// BEFORE (v4)
showError(error.message);

// AFTER (v5) — use errorCode for user-facing messages
const userMessages = {
    request_cannot_be_made: "Please sign in again to continue.",
    interaction_required: "Additional verification is needed.",
    consent_required: "Administrator approval is required for this action.",
    login_required: "Your session has expired. Please sign in again.",
    // Add mappings for error codes your application encounters
};
showError(userMessages[error.errorCode] || "An authentication error occurred.");
```

**条件付きロジックのエラーを解析する場合**は、 `message` の文字列一致から `errorCode` の比較に切り替えます (これは v4 で既に推奨されているアプローチでした)。

```javascript
// BEFORE (v4) — fragile, relied on message text
if (error.message.includes("interaction_required")) {
    await msalInstance.acquireTokenPopup(request);
}

// AFTER (v5) — use errorCode (stable across versions)
if (error.errorCode === "interaction_required") {
    await msalInstance.acquireTokenPopup(request);
}
```

**診断のエラーをログに記録する場合**は、 `errorCode` と `message` の両方を含めます (メッセージには関連するドキュメントへの直接リンクが含まれるようになりました)。

```javascript
// AFTER (v5) — log errorCode for programmatic use, message for the docs link
logger.error(`MSAL Error [${error.errorCode}]: ${error.message}`);
// Output: MSAL Error [request_cannot_be_made]: See https://aka.ms/msal.js.errors#request_cannot_be_made for details
```

Tip

`errorCode`の値は v4 と v5 の間で同じです。`message`形式のみが変更されています。 既存のコードが既に `errorCode`で分岐している場合、変更は必要ありません。

#### コンソールログの変更

バンドル サイズを小さくするために、コンソール ログ メッセージがハッシュされるようになりました。 ブラウザー コンソールに完全なログ メッセージが表示されるのではなく、ハッシュ値が表示されます。

```javascript
// BEFORE (v4)
[Wed, 15 Jan 2025 10:30:45 GMT] : abc-123 : @azure/msal-browser@4.27.0 : Info - Returning token from cache

// AFTER (v5)
[Wed, 15 Jan 2025 10:30:45 GMT] : abc-123 : @azure/msal-browser@5.0.0 : Info - 7f3a9b2c
```

ブラウザー コンソールでのデバッグには、ログをデコードするための追加の手順が必要です。 ハッシュされたログを読み取り可能なメッセージにデコードするには、 [デコード スクリプト](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-browser/scripts/decode-logs.cjs)を使用します。 デコード スクリプトの使用方法の詳細については、スクリプトの [ドキュメントを参照してください](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-browser/scripts/README.md)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/browser/working-with-b2c"} -->
## JavaScript 用 Microsoft Authentication Library を使用して Azure AD B2C を操作する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/working-with-b2c
- Service: msal / msal-js
- Article date: 2025-05-21
- Summary: JavaScript 用 Microsoft Authentication Library (MSAL.js) を使用すると、アプリケーションは Azure AD B2C を操作し、セキュリティで保護された Web API を呼び出すトークンを取得できます。 これらの Web API には、Microsoft Graph、他の Microsoft API、他のユーザーの Web API、または独自の Web API を使用できます。

Important

2025 年 5 月 1 日より、Azure AD B2C は新規のお客様向けに購入できなくなります。 詳細については、[AZURE AD B2C を引き続き購入できますか?](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/faq?tabs=app-reg-ga#azure-ad-b2c-end-of-sale)に関する FAQ を参照してください。

[JavaScript 用 Microsoft Authentication Library (MSAL.js)](https://github.com/AzureAD/microsoft-authentication-library-for-js) を使用すると、JavaScript 開発者は [Azure Active Directory B2C (Azure AD B2C](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/overview)) を使用して、ソーシャル ID とローカル ID でユーザーを認証できます。

Id 管理サービスとして Azure AD B2C を使用すると、顧客がアプリケーションを使用する際のプロファイルのサインアップ、サインイン、および管理方法をカスタマイズおよび制御できます。

Azure AD B2C を使用すると、認証プロセス中にアプリケーションに表示される UI をブランド化およびカスタマイズすることもできます。

### サポートされているアプリの種類とシナリオ

MSAL.js を使用すると、[シングルページ アプリケーション](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/application-types#single-page-applications)は、PKCE を用いた[認可コードフロー](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/authorization-code-flow)を利用して Azure AD B2C にユーザーがサインインできます。 MSAL.js と Azure AD B2C の場合:

- ユーザー **は、** ソーシャル ID とローカル ID で認証できます。
- ユーザーは、Azure AD B2C で保護されたリソースへのアクセスを承認 **できます** (ただし、Microsoft Entra で保護されたリソースにはアクセスできません)。
- ユーザー**は**[、委任されたアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview#types-of-permissions)を使用して Microsoft API (MS Graph API など) のトークンを取得できません。
- 管理者特権を持つユーザーは、**委任されたアクセス許可**を使用して Microsoft API (MS Graph API など) のトークンを取得[できます](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview#types-of-permissions)。

詳細については、「[Azure AD B2C の使用](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/working-with-b2c)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/accounts"} -->
## MSAL ノードのアカウント - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/accounts
- Service: msal / msal-node
- Article date: 2026-03-15
- Summary: MSAL ノードのさまざまな API を使用して、キャッシュされたアカウントにアクセスする方法について説明します。

この記事では、 `msal-node` ライブラリを使用して、Node.js アプリケーション内のキャッシュされたアカウントにアクセスする方法について説明します。 API、 `getAllAccounts()`、 `getAccountByHomeId()`、および `getAccountByLocalId()` について説明します

### Prerequisites

- [Node.js](https://nodejs.org/en/download/)

### 使用方法

`msal-node` ライブラリには、キャッシュされたアカウントにアクセスするための次の異なる API が用意されています。

- `getAllAccounts()`: 現在キャッシュ内にあるすべてのアカウントを返します。 アプリケーションは、トークンをサイレントモードで取得するアカウントを選択する必要があります。
- `getAccountByHomeId()`: `homeAccountId` 文字列を受け取り、キャッシュから一致するアカウントを返します。
- `getAccountByLocalId()`: `localAccountId` 文字列を受け取り、キャッシュから一致するアカウントを返します。

各 API の使用例を次に示します。

#### `getAllAccounts`

複数のアカウントのシナリオの場合:

```javascript
// Initiates Acquire Token Silent flow
function callAcquireTokenSilent() {
    // Find all accounts
    const msalTokenCache = myMSALObj.getTokenCache();
    const cachedAccounts = await msalTokenCache.getAllAccounts();

    // Account selection logic would go here

    const account = .... // Select Account code

    // Build silent request after account is selected
    const silentRequest = {
        account: account,
        scopes: scopes,
    };

    // Acquire Token Silently to be used in MS Graph call
    myMSALObj.acquireTokenSilent(silentRequest)
        .then((response) => {
            // Successful response handling
        })
        .catch((error) => {
            // Error handling
        });
}
```

#### `getAccountByHomeId` および `getAccountByLocalId`

1 つのアカウント シナリオでは、`homeAccountId` フローなどの非サイレント承認フローから受信した最初の`localAccountId` オブジェクトから`AuthResponse`または`Auth Code`を取得する必要があります。

```javascript

// Initialize global homeAccountId variable, ideally stored in application state
let homeAccountId = null; // Same for localAccountId

// Get MSAL Token Cache from MSAL Client Applicaiton object
const msalTokenCache = myMSALObj.getTokenCache();

// Initial token acquisition, second leg of Auth Code flow
function getTokenAuthCode() {
    const tokenRequest = {
        code: req.query.code,
        redirectUri: "http://localhost:3000/redirect",
        scopes: scopes,
    };

    myMSALObj.acquireTokenByCode(tokenRequest).then((response) => {
        // Home account ID or local account ID to be used to find the right account before acquireTokenSilent
        homeAccountId = response.account.homeAccountId; // Same for localAccountId
        .
        .
        .
        // Handle successful token response
    }).catch((error) => {
        // Handle token request error
    });
}
```

アカウントとトークンがキャッシュされ、アプリケーションの状態が`homeAccountId`または`localAccountId`文字列を保持すると、`getAccountByHomeId`呼び出しの前に`getAccountByLocalId`と`acquireTokenSilent`を使用できます。

```javascript
async function getResource() {
    // Find account using homeAccountId or localAccountId built after receiving auth code token response
    const account = await msalTokenCache.getAccountByHomeId(app.locals.homeAccountId); // alternativley: await msalTokenCache.getAccountByLocalId(localAccountId) if using localAccountId

    // Build silent request
    const silentRequest = {
        account: account,
        scopes: scopes,
    };
    // Acquire Token Silently to be used in Resource API call
    pca.acquireTokenSilent(silentRequest)
        .then((response) => {
            // Handle successful resource API response
        })
        .catch((error) => {
            // Handle resource API request error
        });
}
```

複数のアカウントのシナリオでは、 [サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/samples/msal-node-samples/silent-flow/index.js) ( `/graphCall` ルート) を変更して、キャッシュされたすべてのアカウントを一覧表示し、特定のアカウントを選択する必要があります。 関連するビュー テンプレートと `handlebars` テンプレート パラメーターをカスタマイズする必要がある場合もあります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/acquire-token-requests"} -->
## MSAL ノードでのトークンの取得 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/acquire-token-requests
- Service: msal / msal-node
- Article date: 2025-05-21
- Summary: さまざまな OAuth 2.0 フローを使用して MSAL ノードでトークンを取得する方法について説明します。

MSAL Node ではさまざまな承認コード許可がサポートされているため、許可ごとに異なるパブリック API とそれに対応する要求がサポートされます。 この記事では、フローごとに使用できるさまざまなパブリック API と、対応する要求の種類について説明します。 アプリケーションの承認コード フローを実装することを強くお勧めします。

### 認証コード フロー

#### パブリック API

- [getAuthCodeUrl()](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/publicclientapplication#@azure-msal-node-publicclientapplication-getauthcodeurl): この API は、MSAL ノードの `authorization code grant` の最初の区間です。 要求は [AuthorizationUrlRequest 型です](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/authorizationurlrequest)。 アプリケーションには、 `authorization code`の生成に使用できる URL が送信されます。 この URL は任意のブラウザーで開くことができ、そこでユーザーは認証情報を入力すると、`redirectUri`時に登録された  に `authorization code` 付きでリダイレクトされます。 `authorization code`は、次の手順で`token`に引き換えることができます。 パブリック クライアント アプリケーションに対して承認コード フローが実行されている場合は、 [PKCE](https://tools.ietf.org/html/rfc7636) をお勧めします。
- [acquireTokenByCode()](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/publicclientapplication#@azure-msal-node-publicclientapplication-acquiretokenbycode): この API は、MSAL ノードの `authorization code grant` の第 2 段階です。 ここで構築される要求は、 [AuthorizationCodeRequest](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/authorizationcoderequest) 型である必要があります。 アプリケーションは、上記の手順の一環として受信した `authorization code` を渡し、 `token`と交換しました。 パブリック クライアント アプリケーションに対して承認コード フローが実行されている場合は、[PKCE](https://tools.ietf.org/html/rfc7636) をお勧めします。

```javascript

    const authCodeUrlParameters = {
        scopes: ["sample_scope"],
        redirectUri: "your_redirect_uri",
    };

    // get url to sign user in and consent to scopes needed for application
    cca.getAuthCodeUrl(authCodeUrlParameters).then((response) => {
        console.log(response);
    }).catch((error) => console.log(JSON.stringify(error)));

    const tokenRequest = {
        code: "authorization_code",
        redirectUri: "your_redirect_uri",
        scopes: ["sample_scope"],
    };

    // acquire a token by exchanging the code
    cca.acquireTokenByCode(tokenRequest).then((response) => {
        console.log("\nResponse: \n:", response);
    }).catch((error) => {
        console.log(error);
    });
```

### デバイス コード フロー

#### パブリック API

- [acquireTokenByDeviceCode()](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/publicclientapplication#@azure-msal-node-publicclientapplication-acquiretokenbydevicecode): この API を使用すると、アプリケーションはデバイス コードの付与を使用してトークンを取得できます。 要求の種類は [DeviceCodeRequest です](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/devicecoderequest)。 この API は、OAuth 2.0 のデバイス コード フローを使用して認証局から `token` を取得します。 このフローは、ブラウザーにアクセスできない、または入力の制約があるデバイス向けに設計されています。 承認サーバーは、検証コード、エンドユーザー コード、およびエンド ユーザー検証 URI を使用して DeviceCode オブジェクトを発行します。 DeviceCode オブジェクトはコールバックを通じて提供され、エンドユーザーは別のデバイスを使用して検証 URI に移動して資格情報を入力するように指示する必要があります。 クライアントは受信要求を受信できないため、エンド ユーザーが資格情報の入力を完了するまで、承認サーバーを繰り返しポーリングします。

```javascript
const msalConfig = {
    auth: {
        clientId: "your_client_id_here",
        authority: "your_authority_here",
    }
};

const pca = new msal.PublicClientApplication(msalConfig);

const deviceCodeRequest = {
    deviceCodeCallback: (response) => (console.log(response.message)),
    scopes: ["user.read"],
};

pca.acquireTokenByDeviceCode(deviceCodeRequest).then((response) => {
    console.log(JSON.stringify(response));
}).catch((error) => {
    console.log(JSON.stringify(error));
});

```

### リフレッシュ トークン フロー

#### パブリック API

- [acquireTokenByRefreshToken](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/acquire-token-requests#public-apis-2): この API は、新しいトークン セットに提供された更新トークンを交換することによってトークンを取得します。 要求の種類は [RefreshTokenRequest です](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/refreshtokenrequest)。 `refresh token`は応答でユーザーに返されることはありませんが、ユーザー キャッシュからアクセスできます。 非対話型のシナリオでは、 `acquireTokenSilent()` を使用することをお勧めします。 [acquireTokenSilent()を](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/clientapplication)使用する場合、MSAL はトークンのキャッシュと更新を自動的に処理します。

```javascript
const config = {
    auth: {
        clientId: "your_client_id_here",
        authority: "your_authority_here",
    }
};

const pca = new msal.PublicClientApplication(config);

const refreshTokenRequest = {
    refreshToken: "",
    scopes: ["user.read"],
};

pca.acquireTokenByRefreshToken(refreshTokenRequest).then((response) => {
    console.log(JSON.stringify(response));
}).catch((error) => {
    console.log(JSON.stringify(error));
});
```

### サイレント フロー

#### パブリック API

- [acquireTokenSilent](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/clientapplication): この API は、ユーザーによってキャッシュが提供された場合、またはキャッシュが作成された場合に、他の対話型フロー (承認コード フローなど) でこの呼び出しの前にトークンを取得します。 要求の種類は [SilentFlowRequest です](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/silentflowrequest)。 `token`は、トークンが要求されるアカウントをユーザーが指定すると、自動的に取得されます。

```javascript
/**
 * Cache Plugin configuration
 */
const cachePath = "path_to_your_cache_file/msal_cache.json"; // Replace this string with the path to your valid cache file.

const readFromStorage = () => {
    return fs.readFile(cachePath, "utf-8");
};

const writeToStorage = (getMergedState) => {
    return readFromStorage().then(oldFile =>{
        const mergedState = getMergedState(oldFile);
        return fs.writeFile(cachePath, mergedState);
    })
};

const cachePlugin = {
    readFromStorage,
    writeToStorage
};

/**
 * Public Client Application Configuration
 */
const publicClientConfig = {
    auth: {
        clientId: "your_client_id_here",
        authority: "your_authority_here",
        redirectUri: "your_redirectUri_here",
    },
    cache: {
        cachePlugin
    },
};

/** Request Configuration */

const scopes = ["your_scopes"];

const authCodeUrlParameters = {
    scopes: scopes,
    redirectUri: "your_redirectUri_here",
};

const pca = new msal.PublicClientApplication(publicClientConfig);
const msalCacheManager = pca.getCacheManager();
let accounts;

pca.getAuthCodeUrl(authCodeUrlParameters)
    .then((response) => {
        console.log(response);
    }).catch((error) => console.log(JSON.stringify(error)));

const tokenRequest = {
    code: req.query.code,
    redirectUri: "http://localhost:3000/redirect",
    scopes: scopes,
};

pca.acquireTokenByCode(tokenRequest).then((response) => {
    console.log("\nResponse: \n:", response);
    return msalCacheManager.writeToPersistence();
}).catch((error) => {
    console.log(error);
});

// get Accounts
accounts = msalCacheManager.getAllAccounts();

// Build silent request
const silentRequest = {
    account: accounts[0], // You would filter accounts to get the account you want to get tokens for
    scopes: scopes,
};

// Acquire Token Silently to be used in MS Graph call
pca.acquireTokenSilent(silentRequest).then((response) => {
    console.log("\nSuccessful silent token acquisition:\nResponse: \n:", response);
    return msalCacheManager.writeToPersistence();
}).catch((error) => {
        console.log(error);
});
```

### クライアント資格情報フロー

#### パブリック API

- [acquireTokenByClientCredential](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/confidentialclientapplication#@azure-msal-node-confidentialclientapplication-acquiretokenbyclientcredential): この API は、別の Web サービスを呼び出すときに(ユーザーを偽装するのではなく) 認証するために、機密クライアント アプリケーションの資格情報を使用してトークンを取得します。 このシナリオでは、通常、クライアントは中間層 Web サービス、デーモン サービス、またはバックエンド Web アプリケーションです。 高いレベルの保証では、Microsoft ID プラットフォームにより、呼び出し元サービスが、資格情報として (共有シークレットではなく) 証明書を使用することもできます。 要求の種類は [ClientCredentialRequest です](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/clientcredentialrequest)。

#### シークレットを安全に使用する

シークレットはハードコーディングしないでください。 dotenv npm パッケージを使用すると、シークレットを .gitignore に含める必要がある .env ファイル (プロジェクトのルート ディレクトリにあります) にシークレットを格納し、シークレットが誤ってアップロードされるのを防ぐことができます。

```javascript
import "dotenv/config"; // process.env now has the values defined in a .env file

const config = {
    auth: {
        clientId: "your_client_id_here",
        authority: "your_authority_here",
        clientSecret: process.env.clientSecret
    }
};

// Create msal application object
const cca = new msal.ConfidentialClientApplication(config);

// With client credentials flows permissions need to be granted in the portal by a tenant administrator.
// The scope is always in the format "<resource>/.default"
const clientCredentialRequest = {
    scopes: ["https://graph.microsoft.com/.default"], // replace with your resource
};

cca.acquireTokenByClientCredential(clientCredentialRequest).then((response) => {
    console.log("Response: ", response);
}).catch((error) => {
    console.log(JSON.stringify(error));
});
```

### Flow に代わって

- [acquireTokenOnBehalfOf](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/confidentialclientapplication#@azure-msal-node-confidentialclientapplication-acquiretokenonbehalfof): この API は、On Behalf Of Flow を実装します。これは、アプリケーションがサービス/Web API を呼び出すときに使用されます。これは、他の認証フロー (デバイス コード、ユーザー名、パスワードなど) を使用する別のサービス/Web API を呼び出す必要があります。 アクセス トークンは最初に Web API によって取得されます (Web API フローのいずれかによって)。Web API は、OBO を介してこのトークンを別のトークンと交換できます。 要求は [OnBehalfOfRequest](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/onbehalfofrequest) 型です

使用方法については、On Behalf Of フローの [サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/standalone-samples/on-behalf-of) を参照してください。

- [WebAPI](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/on-behalf-of/web-api/index.js) サンプル コード
- [WebApp](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/on-behalf-of/web-app/index.js) サンプル コード
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/brokering"} -->
## ネイティブ トークン ブローカーでの MSAL ノードの使用 (Windows) - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/brokering
- Service: msal / msal-node
- Article date: 2026-06-05
- Summary: MSAL Node でWindowsのネイティブ トークン ブローカーを使用して、デバイス バインド トークンを取得し、所有証明を構成し、ブローカー固有の動作を理解する方法について説明します。

Microsoft Authentication Library (MSAL) ノードでは、ネイティブ トークン ブローカーからのトークンの取得がサポートされています。 ネイティブ ブローカーを使用する場合、更新トークンは取得されたデバイスにバインドされ、 `msal-node` やアプリケーションからはアクセスできません。 これにより、 `msal-node` だけでは実現できない、より高いレベルのセキュリティが提供されます。

この記事では、Windows ブローカーを構成し、所有証明を設定し、ブローカー固有の動作を理解する方法について説明します。

ブローカーのサポートは、次のプラットフォームで利用できます。

| Platform | Broker | ドキュメンテーション |
| --- | --- | --- |
| **Windows** | Web アカウント マネージャー (WAM) | Windows ブローカー (この記事) |
| **macOS** | Microsoft Enterprise SSO プラグイン (ポータル サイト) | [macOS ブローカー](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/brokering-macos) |
| **Linux** | Microsoft Linux のシングル サインオン | [Linux ブローカー](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/brokering-linux) |

### ブローカーとは

認証ブローカーは、ユーザーのコンピューター上で実行され、接続されているアカウントの認証ハンドシェイクとトークンのライフサイクルを管理するコンポーネントです。 Windowsでは、このロールは Web アカウント マネージャー (WAM) によって実行されます。 主な利点は次のとおりです。

- **セキュリティの強化。** セキュリティの強化は、アプリ コードの変更を必要とせずに、OS またはブローカーの更新プログラムを介して提供されます。 更新トークンはデバイスにバインドされ、流出から保護されます。
- **機能のサポート。** 追加のスキャフォールディング コードなしで、Windows Hello、Microsoft Entra 条件付きアクセス ポリシー、Fast Identity Online (FIDO) セキュリティ キーなどの豊富な OS 機能にアクセスできます。
- **システム統合。** アプリケーションは組み込みのアカウント ピッカーに接続されるため、ユーザーは資格情報を再入力する代わりに既存のアカウントをすばやく選択できます。
- **トークン保護。** ブローカーは、更新トークンがデバイスにバインドされていることを確認し、 アプリが所有証明アクセス トークンを取得できるようにします。

### サポートされているアーキテクチャ

- Windows: x64、x86、ARM64

### Prerequisites

- Node.js 18 以降
- 依存関係として `@azure/msal-node-extensions` をインストールする
- ブローカーのリダイレクト URI をアプリの登録に登録します。 必要な値については、「 リダイレクト URI」を参照してください。

### リダイレクト URI

Azure ポータルの**モバイル およびデスクトップ アプリケーション** プラットフォームに、次のリダイレクト URI を登録します。

```text
ms-appx-web://Microsoft.AAD.BrokerPlugin/<your-client-id>
```

`<your-client-id>`をアプリケーションのクライアント ID に置き換えます。

### 機能の有効化

トークン ブローカーを有効にするには、構成パラメーターを 1 つだけ必要とします。 ブローカー構成で `NativeBrokerPlugin` インスタンスを渡します。

```javascript
import { PublicClientApplication, Configuration } from "@azure/msal-node";
import { NativeBrokerPlugin } from "@azure/msal-node-extensions";

const msalConfig: Configuration = {
    auth: {
        clientId: "your-client-id",
    },
    broker: {
        nativeBrokerPlugin: new NativeBrokerPlugin(),
    },
};

const pca = new PublicClientApplication(msalConfig);
```

Note

`msal-node` は、障害が発生した場合に非ブローカー フローにフォールバック *しません* 。 予期しないエラーを回避するために、ブローカー フローをサポートする環境でのみ有効にします。

実際のサンプルは、 [auth-code-cli-brokered-app サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/auth-code-cli-brokered-app)にあります。

### ウィンドウのペアレンティング

認証プロンプトが呼び出し元のアプリケーションに表示され、それ以上の対話をブロックするには、アプリケーションのウィンドウ ハンドルを `acquireTokenInteractive` API に提供します。

CLI アプリでは、ウィンドウ ハンドルを検索するためのベスト エフォート試行が内部で行われますが、信頼性が低い場合があります。

Electron を使用している場合は、 [`getNativeWindowHandle`](https://www.electronjs.org/docs/latest/api/browser-window#wingetnativewindowhandle) API を使用し、結果を `acquireTokenInteractive`に渡します。

```javascript
import { BrowserWindow } from "electron";

const win = new BrowserWindow();
const pca = new PublicClientApplication(msalConfig);

pca.acquireTokenInteractive({
    windowHandle: win.getNativeWindowHandle(),
});
```

### 所持証明

アクセス トークン所有証明 (PoP) は、ネイティブ ブローカーを介してトークンを取得するときにサポートされます。 PoP トークンを要求するには、 `acquireTokenInteractive` または `acquireTokenSilent`に指定された要求オブジェクトに次のプロパティを追加します。

#### AT PoP リクエスト パラメータ

| 名前 | 説明 | 必須 |
| --- | --- | --- |
| `authenticationScheme` | MSAL が `Bearer` または `PoP` トークンを取得する必要があるかどうかを示します。 既定値は `Bearer` です。 | **必須** |
| `resourceRequestMethod` | 署名されたトークンを使用する要求の HTTP メソッドのすべて大文字の名前 (`GET`、 `POST`、 `PUT`など) | **必須** |
| `resourceRequestUri` | アクセス トークンが発行されている保護されたリソースの URL | **必須** |
| `shrNonce` | Base64URL が文字列としてエンコードされた、サーバーによって生成された署名付きタイムスタンプ。 この nonce は、PoP トークンの事前生成を可能にするために、クロック スキュー攻撃とタイムトラベル攻撃を軽減するために使用されます。 | *オプション* |

#### 使用例

この例では、認証スキームと署名付き HTTP 要求プロパティを設定して、所有証明トークンを要求します。

```javascript
import { PublicClientApplication, Configuration, AuthenticationScheme } from "@azure/msal-node";
import { NativeBrokerPlugin } from "@azure/msal-node-extensions";

const msalConfig: Configuration = {
    auth: {
        clientId: "your-client-id",
    },
    broker: {
        nativeBrokerPlugin: new NativeBrokerPlugin(),
    },
};

const pca = new PublicClientApplication(msalConfig);

const popTokenRequest = {
    scopes: ["User.Read"],
    authenticationScheme: AuthenticationScheme.POP,
    resourceRequestMethod: "POST",
    resourceRequestUri: "YOUR_RESOURCE_ENDPOINT",
    shrNonce: "NONCE_ACQUIRED_FROM_RESOURCE_SERVER",
};

pca.acquireTokenInteractive(popTokenRequest);
pca.acquireTokenSilent(popTokenRequest);
```

Note

アクセス トークンの所有証明は、ネイティブ ブローカー フロー経由でのみサポートされ、非ブローカー フローでは使用できません。

### Windows ブローカーを使用する場合の違い

ネイティブ ブローカーを使用してトークンを取得するときに、動作が異なる場合がいくつかあります。

- `forceRefresh`呼び出しの`acquireTokenSilent` パラメーターはサポートされていません。 このフラグの設定に関係なく、ブローカーからキャッシュされたトークンを受け取ることがあります。
- ブローカーがユーザーに対話を求める必要がある場合は、システム プロンプトが開きます。 これにより、ブラウザー ウィンドウで認証が行われないため、ユーザー エクスペリエンス (UX) が変更されます。
- アクセス トークンの所有証明 *は* ブローカーによってサポートされますが、ブローカー以外のフローではサポート *されていません* 。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/brokering-linux"} -->
## Linux ブローカーでの MSAL ノードの使用 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/brokering-linux
- Service: msal / msal-node
- Article date: 2026-06-05
- Summary: MSAL ノードで Linux ブローカーを使用して、シングル サインオンを有効にし、依存関係をインストールし、セキュリティで保護されたブローカー トークンの取得を構成する方法について説明します。

Microsoft Authentication Library (MSAL) ノードは、linux ブローカー用の Microsoft シングル サインオンを使用して、サポートされている Linux ディストリビューションでシングル サインオン (SSO) とセキュリティで保護されたトークン取得を提供できます。 ブローカーは認証ハンドシェイクとトークンのライフサイクルを管理し、ユーザーがシステムに認識されているアカウントとの統合を利用できるようにします。

この記事では、Linux ブローカーとは何か、サポートされているディストリビューション、および Node.js アプリでブローカー トークンの取得を有効にする方法について説明します。

すべてのプラットフォームでのブローカー サポートの概要については、 [ネイティブ トークン ブローカーでの MSAL ノードの使用に関するページを](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/brokering)参照してください。

### Linux ブローカーとは

Microsoft シングル サインオン for Linux は、Linux ディストリビューションとは別に出荷される認証ブローカーです。 パッケージ マネージャー (`sudo apt install microsoft-identity-broker` または `sudo dnf install microsoft-identity-broker`) でインストールします。 また、[ポータル サイトなどのMicrosoft](https://learn.microsoft.com/ja-jp/mem/intune-service/user-help/enroll-device-linux) アプリケーションの依存関係としてバンドルされています。

主な利点は次のとおりです。

- **シングルサインオン。** ユーザーがMicrosoft Entra IDで認証する方法を簡略化し、流出や誤用から更新トークンを保護します。
- **セキュリティの強化。** セキュリティの強化は、アプリ コードの変更を必要とせずに、ブローカーの更新プログラムを通じて提供されます。
- **トークン保護。** ブローカーは、更新トークンがデバイスにバインドされていることを確認します。
- **システム統合。** アプリケーションは組み込みのアカウント ピッカーに接続され、ユーザーは既存のアカウントをすばやく選択できます。

### サポートされているディストリビューション

- Ubuntu 22.04 / 24.04 (x64)
- Red Hat Enterprise Linux (RHEL) 8 / 9 / 10 (x64)

### Prerequisites

- Node.js 18 以降
- 依存関係として `@azure/msal-node-extensions` をインストールする
- `microsoft-identity-broker` デバイスにインストールする必要があります
- アプリの登録にブローカー リダイレクト URI を登録します (以下の リダイレクト URI を 参照してください)
- 必要なシステム依存関係をインストールします (以下の 「システムの依存関係」 を参照)

### リダイレクト URI

Linux ブローカー フローの場合は、Azure ポータルの**モバイル およびデスクトップ アプリケーション** プラットフォームに次のリダイレクト URI を登録します。

```text
https://login.microsoftonline.com/common/oauth2/nativeclient
```

### システムの依存関係

## [Ubuntu](#tab/ubuntu)
#### Ubuntu 22.04/24.04

```bash
sudo apt install libsecret-1-0 libdbus-1-3
```

- **libsecret** — システム キーリング (GNOME Keyring または KDE ウォレット) を介して認証トークンを安全に格納および取得します。
- **dbus** — 認証ブローカーとのプロセス間通信。 D-Bus セッション バスが実行されている必要があります (デスクトップ環境では標準。ヘッドレス サーバーには `dbus-run-session` またはそれと同等のものが必要な場合があります)。

```bash
sudo apt install libwebkit2gtk-4.1-0 libgtk-3-0
```

- **WebKitGTK** — 対話型サインイン UI 用の埋め込みブラウザーを提供します。
- **GTK** — WebKitGTK に必要な基になる UI ツールキット。

## [RHEL](#tab/rhel)
#### RHEL 8

```bash
sudo dnf install libsecret dbus-libs openssl3-libs
```

- **libsecret** — システム キーリング (GNOME Keyring または KDE ウォレット) を介して認証トークンを安全に格納および取得します。
- **dbus-libs** — 認証ブローカーとのプロセス間通信。 D-Bus セッション バスが実行されている必要があります (デスクトップ環境では標準。ヘッドレス サーバーには `dbus-run-session` またはそれと同等のものが必要な場合があります)。
- **openssl3-libs** — ネイティブ バイナリは OpenSSL 3 (`libcrypto.so.3`) に対してリンクされています。 RHEL 8 には既定で OpenSSL 1.1.1 が付属しているため、このパッケージを明示的にインストールする必要があります。 多くの RHEL 8 システムには、他のソフトウェアの依存関係として既に存在しています。

```bash
sudo dnf install webkit2gtk3 gtk3
```

#### RHEL 9

```bash
sudo dnf install libsecret dbus-libs
```

追加の OpenSSL パッケージは必要ありません。OpenSSL 3 がシステムの既定値です。

```bash
sudo dnf install webkit2gtk3 gtk3
```

#### RHEL 10

```bash
sudo dnf install libsecret dbus-libs
```

追加の OpenSSL パッケージは必要ありません。OpenSSL 3 がシステムの既定値です。

```bash
sudo dnf install webkitgtk6.0 gtk4
```

---

### 機能の有効化

Linux ブローカーを有効にすると、Windowsおよび macOS と同じ構成が使用されます。 ブローカー構成で `NativeBrokerPlugin` インスタンスを渡します。

```javascript
import { PublicClientApplication, Configuration } from "@azure/msal-node";
import { NativeBrokerPlugin } from "@azure/msal-node-extensions";

const msalConfig: Configuration = {
    auth: {
        clientId: "your-client-id",
    },
    broker: {
        nativeBrokerPlugin: new NativeBrokerPlugin(),
    },
};

const pca = new PublicClientApplication(msalConfig);
```

Note

`msal-node` は、ブローカーが使用できない場合、ブラウザー ベースのフローにフォールバックしません。 予期しないエラーを回避するために、サポートされている Linux デバイスでのみブローカー認証を有効にします。

### トークンの取得

#### 対話型トークンの取得

`acquireTokenInteractive`を使用して、Linux ブローカーを介してトークンを要求します。

```javascript
const tokenRequest = {
    scopes: ["User.Read"],
};

const result = await pca.acquireTokenInteractive(tokenRequest);
console.log("Access token:", result.accessToken);
```

#### サイレント トークンの取得

最初の対話型サインインの後、後続のトークン要求をサイレントモードで行うことができます。

```javascript
const accounts = await pca.getAllAccounts();

if (accounts.length > 0) {
    const silentRequest = {
        scopes: ["User.Read"],
        account: accounts[0],
    };

    const result = await pca.acquireTokenSilent(silentRequest);
    console.log("Access token (silent):", result.accessToken);
}
```

### トークンのキャッシュ

認証ブローカーは、更新とアクセス トークンのキャッシュを処理します。 ブローカーを介して取得されたトークンは、ブローカー自体によって管理され、デバイスバインドされます。 ブローカーを使用するときにカスタム キャッシュを設定する必要はありません。

### Linux ブローカーを使用する場合の違い

- ブローカーが対話を求める必要がある場合は、ネイティブ サインイン ダイアログ (WebKitGTK ベース) が表示されます。 これにより、ブラウザー ベースの認証と比較してユーザー エクスペリエンス (UX) が変更されます。
- `forceRefresh`の`acquireTokenSilent` パラメーターはサポートされていません。 このフラグに関係なく、ブローカーからキャッシュされたトークンを受け取ることがあります。
- ブローカー通信を機能させるには、D-Bus セッション バスが実行されている必要があります。

### Limitations

- Azure AD B2C および Active Directory フェデレーション サービス (AD FS) (AD FS) 機関は、Linux ブローカーを介してサポートされていません。
- サード パーティの ID プロバイダー (IDP) はサポートされていません。
- `microsoft-identity-broker` は、ブローカーが機能するためにデバイスにインストールされている必要があります。
- `msal-node` は、ブローカーが使用できない場合はブラウザーにフォールバックしません。 ブローカーをサポートする環境でのみブローカーを有効にします。
- アクセス トークン所有証明 (PoP) は現在、Linux ブローカーではサポートされていません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/brokering-macos"} -->
## macOS ブローカーでの MSAL ノードの使用 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/brokering-macos
- Service: msal / msal-node
- Article date: 2026-06-05
- Summary: macOS ブローカーで MSAL Node を使用して、デバイス バインド トークンの取得、SSO の有効化、macOS アプリのブローカー認証の構成を行う方法について説明します。

Microsoft Authentication Library (MSAL) ノードは、macOS 認証ブローカーを使用して、オペレーティング システムに知られているアカウントを使用してシングル サインオン (SSO) とセキュリティで保護されたトークンの取得を提供できます。 この記事では、macOS ブローカーと、MSAL ノードでブローカー認証を有効にして使用する方法について説明します。

すべてのプラットフォームでのブローカー サポートの概要については、 [ネイティブ トークン ブローカーでの MSAL ノードの使用に関するページを](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/brokering)参照してください。

### macOS ブローカーとは

macOS では、認証ブローカーは、ポータル サイト [アプリに](https://learn.microsoft.com/ja-jp/entra/identity-platform/apple-sso-plugin)付属する **Apple デバイス用の Microsoft Enterprise SSO プラグイン**によって提供されます。 ブローカーは、接続されたアカウントの認証ハンドシェイクとトークンのライフサイクルを管理します。 主な利点は次のとおりです。

- **セキュリティの強化。** セキュリティの強化は、アプリ コードの変更を必要とせずに、ブローカーの更新プログラムを通じて提供されます。 更新トークンはデバイスにバインドされ、流出から保護されます。
- **システム統合。** ユーザーは、ポータル サイトから既存のサインインアカウントを再利用できるため、資格情報の再入力が減ります。
- **トークン保護。** ブローカーは、更新トークンがデバイス コンテキストにバインドされていることを確認します。

### サポートされているプラットフォームとアーキテクチャ

| コンポーネント | サポートされている |
| --- | --- |
| **Architecture** | ARM64 (Apple Silicon) と x64 (Intel) |
| **macOS バージョン** | macOS 10.15 (Catalina) 以降 |

Tip

最新のセキュリティ機能とブローカー機能との互換性を確保するために、最新の macOS バージョンに更新することをお勧めします。

### Prerequisites

- Node.js 18 以降
- 依存関係として `@azure/msal-node-extensions` をインストールする
- デバイスは[ポータル サイト](https://learn.microsoft.com/ja-jp/intune/intune-service/user-help/enroll-your-device-in-intune-macos-cp)経由で登録する必要があります。 登録後、他のMicrosoft アプリが SSO 拡張機能を使用してサインインできることを確認します (たとえば、ポータル サイト経由でWordにサインインできます)。
- アプリの登録にブローカー リダイレクト URI を登録します。 サポートされている URI 値については、「 リダイレクト URI」を参照してください。

### リダイレクト URI

macOS ブローカー フローの場合は、Azure ポータルの**モバイル およびデスクトップ アプリケーション** プラットフォームの下にプラットフォーム固有のリダイレクト URI を登録する必要があります。

**署名されていないアプリケーション (スクリプト、CLI ツール) の場合:**

スクリプトや CLI ツールなどの署名されていないアプリケーションには、次のリダイレクト URI を使用します。

```text
msauth.com.msauth.unsignedapp://auth
```

**署名済み/バンドルされたアプリケーションの場合:**

署名済みまたはバンドルされたアプリケーションには、次のリダイレクト URI 形式を使用します。

```text
msauth.<your-bundle-id>://auth
```

`<your-bundle-id>`をアプリケーションの Apple バンドル識別子 (例: `msauth.com.example.myapp://auth`) に置き換えます。

Important

ブローカー リダイレクト URI は、ブローカー フロー **にのみ** 使用する必要があります。 アプリケーションでブラウザー ベースの認証フローも使用している場合は、個別のリダイレクト URI を使用します。 ブラウザー ベースのフローにブローカー リダイレクト URI を指定すると、エラーが発生します。

### 機能の有効化

macOS ブローカーを有効にするには、Windowsと同じ構成が必要です。 ブローカー構成で `NativeBrokerPlugin` インスタンスを渡します。

```javascript
import { PublicClientApplication, Configuration } from "@azure/msal-node";
import { NativeBrokerPlugin } from "@azure/msal-node-extensions";

const msalConfig: Configuration = {
    auth: {
        clientId: "your-client-id",
    },
    broker: {
        nativeBrokerPlugin: new NativeBrokerPlugin(),
    },
};

const pca = new PublicClientApplication(msalConfig);
```

Note

`msal-node` は、ブローカーが使用できない場合、ブラウザー ベースのフローにフォールバックしません。 予期しないエラーを回避するために、ブローカーをサポートする環境でのみブローカー認証を有効にします。

### トークンの取得

#### 対話型トークンの取得

`acquireTokenInteractive`を使用して、macOS ブローカーを介してトークンを要求します。

```javascript
const tokenRequest = {
    scopes: ["User.Read"],
};

const result = await pca.acquireTokenInteractive(tokenRequest);
console.log("Access token:", result.accessToken);
```

#### サイレント トークンの取得

最初の対話型サインインの後、後続のトークン要求をサイレントモードで行うことができます。

```javascript
const accounts = await pca.getAllAccounts();

if (accounts.length > 0) {
    const silentRequest = {
        scopes: ["User.Read"],
        account: accounts[0],
    };

    const result = await pca.acquireTokenSilent(silentRequest);
    console.log("Access token (silent):", result.accessToken);
}
```

### トークンのキャッシュ

認証ブローカーは、更新とアクセス トークンのキャッシュを処理します。 ブローカーを介して取得されたトークンは、ブローカー自体によって管理され、デバイスバインドされます。 ブローカーを使用するときにカスタム キャッシュを設定する必要はありません。

### macOS ブローカーを使用する場合の違い

- ブローカーが対話を求める必要がある場合は、ネイティブ macOS 認証ダイアログが表示されます。 これにより、ブラウザー ベースの認証と比較してユーザー エクスペリエンス (UX) が変更されます。
- `forceRefresh`の`acquireTokenSilent` パラメーターはサポートされていません。 このフラグに関係なく、ブローカーからキャッシュされたトークンを受け取ることがあります。
- アクセス トークンの所有証明 (PoP) は、ブローカーを通じてサポートされます。

### Limitations

- Azure AD B2C および Active Directory フェデレーション サービス (AD FS) (AD FS) 機関は、macOS ブローカーを介してサポートされていません。
- サード パーティの ID プロバイダー (IDP) はサポートされていません。
- ポータル サイトをインストールし、ブローカーが機能するためにはデバイスを登録する必要があります。
- `msal-node` は、ブローカーが使用できない場合はブラウザーにフォールバックしません。 ブローカーをサポートする環境でのみブローカーを有効にします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/caching"} -->
## MSAL ノードでのトークン キャッシュ - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/caching
- Service: msal / msal-node
- Article date: 2025-05-21
- Summary: MSAL ノードでトークンを効果的にキャッシュし、クライアント シークレットを安全に使用する方法について説明します。

MSAL ノードは、トークンを取得すると、後で使用するためにメモリにキャッシュします。 MSAL ノードは、トークンの有効期間と更新を管理します。 `acquireTokenSilent()`などの API は、特定のアカウントのキャッシュからアクセス トークンを取得します。

MSAL では、セキュリティ上の理由から更新トークンは公開されません。 更新トークンを取得する方法については、 [FAQ](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/faq#how-do-i-get-the-refresh-token) を参照してください。

### クライアント シークレットを安全に使用する

クライアント シークレットをハードコーディングしないでください。 dotenv npm パッケージを使用すると、シークレットを *.gitignore* に含める必要がある *.env* ファイル (プロジェクトのルート ディレクトリにあります) にシークレットを格納し、シークレットが誤ってアップロードされるのを防ぐことができます。

```javascript
const msal = require('@azure/msal-node');
require('dotenv').config(); // process.env now has the values defined in a .env file

// Create msal application object
const cca = new msal.ConfidentialClientApplication({
    auth: {
        clientId: "Enter_the_Application_Id_Here", // e.g. "00001111-aaaa-2222-bbbb-3333cccc4444" (guid)
        authority: "https://login.microsoftonline.com/Enter_the_Tenant_Info_Here", // e.g. "common" or your tenantId (guid)
        clientSecret: process.env.clientSecret // obtained during app registration
    }
});

/**
* acquireToken* APIs return an account object containing the "homeAccountId"
* you should keep a record of this in your app and use it later on when calling acquireTokenSilent
*/
const someUserHomeAccountId = "Enter_User_Home_Account_Id";

const msalTokenCache = cca.getTokenCache();
const account = await msalTokenCache.getAccountByHomeId(someUserHomeAccountId);

const silentTokenRequest = {
    account: account,
    scopes: ["User.Read"],
};

cca.acquireTokenSilent(silentTokenRequest).then((response) => {
    // do something with response
}).catch((error) => {
    // catch and handle errors
});
```

運用環境では、ほとんどの場合、トークン キャッシュをシリアル化して保持する必要があります。 アプリケーションの種類に応じて、次のことができます。

- デスクトップ アプリ、コンソール アプリ (パブリック クライアント アプリ (PCA)):
    - [MSAL ノード拡張機能](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/extensions)を使用します。これは、Windows、Linux、Mac OS 上の保存時の永続化と暗号化ソリューションを提供します
- Web アプリ、Web API、デーモン アプリ (機密クライアント アプリ (CCA)):
    - MSAL のインメモリ トークン キャッシュは、運用環境ではスケーリングされません。 分散トークン キャッシュ パターンを使用して、選択したストレージ環境 (Redis、MongoDB、SQL データベースなど) にキャッシュを永続化 -keep、Redis のようなメモリ キャッシュを永続性の第 1 レイヤーとして、SQL データベースを 2 つ目の安定した永続化レイヤーとして同時に使用できることを念頭に置きます。

### メモリ内キャッシュ

MSAL はメモリ内キャッシュを維持します。 メモリ内キャッシュは、アプリケーション キャッシュの状態を代表します。 メモリ内キャッシュの有効期間は、MSAL アプリケーション オブジェクトと同じです。 MSAL を使用するプロセスが再起動すると、プロセスのライフサイクルが完了するとキャッシュは消去されます。 メモリ内キャッシュが空で、キャッシュを復元する永続的なキャッシュがない場合、ユーザーは再認証する必要があります。 この場合、ユーザーがまだ Microsoft Entra ID とのアクティブなセッションを持っている場合は、プロンプトなしで再認証される可能性があります。ただし、これによりユーザー エクスペリエンスが低下します。 サービス間のシナリオ (つまり、クライアント資格情報フロー、代理フロー) も、Microsoft Entra IDからトークンを取得するには HTTP 要求が必要であり、キャッシュからトークンを取得するよりもはるかに低速であるため、問題が発生します。

メモリ内キャッシュはサーバー側アプリケーションではスケーラブルではなく、キャッシュに数 100 個のトークンを保持した後にパフォーマンスが低下することに注意してください。 Web アプリと Web API のシナリオでは、これは約 100 人のユーザーにサービスを提供します。 他のアプリを呼び出すためにクライアント資格情報付与を使用するデーモン アプリのシナリオでは、これは数 100 のテナントを意味します。 詳細については、以下の パフォーマンス を参照してください。

>
>  ⚠️ セキュリティと望ましいキャッシュの寿命の両方のために、すべての運用アプリケーションの**暗号化**を使用してキャッシュを**保持**することをお勧めします。 キャッシュを保持しないことを選択した場合でも、 [TokenCache](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/tokencache) インターフェイスを使用してキャッシュされたエンティティにアクセスできます。

### 永続的キャッシュ

MSAL ノードは、メモリ内キャッシュにアクセスするとイベントを発生させ、アプリはキャッシュを保持するかどうかを選択できます ( [TokenCacheContext](https://azuread.github.io/microsoft-authentication-library-for-js/ref/classes/_azure_msal_node.TokenCacheContext.html) を参照) (ファイル、SQL データベースなど)。 これは、次の 2 つのアクションを構成します。

1. キャッシュにアクセスする前に、永続ストレージから MSAL のメモリ上にキャッシュを読み込む
2. メモリ内キャッシュが前回のアクセス以降に変更された場合は、キャッシュを永続化に戻します

キャッシュを永続化するために、MSAL は [構成](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/configuration)でカスタム キャッシュ プラグインを受け入れます。 このプラグインは [、ICachePlugin](https://azuread.github.io/microsoft-authentication-library-for-js/ref/interfaces/_azure_msal_node.ICachePlugin.html) インターフェイスを実装する必要があります。

```typescript
interface ICachePlugin {
    beforeCacheAccess: (tokenCacheContext: TokenCacheContext) => Promise<void>;
    afterCacheAccess: (tokenCacheContext: TokenCacheContext) => Promise<void>;
}
```

`ICachePlugin` インターフェイスの基本的な実装は次のようになります (サーバー側アプリを構築する場合は、パフォーマンスとセキュリティも参照してください)。

```typescript
class MyCachePlugin implements ICachePlugin {
    private client: ICacheClient;

    constructor(client: ICacheClient) {
        this.client = client; // client object to access the persistent cache
    }

    public async beforeCacheAccess(cacheContext: TokenCacheContext): Promise<void> {
        const cacheData = await this.client.get(); // get the cache from persistence
        cacheContext.tokenCache.deserialize(cacheData); // deserialize it to in-memory cache
    }

    public async afterCacheAccess(cacheContext: TokenCacheContext): Promise<void> {
        if (cacheContext.cacheHasChanged) {
            await this.client.set(cacheContext.tokenCache.serialize()); // deserialize in-memory cache to persistence
        }
    }
}
```

- パブリック クライアント アプリを開発している場合、 [MSAL Node Extensions](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/extensions) はこれを自動的に処理します。
- 機密クライアント アプリを開発している場合は、サーバーごとの単一のキャッシュ インスタンスは、多数の *サーバー* とアプリ インスタンスを持つクラウド環境には適していないため、別のサービスを介してキャッシュを保持する必要があります。

トークン キャッシュは、ディスクに保存するときに暗号化することを強くお勧めします。 パブリック クライアント アプリの場合、これは MSAL ノード拡張機能と共にすぐに使用できます。 ただし、機密クライアントの場合は、適切な暗号化ソリューションを考案する責任があります。

### パフォーマンスとセキュリティ

パブリック クライアント アプリでは、MSAL Node Extensions によってパフォーマンスとセキュリティが保証されます。

ユーザーを処理する機密クライアント アプリ (ユーザーをサインインして Web API を呼び出す Web アプリ、ダウンストリーム Web API を呼び出す Web API) では、特定のアプリケーションに対して多数のユーザーが同時にアクティブになる可能性があります。 ユーザーごとに 1 つのキャッシュ BLOB ( [CacheRecord](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-common/src/cache/entities/CacheRecord.ts) を参照) をシリアル化することをお勧めします。 これは、分散システム全体でキャッシュをスケーリングするのに役立ちます。 キャッシュをパーティション分割するためのキー (*つまり*、**パーティション キー**) を使用します。次に例を示します。

- Web アプリの場合: `<userObjectId>.<tenantId>` (つまり、 `homeAccountId`)
- クライアント資格情報付与を使用するマルチテナント デーモン アプリの場合: `<clientId>.<tenantId>`
- OBO を使用して他の Web API を呼び出す Web API の場合: 受信したアクセス トークンのハッシュ (つまり `oboAssertion`) - その後 OBO トークンと交換されることになるトークン

>
>  ⚠️ 使用状況を監視し [、パフォーマンス](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/performance) の低下を回避する方法の詳細については、パフォーマンスを確認してください。

#### Web アプリ

Web アプリはユーザー向けであり、多くの場合、各ユーザーを追跡するためにセッションに依存するため、キャッシュに適したパーティション キーは多くの場合、セッション データ内に格納され、キャッシュ参照を実行する前に取得する必要があります。 これを支援するために、MSAL Node は [、ICachePlugin](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/distributedcacheplugin) を実装する [DistributedCachePlugin クラスを](https://azuread.github.io/microsoft-authentication-library-for-js/ref/interfaces/_azure_msal_node.ICachePlugin.html)提供します。 `DistributedCachePlugin`のインスタンスには、次のものが必要です。

- 永続化サーバー (Redis、MySQL など) に操作と操作を実装する`get` (`set`)。
- 特定の**セッション ID** に関してキャッシュに対する読み取りと書き込みを行う[パーティション マネージャー](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/ipartitionmanager) (**IPartitionManager**)。

サンプル実装については、 [DistributedCachePlugin を使用した Web アプリ](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/auth-code-distributed-cache) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/caching-in-extensions"} -->
## ノードのMicrosoft認証拡張機能でのキャッシュ - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/caching-in-extensions
- Service: msal / msal-node
- Article date: 2023-10-04
- Summary: Node のMicrosoft認証拡張機能を使用すると、アプリケーション開発者はクロスプラットフォーム トークン キャッシュのシリアル化と永続化を実行できます。 ノード用 Microsoft Authentication Library (MSAL ノード) に対する追加のサポートが提供されます。

Node のMicrosoft認証拡張機能を使用すると、開発者はクロスプラットフォーム トークン キャッシュのシリアル化とディスクへの永続化を実行できます。 ノードのMicrosoft Authentication Library (MSAL) を追加でサポートします。

MSAL ノードでは、既定でメモリ内キャッシュがサポートされ、キャッシュのシリアル化を実行するための ICachePlugin インターフェイスが提供されますが、トークン キャッシュをディスクに格納する既定の方法は提供されません。 ノードのMicrosoft認証拡張機能は、異なるプラットフォーム間でキャッシュをディスクに保持するための既定の実装です。

Node のMicrosoft認証拡張機能では、次のプラットフォームがサポートされています。

- Windows - データ保護 API (DPAPI) が保護に使用されます。
- Mac - Mac キーチェーンが使用されます。
- Linux - LibSecret は、"Secret Service" への格納に使用されます。

### Installation

`msal-node-extensions` パッケージは、Node パッケージ マネージャー (NPM) で使用できます。

```bash
npm i @azure/msal-node-extensions --save
```

### トークン キャッシュを構成する

ノードの認証拡張機能Microsoft使用してトークン キャッシュを構成するコードの例を次に示します。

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

次の表に、永続化構成のすべての引数について説明します。

| フィールド名 | 説明 | 次の場合は必須 |
| --- | --- | --- |
| cachePath | ライブラリが読み取りと書き込みの同期に使用するロック ファイルへのパス | Windows、Mac、Linux |
| dataProtectionScope | 現在のユーザーまたはローカル コンピューター Windowsデータ保護のスコープを指定します。 | Windows |
| serviceName | Mac または Linux で使用するサービス名を指定します | Mac と Linux |
| accountName | Mac または Linux で使用するアカウント名を指定します | Mac と Linux |
| usePlaintextFileOnLinux | LibSecret が失敗した場合に linux で既定でプレーン テキストに設定されるフラグ。 既定値は `false` に設定されます | Linux |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/certificate-credentials"} -->
## MSAL ノードでの証明書資格情報の使用 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/certificate-credentials
- Service: msal / msal-node
- Article date: 2026-03-15
- Summary: MSAL ノードで証明書資格情報を使用する方法について説明します。 証明書を作成、登録、初期化し、安全に使用します。

MSAL Node (Web アプリ、デーモン アプリなど) を使用して、機密クライアント アプリケーションを構築できます。 機密 **クライアントには、クライアント資格情報** が必須です。

### Prerequisites

- [機密クライアント アプリケーションの初期化に関する](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/initialize-confidential-client-application)十分な理解。

MSAL Node (Web アプリ、デーモン アプリなど) を使用して、機密クライアント アプリケーションを構築できます。 機密 **クライアントには、クライアント資格情報** が必須です。 クライアント資格情報は次のようになります。

- `managed identity`: これは証明書なしのシナリオであり、Azure インフラストラクチャを介して信頼が確立されます。 シークレット/証明書の管理は必要ありません。 MSAL はまだこの機能を実装していませんが、代わりに Azure Identity SDK を使用できます。 [Azure リソースのマネージド ID に関するドキュメントを参照してください](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/)
- `clientSecret`: アプリの登録中に生成されたシークレット文字列、または既存のアプリケーションの登録後に更新されたシークレット文字列。 運用環境では、これはお勧めしません。
- `clientCertificate`: アプリの登録中に設定された証明書。 MSAL によって生成される [アサーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials) の署名に使用されるため、証明書には秘密キーが必要です。 `thumbprintSha256`は証明書の *X.509 SHA-256* 拇印であり、`privateKey`は PEM でエンコードされた秘密キーです。
- `clientAssertion`: MSAL に [アサーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials#using-a-client-assertion)を作成させる代わりに、アプリ開発者が制御します。 アサーションに追加の要求を追加する場合や、ローカル証明書ではなく署名に KeyVault を使用する場合に便利です。 アサーションの署名に使用する証明書は、アプリ登録時に引き続き設定する必要があります。

注: 1p アプリも `x5c`を送信する必要があります。 これは、*サブジェクト名/発行者認証シナリオ*で使用される [X.509](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/sni) 証明書チェーンです。

### シークレットと証明書を安全に使用する

シークレットはハードコーディングしないでください。 dotenv npm パッケージを使用すると、シークレットの誤アップロードを防ぐために、.gitignore に含める必要がある .env ファイル (プロジェクトのルート ディレクトリにある) にシークレットまたは証明書を格納できます。

証明書は、NodeJS の fs モジュールを介してファイルから読み取ることもできます。 ただし、プロジェクトのディレクトリに保存しないでください。 運用アプリでは、[Azure KeyVault](https://azure.microsoft.com/products/key-vault) またはその他のセキュリティで保護されたキー コンテナーから証明書をフェッチする必要があります。

詳細については、 [証明書とシークレットを](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-best-practices-for-app-registration#certificates-and-secrets) 参照してください。

MSAL サンプルを参照してください。 [auth-code-with-certs](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/auth-code-with-certs)

#### 証明書の登録

証明書がない場合は、PowerShell または [keyVault を](https://learn.microsoft.com/ja-jp/powershell/module/pki/new-selfsignedcertificate)[使用して](https://azure.microsoft.com/products/key-vault#layout-container-uida0cf)自己署名証明書Azure作成できます。

証明書を**Microsoft Entra ID**にアップロードする必要があります。

1. [Azure ポータル](https://portal.azure.com)に移動し、Microsoft Entra アプリの登録を選択します。
2. 左側の **[証明書とシークレット** ] ブレードを選択します。
3. [証明書の **アップロード** ] をクリックし、アップロードする証明書ファイル (例: *example.crt*) を選択します。
4. **追加**をクリックします。 証明書がアップロードされると、 *拇印 (SHA-256)*、 *開始日*、 *および有効期限* の値が表示されます。

詳細については、「[証明書をMicrosoft ID プラットフォームに登録する」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials#register-your-certificate-with-microsoft-identity-platform)参照してください。

#### 証明書を使用した MSAL ノードの初期化

```javascript
const msal = require('@azure/msal-node');
require('dotenv').config(); // process.env now has the values defined in a .env file

const config = {
    auth: {
        clientId: "YOUR_CLIENT_ID",
        authority: "https://login.microsoftonline.com/YOUR_TENANT_ID",
        clientCertificate: {
            thumbprintSha256: process.env.thumbprint,
            privateKey: process.env.privateKey,
        }
    }
};

// Create msal application object
const cca = new msal.ConfidentialClientApplication(config);
```

`thumbprintSha256`と`privateKey`の両方が文字列である必要があります。 `privateKey` は、さらに次の形式である必要があります (*PKCS#8*)。

```text
-----BEGIN ENCRYPTED PRIVATE KEY-----
MIIJQwIBADANBgkqhkiG9w0BAQEFAASCCS0wggkpAgEAAoICAQDkpKPrsfpIijS3
z2HCpDsa7dxOsKIrm7F1AtGBjyB0yVDjlh/FA7jT5sd2ypBh3FVsZGJudQsLRKfE
// ...
-----END ENCRYPTED PRIVATE KEY-----
```

Note

または、秘密キーは、 `-----BEGIN PRIVATE KEY-----` (暗号化されていない *PKCS#8*) または `-----BEGIN RSA PRIVATE KEY-----` (*PKCS#1*) で始まる場合があります。 これらの形式も許容されます。 互換性のあるキーを PKCS#8 キー型に変換するには、次のコマンドを使用できます。

```bash
openssl pkcs8 -topk8 -inform PEM -outform PEM -in example.key -out example.key
```

秘密キーをパススルーで暗号化した場合 (または秘密キーが既に暗号化されている場合*)、***MSAL ノード**に渡す前に暗号化を解除する必要があります。

**重要**: パスワードをソース コードにハードコーディングしないでください。 証明書の秘密キーと省略可能な descryption パスワードの両方を安全な場所 (例: Azure KeyVault) からフェッチし、Web API を使用して安全にデプロイする必要があります。

これは、Node の [暗号化モジュール](https://nodejs.org/docs/latest-v14.x/api/crypto.html)を使用して行うことができます。 キーを解析してエクスポートするには、 `createPrivateKey()` メソッドを使用します。

```javascript
const fs = require('fs');
const crypto = require('crypto');

const privateKeySource = fs.readFileSync('<path_to_key>/example.key')

const privateKeyObject = crypto.createPrivateKey({
    key: privateKeySource,
    passphrase: process.env.YOUR_PASSPHRASE,
    format: 'pem'
});

const privateKey = privateKeyObject.export({
    format: 'pem',
    type: 'pkcs8'
});
```

#### (省略可能)pfx から pem への変換

OpenSSL は、 *pfx* でエンコードされた証明書ファイルを *pem* に変換するために使用できます。

```bash
    openssl pkcs12 -in certificate.pfx -out certificate.pem
```

変換をプログラムで行う必要がある場合は、サード パーティのパッケージに依存する必要がある場合があります。Node.js にはネイティブメソッドが用意されていないためです。 たとえば、 [node-forge](https://www.npmjs.com/package/node-forge) のような一般的な TLS 実装を使用すると、次のことができます。

```javascript
const forge = require('node-forge');

/**
 * @param {string} pfx: certificate + private key combination in pfx format
 * @param {string} passphrase: passphrase used to encrypt pfx file
 * @returns {Object}
 */
function convertPFX(pfx, passphrase = null) {

    const asn = forge.asn1.fromDer(forge.util.decode64(pfx));
    const p12 = forge.pkcs12.pkcs12FromAsn1(asn, true, passphrase);

    // Retrieve key data
    const keyData = p12.getBags({ bagType: forge.pki.oids.pkcs8ShroudedKeyBag })[forge.pki.oids.pkcs8ShroudedKeyBag]
        .concat(p12.getBags({ bagType: forge.pki.oids.keyBag })[forge.pki.oids.keyBag]);

    // Retrieve certificate data
    const certBags = p12.getBags({ bagType: forge.pki.oids.certBag })[forge.pki.oids.certBag];
    const certificate = forge.pki.certificateToPem(certBags[0].cert)

    // Convert a Forge private key to an ASN.1 RSAPrivateKey
    const rsaPrivateKey = forge.pki.privateKeyToAsn1(keyData[0].key);

    // Wrap an RSAPrivateKey ASN.1 object in a PKCS#8 ASN.1 PrivateKeyInfo
    const privateKeyInfo = forge.pki.wrapRsaPrivateKey(rsaPrivateKey);

    // Convert a PKCS#8 ASN.1 PrivateKeyInfo to PEM
    const privateKey = forge.pki.privateKeyInfoToPem(privateKeyInfo);

    console.log("Converted certificate: \n", certificate);
    console.log("Converted key: \n", privateKey);

    return {
        certificate: certificate,
        key: privateKey
    };
}
```

#### (省略可能)HTTPS サーバーの作成

OAuth 2.0 プロトコルでは、可能な限り HTTPS 接続を使用することをお勧めします。 Azure App Serviceなどのほとんどのクラウド サービスでは、既定でプロキシ経由で HTTPS 接続が提供されます。 テスト目的で独自の HTTPS サーバーをセットアップする場合は、HTTPS サーバーの作成に関するガイダンス Node.js ドキュメントを参照してください。

ブラウザーのセキュリティ ポリシーをバイパスするには、OS の*資格情報マネージャー* / *キー チェーン***に自己署名**証明書を追加する必要もあります。 その後もブラウザーに警告が表示されることがあります (Chrome など)。

- Windowsユーザーの場合は、「[方法: MMC スナップインで証明書を表示する」](https://learn.microsoft.com/ja-jp/dotnet/framework/wcf/feature-details/how-to-view-certificates-with-the-mmc-snap-in)のガイドに従ってください。
- Linux および MacOS ユーザーの場合は、証明書のインストール方法に関するオペレーティング システムのドキュメントを参照してください。

Warning

上記のコマンドを実行するには、 **管理者** 特権が必要な場合があります。

#### 一般的な問題

場合によっては、`AADSTS700027: Client assertion contains an invalid signature` エラーなど、証明書を使用して認証しようとすると、Microsoft Entra IDからエラーが発生し、MSAL ノードの初期化に使用する証明書や秘密キーの形式が正しくないことを示す場合があります。 よくある理由は、MSAL Node に渡している証明書 / 秘密キーの文字列に、*キャリッジ リターン*（`\r`）や *改行*（`\n`）などの予期しない文字が含まれていることです:

```text
-----BEGIN CERTIFICATE-----\nMIIDDzCCAfegAwIBAgIJAMkyzQVK88NHMA0GCSqGSIb3DQEBBQUAMIGCMQswCQYDVQQGEwJTRTESMBAGA1UECBMJU3RvY2tob2xtMQ4wDAYDVQQHEwVLaXN0YTEQMA4G0fbkqbKulrchGbNgkankZtEVg4PGjobZq7B+njvcVa7SsWF/WLq5AUbw==\r\n-----END CERTIFICATE-----
```

または、証明書/キー ファイルに *バッグ属性が*含まれている場合があります。

```text
Bag Attributes
    localKeyID: 28 B5 8E 16 11 88 E9 00 58 D5 76 30 12 B9 59 B8 E4 CE 7C AA
subject=/C=UK/ST=Suffolk/L=Ipswich/O=Example plc/CN=alice
issuer=/C=UK/ST=Suffolk/L=Ipswich/O=Example plc/CN=Certificate Authority/emailAddress=ca@example.com\n
-----BEGIN CERTIFICATE-----
MIIDDzCCAfegAwIBAgIJAMkyzQVK88NHMA0GCSqGSIb3DQEBBQUAMIGCMQswCQYD
VQQGEwJTRTESMBAGA1UECBMJU3RvY2tob2xtMQ4wDAYDVQQHEwVLaXN0YTEQMA4G
0fbkqbKulrchGbNgkankZtEVg4PGjo+Y8MdMjtfSZB29hwYvfMX09jzJ68ZqmpYQ
njvcVtLbEZN5OGCkaslb/f2OxLbsUNgIbws538WnaaufDvKmQe2kUdWmpl9Wn9Bf
bZq7B+njvcVa7SsWF/WLq5AUbw==
-----END CERTIFICATE-----
```

このような場合は、MSAL ノード構成に渡す前に、文字列をクリーニングする必要があります。 次に例を示します。

```javascript
const msal = require('@azure/msal-node');
const fs = require('fs');

const privateKeySource = fs.readFileSync('<path_to_key>/certs/example.key');
const privateKey = Buffer.from(privateKeySource, 'base64').toString().replace(/\r/g, "").replace(/\n/g, "");

const config = {
    auth: {
        clientId: "YOUR_CLIENT_ID",
        authority: "https://login.microsoftonline.com/YOUR_TENANT_ID",
        clientCertificate: {
            thumbprintSha256: process.env.thumbprint,
            privateKey: privateKey,
        }
    }
};

// Create msal application object
const cca = new msal.ConfidentialClientApplication(config);
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/configuration"} -->
## MSAL ノードの構成 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/configuration
- Service: msal / msal-node
- Article date: 2026-03-06
- Summary: MSAL ノードを構成する方法について説明します。

MSAL ライブラリには、認証フローの動作をカスタマイズするために使用できる一連の構成オプションがあります。 これらのオプションは、 [PublicClientApplication](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/publicclientapplication) オブジェクトのコンストラクターで、または [要求 API](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/acquire-token-requests) の一部として設定できます。 ここでは、 [PublicClientApplication](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/publicclientapplication) コンストラクターに渡すことができる構成オブジェクトについて説明します。

### Prerequisites

- [アプリ オブジェクトを初期化](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/initialize-public-client-application)する方法をよく理解してください。

### 使用方法

構成オブジェクトは、 `PublicClientApplication` コンストラクターに渡すことができます。 必要な構成パラメーターは、アプリケーションの `client_id` のみです。 それ以外はすべて省略可能ですが、認証フロー、テナント、アプリケーション モデルによっては必要になる場合があります。

サポートされているすべてのパラメーターを持つ [Configuration](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/configuration) オブジェクトを次に示します。

```javascript

// Call back APIs which automatically write and read into a .json file - example implementation
const beforeCacheAccess = async (cacheContext) => {
    cacheContext.tokenCache.deserialize(await fs.readFile(cachePath, "utf-8"));
};

const afterCacheAccess = async (cacheContext) => {
    if(cacheContext.cacheHasChanged){
        await fs.writeFile(cachePath, cacheContext.tokenCache.serialize());
    }
};

// Cache Plugin
const cachePlugin = {
    beforeCacheAccess,
    afterCacheAccess
};;

const msalConfig = {
    auth: {
        clientId: "enter_client_id_here",
        authority: "https://login.microsoftonline.com/common",
        knownAuthorities: [],
        cloudDiscoveryMetadata: "",
        azureCloudOptions: {
            azureCloudInstance: "enter_AzureCloudInstance_here" // AzureCloudInstance enum is exported as a "type",
            tenant: "enter_tenant_info" // defaults to "common"
        }
    },
    cache: {
        cachePlugin // your implementation of cache plugin
    },
    system: {
        loggerOptions: {
            loggerCallback(loglevel, message, containsPii) {
                console.log(message);
            },
            piiLoggingEnabled: false,
            logLevel: msal.LogLevel.Verbose,
        },
    }
}

const msalInstance = new PublicClientApplication(msalConfig);
```

### オプション

#### 認証構成オプション

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `clientId` | アプリケーションのアプリ ID。 アプリの登録のMicrosoft Entra 管理センターアプリの登録で確認できます。 | UUID/GUID | ありません。 MSAL でアクションを実行するには、このパラメーターが必要です。 |
| `authority` | 認証と承認に使用するテナントの URI。 通常、次の形式をとります。 `https://{uri}/{tenantid}` | テナントを含む URI 形式の文字列 - `https://{uri}/{tenantid}` | `https://login.microsoftonline.com/common` |
| `knownAuthorities` | 有効であることがわかっている URI の配列。 B2C シナリオで使用されます。 | URI 形式の文字列の配列 | 空の配列 `[]` |
| `cloudDiscoveryMetadata` | クラウド検出応答を含む文字列。 Microsoft Entraシナリオで使用されます。 詳細については、「 [パフォーマンス」](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/performance) を参照してください。 | 文字列 | 空の文字列 `""` |
| `authorityMetadata` | .well-known/openid-configuration エンドポイント応答を含む文字列。 詳細については、「 [パフォーマンス」](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/performance) を参照してください。 | 文字列 | 空の文字列 `""` |
| `clientCapabilities` | `xms_cc`要求の一部としてすべてのネットワーク要求に追加する機能の配列 | 文字列の配列 | [] |
| `azureCloudOptions` | 開発者が既定で特定のクラウド機関に対して定義されている Azure クラウド オプションのセット。サポートされている特定のクラウドについては、[AzureCloudInstance](https://azuread.github.io/microsoft-authentication-library-for-js/ref/types/_azure_msal_node.AzureCloudInstance.html) を参照してください | [AzureCloudOptions](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/#azurecloudoptions) | `AzureCloudInstance.None` |

#### キャッシュ構成オプション

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `cachePlugin` | キャッシュ永続化の読み取りと書き込みのコールバックを含むキャッシュ プラグイン (キャッシュも[参照)](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/caching) | [ICachePlugin](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_node.html#icacheplugin) | null 値 |

#### Broker の構成オプション

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `nativeBrokerPlugin` | ネイティブ トークン ブローカーを介してトークンを取得するためのブローカー プラグイン (「 [ブローカー](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/brokering)」も参照) | INativeBrokerPlugin | null 値 |

#### システム構成オプション

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `loggerOptions` | ロガーの構成オブジェクト。 | 以下を参照 してください。 | 以下を参照 してください。 |
| `NetworkClient` | カスタム HTTP 実装 | INetworkModule | [HttpClient.ts](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/src/network/HttpClient.ts) |
| `protocolMode` | 使用するプロトコル モードを表す列挙型。 `"AAD"`場合は、Microsoft Entra v2 エンドポイントで機能します。`"OIDC"`場合は、OIDC 準拠のエンドポイントで機能します。 | 文字列 | `"AAD"` |
| `disableInternalRetries` | true の場合、MSAL は失敗したネットワーク要求を再試行しません | boolean | `false` |

Note

MSAL Node v5 では、 `proxyUrl` パラメーターと `customAgentOptions` パラメーターが削除されました。 アプリケーションでプロキシのサポートが必要な場合は、 [INetworkModule](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/inetworkmodule) を使用してカスタム HTTP クライアントを実装します。 例については、 [カスタム INetworkModule サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/custom-INetworkModule-and-network-tracing) を参照してください。 `protocolMode` パラメーターも認証構成からシステム構成に移動されました。

##### Logger 構成オプション

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `loggerCallback` | MSAL ステートメントのログ記録を処理するコールバック関数。 | 関数- `loggerCallback: (level: LogLevel, message: string, containsPii: boolean): void` | 上記を参照してください。 |
| `piiLoggingEnabled` | true の場合、個人を特定できる情報 (PII) がログに含まれます。 | boolean | `false` |

#### テレメトリ構成オプション

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `application` | MSAL.js を使用するアプリケーションのテレメトリ オプション | 以下を参照 してください | 以下を参照 してください |

##### アプリケーション テレメトリ

| オプション | 説明 | Format | デフォルト値 |
| --- | --- | --- | --- |
| `appName` | アプリケーションの一意の文字列名 | 文字列 | 空の文字列 "" |
| `appVersion` | MSAL を使用したアプリケーションのバージョン | 文字列 | 空の文字列 "" |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/extensions"} -->
## Microsoft の Node.js 向け認証拡張機能 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/extensions
- Service: msal / msal-node
- Article date: 2025-05-21
- Summary: ノードのMicrosoft認証拡張機能を使用して、クロスプラットフォーム トークン キャッシュのシリアル化と永続化を実行する方法について説明します。

Node 用のMicrosoft認証拡張機能は、クライアント アプリケーションがクロスプラットフォーム トークン キャッシュのシリアル化と永続化を実行するためのセキュリティで保護されたメカニズムを提供します。

MSAL ノードでは、開発者はトークン キャッシュを保持するための独自のロジックを実装する必要があります。 MSAL Node 拡張機能は、パブリック クライアント アプリケーション (デスクトップ クライアント、CLI アプリケーションなど) に対して、Windows、Mac、Linux 全体で、堅牢でセキュリティで保護された構成可能なトークン キャッシュの永続性の実装を提供することを目的としています。 複数のプロセスが同時にトークン キャッシュにアクセスするだけでなく、暗号化するためのメカニズムも提供します。

サポートされているプラットフォームは、Windows、Mac、Linux です。

- Windows - DPAPI は暗号化に使用されます。
- MAC - MAC KeyChain は npm keytar を介して使用されます。
- Linux - LibSecret は、npm keytar を介して "Secret Service" に格納するために使用されます。

### Code

#### 永続化レイヤーの作成

永続化レイヤーを作成するための API は、対象とするプラットフォームによって異なります。

または、`createPersistence` の  API を汎用ラッパーとして使用し、プラットフォーム/OS に基づいて適切な永続化方法を選択することもできます。

```javascript
const { PublicClientApplication } = require("@azure/msal-node");
const {
  DataProtectionScope,
  PersistenceCreator,
  PersistenceCachePlugin,
} = require("@azure/msal-node-extensions");

const persistence = await PersistenceCreator.createPersistence({
                cachePath: "path/to/cache/file.json",
                dataProtectionScope: DataProtectionScope.CurrentUser,
                serviceName: "test-msal-electron-service",
                accountName: "test-msal-electron-account",
                usePlaintextFileOnLinux: false,
          });
// Use the persistence object to initialize an MSAL PublicClientApplication with cachePlugin
const pca = new PublicClientApplication({
                auth: {
                        clientId: "CLIENT_ID_HERE",
                    },
                cache: {
                        cachePlugin: new PersistenceCachePlugin(persistence);
                    },
                });
```

または、以下のプラットフォーム固有のオプションを使用できます。

## [Windows](#tab/windows)
```javascript

const { FilePersistenceWithDataProtection, DataProtectionScope } = require("@azure/msal-node-extensions");
const { PublicClientApplication } = require("@azure/msal-node");

const cachePath = "path/to/cache/file.json";
const dataProtectionScope = DataProtectionScope.CurrentUser;
const optionalEntropy = ""; //specifies password or other additional entropy used to encrypt the data.
const windowsPersistence = await FilePersistenceWithDataProtection.create(cachePath, dataProtectionScope, optionalEntropy);
// Use the persistence object to initialize an MSAL PublicClientApplication with cachePlugin
const pca = new PublicClientApplication({
                auth: {
                        clientId: "CLIENT_ID_HERE",
                    },
                cache: {
                        cachePlugin: new PersistenceCachePlugin(windowsPersistence);
                    },
                });

```

- `cachePath` は、暗号化されたキャッシュ ファイルが格納されるファイル システム内のパスです。
- `dataProtectionScope` は、現在のユーザーまたはローカル コンピューターのデータ保護のスコープを指定します。 データを保護または保護解除するためのキーは必要ありません。 スコープを CurrentUser に設定すると、資格情報で実行されているアプリケーションのみがデータの保護を解除できます。ただし、これは、資格情報で実行されているアプリケーションが保護されたデータにアクセスできることを意味します。 スコープを LocalMachine に設定すると、コンピューター上のすべての完全信頼アプリケーションで、データの保護解除、アクセス、変更を行うことができます。
- `optionalEntropy` は、データの暗号化に使用されるパスワードまたはその他の追加エントロピを指定します。

`FilePersistenceWithDataProtection`では、Win32 CryptProtectData API と CryptUnprotectData API が使用されます。 dataProtectionScope または optionalEntropy の詳細については、これらの API のドキュメントを参照してください。

## [Mac](#tab/mac)
```javascript
const { KeychainPersistence } = require("@azure/msal-node-extensions");

const cachePath = "path/to/cache/file.json";
const serviceName = "test-msal-electron-service";
const accountName = "test-msal-electron-account";
const macPersistence = await KeychainPersistence.create(cachePath, serviceName, accountName);
// Use the persistence object to initialize an MSAL PublicClientApplication with cachePlugin
const pca = new PublicClientApplication({
                auth: {
                        clientId: "CLIENT_ID_HERE",
                    },
                cache: {
                        cachePlugin: new PersistenceCachePlugin(macPersistence);
                    },
                });

```

`cachePath`はキャッシュが格納される場所ではありません。 代わりに、拡張機能はこのファイルをダミー データで更新してファイルの更新時刻を更新し、キーチェーンの内容を読み込むかどうかを確認します。 ロック ファイルの場所としても使用されます。 キャッシュがキーチェーンに格納されるサービス名。 キャッシュがキーチェーンに格納されるアカウント名。

## [Linux](#tab/linux)
```javascript
const { LibSecretPersistence } = require("@azure/msal-node-extensions");

const cachePath = "path/to/cache/file.json";
const serviceName = "test-msal-electron-service";
const accountName = "test-msal-electron-account";
const linuxPersistence = await LibSecretPersistence.create(cachePath, serviceName, accountName);
// Use the persistence object to initialize an MSAL PublicClientApplication with cachePlugin
const pca = new PublicClientApplication({
                auth: {
                        clientId: "CLIENT_ID_HERE",
                    },
                cache: {
                        cachePlugin: new PersistenceCachePlugin(linuxPersistence);
                    },
                });

```

cachePath は、キャッシュが格納される場所 **ではありません** 。 代わりに、拡張機能はこのファイルをダミー データで更新してファイルの更新時刻を更新し、シークレット サービス (Gnome Keyring など) の内容が読み込まれるかどうかを確認します。 ロック ファイルの場所としても使用されます。

- キャッシュがシークレットサービスに格納される際のサービス名。
- キャッシュがシークレット サービスに格納されるアカウント名。

---

### すべてのプラットフォーム

暗号化されていないファイル永続化は、すべてのプラットフォームで機能しますが、推奨されませんが、便宜上提供されます。

```javascript
const { FilePersistence } = require("@azure/msal-node-extensions");

const filePath = "path/to/cache/file.json";
const filePersistence = await FilePersistence.create(filePath, loggerOptions);
// Pass the persistence to msal config's cachePlugin
const pca = new PublicClientApplication({
    auth: {
            clientId: "CLIENT_ID_HERE",
        },
    cache: {
            cachePlugin: new PersistenceCachePlugin(filePersistence);
        },
  });

```

ファイルまたはディレクトリが作成されていない場合、 `FilePersistence.create()` はファイルとパス内の任意のディレクトリを再帰的に作成します。 これは、[FilePersistence.ts](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/master/extensions/msal-node-extensions/src/persistence/FilePersistence.ts#L18)の動作で確認できます。

#### コンカレンシーのためにキャッシュ プラグインにロック オプションを渡す

前の手順で作成した永続化オブジェクトを渡して、 `PersistenceCachePlugin`を作成します。

```js
const { PersistenceCachePlugin } = require("@azure/msal-node-extensions");

const persistenceCachePlugin = new PersistenceCachePlugin(windowsPersistence); // or any of the other ones.
```

複数のプロセスによる同時アクセスをサポートするために、拡張機能はファイル ベースのロックを使用します。 `CrossPlatformLockOptions`を使用して、ロック取得の再試行回数と再試行遅延を構成できます。

```js
const {
  PersistenceCreator,
  PersistenceCachePlugin,
} = require("@azure/msal-node-extensions");

const lockOptions = {
    retryNumber: 100,
    retryDelay: 50
}

const persistence = await PersistenceCreator.createPersistence(persistenceConfiguration);
const persistenceCachePlugin = new PersistenceCachePlugin(persistence, lockOptions); // or any of the other ones
const pca = new PublicClientApplication({
    auth: {
            clientId: "CLIENT_ID_HERE",
        },
    cache: {
            cachePlugin: persistenceCachePlugin
        },
    });

```

#### MSAL ノード `PublicClientApplication` 構成での PersistenceCachePlugin の設定 (例を含む)

要約すると、MSAL ノード `PersistenceCachePlugin`で設定できる`PublicClientApplication`が作成されたら、次に示すように[構成](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/configuration)オブジェクトの一部として設定します。

```javascript
import { PublicClientApplication } from "@azure/msal-node";

const publicClientConfig = {
    auth: {
        clientId: "",
        authority: "",
    },
    cache: {
        cachePlugin: persistenceCachePlugin
    },
};

const pca = new PublicClientApplication(publicClientConfig);
```

例 (Electron node-js デスクトップ アプリの場合):-

authConfig.js:-

```js
const AAD_ENDPOINT_HOST = "https://login.microsoftonline.com/"; // include the trailing slash
const REDIRECT_URI = "ENTER_REDIRECT_URI";

const cachePath = "path/to/cache/file.json";

/*define persistence config based on the appropriate persistence you are using(e.g- FilePersistenceWithDataProtection, generic PersistenceCreateor, etc)*/

//defining persistence config for PersistenceCreator
const persistenceConfiguration = {
    cachePath,
    dataProtectionScope: DataProtectionScope.CurrentUser,
    serviceName: "test-msal-electron-service",
    accountName: "test-msal-electron-account",
    usePlaintextFileOnLinux: false,
}

  const msalConfig = {
    auth: {
        clientId: "CLIENT_ID_HERE",
        authority: `${AAD_ENDPOINT_HOST}TENANT_ID_HERE`,
    },
    cache: {
        cachePlugin: null // set later in main.js as shown above 
    },
    system: {
        loggerOptions: {
            loggerCallback(loglevel, message, containsPii) {
                console.log(message);
            },
            piiLoggingEnabled: false,
            logLevel: LogLevel.Verbose,
        },
    },
};
...

module.exports = {
  msalConfig: msalConfig,
  protectedResources: protectedResources,
  REDIRECT_URI: REDIRECT_URI,
  persistenceConfiguration
};

```

#### Electron 開発者向けノート

電子サンプル: この [サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/extensions/samples/electron-webpack) は、msal-node-extensions ライブラリを、webpack にバンドルされている電子アプリケーションに統合する方法を示しています。

Electron にこの拡張機能を使用している場合は、次のようなエラーが発生する可能性があります。

```
Uncaught Exception:
Error: The module
"<path-to-project>\node_modules\...\dpapi.node" was compiled against a different Node.js version using NODE_MODULE_VERSION 85. This version of Node.js requires NODE_MODULE_VERSION 80. Please try re-compiling or re-installing the module...."
```

このエラーは、Electron プロジェクトと拡張機能 Node.js バージョンの違いが原因である可能性があります。 これは、次の手順でパッケージをビルドし直すことで処理できます。

- まだインストールしていない場合は、コマンド `electron-rebuild`を使用して`npm i -D electron-rebuild`をインストールします。
- `packages-lock.json` が存在する場合は、プロジェクトから削除します
- `./node_modules/.bin/electron-rebuild` を実行します。

#### Samples

1. [永続化のための Electron-webpack サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/extensions/samples/electron-webpack)
2. [Msal-node 拡張機能のサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/extensions/samples/msal-node-extensions)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/faq"} -->
## MSAL ノードについてよく寄せられる質問 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/faq
- Service: msal / msal-node
- Article date: 2026-03-06
- Summary: MSAL Node についてよく寄せられる質問について説明します。

### General

#### MSAL ノードはいつ使用されますか?

MSAL Node では、パブリック/コンフィデンシャル アプリのサーバー ベースの認証がサポートされています。 これは、認証を必要とするサーバー ベースの認証シナリオ/Web API に適用できます。 サポートされているシナリオの完全な一覧[については、こちらを](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/master/lib/msal-node#scenarios-supported)参照してください。サポートされているフローは[次のとおりです](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/master/lib/msal-node#oauth20-grant-types-supported)。

#### ADAL ノードの状態は何ですか? 移行ガイドは利用できますか?

ADAL ノードは現在メインタンタンスであり、すべてのユーザーに MSAL ノードへの移行をお勧めします。 MSAL ノードは、ADAL ノードを完全に置き換えるために設計されています。 ADAL から MSAL に移行する場合は、移行に役立つ [移行ドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/migration) が提供されています。 これは古い機能の完全な見直しであるため、すべてのアプリがスムーズな移行を行っていない可能性があることに注意してください。

#### サポートされているサービスは何ですか?

MSAL ノードでは、Microsoft Entra ID、MSA、ADFS、B2C がサポートされます。 サンプルでは、 [ここで](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/standalone-samples)の使用方法を示します。 MSAL Node では、 [シングル テナント アプリとマルチテナント アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-and-multi-tenant-apps)もサポートされます。

注: ADFS は現在サポートされています。スタンドアロン サンプルはまだ公開されていません。 近日中の更新については、こちらをご確認ください。

#### パブリック アプリまたは機密アプリとは アプリの登録時に知っておくべきこと

MSAL の[基本](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node#msal-basics)でこれを確認してください

#### "authority" と "azureCloudOptions" を指定した場合、機関文字列の既定値は何ですか?

開発者が `azureCloudOptions`を提供した場合、MSAL.js は `authority`で指定された値を上書きします。 MSAL.js は、`request`よりも`configuration`で指定されたパラメーターを優先します。 構成で`azureCloudOptions`が設定されている場合は、`authority`の`request`よりも優先されることに注意してください。 開発者はこれを上書きする必要がある場合は、`azureCloudOptions`で`request`を設定する必要があります。

#### トークンの有効期間は何ですか?

- Microsoft Entra: Microsoft Entraの最新のリファレンス[については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/entra/identity-platform/configurable-token-lifetimes)。 特定のトークンの種類に対して構成可能な機能の一部が最近廃止されることに注意してください。
- B2C: B2C トークンの有効期間に関するガイダンス [については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/tokens-overview#configuration)

#### 更新トークンを取得する方法

MSAL ノードは、セキュリティ上の理由から更新トークンを公開しません。 代わりに、キャッシュを介して更新トークンを管理し、必要に応じて更新して、開発者の対応する ID トークンとアクセス トークンをフェッチします。 適切な `acquireToken*` API を使用してアクセス トークンを取得すると、MSAL によって必要に応じて更新されます。 他の方法で取得した更新トークンがある場合は、 [acquireTokenByRefreshToken](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/confidentialclientapplication#@azure-msal-node-confidentialclientapplication-acquiretokenbyrefreshtoken) API を使用できます ( [「更新トークンのサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/refresh-token)」も参照)。 Microsoft Entra トークンの詳細[については、こちらを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-tokens)。

#### Electron はサポートされていますか?

Yes. [MSAL ノードのサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples)を参照してください。

#### 対話型フローはサポートされていますか?

Yes. MSAL ノードは、承認コード フローの両方の足を処理する`acquireTokenInteractive()`に対する`PublicClientApplication` API を提供します。 ユーザーがサインインするためのブラウザー ウィンドウが開き、 `AuthenticationResult`が返されます。 実装例については、 [トークン要求の取得](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/acquire-token-requests) に関するドキュメントと [auth-code-cli-app サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/auth-code-cli-app) を参照してください。

#### SPA は MSAL ノードでサポートされていますか?

SPA ベースのユース ケースについては、 [MSAL ブラウザー](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-browser) を参照してください。 MSAL ノードは、デスクトップ アプリ、Web アプリ、Web API、またはサーバー側の認証シナリオに対して選択する必要があります。

#### MSAL Node 拡張機能とは キャッシュ プラグインとは

MSAL Node 拡張機能は、クライアント アプリケーションがクロスプラットフォーム トークン キャッシュのシリアル化と永続化を実行するためのセキュリティで保護されたメカニズムを提供する MSAL Node のサポート ライブラリです。 使用方法、サンプルなどについては、 [こちらをご覧ください](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/extensions)

#### MSAL Node 拡張機能で提供されるキャッシュ プラグインは、Electron アプリケーションで使用できますか?

はい、できます。 ノード バージョンに関連する問題が発生した場合は、トラブルシューティングの手順を示すこの [メモ](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/extensions#note-for-electron-developers) を参照してください。

#### サポートされている Node.js のバージョンは何ですか? アクティブな開発 Node.js バージョンを使用する場合、インストール エラーをバイパスするにはどうすればよいですか?

MSAL Node では、 [ここに](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node#node-version-support)記載されているように、番号付けされた安定した LTS リリースも正式にサポートされています。

この問題を回避する場合は、次の点に注意してください。

- **Yarn**: `--ignore-engines` フラグを `yarn` コマンドに渡します。
- **npm**: .npmrc ファイルに `engine-strict=false` を追加します。

Important

MSAL Node v5 には 20 以降 Node.js 必要です。 Node.js 16 と 18 はサポートされなくなりました。

#### MSAL Node でセルフサービス サインアップを実装するにはどうすればよいですか?

MSAL Node では、認証コード フローでのセルフサービス サインアップがサポートされます。 要求でサポートされているプロンプト値とその期待される結果については、[こちらの](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/authorizationurlrequest)ドキュメントを参照してください。また、Azure テナントに対して行う必要があるセルフサービス サインアップと構成の変更の概要については、[こちらを](https://aka.ms/s3u)参照してください。 B2C およびテスト環境では、セルフサービス サインアップは使用できません。

#### プロキシの背後でアプリが実行されているときにアプリが正しく機能しないのはなぜですか?

MSAL Node v5 の時点では、プロキシ構成はカスタム HTTP クライアントを介して処理されます。 プロキシのサポートを使用して [INetworkModule](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/inetworkmodule) をインスタンス化して独自のネットワーク クライアントを実装し、`networkClient`のとして提供します。 例については、 [カスタム INetworkModule サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/custom-INetworkModule-and-network-tracing) を参照してください。

#### MSAL ノードにカスタム http(s) エージェントを実装するにはどうすればよいですか?

MSAL Node v5 の時点で、 `customAgentOptions` パラメーターは削除されました。 カスタム HTTP(S) エージェントを使用するには、 [INetworkModule](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/inetworkmodule) をインスタンス化し、その中でエージェントを構成することで、独自のネットワーク クライアントを実装します。 `networkClient`のとして、カスタム ネットワーク クライアントを指定します。 例については、 [カスタム INetworkModule サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/custom-INetworkModule-and-network-tracing) を参照してください。

### B2C

#### パスワード リセット ユーザー フローを処理する方法

[新しいパスワード リセット エクスペリエンス](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/add-password-reset-policy?pivots=b2c-user-flow#self-service-password-reset-recommended)が、サインアップまたはサインイン ポリシーの一部になりました。 ユーザーが **[パスワードを忘れた場合]** リンクを選択すると、すぐにパスワードを忘れた場合のエクスペリエンスが表示されます。

新しいパスワード リセット エクスペリエンスに移行することをお勧めします。これにより、アプリの状態が簡略化され、ユーザー側でのエラー処理が減ります。 何らかの理由で従来のパスワード リセット ユーザー フローを使用する必要がある場合は、ユーザーが [`AADB2C90118`場合] リンクを選択したときに B2C サービスから返されるエラー コードを処理する必要があります。 これを行う方法については、サンプル「[MSAL Node B2C Web アプリのサンプル (認証コードを使用)](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/b2c-user-flows)」を参照してください。

### Compatibility

### Microsoft Graph JavaScript SDK で MSAL ノードを使用できますか?

はい。MSAL Node は、[Microsoft Graph JavaScript SDK](https://github.com/microsoftgraph/msgraph-sdk-javascript) のカスタム認証プロバイダーとして使用できます。 実装については、サンプル「[Express Web App の呼び出しGraph API](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-tutorial/tree/main/2-Authorization/1-call-graph)」を参照してください。

### コマンド ラインを使用して MSAL Node アプリをプロビジョニングできますか?

はい。これを行うための新しい [Powershell Graph SDK](https://github.com/microsoftgraph/msgraph-sdk-powershell) をお勧めします。 たとえば、次のスクリプトでは、ユーザーが指定したテナント内のMicrosoft Graphのカスタム リダイレクト URI (**Mobile アプリとデスクトップ アプリ** ( *InstalledClient* とも呼ばれます) と **User.Read** アクセス許可を持つMicrosoft Entra アプリケーションを作成し、このアプリケーション オブジェクトに基づいて同じテナントにサービス プリンシパルをプロビジョニングします。

```Powershell
Import-Module Microsoft.Graph.Applications

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

Connect-MgGraph -TenantId "ENTER_TENANT_ID_HERE" -Scopes "Application.ReadWrite.All"

# User.Read delegated permission for Microsoft Graph
$mgUserReadScope = @{
    "Id" = "e1fe6dd8-ba31-4d61-89e7-88639da4683d" # permission Id
    "Type" = "Scope"
}

# Add additional permissions to array below
$mgResourceAccess = @($mgUserReadScope)

[object[]]$requiredResourceAccess = @{
    "ResourceAppId" = "00000003-0000-0000-c000-000000000000" # MS Graph App Id
    "ResourceAccess" = $mgResourceAccess
}

# Create the application
$msalApplication = New-MgApplication -displayName myMsalDesktopApp `
    -SignInAudience AzureADMyOrg `
    -PublicClient @{RedirectUris = "msal://redirect"} `
    -RequiredResourceAccess $requiredResourceAccess

# Provision the service principal
New-MgServicePrincipal -AppId $msalApplication.AppId
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/initialize-confidential-client-application"} -->
## MSAL ノードで機密クライアント アプリケーションを初期化する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/initialize-confidential-client-application
- Service: msal / msal-node
- Article date: 2026-03-15
- Summary: シークレット、証明書、およびセキュリティで保護された構成を使用して MSAL ノードで ConfidentialClientApplication を初期化する方法について説明します

この記事では、MSAL ノードで `ConfidentialClientApplication` オブジェクトを初期化する方法について説明します。 シークレットと証明書を安全に使用する方法と、機関を構成する方法について説明します。

### Prerequisites

アプリケーションを初期化する前に、まずアプリケーションを[Microsoft Entra 管理センターに登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-app-registration)し、アプリケーションとMicrosoft ID プラットフォームの間に信頼関係を確立する必要があります。

アプリを登録した後、Microsoft Entra 管理センターで見つかる次の値の一部またはすべてが必要になります。

| 価値 | 必須 | 説明 |
| --- | --- | --- |
| アプリケーション (クライアント) ID | 必須 | Microsoft ID プラットフォーム内でアプリケーションを一意に識別する GUID。 |
| 権威 | Optional | アプリケーションの ID プロバイダー URL ( *インスタンス*) と *サインイン対象ユーザー* 。 インスタンスとサインイン対象ユーザーが連結されると、権限が構成 *されます*。 |
| ディレクトリ (テナント) ID | Optional | 組織専用の基幹業務アプリケーションを構築する場合は、ディレクトリ (テナント) ID を指定します(多くの場合、 *シングルテナント アプリケーション*と呼ばれます)。 |
| リダイレクト URI | Optional | Web アプリを構築する場合、`redirectUri`は、ID プロバイダー (Microsoft ID プラットフォーム) が発行したセキュリティ トークンを返す場所を指定します。 |

### `ConfidentialClientApplication` オブジェクトの初期化

MSAL ノードを使用するには、 [ConfidentialClient](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/confidentialclientapplication) オブジェクトをインスタンス化する必要があります。

#### シークレットと証明書を安全に使用する

シークレットはハードコーディングしないでください。 dotenv npm パッケージを使用すると、シークレットの誤アップロードを防ぐために *、.gitignore* に含める必要がある .env ファイル (プロジェクトのルート ディレクトリにある) にシークレットまたは証明書を格納できます。

証明書は、NodeJS の fs モジュールを介してファイルから読み取ることもできます。 ただし、プロジェクトのディレクトリに保存しないでください。 運用アプリでは、[Azure KeyVault](https://azure.microsoft.com/products/key-vault) またはその他のセキュリティで保護されたキー コンテナーから証明書をフェッチする必要があります。

詳細については、 [証明書とシークレットを](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-best-practices-for-app-registration#certificates-and-secrets) 参照してください。

MSAL サンプルを参照してください。 [auth-code-with-certs](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/master/samples/msal-node-samples/auth-code-with-certs)

```javascript
import * as msal from "@azure/msal-node";
import "dotenv/config"; // process.env now has the values defined in a .env file

const clientAssertionCallback = async (config) => {
    // network request that uses config.clientId and (optionally) config.tokenEndpoint
    const result = await Promise.resolve(
        "network request which gets assertion"
    );
    return result;
};

const clientConfig = {
    auth: {
        clientId: "your_client_id",
        authority: "your_authority",
        clientSecret: process.env.clientSecret, // OR
        clientCertificate: {
            thumbprintSha256: process.env.thumbprint,
            privateKey: process.env.privateKey,
        }, // OR
        clientAssertion: clientAssertionCallback, // or a predetermined clientAssertion string
    },
};
const cca = new msal.ConfidentialClientApplication(clientConfig);
```

[証明書をインポートするときの一般的な問題を](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/certificate-credentials#common-issues)参照してください。

### 構成の基本

ノードの[構成](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/configuration)オプションには、認証フローごとに`common`パラメーターと`specific`パラメーターがあります。

- `clientId` は、パブリック クライアント アプリケーションを初期化するために必須です
- `authority`構成中にユーザーが設定しない場合、既定値は `https://login.microsoftonline.com/common/`
- 機密クライアントには、クライアント資格情報が必須です。 クライアント資格情報は次のいずれかです:
    - `clientSecret` は、アプリの登録時に生成されるシークレット文字列です。
    - `clientCertificate` は、アプリの登録に設定された証明書です。 `thumbprintSha256`は証明書の X.509 SHA-256 拇印であり、`privateKey`は PEM でエンコードされた秘密キーです。 `x5c` は、 [サブジェクト名/発行者認証シナリオ](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/sni)で使用されるオプションの X.509 証明書チェーンです。
    - `clientAssertion` は、アサーション文字列または、アプリケーションがトークンを要求するときに使用するアサーション文字列と、アサーションの型 (urn:ietf:params:oauth:client-assertion-type:jwt-bearer) を返すコールバック関数を含む ClientAssertion オブジェクトです。 コールバックは、MSAL がトークン発行者からトークンを取得する必要があるたびに呼び出されます。 アサーションの有効期限が切れ、新しいアサーションを作成する必要があるため、通常、アプリ開発者はコールバックを使用する必要があります。 アプリ開発者は、アサーションの有効期間について責任を負います。 フェデレーション ID 資格情報を使用してダウンストリーム API のトークンを取得するには、 [このメカニズム](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust) を使用します。

[構成](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/configuration)に関するその他のオプションについては、「[MSAL ノードの構成」](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/configuration)を参照してください。

### 権限の構成

既定では、MSAL は `common` テナントで構成されます。これは、(B2C ではなく) 個人アカウントを許可するマルチテナント アプリケーションおよびアプリケーションに使用されます。

```javascript
    authority: 'https://login.microsoftonline.com/common/'
```

アプリケーションの対象が単一テナントである場合は、次のようにテナント ID を含む authority を指定する必要があります。

```javascript
    authority: 'https://login.microsoftonline.com/{your_tenant_id}'
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/initialize-public-client-application"} -->
## MSAL ノードでパブリック クライアント アプリケーション オブジェクトを初期化する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/initialize-public-client-application
- Service: msal / msal-node
- Article date: 2025-05-21
- Summary: MSAL ノードで PublicClientApplication オブジェクトを初期化する方法と、権限を構成する方法について説明します。

この記事では、MSAL ノードで `PublicClientApplication` オブジェクトを初期化する方法と、権限を構成する方法について説明します。

### Prerequisites

アプリケーションを初期化する前に、まずアプリケーションを[Microsoft Entra 管理センターに登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-app-registration)し、アプリケーションとMicrosoft ID プラットフォームの間に信頼関係を確立する必要があります。

アプリを登録した後、Microsoft Entra 管理センターで見つかる次の値の一部またはすべてが必要になります。

| 価値 | 必須 | 説明 |
| --- | --- | --- |
| アプリケーション (クライアント) ID | 必須 | Microsoft ID プラットフォーム内でアプリケーションを一意に識別する GUID。 |
| 権威 | Optional | アプリケーションの ID プロバイダー URL ( *インスタンス*) と *サインイン対象ユーザー* 。 インスタンスとサインイン対象ユーザーが連結されると、権限が構成 *されます*。 |
| ディレクトリ (テナント) ID | Optional | 組織専用の基幹業務アプリケーションを構築する場合は、ディレクトリ (テナント) ID を指定します(多くの場合、 *シングルテナント アプリケーション*と呼ばれます)。 |
| リダイレクト URI | Optional | Web アプリを構築する場合、`redirectUri`は、ID プロバイダー (Microsoft ID プラットフォーム) が発行したセキュリティ トークンを返す場所を指定します。 |

### PublicClientApplication オブジェクトの初期化

MSAL ノードを使用するには、 [PublicClientApplication](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/publicclientapplication) オブジェクトをインスタンス化する必要があります。 すべての PublicClientApplication に対して、[PKCE](https://tools.ietf.org/html/rfc7636#section-6.2)（コード交換用証明キー）の使用をサポートしており、強く推奨しています。 使用パターンは [PKCE サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/master/samples/msal-node-samples/auth-code-pkce)で示されています。

```javascript
import * as msal from "@azure/msal-node";

const clientConfig = {
    auth: {
        clientId: "your_client_id",
        authority: "your_authority",
    }
};
const pca = new msal.PublicClientApplication(clientConfig);
```

### 構成の基本

ノードの[構成](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/configuration)オプションには、認証フローごとに`common`パラメーターと`specific`パラメーターがあります。

- `client_id` は、パブリック クライアント アプリケーションを初期化するために必須です
- `authority`構成中にユーザーが設定しない場合、既定値は `https://login.microsoftonline.com/common/`

[構成](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/configuration)に関するその他のオプションについては、「[MSAL ノードの構成」](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/configuration)を参照してください。

### 権限の構成

既定では、MSAL は `common` テナントで構成されます。これは、(B2C ではなく) 個人アカウントを許可するマルチテナント アプリケーションおよびアプリケーションに使用されます。

```javascript
const msalConfig = {
    auth: {
        clientId: 'your_client_id',
        authority: 'https://login.microsoftonline.com/common/'
    }
};
```

アプリケーションの対象が単一テナントである場合は、次のように、テナント ID を含む authority を指定する必要があります。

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
        protocolMode: "OIDC"
    }
};
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/key-vault-managed-identity"} -->
## Azure Key VaultとAzureマネージド ID を使用した MSAL Node アプリの資格情報のセキュリティ保護 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/key-vault-managed-identity
- Service: msal / msal-node
- Article date: 2025-05-21
- Summary: Azure Key VaultとAzureマネージド ID を使用して MSAL Node アプリの資格情報をセキュリティで保護する方法について説明します。

この記事では、Azure Key Vaultを使用して、Node.js アプリケーションで証明書などの機密情報を安全に管理およびアクセスする方法について説明します。 キー コンテナーを作成し、それに証明書をインポートし、Azure SDKを使用してこれらの資格情報にアクセスする方法について説明します。 OpenSSL を使用して証明書形式を変換する方法と、Node.js アプリケーションのキー コンテナーから証明書をフェッチする方法について説明します。

### Prerequisites

- [Node.js](https://nodejs.org/en/download/)
- [MSAL ノードでの証明書資格情報の使用に関する](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/certificate-credentials)理解。

### Azure Key Vault の使用

機密情報はソース コードに格納しないでください。 このセクションでは、Azure SDKを使用してキー コンテナーを作成し、そこから資格情報にアクセスする方法について説明します。 実装については、 [auth-code-key-vault](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/master/samples/msal-node-samples/auth-code-key-vault) のコード サンプルを参照してください。

#### キー コンテナーを作成して証明書をインポートする

まず、キー コンテナーを作成します。 これを行うには、「[クイック スタート: Azure ポータルを使用してキー コンテナーを作成](https://learn.microsoft.com/ja-jp/azure/key-vault/general/quick-create-portal#create-a-vault)する」ガイドに従います

Azure Key Vault**は、証明書**に加えて、シークレットやその他の機密情報 (データベース接続文字列など) の格納にも使用できます。

これで、証明書をKey Vaultにインポートできます。 **Azure Key Vault**では、次のいずれかの証明書が必要です。

- *.pem* ファイル形式には、1 つ以上の X509 証明書ファイルが含まれています。
- *.pfx* ファイル形式は、複数の暗号化オブジェクトを 1 つのファイルに格納するためのアーカイブ ファイル形式です。つまり、サーバー証明書 (ドメインに対して発行)、一致する秘密キー、および必要に応じて中間 CA を含めることができます。

手元に証明書がない場合は、Azure Key Vaultを使用して証明書を生成できます。 パートナー証明機関を割り当て、証明書のローテーションを自動化する利点があります。 詳細については、「[クイック スタート: Azure ポータルを使用してAzure Key Vaultを使用して証明書を生成する](https://learn.microsoft.com/ja-jp/azure/key-vault/certificates/quick-create-portal)」を参照してください。

公開キーと秘密キーを 1 つの *.pem* ファイルに結合し、このファイルをKey Vaultにアップロードします。 変換には、 **OpenSSL** を使用します。 ターミナルに次のように入力します。

```bash
cat example.crt example.key > example.pem
```

>
> PowerShell ユーザーは、以下と同等の **cat** を使用できます。
>
>
> ```powershell
>    Get-Content example.crt, exampleDecrypted.key | Set-Content example.pem
> ```

これにより、 `example.pem`が得されるはずです。 次に、これをKey Vaultに**アップロード**します。

1. [Azure ポータル](https://portal.azure.com)でキー コンテナーに移動します。
2. Key Vaultのプロパティ ページで、**Certificates** を選択します。
3. [ **生成/インポート**] をクリックします。
4. [ **証明書の作成**] 画面で、次の値を選択します。
    - **証明書の作成方法**: インポート。
    - **証明書名**: ExampleCertificate。
    - **証明書ファイルのアップロード**: ディスクから証明書ファイルを選択する
    - **パスワード** : パスワードで保護された (つまり *、パス フレーズ*) 証明書ファイルをアップロードする場合は、ここでそのパスワードを指定します。 それ以外の場合は空白のまま残します。 証明書ファイルが正常にインポートされると、キー コンテナーはそのパスワードを削除します。
5. **Create** をクリックしてください。

別のインポート方法については、「[チュートリアル: Azure Key Vaultで証明書をインポートする](https://learn.microsoft.com/ja-jp/azure/key-vault/certificates/tutorial-import-certificate)」を参照してください。

>
>  ℹ️ Azure Key Vault Certificates に証明書を生成またはインポートすると、対応する秘密鍵が Azure Key Vault Secrets に自動的に作成されます。 後で、[シークレット] ブレードから秘密キー **を** 取得できます。

#### Node.js でコンテナーから証明書を取得する

[Azure Key Vault JavaScript SDK](https://learn.microsoft.com/ja-jp/javascript/api/overview/azure/keyvault-certificates-readme) を使用して、前の手順でアップロードした証明書をフェッチできます。 開発中、Key Vault **JavaScript SDK Azure**は、VS Code のコンテキストを使用して[、@azure/ID](https://learn.microsoft.com/ja-jp/javascript/api/overview/azure/identity-readme) パッケージを使用してローカル環境から必要なアクセス トークンを取得します。 これを行うには、Azureにサインインする必要があります。

まず、[Azure CLI](https://learn.microsoft.com/ja-jp/cli/azure/install-azure-cli)をダウンロードしてインストールします。 これにより、システム パス**にAzure CLI**が追加されます。 VS Code を再起動し、**VS** Code [統合ターミナル](https://code.visualstudio.com/docs/editor/integrated-terminal)でAzure CLIを使用できるようにする必要があります。 次に、次のように入力してサインインします。

```console
az login --tenant YOUR_TENANT_ID
```

認証されると、[@azure/ID](https://learn.microsoft.com/ja-jp/javascript/api/overview/azure/identity-readme) パッケージは、次に示すようにAzure Key Vaultにアクセスできます。

```JavaScript

// Initialize Azure SDKs
const credential = new identity.DefaultAzureCredential();
const certClient = new keyvaultCert.CertificateClient(KVUri, credential);
const secretClient = new keyvaultSecret.SecretClient(KVUri, credential);

async function main() {

    // Grab the certificate thumbprint
    const certResponse = await certClient.getCertificate(CERTIFICATE_NAME);
    const thumbprint = certResponse.properties.x509Thumbprint.toString('hex').toUpperCase();

    // When you upload a certificate to Key Vault, a "secret" containing your private key is automatically created
    const secretResponse = await secretClient.getSecret(CERTIFICATE_NAME);

    // secretResponse contains both public and private key, but we only need the private key
    const privateKey = secretResponse.value.split('-----BEGIN CERTIFICATE-----\n')[0]

    // Initialize msal and start the server
    msalApp(thumbprint, privateKey);
}

main();
```

実装については、 [auth-code-key-vault](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/auth-code-key-vault) のコード サンプルを参照してください。

#### `PKCS12/PFX`を`PEM`に変換

ほとんどの状況では、コンテンツ `pem`が証明書の生成中にとして選択された場合、Azure Key Vaultは**証明書**と秘密キーを`pem`形式でエクスポートできます (「Key Vault[で証明書を作成](https://learn.microsoft.com/ja-jp/azure/key-vault/certificates/tutorial-rotate-certificates#create-a-certificate-in-key-vault)する」を参照)。 何らかの理由でそうではない場合は、OpenSSL を変換に使用できます。 [「証明書: pfx を pem に変換する](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/certificate-credentials#optional-converting-pfx-to-pem)」を参照してください。

### Azure マネージド ID の使用

ローカル環境での開発時には**Azure Key Vault JavaScript SDK**を使用できます。一方、本番環境やデプロイ時には、**Azure Managed Identity** サービスを使用してキー コンテナーにアクセスします。

>
> マネージド ID について理解するには、少し時間を取ります。[Azure リソースのマネージド ID とは](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview#how-a-system-assigned-managed-identity-works-with-an-azure-vm)

#### App Service へのデプロイ

詳細については、「[App Service のマネージド ID を使用する方法」を](https://learn.microsoft.com/ja-jp/azure/app-service/overview-managed-identity?tabs=portal%2Chttp)参照してください。

##### 手順 1: ファイルをデプロイする

1. **VS Code** アクティビティ バーで、**Azure**ロゴを選択して**、Azure App Service** エクスプローラーを表示します。 **Azure にサインイン...** を選択し、指示に従います。 サインインすると、エクスプローラーに **Azure** サブスクリプションの名前が表示されます。
2. **App Service** エクスプローラーセクションには、上向きの矢印アイコンが表示されます。 サンプル フォルダー内のローカル ファイルをクリックして **Azure アプリ Services** に発行します (必要に応じて [参照] オプションを使用し、適切なフォルダーを見つけます)。
3. 展開するオペレーティング システムに基づいて作成オプションを選択します。 このサンプルでは、Linux を選択 **します**。
4. メッセージが表示されたら、Node.js バージョンを選択します。 **LTS** バージョンをお勧めします。
5. Web アプリのグローバルに一意の名前を入力し、Enter キーを押します。 名前は、すべての**Azure**で一意である必要があります。 (例: `msal-node-webapp1`)
6. すべてのプロンプトに応答すると、**VS Code** によって、アプリ用に作成されている**Azure** リソースが通知ポップアップに表示されます。
7. ターゲット Linux サーバーでを実行するように構成を更新するように求められたら、[`npm install`] を選択します。

#### 手順 2: アプリのリダイレクト URI を更新する

1. [Azure ポータル](https://portal.azure.com)に移動し、**Microsoft Entra ID** サービスを選択します。
2. 左側の [ **アプリの登録** ] ブレードを選択し、登録した Web アプリを見つけて選択します。
3. **[認証**] ブレードに移動します。 そこで、[ **リダイレクト URI]** セクションに、次のリダイレクト URI を入力します: `https://msal-node-webapp1.azurewebsites.net/redirect`。
4. **[保存]** を選択して変更を保存します。

#### マネージド ID の統合

##### システム割り当て ID を作成する

1. [ポータルAzure](https://portal.azure.com)移動し、**Azure App Service**を選択します。
2. 前に作成した App Service を見つけて選択します。
3. App Service ポータルで、[ **ID] を**選択します。
4. **[システム割り当て済み]** タブで、 **[状態]** を **[オン]** に切り替えます。 **保存** をクリックします。

詳細については、「[システム割り当て ID の追加」を](https://learn.microsoft.com/ja-jp/azure/app-service/overview-managed-identity?tabs=portal%2Cdotnet#add-a-system-assigned-identity)参照してください。

##### Key Vaultへのアクセスを許可する

App Service にデプロイされたアプリにマネージド ID が設定されたので、この手順では、キー コンテナーへのアクセス権を付与します。

1. [Azure ポータル](https://portal.azure.com)に移動し、Key Vaultを検索します。
2. 左側の [ **概要**&gt;**アクセス ポリシー** ] ブレードを選択します。
3. **アクセス ポリシーの追加**&gt;**証明書のアクセス許可**&gt;**取得** をクリックします
4. **アクセス ポリシーの追加**&gt;**シークレットのアクセス許可**&gt;**取得** をクリックします
5. [ **プリンシパルの選択**] をクリックし、アカウントと事前に作成 **されたシステム割り当て** ID を追加します。
6. [ **OK]** をクリックして新しいアクセス ポリシーを追加し、[ **保存** ] をクリックしてアクセス ポリシーを保存します。

詳細については、「[Azure マネージド ID での App Service からのKey Vaultの使用」を](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/tutorial-windows-vm-access-nonaad)参照してください。

##### 環境変数の追加

最後に、Web アプリをデプロイした App Service に環境変数を追加する必要があります。

1. [Azure ポータル](https://portal.azure.com)で、**App Service** を検索して選択し、アプリを選択します。
2. 左側の **[構成** ] ブレードを選択し、[ **新しいアプリケーション設定]** を選択します。
3. 次の変数 (name-value) を追加します。
    1. **REDIRECT\_URI**: Microsoft Entra IDに登録したリダイレクト URI(例:`https://msal-node-webapp1.azurewebsites.net/redirect`
    2. **KEY\_VAULT\_NAME**: 作成したキー コンテナーの名前 (例: `node-test-vault`
    3. **CERTIFICATE\_NAME**: キー コンテナーにインポートするときに指定した証明書の名前 (例: `ExampleCert`

**App Service** での変更が有効になるまで数分待ちます。 その後、公開した Web サイトにアクセスし、適宜サインインできるはずです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/managed-identity"} -->
## MSAL ノードでマネージド ID を使用する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/managed-identity
- Service: msal / msal-node
- Article date: 2026-03-06
- Summary: MSAL Node でAzureのマネージド ID を使用して、シークレットを手動で管理せずにトークンを取得する方法について説明します。

開発者にとって一般的な課題は、サービス間の通信をセキュリティで保護するために使用されるシークレット、資格情報、証明書、およびキーの管理です。 Azureの[マネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) により、開発者がこれらの資格情報を手動で処理する必要がなくなります。 MSAL Node では、次のようなAzureインフラストラクチャ内で実行されているアプリケーションで使用する場合、マネージド ID サービスを介したトークンの取得がサポートされます。

- [Azure App Service](https://azure.microsoft.com/products/app-service/) (API バージョン `2019-08-01` 以降)
- [Azure VM](https://azure.microsoft.com/free/virtual-machines/)
- [Azure Arc](https://learn.microsoft.com/ja-jp/azure/azure-arc/overview)
- [Azure クラウド シェル](https://learn.microsoft.com/ja-jp/azure/cloud-shell/overview)
- [Azure Service Fabric](https://learn.microsoft.com/ja-jp/azure/service-fabric/service-fabric-overview)
- [Azure Machine Learning](https://azure.microsoft.com/products/machine-learning)

完全な一覧については、[マネージド ID を使用して他のサービスにアクセスできる](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/managed-identities-status)サービスAzureを参照してください。

Note

ブラウザーベースの MSAL ライブラリでは、ブラウザーが Azure でホストされていないため、マネージド ID は提供されません。

### どの SDK を使用するか — Azure SDK または MSAL?

MSAL ノードと[Azure SDK](https://learn.microsoft.com/ja-jp/javascript/api/overview/azure/identity-readme)の両方で、マネージド ID を介してトークンを取得できます。 内部的には、Azure SDKは MSAL ノードを使用し、その`DefaultAzureCredential`と`ManagedIdentityCredential`抽象化を介して上位レベルの API を提供します。

アプリケーションでいずれかの SDK が既に使用されている場合は、引き続き同じ SDK を使用します。 新しいアプリケーションを作成し、他のAzure リソースを呼び出す予定の場合は、Azure SDKを使用します。この SDK を使用すると、マネージド ID が存在しないプライベート開発者マシンでアプリを実行できるため、開発者エクスペリエンスが向上します。 Microsoft Graphや独自の Web API などの他のダウンストリーム Web API を呼び出す必要がある場合は、MSAL の使用を検討してください。

Azure Managed Identity を実際に試して使い始めるには、[MSAL Node のマネージド ID サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/Managed-Identity)のいずれかを使用できます。

### マネージド ID の使用方法

開発者が使用できるマネージド ID には、**システム割り当てとユーザー割り当ての** 2 種類があります。 違いの詳細については、 [マネージド ID の種類](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview#managed-identity-types) に関する記事を参照してください。 MSAL Node では、両方を使用したトークンの取得がサポートされています。

MSAL ノードからマネージド ID を使用するには、Azure CLIまたはAzure ポータルで使用するリソースに対してマネージド ID を有効にする必要があります。

ユーザー割り当て ID とシステム割り当て ID の両方で、開発者は `ManagedIdentityApplication` クラスを使用できます。

#### システム割り当てのマネージド ID

システム割り当てマネージド ID の場合、開発者は、 `ManagedIdentityApplication`のインスタンスを作成するときに追加情報を渡す必要はありません。これは、割り当てられた ID に関する関連メタデータが自動的に推論されるためです。

[acquireToken](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/managedidentityapplication) は、 `https://management.azure.com`などのトークンを取得するためにリソースと共に呼び出されます。

```typescript
import {
    ManagedIdentityApplication,
    ManagedIdentityConfiguration,
    ManagedIdentityRequestParams,
    NodeSystemOptions,
    LoggerOptions,
    LogLevel,
    AuthenticationResult
} from "@azure/msal-node";

const config: ManagedIdentityConfiguration = {
    system: {
        loggerOptions: {
            logLevel: LogLevel.Verbose,
        } as LoggerOptions,
    } as NodeSystemOptions,
};

const systemAssignedManagedIdentityApplication: ManagedIdentityApplication =
    new ManagedIdentityApplication(config);

const managedIdentityRequestParams: ManagedIdentityRequestParams = {
    resource: "https://management.azure.com",
};

const response: AuthenticationResult =
    await systemAssignedManagedIdentityApplication.acquireToken(
        managedIdentityRequestParams
    );
console.log(response);
```

#### ユーザー割り当て済みマネージド ID

ユーザー割り当てマネージド ID の場合、開発者は、 `ManagedIdentityApplication`を作成するときに、クライアント ID、完全なリソース識別子、またはマネージド ID のオブジェクト ID を渡す必要があります。

システム割り当てマネージド ID の場合と同様に、トークンを取得するリソースで `acquireToken` が呼び出されます。

```typescript
import {
    ManagedIdentityApplication,
    ManagedIdentityConfiguration,
    ManagedIdentityIdParams,
    ManagedIdentityRequestParams,
    NodeSystemOptions,
    LoggerOptions,
    LogLevel,
    AuthenticationResult
} from "@azure/msal-node";

const managedIdentityIdParams: ManagedIdentityIdParams = {
    userAssignedClientId: "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
};

const config: ManagedIdentityConfiguration = {
    managedIdentityIdParams,
    system: {
        loggerOptions: {
            logLevel: LogLevel.Verbose,
        } as LoggerOptions,
    } as NodeSystemOptions,
};

const userAssignedManagedIdentityApplication: ManagedIdentityApplication =
    new ManagedIdentityApplication(config);

const managedIdentityRequestParams: ManagedIdentityRequestParams = {
    resource: "https://management.azure.com",
};

const response: AuthenticationResult =
    await userAssignedManagedIdentityApplication.acquireToken(
        managedIdentityRequestParams
    );
console.log(response);
```

### Caching

MSAL ノードは、マネージド ID のトークンをメモリにキャッシュします。 削除はありませんが、限られた数のマネージド ID を定義できるため、メモリは問題になりません。 このシナリオでは、トークンをマシン間で共有しないようにする必要があるため、キャッシュ拡張機能はサポートされていません。

### よくあるエラーのトラブルシューティング

失敗した要求の場合、エラー応答には、さらに診断とログ分析に使用できる関連付け ID が含まれています。 MSAL で生成された関連付け ID または MSAL に渡される関連付け ID は、MSAL がマネージド ID トークン取得エンドポイントに関連付け ID を渡すことができないため、サーバー エラー応答で返される関連付け ID とは異なることに注意してください。

##### `ManagedIdentityError` — エラー コード: `invalid_resource`

**エラー メッセージ**: 指定されたリソースが無効な URL です。

この例外は、トークンを取得しようとしているリソースがサポートされていないか、間違ったリソース ID 形式を使用して提供されていることを意味する可能性があります。 正しいリソース ID 形式の例としては、 `https://management.azure.com/.default`、 `https://management.azure.com`、 `https://graph.microsoft.com`などがあります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/mcp"} -->
## MSAL ノードで MCP フローを使用する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/mcp
- Service: msal / msal-node
- Article date: 2026-03-15
- Summary: MSAL ノードでモデル コンテキスト プロトコル (MCP) フローを有効にして、MCP アプリケーションのリソース スコープ トークンを取得する方法について説明します。

[モデル コンテキスト プロトコル (MCP)](https://modelcontextprotocol.io/) アプリケーションを構築するときに、リソース スコープのトークンの取得とキャッシュを適用するように MSAL ノードを構成できます。 MCP モードが有効になっている場合、MSAL では、すべてのトークン要求に `resource` パラメーターを含める必要があり、そのリソースによってキー指定されたアクセス トークンがキャッシュされます。

Note

MCP フローは、パブリック クライアント アプリケーションでのみ使用できます。

### Prerequisites

- [Microsoft ID プラットフォームにアプリケーションを登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)
- パブリック クライアントとして構成されたアプリケーション (デスクトップアプリケーションや CLI アプリケーションなど)
- `@azure/msal-node` プロジェクトに v5 以降がインストールされている

### MCP モードを有効にする

`PublicClientApplication` の作成時に、`auth` 構成で `isMcp: true` を設定します:

```javascript
const config = {
    auth: {
        clientId: "your-client-id",
        authority: "https://login.microsoftonline.com/common",
        isMcp: true,
    },
};

const pca = new msal.PublicClientApplication(config);
```

### リソース パラメーターを含める

`isMcp`が`true`されると、すべてのトークン要求に  パラメーターが含まれている`resource`。 省略すると、`resource_parameter_required` エラーになります。

```javascript
const tokenRequest = {
    scopes: ["User.Read"],
    redirectUri: "http://localhost:3000/redirect",
    resource: "https://example.microsoft.com",
    code: authorizationCode,
};

const response = await pca.acquireTokenByCode(tokenRequest);
```

Important

`resource` パラメーターを要求オブジェクトに直接設定します。 `extraQueryParameters`経由で`resource`プロパティと同時に渡**さないで**ください。—そうすると`misplaced_resource_parameter`エラーが発生します。

次の例は、 `resource` パラメーターを設定する正しい方法と正しくない方法を示しています。

```javascript
// Correct — resource on the request object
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

`isMcp`が有効になっている場合、アクセス トークンは関連付けられているリソースと共にキャッシュされます。 これは、サイレント トークンの取得に影響します。

- **キャッシュ ヒット**: 同じスコープ **と** リソースに対してキャッシュされたアクセス トークンが存在する場合は、キャッシュから返されます。
- **キャッシュ ミス**: 要求されたリソースがキャッシュされたトークンと一致しない場合、MSAL はネットワークにフォールバックして、要求されたリソースの新しいトークンを取得します。

```javascript
const msalTokenCache = pca.getTokenCache();
const accounts = await msalTokenCache.getAllAccounts();

// First request — acquires token from network
const token1 = await pca.acquireTokenSilent({
    scopes: ["User.Read"],
    resource: "https://resource-a.microsoft.com",
    account: accounts[0],
});

// Same resource — returns cached token
const token2 = await pca.acquireTokenSilent({
    scopes: ["User.Read"],
    resource: "https://resource-a.microsoft.com",
    account: accounts[0],
});

// Different resource — falls back to network
const token3 = await pca.acquireTokenSilent({
    scopes: ["User.Read"],
    resource: "https://resource-b.microsoft.com",
    account: accounts[0],
});
```

### エラー処理

2 つのエラーは、MCP フローに固有です。

| エラー コード | 説明 |
| --- | --- |
| `resource_parameter_required` | `isMcp` は `true` ですが、要求に `resource` パラメーターは含まれません。 |
| `misplaced_resource_parameter` | `resource` プロパティと `resource` の両方で`extraQueryParameters`が見つかりました。 1 つだけを使用します。 |

両方のエラーは `ClientAuthError` としてスローされます。 詳細については、 [MSAL ノード](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/faq)に関する FAQ を参照してください。

### Samples

- [MCP フローのサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/mcp-flows) - 承認コードとサイレント フローを使用して MCP を示す Express アプリ。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/migration"} -->
## Node.js アプリケーションを ADAL から MSAL に移行する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/migration
- Service: msal / msal-node
- Article date: 2025-05-21
- Summary: Active Directory認証ライブラリ (ADAL) ではなく、認証と承認に Microsoft Authentication Library (MSAL) を使用するように既存の Node.js アプリケーションを更新する方法。

[ノード用 Microsoft Authentication Library](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) (MSAL ノード) は、Microsoft ID プラットフォームに登録されているアプリケーションの認証と承認を有効にするために推奨される SDK です。 この記事では、アプリを Active Directory Authentication Library for Node (ADAL Node) から MSAL Node に移行するために必要な重要な手順について説明します。

### Prerequisites

- Node バージョン 10、12、14、16、または 18。 [バージョンのサポートに関する注意事項を](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node#node-version-support)参照してください

### アプリケーションを ADAL ノードから MSAL ノードに移行する

ADAL と MSAL の違いに関する一般的な注意事項、および重要な日付とよく寄せられる質問については、「[アプリケーションを Microsoft Authentication Library (MSAL) に移行する」](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-migration)を参照してください。

### アプリの登録設定を更新する

ADAL ノードを使用する場合、**Azure AD v1.0 エンドポイント**を使用していた可能性があります。 **Microsoft ID プラットフォーム エンドポイント**を使用するには、アプリを ADAL から MSAL に移行します。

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

### MSAL を初期化する

ADAL ノードでは、 `AuthenticationContext` オブジェクトを初期化し、さまざまな認証フローで使用できるメソッド (Web アプリの `acquireTokenWithAuthorizationCode` など) を公開します。 初期化時に必須のパラメーターは、 **機関 URI** のみです。

```javascript
var adal = require('adal-node');

var authorityURI = "https://login.microsoftonline.com/common";
var authenticationContex = new adal.AuthenticationContext(authorityURI);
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

Note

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

ADAL の`PublicClientApplication`とは異なり、`ConfidentialClientApplication`と`AuthenticationContext`の両方がクライアント ID にバインドされます。 これは、アプリケーションで使用したいさまざまなクライアント ID がある場合、それぞれに対して新しい MSAL インスタンスを作成する必要があることを意味します。 詳細については、[MSAL ノードの初期化を](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/initialize-confidential-client-application)参照してください。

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

重要な違いとして、MSAL には、機関の検証を無効にするフラグがなく、機関は必ず既定で検証されます。 要求した機関は、MSAL によって、Microsoft が認識している機関の一覧、または構成で指定した機関の一覧と比較されます。 詳細については、「[構成オプション」](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/configuration)を参照してください。

### MSAL API に切り替える

ADAL Node のパブリック メソッドのほとんどには、MSAL Node に同等のものがあります。

| ADAL | MSAL | メモ |
| --- | --- | --- |
| `acquireToken` | `acquireTokenSilent` | 名前が変更され、 [アカウント](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/clientapplication#@azure-msal-node-clientapplication-acquiretokensilent) オブジェクトが必要になりました |
| `acquireTokenWithAuthorizationCode` | `acquireTokenByCode` |  |
| `acquireTokenWithClientCredentials` | `acquireTokenByClientCredential` |  |
| `acquireTokenWithRefreshToken` | `acquireTokenByRefreshToken` | 有効な更新トークンの移行に役立ちます |
| `acquireTokenWithDeviceCode` | `acquireTokenByDeviceCode` | ユーザー コードの取得を抽象化するようになりました (下記参照) |
| `acquireTokenWithUsernamePassword` | `acquireTokenByUsernamePassword` |  |

ただし、ADAL Node の一部のメソッドは非推奨とされ、その一方、MSAL Node には新しいメソッドが用意されています。

| ADAL | MSAL | メモ |
| --- | --- | --- |
| `acquireUserCode` | N/a | `acquireTokeByDeviceCode`とマージされました (上記を参照してください) |
| N/a | `acquireTokenOnBehalfOf` | [OBO フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow)を抽象化する新しいメソッド |
| `acquireTokenWithClientCertificate` | N/a | 初期化中に証明書が割り当てられるので不要になりました ( 構成オプションを参照) |
| N/a | `getAuthCodeUrl` | [承認エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols#endpoints) URL の構築を抽象化する新しいメソッド |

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

### コールバックの代わりに promise を使用する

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

### ログ記録を有効にする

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

独自のキャッシュ **プラグイン**を提供することで、キャッシュをディスクに書き込むこともできます。 キャッシュ プラグインは、 [インターフェイス ICachePlugin](https://learn.microsoft.com/ja-jp/javascript/api/%40azure/msal-node/icacheplugin) を実装する必要があります。 ログと同様に、キャッシュは構成オプションの一部であり、MSAL Node インスタンスの初期化で作成されます。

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

Note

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

詳細については、 [ADAL ノードから MSAL ノードへの移行サンプルを](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/refresh-token)参照してください。

Note

上記のように MSAL ノードの `acquireTokenByRefreshToken` メソッドを使用して、まだ有効な更新トークンを使用して新しいトークンセットを取得したら、古い ADAL ノード トークン キャッシュを破棄することをお勧めします。

### エラーと例外を処理する

MSAL ノードを使用する場合、発生する可能性がある最も一般的なエラーの種類は、 `interaction_required` エラーです。 多くの場合、このエラーは対話型トークン取得のプロンプトを開始するだけで解決されます。 たとえば、 `acquireTokenSilent`を使用する場合、キャッシュされた更新トークンがない場合、MSAL Node はアクセス トークンをサイレント モードで取得できません。 同様に、アクセスしようとしている Web API には [条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview) ポリシーが設定されている可能性があり、ユーザーは [多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks) (MFA) を実行する必要があります。 このような場合は、`interaction_required`をトリガーして`acquireTokenByCode`エラーを処理することで、ユーザーにMFAの入力を求め、解決できるようになります。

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

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/performance"} -->
## MSAL Node におけるパフォーマンス - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/performance
- Service: msal / msal-node
- Article date: 2025-05-21
- Summary: MSAL ノードのパフォーマンスを測定する方法について説明します。

### Prerequisites

- MSAL を使用したトークン取得のパフォーマンスを向上させるためにアプリケーションで使用できる手法の概要については、「 [MSAL Browser](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/performance) のパフォーマンス」を参照してください。
- [Node.js](https://nodejs.org)

### パフォーマンスの測定

MSAL Node の認証フローのパフォーマンスを測定するアプリケーションは、Node の [パフォーマンス測定 API などを](https://nodejs.org/api/perf_hooks.html) 使用して手動で行うことができます。 収集できる注目すべきデータ ポイントの一覧を次に示します。

| データ | Meaning | 推奨事項 |
| --- | --- | --- |
| `authType` | `acquireToken*` トークン要求に使用される API | 使用状況を識別するために使用します。 |
| `correlationId` | トークン要求に使用される関連付け ID。 これは`correlationId` の  プロパティを使用して取得できます。 | 使用状況を識別するために使用します。 |
| `durationTotalInMs` | ネットワーク呼び出しとキャッシュ アクセスを含む、MSAL で費やされた合計時間 | 全体的な待機時間が長い場合のアラーム (&gt; 1 秒)。 値はトークン ソースによって異なります。 キャッシュから: 1 つのキャッシュ アクセス。 ネットワークから: 2 つのキャッシュ アクセスと 2 つの HTTP 呼び出し。 |
| `durationInCacheInMs` | トークン キャッシュの永続化 (Redis など) の読み込みまたは保存に費やされた時間。 | スパイク時のアラーム。 |
| `durationInHttpInMs` | IdP への HTTP 呼び出しの実行に費やされた時間 (例: Microsoft Entra ID)。 より詳細な監視には、カスタム ネットワーク クライアントを使用できます。 詳細については、 [構成](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/configuration#system-config-options) と [カスタム ネットワークのサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/custom-INetworkModule-and-network-tracing) を参照してください | スパイク時のアラーム。 |
| `tokenSource` | トークンのソース (つまり、キャッシュとネットワーク)。 これは`fromCache` の  プロパティを使用して取得できます。 | トークンはキャッシュからはるかに高速に取得されます (たとえば、約 100 ミリ秒と約 700 ミリ秒)。 キャッシュヒット率の監視とアラートに使用できます。 `durationTotalInMs`と一緒に使用します。 |

例えば次が挙げられます。

```javascript
    const { PerformanceObserver, performance } = require('node:perf_hooks');

    const perfObserver = new PerformanceObserver((items) => {
        items.getEntries().forEach((entry) => {
            console.log(entry);
        })
    });

    perfObserver.observe({ entryTypes: ["measure"], buffered: true });

    // ...

    performance.mark("acquireTokenByClientCredential-start");

    const tokenResponse = await msalInstance.acquireTokenByClientCredential({
        scopes: ["User.Read.All"],
    });

    performance.mark("acquireTokenByClientCredential-end");

    performance.measure("acquireTokenByClientCredential", {
        start: "acquireTokenByClientCredential-start"
        end: "acquireTokenByClientCredential-end"
        detail: {
            tokenSource: tokenResponse.fromCache
            correlationId: tokenResponse.correlationId
        }
    });
```

### 機密クライアント アプリケーションのパフォーマンスに関する考慮事項

機密クライアント アプリケーションは主に、要求の同時処理を伴うサーバー側のシナリオで使用されるため、MSAL `ConfidenticalClientApplication` (CCA) インスタンスのスコープを各ユーザー、要求、またはセッションにすることをお勧めします。

各要求の新しい CCA インスタンスは、既定のメモリ内キャッシュに、トークンの取得方法に関するトークンやメタデータが最初に含まれていないことを意味します。 そのため、パフォーマンスが低下しないように、作成する CCA インスタンスはトークン要求の前に準備する必要があります。

```typescript
import {
    ConfidentialClientApplication,
    AuthenticationResult,
    CryptoProvider,
    OnBehalfOfRequest
} from "@azure/msal-node";

function getMsalInstance(partitionKey: string): ConfidentialClientApplication {
    return new ConfidentialClientApplication({
        auth: {
            clientId: "ENTER_CLIENT_ID",
            authority: "http://login.microsoftonline.com/ENTER_TENANT_ID"
            cloudDiscoveryMetadata: "PROVIDE_STRINGIFIED_DISCOVERY_METADATA"
            authorityMetadata: "PROVIDE_STRINGIFIED_AUTHORITY_METADATA"
        },
        cache: {
            cachePlugin: new CustomCachePlugin(
                this.cacheClientWrapper,
                partitionKey
            )
        }
    });
};

async function getToken(tokenRequest: OnBehalfOfRequest): Promise<AuthenticationResult | null> {
    const partitionKey = await this.cryptoProvider.hashString(tokenRequest.oboAssertion);

    const cca = getMsalInstance(partitionKey);

    let tokenResponse = null;

    try {
        await cca.getTokenCache().getAllAccounts(); // required for cache read
        tokenResponse = await cca.acquireTokenOnBehalfOf(tokenRequest);
    } catch (error) {
        throw error;
    }

    return tokenResponse;
};
```

詳細については、 [カスタム分散キャッシュ プラグインを使用した (CCA) Web API](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/auth-code-distributed-cache) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/regional-authorities"} -->
## 地域当局の有効化 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/regional-authorities
- Service: msal / msal-node
- Article date: 2026-03-15
- Summary: MSAL ノードの地域機関が特定のAzure地理的リージョン内でトークン要求をルーティングできるようにする方法について説明します

Important

地域機関は、内部Microsoft サービスとクライアント資格情報フローでのみ使用できる従来の機能です。 代わりに [マネージド ID を](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/managed-identity) 使用することをお勧めします。

Azureの信頼性、可用性、パフォーマンスを向上させるために、地域化は、すべてのトラフィックを地理的領域内に保持することを目的としています。 たとえば、アプリが WestUs2 のKey Vaultからデータをフェッチする必要がある場合は、MSAL で生成されたトラフィックを含め、これに伴うすべてのトラフィックが WestUs2 に留まる必要があります。

地域当局に関するいくつかの重要な注意事項:

- アクセス トークンは、由来のリージョンに関係なく同じです
- 1 つのリージョンに対して取得されたトークンは、リージョン以外のエンドポイントに対して有効です ("westus2.login.microsoft.com" のトークンは、"login.microsoftonline.com" のトークンと同じです)。 その逆も同様です。 これは同じトークンであり、rh と呼ばれる 1 つの要求を引いた値です

Note

このレガシ機能は、内部Microsoft サービスとクライアント資格情報フローでのみ使用できます。

### コンフィギュレーション

地域機関を使用するようにアプリケーションを構成するには、クライアント資格情報要求本文の `azureRegion` フィールドにリージョンを指定する必要があります。

#### シークレットを安全に使用する

シークレットはハードコーディングしないでください。 dotenv npm パッケージを使用すると、シークレットを .gitignore に含める必要がある .env ファイル (プロジェクトのルート ディレクトリにあります) にシークレットを格納し、シークレットが誤ってアップロードされるのを防ぐことができます。

```js
var msal = require('@azure/msal-node');
require('dotenv').config(); // process.env now has the values defined in a .env file

const config = {
    auth: {
        clientId: "<CLIENT_ID>",
        authority: "https://login.microsoftonline.com/<TENANT_ID>",
        clientSecret: process.env.clientSecret,
    }
};

// Create msal application object
const cca = new msal.ConfidentialClientApplication(config);

const clientCredentialRequest = {
    scopes: ["<SCOPE_1>, <SCOPE_2>"],
    azureRegion: "REGION_NAME" // Specify the region you will deploy your application to here. E.g. "westus2"
};

cca
    .acquireTokenByClientCredential(clientCredentialRequest)
    .then((response) => {
        // Handle a successful authentication 
    })
    .catch((error) => {
        // Handle a failed authentication 
    });
```

Note

`"TryAutoDetect"` フィールドに値`azureRegion`を指定すると、MSAL ライブラリは、アプリケーションがデプロイされているリージョンを検出し、そのリージョンを使用しようとします。 この自動検出は信頼性が低く、回避する必要があります。 代わりに、リージョンを明示的に指定します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/sni"} -->
## MSAL ノードを使用したサブジェクト名/発行者 (SNI) 認証 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/sni
- Service: msal / msal-node
- Article date: 2026-03-15
- Summary: MSAL ノードでセキュリティで保護されたトークンの取得に証明書でサブジェクト名/発行者 (SNI) 認証を使用する方法について説明します

Warning

ここで開始する前に、 [MSAL ノードでの証明書資格情報の使用](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/certificate-credentials)について理解していることを確認してください。

SNI (サブジェクト名/発行者) 認証を使用すると、事前に定義された信頼された CA のパブリック証明書を使用してアプリを認証し、複雑な証明書のロールオーバー シナリオをサポートできます。 [X5C ヘッダー パラメーター](https://tools.ietf.org/html/rfc7515#section-4.1.6)を使用して、サーバーに証明書を提供します。

ファースト パーティのユーザーは[、内部Microsoft Entra Wiki](https://aadwiki.windows-int.net/index.php?title=Subject_Name_and_Issuer_Authentication) の指示に従って、SNI をサポートするようにMicrosoft Entra環境を設定する必要があります。

### `x5c` 要求

`pem`と`clientCertificate.x5c`の両方を指定するだけでなく、`clientCertificate.thumbprintSha256`でエンコードされた証明書の文字列を `clientCertificate.privateKey` フィールドの MSAL 構成オブジェクトに指定する必要があります。

`.pem` ファイルの `x5c` ストリングの例:

```text
-----BEGIN CERTIFICATE-----
<cert1>
-----END CERTIFICATE-----

-----BEGIN CERTIFICATE-----
<cert2>
-----END CERTIFICATE-----

// ...
```

「[証明書: pfx を pem に変換する](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/certificate-credentials#optional-converting-pfx-to-pem)」も参照してください

### アプリの構成

#### シークレットと証明書を安全に使用する

シークレットはハードコーディングしないでください。 dotenv npm パッケージを使用すると、シークレットの誤アップロードを防ぐために、.gitignore に含める必要がある .env ファイル (プロジェクトのルート ディレクトリにある) にシークレットまたは証明書を格納できます。

証明書は、NodeJS の fs モジュールを介してファイルから読み取ることもできます。 ただし、プロジェクトのディレクトリに保存しないでください。 運用アプリでは、[Azure KeyVault](https://azure.microsoft.com/products/key-vault) またはその他のセキュリティで保護されたキー コンテナーから証明書をフェッチする必要があります。

詳細については、 [証明書とシークレットを](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-best-practices-for-app-registration#certificates-and-secrets) 参照してください。

MSAL サンプルを参照してください。 [auth-code-with-certs](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/auth-code-with-certs)

次のスニペットは、サブジェクト名/発行者 (SNI) 認証用に MSAL を初期化する方法を示しています。

```js
var msal = require('@azure/msal-node');
require('dotenv').config(); // process.env now has the values defined in a .env file

const config = {
    auth: {
        clientId: "ENTER_CLIENT_ID",
        authority: "https://login.microsoftonline.com/ENTER_TENANT_ID",
        clientCertificate: {
                thumbprintSha256: process.env.thumbprint, // a 64-digit hexadecimal string
                privateKey: process.env.privateKey,
                x5c: process.env.x5c 
            }
   }
}
};

// Create msal application object
const cca = new msal.ConfidentialClientApplication(config);
```

### 一般的な問題

[証明書をインポートするときの一般的な問題を](https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/certificate-credentials#common-issues)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/node/v5-migration"} -->
## MSAL Node v3 から v5 への移行 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/node/v5-migration
- Service: msal / msal-node
- Article date: 2026-03-06
- Summary: 重大な変更や構成の更新など、アプリケーションを MSAL Node v3 から v5 に移行する方法について説明します。

Note

MSAL Node v4 リリースはありません。 パッケージバージョンは、他の MSAL.js ライブラリとバージョン管理 `msal-node` 合わせるために、v3 から v5 に直接インクリメントされました。 個別の v4 機能セットは存在しません。

### Node.js 16 および 18 のサポートが削除されました

MSAL Node v5 では、Node.js 16 または 18 はサポートされなくなりました。Node.js 20 以降を使用する必要があります。

### `proxyUrl` と `customAgentOptions` を削除

MSAL Node v5 では、HTTP クライアントのオプション構成が提供されなくなりました。 `proxyUrl`パラメーターと`customAgentOptions` パラメーターは、`NodeSystemOptions`から削除されました。

```ts
// BEFORE (v3)
NodeSystemOptions = {
    loggerOptions?: LoggerOptions;
    networkClient?: INetworkModule;
    proxyUrl?: string;
    customAgentOptions?: http.AgentOptions | https.AgentOptions;
    disableInternalRetries?: boolean;
    protocolMode?: ProtocolMode;
};

// AFTER (v5)
NodeSystemOptions = {
    loggerOptions?: LoggerOptions;
    networkClient?: INetworkModule;
    disableInternalRetries?: boolean;
    protocolMode?: ProtocolMode;
};
```

プロキシのサポートが必要な場合、開発者は独自のカスタム HTTP クライアントを作成する必要があります。 実装の詳細については、 [カスタム INetworkModule サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/custom-INetworkModule-and-network-tracing) を参照してください。

### 構成の変更

#### `protocolMode` システム構成に移動

`protocolMode` パラメーターは、認証構成オプションではなく、代わりにシステム構成オプションです。

```ts
// BEFORE (v3)
const msalConfig = {
    auth: {
        clientId: "your_client_id",
        authority: "https://login.live.com",
        protocolMode: "OIDC",
    },
};

// AFTER (v5)
const msalConfig = {
    auth: {
        clientId: "your_client_id",
        authority: "https://login.live.com",
    },
    system: {
        protocolMode: "OIDC",
    },
};
```

#### その他の削除されたパラメーター

- `skipAuthorityMetadataCache` パラメーターは削除されました。 アプリケーションは、権限の初期化中にローカル メタデータ キャッシュを使用しなくなりました。
- `encodeExtraQueryParams` パラメーターは削除されました。 追加のクエリ パラメーターはすべて自動的にエンコードされます。

### `fromNativeBroker` に名前が変更された `fromPlatformBroker`

`AuthenticationResult` オブジェクトでは、`fromNativeBroker` フィールドの名前が `fromPlatformBroker` に変更されました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/react/class-components"} -->
## クラス コンポーネントでの MSAL React の使用 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/class-components
- Service: msal / msal-react
- Article date: 2025-05-21
- Summary: 初期化、コンポーネントの保護、MSAL React コンテキストへのアクセス、ログインをカバーするクラス コンポーネントで MSAL React を使用する方法について説明します。

MSAL React では、関数コンポーネントとクラス コンポーネントの両方がサポートされています。 この記事では、クラス コンポーネントで MSAL React を使用する方法について説明します。これにより、クラス コンポーネント内の MSAL React コンテキストを初期化、保護、アクセスできます。

クラス コンポーネント内で `@azure/msal-react` フックを使用できないことに注意することが重要です。 クラス コンポーネント内の認証状態にアクセスする必要がある場合は、 `@azure/msal-browser` を直接使用して同様の機能を取得する必要があります。

### Prerequisites

### 初期化

MSAL React を使用したクラス コンポーネントを使用した初期化は、関数コンポーネントとよく似ています。 関数コンポーネントを使用する場合と同様に、認証状態へのアクセスを必要とするコンポーネント ツリーの最上位レベルに [`MsalProvider`](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-react/#@azure-msal-react-msalprovider) コンポーネントが必要です。

次のスニペットでは、 `MsalProvider` コンポーネントを使用してアプリケーション全体をラップし、すべての子コンポーネントで MSAL インスタンスを使用できるようにします。 これにより、子コンポーネントは、ユーザー認証、トークンの取得、保護された API の呼び出しに MSAL を使用できます。

```javascript
import React from "react";
import { MsalProvider } from "@azure/msal-react";
import { PublicClientApplication } from "@azure/msal-browser";

const pca = new PublicClientApplication(config);

class App extends React.Component {
    render() {
        return (
            <MsalProvider instance={pca}>
                <YourAppComponents>
            </ MsalProvider>
        );
    }
}
```

### コンポーネントの保護

MSAL React では、コンポーネントを保護し、ユーザーの認証状態に基づいて条件付きでレンダリングできます。 これは、関数コンポーネントの使用と同様に機能します。 主な例は次のとおりです。

- [`AuthenticatedTemplate`](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-react/#@azure-msal-react-authenticatedtemplate) - このコンポーネントは、ユーザーが認証された場合にのみ子をレンダリングします。 ユーザーが認証されていない場合、何もレンダリングされません。
- [`UnauthenticatedTemplate`](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-react/#@azure-msal-react-unauthenticatedtemplate) - このコンポーネントは、ユーザーが認証されていない場合にのみ子をレンダリングします。 ユーザーが認証されている場合、何もレンダリングされません。
- [`MsalAuthenticationTemplate`](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-react/#@azure-msal-react-msalauthenticationtemplate) - このコンポーネントは、子をレンダリングする前にユーザーの認証を試みます。 相互作用の種類 (リダイレクトまたはポップアップ) を prop として指定できます。ユーザーが認証されていない場合は、認証プロセスが開始されます。

次のスニペットは、 `AuthenticatedTemplate`、 `UnauthenticatedTemplate`、 `MsalAuthenticationTemplate` を使用して React コンポーネントを保護する方法を示しています。 `MSAL Provider` が子コンポーネントを囲んでいることに注目してください。

```javascript
import React from "react";
import { MsalProvider, AuthenticatedTemplate, UnauthenticatedTemplate, MsalAuthenticationTemplate } from "@azure/msal-react";
import { PublicClientApplication, InteractionType } from "@azure/msal-browser";

const pca = new PublicClientApplication(config);

class App extends React.Component {
    render() {
        return (
            <MsalProvider instance={pca}>
                <AuthenticatedTemplate>
                    <span>This will only render for authenticated users</span>
                </ AuthenticatedTemplate>
                <UnauthenticatedTemplate>
                    <span>This will only render for unauthenticated users</span>
                </ UnauthenticatedTemplate>
                <MsalAuthenticationTemplate interactionType={InteractionType.Popup}>
                    <span>This will only render for authenticated users.</span>
                </ MsalAuthenticationTemplate>
            </ MsalProvider>
        );
    }
}
```

### クラス コンポーネント内の MSAL React コンテキストへのアクセス

`useMsal` フックを使用して、クラス コンポーネント内の MSAL React コンテキストにアクセスすることはできません。 これは、フックは、インスタンスなしで機能を使用できる関数コンポーネントでのみ使用できるためです。 クラス コンポーネントにはインスタンスがあるため、他に 2 つのオプションがあります。 生のコンテキストを直接使用するか、 `withMsal` 上位のコンポーネントを使用してコンポーネントのプロパティにコンテキストを挿入できます。

#### 生コンテキストへのアクセス

次のスニペットは、 `MsalContext` を使用して、クラス コンポーネント内の生のコンテキストにアクセスする方法を示しています。

```javascript
import React from "react";
import { MsalProvider, MsalContext } from "@azure/msal-react";
import { PublicClientApplication } from "@azure/msal-browser";

const pca = new PublicClientApplication(config);

class App extends React.Component {
    render() {
        return (
            <MsalProvider instance={pca}>
                <YourClassComponent/>
            </ MsalProvider>
        );
    }
}

class YourClassComponent extends React.Component {
    static contextType = MsalContext;

    render() {
        const isAuthenticated = this.context.accounts.length > 0;
        if (isAuthenticated) {
            return <span>There are currently {this.context.accounts.length} users signed in!</span>
        }
    }
}
```

実際の例については、*react-router-sample* の [ProfileRawContext.jsx](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/react-router-sample/src/pages/ProfileRawContext.jsx) を参照してください。

#### withMsal HOC を介したアクセス

別の方法として、 `withMsal` 上位コンポーネントを使用して、コンポーネントのプロパティにコンテキストを挿入します。 次のスニペットは、 `withMsal` HOC を使用してクラス コンポーネント内の MSAL React コンテキストにアクセスする方法を示しています。

```javascript
import React from "react";
import { MsalProvider, withMsal } from "@azure/msal-react";
import { PublicClientApplication } from "@azure/msal-browser";

const pca = new PublicClientApplication(config);

class YourClassComponent extends React.Component {
    render() {
        const isAuthenticated = this.props.msalContext.accounts.length > 0;
        if (isAuthenticated) {
            return <span>There are currently {this.props.msalContext.accounts.length} users signed in!</span>
        }
    }
}

const YourWrappedComponent = withMsal(YourClassComponent);

class App extends React.Component {
    render() {
        return (
            <MsalProvider instance={pca}>
                <YourWrappedComponent />
            </ MsalProvider>
        );
    }
}
```

実際の例については、*react-router-sample* の [ProfileWithMsal.jsx](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/react-router-sample/src/pages/ProfileWithMsal.jsx) を参照してください。

### クラス コンポーネントを使用したログイン

`MSAL React` コンテキストを取得するために実行する方法に関係なく、使用は同じになります。 コンテキスト オブジェクトを取得したら、で`PublicClientApplication`呼び出したり、サインインしているアカウントを調べたり、認証が現在進行中かどうかを判断したりできます。

次の例では、 `withMsal` HOC アプローチを使用してログインする方法を示しますが、必要に応じて他のアプローチにすばやく適応できます。

Note

`MsalProvider` コンポーネントは、コンテキストを使用するコンポーネントの上の任意のレベルでレンダリングする必要があります。 次の例では、プロバイダーがあることを前提としており、これを示しません。

#### ボタンをクリックした結果としてログインする

次のスニペットでは、`LoginButton`上位コンポーネントを使用する React クラス コンポーネント `withMsal`を定義します。 ユーザーが認証されていない場合はログイン ポップアップをトリガーするか、認証された場合はユーザーをログアウトするボタンがレンダリングされます。

```javascript
import React from "react";
import { withMsal } from "@azure/msal-react";

class LoginButton extends React.Component {
    render() {
        const isAuthenticated = this.props.msalContext.accounts.length > 0;
        const msalInstance = this.props.msalContext.instance;
        if (isAuthenticated) {
            return <button onClick={() => msalInstance.logout()}>Logout</button>    
        } else {
            return <button onClick={() => msalInstance.loginPopup()}>Login</button>
        }
    }
}

export default YourWrappedComponent = withMsal(LoginButton);
```

#### ページ読み込み時のログイン

次のスニペットでは、`ProtectedComponent`上位コンポーネントを使用する React クラス コンポーネント `withMsal`を定義します。 マウントと更新時にユーザーの認証が試行され、ユーザーが認証されているかどうか、または読み込みページで認証が進行中かどうかを表示します。

```javascript
import React from "react";
import { withMsal } from "@azure/msal-react";
import { InteractionStatus } from "@azure/msal-browser";

class ProtectedComponent extends React.Component {
    callLogin() {
        const isAuthenticated = this.props.msalContext.accounts.length > 0;
        const msalInstance = this.props.msalContext.instance;

        // If a user is not logged in and authentication is not already in progress, invoke login
        if (!isAuthenticated && this.props.msalContext.inProgress === InteractionStatus.None) {
            msalInstance.loginPopup();
        }
    }
    componentDidMount() {
        this.callLogin();
    }

    componentDidUpdate() {
        this.callLogin();
    }
    
    render() {
        const isAuthenticated = this.props.msalContext.accounts.length > 0;
        if (isAuthenticated) {
            return <span>User is authenticated</span>
        } else {
            return <span>Authentication in progress</span>;
        }
    }
}

export default YourWrappedComponent = withMsal(ProtectedComponent);
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/react/errors"} -->
## MSAL React でエラーと例外を処理する - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/errors
- Service: msal / msal-react
- Article date: 2026-03-15
- Summary: 一般的な認証エラーやトラブルシューティング手順など、MSAL React でエラーと例外を処理する方法について説明します

この記事では、MSAL React によってスローされる可能性のあるエラーと例外の一部を処理する方法について説明します。 BrowserConfigurationAuthErrors と BrowserAuthErrors について説明し、解決に役立つトラブルシューティング手順をいくつか提供します。

### BrowserConfigurationAuthErrors

BrowserConfigurationAuthErrors は、MSAL 認証パラメーターの構成が正しくないために発生するエラーを表すために使用され、 `PublicClientApplication` または `ConfidentialClientApplication` インスタンスを初期化するときに発生する可能性があります。 コンストラクターに渡された構成オブジェクトがライブラリの要件を満たしていない場合は、有効なクライアント ID または機関を指定しないか、無効なリダイレクト URI を指定すると、この種類のエラーが発生する可能性があります

#### `stubbed_public_client_application_called`

このエラーは、コンポーネント ツリーで上位の`PublicClientApplication`を使用せずに msal コンポーネントまたはフックを使用しようとすると、スタブアウトまたは誤って初期化された`MsalProvider` インスタンスでメソッドが呼び出されたことを意味します。 すべてのフックとコンポーネントは [、React Context API](https://reactjs.org/docs/context.html) を使用し、プロバイダーを必要とします。 `Stub instance of PublicClientApplication was called. If using @azure/msal-react, please ensure context is not used without a provider`のようなメッセージが表示される場合があります。

次のコード スニペットでは、`useMsal` フックが `MsalProvider` のコンテキスト外で使用されているため、このエラーが発生します。

```javascript
import { useMsal, MsalProvider } from "@azure/msal-react";
import { PublicClientApplication } from "@azure/msal-browser";

const pca = new PublicClientApplication(config);

function App() {
    const { accounts } = useMsal();

    return (
        <MsalProvider instance={pca}>
            <YourAppComponent>
        </ MsalProvider>
    )
}
```

このエラーを解決するには、上記のスニペットをリファクタリングして、 `useMsal` フックが `MsalProvider`の下のコンポーネントで呼び出されるようにする必要があります。 正しい実装を次のスニペットに示します。

```javascript
import { useMsal, MsalProvider } from "@azure/msal-react";
import { PublicClientApplication } from "@azure/msal-browser";

const pca = new PublicClientApplication(config);

function ExampleComponent () {
    const { accounts } = useMsal();

    return <YourAppComponent />;
};

function App() {
    return (
        <MsalProvider instance={pca}>
            <ExampleComponent />
        </ MsalProvider>
    )
}
```

### BrowserAuthErrors

BrowserAuthErrors は、ブラウザー環境での認証プロセス中に発生するエラーを表すために使用されます。 このような状況は、以前の要求がまだ処理されている間にユーザーが新しいログイン要求を開始しようとしたときに発生する可能性があります。 これらのエラーを解決するには、新しい操作を開始する前に、各操作が完了していることを確認する必要があります。

#### `Interaction_in_progress`

このエラーは、ある対話型 API (`loginPopup`、`loginRedirect`、`acquireTokenPopup`、`acquireTokenRedirect`) が呼び出されたときに、別の対話型 API がまだ進行中だった場合に発生します。 login API と acquireToken API は非同期であるため、別の約束を呼び出す前に、結果として得られる約束が解決されていることを確認する必要があります。 次のようなエラー メッセージが表示される場合があります `Interaction is currently in progress. Please ensure that this interaction has been completed before calling an interactive API.`

`@azure/msal-react`では、次の 2 つのシナリオが発生する可能性があります。

1. アプリケーションは、 `inProgress` 状態にアクセスできないコンテキストの外部でいずれかの API を呼び出しています。 コンテキストの詳細については、[MSAL React](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/faq) に関する FAQ を参照してください
2. アプリケーションは、他の場所で既に相互作用が進行中かどうかを最初に確認することなく、いずれかの API を呼び出しています。

次のスニペットは、実行中の対話型 API を別のコンポーネントが既に呼び出している場合にエラーをスローします。

```javascript
import { useMsal, useIsAuthenticated } from "@azure/msal-react";
import { useEffect } from "react";

export function exampleComponent() {
    const { instance } = useMsal();
    const isAuthenticated = useIsAuthenticated();

    useEffect(() => {
        if (!isAuthenticated) {
            // If another component has already invoked an interactive API this will throw
            await instance.loginPopup();
        }
    }, [isAuthenticated, instance]);
}
```

前のスニペットを修正するには、 `loginPopup`を呼び出す前に、他の操作が進行中でないことを確認します。

```javascript
import { useMsal, useIsAuthenticated } from "@azure/msal-react";
import { InteractionStatus } from "@azure/msal-browser";
import { useEffect } from "react";

export function exampleComponent() {
    const { instance, inProgress } = useMsal();
    const isAuthenticated = useIsAuthenticated();

    useEffect(() => {
        if (!isAuthenticated && inProgress === InteractionStatus.None) {
            await instance.loginPopup();
        }
    }, [isAuthenticated, inProgress, instance]);
}
```

##### トラブルシューティングの手順

- [詳細ログを有効に](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/configuration#using-the-config-object) し、イベントの順序をトレースします。 別の API が解決される前に対話型 API が呼び出されていないことを確認します。 リダイレクト フローを使用する場合は、 `handleRedirectPromise` が解決されていることを確認します ( `MsalProvider`で実行)。

このエラーが発生する原因がわからない場合は、[issue を作成し](https://github.com/AzureAD/microsoft-authentication-library-for-js/issues/new/choose)、次の情報を共有する準備をしてください。

- 詳細ログ
- 問題の再現に使用できるサンプル アプリやコード スニペット
- ページを更新します。 エラーは消えませんか?
- 新しいタブでアプリケーションを開きます。エラーは消えませんか?
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/react/events"} -->
## MSAL React のイベント コールバック - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/events
- Service: msal / msal-react
- Article date: 2025-05-21
- Summary: MSAL React イベント コールバックを使用してログイン応答を管理し、特定のエラーを処理する方法について説明します。

ほとんどの場合、 `@azure/msal-react` はログイン呼び出しと応答の処理を抽象化します。 アプリケーション開発者は、保護する必要があるコンポーネントと、ユーザーのサインインに使用する方法を決定する必要がありますが、応答の詳細にあまり関心がない可能性があります。 ただし、アプリケーションがログイン呼び出しの応答に直接アクセスする必要がある場合や、特定のエラーを処理する必要がある場合があります。 `@azure/msal-browser` は、この目的で使用できる [イベント API](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/events) を公開します。 この記事では、React アプリでこれを利用する方法について説明します。

### イベント コールバックの登録と登録解除

イベント API を使用すると、イベントが生成されたときに何かを行うイベント コールバックを登録できます。 React コンポーネントにイベント コールバックを登録する場合は、必ず 2 つのことを行う必要があります。

1. コールバックは 1 回だけ登録されます。
2. コールバックは、コンポーネントがマウント解除される前に登録解除されます。

#### 関数コンポーネント

関数コンポーネントでは、空の依存関係配列を持つ `useEffect` フックを使用してこれを実現できます。 例を次のスニペットに示します。

```javascript
import { useEffect } from "react";
import { useMsal } from "@azure/msal-react";
import { EventType } from "@azure/msal-browser";

function EventExample() {
    const { instance } = useMsal();

    useEffect(() => {
        // This will be run on component mount
        const callbackId = instance.addEventCallback((message) => {
            // This will be run every time an event is emitted after registering this callback
            if (message.eventType === EventType.LOGIN_SUCCESS) {
                const result = message.payload;    
                // Do something with the result
            }
        });

        return () => {
            // This will be run on component unmount
            if (callbackId) {
                instance.removeEventCallback(callbackId);
            }
        }
        
    }, []);
}
```

#### クラス コンポーネント

クラス コンポーネントでは、 `componentDidMount` と `componentWillUnmount` を使用してこれを実現できます。

```javascript
class EventExample extends React.Component {
    constructor(props) {
        super(props);

        this.state = {
            callbackId: null;
        }
    }

    componentDidMount() {
        // This will be run on component mount
        const callbackId = this.props.msalContext.instance.addEventCallback((message) => {
            // This will be run every time an event is emitted after registering this callback
            if (message.eventType === EventType.LOGIN_SUCCESS) {
                const result = message.payload;    
                // Do something with the result
            }
        });

        this.setState({callbackId: callbackId});
    }

    componentWillUnmount() {
        // This will be run on component unmount
        if (this.state.callbackId) {
            this.props.msalContext.instance.removeEventCallback(this.state.callbackId);
        }
    }
}
```

### タブとウィンドウ間でログに記録された状態を同期する

ユーザーが別のタブまたはウィンドウでアプリにログインまたはログアウトするときに UI を更新する場合は、 `ACCOUNT_ADDED` と `ACCOUNT_REMOVED` イベントをサブスクライブできます。 ペイロードは、追加または削除された `AccountInfo` オブジェクトになります。

これらのイベントは、既定では生成されません。 これらのイベントを有効にするには、イベント コールバックを登録する前に、 [`enableAccountStorageEvents`](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/eventhandler#@azure-msal-browser-eventhandler-enableaccountstorageevents) API を呼び出す必要があります。

```javascript
import { useEffect } from "react";
import { useMsal } from "@azure/msal-react";
import { EventType } from "@azure/msal-browser";

function EventExample() {
    const { instance } = useMsal();

    useEffect(() => {
        // This will be run on component mount
        instance.enableAccountStorageEvents();
        const callbackId = instance.addEventCallback((message) => {
            // This will be run every time an event is emitted after registering this callback
            if (message.eventType === EventType.ACCOUNT_ADDED) {
                const account = message.payload;    
                // Update UI
            } else if (message.eventType === EventType.ACCOUNT_REMOVED) {
                const account = message.payload;
                // Update UI
            }
        });

        return () => {
            // This will be run on component unmount
            instance.disableAccountStorageEvents();
            if (callbackId) {
                instance.removeEventCallback(callbackId);
            }
        }
        
    }, []);
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/react/faq"} -->
## MSAL React に関してよく寄せられる質問 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/faq
- Service: msal / msal-react
- Article date: 2026-03-15
- Summary: 互換性、SSR サポート、クラス コンポーネントなど、MSAL React に関してよく寄せられる質問に対する回答を見つける

### Compatibility

#### どのブラウザーがサポートされていますか?

サポートされているブラウザーについては [、こちらを](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/FAQ.md#what-browsers-are-supported-by-msaljs) 参照してください。

#### サポートされている React のバージョンは何ですか?

最新バージョンの `@azure/msal-react` (v3.x) には React 18 以降が必要です。 新しいプロジェクトには React 19 をお勧めします。

Note

以前のバージョンの `@azure/msal-react` (v2.x) では、React 16.8 以降、17、18 がサポートされています。 v2.x から v3.x にアップグレードする場合は、アプリで React 18 以降が実行されていることを確認します。

#### `@azure/msal-react`はサーバー側レンダリング (SSR) または静的サイト生成をサポートしていますか?

Yes! ただし、認証はサーバー側では実行できないため、MSAL API サーバー側の呼び出しは避ける必要があります。 `@azure/msal-react` では、このロジックの一部が抽象化されますが、カスタム認証ロジックを構築する場合は、ブラウザーでレンダリングされるときにすべての API が呼び出されるようにしてください。 例については、 [Next.js サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/nextjs-sample) と [Gatsby サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/gatsby-sample) を参照してください。

#### `@azure/msal-react`はクラス コンポーネントをサポートしていますか?

はい、 `@azure/msal-react` は関数コンポーネントとクラス コンポーネントの両方をサポートします。 ただし、フックはクラス コンポーネントで使用できないため、MSAL コンテキストを使用し、 `@azure/msal-browser` によって提供される API を使用して同等のロジックを構築する必要があります。 クラス コンポーネントでの `@azure/msal-react` の使用の詳細については、 [こちらをご覧ください](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/class-components)。

### Microsoft Graph JavaScript SDK で`@azure/msal-react`使用できますか?

はい。`@azure/msal-react`は、[Microsoft Graph JavaScript SDK](https://github.com/microsoftgraph/msgraph-sdk-javascript) のカスタム認証プロバイダーとして使用できます。 実装については、サンプルの [React SPA 呼び出しGraph API](https://github.com/Azure-Samples/ms-identity-javascript-react-tutorial/tree/main/2-Authorization-I/1-call-graph)を参照してください。

### Authentication

#### React アプリでリダイレクト フローを処理するにはどうすればよいですか?

過去に `@azure/msal-browser` または `msal` v1 を使用したことがある場合は、リダイレクトの応答を処理するために、ページ読み込み時に `handleRedirectCallback` または `handleRedirectPromise` を呼び出すために使用される場合があります。 `@azure/msal-react`では、これは内部で行われ、あなた自身で`handleRedirectPromise`呼び出す必要はありません。 `loginRedirect`または`acquireTokenRedirect`を呼び出すと、Microsoft Entraサインイン ページにリダイレクトされ、資格情報を入力すると、ユーザーがサインインしていることを示すアプリにリダイレクトされます。 これはアプリケーションの新しいクリーンなインスタンスであるため、実際の応答オブジェクトを元の `loginRedirect` API 呼び出しに返すことはできません。 代わりに、必要なものを取得する方法がいくつかあります。

ID またはアクセス トークンが必要な場合は、トークンが必要になる直前に `acquireTokenSilent` API を呼び出することをお勧めします。 トークンを取得する前に、ユーザーがサインインしていて、操作が進行中ではないことを確認してください。 前のリダイレクト操作が成功した場合、 `acquireTokenSilent` はキャッシュからトークンを返します。

```javascript
const GetDataFromAPI = () => {
    const { instance, accounts, inProgress } = useMsal();
    const isAuthenticated = useIsAuthenticated();
    const [graphData, setGraphData] = useState(null);

    useEffect(() => {
        if (isAuthenticated && inProgress === InteractionStatus.None) {
            instance.acquireTokenSilent({
                account: accounts[0],
                scopes: ["User.Read"]
            }).then(response => {
                callAPI(response.accessToken);
            })
        }
    }, [inProgress, isAuthenticated, accounts, instance]);
};
```

リダイレクト操作によって返される応答オブジェクトまたはエラーに直接アクセスする必要がある場合は、次の 3 つの方法でこれを行うことができます。

1. [イベント API](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/events) を使用して、アプリに戻ったときに応答で呼び出されるコールバックを登録します。 これは、リダイレクト**後**に実行されるコードパスで登録されていることを確認してください。リダイレクト**前**に登録されたコールバックは失われます。
2. ログインには [useMsalAuthentication フック](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/hooks#usemsalauthentication-hook) を使用します。 このフックは、アプリに戻ったときに結果またはエラーを返します。
3. 結果で解決するか、リダイレクトの結果としてページが読み込まれた場合にエラーで拒否する `handleRedirectPromise` を呼び出します。

#### `@azure/msal-react`コンテキストの外部でできること

簡単な答えは、MSAL API へのアクセスを必要とするアプリ内のすべてのコンポーネントを、コンポーネントが MSAL コンテキストにアクセスできるように、 `MsalProvider` コンポーネントの下にレンダリングする必要があるということです。 ただし、コンポーネント ツリーの外部にユーティリティ関数を使用してアクセス トークンの取得を処理したり、ユーザーがサインインしているかどうかを判断したりする方が理にかなっている場合があります。 ユーザーのログイン状態を **変更** したり、対話をトリガーしたりする可能性のある API を呼び出さない限り、これは問題ありません。

つまり、次の API は、 `MsalProvider`のコンテキスト外では制限外です。

- `loginPopup`
- `loginRedirect`
- `handleRedirectPromise`
- `ssoSilent`
- `logout`
- `acquireTokenPopup`
- `acquireTokenRedirect`

**メモ：**react コンテキストの外部で他の`@azure/msal-browser` API を使用する場合でも、`PublicClientApplication`に渡すのと同じ`MsalProvider` インスタンスを使用する必要があります。

### セルフサービス サインアップを実装するにはどうすればよいですか?

MSAL React では、認証コード フローでのセルフサービス サインアップがサポートされます。 要求でサポートされているプロンプト値とその予想される結果、およびAzure テナントに対して行う必要がある[セルフサービス サインアップ](https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_browser.html#popuprequest)と構成の変更の概要については、[こちらの](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-overview)ドキュメントを参照してください。 B2C およびテスト環境では、セルフサービス サインアップは使用できません。

### B2C

#### React アプリでパスワードを忘れた場合のフローを処理するにはどうすればよいですか?

[新しいパスワード リセット エクスペリエンス](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/add-password-reset-policy?pivots=b2c-user-flow#self-service-password-reset-recommended)が、サインアップまたはサインイン ポリシーの一部になりました。 ユーザーが **[パスワードを忘れた場合]** リンクを選択すると、すぐにパスワードを忘れた場合のエクスペリエンスが表示されます。 パスワードのリセットに別のポリシーは不要です。

新しいパスワード リセット エクスペリエンスに移行することをお勧めします。これにより、アプリの状態が簡略化され、ユーザー側でのエラー処理が減ります。 何らかの理由で従来のパスワードを忘れた場合のフローを使用する必要がある場合は、ユーザーが [`AADB2C90118`れた場合] リンクを選択したときに B2C サービスから返されたエラー応答を処理し、パスワードを忘れた場合のポリシーを使用してログインをもう一度呼び出す必要があります。

`useMsalAuthentication` フックを使用してログインする場合は、返されたエラーを調べ、新しい要求オブジェクトを使用してログイン コールバックを呼び出すことができます。

```javascript
function Example() {
    const { result, error, login } = useMsalAuthentication(InteractionType.Popup);

    useEffect(() => {
        if (error && error.errorMessage.indexOf("AADB2C90118") > -1) {
            const request = {
                authority: "your-b2c-authority/your-password-reset-policy"
            }
            login(InteractionType.Popup, request)
        }
    }, [error]);
}
```

`MsalAuthenticationTemplate`を使用している場合、またはログイン API のいずれかを直接呼び出す場合は、[イベント API](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/events) を使用してエラーをキャッチして処理する必要があります。

```javascript
function Example() {
    const { instance } = useMsal();

    useEffect(() => {
        const callbackId = instance.addEventCallback((event) => {
            if (event.eventType === EventType.LOGIN_FAILURE) {
                if (event.error && event.error.errorMessage.indexOf("AADB2C90118") > -1) {
                    if (event.interactionType === InteractionType.Redirect) {
                        instance.loginRedirect(forgotPasswordRequest);
                    } else if (event.interactionType === InteractionType.Popup) {
                        instance.loginPopup(forgotPasswordRequest).catch(e => {
                            return;
                        });
                    }
                }
            }
        });

        return () => {
            if (callbackId) {
                instance.removeEventCallback(callbackId);
            }
        };
    }, []);
}
```

### Errors

受け取る特定のエラーに関する質問がある場合は、一般的なエラーの詳細を示す次のドキュメントを参照してください。

- [`@azure/msal-browser` エラー ドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/errors)
- [`@azure/msal-react` エラー ドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/errors)

### 質問に回答していない場合はどうすればよいですか?

まず、 `@azure/msal-browser`[FAQ](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/FAQ.md) を調べて、質問に回答しているかどうかを確認します。 `@azure/msal-react` は `@azure/msal-browser` のラッパーなので、疑問の多くについてはそちらで回答されています。

ロードマップに関する質問がある場合は、ここで計画された機能とリリースの概要を [確認](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/roadmap.md)できます。

このドキュメントまたは `@azure/msal-browser` FAQ で質問に回答できない場合は、 [問題を開](https://github.com/AzureAD/microsoft-authentication-library-for-js/issues/new/choose) き、できるだけ早く回答します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/react/getting-started"} -->
## MSAL React を使ってみる - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/getting-started
- Service: msal / msal-react
- Article date: 2026-03-15
- Summary: MSAL React の使用を開始します。 MSAL React を初期化する方法、ユーザーが認証されているかどうかを判断する方法、コンポーネントを保護する方法、ユーザーをサインインさせる方法、アクセス トークンを取得する方法について説明します。

この記事では、 `@azure/msal-react`の使用を開始する方法について説明します。 初期化、ユーザーの認証の判断、コンポーネントの保護、ユーザーのサインイン、アクセス トークンの取得について説明します。

### Prerequisites

- [Node.js](https://nodejs.org/en/download/)

### 初期化

`@azure/msal-react` は [React コンテキスト API](https://reactjs.org/docs/context.html) 上に構築されており、認証を必要とするアプリのすべての部分を [`MsalProvider`](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-react/#@azure-msal-react-msalprovider) コンポーネントにラップする必要があります。 まず、のインスタンスを[`PublicClientApplication`](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/publicclientapplication)してから、これを prop として`MsalProvider`に渡す必要があります。

```javascript
import React from "react";
import { createRoot } from "react-dom/client";

import { MsalProvider } from "@azure/msal-react";
import { Configuration,  PublicClientApplication } from "@azure/msal-browser";

import App from "./app.jsx";

// MSAL configuration
const configuration: Configuration = {
    auth: {
        clientId: "client-id"
    }
};

const pca = new PublicClientApplication(configuration);

// Component
const AppProvider = () => (
    <MsalProvider instance={pca}>
        <App />
    </MsalProvider>
);

const root = createRoot(document.getElementById("root"));
root.render(<AppProvider />);
```

`MsalProvider`の下にあるすべてのコンポーネントは、コンテキストだけでなく、`PublicClientApplication`によって提供されるすべてのフックとコンポーネントを介して`@azure/msal-react` インスタンスにアクセスできます。

### ユーザーが認証されているかどうかを判断する

ほとんどのアプリケーションでは、ユーザーがサインインしているかどうかに基づいて、特定のコンポーネントを条件付きでレンダリングする必要があります。 `@azure/msal-react` は、これを行う 2 つの簡単な方法を提供します。

#### `AuthenticatedTemplate` および `UnauthenticatedTemplate`

`AuthenticatedTemplate` および `UnauthenticatedTemplate` コンポーネントは、ユーザーがそれぞれ認証または認証されていない場合にのみ子をレンダリングします。

```javascript
import React from 'react';
import { AuthenticatedTemplate, UnauthenticatedTemplate } from "@azure/msal-react";

export function App() {
    return (
        <React.Fragment>
            <p>Anyone can see this paragraph.</p>
            <AuthenticatedTemplate>
                <p>At least one account is signed in!</p>
            </AuthenticatedTemplate>
            <UnauthenticatedTemplate>
                <p>No users are signed in!</p>
            </UnauthenticatedTemplate>
        </React.Fragment>
    );
}
```

#### `useIsAuthenticated` フック

アプリの上のラッパー コンポーネントの代わりに、 `useIsAuthenticated` フックを使用できます。 詳細については、 [MSAL React の Hooks を](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/hooks#useisauthenticated-hook)参照してください。

```javascript
import React from 'react';
import { useIsAuthenticated } from "@azure/msal-react";

export function App() {
    const isAuthenticated = useIsAuthenticated();

    return (
        <React.Fragment>
            <p>Anyone can see this paragraph.</p>
            {isAuthenticated && (
                <p>At least one account is signed in!</p>
            )}
            {!isAuthenticated && (
                <p>No users are signed in!</p>
            )}
        </React.Fragment>
    );
}
```

### コンポーネントの保護

認証されたユーザーにのみ表示するコンポーネントがある場合は、上記のいずれかの方法を使用できます。 しかし、ユーザーがまだ認証されていない場合にログインを自動的に呼び出す場合はどうでしょうか。 `@azure/msal-react` は、 `MsalAuthenticationTemplate` または `useMsalAuthentication` フックでこれを行う 2 つの方法を提供します。

#### `MsalAuthenticationTemplate` コンポーネント

`MsalAuthenticationTemplate` コンポーネントは、ユーザーが認証されている場合はその子要素をレンダリングし、そうでない場合はユーザーをサインインさせようとします。 使用する対話の種類 (リダイレクトまたはポップアップ) と、必要に応じて、ログイン API に渡す [要求オブジェクト](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/request-response-object.md) 、認証の進行中に表示するコンポーネント、またはエラーが発生した場合に表示するコンポーネントを指定するだけです。

この実際の例は、 ページのいずれかの`/profile`で確認できます。

```javascript
import React from "react";
import { MsalAuthenticationTemplate } from "@azure/msal-react";
import { InteractionType } from "@azure/msal-browser";

function ErrorComponent({error}) {
    return <p>An Error Occurred: {error}</p>;
}

function LoadingComponent() {
    return <p>Authentication in progress...</p>;
}

export function Example() {
    const authRequest = {
        scopes: ["openid", "profile"]
    };

    return (
        // authenticationRequest, errorComponent and loadingComponent props are optional
        <MsalAuthenticationTemplate 
            interactionType={InteractionType.Popup} 
            authenticationRequest={authRequest} 
            errorComponent={ErrorComponent} 
            loadingComponent={LoadingComponent}
        >
            <p>At least one account is signed in!</p>
        </MsalAuthenticationTemplate>
      )
};
```

#### `useMsalAuthentication` フック

`useMsalAuthentication` フックは、まずユーザーがサインインしているかどうかを確認してから、サインインしたユーザーがいない場合にユーザーのサインインを試みます。 使用する対話の種類 (リダイレクトまたはポップアップ) を指定する必要があります。 ログイン操作の結果、発生したエラー、再試行する必要がある場合に使用できるログイン関数が返されます。

このフックの詳細については、 [hooks ドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/hooks#usemsalauthentication-hook)を参照してください。

```javascript
import React from 'react';
import { useMsalAuthentication } from "@azure/msal-react";
import { InteractionType } from '@azure/msal-browser';

export function App() {
    const {login, result, error} = useMsalAuthentication(InteractionType.Popup);

    return (
        <React.Fragment>
            <p>Anyone can see this paragraph.</p>
            <AuthenticatedTemplate>
                <p>At least one account is signed in!</p>
            </AuthenticatedTemplate>
            <UnauthenticatedTemplate>
                <p>No users are signed in!</p>
            </UnauthenticatedTemplate>
        </React.Fragment>
    );
}
```

### によって提供されるログイン API を使用してユーザーにサインインする `@azure/msal-browser`

サインインを呼び出すもう 1 つの方法は、コンテキスト内の`@azure/msal-browser` インスタンスから直接`PublicClientApplication` API を使用することです。 コンテキストからインスタンスにアクセスする方法は 3 つあります。

#### `useMsal` フック

`PublicClientApplication` インスタンスを返すフック、現在サインインしているすべてのアカウントの配列、および現在の msal の動作を示す`inProgress`値。

このフックの詳細については、 [hooks ドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/hooks#usemsal-hook)を参照してください。

```javascript
import React from 'react';
import { useMsal } from "@azure/msal-react";

export function App() {
    const { instance, accounts, inProgress } = useMsal();

    if (accounts.length > 0) {
        return <span>There are currently {accounts.length} users signed in!</span>
    } else if (inProgress === "login") {
        return <span>Login is currently in progress!</span>
    } else {
        return (
            <>
                <span>There are currently no users signed in!</span>
                <button onClick={() => instance.loginPopup()}>Login</button>
            </>
        );
    }
}
```

#### 生のコンテキストの利用

クラス コンポーネントを使用していて、フックを使用できない場合は、 `MsalContext`を介して生の msal コンテキストを使用できます。 クラス コンポーネントでの `@azure/msal-react` の使用の詳細 [については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/class-components)。

```javascript
import React from "react";
import { MsalContext } from "@azure/msal-react";

class App extends React.Component {
    static contextType = MsalContext;

    render() {
        if (this.context.accounts.length > 0) {
            return <span>There are currently {this.context.accounts.length} users signed in!</span>
        } else if (this.context.inProgress === "login") {
            return <span>Login is currently in progress!</span>
        } else {
            return (
                <>
                    <span>There are currently no users signed in!</span>
                    <button onClick={() => this.context.instance.loginPopup()}>Login</button>
                </>
            );
        }
    }
}
```

#### コンポーネントを `withMsal` 上位コンポーネントでラップする

クラス コンポーネントと関数コンポーネントの両方で MSAL コンテキストを使用するもう 1 つの方法は、コンポーネントを `withMsal` HOC でラップし、コンポーネントのプロパティにコンテキストを挿入することです。

```javascript
import React from "react";
import { withMsal } from "@azure/msal-react";

class LoginButton extends React.Component {
    render() {
        const isAuthenticated = this.props.msalContext.accounts.length > 0;
        const msalInstance = this.props.msalContext.instance;
        if (isAuthenticated) {
            return <button onClick={() => msalInstance.logout()}>Logout</button>    
        } else {
            return <button onClick={() => msalInstance.loginPopup()}>Login</button>
        }
    }
}

export default YourWrappedComponent = withMsal(LoginButton);
```

### アクセス トークンの取得

API にアクセスするためにアクセス トークンが必要になるたびに、`acquireTokenSilent` オブジェクトで`PublicClientApplication` API を呼び出することをお勧めします。 これは、前のセクションで説明した方法と同様に実行できます。

```javascript
import React, { useState, useEffect } from "react"
import { useMsal, useAccount } from "@azure/msal-react";

export function App() {
    const { instance, accounts, inProgress } = useMsal();
    const account = useAccount(accounts[0] || {});
    const [apiData, setApiData] = useState(null);

    useEffect(() => {
        if (account) {
            instance.acquireTokenSilent({
                scopes: ["User.Read"],
                account: account
            }).then((response) => {
                if(response) {
                    callMsGraph(response.accessToken).then((result) => setApiData(result));
                }
            });
        }
    }, [account, instance]);

    if (accounts.length > 0) {
        return (
            <>
                <span>There are currently {accounts.length} users signed in!</span>
                {apiData && (<span>Data retreived from API: {JSON.stringify(apiData)}</span>)}
            </>
        );
    } else if (inProgress === "login") {
        return <span>Login is currently in progress!</span>
    } else {
        return <span>There are currently no users signed in!</span>
    }
}
```

#### React コンポーネントの外部でアクセス トークンを取得する

React コンポーネントの外部でアクセス トークンが必要な場合は、`acquireTokenSilent`で`PublicClientApplication`関数を直接呼び出すことができます。 コンテキスト内のコンポーネントが正しく更新されない可能性があるため、 `MsalProvider` によって提供される react コンテキストの外部でユーザーの認証状態 (ログイン、ログアウト) を変更する関数を呼び出すことはお勧めしません。

トークンを取得する前に、ユーザーがサインインする必要があることに注意してください。

```javascript
import { PublicClientApplication } from "@azure/msal-browser";

// This should be the same instance you pass to MsalProvider
const msalInstance = new PublicClientApplication(config);

const acquireAccessToken = async (msalInstance) => {
    const activeAccount = msalInstance.getActiveAccount(); // This will only return a non-null value if you have logic somewhere else that calls the setActiveAccount API
    const accounts = msalInstance.getAllAccounts();

    if (!activeAccount && accounts.length === 0) {
        /*
        * User is not signed in. Throw error or wait for user to login.
        * Do not attempt to log a user in outside of the context of MsalProvider
        */   
    }
    const request = {
        scopes: ["User.Read"],
        account: activeAccount || accounts[0]
    };

    const authResult = await msalInstance.acquireTokenSilent(request);

    return authResult.accessToken
};
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/react/hooks"} -->
## MSAL React のフック - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/hooks
- Service: msal / msal-react
- Article date: 2025-05-21
- Summary: MSAL React フックを使用して認証状態を管理し、認証と承認フローを実行する方法について説明します。

MSAL React のフックは、機能コンポーネント内で MSAL 機能と React 状態およびライフサイクル メソッドを使用できる関数です。 主なフックは、 `useAccount`、 `useIsAuthenticated`、 `useMsal`、および `useMsalAuthentication`です。 この記事では、これらの各フックの使用方法について説明します。

### `useAccount` フック

`useAccount` フックは、`accountIdentifier` パラメーターを受け取り、サインインしている場合はそのアカウントの`AccountInfo` オブジェクトを返し、サインインしていない場合は`null`します。 アカウント識別子が指定されていない場合、現在 [のアクティブなアカウント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/accounts#active-account-apis) が返されます。 `AccountInfo` の`@azure/msal-browser` ドキュメントで返される オブジェクトの詳細を確認できます。

```javascript
const accountIdentifier = {
    localAccountId: "example-local-account-identifier",
    homeAccountId: "example-home-account-identifier"
    username: "example-username" // We do not recommend relying only on username
}

const accountInfo = useAccount(accountIdentifier);
```

### `useIsAuthenticated` フック

`useIsAuthenticated` フックは、アカウントがサインインしているかどうかを示すブール値を返します。 必要に応じて、特定のアカウントがサインインしているかどうかを知る必要がある場合に指定できる `accountIdentifier` オブジェクトを受け入れます。

#### アカウントが現在サインインしているかどうかを確認する

次のスニペットでは、`useIsAuthenticated` パッケージの`@azure/msal-react` フックを使用します。 その後、コンポーネントは、ユーザーがサインインしているかどうかに基づいて、条件付きでメッセージをレンダリングします。

```javascript
import React from 'react';
import { useIsAuthenticated } from "@azure/msal-react";

export function App() {
    const isAuthenticated = useIsAuthenticated();

    return (
        <React.Fragment>
            <p>Anyone can see this paragraph.</p>
            {isAuthenticated && (
                <p>At least one account is signed in!</p>
            )}
            {!isAuthenticated && (
                <p>No users are signed in!</p>
            )}
        </React.Fragment>
    );
}
```

#### 特定のユーザーがサインインしているかどうかを判断する

次のスニペットでは、`useIsAuthenticated` パッケージの`@azure/msal-react` フックを使用して、特定のユーザーがサインインしているかどうかを判断します。

```javascript
import React from 'react';
import { useIsAuthenticated } from "@azure/msal-react";

export function App() {
    const accountIdentifiers = {
        localAccountId: "example-local-account-identifier",
        homeAccountId: "example-home-account-identifier",
        username: "example-username"
    }

    const isAuthenticated = useIsAuthenticated(accountIdentifiers);

    return (
        <React.Fragment>
            <p>Anyone can see this paragraph.</p>
            {isAuthenticated && (
                <p>User with specified localAccountId is signed in!</p>
            )}
            {!isAuthenticated && (
                <p>User with specified localAccountId is not signed in!</p>
            )}
        </React.Fragment>
    );
}
```

### `useMsal` フック

`useMsal` フックはコンテキストを返します。 これは、 `PublicClientApplication` インスタンスにアクセスする必要がある場合、現在サインインしているアカウントの一覧、またはログインまたはその他の操作が現在進行中かどうかを知る必要がある場合に使用できます。

注: `accounts`によって返される`useMsal`値は、アカウントが追加または削除された場合にのみ更新され、要求が更新された場合は更新されません。 現在のユーザーの更新された要求にアクセスする必要がある場合は、代わりに `useAccount` フックまたは呼び出し `acquireTokenSilent` を使用します。

```javascript
import { useState, useEffect } from "react";
import { useMsal } from "@azure/msal-react";
import { InteractionStatus } from "@azure/msal-browser";

const { instance, accounts, inProgress } = useMsal();
const [loading, setLoading] = useState(false);
const [apiData, setApiData] = useState(null);

useEffect(() => {
    if (!loading && inProgress === InteractionStatus.None && accounts.length > 0) {
        if (apiData) {
            // Skip data refresh if already set - adjust logic for your specific use case
            return;
        }

        const tokenRequest = {
            account: accounts[0], // This is an example - Select account based on your app's requirements
            scopes: ["User.Read"]
        }

        // Acquire an access token
        instance.acquireTokenSilent(tokenRequest).then((response) => {
            // Call your API with the access token and return the data you need to save in state
            callApi(response.accessToken).then((data) => {
                setApiData(data);
                setLoading(false);
            });
        }).catch(async (e) => {
            // Catch interaction_required errors and call interactive method to resolve
            if (e instanceof InteractionRequiredAuthError) {
                await instance.acquireTokenRedirect(tokenRequest);
            }

            throw e;
        });
    }
}, [inProgress, accounts, instance, loading, apiData]);

if (loading || inProgress === InteractionStatus.Login) {
    // Render loading component
} else if (apiData) {
    // Render content that depends on data from your API
}
```

### `useMsalAuthentication` フック

`useMsalAuthentication` フックは、ユーザーがまだサインインしていない場合はログインを開始し、それ以外の場合はトークンの取得を試みます。

#### 入力パラメーター

`useMsalAuthentication` フックには、いくつかの異なる入力パラメーターを指定できます。

- [interactionType](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/interactiontype) - (None、Popup、Redirect、または Silent) は、対話が必要な場合にトークンまたはログインを取得する方法を指定します (サイレント オプションには、以下で説明する追加の考慮事項があることに注意してください)。
- [request オブジェクト](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/request-response-object) - (省略可能) ログインまたはトークン取得呼び出しで使用される追加のパラメーターを指定します
- [accountIdentifiers](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-react/accountidentifiers) - オブジェクトは、ログインまたはトークンを取得する必要があるユーザーをフックに通知するために使用されます。

#### リターン プロパティ

- [result](https://azuread.github.io/microsoft-authentication-library-for-js/ref/types/_azure_msal_browser.AuthenticationResult.html) - 最後に成功したログインまたはトークンの取得の結果。 このフックは、1 回だけ自動的にログインまたはトークンを取得しようとします。 必要に応じ、 `login` または `acquireToken` 関数を呼び出してこの値を更新するのは、アプリケーションの責任です。
- [error](https://azuread.github.io/microsoft-authentication-library-for-js/ref/classes/_azure_msal_browser.AuthError.html) - ログインまたはトークンの取得中にエラーが発生した場合、このプロパティにはエラーに関する情報が含まれます。 このフックによって返される `login` または `acquireToken` 関数を使用して再試行できます。 `error` プロパティは、次回成功したログインまたはトークンの取得時にクリアされます。
- `login` - 失敗したログインを再試行するために使用できる関数。 `result`プロパティと`error`プロパティが更新されます。
- `acquireToken` - 保護された API を呼び出す前に新しいアクセス トークンを取得するために使用できる関数。 `result`プロパティと`error`プロパティが更新されます。

"サイレント" 対話の種類を渡すと、非表示の iframe を開き、Microsoft Entra IDで既存のセッションを再利用しようとする`ssoSilent`が呼び出されます。 これは、Safari などのサード パーティの Cookie をブロックするブラウザーでは機能しません。 さらに、"Silent" 型を使用する場合は、要求オブジェクトが必要です。 ユーザーのサインイン情報が既にある場合は、 `loginHint` または省略可能なパラメーター `sid` 渡して、特定のアカウントにサインインできます。 注: ユーザーのセッションに関する情報を提供せずにを使用する場合は、`ssoSilent`があります。

#### `ssoSilent` 例

サイレントを使用する場合は、エラーをキャッチし、フォールバックとして対話型ログインを試みる必要があります。

```javascript
import React, { useEffect } from 'react';

import { AuthenticatedTemplate, UnauthenticatedTemplate, useMsal, useMsalAuthentication } from "@azure/msal-react";
import { InteractionType, InteractionRequiredAuthError } from '@azure/msal-browser';

function App() {
    const request = {
        loginHint: "name@example.com",
        scopes: ["User.Read"]
    }
    const { login, result, error } = useMsalAuthentication(InteractionType.Silent, request);

    useEffect(() => {
        if (error instanceof InteractionRequiredAuthError) {
            login(InteractionType.Popup, request);
        }
    }, [error]);

    const { accounts } = useMsal();

    return (
        <React.Fragment>
            <p>Anyone can see this paragraph.</p>
            <AuthenticatedTemplate>
                <p>Signed in as: {accounts[0]?.username}</p>
            </AuthenticatedTemplate>
            <UnauthenticatedTemplate>
                <p>No users are signed in!</p>
            </UnauthenticatedTemplate>
        </React.Fragment>
    );
}

export default App;
```

#### 特定のユーザーの例

特定のユーザーがサインインしていることを確認する場合は、 `accountIdentifiers` オブジェクトを指定します。

```javascript
import React from 'react';
import { useMsalAuthentication } from "@azure/msal-react";
import { InteractionType } from '@azure/msal-browser';

export function App() {
    const accountIdentifiers = {
        username: "example-username"
    }
    const request = {
        loginHint: "example-username",
        scopes: ["User.Read"]
    }
    const { login, result, error } = useMsalAuthentication(InteractionType.Popup, request, accountIdentifiers);

    return (
        <React.Fragment>
            <p>Anyone can see this paragraph.</p>
            <AuthenticatedTemplate username="example-username">
                <p>Example user is signed in!</p>
            </AuthenticatedTemplate>
            <UnauthenticatedTemplate username="example-username">
                <p>Example user is not signed in!</p>
            </UnauthenticatedTemplate>
        </React.Fragment>
    );
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/react/migration-guide"} -->
## MSAL v1 から MSAL React および MSAL Browser への移行ガイド - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/migration-guide
- Service: msal / msal-react
- Article date: 2025-05-21
- Summary: msal.js v1 から MSAL React および MSAL Browser に移行する方法について説明します。 このガイドでは、アプリの登録、インストール、初期化、コンポーネントの保護、アクセス トークンの取得、ID トークンの取得、redux ストア統合の更新、イベントへの対応について説明します。

この記事では、MSAL v1 から `@azure/msal-react` および `@azure/msal-browser` への移行の概要について説明します。 PKCE と条件付きアクセスを使用した承認コード フローを使用して、パフォーマンスを向上させ、セキュリティを向上させるために移行することをお勧めします。 さらに、シングル ページ アプリケーションのサポートが向上しています。

### Prerequisites

- アクティブなサブスクリプションを持つ Azure アカウント。 [無料でアカウントを作成する](https://azure.microsoft.com/free/)
- Microsoft Entra テナントに登録されている既存のアプリケーション。

### アプリの登録の更新

`@azure/msal-react` ライブラリは、PKCE を使用して`@azure/msal-browser`を実装するのラッパーです。 これは、 [暗黙的フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow)を実装する MSAL v1 ライブラリからの重要な更新です。

新しいアプリの登録を作成するか、既存のアプリを更新して、新しい `redirectUri` の種類 "SPA" を使用する必要があります。 詳細については、「 [シングルページ アプリケーション: アプリの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-app-registration#redirect-uri-msaljs-20-with-auth-code-flow) 」を参照してください。

### `@azure/msal-react`のインストールと`@azure/msal-browser`

`@azure/msal-react`とそのピア依存関係`@azure/msal-browser`の両方を npm からインストールできます。 古い MSAL パッケージをアンインストールすることが重要です。 ターミナルを開き、次のコマンドを実行します。

```console
npm uninstall msal
npm install @azure/msal-react @azure/msal-browser
```

### `react-aad-msal` のアップグレード

アプリで現在認証[に React Microsoft Entra MSAL](https://www.npmjs.com/package/react-aad-msal) を使用していて、このセクション`@azure/msal-react`に移行しようとしている場合は、2 つのライブラリの違いと、行う必要がある変更の一部について説明します。 React Microsoft Entra MSAL はサード パーティ製のライブラリであり、MSAL React は一から構築されており、MSAL React でカバーされていない、またはサポートされていないエッジ ケースがある場合があります。

`react-aad-msal`ではサポートされていない`@azure/msal-react`でサポートされる機能を次に示します。

- 保護されたコンポーネントをレンダリングする前に IdToken の有効期限を確認する & 期限切れの IdToken の自動更新
- Redux ストアを標準でサポート（代替案は以下）

`react-aad-msal`では可能でも、`@azure/msal-react`ではできなくなったその他のケースについては、[microsoft-authentication-library-for-js](https://github.com/AzureAD/microsoft-authentication-library-for-js/issues/new/choose) の GitHub リポジトリで Issue を作成してください。

#### 初期化

`react-aad-msal`では、後で`MsalAuthProvider` コンポーネントに渡される`AzureAD` オブジェクトを作成して、MSAL インスタンスを初期化します。

```javascript
import { MsalAuthProvider } from "react-aad-msal";

const authProvider = new MsalAuthProvider(config, authenticationParameters, options);
```

`@azure/msal-react`では、`PublicClientApplication`からエクスポートされた`@azure/msal-browser`を使用して MSAL インスタンスを初期化し、`MsalProvider`からエクスポートされた`@azure/msal-react` コンポーネントに渡します。 構成オプションは、 `msal` と `@azure/msal-browser`の間でほぼ似ていますが、最新の構成オプションについては [構成の種類](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/configuration) を参照できます。

`authenticationParameters`で使用される`options`パラメーターと`react-aad-msal` パラメーターは`@azure/msal-react`では使用されませんが、個々のコンポーネントでも同様の機能を実現できます。 これについては、このドキュメントの後半で説明します。

`@azure/msal-react` では [React Context API](https://reactjs.org/docs/context.html) を使用して、コンポーネントツリー全体で `PublicClientApplication` と認証状態を利用できるようにします。

```javascript
import { PublicClientApplication } from "@azure/msal-browser";
import { MsalProvider } from "@azure/msal-react";

const pca = new PublicClientApplication(config);

function App() {
    return (
        <MsalProvider instance={pca}>
            <YourAppComponents />
        </MsalProvider>
    );
}
```

`MsalProvider` コンポーネントに関する一般的な注意事項:

- `@azure/msal-react`によって公開される認証状態またはフック/コンポーネントへのアクセスを必要とするすべてのコンポーネントは、コンポーネント ツリーの上位に`MsalProvider`する必要があるため、`MsalProvider`可能な限りルートの近くにレンダリングすることをお勧めします。
- アプリでは、特定のページに 1 つ以上の `MsalProvider` コンポーネントをレンダリングしないでください。
- 再レンダリングの可能性があるため、コンポーネント内で `PublicClientApplication` を初期化することはお勧めしません

#### コンポーネントの保護

`react-aad-msal` コンポーネントは、`AzureAD` コンポーネントまたは `withAuthentication` HOC を使用して保護されます。これは内部で `AzureAD` を使用してコンポーネントをラップします。 `AzureAD` コンポーネントは、ユーザーが認証された場合にのみ子コンポーネントをレンダリングし、ユーザーが認証されていない場合は必要に応じてログインを開始します。 ログインに使用するオプション (スコープ、ポップアップやリダイレクトのどちらを使用するかなど) は、 `authProvider` prop を作成するときに先に指定します。

```javascript
import { MsalAuthProvider } from "react-aad-msal";

const authProvider = new MsalAuthProvider(config, authenticationParameters, options);

function App() {
    return (
        <AzureAD provider={authProvider} forceLogin={true}>
            <span>Only authenticated users can see me.</span>
        </AzureAD>
    );
}
```

`@azure/msal-react`一方、開発者は、誰に表示するかをより詳細に制御できます。

- `AuthenticatedTemplate` コンポーネントは、ユーザーが認証された場合に子をレンダリングします
- `UnauthenticatedTemplate` コンポーネントは、ユーザーが認証されていない場合に子をレンダリングします
- `MsalAuthenticationTemplate` コンポーネントは、ユーザーが認証されていない場合は自動的にログインを開始し、ユーザーが認証されると子をレンダリングします。

```javascript
import { PublicClientApplication, InteractionType } from "@azure/msal-browser";
import { MsalProvider, AuthenticatedTemplate, UnauthenticatedTemplate, MsalAuthenticationTemplate } from "@azure/msal-react";

const pca = new PublicClientApplication(config);

function App() {
    return (
        <MsalProvider instance={pca}>
            <AuthenticatedTemplate>
                <span>Only authenticated users can see me.</span>
            </AuthenticatedTemplate>
            <UnauthenticatedTemplate>
                <span>Only unauthenticated users can see me.</span>
            </UnauthenticatedTemplate>
            <MsalAuthenticationTemplate interactionType={InteractionType.Popup} authenticationRequest={request}>
                <span>Only authenticated users can see me. Unauthenticated users will get a popup asking them to login first.</span>
            </MsalAuthenticationTemplate>
        </MsalProvider>
    );
}
```

さらに、フックベースのアプローチを採用したい場合は、`@azure/msal-react` には同様の結果を実現するために使用できるフックがいくつか用意されています。 これらは基本的な例にすぎません。詳細については、 [MSAL React フック](https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/hooks) を参照してください。

```javascript
import { PublicClientApplication, InteractionType } from "@azure/msal-browser";
import { MsalProvider, useIsAuthenticated, useMsalAuthentication } from "@azure/msal-react";

const pca = new PublicClientApplication(config);

function App() {
    return (
        <MsalProvider instance={pca}>
            <ExampleComponent />
        </MsalProvider>
    );
}

function ExampleComponent() {
    const isAuthenticated = useIsAuthenticated();
    const { error } = useMsalAuthentication(InteractionType.Popup, request); // Will initiate a popup login if user is unauthenticated

    if (isAuthenticated) {
        return <span>Only authenticated users can see me.</span>
    } else if (error) {
        return <span>An error occurred during login!</span>
    } else {
        return <span>Only unauthenticated users can see me.</span>
    }
}
```

#### アクセス トークンの取得

`react-aad-msal` は、API を呼び出す前にアクセス トークンを取得するために使用できる `getAccessToken` メソッドを公開します。

```javascript
import { MsalAuthProvider } from "react-aad-msal";

const authProvider = new MsalAuthProvider(config, authenticationParameters, options);
const accessToken = authProvider.getAccessToken();
```

`@azure/msal-react`と`@azure/msal-browser`を使用する場合は、`acquireTokenSilent` インスタンスで`PublicClientApplication`を呼び出します。

`MsalProvider`の下に存在するコンポーネントまたはフック内のアクセス トークンを取得する必要がある場合は、`useMsal` フックを使用して、必要なオブジェクトを取得できます。

```javascript
import { useState } from "react";
import { useMsal } from "@azure/msal-react";
import { InteractionRequiredAuthError } from "@azure/msal-browser";

function useAccessToken() {
    const { instance, accounts } = useMsal();
    const [accessToken, setAccessToken] = useState(null);

    if (accounts.length > 0) {
        const request = {
            scopes: ["User.Read"],
            account: accounts[0]
        };
        instance.acquireTokenSilent(request).then(response => {
            setAccessToken(response.accessToken);
        }).catch(error => {
            // acquireTokenSilent can fail for a number of reasons, fallback to interaction
            if (error instanceof InteractionRequiredAuthError) {
                instance.acquireTokenPopup(request).then(response => {
                    setAccessToken(response.accessToken);
                });
            }
        });
    }

    return accessToken;
}
```

`MsalProvider`のコンテキスト外でアクセス トークンを取得する必要がある場合は、`PublicClientApplication` インスタンスを直接使用し、`getAllAccounts()`を呼び出してアカウント オブジェクトを取得できます。

Important

`MsalProvider`のコンテキスト外でのみサイレント トークンの取得を試みます。 `MsalProvider`のコンテキスト外で対話型メソッド (リダイレクトまたはポップアップ) を呼び出さないでください。

次の例は、デモンストレーション目的での `PublicClientApplication` の初期化を示しています。 `PublicClientApplication` は、ページ読み込みごとに 1 回だけ初期化する必要があり、ここで `MsalProvider`に指定したのと同じインスタンスを使用する必要があります。

```javascript
import { PublicClientApplication } from "@azure/msal-browser";

const pca = new PublicClientApplication(config);
const accounts = pca.getAllAccounts();

async function getAccessToken() {
    if (accounts.length > 0) {
        const request = {
            scopes: ["User.Read"],
            account: accounts[0]
        }
        const accessToken = await pca.acquireTokenSilent(request).then((response) => {
            return response.accessToken;
        }).catch(error => {
            // Do not fallback to interaction when running outside the context of MsalProvider. Interaction should always be done inside context.
            console.log(error);
            return null;
        });

        return accessToken;
    }

    return null;
}
```

#### ID トークンの取得

`react-aad-msal` idToken を取得または更新するために `getIdToken` 関数を公開しました。

```javascript
import { MsalAuthProvider } from "react-aad-msal";

const authProvider = new MsalAuthProvider(config, authenticationParameters, options);
const token = await authProvider.getIdToken();
const idToken = token.idToken.rawIdToken;
```

idToken を取得するために、 `clientId` を唯一のスコープとして要求するパターンにも精通している場合があります。 これは、 `@azure/msal-browser`でサポートされているパターンではなくなりました。

`@azure/msal-react`および`@azure/msal-browser`では、すべてのトークン呼び出しでアクセス トークンと ID トークンの両方が返され、すべてのアクセス トークンの更新でも ID トークンが更新されます。

`MsalProvider`の下に存在するコンポーネントまたはフック内で ID トークンを取得する必要がある場合は、`useMsal` フックを使用して、必要なオブジェクトを取得できます。

```javascript
import { useState } from "react";
import { useMsal } from "@azure/msal-react";

function useIdToken() {
    const { instance, accounts } = useMsal();
    const [idToken, setIdToken] = useState(null);

    if (accounts.length > 0) {
        const request = {
            scopes: ["openid"],
            account: accounts[0]
        };
        instance.acquireTokenSilent(request).then(response => {
            setIdToken(response.idToken);
        }).catch(error => {
            // acquireTokenSilent can fail for a number of reasons, fallback to interaction
            if (error instanceof InteractionRequiredAuthError) {
                instance.acquireTokenPopup(request).then(response => {
                    setIdToken(response.idToken);
                });
            }
        });
    }

    return idToken;
}
```

`MsalProvider`のコンテキスト外で ID トークンを取得する必要がある場合は、`PublicClientApplication` インスタンスを直接使用し、`getAllAccounts()`を呼び出してアカウント オブジェクトを取得できます。

Important

`MsalProvider`のコンテキスト外でのみサイレント トークンの取得を試みます。 `MsalProvider`のコンテキスト外で対話型メソッド (リダイレクトまたはポップアップ) を呼び出さないでください。

次の例は、デモンストレーション目的での `PublicClientApplication` の初期化を示しています。 `PublicClientApplication` は、ページ読み込みごとに 1 回だけ初期化する必要があり、ここで `MsalProvider`に指定したのと同じインスタンスを使用する必要があります。

```javascript
import { PublicClientApplication } from "@azure/msal-browser";

const pca = new PublicClientApplication(config);
const accounts = pca.getAllAccounts();

async function getIdToken() {
    if (accounts.length > 0) {
        const request = {
            scopes: ["openid"],
            account: accounts[0]
        }
        const idToken = await pca.acquireTokenSilent(request).then((response) => {
            return response.idToken;
        }).catch (error => {
            // Do not fallback to interaction when running outside the context of MsalProvider. Interaction should always be done inside context.
            console.log(error);
            return null;
        });

        return idToken
    }

    return null;
}
```

#### redux ストア統合の更新/イベントへの対応

`react-aad-msal` ログインやログアウトなどのイベントが発生したときにアクションをディスパッチすることで、redux ストアとのすぐに統合できます。 `@azure/msal-react`ではこの機能は提供されませんが、同様の機能は、によって公開される`@azure/msal-browser` を使用して実現できます。

イベントがブロードキャストされるたびに呼び出されるイベント コールバックを登録できます (例: `LOGIN_SUCCESS`)。 コールバック関数は、イベントを検査し、ペイロードを使用して何かを行うことができます。 既存の redux ストアを引き続き使用する場合は、ストアにアクションをディスパッチするイベント コールバックを登録できます。

```javascript
import { PublicClientApplication, EventType } from "@azure/msal-browser";
import { store } from "your-redux-store-implementation";

const msalInstance = new PublicClientApplication(config);

const callbackId = msalInstance.addEventCallback((message: EventMessage) => {
    if (message.eventType === EventType.LOGIN_SUCCESS) {
        store.dispatchAction({type: "AAD_LOGIN_SUCCESS", payload: message.payload});
    }
});
```

ペイロードは、 `msal` v1 と `@azure/msal-browser` で異なる場合があるため、アプリケーションが特定のフィールドまたはオブジェクトの形状に依存している場合は、いくつかの調整が必要になる場合があります。 Typedoc には、 [イベントの種類](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/eventtype) と [ペイロードの種類](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/eventpayload) の最新の一覧が含まれており、 [イベント ドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/events)で 2 つの間のマッピングを見つけることができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/react/migration-guide-v4-v5"} -->
## MSAL React v3 から v5 への移行 - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/migration-guide-v4-v5
- Service: msal / msal-react
- Article date: 2026-03-15
- Summary: React アプリケーションを MSAL React v3 から v5 に移行する方法 (React 19 の要件、CRA から Vite への移行、InteractionStatus の変更など) について説明します。

Note

MSAL React v4 リリースはありません。 パッケージバージョンは、他の MSAL.js ライブラリとバージョン管理 `msal-react` 合わせるために、v3 から v5 に直接インクリメントされました。 個別の v4 機能セットは存在しません。

ブラウザーのサポートとその他の重要な変更については、 [MSAL Browser v4-v5 移行ガイド](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v4-migration) を参照してください。

### 移行パス

- **v3 -&gt; v5**: このガイドに従い、 [MSAL Browser v4-v5 移行ガイド](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v4-migration) (特にリダイレクト ブリッジのセットアップ) を適用します。
- **v1/v2 -&gt; v5**: v1 -&gt; v2 および v2 -&gt; v3 の更新プログラムは、ほとんどのアプリに対してのみピア依存関係バージョンの更新でした。 最初に v3 に移動し、次に、このドキュメントの v3 -&gt; v5 ガイダンスとリダイレクト ブリッジのセットアップに従います。

### リダイレクトブリッジの設定（必須）

MSAL Browser v5 には、認証フロー用の専用のリダイレクト ページ/ブリッジが必要です。

[MSAL Browser v4-v5 移行ガイドの COOP セクション](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v4-migration#cross-origin-opener-policy-coop-support)を参照してください。

### 以前の React バージョンのサポートが削除されました

MSAL React v5 では、React 19.2.1 以降がサポートされています。 React 16、17、または 18 はサポートされなくなりました。

### React 18 の互換性に関するメモ

Warning

React 18 は寿命を迎えました。これが、MSAL React v5 がサポートを停止した理由です。

アプリがまだ React 18 上にある場合、ピア依存関係の制約により、 `@azure/msal-react@^5` のインストールが失敗する可能性があります。

- 一時的なインストールの回避策: `npm install --legacy-peer-deps`
- これにより、インストールと基本的なフローが一部のアプリで引き続き動作する場合がありますが、React 18 は v5 ではサポートまたは検証されていません
- レンダリング/ライフサイクルのタイミング、StrictMode の相互作用、または将来のパッチ更新プログラムに関する未テストの動作が表示される場合があります

運用ワークロードの場合は、 `@azure/msal-react@^5`に移行する前に、React を 19.2.1 以上にアップグレードします。

### React アプリの作成 (react-scripts) からの移行

React アプリの作成は非推奨となり、 `react-scripts` は React 19 をサポートしていません。 アプリで`react-scripts`を使用している場合は、にアップグレードする前に、別のビルド ツールに移行する`@azure/msal-react@^5`。

**推奨: [Vite](https://vite.dev/) に移行する**

1. `react-scripts`を削除し、Vite + React プラグインをインストールします。

    ```bash
    npm uninstall react-scripts
    npm install --save-dev vite @vitejs/plugin-react
    ```
2. `"type": "module"`に`package.json`を追加します。
3. `public/index.html`を`index.html`としてプロジェクト ルートに移動し、`%PUBLIC_URL%/`参照を`/`に置き換え、エントリ ポイント スクリプト タグを追加します。

    ```html
    <!-- Before (CRA): no script tag needed, CRA injects it -->
    <!-- After (Vite): add before </body> -->
    <script type="module" src="/src/index.jsx"></script>
    ```
4. プロジェクト ルートに `vite.config.js` を作成します。

    ```js
    import { defineConfig } from "vite";
    import react from "@vitejs/plugin-react";
    import { resolve } from "path";
    
    export default defineConfig({
        plugins: [react()],
        server: {
            port: 3000,
        },
        build: {
            rollupOptions: {
                input: {
                    main: resolve(__dirname, "index.html"),
                    redirect: resolve(__dirname, "public/redirect.html"),
                },
            },
        },
    });
    ```
5. `package.json`スクリプトを更新します。

    ```json
    "scripts": {
        "start": "vite",
        "build": "vite build",
        "preview": "vite preview"
    }
    ```
6. `process.env.REACT_APP_*`参照を`import.meta.env.VITE_*`に置き換え、それに応じて環境変数の名前を変更します (例: `REACT_APP_CLIENT_ID` → `VITE_CLIENT_ID`)。
7. `SKIP_PREFLIGHT_CHECK` ファイルから CRA 固有の環境変数 (`DISABLE_ESLINT_PLUGIN`、`.env`) を削除します。
8. React をアップグレードし、MSAL をインストールします。

    ```bash
    npm install react@^19.2.1 react-dom@^19.2.1
    npm install @azure/msal-browser@^5 @azure/msal-react@^5
    ```
9. Vite アプリの [リダイレクト ブリッジ](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/redirect-bridge#vite) を設定します。

>
> **サンプル:** 完全な Vite ベース [の例については、react-router-sample](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/react-router-sample)、 [typescript-sample](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/typescript-sample)、 [および b2c-sample](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/b2c-sample) を参照してください。

### ログアウトのバグを修正する

MSAL React v5 は、 `useMsalAuthentication` フックと `MsalAuthenticationTemplate`に影響するバグを修正しました。 ログアウトすると、ユーザーに関連付けられているすべての状態がクリアされるようになりました。

### `InteractionStatus` 変更

`InteractionStatus`: `Login`、`SsoSilent`、および`AcquireToken`が`AcquireToken`に統合されるようになりました。

#### 移行の例

アプリが以前に複数の進行中の状態を確認した場合は、統合された `AcquireToken` の状態を簡略化します。

```ts
import { InteractionStatus } from "@azure/msal-browser";

// Before (v3-style checks)
const tokenInteractionInProgress =inProgress === InteractionStatus.Login ||inProgress === InteractionStatus.SsoSilent ||inProgress === InteractionStatus.AcquireToken;

// After (v5)
const tokenInteractionInProgress =inProgress === InteractionStatus.AcquireToken;

if (!tokenInteractionInProgress) {// safe to initiate a new auth/token request
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/javascript/react/performance"} -->
## MSAL React のパフォーマンス - Microsoft Authentication Library for JavaScript

- Source: https://learn.microsoft.com/ja-jp/entra/msal/javascript/react/performance
- Service: msal / msal-react
- Article date: 2025-05-21
- Summary: クライアント側ナビゲーションにルーターのナビゲーション機能を使用するように @azure/msal-react を構成する方法について説明します

### クライアント側ナビゲーションにルーターのナビゲート機能を使用するように `@azure/msal-react` を構成する方法

既定では、MSAL.js アプリケーション内の 1 つのページから別のページに移動する必要がある場合は、 `window.location`再割り当てされ、フレーム全体がもう一方のページにリダイレクトされ、アプリケーションが再レンダリングされます。 ルーターを使用している場合は、多くのルーターが "クライアント側" ナビゲーションを実行し、再レンダリングする必要があるページの部分のみを再レンダリングするために使用できるメソッドを提供しているため、これは望ましくない可能性があります。

現在、MSAL.js がアプリケーション内のあるページから別のページに移動するシナリオがあります。 アプリケーションで次 **のすべてを** 実行している場合は、引き続きお読みください。

- アプリケーションがポップアップ フローではなくリダイレクト フローを使用してログインしている
- `PublicClientApplication` が `auth.navigateToLoginRequestUrl: true` で構成されている (既定)
- アプリケーションには、共有の`redirectUri`を使用して`loginRedirect`/`acquireTokenRedirect`を呼び出す可能性があるページがあります。つまり、`http://localhost` を redirectUri として使用して、`http://localhost/protected` から `loginRedirect` を呼び出します。

アプリケーションで上記のすべての処理を行っている場合は、`INavigationClient`の独自の実装を作成し、`setNavigationClient`をレンダリングする前に`PublicClientApplication`インスタンスで`MsalProvider`を呼び出すことによって、Msal が使用するメソッドをオーバーライドできます。

**注:**`MsalProvider` コンポーネントの上に`Route`レンダリングし、`navigateInternal`関数が`false`を返すようにすることをお勧めします。 `navigateInternal`が false を返すと、トークンはナビゲーションの直後に処理されます。 ナビゲーションの結果として `MsalProvider` が再レンダリングされた場合、 `navigateInternal` 関数は `true` を返して、トークンが再レンダリングの一部として処理されるようにする必要があります。

### 実装例

各ルーターには、クライアント側のナビゲーションを実行するための独自の方法があり、メソッドを公開する方法によっては、この機能をサポートするためにアプリケーションをリファクタリングする必要がある場合があります。 次の例では、 `react-router-dom`にこれを実装する方法を示します。 [react-router-dom](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/react-router-sample)、 [Next.js](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/nextjs-sample)、[Gatsby](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-react-samples/gatsby-sample) 用にこれを実装する完全なサンプル アプリを見つけることができます。

上記のサンプルでは、 `react-router-dom` v6 を使用します。 代わりに `react-router-dom` v5 を使用する場合は、 [react-router-sample](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/samples/msal-react-samples/react-router-sample/src/App.js) を参照してください。

#### INavigationClient の実装

```javascript
import { NavigationClient } from "@azure/msal-browser";

/**
 * Extending the default NavigationClient allows you to overwrite just navigateInternal while continuing to use the default navigateExternal function
 * If you would like to overwrite both you can implement INavigationClient directly instead
 */
class CustomNavigationClient extends NavigationClient{
    constructor(navigate) {
        super();
        this.navigate = navigate // Passed in from useNavigate hook provided by react-router-dom;
    }
    
    // This function will be called anytime msal needs to navigate from one page in your application to another
    async navigateInternal(url, options) {
        // url will be absolute, you will need to parse out the relative path to provide to the history API
        const relativePath = url.replace(window.location.origin, '');
        if (options.noHistory) {
            this.navigate(relativePath, {replace: true});
        } else {
            this.navigate(relativePath);
        }

        return false;
    }
}
```

#### カスタム NavigationClient を `@azure/msal-browser` に提供する

```javascript
import { MsalProvider } from "@azure/msal-react";
import { BrowserRouter as Router , Routes, Route, useNavigate } from "react-router-dom";

function App({ msalInstance }) {
    // It's important that the Router component is above the Example component because you'll need to use the useHistory hook before rendering MsalProvider
    return (
        <Router>
            <Example msalInstance={msalInstance}/>
        </Router>
    );
};

function Example({ msalInstance }) {
    const navigate = useNavigate();
    const navigationClient = new CustomNavigationClient(navigate);
    msalInstance.setNavigationClient(navigationClient);

    return (
        <MsalProvider instance={msalInstance}>
            <Routes>
                <Route path="/protected" element={<ProtectedRoute />} />
                <Route path="/" element={<Home />} />
            </Routes>
        </MsalProvider>
    )
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/msal-acquire-cache-tokens"} -->
## Microsoft Authentication Library (MSAL) を使用してトークンを取得しキャッシュする

- Source: https://learn.microsoft.com/ja-jp/entra/msal/msal-acquire-cache-tokens
- Service: msal
- Article date: 2024-02-27
- Summary: MSAL を使用したトークンの取得とキャッシュについて説明します。

[アクセス トークンを](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/access-tokens) 使用すると、クライアントは Azure によって保護された Web API を安全に呼び出すことができます。 Microsoft Authentication Library (MSAL) を使用してトークンを取得するには、いくつかの方法があります。 Web ブラウザーを使用したユーザー操作が必要なものもあれば、ユーザーの操作を必要としないものもあります。 一般に、トークンを取得するために使用される方法は、アプリケーションがパブリック クライアント アプリケーション (デスクトップ アプリまたはモバイル アプリ) か、機密クライアント アプリケーション (Web アプリ、Web API、またはデーモン アプリケーション) かによって異なります。

MSAL では、トークンは取得された後でキャッシュされます。 アプリケーション コードでは、他の手段でトークンの取得を試行する前に、まず、キャッシュからのトークンの自動的な取得を試みる必要があります。

また、トークン キャッシュをクリアすることもできます。これは、キャッシュからアカウントを削除することによって行います。 ただし、これによってブラウザーにあるセッション Cookie が削除されることはありません。

### トークンを取得するときのスコープ

[スコープは、](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-permissions-and-consent) クライアント アプリケーションがアクセスを要求できる Web API によって公開されるアクセス許可です。 クライアント アプリケーションでは、Web API にアクセスするためのトークンを取得するために認証要求を行うとき、これらのスコープに対するユーザーの同意を要求します。 MSAL を使用すると、Microsoft ID プラットフォーム API にアクセスするためのトークンを取得できます。 v2.0 プロトコルでは、要求内のリソースではなくスコープが使用されます。 受け付けるトークンのバージョンに関する Web API の構成に基づいて、v2.0 エンドポイントから MSAL にアクセス トークンが返されます。

いくつかの MSAL のトークン取得方法には、`scopes` パラメーターが必要です。 `scopes` パラメーターは、要求された必要とするアクセス許可とリソースを宣言する文字列のリストです。 よく知られたスコープとしては、[Microsoft Graph アクセス許可](https://learn.microsoft.com/ja-jp/graph/permissions-reference)があります。

MSAL で v1.0 のリソースにアクセスすることもできます。 詳細については、[v1.0 アプリケーションのスコープ](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-v1-app-scopes)に関する記事を参照してください。

#### Web API のスコープを要求する

アプリケーションでリソース API に対する特定のアクセス許可を備えたアクセス トークンを要求する必要がある場合、API のアプリ ID URI を含むスコープを、`<app ID URI>/<scope>` 形式で渡します。

さまざまなリソースのスコープ値の例を次に示します。

- Microsoft Graph API:`https://graph.microsoft.com/User.Read`
- カスタム Web API: `api://11111111-1111-1111-1111-111111111111/api.read`

スコープ値の形式は、アクセス トークンを受け取るリソース (API) と、それが受け入れる `aud` 要求の値によって異なります。

Microsoft Graph の場合のみ、`user.read` スコープは `https://graph.microsoft.com/User.Read` にマップされ、両方のスコープ形式を同じ意味で使用できます。

Azure Resource Manager API (`https://management.core.windows.net/`) などの一部の Web API は、アクセス トークンの audience クレーム (`aud`) に末尾のフォワード スラッシュ (`/`) が含まれていることを想定しています。 この場合は、二重スラッシュ (`//`) を含めて、スコープを `https://management.core.windows.net//user_impersonation` として渡します。

その他の API では、スコープ値に*スキームやホストが含まれない*ことが必要になる場合があり、アプリ ID (GUID) とスコープ名のみを想定する場合もあります。次に例を示します。

`11111111-1111-1111-1111-111111111111/api.read`

Tip

ダウンストリーム リソースが制御下にない場合、アクセス トークンをリソースに渡すときに `401` またはその他のエラーが発生した場合は、異なるスコープ値の形式 (たとえば、スキームとホストを含めたり省略したりする) を試すことが必要な場合もあります。

#### 段階的な同意のために動的スコープをリクエストする

アプリケーションによって提供される機能やその要件が変更されると、スコープ パラメーターを使用して、必要に応じて追加のアクセス許可を要求できます。 このような *動的スコープを* 使用すると、ユーザーはスコープに増分同意を提供できます。

たとえば、ユーザーをサインインさせますが、最初はすべてのリソースへのアクセスを拒否します。 その後、トークン取得メソッドで予定表のスコープを要求して、そうすることへのユーザーの同意を取得することにより、ユーザーの予定表を表示する機能を提供できます。 たとえば、`https://graph.microsoft.com/User.Read` と `https://graph.microsoft.com/Calendar.Read` のスコープを要求して行います。

### キャッシュからトークンをサイレントに取得する

MSAL は、1 つのトークン キャッシュ (または、機密クライアント アプリケーションの場合は 2 つのキャッシュ) を保持しており、取得した後のトークンをキャッシュします。 多くの場合、トークンを自動的に取得しようとすると、キャッシュ内のトークンに基づいて、より多くのスコープを備える別のトークンが取得されます。 また、期限切れが近いトークンを更新することもできます (トークン キャッシュには更新トークンも含まれるため)。

#### パブリック クライアント アプリケーションの推奨される呼び出しパターン

アプリケーションのソース コードでは、まず、キャッシュからトークンを自動的に取得することを試みる必要があります。 メソッドの呼び出しで "UI が必要" エラーまたは例外が返される場合、他の手段でトークンの取得を試みます。

ただし、トークンをサイレントに取得しようと**すべきではない**フローが 2 つあります。

- ユーザー トークン キャッシュを使用せず、アプリケーション トークン キャッシュを使用するクライアント資格情報フロー。 この方法では、セキュリティ トークン サービス (STS) に要求を送信する前に、このアプリケーション トークン キャッシュの確認が行われます。
- アプリケーションがユーザーにサインインしてより多くのスコープに同意させることで取得したコードを引き換えるために、Web アプリで承認コードフローを利用します。 (アカウントでなく) コードがパラメーターとして渡されるため、メソッドはコードを引き換える前にキャッシュを参照することができません。そのため、サービスの呼び出しを起動します。

#### 承認コード フローが使用される Web アプリで推奨される呼び出しパターン

OpenID Connect 承認コード フローが使用される Web アプリケーションの場合、コントローラーで推奨されるパターンは次のとおりです。

- カスタマイズされたシリアル化を使用してトークン キャッシュで機密クライアント アプリケーションをインスタンス化します。
- 承認コード フローを使用してトークンを取得します

### トークンの取得

一般に、トークンを取得する方法は、アプリケーションがパブリック クライアントか機密クライアントかによって決まります。

#### パブリック クライアント アプリケーション

デスクトップやモバイルのアプリのようなパブリック クライアント アプリケーションでは、次のようにできます。

- UI またはポップアップ ウィンドウを使用してユーザーをサインインさせ、対話形式でトークンを取得します。
- ドメインまたは Azure に参加している Windows コンピューターでデスクトップ アプリケーションが実行されている場合は、統合 Windows 認証 (IWA/Kerberos) を使用して、サインインしているユーザーのトークンをサイレントで取得します。
- .NET Framework デスクトップ クライアント アプリケーションで、[ユーザー名とパスワード](https://learn.microsoft.com/ja-jp/entra/msal/msal-authentication-flows#usernamepassword-ropc)を使用してトークンを取得します (推奨されません)。 機密クライアント アプリケーションでは、ユーザー名とパスワードを使わないでください。
- Web ブラウザーを持たないデバイスで実行されているアプリケーションのデバイス コード フローを介してトークンを取得します。 ユーザーは URL とコードを提供された後、別のデバイスの Web ブラウザーに移動し、コードを入力してサインインします。 Microsoft Entra ID、トークンをブラウザーレスデバイスに送り返します。

#### 機密クライアント アプリケーション

機密クライアント アプリケーション (Web アプリ、Web API、または Windows サービスなどのデーモン アプリケーション) の場合は、次のようにします。

- クライアント資格情報フローを使用して、ユーザーではなく **アプリケーション自体** のトークンを取得します。 この手法は、同期ツールに対して、または特定のユーザーではなくユーザー一般を処理するツールに対して、使用できます。
- Web API の代理 (OBO) フローを使用して、ユーザーに代わって API を呼び出します。 ユーザー アサーションに基づいてトークンを取得するため、アプリケーションはクライアントの資格情報で識別されます (たとえば、SAML または JWT トークン)。 このフローは、サービス間呼び出しで特定のユーザーのリソースにアクセスする必要があるアプリケーションによって使用されます。
- ユーザーが承認要求 URL を使用してサインインした後、Web アプリの承認コード フローを使用してトークンを取得します。 OpenID Connect アプリケーションでは通常、このメカニズムを使用します。これにより、ユーザーは Open ID Connect を使用してサインインし、ユーザーの代わりに Web API にアクセスできます。

### 認証の結果

クライアントがアクセス トークンを要求すると、Microsoft Entra IDはアクセス トークンに関するメタデータを含む認証結果も返します。 この情報には、アクセス トークンの有効期限や、それが有効なスコープが含まれます。 このデータを使用すると、アプリはアクセス トークン自体を解析しなくても、そのアクセス トークンのインテリジェントなキャッシュを実行できます。 認証結果では以下が公開されます。

- リソースにアクセスするための Web API のアクセス トークン。 この文字列は、通常は Base64 でエンコードされた JWT ですが、クライアントがアクセス トークン内を参照することはありません。 この形式が変わらないことは保証されておらず、リソース用に暗号化できます。 クライアント上のアクセス トークンのコンテンツに応じてコードを記述している人は、エラーとクライアント ロジックの中断を起こす最も一般的な原因の 1 つです。
- ユーザーの ID トークン (JWT)。
- トークンの有効期限。トークンの有効期限が切れる日付と時刻を示します。
- テナント ID には、ユーザーが見つかったテナントが含まれています。 ゲスト ユーザー (Microsoft Entra B2B シナリオ) の場合、テナント ID はゲスト テナントであり、一意のテナントではありません。 トークンがユーザーの名前で提供されると、認証結果にはこのユーザーに関する情報も含まれます。 (アプリケーションの) ユーザーなしでトークンが要求される機密クライアント フローの場合、このユーザー情報は null です。
- トークンが発行された対象のスコープ。
- ユーザーの一意の ID。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/msal-authentication-flows"} -->
## Microsoft Authentication Library (MSAL) での認証フローのサポート

- Source: https://learn.microsoft.com/ja-jp/entra/msal/msal-authentication-flows
- Service: msal
- Article date: 2024-01-12
- Summary: MSAL でサポートされる承認許可と認証フローについて説明します。

Microsoft Authentication Library (MSAL) では、さまざまなアプリケーションの種類とシナリオで使用するために、いくつかの承認付与と関連するトークン フローがサポートされています。

| 認証フロー | Enables | サポートされているアプリケーションの種類 |
| --- | --- | --- |
| 承認コード | ユーザーがサインインし、ユーザーの代わりに Web API にアクセスします。 | \* [デスクトップ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-overview) \* [モバイル](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-mobile-overview) \* [シングルページ アプリ (SPA) (](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-overview) PKCE が必要)  \* [ウェブ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-app-call-api-overview) |
| クライアントの資格情報 | アプリケーション自体の ID を使用した Web API へのアクセス。 通常、サーバー間の通信や、ユーザーの操作を必要としない自動スクリプトに使用されます。 | [Daemon](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-overview) |
| デバイス コード | ユーザーは、スマート テレビやモノのインターネット (IoT) デバイスなど、入力に制約のあるデバイスでユーザーに代わってサインインし、Web API にアクセスします。 コマンド ライン インターフェイス (CLI) アプリケーションでも使用されます。 | [デスクトップ、モバイル](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-device-code-flow) |
| 暗黙的な許可 | ユーザーのサインインと、ユーザーの代理による Web API へのアクセス。 *暗黙的な許可フローは推奨されなくなりました。代わりに、認証コードと Proof Key for Code Exchange (PKCE) を使用します。* | \* [シングルページ アプリ (SPA)](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-overview) \* [ウェブ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-app-call-api-overview) |
| On-behalf-of (OBO) | ユーザーの代理による "アップストリーム" Web API から "ダウンストリーム" Web API へのアクセス。 ユーザーの ID と委任されたアクセス許可は、アップストリーム API からダウンストリーム API に渡されます。 | [ウェブAPI](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-api-call-api-overview) |
| ユーザー名/パスワード (ROPC) | アプリケーションはパスワードを直接処理することによって、ユーザーをサインインさせることができます。 ROPC フローは推奨されません。 | [デスクトップ、モバイル](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-username-password) |
| 統合 Windows 認証 (IWA) | ドメインまたは Microsoft Entra ID 参加済みコンピューター上のアプリケーションが、(ユーザーからの UI 操作なしで) トークンをサイレントで取得できるようにします。 | [デスクトップ、モバイル](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-integrated-windows-authentication) |

### Tokens

アプリケーションでは、1 つ以上の認証フローを使用できます。 各フローでは、認証、承認、トークンの更新に特定のトークンの種類が使用され、一部では承認コードも使用されます。

| 認証フローまたはアクション | Requires | ID トークン | アクセス トークン | 更新トークン | Authorization code (承認コード) |
| --- | --- | --- | --- | --- | --- |
| [承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) |  | ✅ | ✅ | ✅ | ✅ |
| [クライアントの資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow) |  |  | ✅ (アプリのみ) |  |  |
| [デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-device-code) |  | ✅ | ✅ | ✅ |  |
| [暗黙的なフロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-overview) |  | ✅ | ✅ |  |  |
| [On-Behalf-Of フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow) | アクセス トークン | ✅ | ✅ | ✅ |  |
| [ユーザー名/パスワード](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc) (ROPC) | ユーザー名、パスワード | ✅ | ✅ | ✅ |  |
| [ハイブリッド OIDC フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc#protocol-diagram-access-token-acquisition) |  | ✅ |  |  | ✅ |
| [リフレッシュトークンの交換](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#refresh-the-access-token) | 更新トークン | ✅ | ✅ | ✅ |  |

#### 対話型と非対話型の認証

これらのフローのいくつかでは、対話型と非対話型の両方のトークンの取得がサポートされています。

- **対話型** - ユーザーに対して、承認サーバーから入力を求めるプロンプトが出される場合があります。 たとえば、サインインしたり、多要素認証 (MFA) を実行したり、より多くのリソース アクセス許可に同意を付与したりします。
- **非対話型** - ユーザーに入力を求 *められない* 場合があります。 *サイレント トークン取得*とも呼ばれるアプリケーションは、承認サーバーがユーザーに入力を求*められない可能性がある*メソッドを使用してトークンを取得しようとします。

MSAL ベースのアプリケーションでは、最初にトークンをサイレントで取得しようとします。その後、非対話型での試行が失敗した場合にのみ対話型の方法を試みます。 このパターンの詳細については、「[Microsoft Authentication Library (MSAL) を使用してトークンを取得し、キャッシュする](https://learn.microsoft.com/ja-jp/entra/msal/msal-acquire-cache-tokens)」を参照してください。

### Authorization code (承認コード)

[OAuth 2.0 認証コード付与](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)は、Web アプリ、シングルページ アプリ (SPA)、ネイティブ (モバイルおよびデスクトップ) アプリケーションで使用して、Web API などの保護されたリソースにアクセスできます。

ユーザーが Web アプリケーションにサインインすると、アプリケーションは、Web API を呼び出すアクセス トークンに引き換えることができる承認コードを受け取ります。

[Image: 承認コード フローの図]

上の図では、アプリケーションは次のようになります。

1. アクセス トークンに引き換えた承認コードを要求します。
2. アクセス トークンを使用して、Microsoft Graph などの Web API を呼び出します。

#### 承認コードの制約

- シングルページ アプリケーションでは、承認コード付与フローを使用するときに、[Proof Key for Code Exchange (PKCE)](https://oauth.net/2/pkce/) が必要です。 PKCE は MSAL でサポートされています。
- OAuth 2.0 仕様では、承認コードを使用してアクセス トークンを *1 回*だけ引き換える必要があります。

    同じ承認コードでアクセス トークンを複数回取得しようとすると、Microsoft ID プラットフォームから次のようなエラーが返されます。 一部のライブラリとフレームワークは自動的に承認コードを要求し、そのような場合にコードを手動で要求すると、このエラーが発生することに注意してください。

    `AADSTS70002: Error validating credentials. AADSTS54005: OAuth2 Authorization code was already redeemed, please retry with a new valid code or use an existing refresh token.`

### クライアントの資格情報

[OAuth 2 クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)を使用すると、アプリケーションの ID を使用して Web ホスト型リソースにアクセスできます。 この種類の許可は、通常、ユーザーからの即時の操作なしでバックグラウンドで実行する必要があるサーバー間 (S2S) の対話に使用されます。 これらの種類のアプリケーションは、多くの場合、デーモンまたはサービスと呼ばれます。

クライアント資格情報許可フローでは、Web サービス (Confidential クライアント) が別の Web サービスを呼び出すときに、ユーザーを偽装する代わりに、独自の資格情報を使用して認証することができます。 このシナリオでは、クライアントは通常、中間層の Web サービス、デーモン サービス、または Web サイトです。 高いレベルの保証では、Microsoft ID プラットフォームにより、呼び出し元サービスが、資格情報として (共有シークレットではなく) 証明書を使用することもできます。

#### アプリケーション シークレット

[Image: パスワードを使用した機密クライアントの図]

上の図では、アプリケーションは次のようになります。

1. アプリケーション シークレットまたはパスワード資格情報を使用してトークンを取得します。
2. トークンを使用してリソース要求を行います。

#### Certificates

[Image: 証明書を含む機密クライアントの図]

上の図では、アプリケーションは次のようになります。

1. 証明書の資格情報を使用してトークンを取得します。
2. トークンを使用してリソース要求を行います。

この種類のクライアント資格情報は、次のようにする必要があります。

- Azure AD に登録されています。
- コードで機密クライアント アプリケーション オブジェクトを構築するときに渡されます。

#### クライアント資格情報の制約

機密クライアント フローは、Android、iOS、ユニバーサル Windows プラットフォーム (UWP) などのモバイル プラットフォームでは **サポートされていません** 。 モバイル アプリケーションは、認証シークレットの機密性を保証できないパブリック クライアント アプリケーションと見なされます。

### デバイス コード

[OAuth 2 デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-device-code)を使用すると、ユーザーはスマート テレビ、モノのインターネット (IoT) デバイス、プリンターなどの入力に制約のあるデバイスにサインインできます。 Microsoft Entra ID による対話型認証には Web ブラウザーが必要です。 デバイスまたはオペレーティング システムが Web ブラウザーを提供しない場合、デバイス コード フローを使用すると、コンピューターや携帯電話などの別のデバイスを使用して対話形式でサインインできます。

デバイス コード フローを使用すると、アプリケーションでは、これらのデバイスおよびオペレーティング システム用に設計された 2 ステップ プロセスを通じてトークンを取得します。

[Image: デバイス コード フローの図]

前の図で:

1. ユーザー認証が必要になるたびに、アプリがコードを提供し、ユーザーに別のデバイス (インターネットに接続されたスマートフォンなど) を使用して特定の URL (たとえば、`https://microsoft.com/devicelogin`) に移動するよう求めます。 その後、ユーザーはコードの入力を求め、必要に応じて、同意プロンプトや多要素認証などの通常の認証エクスペリエンスを続行します。
2. 認証が成功すると、要求元のアプリケーションは Microsoft ID プラットフォームから必要なトークンを受け取り、それらを使用して必要な Web API 呼び出しを実行します。

#### デバイス コードの制約

- デバイス コード フローは、パブリック クライアント アプリケーションでのみ使用できます。
- MSAL でパブリック クライアント アプリケーションを初期化する場合は、次のいずれかの形式の機関を使用します。
    - テナントベース: `https://login.microsoftonline.com/{tenant}/,``{tenant}`は、テナント ID を表す GUID か、テナントに関連付けられているドメイン名です。
    - 職場または学校のアカウント: `https://login.microsoftonline.com/organizations/`

### Implicit grant (暗黙的な付与)

暗黙的な許可は、クライアント側のシングルページアプリケーション (SPA) において、推奨されるより安全なトークン付与フローとして、[PKCE を使用した承認コードフロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-overview)に置き換えられました。 SPA を構築する場合は、代わりに PKCE を使用した承認コード フローを使用してください。

JavaScript で記述されたシングルページ Web アプリ (Angular、Vue.js、React.js などのフレームワークを含む) がサーバーからダウンロードされ、そのコードがブラウザーで直接実行されます。 クライアント側のコードが Web サーバーではなくブラウザーで実行されるため、従来のサーバー側の Web アプリケーションとは異なるセキュリティ特性を持ちます。 承認コード フローに対して Proof Key for Code Exchange (PKCE) が使用可能になる前は、アクセストークンを取得する際の応答性と効率を向上させるために、暗黙的な許可フローが SPA によって使用されていました。

[OAuth 2 の暗黙的な許可フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow)を使用すると、アプリはバックエンド サーバーの資格情報交換を実行せずに、Microsoft ID プラットフォームからアクセス トークンを取得できます。 暗黙的な許可フローを使用すると、アプリで、ユーザーのサインイン、セッションの維持、ユーザー エージェント (通常は Web ブラウザー) によってダウンロードおよび実行される JavaScript コード内からの他の Web API のトークンの取得が可能になります。

[Image: 暗黙的な許可のフローの図]

#### 暗黙的な許可の制約

暗黙的な許可フローには、Electron や React Native などのクロスプラットフォーム JavaScript フレームワークを使用するアプリケーション シナリオは含まれていません。 このようなクロスプラットフォーム フレームワークでは、実行されているネイティブ デスクトップ プラットフォームやモバイル プラットフォームとの対話に追加の機能が必要です。

暗黙的フロー モードを介して発行されたトークンは、URL (が`response_mode`または`query`) でブラウザーに返されるため、`fragment`があります。 一部のブラウザーでは、ブラウザーのバー内の URL の長さが制限され、長すぎると失敗します。 そのため、これらの暗黙的なフロー トークンには `groups` または `wids` 要求が含まれていません。

### オンビハーフ・オブ (OBO)

[OAuth 2 の代理認証フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow)フローは、アプリケーションがサービスまたは Web API を呼び出すときに使用されます。このフローは、委任されたユーザー ID と要求チェーンを通じて伝達する必要があるアクセス許可を使用して、別のサービスまたは Web API を呼び出す必要があります。 中間層サービスがダウンストリーム サービスに対して認証済み要求を行うには、要求元のユーザーに *代わって* Microsoft ID プラットフォームからのアクセス トークンをセキュリティで保護する必要があります。

[Image: 代行フローの図]

前の図で:

1. アプリケーションは Web API 用のアクセス トークンを取得します。
2. クライアント (Web、デスクトップ、モバイル、またはシングルページ アプリケーション) が保護された Web API を呼び出し、HTTP 要求の認証ヘッダーのベアラー トークンとしてアクセス トークンを追加します。 Web API がユーザーを認証します。
3. クライアントが Web API を呼び出すと、Web API はユーザーに代わって別のトークンを要求します。
4. 保護された Web API は、このトークンを使用して、ユーザーの代わりにダウンストリーム Web API を呼び出します。 Web API は、他のダウンストリーム API のトークンを (ただし、ここでも同じユーザーの代わりとして) 後で要求することもできます。

### ユーザー名/パスワード (ROPC)

Warning

リソース所有者パスワード資格情報 (ROPC) フローは **推奨されなくなりました**。 ROPC には、高度な信頼と資格情報の公開が必要です。 より安全なフローを使用できない場合にのみ ROPC を使用します。 詳細については、「 [パスワードの増大する問題の解決策とは」](https://news.microsoft.com/features/whats-solution-growing-problem-passwords-says-microsoft/)を参照してください。

[OAuth 2 リソース所有者パスワード資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc) (ROPC) の付与により、アプリケーションは自分のパスワードを直接処理してユーザーにサインインできます。 デスクトップ アプリケーションでは、ユーザー名/パスワードのフローを使ってサイレントにトークンを取得できます。 アプリケーションを使用するときに UI は必要ありません。

DevOps などの一部のアプリケーション シナリオでは ROPC が役に立つ場合がありますが、ユーザー サインイン用の対話型 UI を提供するアプリケーションでは避ける必要があります。

[Image: ユーザー名とパスワードのフローの図]

上の図では、アプリケーションは次のようになります。

1. ID プロバイダーにユーザー名とパスワードを送信してトークンを取得します。
2. トークンを使用して Web API を呼び出します。

Windows ドメインに参加しているマシンでトークンをサイレントモードで取得するには、ROPC ではなく [Web アカウント マネージャー (WAM) を使用](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam) することをお勧めします。 その他のシナリオでは、デバイス コード フローを使用してください。

#### ROPC の制約

ROPC フローを使用するアプリケーションには、次の制約が適用されます。

- シングル サインオンは**サポートされません**。
- 多要素認証 (MFA) は **サポートされていません**。
    - このフローを使用する前に、テナント管理者に確認してください。MFA は一般的に使用されている機能です。
- 条件付きアクセスは**サポートされません**。
- ROPC は職場および学校のアカウントに*のみ*有効です。
- ROPC では、個人の Microsoft アカウント (MSA) は**サポートされません**。
- ROPC は、.NET デスクトップおよび .NET アプリケーションで **サポートされています** 。
- ROPC は、ユニバーサル Windows プラットフォーム (UWP) アプリケーションでは**サポートされません**。
- Microsoft Entra 外部 ID の ROPC は、ローカル アカウント *でのみ*サポートされます。
    - MSAL.NET および Microsoft Entra 外部 ID の ROPC の詳細については、「 [リソース所有者パスワード資格情報 (ROPC) with B2C](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/social-identities#resource-owner-password-credentials-ropc-with-b2c)」を参照してください。

### 統合 Windows 認証 (IWA)

Note

統合 Windows 認証は、トークンをサイレントモードで取得するためのより信頼性の高い方法 ( [WAM](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam)) に置き換えられました。 WAM は、現在の Windows ユーザーにサイレント ログインできます。 このワークフローは複雑なセットアップを必要とせず、個人 (Microsoft) アカウントでも機能します。 内部的には、Windows ブローカー (WAM) は、IWA や PRT の利用など、現在の Windows ユーザーのトークンを取得するためのいくつかの戦略を試みます。 これにより、IWA の制限事項の大部分が排除されます。

MSAL では、ドメイン参加済みまたは Microsoft Entra ID に参加している Windows コンピューターで実行されるデスクトップ およびモバイル アプリケーション用の統合 Windows 認証 (IWA) がサポートされています。 IWA を使用すると、これらのアプリケーションは、ユーザーによる UI 操作なしでトークンをサイレントに取得します。

[Image: 統合 Windows 認証の図]

上の図では、アプリケーションは次のようになります。

1. 統合 Windows 認証を使用してトークンを取得します。
2. トークンを使用してリソース要求を行います。

#### IWA の制約

- **互換性**。 統合 Windows 認証 (IWA) は、.NET デスクトップ、.NET、ユニバーサル Windows プラットフォーム (UWP) アプリで有効になっています。 IWA では、ADFS フェデレーション ユーザー *のみが* サポートされます。Active Directory で作成され、Microsoft Entra ID によってサポートされるユーザーです。 Microsoft Entra ID で直接作成され、Active Directory のサポートのないユーザー (マネージド ユーザー) はこの認証フローを使用できません。
- **多要素認証 (MFA)**。 MICROSOFT Entra ID テナントで MFA が有効になっていて、Microsoft Entra ID によって MFA チャレンジが発行されると、IWA 非対話型 (サイレント) 認証が失敗する可能性があります。 IWA が失敗した場合は、前述のように、対話型の認証方式に切り替える必要があります。 Microsoft Entra ID では、AI を使用して、2 要素認証が必要な状況を判別します。 通常、2 要素認証は、ユーザーが別の国/地域からサインインするとき、VPN を使用せずに企業ネットワークに接続する場合、および VPN 経由で接続する場合に必要 *になります* 。 MFA の構成とチャレンジの頻度は開発者が制御できない可能性があるため、アプリケーションでは IWA サイレント トークン取得の失敗を適切に処理する必要があります。
- **機関 URI の制限**。 パブリック クライアント アプリケーションを構築するときに渡される権限は、次のいずれかである必要があります。
    - `https://login.microsoftonline.com/{tenant}/` - この権限は、サインイン対象ユーザーが指定された Microsoft Entra ID テナント内のユーザーに制限されているシングルテナント アプリケーションを示します。 `{tenant}` の値には、GUID 形式のテナント ID、またはテナントに関連付けられているドメイン名を指定できます。
    - `https://login.microsoftonline.com/organizations/` - この機関は、サインイン対象ユーザーが Microsoft Entra ID テナントのユーザーであるマルチテナント アプリケーションを示します。
- **個人用アカウント**。 個人の Microsoft アカウント (MSA) は IWA でサポートされないため、権限の値に `/common` または `/consumers` を含めては**いけません**。
- **同意の要件**。 IWA はサイレント フローであるため、アプリケーションのユーザーはアプリケーションの使用に以前に同意している必要があります。または、テナント管理者は、アプリケーションを使用するためにテナント内のすべてのユーザーに以前に同意している必要があります。 いずれかの要件を満たすには、次のいずれかの操作が完了している必要があります。
    - アプリケーション開発者であるあなたは、Azure portal で **許可** をご自身に選択しました。
    - テナント管理者が Azure portal のアプリ登録の **[API のアクセス許可]** タブにある **[{テナント ドメイン} の管理者の同意を付与/取り消す]** を選択しておきます (「[Web API にアクセスするためのアクセス許可を追加する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-access-web-apis#add-permissions-to-access-your-web-api)」を参照)。
    - ユーザーがアプリケーションに同意する方法を提供しました。 [Microsoft ID プラットフォームでのアクセス許可と同意の概要を](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)参照してください。
    - テナント管理者がアプリケーションに同意する方法を提供しました。 [Microsoft ID プラットフォームでのアクセス許可と同意の概要を](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/msal-client-applications"} -->
## パブリックおよび機密のクライアント アプリ (MSAL)

- Source: https://learn.microsoft.com/ja-jp/entra/msal/msal-client-applications
- Service: msal
- Article date: 2024-01-12
- Summary: Microsoft Authentication Library (MSAL) でのパブリック クライアント アプリケーションと機密クライアント アプリケーションについて説明します。

Microsoft 認証ライブラリ (MSAL) は、 **パブリック クライアント** と機密クライアントの 2 種類の **クライアント**を定義します。 その 2 種類のクライアントは、認証サーバーを使用してセキュリティを確保した認証を行い、クライアント資格情報の機密性を維持する能力によって区別されます。

- **機密クライアント アプリケーション**とは、Web アプリ、Web API アプリ、サービス アプリやデーモン アプリなど、サーバー上で実行されるアプリです。 内部はアクセスが困難と見なされるため、アプリケーション シークレットをセキュリティで保護し、ユーザーの目に見えないようにすることができます。 機密クライアントは、構成時のシークレットを保持することができます。 クライアントの各インスタンスに個別の構成 (クライアント ID とクライアント シークレットを含む) があります。 Web アプリは最も一般的な機密クライアントです。 クライアント ID は Web ブラウザーを介して公開されますが、シークレットはバックエンド経由でのみ渡され、直接公開されることはありません。
- **パブリック クライアント アプリケーションは、** コンシューマー デバイス、デスクトップ コンピューター、または Web ブラウザーで実行されるアプリです。 クライアント アプリケーションはユーザーがリバース エンジニアリングまたは検査できるため、アプリケーション シークレットを安全に保持することは信頼されていないため、ユーザーの代わりに Web API にのみアクセスします。 また、これらではパブリック クライアント フローのみがサポートされます。

### クライアントの種類の比較

パブリック クライアント アプリと機密クライアント アプリの共通点および相違点をいくつか以下に示します。

- どちらの種類のアプリもユーザー トークン キャッシュを維持し、トークンをサイレントモードで取得できます (トークンが既にトークン キャッシュに入っている場合)。 機密クライアント アプリには、アプリ自体のためのトークン用のアプリ トークン キャッシュもあります。 さまざまなトークン キャッシュの種類の詳細については、 [トークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization#token-cache-types) ガイドを参照してください。
- どちらの種類のアプリもユーザー アカウントを管理し、ユーザー トークン キャッシュからアカウントを取得したり、識別子に基づいてアカウントを取得したり、アカウントを削除したりできます。

MSAL では、アプリケーションの初期化中に、 *アプリケーション ID* または *アプリ ID* とも呼ばれるクライアント ID が使用されます。 アプリがトークンを取得する際にこれが再度渡される必要はありません。 これは、パブリックと機密の両方のクライアント アプリに当てはまります。 機密クライアント アプリのコンストラクターには、クライアント資格情報 (ID プロバイダーと共有するシークレット) も渡されます。シークレット キー (文字列として表される) または証明書を指定できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc"} -->
## iOS および macOS 向け Microsoft Authentication Library

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc
- Service: msal / msal-ios-mac
- Article date: 2024-03-26
- Summary: iOS 用 Microsoft Authentication Libraryと macOS について学習する

iOS および macOS 用の Microsoft Authentication Library (MSAL) は、業界標準の OAuth2 と OpenID Connect を使用してアプリに認証をシームレスに統合するために使用できる認証 SDK です。 これにより、Microsoft ID を使用してユーザーまたはアプリにサインインできます。 これらの ID には、Microsoft Entra IDの職場および学校アカウント、個人用Microsoft アカウント、ソーシャル アカウント、顧客アカウントが含まれます。

iOS および macOS 用の MSAL を使用すると、Microsoft ID プラットフォームからセキュリティ トークンを取得して、ユーザーを認証し、アプリケーションのセキュリティで保護された Web API にアクセスできます。 このライブラリでは、シングル サインオン (SSO)、条件付きアクセス、ブローカー認証など、複数の認証シナリオがサポートされています。

##### MSAL でのネイティブ認証のサポート

MSAL iOS は、アプリケーションがモバイル アプリケーションでエンド ツー エンドのカスタマイズ可能なフローを使用してネイティブ エクスペリエンスを実装できるようにするネイティブ認証 API を提供します。 ネイティブ認証を使用すると、ユーザーは、アプリを離れることなく、豊富でネイティブなモバイルファーストのサインアップとサインインの過程を案内されます。 ネイティブ認証機能は、 [顧客の外部 ID](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-native-authentication) 上のモバイル アプリでのみ使用できます。 macOS はサポートされていません。 常に最も up-to-date バージョンの SDK を使用することをお勧めします。

### iOS および macOS 用 MSAL の概念ドキュメントの概要

MSAL ドキュメントでは、一般的なパターン、エラー処理とデバッグのベスト プラクティス、追加のライブラリ機能 (ログ記録、テレメトリなど)、アクティブなバグや既知の軽減策に関する一般的な問題について説明します。 Microsoft Entra ID、Microsoft アカウントの使用に関するその他のヘルプが必要な場合は、[Microsoft ID プラットフォームドキュメント](https://aka.ms/aaddev)を参照してください。Microsoft Graph API の詳細については、[Microsoft Graphドキュメント](https://graph.microsoft.io)を参照してください。MSAL iOS と macOS を効果的に使用してアプリケーションを保護するには、次の概念を理解することが重要です。

1. iOS 用 MSAL と macOS の違いについて説明します
2. [アプリを](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)Microsoft Entraに登録する
3. [iOS および macOS 用の MSAL をインストールし、ライブラリを](https://learn.microsoft.com/ja-jp/entra/msal/objc/install-and-configure-msal) 使用するようにプロジェクトを構成する
4. 保護された API にアクセスするための[トークンを取得](https://learn.microsoft.com/ja-jp/entra/msal/objc/acquire-tokens)する

アプリケーションで MSAL iOS と macOS を使用するには、Microsoft Entra管理センターにアプリケーションを登録し、プロジェクトを構成する必要があります。 SDK では、ブラウザーによる委任された認証エクスペリエンスとネイティブ認証エクスペリエンスの両方がサポートされているため、シナリオに基づいて、次のいずれかのクイックスタートの手順に従います。

- ブラウザーで委任された認証シナリオについては、「クイック スタート」の「[ユーザーをサインインさせ、iOS または macOS アプリからMicrosoft Graphを呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-mobile-app-ios-sign-in)」を参照してください。
- iOS アプリでのネイティブ認証シナリオについては、Microsoft Entra 外部 IDサンプル ガイドの[「iOS サンプル アプリの実行」](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-run-native-authentication-sample-ios-app)を参照してください。

### サポートされているバージョン

**iOS** - MSAL は iOS 14 以降をサポートしています。

**macOS** - MSAL では、macOS (OSX) 10.13 以降がサポートされています。

### iOS 用 Microsoft Authentication Libraryと macOS の主な違い

このセクションでは、iOS と macOS のMicrosoft Authentication Library (MSAL) の機能の違いについて説明します。

Note

Mac では、MSAL は macOS アプリのみをサポートします。

### 全般的な相違点

macOS 用 MSAL は、iOS で使用できる機能のサブセットです。

macOS 用の MSAL では、次の機能はサポートされていません。

- `ASWebAuthenticationSession`、`SFAuthenticationSession`、`SFSafariViewController`など、さまざまなブラウザーの種類。
- Microsoft Authenticator アプリを使用したブローカー認証は、macOS ではサポートされていません。

同じ発行元のアプリ間でのキーチェーン共有は、macOS 10.14 以前では制限されています。 [アクセス制御リスト](https://developer.apple.com/documentation/security/keychain_services/access_control_lists?language=objc)を使用して、キーチェーンを共有するアプリへのパスを指定します。 ユーザーに追加のキーチェーン プロンプトが表示される場合があります。

macOS 10.15 以降では、MSAL の動作は iOS と macOS で同じです。 MSAL では [、キーチェーン共有にキーチェーン アクセス グループ](https://developer.apple.com/documentation/security/keychain_services/keychain_items/sharing_access_to_keychain_items_among_a_collection_of_apps?language=objc) が使用されます。

#### 条件付きアクセス認証

条件付きアクセスのシナリオでは、iOS 用の MSAL を使用する場合のユーザー プロンプトが少なくなります。 これは、iOS がブローカー アプリ (Microsoft Authenticator) を使用しているためです。これにより、場合によってはユーザーにプロンプトを表示する必要がなくなります。

#### プロジェクトの設定

**macOS**

- macOS でプロジェクトを設定するときは、アプリケーションが有効な開発証明書または運用証明書で署名されていることを確認します。 MSAL は未署名モードでも動作しますが、キャッシュの永続化に関しては動作が異なります。 アプリは、デバッグ目的でのみ署名なしで実行する必要があります。 署名されていないアプリを配布すると、次のようになります。

1. 10.14 以前では、MSAL はアプリを再起動するたびにキーチェーン パスワードの入力をユーザーに求めます。
2. 10.15 以降では、MSAL はユーザーにトークン取得ごとに資格情報の入力を求めます。

- macOS アプリでは、AppDelegate 呼び出しを実装する必要はありません。

**iOS**

- 認証ブローカー フローをサポートするようにプロジェクトを設定する追加の手順があります。 手順については、このチュートリアルで説明します。
- iOS プロジェクトでは、info.plist にカスタム スキームを登録する必要があります。 これは macOS では必要ありません。

### Azure Active Directory認証ライブラリ (ADAL) からの移行

Objective-C 用の Azure Active Directory 認証ライブラリ (ADAL) は**、2023 年 6 月 30 日**から非推奨となりました。 ユーザーまたは組織が Azure Active Directory 認証ライブラリ (ADAL) を使用している場合は、アプリのセキュリティを危険にさらさないように [MSAL に移行](https://learn.microsoft.com/ja-jp/entra/msal/objc/migrate-objc-adal-msal)する必要があります。

### Samples

[包括的なサンプル リストを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code?tabs=apptype#mobile)。

### SDK に関するヘルプを表示する

MSAL SDK に関する質問がある場合、ドキュメントでエラーが見つかった場合、または推奨事項が必要な場合は、詳細を含む [Github の問題](https://github.com/AzureAD/microsoft-authentication-library-for-objc/issues) を作成してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/acquire-tokens"} -->
## iOS/macOS 用 MSAL でトークンを取得する

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/acquire-tokens
- Service: msal / msal-ios-mac
- Article date: 2024-02-19
- Summary: MSAL を使用してトークンを取得し、iOS/macOS アプリケーションでユーザーを認証する方法について説明します。

### アプリケーション オブジェクトの作成

MSALPublicClientApplication オブジェクトを初期化するときに、アプリ一覧のクライアント ID を使用します。

#### Swift

```swift
let config = MSALPublicClientApplicationConfig(clientId: "<your-client-id-here>")
let application = try? MSALPublicClientApplication(configuration: config) 
```

#### Objective-C

```obj
NSError *msalError = nil;
    
MSALPublicClientApplicationConfig *config = [[MSALPublicClientApplicationConfig alloc] initWithClientId:@"<your-client-id-here>"];
MSALPublicClientApplication *application = [[MSALPublicClientApplication alloc] initWithConfiguration:config error:&msalError];
    
```

### 対話形式でトークンを取得する

##### Swift

```swift
#if os(iOS)let viewController = ... // Pass a reference to the view controller that should be used when getting a token interactivelylet webviewParameters = MSALWebviewParameters(authPresentationViewController: viewController)
#elselet webviewParameters = MSALWebviewParameters()
#endif
let interactiveParameters = MSALInteractiveTokenParameters(scopes: scopes, webviewParameters: webviewParameters)
application.acquireToken(with: interactiveParameters, completionBlock: { (result, error) in
                guard let authResult = result, error == nil else {	print(error!.localizedDescription)	return}
                // Get access token from resultlet accessToken = authResult.accessToken
                // You'll want to get the account identifier to retrieve and reuse the account for later acquireToken callslet accountIdentifier = authResult.account.identifier
})
```

#### Objective-C

```obj
#if TARGET_OS_IPHONE
    UIViewController *viewController = ...; // Pass a reference to the view controller that should be used when getting a token interactively
    MSALWebviewParameters *webParameters = [[MSALWebviewParameters alloc] initWithAuthPresentationViewController:viewController];
#else
    MSALWebviewParameters *webParameters = [MSALWebviewParameters new];
#endif 

MSALInteractiveTokenParameters *interactiveParams = [[MSALInteractiveTokenParameters alloc] initWithScopes:scopes webviewParameters:webParameters];
[application acquireTokenWithParameters:interactiveParams completionBlock:^(MSALResult *result, NSError *error) {if (!error)	{	// You'll want to get the account identifier to retrieve and reuse the account	// for later acquireToken calls	NSString *accountIdentifier = result.account.identifier;
            	NSString *accessToken = result.accessToken;}
  	else{	// Check the error}
}];
```

Note

このライブラリでは、既定で iOS 12 での認証に ASWebAuthenticationSession が使用されます。 [既定値の詳細と、その他の iOS バージョンのサポート](https://learn.microsoft.com/ja-jp/entra/identity-platform/customize-webviews)を参照してください。

### トークンをサイレントで取得する

#### Swift

```swift
guard let account = try? application.account(forIdentifier: accountIdentifier) else { return }
let silentParameters = MSALSilentTokenParameters(scopes: scopes, account: account)
application.acquireTokenSilent(with: silentParameters) { (result, error) in
            guard let authResult = result, error == nil else {
                let nsError = error! as NSError
                	if (nsError.domain == MSALErrorDomain &&		nsError.code == MSALError.interactionRequired.rawValue) {
                    		// Interactive auth will be required		return	}	return}
            // Get access token from resultlet accessToken = authResult.accessToken
}
```

#### Objective-C

```objective
NSError *error = nil;
MSALAccount *account = [application accountForIdentifier:accountIdentifier error:&error];
if (!account)
{
    // handle error
    return;
}
    
MSALSilentTokenParameters *silentParams = [[MSALSilentTokenParameters alloc] initWithScopes:scopes account:account];
[application acquireTokenSilentWithParameters:silentParams completionBlock:^(MSALResult *result, NSError *error) {
    if (!error)
    {
        NSString *accessToken = result.accessToken;
    }
    else
    {
        // Check the error
        if ([error.domain isEqual:MSALErrorDomain] && error.code == MSALErrorInteractionRequired)
        {
            // Interactive auth will be required
        }
            
        // Other errors may require trying again later, or reporting authentication problems to the user
    }
}];
```

### 操作が必要なエラーへの対応

新しいアクセス トークンを取得するためにユーザーの操作が必要になる場合があります。この場合、新しいトークンを自動的に取得しようとすると、 `MSALErrorInteractionRequired` エラーが発生します。 このような場合は、失敗した`acquireToken:`呼び出しと同じアカウントとスコープで`acquireTokenSilent:`を呼び出します。 対話型の `acquireToken:` 呼び出しを呼び出す前に、目立たない方法でステータス メッセージをユーザーに表示することをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/configure-authority"} -->
## ID プロバイダーの構成 (MSAL iOS/macOS)

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/configure-authority
- Service: msal / msal-ios-mac
- Article date: 2024-02-19
- Summary: iOS および macOS 用の MSAL を使用して、B2C、ソブリン クラウド、ゲスト ユーザーなどのさまざまな機関を使用する方法について説明します。

この記事では、Microsoft Entra ID、企業間 (B2C)、ソブリン クラウド、ゲスト ユーザーなど、さまざまな機関に対して iOS および macOS 用の Microsoft Authentication Library (MSA) アプリを構成する方法について説明します。 この記事では、通常、機関を ID プロバイダーと考えることができます。

### 既定の機関構成

`MSALPublicClientApplication`は、`https://login.microsoftonline.com/common`の既定の機関 URL を使用して構成されます。これは、ほとんどのMicrosoft Entraシナリオに適しています。 各国のクラウドなどの高度なシナリオを実装している場合や、B2C を使用している場合を除き、変更する必要はありません。

Note

ID プロバイダー (ADFS) としてのActive Directory フェデレーション サービス (AD FS)による先進認証はサポートされていません (詳細については、[開発者向け ADFS](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/overview/ad-fs-openid-connect-oauth-flows-scenarios) を参照してください)。 ADFS はフェデレーションを通じてサポートされます。

### 既定の機関を変更する

一部のシナリオ (企業間 (B2C) など) では、既定の機関の変更が必要になる場合があります。

#### B2C

B2C を操作するには、MSAL に別の機関構成が必要です。 MSAL は、1 つの機関 URL 形式を B2C として単独で認識します。 認識された B2C 権限形式は、`https://<host>/tfp/<tenant>/<policy>`など、`https://login.microsoftonline.com/tfp/contoso.onmicrosoft.com/B2C_1_SignInPolicy`。 ただし、権限を B2C 機関として明示的に宣言することで、サポートされている他の B2C 機関 URL を使用することもできます。

B2C の任意の URL 形式をサポートするには、次のように任意の URL で `MSALB2CAuthority` を設定できます。

##### Objective-C

```obj
NSURL *authorityURL = [NSURL URLWithString:@"arbitrary URL"];
MSALB2CAuthority *b2cAuthority = [[MSALB2CAuthority alloc] initWithURL:authorityURL
                                                                     error:&b2cAuthorityError];
```

##### Swift

```swift
guard let authorityURL = URL(string: "arbitrary URL") else {
    // Handle error
    return
}
let b2cAuthority = try MSALB2CAuthority(url: authorityURL)
```

既定の B2C 機関形式を使用しないすべての B2C 機関は、既知の機関として宣言する必要があります。

機関がポリシーによってのみ異なる場合でも、それぞれ異なる B2C 権限を既知の機関リストに追加します。

##### Objective-C

```obj
MSALPublicClientApplicationConfig *b2cApplicationConfig = [[MSALPublicClientApplicationConfig alloc]
                                                               initWithClientId:@"your-client-id"
                                                               redirectUri:@"your-redirect-uri"
                                                               authority:b2cAuthority];
b2cApplicationConfig.knownAuthorities = @[b2cAuthority];
```

##### Swift

```swift
let b2cApplicationConfig = MSALPublicClientApplicationConfig(clientId: "your-client-id", redirectUri: "your-redirect-uri", authority: b2cAuthority)
b2cApplicationConfig.knownAuthorities = [b2cAuthority]
```

アプリが新しいポリシーを要求するときは、機関 URL がポリシーごとに異なるため、機関 URL を変更する必要があります。

B2C アプリケーションを構成するには、次のように、`@property MSALAuthority *authority`を作成する前に、`MSALB2CAuthority`の`MSALPublicClientApplicationConfig`のインスタンスで`MSALPublicClientApplication`を設定します。

##### Objective-C

```obj
    // Create B2C authority URL
    NSURL *authorityURL = [NSURL URLWithString:@"https://login.microsoftonline.com/tfp/contoso.onmicrosoft.com/B2C_1_SignInPolicy"];
    
    MSALB2CAuthority *b2cAuthority = [[MSALB2CAuthority alloc] initWithURL:authorityURL
                                                                     error:&b2cAuthorityError];
    if (!b2cAuthority)
    {
        // Handle error
        return;
    }
    
    // Create MSALPublicClientApplication configuration
    MSALPublicClientApplicationConfig *b2cApplicationConfig = [[MSALPublicClientApplicationConfig alloc]
                                                                   initWithClientId:@"your-client-id"
                                                                   redirectUri:@"your-redirect-uri"
                                                                   authority:b2cAuthority];

    // Initialize MSALPublicClientApplication
    MSALPublicClientApplication *b2cApplication =
    [[MSALPublicClientApplication alloc] initWithConfiguration:b2cApplicationConfig error:&error];
    
    if (!b2cApplication)
    {
        // Handle error
        return;
    }
```

##### Swift

```swift
do{
    // Create B2C authority URL
    guard let authorityURL = URL(string: "https://login.microsoftonline.com/tfp/contoso.onmicrosoft.com/B2C_1_SignInPolicy") else {
        // Handle error
        return
    }
    let b2cAuthority = try MSALB2CAuthority(url: authorityURL)

    // Create MSALPublicClientApplication configuration
    let b2cApplicationConfig = MSALPublicClientApplicationConfig(clientId: "your-client-id", redirectUri: "your-redirect-uri", authority: b2cAuthority)

    // Initialize MSALPublicClientApplication
    let b2cApplication = try MSALPublicClientApplication(configuration: b2cApplicationConfig)
} catch {
    // Handle error
}
```

#### ソブリン クラウド

アプリがソブリン クラウドで実行されている場合は、 `MSALPublicClientApplication`の機関 URL の変更が必要になる場合があります。 次の例では、ドイツのMicrosoft Entra クラウドで動作するように機関 URL を設定します。

##### Objective-C

```obj
    NSURL *authorityURL = [NSURL URLWithString:@"https://login.microsoftonline.de/common"];
    MSALAuthority *sovereignAuthority = [MSALAuthority authorityWithURL:authorityURL error:&authorityError];
    
    if (!sovereignAuthority)
    {
        // Handle error
        return;
    }
    
    MSALPublicClientApplicationConfig *applicationConfig = [[MSALPublicClientApplicationConfig alloc]
                                                               initWithClientId:@"your-client-id"
                                                               redirectUri:@"your-redirect-uri"
                                                               authority:sovereignAuthority];

    MSALPublicClientApplication *sovereignApplication = [[MSALPublicClientApplication alloc] initWithConfiguration:applicationConfig error:&error];

    if (!sovereignApplication)
    {
        // Handle error
        return;
    }
```

##### Swift

```swift
do{
    guard let authorityURL = URL(string: "https://login.microsoftonline.de/common") else {
        //Handle error
        return
    }
    let sovereignAuthority = try MSALAuthority(url: authorityURL)
            
    let applicationConfig = MSALPublicClientApplicationConfig(clientId: "your-client-id", redirectUri: "your-redirect-uri", authority: sovereignAuthority)
            
    let sovereignApplication = try MSALPublicClientApplication(configuration: applicationConfig)
} catch {
    // Handle error
}
```

場合によっては、各ソブリン クラウドに異なるスコープを渡す必要があります。 送信するスコープは、使用しているリソースによって異なります。 たとえば、世界中のクラウドで `"https://graph.microsoft.com/user.read"` を使用し、ドイツのクラウドで `"https://graph.microsoft.de/user.read"` できます。

#### ユーザーを特定のテナントにサインインさせる

機関 URL が `"login.microsoftonline.com/common"` に設定されている場合、ユーザーはホーム テナントにサインインします。 ただし、一部のアプリではユーザーを別のテナントにサインインさせる必要があり、一部のアプリは 1 つのテナントでのみ動作します。

特定のテナントにユーザーをサインインさせるには、特定の機関で `MSALPublicClientApplication` を構成します。 例えば次が挙げられます。

`https://login.microsoftonline.com/dddd5555-eeee-6666-ffff-00001111aaaa`

Contoso テナントにサインインする場合は、以下を使用します。

`https://login.microsoftonline.com/contoso.onmicrosoft.com`

Contoso テナントにユーザーをサインインさせる方法を次に示します。

##### Objective-C

```obj
    NSURL *authorityURL = [NSURL URLWithString:@"https://login.microsoftonline.com/contoso.onmicrosoft.com"];
    MSALAADAuthority *tenantedAuthority = [[MSALAADAuthority alloc] initWithURL:authorityURL error:&authorityError];
    
    if (!tenantedAuthority)
    {
        // Handle error
        return;
    }
    
    MSALPublicClientApplicationConfig *applicationConfig = [[MSALPublicClientApplicationConfig alloc]
                                                               initWithClientId:@"your-client-id"
                                                               redirectUri:@"your-redirect-uri"
                                                               authority:tenantedAuthority];
    
    MSALPublicClientApplication *application =
    [[MSALPublicClientApplication alloc] initWithConfiguration:applicationConfig error:&error];
    
    if (!application)
    {
        // Handle error
        return;
    }
```

##### Swift

```swift
do{
    guard let authorityURL = URL(string: "https://login.microsoftonline.com/contoso.onmicrosoft.com") else {
        //Handle error
        return
    }    
    let tenantedAuthority = try MSALAADAuthority(url: authorityURL)
            
    let applicationConfig = MSALPublicClientApplicationConfig(clientId: "your-client-id", redirectUri: "your-redirect-uri", authority: tenantedAuthority)
            
    let application = try MSALPublicClientApplication(configuration: applicationConfig)
} catch {
    // Handle error
}
```

### サポートされている機関

#### MSALAuthority

`MSALAuthority` クラスは、MSAL 機関クラスの基本抽象クラスです。 `alloc`または`new`を使用してインスタンスを作成しないでください。 代わりに、サブクラスの 1 つを直接作成するか (`MSALAADAuthority`、 `MSALB2CAuthority`)、またはファクトリ メソッド `authorityWithURL:error:` を使用して、機関 URL を使用してサブクラスを作成します。

正規化された機関の URL を取得するには、 `url` プロパティを使用します。 権限の一部ではない追加のパラメーターとパス コンポーネントまたはフラグメントは、返された正規化された機関の URL には含まれません。

使用する権限に応じてインスタンス化できる `MSALAuthority` のサブクラスを次に示します。

#### MSALAADAuthority

`MSALAADAuthority`は、Microsoft Entra機関を表します。 機関 URL は次の形式にする必要があります。ここで、 `<port>` は省略可能です。 `https://<host>:<port>/<tenant>`

#### MSALB2CAuthority

`MSALB2CAuthority` は B2C 機関を表します。 既定では、B2C 機関の URL は次の形式にする必要があります。ここで、 `<port>` は省略可能です: `https://<host>:<port>/tfp/<tenant>/<policy>`。 ただし、MSAL では、他の任意の B2C 機関形式もサポートされています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/customize-webviews"} -->
## ブラウザーをカスタマイズする & WebViews (MSAL iOS/macOS)

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/customize-webviews
- Service: msal / msal-ios-mac
- Article date: 2024-02-19
- Summary: MSAL iOS/macOS ブラウザー エクスペリエンスをカスタマイズしてユーザーをサインインさせる方法について説明します。

対話型の認証には Web ブラウザーが必要です。 iOS および macOS 10.15 以降では、Microsoft Authentication Library (MSAL) は既定でシステム Web ブラウザー (アプリの上に表示される場合があります) を使用して、対話型認証を実行してユーザーをサインインします。 システム ブラウザーを使用すると、シングル サインオン (SSO) 状態を他のアプリケーションや Web アプリケーションと共有できるという利点があります。

次のような Web コンテンツを表示するための他のオプションに構成をカスタマイズすることで、エクスペリエンスを変更できます。

iOS の場合のみ:

- [SFAuthenticationSession](https://developer.apple.com/documentation/safariservices/sfauthenticationsession?language=objc)
- [SFSafariViewController](https://developer.apple.com/documentation/safariservices/sfsafariviewcontroller?language=objc)

iOS および macOS の場合:

- [ASWebAuthenticationSession](https://developer.apple.com/documentation/authenticationservices/aswebauthenticationsession?language=objc)
- [WKWebView](https://developer.apple.com/documentation/webkit/wkwebview?language=objc)。

macOS 用 MSAL では、古い OS バージョンでの `WKWebView` のみがサポートされます。 `ASWebAuthenticationSession` は macOS 10.15 以降でのみサポートされています。

### システム ブラウザー

iOS の場合、 `ASWebAuthenticationSession`、 `SFAuthenticationSession`、 `SFSafariViewController` はシステム ブラウザーと見なされます。 macOS の場合、 `ASWebAuthenticationSession` のみを使用できます。 一般に、システム ブラウザーは、Cookie やその他の Web サイト データを Safari ブラウザー アプリケーションと共有します。

既定では、MSAL は iOS バージョンを動的に検出し、そのバージョンで使用可能な推奨システム ブラウザーを選択します。 iOS 12 以降では、 `ASWebAuthenticationSession`されます。

#### iOS の既定の構成

| バージョン | Web ブラウザ |
| --- | --- |
| iOS 12 以降 | ASWebAuthenticationSession |
| iOS 11 | SFAuthenticationSession |
| iOS 10 | SFSafariViewController |

#### macOS の既定の構成

| バージョン | Web ブラウザ |
| --- | --- |
| macOS 10.15 以降 | ASWebAuthenticationSession |
| その他のバージョン | WKWebView |

開発者は、MSAL アプリ用に別のシステム ブラウザーを選択することもできます。

- `SFAuthenticationSession` は iOS 11 バージョンの `ASWebAuthenticationSession`です。
- `SFSafariViewController` は、より一般的な目的であり、Web を参照するためのインターフェイスを提供し、ログイン目的でも使用できます。 iOS 9 および 10 では、Cookie やその他の Web サイト データは Safari と共有されますが、iOS 11 以降では共有されません。

### アプリ内ブラウザー

[WKWebView](https://developer.apple.com/documentation/webkit/wkwebview) は、Web コンテンツを表示するアプリ内ブラウザーです。 Cookie や Web サイトのデータは、他の **WKWebView** インスタンスや Safari ブラウザーと共有されません。 WKWebView は、iOS と macOS の両方で使用できるクロスプラットフォーム ブラウザーです。

### Cookie の共有と SSO への影響

使用するブラウザーは、Cookie の共有方法により SSO エクスペリエンスに影響します。 次の表は、ブラウザーごとの SSO エクスペリエンスの概要を示しています。

| テクノロジ | ブラウザーの種類 | iOS の可用性 | macOS の可用性 | Cookie とその他のデータを共有する | MSAL の可用性 | SSO |
| --- | --- | --- | --- | --- | --- | --- |
| [ASWebAuthenticationSession](https://developer.apple.com/documentation/authenticationservices/aswebauthenticationsession) | システム | iOS12 以降 | macOS 10.15 以降 | はい | iOS および macOS 10.15 以降 | Safari インスタンスを含む |
| [SFAuthenticationSession](https://developer.apple.com/documentation/safariservices/sfauthenticationsession) | システム | iOS 11以降 | N/a | はい | iOS のみ | Safari インスタンスを含む |
| [SFSafariViewController](https://developer.apple.com/documentation/safariservices/sfsafariviewcontroller) | システム | iOS 11以降 | N/a | No | iOS のみ | いいえ\*\* |
| **SFSafariViewController** | システム | iOS10 | N/a | はい | iOS のみ | Safari インスタンスを含む |
| **WKWebView** | アプリ内 | iOS 8以降 | macOS 10.10 以降 | No | iOS と macOS | いいえ\*\* |

\*\* SSO を機能させるには、トークンをアプリ間で共有する必要があります。 これには、iOS 用のMicrosoft Authenticatorなどのトークン キャッシュまたはブローカー アプリケーションが必要です。

### 要求の既定のブラウザーを変更する

`MSALWebviewParameters`で次のプロパティを変更することで、UX 要件に応じてアプリ内ブラウザーまたは特定のシステム ブラウザーを使用できます。

```objc
@property (nonatomic) MSALWebviewType webviewType;
```

### 対話型要求ごとの変更

各要求は、`MSALInteractiveTokenParameters.webviewParameters.webviewType` API に渡す前に `acquireTokenWithParameters:completionBlock:` プロパティを変更することで、既定のブラウザーをオーバーライドするように構成できます。

さらに、MSAL では、`WKWebView` プロパティを設定してカスタム `MSALInteractiveTokenParameters.webviewParameters.customWebView`を渡すことがサポートされています。

例えば次が挙げられます。

Objective-C

```objc
UIViewController *myParentController = ...;
WKWebView *myCustomWebView = ...;
MSALWebviewParameters *webViewParameters = [[MSALWebviewParameters alloc] initWithAuthPresentationViewController:myParentController];
webViewParameters.webviewType = MSALWebviewTypeWKWebView;
webViewParameters.customWebview = myCustomWebView;
MSALInteractiveTokenParameters *interactiveParameters = [[MSALInteractiveTokenParameters alloc] initWithScopes:@[@"myscope"] webviewParameters:webViewParameters];

[app acquireTokenWithParameters:interactiveParameters completionBlock:completionBlock];
```

Swift

```swift
let myParentController: UIViewController = ...
let myCustomWebView: WKWebView = ...
let webViewParameters = MSALWebviewParameters(authPresentationViewController: myParentController)
webViewParameters.webviewType = MSALWebviewType.wkWebView
webViewParameters.customWebview = myCustomWebView
let interactiveParameters = MSALInteractiveTokenParameters(scopes: ["myscope"], webviewParameters: webViewParameters)

app.acquireToken(with: interactiveParameters, completionBlock: completionBlock)
```

カスタム Web ビューを使用する場合、通知は、表示されている Web コンテンツの状態を示すために使用されます。次に例を示します。

```objc
/*! Fired at the start of a resource load in the webview. The URL of the load, if available, will be in the @"url" key in the userInfo dictionary */
extern NSString *MSALWebAuthDidStartLoadNotification;

/*! Fired when a resource finishes loading in the webview. */
extern NSString *MSALWebAuthDidFinishLoadNotification;

/*! Fired when web authentication fails due to reasons originating from the network. Look at the @"error" key in the userInfo dictionary for more details.*/
extern NSString *MSALWebAuthDidFailNotification;

/*! Fired when authentication finishes */
extern NSString *MSALWebAuthDidCompleteNotification;

/*! Fired before ADAL invokes the broker app */
extern NSString *MSALWebAuthWillSwitchToBrokerApp;
```

#### オプション

MSAL でサポートされているすべての Web ブラウザーの種類は、[MSALWebviewType 列挙型](https://github.com/AzureAD/microsoft-authentication-library-for-objc/blob/master/MSAL/src/public/MSALDefinitions.h#L47)で宣言されています

```objc
typedef NS_ENUM(NSInteger, MSALWebviewType)
{
    /**
     For iOS 11 and up, uses AuthenticationSession (ASWebAuthenticationSession or SFAuthenticationSession).
     For older versions, with AuthenticationSession not being available, uses SafariViewController.
     For macOS 10.15 and above uses ASWebAuthenticationSession
     For older macOS versions uses WKWebView
     */
    MSALWebviewTypeDefault,

    /** Use ASWebAuthenticationSession where available.
     On older iOS versions uses SFAuthenticationSession
     Doesn't allow any other webview type, so if either of these are not present, fails the request*/
    MSALWebviewTypeAuthenticationSession,

#if TARGET_OS_IPHONE

    /** Use SFSafariViewController for all versions. */
    MSALWebviewTypeSafariViewController,

#endif
    /** Use WKWebView */
    MSALWebviewTypeWKWebView,
};
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/error-handling-ios"} -->
## iOS/macOS の MSAL でエラーと例外を処理する

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/error-handling-ios
- Service: msal / msal-ios-mac
- Article date: 2024-02-19
- Summary: iOS/macOS アプリケーションの MSAL でエラーと例外、条件付きアクセス要求チャレンジ、再試行を処理する方法について説明します。

この記事では、さまざまな種類のエラーの概要と、一般的なサインイン エラーを処理するための推奨事項について説明します。

### MSAL エラー処理の基本

Microsoft Authentication Library (MSAL) の例外は、エンド ユーザーに表示されるのではなく、アプリ開発者がトラブルシューティングを行うために使用されます。 例外メッセージはローカライズされません。

例外とエラーを処理する場合は、例外の種類自体とエラー コードを使用して例外を区別できます。 エラー コードの一覧については、[認証と承認のエラー コードMicrosoft Entra](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes)参照してください。

サインイン エクスペリエンス中に、同意、条件付きアクセス (MFA、デバイス管理、場所ベースの制限)、トークンの発行と利用、およびユーザー プロパティに関するエラーが発生する場合があります。

次のセクションでは、アプリのエラー処理の詳細について説明します。

### iOS/macOS 用 MSAL でのエラー処理

iOS および macOS の MSAL エラーの完全な一覧は、 [MSALError 列挙型](https://github.com/AzureAD/microsoft-authentication-library-for-objc/blob/master/MSAL/src/public/MSALError.h#L128)に記載されています。

MSAL で生成されたすべてのエラーは、 `MSALErrorDomain` ドメインで返されます。

システム エラーの場合、MSAL はシステム API から元の `NSError` を返します。 たとえば、ネットワーク接続がないためにトークンの取得が失敗した場合、MSAL は `NSURLErrorDomain` ドメインと `NSURLErrorNotConnectedToInternet` コードでエラーを返します。

クライアント側では、少なくとも次の 2 つの MSAL エラーを処理することをお勧めします。

- `MSALErrorInteractionRequired`: ユーザーは対話型の要求を行う必要があります。 認証セッションの期限切れや追加の認証要件の必要性など、このエラーの原因となる可能性のある条件は多数あります。 MSAL 対話型トークン取得 API を呼び出して復旧します。
- `MSALErrorServerDeclinedScopes`:一部またはすべてのスコープが拒否されました。 許可されたスコープのみを続行するか、サインイン プロセスを停止するかを決定します。

Note

`MSALInternalError`列挙型は、参照とデバッグにのみ使用する必要があります。 実行時にこれらのエラーを自動的に処理しないでください。 アプリで `MSALInternalError`に該当するエラーのいずれかが発生した場合は、発生した内容を説明する一般的なユーザー向けのメッセージを表示できます。

たとえば、 `MSALInternalErrorBrokerResponseNotReceived` は、ユーザーが認証を完了せず、アプリに手動で戻したことを意味します。 この場合、アプリには、認証が完了しなかったことを説明する一般的なエラー メッセージが表示され、再認証を試みるように提案する必要があります。

次の Objective-C サンプル コードは、一般的なエラー状態を処理するためのベスト プラクティスを示しています。

```objc
    MSALInteractiveTokenParameters *interactiveParameters = ...;
    MSALSilentTokenParameters *silentParameters = ...;
    
    MSALCompletionBlock completionBlock;
    __block __weak MSALCompletionBlock weakCompletionBlock;
    
    weakCompletionBlock = completionBlock = ^(MSALResult *result, NSError *error)
    {
        if (!error)
        {
            // Use result.accessToken
            NSString *accessToken = result.accessToken;
            return;
        }
        
        if ([error.domain isEqualToString:MSALErrorDomain])
        {
            switch (error.code)
            {
                case MSALErrorInteractionRequired:
                {
                    // Interactive auth will be required
                    [application acquireTokenWithParameters:interactiveParameters
                                            completionBlock:weakCompletionBlock];
                    
                    break;
                }
                    
                case MSALErrorServerDeclinedScopes:
                {
                    // These are list of granted and declined scopes.
                    NSArray *grantedScopes = error.userInfo[MSALGrantedScopesKey];
                    NSArray *declinedScopes = error.userInfo[MSALDeclinedScopesKey];
                    
                    // To continue acquiring token for granted scopes only, do the following
                    silentParameters.scopes = grantedScopes;
                    [application acquireTokenSilentWithParameters:silentParameters
                                                  completionBlock:weakCompletionBlock];
                    
                    // Otherwise, instead, handle error fittingly to the application context
                    break;
                }
                    
                case MSALErrorServerProtectionPoliciesRequired:
                {
                    // Integrate the Intune SDK and call the
                    // remediateComplianceForIdentity:silent: API.
                    // Handle this error only if you integrated Intune SDK.
                    // See more info here: https://aka.ms/intuneMAMSDK
                    
                    break;
                }
                    
                case MSALErrorUserCanceled:
                {
                    // The user cancelled the web auth session.
                    // You may want to ask the user to try again.
                    // Handling of this error is optional.
                    
                    break;
                }
                    
                case MSALErrorInternal:
                {
                    // Log the error, then inspect the MSALInternalErrorCodeKey
                    // in the userInfo dictionary.
                    // Display generic error message to the end user
                    // More detailed information about the specific error
                    // under MSALInternalErrorCodeKey can be found in MSALInternalError enum.
                    NSLog(@"Failed with error %@", error);
                    
                    break;
                }
                    
                default:
                    NSLog(@"Failed with unknown MSAL error %@", error);
                    
                    break;
            }
            
            return;
        }
        
        // Handle no internet connection.
        if ([error.domain isEqualToString:NSURLErrorDomain] && error.code == NSURLErrorNotConnectedToInternet)
        {
            NSLog(@"No internet connection.");
            return;
        }
        
        // Other errors may require trying again later,
        // or reporting authentication problems to the user.
        NSLog(@"Failed with error %@", error);
    };
    
    // Acquire token silently
    [application acquireTokenSilentWithParameters:silentParameters
                                  completionBlock:completionBlock];

     // or acquire it interactively.
     [application acquireTokenWithParameters:interactiveParameters
                             completionBlock:completionBlock];
```

```swift
    let interactiveParameters: MSALInteractiveTokenParameters = ...
    let silentParameters: MSALSilentTokenParameters = ...
            
    var completionBlock: MSALCompletionBlock!
    completionBlock = { (result: MSALResult?, error: Error?) in
                
        if let result = result
        {
            // Use result.accessToken
            let accessToken = result.accessToken
            return
        }

        guard let error = error as NSError? else { return }

        if error.domain == MSALErrorDomain, let errorCode = MSALError(rawValue: error.code)
        {
            switch errorCode
            {
                case .interactionRequired:
                    // Interactive auth will be required
                    application.acquireToken(with: interactiveParameters, completionBlock: completionBlock)

                case .serverDeclinedScopes:
                    let grantedScopes = error.userInfo[MSALGrantedScopesKey]
                    let declinedScopes = error.userInfo[MSALDeclinedScopesKey]

                    if let scopes = grantedScopes as? [String] {
                        silentParameters.scopes = scopes
                        application.acquireTokenSilent(with: silentParameters, completionBlock: completionBlock)
                    }
                        
                    case .serverProtectionPoliciesRequired:
                        // Integrate the Intune SDK and call the
                        // remediateComplianceForIdentity:silent: API.
                        // Handle this error only if you integrated Intune SDK.
                        // See more info here: https://aka.ms/intuneMAMSDK
                        break
                        
                    case .userCanceled:
                       // The user cancelled the web auth session.
                       // You may want to ask the user to try again.
                       // Handling of this error is optional.
                       break
                        
                    case .internal:
                        // Log the error, then inspect the MSALInternalErrorCodeKey
                        // in the userInfo dictionary.
                        // Display generic error message to the end user
                        // More detailed information about the specific error
                        // under MSALInternalErrorCodeKey can be found in MSALInternalError enum.
                        print("Failed with error \(error)");
                        
                    default:
                        print("Failed with unknown MSAL error \(error)")
            }
        }
                
        // Handle no internet connection.
        if error.domain == NSURLErrorDomain && error.code == NSURLErrorNotConnectedToInternet
        {
            print("No internet connection.")
            return
        }
                
        // Other errors may require trying again later,
        // or reporting authentication problems to the user.
        print("Failed with error \(error)");    
    }
   
    // Acquire token silently
    application.acquireToken(with: interactiveParameters, completionBlock: completionBlock)
 
    // or acquire it interactively.
    application.acquireTokenSilent(with: silentParameters, completionBlock: completionBlock)
```

### 条件付きアクセスと要求の課題

トークンをサイレントで取得すると、アクセスしようとしている API で MFA ポリシーなどの [条件付きアクセス要求チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-conditional-access-dev-guide) が必要な場合、アプリケーションでエラーが発生する可能性があります。

このエラーを処理するパターンは、MSAL を使用して対話形式でトークンを取得することです。 これにより、ユーザーにプロンプトが表示され、必要な条件付きアクセス ポリシーを満たす機会が提供されます。

場合によっては、条件付きアクセスが必要な API を呼び出す際に、API から返されるエラー内でクレーム チャレンジを受け取ることがあります。 たとえば、条件付きアクセス ポリシーでマネージド デバイス (Intune) を使用する場合、エラーは [AADSTS53000 のようになります。このリソースや同様のリソースにアクセスするには、デバイスを管理する必要があります](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes) 。 この場合、取得トークン呼び出しで要求を渡して、ユーザーが適切なポリシーを満たすように求めることができます。

iOS および macOS 用の MSAL を使用すると、対話型トークン取得シナリオとサイレント トークン取得シナリオの両方で特定の要求を要求できます。

カスタム要求を要求するには、`claimsRequest`または`MSALSilentTokenParameters`で`MSALInteractiveTokenParameters`を指定します。

詳細については、「 [iOS および macOS 用の MSAL を使用してカスタム要求を要求](https://learn.microsoft.com/ja-jp/entra/msal/objc/request-custom-claims) する」を参照してください。

### エラーと例外の後の再試行

MSAL を呼び出すときに、独自の再試行ポリシーを実装する必要があります。 MSAL では、Microsoft Entra サービスへの HTTP 呼び出しが行われ、エラーが発生することがあります。 たとえば、ネットワークがダウンしたり、サーバーが過負荷になったりする可能性があります。

#### HTTP 429

サービス トークン サーバー (STS) が多すぎる要求でオーバーロードされると、HTTP エラー 429 が返され、 `Retry-After` 応答フィールドで再試行できるまでの時間に関するヒントが返されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/howto-v2-keychain-objc"} -->
## キーチェーンの構成

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/howto-v2-keychain-objc
- Service: msal / msal-ios-mac
- Article date: 2024-02-19
- Summary: アプリがキーチェーンにトークンをキャッシュできるようにキーチェーンを構成する方法について説明します。

iOS および macOS 用のMicrosoft Authentication Library (MSAL) がユーザーをサインインさせるか、トークンを更新すると、キーチェーンにトークンをキャッシュしようとします。 キーチェーン内のトークンをキャッシュすると、MSAL は、同じ Apple 開発者によって配布される複数のアプリ間でサイレント シングル サインオン (SSO) を提供できます。 SSO は、キーチェーン アクセス グループ機能を使用して実現されます。 詳細については、Apple の [キーチェーン アイテムに関するドキュメントを参照してください](https://developer.apple.com/documentation/security/keychain_services/keychain_items/sharing_access_to_keychain_items_among_a_collection_of_apps?language=objc)。

この記事では、MSAL がキャッシュされたトークンを iOS および macOS キーチェーンに書き込むことができるようにアプリの権利を構成する方法について説明します。

### 既定のキーチェーン アクセス グループ

#### iOS

iOS 上の MSAL では、既定で `com.microsoft.adalcache` アクセス グループが使用されます。 これにより、同じ発行元の複数のアプリ間で最高の SSO エクスペリエンスが保証されます。

iOS では、Xcode の **プロジェクト設定**&gt;**Capabilities**&gt;**Keychain Sharing** で、`com.microsoft.adalcache`キーチェーングループをアプリのエンタイトルメントに追加します。

#### macOS

macOS 上の MSAL では、既定でアクセス グループ `com.microsoft.identity.universalstorage` 使用されます。

macOS では、iOS と同様に、**Project settings**&gt;**Capabilities**&gt;**Keychain Sharing** の Xcode 上で、アプリのエンタイトルメントに `com.microsoft.identity.universalstorage` キーチェーングループを追加します。

### カスタム キーチェーン アクセス グループ

別のキーチェーン アクセス グループを使用する場合は、次のように、`MSALPublicClientApplicationConfig`を作成する前に、`MSALPublicClientApplication`を作成するときにカスタム グループを渡すことができます。

## [Objective-C](#tab/objc)
```objc
MSALPublicClientApplicationConfig *config = [[MSALPublicClientApplicationConfig alloc] initWithClientId:@"your-client-id"
                                                                                            redirectUri:@"your-redirect-uri"
                                                                                              authority:nil];
    
config.cacheConfig.keychainSharingGroup = @"custom-group";
    
MSALPublicClientApplication *application = [[MSALPublicClientApplication alloc] initWithConfiguration:config error:nil];
    
// Now call `acquiretoken`. 
// Tokens will be saved into the "custom-group" access group
// and only shared with other applications declaring the same access group
```

## [速い](#tab/swift)
```swift
let config = MSALPublicClientApplicationConfig(clientId: "your-client-id",
                                            redirectUri: "your-redirect-uri",
                                              authority: nil)
config.cacheConfig.keychainSharingGroup = "custom-group"
        
do {
  let application = try MSALPublicClientApplication(configuration: config)
  // continue on with application          
} catch let error as NSError {
  // handle error here
}       
```

---

### キーチェーン共有を無効にする

複数のアプリ間で SSO 状態を共有しない場合、またはキーチェーン アクセス グループを使用しない場合は、キーチェーン グループとしてアプリケーション バンドル ID を渡してキーチェーン共有を無効にします。

## [Objective-C](#tab/objc)
```objc
config.cacheConfig.keychainSharingGroup = [[NSBundle mainBundle] bundleIdentifier];
```

## [速い](#tab/swift)
```swift
if let bundleIdentifier = Bundle.main.bundleIdentifier {
    config.cacheConfig.keychainSharingGroup = bundleIdentifier
}
```

---

### -34018 エラーを処理する (項目をキーチェーンに設定できませんでした)

エラー -34018 は、通常、キーチェーンが正しく構成されていないことを意味します。 MSAL で構成されているキーチェーン アクセス グループが、エンタイトルメントで構成されているキーチェーン アクセス グループと一致していることを確認します。

### アプリケーションが正しく署名されていることを確認する

macOS では、開発者が署名しなくてもアプリケーションを実行できます。 MSAL のほとんどの機能は引き続き機能しますが、キーチェーン アクセスによる SSO ではアプリケーションに署名する必要があります。 複数のキーチェーン プロンプトが表示される場合は、アプリケーションの署名が有効であることを確認してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/install-and-configure-msal"} -->
## iOS/macOS 用の MSAL をインストールして構成する

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/install-and-configure-msal
- Service: msal / msal-ios-mac
- Article date: 2024-03-11
- Summary: MSAL をインストールし、ライブラリを使用するようにプロジェクトを構成する方法について説明します

### CocoaPods を使用してインストール

##### CocoaPods のインストール

[CocoaPods](https://cocoapods.org) は、Swift および Objective-C Cocoa プロジェクトの依存関係マネージャーです。 次のコマンドを使用して、Ruby gem としてインストールできます。

```
$ sudo gem install cocoapods
```

>
> Ruby のセットアップによっては、 `sudo` が必要な場合と必要ない場合があります。

##### Podfile に MSAL を含める

**ブラウザー委任認証の場合:**

[CocoaPods](http://cocoapods.org/)を使って、target: の下の`Podfile`に`MSAL`を追加することでインストールできます。

```
use_frameworks!
 
target 'your-target-here' dopod 'MSAL'
end
```

**ネイティブ認証の場合:**

iOS アプリケーションで MSAL によって提供されるネイティブ認証機能を使用するには、次のように`native-auth`依存関係のサブスペックとして`MSAL`を指定する必要があります。

```
use_frameworks!
 
target 'your-target-here' dopod 'MSAL/native-auth'
end
```

`native-auth`サブスペックを使用している場合は、`use_frameworks!`に`Podfile`設定を含める必要があります。

注: MSAL の特定のブランチまたはタグをチェックアウトする場合は、CocoaPods が MSAL 依存関係を検出するように、:submodules =&gt; true フラグをポッドファイルに追加する必要があります

```
pod 'MSAL', :git => 'https://github.com/AzureAD/microsoft-authentication-library-for-objc', :branch => 'dev', :submodules => true
```

その後、 `pod install` (新しい PodFile の場合) または `pod update` (既存の PodFile の場合) を実行して、最新バージョンの MSAL を取得できます。

以降の `pod update` の呼び出しも、MSAL の最新リリース バージョンに更新されます。

PodFile の設定の詳細については、 [CocoaPods](https://guides.cocoapods.org/using/the-podfile.html) を参照してください

### Carthage を使用したインストール

[Carthage](https://github.com/Carthage/Carthage) は、一般的な依存関係マネージャー MSAL でサポートされているもう 1 つの方法です。 Carthage を使用したサンプルを次に示します。

###### iOS、tvOS、または watchOS 用にビルドする場合

1. Web サイトからダウンロードするか、Homebrew `brew install carthage`を使用している場合は、Mac に Carthage をインストールします。
2. Github でこのプロジェクトの MSAL ライブラリを一覧表示する `Cartfile` を作成する必要があります。

```
github "AzureAD/microsoft-authentication-library-for-objc" "dev"
```

注: これにより、Carthage が開発ブランチを指すので、常に最新の公式リリースを入手できます。 特定のバージョンを使用する場合は、次の操作を行うことができます。

```
github "AzureAD/microsoft-authentication-library-for-objc" == <latest_released_version>
```

1. `carthage update` を実行します。 これにより、依存関係が `Carthage/Checkouts` フォルダーにフェッチされ、MSAL ライブラリがビルドされます。
2. アプリケーション ターゲットの [全般] 設定タブの [リンクされたフレームワークとライブラリ] セクションで、ディスク上の `MSAL.framework` フォルダーから`Carthage/Build`をドラッグ アンド ドロップします。
3. アプリケーション ターゲットの [ビルド フェーズ] 設定タブで、[+] アイコンをクリックし、[新しい実行スクリプト フェーズ] を選択します。 シェルを指定する実行スクリプト (例: `/bin/sh`) を作成し、シェルの下のスクリプト領域に次の内容を追加します。

```sh
/usr/local/bin/carthage copy-frameworks
```

「Input Files」の下に、使用するフレームワークのパスを追加します。例:

```
$(SRCROOT)/Carthage/Build/iOS/MSAL.framework
```

このスクリプトは、ユニバーサル バイナリによってトリガーされる [App Store 申請のバグ](http://www.openradar.me/) を回避し、アーカイブ時に必要なビットコード関連のファイルと dSYM が確実にコピーされるようにします。

ビルドされた製品ディレクトリにコピーされたデバッグ情報を使用すると、ブレークポイントで停止するたびに Xcode でスタック トレースをシンボル化できます。 これにより、デバッガーでサードパーティのコードをステップ 実行することもできます。

アプリケーションをアーカイブして App Store または TestFlight に送信する場合、Xcode はこれらのファイルをアプリケーションの `.xcarchive` バンドルの dSYMs サブディレクトリにもコピーします。

### Swift パッケージを使用した MSAL のインストール

`MSAL`を[迅速なパッケージ依存関係](https://developer.apple.com/documentation/swift_packages/distributing_binary_frameworks_as_swift_packages)として追加できます。 MSAL バージョン 1.1.14 以降では、SWIFT パッケージとしての MSAL バイナリ フレームワークの配布を利用できます。

1. Xcode でプロジェクトの場合は、[ファイル] → [Swift パッケージ] → [パッケージ依存関係の追加]をクリックします。
2. 依存関係を追加するプロジェクトを選択する
3. 入力: パッケージ リポジトリの URL としてhttps://github.com/AzureAD/microsoft-authentication-library-for-objc
4. パッケージ オプションを選択:
    1. ルール → ブランチ : メイン (最新の MSAL リリースの場合)
    2. ルール → バージョン → 完全一致: [リリースバージョン &gt;= 1.1.14] (特定のリリースバージョンの場合)

問題が発生した場合は、未処理の SPM/Xcode バグがあるかどうかを確認してください。 発生したいくつかのバグの回避策:

- プロジェクトにプラグインがある場合は、 [CFBundleIdentifier の競合が発生する可能性があります。各バンドルには、一意のバンドル識別子エラーが必要です](https://github.com/AzureAD/microsoft-authentication-library-for-objc/issues/737#issuecomment-767311138) 。 [Workaround](https://github.com/AzureAD/microsoft-authentication-library-for-objc/issues/737#issuecomment-767990771)
- アーカイブ中、エラー: "IPA 処理に失敗しました" UserInfo={NSLocalizedDescription=IPA processing failed}。 [Workaround](https://github.com/AzureAD/microsoft-authentication-library-for-objc/issues/737#issuecomment-767990771)
- macOS アプリの場合、"Command CodeSign が 0 以外の終了コードで失敗しました" というエラーが発生しました。 [Workaround](https://github.com/AzureAD/microsoft-authentication-library-for-objc/issues/737#issuecomment-770056675)

### Git サブモジュールを使用して MSAL をインストールする

プロジェクトが Git リポジトリで管理されている場合は、MSAL を git サブモジュールとして含めることができます。 まず、GitHub リリース ページで最新のリリース タグを確認します。 &lt;latest\_release\_tag&gt;をそのバージョンに置き換えます。

- `git submodule add https://github.com/AzureAD/microsoft-authentication-library-for-objc msal`
- `cd msal`
- `git checkout tags/<latest_release_tag>`
- `git submodule update --init --recursive`
- `cd ..`
- `git add msal`
- `git commit -m "Use MSAL git submodule at <latest_release_tag>"`
- `git push`

### MSAL を使用するようにプロジェクトを構成する

#### プロジェクトへの MSAL の追加

1. [Microsoft Entra管理センター](https://entra.microsoft.com/signin/index/)でアプリを登録します。
2. アプリケーションのリダイレクト URI を登録してください。 次の形式にする必要があります。

`msauth.$(PRODUCT_BUNDLE_IDENTIFIER)://auth`

1. 新しいキーチェーン グループをプロジェクトの機能に追加します。 キーチェーン グループは、iOS で `com.microsoft.adalcache` し、macOS で `com.microsoft.identity.universalstorage` する必要があります。

[キーチェーン グループ](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-v2-keychain-objc)と [MSAL のサイレント SSO](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-sign-on-macos-ios) の詳細を参照してください。

##### iOS のみの手順:

1. アプリケーションのリダイレクト URI スキームを `Info.plist` ファイルに追加する

```xml
<key>CFBundleURLTypes</key>
<array>
    <dict>
        <key>CFBundleURLSchemes</key>
        <array>
            <string>msauth.$(PRODUCT_BUNDLE_IDENTIFIER)</string>
        </array>
    </dict>
</array>
```

1. `LSApplicationQueriesSchemes`を追加して、インストールされている場合はMicrosoft Authenticatorを呼び出せるようにします。

Xcode 11 以降でアプリをコンパイルする場合は、"msauthv3" スキームが必要であることに注意してください。

```xml
<key>LSApplicationQueriesSchemes</key>
<array><string>msauthv2</string><string>msauthv3</string>
</array>
```

[MSAL のリダイレクト URI の構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/reply-url)について詳しくは、以下をご覧ください。

1. コールバックを処理するには、次を `appDelegate`に追加します。

##### Swift

```swift
func application(_ app: UIApplication, open url: URL, options: [UIApplication.OpenURLOptionsKey : Any] = [:]) -> Bool {
        return MSALPublicClientApplication.handleMSALResponse(url, sourceApplication: options[UIApplication.OpenURLOptionsKey.sourceApplication] as? String)
}
```

##### Objective-C

```obj
- (BOOL)application:(UIApplication *)app
            openURL:(NSURL *)url
            options:(NSDictionary<UIApplicationOpenURLOptionsKey,id> *)options
{
    return [MSALPublicClientApplication handleMSALResponse:url 
                                         sourceApplication:options[UIApplicationOpenURLOptionsSourceApplicationKey]];
}
```

**iOS 13 以降で UISceneDelegate を採用した場合**は、APPDelegate ではなく UISceneDelegate の適切なデリゲート メソッドに MSAL コールバックを配置する必要があることに注意してください。 MSAL `handleMSALResponse:sourceApplication:` の呼び出しは URL ごとに 1 回のみにする必要があります。 以前の iOS との互換性を保持するために UISceneDelegate と UIApplicationDelegate の両方をサポートしている場合は、MSAL コールバックを両方のファイルに配置する必要があります。

##### Swift

```swift
func scene(_ scene: UIScene, openURLContexts URLContexts: Set<UIOpenURLContext>) {
        
        guard let urlContext = URLContexts.first else {
            return
        }
        
        let url = urlContext.url
        let sourceApp = urlContext.options.sourceApplication
        
        MSALPublicClientApplication.handleMSALResponse(url, sourceApplication: sourceApp)
    }
```

##### Objective-C

```objective
- (void)scene:(UIScene *)scene openURLContexts:(NSSet<UIOpenURLContext *> *)URLContexts
{
    UIOpenURLContext *context = URLContexts.anyObject;
    NSURL *url = context.URL;
    NSString *sourceApplication = context.options.sourceApplication;
    
    [MSALPublicClientApplication handleMSALResponse:url sourceApplication:sourceApplication];
}
```

##### macOS のみの手順:

1. アプリケーションが有効な開発証明書で署名されていることを確認します。 MSAL は引き続き符号なしモードで動作しますが、キャッシュの永続化に関して動作が異なります。

#### Apple デバイス用の Microsoft Enterprise SSO プラグイン

Microsoftは最近、[Enterprise Single Sign-On](https://developer.apple.com/documentation/authenticationservices) と呼ばれる新しく発表された Apple 機能を使用する新しいプラグインをリリースしました。 Apple デバイス用の Microsoft Enterprise SSO プラグインには、次の利点があります。

- Microsoft Authenticatorアプリで自動的に配信され、任意の MDM で有効にすることができます。
- Apple の Enterprise Single Sign-On 機能をサポートするすべてのアプリケーションで、Active Directory参加済みアカウントにシームレスな SSO を提供します。
- 近日公開予定: デバイス上の Safari ブラウザーとアプリケーション間でシームレスな SSO を提供します。

MSAL 1.1.0 以降では、デバイス上で Microsoft Enterprise SSO プラグインが有効になっている場合、Microsoft Authenticator アプリの代わりに自動的にそれが使用されます。 テナントで Microsoft Enterprise SSO プラグインを使用するには、MDM プロファイルで有効にする必要があります。

デバイスの Microsoft Enterprise SSO プラグインの構成の[詳細については](https://learn.microsoft.com/ja-jp/entra/identity-platform/apple-sso-plugin)、[こちらを参照](https://learn.microsoft.com/ja-jp/entra/identity-platform/apple-sso-plugin)してください

#### 単一アカウント モード

アプリで一度に 1 人のサインイン ユーザーのみをサポートする必要がある場合、MSAL はサインインしたアカウントを簡単に読み取る方法を提供します。 この API は、共有デバイスとして構成されているデバイスで実行するアプリケーションを構築する場合にも使用する必要があります。つまり、1 つの企業デバイスが複数の従業員間で共有されます。 従業員は自分のデバイスにサインインし、顧客情報にすばやくアクセスできます。 シフトまたはタスクが完了すると、共有デバイス上のすべてのアプリからサインアウトできるようになります。

現在のアカウントを取得する方法を示すコード スニペットを次に示します。 アプリがフォアグラウンドになるたびに、または機密性の高い操作を実行する前に API を呼び出して、サインインしているアカウントの変更を検出する必要があります。

##### Swift

```swift
let msalParameters = MSALParameters()
msalParameters.completionBlockQueue = DispatchQueue.main
                
application.getCurrentAccount(with: msalParameters, completionBlock: { (currentAccount, previousAccount, error) in
            // currentAccount is the currently signed in account// previousAccount is the previously signed in account if any
})
```

##### Objective-C

```objective
MSALParameters *parameters = [MSALParameters new];
parameters.completionBlockQueue = dispatch_get_main_queue();
        
[application getCurrentAccountWithParameters:parameters
                             completionBlock:^(MSALAccount * _Nullable account, MSALAccount * _Nullable previousAccount, NSError * _Nullable error)
{// currentAccount is the currently signed in account// previousAccount is the previously signed in account if any
}];
```

#### 複数アカウント モード

MSAL には、MSAL キャッシュに存在することを許可された複数のアカウントに対してクエリを実行するパブリック API も用意されています。

1. アンブレラ ヘッダー MSAL-umbrella.h がインポートされていることを確認します (Swift 用の MSAL のみ)
2. 構成を作成し、それを使用してアプリケーション オブジェクトを初期化する
3. また、アカウント識別子を使用して 'MSALAccountEnumerationParameters' オブジェクトを初期化します。 各 MSALAccount オブジェクトには、"identifier" という名前のパラメーターがあります。これは、指定された MSALAccount オブジェクトに関連付けられている一意のアカウント識別子を表します。 主要な検索条件として使用することをお勧めします。
4. 次に、列挙パラメーターを使用して、アプリケーション オブジェクトから API "accountsFromDeviceForParameters" を呼び出します。 MSAL キャッシュに複数のアカウントがある場合は、前の手順で指定したアカウント識別子を持つ MSALAccounts を含む配列が返されます。
5. MSAL アカウントが取得されたら、トークンの取得サイレント操作を呼び出します

##### Swift

```swift
#import MSAL //Make sure to import MSAL  

let config = MSALPublicClientApplicationConfig(clientId:clientId
                                           	redirectUri:redirectUri
                                            	authority:authority)
guard let application = MSALPublicClientApplication(configuration: config) else { return }

let accountIdentifier = "9f4880d8-80ba-4c40-97bc-f7a23c703084.f645ad92-e38d-4d1a-b510-d1b09a74a8ca"
let parameters = MSALAccountEnumerationParameters(identifier:accountIdentifier)

var scopeArr = ["https://graph.microsoft.com/.default"]

if #available(macOS 10.15, *)
{ application.accountsFromDeviceForParameters(with: parameters, completionBlock:{(accounts, error) in
         if let error = error 
         {
            //Handle error
         }
         
         guard let accountObjs = accounts else {return}
         
         let tokenParameters = MSALSilentTokenParameters(scopes:scopeArr, account: accountObjs[0]);
                                                                                                   
         application.acquireTokenSilentWithParameters(with: tokenParameters, completionBlock:{(result, error) in 
                     if let error = error
                     {
                         //handle error
                     }
                                       
                     guard let resp = result else {return} //process result
                                                                                             
         })                                                               
                                                                                                                                                             
   })
  
}
```

##### Objective-C

```objective
//import other key libraries  
#import "MSAL-umbrella.h" //Make sure to import umbrella file 

    MSALPublicClientApplicationConfig *config = [[MSALPublicClientApplicationConfig alloc] initWithClientId:clientId
     redirectUri:redirectUri
       authority:authority];

    MSALPublicClientApplication *application = [[MSALPublicClientApplication alloc] initWithConfiguration:config error:&error];
    MSALAccountEnumerationParameters *parameters = [[MSALAccountEnumerationParameters alloc] initWithIdentifier:@"9f4880d8-80ba-4c40-97bc-f7a23c703084.f645ad92-e38d-4d1a-b510-d1b09a74a8ca"]; //init with account identifier

    NSArray<NSString *> *scopeArr = [[NSArray alloc] initWithObjects: @"https://graph.microsoft.com/.default",nil]; //define scope

    if (@available(macOS 10.15, *)) //Currently, this public API requires macOs version 10.15 or greater.
    {
        [application accountsFromDeviceForParameters:parameters
                                     completionBlock:^(NSArray<MSALAccount *> * _Nullable accounts, __unused NSError * _Nullable error)
        {
            if (error)
            {
              //Log error & return 
            }
          
            if (accounts)
            {
                NSLog(@"hi there");
                MSALSilentTokenParameters *tokenParameters = [[MSALSilentTokenParameters alloc] initWithScopes:scopeArr account:accounts[0]];

                [application acquireTokenSilentWithParameters:tokenParameters
                                completionBlock:^(MSALResult * _Nullable result, NSError * _Nullable error)
                 {
                    if (error)
                    {
                        //Log Error & return 
                    }
                    if (result)
                    {
                        //process result
                    }
                }
                 ];
            }
     
        }];
    }
```

#### 共有デバイス モードを検出する

次のコードを使用して、デバイスが共有として構成されているかどうかなど、現在のデバイス構成を読み取ります。

##### Swift

```swift
application.getDeviceInformation(with: nil, completionBlock: { (deviceInformation, error) in
                guard let deviceInfo = deviceInformation else {	return}
                let isSharedDevice = deviceInfo.deviceMode == .shared// Change your app UX if needed
})
```

##### Objective-C

```objective
[application getDeviceInformationWithParameters:nil
                                completionBlock:^(MSALDeviceInformation * _Nullable deviceInformation, NSError * _Nullable error)
{if (!deviceInformation){	return;}
            BOOL isSharedDevice = deviceInformation.deviceMode == MSALDeviceModeShared;// Change your app UX if needed
}];
```

#### サインアウトを実装する

アプリからアカウントをサインアウトするには、MSAL のサインアウト API を呼び出します。 必要に応じて、ブラウザーからサインアウトすることもできます。 MSAL が共有デバイスで実行されている場合、サインアウト API はユーザーのデバイス上のすべてのアプリからグローバルにサインアウトします。

##### Swift

```swift
let account = .... /* account retrieved above */

let signoutParameters = MSALSignoutParameters(webviewParameters: self.webViewParameters!)
signoutParameters.signoutFromBrowser = false
            
application.signout(with: account, signoutParameters: signoutParameters, completionBlock: {(success, error) in
                if let error = error {	// Signout failed	return}
                // Sign out completed successfully
})
```

##### Objective-C

```objective
MSALAccount *account = ... /* account retrieved above */;
        
MSALSignoutParameters *signoutParameters = [[MSALSignoutParameters alloc] initWithWebviewParameters:webViewParameters];
signoutParameters.signoutFromBrowser = NO;
        
[application signoutWithAccount:account signoutParameters:signoutParameters completionBlock:^(BOOL success, NSError * _Nullable error)
{if (!success){	// Signout failed	return;}
            // Sign out completed successfully
}];
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/ios-13-and-macos-10.15-support-in-msal"} -->
## MSAL での iOS 13 のサポート

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/ios-13-and-macos-10.15-support-in-msal
- Service: msal / msal-ios-mac
- Article date: 2024-02-19
- Summary: MSAL での iOS 13 のサポートについて説明します

アプリで条件付きアクセスまたは証明書認証のサポートが必要な場合は、Azure Authenticator アプリと通信できるように MSAL を設定する必要があります。

MSAL は、アプリケーションと Azure Authenticator アプリの間の要求と応答を処理する役割を担います。

ただし、iOS 13 では、Apple は破壊的な API の変更を行い、カスタム URL スキームを使用して外部アプリケーションから応答を受信するときにソース アプリケーションを読み取るアプリケーションの機能を削除しました。 Apple のノート [はこちらをご覧ください](https://developer.apple.com/documentation/uikit/uiapplicationopenurloptionssourceapplicationkey?language=objc)。

要求がチームに属する別のアプリから送信された場合、UIKit は、このキーの値をそのアプリの ID に設定します。 元のアプリのチーム識別子が現在のアプリのチーム識別子と異なる場合、キーの値は nil です。

MSAL と Azure Authenticator アプリの間の通信を検証するために`UIApplicationOpenURLOptionsSourceApplicationKey`に依存していたため、これは MSAL にとって重大な変更です。

さらに、iOS 13 の開発者は、ASWebAuthenticationSession を使用するときにプレゼンテーション コントローラーを提供する必要があります。

これらの変更を軽減するために、iOS 13 をサポートする新しい MSAL バージョンをリリースしました。

- [MSAL 0.7.0](https://github.com/AzureAD/microsoft-authentication-library-for-objc/releases/tag/0.7.0)

#### アプリは、次の場合に影響を受けます。

1. お使いのアプリは iOS ブローカーを利用しており、かつ Xcode 11 でビルドしている、または
2. ASWebAuthenticationSession を使用しており、Xcode 11 を使用してビルドしています。

このような場合は、認証を正常に完了できるように、最新の MSAL リリースを使用する必要があります。

#### 次の場合、アプリは影響を受けません。

1. アプリで iOS ブローカーを使用していない、または
2. アプリは Xcode 11、OR を使用してビルドされています
3. お客様のアプリは Microsoft によって配布される（Microsoft の開発者配布プロファイルで署名されている）、または
4. ASWebAuthenticationSession を使用していません。

#### その他の考慮事項:

1. 最新の MSAL SDK を使用する場合は、最新の Authenticator アプリがインストールされていることを確認する必要があります。 バージョン 6.3.19 以降の認証アプリがサポートされています。
2. このリリースに更新するときは、Info.plist で LSApplicationQueriesSchemes を更新してください。 新しい値は次のようになります。

```
<key>LSApplicationQueriesSchemes</key>
<array>
     <string>msauthv2</string>
     <string>msauthv3</string>
</array>
```

これは、iOS 13 をサポートするデバイス上に最新の Authenticator アプリが存在することを検出するために必要です。

追加の質問がある場合や問題が発生した場合は、 [GitHub](https://github.com/AzureAD/microsoft-authentication-library-for-objc/issues) の問題を開いてください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/logging-ios"} -->
## iOS/macOS 用 MSAL でのエラーと例外のログ記録

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/logging-ios
- Service: msal / msal-ios-mac
- Article date: 2024-02-19
- Summary: iOS/macOS 用 MSAL でエラーと例外をログに記録する方法について説明します

Microsoft Authentication Library (MSAL) アプリは、問題の診断に役立つログ メッセージを生成します。 アプリでは、数行のコードでログ記録を構成し、詳細レベルと個人データと組織データをログに記録するかどうかをカスタム制御できます。 MSAL ログの実装を作成し、ユーザーが認証の問題がある場合にログを送信する方法を提供することをお勧めします。

### ログ記録のレベル

MSAL には、いくつかのレベルのログの詳細が用意されています。

- LogAlways: このログ レベルでは、レベル のフィルター処理は行われません。 すべてのレベルのログ メッセージがログに記録されます。
- 重大: 回復不能なアプリケーションまたはシステムのクラッシュ、または直ちに注意が必要な致命的な障害を記述するログ。
- エラー: 問題が発生し、エラーが生成されたことを示します。 問題のデバッグと特定に使用されます。
- 警告: 必ずしもエラーや障害が発生したことを示すものではなく、診断や問題の特定を目的としています。
- 情報: MSAL は、必ずしもデバッグを目的としていない情報提供目的のイベントをログに記録します。
- 詳細 (既定): MSAL は、ライブラリの動作の詳細をログに記録します。

Note

すべての MSAL SDK のすべてのログ レベルが使用できるわけではありません

### 個人データと組織データ

既定では、MSAL ロガーは機密性の高い個人データや組織データをキャプチャしません。 ライブラリには、個人データと組織データのログ記録を有効にするオプションが用意されています (これを行う場合)。

次のセクションでは、アプリケーションの MSAL エラー ログの詳細について説明します。

## [Objective-C](#tab/objc)
### iOS および macOS 用の MSAL でのログ記録 - ObjC

MSAL ログをキャプチャし、独自のアプリケーションのログ記録に組み込むコールバックを設定します。 コールバックのシグネチャは次のようになります。

```objc
/*!
    The LogCallback block for the MSAL logger

    @param  level           The level of the log message
    @param  message         The message being logged
    @param  containsPII     If the message might contain Personally Identifiable Information (PII)
                            this will be true. Log messages possibly containing PII will not be
                            sent to the callback unless PIllLoggingEnabled is set to YES on the
                            logger.

 */
typedef void (^MSALLogCallback)(MSALLogLevel level, NSString *message, BOOL containsPII);
```

例えば次が挙げられます。

```objc
[MSALGlobalConfig.loggerConfig setLogCallback:^(MSALLogLevel level, NSString *message, BOOL containsPII)
    {
        if (!containsPII)
        {
#if DEBUG
            // IMPORTANT: MSAL logs may contain sensitive information. Never output MSAL logs with NSLog, or print, directly unless you're running your application in debug mode. If you're writing MSAL logs to file, you must store the file securely.
            NSLog(@"MSAL log: %@", message);
#endif
        }
    }];
```

#### 個人データ

既定では、MSAL は個人データをキャプチャまたはログに記録しません。 このライブラリを使用すると、アプリ開発者は MSALLogger クラスのプロパティを使用してこれを有効にすることができます。 `pii.Enabled`を有効にすると、アプリは機密性の高いデータを安全に処理し、規制要件に従う責任を負います。

```objc
// By default, the `MSALLogger` doesn't capture any PII

// PII will be logged
MSALGlobalConfig.loggerConfig.piiEnabled = YES;

// PII will NOT be logged
MSALGlobalConfig.loggerConfig.piiEnabled = NO;
```

#### ログ記録のレベル

iOS および macOS 用の MSAL を使用してログ記録を行うときにログ 記録レベルを設定するには、次のいずれかの値を使用します。

| Level | 説明 |
| --- | --- |
| `MSALLogLevelNothing` | すべてのログ記録を無効にする |
| `MSALLogLevelError` | 既定のレベル。エラーが発生した場合にのみ情報が出力されます |
| `MSALLogLevelWarning` | Warnings |
| `MSALLogLevelInfo` | パラメーターとさまざまなキーチェーン操作を含むライブラリ エントリ ポイント |
| `MSALLogLevelVerbose` | API トレース |

例えば次が挙げられます。

```objc
MSALGlobalConfig.loggerConfig.logLevel = MSALLogLevelVerbose;
```

#### ログ メッセージの形式

MSAL ログ メッセージのメッセージ部分は、次の形式になります。 `TID = <thread_id> MSAL <sdk_ver> <OS> <OS_ver> [timestamp - correlation_id] message`

例えば次が挙げられます。

`TID = 551563 MSAL 0.2.0 iOS Sim 12.0 [2018-09-24 00:36:38 - 36764181-EF53-4E4E-B3E5-16FE362CFC44] acquireToken returning with error: (MSALErrorDomain, -42400) User cancelled the authorization session.`

関連付け ID とタイムスタンプを指定すると、問題を追跡するのに役立ちます。 タイムスタンプと関連付け ID の情報は、ログ メッセージで確認できます。 それらを取得する唯一の信頼性の高い場所は、MSAL ログ メッセージからです。

## [速い](#tab/swift)
### iOS および macOS 向け MSAL のログ記録 - Swift

MSAL ログをキャプチャし、独自のアプリケーションのログ記録に組み込むコールバックを設定します。 コールバックのシグネチャ (Objective-Cで表されます) は次のようになります。

```objc
/*!
    The LogCallback block for the MSAL logger

    @param  level           The level of the log message
    @param  message         The message being logged
    @param  containsPII     If the message might contain Personally Identifiable Information (PII)
                            this will be true. Log messages possibly containing PII will not be
                            sent to the callback unless PIllLoggingEnabled is set to YES on the
                            logger.

 */
typedef void (^MSALLogCallback)(MSALLogLevel level, NSString *message, BOOL containsPII);
```

例えば次が挙げられます。

```swift
MSALGlobalConfig.loggerConfig.setLogCallback { (level, message, containsPII) in
    if let message = message, !containsPII
    {
#if DEBUG
    // IMPORTANT: MSAL logs may contain sensitive information. Never output MSAL logs with NSLog, or print, directly unless you're running your application in debug mode. If you're writing MSAL logs to file, you must store the file securely.
    print("MSAL log: \(message)")
#endif
    }
}
```

#### 個人データ

既定では、MSAL は個人データをキャプチャまたはログに記録しません。 このライブラリを使用すると、アプリ開発者は MSALLogger クラスのプロパティを使用してこれを有効にすることができます。 `pii.Enabled`を有効にすると、アプリは機密性の高いデータを安全に処理し、規制要件に従う責任を負います。

```swift
// By default, the `MSALLogger` doesn't capture any PII

// PII will be logged
MSALGlobalConfig.loggerConfig.piiEnabled = true

// PII will NOT be logged
MSALGlobalConfig.loggerConfig.piiEnabled = false
```

#### ログ記録のレベル

iOS および macOS 用の MSAL を使用してログ記録を行うときにログ 記録レベルを設定するには、次のいずれかの値を使用します。

| Level | 説明 |
| --- | --- |
| `MSALLogLevelNothing` | すべてのログ記録を無効にする |
| `MSALLogLevelError` | 既定のレベル。エラーが発生した場合にのみ情報が出力されます |
| `MSALLogLevelWarning` | Warnings |
| `MSALLogLevelInfo` | パラメーターとさまざまなキーチェーン操作を含むライブラリ エントリ ポイント |
| `MSALLogLevelVerbose` | API のトレース |

例えば次が挙げられます。

```swift
MSALGlobalConfig.loggerConfig.logLevel = .verbose
```

#### ログ メッセージの形式

MSAL ログ メッセージのメッセージ部分は、次の形式になります。 `TID = <thread_id> MSAL <sdk_ver> <OS> <OS_ver> [timestamp - correlation_id] message`

例えば次が挙げられます。

`TID = 551563 MSAL 0.2.0 iOS Sim 12.0 [2018-09-24 00:36:38 - 36764181-EF53-4E4E-B3E5-16FE362CFC44] acquireToken returning with error: (MSALErrorDomain, -42400) User cancelled the authorization session.`

関連付け ID とタイムスタンプを指定すると、問題を追跡するのに役立ちます。 タイムスタンプと関連付け ID の情報は、ログ メッセージで確認できます。 それらを取得する唯一の信頼性の高い場所は、MSAL ログ メッセージからです。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/migrate-objc-adal-msal"} -->
## iOS および macOS 用の ADAL から MSAL への移行ガイド

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/migrate-objc-adal-msal
- Service: msal / msal-ios-mac
- Article date: 2024-02-19
- Summary: iOS/macOS 用 MSAL と Objective-C 用 Azure AD 認証ライブラリ (ADAL) の違いについて説明します。ObjC) と iOS/macOS 用 MSAL に移行する方法。

Azure Active Directory認証ライブラリ ([ADAL Objective-C](https://github.com/AzureAD/azure-activedirectory-library-for-objc)) は、v1.0 エンドポイント経由でMicrosoft Entra アカウントを操作するために作成されました。

iOS および macOS 向け Microsoft Authentication Library（MSAL）は、Microsoft ID プラットフォーム（旧称 Azure AD v2.0 エンドポイント）を介して、Microsoft Entra アカウント、個人用 Microsoft アカウント、Azure AD B2C アカウントなど、Microsoft のあらゆる ID で動作するように設計されています。

Microsoft ID プラットフォームには、Azure AD v1.0 との主な違いがいくつかあります。 この記事では、これらの違いについて説明し、アプリを ADAL から MSAL に移行するためのガイダンスを提供します。

### ADAL と MSAL アプリの機能の違い

#### サインインできるユーザー

- ADAL では、職場と学校のアカウント (Microsoft Entra アカウントとも呼ばれます) のみがサポートされます。
- MSAL では、Hotmail.com、Outlook.com、Live.com などの個人用Microsoft アカウント (MSA アカウント) がサポートされます。
- MSAL では、職場と学校のアカウント、および AD B2C アカウントAzureがサポートされています。

#### 標準へのコンプライアンス

- Microsoft ID プラットフォームは、OAuth 2.0 と OpenId Connect の標準に従います。

#### 段階的同意と動的同意

- Microsoft ID プラットフォームを使用すると、アクセス許可を動的に要求できます。 アプリは必要に応じてのみアクセス許可を要求し、アプリで必要に応じてさらに要求できます。 詳細については、「 [アクセス許可と同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview#consent)」を参照してください。

### ADAL ライブラリと MSAL ライブラリの違い

MSAL パブリック API には、Azure AD v1.0 とMicrosoft ID プラットフォームの主な違いがいくつか反映されています。

#### ADAuthenticationContext の代わりに MSALPublicClientApplication

`ADAuthenticationContext` は、ADAL アプリが作成する最初のオブジェクトです。 これは、ADAL のインスタンス化を表します。 アプリは、Microsoft Entraクラウドとテナント (機関) の組み合わせごとに、`ADAuthenticationContext`の新しいインスタンスを作成します。 同じ `ADAuthenticationContext` を使用して、複数のパブリック クライアント アプリケーションのトークンを取得できます。

MSAL では、主な相互作用は、`MSALPublicClientApplication`の後にモデル化された オブジェクトを介して行われます。 `MSALPublicClientApplication`の 1 つのインスタンスを使用して、複数のMicrosoft Entra クラウドとテナントを操作できます。各機関に新しいインスタンスを作成する必要はありません。 ほとんどのアプリでは、1 つの `MSALPublicClientApplication` インスタンスで十分です。

#### リソースではなくスコープ

ADAL では、アプリは、Azure AD v1.0 エンドポイントからトークンを取得するために、などの`https://graph.microsoft.com`識別子を提供する必要がありました。 リソースでは、アプリ マニフェストで認識されるスコープ (oAuth2Permissions) を多数定義できます。 これにより、クライアント アプリは、アプリの登録時に事前に定義された特定のスコープ セットに対して、そのリソースからトークンを要求することができました。

MSAL では、単一のリソース識別子ではなく、アプリは要求ごとに一連のスコープを提供します。 スコープは、resource/permission 形式で、リソース識別子の後にアクセス許可名が続くものです。 たとえば、`https://graph.microsoft.com/user.read` のように指定します。

MSAL でスコープを提供するには、次の 2 つの方法があります。

- アプリに必要なすべてのアクセス許可の一覧を指定します。 例えば次が挙げられます。

    `@[@"https://graph.microsoft.com/directory.read", @"https://graph.microsoft.com/directory.write"]`

    この場合、アプリは `directory.read` と `directory.write` のアクセス許可を要求します。 ユーザーは、このアプリでそれらの権限に以前同意していない場合、それらの権限への同意を求められます。 アプリケーションは、ユーザーがアプリケーションに対して既に同意している追加のアクセス許可を受け取る場合もあります。 ユーザーは、新しいアクセス許可または付与されていないアクセス許可に対してのみ同意を求められます。
- その `/.default` スコープ。

これは、すべてのアプリケーションの組み込みスコープです。 これは、アプリケーションの登録時に構成されたアクセス許可の静的リストを参照します。 その動作は、 `resource`の動作と似ています。 これは、同様のスコープとユーザー エクスペリエンスのセットが維持されるように移行する場合に役立ちます。

`/.default` スコープを使用するには、リソース識別子に`/.default`を追加します。 たとえば、 `https://graph.microsoft.com/.default`と指定します。 リソースがスラッシュ (`/`) で終わる場合でも、先頭のフォワード スラッシュを含む `/.default` を追加する必要があります。その結果、スコープ内に二重フォワード スラッシュ (`//`) が含まれることになります。

[アクセス許可と](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc)スコープで "/.default" スコープを使用する方法の詳細を確認できます。

#### さまざまな WebView の種類とブラウザーのサポート

ADAL では、iOS の場合は UIWebView/WKWebView、macOS の場合は WebView のみがサポートされます。 iOS 用 MSAL では、承認コードを要求するときに Web コンテンツを表示するためのより多くのオプションがサポートされ、ユーザー エクスペリエンスとセキュリティを向上させる `UIWebView`はサポートされなくなりました。

既定では、iOS 上の MSAL では [ASWebAuthenticationSession](https://developer.apple.com/documentation/authenticationservices/aswebauthenticationsession?language=objc) が使用されます。これは、Apple が iOS 12 以降のデバイスでの認証に推奨する Web コンポーネントです。 アプリと Safari ブラウザー間で Cookie を共有することで、シングル サインオン (SSO) の利点が得られます。

アプリの要件と必要なエンドユーザー エクスペリエンスに応じて、異なる Web コンポーネントを使用することを選択できます。 その他のオプションについては、 [サポートされている Web ビューの種類](https://learn.microsoft.com/ja-jp/entra/msal/objc/customize-webviews) を参照してください。

ADAL から MSAL に移行する場合、 `WKWebView` は iOS および macOS 上の ADAL と最も似たユーザー エクスペリエンスを提供します。 可能であれば、iOS の `ASWebAuthenticationSession` に移行することをお勧めします。 macOS の場合は、 `WKWebView`を使用することをお勧めします。

#### アカウント管理 API の相違点

ADAL メソッド`acquireToken()`または`acquireTokenSilent()`を呼び出すと、認証されるアカウントを表す`ADUserInformation`からの要求の一覧を含む`id_token` オブジェクトを受け取ります。 さらに、`ADUserInformation`は、`userId`要求に基づいて`upn`を返します。 最初の対話型トークンの取得後、ADAL は開発者がすべてのサイレント呼び出しで `userId` を提供することを想定しています。

ADAL には、既知のユーザー ID を取得するための API は用意されていません。 これらのアカウントの保存と管理は、アプリに依存します。

MSAL には、トークンを取得しなくても MSAL に知られているすべてのアカウントを一覧表示する一連の API が用意されています。

ADAL と同様に、MSAL は、 `id_token`からの要求の一覧を保持するアカウント情報を返します。 これは、`MSALAccount` オブジェクト内の`MSALResult` オブジェクトの一部です。

MSAL には、アカウントを削除するための一連の API が用意されており、削除されたアカウントはアプリからアクセスできなくなります。 アカウントが削除されると、後でトークン取得の呼び出しが行われると、対話型のトークン取得を実行するようにユーザーに求められます。 アカウントの削除は、アカウントを起動したクライアント アプリケーションにのみ適用され、デバイスまたはシステム ブラウザーで実行されている他のアプリからアカウントが削除されることはありません。 これにより、個々のアプリからサインアウトした後でも、ユーザーがデバイスで SSO エクスペリエンスを維持し続けられます。

さらに、MSAL は、後でトークンを暗黙的に要求するために使用できるアカウント識別子も返します。 ただし、アカウント識別子 (`identifier` オブジェクトの `MSALAccount` プロパティを介してアクセス可能) は表示できず、どの形式にあるか想定することも、解釈や解析を試みる必要もありません。

#### アカウント キャッシュの移行

ADAL から移行する場合、アプリは通常、MSAL で必要な`userId`を持たない ADAL の`identifier`を格納します。 1 回限りの移行手順として、アプリは次の API で ADAL の userId を使用して MSAL アカウントに対してクエリを実行できます。

`- (nullable MSALAccount *)accountForUsername:(nonnull NSString *)username error:(NSError * _Nullable __autoreleasing * _Nullable)error;`

この API は、MSAL と ADAL の両方のキャッシュを読み取り、ADAL userId (UPN) によってアカウントを検索します。

アカウントが見つかった場合、開発者はアカウントを使用してサイレント トークンの取得を行う必要があります。 最初のサイレント トークンの取得では、アカウントが効果的にアップグレードされ、開発者は MSAL の結果 (`identifier`) で MSAL と互換性のあるアカウント識別子を取得します。 その後、次の API を使用して、アカウント参照に `identifier` のみを使用する必要があります。

`- (nullable MSALAccount *)accountForIdentifier:(nonnull NSString *)identifier error:(NSError * _Nullable __autoreleasing * _Nullable)error;`

MSAL のすべての操作で ADAL の `userId` を引き続き使用することは可能ですが、`userId` は UPN に基づいているため、ユーザー エクスペリエンスの低下につながる複数の制限を受けます。 たとえば、UPN が変更された場合、ユーザーはもう一度サインインする必要があります。 すべてのアプリで、すべての操作に表示できないアカウント `identifier` を使用することをお勧めします。

[キャッシュ状態の移行](https://learn.microsoft.com/ja-jp/entra/msal/objc/sso-between-adal-msal-apps)について詳しくは、こちらをご覧ください。

#### トークン取得の変更

MSAL では、いくつかのトークン取得呼び出しの変更が導入されています。

- ADAL と同様に、 `acquireTokenSilent` は常にサイレント要求になります。
- ADAL とは異なり、`acquireToken`は常に、Web ビューまたはMicrosoft Authenticator アプリを介してユーザーが操作可能な UI になります。 webview/Microsoft Authenticator 内の SSO の状態によっては、ユーザーに資格情報の入力を求められる場合があります。
- ADAL では、`acquireToken`を使用した`AD_PROMPT_AUTO`は最初にサイレント トークンの取得を試み、サイレント要求が失敗した場合にのみ UI を表示します。 MSAL では、このロジックを実現するには、最初に `acquireTokenSilent` を呼び出し、サイレント取得が失敗した場合にのみ `acquireToken` を呼び出します。 これにより、開発者は対話型トークンの取得を開始する前にユーザー エクスペリエンスをカスタマイズできます。

#### エラー処理の違い

MSAL を使用すると、アプリで処理できるエラーと、ユーザーによる介入が必要なエラーの間でより明確になります。 開発者が処理する必要があるエラーの数は限られています。

- `MSALErrorInteractionRequired`: ユーザーは対話型の要求を行う必要があります。 これは、認証セッションの期限切れ、条件付きアクセス ポリシーの変更、更新トークンの有効期限が切れた、取り消された、キャッシュに有効なトークンがないなどのさまざまな理由で発生する可能性があります。
- `MSALErrorServerDeclinedScopes`: 要求が完全に完了せず、一部のスコープにアクセス権が付与されませんでした。 これは、ユーザーが 1 つ以上のスコープへの同意を拒否した場合に発生する可能性があります。

[`MSALError` リスト](https://github.com/AzureAD/microsoft-authentication-library-for-objc/blob/master/MSAL/src/public/MSALError.h#L128)内の他のすべてのエラーの処理は省略可能です。 これらのエラーの情報を使用して、ユーザー エクスペリエンスを向上させることができます。

[MSAL エラー処理の詳細については、MSAL を使用した例外と](https://learn.microsoft.com/ja-jp/entra/msal/objc/error-handling-ios)エラーの処理を参照してください。

#### ブローカーのサポート

バージョン 0.3.0 以降の MSAL では、Microsoft Authenticator アプリを使用したブローカー認証のサポートが提供されます。 Microsoft Authenticatorでは、条件付きアクセス シナリオのサポートも有効になります。 条件付きアクセスシナリオの例としては、ユーザーが Intune を介してデバイスを登録するか、トークンを取得するためにMicrosoft Entra IDに登録する必要があるデバイス コンプライアンス ポリシーが含まれます。 モバイル アプリケーション管理 (MAM) 条件付きアクセス ポリシー。アプリでトークンを取得するには、コンプライアンスの証明が必要です。

アプリケーションのブローカーを有効にするには:

1. アプリケーションのブローカー互換リダイレクト URI 形式を登録します。 ブローカー互換のリダイレクト URI 形式が `msauth.<app.bundle.id>://auth`。 `<app.bundle.id>`をアプリケーションのバンドル ID に置き換えます。 ADAL から移行していて、アプリケーションが既にブローカー対応であった場合は、追加の操作は必要ありません。 前のリダイレクト URI は MSAL と完全に互換性があるため、手順 3 に進むことができます。
2. アプリケーションのリダイレクト URI スキームを info.plist ファイルに追加します。 既定の MSAL リダイレクト URI の場合、形式は `msauth.<app.bundle.id>`。 例えば次が挙げられます。

    ```xml
    <key>CFBundleURLSchemes</key>
    <array>
        <string>msauth.<app.bundle.id></string>
    </array>
    ```
3. 次のスキームをアプリの Info.plist の LSApplicationQueriesSchemes の下に追加します。

    ```xml
    <key>LSApplicationQueriesSchemes</key>
    <array>
         <string>msauthv2</string>
         <string>msauthv3</string>
    </array>
    ```
4. コールバックを処理するために AppDelegate.m ファイルに次のコードを追加します:Objective-C:

    ```objc
    - (BOOL)application:(UIApplication *)app openURL:(NSURL *)url options:(NSDictionary<NSString *,id> *)options`
    {
        return [MSALPublicClientApplication handleMSALResponse:url sourceApplication:options[UIApplicationOpenURLOptionsSourceApplicationKey]];
    }
    ```

    Swift:

    ```swift
    func application(_ app: UIApplication, open url: URL, options: [UIApplication.OpenURLOptionsKey : Any] = [:]) -> Bool {
        return MSALPublicClientApplication.handleMSALResponse(url, sourceApplication: options[UIApplication.OpenURLOptionsKey.sourceApplication] as? String)
    }
    ```

#### 企業間 (B2B)

ADAL では、アプリがトークンを要求するテナントごとに、 `ADAuthenticationContext` の個別のインスタンスを作成します。 これは MSAL での要件ではなくなりました。 MSAL では、acquireToken 呼び出しと acquireTokenSilent 呼び出しに対して別の権限を指定することで、`MSALPublicClientApplication`の単一のインスタンスを作成し、任意のMicrosoft Entraクラウドおよび組織に使用できます。

### 他の SDK とのパートナーシップでの SSO

iOS 用 MSAL では、ADAL Objective-C 2.7.x 以降で統合キャッシュを介して SSO を実現できます。

SSO は iOS キーチェーン共有を介して実現され、同じ Apple Developer アカウントから発行されたアプリ間でのみ使用できます。

iOS キーチェーン共有を介した SSO は、唯一のサイレント SSO の種類です。

macOS では、MSAL は iOS および macOS ベースのアプリケーションと ADAL Objective-C ベースのアプリケーション用の他の MSAL との SSO を実現できます。

iOS 上の MSAL では、他の 2 種類の SSO もサポートされています。

- Web ブラウザーを使用した SSO。 MSAL for iOS では、 `ASWebAuthenticationSession`がサポートされています。これにより、デバイス上の他のアプリと特に Safari ブラウザー間で共有される Cookie を介して SSO が提供されます。
- 認証ブローカーを介した SSO。 iOS デバイスでは、Microsoft Authenticatorは認証ブローカーとして機能します。 準拠デバイスの要求などの条件付きアクセス ポリシーに従い、登録済みデバイスに SSO を提供できます。 バージョン 0.3.0 以降の MSAL SDK では、既定でブローカーがサポートされています。

### Intune MAM SDK

[Intune MAM SDK では](https://learn.microsoft.com/ja-jp/mem/intune-service/developer/app-sdk-android-phase3)、バージョン [11.1.2](https://github.com/msintuneappsdk/ms-intune-app-sdk-ios/releases/tag/11.1.2) 以降の iOS 用 MSAL がサポートされます

### 同じアプリ内の MSAL と ADAL

ADAL バージョン 2.7.0 以降は、同じアプリケーションで MSAL と共存できません。 主な理由は、共有サブモジュールの共通コードが原因です。 Objective-C は名前空間をサポートしていないため、ADAL フレームワークと MSAL フレームワークの両方をアプリケーションに追加すると、同じクラスのインスタンスが 2 つ存在します。 実行時に選択される保証はありません。 両方の SDK が競合するクラスの同じバージョンを使用している場合でも、アプリが動作する可能性があります。 ただし、別のバージョンの場合は、診断が困難な予期しないクラッシュがアプリで発生する可能性があります。

同じ運用アプリケーションでの ADAL と MSAL の実行はサポートされていません。 ただし、ユーザーをテストして ADAL Objective-C から MSAL for iOS および macOS に移行するだけの場合は、引き続き [ADAL Objective-C 2.6.10](https://github.com/AzureAD/azure-activedirectory-library-for-objc/releases/tag/2.6.10) を使用できます。 同じアプリケーションで MSAL で動作する唯一のバージョンです。 この ADAL バージョンの新機能の更新プログラムは存在しないため、移行とテストの目的でのみ使用する必要があります。 アプリが ADAL と MSAL の共存に長期的に依存しないようにする必要があります。

同じアプリケーションでの ADAL と MSAL の共存はサポートされていません。 複数のアプリケーション間の ADAL と MSAL の共存は完全にサポートされています。

### 実際の移行手順

#### アプリ登録の移行

MSAL に切り替えてMicrosoft Entra アカウントを有効にするために、既存のMicrosoft Entra アプリケーションを変更する必要はありません。 ただし、ADAL ベースのアプリケーションがブローカー認証をサポートしていない場合は、MSAL に切り替える前に、アプリケーションの新しいリダイレクト URI を登録する必要があります。

リダイレクト URI は、次の形式にする必要があります: `msauth.<app.bundle.id>://auth`。 `<app.bundle.id>`をアプリケーションのバンドル ID に置き換えます。 Microsoft Entra 管理センターでリダイレクト URI を指定[します](https://entra.microsoft.com/?feature.broker=true#view/Microsoft_AAD_RegisteredApps/ApplicationsListBlade)。

iOS の場合のみ、証明書ベースの認証をサポートするには、追加のリダイレクト URI をアプリケーションに登録し、Microsoft Entra 管理センターを次の形式で登録する必要があります: `msauth://code/<broker-redirect-uri-in-url-encoded-form>`。 たとえば、`msauth://code/msauth.com.microsoft.mybundleId%3A%2F%2Fauth` のように指定します。

すべてのアプリで両方のリダイレクト URI を登録することをお勧めします。

増分同意のサポートを追加する場合は、[API アクセス許可] タブのアプリ登録で、アプリがアクセスを要求するように構成されている API と **アクセス許可** を選択します。

ADAL から移行していて、Microsoft Entra ID アカウントと MSA アカウントの両方をサポートする場合は、両方をサポートするように既存のアプリケーション登録を更新する必要があります。 Microsoft Entra IDと MSA の両方をすぐにサポートするように既存の運用アプリを更新することはお勧めしません。 代わりに、テスト用にMicrosoft Entra IDと MSA の両方をサポートする別のクライアント ID を作成し、すべてのシナリオが動作することを確認したら、既存のアプリを更新します。

#### アプリに MSAL を追加する

任意のパッケージ管理ツールを使用して、MSAL SDK をアプリに追加できます。 [詳細な手順については、こちらをご覧ください](https://github.com/AzureAD/microsoft-authentication-library-for-objc/wiki/Installation)。

#### アプリの Info.plist ファイルを更新する

iOS の場合のみ、アプリケーションのリダイレクト URI スキームを info.plist ファイルに追加します。 ADAL ブローカーと互換性のあるアプリの場合は、既に存在している必要があります。 既定の MSAL リダイレクト URI スキームは、 `msauth.<app.bundle.id>`形式になります。

```xml
<key>CFBundleURLSchemes</key>
<array>
    <string>msauth.<app.bundle.id></string>
</array>
```

アプリの Info.plist の `LSApplicationQueriesSchemes`の下に、次のスキームを追加します。

```xml
<key>LSApplicationQueriesSchemes</key>
<array>
     <string>msauthv2</string>
     <string>msauthv3</string>
</array>
```

#### AppDelegate コードを更新する

iOS の場合のみ、AppDelegate.m ファイルに次のコードを追加します。

Objective-C:

```objc
- (BOOL)application:(UIApplication *)app openURL:(NSURL *)url options:(NSDictionary<NSString *,id> *)options`
{
    return [MSALPublicClientApplication handleMSALResponse:url sourceApplication:options[UIApplicationOpenURLOptionsSourceApplicationKey]];
}
```

Swift:

```swift
func application(_ app: UIApplication, open url: URL, options: [UIApplication.OpenURLOptionsKey : Any] = [:]) -> Bool {
    return MSALPublicClientApplication.handleMSALResponse(url, sourceApplication: options[UIApplication.OpenURLOptionsKey.sourceApplication] as? String)
}
```

**Xcode 11 を使用している場合は**、代わりに MSAL コールバックを `SceneDelegate` ファイルに配置する必要があります。 以前の iOS との互換性を保持するために UISceneDelegate と UIApplicationDelegate の両方をサポートしている場合は、MSAL コールバックを両方のファイルに配置する必要があります。

Objective-C:

```objc
 - (void)scene:(UIScene *)scene openURLContexts:(NSSet<UIOpenURLContext *> *)URLContexts
 {
     UIOpenURLContext *context = URLContexts.anyObject;
     NSURL *url = context.URL;
     NSString *sourceApplication = context.options.sourceApplication;
     
     [MSALPublicClientApplication handleMSALResponse:url sourceApplication:sourceApplication];
 }
```

Swift:

```swift
func scene(_ scene: UIScene, openURLContexts URLContexts: Set<UIOpenURLContext>) {
        
        guard let urlContext = URLContexts.first else {
            return
        }
        
        let url = urlContext.url
        let sourceApp = urlContext.options.sourceApplication
        
        MSALPublicClientApplication.handleMSALResponse(url, sourceApplication: sourceApp)
    }
```

これにより、MSAL はブローカーと Web コンポーネントからの応答を処理できます。 ADAL では、アプリ デリゲート メソッドが自動的に "スウィズル" されるため、これは必要ありませんでした。 手動で追加するとエラーが発生しにくく、アプリケーションの制御が増えます。

#### トークンのキャッシュの有効化

既定では、MSAL はアプリのトークンを iOS または macOS キーチェーンにキャッシュします。

トークン キャッシュを有効にするには:

1. アプリケーションが正しく署名されていることを確認する
2. Xcode Project設定 &gt;**Capabilities タブ**に移動します&gt;**キーチェーン共有を有効にする**
3. [ **+** ] をクリックし、次の **キーチェーン グループ** エントリを入力します。3.a iOS の場合は、「 `com.microsoft.adalcache` 3.b For macOS」と入力します。 `com.microsoft.identity.universalstorage`

#### MSALPublicClientApplication を作成し、その acquireToken 呼び出しと acquireTokeSilent 呼び出しに切り替えます

次のコードを使用して `MSALPublicClientApplication` を作成できます。

Objective-C:

```objc
NSError *error = nil;
MSALPublicClientApplicationConfig *configuration = [[MSALPublicClientApplicationConfig alloc] initWithClientId:@"<your-client-id-here>"];
    
MSALPublicClientApplication *application =
[[MSALPublicClientApplication alloc] initWithConfiguration:configuration
                                                     error:&error];
```

Swift:

```swift
let config = MSALPublicClientApplicationConfig(clientId: "<your-client-id-here>")
do {
  let application = try MSALPublicClientApplication(configuration: config)
  // continue on with application
            
} catch let error as NSError {
  // handle error here
}
```

次に、アカウント管理 API を呼び出して、キャッシュにアカウントがあるかどうかを確認します。

Objective-C:

```objc
NSString *accountIdentifier = nil /*previously saved MSAL account identifier */;
NSError *error = nil;
MSALAccount *account = [application accountForIdentifier:accountIdentifier error:&error];
```

Swift:

```swift
// definitions that need to be initialized
let application: MSALPublicClientApplication!
let accountIdentifier: String! /*previously saved MSAL account identifier */

do {
  let account = try application.account(forIdentifier: accountIdentifier)
  // continue with account usage
} catch let error as NSError {
  // handle error here
}
```

または、すべてのアカウント情報を読み取る:

Objective-C:

```objc
NSError *error = nil;
NSArray<MSALAccount *> *accounts = [application allAccounts:&error];
```

Swift:

```swift
let application: MSALPublicClientApplication!
do {
  let accounts = try application.allAccounts()
  // continue with account usage
} catch let error as NSError {
  // handle error here
}
```

アカウントが見つかった場合は、MSAL `acquireTokenSilent` API を呼び出します。

Objective-C:

```objc
MSALSilentTokenParameters *silentParameters = [[MSALSilentTokenParameters alloc] initWithScopes:@[@"<your-resource-here>/.default"] account:account];
    
[application acquireTokenSilentWithParameters:silentParameters
                              completionBlock:^(MSALResult *result, NSError *error)
{
    if (result)
    {
        NSString *accessToken = result.accessToken;
        // Use your token
    }
    else
    {
        // Check the error
        if ([error.domain isEqual:MSALErrorDomain] && error.code == MSALErrorInteractionRequired)
        {
            // Interactive auth will be required
        }
            
        // Other errors may require trying again later, or reporting authentication problems to the user
    }
}];
```

Swift:

```swift
let application: MSALPublicClientApplication!
let account: MSALAccount!
        
let silentParameters = MSALSilentTokenParameters(scopes: ["<your-resource-here>/.default"], 
                                                 account: account)
application.acquireTokenSilent(with: silentParameters) {
  (result: MSALResult?, error: Error?) in
  if let accessToken = result?.accessToken {
     // use accessToken
  }
  else {
    // Check the error
    guard let error = error else {
      assert(true, "callback should contain a valid result or error")
      return
    }
    
    let nsError = error as NSError
    if (nsError.domain == MSALErrorDomain
        && nsError.code == MSALError.interactionRequired.rawValue) {
      // Interactive auth will be required
    }
                
    // Other errors may require trying again later, or reporting authentication problems to the user
  }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/redirect-uris-ios"} -->
## MSAL でリダイレクト URI を使用する (iOS/macOS)

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/redirect-uris-ios
- Service: msal / msal-ios-mac
- Article date: 2024-02-19
- Summary: Objective-C 用 Microsoft Authentication Library（iOS および macOS 用 MSAL）と Azure AD Authentication Library for Objective-C（ADAL.ObjC）の違いと、両者間で移行する方法について説明します。

ユーザーが認証を行うと、Microsoft Entra IDは、Microsoft Entra アプリケーションに登録されたリダイレクト URI を使用して、トークンをアプリに送信します。

MSAL では、リダイレクト URI を特定の形式でMicrosoft Entra アプリに登録する必要があります。 指定しない場合、MSAL は既定のリダイレクト URI を使用します。 形式は `msauth.[Your_Bundle_Id]://auth`。

既定のリダイレクト URI 形式は、ブローカー認証やシステム Web ビューなど、ほとんどのアプリとシナリオで機能します。 可能な限り、既定の形式を使用します。

ただし、次のセクションで説明するように、高度なシナリオではリダイレクト URI の変更が必要になる場合があります。

### 別のリダイレクト URI を必要とするシナリオ

#### アプリ間シングル サインオン (SSO)

Microsoft ID プラットフォームがアプリ間でトークンを共有するには、各アプリが同じクライアント ID またはアプリケーション ID を持っている必要があります。 クライアント ID は、Azure ポータルでアプリを登録したときに指定される一意の識別子です (Apple にアプリごとに登録するアプリケーション バンドル ID ではありません)。

リダイレクト URI は、iOS アプリごとに異なる必要があります。 これにより、Microsoft ID サービスは、アプリケーション ID を共有するさまざまなアプリを一意に識別できます。 各アプリケーションは、Azure ポータルに複数のリダイレクト URI を登録できます。 スイート内の各アプリには、異なるリダイレクト URI があります。 例えば次が挙げられます。

Azure ポータルで次のアプリケーション登録が行われます。

- クライアント ID: `ABCDE-12345`
- RedirectUris: `msauth.com.contoso.app1://auth`、 `msauth.com.contoso.app2://auth`、 `msauth.com.contoso.app3://auth`

App1 はリダイレクト `msauth.com.contoso.app1://auth`を使用します。 App2 は `msauth.com.contoso.app2://auth`を使用します。 App3 は `msauth.com.contoso.app3://auth`を使用します。

#### ADAL から MSAL への移行

Azure Active Directory認証ライブラリ (ADAL) を使用したコードを MSAL に移行する場合、アプリ用にリダイレクト URI が既に構成されている可能性があります。 ブローカー シナリオをサポートするように ADAL アプリが構成され、リダイレクト URI が MSAL リダイレクト URI 形式の要件を満たしている限り、同じリダイレクト URI を引き続き使用できます。

### MSAL リダイレクト URI 形式の要件

- MSAL リダイレクト URI は、次の形式である必要があります。 `<scheme>://host`

    ここで `<scheme>` は、アプリを識別する一意の文字列です。 これは主に、一意性を保証するためにアプリケーションのバンドル識別子に基づいています。 たとえば、アプリのバンドル ID が `com.contoso.myapp`されている場合、リダイレクト URI は `msauth.com.contoso.myapp://auth` の形式になります。

    ADAL から移行する場合、リダイレクト URI の形式は `<scheme>://[Your_Bundle_Id]` になり、 `scheme` は一意の文字列になります。 MSAL を使用すると、この形式は引き続き機能します。
- `<scheme>` は、 `CFBundleURLTypes > CFBundleURLSchemes`のアプリの Info.plist に登録されている必要があります。 この例では、Info.plist がソース コードとして開かれています。

    ```xml
    <key>CFBundleURLTypes</key>
    <array>
        <dict>
            <key>CFBundleURLSchemes</key>
            <array>
                <string>msauth.[BUNDLE_ID]</string>
            </array>
        </dict>
    </array>
    ```

MSAL はリダイレクト URI が正しく登録されているかどうかを確認し、正しくない場合はエラーを返します。

- ユニバーサル リンクをリダイレクト URI として使用する場合、 `<scheme>` は `https` する必要があり、 `CFBundleURLSchemes`で宣言する必要はありません。 代わりに、[開発者向けユニバーサル リンク](https://developer.apple.com/ios/universal-links/)で Apple の指示に従ってアプリとドメインを構成し、ユニバーサル リンクを使用してアプリケーションを開いたときに`handleMSALResponse:sourceApplication:`の`MSALPublicClientApplication`メソッドを呼び出します。

### カスタム リダイレクト URI を使用する

カスタム リダイレクト URI を使用するには、 `redirectUri` パラメーターを渡して `MSALPublicClientApplicationConfig` し、オブジェクトを初期化するときにそのオブジェクトを `MSALPublicClientApplication` に渡します。 リダイレクト URI が無効な場合、初期化子は `nil` を返し、追加情報を含む `redirectURIError`を設定します。 例えば次が挙げられます。

Objective-C:

```objc
MSALPublicClientApplicationConfig *config =
        [[MSALPublicClientApplicationConfig alloc] initWithClientId:@"your-client-id"
                                                        redirectUri:@"your-redirect-uri"
                                                        authority:authority];
NSError *redirectURIError;
MSALPublicClientApplication *application =
        [[MSALPublicClientApplication alloc] initWithConfiguration:config error:&redirectURIError];
```

Swift:

```swift
let config = MSALPublicClientApplicationConfig(clientId: "your-client-id",
                                            redirectUri: "your-redirect-uri",
                                              authority: authority)
do {
  let application = try MSALPublicClientApplication(configuration: config)
  // continue on with application
} catch let error as NSError {
  // handle error here
}
```

### URL で開かれたイベントを処理する

アプリケーションは、URL スキームまたはユニバーサル リンクを介して応答を受信したときに MSAL を呼び出す必要があります。 アプリケーションを開いたときに、`handleMSALResponse:sourceApplication:`の`MSALPublicClientApplication` メソッドを呼び出します。 カスタム スキームの例を次に示します。

Objective-C:

```objc
- (BOOL)application:(UIApplication *)app
            openURL:(NSURL *)url
            options:(NSDictionary<UIApplicationOpenURLOptionsKey,id> *)options
{
    return [MSALPublicClientApplication handleMSALResponse:url
                                         sourceApplication:options[UIApplicationOpenURLOptionsSourceApplicationKey]];
}
```

Swift:

```swift
func application(_ app: UIApplication, open url: URL, options: [UIApplication.OpenURLOptionsKey : Any] = [:]) -> Bool {
    return MSALPublicClientApplication.handleMSALResponse(url, sourceApplication: options[UIApplication.OpenURLOptionsKey.sourceApplication] as? String)
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/request-custom-claims"} -->
## カスタム要求を要求する (MSAL iOS/macOS)

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/request-custom-claims
- Service: msal / msal-ios-mac
- Article date: 2024-02-19
- Summary: カスタム要求を要求する方法について説明します。

OpenID Connect を使用すると、必要に応じて、UserInfo エンドポイントまたは ID トークンから個々の要求の返しを要求できます。 要求要求は、要求された要求の一覧を含む JSON オブジェクトとして表されます。 詳細については、 [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0-final.html#ClaimsParameter) を参照してください。

iOS および macOS 用の Microsoft Authentication Library (MSAL) を使用すると、対話型トークン取得シナリオとサイレント トークン取得シナリオの両方で特定の要求を要求できます。 これは、 `claimsRequest` パラメーターを使用して行います。

これが必要なシナリオは複数あります。 例えば次が挙げられます。

- アプリケーションの標準セットに含まれないクレームを要求しています。
- アプリケーションのスコープを使用して指定できない標準要求の特定の組み合わせを要求する。 たとえば、要求がないためにアクセス トークンが拒否された場合、アプリケーションは MSAL を使用して不足している要求を要求できます。

Note

MSAL は、要求要求が指定されるたびにアクセス トークン キャッシュをバイパスします。 追加の要求が必要な場合にのみ `claimsRequest` パラメーターを指定することが重要です (各 MSAL API 呼び出しで常に同じ `claimsRequest` パラメーターを提供するのとは対照的です)。

`claimsRequest` は、 `MSALSilentTokenParameters` および `MSALInteractiveTokenParameters`で指定できます。

```objc
/*!
 MSALTokenParameters is the base abstract class for all types of token parameters (silent and interactive).
 */
@interface MSALTokenParameters : NSObject

/*!
 The claims parameter that needs to be sent to authorization or token endpoint.
 If claims parameter is passed in silent flow, access token will be skipped and refresh token will be tried.
 */
@property (nonatomic, nullable) MSALClaimsRequest *claimsRequest;

@end
```

`MSALClaimsRequest` は、JSON 要求の NSString 表現から構築できます。

Objective-C:

```objc
NSError *claimsError = nil;
MSALClaimsRequest *request = [[MSALClaimsRequest alloc] initWithJsonString:@"{\"id_token\":{\"auth_time\":{\"essential\":true},\"acr\":{\"values\":[\"urn:mace:incommon:iap:silver\"]}}}" error:&claimsError];
```

Swift:

```swift
var requestError: NSError? = nil
let request = MSALClaimsRequest(jsonString: "{\"id_token\":{\"auth_time\":{\"essential\":true},\"acr\":{\"values\":[\"urn:mace:incommon:iap:silver\"]}}}",
                                        error: &requestError)
```

また、追加の特定の要求を要求することで変更することもできます。

Objective-C:

```objc
MSALIndividualClaimRequest *individualClaimRequest = [[MSALIndividualClaimRequest alloc] initWithName:@"custom_claim"];
individualClaimRequest.additionalInfo = [MSALIndividualClaimRequestAdditionalInfo new];
individualClaimRequest.additionalInfo.essential = @1;
individualClaimRequest.additionalInfo.value = @"myvalue";
[request requestClaim:individualClaimRequest forTarget:MSALClaimsRequestTargetIdToken error:&claimsError];
```

Swift:

```swift
let individualClaimRequest = MSALIndividualClaimRequest(name: "custom-claim")
let additionalInfo = MSALIndividualClaimRequestAdditionalInfo()
additionalInfo.essential = 1
additionalInfo.value = "myvalue"
individualClaimRequest.additionalInfo = additionalInfo
do {
  try request.requestClaim(individualClaimRequest, for: .idToken)
} catch let error as NSError {
  // handle error here  
}
        
```

`MSALClaimsRequest` 次に、トークン パラメーターを設定し、MSAL トークン取得 API のいずれかに提供する必要があります。

Objective-C:

```objc
MSALPublicClientApplication *application = ...;
MSALWebviewParameters *webParameters = ...;

MSALInteractiveTokenParameters *parameters = [[MSALInteractiveTokenParameters alloc] initWithScopes:@[@"user.read"]
                                                                                  webviewParameters:webParameters];
parameters.claimsRequest = request;
    
[application acquireTokenWithParameters:parameters completionBlock:completionBlock];
```

Swift:

```swift
let application: MSALPublicClientApplication!
let webParameters: MSALWebviewParameters!
        
let parameters = MSALInteractiveTokenParameters(scopes: ["user.read"], webviewParameters: webParameters)
parameters.claimsRequest = request
        
application.acquireToken(with: parameters) { (result: MSALResult?, error: Error?) in            ...

```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/set-up-ios-device-shared-mode"} -->
## 共有デバイス モードで iOS または iPadOS デバイスを設定する

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/set-up-ios-device-shared-mode
- Service: msal / msal-ios-mac
- Article date: 2024-08-19
- Summary: 共有デバイス モードで iOS または iPadOS デバイスを設定する方法について説明します

[共有デバイス モード](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-shared-devices) を使用すると、従業員がより簡単かつ安全に共有されるように iOS 14 以降または iPadOS デバイスを構成できます。 従業員は 1 回サインインして、この機能をサポートするすべてのアプリにシングル サインオン (SSO) を行い、情報にすばやくアクセスできます。 シフトまたはタスクが完了したら、サポートされている任意のアプリを通じてデバイスからサインアウトし、共有デバイス モードをサポートするすべてのアプリからサインアウトすることもできます。 その後、デバイスは、前のユーザーのデータへのアクセスを許可せずに、次の従業員が使用できる状態になります。

### Prerequisites

- アクティブなサブスクリプションを持つ Azure アカウント。 お持ちでない場合は、[無料のアカウントを作成してください](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- Microsoft Entra IDに登録されていない iOS 14 以降の iOS デバイス。 登録されている場合は、出荷時の設定にリセットします。
- デバイスにインストールMicrosoft Authenticator[アプリ](https://play.google.com/store/apps/details/Microsoft_Authenticator?id=com.azure.authenticator&amp;hl=en_NZ)の最新バージョン。
- 手動セットアップの場合、デバイスは、Microsoft Intuneなどのモバイル デバイス管理 (MDM) ツールで管理する必要があります。
- MDM を使用してセットアップする場合、デバイスは共有デバイス モードをサポートする MDM で管理する必要があります。

### Intune を使用したゼロタッチ セットアップ

Microsoft Intuneでは、Microsoft Entra共有デバイス モードのデバイスに対するゼロタッチ プロビジョニングがサポートされています。つまり、現場担当者からの最小限の操作でデバイスをセットアップして Intune に登録できます。

Microsoft Intuneを MDM として使用するときに共有デバイス モードでデバイスを設定するには、まず、共有デバイスを Intune に登録し、共有デバイス モードを有効にして Authenticator アプリをインストールします。 詳細については、[共有デバイス モードでデバイスの登録を設定する方法Microsoft Entra](https://learn.microsoft.com/ja-jp/mem/intune/enrollment/automated-device-enrollment-shared-device-mode)参照してください。

登録が完了したら、Authenticator アプリを起動し、登録プロセスを開始して完了します。 または、共有デバイス モードが有効なアプリケーションのいずれかを開いて、Authenticator アプリを起動し、登録を完了することもできます。

### 手動セットアップ

#### シングル サインオン プラグインを有効にする

MDM を使用して SSO プラグインを有効にするには、次の情報を使用します。

##### Microsoft Intune構成

MDM サービスとして Microsoft Intune を使用する場合は、組み込みの構成プロファイル設定を使用して、Microsoft Enterprise SSO プラグインを有効にすることができます。

1. 構成プロファイルの [SSO アプリ プラグイン](https://learn.microsoft.com/ja-jp/mem/intune/configuration/use-enterprise-sso-plug-in-ios-ipados-with-intune)の設定を構成します。
2. プロファイルがまだ割り当てられていない場合、[プロファイルをユーザーまたはデバイス グループに割り当てます](https://learn.microsoft.com/ja-jp/mem/intune/configuration/device-profile-assign)。

SSO プラグインを有効にするプロファイル設定は、各デバイスが次回 Intune でチェックインするときに、グループのデバイスに自動的に適用されます。

##### 他の MDM サービスの手動構成

MDM に Intune を使用しない場合は、Apple デバイス用に拡張可能なシングル サインオン プロファイル ペイロードを構成できます。 Microsoft Enterprise SSO プラグインとその構成オプションを構成するには、次のパラメーターを使用します。

iOS の設定:

- **拡張機能 ID**: `com.microsoft.azureauthenticator.ssoextension`
- **チーム ID**: iOS ではこのフィールドは不要です。

#### Microsoft Authenticator アプリを構成する

Authenticator アプリの設定を構成し、デバイスをEntra IDに登録するには、テナントのクラウド デバイス管理者が次の手順に従う必要があります。

1. Authenticator アプリを起動します。
2. ユーザーの操作を必要とせずに、(SSO プロファイルが既にデバイス上にある限り) アプリは自動的にデバイスの登録を開始する必要があります。 そうでない場合は、アプリを閉じて、SSO ペイロードがデバイス上にあることを検証してみてください。 次に、Authenticator アプリをもう一度開きます。

    [Image: アプリのデバイス登録画面を示すスクリーンショット]
3. 次に示すように、Authenticator アプリから資格情報の入力を求められた場合は、アプリを閉じて、SSO プロファイルがインストールされていることを確認します。 メール アドレスを入力しないでください。

    [Image: Authenticator アプリのサインイン ページのスクリーンショット]
4. 登録が成功した場合、デバイスは共有デバイス モードで正常に設定されます。

    [Image: Authenticator アプリでの共有デバイス モードのセットアップが成功したスクリーンショット]

### 共有デバイス モードのセットアップをテストする

共有デバイス モードの動作を確認するために、[GitHubの MSAL iOS Swift Microsoft Graph API](https://github.com/Azure-Samples/ms-identity-mobile-apple-swift-objc) コード サンプルには、共有デバイス モードで iOS デバイスで現場担当者アプリを実行する例が含まれています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/shared-devices-ios"} -->
## iOS デバイスの共有デバイス モード

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/shared-devices-ios
- Service: msal / msal-ios-mac
- Article date: 2025-04-29
- Summary: 共有デバイス モードを有効にして、現場担当者が iOS デバイスを共有できるようにする方法について説明します

このチュートリアルでは、共有デバイス モード (SDM) をサポートするように iOS または iPadOS アプリケーションを変更する方法について説明します。 SDM は、組織が複数の従業員間で簡単に共有できるように iOS、iPadOS、または Android デバイスを構成できるようにするMicrosoft Entra ID機能です。これは、現場担当者設定の一般的な方法です。

このチュートリアルでは、次の操作を行います。

- 単一アカウント モードのサポートを追加しました。
- SDM を使用するようにアプリを構成します。
- 共有デバイス モードを検出します。
- サインインしているユーザーが変更されたかどうかを確認します。

### Prerequisites

- [チュートリアル: iOS または macOS アプリからユーザーのサインインを行い、Microsoft Graph を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-ios)

### 共有デバイス モードを検出する

共有デバイス モードの検出は、アプリケーションにとって重要です。 多くのアプリケーションでは、共有デバイスでアプリケーションを使用するときに、ユーザー エクスペリエンス (UX) を変更する必要があります。 たとえば、アプリケーションに "サインアップ" 機能があるとします。これは、既にアカウントを持っている可能性があるため、現場担当者には適していません。 共有デバイス モードの場合は、アプリケーションのデータ処理にセキュリティを強化することもできます。

`getDeviceInformationWithParameters:completionBlock:`の`MSALPublicClientApplication` API を使用して、アプリが共有デバイス モードでデバイスで実行されているかどうかを判断します。

次のコード スニペットは、 `getDeviceInformationWithParameters:completionBlock:` API の使用例を示しています。

#### Swift

```swift
application.getDeviceInformation(with: nil, completionBlock: { (deviceInformation, error) in

    guard let deviceInfo = deviceInformation else {
        return
    }

    let isSharedDevice = deviceInfo.deviceMode == .shared
    // Change your app UX if needed
})
```

#### Objective-C

```objective
[application getDeviceInformationWithParameters:nil
                                completionBlock:^(MSALDeviceInformation * _Nullable deviceInformation, NSError * _Nullable error)
{
    if (!deviceInformation)
    {
        return;
    }

    BOOL isSharedDevice = deviceInformation.deviceMode == MSALDeviceModeShared;
    // Change your app UX if needed
}];
```

### サインインしているユーザーを取得し、ユーザーがデバイスで変更されたかどうかを判断する

共有デバイス モードをサポートするもう 1 つの重要な部分は、デバイス上のユーザーの状態を判断し、ユーザーが変更された場合、またはデバイスにユーザーがまったくいない場合にアプリケーション データをクリアすることです。 データが別のユーザーに漏洩しないようにする責任があります。

`getCurrentAccountWithParameters:completionBlock:` API を使用して、デバイスで現在サインインしているアカウントに対してクエリを実行できます。

##### Swift

```swift
let msalParameters = MSALParameters()
msalParameters.completionBlockQueue = DispatchQueue.main

application.getCurrentAccount(with: msalParameters, completionBlock: { (currentAccount, previousAccount, error) in

    // currentAccount is the currently signed in account
    // previousAccount is the previously signed in account if any
})
```

##### Objective-C

```objective
MSALParameters *parameters = [MSALParameters new];
parameters.completionBlockQueue = dispatch_get_main_queue();

[application getCurrentAccountWithParameters:parameters
                             completionBlock:^(MSALAccount * _Nullable account, MSALAccount * _Nullable previousAccount, NSError * _Nullable error)
{
    // currentAccount is the currently signed in account
    // previousAccount is the previously signed in account if any
}];
```

#### ユーザーをグローバルにサインインさせる

デバイスが共有デバイスとして構成されている場合、アプリケーションは `acquireTokenWithParameters:completionBlock:` API を呼び出してアカウントにサインインできます。 アカウントは、最初のアプリがアカウントにサインインした後、デバイス上のすべての対象アプリでグローバルに利用できるようになります。

##### Objective-C

```objective
MSALInteractiveTokenParameters *parameters = [[MSALInteractiveTokenParameters alloc] initWithScopes:@[@"api://myapi/scope"] webviewParameters:[self msalTestWebViewParameters]];

parameters.loginHint = self.loginHintTextField.text;

[application acquireTokenWithParameters:parameters completionBlock:completionBlock];
```

#### ユーザーをグローバルにサインアウトさせる

次のコードは、サインインしているアカウントを削除し、キャッシュされたトークンをアプリだけでなく、共有デバイス モードのデバイスからもクリアします。 ただし、アプリケーションから *データ* をクリアすることはありません。 アプリケーションからデータをクリアし、アプリケーションがユーザーに表示している可能性があるキャッシュされたデータをクリアする必要があります。

##### Swift

```swift
let account = .... /* account retrieved above */

let signoutParameters = MSALSignoutParameters(webviewParameters: self.webViewParamaters!)
signoutParameters.signoutFromBrowser = true // To trigger a browser signout in Safari.

application.signout(with: account, signoutParameters: signoutParameters, completionBlock: {(success, error) in
    if let error = error {

        // Signout failed

        return

    }

    // Sign out completed successfully

})
```

##### Objective-C

```objective
MSALAccount *account = ... /* account retrieved above */;

MSALSignoutParameters *signoutParameters = [[MSALSignoutParameters alloc] initWithWebviewParameters:webViewParameters];

signoutParameters.signoutFromBrowser = YES; // To trigger a browser signout in Safari.

[application signoutWithAccount:account signoutParameters:signoutParameters completionBlock:^(BOOL success, NSError * _Nullable error)

{

    if (!success)

    {

        // Signout failed

        return;

    }

    // Sign out completed successfully

}];
```

[Apple デバイス用の Microsoft Enterprise SSO プラグイン](https://learn.microsoft.com/ja-jp/entra/identity-platform/apple-sso-plugin)は、アプリケーションの状態のみをクリアします。 Safari ブラウザーでは状態がクリアされません。 コード スニペットに示されている省略可能な `signoutFromBrowser` プロパティを使用して、Safari でブラウザーのサインアウトをトリガーできます。 これにより、ブラウザーがデバイス上で短時間起動します。

#### ブロードキャストを受信して、他のアプリケーションから開始されたグローバル サインアウトを検出する

アカウント変更ブロードキャストを受信するには、ブロードキャスト レシーバーを登録する必要があります。 アカウント変更ブロードキャストを受信したら、すぐに サインインしているユーザーを取得し、デバイスでユーザーが変更されたかどうかを判断します。 変更が検出された場合は、前にサインインしていたアカウントのデータのクリーンアップを開始します。 すべての操作を適切に停止し、データのクリーンアップを行うことをお勧めします。

次のコード スニペットは、ブロードキャスト レシーバーを登録する方法を示しています。

```objectivec
NSString *const MSAL_SHARED_MODE_CURRENT_ACCOUNT_CHANGED_NOTIFICATION_KEY = @"SHARED_MODE_CURRENT_ACCOUNT_CHANGED";

- (void) registerDarwinNotificationListener 

{ 

   CFNotificationCenterRef center =

   CFNotificationCenterGetDarwinNotifyCenter(); 

   CFNotificationCenterAddObserver(center, nil,

   sharedModeAccountChangedCallback,

   (CFStringRef)MSAL_SHARED_MODE_CURRENT_ACCOUNT_CHANGED_NOTIFICATION_KEY, 

   nil, CFNotificationSuspensionBehaviorDeliverImmediately); 

} 

// CFNotificationCallbacks used specifically for Darwin notifications leave userInfo unused 

void sharedModeAccountChangedCallback(CFNotificationCenterRef center, void * observer, CFStringRef name, void const * object, __unused CFDictionaryRef userInfo) 

{ 

    // Invoke account cleanup logic here 

} 
```

`CFNotificationAddObserver`または Swift で対応するメソッド シグネチャを表示するために使用できるオプションの詳細については、次を参照してください。

- [CFNotificationAddObserver](https://developer.apple.com/documentation/corefoundation/1543316-cfnotificationcenteraddobserver?language=objc)
- [CFNotificationCallback](https://developer.apple.com/documentation/corefoundation/cfnotificationcallback?language=objc)

iOS の場合、アプリにはバックグラウンドでアクティブな状態を維持し、Darwin の通知をリッスンするためのバックグラウンド アクセス許可が必要です。 バックグラウンド機能は、別のバックグラウンド操作をサポートするために追加する必要があります。このアプリには、Darwin の通知をリッスンするだけのバックグラウンド機能がある場合、Apple App Store から拒否される可能性があります。 アプリが既にバックグラウンド操作を完了するように構成されている場合は、その操作の一部としてリスナーを追加できます。 iOS のバックグラウンド機能の詳細については、「[バックグラウンド実行モードの構成」](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes)を参照してください。

### 共有デバイス モードをサポートする Microsoft アプリケーション

次のMicrosoft アプリケーションでは、共有デバイス モードMicrosoft Entraサポートされています。

- [Microsoft Teams](https://learn.microsoft.com/ja-jp/microsoftteams/platform/)
- [Microsoft Viva Engage](https://learn.microsoft.com/ja-jp/viva/engage/overview) (以前[の Yammer](https://learn.microsoft.com/ja-jp/viva/engage/overview))
- [Microsoft Outlook](https://learn.microsoft.com/ja-jp/mem/intune/apps/app-configuration-policies-outlook)
- [Microsoft Power Apps](https://learn.microsoft.com/ja-jp/power-apps/)
- [Microsoft Power BI Mobile](https://learn.microsoft.com/ja-jp/power-bi/consumer/mobile/mobile-app-shared-device-mode)
- [Microsoft Edge](https://learn.microsoft.com/ja-jp/microsoft-edge/)
- [Microsoft Word](https://learn.microsoft.com/ja-jp/microsoft-365-apps/mac/configure-shared-device-mode)
- [Microsoft Excel](https://learn.microsoft.com/ja-jp/microsoft-365-apps/mac/configure-shared-device-mode)
- [Microsoft PowerPoint](https://learn.microsoft.com/ja-jp/microsoft-365-apps/mac/configure-shared-device-mode)

Important

パブリック プレビューはサービス レベル アグリーメントなしで提供され、運用環境のワークロードには推奨されません。 一部の機能はサポートされていないか、機能が制限されている可能性があります。 詳細については、「 [オンライン サービスのユニバーサル ライセンス条項](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)」を参照してください。

### 共有デバイス モードをサポートするサード パーティの MMM

次のサード パーティ製モバイル デバイス管理 (MDM) プロバイダーは、共有デバイス モードMicrosoft Entraサポートしています。

- [Jamf](https://learn.jamf.com/en-US/bundle/jamf-pro-release-notes-current/page/New_Features_and_Enhancements.html#ariaid-title5)
- [SOTI](https://www.soti.net/mc/help/v2025.1/en/console/configurations/profiles/configurations/categories/security/microsoft_authenticator_sso_for_ios_devices.html)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/single-sign-on-macos-ios"} -->
## macOS と iOS で SSO を構成する

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/single-sign-on-macos-ios
- Service: msal / msal-ios-mac
- Article date: 2024-02-19
- Summary: macOS と iOS でシングル サインオン (SSO) を構成する方法について説明します。

macOS および iOS 用の Microsoft Authentication Library (MSAL) では、macOS/iOS アプリとブラウザー間のシングル サインオン (SSO) がサポートされています。 この記事では、次の SSO シナリオについて説明します。

- 複数のアプリ間のサイレント SSO

この種類の SSO は、同じ Apple Developer によって配布される複数のアプリ間で機能します。 キーチェーンから他のアプリによって書き込まれた更新トークンを読み取り、それらをアクセス トークンとサイレントに交換することで、サイレント SSO (つまり、ユーザーは資格情報の入力を求められません) を提供します。

- 認証ブローカーを介した SSO

Microsoftは、モバイル デバイスが Microsoft Entra ID に登録されている限り、さまざまなベンダーのアプリケーション間で SSO を有効にするブローカーと呼ばれるアプリを提供します。 この種類の SSO では、ブローカー アプリケーションをユーザーのデバイスにインストールする必要があります。

- **MSAL と Safari の間の SSO**

SSO は、 [ASWebAuthenticationSession クラスを](https://developer.apple.com/documentation/authenticationservices/aswebauthenticationsession?language=objc) 通じて実現されます。 他のアプリと Safari ブラウザーからの既存のサインイン状態が使用されます。 同じ Apple Developer によって配布されるアプリに限定されるわけではありませんが、ユーザーの操作が必要です。

アプリで既定の Web ビューを使用してユーザーをサインインすると、MSAL ベースのアプリケーションと Safari の間で自動 SSO が取得されます。 MSAL でサポートされる Web ビューの詳細については、「 [ブラウザーと WebView のカスタマイズ](https://learn.microsoft.com/ja-jp/entra/msal/objc/customize-webviews)」を参照してください。

現在、この種類の SSO は macOS では使用できません。 macOS 上の MSAL では、Safari で SSO がサポートされていない WKWebView のみがサポートされます。

Note

iOS は、ログインを実行するために一時的なブラウザーを使用するため、ログイン直後にセッション Cookie をクリアします。 このブラウザーはセッション Cookie を共有しません。 iOS で SSO を機能させるには、永続的な Cookie を利用するために KMSI を有効にする必要があります。

- **ADAL と MSAL macOS/iOS アプリ間のサイレント SSO**

MSAL Objective-C、ADAL Objective-C ベースのアプリに対する移行と SSO をサポートします。 アプリは、同じ Apple Developer によって配布される必要があります。

[ADAL ベースのアプリと MSAL ベースのアプリ間のアプリ間 SSO の手順については、macOS と iOS](https://learn.microsoft.com/ja-jp/entra/msal/objc/sso-between-adal-msal-apps) 上の ADAL アプリと MSAL アプリ間の SSO に関するページを参照してください。

### アプリ間のサイレント SSO

MSAL では、iOS キーチェーン アクセス グループを介した SSO 共有がサポートされています。

アプリケーション全体で SSO を有効にするには、次の手順を実行する必要があります。詳細については、以下で説明します。

1. すべてのアプリケーションで同じクライアント ID またはアプリケーション ID が使用されていることを確認します。
2. キーチェーンを共有できるように、すべてのアプリケーションが Apple の同じ署名証明書を共有していることを確認します。
3. アプリケーションごとに同じキーチェーンエンタイトルメントを要求します。
4. 既定のキーチェーンと異なる場合に使用する共有キーチェーンについて MSAL SDK に伝えます。

#### 同じクライアント ID とアプリケーション ID を使用する

Microsoft ID プラットフォームでトークンを共有できるアプリケーションを把握するには、それらのアプリケーションで同じクライアント ID またはアプリケーション ID を共有する必要があります。 これは、ポータルで最初のアプリケーションを登録したときに提供された一意の識別子です。

Microsoft ID プラットフォーム が同じ Application ID を使用するアプリを見分ける方法は、**リダイレクト URI** によるものです。 各アプリケーションは、オンボード ポータルに複数のリダイレクト URI を登録できます。 スイート内の各アプリには、異なるリダイレクト URI があります。 例えば次が挙げられます。

App1 リダイレクト URI: `msauth.com.contoso.mytestapp1://auth` App2 リダイレクト URI: `msauth.com.contoso.mytestapp2://auth` App3 リダイレクト URI: `msauth.com.contoso.mytestapp3://auth`

リダイレクト URI の形式は、MSAL リダイレクト URI 形式の要件に記載されている MSAL がサポートする [形式](https://learn.microsoft.com/ja-jp/entra/msal/objc/redirect-uris-ios#msal-redirect-uri-format-requirements)と互換性がある必要があります。

#### アプリケーション間のキーチェーン共有を設定する

キーチェーン共有を有効にするには、Apple の [機能の追加](https://developer.apple.com/documentation/xcode/configuring-keychain-sharing) に関する記事を参照してください。 重要なのは、キーチェーンを呼び出す内容を決定し、SSO に関係するすべてのアプリケーションにその機能を追加することです。

エンタイトルメントを正しく設定すると、次の例のような `entitlements.plist` ファイルがプロジェクト ディレクトリに表示されます。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>keychain-access-groups</key>
    <array>
        <string>$(AppIdentifierPrefix)com.myapp.mytestapp</string>
        <string>$(AppIdentifierPrefix)com.myapp.mycache</string>
    </array>
</dict>
</plist>
```

##### 新しいキーチェーン グループを追加する

新しいキーチェーン グループをプロジェクトの **[機能]** に追加します。 キーチェーン グループは次のようになります。

- `com.microsoft.adalcache` iOS の場合
- `com.microsoft.identity.universalstorage` macOS の場合。

[Image: キーチェーンの例]

詳細については、 [キーチェーン グループ](https://learn.microsoft.com/ja-jp/entra/msal/objc/howto-v2-keychain-objc)を参照してください。

### アプリケーション オブジェクトを構成する

各アプリケーションでキーチェーンの権利を有効にし、SSO を使用する準備ができたら、次の例のようにキーチェーン アクセス グループで `MSALPublicClientApplication` を構成します。

Objective-C:

```objc
NSError *error = nil;
MSALPublicClientApplicationConfig *configuration = [[MSALPublicClientApplicationConfig alloc] initWithClientId:@"<my-client-id>"];
configuration.cacheConfig.keychainSharingGroup = @"my.keychain.group";

MSALPublicClientApplication *application = [[MSALPublicClientApplication alloc] initWithConfiguration:configuration error:&error];
```

Swift:

```swift
let config = MSALPublicClientApplicationConfig(clientId: "<my-client-id>")
config.cacheConfig.keychainSharingGroup = "my.keychain.group"

do {
   let application = try MSALPublicClientApplication(configuration: config)
  // continue on with application
} catch let error as NSError {
  // handle error here
}
```

Warning

アプリケーション間でキーチェーンを共有すると、アプリケーション全体でユーザーまたはすべてのトークンを削除できます。 バックグラウンド処理を行うためにトークンに依存するアプリケーションがある場合、これは特に影響を受けます。 キーチェーンを共有する場合、アプリで Microsoft identity SDK の削除操作を使用する際は、細心の注意を払う必要があります。

それです！ Microsoft ID SDK は、すべてのアプリケーションで資格情報を共有するようになりました。 アカウントの一覧は、アプリケーション インスタンス間でも共有されます。

### iOS 上の認証ブローカーを介した SSO

MSAL は、Microsoft Authenticatorを使用したブローカー認証のサポートを提供します。 Microsoft Authenticatorは、登録されたデバイスMicrosoft Entra SSO を提供し、アプリケーションが条件付きアクセス ポリシーに従うのにも役立ちます。

アプリの認証ブローカーを使用して SSO を有効にする手順を次に示します。

1. アプリケーションのブローカー互換リダイレクト URI 形式をアプリの Info.plist に登録します。 ブローカー互換のリダイレクト URI 形式が `msauth.<app.bundle.id>://auth`。 '&lt;app.bundle.id&gt;' をアプリケーションのバンドル ID に置き換えます。 例えば次が挙げられます。

    ```xml
    <key>CFBundleURLSchemes</key>
    <array>
        <string>msauth.<app.bundle.id></string>
    </array>
    ```
2. アプリの Info.plist の `LSApplicationQueriesSchemes`の下に、次のスキームを追加します。

    ```xml
    <key>LSApplicationQueriesSchemes</key>
    <array>
         <string>msauthv2</string>
         <string>msauthv3</string>
    </array>
    ```
3. コールバックを処理するために、 `AppDelegate.m` ファイルに次のコードを追加します。

    Objective-C:

    ```objc
    - (BOOL)application:(UIApplication *)app openURL:(NSURL *)url options:(NSDictionary<NSString *,id> *)options
    {
        return [MSALPublicClientApplication handleMSALResponse:url sourceApplication:options[UIApplicationOpenURLOptionsSourceApplicationKey]];
    }
    ```

    Swift:

    ```swift
    func application(_ app: UIApplication, open url: URL, options: [UIApplication.OpenURLOptionsKey : Any] = [:]) -> Bool {
        return MSALPublicClientApplication.handleMSALResponse(url, sourceApplication: options[UIApplication.OpenURLOptionsKey.sourceApplication] as? String)
    }
    ```

**Xcode 11 を使用している場合は**、代わりに MSAL コールバックを `SceneDelegate` ファイルに配置する必要があります。 以前の iOS との互換性を保持するために UISceneDelegate と UIApplicationDelegate の両方をサポートしている場合は、MSAL コールバックを両方のファイルに配置する必要があります。

Objective-C:

```objc
 - (void)scene:(UIScene *)scene openURLContexts:(NSSet<UIOpenURLContext *> *)URLContexts
 {
     UIOpenURLContext *context = URLContexts.anyObject;
     NSURL *url = context.URL;
     NSString *sourceApplication = context.options.sourceApplication;

     [MSALPublicClientApplication handleMSALResponse:url sourceApplication:sourceApplication];
 }
```

Swift:

```swift
func scene(_ scene: UIScene, openURLContexts URLContexts: Set<UIOpenURLContext>) {

        guard let urlContext = URLContexts.first else {
            return
        }

        let url = urlContext.url
        let sourceApp = urlContext.options.sourceApplication

        MSALPublicClientApplication.handleMSALResponse(url, sourceApplication: sourceApp)
    }
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/ssl-issues"} -->
## TLS/SSL の問題のトラブルシューティング (MSAL iOS/macOS)

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/ssl-issues
- Service: msal / msal-ios-mac
- Article date: 2024-02-19
- Summary: MSAL での TLS/SSL 証明書の使用に関するさまざまな問題の対処方法について説明します。Objective-C ライブラリ。

この記事では、iOS および macOS 用の Microsoft Authentication Library (MSAL) の使用中に発生する可能性がある問題のトラブルシューティングに役立つ情報を提供します。

### ネットワークの問題。

**エラー -1200**: "SSL エラーが発生し、サーバーへのセキュリティで保護された接続を確立できません。"

このエラーは、接続がセキュリティで保護されていないことを意味します。 証明書が無効な場合に発生します。 TLS チェックに失敗しているサーバーなど、詳細については、エラー オブジェクトの `NSURLErrorFailingURLErrorKey` ディクショナリの`userInfo`を参照してください。

このエラーは、Apple のネットワーク ライブラリからのエラーです。 NSURL エラー コードの完全な一覧は、macOS SDK と iOS SDK の NSURLError.h にあります。 このエラーの詳細については、「 [URL 読み込みシステム エラー コード」を](https://developer.apple.com/documentation/foundation/1508628-url_loading_system_error_codes?language=objc)参照してください。

### 証明書の問題

無効な証明書を提供する URL が認証フローの一部として使用するサーバーに接続する場合、問題の診断を開始するには、 [SSL サーバー テスト](https://www.ssllabs.com/ssltest/analyze.html)などの SSL 検証サービスを使用して URL をテストすることをお勧めします。 さまざまなシナリオとブラウザーに対してサーバーをテストし、多くの既知の脆弱性をチェックします。

既定では、Apple の新しい [App Transport Security (ATS)](https://developer.apple.com/library/archive/documentation/General/Reference/InfoPlistKeyReference/Articles/CocoaKeys.html#//apple_ref/doc/uid/TP40009251-SW35) 機能は、TLS/SSL 証明書を使用するアプリに、より厳格なセキュリティ ポリシーを適用します。 一部のオペレーティング システムと Web ブラウザーでは、既定でこれらのポリシーの適用が開始されています。 セキュリティ上の理由から、ATS を無効にしないことをお勧めします。

SHA-1 ハッシュを使用する証明書には既知の脆弱性があります。 ほとんどの最新の Web ブラウザーでは、SHA-1 ハッシュを使用した証明書は許可されていません。

### キャプティブポータル

キャプティブ ポータルは、ユーザーが最初に Wi-Fi ネットワークにアクセスし、そのネットワークへのアクセスをまだ許可されていないときに、ユーザーに Web ページを表示します。 ユーザーがポータルの要件を満たすまで、インターネット トラフィックをインターセプトします。 ユーザーがポータルを介して接続するまで、ユーザーがネットワーク リソースに接続できないためのネットワーク エラーが予想されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/objc/sso-between-adal-msal-apps"} -->
## ADAL アプリと MSAL アプリ間の SSO (iOS/macOS)

- Source: https://learn.microsoft.com/ja-jp/entra/msal/objc/sso-between-adal-msal-apps
- Service: msal / msal-ios-mac
- Article date: 2024-02-19
- Summary: ADAL アプリと MSAL アプリ間で SSO を共有する方法について説明します

iOS 用Microsoft Authentication Library (MSAL) は、アプリケーション間で [ADAL Objective-C](https://github.com/AzureAD/azure-activedirectory-library-for-objc) と SSO 状態を共有できます。 アプリを自分のペースで MSAL に移行できるため、ADAL ベースと MSAL ベースのアプリが混在していても、ユーザーはクロスアプリ SSO の恩恵を受けることができます。

MSAL SDK を使用してアプリ間の SSO を設定する方法のガイダンスについては、複数の [アプリ間のサイレント SSO](https://learn.microsoft.com/ja-jp/entra/msal/objc/single-sign-on-macos-ios#silent-sso-between-apps) に関するページを参照してください。 この記事では、ADAL と MSAL の間の SSO について説明します。

SSO を実装する詳細は、使用している ADAL のバージョンによって異なります。

### ADAL 2.7.x

このセクションでは、MSAL と ADAL 2.7.x の SSO の違いについて説明します

#### キャッシュ形式

ADAL 2.7.x は MSAL キャッシュ形式を読み取ることができます。 バージョン ADAL 2.7.x でのアプリ間 SSO に特別な操作を行う必要はありません。 ただし、これら 2 つのライブラリでサポートされているアカウント識別子の違いに注意してください。

#### アカウント識別子の違い

MSAL と ADAL では、異なるアカウント識別子が使用されます。 ADAL では、プライマリ アカウント識別子として UPN が使用されます。 MSAL では、AAD アカウントのオブジェクト ID とテナント ID に基づく表示不可能なアカウント識別子と、他の種類のアカウントに対する `sub` 要求が使用されます。

MSAL 結果で `MSALAccount` オブジェクトを受け取ると、 `identifier` プロパティにアカウント識別子が含まれます。 アプリケーションは、後続のサイレント要求にこの識別子を使用する必要があります。

`identifier`に加えて、`MSALAccount` オブジェクトには、`username`と呼ばれる表示可能な識別子が含まれています。 これは、ADAL の `userId` に変換されます。 `username` は一意の識別子とは見なされず、いつでも変更できるため、ADAL との下位互換性シナリオでのみ使用する必要があります。 MSAL では、 `username` または `identifier`を使用したキャッシュ クエリがサポートされています。 `identifier` によるクエリが推奨されます。

次の表は、ADAL と MSAL のアカウント識別子の違いをまとめたものです。

| アカウント識別子 | MSAL | ADAL 2.7.x | 古い ADAL (ADAL 2.7.x より前) |
| --- | --- | --- | --- |
| 表示可能な識別子 | `username` | `userId` | `userId` |
| 一意の表示不可能な識別子 | `identifier` | `homeAccountId` | N/a |
| アカウント ID が不明です | で `allAccounts:` API を使用してすべてのアカウントに対してクエリを実行する `MSALPublicClientApplication` | N/a | N/a |

これは、これらの識別子を提供する `MSALAccount` インターフェイスです。

```objc
@protocol MSALAccount <NSObject>

/*!
 Displayable user identifier. Can be used for UI and backward compatibility with ADAL.
 */
@property (readonly, nullable) NSString *username;

/*!
 Unique identifier for the account.
 Save this for account lookups from cache at a later point.
 */
@property (readonly, nullable) NSString *identifier;

/*!
 Host part of the authority string used for authentication based on the issuer identifier.
 */
@property (readonly, nonnull) NSString *environment;

/*!
 ID token claims for the account.
 Can be used to read additional information about the account, e.g. name
 Will only be returned if there has been an id token issued for the client Id for the account's source tenant.
 */
@property (readonly, nullable) NSDictionary<NSString *, NSString *> *accountClaims;

@end
```

#### MSAL から ADAL への SSO

MSAL アプリと ADAL アプリがあり、ユーザーが最初に MSAL ベースのアプリにサインインする場合は、`username` オブジェクトから`MSALAccount`を保存し、`userId`として ADAL ベースのアプリに渡すことで、ADAL アプリで SSO を取得できます。 その後、ADAL は、 `acquireTokenSilentWithResource:clientId:redirectUri:userId:completionBlock:` API を使用してアカウント情報をサイレント モードで検索できます。

#### ADAL から MSAL への SSO

MSAL アプリと ADAL アプリがあり、ユーザーが最初に ADAL ベースのアプリにサインインする場合は、MSAL のアカウント参照に ADAL ユーザー識別子を使用できます。 これは、ADAL から MSAL に移行する場合にも適用されます。

##### ADAL の homeAccountId

ADAL 2.7.x は、次のプロパティを使用して、結果の`homeAccountId` オブジェクト内の`ADUserInformation`を返します。

```objc
/*! Unique AAD account identifier across tenants based on user's home OID/home tenantId. */
@property (readonly) NSString *homeAccountId;
```

`homeAccountId` ADAL の場合は、MSAL の `identifier` に相当します。 この識別子は、 `accountForIdentifier:error:` API を使用してアカウント参照に MSAL で使用するために保存できます。

##### ADAL の `userId`

`homeAccountId`が使用できない場合、または表示可能な識別子しかない場合は、ADAL の`userId`を使用して MSAL 内のアカウントを参照できます。

MSAL では、まず、 `username` または `identifier`でアカウントを検索します。 クエリには常に `identifier` を使用し、フォールバックとして `username` のみを使用します。 アカウントが見つかった場合は、 `acquireTokenSilent` 呼び出しでアカウントを使用します。

Objective-C:

```objc
NSString *msalIdentifier = @"previously.saved.msal.account.id";
MSALAccount *account = nil;
    
if (msalIdentifier)
{
    // If you have MSAL account id returned either from MSAL as identifier or ADAL as homeAccountId, use it
    account = [application accountForIdentifier:@"my.account.id.here" error:nil];
}
else
{
    // Fallback to ADAL userId for migration
    account = [application accountForUsername:@"adal.user.id" error:nil];
}
    
if (!account)
{
  // Account not found.
  return;
}

MSALSilentTokenParameters *silentParameters = [[MSALSilentTokenParameters alloc] initWithScopes:@[@"user.read"] account:account];
[application acquireTokenSilentWithParameters:silentParameters completionBlock:completionBlock];
```

Swift:

```swift
        
let msalIdentifier: String?
var account: MSALAccount
        
do {
  if let msalIdentifier = msalIdentifier {
    account = try application.account(forIdentifier: msalIdentifier)
  }
  else {
    account = try application.account(forUsername: "adal.user.id") 
  }
             
  let silentParameters = MSALSilentTokenParameters(scopes: ["user.read"], account: account)          
  application.acquireTokenSilent(with: silentParameters) {
    (result: MSALResult?, error: Error?) in
    // handle result
  }  
} catch let error as NSError {
  // handle error or account not found
}
```

MSAL でサポートされているアカウント参照 API:

```objc
/*!
 Returns account for the given account identifier (received from an account object returned in a previous acquireToken call)
 
 @param  error      The error that occurred trying to get the accounts, if any, if you're
                    not interested in the specific error pass in nil.
 */
- (nullable MSALAccount *)accountForIdentifier:(nonnull NSString *)identifier
                                         error:(NSError * _Nullable __autoreleasing * _Nullable)error;
    
/*!
Returns account for for the given username (received from an account object returned in a previous acquireToken call or ADAL)
    
@param  username    The displayable value in UserPrincipleName(UPN) format
@param  error       The error that occurred trying to get the accounts, if any, if you're
                    not interested in the specific error pass in nil.
*/
- (MSALAccount *)accountForUsername:(NSString *)username
                              error:(NSError * __autoreleasing *)error;
```

### ADAL 2.x-2.6.6

このセクションでは、MSAL と ADAL 2.x-2.6.6 の SSO の違いについて説明します。

古い ADAL バージョンでは、MSAL キャッシュ形式がネイティブにサポートされていません。 ただし、ADAL から MSAL へのスムーズな移行を確実に行うために、MSAL はユーザーの資格情報を再度要求することなく、古い ADAL キャッシュ形式を読み取ることができます。

`homeAccountId`は古い ADAL バージョンでは使用できないため、`username`を使用してアカウントを検索する必要があります。

```objc
/*!
 Returns account for for the given username (received from an account object returned in a previous acquireToken call or ADAL)

 @param  username    The displayable value in UserPrincipleName(UPN) format
 @param  error       The error that occurred trying to get the accounts, if any.  If you're not interested in the specific error pass in nil.
 */
- (MSALAccount *)accountForUsername:(NSString *)username
                              error:(NSError * __autoreleasing *)error;
```

例えば次が挙げられます。

Objective-C:

```objc
MSALAccount *account = [application accountForUsername:@"adal.user.id" error:nil];;
MSALSilentTokenParameters *silentParameters = [[MSALSilentTokenParameters alloc] initWithScopes:@[@"user.read"] account:account];
[application acquireTokenSilentWithParameters:silentParameters completionBlock:completionBlock];
```

Swift:

```swift
do {
  let account = try application.account(forUsername: "adal.user.id")          
  let silentParameters = MSALSilentTokenParameters(scopes: ["user.read"], account: account)
  application.acquireTokenSilent(with: silentParameters) { 
    (result: MSALResult?, error: Error?) in
    // handle result
  }   
} catch let error as NSError { 
  // handle error or account not found
}
```

または、ADAL からアカウント情報を読み取るすべてのアカウントを読み取ることもできます。

Objective-C:

```objc
NSArray *accounts = [application allAccounts:nil];
    
if ([accounts count] == 0)
{
  // No account found.
  return; 
}
if ([accounts count] > 1)
{
  // You might want to display an account picker to user in actual application
  // For this sample we assume there's only ever one account in cache
  return;
}
    ``
MSALSilentTokenParameters *silentParameters = [[MSALSilentTokenParameters alloc] initWithScopes:@[@"user.read"] account:accounts[0]];
[application acquireTokenSilentWithParameters:silentParameters completionBlock:completionBlock];
```

Swift:

```swift
      
do {
  let accounts = try application.allAccounts()
  if accounts.count == 0 {
    // No account found.
    return
  }
  if accounts.count > 1 {
    // You might want to display an account picker to user in actual application
    // For this sample we assume there's only ever one account in cache
    return
  }
  
  let silentParameters = MSALSilentTokenParameters(scopes: ["user.read"], account: accounts[0])
  application.acquireTokenSilent(with: silentParameters) {
    (result: MSALResult?, error: Error?) in
    // handle result or error  
  }  
} catch let error as NSError { 
  // handle error
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/overview"} -->
## MSAL について学習する

- Source: https://learn.microsoft.com/ja-jp/entra/msal/overview
- Service: msal
- Article date: 2024-01-12
- Summary: Microsoft Authentication Library (MSAL) を使用すると、アプリケーション開発者はセキュリティで保護された Web API を呼び出すためにトークンを取得できます。 これらの Web API には、Microsoft Graph、その他の Microsoft API、サード パーティの Web API、または、独自の Web API が含まれます。 MSAL は、複数のアプリケーション アーキテクチャとプラットフォームをサポートします。

Microsoft Authentication Library (MSAL) を使用すると、ユーザーを認証し、セキュリティで保護された Web API にアクセスするため、開発者は Microsoft ID プラットフォームからセキュリティ トークンを取得できます。 これを使用して、Microsoft Graph、Microsoft API、サードパーティの Web API、または独自の Web API に安全にアクセスできます。 MSAL では、.NET、JavaScript、Java、Python、Android、iOS など、さまざまなアプリケーション アーキテクチャとプラットフォームがサポートされています。

MSAL は、サポートされているプラットフォーム用の一貫性のある API を使用して、トークンを取得するいくつかの方法を提供するトークン取得ライブラリです。 MSAL を使用すると、次のような利点があります。

- OAuth プロトコルに対してアプリケーションを直接記述する必要はありません。 配管はライブラリによって処理されます。
- ユーザーやアプリケーション (プラットフォームに適用できるとき) の代わりにトークンを取得できます。
- ライブラリはトークン キャッシュを保持し、有効期限が切れるときにトークンを更新します。 自分自身でトークンの有効期限を処理する必要はありません。
- どの対象ユーザーがアプリケーションにサインインするかを指定するのに役立ちます。 サインイン対象ユーザーには、個人の Microsoft アカウント、Microsoft Entra 外部 ID 組織のソーシャル ID、職場、学校、ソブリン クラウドや国内クラウドのユーザーを含めることができます。
- 構成ファイルからアプリケーションをセットアップするのに役立ちます。
- アクション可能な例外、ログ記録、およびテレメトリを公開することで、アプリのトラブルシューティングに役立ちます。

### アプリケーションの種類とシナリオ

MSAL を使用すると、Web アプリケーション、Web API、シングルページ アプリ (JavaScript)、モバイル アプリケーション、ネイティブ アプリケーション、デーモン、サーバー側アプリケーションなど、さまざまな種類のアプリケーションに対してトークンを取得できます。

MSAL は、次のようないくつかのアプリケーション シナリオで使用できます。

- シングル ページ アプリケーション (JavaScript)
- ユーザーの Web アプリケーションのサインイン
- Web アプリケーションがユーザーにサインインし、ユーザーに代わって Web API を呼び出す
- Web API 認証。認証されたユーザーのみがアクセスできるようにする
- サインインしているユーザーの代わりに別のダウンストリーム Web API を呼び出す Web API
- サインインしているユーザーの代わりに Web API を呼び出すデスクトップ アプリケーション
- 対話形式でサインインしているユーザーに代わって Web API を呼び出すモバイル アプリケーション
- それ自体に代わって Web API を呼び出すデスクトップ/サービス デーモン アプリケーション

### 言語とフレームワーク

| Library | サポートされるプラットフォームとフレームワーク |
| --- | --- |
| [MSAL.NET](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet) | .NET Framework、.NET、ユニバーサル Windows プラットフォーム |
| [MSAL Java](https://github.com/AzureAD/microsoft-authentication-library-for-java) | Windows、macOS、Linux |
| [MSAL Python](https://github.com/AzureAD/microsoft-authentication-library-for-python) | Windows、macOS、Linux |
| [MSAL.js](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-browser) | Vue.js、Ember.js、Durandal.js などの JavaScript/TypeScript フレームワーク |
| [MSAL Node](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) | Express を使用した Web アプリ、Electron を使用したデスクトップ アプリ、クロスプラットフォームのコンソール アプリ |
| [MSAL React](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-react) | React および React ベースのライブラリ (Next.js、Gatsby.js) を備えたシングルページ アプリ |
| [MSAL Angular](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-angular) | Angular および Angular.js フレームワークを備えたシングルページ アプリ |
| [MSAL for ANDROID](https://github.com/AzureAD/microsoft-authentication-library-for-android) | Android |
| [iOS および macOS 用の MSAL](https://github.com/AzureAD/microsoft-authentication-library-for-objc) | iOS と macOS |
| [MSAL Go](https://github.com/AzureAD/microsoft-authentication-library-for-go) | Windows、macOS、Linux |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python"} -->
## PythonのMicrosoft Authentication Library (MSAL) の概要 - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python
- Service: msal / msal-python
- Article date: 2025-04-24
- Summary: Python 用 Microsoft Authentication Libraryを使用して、Microsoft ID を使用してユーザーまたはアプリにサインインします。"

Python 用 Microsoft Authentication Library (MSAL) を使用すると、Microsoft ID（[Microsoft Entra ID](https://azure.microsoft.com/services/active-directory/)、[Microsoft アカウント](https://account.microsoft.com)、および [Microsoft Entra ID](https://www.microsoft.com/security/business/identity-access/microsoft-entra-id) アカウント）を使用して、ユーザーまたはアプリをサインインさせることができます。 MSAL Pythonを使用すると、Microsoft Entra IDからトークンを取得して、Microsoft Graph、他[のMicrosoft](https://graph.microsoft.io/) API、独自の API などの保護された Web API を呼び出すことができます。

### Prerequisites

- アクティブなサブスクリプションを持つ Azure アカウント。 [無料アカウントを作成します](https://signup.azure.com/)。
- [Python 3.6+](https://www.python.org/downloads/)。

### パッケージをインストールする

Python パッケージの MSAL をインストールします。 [PyPI](https://pypi.org/project/msal/) で MSAL Pythonを見つけることができます。

```Bash
pip install msal
```

### ID の概念

MSAL Pythonは、[Microsoft ID プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-overview) エコシステムの一部です。 MSAL Pythonを効果的に使用してアプリケーションと API を保護するには、次の概念を理解してください。

- [ID とアクセス管理](https://learn.microsoft.com/ja-jp/entra/fundamentals/identity-fundamental-concepts)
- [認証と権限承認](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-vs-authorization)
- [Microsoft ID プラットフォーム における OAuth 2.0 と OpenID Connect (OIDC)](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols)
- [Microsoft ID プラットフォームの機密およびパブリック クライアント アカウント](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications)
- [セキュリティ トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-tokens)

### 使用シナリオ

MSAL Pythonを使用するには、アプリケーションをMicrosoft ID プラットフォームに登録します。 アクティブなサブスクリプションを持つAzure アカウントが必要です。 [無料アカウント](https://signup.azure.com/) がない場合は作成します。 [顧客テナント](https://learn.microsoft.com/ja-jp/entra/external-id/customers/quickstart-tenant-setup)または[従業員テナント](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-app-sign-user-app-registration?tabs=python)にアプリを登録できます。

アプリケーションでは、MSAL Pythonを使用して、保護された API にアクセスするためのトークンを取得できます。 アプリの種類が異なると、異なる認証フローを使用してトークンが取得されます。 サポートされているアプリの種類には、デスクトップ アプリケーション、Web アプリケーション、Web API、ブラウザーのないデバイス (IoT デバイスなど) で実行されているアプリケーションが含まれます。

MSAL Pythonでは、アプリケーションは次のように分類されます。

- [パブリック クライアント アプリケーション](https://datatracker.ietf.org/doc/html/rfc6749#section-2.1) (デスクトップとモバイル)。 これらの種類のアプリでは、アプリ シークレットを安全に格納できません。
- [機密クライアント アプリケーション](https://datatracker.ietf.org/doc/html/rfc6749#section-2.1) (Web アプリ、Web API、デーモン アプリケーション)。 これらの種類のアプリは、Microsoft Entra IDに登録されたシークレットを安全に格納します。

詳細については、[パブリック クライアント アプリと機密クライアント アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications)に関するドキュメントと、[Microsoft ID プラットフォームのさまざまなアプリの種類とその認証フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios)を参照してください。

アプリケーションがパブリック クライアント アプリケーションか機密クライアント アプリケーションかを判断したら、MSAL Pythonを使用して、さまざまなシナリオのトークンを取得できます。

### 基本的な使用方法

MSAL Pythonを使用してトークンを取得するには、3 段階のパターンに従います。 フローごとにいくつかのバリエーションがあります。 実際の動作を確認したい場合は、 [サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-python/tree/dev/sample)をダウンロードしてください。

1. MSAL は、パブリック クライアント アプリケーションと機密クライアント アプリケーションの間のクリーンな分離に依存します。 そのため、 [`PublicClientApplication`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication) または [`ConfidentialClientApplication`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.confidentialclientapplication) インスタンスを作成し、アプリケーションのライフサイクル中に再利用します。 たとえば、パブリック クライアント アプリケーションの場合、初期化コードは次のようになります。

    ```python
    from msal import PublicClientApplication
    
    app = PublicClientApplication(
        "your_client_id",
        authority="https://login.microsoftonline.com/common")
    ```

    機関の値は、サインインするアカウントの種類と、アプリが登録されているテナントの種類によって異なります。 たとえば、従業員テナント (Microsoft Entra ID) でプロビジョニングされた職場アカウントと個人用Microsoft アカウントの両方にサインインするには、`https://login.microsoftonline.com/common`を使用します。 顧客テナント内でプロビジョニングされた顧客アカウントでは、権限は `https://<subdomain>.ciamlogin.com` のような形式になります。 詳細については、 [トークン発行者のドキュメントを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens#validate-the-issuer)。
2. 最初にキャッシュからトークンを取得してみてください。 MSAL の API モデルでは、トークン キャッシュを利用する方法を明示的に制御できます。 キャッシュ部分は技術的には省略可能ですが、アプリケーションで使用することを強くお勧めします。 キャッシュを使用すると、追加の API 呼び出しを行わず、トークンの更新を自動的に処理することができます。

    ```python
    # initialize result variable to hole the token response
    result = None 
    
    # We now check the cache to see
    # whether we already have some accounts that the end user already used to sign in before.
    accounts = app.get_accounts()
    if accounts:
        # If so, you could then somehow display these accounts and let end user choose
        print("Pick the account you want to use to proceed:")
        for a in accounts:
            print(a["username"])
        # Assuming the end user chose this one
        chosen = accounts[0]
        # Now let's try to find a token in cache for this account
        result = app.acquire_token_silent(["User.Read"], account=chosen)
    ```
3. キャッシュに適切なトークンがない場合、または前の手順をスキップすることを選択した場合は、トークンを取得するためにMicrosoft Entra IDに要求を送信します。 クライアントの種類とシナリオに応じてさまざまな方法がありますが、この例では、 [`acquire_token_interactive`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication#msal-application-publicclientapplication-acquire-token-interactive)を使用する方法を示しています。この方法では、ユーザーに資格情報の入力を求めます。

    ```python
    if not result:
        # So no suitable token exists in cache. Let's get a new one from Azure AD.
        result = app.acquire_token_interactive(scopes=["User.Read"])
    if "access_token" in result:
        print(result["access_token"])  # Yay!
    else:
        print(result.get("error"))
        print(result.get("error_description"))
        print(result.get("correlation_id"))  # You may need this when reporting a bug
    ```
4. コードを *msaltest.py などのPython* ファイルにローカルに保存します。
5. `python .\msalpytest.py`を実行してコードを実行します。 次のビジュアルは、この例のサインイン エクスペリエンスを示しています。

    [Image: ユーザーが自分のアカウントでサインインするように求めるアプリの例]
6. 認証が完了し、ブラウザーを閉じると、ターミナルに出力されたアクセス トークンを確認できるようになります。

### 堅牢なエンタープライズ対応アプリケーションのベスト プラクティス

MSAL Pythonを使用して、保護された Web API のトークンを取得できます。 また、更新トークンを自分で処理する必要はありません。 ただし、堅牢でエンタープライズ対応のアプリケーションを構築するには、もう少し行う必要があります。 たとえば、次の手順を実行します。

- トークンを取得する場合と、保護された Web API を呼び出すときの両方で[、例外を処理](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-handling-exceptions?tabs=python)します。 特に、テナント管理者が Multi Factor Authentication (MFA) を適用するように[条件付きアクセス](https://github.com/AzureAD/microsoft-authentication-library-for-python/wiki/Conditional-Access-and-Claims-Challenges) ポリシーを設定しているMicrosoft Entra テナントでアプリケーションを実行する場合は、要求チャレンジを処理する必要があります。
- ログ [記録](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-logging?tabs=python) を有効にして、ユーザーのプライバシーを尊重し、GDPR に準拠しながら、アプリケーションのトラブルシューティングを行い、ユーザーを支援することができます。

### Samples

MSAL Pythonの使用を開始するために使用できるサンプルがいくつかあります。

- [ライブラリ リポジトリ](https://github.com/AzureAD/microsoft-authentication-library-for-python/blob/1.22.0/sample)のサンプル。 これらのサンプルは、MSAL Pythonを使用して実装するさまざまな構成と認証フローを示しています。
- [ドキュメントで使用されているサンプル](https://github.com/Azure-Samples/ms-identity-docs-code-python)を含む 1 つのリポジトリ。 これらのサンプルには、最初からビルドしてレプリケートするのに役立つサポート ドキュメントがあります。

### References

- GitHub[上の](https://github.com/AzureAD/microsoft-authentication-library-for-python) MSAL Python ライブラリ リポジトリ
- MSAL Python の [GitHub でのリリース](https://github.com/AzureAD/microsoft-authentication-library-for-python/releases)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/aad-b2c"} -->
## MSAL Pythonを使用して Azure AD B2C を操作する - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/aad-b2c
- Service: msal / msal-python
- Article date: 2024-02-07
- Summary: MSAL Pythonを使用すると、Azure AD B2C を使用して、ソーシャル ID を使用したユーザーのサインイン、トークンの取得、サインイン エクスペリエンスのカスタマイズを行うことができます。

MSAL Pythonを使用すると、Azure [AD B2C](https://aka.ms/aadb2c) を使用して、ソーシャル ID でユーザーをサインインしたり、トークンを取得したり、サインイン エクスペリエンスをカスタマイズしたりできます。

Important

2025 年 5 月 1 日より、Azure AD B2C は新規のお客様向けに購入できなくなります。 詳細については、[AZURE AD B2C を引き続き購入できますか?](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/faq?tabs=app-reg-ga#azure-ad-b2c-end-of-sale)に関する FAQ を参照してください。

Azure AD B2C は[、ユーザー フロー](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/active-directory-b2c-reference-policies) (旧称ポリシー) の概念に基づいて構築されています。 MSAL Pythonでは、ユーザー フローを指定すると、権限の提供に変換されます。

- クライアント アプリケーションをインスタンス化するときは、権限でユーザー フローを `https://{tenant_name}.b2clogin.com/{tenant_name}.onmicrosoft.com/{user_flow}`として指定する必要があります。 その後、通常の `acquire_token_by_xyz(...)` はすべて、そのユーザー フローで動作します。 B2C シナリオと B2C 以外のシナリオの間に API サーフェスの違いはありません。 別の構成セットを入れ替えるだけで、同じ [Web アプリサンプル](https://github.com/Azure-Samples/ms-identity-python-webapp) が B2C 以外のシナリオと B2C シナリオの両方で機能します。
- プロファイル ユーザー フローの編集やパスワードのリセット ユーザー フローなど、一部のユーザー フローは、基本的にカスタマイズされたユーザー エクスペリエンスです。 これらのページの URL を取得するには、その`PublicClientApplication`を含む権限を持つ`{user_flow}`を作成し、`get_authorization_request_url(...)`を呼び出します。 ( [Web アプリのサンプル](https://github.com/Azure-Samples/ms-identity-python-webapp)では、より高いレベルのヘルパーを提供しています)。

これらの概要の詳細については、以下で説明します。

### B2C テナントとユーザー フローの権限

使用する権限は `https://{tenant_name}.b2clogin.com/{tenant_name}.onmicrosoft.com/{user_flow}` です。ここで:

- `tenant_name`は、"contoso" など、Azure AD B2C テナントの名前です。
- `user_flow` は、適用するユーザー フローの名前です (たとえば、サインイン/サインアップに "b2c\_1\_susi" がある場合があります)。

アプリケーションをビルドするときは、上記のように構築された機関を通常どおり指定する必要があります

```python
app = msal.PublicClientApplication(  # Or ConfidentialClientApplication(...)
    "your_client_id",
    authority="https://contoso.b2clogin.com/contoso.onmicrosoft.com/b2c_1_susi",
    ...)
```

Note

また、独自のカスタマイズされたドメイン名を使用して、機関が "https:// **contoso.com**/{tenant\_name}.onmicrosoft.com/{user\_flow}" のように見えるようにすることもできます。 内部では、MSAL Pythonは、すべての B2C ドメインのvalidate\_authorityチェック動作を自動的に調整します。 そのため、余分な操作を行う必要はありません。

### トークンの取得

機関の一部として既に提供されているユーザー フローに基づいて、Azure AD B2C で保護された API のトークンを取得することは、B2C 以外のシナリオで行うのとまったく同じです。 そのため、B2C 以外の[Python Web アプリサンプル](https://github.com/Azure-Samples/ms-identity-python-webapp)は、B2C Web アプリのサンプルとして機能します。 その主要なファイル `app.py` は、B2C 以外のシナリオと B2C シナリオの両方で変更なしで機能します。

```python
app.acquire_token_by_xyz(...)  # Same as in non-B2C scenarios
```

"異なるユーザー フロー用に異なる MSAL アプリを作成する" というパターンに従っている限り、ユーザー フローによってアカウントをフィルター処理する必要はありません (B2C ユーザー フローは分離された機関のように動作するように設計されているため)。 実際には、通常は同じ MSAL アプリとそのトークン キャッシュを SignIn ユーザー フロー用に再利用し、EditProfile または ResetPassword ユーザー フローを呼び出すときにのみ新しい 1 回限りの MSAL アプリを作成します。この場合、返されたトークン (存在する場合) は役に立ちません。

### EditProfile および ResetPassword ユーザー フローの例

EditProfile と ResetPassword のユーザー フローは次のとおりです。

- トークンの取得についてはあまり扱いません。 それは明白ではないかもしれませんが、現在、ある B2C ユーザー フローによって発行されたトークンは、別の B2C ユーザー フローによって発行されたトークンと必ずしも互換性がないためです。 ただし、より安全なパターンは、これらのトークンを共有しないように Web アプリを整理することです。
- カスタマイズされたユーザー エクスペリエンスについて詳しく説明します。 古い学校の Web アプリ (MSAL または B2C のコンテキスト外であっても) で、カスタマイズされたプロファイル編集エクスペリエンスを提供する方法を想像してみてください。 Web アプリのナビゲーション バーに、そのカスタマイズされたページを指すリンクを含めます。

[B2C Web アプリのサンプル](https://github.com/Azure-Samples/ms-identity-python-webapp/commit/6b7cb85b79571f0164b3cb13ab998e3976293739#diff-fb5aa1cd1261d08d02db6f7dc314d9ab) は、基になるすべての決定を非表示にするために、正確に編成されています。 HTML テンプレートを更新して、[プロファイルの編集] ページなどの新しいリンクを含めるだけで済みます。

```html
<a href='{{_build_auth_url(authority=config["B2C_PROFILE_AUTHORITY"])}}'>Edit Profile</a>
```

### B2C でのリソース所有者パスワード認証情報 (ROPC)

Warning

セキュリティ リスクのため、パブリック クライアント アプリケーションではリソース所有者パスワード資格情報 (ROPC) フローが非推奨になりました。 Microsoft では、より安全な認証フローを使用することをお勧めします。 [ROPC から移行](https://aka.ms/msal-ropc-migration)する方法に関する公式ガイダンスに従ってください。

B2C シナリオと B2C 以外のシナリオの間に API の違いはありません。 次のコンテンツは、ミニチュートリアルとして機能します。

- Azure AD B2C テナントで、新しいユーザー フローを作成し、[**ROPC を使用してサインイン**] を選択します。 これにより、テナントの ROPC ユーザー フローが有効になります。 詳細については、「 [リソース所有者のパスワード資格情報フローの構成](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/configure-ropc) 」を参照してください。
- ROPC ユーザー フローを含む機関で MSAL インスタンスを作成すると、 [`acquire_token_by_username_password(...)`](https://msal-python.readthedocs.io/en/latest/#msal.PublicClientApplication.acquire_token_by_username_password) は通常どおりに動作します。
- 制限事項: これは **、ローカル アカウント** (電子メールまたはユーザー名を使用して B2C に登録する) でのみ機能します。 このフローは、B2C (Facebook、Google など) でサポートされている IdP のいずれかにフェデレーションする場合は機能しません。

Microsoft[、リソース所有者のパスワード資格情報の付与を使用しないことをお勧めします](https://news.microsoft.com/features/whats-solution-growing-problem-passwords-says-microsoft/)。 ほとんどのシナリオでは、より安全な代替手段が利用でき、推奨されます。 このフローでは、アプリケーションに非常に高い信頼が必要であり、他のフローに存在しないリスクが伴います。 このフローは、より安全なフローが実行可能ではない場合にのみ使用してください。 詳細については、 [ユーザー名とパスワード](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/username-password-authentication) のガイダンスを参照してください。

### MSAL Python での B2C のキャッシュ

#### 既知の問題

MSAL Python トークン キャッシュの使用パターンは[、フィルターとして`get_accounts(...)` パラメーターをサポートする、`username`](https://msal-python.readthedocs.io/en/latest/#msal.ClientApplication.get_accounts)によって既存のすべてのアカウントに対してクエリを実行することから始まります。 そのユーザー名データは、ID トークン内の `preferred_username` 要求によって設定されます。

既定では、Azure AD B2C シナリオの多くでその要求が欠落しています。

顧客への影響は、アカウントを表示しようとすると、ユーザー名フィールドが空になることです。 Web アプリで認証コード フローを使用していて、ユーザーごとに 1 つのアカウントのみを処理している場合は、これは面倒ではありません。 ただし、ROPC フローを使用していて、エンド ユーザーのユーザー名が既にわかっている場合は、`accounts = app.get_accounts(username="john.doe@contoso.com")`が`"john.doe@contoso.com"`と一致しないため、`""`は空の結果を返します。

回避策は、B2C ユーザー フローをカスタマイズして `preferred_username` 要求を設定して返すか、特定のユーザー名パラメーターを指定せずに `app.get_accounts()` を呼び出すだけです。

### Samples

| Sample | Platform | 説明 |
| --- | --- | --- |
| [Microsoft ID Python Web アプリ](https://github.com/Azure-Samples/ms-identity-python-webapp) | Pythonをサポートするすべてのプラットフォーム | MSAL Pythonを使用して Azure Active Directory B2C 経由でユーザーを認証し、結果のトークンを使用して Web API にアクセスする方法を示す Web アプリ。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/client-capabilities"} -->
## クライアントの機能 - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/client-capabilities
- Service: msal / msal-python
- Article date: 2024-02-07
- Summary: Microsoft Entra サービスには、条件付きアクセス ポリシーなど、特定のシナリオに適用できる機能とポリシーが用意されています。

Microsoft Entra サービスには、[条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/conditional-access) ポリシーなど、特定のシナリオに適用できる機能とポリシーが用意されています。 Microsoft Entra サービスは、エンド ツー エンドのシナリオが機能するために、クライアント アプリケーションが機能に参加しているか、ポリシーを処理できるかを判断する必要があります。

- アプリケーション オブジェクトの**クライアント機能**パラメーターを使用すると、クライアント アプリケーションは、ポリシーまたは機能を処理するシナリオと準備状況に準拠していることを示すことができるため、Microsoft Entra IDはクライアントに適用できます。

    たとえば、条件付きアクセス シナリオのコンテキストでは、クライアント機能 `CP1` を追加すると、クライアントはリソース プロバイダー (MS Graph など) からの `claims challenge` を処理できることを意味します。 したがって、STS (セキュリティ トークン サービス) Microsoft Entraは、リソース プロバイダー (MS Graph など) からの要求チャレンジにつながる可能性がある要求をアクセス トークンに出力します。
- これらの機能は、クライアント機能文字列の一覧である `client_capabilities` パラメーターを使用してアプリケーション オブジェクトを作成するときに設定されます。

    ```python
    app = msal.PublicClientApplication(client_id="client_id", authority="your_authority", client_capabilities = ["CP1"])
    ```
- これらはアプリケーション レベルで設定されると、すべての要求でMicrosoft Entra承認エンドポイントとトークン エンドポイントに送信されます。
- 機能を設定する場合、クライアント アプリケーションは、ポリシーまたは機能がアプリケーションで処理されていることを確認する必要があります。

    - 上記の例では、アプリケーション オブジェクトにこのような機能 (`CP1`) が設定されている場合、クライアント アプリケーションは、リソース プロバイダー (MS Graph など) からの要求チャレンジがアプリケーションで処理されるようにする必要があります。 それについての詳細は、[クレーム チャレンジの処理](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/conditional-access#handling-claim-challenge-in-msal-python)で確認できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/client-credentials"} -->
## クライアントの資格情報 - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/client-credentials
- Service: msal / msal-python
- Article date: 2024-02-07
- Summary: MSAL Pythonには、アプリケーション シークレットと証明書という 2 種類のクライアント資格情報があります。

MSAL Pythonには、次の 2 種類のクライアント資格情報があります。

- アプリケーション シークレット
- 証明書

### アプリケーション シークレットを含むクライアント資格情報

Microsoft Entra IDを使用して機密クライアント アプリケーションを登録すると、クライアント シークレット (アプリケーション パスワードの一種) が生成されます。

#### アプリケーション登録ポータルを使用したクライアント シークレットの登録

クライアント資格情報の管理は、アプリケーションの **[証明書とシークレット** ] ページで行われます。

[Image: 画像]

- アプリケーション シークレット (名前付きクライアント シークレット) は、**新しいクライアント シークレット**を選択すると、機密クライアント アプリケーションの登録中にMicrosoft Entra IDによって生成されます。 その時点で、[ **保存**] を選択する前に、アプリで使用するシークレット文字列をクリップボードにコピーする必要があります。 この文字列は、今後再び表示されることはありません。

#### クライアント シークレットの使用

MSAL Pythonクライアント資格情報は、ADAL Python内の資格情報と似ていますが、クライアント資格情報はアプリケーションの構築時にパラメーターとして渡される点が異なります。 この場合、クライアント シークレットはパラメーターとして渡されます。 次に、機密クライアント アプリケーションが構築されると、スコープをパラメーターとして `acquire_token_for_client` が呼び出されます。

### 証明書を使用したクライアント資格情報

アプリケーションがMicrosoft Entra IDに登録されると、証明書の公開キーがアップロードされます。 アプリケーションの構築時に、 `thumbprint` と `private_key_file` がクライアント資格情報として渡されます。 トークンを取得する場合、クライアント アプリケーションはスコープをパラメーターとして渡して `acquire_token_for_client` メソッドを呼び出す必要があります。

クライアント資格情報フローを実装するときに使用する証明書と秘密キーを生成する手順は次のとおりです。

1. キーを生成します。

    `openssl genrsa -out server.pem 2048`
2. 証明書要求を作成します。

    `openssl req -new -key server.pem -out server.csr`
3. 証明書を生成します。

    `openssl x509 -req -days 365 -in server.csr -signkey server.pem -out server.crt`
4. この証明書 (`server.crt`) は、アプリケーション設定のAzure portalにアップロードする必要があります。 この証明書を保存すると、取得トークン呼び出しに必要なこの証明書の拇印がポータルに表示されます。 キーは、最初の手順で生成した `server.pem` キーになります。
5. これで、次のように MSAL Pythonの証明書を使用して、クライアント資格情報フローの資格情報を作成できます。

```python
client_credential = {
    "thumbprint": <thumbprint of cert file>,
    "private_key": <private key from the private_key_file>
 }
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/conditional-access"} -->
## 条件付きアクセスと要求チャレンジ - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/conditional-access
- Service: msal / msal-python
- Article date: 2024-02-07
- Summary: トークンをサイレントで取得すると、アクセスしようとしている API で条件付きアクセス要求チャレンジ (MFA ポリックなど) が必要な場合に、アプリケーションでエラーが発生する可能性があります。

### 経歴

トークンをサイレントに取得すると、アクセスしようとしている API で [条件付きアクセス要求チャレンジ](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/conditional-access-dev-guide) (MFA ポリシーなど) が必要な場合、アプリケーションでエラーが発生する可能性があります。

このエラーを処理するパターンは、MSAL を使用して対話形式でトークンを取得することです。 トークンを対話形式で取得すると、ユーザーにプロンプトが表示され、必要な条件付きアクセス ポリシーを満たす機会が与えられます。

Note

ポリシーに準拠するためにユーザーの操作を必要としない特定の条件付きアクセス ポリシーがあります。 このような場合は、acquire\_token\_silent メソッドを使用して返される要求チャレンジを処理し、ユーザーの操作を求めないようにすることをお勧めします。

場合によっては、条件付きアクセスが必要な API を呼び出す際に、API から返されるエラー内でクレーム チャレンジを受け取ることがあります。 たとえば、条件付きアクセス ポリシーでマネージド デバイス (Intune) を使用する場合、エラーは [AADSTS53000 のようになります。このリソースや同様のリソースにアクセスするには、デバイスを管理する必要があります](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/reference-aadsts-error-codes) 。 この場合、取得トークン呼び出しで要求を渡して、ユーザーが適切なポリシーを満たすように求めることができます。

### MSAL Pythonでの要求チャレンジの処理

条件付きアクセスを必要とする API を呼び出す場合、アプリケーションは要求チャレンジ エラーを処理する必要があります。 これは、Claims プロパティが空にならない [MSAL Python エラー応答](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-handling-exceptions?tabs=python)として表示されます。

要求チャレンジを処理するには、`claims_challenge` メソッドの `get_authorization_request_url()` パラメーターを使用する必要があります。 対話を必要としない場合は、`claims_challenge` メソッドで `acquire_token_silent()` パラメーターを使用する必要があります。メソッドは更新トークンを使用して新しいトークンを取得します。

**要求チャレンジ** は、アクセス トークンが承認されておらず、新しいアクセス トークンが必要な場合に、リソース プロバイダー (MS Graph など) が応答する *www-authenticate* ヘッダーのディレクティブです。 リソース プロバイダーからの要求チャレンジの例 (例: MS Graph) は次のようになります。 これは、401 である必要がある HTTP 状態コードと、上記のフィールドを含む *www-authenticate* ヘッダーで構成されます。

```http
HTTP 401; Unauthorized 
www-authenticate=Bearer realm="", 
authorization_uri="https://login.microsoftonline.com/common/oauth2/authorize", 
error="insufficient_claims", 
claims="returned_claims"
```

クライアントは要求を抽出し、acquire\_token\_by\_\* メソッドに渡す必要があります。 リソースから返される要求値が base64 でエンコードされている場合は、MSAL を呼び出す前にデコードする必要があります。 MSAL acquire\_token メソッドは、要求を json 文字列として受け入れます。 これは、リソース プロバイダーから返された要求を承認コード フローを使用して処理する方法の例です。

```python
claims_challenge = "claims returned from resource provider"
# if claims parameter is encoded, decode it and use the decoded claims
# decoded_claims_challenge = str(base64.b64decode(claims), "utf-8")

result = None

# Since you were using your previous AT and then met a claims challenge,
# you should've already be in a context with the current signed-in user.
# Here we assume you somehow already have that account,
# or you could possibly get it like this:
accounts = app.get_accounts()
assert accounts
account = accounts[0]

result = app.acquire_token_silent(scope, account=account, claims_challenge=claims_challenge)
if not result:
    # Auth endpoint call for interactive login (you can use auth url helper)
    auth_url = app.get_authorization_request_url(..., claims_challenge=claims_challenge)
    # Make a request to this auth_url to get back authorization_code
    result = app.acquire_token_by_authorization_code(..., claims_challenge=claims_challenge)
```

- この新しいアクセス トークンは、リソースへの要求で使用できるようになりました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/instance-metadata-caching"} -->
## インスタンス メタデータのキャッシュ - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/instance-metadata-caching
- Service: msal / msal-python
- Article date: 2024-02-07
- Summary: すべての開発者は、プログラムをより速く実行することを望んでいます。 この記事では、ワンライナーを追加して MSAL Python搭載アプリを作成し、トークンを約 1.5 倍から 2 倍速く取得する方法について説明します。

すべての開発者は、プログラムをより速く実行することを望んでいます。 この記事では、ワンライナーを追加して MSAL Python搭載アプリを作成し、トークンを約 1.5 倍から 2 倍速く取得する方法について説明します。

### 準備

1. まず、この実験を示す既存のサンプル スクリプトを選択します。 ユーザーの操作は必要ないため、 [ユーザー名パスワードのサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-python/blob/1.0.0/sample/username_password_sample.py)を選択します。そのため、時間の測定は人間の低速な操作の影響を受けなくなります。
2. 命令ごとにサンプルの config.json を構成 [します](https://github.com/AzureAD/microsoft-authentication-library-for-python/blob/1.0.0/sample/username_password_sample.py#L2-L15)。
3. 実行時間を計測するには、サンプルの冒頭に以下のオプションのスニペットを追加するとよいでしょう。

    ```python
    import time; t = time.time()
    ```

    次に、サンプルの最後に次の行を追加します。

    ```python
    print("It took", time.time() - t, "second(s)")
    ```

    トークン取得の一部ではないため、[実際の Microsoft Graph API呼び出しの行](https://github.com/AzureAD/microsoft-authentication-library-for-python/blob/1.0.0/sample/username_password_sample.py#L62-L65)をコメント アウトするのが理想的です。 最後に、必要に応じて、 [これらの 2 つの行](https://github.com/AzureAD/microsoft-authentication-library-for-python/blob/1.0.0/sample/username_password_sample.py#L31-L32) のコメントを解除して、ログ記録を有効にして、内部で何が起こるかを確認することもできます。

### の前に

ここで、複数回実行します。 次のような出力が表示されます。

```bash
$ python username_password_sample.py config.json
It took 0.9160797595977783 second(s)

$ python username_password_sample.py config.json
It took 0.7800290584564209 second(s)

$ python username_password_sample.py config.json
It took 0.8385567665100098 second(s)
```

そのため、トークンを取得するのに約 0.8 秒以上かかりました。

### 実際のマジック

それでは、楽しくお楽しみください。

これを 1 回実行してサード パーティ製モジュール "requests-cache" をインストールします。 `pip install requests-cache`し、サンプルの最初に次の行を追加します。

```python
import requests_cache; requests_cache.install_cache()
```

### 後の

ここで、複数回実行します。 次のような出力が表示されます。

```bash
$ python username_password_sample.py config.json
It took 0.41900205612182617 second(s)

$ python username_password_sample.py config.json
It took 0.480008602142334 second(s)

$ python username_password_sample.py config.json
It took 0.44204020500183105 second(s)
```

そのため、トークンを取得するのに約 0.4 秒以上かかりました。

### どうなっているのですか。

トークンを取得する前に、MSAL は、いくつかのメタデータを検索するために複数の検出エンドポイントにヒットする必要があります。 これらのメタデータは頻繁に変更されないため、キャッシュして再利用できます。 これらはすべて、HTTP レイヤーで行われる標準的なプラクティスです。そのため、MSAL Pythonは単独でそのような動作を実装する必要はありません。汎用 HTTP キャッシュ ライブラリによってこのジョブが実行されます。

この場合、MSAL Pythonは既に `requests` という名前の一般的な HTTP ライブラリを使用しています。その後、`requests-cache`にパッチを適用し、HTTP キャッシュの動作を自動的に提供するように設計された別の汎用ライブラリ`requests`があります。 さらに良いことに、既定ではそれをディスクに保存するため、コマンドラインのサンプルでも、毎回新しいプロセスとして実行されても、そのような HTTP キャッシュの恩恵を引き続き受けられます。

実際、このトリックは、MSAL のPythonだけでなく、アプリの他のすべてのキャッシュ可能な HTTP トラフィックを改善します。

### まとめ

これで、1 行のコードだけで 1.5 倍から 2 倍のパフォーマンス向上が実現しました。 また、HTTP を利用するすべてのアプリに汎用で適用できます。

ハッピーハッキング!
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/linux-broker-py"} -->
## Linux 上の認証ブローカーでの MSAL Pythonの使用 - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/linux-broker-py
- Service: msal / msal-python
- Article date: 2025-06-03
- Summary: MSAL は、Microsoftシングル サインオン for Linux を呼び出すことができます。これは、Intune Portal の依存関係として付属するコンポーネントです。 このコンポーネントは認証ブローカーとして機能し、アプリのユーザーはブローカーに知られているアカウントとの統合を利用できます。

Microsoft Authentication Library (MSAL) はソフトウェア開発キット (SDK) です。これにより、アプリは Linux ディストリビューションとは独立して配布される Linux コンポーネントである Microsoft シングル サインオンを Linux ブローカーに呼び出しますが、`sudo apt install microsoft-identity-broker`または`sudo dnf install microsoft-identity-broker`を使用してパッケージ マネージャーを使用してインストールされます。

このコンポーネントは認証ブローカーとして機能し、アプリのユーザーは、Linux に知られているアカウント (ブローカーから使用するアプリの Linux セッションにサインインしたアカウントなど) との統合の恩恵を受けることができます。

ブローカーは、Microsoft ([ポータル サイト](https://learn.microsoft.com/ja-jp/mem/intune-service/user-help/enroll-device-linux) など) によって開発されたアプリケーションの依存関係としてもバンドルされています。 インストールされているブローカーのインストールの例として、Linux コンピューターが[、Microsoft Intune](https://learn.microsoft.com/ja-jp/mem/intune/fundamentals/what-is-intune)などのエンドポイント管理ソリューションを介して会社のデバイスフリートに登録されている場合があります。

### ブローカーとは

認証ブローカーは、接続されているアカウントの認証ハンドシェイクとトークンメンテナンスを管理するユーザーのマシン上で実行されるアプリケーションです。 Linux オペレーティング システムでは、認証ブローカーとして Linux 用の Microsoft シングル サインオンが使用されます。 開発者と顧客にとって、次のような多くの利点があります。

- **シングル サインオンを有効にする**: アプリを使用すると、ユーザーがMicrosoft Entra IDで認証する方法を簡略化し、Microsoft Entra ID更新トークンを流出や誤用から保護できます
- **セキュリティの強化。** 多くのセキュリティ強化は、アプリケーション ロジックを更新する必要なく、ブローカーと共に提供されます。
- **機能のサポート。** ブローカー開発者の助けを借りて、豊富な OS とサービス機能にアクセスできます。
- **システム統合。** 組み込みのアカウント ピッカーでブローカー のプラグ アンド プレイを使用するアプリケーションにより、ユーザーは同じ資格情報を何度も再入力する代わりに、既存のアカウントをすばやく選択できます。
- **トークン保護。** Linux 向け Microsoft シングル サインオンでは、リフレッシュ トークンがデバイスにバインドされるようにします。

### ブローカーの使用をオプトインする方法

1. MSAL Python ライブラリでは、WSL とスタンドアロン Linux の両方でブローカーを有効にする`enable_broker_on_linux`フラグを導入しました。
    - Azure CLIの WSL でのみブローカー サポートを有効にすることが目的の場合は、WSL でのみ `enable_broker_on_wsl` フラグをアクティブ化するように Azure CLI アプリ コードを変更することを検討できます。
    - クロスプラットフォーム アプリケーションを作成する場合は、「`enable_broker_on_windows`」の記事で説明されているように、も使用する必要があります。
    - 次のオプトイン パラメーターの任意の組み合わせを true に設定できます。

| オプトイン フラグ | アプリが～上で実行される場合 | アプリでこれをデスクトップ プラットフォームリダイレクト URI として登録Azure portal |
| --- | --- | --- |
| Windows でブローカーを有効にする | Windows 10+ | ms-appx-web://Microsoft.AAD.BrokerPlugin/your\_client\_id |
| enable\_broker\_on\_wsl | WSL | ms-appx-web://Microsoft.AAD.BrokerPlugin/your\_client\_id |
| enable\_broker\_on\_mac | ポータル サイトがインストールされている Mac | msauth.com.msauth.unsignedapp://auth |
| enable\_broker\_on\_linux | Intune がインストールされている Linux | `https://login.microsoftonline.com/common/oauth2/nativeclient` (有効にする必要があります) |

1. アプリケーションでは、ブローカー固有のリダイレクト URI をサポートする必要があります。 `Linux`具体的には、リダイレクト URI の URL は次のようにする必要があります。

    ```text
    https://login.microsoftonline.com/common/oauth2/nativeclient
    ```
2. ブローカーを使用するには、PyPI のコア MSAL に加えて、ブローカー関連のパッケージをインストールする必要があります。

    ```python
    pip install "msal[broker]>=1.33.0b1,<2"
    ```
3. 構成したら、 `acquire_token_interactive` を呼び出してトークンを取得できます。

    ```python
    result = app.acquire_token_interactive(["User.ReadBasic.All"],
                        parent_window_handle=app.CONSOLE_WINDOW_HANDLE)
    ```

### ブローカー サポートのパラメーター

MSAL Pythonでブローカー サポートを構成するには、次のパラメーターを使用できます。 これらのパラメーターは、 `PublicClientApplication` コンストラクターまたは `acquire_token_interactive` メソッドに渡すことができます。

| Parameters: | タイプ | 説明 |
| --- | --- | --- |
| Windows でブローカーを有効にする | `boolean` | この設定は、アプリが Windows 10 以降で実行されている場合にのみ有効です。 このパラメーターの既定値は None です。つまり、MSAL はブローカーを使用しません。 `New in MSAL Python 1.25.0.` |
| enable\_broker\_on\_wsl | `boolean` | この設定は、アプリが WSL で実行されている場合にのみ有効です。 このパラメーターの既定値は None です。つまり、MSAL はブローカーを使用しません。 `New in MSAL Python 1.25.0`. |
| enable\_broker\_on\_mac | `boolean` | この設定は、ポータル サイトがインストールされている Mac でアプリが実行されている場合にのみ有効です。 このパラメーターの既定値は None です。つまり、MSAL はブローカーを使用しません。 `New in MSAL Python 1.31.0`. |
| enable\_broker\_on\_linux | `boolean` | この設定は、アプリが Intune がインストールされた Linux 上で実行されている場合にのみ有効です。 このパラメーターの既定値は None です。つまり、MSAL はブローカーを使用しません。 `New in MSAL Python 1.33.0`. |
| parent\_window\_handle | `int` | *オプション* |

#### parent\_window\_handleに関する注意事項

linux では使用されていない場合でも、 `parent_window_handle` パラメーターが必要です。 GUI アプリケーションの場合、ログイン プロンプトの場所はアドホックで決定され、現在は特定のウィンドウにバインドできません。 今後の更新では、このパラメーターを使用して *実際* の親ウィンドウが決定されます。

| 状態 | 説明 |
| --- | --- |
| アプリはブローカーを利用したくない | parent\_window\_handleを指定する必要はありません |
| アプリがブローカーを使用することを選択する | parent\_window\_handleが必要です |
| アプリは、Windowsまたは Mac システムで実行されている GUI アプリです | サインイン ウィンドウがアプリケーションのウィンドウの前面に表示されるように、そのウィンドウ ハンドルを指定する必要があります |
| アプリは、Windowsまたは Mac システムで実行されているコンソール アプリです | プレースホルダーを使用できます `PublicClientApplication.CONSOLE_WINDOW_HANDLE` |
| アプリはクロスプラットフォーム アプリケーションを意図しています | アプリは、`enable_broker_on_windows`に関する記事で説明されているように、を使用する必要があります。 |

### MSAL Pythonのブローカー サポートのフォールバック動作

MSAL はエラーアウトするか、非ブローカー フローにサイレント フォールバックします。

1. MSAL はenable\_broker\_を無視します... ブローカーでサポートされていないことがわかっている認証フローでブローカーをバイパスします。 これには、ADFS、B2C などが含まれます。 その他の「could-use-broker」シナリオについては、以下を参照してください。
2. アプリ開発者がブローカーを使用することをオプトインしたが、直接依存関係 "中間層" パッケージがインストールされていない場合、MSAL エラーが発生します。 エラー メッセージは、アプリ開発者が正しい依存関係 msal[broker] を宣言するように指示します。 このエラーはアプリ開発者が対処できるものなので、ここではエラーを返します。
3. MSAL は、オプトインされており、依存関係がインストールされているものの初期化に失敗した場合、ブローカーを自動的に無効化し、非ブローカー方式にフォールバックします。 これは、OS が古すぎるか、基になるブローカー コンポーネントが何らかの方法で使用できないデバイスで発生する可能性があります。 アプリ開発者やエンド ユーザーがここでできることはあまりありません。 最終的に、条件付きアクセス ポリシーによって、ユーザーは別のデバイスに切り替える必要があります。
4. ブローカーがオプトイン、インストール、初期化されたが、後続のトークン要求が失敗した場合、MSAL エラーが発生します。

Important

ブローカー関連のパッケージがインストールされておらず、認証ブローカーを使用しようとすると、 `ImportError: You need to install dependency by: pip install "msal[broker]>=1.xx,<2"`というエラーが表示されます。

Note

linux では使用されていない場合でも、 `parent_window_handle` パラメーターが必要です。 GUI アプリケーションの場合、ログイン プロンプトの場所はアドホックで決定され、現在は特定のウィンドウにバインドできません。 今後の更新では、このパラメーターを使用して *実際* の親ウィンドウが決定されます。

### トークンのキャッシュ

認証ブローカーは、更新とアクセス トークンのキャッシュを処理します。 カスタム キャッシュを設定する必要はありません。

### サンプル アプリのビルド

MSAL [Python GitHub リポジトリ](https://github.com/AzureAD/microsoft-authentication-library-for-python/)内の Linux 上の認証ブローカーで MSAL Pythonを使用する方法を示すサンプル アプリを見つけることができます。 サンプル アプリは `samples/console_app` ディレクトリにあり、認証にブローカーを使用する方法の例が含まれています。

#### **アプリの登録**

Azure ポータルでアプリの登録を更新し、Linux 用のブローカー固有のリダイレクト URI を含めます。

```text
https://login.microsoftonline.com/common/oauth2/nativeclient
```

#### **Linux の依存関係**

まず、Linux ディストリビューションに python3 がインストールされているかどうかを確認します。

```bash
python3 --version
```

そうでない場合は、ディストリビューションのパッケージ マネージャーを使用してインストールします。

## [Ubuntu](#tab/ubuntudep)
debian/Ubuntu ベースの Linux ディストリビューションにインストールするには:

```bash
sudo add-apt-repository -y universe
sudo apt update
sudo apt install python3 python3-pip libwebkit2gtk-4.1-dev -y
```

## [Red Hat Enterprise Linux](#tab/rheldep)
Red Hat/Fedora ベースの Linux ディストリビューションにインストールするには:

```bash
sudo dnf install python3 python3-pip libubsan webkitgtk4-devel -y
```

RHEL 8 の場合は、EPEL リポジトリから OpenSSL3 パッケージをインストールする必要もあります。

```bash
sudo dnf install -y "https://dl.fedoraproject.org/pub/epel/epel-release-latest-8.noarch.rpm"
sudo dnf update
sudo dnf install -y openssl3-devel openssl3-libs
```

---

#### **Python依存関係**

ブローカーを使用するには、PyPI のコア MSAL に加えて、ブローカー関連のパッケージをインストールする必要があります。

```python
pip install "msal[broker]>=1.33.0b1,<2"
```

#### プロジェクトを作成

構成したら、 `acquire_token_interactive` を呼び出してトークンを取得できます。

```python
import sys  # For simplicity, we'll read config file from 1st CLI param sys.argv[1]
import json
import logging
import requests
import msal

# Optional logging
# logging.basicConfig(level=logging.DEBUG)

var_authority = "https://login.microsoftonline.com/common"
var_client_id = "your-client-id-here"  # Replace with your app's client ID
var_username = "your-username-here"  # Replace with your username, e.g., "
var_scope = ["User.ReadBasic.All"]
# Removed unused variable to avoid confusion

# Create a preferably long-lived app instance which maintains a token cache (Default cache is in memory only).
app = msal.PublicClientApplication(
    var_client_id, 
    authority=var_authority,
    enable_broker_on_windows=True,
    enable_broker_on_wsl=True
    )

# The pattern to acquire a token looks like this.
result = None

# Firstly, check the cache to see if this end user has signed in before
accounts = app.get_accounts(username=var_username)
if accounts:
    logging.info("Account(s) exists in cache, probably with token too. Let's try.")
    result = app.acquire_token_silent(var_scope, account=accounts[0])

if not result:
    logging.info("No suitable token exists in cache. Let's get a new one from AAD.")
    
    result = app.acquire_token_interactive(var_scope,parent_window_handle=app.CONSOLE_WINDOW_HANDLE)
    
if "access_token" in result:
    print("Access token is: %s" % result['access_token'])

else:
    print(result.get("error"))
    print(result.get("error_description"))
    print(result.get("correlation_id"))  # You may need this when reporting a bug
    if 65001 in result.get("error_codes", []):  # Not mean to be coded programatically, but...
        # AAD requires user consent for U/P flow
        print("Visit this to consent:", app.get_authorization_request_url(config["scope"]))
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/linux-broker-py-wsl"} -->
## Linux 用 Windows サブシステムでの MSAL Pythonの使用 - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/linux-broker-py-wsl
- Service: msal / msal-python
- Article date: 2025-05-08
- Summary: MSAL Pythonと Linux ブローカーの Microsoft シングル サインオンを使用して、WSL アプリでMicrosoft Entra ID認証を統合する方法について説明します。

MSAL は、Linux ディストリビューションとは無関係に配布される Linux コンポーネントである Microsoft シングル サインオンを Linux に呼び出すことが可能ですが、`sudo apt install microsoft-identity-broker`または`sudo dnf install microsoft-identity-broker`を使用してパッケージ マネージャーを使用してインストールされます。

このコンポーネントは認証ブローカーとして機能し、アプリのユーザーは、Linux に知られているアカウント (ブローカーから使用するアプリの Linux セッションにサインインしたアカウントなど) との統合の恩恵を受けることができます。 また、[ポータル サイト](https://learn.microsoft.com/ja-jp/mem/intune-service/user-help/enroll-device-linux)など、Microsoftによって開発されたアプリケーションの依存関係としてバンドルされています。 これらのアプリケーションは、Linux コンピューターが、[Microsoft Intune](https://learn.microsoft.com/ja-jp/mem/intune/fundamentals/what-is-intune)などのエンドポイント管理ソリューションを介して会社のデバイス フリートに登録されるときにインストールされます。

Linux で認証ブローカーを使用すると、ユーザーがアプリケーションからMicrosoft Entra IDで認証する方法を簡略化し、Microsoft Entra ID更新トークンを流出や誤用から保護する将来の機能を利用できます。

MSAL Pythonを使用して WSL アプリで SSO を有効にするには、キーチェーンが設定され、ロック解除されていることを確認する必要があります。MSAL はキーリング デーモンと通信するために`libsecret`を使用するためです。

### WSL 認証フローの例

Microsoft Entra IDで認証する必要がある WSL アプリがある場合、対話型要求の認証フローは次のようになります。

[Image: WSL 内からの認証フロー]

### WSL の最新バージョンへの更新

最新の WSL リリースに更新していることを確認します。 WAM アカウント制御ダイアログは、WSL バージョン 2.4.13 以降でサポートされています。

```powershell
# To check what distros are available:
wsl.exe --list --online

wsl.exe --install Ubuntu-22.04

# To check the WSL version:
wsl --version

# To update WSL:
wsl --update
```

### Linux パッケージの依存関係

Linux プラットフォームに次の依存関係をインストールします。

- `libsecret-tools` は、Linux キーチェーンとのインターフェイスに必要です

## [Ubuntu](#tab/ubuntudep)
debian/Ubuntu ベースの Linux ディストリビューションにインストールするには:

```bash
sudo add-apt-repository -y universe
sudo apt update
sudo apt install libwebkit2gtk-4.1-dev libsecret-1-0  -y

#from Powershell, run
wsl.exe --shutdown
```

## [Red Hat Enterprise Linux](#tab/rheldep)
Red Hat/Fedora ベースの Linux ディストリビューションにインストールするには:

```bash
sudo dnf install libsecret-1-0 webkitgtk4-devel libubsan -y
```

RHEL 8 の場合は、EPEL リポジトリから OpenSSL3 パッケージをインストールする必要もあります。

```bash
sudo dnf install -y "https://dl.fedoraproject.org/pub/epel/epel-release-latest-8.noarch.rpm"
sudo dnf update
sudo dnf install -y openssl3-devel openssl3-libs

#from Powershell, run
wsl.exe --shutdown
```

---

Important

キーチェーンが意図したとおりに機能するようにするには、次のことを確認してください。1. 依存関係をインストールします。2. WSL を再起動します。3. キーチェーンを構成します。 正しい順序で手順を実行しないと、キーチェーンに "パスワード キーチェーン" オプションが表示されなくなります。

### WSL でキーリングを設定する

MSAL は Linux 上で `libsecret` を使用します。 `keyring` デーモンと通信する必要があります。 ユーザーは [、シーホース](https://wiki.gnome.org/Apps/Seahorse/) (暗号化キーとパスワードを管理するための GNOME アプリケーション) を使用して、グラフィカル ユーザー インターフェイス (GUI) を使用して `keyring` コンテンツを管理できます。

Debian ベースのディストリビューションでは、 `sudo apt install seahorse` を実行し、次の手順に従ってパッケージをインストールできます。

1. ターミナルで (sudo ではなく) 通常のユーザーとして `seahorse` を実行する

    [Image: 既定のキーチェーン ダイアログ]
2. 左上隅にある [ **+** を選択し、 **パスワード** キーリングを作成します。

    [Image: キーチェーン ダイアログでパスワード キーリングを選択する]
3. 'login' という名前のキーリングを作成する

    [Image: プロンプトへのログインの入力]
4. 次のダイアログでパスワードを設定します。 [Image: パスワードの選択と確認]
5. Windows ターミナルから`wsl.exe --shutdown`を実行します。
6. 新しい WSL セッションを開始し、サンプルを実行します。 キーリング パスワードの入力を求められます。

### サンプル アプリを実行する

Linux プラットフォームでブローカーを使用するには、次のコード スニペットに示すように、 `BrokerOptions` を `OperatingSystems.Linux` に設定してください。

プロジェクトを構成する方法については、「[MSAL を使用してネイティブ Linux アプリで SSO を有効にする」Python](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/linux-broker-py)を参照してください。

#### **Python依存関係**

ブローカーを使用するには、PyPI のコア MSAL に加えて、ブローカー関連のパッケージをインストールする必要があります。

```python
pip install "msal[broker]>=1.33.0b1,<2"
```

#### サンプル アプリを実行する

構成したら、 `acquire_token_interactive` を呼び出してトークンを取得できます。 次を `wsl_broker.py`として保存します。

```python
import sys  # For simplicity, we'll read config file from 1st CLI param sys.argv[1]
import json
import logging
import requests
import msal

# Optional logging
# logging.basicConfig(level=logging.DEBUG)

var_authority = "https://login.microsoftonline.com/common"
var_client_id = " your-client-id-here"  # Replace with your app's client ID
var_username = "your-username-here"  # Replace with your username, e.g., "
var_scope = ["User.ReadBasic.All"]

# Create a preferably long-lived app instance which maintains a token cache (Default cache is in memory only).
app = msal.PublicClientApplication(
    var_client_id, 
    authority=var_authority,
    enable_broker_on_windows=True,
    enable_broker_on_wsl=True
    )

# The pattern to acquire a token looks like this.
result = None

# Firstly, check the cache to see if this end user has signed in before
accounts = app.get_accounts(username=var_username)
if accounts:
    logging.info("Account(s) exists in cache, probably with token too. Let's try.")
    result = app.acquire_token_silent(var_scope, account=accounts[0])

if not result:
    logging.info("No suitable token exists in cache. Let's get a new one from AAD.")
    
    result = app.acquire_token_interactive(var_scope,parent_window_handle=app.CONSOLE_WINDOW_HANDLE)
    
if "access_token" in result:
    print("Access token is: %s" % result['access_token'])

else:
    print(result.get("error"))
    print(result.get("error_description"))
    print(result.get("correlation_id"))  # You may need this when reporting a bug
    if 65001 in result.get("error_codes", []):  # Not mean to be coded programatically, but...
        # AAD requires user consent for U/P flow
        print("Visit this to consent:", app.get_authorization_request_url(config["scope"]))
```

#### サンプルを実行する

次のコマンドを使用してサンプル アプリを実行します。

```bash
python wsl_broker.py
```

次のようなプロンプトが表示されるはずです。

- ユーザー名/資格情報を入力する
- キーリング パスワードを入力する
- その後、アプリはトークンを取得し、コンソールに出力します
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/logging"} -->
## Logging - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/logging
- Service: msal / msal-python
- Article date: 2024-02-07
- Summary: MSAL Pythonのログ記録は、標準的なPythonログ記録メカニズムを使用するように設計されているため、Pythonログ記録に関する以前のすべての知識が MSAL Pythonに適用されます。

MSAL Pythonのログ記録は、標準的なPythonログ記録メカニズムを使用するように設計されているため、Pythonログ記録に関する以前のすべての知識が MSAL Pythonに適用されます。

- 既定では、Python スクリプトのログ記録はオフになっています。 Python スクリプト全体ですべてのモジュールのデバッグ ログを有効にする場合は、`logging.basicConfig(level=logging.DEBUG)`を使用します。
- MSAL Python ログのほとんどは既にデバッグ レベルであり、既定ではオフになっています。 ただし、Python スクリプト内の他のモジュールをデバッグするためにデバッグ ログを有効にし、そのため MSAL の出力は抑制したい場合は、MSAL Python が使用するロガーを単にオフにするだけです: `logging.getLogger("msal").setLevel(logging.WARN)`。
- MSAL Pythonでは、個人を特定できる情報 (PII) は記録されません。 つまり、MSAL for Python には PII ログを有効にするトグルすらありません。 アプリ開発者は引き続き標準のPythonログを使用して、コンテンツをログに記録できます。 これにより、アプリは機密性の高いデータを安全に処理し、規制要件に従う責任を負います。

Pythonログに関するトピックの詳細については、[Python標準的なログ記録のチュートリアル](https://docs.python.org/3/howto/logging.html#logging-basic-tutorial)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/macos-broker"} -->
## macOS での認証ブローカーでの MSAL Pythonの使用 - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/macos-broker
- Service: msal / msal-python
- Article date: 2024-09-06
- Summary: macOS で認証ブローカーを使用すると、ユーザーがアプリケーションからMicrosoft Entra IDを使用して認証する方法を簡略化できるほか、トークン バインディング、流出や誤用から発行されたトークンを保護するなどの高度な機能を利用できます。

Note

macOS 認証ブローカーのサポートは、 `msal` バージョン 1.31.0 で導入されています。

macOS で認証ブローカーを使用すると、ユーザーがアプリケーションからMicrosoft Entra IDを使用して認証する方法を簡略化したり、Microsoft Entra ID更新トークンを流出や誤用から保護する将来の機能を利用したりできます。

認証ブローカーは macOS にはプレインストール**されません**が、Microsoftによって開発されたアプリケーション ([ポータル サイト](https://learn.microsoft.com/ja-jp/mem/intune/apps/apps-company-portal-macos) など) です。 これらのアプリケーションは、通常、macOS コンピューターが[、Microsoft Intune](https://learn.microsoft.com/ja-jp/mem/intune/fundamentals/what-is-intune)などのエンドポイント管理ソリューションを介して会社のデバイスフリートに登録されている場合にインストールされます。 Microsoft Identity Platform を使用して設定された Apple デバイスの詳細については、[Apple デバイス用の Microsoft Enterprise SSO プラグイン](https://learn.microsoft.com/ja-jp/entra/identity-platform/apple-sso-plugin)を参照してください。

### 使用方法

ブローカーを使用するには、PyPI のコア MSAL に加えて、ブローカー関連のパッケージをインストールする必要があります。

```bash
pip install msal[broker]>=1.31,<2
```

Important

ブローカー関連のパッケージがインストールされておらず、認証ブローカーを使用しようとすると、 `ImportError: You need to install dependency by: pip install "msal[broker]>=1.31,<2"`というエラーが表示されます。

通常、macOS では、[パブリック クライアント](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications) Python アプリケーションはシステム ブラウザーを介して[トークンを取得](https://learn.microsoft.com/ja-jp/entra/msal/python/getting-started/acquiring-tokens)します。 代わりに macOS システムにインストールされている認証ブローカーを使用するには、 `PublicClientApplication` コンストラクターに追加の引数を渡す必要があります。 `enable_broker_on_mac`。

```python
from msal import PublicClientApplication
 
app = PublicClientApplication(
    "CLIENT_ID",
    authority="https://login.microsoftonline.com/common",
    enable_broker_on_mac =True)
```

Important

クロスプラットフォーム アプリケーションを作成する場合は、「`enable_broker_on_windows`」の記事で説明されているように、も使用する必要があります。

コンストラクターの変更に加えて、アプリケーションではブローカー固有のリダイレクト URI をサポートする必要があります。 *署名されていない*アプリケーションの場合、URI は次のようになります。

```text
msauth.com.msauth.unsignedapp://auth 
```

署名されたアプリケーションの場合、リダイレクト URI は次のようになります。

```text
msauth.BUNDLE_ID://auth
```

Entra ポータル内のアプリ構成でリダイレクト URI が正しく設定されていない場合は、次のようなエラーが表示されます。

```text
Error detected... 
tag=508170375
context=AADSTS50011 Description: (pii), Domain: MSAIMSIDOAuthErrorDomain.Error was thrown in location: Broker 
errorCode=-51411 
status=Response_Status.Status_Unexpected 
```

構成したら、 `acquire_token_interactive` を呼び出してトークンを取得できます。

```python
result = app.acquire_token_interactive(["User.ReadBasic.All"],
                    parent_window_handle=app.CONSOLE_WINDOW_HANDLE)
```

Note

macOS では使用されていない場合でも、 `parent_window_handle` パラメーターが必要です。 GUI アプリケーションの場合、ログイン プロンプトの場所はアドホックで決定され、現在は特定のウィンドウにバインドできません。 今後の更新では、このパラメーターを使用して *実際* の親ウィンドウが決定されます。

### トークンのキャッシュ

認証ブローカーは、更新とアクセス トークンのキャッシュを処理します。 カスタム キャッシュを設定する必要はありません。

### サポートされている macOS のバージョンとアーキテクチャ

macOS ブローカーでは、次の構成がサポートされています。

| コンポーネント | サポートされているバージョン |
| --- | --- |
| **Architecture** | ARM64 (Apple Silicon) と x64 (Intel) |
| **macOS バージョン** | macOS 10.15 (Catalina) 以降 |

Tip

最新のセキュリティ機能とブローカー機能との互換性を確保するために、最新の macOS バージョンに更新することをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/managed-identity"} -->
## マネージド ID の使用 - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/managed-identity
- Service: msal / msal-python
- Article date: 2024-06-25
- Summary: Pythonにマネージド ID と Microsoft Authentication Library (MSAL) を使用する方法について説明します。

[マネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) を使用すると、開発者は、Microsoft Azure クラウドで実行されているアプリケーションの資格情報を格納、ローテーション、その他の方法で処理する必要を排除できます。 PythonのMicrosoft Authentication Library (MSAL) では、サポートされているAzure ワークロードでのマネージド ID での認証の使用がサポートされます。

Note

MSAL Python のマネージド ID は、`msal`のバージョン [1.29.0](https://pypi.org/project/msal/) 以降でサポートされています。

MSAL Pythonでは、次のような、Azure インフラストラクチャ内で実行されているアプリケーションで使用する場合、マネージド ID サービスを介したトークンの取得がサポートされます。

- [Azure App Service](https://azure.microsoft.com/products/app-service/) (API バージョン `2019-08-01`)
- [Azure VM](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)
- [Azure Arc](https://learn.microsoft.com/ja-jp/azure/azure-arc/overview)
- [Azure クラウド シェル](https://learn.microsoft.com/ja-jp/azure/cloud-shell/overview)
- [Azure Service Fabric](https://learn.microsoft.com/ja-jp/azure/service-fabric/service-fabric-overview)
- [Azure ML](https://learn.microsoft.com/ja-jp/azure/machine-learning/how-to-identity-based-service-authentication)

完全な一覧については、[マネージド ID を使用して他のサービスにアクセスできる](https://learn.microsoft.com/ja-jp/azure/active-directory/managed-identities-azure-resources/managed-identities-status)サービスAzureを参照してください。

### どの SDK を使用するか - Azure SDK または MSAL?

MSAL ライブラリは、OAuth2 プロトコルと OIDC プロトコルに近い下位レベルの API を提供します。

MSAL PythonとAzure SDKの両方で、マネージド ID を介してトークンを取得できます。 内部的には、Azure SDKは MSAL Pythonを使用し、[`DefaultAzureCredential`](https://learn.microsoft.com/ja-jp/python/api/azure-identity/azure.identity.defaultazurecredential)と[`ManagedIdentityCredential`](https://learn.microsoft.com/ja-jp/python/api/azure-identity/azure.identity.ManagedIdentityCredential)抽象化を介して上位レベルの API を提供します。

アプリケーションでいずれかの SDK が既に使用されている場合は、引き続き同じ SDK を使用します。

- 新しいアプリケーションを作成し、他のAzure リソースを呼び出す予定の場合は、Azure SDKを使用します。この SDK を使用すると、マネージド ID が存在しないプライベート開発者マシンでアプリを実行できるため、開発者エクスペリエンスが向上します。
- Microsoft Graphや独自の Web API などの他のダウンストリーム Web API を呼び出す必要がある場合は、MSAL を使用します。

### マネージド ID の使用方法

開発者が使用できるマネージド ID には、**システム割り当てとユーザー割り当ての** 2 種類があります。 違いの詳細については、 [マネージド ID の種類](https://learn.microsoft.com/ja-jp/azure/active-directory/managed-identities-azure-resources/overview#managed-identity-types) に関する記事を参照してください。 MSAL Pythonでは、両方を使用したトークンの取得がサポートされています。 MSAL Python ログを使用すると、要求と関連メタデータを追跡できます。

MSAL Pythonからマネージド ID を使用する前に、開発者は、Azure CLIまたはAzure portalで使用するリソースに対して有効にする必要があります。

### 例示

システム割り当て ID とユーザー割り当て ID の両方で、開発者はマネージド ID にアクセスするために [ManagedIdentityClient](https://learn.microsoft.com/ja-jp/python/api/msal/msal.managed_identity.managedidentityclient) を使用する必要があります。

#### システム割り当てのマネージド ID

システム割り当てマネージド ID は、 [SystemAssignedManagedIdentity](https://learn.microsoft.com/ja-jp/python/api/msal/msal.managed_identity.systemassignedmanagedidentity) をインスタンス化し、 [ManagedIdentityClient](https://learn.microsoft.com/ja-jp/python/api/msal/msal.managed_identity.managedidentityclient)に渡すことによって使用できます。

Note

`requests.Session()` に設定できる `http_client` 参照を含める必要があります。 これにより、MSAL は IMDS エンドポイントへの接続のプールを維持できます。

[`acquire_token_for_client`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.managed_identity.managedidentityclient#msal-managed-identity-managedidentityclient-acquire-token-for-client)を呼び出すときに、ターゲット リソース スコープを指定できます。

```python
import msal
import requests

managed_identity = msal.SystemAssignedManagedIdentity()

global_app = msal.ManagedIdentityClient(managed_identity, http_client=requests.Session())

result = global_app.acquire_token_for_client(resource='https://vault.azure.net')

if "access_token" in result:
    print("Token obtained!")
```

Important

Python コードが実行されるリソースに対してシステム割り当て ID を有効にする必要があります。それ以外の場合、トークンは返されません。

#### ユーザー割り当て済みマネージド ID

ユーザー割り当てマネージド ID は、 [UserAssignedManagedIdentity](https://learn.microsoft.com/ja-jp/python/api/msal/msal.managed_identity.userassignedmanagedidentity) をインスタンス化し、 [ManagedIdentityClient](https://learn.microsoft.com/ja-jp/python/api/msal/msal.managed_identity.managedidentityclient)に渡すことによって使用できます。 **次のいずれかを指定する**必要があります。

- クライアント ID (`client_id`)
- リソース ID (`resource_id`)
- オブジェクト ID (`object_id`)

Note

`requests.Session()` に設定できる `http_client` 参照を含める必要があります。 これにより、MSAL は IMDS エンドポイントへの接続のプールを維持できます。

[`acquire_token_for_client`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.managed_identity.managedidentityclient#msal-managed-identity-managedidentityclient-acquire-token-for-client)を呼び出すときに、ターゲット リソース スコープを指定できます。

```python
import msal
import requests

managed_identity = msal.UserAssignedManagedIdentity(client_id='YOUR_CLIENT_ID')

global_app = msal.ManagedIdentityClient(managed_identity, http_client=requests.Session())

result = global_app.acquire_token_for_client(resource='https://vault.azure.net')

if "access_token" in result:
    print("Token obtained!")
```

Note

MSAL Pythonの[組み込みのマネージド ID サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-python/blob/1.29.0/sample/managed_identity_sample.py#L38-L42)では、ユーザー割り当てマネージド ID を環境変数から推論する方法を示します。 これは、コード内のクライアント ID の明示的な定義の代わりに使用できる高度な使用パターンです。

Important

Python コードが実行されるリソースのユーザー割り当て ID をアタッチする必要があります。それ以外の場合、トークンは返されません。 ユーザー割り当てマネージド ID に正しくない識別子が使用されている場合、トークンも返されません。

### Caching

既定では、MSAL Pythonではメモリ内キャッシュがサポートされます。

Important

MSAL Pythonでは、マネージド ID のキャッシュ拡張もサポートされているため、トークン キャッシュをディスクに保持できます。 これは、コマンド ライン スクリプトやその他のいくつかの制限付きシナリオを記述する場合に役立ちます。 複数のマシン間でマネージド ID トークン キャッシュを共有することは **お勧めしません** 。これにより、キャッシュのユーザーに対して予期しないアクセス動作が発生する可能性があります。 ノード/マシンに対して取得されたトークン (分散キャッシュにキャッシュされている場合) は、意図されていない別のマシンに使用できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/migrate"} -->
## 既存の更新トークンを MSAL Pythonに移行する - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/migrate
- Service: msal / msal-python
- Article date: 2024-02-07
- Summary: MSAL は低レベルの OAuth2 ライブラリではありません。 MSAL は、リフレッシュ トークン (RT) の概念を隠蔽します。

MSAL は低レベルの OAuth2 ライブラリではありません。 MSAL は、リフレッシュ トークン (RT) の概念を内部で処理し、ユーザーが意識しなくて済むようにします。 そのため、MSAL Pythonを使用してプロジェクトを開始し、[その 3 つの手順の使用パターン](https://github.com/AzureAD/microsoft-authentication-library-for-python/blob/dev/README.md#usage-and-samples) (具体的には手順 2) に従っている場合は、RT を格納する場所、検索方法、更新するタイミングを把握し、注意する必要もありません。 MSAL Pythonはトークン キャッシュに関するすべてのハード作業を自動的に行うだけで、エンド ユーザーには最小限のサインイン プロンプトが表示されます。

ただし、既存のプロジェクトで他の OAuth2 ライブラリ (ADAL Pythonを含むがこれらに限定されない) を使用していて、そのプロジェクトを MSAL Pythonに移行する場合は、既存のエンド ユーザーが再度サインインする必要がないように、それらの RP を MSAL Pythonに移行することもできます。

MSAL Python 0.6.0 以降では、その方法の1つは、MSAL Python を使用して以前の RT を使って新しいアクセス トークンを取得し、新しい RT が返されると、MSAL がそれを通常どおり保存するというものです。 このメソッドは一般的ではないシナリオを対象としているため、公式の API サーフェスでは簡単にアクセスできません。 内部ヘルパー `app.client`を介して呼び出す必要があります。また、その名前付け規則も他の [公式 API](https://learn.microsoft.com/ja-jp/entra/msal/python/getting-started/acquiring-tokens) とは若干異なります。

```python
from msal import PublicClientApplication

def get_preexisting_rt_and_their_scopes_from_elsewhere(...):
    raise NotImplementedError("You will need to implement this by yourself")

app = PublicClientApplication(..., token_cache=...)

for old_rt, old_scope in get_preexisting_rt_and_their_scopes_from_elsewhere(...):
    # Assuming the old scope could be a space-delimited string,
    # in MSAL we expect a list, like ["scope1", "scope2"].
    scopes = old_scope.split()
        # If your old RT came from ADAL Python which uses resource rather than scope,
        # you need to somehow convert your v1 resource into v2 scopes
        # See /azure/active-directory/develop/azure-ad-endpoint-comparison#scopes-not-resources
        # You can probably just append "/.default" to your v1 resource to form a scope
        # See /azure/active-directory/develop/v2-permissions-and-consent#the-default-scope

    result = app.client.obtain_token_by_refresh_token(old_rt, scope=scopes)
    # Providing that the above function call would succeed, the new token(s) would be returned,
    # a new RT would be issued by Microsoft Identity platform and be stored in new msal cache.
```

このメソッドは、更新トークンを使用できるさまざまな統合シナリオにも使用できます。

### ADAL Pythonから MSAL Pythonへの移行

#### 相違点

開発者向け Azure AD (v1.0) エンドポイント (および ADAL Python) について既に理解している場合は、[Microsoft ID プラットフォーム (v2.0) エンドポイントの違いを](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/azure-ad-endpoint-comparison)読んでください。

#### スコープであり、リソースではない

ADAL Pythonはリソースのトークンを取得しますが、MSAL Pythonはスコープのトークンを取得します。 MSAL Pythonの API サーフェスには、リソース パラメーターがなくなりました。 必要なアクセス許可と要求されるリソースを宣言する文字列の一覧としてスコープを指定する必要があります。 既知のスコープは[、Microsoft Graphのスコープです](https://learn.microsoft.com/ja-jp/graph/permissions-reference)。

`/.default` スコープ サフィックスを使用すると、アプリを v1.0 エンドポイント (ADAL) から Microsoft ID プラットフォーム エンドポイント (MSAL) に移行するのに役立ちます。 たとえば、 `https://graph.microsoft.com/.default` のスコープ値は、v1.0 エンドポイント `resource=https://graph.microsoft.com`と機能的に同じです。 リソースが URL フォームに含まれていなくても、フォームのリソース ID が `resource_id = "XXXXXXXX-XXXX-XXXX-XXXXXXXXXXXX"`場合でも、 `scope = [ resource_id + "/.default" ]`を使用できます。

リファレンス:

- [/.default のスコープ](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-permissions-and-consent#the-default-scope)
- [v1.0 トークンを受け入れる Web API のスコープ。](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-v1-app-scopes)

#### API マッピング

| ADAL Pythonの API | MSAL Python の API に大まかにマップされます |
| --- | --- |
| [AuthenticationContext](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext) | [PublicClientApplication または ConfidentialClientApplication](https://msal-python.readthedocs.io/en/latest/#msal.ClientApplication.__init__) |
| N/a | [get_authorization_request_url()](https://msal-python.readthedocs.io/en/latest/#msal.ClientApplication.get_authorization_request_url) |
| [acquire_token_with_authorization_code()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token_with_authorization_code) | [acquire_token_by_authorization_code()](https://msal-python.readthedocs.io/en/latest/#msal.ClientApplication.acquire_token_by_authorization_code) |
| [acquire_token()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token) | [acquire_token_silent()](https://msal-python.readthedocs.io/en/latest/#msal.ClientApplication.acquire_token_silent) |
| [acquire_token_with_refresh_token()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token_with_refresh_token) | N/A ( このセクションの詳細を参照) |
| [acquire_user_code()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_user_code) | [initiate_device_flow()](https://msal-python.readthedocs.io/en/latest/#msal.PublicClientApplication.initiate_device_flow) |
| [acquire_token_with_device_code()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token_with_device_code) と [cancel_request_to_get_token_with_device_code()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.cancel_request_to_get_token_with_device_code) | [acquire_token_by_device_flow()](https://msal-python.readthedocs.io/en/latest/#msal.PublicClientApplication.acquire_token_by_device_flow) |
| [acquire_token_with_username_password()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token_with_username_password) | [acquire_token_by_username_password()](https://msal-python.readthedocs.io/en/latest/#msal.PublicClientApplication.acquire_token_by_username_password) |
| [acquire_token_with_client_credentials()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token_with_client_credentials) と [acquire_token_with_client_certificate()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token_with_client_certificate) | [acquire_token_for_client()](https://msal-python.readthedocs.io/en/latest/#msal.ConfidentialClientApplication.acquire_token_for_client) |
| N/a | [acquire_token_on_behalf_of()](https://msal-python.readthedocs.io/en/latest/#msal.ConfidentialClientApplication.acquire_token_on_behalf_of) |
| [TokenCache()](https://adal-python.readthedocs.io/en/latest/#adal.TokenCache) | [SerializableTokenCache()](https://msal-python.readthedocs.io/en/latest/#msal.SerializableTokenCache) |
| N/a | [MSAL Extensions](https://github.com/marstr/original-microsoft-authentication-extensions-for-python) で利用可能な、永続化対応のキャッシュ |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/migrate-python-adal-msal"} -->
## ADAL から MSAL への移行ガイドをPythonする - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/migrate-python-adal-msal
- Service: msal / msal-python
- Article date: 2024-02-07
- Summary: Azure Active Directory認証ライブラリ (ADAL) Python アプリをPythonのMicrosoft Authentication Library (MSAL) に移行する方法について説明します。

この記事では、Azure Active Directory認証ライブラリ (ADAL) を使用してMicrosoft Authentication Library (MSAL) を使用するアプリを移行するために必要な変更について説明します。

MSAL の詳細については、[Python 用 Microsoft Authentication Libraryの概要を](https://learn.microsoft.com/ja-jp/entra/msal/python/)参照してください。

### 相違点の強調表示

ADAL は、Azure Active Directory (Azure AD) v1.0 エンドポイントで動作します。 Microsoft Authentication Library (MSAL) は、以前は Azure Active Directory v2.0 エンドポイントと呼ばれるMicrosoft ID プラットフォームで動作します。 Microsoft ID プラットフォームは、Azure AD v1.0 とは異なります。

サポート：

- 職場および学校アカウント (Microsoft Entra IDプロビジョニングされたアカウント)
- 個人アカウント (Outlook.com や Hotmail.com など)
- Azure AD B2C オファリングを通じて自分の電子メールまたはソーシャル ID (LinkedIn、Facebook、Google など) を持ち込む顧客
- 標準は次と互換性があります。

    - OAuth v2.0
    - OpenID Connect (OIDC)

MSAL の詳細については、 [MSAL の概要を](https://learn.microsoft.com/ja-jp/entra/msal/python/)参照してください。

#### スコープであり、リソースではない

ADAL Pythonはリソースのトークンを取得しますが、MSAL Pythonはスコープのトークンを取得します。 MSAL Pythonの API サーフェスには、リソース パラメーターがなくなりました。 必要なアクセス許可と要求されるリソースを宣言する文字列の一覧としてスコープを指定する必要があります。 スコープの例については、[Microsoft Graphのスコープ](https://learn.microsoft.com/ja-jp/graph/permissions-reference)を参照してください。

`/.default` スコープ サフィックスをリソースに追加すると、アプリを v1.0 エンドポイント (ADAL) から Microsoft ID プラットフォーム (MSAL) に移行するのに役立ちます。 たとえば、 `https://graph.microsoft.com`のリソース値の場合、同等のスコープ値は `https://graph.microsoft.com/.default`。 リソースが URL 形式ではなく、フォームのリソース ID `XXXXXXXX-XXXX-XXXX-XXXXXXXXXXXX`場合でも、スコープ値を `XXXXXXXX-XXXX-XXXX-XXXXXXXXXXXX/.default`として使用できます。

さまざまな種類のスコープの詳細については、[Microsoft ID プラットフォームのアクセス許可と同意](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/permissions-consent-overview)、および [v1.0 トークンを受け入れる Web API のスコープ](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-v1-app-scopes)に関する記事を参照してください。

#### エラー処理

ADAL for Pythonでは、例外`AdalError`を使用して問題が発生したことを示します。 Pythonの MSAL では、通常、代わりにエラー コードが使用されます。 詳細については、[エラー処理の MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/msal-error-handling-python)参照してください。

#### API の変更

次の表に、ADAL for Python の API と、MSAL for Pythonの代わりに使用する API を示します。

| Python API の ADAL | Python API 向け MSAL |
| --- | --- |
| [AuthenticationContext](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext) | [PublicClientApplication](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication) または [ConfidentialClientApplication](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.confidentialclientapplication) |
| N/a | [acquire_token_interactive](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication#msal-application-publicclientapplication-acquire-token-interactive) |
| N/a | [get_authorization_request_url](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.clientapplication#msal-application-clientapplication-get-authorization-request-url) |
| N/a | [initiate_auth_code_flow](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.clientapplication#msal-application-clientapplication-initiate-auth-code-flow) |
| [acquire_token_with_authorization_code()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token_with_authorization_code) | [acquire_token_by_auth_code_flow](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.clientapplication#msal-application-clientapplication-acquire-token-by-auth-code-flow) |
| [acquire_token()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token) | [acquire_token_silent](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.clientapplication#msal-application-clientapplication-acquire-token-silent) |
| [acquire_token_with_refresh_token()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token_with_refresh_token) | 次の 2 つのヘルパーは、 移行 時にのみ使用することを目的としています。 [acquire_token_by_refresh_token](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.clientapplication#msal-application-clientapplication-acquire-token-by-refresh-token) |
| [acquire_user_code()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_user_code) | [initiate_device_flow](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication#msal-application-publicclientapplication-initiate-device-flow) |
| [acquire_token_with_device_code()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token_with_device_code) と [cancel_request_to_get_token_with_device_code()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.cancel_request_to_get_token_with_device_code) | [acquire_token_by_device_flow](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication#msal-application-publicclientapplication-acquire-token-by-device-flow) |
| [acquire_token_with_username_password()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token_with_username_password) | [acquire_token_by_username_password](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.clientapplication#msal-application-clientapplication-acquire-token-by-username-password) |
| [acquire_token_with_client_credentials()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token_with_client_credentials) と [acquire_token_with_client_certificate()](https://adal-python.readthedocs.io/en/latest/#adal.AuthenticationContext.acquire_token_with_client_certificate) | [acquire_token_for_client](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.confidentialclientapplication#msal-application-confidentialclientapplication-acquire-token-for-client) |
| N/a | [acquire_token_on_behalf_of](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.confidentialclientapplication#msal-application-confidentialclientapplication-acquire-token-on-behalf-of) |
| [TokenCache()](https://adal-python.readthedocs.io/en/latest/#adal.TokenCache) | [SerializableTokenCache](https://learn.microsoft.com/ja-jp/python/api/msal/msal.token_cache.serializabletokencache) |
| N/a | [MSAL Extensions](https://github.com/marstr/original-microsoft-authentication-extensions-for-python) で利用可能な、永続化対応のキャッシュ |

### MSAL Pythonの既存の更新トークンを移行する

MSAL は、更新トークンの概念を抽象化します。 MSAL Pythonでは、既定でメモリ内トークン キャッシュが提供されるため、更新トークンを格納、参照、更新する必要はありません。 通常、更新トークンはユーザーの介入なしに更新できるため、ユーザーに表示されるサインイン プロンプトも少なくなります。 トークン キャッシュの詳細については、[MSAL でのPythonのカスタム トークン キャッシュのシリアル化に関するページを参照してください](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/msal-python-token-cache-serialization)。

次のコードは、別の OAuth2 ライブラリで管理されている更新トークン (ADAL Pythonを含むがこれらに限定されません) を、MSAL でPython用に管理するために移行するのに役立ちます。 これらの更新トークンを移行する理由の 1 つは、Python用にアプリを MSAL に移行するときに、既存のユーザーが再度サインインする必要がないようにするためです。

更新トークンを移行する方法は、前の更新トークンを使用して新しいアクセス トークンを取得するPythonに MSAL を使用することです。 新しい更新トークンが返されると、Pythonの MSAL によってキャッシュに格納されます。 MSAL Python 1.3.0 であるため、この目的のために MSAL 内に API を提供します。 [MSAL Pythonを使用した更新トークンの移行の完全なサンプル](https://github.com/AzureAD/microsoft-authentication-library-for-python/blob/1.3.0/sample/migrate_rt.py#L28-L67)から引用された、次のコード スニペットを参照してください

```python
import msal
def get_preexisting_rt_and_their_scopes_from_elsewhere():
    # Maybe you have an ADAL-powered app like this
    #   https://github.com/AzureAD/azure-activedirectory-library-for-python/blob/1.2.3/sample/device_code_sample.py#L72
    # which uses a resource rather than a scope,
    # you need to convert your v1 resource into v2 scopes
    # See https://learn.microsoft.com/azure/active-directory/develop/migrate-python-adal-msal#scopes-not-resources
    # You may be able to append "/.default" to your v1 resource to form a scope
    # See https://learn.microsoft.com/azure/active-directory/develop/v2-permissions-and-consent#the-default-scope

    # Or maybe you have an app already talking to the Microsoft identity platform,
    # powered by some 3rd-party auth library, and persist its tokens somehow.

    # Either way, you need to extract RTs from there, and return them like this.
    return [
        ("old_rt_1", ["scope1", "scope2"]),
        ("old_rt_2", ["scope3", "scope4"]),
        ]

# We will migrate all the old RTs into a new app powered by MSAL
app = msal.PublicClientApplication(
    "client_id", authority="...",
    # token_cache=...  # Default cache is in memory only.
                       # You can learn how to use SerializableTokenCache from
                       # https://msal-python.readthedocs.io/en/latest/#msal.SerializableTokenCache
    )

# We choose a migration strategy of migrating all RTs in one loop
for old_rt, scopes in get_preexisting_rt_and_their_scopes_from_elsewhere():
    result = app.acquire_token_by_refresh_token(old_rt, scopes)
    if "error" in result:
        print("Discarding unsuccessful RT. Error: ", json.dumps(result, indent=2))

print("Migration completed")
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/msal-error-handling-python"} -->
## Pythonの MSAL でエラーと例外を処理する - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/msal-error-handling-python
- Service: msal / msal-python
- Article date: 2024-02-07
- Summary: PYTHON アプリケーションの MSAL でエラーと例外、条件付きアクセス要求チャレンジ、再試行を処理する方法について説明します。

Pythonの MSAL では、ほとんどのエラーは API 呼び出しからの戻り値として伝達されます。 エラーは、Microsoft ID プラットフォームからの JSON 応答を含むディクショナリとして表されます。

- 成功した応答には、 `"access_token"` キーが含まれています。 応答の形式は、OAuth2 プロトコルによって定義されます。 詳細については、「[5.1 正常な応答](https://tools.ietf.org/html/rfc6749#section-5.1)」を参照してください。
- エラー応答には `"error"` が含まれており、通常は `"error_description"`。 応答の形式は、OAuth2 プロトコルによって定義されます。 詳細については、「[5.2 エラー応答](https://tools.ietf.org/html/rfc6749#section-5.2)」を参照してください。

エラーが返されると、 `"error"` キーにマシンが読み取り可能なコードが含まれます。 `"error"`が`"interaction_required"`などの場合は、認証プロセスを完了するための追加情報をユーザーに提供するように求めることができます。 `"error"`が`"invalid_grant"`されている場合は、ユーザーに資格情報の再入力を求めるメッセージを表示できます。 次のスニペットは、Pythonの MSAL でのエラー処理の例です。

```python

from msal import ConfidentialClientApplication

authority_url = "https://login.microsoftonline.com/your_tenant_id"
client_id = "your_client_id"
client_secret = "your_client_secret"
scopes = ["https://graph.microsoft.com/.default"]

app = ConfidentialClientApplication(client_id, authority=authority_url, client_credential=client_secret)

result = app.acquire_token_silent(scopes=scopes, account=None)

if not result:
    result = app.acquire_token_silent(scopes=scopes)

if "access_token" in result:
    print("Access token: %s" % result["access_token"])
else:
    print("Error: %s" % result.get("error"))

```

エラーが返されると、`"error_description"` キーには人間が判読できるメッセージも含まれ、通常は、コンピューターが読み取り可能なMicrosoft ID プラットフォームエラー コードを含む`"error_code"` キーもあります。 さまざまなMicrosoft ID プラットフォームエラー コードの詳細については、「[認証と承認のエラー コード](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/reference-error-codes)」を参照してください。

Pythonの MSAL では、ほとんどのエラーがエラー値を返すことによって処理されるため、例外はまれです。 `ValueError` 例外は、API パラメーターの形式に誤りがある場合など、ライブラリの使用方法に問題がある場合にのみスローされます。

### 条件付きアクセスと要求の課題

トークンをサイレントで取得すると、アクセスしようとしている API で MFA ポリシーなどの [条件付きアクセス要求チャレンジ](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-conditional-access-dev-guide) が必要な場合、アプリケーションでエラーが発生する可能性があります。

このエラーを処理するパターンは、MSAL を使用して対話形式でトークンを取得することです。 これにより、ユーザーにプロンプトが表示され、必要な条件付きアクセス ポリシーを満たす機会が提供されます。

場合によっては、条件付きアクセスが必要な API を呼び出す際に、API から返されるエラー内でクレーム チャレンジを受け取ることがあります。 たとえば、条件付きアクセス ポリシーでマネージド デバイス (Intune) を使用する場合、エラーは [AADSTS53000 のようになります。このリソースや同様のリソースにアクセスするには、デバイスを管理する必要があります](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/reference-error-codes) 。 この場合、取得トークン呼び出しで要求を渡して、ユーザーが適切なポリシーを満たすように求めることができます。

### エラーと例外の後の再試行

MSAL では、Microsoft Entra サービスへの HTTP 呼び出しが行われ、エラーが発生することがあります。 たとえば、ネットワークがダウンしたり、サーバーが過負荷になったりする可能性があります。

MSAL Python 1.11 以降では、1 回の再試行が自動的に実行されます。 この動作は、[`http_client`カスタマイズの手順に](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.confidentialclientapplication)従ってカスタマイズできます。

#### HTTP 429

サービス トークン サーバー (STS) が多すぎる要求でオーバーロードされると、HTTP エラー 429 が返され、 `Retry-After` 応答フィールドで再試行できるまでの時間に関するヒントが返されます。

アプリは後続のリクエストを抑制し、指定された期間が経過した後にのみ再試行することが想定されていました。

MSAL Python 1.16 以降では、認証要求をオンデマンドで簡単に再試行できます (たとえば、エンド ユーザーがサインイン ボタンをもう一度クリックするたびに)。MSAL Python 1.16 以降では、HTTP キャッシュから同じエラー応答を返し、指定した期間後に呼び出しが試行された場合にのみ実際の HTTP 呼び出しを送信することで、それらの再試行が自動的に調整されます。

既定では、このスロットル メカニズムは、スロットル情報を組み込みのメモリ内 HTTP キャッシュに保存することによって機能します。 独自の `dict`のようなオブジェクトを HTTP キャッシュとして提供できます。このオブジェクトは、そのコンテンツを保持する方法を制御できます。 詳細については[、MSAL Python API のドキュメント](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/msal-logging-python"} -->
## Pythonの MSAL でのエラーと例外のログ記録 - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/msal-logging-python
- Service: msal / msal-python
- Article date: 2024-02-07
- Summary: PYTHONの MSAL でエラーと例外をログに記録する方法について説明します

Microsoft Authentication Library (MSAL) アプリは、問題の診断に役立つログ メッセージを生成します。 アプリでは、数行のコードでログ記録を構成し、詳細レベルと個人データと組織データをログに記録するかどうかをカスタム制御できます。 MSAL ログの実装を作成し、ユーザーが認証の問題がある場合にログを送信する方法を提供することをお勧めします。

MSAL Pythonのログ記録は、標準的なPythonログ記録メカニズムを使用するように設計されているため、Pythonログ記録に関する以前のすべての知識が MSAL Pythonに適用されます。

- 既定では、Python スクリプトのログ記録はオフになっています。 Python スクリプト全体ですべてのモジュールのデバッグ ログを有効にする場合は、`logging.basicConfig(level=logging.DEBUG)`を使用します。
- MSAL Python ログのほとんどは既にデバッグ レベルであり、既定ではオフになっています。 ただし、Python スクリプト内の他のモジュールをデバッグするためにデバッグ ログを有効にし、そのため MSAL の出力は抑制したい場合は、MSAL Python が使用するロガーを単にオフにするだけです: `logging.getLogger("msal").setLevel(logging.WARN)`。
- MSAL Pythonでは、個人を特定できる情報 (PII) は記録されません。 つまり、MSAL for Python には PII ログを有効にするトグルすらありません。 アプリ開発者は引き続き標準のPythonログを使用して、コンテンツをログに記録できます。 これにより、アプリは機密性の高いデータを安全に処理し、規制要件に従う責任を負います。

### ログ記録のレベル

MSAL には、いくつかのレベルのログの詳細が用意されています。

- `LogAlways`: このログ レベルでは、レベル のフィルター処理は行われません。 すべてのレベルのログ メッセージがログに記録されます。
- `Critical`: 回復不能なアプリケーションまたはシステムのクラッシュ、または直ちに注意が必要な致命的な障害を示すログ。
- `Error`: 問題が発生し、エラーが生成されたことを示します。 問題のデバッグと特定に使用されます。
- `Warning`: エラーや失敗は必ずしも発生していませんが、診断と問題の特定を目的としています。
- `Informational`: MSAL は、必ずしもデバッグを目的としていない情報目的のイベントをログに記録します。
- `Verbose` (既定値): MSAL は、ライブラリの動作の詳細をログに記録します。

Note

すべての MSAL ライブラリですべてのログ レベルを使用できるわけではありません。

### 個人データと組織データ

既定では、MSAL ロガーは機密性の高い個人データや組織データをキャプチャしません。 ライブラリには、個人データと組織データのログ記録を有効にするオプションが用意されています (これを行う場合)。

次のセクションでは、アプリケーションの MSAL エラー ログの詳細について説明します。

### Python ログ記録用の MSAL

Python用の MSAL のログ記録では、[Python標準ライブラリのログ モジュールが](https://docs.python.org/3/library/logging.html)利用されます。 MSAL ログは次のように構成できます ( [また、username_password_sample](https://github.com/AzureAD/microsoft-authentication-library-for-python/blob/1.0.0/sample/username_password_sample.py#L31L32)で動作していることがわかります)。

#### すべてのモジュールのデバッグ ログを有効にする

既定では、Python スクリプトのログ記録はオフになっています。 スクリプト内の**すべての**Python モジュールで詳細ログを有効にしたい場合は、レベルを`logging.DEBUG`に設定して `logging.basicConfig` を使用します:

```python
import logging

logging.basicConfig(level=logging.DEBUG)
```

これにより、ログ モジュールに指定されたすべてのログ メッセージが標準出力に出力されます。

#### MSAL ログ レベルを構成する

Python ログ プロバイダーの MSAL のログ レベルを構成するには、ロガー名を`logging.getLogger()``"msal"`メソッドを使用します。

```python
import logging

logging.getLogger("msal").setLevel(logging.WARN)
```

#### Azure アプリ Insights を使用して MSAL ログを構成する

Pythonログはログ ハンドラーに与えられ、既定では`StreamHandler`です。 インストルメンテーション キーを使用して MSAL ログを Application Insights に送信するには、`AzureLogHandler` ライブラリによって提供される`opencensus-ext-azure`を使用します。

インストールするには、pyPI から `opencensus-ext-azure` パッケージを依存関係または pip インストールに追加`opencensus-ext-azure`。

```console
pip install opencensus-ext-azure
```

次に、`"msal"` ログ プロバイダーの既定のハンドラーを、`AzureLogHandler`環境変数にインストルメンテーション キーが設定された`APP_INSIGHTS_KEY`のインスタンスに変更します。

```python
import logging
import os

from opencensus.ext.azure.log_exporter import AzureLogHandler

APP_INSIGHTS_KEY = os.getenv('APP_INSIGHTS_KEY')

logging.getLogger("msal").addHandler(AzureLogHandler(connection_string='InstrumentationKey={0}'.format(APP_INSIGHTS_KEY)))
```

#### Python内の個人データと組織データ

Pythonの MSAL では、個人データや組織データはログに記録されません。 個人または組織のデータ ログ記録を有効または無効にするプロパティはありません。

標準のPythonログ記録を使用して必要なものをログに記録できますが、機密データを安全に処理し、規制要件に従う必要があります。

Pythonのログインの詳細については、Pythonの[ログ記録の方法に関するページを](https://docs.python.org/3/howto/logging.html#logging-basic-tutorial)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/msal-python-adfs-support"} -->
## Azure AD FS のサポート (MSAL Python) - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/msal-python-adfs-support
- Service: msal / msal-python
- Article date: 2024-02-07
- Summary: Python 用 Microsoft Authentication Libraryでの Active Directory フェデレーション サービス (AD FS) (AD FS) のサポートについて説明します

Windows Server の Active Directory フェデレーション サービス (AD FS) (AD FS) を使用すると、Pythonの Microsoft Authentication Library (MSAL) を使用して、OpenID Connect と OAuth 2.0 ベースの認証と承認をアプリに追加できます。 Python ライブラリ用の MSAL を使用すると、アプリは AD FS に対してユーザーを直接認証できます。 シナリオの詳細については、「 [開発者向け AD FS シナリオ」を](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/ad-fs-development)参照してください。

通常、AD FS に対して認証する方法は 2 つあります。

- MSAL Pythonは、それ自体が他の ID プロバイダーとフェデレーションされているMicrosoft Entra IDと通信します。 フェデレーションは AD FS を介して行われます。 MSAL PythonはMicrosoft Entra IDに接続します。これにより、Microsoft Entra IDで管理されているユーザー (マネージド ユーザー) または AD FS (フェデレーション ユーザー) などの別の ID プロバイダーによって管理されているユーザーがサインインされます。 MSAL Pythonは、ユーザーがフェデレーションされていることを認識しません。 それは単にMicrosoft Entra IDと話すだけです。 この場合に使用する [権限](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-client-application-configuration#authority) は、通常の機関 (機関ホスト名 + テナント、共通、または組織) です。
- MSAL Pythonは、AD FS 機関と直接やり取りします。 これは、AD FS 2019 以降でのみサポートされます。

### AD FS とフェデレーションされた Active Directory に接続する

#### フェデレーション ユーザーのトークンを対話形式で取得する

Active Directory フェデレーション サービス (AD FS) (AD FS) に直接接続するか、Active Directory経由で接続するかに関係なく、次のことが適用されます。

`acquire_token_by_authorization_code`または`acquire_token_by_device_flow`を呼び出すと、通常、ユーザー エクスペリエンスは次のようになります。

1. ユーザーが自分のアカウント ID を入力します。
2. Microsoft Entra ID、"組織のページに移動する" というメッセージが簡単に表示され、ユーザーは ID プロバイダーのサインイン ページにリダイレクトされます。 サインイン ページは通常、組織のロゴでカスタマイズされます。

このフェデレーション シナリオでサポートされている AD FS のバージョンは次のとおりです。

- Active Directory フェデレーション サービス (AD FS) FS v2
- Active Directory フェデレーション サービス (AD FS) v3 (Windows Server 2012 R2)
- Active Directory フェデレーション サービス (AD FS) v4 (AD FS 2016)

#### ユーザー名とパスワードを使用してトークンを取得する

Warning

セキュリティ リスクのため、パブリック クライアント アプリケーションではリソース所有者パスワード資格情報 (ROPC) フローが非推奨になりました。 Microsoft では、より安全な認証フローを使用することをお勧めします。 [ROPC から移行](https://aka.ms/msal-ropc-migration)する方法に関する公式ガイダンスに従ってください。

Active Directory フェデレーション サービス (AD FS) (AD FS) に直接接続するか、Active Directory経由で接続するかに関係なく、次のことが適用されます。

`acquire_token_by_username_password`を使用してトークンを取得すると、MSAL Pythonは、ユーザー名に基づいて連絡する ID プロバイダーを取得します。 MSAL Pythonは、ID プロバイダーから [SAML 1.1 トークン](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/reference-saml-tokens)を取得し、JSON Web トークン (JWT) を返すMicrosoft Entraに提供します。 他のフローには存在しないセキュリティ リスクがあるため、ユーザー名とパスワードのフローはお勧めしません。 この許可の使用を避けたい理由の詳細については、[パスワードを過去のものにするためにMicrosoftが取り組んでいる理由を](https://news.microsoft.com/features/whats-solution-growing-problem-passwords-says-microsoft/)参照してください。

### AD FS への直接接続

ディレクトリを AD FS に接続すると、アプリケーションのビルドに使用する機関は次のようになります。 `https://somesite.contoso.com/adfs/`

MSAL Pythonは ADFS 2019 をサポートしますが、ADFS 2016 または ADFS v2 への直接接続はサポートしていません。 オンプレミス システムを ADFS 2019 にアップグレードしたら、MSAL Pythonを使用できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/msal-python-token-cache-serialization"} -->
## カスタム トークン キャッシュのシリアル化 (MSAL Python) - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/msal-python-token-cache-serialization
- Service: msal / msal-python
- Article date: 2024-02-07
- Summary: MSAL for Pythonを使用してトークン キャッシュをシリアル化する方法について説明します

PythonのMicrosoft Authentication Library (MSAL) では、[ConfidentialClientApplication](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.confidentialclientapplication)のインスタンスを作成するときに、アプリ セッションの期間中保持されるメモリ内トークン キャッシュが既定で提供されます。

トークン キャッシュをシリアル化して、アプリのさまざまなセッションからアクセスできるように、"すぐに使える" ようにすることはできません。Pythonの MSAL は、ファイル システムにアクセスできないアプリの種類 (Web アプリなど) で使用できます。 PYTHONに MSAL を使用するアプリで永続的なトークン キャッシュを作成するには、カスタム トークン キャッシュのシリアル化を指定する必要があります。

トークン キャッシュをシリアル化する方法は、パブリック クライアント アプリケーション (デスクトップ) と機密クライアント アプリケーション (Web アプリ、Web API、デーモン アプリ) のどちらを作成しているかによって異なります。

### パブリック クライアント アプリケーションのトークン キャッシュ

パブリック クライアント アプリケーションは、ユーザーのデバイスで実行され、1 人のユーザーのトークンを管理します。 この場合、キャッシュ全体をファイルにシリアル化できます。 アプリまたは別のアプリが同時にキャッシュにアクセスできる場合は、必ずファイル ロックを指定してください。 ロックせずにトークン キャッシュをファイルにシリアル化する方法の簡単な例については、 [SerializableTokenCache](https://learn.microsoft.com/ja-jp/python/api/msal/msal.token_cache.serializabletokencache) クラスのリファレンス ドキュメントの例を参照してください。

### Web アプリのトークン キャッシュ (機密クライアント アプリケーション)

Web アプリまたは Web API の場合は、セッション、Redis キャッシュ、またはデータベースを使用してトークン キャッシュを格納できます。 ユーザーごとに (アカウントごとに) 1 つのトークン キャッシュが存在する必要があるため、アカウントごとにトークン キャッシュをシリアル化してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/username-password-authentication"} -->
## ユーザー名とパスワード認証 - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/username-password-authentication
- Service: msal / msal-python
- Article date: 2024-02-07
- Summary: 設計とポリシーにより、ユーザー名/パスワード認証は職場および学校アカウントでのみ機能しますが、Microsoft アカウント (MSA) では機能しません。

Warning

セキュリティ リスクのため、パブリック クライアント アプリケーションではリソース所有者パスワード資格情報 (ROPC) フローが非推奨になりました。 Microsoft では、より安全な認証フローを使用することをお勧めします。 [ROPC から移行](https://aka.ms/msal-ropc-migration)する方法に関する公式ガイダンスに従ってください。

以下の内容は、MSAL Pythonだけでなく、[すべての MSAL ライブラリ](https://learn.microsoft.com/ja-jp/entra/msal)に適用されます。

### ユーザー名とパスワードのフローは推奨されません

Microsoftでは、ユーザー名とパスワードのフローを使用しないことをお勧めします。 ほとんどのシナリオでは、より安全な代替手段が利用でき、推奨されます。 このフローでは、アプリケーションに非常に高い信頼が必要であり、他のフローに存在しないリスクが伴います。 このフローは、より安全なフローが実行可能ではない場合にのみ使用してください。 この許可の使用を避けたい理由の詳細については、[パスワードを過去のものにするためにMicrosoftが取り組んでいる理由を](https://news.microsoft.com/features/whats-solution-growing-problem-passwords-says-microsoft/)参照してください。

### 制約

- 設計とポリシーにより、ユーザー名/パスワード認証は職場および学校アカウントでのみ機能しますが、Microsoft アカウント (MSA) では機能しません。 [この 2 種類のアカウントの定義については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/azure/active-directory/fundamentals/sign-up-organization)。
- ユーザー名/パスワード認証は、条件付きアクセスと多要素認証と互換性がありません。これは対話型フローではないため、Microsoft ID プラットフォームはエンド ユーザーが対話するための Web ベースのダイアログを表示する機会がありません。 その結果、テナント管理者が多要素認証を必要とするMicrosoft Entra テナントでアプリが実行されている場合 (多くの組織で行われます)、このフローは機能しません。
- ユーザー名パスワード認証は非対話型フローであるため、
    - アプリケーションのユーザーは、アプリケーションの使用に以前に同意している必要があります
    - または、テナント管理者が、アプリケーションを使用するためにテナント内のすべてのユーザーに以前に同意している必要があります。
    - これは、次のことを意味します。
        - 開発者が自分用に Azure portal 上の **[許可]** ボタンをクリックしておきます。
        - または、テナント管理者が、アプリケーションの登録の **API アクセス許可**タブにある **{tenant domain} に対する管理者の同意の付与/取り消**しボタンを押しました ([Web API にアクセスするためのアクセス許可の追加を](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/quickstart-configure-app-access-web-apis#add-permissions-to-access-web-apis)参照)
        - または、ユーザーがアプリケーションに同意する方法を提供している場合 ( [「個々のユーザーの同意を要求する」を](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-permissions-and-consent#requesting-individual-user-consent)参照)
        - または、テナント管理者がアプリケーションに同意する方法を提供している場合 (管理者の [同意](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-permissions-and-consent#requesting-consent-for-an-entire-tenant)を参照)

### 推奨事項

ユーザー名パスワード認証を使用する場合でも、エンド ユーザーのパスワードを保持しないでください。 最初のユーザー名パスワード認証が成功すると、MSAL のトークン キャッシュが開始され、更新トークン (RT) が自動的にキャッシュされます。 今後、アプリは MSAL の [`acquire_token_silent()`](https://msal-python.readthedocs.io/en/latest/#msal.ClientApplication.acquire_token_silent) を呼び出して、ユーザー名とパスワードなしで新しいアクセス トークンを取得できます。

### セットアップ

Microsoft ID プラットフォームでは、パブリック クライアント アプリケーションと Confidential クライアント アプリケーションでのユーザー名パスワード フローがサポートされます。 アプリをパブリック クライアント アプリケーションとして構成する必要がある場合は、次のスクリーンショットのスイッチをオンにして許可します。

[Image: パブリック アプリのセットアップ]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/python/advanced/wam"} -->
## Web アカウント マネージャーでの MSAL Pythonの使用 - Microsoft Authentication Library for Python

- Source: https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/wam
- Service: msal / msal-python
- Article date: 2025-04-24
- Summary: Windows アプリケーションを構築する場合は、認証ブローカー (Web アカウント マネージャー) を使用してユーザーの認証方法を簡略化することを検討してください。

Windows アプリケーションを構築する場合は、*認証ブローカー*を使用してユーザーの認証方法を簡略化することを検討してください。 [Web アカウント マネージャー](https://learn.microsoft.com/ja-jp/windows/uwp/security/web-account-manager) (WAM) は、MSAL Pythonで動作する認証ブローカーです。 WAM は、Windows 10 以降、およびWindows Server 2019以上でのみ使用できます。

認証ブローカーを使用する利点の詳細については、MSAL.NET ドキュメントの[ブローカー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam#what-is-a-broker)とはを参照してください。

### 使用方法

ブローカーを使用するには、PyPI のコア MSAL に加えて、ブローカー関連のパッケージをインストールする必要があります。

```bash
pip install msal[broker]>=1.20,<2
```

ブローカー関連のパッケージがインストールされておらず、認証ブローカーを使用しようとすると、ImportError というエラーが表示されます。 *依存関係をインストールするには、pip install "msal[broker]&gt;=1.20,&lt;2" をインストールする必要*があります。

次に、新しい [`PublicClientApplication`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication) をインスタンス化し、 `enable_broker_on_windows` を `True` に設定します。 これにより、MSAL は新しいブラウザー ウィンドウをポップアップするのではなく、WAM と通信しようとします。 クロスプラットフォーム アプリケーションを作成する場合は、`enable_broker_on_mac`に関する記事で説明されているように、も使用する必要があります。

```python
from msal import PublicClientApplication

app = PublicClientApplication(
    "CLIENT_ID",
    authority="https://login.microsoftonline.com/common",
    enable_broker_on_windows=True)
```

[`acquire_token_interactive`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication#msal-application-publicclientapplication-acquire-token-interactive)を呼び出し、*parent\_window\_handleを使用*して親ウィンドウ ハンドルを指定することで、トークンを取得できるようになりました。

```python
result = app.acquire_token_interactive(["User.ReadBasic.All"],
         parent_window_handle=app.CONSOLE_WINDOW_HANDLE)
```

要求ウィンドウの上にダイアログが正しく表示されるようにするには、WAM によって親ウィンドウ ハンドルが必要です。 MSAL では、WAM がどのウィンドウにバインドする必要があるかに影響を与える可能性がある変数が多数存在し、アプリケーションを構築する開発者は、どのウィンドウを作成する必要があるかを決定するのに最適であるため、これを直接推測しません。

コンソール アプリケーションの場合、MSAL を使用すると、すぐに使用できるソリューションを提供して、ターミナルのウィンドウ ハンドル ( [`CONSOLE_WINDOW_HANDLE`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication#msal-application-publicclientapplication-console-window-handle)) を取得できます。 デスクトップ アプリケーションの場合、[ウィンドウ ハンドルを取得](https://learn.microsoft.com/ja-jp/windows/apps/develop/ui-input/retrieve-hwnd)するために、Windows API を使用する作業が増える必要がある場合があります。 [pywin32](https://pypi.org/project/pywin32/) などのヘルパー パッケージは、API 呼び出しに役立ちます。

アプリケーションを実行する前に、デスクトップ アプリのリダイレクト URL を構成していることを確認します。

Windows ブローカーを使用するには、アプリケーションで、Azure portalで正しいリダイレクト URL を次の形式で構成する必要があります。

```bash
ms-appx-web://microsoft.aad.brokerplugin/YOUR_CLIENT_ID
```

リダイレクト URL が構成されていない場合は、*(pii) のようなbroker\_errorが表示されます。状態: Response\_Status.Status\_ApiContractViolation、エラー コード: 3399614473、タグ: 557973642*。

構成とインスタンス化が正しい場合は、アプリケーションを実行すると、認証ブローカーが開始され、ユーザーが認証するアカウントを選択できるようになります。

[Image: Pythonから呼び出される WAM の例]

ブローカーベースの認証を使用するように切り替えた場合、ユーザーが以前にログインしていて、サインイン状態がまだ有効な場合、 [`acquire_token_interactive`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication#msal-application-publicclientapplication-acquire-token-interactive) を呼び出してもトークンの取得がサイレント試行され、必要な場合にのみプロンプトが表示されることに注目してください。 常にプロンプトを表示する場合は、この省略可能なパラメーター `prompt="select_account"`を使用できます。

### ブローカー エクスペリエンスの違い

[`PublicClientApplication`](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication)のインスタンス化時に指定された権限に応じて、ブローカーのユーザー インターフェイスが異なる場合があります。

#### /消費者

個人のMicrosoft アカウント**でのみ**認証するために使用されます。

[Image: コンシューマー向けの WAM UI]

#### /共通

個人のMicrosoft アカウントおよび職場および学校アカウントでの認証に使用されます。

[Image: 個人用アカウントと仕事用アカウント向けの WAM UI]

#### /organizations

職場および学校アカウント **でのみ** 認証するために使用されます。

[Image: 職場アカウント専用の WAM UI]

*login\_hint*が指定されていても、アカウントがまだ WAM に登録されていない場合、ヒントは自動的に *[電子メール] または [電話*] フィールドに入力されます。

#### /TENANT\_ID

指定したテナント内の職場および学校アカウント **でのみ** 認証するために使用されます。

[Image: テナント固有アカウントの WAM UI]

*login\_hint*が指定されていても、アカウントがまだ WAM に登録されていない場合、ヒントは自動的に *[電子メール] または [電話*] フィールドに入力されます。
<!-- /MSL-PAGE -->
