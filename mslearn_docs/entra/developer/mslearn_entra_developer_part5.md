# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 5)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 29

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-credential-management-api"} -->
## Microsoft Entra 外部 ID資格情報管理 API リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-credential-management-api
- Summary: サインインしているユーザーがパスキーを管理し、Microsoft Entra 外部 ID資格情報管理 API を使用してパスワードを更新できるようにします。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

Microsoft Entra 外部 ID資格情報管理 API を使用すると、低い特権の委任されたアクセス許可を使用して、顧客向けアプリケーションにセルフサービス資格情報管理を追加できます。 サインインしているユーザーは、アプリケーションを通じてパスキーの一覧表示、登録、削除を行い、既存のパスワードを更新できます。 アプリケーションはクライアント エクスペリエンスを所有し、ユーザーの代わりに API を呼び出します。

資格情報管理 API は、[ネイティブ認証](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication)Microsoft Entra補完します。アプリケーションでは、ブラウザーに委任するのではなく、サインイン エクスペリエンスをホストします。 ユーザーがサインインした後、資格情報管理 API を使用します。

アプリで資格情報の管理をサポートするには、 [資格情報管理サンプル アプリ](https://github.com/Azure-Samples/ms-identity-ciam-native-javascript-samples/tree/main/passkey-sample)を使用します。 このサンプルでは、委任されたアクセス許可を使用して API を呼び出します。 サンプルの README に従って、アプリを構成して実行します。

成功したリソース応答では、HAL+JSON (`application/hal+json`) が使用されます。 パスキーのアクティブ化要求やパスワード更新要求を含む本文を含む要求では、JSON (`application/json`) を使用します。 状態が `204 No Content` 応答には本文がなく、エラーでは JSON が使用されます。

### Prerequisites

- Microsoft Entra の外部テナント。 外部テナントをまだ作成していない場合は、[ここで作成してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal)。
- [Microsoft Entra 管理センターに登録されている](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)アプリケーション。 後で使用するために、 **アプリケーション (クライアント) ID** と **ディレクトリ (テナント) ID を** 記録します。

### 資格情報管理 API アクセスの構成

アプリが資格情報管理 API のアクセス トークンを取得する前に、API のサービス プリンシパルをプロビジョニングし、委任されたアクセス許可を追加します。

1. テナントで資格情報管理 API のサービス プリンシパルをプロビジョニングします。 資格情報管理 API は、Microsoft発行されたリソースです。 自動プロビジョニングが使用可能になるまでは、そのサービス プリンシパルを手動で作成する必要があります。 [Graph エクスプローラー](https://developer.microsoft.com/graph/graph-explorer)で、プロビジョニングするテナントの管理者としてサインインし、次のコマンドを実行します。

    ```http
    POST https://graph.microsoft.com/v1.0/servicePrincipals
    Content-Type: application/json
    
    {
      "appId": "6bf38b3c-a70f-49aa-a1d9-10e4cc74dde9"
    }
    ```
2. 資格情報管理 API の委任されたアクセス許可をアプリに追加します。 パスキーの場合、最小特権の選択肢は `Me.UserAuthenticationMethod.Passkey.Read` (読み取り) または `Me.UserAuthenticationMethod.Passkey.ReadWrite` (書き込み) です。 パスワードの場合は、 `Me.UserAuthenticationMethod.Password.Read` (読み取り) または `Me.UserAuthenticationMethod.Password.ReadWrite` (書き込み) を使用します。 承認済みアクセス許可の完全な一覧については、「 認証と承認 」を参照してください。 テナントで必要な場合は、管理者の同意を付与します。

### 認証と承認

資格情報管理 API は、サインインしているユーザーの代わりに機能します。 既定では、エンドポイント URL にはフォーム `https://{tenant-subdomain}.ciamlogin.com/{tenant-id}/api/v1.0/me/...`があります。 `{tenant-subdomain}` は外部テナントのサブドメイン、 `{tenant-id}` は外部テナントの ID、 `me` は要求と共に送信するアクセス トークンを持つユーザーです。 カスタム ドメインの構成については、「 カスタム URL ドメインを使用する」を参照してください。

アプリケーション:

1. ユーザーをサインインします。
2. 資格情報管理 API のアクセス トークンを取得します。
3. すべての呼び出しにそのトークンが含まれます。

サインインしているユーザーがいなければ、 `me` には意味がなく、呼び出しを認証することはできません。 Microsoft Graphまたはその他のMicrosoft Entra REST API を使用したことがある場合、これは同じモデル (委任されたアクセス許可を持つ標準 OAuth 2.0) に従います。

すべての要求の標準 HTTP `Authorization` ヘッダーにアクセス トークンを含めます。

```http
Authorization: Bearer <access_token>
```

#### 委任されたアクセス トークンを取得する

委任されたアクセス トークンを使用して、サインインしているユーザーの代わりに資格情報管理 API を呼び出します。 API は、クライアント資格情報フローを通じて取得されたトークンを含め、アプリ専用トークンを拒否します。 ユーザーがサインインしたら、「 必要なアクセス許可」に記載されているアクセス許可のいずれかを要求します。 要求されたアクセス許可によって、トークンの対象ユーザーが決定されます。対象ユーザーを個別に設定しません。

次の図は、ユーザーのサインインから、結果のトークンを使用した API の呼び出しまで、呼び出しがどのように認証されるかを示しています。

[Image: アプリがユーザーにサインインして資格情報管理 API のアクセス トークンを取得し、そのトークンを使用して API を呼び出し、検証Microsoft Entra 外部 ID示すシーケンス図。]

アプリケーションに適用されるMicrosoft Entraサインイン フローを通じて、委任されたトークンを取得します。

- シングルページ アプリ、モバイル アプリ、デスクトップ アプリ: [Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) を使用します。
- サーバー側 Web アプリ: PKCE で [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) を使用します。

Note

[ネイティブ認証](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1)によって取得されたアクセス トークンは、現在、この API によって Web アプリでのみサポートされています。 モバイル アプリでは、MSAL のブラウザー ベースのサインインを使用して、 認証方法の一覧表示、 パスキーの削除、 パスワードの更新を行うトークンを取得できます。

Microsoft Entra 外部 IDでのネイティブ パスキーの登録は、現在、モバイル プラットフォームではサポートされていません。 システム ブラウザーを使用してパスキーを登録します。

結果のトークンを、すべての資格情報管理 API 呼び出しで `Authorization: Bearer <access_token>` として渡します。

#### 必要なアクセス許可

すべてのアクセス許可は、資格情報管理 API によって公開される委任されたアクセス許可です。 各操作の最小特権アクセス許可を選択します。 高い特権を持つアクセス許可は、アプリが提供する追加のアクセス権が必要な場合にのみ使用します。 アプリの登録に必要なアクセス許可を追加し、ユーザーのサインイン時に要求します。

| Operation | 最小特権アクセス許可 | より高い特権のアクセス許可 |
| --- | --- | --- |
| パスキー メソッドの読み取り | `Me.UserAuthenticationMethod.Passkey.Read` | `Me.UserAuthenticationMethod.Read`、`Me.UserAuthenticationMethod.Passkey.ReadWrite`、`Me.UserAuthenticationMethod.ReadWrite` |
| パスキーを登録または削除する | `Me.UserAuthenticationMethod.Passkey.ReadWrite` | `Me.UserAuthenticationMethod.ReadWrite` |
| パスワードの読み取り方法 | `Me.UserAuthenticationMethod.Password.Read` | `Me.UserAuthenticationMethod.Read`、`Me.UserAuthenticationMethod.Password.ReadWrite`、`Me.UserAuthenticationMethod.ReadWrite` |
| パスワードを更新するか、更新状態をポーリングする | `Me.UserAuthenticationMethod.Password.ReadWrite` | `Me.UserAuthenticationMethod.ReadWrite` |

アプリケーションのみのアクセス (クライアント資格情報フロー) はサポートされていません。

#### カスタム URL ドメインを使用する

外部テナントがカスタム URL ドメインを使用している場合は、そのドメインを使用するように認証、API 要求、およびパスキー登録を構成します。 次の例では、 `login.contoso.com`を使用し、構成済みのカスタム URL ドメインに置き換えます。

続行する前に、「 [外部テナントのアプリのカスタム URL ドメインを有効にする](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-url-domain) 」を完了し、顧客がカスタム ドメインを介してサインインできることを確認します。

1. **認証構成を更新します。**

    サインイン機関でカスタム ドメインを使用します。次に例を示します。

    ```text
    https://login.contoso.com/<tenant-id>
    ```

    Microsoft Authentication Library (MSAL) を使用する JavaScript アプリケーションの場合は、`knownAuthorities`にカスタム ホスト名を追加します。 資格情報管理 API の委任されたアクセス トークンを要求するときは、同じ機関を使用します。 サインインとトークンの取得用にアプリケーションの登録済みリダイレクト URI を構成したままにしておきます。
2. **API ベース URL を更新します。**

    `{tenant-subdomain}.ciamlogin.com`をカスタム ドメインに置き換えます。 テナント ID と API パスを保持します。 例:

    ```http
    GET https://login.contoso.com/<tenant-id>/api/v1.0/me/methods
    Authorization: Bearer <access-token>
    ```

    アプリケーションでプロキシを使用する場合は、カスタム ドメインを使用するようにプロキシのアップストリーム API アドレスを更新します。
3. **カスタム ドメイン API の配信元に対して返されたリンクを解決します。**

    登録、アクティブ化、および削除のために API から返されたリンクに従い続けます。 アプリケーションのホスト名ではなく、返されたパスとクエリ パラメーターを保持して、 `https://login.contoso.com`に対する相対リンクを解決します。
4. **パスキー登録の配信元を構成します。**

    カスタム ドメインまたはサブドメインで HTTPS 経由で登録エクスペリエンスをホストします。 たとえば、 `https://auth.login.contoso.com` でホストされているアプリケーションは、証明書利用者 (RP) ID `login.contoso.com`にパスキーを登録できます。 RP ID には、スキーム、パス、またはポートのないホスト名のみが含まれます。
5. **パスキーを作成する前に、既定の RP ID をオーバーライドします。**

    現在、登録の開始応答は、テナントの既定のホスト名 (`contoso.ciamlogin.com` など) を使用して`publicKey.rp.id`を返します。 カスタム URL ドメインを使用する場合は、 `navigator.credentials.create`を呼び出す前に、カスタム ホスト名でこの値をオーバーライドできます。

    次の例では、 `customDomain` には `login.contoso.com`が含まれており、 `publicKey` には API のデコードされた WebAuthn 作成オプションが含まれています。 残りの作成オプションを保持したまま、 `rp.id` をオーバーライドします。

    ```javascript
    const publicKeyWithCustomDomain = {
        ...publicKey,
        rp: {
            ...publicKey.rp,
            id: customDomain,
        },
    };
    
    const credential = await navigator.credentials.create({
        publicKey: publicKeyWithCustomDomain,
    });
    ```

    返された資格情報とアクティブ化リンクを使用して、既存のアクティブ化フローを完了します。 継続トークンを正確に保持します。

### 継続トークン

パスキーの登録やパスワードの更新などの複数ステップ操作を呼び出すと、資格情報管理 API は応答で継続トークンを返します。 このトークンは、現在のフローを一意に識別し、エンドポイント全体の状態Microsoft Entra維持できるようにします。 そのフロー内の後続の各要求に、最後に返されたトークンを含めます。 これは限られた時間だけ有効であり、同じフロー内の後続の要求にのみ使用できます。 別のユーザー、資格情報の方法、または操作に再利用しないでください。

### サポートされている資格情報の方法

資格情報管理 API では、次の資格情報メソッドがサポートされています。 メソッドごとに使用できる操作は異なります。

| Method | URL セグメント (`{type}`) | Description | Operations |
| --- | --- | --- | --- |
| パスキー | `fido` | WebAuthn 標準に基づくフィッシングに強い資格情報。 | リスト、 プロビジョニング、および 削除。 |
| Password | `password` | サインインしているユーザーの既存のパスワード資格情報メソッド。 | リスト と 更新。 |

ソフトウェア OATH ワンタイム パスコード、電子メール、電話、回復方法などの他の資格情報方法は、この API ではまだサポートされていません。

リストと承認は、資格情報メソッド間で共有されます。 この記事のプロビジョニングと削除のフローは、パスキーに適用されます。 パスワード更新では、個別の 更新フローが使用されます。

### ユーザー資格情報の方法を一覧表示する

このエンドポイントは、サインインしているユーザーの資格情報メソッドと、まだ登録できるメソッドの種類を返します。 ユーザーが資格情報を確認し、パスキーの追加、パスキーの削除、パスワードの変更などの使用可能なアクションを選択できるページをレンダリングするときに、このエンドポイントを呼び出します。

次のシーケンス図は、リスト フローを示しています。

[Image: ユーザーのアクセス トークンを使用してリスト エンドポイントを呼び出し、HAL+ JSON で登録済みおよび登録可能なメソッドを返Microsoft Entra 外部 IDアプリを示すシーケンス図。]

アプリケーションがこのエンドポイントを呼び出すために必要なアクセス トークンの 認証と承認 を参照してください。 このエンドポイントは、必要なアクセス許可に記載されている読み取りまたは書き込み アクセス許可のいずれかを受け入れます。

#### HTTP 要求

```http
GET https://{tenant-subdomain}.ciamlogin.com/{tenant-id}/api/v1.0/me/methods
```

`{tenant-subdomain}`URL には、外部テナントのサブドメイン (*たとえば、contoso.ciamlogin.com* の *contoso*) があります。

サンプルリクエスト:

```http
GET https://contoso.ciamlogin.com/8f1c8e2a-1234-4abc-9876-1f1e1d1c1b1a/api/v1.0/me/methods HTTP/1.1
Host: contoso.ciamlogin.com
Authorization: Bearer <access_token>
```

#### 要求パラメーター

パス パラメーター:

| 名前 | 必須 | Description |
| --- | --- | --- |
| `tenant-id` | Yes | テナント ID (GUID) または検証済みドメインのいずれかの外部テナント識別子。 `common`、`client`、`organizations`、または`consumers`ではなく、テナント固有の値を使用します。 GUID 値は、アクセス トークン内のテナントと一致する必要があります。 |

要求ヘッダー:

| 名前 | 必須 | 価値 |
| --- | --- | --- |
| `Authorization` | Yes | `Bearer <access_token>` |

このエンドポイントは、 `Accept`ヘッダー コンテンツ ネゴシエーションを実行しません。 `Accept`ヘッダー値に関係なく、応答は常に`application/hal+json`されます。

#### 成功応答

応答で返される資格情報メソッドは、アクセス トークン内の委任されたアクセス許可 (スコープ) によって異なる場合があります。 「必要なアクセス許可」を参照してください。

アップロードの成功の例を次に示します:

```http
HTTP/1.1 200 OK
Content-Type: application/hal+json
```

```json
{
  "_embedded": {
    "methods": [
      {
        "aaGuid": "<authenticator-aaguid>",
        "attestationLevel": "notAttested",
        "model": "Windows Hello VBS Hardware Authenticator",
        "passkeyType": "deviceBound",
        "displayName": "<display-name>",
        "id": "<credential-id-1>",
        "type": "fido",
        "createdDateTime": "<timestamp>",
        "_links": {
          "self": {
            "href": "/{tenant-id}/api/v1.0/me/methods/fido/{credential-id-1}",
            "name": "self"
          },
          "delete": {
            "href": "/{tenant-id}/api/v1.0/me/methods/fido/{credential-id-1}",
            "name": "delete"
          }
        }
      },
      {
        "aaGuid": "<authenticator-aaguid>",
        "attestationCertificates": [
          "<certificate-thumbprint>"
        ],
        "attestationLevel": "attested",
        "model": "YubiKey 5 FIPS Series with NFC",
        "passkeyType": "deviceBound",
        "displayName": "<display-name>",
        "id": "<credential-id-2>",
        "type": "fido",
        "createdDateTime": "<timestamp>",
        "_links": {
          "self": {
            "href": "/{tenant-id}/api/v1.0/me/methods/fido/{credential-id-2}",
            "name": "self"
          },
          "delete": {
            "href": "/{tenant-id}/api/v1.0/me/methods/fido/{credential-id-2}",
            "name": "delete"
          }
        }
      },
      {
        "id": "<password-method-id>",
        "type": "password",
        "lastUpdatedDateTime": "<timestamp>",
        "_links": {
          "self": {
            "href": "/{tenant-id}/api/v1.0/me/methods/password/{password-method-id}",
            "name": "self"
          },
          "update": {
            "href": "/{tenant-id}/api/v1.0/me/methods/password/{password-method-id}",
            "name": "update"
          }
        }
      }
    ]
  },
  "_links": {
    "self": {
      "href": "/{tenant-id}/api/v1.0/me/methods",
      "name": "self"
    },
    "enroll": [
      {
        "href": "/{tenant-id}/api/v1.0/me/methods/fido",
        "name": "fido"
      }
    ],
    "methods": [
      {
        "href": "/{tenant-id}/api/v1.0/me/methods/fido/{credential-id-1}",
        "name": "<credential-id-1>"
      },
      {
        "href": "/{tenant-id}/api/v1.0/me/methods/fido/{credential-id-2}",
        "name": "<credential-id-2>"
      },
      {
        "href": "/{tenant-id}/api/v1.0/me/methods/password/{password-method-id}",
        "name": "<password-method-id>"
      }
    ]
  }
}
```

識別子から操作 URL を作成する代わりに、返された HAL リンクに従います。

| 財産 | タイプ | 必須 | Description |
| --- | --- | --- | --- |
| `_embedded.methods` | オブジェクトの配列 | Yes | 登録済みの資格情報メソッド。 ユーザーに登録済みのメソッドがない場合でも、配列が存在します。 |
| `_links.self` | オブジェクト | Yes | credential-method コレクションへのリンク。 |
| `_links.enroll` | オブジェクトの配列 | No | 登録リンク。ユーザーが登録できる資格情報の種類ごとに 1 つ。 |
| `_links.methods` | オブジェクトの配列 | No | ユーザーの登録済みメソッドへのリンク。 |

##### 登録済みの passkey プロパティ

認証子固有のプロパティは、異なる場合と存在しない場合があります。 たとえば、未フォーマットのパスキーでは `attestationCertificates`を省略できますが、構成証明されたデバイス バインド パスキーには証明書の値を含めることができます。

| 財産 | タイプ | 必須 | Description |
| --- | --- | --- | --- |
| `id` | 文字列 | Yes | 登録されたパスキーの永続的な大文字と小文字を区別する base64url 識別子。 |
| `type` | 文字列 | Yes | 資格情報メソッドの種類。 値は `fido` です。 |
| `createdDateTime` | 文字列 | No | パスキーが登録された時刻。 |
| `lastUsedDateTime` | 文字列 | No | パスキーが最後に使用された時刻。 |
| `aaGuid` | 文字列 | No | Authenticator Attestation GUID (AAGUID)。 |
| `attestationCertificates` | 文字列の配列 | No | 認証子が構成証明を提供する場合の構成証明証明書の値。 |
| `attestationLevel` | 文字列 | No | 認証子に対して報告された構成証明レベル。 |
| `model` | 文字列 | No | Authenticator モデル。 |
| `passkeyType` | 文字列 | No | サービスによって報告されるパスキー分類。 |
| `displayName` | 文字列 | No | ユーザー指定のパスキー名。 |
| `_links` | オブジェクト | Yes | `self` 登録されたパスキーのリンクを `delete` します。 |

##### パスワード メソッドのプロパティ

パスワード メソッドには、パスワード値ではなく、資格情報に関する情報が含まれています。 その `update` リンクに従って パスワードを更新します。

| 財産 | タイプ | 必須 | Description |
| --- | --- | --- | --- |
| `id` | 文字列 | Yes | 既存のパスワード資格情報メソッドの識別子。 不透明として扱います。 |
| `type` | 文字列 | Yes | 資格情報メソッドの種類。 値は `password` です。 |
| `lastUpdatedDateTime` | 文字列 | Yes | パスワードが最後に更新された時刻。 |
| `_links.self` | オブジェクト | Yes | 登録済みのパスワード メソッドへのリンク。 |
| `_links.update` | オブジェクト | Yes | パスワードを更新するためのリンク。 更新要求には、その `href` を使用します。 |

このエンドポイントは、 `400`、 `401`、または `403`を返すことができます。 共有エンベロープと呼び出し元のアクションについては、「 エラー応答」を参照してください。

### Provisioning

サインインしているユーザーのパスキーをプロビジョニングすると、2 つの HTTP 呼び出しが行われます。 まず、アプリケーションが登録開始エンドポイントを呼び出します。このエンドポイントは、WebAuthn 作成オプション、継続トークン、および `activate` リンクを返します。 ユーザーの認証子は、作成オプションを使用して新しいパスキーを作成します。 その後、アプリケーションによってアクティブ化エンドポイントが呼び出され、結果が表示され、登録が完了します。 ユーザーがアプリケーションの資格情報管理エクスペリエンスにパスキーを追加することを選択したら、このフローを開始します。

次のシーケンス図は、2 段階のプロビジョニング フローを示しています。

[Image: WebAuthn チャレンジと継続トークンを返す登録の開始、パスキーを作成する認証子、およびパスキーを Microsoft Entra 外部 ID に登録するアクティブ化呼び出しを示すシーケンス図。]

アプリケーションがこれらのエンドポイントを呼び出すために必要なアクセス トークンの 認証と承認 を参照してください。 どちらの呼び出しにも、書き込みアクセス許可、 `Me.UserAuthenticationMethod.Passkey.ReadWrite` 、または `Me.UserAuthenticationMethod.ReadWrite` が必要です ( 「必要なアクセス許可」を参照)。

#### 手順 1: 登録を開始する

##### HTTP 要求

```http
POST https://{tenant-subdomain}.ciamlogin.com/{tenant-id}/api/v1.0/me/methods/{type}
```

`{tenant-subdomain}`URL には、外部テナントのサブドメイン (*たとえば、contoso.ciamlogin.com* の *contoso*) があります。

サンプルリクエスト:

```http
POST https://contoso.ciamlogin.com/8f1c8e2a-1234-4abc-9876-1f1e1d1c1b1a/api/v1.0/me/methods/fido HTTP/1.1
Host: contoso.ciamlogin.com
Authorization: Bearer <access_token>
```

##### 要求パラメーター

パス パラメーター:

| 名前 | 必須 | Description |
| --- | --- | --- |
| `tenant-id` | Yes | テナント ID (GUID) または検証済みドメインのいずれかの外部テナント識別子。 `common`、`client`、`organizations`、または`consumers`ではなく、テナント固有の値を使用します。 GUID 値は、アクセス トークン内のテナントと一致する必要があります。 |
| `type` | Yes | 登録する資格情報メソッドの種類。 現在、 `fido` (パスキー) のみがサポートされています。 |

要求ヘッダー:

| 名前 | 必須 | 価値 |
| --- | --- | --- |
| `Authorization` | Yes | `Bearer <access_token>` |

このエンドポイントは要求本文を受け取りません。 すべての入力は、URL パスと `Authorization` ヘッダーに格納されます。

##### 成功応答

アップロードの成功の例を次に示します:

```http
HTTP/1.1 202 Accepted
Content-Type: application/hal+json
```

```json
{
  "publicKey": {
    "rp": {
      "id": "<relying-party-id>",
      "name": "Microsoft"
    },
    "user": {
      "id": "<user-handle>",
      "name": "<user-name>",
      "displayName": "<user-display-name>"
    },
    "challenge": "<challenge>",
    "pubKeyCredParams": [
      {
        "type": "public-key",
        "alg": -7
      },
      {
        "type": "public-key",
        "alg": -257
      }
    ],
    "timeout": 0,
    "excludeCredentials": [
      {
        "type": "public-key",
        "id": "<excluded-credential-id>",
        "transports": []
      }
    ],
    "authenticatorSelection": {
      "authenticatorAttachment": "cross-platform",
      "requireResidentKey": true,
      "userVerification": "required"
    },
    "attestation": "direct",
    "extensions": {
      "hmacCreateSecret": true,
      "enforceCredentialProtectionPolicy": true,
      "credentialProtectionPolicy": "userVerificationOptional"
    }
  },
  "challengeTimeout": "<timestamp>",
  "id": "<registration-id>",
  "type": "fido",
  "continuationToken": "<continuation-token>",
  "state": "interactionRequired",
  "action": "activate",
  "_links": {
    "self": {
      "href": "/{tenant-id}/api/v1.0/me/methods/fido/{registration-id}",
      "name": "self"
    },
    "activate": {
      "href": "/{tenant-id}/api/v1.0/me/methods/fido/{registration-id}/activate",
      "name": "activate"
    }
  }
}
```

応答には、次のプロパティがあります。

| 財産 | タイプ | 必須 | Description |
| --- | --- | --- | --- |
| `id` | 文字列 | Yes | 進行中の登録の一時的な識別子。 |
| `type` | 文字列 | Yes | 資格情報メソッドの種類。 値は `fido` です。 |
| `publicKey` | オブジェクト | No | クライアントの式の WebAuthn 資格情報の作成オプション。 |
| `challengeTimeout` | 文字列 | No | チャレンジの有効期限が切れる時刻。 |
| `state` | 文字列 | Yes | フローの状態。 値は `interactionRequired` です。 |
| `action` | 文字列 | Yes | 次のアクション。 値は `activate` です。 |
| `continuationToken` | 文字列 | Yes | アクティブ化中に返される必要がある不透明な状態。 |
| `_links` | オブジェクト | Yes | `self` 進行中の登録のリンクを `activate` します。 |

`publicKey` オブジェクトは[、webauthnPublicKeyCredentialCreationOptions](https://learn.microsoft.com/ja-jp/graph/api/resources/webauthnpublickeycredentialcreationoptions) の共通フィールドと一致します。 サービスは、前方互換性のために追加の WebAuthn プロパティを保持することもできます。

| 財産 | タイプ | 必須 | Description |
| --- | --- | --- | --- |
| `rp` | オブジェクト | No | 証明書利用者情報。 |
| `user` | オブジェクト | No | 登録式のユーザー情報。 |
| `challenge` | 文字列 | No | Base64url でエンコードされた WebAuthn チャレンジ。 |
| `pubKeyCredParams` | オブジェクトの配列 | No | サポートされている公開キー資格情報の種類とアルゴリズム。 |
| `timeout` | 整数 | No | 式のタイムアウト (ミリ秒単位)。 |
| `excludeCredentials` | オブジェクトの配列 | No | 認証子が除外する必要がある既存の資格情報。 |
| `authenticatorSelection` | オブジェクト | No | Authenticator の選択要件。 |
| `attestation` | 文字列 | No | 要求された構成証明の伝達の優先順位。 |
| `hints` | 文字列の配列 | No | オプションの認証ヒント。 |
| `extensions` | オブジェクト | No | WebAuthn 拡張機能の入力。 |

テナントがカスタム URL ドメインを使用している場合は、パスキーを作成する前に、登録元を構成し、既定の RP ID をオーバーライドします。 「カスタム URL ドメインを使用する」を参照してください。

`publicKey`をユーザーの認証子に渡して、パスキーを作成します。 `continuationToken`を正確に保持し、アクティブ化要求の`_links.activate.href`に従います。

登録開始エンドポイントは、 `400`、 `401`、 `403`、または `500`を返すことができます。 共有エンベロープと呼び出し元のアクションについては、「 エラー応答」を参照してください。

#### 手順 2: パスキーをアクティブにする

##### HTTP 要求

```http
POST https://{tenant-subdomain}.ciamlogin.com/{tenant-id}/api/v1.0/me/methods/{type}/{id}/activate
```

`{tenant-subdomain}`URL には、外部テナントのサブドメイン (*たとえば、contoso.ciamlogin.com* の *contoso*) があります。

サンプルリクエスト:

```http
POST https://contoso.ciamlogin.com/8f1c8e2a-1234-4abc-9876-1f1e1d1c1b1a/api/v1.0/me/methods/fido/{registration-id}/activate HTTP/1.1
Host: contoso.ciamlogin.com
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "continuationToken": "<continuation-token>",
  "displayName": "My laptop",
  "publicKeyCredential": {
    "id": "<credential-id>",
    "attestationObject": "<attestation-object>",
    "clientDataJSON": "<client-data-json>"
  }
}
```

##### 要求パラメーター

パス パラメーター:

| 名前 | 必須 | Description |
| --- | --- | --- |
| `tenant-id` | Yes | テナント ID (GUID) または検証済みドメインのいずれかの外部テナント識別子。 `common`、`client`、`organizations`、または`consumers`ではなく、テナント固有の値を使用します。 GUID 値は、アクセス トークン内のテナントと一致する必要があります。 |
| `type` | Yes | 登録されている資格情報メソッドの種類。 現在、 `fido` (パスキー) のみがサポートされています。 登録の開始手順で使用した値と一致する必要があります。 |
| `id` | Yes | 登録の開始手順によって返される進行中の登録識別子。 自分で作成するのではなく、登録の開始応答の `_links.activate.href` から取得します。 |

要求ヘッダー:

| 名前 | 必須 | 価値 |
| --- | --- | --- |
| `Authorization` | Yes | `Bearer <access_token>` |
| `Content-Type` | Yes | `application/json` |

##### リクエスト本文

次のフィールドを持つ JSON オブジェクト。

| 名前 | タイプ | 必須 | Description |
| --- | --- | --- | --- |
| `continuationToken` | 文字列 | Yes | 登録開始応答によって返される不透明なトークン。 進行中の登録のサーバー側の状態が保持されるため、Microsoft Entraは中断したところから正確に再開できます。 不透明として扱い、解析や変更は行いません。 継続トークンを参照してください。 |
| `displayName` | 文字列 | No | ユーザーがパスキーを与えるフレンドリ名。たとえば、 *マイ ノート PC* などです。 |
| `publicKeyCredential` | オブジェクト | No | ユーザーの認証子によって生成された WebAuthn 資格情報データ。 |

`publicKeyCredential`値は、WebAuthn [PublicKeyCredential](https://www.w3.org/TR/webauthn-2/#iface-publickeycredential) から派生します。 この API は、資格情報 ID、構成証明応答、拡張機能の結果を次のプロパティにフラット化します。

| 名前 | タイプ | 必須 | Description |
| --- | --- | --- | --- |
| `id` | 文字列 | No | 認証子によって返される Base64url でエンコードされた資格情報識別子。 |
| `attestationObject` | 文字列 | No | 認証子によって返される Base64url でエンコードされた構成証明オブジェクト。 |
| `clientDataJSON` | 文字列 | No | 認証子によって返される Base64url でエンコードされたクライアント データ。 |
| `clientExtensionResults` | 文字列 | No | シリアル化された WebAuthn クライアント拡張機能の結果。 |

##### 成功応答

アップロードの成功の例を次に示します:

```http
HTTP/1.1 201 Created
Content-Type: application/hal+json
```

```json
{
  "aaGuid": "<authenticator-aaguid>",
  "attestationLevel": "notAttested",
  "model": "Windows Hello VBS Hardware Authenticator",
  "passkeyType": "deviceBound",
  "displayName": "<display-name>",
  "id": "<credential-id>",
  "type": "fido",
  "createdDateTime": "<timestamp>",
  "_links": {
    "self": {
      "href": "/{tenant-id}/api/v1.0/me/methods/fido/{credential-id}",
      "name": "self"
    },
    "delete": {
      "href": "/{tenant-id}/api/v1.0/me/methods/fido/{credential-id}",
      "name": "delete"
    }
  }
}
```

アクティブ化応答には、次のプロパティがあります。

| 財産 | タイプ | 必須 | Description |
| --- | --- | --- | --- |
| `id` | 文字列 | Yes | 登録済みのパスキーに対して返される識別子。 |
| `type` | 文字列 | Yes | 資格情報メソッドの種類。 値は `fido` です。 |
| `createdDateTime` | 文字列 | No | 登録が完了した時刻。 |
| `aaGuid` | 文字列 | No | Authenticator Attestation GUID (AAGUID)。 |
| `attestationCertificates` | 文字列の配列 | No | 認証子が構成証明を提供する場合の構成証明証明書の値。 |
| `attestationLevel` | 文字列 | No | 認証子に対して報告された構成証明レベル。 |
| `model` | 文字列 | No | Authenticator モデル。 |
| `passkeyType` | 文字列 | No | サービスによって報告されるパスキー分類。 |
| `_links` | オブジェクト | Yes | `self` 登録されたパスキーのリンクを `delete` します。 |

認証子固有のプロパティは、異なる場合と存在しない場合があります。 アクティブ化エンドポイントは、 `400`、 `401`、または `403`を返すことができます。 共有エンベロープと呼び出し元のアクションについては、「 エラー応答」を参照してください。

### 資格情報メソッドを削除する

サインインしているユーザーの登録済みパスキーの 1 つを完全に削除します。 ユーザーの資格情報メソッドを一覧表示した後、およびユーザーがアプリケーションの資格情報管理フローでパスキーを削除することを選択した場合は、このエンドポイントを使用します。 削除は即時であり、元に戻すことはできません。 置換パスキーは、削除されたパスキーとは関係のない新しい資格情報です。

Warning

ユーザーが現在のセッションへのサインインに使用したパスキーを削除すると、そのセッションは終了します。

次のシーケンス図は、削除フローを示しています。

[Image: ユーザーのアクセス トークンを使用して削除エンドポイントを呼び出し、パスキーを削除して 204 No Content を返Microsoft Entra 外部 IDアプリを示すシーケンス図。]

アプリケーションがこのエンドポイントを呼び出すために必要なアクセス トークンの 認証と承認 を参照してください。 このエンドポイントには、書き込みアクセス許可、 `Me.UserAuthenticationMethod.Passkey.ReadWrite` 、または `Me.UserAuthenticationMethod.ReadWrite` が必要です ( 「必要なアクセス許可」を参照)。

#### HTTP 要求

```http
DELETE https://{tenant-subdomain}.ciamlogin.com/{tenant-id}/api/v1.0/me/methods/{type}/{id}
```

`{tenant-subdomain}`URL には、外部テナントのサブドメイン (*たとえば、contoso.ciamlogin.com* の *contoso*) があります。

サンプルリクエスト:

```http
DELETE https://contoso.ciamlogin.com/8f1c8e2a-1234-4abc-9876-1f1e1d1c1b1a/api/v1.0/me/methods/fido/{id} HTTP/1.1
Host: contoso.ciamlogin.com
Authorization: Bearer <access_token>
```

#### 要求パラメーター

パス パラメーター:

| 名前 | 必須 | Description |
| --- | --- | --- |
| `tenant-id` | Yes | テナント ID (GUID) または検証済みドメインのいずれかの外部テナント識別子。 `common`、`client`、`organizations`、または`consumers`ではなく、テナント固有の値を使用します。 GUID 値は、アクセス トークン内のテナントと一致する必要があります。 |
| `type` | Yes | 削除する資格情報メソッドの種類。 現在、 `fido` (パスキー) のみがサポートされています。 |
| `id` | Yes | 削除する登録済みパスキーの識別子。 ユーザーの登録メソッドの信頼のソースである List ユーザー資格情報メソッドの`id`を使用します (または、`delete` リンクに従ってください)。 |

要求ヘッダー:

| 名前 | 必須 | 価値 |
| --- | --- | --- |
| `Authorization` | Yes | `Bearer <access_token>` |

このエンドポイントは要求本文を受け取りません。 削除するパスキーは、URL によって完全に識別されます。

#### 成功応答

削除が成功すると、空の応答が返されます。

```http
HTTP/1.1 204 No Content
```

このエンドポイントは、 `400`、 `401`、または `403`を返すことができます。 共有エンベロープと呼び出し元のアクションについては、「 エラー応答」を参照してください。

### パスワードを更新する

このフローでは、サインインしているユーザーの既存のパスワードが更新されます。 このフローは、ユーザーが現在のパスワードを知っていて、アプリケーションの資格情報管理エクスペリエンスで変更することを選択した場合に使用します。

このフローは、パスワードを忘れた復旧フローではありません。 ネイティブ認証でのパスワード回復については、 [セルフサービスパスワードリセット](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#self-service-password-reset-sspr)を参照してください。

パスワードの更新では、完了を確認するためにポーリングが必要です。 次のフローチャートは、2 段階の更新フローを示しています。

[Image: ユーザーが現在のパスワードと新しいパスワードを入力し、アプリが更新プログラムを送信し、ポーリング間隔を待機し、継続トークンを使用してポーリングして完了を確認することを示すフローチャート。]

アプリケーションで必要なアクセス トークンの 認証と承認 を参照してください。 更新要求とポーリング要求の両方に、 `Me.UserAuthenticationMethod.Password.ReadWrite` または `Me.UserAuthenticationMethod.ReadWrite` が必要です ( 「必要なアクセス許可」を参照)。

#### 手順 1: パスワードの更新を送信する

まず 、ユーザーの資格情報メソッドを一覧表示 し、パスワード メソッドの `_links.update.href`に従います。

##### HTTP 要求

```http
PUT https://{tenant-subdomain}.ciamlogin.com/{tenant-id}/api/v1.0/me/methods/password/{id}
```

`{tenant-subdomain}`URL 内は外部テナントのサブドメインです。たとえば、*contoso.ciamlogin.com* の *contoso* などです。

サンプルリクエスト:

```http
PUT https://contoso.ciamlogin.com/8f1c8e2a-1234-4abc-9876-1f1e1d1c1b1a/api/v1.0/me/methods/password/{password-method-id} HTTP/1.1
Host: contoso.ciamlogin.com
Authorization: Bearer <access-token>
Content-Type: application/json

{
  "currentPassword": "<current-password>",
  "newPassword": "<new-password>"
}
```

##### 要求パラメーター

パス パラメーター:

| 名前 | 必須 | Description |
| --- | --- | --- |
| `tenant-id` | Yes | テナント ID (GUID) または検証済みドメインのいずれかの外部テナント識別子。 `common`、`client`、`organizations`、または`consumers`ではなく、テナント固有の値を使用します。 GUID 値は、アクセス トークン内のテナントと一致する必要があります。 |
| `id` | Yes | List ユーザー資格情報メソッドによって返されるパスワード メソッドの識別子。 URL を作成するのではなく、 `_links.update.href` に従います。 |

要求ヘッダー:

| 名前 | 必須 | 価値 |
| --- | --- | --- |
| `Authorization` | Yes | `Bearer <access-token>` |
| `Content-Type` | Yes | `application/json` |

##### リクエスト本文

次のフィールドを持つ JSON オブジェクト。

| 名前 | タイプ | 必須 | Description |
| --- | --- | --- | --- |
| `currentPassword` | 文字列 | Yes | ユーザーの現在のパスワード |
| `newPassword` | 文字列 | Yes | ユーザーの新しいパスワード |

Important

ユーザーのパスワード値をログに記録したり保持したりしないでください。 HTTPS 経由で送信します。

##### 成功応答

更新要求が成功すると、継続トークンと、完了をポーリングするためのリンクを含む `202 Accepted` が返されます。

```http
HTTP/1.1 202 Accepted
Content-Type: application/hal+json
```

```json
{
  "id": "<password-method-id>",
  "type": "password",
  "status": "running",
  "pollInterval": "2",
  "continuationToken": "<continuation-token>",
  "state": "interactionRequired",
  "action": "poll",
  "_links": {
    "self": {
      "href": "/{tenant-id}/api/v1.0/me/methods/password/{password-method-id}",
      "name": "self"
    },
    "pollUpdate": {
      "href": "/{tenant-id}/api/v1.0/me/methods/password/{password-method-id}/pollUpdate",
      "name": "pollUpdate"
    }
  }
}
```

応答には、次のプロパティがあります。

| 財産 | タイプ | 必須 | Description |
| --- | --- | --- | --- |
| `id` | 文字列 | Yes | 更新されるパスワード メソッドの識別子。 |
| `type` | 文字列 | Yes | 資格情報メソッドの種類。 値は `password` です。 |
| `status` | 文字列 | Yes | 更新の状態。 `running` は、更新が完了していないことを示します。 |
| `pollInterval` | 文字列 | Yes | 文字列として表される次のポーリング要求の前に待機する秒数。 |
| `continuationToken` | 文字列 | Yes | 次のポーリング要求の不透明な状態。 正確に保持し、最後に返された値を使用します。 |
| `state` | 文字列 | Yes | フローの状態。 値は `interactionRequired` です。 |
| `action` | 文字列 | Yes | 次のアクション。 値は `poll` です。 |
| `_links` | オブジェクト | Yes | `self` パスワード更新フローのリンクを `pollUpdate` します。 |

更新エンドポイントは、 `400`を返すことができます。 共有エンベロープと呼び出し元のアクションについては、「 エラー応答」を参照してください。

#### 手順 2: パスワードの更新状態をポーリングする

応答の `pollInterval`を待ってから、 `_links.pollUpdate.href`に従います。 ポーリング要求は、ユーザーのパスワード値ではなく継続トークンを保持します。

##### HTTP 要求

```http
POST https://{tenant-subdomain}.ciamlogin.com/{tenant-id}/api/v1.0/me/methods/password/{id}/pollUpdate
```

`{tenant-subdomain}`URL 内は外部テナントのサブドメインです。たとえば、*contoso.ciamlogin.com* の *contoso* などです。

サンプルリクエスト:

```http
POST https://contoso.ciamlogin.com/8f1c8e2a-1234-4abc-9876-1f1e1d1c1b1a/api/v1.0/me/methods/password/{password-method-id}/pollUpdate HTTP/1.1
Host: contoso.ciamlogin.com
Authorization: Bearer <access-token>
Content-Type: application/json

{
  "continuationToken": "<continuation-token>"
}
```

##### 要求パラメーター

パス パラメーター:

| 名前 | 必須 | Description |
| --- | --- | --- |
| `tenant-id` | Yes | テナント ID (GUID) または検証済みドメインのいずれかの外部テナント識別子。 `common`、`client`、`organizations`、または`consumers`ではなく、テナント固有の値を使用します。 GUID 値は、アクセス トークン内のテナントと一致する必要があります。 |
| `id` | Yes | 更新応答からのパスワード メソッド識別子。 URL を作成するのではなく、 `_links.pollUpdate.href` に従います。 |

要求ヘッダー:

| 名前 | 必須 | 価値 |
| --- | --- | --- |
| `Authorization` | Yes | `Bearer <access-token>` |
| `Content-Type` | Yes | `application/json` |

##### リクエスト本文

次のフィールドを持つ JSON オブジェクト。

| 名前 | タイプ | 必須 | Description |
| --- | --- | --- | --- |
| `continuationToken` | 文字列 | Yes | 更新プログラムによって返される最新の継続トークン。 継続トークンを参照してください。 |

##### 成功応答

更新が完了した後の正常な応答の例を次に示します。

```http
HTTP/1.1 200 OK
Content-Type: application/hal+json
```

```json
{
  "id": "<password-method-id>",
  "type": "password",
  "status": "succeeded"
}
```

応答には、次のプロパティがあります。

| 財産 | タイプ | 必須 | Description |
| --- | --- | --- | --- |
| `id` | 文字列 | Yes | 更新されたパスワード メソッドの識別子。 |
| `type` | 文字列 | Yes | 資格情報メソッドの種類。 値は `password` です。 |
| `status` | 文字列 | Yes | 更新の状態。 `succeeded`値は、パスワードの更新が完了したことを確認します。 |

保留中の状態、予期しない応答、または失敗した要求の成功を報告しないでください。 ポーリングが失敗した場合は、元のパスワード更新要求を自動的に再送信しないでください。

ポーリング エンドポイントは、 `400`を返すことができます。 共有エンベロープと呼び出し元のアクションについては、「 エラー応答」を参照してください。

### エラー応答

エラー応答では、共有 JSON エンベロープが使用されます。 次の例は、必要なプロパティを示しています。

```json
{
  "error": {
    "code": "invalidRequest",
    "message": "<error-message>",
    "timestamp": "<timestamp>",
    "traceId": "<trace-id>",
    "correlationId": "<correlation-id>"
  }
}
```

エラー応答には、次のプロパティがあります。

| 財産 | タイプ | 必須 | Description |
| --- | --- | --- | --- |
| `error` | オブジェクト | Yes | エラーの詳細。 |
| `error.code` | 文字列 | Yes | 機械可読のエラーコード。 |
| `error.message` | 文字列 | Yes | エラーの人間が判読できる説明。 プログラムによる分岐には、この値を使用しないでください。 |
| `error.timestamp` | 文字列 | Yes | エラーが発生した時刻。 |
| `error.traceId` | 文字列 | Yes | 要求のトレースに使用される識別子。 |
| `error.correlationId` | 文字列 | Yes | コンポーネント間で要求を関連付けるために使用される識別子。 |
| `error.target` | 文字列 | No | エラーに関連付けられている Request 要素。 |
| `error.innerError` | オブジェクト | No | 追加のエラーの詳細。 |
| `error.innerError.code` | 文字列 | No | エラーのマシン読み取り可能な詳細コード (返された場合)。 |
| `clientHints` | 文字列の配列 | No | 応答全体のヒント トークン (省略可能)。 |

これらのエンドポイントでは、次の一般的なエラーが確認されます。

| HTTP 状態 | エラー コード | 確認された原因 |
| --- | --- | --- |
| `400 Bad Request` | `invalidRequest` | ベアラー トークンが見つからないか、形式が正しくないか、無効なトークン署名、期限切れのトークン、アプリ専用トークン、委任されたスコープが不十分 (`AADSTS10040176`)、特定ではないテナント ルート、または無効な登録状態 (形式が正しくない継続トークンなど)。 |
| `401 Unauthorized` | `invalidRequest` | 資格情報管理 API に対してトークンが発行されませんでした。 |
| `403 Forbidden` | `forbidden` | 要求 URL のテナントが、アクセス トークン内のテナントと一致しません。 |
| `500 Internal Server Error` | `serverError` | 登録開始エンドポイントが、アップストリーム コンポーネントから無効な WebAuthn 作成オプション応答を受信しました。 |

共有エラー モデルでは、 `unknown`、 `invalidGrant`、 `expiredToken`、 `tooManyRequests`、 `unsupportedRedirect`も定義されます。 すべてのエンドポイントがすべてのコードを出力するとは想定しないでください。

確認されたエラーを次のように処理します。

| 応答 | 呼び出し元アクション |
| --- | --- |
| `400 invalidRequest` | `error.message`を使用して、無効な入力を診断します。 トークンが見つからない、形式が正しくない、無効、期限切れ、アプリ専用、または受け入れられたスコープがない場合に、新しい委任されたトークンを取得します。 テナント固有のルート値を使用します。 登録状態が無効な場合は、2 ステップの登録フローを再起動します。 |
| `401 invalidRequest` | トークンを取得するときに、受け入れられた資格情報管理 API のアクセス許可を要求してから、要求を再試行します。 |
| `403 forbidden` | 要求 URL の `{tenant-id}` が、アクセス トークンによって表されるテナントと一致することを確認します。 |
| `500 serverError` | 診断の `traceId` と `correlationId` を記録します。 操作が成功したとは想定しないでください。 |

#### パスワード更新エラー

パスワード更新エンドポイントとポーリング エンドポイントについて、次の状態とコードの組み合わせが確認されます。

| HTTP 状態 | エラー コード | 確認された原因 |
| --- | --- | --- |
| `400 Bad Request` | `invalidRequest` | 更新要求本文の形式が正しくありません。 |
| `400 Bad Request` | `invalidRequest` | 現在のパスワードが正しくないため、ポーリング要求は失敗します。 `error.innerError.code` が `invalidUserNameOrPassword` です。 |
| `400 Bad Request` | `invalidRequest` | 新しいパスワードがテナントのパスワード ポリシーを満たしていないため、ポーリング要求は失敗します。 `error.innerError.code` が `passwordTooWeak` です。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-entra-id-wam-api"} -->
## Microsoft Entra ID Windows Account Manager API リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-entra-id-wam-api
- Summary: Microsoft Entra ID Windows Account Manager (WAM) API の包括的なガイド。その使用方法、パラメーター、Windows アプリケーションでの統合について詳しく説明します。

Microsoft Entra ID Windows Account Manager (WAM) の一連の API を使うと、開発者は Windows アプリケーションを統合できます。 以下のパラメーターを Windows プラットフォーム上の MSAL で使うと、Microsoft Entra ID または Microsoft アカウント (MSA) を使ってユーザーがサインインできるようにするアプリケーションの開発が容易になります。

### Microsoft Entra ID WAM API リファレンス

| パラメーター | 値 | メモ |
| --- | --- | --- |
| `authority` | `organizations` または特定のトークン発行者 URL。  たとえば、`https://login.partner.microsoftonline.cn` はこのクラウド環境のトークン発行者 URL です。 | `authority` パラメーターでは、API 用の ID プロバイダーとクラウド環境を指定します。 |
| `resource` | 開発者がトークンを取得する URL (`https://www.sharepoint.com` など) | `resource` パラメーターでは、取得する認証トークンのターゲット URL を指定します。 |
| `redirect_uri` | アプリが正し認可されて認可コードまたはアクセス トークンが付与された後、承認サーバーによってユーザーを送られる場所。 | **注**: このパラメーターは、ユニバーサル Windows プラットフォーム (UWP) アプリケーションではサポートされていません。 呼び出し元には、中程度の整合性レベルのアクセス許可が必要です。 「[リダイレクト URI (応答 URL) に関する制約と制限](https://learn.microsoft.com/ja-jp/entra/identity-platform/reply-url)」をご覧ください |
| `correlationId` | データ ソース間で要求を結合するために使用できる、要求ごとに生成される一意の GUID | **注**: `correlationId` は従来のパラメーターです。 WAM API 自体のプロパティに置き換えられました。 Windows UWP アプリケーションの [WebTokenRequest.CorrelationId Property (Windows.Security.Authentication.Web.Core)](https://learn.microsoft.com/ja-jp/uwp/api/windows.security.authentication.web.core.webtokenrequest.correlationid) に関する記事をご覧ください |
| `validateAuthority` | ブール値 (`TRUE` または `FALSE`)。 | Microsoft Entra ID プラグインは、既定で機関の検証を実行します。 アプリケーションでこの検証を無効にする必要がある場合は、`FALSE` に対して値 `validateAuthority` を送信する必要があります。 これは、オンプレミスのシナリオで役に立ちます。 「[MsalAuthenticationOptions.ValidateAuthority プロパティ](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.authentication.webassembly.msal.msalauthenticationoptions.validateauthority)」をご覧ください |
| `certificateUsage` | `vpn` | このパラメーターは、証明書トークンの種類を要求するために使われます。 使用できる値は `vpn` のみです。 現時点では、これは VPN のシナリオにのみ適用されます。 |
| `certificateUIName` | VPN 証明書の証明書選択 UI に表示される任意の文字列。 | `certificateUIName` パラメーターでは、VPN 証明書を選ぶときに証明書選択ユーザー インターフェイスに表示される文字列を指定します。 |
| `certificateUIDescription` | VPN 証明書の証明書選択 UI に表示される任意の文字列。 | `certificateUIDescription` パラメーターでは、VPN 証明書を選ぶときに説明として証明書選択ユーザー インターフェイスに表示される文字列を指定します。 |
| `UserPictureEnabled` | `True` または `False` のいずれかです。 | アプリケーションがトークン応答の一部としてユーザーの画像を受け取ることを望むかどうかを示します。 |
| `Username` | ユーザー名 | Microsoft Entra ID のユーザー名を表します |
| `Password` | パスワード | Microsoft Entra ID ユーザーのパスワードを表します |
| `SamlAssertion` | SAML トークン | サード パーティの IDP から Microsoft Entra ID に認証成果物として送信される SAML トークン |
| `SamlAssertionType` | `"urn:ietf:params:oauth:grant-type:saml1_1-bearer"` または `"urn:ietf:params:oauth:grant-type:saml2-bearer"` のいずれか | 認証に使われる SAML トークンの種類を指定します。 |
| `LoginHint` | ユーザー名のヒント (UPN) | サインイン プロセスの間のユーザー名のヒントを提供します。 |
| `msafed` | `0` または `1` のいずれかです。 | Microsoft アカウントを持つユーザーが Entra テナント内でフェデレーション ID としてサインインできるようにするかどうかを決定します。 値 `1` はフェデレーションが有効にし、`0` は無効にします。 |
| `discover` | `Home` | `discover` パラメーターは、デバイスが参加しているクラウドではなく、ユーザーのホーム クラウドのコンテキストで、トークン要求が実行されることを示します。 |
| `domain_hint` | 関連するドメイン。 たとえば、`contoso.com` のように指定します。 | Microsoft Entra ID は、ヒントを使ってディレクトリ内のドメインを検索します **注**: 両方がパラメーターとして渡される場合、ドメイン ヒントはフォールバック ドメインよりも優先されます |
| `fallback_domain` | ドメイン (`contoso.com` など) | `fallback_domain` パラメーターは、Microsoft Entra ID がディレクトリ内のドメインの検索に使うヒントです。 これは主に、ユーザーの UPN の一部であるルーティング不可能なユーザー ドメインに使われます。 |
| `client_TokenType` | `DeviceAuth` | `client_TokenType` パラメーターは、デバイス専用トークンの要求にのみ使われます。 呼び出し元には、中程度の整合性レベルのアクセス許可が必要です。 |
| `IsFeatureSupported` | `CrossCloudB2B`,`redirect_uri`,`TokenBinding` | 機能が現在のフローでサポートされているかどうかを調べるために使われます。 |
| `prompt` | `no_select` または `select_account` のいずれか | prompt パラメーターは、プロンプト ウィンドウの動作を制御します。 `no_select` は、プロンプト動作の制御がプロンプト ウィンドウに追加されないことを意味します。 `select_account` は、アカウント ピッカーを表示します。 このパラメーターは、アカウント選択動作を制御するためにログイン サービスに渡されます。 |
| `minimum_token_lifetime` | ミリ秒単位の時間。 | これは、新しいトークンの要求と、キャッシュ トークンの破棄が必要になるまでの時間です |
| `telemetry` | `MATS` | 要求に関するテレメトリを返します |
| `enclave` | `sw` はソフトウェア キーを示します。`hw` はハードウェア キーを示します。`kg` はキーガード キーを示します。 | `enclave` パラメーターでは、使用するキーの種類を指定します。 |
| `token_type` | `pop` は所有証明トークンを示します `shr` は署名済み HTTP 要求トークンを示します | `token_type` パラメーターでは、使用するトークンの種類を指定します。 |
| `req_cnf` |  | `req_cnf` が `token_type` のときは、`pop` パラメーターが使われます。 このフィールドには、所有証明のためにクライアントがアクセス トークンにバインドするキーに関する情報が含まれます。 |
| `refresh_binding` |  | `refresh_binding` パラメーターは、今後リリースされる予定のトークン バインド機能の一部です。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-error-codes"} -->
## Microsoft Entra 認証と承認のエラー コード - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes
- Summary: Microsoft Entra セキュリティ トークン サービス (STS) から返される AADSTS エラー コードについて説明します。

Microsoft Entra セキュリティ トークン サービス (STS) から返される AADSTS エラー コードについての情報をお探しですか? AADSTS エラーの説明、修正、およびいくつかの推奨される回避策を見つけるには、このドキュメントをお読みください。

注

この情報は暫定的なもので、変更されることがあります。 ご質問がありますか。またはお探しの情報が見つかりませんでしたか。 GitHub の問題を作成するか、 [開発者向けのサポートとヘルプ オプション](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-support-help-options) を参照して、ヘルプとサポートを受けるその他の方法について学習します。

このドキュメントは、開発者と管理者向けのガイダンスとして提供されています。クライアント自体では決して使用しないでください。 エラー コードは予告なく変更される可能性があります。これは、より詳しいエラー メッセージを提供してアプリケーションを構築中の開発者に役立てていただくためです。 テキストやエラー コード番号に依存するアプリケーションは、時間の経過に伴い正常に機能しなくなります。

### 現在のエラー コード情報の参照

エラー コードとメッセージは変更される可能性があります。 最新の情報については、https://login.microsoftonline.com/error ページを参照して、AADSTS のエラーの説明、修正、およびいくつかの推奨される回避策を確認してください。

たとえば、"AADSTS50058" というエラー コードを受け取った場合は、https://login.microsoftonline.com/error で "50058" を検索します。 次のように URL にエラー コード番号を追加して、特定のエラーに直接リンクすることもできます。https://login.microsoftonline.com/error?code=50058

### アプリケーションでのエラー コードの処理

[OAuth2.0 仕様](https://tools.ietf.org/html/rfc6749#section-5.2)では、エラー応答の`error`部分を使用して認証中にエラーを処理する方法に関するガイダンスが提供されます。

サンプルのエラー応答を次に示します。

```json
{
  "error": "invalid_scope",
  "error_description": "AADSTS70011: The provided value for the input parameter 'scope' isn't valid. The scope https://example.contoso.com/activity.read isn't valid.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: 2016-01-09 02:02:12Z",
  "error_codes": [
    70011
  ],
  "timestamp": "2016-01-09 02:02:12Z",
  "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
  "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd", 
  "error_uri":"https://login.microsoftonline.com/error?code=70011"
}
```

| パラメーター | 説明 |
| --- | --- |
| `error` | 発生したエラーの種類を分類するために使用でき、またエラーに対処するために使用する必要のあるエラー コード文字列。 |
| `error_description` | 認証エラーの根本的な原因を開発者が特定しやすいように記述した具体的なエラー メッセージ。 このフィールドをコードでエラーに対処するために使用しないでください。 |
| `error_codes` | 診断に役立つ STS 固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻を返します。 |
| `trace_id` | 診断に役立つ、要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |
| `error_uri` | エラーに関する追加情報が含まれているエラー参照ページへのリンク。 これは、開発者による使用のみを目的にしています。ユーザーには提供しないでください。 エラー参照システムに、エラーに関する追加情報がある場合にのみ存在します。すべてのエラーで追加情報が提供されるわけではありません。 |

`error` フィールドには、いくつかの有効な値があります。特定のエラー（たとえば、`authorization_pending` における ）とそれらへの対処方法について詳しくは、プロトコル ドキュメントへのリンクおよび OAuth 2.0 仕様を参照してください。 いくつかの一般的なものを次に示します。

| エラー コード | 説明 | クライアント側の処理 |
| --- | --- | --- |
| `invalid_request` | 必要なパラメーターが不足しているなどのプロトコル エラーです。 | 要求を修正し再送信します。 |
| `invalid_grant` | 一部の認証情報 (承認コード、更新トークン、アクセス トークン、PKCE チャレンジ) が無効か、解析不能か、見つからないか、またはそれ以外の状態で確認できません。 | 新しい承認コードを取得するには、`/authorize` エンドポイントへの新しい要求を試してください。 そのアプリのプロトコルの使用を確認および検証することを検討してください。 |
| `unauthorized_client` | 認証されたクライアントは、この承認付与の種類を使用する権限がありません。 | これは通常、クライアント アプリケーションが Microsoft Entra ID に登録されていない、またはユーザーの Microsoft Entra テナントに追加されていないときに発生します。 アプリケーションでは、アプリケーションのインストールと Microsoft Entra ID への追加を求める指示をユーザーに表示できます。 |
| `invalid_client` | クライアント認証に失敗しました。 | クライアント資格情報が有効ではありません。 修正するには、アプリケーション管理者が資格情報を更新します。 |
| `unsupported_grant_type` | 認可付与タイプが承認サーバーでサポートされていません。 | 要求の付与の種類を変更します。 この種のエラーは、開発時にのみ発生し、初期テスト中に検出する必要があります。 |
| `invalid_resource` | ターゲット リソースは、存在しない、Microsoft Entra ID で見つけられない、または正しく構成されていないために無効です。 | これは、リソース (存在する場合) がテナントで構成されていないことを示します。 アプリケーションでは、アプリケーションのインストールと Microsoft Entra ID への追加を求める指示をユーザーに表示できます。 開発中の場合、これは通常、誤って設定されたテスト テナント、または要求されているスコープの名前の入力ミスを示します。 |
| `interaction_required` | 要求にユーザーの介入が必要です。 たとえば、別の認証手順が必要です。 | ユーザーが必要なチャレンジをすべて完了できるように、この要求を対話的に、同じリソースで再試行してください。 |
| `temporarily_unavailable` | サーバーが一時的にビジー状態であるため、要求を処理できません。 | 要求をやり直してください。 クライアント アプリケーションは、一時的な状況が原因で応答が遅れることをユーザーに説明する場合があります。 |

### AADSTS エラー コード

| エラー | 説明 |
| --- | --- |
| AADSTS16000 | InteractionRequired - ID プロバイダー '{idp}' のユーザー アカウント '{EmailHidden}' がテナント '{tenant}' に存在せず、そのテナント内のアプリケーション '{appid}'({appName}) にアクセスできません。 このアカウントは、まずテナントに外部ユーザーとして追加する必要があります。 サインアウト後、別の Microsoft Entra ユーザー アカウントで再度サインインしてください。 これは、ディレクトリが関連付けられていない個人用 Microsoft アカウントを使って Microsoft Entra 管理センターにサインインしようとすると発生する、非常に一般的なエラーです。 |
| AADSTS16001 | UserAccountSelectionInvalid - セッション選択ロジックが拒否したタイルをユーザーが選択すると、このエラーが表示されます。 このエラーがトリガーされた場合、ユーザーはタイル/セッションの最新の一覧から選択するか、別のアカウントを選択することで、回復することができます。 このエラーは、コードの欠陥や競合状態が原因で発生することがあります。 |
| AADSTS16002 | AppSessionSelectionInvalid - アプリで指定されている SID 要件が満たされていません。 |
| AADSTS160021 | AppSessionSelectionInvalidSessionNotExist - アプリケーションが、存在しないユーザーセッションを要求しました。 この問題は、新しい Azure アカウントを作成することで解決できます。 |
| AADSTS16003 | SsoUserAccountNotFoundInResourceTenant - ユーザーがテナントに明示的に追加されていないことを示します。 |
| AADSTS17003 | CredentialKeyProvisioningFailed - Microsoft Entra ID はユーザー キーをプロビジョニングできません。 |
| AADSTS20001 | WsFedSignInResponseError - フェデレーション ID プロバイダーに問題があります。 この問題を解決するには、IDP に問い合わせてください。 |
| AADSTS20012 | WsFedMessageInvalid - フェデレーション ID プロバイダーに問題があります。 この問題を解決するには、IDP に問い合わせてください。 |
| AADSTS20033 | FedMetadataInvalidTenantName - フェデレーション ID プロバイダーに問題があります。 この問題を解決するには、IDP に問い合わせてください。 |
| AADSTS230109 | CachedCredentialNonGWAuthNRequestsNotSupported - バックアップ認証サービスは、Microsoft Entra Gateway からの AuthN 要求のみを受け付けます。 このエラーは、トラフィックがリバース プロキシを経由せずに、バックアップ認証サービスを直接ターゲットとする場合に返されます。 |
| AADSTS28002 | 入力パラメーター スコープ '{scope}' に指定された値が、アクセス トークンを要求するときに有効ではありません。 有効なスコープを指定してください。 |
| AADSTS28003 | 指定された認証コードを使用してアクセス トークンを要求する場合、入力パラメーター スコープに指定された値を空にすることはできません。 有効なスコープを指定してください。 |
| AADSTS399284 | InboundIdTokenIssuerInvalid - フェデレーションで受信した受信 ID トークンに無効な発行者があります。 空であるか、領域識別子と一致しません。 |
| AADSTS40008 | OAuth2IdPUnretryableServerError - フェデレーション ID プロバイダーに問題があります。 この問題を解決するには、IDP に問い合わせてください。 |
| AADSTS40009 | OAuth2IdPRefreshTokenRedemptionUserError - フェデレーション ID プロバイダーに問題があります。 この問題を解決するには、IDP に問い合わせてください。 |
| AADSTS40010 | OAuth2IdPRetryableServerError - フェデレーション ID プロバイダーに問題があります。 この問題を解決するには、IDP に問い合わせてください。 |
| AADSTS40015 | OAuth2IdPAuthCodeRedemptionUserError - フェデレーション ID プロバイダーに問題があります。 この問題を解決するには、IDP に問い合わせてください。 |
| AADSTS50000 | TokenIssuanceError - サインイン サービスに問題があります。 この問題を解決するには[、サポート チケットを開きます](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-get-support)。 |
| AADSTS50001 | InvalidResource - リソースが無効になっているか、存在しません。 アプリのコードをチェックして、アクセスしようとしているリソースの正確なリソース URL を指定していることを確認します。 |
| AADSTS50002 | NotAllowedTenant - テナントでプロキシ アクセスが制限されているため、サインインが失敗しました。 自分が所有するテナント ポリシーの場合は、制限されたテナント設定を変更して、この問題を解決できます。 |
| AADSTS500011 | InvalidResourceServicePrincipalNotFound - {name} という名前のリソース プリンシパルが、{tenant} という名前のテナントで見つかりませんでした。 これは、アプリケーションがテナントの管理者によってインストールされていない場合や、テナント内のいずれのユーザーによっても同意されていない場合に発生することがあります。 間違ったテナントに認証要求を送信した可能性があります。 アプリのインストールが予想される場合、アプリを追加するために管理者アクセス許可が必要な場合があります。 リソースとアプリケーションの開発者に確認し、テナントに対する正しい設定を理解してください。 |
| AADSTS500014 | InvalidResourceServicePrincipalDisabled - リソース '{identifier}' のサービス プリンシパルが無効になっています。 これは、テナント内のサブスクリプションが期限切れになったか、このテナントの管理者がアプリケーションのサービス プリンシパルを無効にして、それに対してトークンが発行されないようにしたことを示します。 詳細については、「アプリケーションの [ユーザー サインインを無効にする」を](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/disable-user-sign-in-portal)参照してください。 |
| AADSTS500021 | '{tenant}' テナントへのアクセスが拒否されました。 AADSTS500021 は、テナント制限機能が構成されており、ユーザーが、ヘッダー `Restrict-Access-To-Tenant` で指定されている許可されたテナントの一覧にないテナントにアクセスしようとしていることを示します。 詳細については、「 [テナント制限を使用して SaaS クラウド アプリケーションへのアクセスを管理する」を](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/tenant-restrictions)参照してください。 |
| AADSTS500022 | '{tenant}' テナントへのアクセスが拒否されました。 AADSTS500022 は、テナント制限機能が構成されており、ユーザーが、ヘッダー `Restrict-Access-To-Tenant` で指定されている許可されたテナントの一覧にないテナントにアクセスしようとしていることを示します。 詳細については、「 [テナント制限を使用して SaaS クラウド アプリケーションへのアクセスを管理する」を](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/tenant-restrictions)参照してください。 |
| AADSTS50003 | MissingSigningKey - 署名キーまたは証明書がないために、サインインが失敗しました。 アプリで署名キーが構成されていない可能性があります。 詳細については、エラー [AADSTS50003](https://learn.microsoft.com/ja-jp/troubleshoot/azure/active-directory/error-code-aadsts50003-cert-or-key-not-configured)のトラブルシューティングの記事を参照してください。 問題が引き続き発生する場合は、アプリの所有者またはアプリ管理者に問い合わせてください。 |
| AADSTS50005 | DevicePolicyError - ユーザーが、条件付きアクセス ポリシーで現在サポートされていないプラットフォームからデバイスにサインインしようとしました。 |
| AADSTS50006 | InvalidSignature - 無効な署名のため、署名の検証が失敗しました。 |
| AADSTS50007 | PartnerEncryptionCertificateMissing - このアプリのパートナー暗号化証明書が見つかりませんでした。 これを修正するには、Microsoft の[サポート チケットを開きます](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-get-support)。 |
| AADSTS50008 | InvalidSamlToken - トークンに SAML アサーションがないか、正しく構成されていません。 フェデレーション プロバイダーに問い合わせてください。 |
| AADSTS5000224 | NotAllowedTenantBlockedTenantFraud - 申し訳ございませんが、このリソースはご利用いただけません。 間違ってこのメッセージが表示される場合は、Microsoft サポートにお問い合わせください。 |
| AADSTS5000819 | InvalidSamlTokenEmailMissingOrInvalid - SAML アサーションが無効です。 メール アドレス要求が見つからないか、外部領域のドメインと一致しません。 |
| AADSTS50010 | AudienceUriValidationFailed - トークン オーディエンスが構成されていないため、アプリのオーディエンス URI の検証が失敗しました。 |
| AADSTS50011 | InvalidReplyTo - 返信アドレスがないか、正しく構成されていません。または、アプリに対して構成されている返信アドレスと一致しません。 解決方法として、この不足している返信先アドレスを Microsoft Entra アプリケーションに追加するか、Microsoft Entra ID でアプリケーションを管理する権限を持つユーザーにこの作業を依頼してください。 詳細については、エラー [AADSTS50011](https://learn.microsoft.com/ja-jp/troubleshoot/azure/active-directory/error-code-aadsts50011-reply-url-mismatch)のトラブルシューティングの記事を参照してください。 |
| AADSTS50012 | AuthenticationFailed - 次のいずれかの理由で認証に失敗しました。<br>- 署名証明書のサブジェクト名が承認されていない<br>- 承認されたサブジェクト名に一致する信頼された証明機関ポリシーが見つからなかった<br>- 証明書チェーンが無効<br>- 署名証明書が無効<br>- テナントにポリシーが設定されていません<br>- 署名証明書の拇印が承認されていない<br>- クライアント アサーションに無効な署名が含まれている |
| AADSTS50013 | InvalidAssertion - さまざまな理由によりアサーションが無効です。たとえば、トークンの発行者が有効期間内の API バージョンと一致しない、期限が切れている、形式が正しくない、アサーションの更新トークンがプライマリ更新トークンではない、などです。 アプリ開発者に問い合わせてください。 |
| AADSTS500133 | このアサーションは、有効な時間範囲外です。 アクセス トークンの有効期限が切れていないことを確認してからユーザー アサーションに使用します。それ以外の場合、新しいトークンを要求してください。 現在の時刻: {curTime}、アサーションの有効期限 {expTime}。 さまざまな理由により、アサーションは無効です。<br>- トークンの発行元が、その有効期間内の API バージョンと一致していません<br>- 期限切れ<br>- 不正な形式<br>- アサーション内の更新トークンは、プライマリ更新トークンではありません |
| AADSTS50014 | GuestUserInPendingState - ユーザー アカウントがディレクトリに存在しません。 アプリケーションがサインインするテナントを間違えて選んだ可能性が高く、現在ログインしているユーザーがテナントに存在しないため、サインインできませんでした。 このユーザーがサインインできるようにする場合は、ゲストとして追加します。 詳細については、「 [B2B ユーザーの追加](https://learn.microsoft.com/ja-jp/azure/active-directory/b2b/add-users-administrator)」を参照してください。 |
| AADSTS50015 | ViralUserLegalAgeConsentRequiredState - ユーザーには法的年齢グループの同意が必要です。 |
| AADSTS50017 | CertificateValidationFailed - 次の理由から、証明書の検証が失敗しました。<br>- 信頼できる証明書に発行側の証明書が見つかりません<br>- 予期される CrlSegment が見つかりきません<br>- 信頼できる証明書に発行側の証明書が見つかりません<br>- 構成されている Delta CRL 配布点に、対応する CRL 配布点がありません<br>- タイムアウトの問題のため、有効な CRL セグメントを取得できません<br>- CRL をダウンロードできません<br><br>テナント管理者に問い合わせてください。 |
| AADSTS500141 | ユーザーの償還は完了しましたが、その要求はターゲット アプリケーションによって開始されたものではありません。 |
| AADSTS5001256 | 無効なid\_tokenのため、外部プロバイダーによる認証を完了できませんでした。 エラーの詳細: {details} |
| AADSTS50020 | UserUnauthorized - ユーザーがこのエンドポイントの呼び出しを承認されていません。 ID プロバイダー '{idp}' のユーザー アカウント '{email}' がテナント '{tenant}' に存在せず、そのテナントのアプリケーション '{appid}' ({appName}) にアクセスできません。 このアカウントは、まずテナントに外部ユーザーとして追加する必要があります。 サインアウト後、別の Microsoft Entra ユーザー アカウントで再度サインインしてください。 このユーザーがテナントのメンバーである必要がある場合は、 [B2B システム](https://learn.microsoft.com/ja-jp/entra/external-id/add-users-administrator)経由で招待する必要があります。 詳細については、AADSTS50020を参照 [してください](https://learn.microsoft.com/ja-jp/troubleshoot/azure/active-directory/error-code-aadsts50020-user-account-identity-provider-does-not-exist)。 |
| AADSTS500207 | アカウントの種類は、アクセスしようとしているリソースには使用できません。 |
| AADSTS500208 | ドメインがアカウントの種類に対して有効なログイン ドメインではありません。この状況は、ユーザーのアカウントが特定のテナントの想定されるアカウントの種類と一致しない場合に発生します。 たとえば、テナントが職場または学校アカウントのみを許可するように構成されていて、ユーザーが個人用 Microsoft アカウントでサインインしようとすると、このエラーが表示されます。 |
| AADSTS500212 | NotAllowedByOutboundPolicyTenant - ユーザーの管理者が、リソース テナントへのアクセスを許可しない送信アクセス ポリシーを設定しました。 |
| AADSTS500213 | NotAllowedByInboundPolicyTenant - リソース テナントのテナント間アクセス ポリシーが、このユーザーがこのテナントにアクセスすることを許可していません。 |
| AADSTS50027 | InvalidJwtToken - 次の理由により JWT トークンが無効です。<br>- nonce 要求、サブ要求が含まれていない<br>- サブジェクト識別子の不一致<br>- idToken クレーム内の重複するクレーム<br>- 想定外の発行者<br>- 予期しない対象ユーザー<br>- 有効な時間範囲内でない<br>- トークンの形式が正しくない<br>- 発行元からの外部 ID トークンが、署名の検証に失敗しました。 |
| AADSTS50029 | 無効な URI - ドメイン名に無効な文字が含まれています。 テナント管理者に問い合わせてください。 |
| AADSTS50032 | WeakRsaKey - 脆弱な RSA キーを使用しようとする誤ったユーザー試行を示します。 |
| AADSTS50033 | RetryableError - データベース操作に関連しない一時的なエラーを示します。 |
| AADSTS50034 | UserAccountNotFound - このアプリケーションにサインインするには、アカウントがディレクトリに追加されている必要があります。 このエラーは、ユーザーがユーザー名を間違えて入力した、またはテナントにいないために発生する可能性があります。 アプリケーションがサインインするテナントを間違えて選択した可能性が高く、現在ログインしているユーザーがテナントに存在しないため、サインインできませんでした。 このユーザーがログインできるようにする場合は、ゲストとして追加します。 ドキュメントについては、 [B2B ユーザーの追加に](https://learn.microsoft.com/ja-jp/entra/external-id/add-users-administrator)関するページを参照してください。 |
| AADSTS50042 | UnableToGeneratePairwiseIdentifierWithMissingSalt - ペアワイズ識別子の生成に必要なソルトが、プリンシパル内にありません。 テナント管理者に問い合わせてください。 |
| AADSTS50043 | UnableToGeneratePairwiseIdentifierWithMultipleSalts |
| AADSTS50048 | SubjectMismatchesIssuer - サブジェクトが、クライアント アサーション内の発行者クレームと一致しません。 テナント管理者に問い合わせてください。 |
| AADSTS50049 | NoSuchInstanceForDiscovery - 不明または無効なインスタンス。 |
| AADSTS50050 | MalformedDiscoveryRequest - 要求が正しい形式ではありません。 |
| AADSTS50053 | このエラーは、以下の 2 つの異なる理由により発生する可能性があります。<br>- IdsLocked - ユーザーが間違ったユーザー ID またはパスワードで何度もサインインを試みたために、アカウントがロックされています。 サインインの試行が繰り返されたため、ユーザーがブロックされています。 [「リスクの修復とユーザーのブロック解除](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-remediate-unblock)」を参照してください。<br>- または、サインインが、悪意のあるアクティビティを伴う IP アドレスからのものであるため、ブロックされました。<br><br>このエラーの原因となったエラーの原因を特定するには、少なくとも[クラウド アプリケーション管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)にサインインします。 Microsoft Entra テナントに移動し、**監視と正常性**から&gt;に進みます。 **サインイン エラー コード** 50053 で失敗したユーザー サインインを見つけて、**失敗の理由**を確認します。 |
| AADSTS50055: パスワードの有効期限が切れています。パスワードをリセットしてください。 | InvalidPasswordExpiredPassword - パスワードの期限が切れています。 ユーザーのパスワードの有効期限が切れているため、ログインまたはセッションが終了しました。 リセットする機会が提供されます。また、 [Microsoft Entra ID を使用してユーザーのパスワードをリセット](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-reset-password-azure-portal)してリセットするように管理者に依頼することもできます。 |
| AADSTS50056 | パスワードが無効または null です。パスワードはこのユーザーのディレクトリに存在しません。 ユーザーは、パスワードを再入力するよう求められます。 |
| AADSTS50057 | UserDisabled - ユーザー アカウントが無効にされています。 このアカウントの基礎となる Active Directory のユーザー オブジェクトが無効になっています。 管理者は [PowerShell を使用して](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/enable-adaccount)このアカウントを再度有効にすることができます |
| AADSTS50058 | UserInformationNotProvided - シングル サインオンに関するセッション情報が不十分です。 これは、ユーザーがサインインしていないことを意味します。 これは、ユーザーが認証されておらず、まだサインインしていないときに想定される一般的なエラーです。 ユーザーがその前にサインインした SSO のコンテキストでこのエラーが発生する場合は、SSO セッションが見つからなかったか無効であったことを意味します。 prompt=none が指定されている場合、このエラーがアプリケーションに返される可能性があります。 |
| AADSTS50059 | MissingTenantRealmAndNoUserInformationProvided - テナントを識別する情報が要求内に見つからず、指定されたどの資格情報でも暗黙的に示されませんでした。 ユーザーはテナント管理者に連絡して問題解決に協力してもらうことができます。 |
| AADSTS50061 | SignoutInvalidRequest - サインアウトを完了できません。要求は無効でした。 |
| AADSTS50064 | CredentialAuthenticationError - ユーザー名またはパスワードの資格情報の検証に失敗しました。 |
| AADSTS50068 | SignoutInitiatorNotParticipant - サインアウトに失敗しました。 サインアウトを開始したアプリケーションは現在のセッションの参加者ではありません。 |
| AADSTS50070 | SignoutUnknownSessionIdentifier - サインアウトに失敗しました。 サインアウト要求で、既存のセッションと一致していない名前識別子が指定されました。 |
| AADSTS50071 | SignoutMessageExpired - ログアウト要求の有効期限が切れています。 |
| AADSTS50072 | UserStrongAuthEnrollmentRequiredInterrupt - ユーザーは第 2 要素認証 (対話型) に登録する必要があります。 |
| AADSTS50074 | UserStrongAuthClientAuthNRequiredInterrupt - 強力な認証が必要です。ユーザーが MFA チャレンジに合格しませんでした。 |
| AADSTS50076 | UserStrongAuthClientAuthNRequired - 条件付きアクセス ポリシー、ユーザーごとの適用など、管理者が行った構成変更により、またはユーザーが新しい場所に移動したため、ユーザーはリソースにアクセスする際に多要素認証を使用する必要があります。 リソースの新しい承認要求で再試行してください。 |
| AADSTS50078 | UserStrongAuthExpired - 管理者によって構成されたポリシーにより、提示された多要素認証の有効期限が切れました。 '{resource}' にアクセスするには、多要素認証を更新する必要があります。 |
| AADSTS50079 | UserStrongAuthEnrollmentRequired - 条件付きアクセス ポリシー、ユーザーごとの適用など、管理者が行った構成変更により、またはユーザーが新しい場所に移動したため、ユーザーは多要素認証を使う必要があります。 マネージド ユーザーが多要素認証を完了するためにセキュリティ情報を登録するか、フェデレーション ユーザーがフェデレーション ID プロバイダーから多要素の要求を取得する必要があります。 |
| AADSTS50085 | 更新トークンにソーシャル IDP ログインが必要です。 ユーザーに、ユーザー名とパスワードで再度サインインを試行させます |
| AADSTS50086 | Sas再試行不可エラー |
| AADSTS50087 | SasRetryableError - 強力な認証中に一時的なエラーが発生しました。 再試行してください。 |
| AADSTS50088 | 通信の MFA 呼び出しの上限に達しました。 しばらくたってからもう一度試してください。 |
| AADSTS50089 | フロー トークンの有効期限切れのため、認証に失敗しました。 予想される動作 - 認証コード、更新トークン、セッションが時間の経過により期限切れになるか、ユーザーまたは管理者によって取り消されます。アプリは、ユーザーに新しいログインを要求します。 |
| AADSTS50097 | DeviceAuthenticationRequired - デバイス認証が必要です。 |
| AADSTS50098 | JWT 本文には '{field}' が含まれている必要があります。 |
| AADSTS50099 | PKeyAuthInvalidJwtUnauthorized - JWT 署名が無効です。 |
| AADSTS50100 | トークンの要求の変換中にエラーが発生しました。 |
| AADSTS50101 | プリンシパル '{principalId}' に不明な要求トランスフォーマー '{name}' が指定されました。 |
| AADSTS50102 | プリンシパル '{principalId}' に指定された CustomClaimsTransformer '{type}' を読み込めません。 |
| AADSTS50103 | トークンの要求の変換中にエラーが発生しました: {errorMessage} |
| AADSTS50105 | EntitlementGrantsNotFound - サインインしているユーザーが、サインインしているアプリのロールに割り当てられていません。 アプリにユーザーを割り当ててください。 詳細については、エラー [AADSTS50105](https://learn.microsoft.com/ja-jp/troubleshoot/azure/active-directory/error-code-aadsts50105-user-not-assigned-role)のトラブルシューティングの記事を参照してください。 |
| AADSTS50107 | 要求されたフェデレーション領域オブジェクト '{name}' が存在しません。 アプリケーション エラー - ログイン要求の形式が正しくなくなり、既存の認証エンドポイントまたはインスタンスと一致できませんでした。 |
| AADSTS50108 | 要求変換の構成を取得できませんでした。 |
| AADSTS50109 | クレーム変換は構成では認識されていません。 |
| AADSTS50111 | 不明な要求変換を適用するよう要求されました。 |
| AADSTS50117 | 要求の要求パラメーターで指定されたポリシーを逆シリアル化できませんでした。 |
| AADSTS50120 | 不明な資格情報の種類。JWT ヘッダーに関する問題。 テナント管理者に問い合わせてください。 |
| AADSTS50123 | プリンシパル '{principalId}' に不明な要求変換メソッド '{method}' が指定されました。 |
| AADSTS50124 | このアプリケーションの要求変換用に構成された正規表現が無効です。 要求マッピングの構成を修正するには、テナント管理者に問い合わせてください。 [SAML トークン要求のカスタマイズ](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization)を参照してください |
| AADSTS501241 | 変換 ID '{transformId}' に必須の入力 '{paramName}' がありません。 このエラーは、Microsoft Entra ID がアプリケーションに対する SAML 応答の作成を試みているときに返されます。 SAML 応答では NameID 要求または NameIdentifier が必須であり、Microsoft Entra ID が NameID 要求のソース属性を取得できなかった場合に、このエラーが返されます。 解決策として、クレーム規則を追加してください。 要求規則を追加するには、少なくとも[クラウド アプリケーション管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)にサインインし、**Entra ID**&gt;**Enterprise アプリ**を参照します。 アプリケーションを選択し、[ **シングル サインオン** ] を選択し **、[ユーザー属性] & [要求** ] に一意のユーザー識別子 (名前 ID) を入力します。 |
| AADSTS50125 | PasswordResetRegistrationRequiredInterrupt - パスワードのリセットまたはパスワード登録エントリのため、サインインが中断されました。 |
| AADSTS50126 | InvalidUserNameOrPassword - 無効なユーザー名またはパスワードにより、資格情報の検証でエラーが発生しました。 ユーザーが適切な資格情報を入力しませんでした。 ユーザーの間違いにより、ログにこれらのエラーがいくつか表示されることが予想されます。 |
| AADSTS50127 | BrokerAppNotInstalled - ユーザーは、このコンテンツにアクセスするためにブローカー アプリをインストールする必要があります。 |
| AADSTS50128 | ドメイン名が無効です。テナントを識別する情報が要求内に見つからず、指定されたどの資格情報でも暗黙的に示されませんでした。 |
| AADSTS50129 | DeviceIsNotWorkplaceJoined - デバイスを登録するには、ワークプレースの参加が必要です。 |
| AADSTS50130 | 要求値 '{value}' は、既知の認証方法として解釈できません。 |
| AADSTS50131 | ConditionalAccessFailed - Windows デバイスの状態が無効である、疑わしいアクティビティ、アクセス ポリシー、またはセキュリティ ポリシーの判断によって要求がブロックされたなど、さまざまな条件付きアクセス エラーを示します。 |
| AADSTS50132 | SsoArtifactInvalidOrExpired - パスワードが期限切れまたは最近のパスワード変更により、セッションは無効です。 |
| AADSTS50133 | SsoArtifactRevoked - パスワードが期限切れまたは最近のパスワード変更により、セッションは無効です。 |
| AADSTS50134 | DeviceFlowAuthorizeWrongDatacenter - 誤ったデータセンターです。 OAuth 2.0 デバイス フローでアプリケーションによって開始された要求を承認するには、承認者が元の要求が存在する場所と同じデータ センターにいる必要があります。 |
| AADSTS50135 | PasswordChangeCompromisedPassword - アカウントにリスクがあるため、パスワードの変更が必要です。 |
| AADSTS50136 | RedirectMsaSessionToApp - 単一 MSA セッションが検出されました。 |
| AADSTS50137 | セキュリティ ポリシー規則により、パスワードを変更する必要があります。 |
| AADSTS50138 | 暗号化キー環境が無効です。 |
| AADSTS50139 | SessionMissingMsaOAuth2RefreshToken - 外部更新トークンがないためセッションが無効です。 |
| AADSTS50140 | KmsiInterrupt - ユーザーがサインインしたときの "サインインしたままにする" 割り込みによりエラーが発生しました。 これはサインイン フローの予想される部分であり、以降のログインが容易になるように現在のブラウザーにサインインしたままにするかユーザーに確認しています。 詳細については、[新しい Microsoft Entra のサインインと「ログイン状態を維持する」エクスペリエンスのロールアウトを参照](https://techcommunity.microsoft.com/t5/azure-active-directory-identity/the-new-azure-ad-sign-in-and-keep-me-signed-in-experiences/m-p/128267)してください。 関連付け ID、要求 ID、エラー コードを含む [サポート チケットを開](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-get-support) いて、詳細を取得できます。 |
| AADSTS50141 | 保護されたキーは、認証されたユーザーを対象としていません。 |
| AADSTS50142 | 条件付きアクセス ポリシーにより、パスワードの変更が必要です。 |
| AADSTS50143 | セッションが一致しません。異なるリソースにより、ユーザーのテナントがドメインのヒントと一致しないため、セッションが無効です。 関連付け ID、要求 ID、エラー コードを含む[サポート チケットを開](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-get-support)き、詳細を取得します。 |
| AADSTS50144 | InvalidPasswordExpiredOnPremPassword - ユーザーの Active Directory パスワードの有効期限が切れました。 ユーザーに新しいパスワードを生成するか、またはユーザーにセルフサービスのリセット ツールを使用させて、パスワードをリセットしてください。 |
| AADSTS50147 | コード チャレンジ パラメーターのサイズが無効です。 PKCE パラメーターの使用を修正するには、アプリケーション所有者に問い合わせてください。 |
| AADSTS50148 | PKCEの承認要求で指定されたコード チャレンジとcode\_verifierが一致しません。 PKCE パラメーターの使用を修正するには、アプリケーション所有者に問い合わせてください。 |
| AADSTS50146 | MissingCustomSigningKey - このアプリは、アプリ固有の署名キーを使って構成する必要があります。 そのように構成されていません。または、キーが有効期限切れか、またはまだ有効になっていません。 アプリケーションの所有者に問い合わせてください。 |
| AADSTS501461 | AcceptMappedClaims は、アプリケーション GUID と一致するトークン対象ユーザー、またはテナントの検証済みドメイン内の対象ユーザーでのみサポートされます。 リソース識別子を変更するか、アプリケーション固有の署名キーを使用します。 |
| AADSTS50147 | MissingCodeChallenge - コードのチャレンジ パラメーターのサイズが無効です。 |
| AADSTS501481 | Code\_Verifier が、承認要求で指定された code\_challenge と一致しません。 |
| AADSTS50149 | Code\_Challenge\_method パラメーターが無効です。 |
| AADSTS501491 | InvalidCodeChallengeMethodInvalidSize - Code\_Challenge パラメーターの無効なサイズ。 |
| AADSTS50150 | 指定された資格情報に、有効なユーザーの同意の承認情報がありません。 |
| AADSTS50155 | DeviceAuthenticationFailed - このユーザーのデバイス認証が失敗しました。 |
| AADSTS50156 | デバイス トークンは、V2 リソースではサポートされていません。 |
| AADSTS50157 | ルーティングに必要なユーザー リダイレクト。 |
| AADSTS50158 | 外部セキュリティ課題が対処されていません。 ユーザーは、追加の認証の課題を満たすために、別のページまたは認証プロバイダーにリダイレクトされます。 ユーザーは認証を終了する前に追加の要件を満たす必要があり、別のページ (使用条件やサードパーティの MFA プロバイダーなど) にリダイレクトされました。 このコードだけでは、ユーザーがサインインできなかったことを示すわけではありません。 サインイン ログは、このチャレンジが成功したか失敗したかを示す場合があります。 |
| AADSTS501581 | 選択した外部プロバイダー認証方法の構成が存在しないか、有効になっていません。 |
| AADSTS50159 | 外部プロバイダーから送信された請求では不十分です。 |
| AADSTS50160 | 別のターゲット テナントが推奨されます。 |
| AADSTS50161 | 外部クレーム プロバイダーの承認 URL を検証できませんでした。 |
| AADSTS50162 | 要求変換がタイムアウトしました。これは、このアプリケーションに対して構成されている変換が多すぎるか複雑すぎる可能性があることを示します。 要求を再試行すると成功する場合があります。 それ以外の場合は、管理者に問い合わせて構成を修正してください。 |
| AADSTS50163 | 要求変換の正規表現の置換により、サイズ制限を超える要求が発生しました。 構成を修正するには、管理者に問い合わせてください。 |
| AADSTS501631 | 要求変換の正規表現置換により、sourceClaimでの置換が多すぎます。 構成を修正するには、管理者に問い合わせてください。 |
| AADSTS501632 | クレーム変換のための正規表現の置換で、置換入力パラメータに含まれる代替パラメータが多すぎます。 構成を修正するには、管理者に問い合わせてください。 |
| AADSTS50164 | 指定されたアクセス トークンは、使用されている目的で発行されませんでした。 '{name}' の目的を持ったトークンが期待されています。 |
| AADSTS50165 | アプリケーションによって要求されたトークン暗号化アルゴリズム '{algorithm}' は、この種類のトークンではサポートされていません。 これは、アプリケーションが正しく構成されていないことを示します。 |
| AADSTS50166 | 外部 OIDC エンドポイントへの要求に失敗しました。 |
| AADSTS50167 | pop\_jwk キーが無効です。 |
| AADSTS50168 | クライアントは Windows 10 アカウント拡張機能を使用して SSO を実行できますが、要求で SSO トークンが見つからなかったか、トークンの有効期限が切れています。 SSO トークンのプルを試みる要求が中断されました。 |
| AADSTS50169 | InvalidRequestBadRealm - 領域が、現在のサービス名前空間の構成された領域ではありません。 |
| AADSTS50170 | MissingExternalClaimsProviderMapping - 外部コントロールのマッピングがありません。 |
| AADSTS50171 | 特定の対象ユーザーは、Mutual-TLS トークン呼び出しでのみ使用できます。 |
| AADSTS50172 | 外部クレーム プロバイダー {provider} が承認されていません。 |
| AADSTS50173 | 指定された許可が失効したため、有効期限が切れています。新しい認証トークンが必要です。 ユーザーが自分のパスワードを変更またはリセットした可能性があります。 助成金は '{authTime}' に発行され、このユーザーのトークンの有効期限開始日（それ以前はトークンが無効です）は '{validDate}' です。 詳細については、エラー [AADSTS50173](https://learn.microsoft.com/ja-jp/troubleshoot/entra/entra-id/app-integration/error-code-aadsts50173-grant-expired-revoked)のトラブルシューティングの記事を参照してください。 |
| AADSTS50176 | 外部コントロールの定義がありません: {controlId}。 |
| AADSTS50177 | ExternalChallengeNotSupportedForPassthroughUsers - 外部のチャレンジは、パススルー ユーザーに対してサポートされていません。 |
| AADSTS50178 | SessionControlNotSupportedForPassthroughUsers - セッション制御は、パススルー ユーザーに対してサポートされていません。 |
| AADSTS50180 | WindowsIntegratedAuthMissing - Windows 統合認証が必要です。 テナントで Seamless SSO を有効にしてください。 |
| AADSTS50187 | DeviceInformationNotProvided - サービスはデバイス認証を実行できませんでした。 |
| AADSTS50192 | 無効な要求 - RawCredentialExpectedNotFound - サインイン要求に資格情報が含まれていませんでした。 例: ユーザーが証明書ベースの認証 (CBA) を実行していて、サインイン要求でユーザー証明書が送信されていないか、(プロキシによって) ユーザー証明書が削除されています。 |
| AADSTS50194 | アプリケーション '{appId}'({appName}) はマルチテナント アプリケーションとして構成されていません。 '{time}' より後に作成されたそのようなアプリケーションでは、/common エンドポイントの使用はサポートされていません。 テナント固有のエンドポイントを使用するか、アプリケーションをマルチテナントとして構成してください。 |
| AADSTS50196 | LoopDetected - クライアント ループが検出されました。 アプリのロジックを調べて、確実にトークンのキャッシュが実装されていて、エラー状態が正しく処理されるようにします。 アプリが非常に短期間にあまりにも多くの同じ要求を行いました。これは、障害がある状態にあるか、またはトークンを不正に要求していることを示しています。 |
| AADSTS50197 | ConflictingIdentities - ユーザーが見つかりませんでした。 もう一度サインインしてみてください。 |
| AADSTS50199 | CmsiInterrupt - セキュリティ上の理由から、この要求にはユーザー確認が必要です。 中断は、モバイル ブラウザーでのすべてのスキーム リダイレクトで表示されます。 必要なアクションはありません。 ユーザーは、このアプリがサインインするつもりであったアプリケーションであることを確認するように求められました。 これは、スプーフィング攻撃を防ぐのに役立つセキュリティ機能です。 これは、システム Web ビューを使用してネイティブ アプリケーションのトークンを要求したために発生します。 このメッセージを表示しないようにするには、リダイレクト URI が次のセーフ リストに含まれている必要があります。http://https://chrome-extension://(デスクトップ Chrome ブラウザーのみ) |
| AADSTS51000 | RequiredFeatureNotEnabled - 機能が無効になっています。 |
| AADSTS51001 | DomainHintMustbePresent - ドメイン ヒントは、オンプレミスのセキュリティ識別子またはオンプレミスの UPN とともに存在している必要があります。 |
| AADSTS1000104 | XCB2BResourceCloudNotAllowedOnIdentityTenant - リソース クラウド {resourceCloud} は、ID テナント {identityTenant} では許可されていません。 {resourceCloud} - リソースを所有するクラウド インスタンス。 {identityTenant} - サインイン ID の発信元であるテナントです。 |
| AADSTS51004 | UserAccountNotInDirectory - ディレクトリにユーザー アカウントが存在しません。 アプリケーションがサインインするテナントを間違えて選んだ可能性が高く、現在ログインしているユーザーがテナントに存在しないため、サインインできませんでした。 このユーザーがログインできるようにする場合は、ゲストとして追加します。 詳細については、「 [B2B ユーザーの追加](https://learn.microsoft.com/ja-jp/entra/external-id/add-users-administrator)」を参照してください。 |
| AADSTS51005 | TemporaryRedirect - 要求された情報が Location ヘッダーで指定された URI にあることを示す、HTTP ステータス 307 と同等です。 この状態が表示されたら、応答に関連付けられた Location ヘッダーに従います。 元の要求メソッドが POST の場合、リダイレクトされた要求も POST メソッドを使用します。 |
| AADSTS51006 | ForceReauthDueToInsufficientAuth - Windows 統合認証が必要です。 ユーザーは、統合 Windows 認証の要求がないセッション トークンを使用してログインしました。 もう一度ログインするように、ユーザーに要求します。 |
| AADSTS52004 | DelegationDoesNotExistForLinkedIn - ユーザーが、LinkedIn リソースへのアクセスに同意していません。 |
| AADSTS53000 | DeviceNotCompliant 条件付きアクセス ポリシーでは準拠デバイスを要求していますが、デバイスが準拠していません。 ユーザーは、Intune などの承認済み MDM プロバイダーにデバイスを登録する必要があります。 詳細については、 [条件付きアクセス デバイスの修復に](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/troubleshoot-conditional-access)関するページを参照してください。 |
| AADSTS53001 | DeviceNotDomainJoined - 条件付きアクセス ポリシーではドメイン参加デバイスを要求していますが、デバイスがドメインに参加していません。 ユーザーにドメイン参加デバイスを使用させます。 |
| AADSTS53002 | ApplicationUsedIsNotAnApprovedApp - 使用されているアプリは、条件付きアクセスの承認済みアプリではありません。 アクセスするには、ユーザーは承認されたアプリの一覧からアプリを 1 つ選んで使用する必要があります。 |
| AADSTS53003 | BlockedByConditionalAccess - 条件付きアクセス ポリシーにより、アクセスがブロックされました。 アクセス ポリシーでは、トークンの発行が許可されていません。 これが想定外の場合は、この要求に適用された条件付きアクセス ポリシーを確認するか、管理者に問い合わせてください。 詳細については、 [条件付きアクセスによるサインインのトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/troubleshoot-conditional-access)を参照してください。 |
| AADSTS530035 | BlockedBySecurityDefaults - セキュリティの既定値によってアクセスがブロックされました。 これは、リクエストでレガシ認証が使用されているか、セキュリティの既定値ポリシーによって安全ではないと判断されたことが原因です。 詳細については、 [適用されるセキュリティ ポリシーを](https://learn.microsoft.com/ja-jp/entra/fundamentals/security-defaults#enforced-security-policies)参照してください。 |
| AADSTS53004 | ProofUpBlockedDueToRisk - ユーザーは、このコンテンツにアクセスする前に、多要素認証登録プロセスを完了する必要があります。 ユーザーは多要素認証に登録する必要があります。 |
| AADSTS53010 | ProofUpBlockedDueToSecurityInfoAcr - 組織では、この情報を特定の場所またはデバイスから設定する必要があるため、多要素認証方法を構成できません。 |
| AADSTS53011 | ホーム テナントのリスクによりユーザーがブロックされました。 |
| AADSTS530034 | DelegatedAdminBlockedDueToSuspiciousActivity - 委任された管理者が、ホーム テナントでのアカウント リスクのためにテナントへのアクセスをブロックされました。 |
| AADSTS54000 | MinorUserBlockedLegalAgeGroupRule |
| AADSTS54005 | OAuth2 認証コードは既に引き換え済みです。新しい有効なコードを使用してもう一度やり直すか、既存の更新トークンを使用してください。 |
| AADSTS65001 | DelegationDoesNotExist - X という ID でアプリケーションを使用することにユーザーまたは管理者が同意していません。このユーザーとリソースのインタラクティブな承認要求を送信してください。 |
| AADSTS65002 | ファースト パーティのアプリケーション '{applicationId}' とファースト パーティのリソース '{resourceId}' との間の同意は、事前承認で構成されている必要があります。Microsoft が所有し運営するアプリケーションは、API のトークンを要求する前に、その API の所有者から承認を得なければなりません。 テナント内の開発者が、Microsoft が所有するアプリ ID を再利用しようとしている可能性があります。 このエラーが発生すると、Microsoft のアプリケーションを偽装して他の API を呼び出すことができなくなります。 この場合、登録した別のアプリ ID に移行する必要があります。 |
| AADSTS65004 | UserDeclinedConsent - ユーザーはアプリへのアクセスの同意を拒否しました。 ユーザーに、再度サインインしてアプリに同意させてください |
| AADSTS65005 | MisconfiguredApplication - アプリの必須リソース アクセス リストに、リソースによって検出可能なアプリが含まれていません。または、必須リソース アクセス リストで指定されていないリソースへのアクセスをクライアント アプリが要求したか、Graph サービスから無効な要求が返されたか、リソースが見つかりません。 アプリが SAML をサポートしている場合、間違った識別子 (エンティティ) でアプリを構成している可能性があります。 詳細については、エラー [AADSTS650056](https://learn.microsoft.com/ja-jp/troubleshoot/azure/active-directory/error-code-aadsts650056-misconfigured-app)のトラブルシューティングの記事を参照してください。 |
| AADSTS650052 | このアプリには、組織 `(\"{name}\")` がサブスクライブしていないか有効にしていない `\"{organization}\"` サービスへのアクセスが必要です。 サービス サブスクリプションの構成を確認するには、IT 管理者にお問い合わせください。 |
| AADSTS650054 | アプリケーションが、削除されたか使用できなくなったリソースにアクセスするためのアクセス許可を要求しました。 アプリが呼び出しているすべてのリソースが、操作中のテナントに存在していることを確認してください。 |
| AADSTS650056 | アプリケーションが正しく構成されていません。 この場合は、次のいずれかの原因が考えられます。クライアントが、クライアントのアプリケーション登録の要求されたアクセス許可に '{name}' のアクセス許可を記載していません。 あるいは、管理者がテナントで同意していません。 あるいは、要求のアプリケーション識別子を調べて、構成したクライアント アプリケーション識別子に一致することを確認してください。 または、要求の証明書を確認して、有効であることを確認します。 構成を修正するか、テナントの代わりに同意するように管理者に連絡してください。 クライアント アプリ ID: {ID}。 構成を修正するか、テナントの代わりに同意するように管理者に連絡してください。 |
| AADSTS650057 | 無効なリソースです。 クライアントが、クライアントのアプリケーションの登録で要求されたアクセス許可に記載されていないリソースへのアクセスを要求しています。 クライアント アプリ ID: {appId}({appName})。 要求のリソース値: {resource}。 リソース アプリ ID: {resourceAppId}。 アプリの登録からの有効なリソースのリスト: {regList}。 |
| AADSTS67003 | ActorNotValidServiceIdentity |
| AADSTS70000 | InvalidGrant - 認証に失敗しました。 更新トークンが無効です。 次のいずれかの理由によってエラーが発生している可能性があります。<br>- トークンのバインド ヘッダーが空<br>- トークンのバインド ハッシュが一致しない |
| AADSTS70001 | UnauthorizedClient - アプリケーションが無効です。 詳細については、エラー [のAADSTS70001](https://learn.microsoft.com/ja-jp/troubleshoot/azure/active-directory/error-code-aadsts70001-app-not-found-in-directory)に関するトラブルシューティングの記事を参照してください。 |
| AADSTS700011 | UnauthorizedClientAppNotFoundInOrgIdTenant - 識別子 {appIdentifier} を持つアプリケーションがディレクトリで見つかりませんでした。 クライアント アプリケーションがテナントからトークンを要求しましたが、そのクライアント アプリがテナントに存在しないため、呼び出しに失敗しました。 |
| AADSTS70002 | InvalidClient - 資格情報の検証中にエラーが発生しました。 指定された client\_secret が、このクライアントに予期される値と一致しません。 client\_secret を修正してから、やり直してください。 詳細については、「 [承認コードを使用してアクセス トークンを要求する」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#redeem-a-code-for-an-access-token)参照してください。 |
| AADSTS700025 | InvalidClientPublicClientWithCredential - クライアントはパブリックなので、'client\_assertion' も 'client\_secret' も指定できません。 |
| AADSTS700027 | クライアント アサーションでシグネチャの検証に失敗しました。 開発者エラー - アプリは、必要な認証パラメーターまたは正しい認証パラメーターを使用せずにサインインしようとしています。 |
| AADSTS70003 | UnsupportedGrantType - アプリがサポートされていない付与タイプを返しました。 |
| AADSTS700030 | 無効な証明書 - 証明書のサブジェクト名が承認されていません。 トークン証明書の SubjectNames/SubjectAlternativeNames (最大 10 個) は、{certificateSubjects} です。 |
| AADSTS70004 | InvalidRedirectUri - アプリが無効なリダイレクト URI を返しました。 クライアントによって指定されているリダイレクト アドレスが、構成されているどのアドレス、または OIDC 承認リストのどのアドレスとも、一致しません。 |
| AADSTS70005 | UnsupportedResponseType - 次の理由により、アプリがサポートされていない応答の種類を返しました。<br>- 応答の種類 "token" がアプリに対して有効になっていません<br>- 応答の種類 "id\_token" には "OpenID" スコープが必要です。エンコードされた wctx にサポートされていない OAuth パラメーター値が含まれます |
| AADSTS700054 | Response\_type 'id\_token' がアプリケーションに対して有効になっていません。 アプリケーションが承認エンドポイントから ID トークンを要求しましたが、ID トークンの暗黙的な許可が有効になっていませんでした。 [Microsoft Entra 管理センター](https://entra.microsoft.com)に少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインし、**Entra ID**&gt;**App 登録**を参照します。 アプリケーションを選択し、[ **認証**] を選択します。 [ **暗黙的な許可とハイブリッド フロー**] で、 **ID トークン** が選択されていることを確認します。 |
| AADSTS70007 | UnsupportedResponseMode - アプリが、トークンを要求するときに、`response_mode` のサポートされていない値を返しました。 |
| AADSTS70008 | ExpiredOrRevokedGrant - 非アクティブのため、更新トークンの有効期限が切れました。 トークンは XXX に発行され、一定期間、非アクティブでした。 |
| AADSTS700082 | ExpiredOrRevokedGrantInactiveToken - 非アクティブのため、更新トークンの有効期限が切れました。 トークンは {issueDate} に発行され、{time} の間、非アクティブでした。 トークンのライフサイクルの想定される一環 - ユーザーが長期間アプリを使わなかったため、アプリがトークンを更新しようとしたときに期限切れになりました。 |
| AADSTS700084 | この更新トークンは、シングル ページ アプリ (SPA) に発行されたため、延長できない、制限された固定の有効期間 {time} が割り当てられています。 これは既に有効期限が切れているため、SPA がサインイン ページに新しいサインイン要求を送信する必要があります。 このトークンは {issueDate} に発行されました。 |
| AADSTS70011 | InvalidScope - アプリによって要求されたスコープが無効です。 |
| AADSTS70012 | MsaServerError - MSA (コンシューマー) ユーザーの認証中にサーバー エラーが発生しました。 やり直してください。 失敗が続く場合は、 [サポート チケットを開きます](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-get-support) |
| AADSTS70016 | AuthorizationPending - OAuth 2.0 デバイス フロー エラー。 承認は保留中です。 デバイスは要求のポーリング処理を再試行します。 |
| AADSTS70018 | BadVerificationCode - ユーザーがデバイス コード フローに誤ったユーザー コードを入力したため、確認コードが無効です。 承認が承認されていません。 |
| AADSTS70019 | CodeExpired - 確認コードの有効期限が切れました。 ユーザーにサインインを再試行させてください。 |
| AADSTS70043 | BadTokenDueToSignInFrequency - 条件付きアクセスによるサインイン頻度チェックが原因で、更新トークンは期限切れになっているか、無効になっています。 このトークンは {issueDate} に発行され、この要求で許可される最長の有効期間は {time} です。 |
| AADSTS75001 | BindingSerializationError - SAML メッセージ バインド中にエラーが発生しました。 |
| AADSTS75003 | UnsupportedBindingError - アプリが、サポートされていないバインドに関連するエラーを返しました (SAML プロトコルの応答は、HTTP POST 以外のバインド経由では送信できません)。 |
| AADSTS75005 | Saml2MessageInvalid - Microsoft Entra は、SSO 用のアプリによって送信された SAML 要求をサポートしていません。 詳細については、エラー [AADSTS75005](https://learn.microsoft.com/ja-jp/troubleshoot/azure/active-directory/error-code-aadsts75005-not-a-valid-saml-request)のトラブルシューティングの記事を参照してください。 |
| AADSTS7500514 | サポートされている SAML 応答の種類が見つかりませんでした。 サポートされている応答の種類は "Response" (XML 名前空間 "urn:oasis:names:tc:SAML:2.0:protocol") または "Assertion" (XML 名前空間 "urn:oasis:names:tc:SAML:2.0:assertion") です。 アプリケーション エラー - 開発者がこのエラーを処理します。 |
| AADSTS750054 | SAML リダイレクト バインディング用の HTTP 要求に、SAMLRequest または SAMLResponse がクエリ文字列のパラメーターとしてある必要があります。 詳細については、エラー [AADSTS750054](https://learn.microsoft.com/ja-jp/troubleshoot/azure/active-directory/error-code-aadsts750054-saml-request-not-present)のトラブルシューティングの記事を参照してください。 |
| AADSTS75008 | RequestDeniedError - SAML 要求に予期しない宛先が設定されているため、アプリからの要求は拒否されました。 |
| AADSTS75011 | NoMatchedAuthnContextInOutputClaims - ユーザーがサービスで認証を行った際に使用した認証方法が、要求された認証方法と一致しません。 詳細については、エラー [AADSTS75011](https://learn.microsoft.com/ja-jp/troubleshoot/azure/active-directory/error-code-aadsts75011-auth-method-mismatch)のトラブルシューティングの記事を参照してください。 |
| AADSTS75016 | Saml2AuthenticationRequestInvalidNameIDPolicy - SAML2 認証要求の NameIdPolicy が無効です。 |
| AADSTS76021 | ApplicationRequiresSignedRequests - アプリケーションには署名されたリクエストが必要ですが、クライアントによって送信された要求は署名されていません |
| AADSTS76026 | RequestIssueTimeExpired - SAML2 認証要求の IssueTime の有効期限が切れています。 |
| AADSTS80001 | OnPremiseStoreIsNotAvailable - 認証エージェントが Active Directory に接続できません。 エージェント サーバーが、パスワードを検証する必要のあるユーザーと同じ AD フォレストのメンバーであり、Active Directory に接続できることを確認します。 |
| AADSTS80002 | OnPremisePasswordValidatorRequestTimedout - パスワード検証要求がタイムアウトしました。Active Directory が使用可能で、エージェントからの要求に応答していることを確認します。 |
| AADSTS80005 | OnPremisePasswordValidatorUnpredictableWebException - 認証エージェントからの応答の処理中に不明なエラーが発生しました。 要求をやり直してください。 失敗が続く場合は、 [サポート チケットを開](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-get-support) いてエラーの詳細を確認してください。 |
| AADSTS80007 | OnPremisePasswordValidatorErrorOccurredOnPrem - 認証エージェントはユーザーのパスワードを検証できません。 エージェント ログで詳細を確認し、Active Directory が期待通りに動作していることを確認してください。 |
| AADSTS80010 | OnPremisePasswordValidationEncryptionException - 認証エージェントはパスワードを復号化できません。 |
| AADSTS80012 | OnPremisePasswordValidationAccountLogonInvalidHours - ユーザーは許可されている時間範囲外にログオンしようとしました (時間は AD で指定されています)。 |
| AADSTS80013 | OnPremisePasswordValidationTimeSkew - 認証エージェントを実行しているコンピューターと AD の間に時間のずれがあるため、認証の試行を完了できませんでした。 時刻同期の問題を解決してください。 |
| AADSTS80014 | OnPremisePasswordValidationAuthenticationAgentTimeout - 検証要求からの応答が最大経過時間を超えました。 このエラーの詳細を調べるには、エラー コード、相関 ID、タイムスタンプを添えて、サポート チケットを開いてください。 |
| AADSTS81004 | DesktopSsoIdentityInTicketIsNotAuthenticated - Kerberos 認証の試行に失敗しました。 |
| AADSTS81005 | DesktopSsoAuthenticationPackageNotSupported - 認証パッケージがサポートされていません。 |
| AADSTS81006 | DesktopSsoNoAuthorizationHeader - Authorization ヘッダーが見つかりませんでした。 |
| AADSTS81007 | DesktopSsoTenantIsNotOptIn - テナントがシームレス SSO 用に有効化されていません。 |
| AADSTS81009 | DesktopSsoAuthorizationHeaderValueWithBadFormat - ユーザーの Kerberos チケットを検証できません。 |
| AADSTS81010 | DesktopSsoAuthTokenInvalid - ユーザーの Kerberos チケットが期限切れか無効のため、シームレス SSO に失敗しました。 |
| AADSTS81011 | DesktopSsoLookupUserBySidFailed - ユーザーの Kerberos チケット内の情報では、ユーザー オブジェクトが見つかりません。 |
| AADSTS81012 | DesktopSsoMismatchBetweenTokenUpnAndChosenUpn - Microsoft Entra ID にサインインしようとしているユーザーは、デバイスにサインインしているユーザーと異なります。 |
| AADSTS90002 | InvalidTenantName - データ ストアでテナント名が見つかりませんでした。 正しいテナント ID があることを確認します。 アプリケーション開発者の場合、アプリが見つからないテナントにサインインしようとすると、このエラーが表示されます。 多くの場合、これは、クラウド間アプリが間違ったクラウドに対して使われたか、開発者がメール アドレスから導かれるテナントにサインインしようとしたが、そのドメインが登録されていないことが原因です。 |
| AADSTS90004 | InvalidRequestFormat - 要求の形式が正しくありません。 |
| AADSTS90005 | InvalidRequestWithMultipleRequirements - 要求を完了できません。 識別子とログイン ヒントを一緒に使用することはできないため、要求は無効です。 |
| AADSTS90006 | ExternalServerRetryableError - サービスは一時的に利用できません。 |
| AADSTS90007 | InvalidSessionId - 要求が正しくありません。 渡されたセッション ID を解析できません。 |
| AADSTS90008 | TokenForItselfRequiresGraphPermission - ユーザーまたは管理者がアプリケーションを使用することに同意していません。 少なくとも、アプリケーションではサインインおよびユーザー プロファイルの読み取りのアクセス許可を指定して Microsoft Entra ID にアクセスする必要があります。 |
| AADSTS90009 | TokenForItselfMissingIdenticalAppIdentifier - アプリケーションは、自分自身のトークンを要求しています。 このシナリオは、指定されたリソースが GUID ベースのアプリケーション ID を使用する場合にのみサポートされます。 |
| AADSTS90010 | NotSupported: アルゴリズムを生成できません。 |
| AADSTS9001023 | 付与タイプが /common または /consumers エンドポイントでサポートされていません。 /organizations またはテナント固有のエンドポイントを使用してください。 |
| AADSTS90012 | RequestTimeout - 要求がタイムアウトしました。 |
| AADSTS90013 | InvalidUserInput - ユーザーからの入力が無効です。 |
| AADSTS90014 | MissingRequiredField - このエラー コードは、さまざまなケースで、資格情報に想定されているフィールドが存在しないときに表示される場合があります。 |
| AADSTS900144 | 要求本文には、次のパラメーターが含まれている必要があります: '{name}'。 開発者エラー - アプリは、必要な認証パラメーターまたは正しい認証パラメーターを使用せずにサインインしようとしています。 |
| AADSTS90015 | QueryStringTooLong - クエリ文字列が長すぎます。 |
| AADSTS90016 | MissingRequiredClaim - アクセス トークンが無効です。 必要なクレームが見つかりません。 |
| AADSTS90019 | MissingTenantRealm - Microsoft Entra ID で要求からテナント識別子を特定できませんでした。 |
| AADSTS90020 | SAML 1.1 アサーションにユーザーの ImmutableID が含まれていません。 開発者エラー - アプリは、必要な認証パラメーターまたは正しい認証パラメーターを使用せずにサインインしようとしています。 |
| AADSTS90022 | AuthenticatedInvalidPrincipalNameFormat - プリンシパル名の形式が無効であるか、想定される `name[/host][@realm]` 形式を満たしていません。 プリンシパル名は必須です。ホストと領域は省略可能で、null に設定できます。 |
| AADSTS90023 | InvalidRequest - 認証サービス要求が有効ではありません。 |
| AADSTS900236 | InvalidRequestSamlPropertyUnsupported- SAML 認証要求プロパティ '{propertyName}' はサポートされておらず、設定してはなりません。 |
| AADSTS9002313 | InvalidRequest - 要求の形式が正しくないか、無効です。 - この問題は、特定のエンドポイントへの要求に何か問題があったために発生します。 この問題に対する提案としては、発生しているエラーの Fiddler トレースを取得し、リクエストが正しくフォーマットされているかどうかを確認することです。 |
| AADSTS9002332 | アプリケーション '{principalId}'({principalName}) は Microsoft Entra ユーザーのみが使用するように構成されています。 この要求に応答するために、/consumers エンドポイントを使用しないでください。 |
| AADSTS90024 | RequestBudgetExceededError - 一時的なエラーが発生しました。 やり直してください。 |
| AADSTS90027 | MSA テナントでは、この API バージョンからトークンを発行することができません。 これをサポートするには、プロトコルのバージョン 2.0 を使用してもらう必要があるため、アプリケーション ベンダーにお問い合わせください。 |
| AADSTS90033 | MsodsServiceUnavailable - Microsoft Online Directory Service (MSODS) が使用できません。 |
| AADSTS90036 | MsodsServiceUnretryableFailure - MSODS によってホストされる WCF サービスから再試行できない予期しないエラーが発生しました。 [エラーの詳細については、サポート チケットを開いてください](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-get-support) 。 |
| AADSTS90038 | NationalCloudTenantRedirection - 指定したテナント 'Y' は、国内クラウド 'X' に属しています。 現在のクラウド インスタンス 'Z' が X とフェデレーションしていません。クラウドのリダイレクト エラーが返されます。 |
| AADSTS900384 | JWT トークンが署名の検証に失敗しました。 実際のメッセージの内容はランタイム固有です。このエラーにはさまざまな原因があります。 詳細については、返された例外メッセージを参照してください。 |
| エラーコード: AADSTS90043 | NationalCloudAuthCodeRedirection - 機能が無効になっています。 |
| AADSTS900432 | Confidential Client はクロスクラウド要求でサポートされていません。 |
| AADSTS90051 | InvalidNationalCloudId - 国内クラウド識別子に無効なクラウド識別子が含まれています。 |
| AADSTS90055 | TenantThrottlingError - 着信要求が多すぎます。 この例外は、ブロックされたテナントに対して送出されます。 |
| AADSTS90056 | BadResourceRequest - コードをアクセス トークンと引き換えるには、アプリで `/token` エンドポイントに POST 要求を送信する必要があります。 また、その前に認証コードを提供し、それを POST 要求で `/token` エンドポイントに送信する必要があります。 [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)の概要については、この記事を参照してください。 ユーザーを authorization\_code を返す `/authorize` エンドポイントにリダイレクトしてください。 `/token` エンドポイントに要求をポストすることで、ユーザーはアクセス トークンを取得します。 2 つの&gt;正しく構成されていることを確認するには、エンドポイントアプリの登録を確認します。 |
| AADSTS900561 | BadResourceRequestInvalidRequest - エンドポイントは {valid\_verbs} 要求のみを受け入れます。 {invalid\_verb} リクエストを受信しました。 {valid\_verbs} はエンドポイントがサポートする HTTP 動詞 (たとえば、POST) の一覧を表し、{invalid\_verb} は現在の要求で使われる HTTP 動詞 (たとえば、GET) を表します。 この原因は開発者の誤りであるか、ユーザーがブラウザーの戻るボタンを押して不正な要求をトリガーした可能性があります。 これは無視できます。 |
| AADSTS900612 | プロバイダー署名キーの解析に失敗しました - JWKS エンドポイントによって提供される署名キーを検証する際に、予期される形式ではありません。 |
| AADSTS90072 | PassThroughUserMfaError - ユーザーがサインインに使用した外部アカウントが、ユーザーがサインインしているテナントに存在しません。そのため、ユーザーはテナントの MFA 要件を満たすことができません。 このエラーは、ユーザーが同期されていても、Active Directory と Microsoft Entra ID 間で ImmutableID (sourceAnchor) 属性に不一致がある場合にも発生する可能性があります。 アカウントをまずテナントに外部ユーザーとして追加する必要があります。 サインアウト後、別の Microsoft Entra ユーザー アカウントでサインインしてください。 詳細については、 [外部 ID の構成](https://learn.microsoft.com/ja-jp/entra/external-id/external-identities-overview)に関するページを参照してください。 |
| AADSTS90081 | OrgIdWsFederationMessageInvalid - サービスが WS-Federation メッセージを処理しようとしたときにエラーが発生しました。 メッセージが無効です。 |
| AADSTS90082 | OrgIdWsFederationNotSupported - 要求に対して選択された認証ポリシーは現在サポートされていません。 |
| AADSTS90084 | OrgIdWsFederationGuestNotAllowed - ゲスト アカウントは、このサイトでは許可されていません。 |
| AADSTS90085 | OrgIdWsFederationSltRedemptionFailed - 会社のオブジェクトがまだプロビジョニングされていないため、サービスはトークンを発行することができません。 |
| AADSTS90086 | OrgIdWsTrustDaTokenExpired - ユーザーの DA トークンの有効期限が切れています。 |
| AADSTS90087 | OrgIdWsFederationMessageCreationFromUriFailed - URI から WS-Federation メッセージを作成中にエラーが発生しました。 |
| AADSTS90090 | GraphRetryableError - サービスは一時的に利用できません。 |
| AADSTS90091 | GraphServiceUnreachable |
| AADSTS90092 | GraphNonRetryableError |
| AADSTS90093 | GraphUserUnauthorized - この要求に対して、Graph から禁止エラー コードが返されました。 |
| AADSTS90094 | AdminConsentRequired - 管理者の同意が必要です。 |
| AADSTS900382 | Confidential Client はクロスクラウド要求でサポートされていません。 |
| AADSTS90095 | AdminConsentRequiredRequestAccess - 管理者の同意ワークフロー エクスペリエンスで、ユーザーが管理者に同意を求める必要があるということを示す際に表示される割り込みです。 |
| AADSTS90099 | アプリケーション '{appId}' ({appName}) は、テナント '{tenant}' で承認されていません。 アプリケーションは、パートナー代理管理者が使用できるようになる前に、外部テナントへのアクセスが承認されている必要があります。 事前同意を提供するか、適切な Partner Center API を実行してアプリケーションを承認します。 |
| AADSTS900971 | 応答アドレスが指定されていません。 |
| AADSTS90100 | InvalidRequestParameter - パラメーターが空であるか無効です。 |
| AADSTS901002 | AADSTS901002:"resource" 要求パラメーターはサポートされていません。 |
| AADSTS90101 | InvalidEmailAddress - 指定されたデータは有効な電子メール アドレスはありません。 電子メール アドレスは `someone@example.com` の形式である必要があります。 |
| AADSTS90102 | InvalidUriParameter - 値は有効な絶対 URI である必要があります。 |
| AADSTS90107 | InvalidXml - 要求は無効です。 データに無効な文字が含まれていないことを確認してください。 |
| AADSTS90112 | アプリケーション識別子は GUID である必要があります。 |
| AADSTS90114 | InvalidExpiryDate - 一括トークンの有効期限のタイムスタンプが原因で期限切れのトークンが発行されます。 |
| AADSTS90117 | 無効なリクエスト入力 |
| AADSTS90119 | InvalidUserCode - ユーザー コードが null 値または空です。 |
| AADSTS90120 | InvalidDeviceFlowRequest - 要求は既に承認されているか拒否されています。 |
| AADSTS90121 | InvalidEmptyRequest - 無効な空の要求です。 |
| AADSTS90123 | IdentityProviderAccessDenied - ID または要求の発行プロバイダーが要求を拒否したため、トークンを発行できません。 |
| AADSTS90124 | V1ResourceV2GlobalEndpointNotSupported - リソースは、`/common` または `/consumers` エンドポイント経由でサポートされていません。 `/organizations` またはテナント固有のエンドポイントを使用してください。 |
| AADSTS90125 | DebugModeEnrollTenantNotFound - ユーザーはシステムに存在しません。 ユーザー名を正しく入力したか確認してください。 |
| AADSTS90126 | DebugModeEnrollTenantNotInferred - このエンドポイントではこのユーザーの種類はサポートされていません。 システムは、ユーザー名からユーザーのテナントを推論できません。 |
| AADSTS90130 | NonConvergedAppV2GlobalEndpointNotSupported - アプリケーションは、`/common` または `/consumers` エンドポイント経由でサポートされていません。 `/organizations` またはテナント固有のエンドポイントを使用してください。 |
| AADSTS120000 | 現在のパスワードが正しくありません（パスワード変更） |
| AADSTS120002 | PasswordChangeInvalidNewPasswordWeak |
| AADSTS120003 | PasswordChangeInvalidNewPasswordContainsMemberName |
| AADSTS120004 | PasswordChangeOnPremComplexity |
| AADSTS120005 | PasswordChangeOnPremSuccessCloudFail |
| AADSTS120008 | PasswordChangeAsyncJobStateTerminated - 再試行できないエラーが発生しました。 |
| AADSTS120011 | PasswordChangeAsyncUpnInferenceFailed |
| AADSTS120012 | パスワード変更はオンプレミス環境で行う必要があります。 |
| AADSTS120013 | パスワード変更オンプレミス接続障害 |
| AADSTS120014 | PasswordChangeOnPremUserAccountLockedOutOrDisabled |
| AADSTS120015 | PasswordChangeADAdminActionRequired |
| AADSTS120016 | SSPR によるパスワード変更でユーザーが見つかりませんでした |
| AADSTS120018 | PasswordChangePasswordDoesnotComplyFuzzyPolicy |
| AADSTS120020 | パスワード変更失敗 |
| AADSTS120021 | PartnerService Sspr内部サービスエラー |
| AADSTS130004 | NgcKeyNotFound - ユーザー プリンシパルには、構成された NGC ID キーがありません。 |
| AADSTS130005 | NgcInvalidSignature - NGC キー署名の検証に失敗しました。 |
| AADSTS130006 | NgcTransportKeyNotFound - NGC トランスポート キーがデバイスに構成されていません。 |
| AADSTS130007 | NgcDeviceIsDisabled - デバイスは無効になっています。 |
| AADSTS130008 | NgcDeviceIsNotFound - NGC キーが参照しているデバイスが見つかりませんでした。 |
| AADSTS135010 | キーが見つかりません |
| AADSTS135011 | 認証中に使用されるデバイスは無効になります。 |
| AADSTS140000 | InvalidRequestNonce - 要求の nonce が指定されていません。 |
| AADSTS140001 | InvalidSessionKey - セッション キーが無効です。 |
| AADSTS165004 | 実際のメッセージの内容はランタイム固有です。 詳細については、応答の例外メッセージを参照してください。 |
| AADSTS165900 | InvalidApiRequest - 無効な要求です。 |
| エラーコード: AADSTS220450 | UnsupportedAndroidWebViewVersion - Chrome WebView バージョンがサポートされていません。 |
| AADSTS220501 | InvalidCrlDownload |
| AADSTS221000 | DeviceOnlyTokensNotSupportedByResource - リソースは、デバイス専用のトークンを受け入れるように構成されていません。 |
| AADSTS240001 | BulkAADJTokenUnauthorized - ユーザーは、Microsoft Entra ID にデバイスを登録する権限がありません。 |
| AADSTS240002 | RequiredClaimIsMissing - id\_token を `urn:ietf:params:oauth:grant-type:jwt-bearer` 許可として使用できません。 |
| AADSTS240003 | エンドポイント呼び出しの承認によって予期しない結果が発生しました。 |
| AADSTS240004 | 承認コードが承認エンドポイント呼び出しから受信されない。 エラー: {errorInfo}。 |
| AADSTS501621 | ClaimsTransformationTimeoutRegularExpressionTimeout - 要求変換の正規表現置換がタイムアウトしました。これは、このアプリケーションに対して構成された正規表現が複雑すぎる可能性を示しています。 要求を再試行すると成功する場合があります。 それ以外の場合は、管理者に問い合わせて構成を修正してください。 |
| AADSTS530032 | BlockedByConditionalAccessOnSecurityPolicy - テナント管理者が、この要求をブロックするセキュリティ ポリシーを設定しています。 テナント レベルで定義されているセキュリティ ポリシーを確認し、ご自身の要求がポリシーの要件を満たしているかどうか判断してください。 |
| AADSTS700016 | UnauthorizedClient\_DoesNotMatchRequest - ディレクトリまたはテナントにアプリケーションが見つかりませんでした。 このエラーは、アプリケーションがテナントの管理者によってインストールされていない場合や、アプリケーションがテナント内のいずれのユーザーによっても同意されていない場合に発生することがあります。 アプリケーションの識別子の値を正しく構成していないか、または間違ったテナントに認証要求を送信した可能性があります。 |
| AADSTS700020 | InteractionRequired - アクセス許可には操作が必要です。 |
| AADSTS700022 | InvalidMultipleResourcesScope - 入力パラメーターのスコープに指定された値に複数のリソースが含まれているため無効です。 |
| AADSTS700023 | InvalidResourcelessScope - アクセス トークンを要求するときに、入力パラメーターのスコープに指定された値が無効です。 |
| AADSTS7000215 | 無効なクライアント シークレットが指定されています。 開発者エラー - アプリは、必要な認証パラメーターまたは正しい認証パラメーターを使用せずにサインインしようとしています。 |
| AADSTS7000218 | 要求本文には、次のパラメーターが含まれる必要があります: 'client\_assertion' または 'client\_secret'。 |
| AADSTS7000222 | InvalidClientSecretExpiredKeysProvided - 指定されたクライアント秘密鍵の有効期限が切れています。 アプリの新しいキーを作成するか、またはセキュリティを強化するために証明書資格情報を使用することを検討してください ([https://aka.ms/certCreds](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials))。 |
| AADSTS700229 | ForbiddenTokenType - Microsoft Entra 発行者向けのフェデレーション資格証明として使用できるのは、アプリ専用トークンのみです。 ユーザー委任アクセス トークン (ユーザー コンテキストからの要求を表す) ではなく、アプリ専用アクセス トークン (クライアント資格情報フロー中に生成) を使用してください。 |
| AADSTS700005 | InvalidGrantRedeemAgainstWrongTenant - 指定された承認コードは、他のテナントに対して使用することを目的にしているため、拒否されました。 OAuth2 承認コードは、それが取得されたときの同じテナント (必要に応じて /common または /{tenant-ID}) に対して引き換える必要があります。 |
| AADSTS1000000 | UserNotBoundError - Bind API では Microsoft Entra ユーザーも外部 IDP による認証が必要ですが、まだ行われていません。 |
| AADSTS1000002 | BindCompleteInterruptError - バインドは正常に完了しましたが、ユーザーに通知する必要があります。 |
| AADSTS100007 | Microsoft Entra Regional は、MSI、または Microsoft インフラストラクチャ テナント内の 1P アプリまたは 3P アプリの SN+I を使用した MSAL からの要求に対する認証のみをサポートします。 |
| AADSTS1000031 | 現時点では、アプリケーション {appDisplayName} にアクセスすることはできません。 管理者に問い合わせてください。 |
| AADSTS7000112 | UnauthorizedClientApplicationDisabled - アプリケーションが無効です。 |
| AADSTS7000114 | アプリケーション 'appIdentifier' には、アプリケーションの代理呼び出しを行うことが許可されていません。 |
| AADSTS7500529 | 値 SAMLId-Guid は有効な SAML ID ではありません- Microsoft Entra ID ではこの属性を使用して、返される応答の InResponseTo 属性が設定されます。 ID の 1 文字目に数字を使用することはできないので、一般的な方法としては、GUID の文字列表現の前に "ID" のような文字列を付加します。 たとえば、id6c1c178c166d486687be4aaf5e482730 は有効な ID です。 |
| AADSTS9002341 | V2Error: `invalid_grant` - ユーザーはシングル サインオン (SSO) を許可する必要があります。 このエラーは、ユーザーが SSO を実行するためにアプリケーションに必要なアクセス許可を付与していない場合に発生します。 必要なアクセス許可を付与するには、ユーザーを同意画面にリダイレクトする必要があります。 詳細については、 [このお知らせ](https://techcommunity.microsoft.com/t5/windows-it-pro-blog/upcoming-changes-to-windows-single-sign-on/ba-p/4008151) を参照してください。 |
| AADSTS901011 | NoEmailAddressCollectedFromExternalOidcIDP - 外部の OpenID Connect (OIDC) ID プロバイダーからは、メールアドレスが取得されませんでした。 これは通常、ユーザーがサインアップ時に [ **メールを非表示にする** ] を選択した場合に発生します。 |
| AADSTS901012 | EmailAddressCollectedFromExternalOidcIDPNotVerified - ID プロバイダーから検証済みのメールアドレスが取得されませんでした。 電子メール アドレスは、外部 OIDC ID プロバイダーからの ID トークンでは検証されません。 |
| AADSTS901014 | NoExternalIdentifierCollectedFromExternalOidcIDP - 外部識別子は、外部 OIDC ID プロバイダーからの ID トークンに存在しません。 |
| AADSTS650059 | アプリケーションがテナントで使用するように構成されていません。 アプリケーション プロパティ `AzureADMyOrg`に設定`signInAudience`値によって、テナントでの使用が制限されます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-microsoft-graph-app-manifest"} -->
## アプリ マニフェスト (Microsoft Graph 形式)を理解する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-microsoft-graph-app-manifest
- Summary: Microsoft Entra テナントでのアプリケーションの ID 構成を表す Microsoft Entra アプリ マニフェスト (Microsoft Graph 形式) について説明します。

アプリケーション マニフェストには、Microsoft ID プラットフォームにおけるアプリ登録のすべての属性とその値が含まれます。

Microsoft Graph アプリ マニフェストは、アプリの登録を表す JSON オブジェクトです。 これは、 [Microsoft Graph アプリケーション リソースの種類または Microsoft](https://learn.microsoft.com/ja-jp/graph/api/resources/application) Graph アプリ オブジェクト (アプリケーション オブジェクト) とも呼ばれます。 これには、アプリ登録のすべての属性とその値が含まれます。

[Microsoft Graph Get Application メソッド](https://learn.microsoft.com/ja-jp/graph/api/application-get)を使用して受け取るアプリケーション オブジェクトは、**Microsoft Entra 管理センター**の[アプリ登録マニフェスト](https://entra.microsoft.com) ページに表示されるのと同じ JSON オブジェクトです。

注

個人の Microsoft アカウント(MSA アカウント)に登録されたアプリは、追って通知があるまで、Microsoft Entra 管理センターで Azure AD Graph 形式のアプリ マニフェストを引き続き参照します。 詳細については、「 [Microsoft Entra アプリ マニフェスト (Azure AD Graph 形式)」](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest)を参照してください。

### Microsoft Graph アプリ マニフェストを構成する

Microsoft Graph アプリ マニフェストをプログラムで構成する場合は、 [Microsoft Graph API](https://learn.microsoft.com/ja-jp/graph/api/resources/application) または [Microsoft Graph PowerShell SDK](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.applications/?view=graph-powershell-1.0&preserve-view=true) を使用できます。

Microsoft Entra 管理センターを使用してアプリ マニフェストを構成することもできます。 ほとんどの属性は、 **アプリ登録**の UI 要素を使用して構成できます。 ただし、一部の属性は、[ **マニフェスト** ] ページでアプリ マニフェストを直接編集して構成する必要があります。

#### Microsoft Entra 管理センターでアプリマニフェストを構成する

Microsoft Graph アプリ マニフェストを構成するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com/)に、少なくとも[アプリケーション開発者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)としてサインインします。
2. **Entra ID**&gt;**App 登録に移動します**。
3. 構成するアプリを選択します。
4. アプリの **[概要** ] ページで、[ **マニフェスト** ] セクションを選択します。 Web ベースのマニフェスト エディターが開き、マニフェストを編集できます。 必要に応じて、[ **ダウンロード** ] を選択してマニフェストをローカルで編集し、[ **アップロード]** を使用してアプリケーションに再適用できます。

### マニフェスト リファレンス

ここでは、アプリケーション マニフェストで見られる属性について説明します。

#### id 属性

| 鍵 | 値の型 |
| --- | --- |
| 身分証明書 | 糸 |

このプロパティは、Microsoft Entra 管理センターではオブジェクト ID と呼ばれます。 これはディレクトリ内のアプリケーション オブジェクトの一意の識別子です。

この ID は、いずれかのプロトコル トランザクション内のアプリを識別するために使用される識別子ではありません。 これは、ディレクトリ クエリ内のオブジェクトを参照するために使用されます。

これは null 許容および読み取り専用の属性ではありません。

例:

```json
"id": "f7f9acfc-ae0c-4d6c-b489-0a81dc1652dd"
```

#### appId 属性

| 鍵 | 値の型 |
| --- | --- |
| アプリID | 糸 |

このプロパティは、Microsoft Entra 管理センターのアプリケーション (クライアント) ID と呼ばれます。 これはディレクトリ内のアプリケーション オブジェクトの一意の識別子です。

この ID は、いずれかのプロトコル トランザクション内のアプリを識別するために使用される識別子です。

これは null 許容および読み取り専用の属性ではありません。

例:

```json
"appId": "00001111-aaaa-2222-bbbb-3333cccc4444"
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
        "id": "968A844F-7A47-430C-9163-07AE7C31D407",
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

#### appRoles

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
        "id": "00001111-aaaa-2222-bbbb-3333cccc4444",
        "isEnabled": true,
        "value": "ReadOnly"
    }
]
```

#### groupMembershipClaims

| 鍵 | 値の型 |
| --- | --- |
| groupMembershipClaims | 糸 |

アプリが期待する、ユーザーまたは OAuth 2.0 アクセス トークンで発行される `groups` 要求を構成します。 この属性を設定するには、次のいずれかの有効な文字列値を使用します。

- `None`
- `SecurityGroup`(セキュリティ グループと Microsoft Entra ロールの場合)
- `ApplicationGroup` (このオプションには、アプリケーションに割り当てられているグループのみが含まれます)
- `DirectoryRole` (ユーザーがメンバーになっている Microsoft Entra ディレクトリ ロールを取得します)
- `All` (これは、サインイン ユーザーがメンバーになっているすべてのセキュリティ グループ、配布グループ、Microsoft Entra ディレクトリ ロールを取得します)。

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
"optionalClaims": {
    "idToken": [
        {
            "@odata.type": "microsoft.graph.optionalClaim"
        }
    ],
    "accessToken": [
        {
            "@odata.type": "microsoft.graph.optionalClaim"
        }
    ],
    "saml2Token": [
        {
            "@odata.type": "microsoft.graph.optionalClaim"
        }
    ]
}
```

#### identifierUris 属性

| 鍵 | 値の型 |
| --- | --- |
| identifierUris | 文字列配列 |

Microsoft Entra テナントまたは検証済みの顧客所有ドメイン内で Web アプリを一意に識別するユーザー定義 URI。 アプリケーションをリソース アプリとして使用する場合、リソースを一意に識別してアクセスするために、identifierUri 値が使用されます。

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
"identifierUris": "https://contoso.onmicrosoft.com/fc4d2d73-d05a-4a9b-85a8-4f2b3a5f38ed"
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

#### displayName 属性

| 鍵 | 値の型 |
| --- | --- |
| ディスプレイ名 | 糸 |

アプリの表示名。

例:

```json
"displayName": "MyRegisteredApp"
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

#### publisherDomain 属性

| 鍵 | 値の型 |
| --- | --- |
| publisherDomain | 糸 |

アプリケーションの確認された発行元のドメイン。 読み取り専用です。 アプリ登録の発行元ドメインを編集するには、「アプリの [発行元ドメインを構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-configure-publisher-domain)」に記載されている手順に従ってください。

例:

```json
"publisherDomain": "{tenant}.onmicrosoft.com"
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

#### isFallbackPublicClient 属性

| 鍵 | 値の型 |
| --- | --- |
| isFallbackPublicClient | ブール値 |

モバイル デバイスで実行されているインストール済みアプリケーションなど、フォールバック アプリケーション タイプをパブリック クライアントとして指定します。 デフォルト値は false で、フォールバック アプリケーション タイプが Web アプリなどの機密クライアントであることを示します Microsoft Entra ID がクライアント アプリケーションの種類を判断できない特定のシナリオがあります。 たとえば、ROPC フローでは、リダイレクト URI を指定せずに構成されます。 そのような場合、Microsoft Entra ID では、このプロパティの値に基づいて、アプリケーションの種類を解釈します。

例:

```json
"isFallbackPublicClient": "false"
```

#### info 属性

| 鍵 | 値の型 |
| --- | --- |
| 情報 | [informationalUrl](https://learn.microsoft.com/ja-jp/graph/api/resources/informationalurl) |

アプリのマーケティング、サポート、サービス条件、プライバシーに関する声明、ロゴ URL など、アプリケーションの基本的なプロファイル情報を指定します。

以下の点に注意してください。

- "logoUrl" は読み取り専用プロパティです。 アプリ マニフェストでは編集できません。 目的のアプリ登録の [ブランドとプロパティ] ページに移動し、[新しいロゴのアップロード] を使用して新しいロゴをアップロードします。
- サービス利用規約とプライバシーに関する声明は、ユーザーの同意エクスペリエンスからユーザーに提示されます。 詳細については、「方法: [登録済みの Microsoft Entra アプリのサービス利用規約とプライバシーに関する声明を追加する](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/howto-add-terms-of-service-privacy-statement)」を参照してください。

例:

```json
"info": {
    "termsOfService": "https://MyRegisteredApp/termsofservice",
    "support": "https://MyRegisteredApp/support",
    "privacy": "https://MyRegisteredApp/privacystatement",
    "marketing": "https://MyRegisteredApp/marketing",
    "logoUrl": "https://MyRegisteredApp/logoUrl",
}
```

#### api の属性

| 鍵 | 値の型 |
| --- | --- |
| API (エーピーアイ) | [apiApplication リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/apiapplication) |

Web API を実装するアプリケーションの設定を指定します。 これには、次の 5 つのプロパティが含まれます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| acceptMappedClaims | ブール値 | true に設定すると、アプリケーションはカスタム署名キーを指定せずに要求マッピングを使用できます トークンを受信するアプリケーションは、クレーム値が Microsoft Entra ID によって正式に発行され、改ざんできないという事実に依存しています。 ただし、クレームマッピング ポリシーによってトークンの内容を変更すると、この前提は通用しなくなります。 悪意のある目的で作成されたクレームマッピング ポリシーからアプリケーションを保護するため、アプリケーションでは、クレームマッピング ポリシーの作成者がトークンを変更したことを、明示的に確認する必要があります。 警告: マルチテナント アプリでは acceptMappedClaims プロパティを true に設定しないでください。悪意のある者がアプリのクレームマッピング ポリシーを作成することを許可してしまう場合があります。 |
| knownClientApplications | コレクション | クライアント アプリとカスタム Web API アプリの 2 つの部分を含むソリューションがある場合に、同意をバンドルするために使用されます。 この値にクライアント アプリの appID を設定すると、ユーザーは、クライアント アプリに 1 回同意するだけで済みます。 Microsoft Entra ID は、クライアントへの同意が Web API への暗黙的な同意を示し、API の両方のサービス プリンシパルを同時に自動的にプロビジョニングすることを認識します。 クライアントと Web API アプリの両方が同じテナントに登録されている必要があります。 |
| oauth2PermissionScopes | permissionScope コレクション | このアプリケーション登録で提供される Web API によって公開される、委任されたアクセス許可の定義です これらの委任されたアクセス許可は、クライアント アプリケーションによって要求される場合があり、同意時にユーザーまたは管理者によって付与される場合があります。 委任されたアクセス許可は、OAuth 2.0 スコープと呼ばれることもあります。 |
| preAuthorizedApplications | preAuthorizedApplication コレクション | このアプリケーションの API へのアクセスが、委任された特定のアクセス許可で事前に承認されているクライアント アプリケーションの一覧を表示します ユーザーは、(指定されたアクセス許可に対して) 事前認証されたアプリケーションに同意する必要はありません。 ただし、preAuthorizedApplications に記載されていないその他のアクセス許可 (増分同意などを通じて要求) には、ユーザーの同意が必要です。 |
| requestedAccessTokenVersion | Int32 | このリソースで予期されるアクセス トークンのバージョンを指定します。 これにより、アクセス トークンを要求するために使用されたエンドポイントまたはクライアントとは関係なく、生成される JWT のバージョンと形式が変更されます。 使用されるエンドポイント (v1.0 または v2.0) はクライアントによって選択され、id\_token のバージョンにのみ影響します。 リソースでは、サポートされているアクセス トークン形式を示すように *requestedAccessTokenVersion* を明示的に構成する必要があります。 *requestedAccessTokenVersion* に指定できる値は、1、2、または null です。 値が null の場合の既定値は 1 で、v1.0 のエンドポイントに対応します。 アプリケーションの **signInAudience** が AzureADandPersonalMicrosoftAccount または PersonalMicrosoftAccount として構成されている場合、このプロパティの値は 2 である必要があります。 |

例:

```json
"api": {
    "acceptMappedClaims": true,
    "knownClientApplications": [
        "f7f9acfc-ae0c-4d6c-b489-0a81dc1652dd"
    ],
    "oauth2PermissionScopes": [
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
    ],
    "preAuthorizedApplications": [
        {
            "appId": "00001111-aaaa-2222-bbbb-3333cccc4444",
            "permissionIds": [
                "8748f7db-21fe-4c83-8ab5-53033933c8f1"
            ]
        }
    ],

    "requestedAccessTokenVersion": 2
}
```

#### web 属性

| 鍵 | 値の型 |
| --- | --- |
| Web | [webApplication リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/webapplication) |

Web アプリケーションの設定を指定します。 これには 4 つのプロパティが含まれます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| homePageUrl | 糸 | アプリケーションのホーム ページまたはランディング ページ |
| implicitGrantSettings | [implicitGrantSettings](https://learn.microsoft.com/ja-jp/graph/api/resources/implicitgrantsettings) | この Web アプリケーションが OAuth 2.0 暗黙的フローを使用してトークンを要求できるかどうかを指定します |
| logoutUrl | 糸 | Microsoft の承認サービスが [、フロント チャネル](https://openid.net/specs/openid-connect-frontchannel-1_0.html)、 [バック](https://openid.net/specs/openid-connect-backchannel-1_0.html) チャネル、または SAML サインアウト プロトコルを使用してユーザーをサインアウトするために使用する URL を指定します。 |
| redirectUris | 文字列コレクション | サインインに必要なユーザー トークンの送信先である URL、または Web プラットフォームで OAuth 2.0 の認証コードとアクセス トークンの送信先であるリダイレクト URL を指定しますサ。 |

例:

```json
"web": {
    "homePageUrl": "String",
    "implicitGrantSettings": {
        "enableIdTokenIssuance": "Boolean",
        "enableAccessTokenIssuance": "Boolean"
    },
    "logoutUrl": "String",
    "redirectUris": [
        "String"
    ]
}
```

#### spa 属性

| 鍵 | 値の型 |
| --- | --- |
| SPA | [spaApplication リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/spaapplication) |

承認コードとアクセス トークンのサインアウト URL やリダイレクト URI など、シングルページ アプリケーションの設定を指定します。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| redirectUris | 文字列コレクション | サインインに必要なユーザー トークンの送信先である URL、または OAuth 2.0 の認証コードとアクセス トークンの送信先であるリダイレクト URL を指定します。 |

例:

```json
"spa": {
    "redirectUris": [
        "String"
    ]
}
```

#### publicClient 属性

| 鍵 | 値の型 |
| --- | --- |
| publicClient | [publicClientApplication リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/publicclientapplication) |

web 以外のアプリまたは非 Web API の設定を指定します (たとえば、iOS、Android、モバイル、またはデスクトップ デバイスで実行されているインストール済みアプリケーションなどの他のパブリック クライアント)。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| redirectUris | 文字列コレクション | サインインに必要なユーザー トークンの送信先である URL、または OAuth 2.0 の認証コードとアクセス トークンの送信先であるリダイレクト URL を指定します。 |

例:

```json
"publicClient": {
    "redirectUris": [
        "String"
    ]
}
```

### 一般的な問題

#### マニフェストの制限

個々のコレクションにも制限があります。 アプリ ロールと公開された委任されたアクセス許可スコープは、集計マニフェストの制限とは別に、既定の制限である 700 個のアクセス許可定義を共有します。 「 [アプリ ロールの制限」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps#app-role-limits)参照してください。

アプリケーション マニフェストには、appRoles、keyCredentials、knownClientApplications、identifierUris、redirectUris、requiredResourceAccess、oauth2PermissionScopes など複数の属性があり、コレクションと呼ばれています。 任意のアプリケーションの完全なアプリケーション マニフェスト内では、すべてのコレクションを組み合わせたときのエントリの合計数は 1200 個に制限されています。 アプリケーション マニフェストで 100 個のappRoles を以前に指定した場合、マニフェストを構成する他の組み合わされたコレクション全体で使用できるエントリ数は残りの 1,100 個です。

注

アプリケーション マニフェストに 1,200 を超えるエントリを追加しようとすると、 **"アプリケーション xxxxxx の更新に失敗しました。エラーの詳細: マニフェストのサイズが制限を超えています。値の数を減らして、要求を再試行してください。**

#### Azure AD Graph 形式から Microsoft Graph 形式へのマニフェスト移行のトラブルシューティング

以前にダウンロードしたアプリ マニフェストを Azure AD Graph 形式でアップロードすると、次のエラーが発生することがあります。

##### {app name} アプリケーションを更新できませんでした。 エラーの詳細: 無効なプロパティ '{property name}'。\*\*

これは、Azure AD Graph から Microsoft Graph アプリ マニフェストへの移行が原因である可能性があります。 まず、アプリ マニフェストが [Azure AD Graph 形式](https://learn.microsoft.com/ja-jp/entra/identity-platform/azure-active-directory-graph-app-manifest-deprecation#how-do-i-tell-the-format-of-my-app-manifest)であるかどうかを確認する必要があります。 その場合は、 [アプリ マニフェストを Microsoft Graph 形式に変換する](https://learn.microsoft.com/ja-jp/entra/identity-platform/azure-active-directory-graph-app-manifest-deprecation#convert-an-app-manifest-in-azure-ad-graph-format-to-microsoft-graph-format)必要があります。

trustedCertificateSubjects 属性が見つからない

これは Microsoft 内部プロパティです。 ポータルには、v1.0 バージョンの MS Graph アプリ マニフェストが表示されますが、このプロパティは MS Graph アプリ マニフェストのベータ 版にのみ存在します。 Entra ポータルで Azure AD Graph アプリ マニフェストを使用して、このプロパティの編集を続けてください。 Azure AD Graph アプリ マニフェストを非推奨にする前に、Entra ポータルで MS Graph アプリ マニフェストのベータ版を公開します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-msa-server-side-api"} -->
## Microsoft アカウント (MSA) サーバー側 API リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-msa-server-side-api
- Summary: Microsoft Authentication Library (MSAL) と Microsoft アカウント (MSA) サーバー側 API の理解と使用のための包括的なガイド。

Microsoft アカウント (MSA) は、ユーザーが単一の資格情報セットを使用して Web サイト、アプリケーション、サービスにログインできるようにするシングル サインオン Web サービスです。 Microsoft アカウント (MSA) サーバー側 API には、認証プロセスをカスタマイズして、ユーザー エクスペリエンスを強化するために使用できるさまざまなパラメータが用意されています。

これらのパラメータは、Windows プラットフォーム上の MSAL で使用できるため、Microsoft アカウントを介してサインインするユーザーとシームレスに統合する Windows アプリケーションの開発が容易になります。

### MSA サーバー側 API

これらは、`login.microsoftonline.com` という形式で、URL パラメータとして `login.live.com` または `login.microsoftonline.com?parametername=value` に渡されます。

| パラメーター | 値 | メモ |
| --- | --- | --- |
| `ImplicitAssociate` | 0/1 | 1 に設定すると、ユーザーがサインインに使用する Microsoft アカウント (MSA) は、ユーザーの確認を必要とせずに、Windows 上のアプリケーションに自動的にリンクされます。 **注:** これにより、ユーザーのシングル サインオン (SSO) は有効になりません。 |
| `LoginHint` | ユーザー名 | 既に指定されている (たとえば、更新トークンを使用して) 場合を除き、サインイン時にユーザー名を事前入力します。 ユーザーは、必要に応じて、この事前入力されたユーザー名を変更できます。 |
| `cobrandid` | コブランディング GUID | このパラメータは、サインイン ユーザー エクスペリエンスにコブランディングを適用します。 コブランディングを使用すると、アプリのロゴ、背景画像、サブタイトル テキスト、説明テキスト、ボタンの色などの要素をカスタマイズできます。 アプリケーションを Microsoft アカウントのサインインと統合しており、サインイン スクリーンをカスタマイズする場合は、Microsoft サポートにお問い合わせください。 |
| `client_flight` | 糸 | `client_flight` は、サインイン プロセスの完了時にアプリケーションに返されるパススルー パラメータです。 このパラメータの値はテレメトリ ストリームにログされ、認証要求を関連付けるためにアプリケーションによって使用されます。 これは、すべてのアプリケーションがこのテレメトリ ストリームにアクセスできるわけではない場合でも、サインイン要求の関連付けに役立ちます。 Office Union や Teams などのアプリケーションは、このパラメータの代表的なユーザーです。 |
| `lw` | 0/1 | **注: この機能は非推奨です。** ライトウェイト サインアップを有効にします。 有効にした場合、ユーザーの地域に適用される法律で義務付けられている場合を除き、認証フローを通じてサインアップするユーザーは、名、姓、国/地域、生年月日を入力する必要はありません。 |
| `fl` | `phone2`,`email`,`wld`,`wld2`,`easi`,`easi2` | **注: この機能は非推奨です。** このパラメータは、サインアップ プロセス中に指定されるユーザー名オプションを制御します:`phone` – ユーザー名を電話番号に制限します、`phone2` – 既定値は電話番号に設定されていますが、他のオプションを使用できます、`email` – ユーザー名をメール (Outlook または EASI) に制限します、`wld` – ユーザー名を Outlook に制限します、–`wld2` 既定値は Outlook ですが、電話など、その他のオプションを使用できます、`easi` – ユーザー名を EASI に制限します、–`easi2` 既定値は EASI ですが、電話など、その他のオプションを使用できます。 |
| `nopa` | 0/1/2 | **注: この機能は非推奨です。** パスワードレス サインアップを有効にします。 値 1 を指定すると、パスワードなしでサインアップできますが、30 日後にパスワードの作成が強制されます。 値 2 を指定すると、パスワードなしで無期限にサインアップできます。 値 2 を使用するには、手動プロセスを使用してアプリを許可リストに追加する必要があります。 |
| `coa` | 0/1 | **注: この機能は非推奨です。** ユーザーの電話番号にコードを送信して、パスワードレス サインインを有効にします。 値 1 を使用するには、手動プロセスを使用してアプリを許可リストに追加する必要があります。 |
| `signup` | 0/1 | [サインイン] ページではなく、[アカウントの作成] ページ内で認証フローを開始します。 |
| `fluent` | 0/1 | **注: この機能は非推奨です。** サインイン フローで新しい *Fluent* ルック アンド フィールを有効にします。 値 1 を使用するには、手動プロセスを使用してアプリを許可リストに追加する必要があります。 |
| `api-version` | “”/”2.0” | `2.0` に設定した場合、このパラメータを使用すると、指定されたアプリ ID がこれを許可するように構成されている場合、clientid は Windows 呼び出しアプリによって登録されたものとは異なるアプリ ID を指定できます。 |
| `Clientid/client_id` | `app ID` | 認証フローを呼び出すアプリのアプリ ID。 |
| `Client_uiflow` | `new_account` | [AccountsSettingsPane](https://learn.microsoft.com/ja-jp/uwp/api/windows.ui.applicationsettings.accountssettingspane) を呼び出さずに、アプリで新しいアカウントを追加できるようにします。 ForceAuthentication プロンプトの種類も渡す必要があります。 [ForceAuthentication](https://learn.microsoft.com/ja-jp/uwp/api/windows.security.authentication.web.core.webtokenrequestprompttype) プロンプトの種類も渡す必要があります。 |

### MSA 承認トークン パラメータ

| パラメーター | 値 | メモ |
| --- | --- | --- |
| `scope` | 糸 | 承認およびトークン エンドポイントでクライアントによって要求されるアクセス許可の範囲を定義します。 |
| `claims` | 糸 | クライアント アプリケーションによって要求される省略可能な要求を指定します。 |
| `response_type` | 糸 | 承認プロセス フローを指定する OAuth 2.0 応答の種類の値を指定します。これには、それぞれのエンドポイントから返されるパラメータも含まれます。 |
| `phone` | 糸 | ホスト デバイスにリンクされている書式設定された電話番号のコンマ区切りの一覧を指定します。 |
| `qrcode_uri` | 糸 | 認証されたセッションを転送するための QR コード生成の要求では、この URL は QR コードに埋め込まれます。 |
| `Ttv` | 1/2 | 未定 |
| `qrcode_state` | 糸 | QR コード作成要求では、この状態パラメータは、QR コード内に表示される URL に組み込まれます。 |
| `Child_client_id` | 糸 | 二重ブローカー フロー内の子クライアント アプリ ID。 |
| `child_redirect_uri` | 糸 | 二重ブローカー フローで使用される子クライアント アプリのリダイレクト URI。 |
| `safe_rollout` | 糸 | 要求に適用される安全なロールアウト計画を指定するために使用されるパラメータ。 アプリの所有者がアプリ構成の変更をロールアウトしていて、安全な展開のために変更を徐々に適用したい場合に便利です。 |
| `additional_scope` | 糸 | 認証サービスが 1 つの要求で追加の同意を収集できるように、追加のスコープを指定します。 これにより、クライアント アプリは、今後別のスコープを要求するときに、同意の中断を回避できます。 |
| `x-client-info` | I/O | 値が 1.0 の場合、Client\_info トークンが返されます。 |
| `challenge` | 糸 | 最初はリソース アプリによって提供され、変更されることなくクライアント アプリによって MSA サーバーに転送されます。 |
| `max_age` | 整数型 | 最大認証期間。 エンド ユーザーが最後に MSA によってアクティブに認証されてから許容される経過時間を秒単位で指定します。 |
| `mfa_max_age` | 整数型 | ユーザーが MSA で多要素認証を最後に通過してから許容される経過時間を秒単位で指定します。 |
| `acr_values` | 糸 | 要求された認証コンテキスト クラス参照の値。 承認サーバーがこの認証要求の処理に使用するように要求されている acr 値を指定するスペース区切りの文字列。値は優先度順に表示されます。 実行された認証によって満たされた認証コンテキスト クラスが、acr 要求値として返されます。 |
| `redirect_uri` | 糸 | 応答が送信されるリダイレクト URI。 この URI は、MSA に事前登録されているクライアントのリダイレクト URI 値の 1 つと完全に一致する必要があります。 |
| `state` | 糸 | 要求とコールバックの間の状態を維持するために使用される不透明な値。 |
| `oauth2_response` | 1 | 1 に等しい場合、ws-trust 応答が OAuth 応答形式に従う必要があることを意味します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-native-authentication"} -->
## ネイティブ認証 API V2 リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication
- Summary: ネイティブ認証 API を使用して、承認、資格情報チャレンジ、トークン取得、応答処理、診断を実装します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

ネイティブ認証 API は、Microsoft Entra 外部 ID外部テナントで応答ドリブン フローを使用します。 承認を開始し、返された認証操作を完了し、承認を再開し、承認コードをトークンと交換します。 このリファレンスでは、共有操作を定義します。体験固有の参照では、サインインの検出、サインアップ属性、およびパスワードのリセットを定義します。

既存の V1 統合の場合は、 [V1 API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1)を使用します。 パッケージのバージョン、移行要件、SDK 統合の詳細については、 [V1 から V2 への](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-migrate-native-authentication-v1-v2) 移行に関するページを参照してください。

### Prerequisites

- 外部テナントと、パブリック クライアントとネイティブ認証フロー用に構成されたアプリケーション。 アプリケーション [の構成を](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)参照してください。
- アプリケーションに関連付けられているユーザー フロー。
- SPA などのブラウザー ベースのアプリの場合、サービス API 呼び出し用に構成されたテナント検証済みのカスタム URL ドメイン。
- API へのアクセスを要求した場合に、ターゲット リソースに必要な委任されたアクセス許可と同意。
- 埋め込みネイティブ認証と BYO UX Web サイトを使用する SPA の場合、 ブラウザー プロキシの要件を実装するプロキシまたはエッジ ポリシー。

### 操作と権限

例では、 `https://{custom_domain}/{tenant}`を使用します。ここで、 `custom_domain` は `login.contoso.com`などのテナント検証済み認証ドメインであり、 `tenant` はそのディレクトリ (テナント) ID (GUID) です。 `client_id` はアプリケーション (クライアント) ID です。 これらの例では、承認チャレンジやトークン交換など、すべてのサービス API 呼び出し URL でこのカスタム ドメインが使用されます。

Native Authentication API V2 では、クロスサイト 要求フォージェリ (CSRF) から保護するために、SPA などのブラウザー ベースのアプリのテナント検証カスタム ドメインが必要です。 ネイティブ HTTP トランスポートを使用する iOS アプリや Android アプリなどのブラウザー以外のクライアントでは、カスタム ドメインは必要ありません。 埋め込みブラウザーまたは Web ビューは、ネイティブ HTTP トランスポートではありません。 BYO UX は引き続きブラウザー ベースであり、テナント検証済みのカスタム ドメインが必要です。 [API 機関の構成を](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app#configure-the-api-authority)参照してください。

最初の承認要求とトークン交換を除き、現在の応答によってアドバタイズされた URL を使用します。 メソッド ID は不透明です。 構成された機関の配信元に対する相対リンクを解決し、宛先を検証し、返されたパスとクエリを変更せずに保持します。

以下の承認の開始、再開、およびコード交換では、埋め込みネイティブ認証について説明します。 BYO UX ページは、代わりにブラウザーのハンドオフを使用し、共有ネイティブ対話操作に関する終了リンクを返します。 その BYO UX トランザクション内で `/authorize-challenge` を開始または再開しないでください。

| Operation | Method | パスまたはリンク |
| --- | --- | --- |
| **承認を開始する** | `POST` | `/{tenant}/oauth2/v2.0/authorize-challenge` |
| **承認の再開** | `POST` | リンク `continue` 返されました。 |
| **[サインインを開始する](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-sign-in)** | `POST` | 返された `sign_in` リンク。例では `/{tenant}/api/v2.0/signin/start`を使用します。 |
| **[サインアップの開始](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-sign-up)** | `POST` | 返された `sign_up` リンク。例では `/{tenant}/api/v2.0/signup/start`を使用します。 |
| **サインアップ属性を送信する** | `POST` | リンク `submitAttributes` 返されました。 |
| **[パスワードのリセットを開始する](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-password-reset)** | `POST` | パスワードのリセット リンクが返されました。例では、 `/{tenant}/api/v2.0/resetpassword/start`を使用します。 |
| **インライン パスワード リセットを開始する** | `POST` | パスワード メソッドから返された `recover` リンク。 |
| **認証方法を登録する** | `POST` | 選択したメソッドから返された `enroll` リンク。 |
| **認証方法をアクティブ化する** | `POST` | リンク `activate` 返されました。 |
| **チャレンジまたは再送信** | `POST` | `challenge`または`resend`リンクが返されます。 |
| **資格情報を確認する** | `POST` | リンク `verify` 返されました。 |
| **パスワードを更新する** | `PUT` | リンク `update` 返されました。 |
| **パスワードの更新をポーリングする** | `POST` | リンク `poll` 返されました。 |
| **承認コードをExchangeする** | `POST` | `/{tenant}/oauth2/v2.0/token` |

ネイティブの例では、 `/api/v2.0`を使用します。OAuth 操作では、 `/oauth2/v2.0`が使用されます。 これらの機関の例では、テナント GUID を使用します。 パス、バージョン、またはクエリ パラメーターを書き換えずに、返されたリンクに従います。

#### Headers

OAuth とネイティブ認証操作では、異なる本文エンコードが使用されます。

| 表題 | Use |
| --- | --- |
| **`Content-Type: application/x-www-form-urlencoded`** | 承認チャレンジとトークン要求に必要です。 |
| **`Content-Type: application/json`** | ネイティブ認証要求本文に必要です。 |
| **`Accept: application/hal+json`** | ネイティブ認証要求に推奨されます。 |
| **`client-request-id: {guid}`** | 推奨。 フローを開始するときに 1 つの GUID を生成し、そのフロー内の要求に再利用し、診断用に保持します。 |

#### ブラウザー プロキシの要件

これらの要件は、埋め込みネイティブ認証と BYO UX Web サイトを使用した SPA からのブラウザー API 呼び出しに適用されます。 ネイティブ HTTP トランスポートを使用する Android アプリと iOS アプリでは、CORS 構成や CORS プロキシは必要ありません。

ネイティブ認証ルートは `OPTIONS`を処理しますが、 `Access-Control-Allow-Origin`経由でブラウザーの配信元アクセス権を付与しないでください。 したがって、クロスオリジン ブラウザーの統合には、次のプロキシまたはエッジ構成が必要です。

- サービスの正常なプレフライト応答を転送し、構成済みのブラウザー配信元ポリシーを適用します。
- `*`ではなく、許可されている正確な原点の`Access-Control-Allow-Origin`を返します。
- 操作に必要な `POST` または `PUT` メソッド、および統合で使用される要求ヘッダーを許可します。
- 認証応答をキャッシュせずに、要求本文、応答状態コード、コンテンツ タイプ、トランザクション リンクを保持します。
- 承認、ネイティブ操作、トークン交換の間で、配信元とルーティングを一貫して処理します。
- `Retry-After`を含む再試行ガイダンスを保持し、必要に応じブラウザー コードに公開します。

開発のためのブラウザー境界と[ローカル プロキシ構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-local)の[ネイティブ認証 CORS の概念](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-cors)を参照してください。

### 継続トークン

継続トークンは、現在のステージでの認証トランザクションを表します。 テナント、クライアント、シナリオ、およびアクションにバインドされます。

| メッセージ形式 | Field |
| --- | --- |
| **OAuth** | `continuation_token` |
| **ネイティブ認証 API** | `continuationToken` |

同じ応答で識別される操作で現在のトークンのみを使用します。 アクティブなトランザクションを超えて解析、変更、ログ記録、または永続化しないでください。 応答で置換が提供されたら、以前のトークンの使用を停止します。 トークンを別のユーザーや体験に移動しないでください。 有効期限が切れ、承認を再開します。

文書化されている既定の有効性は、個々の継続トークンに対して 10 分です。 サービスの応答に従って有効期限を処理します。新しいトークンは、体験全体を拡張する保証ではありません。 トークンとワンタイム パスコードには、個別の有効期間があります。 承認コードは有効期間が短く、単一使用です。トークン応答の `expires_in` を承認コードの有効期間として解釈しないでください。

### 応答モデル

ネイティブ対話操作が成功すると、HAL JSON が返されます。 次のアクションは、同じエンドポイントへの連続する呼び出しでも異なる場合があります。 フィールドは応答に固有です。たとえば、リダイレクトには `state`のみを含めることができます。

| メンバー | Purpose |
| --- | --- |
| **`continuationToken`** | 次に許可される要求のトークン (含まれている場合)。 |
| **`state`** | 現在のトランザクションの状態。 |
| **`action`** | `interactionRequired`応答に必要な操作。 |
| **`_links`** | 許可された操作の URL。 |
| **`_embedded`** | 使用可能なメソッドを含む関連リソース。 |

[フローの概念](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-flow#the-current-response-is-the-control-model)では、状態とアクションについて説明します。 `interactionRequired`の場合は、許可された操作を使用して、返されたアクションを処理します。 `continue`の場合は、返されたリンクを使用して承認を再開します。 個々の操作の `completed` 状態では、トークンが発行されたことは確認されません。

続行できないネイティブ トランザクションは、次を返すことができます。

```json
{
  "state": "redirect"
}
```

この応答では、継続トークン、リンク、またはブラウザーのハンドオフ URL は提供されません。 ネイティブ要求を停止し、個別に構成されたブラウザーのサインインまたは明確なエラーを提供します。 ブラウザーのサインインによって認証が再開されます。ネイティブの進行状況は再開されません。

#### アカウント選択アクション

Note

アカウントの選択は埋め込みネイティブ認証には関係なく、BYO UX セルフホステッド ページではまだサポートされていません。

`disambiguate` は、 `state: interactionRequired`でアカウントの選択を識別します。

#### リンク関係

シークレットを転送する前に、最新の応答からのリンクを使用し、権限を検証します。

| リレーション | Purpose |
| --- | --- |
| **`self`** | 現在のリソースまたは操作。 |
| **`discover`** | サインイン識別子を送信します。 |
| **`challenge`** | 選択したメソッドのチャレンジを開始します。 |
| **`verify`** | パスワードまたはワンタイム パスコードを確認します。 |
| **`resend`** | 別のワンタイム パスコードを要求します。 |
| **`submitAttributes`** | 要求されたサインアップ値を送信します。 |
| **`recover`** | アクティブなサインイン トランザクション内でパスワードの回復を開始します。 |
| **`enroll`** | アドバタイズされた認証方法の登録を開始します。 |
| **`activate`** | 登録済みメソッドのコードを確認します。 |
| **`update`** | 代替パスワードを送信します。 |
| **`poll`** | 非同期更新を確認します。 |
| **`continue`** | OAuth 承認を再開します。 |

このアクションは、Bring Your Own UX (BYO UX) アカウントの選択に関連します。 埋め込みネイティブ認証統合では使用されず、セルフホステッド BYO UX ページでのアカウントの選択は現在サポートされていません。

BYO UX 統合が、承認要求で `login_hint` または `prompt=login` を送信して推奨される回避策に従っている場合、アカウントの選択を導入しても、既存の UX が中断されたり中断されたりすることはありません。

アクション ペイロードは、既存の BYO UX ブラウザーハンドオフの `initialResponse` の一部であり、次のものが含まれます。

- `state: interactionRequired`、 `action: disambiguate`、保留中の選択の `continuationToken` 。
- 提供された各アカウントとサポートされているリンクに関する情報を含む `_embedded.user` 配列。 アクティブなアカウントには、アカウント固有の `_links.resume` URL があります。
- 非アクティブなアカウントの応答レベルの `_links.discover` URL または **別のアカウントを使用**します。

#### 認証方法のリソース

既存の資格情報メソッドの選択では、 `_embedded.methods`が使用されます。 サービスでは、1 つの方法を選択することもできます。 既存の資格情報には、不透明な`id`、`password`、`email`、`sms`などの`type`、および許可される操作のリンクがあります。 マスクされた `hint` は、完全に公開せずに宛先を識別します。 `isPreferred` はオプションの基本設定メタデータです。 登録の選択肢には個別の表現があり、既存の資格情報 ID は必要ありません。

```json
{
  "_embedded": {
    "methods": [
      {
        "id": "{id}",
        "type": "email",
        "hint": "u***@contoso.com",
        "isPreferred": true,
        "_links": {
          "challenge": {
            "href": "/{tenant}/api/v2.0/auth/methods/email/{id}/challenge"
          },
          "verify": {
            "href": "/{tenant}/api/v2.0/auth/methods/email/{id}/verify"
          }
        }
      }
    ]
  }
}
```

このフラグメントは、メソッドのメタデータを示しています。 メソッドの可用性は、トランザクションごとに決定されます。 アプリは、使用可能なメソッドを提示したり、アプリケーション フロー ロジックを使用してメソッドを選択したりできます。 チャレンジと検証は、選択した方法で動作します。メソッドの登録には別のコントラクトがあります。

`pages`や`scenario`などのオプションのプレゼンテーション メタデータは必要ありません。 この例では、すべての追加のメソッド固有の要件ではなく、基本的なパスワードと電子メール/SMS 操作について説明します。

### 承認を開始する

最初の要求でアプリケーション、スコープ、および省略可能な要求を送信します。 フォーム エンコード値。下の改行は読みやすくするためにあります。

```http
POST https://{custom_domain}/{tenant}/oauth2/v2.0/authorize-challenge
Content-Type: application/x-www-form-urlencoded
```

```text
client_id={client_id}&
scope=openid%20profile%20offline_access&
response_type=code
```

| Parameter | Use |
| --- | --- |
| **`client_id`** | 必要なアプリケーション (クライアント) ID。 |
| **`scope`** | アプリケーション要求のスコープを設定します。 結果のトークンに必要な OpenID Connect (OIDC) とリソース スコープを含めます。 |
| **`response_type`** | `code` この例では〘。 エンドポイントは、認証後に承認コードを返します。 |
| **`claims`** | オプションの OpenID Connect 要求要求。 JSON としてシリアル化し、その JSON 文字列を `claims`の値としてフォーム エンコードします。 最初の承認要求にのみ含めます。 |

認証が必要な場合、応答は `401 Unauthorized`され、 `Content-Type: application/json`。

```json
{
  "error": "InsufficientAuthorization",
  "error_description": "AADSTS500127: No authenticated credentials found in request.",
  "error_codes": [
    500127
  ],
  "timestamp": "2026-08-28T17:30:00Z",
  "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
  "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd",
  "continuation_token": "******",
  "reset_password": "/{tenant}/api/v2.0/resetpassword/start",
  "sign_in": "/{tenant}/api/v2.0/signin/start",
  "sign_up": "/{tenant}/api/v2.0/signup/start"
}
```

サインイン URL とサインアップ URL は条件付きです。 体験リンクは、エントリ `_links` ではなく、最上位レベルの OAuth 応答プロパティです。 アドバタイズされた体験を選択し、そのトークンを JSON 要求で `continuationToken` として送信します。 ポリシーまたはアカウント固有の拒否を処理します。

#### 条件付きアクセス認証コンテキストを要求する

初期サインイン時にアクセス トークンに認証コンテキストを要求するには、ターゲット リソースの委任されたスコープを `scope` に含め、 `claims` を使用して `acrs`を要求します。 この例では、 `c1`を使用します。 これを、外部テナントで構成および公開され、条件付きアクセス ポリシーの対象となるコンテキストに置き換えます。

```json
{"access_token":{"acrs":{"essential":true,"values":["c1"]}}}
```

最初の`authorize-challenge`要求に対応するフォーム エンコード`claims` フィールドを追加します。

```text
claims=%7B%22access_token%22%3A%7B%22acrs%22%3A%7B%22essential%22%3Atrue%2C%22values%22%3A%5B%22c1%22%5D%7D%7D%7D
```

ポリシー条件が適用される場合、サインイン時にポリシーで追加の検証が必要な場合があります。 サービスによって返される認証手順に従います。

### 承認の再開

現在の応答から `state: continue`が返されたら、最新のトークンを `_links.continue.href`に投稿します。 承認は、最初の要求によって確立されたスコープと要求で再開されます。 `client_id`、`scope`、または`claims`を再送信しないでください。

```http
POST https://{custom_domain}/{tenant}/oauth2/v2.0/authorize-challenge
Content-Type: application/x-www-form-urlencoded
```

```text
continuation_token={continuation_token}
```

成功した応答は、 `200 OK` と JSON です。

```json
{
  "code": "{authorization_code}"
}
```

承認コードは有効期間が短く、単一使用です。 コードをアクセス トークンとして扱うのではなく、コードをExchangeします。

### 承認コードをExchangeする

同じアプリケーション ID のコードを投稿します。

```http
POST https://{custom_domain}/{tenant}/oauth2/v2.0/token
Content-Type: application/x-www-form-urlencoded
```

```text
client_id={client_id}&
grant_type=authorization_code&
code={authorization_code}
```

3 つのパラメーターはすべて必須です。 `grant_type` が `authorization_code` です。 このパブリック クライアント要求には、クライアント シークレットは含まれません。

成功した応答は、 `200 OK` と JSON です。

```json
{
  "token_type": "Bearer",
  "expires_in": 3600,
  "access_token": "******",
  "id_token": "******",
  "refresh_token": "******"
}
```

トークン フィールドは、最初に確立されたスコープと要求によって異なります。 更新トークンは、最初の要求に `offline_access`が含まれている場合にのみ返されます。 有効期限の値の例は、固定有効期間の保証ではありません。 アプリケーションに更新トークンが必要ない場合は、 `offline_access` を要求しないでください。

### チャレンジまたは再送信

選択した方法の `challenge` リンクに従うか、顧客が別のパスコードを要求したときに現在の `resend` リンクに従います。

```http
POST https://{custom_domain}/{tenant}/api/v2.0/auth/methods/{methodType}/{id}/challenge
Content-Type: application/json
Accept: application/hal+json
```

```json
{
  "continuationToken": "******"
}
```

メール チャレンジは次の内容を返すことができます。

```json
{
  "continuationToken": "******",
  "state": "interactionRequired",
  "action": "verify",
  "id": "{email_method_id}",
  "type": "email",
  "hint": "u***@contoso.com",
  "codeLength": 8,
  "_links": {
    "verify": {
      "href": "/{tenant}/api/v2.0/auth/methods/email/{email_method_id}/verify"
    },
    "resend": {
      "href": "/{tenant}/api/v2.0/auth/methods/email/{email_method_id}/challenge"
    }
  }
}
```

SMS では、 `type: sms`、マスクされた電話ヒント、および返されたメソッド リンクと同じ資格情報チャレンジ図形が使用されます。 パスワードチャレンジはパスコードを送信せず、パスワード `verify` アクションを返します。 例の長さではなく、返された `codeLength`を使用します。 サービスによって制御される試行に従い、制限を再送信します。

### 資格情報を確認する

現在の `verify` リンクに投稿します。 パスワードメソッドの場合:

```http
POST https://{custom_domain}/{tenant}/api/v2.0/auth/methods/password/{id}/verify
Content-Type: application/json
Accept: application/hal+json
```

```json
{
  "continuationToken": "******",
  "password": "******"
}
```

電子メールまたは SMS メソッドの場合:

```http
POST https://{custom_domain}/{tenant}/api/v2.0/auth/methods/{methodType}/{id}/verify
Content-Type: application/json
Accept: application/hal+json
```

```json
{
  "continuationToken": "******",
  "otp": "{one_time_passcode}"
}
```

検証は、別のチャレンジ、属性コレクション、パスワードの更新、または継続を返すことができます。 返されたアクションを処理します。 検証はべき等ではありません。は、あいまいなネットワーク障害の後に自動的に再試行しないでください。

### 認証方法の登録

サインアップまたはサインインには、 `action: enroll`を通じてインライン登録を行い、その後に `action: activate`を行う必要があります。 登録は、プロファイル属性の収集や既存の資格情報の検証とは別です。

Important

登録は、登録済みの方法による認証とは別です。 現在のトランザクションに対してアドバタイズされた登録方法のみを使用します。資格情報チャレンジから登録操作を推測しないでください。

#### メソッドを選択して登録する

`_embedded.methods`からサポートされているメソッドを選択し、その`_links.enroll` URL に従います。

| Method | 広告 | 必須の JSON フィールド |
| --- | --- | --- |
| **電話 SMS** | `type: phone`を`channels`に`sms`します。 | `continuationToken`、国コード、`channel: sms`を含む`phoneNumber`。 |
| **電子メール** | `type: email`。 | `continuationToken` と `email`。 `channel`を送信しないでください。 |

電話登録では、既存の SMS チャレンジ方法で使用される`sms`の種類ではなく、`type: phone`が使用されます。 電話登録 URL の例は `/{tenant}/api/v2.0/auth/methods/phone`。電子メール URL は `/{tenant}/api/v2.0/auth/methods/email`。 JSON で `POST` を使用し、アドバタイズされた URL に従って構築します。

電話 SMS 登録の本文は次のとおりです。

```json
{
  "continuationToken": "******",
  "phoneNumber": "+1 2025550123",
  "channel": "sms"
}
```

電子メール登録の本文は次のとおりです。

```json
{
  "continuationToken": "******",
  "email": "user@contoso.com"
}
```

このサービスはパスコードを送信し、 `action: activate`、新しい継続トークン、および `activate` リンクを返します。 返されたマスクされた `hint` を表示し、存在する場合は `codeLength` します。 電子メールと SMS では、さまざまなコード長を使用できます。

電話によるアクティブ化の応答は次のようになります。

```json
{
  "continuationToken": "******",
  "state": "interactionRequired",
  "action": "activate",
  "id": "{phone_method_id}",
  "type": "phone",
  "channel": "sms",
  "hint": "***0123",
  "codeLength": 6,
  "_links": {
    "activate": {
      "href": "/{tenant}/api/v2.0/auth/methods/phone/{phone_method_id}/activate"
    },
    "resend": {
      "href": "/{tenant}/api/v2.0/auth/methods/phone"
    }
  }
}
```

実際の応答のフィールドとリンクを使用します。電子メールでは、独自のメソッドの型、コードの長さ、リンクが使用されます。

#### アクティブ化または再送信

最新の`continuationToken`と`otp`内のユーザーのコードを含む JSON `POST`を現在の`activate` リンクに送信します。 電話の例では、 `/{tenant}/api/v2.0/auth/methods/phone/{phone_method_id}/activate`を使用します。電子メールでは、独自のアドバタイズされたリンクが使用されます。 資格情報の `verify` リンクにアクティブ化コードを送信しないでください。

```json
{
  "continuationToken": "******",
  "otp": "{one_time_passcode}"
}
```

アクティブ化応答が`resend`アドバタイズする場合は、最新の`continuationToken`のみを含む JSON `POST`をそのリンクに送信します。 リンクは登録を指すことができます。 連絡先の詳細を保持または再送信しないでください。トークンには登録コンテキストが含まれます。

```json
{
  "continuationToken": "******"
}
```

各応答の後に、アクティブなトークン、リンク、ヒント、およびコードの長さを置き換えます。 アクティブ化後に返されたアクションの処理を続行します。承認の再開が許可 `state: continue` だけです。 登録自体が MFA を満たすことができるため、別の資格情報のチャレンジは必ずしも必要ではありません。

`innerError.code: invalidOneTimeCode`で`invalidGrant`する場合は、現在のアクティブ化トークンとアドバタイズされたリンクを保持します。 ユーザーがコードを修正するか、再送信を要求します。 あいまいな接続エラーが発生した後、登録またはアクティブ化を自動的に再生しないでください。

### Errors

OAuth エラーでは、 `error`、 `error_description`、 `trace_id`、 `correlation_id`などのフィールドが使用されます。 ネイティブ認証エラーでは、入れ子になったエンベロープが使用されます。 たとえば、正しくない電子メール検証コードは、次を使用して HTTP `400` を返す可能性があります。

```json
{
  "error": {
    "code": "invalidGrant",
    "message": "AADSTS50181: Unable to validate the otp.",
    "timestamp": "2026-08-28T17:30:00Z",
    "traceId": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlationId": "aaaa0000-bb11-2222-33cc-444444dddddd",
    "innerError": {
      "code": "invalidOneTimeCode"
    }
  }
}
```

ローカライズされたメッセージではなく、処理に安定したコードを使用します。 属性の検証では、`code`、`message`、および`attributeIds`を含む`details`エントリに加えて、オプションの`suggestions`または`recovery`を含む`error.innerError.code: attributeValidationError`を返すことができます。 解析前に HTTP 状態とコンテンツ タイプを確認します。アプリで予期しない HTML エラー本文をレンダリングしないでください。

| 状態 | 状態またはエラー | 処理 |
| --- | --- | --- |
| **OAuth パラメーターが無効です** | `400 invalid_request` | 要求を修正します。変更せずに再試行しないでください。 |
| **無効なコードまたは期限切れのコード** | `400 invalid_grant` | 承認を再開します。 |
| **無効なアプリケーション** | `400 invalid_client` | 正しいアプリ構成。 |
| **無効または無効なスコープ** | `400 invalid_scope` | 要求されたスコープと同意を確認します。 |
| **認証が必要** | `401 InsufficientAuthorization` | 有効な体験リンクに従います。 |
| **継続トークン/状態が無効です** | `400 invalidRequest` | 該当するフローを再起動します。 |
| **期限切れのパスワード更新トークン** | `400 expiredToken` と `innerError.code: expiredContinuationToken` | 承認を再開します。 |
| **確認コードがありません** | `400 invalidRequest` | 不足している入力を修正します。 |
| **電子メールまたは SMS の確認コードが正しくない** | `400 invalidGrant` と `innerError.code: invalidOneTimeCode` | 使用可能な現在の検証状態を使用してコードを修正するか、アドバタイズされた再送信リンクに従います。 自動的に再送信しないでください。 |
| **正しくないアクティブ化コード** | `400 invalidGrant` と `innerError.code: invalidOneTimeCode` | 現在のアクティブ化トークンとアドバタイズされたリンクを保持します。 ユーザーがコードを修正するか、アドバタイズされた再送信アクションを使用できるようにします。 自動的に再送信しないでください。 |
| **ブラウザーの操作が必要** | `invalid_grant` と `web_redirect_required` | ネイティブ要求を停止し、構成された対話型回復パスを使用します。 継続トークンを任意の URL に転送しないでください。 |
| **ネイティブ トランザクションを続行できない** | ネイティブ本文 `{"state":"redirect"}` | ネイティブ要求を停止します。 別のブラウザー サインインでは、ネイティブの進行状況は保持されません。 |
| **スロットリング** | `429` | `Retry-After`とサーバーのガイダンスに従います。 |

ネットワーク障害とサービス障害では、他の応答形式を使用できます。 予期しないコンテンツ タイプを明示的なエラーとして扱います。 この表では、すべての操作に関する完全なエラー カタログではなく、特定の一般的なケースについて説明します。

### セキュリティと診断

すべてのアップストリーム要求に HTTPS を使用します。 パスワード、パスコード、継続トークン、コード、発行されたトークンを URL、ログ、テレメトリ、例外、スクリーンショット、サポート添付ファイルから除外します。 認証応答をキャッシュしたり、ユーザー間でトランザクションの状態を共有したりしないでください。

シークレットを転送するのではなく、予期しない機関とリダイレクトを拒否します。 あいまいなエラーが発生した後は、資格情報の確認、アカウント作成の送信、またはパスワードの更新を自動的に再試行しないでください。

サービスによって提供されるマスクされたヒントのみを表示します。 一般的な検出エラーを使用して、メッセージと方法のプレゼンテーションが不必要にアカウントの存在を開示しないようにします。

HTTP 状態、操作カテゴリ、タイムスタンプ、アプリが送信した `client-request-id` を保持します。 エラーにサービス診断 ID が含まれている場合は、返された関連付け ID をクライアント要求 ID とは別に記録します。 関連付け ID を使用して、コンポーネント間で診断を関連付け、トレース ID を使用して個々の要求を識別します。 最上位レベルの OAuth エラー応答から `correlation_id` と `trace_id` を読み取るか、ネイティブ エラー エンベロープから `error.correlationId` して `error.traceId` します。 完全な要求または応答本文は保持しないでください。

### カスタム認証拡張機能

イベントの構成とコントラクトは、各拡張機能と体験に固有です。 拡張機能がフローに参加すると、アプリは引き続きサービス応答から許可された操作を選択します。

ネイティブ イベントカバレッジには、電子メールと`OnTokenIssuanceStart`の`OnOtpSend`が含まれます。 `OnAttributeCollectionStart` および `OnAttributeCollectionSubmit` は、埋め込みネイティブ認証または Bring Your Own UX ではサポートされていません。 イベント固有の動作については、「 [カスタム認証拡張機能](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-custom-extensions) 」を参照してください。 このイベント セットでは、パスワード移行フック、パスワード更新同期、または任意のコンテキスト伝達は確立されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-native-authentication-api-v1"} -->
## Microsoft Entra 外部 ID ネイティブ認証 API V1 リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1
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

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-native-authentication-password-reset"} -->
## ネイティブ認証パスワード リセット API リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-password-reset
- Summary: Native Authentication API を使用して、顧客の回復資格情報の確認、パスワードの更新、ポーリングの完了、トークンの取得を行います。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

パスワードリセットは、顧客の回復方法を検証し、代替パスワードを受け入れ、非同期更新をポーリングします。 電子メールおよび SMS ワンタイム パスコード (OTP) メソッドは回復をサポートします。 多要素認証 (MFA) と条件付きアクセスの要件は、リセット後と承認が完了する前に適用できます。

既存の V1 統合の場合は、 [V1 API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1)を使用します。

### Prerequisites

- [ネイティブ認証用に構成されたアプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)。
- 使用可能な回復方法を使用して、テナントと顧客に対してパスワード リセットが有効になりました。 [「セルフサービス パスワード リセットを有効にする」を](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-enable-password-reset-customers)参照してください。
- API スコープを要求する場合、ターゲット API に必要な委任されたアクセス許可と同意。

この例では、 [テナント検証済みのカスタム ドメイン機関を使用します](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#operations-and-authority)。 `custom_domain` は認証ドメインであり、 `tenant` はテナント GUID です。

パスワードなしの電子メール OTP アカウントには、リセットするパスワードがありません。

### パスワードのリセットを開始する

この図は、電子メールのワンタイム パスコード検証を使用したスタンドアロンの回復シーケンスを示しています。 インライン回復では、代わりに、アクティブなサインイン トランザクション内のパスワード メソッドの `recover` リンクが使用されます。

[!\[パスワードの回復、パスコードの検証、パスワードの更新、オプションのポーリング、および承認コード交換のシーケンス図。\](media/native-authentication-v2/native-password-reset-sequence.svg)
 アプリケーションは、現在のアクションが "ポーリング" の間にのみポーリングされ、残りの認証要件が完了します。 その後、許可されると承認が再開され、承認コードがトークンと交換されます。](media/native-authentication-v2/native-password-reset-sequence.svg#lightbox)

[承認を開始](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#start-authorization) し、返されたパスワードリセット リンク (`resetPassword` または `reset_password`) に従います。 最初にサインイン検出を呼び出さないでください。

```http
POST https://{custom_domain}/{tenant}/api/v2.0/resetpassword/start
Content-Type: application/json
Accept: application/hal+json
```

```json
{
  "username": "user@contoso.com",
  "continuationToken": "******"
}
```

`username`で顧客の識別子を送信し、`continuationToken`で現在の承認トークンを送信します。 この例では、電子メール アドレスを使用します。 応答では、電子メールの回復方法をアドバタイズできます。

```json
{
  "state": "interactionRequired",
  "action": "challenge",
  "continuationToken": "******",
  "_links": {
    "self": {
      "href": "/{tenant}/api/v2.0/resetpassword/start"
    }
  },
  "_embedded": {
    "methods": [
      {
        "id": "{email_method_id}",
        "type": "email",
        "hint": "j****n@c****o",
        "_links": {
          "challenge": {
            "href": "/{tenant}/api/v2.0/auth/methods/email/{email_method_id}/challenge"
          },
          "verify": {
            "href": "/{tenant}/api/v2.0/auth/methods/email/{email_method_id}/verify"
          }
        }
      }
    ]
  }
}
```

ユーザーの選択またはアプリケーション フロー ロジックを使用して、返された電子メールまたは SMS 回復方法を選択します。 この例では、電子メールが表示されます。SMS の場合は、URL の例を書き換えずに、返された SMS メソッドのリンクに従います。 インターフェイスに宛先ラベルが必要なマスクされたヒントを使用します。

#### サインイン時のインライン回復

現在のサインイン応答のパスワード メソッドが `recover` リンクをアドバタイズする場合にのみ、インライン回復を提供します。 現在のサインイン継続トークンを使用して、そのリンクに従います。 別の承認要求を開始したり、ユーザー名またはパスワードを再送信したりしないでください。

```http
POST https://{custom_domain}/{tenant}/api/v2.0/auth/methods/password/{password_method_id}/recover
Content-Type: application/json
Accept: application/hal+json
```

```json
{
  "continuationToken": "******"
}
```

どちらのエントリ ポイントも、サービスによって返される回復方法、チャレンジ、検証、パスワード更新、ポーリング操作を使用します。

### 復旧方法にチャレンジして検証する

選択したメソッドの `challenge` リンクに投稿します。

```json
{
  "continuationToken": "******"
}
```

JSON と `Accept: application/hal+json`を使用します。 [共有チャレンジ操作](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#challenge-or-resend)は、現在のメソッドの種類、マスクされた`hint`、`codeLength`、`verify`、およびオプションの`resend` リンクを返します。

入力したパスコードを返された `verify` リンクに投稿します。

```json
{
  "otp": "{one_time_passcode}",
  "continuationToken": "******"
}
```

要求ごとに最新のトークンを使用します。 別のコードでは、以前のチャレンジ URL/トークン ペアではなく、現在の `resend` リンクとサービスの制限を使用します。

検証が成功すると、パスワード メソッドを返すことができます。

```json
{
  "state": "interactionRequired",
  "action": "update",
  "id": "{password_method_id}",
  "type": "password",
  "continuationToken": "******",
  "_links": {
    "update": {
      "href": "/{tenant}/api/v2.0/auth/methods/password/{password_method_id}"
    }
  }
}
```

電子メールまたは SMS 回復方法 ID ではなく、返された `update` リンクのパスワード メソッド ID を使用します。 インライン回復では、親サインインからのパスワード メソッド ID を保持できます。

### パスワードを更新する

`POST`ではなく、`PUT`で置換パスワードを送信します。

```http
PUT https://{custom_domain}/{tenant}/api/v2.0/auth/methods/password/{password_method_id}
Content-Type: application/json
Accept: application/hal+json
```

```json
{
  "newPassword": "{new_password}",
  "continuationToken": "******"
}
```

| プロパティ | タイプ | Required | Description |
| --- | --- | --- | --- |
| **`continuationToken`** | 文字列。 | Yes. | パスワードの更新を要求している現在のトークン。 |
| **`newPassword`** | 文字列。 | Yes. | 置換パスワード。 パスワードの確認は、追加の要求フィールドではなく、インターフェイスに対してローカルです。 |

サービスは次を返すことができます。

```json
{
  "state": "interactionRequired",
  "action": "poll",
  "pollInterval": "2",
  "id": "{password_method_id}",
  "type": "password",
  "continuationToken": "******",
  "_links": {
    "poll": {
      "href": "/{tenant}/api/v2.0/auth/methods/password/{password_method_id}/pollUpdate"
    }
  }
}
```

これは、最終承認ではなく非同期更新を示します。 あいまいなネットワーク障害が発生した後、待機中にパスワードをもう一度送信したり、更新を自動的に繰り返したりしないでください。

### パスワードの更新をポーリングする

最新の `poll` リンクに従います。

```http
POST https://{custom_domain}/{tenant}/api/v2.0/auth/methods/password/{password_method_id}/pollUpdate
Content-Type: application/json
Accept: application/hal+json
```

```json
{
  "continuationToken": "******"
}
```

更新の進行中、サービスは`action: poll`、更新されたトークン、および`poll` リンクを使用して`interactionRequired`を返します。 次のポーリングの前に、前の応答を置き換えます。

含まれている場合、 `pollInterval` は秒単位の間隔を含む文字列です。 次の要求に対して現在の応答の間隔を使用し、サーバーの再試行ガイダンスを受け入れてください。 この例 `"2"` は、固定されたサービス間隔ではありません。 アクションが変更またはエラーが返されたときにポーリングを停止し、ポリシーで必要な後の認証を処理します。

継続応答は次のとおりです。

```json
{
  "state": "continue",
  "continuationToken": "******",
  "_links": {
    "continue": {
      "href": "/{tenant}/oauth2/v2.0/authorize-challenge"
    }
  }
}
```

### ポリシー要件を満たしてトークンを取得する

パスワードのリセットでは、MFA または条件付きアクセスはバイパスされません。 別のチャレンジが返された場合は、共有メソッド操作を使用して完了します。 トークン交換は、残りのポリシー手順と承認の継続が完了した後に行われます。

`state: continue`後、最新のトークンを使用して[承認を再開](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#resume-authorization)し、[コードを交換します](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#exchange-the-authorization-code)。 要求されたスコープと要求は、トランザクションの開始時に確立されたスコープと要求のままです。

### 結果とエラー

[共有エラー処理](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#errors)を使用します。 復旧コントラクトでは、次の結果について説明します。

| 状態 | 結果とクライアントの処理 |
| --- | --- |
| **不明なユーザー名** | 回復が開始されません。 一般的な顧客向けメッセージを使用します。 |
| **電子メールまたは SMS パスコードが正しくありません** | `innerError.code: invalidOneTimeCode`を使用した HTTP `400 invalidGrant`。 使用可能な現在の状態またはアドバタイズされた再送信を使用して、ユーザーがコードを修正できるようにします。 |
| **パスコードがありません** | HTTP `400 invalidRequest`。 不足している入力を修正します。 |
| **再送信** | 返された `resend` リンクを介して新しいパスコードが送信されます。 |
| **期限切れのパスワード更新トークン** | `innerError.code: expiredContinuationToken`を使用した HTTP `400 expiredToken`。 承認を再開します。 |
| **脆弱または一般的な置換パスワード** | やなど、該当する内部エラーを含む HTTP 。 準拠しているパスワードを収集します。 |
| **進行中の更新** | 最新のポーリング応答とサーバー再試行ガイダンスに従います。 |
| **ポーリングに失敗したパスワード ポリシー** | `passwordTooCommon`や`passwordBannedByPolicy`などの内部エラーを含む HTTP `400 invalidRequest`。 無期限にポーリングするのではなく、エラーを処理します。 |
| **ポーリング中にアカウントがロックされているか無効になっている** | `innerError.code: accountLocked`を使用した HTTP `403 forbidden`。 復旧操作を停止します。 |
| **パスワード更新ジョブが失敗する** | HTTP `500 serverError`。 パスワードの更新を自動的に繰り返さずに、明確なエラーを表示します。 |
| **完了した復旧** | 残りのポリシー アクションを処理し、承認を再開し、トークンを要求します。 |

この表では、完全なエラー カタログではなく、特定の結果について説明します。 パスワード更新プログラムの受け入れ、ポーリングの完了、トークンの発行は別々の境界です。

回復パスコード、置換パスワード、またはトランザクション トークンをログに記録しないでください。 安全な診断 ID、タイムスタンプ、および HTTP 状態のみを記録します。 検証またはパスワードの更新を自動的に再生しないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-native-authentication-sign-in"} -->
## ネイティブ認証サインイン API リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-sign-in
- Summary: ネイティブ認証 API を使用して、サインイン方法の検出、パスワードと電子メール パスコードの検証、ポリシー主導の課題の処理を行います。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

サインインは、顧客の識別子に対して許可されているメソッドを検出し、必要な資格情報のチェックを完了します。 電子メールとパスワードと電子メールワンタイム パスコード (OTP) ファーストファクター サインインでは、同じ応答ドリブン モデルが使用されます。 アプリケーションは、ユーザー選択またはアプリケーション フロー ロジックによって応答から許可された操作を選択し、承認を再開する前に残りの認証要件を満たします。

既存の V1 統合の場合は、 [V1 API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1)を使用します。

この例では、 [テナント検証済みのカスタム ドメイン機関を使用します](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#operations-and-authority)。 `custom_domain` は認証ドメインであり、 `tenant` はテナント GUID です。

### サインイン検出を開始する

この図は、1 つの可能なサインイン シーケンスを示しています。 ポリシー要件では、アクションを追加、繰り返し、または並べ替えることができます。常に現在の応答に従います。

[!\[ネイティブ サインイン、資格情報の検証、追加のポリシー操作、および承認コード交換のシーケンス図。\](media/native-authentication-v2/native-sign-in-sequence.svg)
 現在の応答で継続が許可されている場合にのみ、アプリケーションは承認を再開し、結果の承認コードをトークンと交換します。](media/native-authentication-v2/native-sign-in-sequence.svg#lightbox)

[承認を開始](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#start-authorization)し、返された `sign_in` リンクに従います。 OAuth 応答の `continuation_token` 値を `continuationToken`として送信します。

```http
POST https://{custom_domain}/{tenant}/api/v2.0/signin/start
Content-Type: application/json
Accept: application/hal+json
```

```json
{
  "continuationToken": "******",
  "username": "user@contoso.com"
}
```

| プロパティ | タイプ | Required | Description |
| --- | --- | --- | --- |
| **`continuationToken`** | 文字列。 | Yes. | 現在の承認チャレンジからのトークン。 |
| **`username`** | 文字列。 | Yes. | テナント ポリシーによって受け入れられるサインイン識別子。 この例では、電子メールを使用します。 |

パスワードのメソッド選択応答は次のようになります。

```json
{
  "continuationToken": "******",
  "state": "interactionRequired",
  "action": "challenge",
  "_embedded": {
    "methods": [
      {
        "id": "{password_method_id}",
        "type": "password",
        "_links": {
          "challenge": {
            "href": "/{tenant}/api/v2.0/auth/methods/password/{password_method_id}/challenge"
          },
          "verify": {
            "href": "/{tenant}/api/v2.0/auth/methods/password/{password_method_id}/verify"
          }
        }
      }
    ]
  }
}
```

Email-OTP サインインは、独自の `id`、マスクされた `hint`、および許可されたリンクを含む電子メール メソッドを返します。 アプリは、返された選択肢を提示したり、アプリケーション フロー ロジックを使用して使用可能なメソッドを選択したりできます。 すべてのアカウントでパスワードと電子メール OTP の両方が提供されるわけではありません。 一般的な検出エラーを使用し、アカウントの存在情報を保護します。

### 選択したメソッドにチャレンジする

メソッドの `challenge` リンクに従って、 `POST` と最新の継続トークンを指定します。

```json
{
  "continuationToken": "******"
}
```

[共有チャレンジ コントラクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#challenge-or-resend)は、ヘッダー、応答フィールド、再送信動作を定義します。

| 返されたメソッド | 相互作用 |
| --- | --- |
| **`password`** | コードは送信されません。 応答要求が `verify`されたときにパスワードを収集します。 |
| **`email`** | 配信されたパスコードを収集します。 返されたマスクされた `hint` と `codeLength`を使用します。 |
| **`sms`** | 必要な要素についてアドバタイズされた場合は、独自のヒント、長さ、リンクを使用して SMS パスコードを収集します。 |

`resend`は、サービスによってアドバタイズされ、顧客が別のコードを要求した場合にのみ使用します。 配信遅延後に自動的に再送信しないでください。

### 資格情報を確認する

`POST`を使用して、現在の`verify` リンクに従います。 JSON、 `Accept: application/hal+json`、およびこれらの本文のいずれかを使用します。

Password (パスワード):

```json
{
  "continuationToken": "******",
  "password": "******"
}
```

電子メールまたは SMS ワンタイム パスコード:

```json
{
  "continuationToken": "******",
  "otp": "{one_time_passcode}"
}
```

返されるメソッド型の資格情報フィールドを使用します。 `otp`のパスワードや`password`のパスコードを送信しないでください。 あいまいなネットワーク障害の後に検証を自動的に再生しないでください。

### 追加のポリシー要件を完了する

検証が成功すると、`action: challenge`と`_embedded.methods`で別の`interactionRequired`応答を返すことができます。 アドバタイズされた方法を選択し、新しいトークンとリンクを使用してチャレンジと検証を繰り返します。

多要素認証 (MFA) では、同じ共有資格情報操作が使用され、2 番目の要素として電子メールと SMS のワンタイム パスコードがサポートされます。 システム ポリシーによる MFA がサポートされています。 必要な要素に対して返されるメソッドからメソッドを選択します。 SMS の例では、第 2 要素の相互作用について説明します。

次の応答で `enroll` または `activate`が必要な場合は、 [インライン登録コントラクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#authentication-method-enrollment)を使用します。 電子メールとパスワードを使用するアカウントでは、提供された電子メールまたは SMS 要素を登録できます。 第 1 要素アカウント Email-OTP、第 2 要素として電子メールを再利用することはできません。SMS などの提供される代替手段を使用します。

クライアントで必要な操作がサポートされていない場合、またはサービスが `state: redirect`を返す場合は、ネイティブ要求を停止し、個別に構成されたブラウザー サインインまたは明確なエラーを提供します。

### 承認を再開してトークンを取得する

ポリシー要件が満たされると、応答は次を返すことができます。

```json
{
  "continuationToken": "******",
  "state": "continue",
  "_links": {
    "continue": {
      "href": "/{tenant}/oauth2/v2.0/authorize-challenge"
    }
  }
}
```

トークンをフォームエンコードされた `continuation_token` として、返されたリンクに投稿します。 次 [に、認証コードを](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#exchange-the-authorization-code) トークンと交換します。 チャレンジ応答も、成功した検証応答も、その交換に代わるものはありません。

### Errors

次のサインイン条件で [共有エラー エンベロープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#errors) を使用します。

| 状態 | 状態またはエラー | 処理 |
| --- | --- | --- |
| **ユーザー名またはトークンが見つからない** | `400` | 要求を修正します。 |
| **電子メールまたは SMS パスコードが正しくありません** | `400 invalidGrant`、with `innerError.code: invalidOneTimeCode` | 使用可能な現在の状態またはアドバタイズされた再送信を使用して、ユーザーがコードを修正できるようにします。 |
| **パスコードがありません** | `400 invalidRequest` | 不足している入力を修正します。 |
| **トランザクションの状態が無効です** | `400` ネイティブエラーエンベロープ | 以前のトークンを再生する代わりに再起動します。 |
| **スロットリング** | `429` | 自動再試行を停止し、サーバー ガイダンスを受け入れる。 |
| **サポートされていないネイティブ操作** | `state: redirect`、または OAuth `invalid_grant``web_redirect_required` | ネイティブ要求を停止します。 別のブラウザー サインインによって認証が再開されます。 |

その他の資格情報、検出、または配信エラーの場合は、アカウントの存在の詳細を公開せずに、実際の状態と安定したエラー コードを処理します。 この表は、完全なエラー カタログではありません。 資格情報や応答本文全体ではなく、安全な要求 ID、関連付け ID、タイムスタンプ、状態情報のみを保持します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-native-authentication-sign-up"} -->
## ネイティブ認証サインアップ API リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-sign-up
- Summary: ネイティブ認証 API を使用して、ポリシー定義属性、電子メール検証、およびサインアップ後認証を使用して顧客アカウントを作成します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

このリファレンスでは、サーバー駆動型属性コレクションを使用したサインアップについて説明します。 電子メールとパスワードと電子メールワンタイム パスコードのサインアップでは、同じ操作とメッセージの図形が使用されます。 これらの電子メール 方法では、アプリケーションに関連付けられているユーザー フローによってサインアップ方法が選択されます。クライアントは、開始要求でそれを選択しません。

この例では、電子メール ベースのサインアップを示します。 既存の V1 統合の場合は、 [V1 API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1)を使用します。

この例では、 [テナント検証済みのカスタム ドメイン機関を使用します](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#operations-and-authority)。 `custom_domain` は認証ドメインであり、 `tenant` はテナント GUID です。

### サインアップの開始

この図は、応答ドリブンのサインアップ シーケンスを示しています。 ユーザー フローによってサインアップ方法が決定され、現在の応答によって必要な属性と対話が決まります。

[!\[応答定義の属性コレクション、検証、および承認コード交換を使用したネイティブ サインアップのシーケンス図。\](media/native-authentication-v2/native-sign-up-sequence.svg)
 "state: continue" では、アプリケーションは承認を再開し、結果の承認コードをトークンと交換します。](media/native-authentication-v2/native-sign-up-sequence.svg#lightbox)

[承認を開始](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#start-authorization)し、返されたトークンの `sign_up` リンクに従います。

```http
POST https://{custom_domain}/{tenant}/api/v2.0/signup/start
Content-Type: application/json
Accept: application/hal+json
```

```json
{
  "continuationToken": "******"
}
```

`continuationToken` は必須の文字列です。 開始応答では、電子メールを要求できます。

```json
{
  "continuationToken": "******",
  "state": "interactionRequired",
  "action": "collectAttributes",
  "attributes": [
    {
      "attributeId": "email",
      "inputType": "text",
      "hidden": false,
      "required": true,
      "canChange": true,
      "label": "Email"
    }
  ],
  "_links": {
    "submitAttributes": {
      "href": "/{tenant}/api/v2.0/signup/submitattributes"
    }
  }
}
```

ラベル、必須度、および検証メタデータは、ポリシーから取得されます。 アプリケーションのインターフェイスとコレクション ロジック内でこれらの要件を使用します。

### 属性を送信する

`_links.submitAttributes.href`に従います。 コレクションは複数回発生する可能性があります。

```http
POST https://{custom_domain}/{tenant}/api/v2.0/signup/submitattributes
Content-Type: application/json
Accept: application/hal+json
```

```json
{
  "continuationToken": "******",
  "attributes": {
    "email": "user@contoso.com"
  }
}
```

| プロパティ | タイプ | Required | Description |
| --- | --- | --- | --- |
| **`continuationToken`** | 文字列。 | Yes. | 最新のサインアップ トークン。 |
| **`attributes`** | 文字列値のオブジェクト。 | Yes. | 返された正確な `attributeId` 値によってキーが設定された値。 |

サインアップが完了する前に、必要なすべての値を指定する必要があります。 省略可能な値は省略できます。 必要な値が不足していると、検証エラーまたは別の `collectAttributes` 応答が発生する可能性があります。

電子メールとパスワードのサインアップの場合は、要求されたときにパスワードを送信します。 たとえば、パスワードフィールドとプロファイルフィールドを要求するコレクションラウンドは、次の内容を受け入れます。

```json
{
  "continuationToken": "******",
  "attributes": {
    "email": "user@contoso.com",
    "password": "******",
    "givenName": "Example",
    "surname": "User"
  }
}
```

ユーザー フローの返された記述子に従ってフィールドを送信します。 電子メール ワンタイム パスコードサインアップでは、電子メール パスコードでサインインするパスワードなしのアカウントが作成されます。

#### コレクションの順序

サービスは、最初に電子メールを要求したり、複数の属性をまとめて収集したり、検証後に属性コレクションに戻ったりすることができます。 送信された値からシーケンスを予測するのではなく、最新の応答によって要求された属性を送信します。

アプリは、フロー ロジックと使用可能な記述子に従ってコレクションを整理できます。 [コレクションの注文と電子メールの確認を](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-user-attributes#collection-order-and-email-verification)参照してください。 各応答によって、使用可能な次の操作が決まります。

### 属性記述子とページ記述子を解釈する

各応答は、現在のフォームを記述します。 次のフィールドで属性を定義します。

| Field | Meaning |
| --- | --- |
| **`attributeId`** | 送信キー。 |
| **`inputType`** | 入力コントロールの種類 ( `text`、 `password`、 `boolean`、 `date`、 `checkboxMultiSelect`など)。 |
| **`required`** | 値を指定する必要があるかどうか。 |
| **`hidden`** | フィールドが非表示かどうか。 |
| **`canChange`** | 編集可能情報 (含まれている場合)。 |
| **`label`** | オプションの表示ラベル。 |
| **`initialValue`** | 省略可能な事前設定された値。 |
| **`validation.validationRegEx`** | オプションの検証パターン。 |
| **`options`** | `label`プロパティと`value`プロパティを使用したオプションの選択肢。 |
| **`confirmationInput`** | オプションの確認動作 ( `retype`、 `reveal`、 `none`など)。 |

`pages`メンバーは必要ありません。 現在の `attributes` 配列は、フィールドと要件を定義します。ページ グループ化メタデータ (返される場合) は、追加のプレゼンテーション情報です。 入力コントロールの型では、文字列値の送信オブジェクトは変更されません。 [ユーザー属性の概念を](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-user-attributes)参照してください。

### 電子メールを確認する

属性の送信に電子メールの検証が必要な場合、パスコードが送信され、次のものが返されます。

```json
{
  "continuationToken": "******",
  "state": "interactionRequired",
  "action": "verify",
  "id": "{email_method_id}",
  "type": "email",
  "hint": "u***@contoso.com",
  "codeLength": 8,
  "_links": {
    "verify": {
      "href": "/{tenant}/api/v2.0/auth/methods/email/{email_method_id}/verify"
    },
    "resend": {
      "href": "/{tenant}/api/v2.0/auth/methods/email/{email_method_id}/challenge"
    }
  }
}
```

サービスはパスコードを既に送信しています。確認に直接進みます。 返される長さとマスクされたヒントを使用します。 `verify`に投稿する:

```http
POST https://{custom_domain}/{tenant}/api/v2.0/auth/methods/email/{email_method_id}/verify
Content-Type: application/json
Accept: application/hal+json
```

```json
{
  "continuationToken": "******",
  "otp": "{one_time_passcode}"
}
```

別のコードを要求するには、サービスの制限に従って、最新の `continuationToken` のみを現在の `resend` リンクに投稿します。

検証により、さらに多くの属性コレクションが返される場合があります。

```json
{
  "continuationToken": "******",
  "state": "interactionRequired",
  "action": "collectAttributes",
  "attributes": [
    {
      "attributeId": "givenName",
      "inputType": "text",
      "hidden": false,
      "required": true,
      "canChange": true,
      "label": "First name"
    }
  ],
  "_links": {
    "submitAttributes": {
      "href": "/{tenant}/api/v2.0/signup/submitattributes"
    }
  }
}
```

要求された値を送信し、次の応答の処理を続行します。

### ポリシー要件と承認を完了する

アカウントの作成と必要な検証が完了したら、承認を再開する前に、多要素認証 (MFA) と条件付きアクセスの要件を完了します。

応答が別のメソッド チャレンジをアドバタイズする場合は、 [共有チャレンジと検証操作を使用します](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#challenge-or-resend)。 方法の登録は、サインアップ メールの検証とは異なります。 登録コントラクトの [メソッドの検出と登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-flow#method-discovery-isnt-method-registration) を参照してください。

サービスから `state: continue`が返されたら、 `_links.continue`に従って [承認を再開](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#resume-authorization)し、コードを交換します。 これにより、関連のないサインイン トランザクションを開始せずにトークンが取得されます。

### エラーとライフサイクル

[共有エラー エンベロープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#errors)を使用します。 構造化検証エントリには、 `code`、 `message`、 `attributeIds`、 `suggestions`、およびオプションの `recovery`を含めることができます。

| 状態 | 状態または動作 | 処理 |
| --- | --- | --- |
| **継続トークンが無効です** | `400` | フローを再起動します。 |
| **属性が見つからないか無効です** | `400` または別の `collectAttributes` 応答 | フィールド レベルのフィードバックを提示し、修正された値を送信します。 |
| **ユーザーが既に存在する** | `400 invalidRequest` | アカウントの存在を不必要に開示することなく、一般的なサインインまたは回復のガイダンスを提供します。 |
| **パスワード ポリシー違反** | `400` | 準拠しているパスワードを収集します。 |
| **正しくない電子メール パスコード** | `400 invalidGrant` と `innerError.code: invalidOneTimeCode` | 使用可能な現在の状態またはアドバタイズされた再送信を使用して、ユーザーがコードを修正できるようにします。 |
| **パスコードがありません** | `400 invalidRequest` | 不足している入力を修正します。 |
| **スロットリング** | `429` | サーバー再試行ガイダンスを優先します。 |
| **サポートされていないネイティブ操作** | `state: redirect` | ネイティブ要求を停止し、構成済みのブラウザー パスまたは明確なエラーを提供します。 |

実際の状態と安定したエラー コードを使用して、他のエラーを処理します。 期限切れのトランザクションは、回復可能な正しくないコード エントリとして扱わないようにしてください。

属性の送信は、ユーザーの作成後にべき等ではありません。 正常な送信を再生したり、機密性の高い属性値をログに記録したり、クライアント側の検証を権限のあるものとして扱ったりしないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-oidc-extensibility"} -->
## MICROSOFT IDENTITY PLATFORM OIDC 拡張機能リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-oidc-extensibility
- Summary: OpenID Connect (OIDC) 拡張機能の各Microsoft ID プラットフォームを、構成記事と、それをプログラムする Microsoft Graph API リソースにマップします。

この参照を使用して、OpenID Connect (OIDC) の動作Microsoft ID プラットフォーム拡張するためにサポートされているすべての方法を見つけます。 各行は、このリポジトリの概念またはハウツー記事と、サーフェスをプログラムする Microsoft Graph API リソースにリンクしています。

拡張性とは、OIDC トークンMicrosoft Entra発行したり、所有しているアプリの OIDC 要求を処理したりする方法を変更することです。たとえば、外部ストアからの要求の追加、アプリごとのトークン コンテンツのカスタマイズ、外部ワークロード ID からのトークンの信頼などです。 サインインにMicrosoft Entraを使用するように既存の OIDC アプリ (GitHub、Salesforce、または別の SaaS アプリなど) を構成することは、拡張機能ではなく*統合*です。 アプリ統合ガイダンスについては、[アプリケーション ギャラリー Microsoft Entra参照してください](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/overview-application-gallery)。

基になるエンドポイント コントラクトについては、[Microsoft ID プラットフォームの OpenID Connect を](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc)参照してください。

### 拡張性サーフェスの概要

| 能力 | できること | 概念と使い方 | Microsoft Graph API |
| --- | --- | --- | --- |
| カスタム クレーム プロバイダー | トークンの発行中に外部 REST API を呼び出して、リモート ストアからの要求でトークンを強化します。 | [カスタム クレーム プロバイダーの概要](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-claims-provider-overview)、 [リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-claims-provider-reference) | [customAuthenticationExtension](https://learn.microsoft.com/ja-jp/graph/api/resources/customauthenticationextension), [onTokenIssuanceStartListener](https://learn.microsoft.com/ja-jp/graph/api/resources/ontokenissuancestartlistener) |
| トークン発行開始イベント | トークンの発行中にカスタム クレーム プロバイダーをトリガーするイベント リスナーを構成します。 | [トークン発行開始イベントの設定](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-setup)、 [構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-configuration) | [onTokenIssuanceStartCustomExtension](https://learn.microsoft.com/ja-jp/graph/api/resources/ontokenissuancestartcustomextension)、 [onTokenIssuanceStartHandler](https://learn.microsoft.com/ja-jp/graph/api/resources/ontokenissuancestarthandler)、 [onTokenIssuanceStartReturnClaim](https://learn.microsoft.com/ja-jp/graph/api/resources/ontokenissuancestartreturnclaim) |
| 選択可能な請求 | ID、アクセス、SAML トークンにMicrosoft Entraソース要求 (`groups`、`idtyp`、`login_hint`など) を追加します。 | [省略可能な要求をアプリに提供する](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)( [リファレンス)](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims-reference) | [optionalClaim](https://learn.microsoft.com/ja-jp/graph/api/resources/optionalclaim)、 [optionalClaims](https://learn.microsoft.com/ja-jp/graph/api/resources/optionalclaims) on [application](https://learn.microsoft.com/ja-jp/graph/api/resources/application) |
| カスタム要求ポリシー (アプリごと) | 変換を含む、特定のアプリに対して発行されたトークン内の要求にディレクトリ属性をマップします。 | [JWT 要求のカスタマイズ](https://learn.microsoft.com/ja-jp/entra/identity-platform/jwt-claims-customization)、 [SAML 要求のカスタマイズ](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization)、 [カスタム要求ポリシー](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-customization-custom-claims-policy) | [customClaimsPolicy](https://learn.microsoft.com/ja-jp/graph/api/resources/customclaimspolicy)、 [claimsMappingPolicy](https://learn.microsoft.com/ja-jp/graph/api/resources/claimsmappingpolicy) |
| トークンの有効期間ポリシー | アプリまたはテナントのアクセス、更新、ID トークンの有効期間を構成します。 | [構成可能なトークンの有効期間](https://learn.microsoft.com/ja-jp/entra/identity-platform/configurable-token-lifetimes)、 [構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/configure-token-lifetimes) | [tokenLifetimePolicy](https://learn.microsoft.com/ja-jp/graph/api/resources/tokenlifetimepolicy) |
| トークンの発行ポリシー | 発行時に SAML トークンの署名と暗号化の動作を構成します。 | [SAML 要求のカスタマイズ](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization) | [tokenIssuancePolicy](https://learn.microsoft.com/ja-jp/graph/api/resources/tokenissuancepolicy) |
| フェデレーテッド ID 資格情報 | クライアント シークレットまたは証明書を使用する代わりに、外部発行者 (GitHub、Kubernetes、その他のクラウド) からの信頼トークン。 | [ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation) | [federatedIdentityCredential](https://learn.microsoft.com/ja-jp/graph/api/resources/federatedidentitycredential)、 [フェデレーション ID 資格情報の概要](https://learn.microsoft.com/ja-jp/graph/api/resources/federatedidentitycredentials-overview) |
| アプリケーション マニフェスト | リダイレクト URI、対象ユーザー、許可される許可の種類、トークン設定を宣言によって構成します。 | [アプリケーション マニフェスト リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest) | [application](https://learn.microsoft.com/ja-jp/graph/api/resources/application), [servicePrincipal](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal) |
| 委任された権限の付与 | ユーザーまたはテナントの委任されたスコープを承認します。 | [アクセス許可と同意の概要](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview) | [oAuth2PermissionGrant](https://learn.microsoft.com/ja-jp/graph/api/resources/oauth2permissiongrant) |
| アプリ ロールの割り当て | トークン ベースの承認のために、ユーザー、グループ、またはサービス プリンシパルにアプリ ロールを割り当てます。 | [アプリ ロールの概要](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps) | [appRoleAssignment](https://learn.microsoft.com/ja-jp/graph/api/resources/approleassignment) |
| 継続的アクセス評価 (CAE) | ユーザーサインアウト、パスワード変更、リスク検出などのイベントに対して、ほぼリアルタイムでトークン失効を有効にします。 | [継続的アクセス評価](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-continuous-access-evaluation) | [conditionalAccessPolicy](https://learn.microsoft.com/ja-jp/graph/api/resources/conditionalaccesspolicy) |
| 要求チャレンジ (ステップアップ) | セッションの途中で、より強力な認証または新しい要求を要求します。 | [要求チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge)、 [要求の検証](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-validation) | N/A (プロトコル レベル。 `claims` 要求パラメーターで通知) |

### 機能拡張サーフェイスの選択

次のガイダンスを使用して、シナリオに適合するサーフェスを決定します。

- **Microsoft Entra IDから取得した**要求を追加するには、[省略可能な要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)または[カスタム要求ポリシー](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-customization-custom-claims-policy)を使用します。
- **外部システムからソース化された要求を**追加するには、Azure Functions エンドポイントまたはその他の REST API によってサポートされる[カスタム クレーム プロバイダー](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-claims-provider-overview)を使用します。
- クライアント シークレットまたは証明書を使用する代わりに **外部ワークロード ID を信頼** するには、 [フェデレーション ID 資格情報](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)を構成します。
- 既存 **のトークンのセキュリティ イベント** (取り消されたセッション、リスク変更、パスワードリセット) に対応するには、 [継続的なアクセス評価](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-continuous-access-evaluation)を有効にします。
- セッション中 **に新しい認証を要求** するには、 [要求チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge)を発行します。

### プログラミング モデル

テーブル内のほとんどのサーフェスは、[Microsoft Graph アプリケーション](https://learn.microsoft.com/ja-jp/graph/api/resources/application)リソースと [servicePrincipal](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal) リソースを介して、または`policies`エンドポイントを介して構成されます。 認証ライブラリでは、これらのサーフェスは構成されません。MICROSOFT GRAPH SDK、[Microsoft Graph PowerShell SDK](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/overview)、または直接 REST 呼び出しを使用します。

カスタム認証拡張機能とトークン発行開始イベントを組み合わせたエンド ツー エンドの例については、「トークン発行開始イベントを [使用してカスタム要求プロバイダーを構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-extension-tokenissuancestart-configuration)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-saml-tokens"} -->
## SAML 2.0 トークン要求リファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-saml-tokens
- Summary: MICROSOFT ID プラットフォームによって発行された SAML 2.0 トークンに含まれる要求 (JWT に相当するものを含む) の詳細を含む要求リファレンス。

Microsoft ID プラットフォームは、各認証フローの処理で、いくつかの種類のセキュリティ トークンを出力します。 このドキュメントでは、SAML 2.0 トークンの形式、セキュリティ特性、および内容について説明します。

### SAML トークン内の要求

| 名前 | 同等の JWT 要求 | 説明 | 例 |
| --- | --- | --- | --- |
| 聴衆 | `aud` | トークンの目的の受信者。 トークンを受け取るアプリケーションは、対象ユーザーの値が正しいことを確認し、別の対象ユーザー向けのトークンを拒否する必要があります。 | `<AudienceRestriction>``<Audience>``https://contoso.com``</Audience>``</AudienceRestriction>` |
| 認証インスタント |  | 認証が行われた日時を記録します。 | `<AuthnStatement AuthnInstant="2011-12-29T05:35:22.000Z">` |
| 認証方法 | `amr` | トークンのサブジェクトが認証された方法を識別します。 | `<AuthnContextClassRef>``http://schemas.microsoft.com/ws/2008/06/identity/claims/authenticationmethod/password``</AuthnContextClassRef>` |
| 名前 | `given_name` | Microsoft Entra ユーザー オブジェクトに設定されている、ユーザーの最初または "指定された" 名前を提供します。 | `<Attribute Name="http://schemas.xmlsoap.org/ws/2005/05/identity/claims/givenname">``<AttributeValue>Frank<AttributeValue>` |
| グループ | `groups` | サブジェクトのグループ メンバーシップを表すオブジェクト ID を提供します。 これらの値は一意であり (オブジェクト ID を参照)、リソースへのアクセス許可の適用など、アクセスの管理に安全に使用できます。 グループ要求に含まれるグループは、アプリケーション マニフェストの "groupMembershipClaims" プロパティを使用して、アプリケーションごとに構成されます。 値が null の場合、すべてのグループが除外され、値 "SecurityGroup" にはディレクトリ ロールと Active Directory セキュリティ グループ メンバーシップが含まれます。値 "All" には、セキュリティ グループと Microsoft 365 配布リストの両方が含まれます。 **注**:  ユーザーが参加しているグループの数が制限を超えた場合 (SAML の場合は 150、JWT の場合は 200)、超過分の要求は、ユーザーのグループの一覧を含む Graph エンドポイントを指す要求ソースを追加します。 | `<Attribute Name="http://schemas.microsoft.com/ws/2008/06/identity/claims/groups">``<AttributeValueaaaaaaaa-0000-1111-2222-bbbbbbbbbbbb</AttributeValue>` |
| グループ超過インジケーター | `groups:src1` | 長さ制限はありませんが、トークンに対して大きすぎるトークン要求の場合は、ユーザーの完全なグループ リストへのリンクが含まれます。 SAML の場合、これは `groups` 要求の代わりに新しい要求として追加されます。 **注**:  Azure AD Graph API は、Microsoft Graph API に置き換えられます。 同等のエンドポイントの詳細については、 [user: getMemberObjects](https://learn.microsoft.com/ja-jp/graph/api/directoryobject-getmemberobjects) を参照してください。 | `<Attribute Name=" http://schemas.microsoft.com/claims/groups.link">``<AttributeValue>https://graph.windows.net/{tenantID}/users/{userID}/getMemberObjects<AttributeValue>` |
| ID プロバイダー | `idp` | トークンのサブジェクトを認証した ID プロバイダーを記録します。 ユーザー アカウントが発行者とは異なるテナントにある場合を除き、この値は発行者要求の値と同じです。 | `<Attribute Name=" http://schemas.microsoft.com/identity/claims/identityprovider">``<AttributeValue>https://sts.windows.net/aaaabbbb-0000-cccc-1111-dddd2222eeee/<AttributeValue>` |
| IssuedAt | `iat` | トークンが発行された時刻を格納します。 トークンの鮮度を測定するためによく使用されます。 | `<Assertion ID="_d5ec7a9b-8d8f-4b44-8c94-9812612142be" IssueInstant="2014-01-06T20:20:23.085Z" Version="2.0" xmlns="urn:oasis:names:tc:SAML:2.0:assertion">` |
| 発行者 | `iss` | トークンを構築して返すセキュリティ トークン サービス (STS) を識別します。 Microsoft Entra ID が返すトークンでは、発行者は sts.windows.net。 発行者要求値の GUID は、Microsoft Entra ディレクトリのテナント ID です。 テナント ID は、ディレクトリの不変で信頼性の高い識別子です。 | `<Issuer>https://sts.windows.net/aaaabbbb-0000-cccc-1111-dddd2222eeee/</Issuer>` |
| 姓 | `family_name` | Microsoft Entra ユーザー オブジェクトで定義されているユーザーの姓、姓、またはファミリ名を提供します。 | `<Attribute Name=" http://schemas.xmlsoap.org/ws/2005/05/identity/claims/surname">``<AttributeValue>Miller<AttributeValue>` |
| 名前 | `unique_name` | トークンのサブジェクトを識別する、人が判読できる値を提供します。 この値はテナント内で一意であるとは限らず、表示目的でのみ使用するように設計されています。 | `<Attribute Name="http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name">``<AttributeValue>frankm@contoso.com<AttributeValue>` |
| オブジェクト ID | `oid` | Microsoft Entra ID のオブジェクトの一意識別子を格納します。 この値は変更不可で、再割り当ても再利用もできません。 オブジェクト ID を使用して、Microsoft Entra ID に対するクエリ内のオブジェクトを識別します。 | `<Attribute Name="http://schemas.microsoft.com/identity/claims/objectidentifier">``<AttributeValue>bbbbbbbb-1111-2222-3333-cccccccccccc<AttributeValue>` |
| 役割 | `roles` | グループ メンバーシップを通じて直接および間接的にサブジェクトに付与されたすべてのアプリケーション ロールを表し、ロールベースのアクセス制御を適用するために使用できます。 アプリケーション ロールは、アプリケーション マニフェストの `appRoles` プロパティを使用して、アプリケーションごとに定義されます。 各アプリケーション ロールの `value` プロパティは、ロール要求に表示される値です。 | `<Attribute Name="http://schemas.microsoft.com/ws/2008/06/identity/claims/role">` |
| サブジェクト | `sub` | トークンが情報をアサートするプリンシパル (アプリケーションのユーザーなど) を識別します。 サブジェクトは、Microsoft Entra ID が発行する SAML トークンに常に存在します。 [NameID 形式](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization#nameid-format)によっては、*この値を*使用して汎用承認システムのサブジェクトを識別できます (承認に[電子メール アドレスを使用する場合のリスク](https://msrc.microsoft.com/blog/2023/06/potential-risk-of-privilege-escalation-in-azure-ad-applications/)を参照してください)。`SubjectConfirmation` は要求ではありません。 トークンのサブジェクトの検証方法について説明します。 `Bearer` は、トークンの所有によってサブジェクトが確認されることを示します。 | `<Subject>``<NameID>S40rgb3XjhFTv6EQTETkEzcgVmToHKRkZUIsJlmLdVc</NameID>``<SubjectConfirmation Method="urn:oasis:names:tc:SAML:2.0:cm:bearer" />``</Subject>` |
| テナント ID | `tid` | トークンを発行したディレクトリ テナントを識別する、不変で再利用可能でない識別子。 この値を使用して、マルチテナント アプリケーションのテナント固有のディレクトリ リソースにアクセスできます。 たとえば、この値を使用して、Graph API の呼び出しでテナントを識別できます。 | `<Attribute Name="http://schemas.microsoft.com/identity/claims/tenantid">``<AttributeValue>aaaabbbb-0000-cccc-1111-dddd2222eeee<AttributeValue>` |
| トークンの有効期間 | `nbf`、`exp` | トークンが有効な時間間隔を定義します。 トークンを検証するサービスでは、現在の日付がトークンの有効期間内にあることを確認する必要があります。それ以外の場合は、トークンを拒否する必要があります。 このサービスでは、Microsoft Entra ID とサービスの間のクロック時間 ("時間スキュー") の違いを考慮するために、トークンの有効期間の範囲を超えて最大 5 分間許可される場合があります。 | `<Conditions``NotBefore="2013-03-18T21:32:51.261Z"``NotOnOrAfter="2013-03-18T22:32:51.261Z"``>` |

### SAML トークンのサンプル

これは、一般的な SAML トークンのサンプルです。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<t:RequestSecurityTokenResponse xmlns:t="http://schemas.xmlsoap.org/ws/2005/02/trust">
    <t:Lifetime>
        <wsu:Created xmlns:wsu="https://docs.oasis-open.org/wss/2004/01/oasis-200401-wss-wssecurity-utility-1.0.xsd">2014-12-24T05:15:47.060Z</wsu:Created>
        <wsu:Expires xmlns:wsu="https://docs.oasis-open.org/wss/2004/01/oasis-200401-wss-wssecurity-utility-1.0.xsd">2014-12-24T06:15:47.060Z</wsu:Expires>
    </t:Lifetime>
    <wsp:AppliesTo xmlns:wsp="http://schemas.xmlsoap.org/ws/2004/09/policy">
        <EndpointReference xmlns="https://www.w3.org/2005/08/addressing">
            <Address>https://contoso.onmicrosoft.com/MyWebApp</Address>
        </EndpointReference>
    </wsp:AppliesTo>
    <t:RequestedSecurityToken>
        <Assertion xmlns="urn:oasis:names:tc:SAML:2.0:assertion" ID="_aaaaaaaa-0b0b-1c1c-2d2d-333333333333" IssueInstant="2014-12-24T05:20:47.060Z" Version="2.0">
            <Issuer>https://sts.windows.net/aaaabbbb-0000-cccc-1111-dddd2222eeee/</Issuer>
            <ds:Signature xmlns:ds="https://www.w3.org/2000/09/xmldsig#">
                <ds:SignedInfo>
                    <ds:CanonicalizationMethod Algorithm="https://www.w3.org/2001/10/xml-exc-c14n#" />
                    <ds:SignatureMethod Algorithm="https://www.w3.org/2001/04/xmldsig-more#rsa-sha256" />
                    <ds:Reference URI="#_aaaaaaaa-0b0b-1c1c-2d2d-333333333333">
                        <ds:Transforms>
                            <ds:Transform Algorithm="https://www.w3.org/2000/09/xmldsig#enveloped-signature" />
                            <ds:Transform Algorithm="https://www.w3.org/2001/10/xml-exc-c14n#" />
                        </ds:Transforms>
                        <ds:DigestMethod Algorithm="https://www.w3.org/2001/04/xmlenc#sha256" />
                        <ds:DigestValue>E3fH4iJ5kL6mN7oP8qR9sT0uV1wX2y/nDY=</ds:DigestValue>
                    </ds:Reference>
                </ds:SignedInfo>
                <ds:SignatureValue>aB1cD2eF3gH4i...J5kL6-mN7oP8qR==</ds:SignatureValue>
                <KeyInfo xmlns="https://www.w3.org/2000/09/xmldsig#">
                    <X509Data>
                        <X509Certificate>C2dE3fH4iJ5kL6mN7oP8qR9sT0uV1w</X509Certificate>
                    </X509Data>
                </KeyInfo>
            </ds:Signature>
            <Subject>
                <NameID Format="urn:oasis:names:tc:SAML:2.0:nameid-format:persistent">m_H3naDei2LNxUmEcWd0BZlNi_jVET1pMLR6iQSuYmo</NameID>
                <SubjectConfirmation Method="urn:oasis:names:tc:SAML:2.0:cm:bearer" />
            </Subject>
            <Conditions NotBefore="2014-12-24T05:15:47.060Z" NotOnOrAfter="2014-12-24T06:15:47.060Z">
                <AudienceRestriction>
                    <Audience>https://contoso.onmicrosoft.com/MyWebApp</Audience>
                </AudienceRestriction>
            </Conditions>
            <AttributeStatement>
                <Attribute Name="http://schemas.microsoft.com/identity/claims/objectidentifier">
                    <AttributeValue>aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb</AttributeValue>
                </Attribute>
                <Attribute Name="http://schemas.microsoft.com/identity/claims/tenantid">
                    <AttributeValue>aaaabbbb-0000-cccc-1111-dddd2222eeee</AttributeValue>
                </Attribute>
                <Attribute Name="http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name">
                    <AttributeValue>sample.admin@contoso.onmicrosoft.com</AttributeValue>
                </Attribute>
                <Attribute Name="http://schemas.xmlsoap.org/ws/2005/05/identity/claims/surname">
                    <AttributeValue>Admin</AttributeValue>
                </Attribute>
                <Attribute Name="http://schemas.xmlsoap.org/ws/2005/05/identity/claims/givenname">
                    <AttributeValue>Sample</AttributeValue>
                </Attribute>
                <Attribute Name="http://schemas.microsoft.com/ws/2008/06/identity/claims/groups">
                    <AttributeValue>5581e43f-6096-41d4-8ffa-04e560bab39d</AttributeValue>
                    <AttributeValue>07dd8a89-bf6d-4e81-8844-230b77145381</AttributeValue>
                    <AttributeValue>0e129f4g-6b0a-4944-982d-f776000632af</AttributeValue>
                    <AttributeValue>3ee07328-52ef-4739-a89b-109708c22fb5</AttributeValue>
                    <AttributeValue>329k14b3-1851-4b94-947f-9a4dacb595f4</AttributeValue>
                    <AttributeValue>6e32c650-9b0a-4491-b429-6c60d2ca9a42</AttributeValue>
                    <AttributeValue>f3a169a7-9a58-4e8f-9d47-b70029v07424</AttributeValue>
                    <AttributeValue>8e2c86b2-b1ad-476d-9574-544d155aa6ff</AttributeValue>
                    <AttributeValue>1bf80264-ff24-4866-b22c-6212e5b9a847</AttributeValue>
                    <AttributeValue>4075f9c3-072d-4c32-b542-03e6bc678f3e</AttributeValue>
                    <AttributeValue>76f80527-f2cd-46f4-8c52-8jvd8bc749b1</AttributeValue>
                    <AttributeValue>0ba31460-44d0-42b5-b90c-47b3fcc48e35</AttributeValue>
                    <AttributeValue>edd41703-8652-4948-94a7-2d917bba7667</AttributeValue>
                </Attribute>
                <Attribute Name="http://schemas.microsoft.com/identity/claims/identityprovider">
                    <AttributeValue>https://sts.windows.net/aaaabbbb-0000-cccc-1111-dddd2222eeee/</AttributeValue>
                </Attribute>
            </AttributeStatement>
            <AuthnStatement AuthnInstant="2014-12-23T18:51:11.000Z">
                <AuthnContext>
                    <AuthnContextClassRef>urn:oasis:names:tc:SAML:2.0:ac:classes:Password</AuthnContextClassRef>
                </AuthnContext>
            </AuthnStatement>
        </Assertion>
    </t:RequestedSecurityToken>
    <t:RequestedAttachedReference>
        <SecurityTokenReference xmlns="https://docs.oasis-open.org/wss/2004/01/oasis-200401-wss-wssecurity-secext-1.0.xsd" xmlns:d3p1="https://docs.oasis-open.org/wss/oasis-wss-wssecurity-secext-1.1.xsd" d3p1:TokenType="http://docs.oasis-open.org/wss/oasis-wss-saml-token-profile-1.1#SAMLV2.0">
            <KeyIdentifier ValueType="http://docs.oasis-open.org/wss/oasis-wss-saml-token-profile-1.1#SAMLID">_aaaaaaaa-0b0b-1c1c-2d2d-333333333333</KeyIdentifier>
        </SecurityTokenReference>
    </t:RequestedAttachedReference>
    <t:RequestedUnattachedReference>
        <SecurityTokenReference xmlns="https://docs.oasis-open.org/wss/2004/01/oasis-200401-wss-wssecurity-secext-1.0.xsd" xmlns:d3p1="https://docs.oasis-open.org/wss/oasis-wss-wssecurity-secext-1.1.xsd" d3p1:TokenType="http://docs.oasis-open.org/wss/oasis-wss-saml-token-profile-1.1#SAMLV2.0">
            <KeyIdentifier ValueType="http://docs.oasis-open.org/wss/oasis-wss-saml-token-profile-1.1#SAMLID">_aaaaaaaa-0b0b-1c1c-2d2d-333333333333</KeyIdentifier>
        </SecurityTokenReference>
    </t:RequestedUnattachedReference>
    <t:TokenType>http://docs.oasis-open.org/wss/oasis-wss-saml-token-profile-1.1#SAMLV2.0</t:TokenType>
    <t:RequestType>http://schemas.xmlsoap.org/ws/2005/02/trust/Issue</t:RequestType>
    <t:KeyType>http://schemas.xmlsoap.org/ws/2005/05/identity/NoProofKey</t:KeyType>
</t:RequestSecurityTokenResponse>
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-third-party-cookies-spas"} -->
## ブラウザーでサードパーティの Cookie ブロックを処理する方法 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-third-party-cookies-spas
- Summary: サードパーティの Cookie が許可されなくなった場合のシングルページ アプリ (SPA) 認証。

多くのブラウザーでは、 *サードパーティの cookie*、ブラウザーのアドレスバーに表示されているドメイン以外のドメインに対する要求の cookie がブロックされています。 これらのクッキーは、*クロスドメイン Cookie* とも呼ばれます。 このブロックにより、暗黙的なフローが中断され、ユーザーを正常にサインインさせるための新しい認証パターンが必要になります。 Microsoft ID プラットフォームでは、サードパーティの Cookie がブロックされている場合にユーザーのサインインを維持するために、Proof Key for Code Exchange (PKCE) と更新トークンで認証コード フローを使用します。 この承認コード フローと Proof Key for Code Exchange アプローチは、暗黙的なフローよりも推奨されます。

### インテリジェント追跡保護 (ITP) とプライバシー サンドボックスとは

Apple Safari では、[Intelligent Tracking Protection](https://webkit.org/tracking-prevention-policy/) (*ITP*) と呼ばれるプライバシー保護機能が既定でオンになっています。 Chrome には、[プライバシー サンドボックス](https://developers.google.com/privacy-sandbox/overview)というブラウザー プライバシー イニシアティブがあります。 これらのイニシアティブには、ブラウザーによって異なる多数のブラウザー プライバシーに関する取り組みがあり、タイムラインも異なります。 どちらの取り組みでも、ドメインをまたがる要求の "サードパーティ" Cookie をブロックしており、Safari と Brave は既定でサードパーティ Cookie をブロックしています。 最近、Chrome は[サードパーティ Cookie の既定でのブロック](https://privacysandbox.com/open-web/#the-privacy-sandbox-timeline)を開始することを発表しました。 プライバシー サンドボックスには、[パーティション分割ストレージ](https://developers.google.com/privacy-sandbox/3pcd/storage-partitioning)への変更とサードパーティ Cookie のブロックが含まれています。

一般的な形式のユーザー追跡は、バックグラウンドで iframe をサードパーティ サイトに読み込み、Cookie を使用してインターネット経由でユーザーを関連付けることによって行われます。 残念ながら、このパターンは、シングルページ アプリ (SPA) で[暗黙的なフロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow)を実装するための標準的な方法でもあります。 ユーザーのプライバシーを保護するためにサードパーティの Cookie をブロックするブラウザーは、SPA の機能をブロックすることもできます。 サードパーティの Cookie のブロックと、それに関連するセキュリティ リスクのため、SPA での暗黙的なフローの使用は推奨されなくなりました。

この記事で概説するソリューションは、これらすべてのブラウザー、またはサードパーティの Cookie がブロックされるあらゆる場所で機能します。

### ソリューションの概要

SPA でユーザーの認証を続行するには、アプリ開発者が[認可コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)を使用する必要があります。 認可コード フローでは、ID プロバイダーによってコードが発行され、SPA でアクセス トークンと更新トークンのコードが引き換えられます。 アプリで新しいトークンが必要な場合は、[更新トークンのフロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#refresh-the-access-token)を使って新しいトークンを取得できます。 JavaScript v2.0 以上用の Microsoft Authentication Library (MSAL) では、SPA の認可コード フローを実装し、マイナー更新を行って、MSAL.js 1.x の代わりとして、そのまま使用することができます。 SPA を暗黙的なコード フローから認証コード フローに移行するには、[移行ガイド](https://learn.microsoft.com/ja-jp/entra/identity-platform/migrate-spa-implicit-to-auth-code)を参照してください。

Microsoft ID プラットフォームの場合、SPA とネイティブ クライアントでは以下の同様のプロトコル ガイダンスに従います。

- [PKCE コード チャレンジ](https://tools.ietf.org/html/rfc7636)を使用する
    - Microsoft ID プラットフォーム上の SPA では、PKCE が "*必須*" となります。 ネイティブおよび Confidential クライアントでは、PKCE が "*推奨*" されます。
- クライアント シークレットを使用しない

SPA にはさらに 2 つの制約があります。

- ログイン エンドポイントで CORS を有効にするには、[リダイレクト URI が `spa` という種類としてマークされている必要があります](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#redirect-uris-for-single-page-apps-spas)。
- `spa` リダイレクト URI に認可コード フローを通じて発行される更新トークンには、90 日の有効期間ではなく、24 時間の有効期間があります。

[Image: シングル ページ アプリとセキュリティ トークン サービス エンドポイントの間の OAuth 2 認証コード フローを示す図。]

### パフォーマンスと UX への影響

暗黙的なフローを使用する一部のアプリケーションでは、`prompt=none` を使ってログイン iframe を開くことで、リダイレクトすることなくサインインが試行されます。 ほとんどのブラウザーでは、この要求で、現在サインインしているユーザーのトークンを使用して応答します (同意が得られていることが前提)。 このパターンは、アプリケーションでユーザーをサインインさせるためのフル ページ リダイレクトが不要であり、パフォーマンスとユーザー エクスペリエンスが向上することを意味していました。この場合、ユーザーは Web ページにアクセスし、既にサインインしています。 サードパーティの Cookie がブロックされている場合、iframe の `prompt=none` はオプションではなくなるため、アプリケーションでは、サインイン パターンを調整して認可コードを発行する必要があります。

サードパーティの Cookie がない場合、サインインを実現するには、次の 2 つの方法があります。

- **フル ページ リダイレクト**
    - SPA の最初の読み込み時に、セッションがまだ存在しない場合 (またはセッションの有効期限が切れている場合) に、ユーザーをサインイン ページにリダイレクトします。 ユーザーのブラウザーではログイン ページにアクセスし、ユーザー セッションを含む Cookie を提示してから、フラグメントのコードとトークンを使用してアプリケーションに再びリダイレクトします。
    - このリダイレクトによって、SPA が 2 回読み込まれることになります。 SPA のキャッシュのベスト プラクティスに従って、アプリが 2 度にわたって完全にダウンロードされないようにします。
    - アプリで JavaScript ペイロードを完全にアンパックして実行する前に、ログイン セッションを確認し、ログイン ページにリダイレクトするアプリではプリロード シーケンスを使用することを検討してください。
- **ポップアップ**
    - フル ページ リダイレクトのユーザー エクスペリエンス (UX) がアプリケーションで機能しない場合は、ポップアップを使用して認証を扱うことを検討してください。
    - 認証後にポップアップでアプリケーションへのリダイレクトが完了すると、リダイレクト ハンドラーのコードによって、アプリケーションで使用するためにローカル ストレージに認証コードとトークンが格納されます。 MSAL.js では、ほとんどのライブラリの場合と同様に、認証用のポップアップがサポートされています。
    - ブラウザーではポップアップのサポートが減少しているため、最も信頼性の高いオプションではない場合があります。 ブラウザーの要件を満たすには、ポップアップを作成する前にユーザーと SPA とのやり取りが必要になる場合があります。

Apple では、元のウィンドウからサードパーティの Cookie にアクセスできるようにするための一時的な互換性修正プログラムとして、[ポップアップ手法について説明](https://webkit.org/blog/8311/intelligent-tracking-prevention-2-0/)しています。 Apple は今後、アクセス許可のこの移転をなくす可能性がありますが、このガイダンスには影響しません。

ここでは、ログイン ページへのファースト パーティのナビゲーションとしてポップアップが使用されているため、セッションが検出され、認可コードを提供できます。 そのため、今後も引き続きご利用いただけるはずです。

開発者は、サード パーティの Cookie がブロックされたときに `prompt=none` エラーの割合が高くなることを期待して、 を引き続き使用できます。 サイレント トークンの取得中にエラーが発生した場合は、常に [対話型メソッド フォールバック](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-js-prompt-behavior)を使用することをおすすめします。

#### Iframe の使用

Web アプリ の一般的なパターンでは、iframe を使用して 1 つのアプリを別のアプリケーションに埋め込みます。最上位レベルのフレーム ハンドルはユーザーを認証し、iframe でホストされるアプリケーションは、ユーザーがサインインしていることを信頼し、暗黙的なフローを使用してトークンを警告なしにフェッチします。 ただし、ブラウザーでサードパーティの Cookie が有効になっているかブロックされているかに関係なく、この想定にはいくつかの注意事項があります。

サードパーティの Cookie がブロックされている場合、サイレント トークンの取得は機能しなくなりました。つまり、iframe に埋め込まれたアプリケーションでは、埋め込みフレーム内のログイン ページに移動できないため、ポップアップを使用してユーザーのセッションにアクセスするように切り替える必要があります。

親アプリから iframed アプリにユーザー (アカウント) ヒントを渡すことにより、同じオリジン *と* クロスオリジンのJavaScript スクリプト API アクセスで、iframeのアプリ と親アプリの間でシングルサインオンを実現できます。 詳細については、「GitHub の MSAL.js リポジトリの[iframアプリでの MSAL.js の使用](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/iframe-usage.md)」を参照してください。

### ブラウザーでの更新トークンのセキュリティへの影響

クロスサイト スクリプティング (XSS) 攻撃または JS パッケージの侵害により、更新トークンが盗まれ、有効期限が切れるか失効するまでリモートで使用される可能性があります。 アプリケーション開発者には、クロスサイト スクリプティングに対するアプリケーションのリスクを軽減する責任があります。 盗まれた更新トークンのリスクを最小限に抑えるために、SPA には 24 時間のみ有効なトークンが発行されます。 24 時間後、アプリでは、ログイン ページにアクセスするために最上位フレームを介して新しい認証コードを取得する必要があります。

この有効期間が制限された更新トークンのパターンは、セキュリティと低下した UX のバランスを取るために選ばれました。 更新トークンやサードパーティの Cookie がないと、新しいトークンまたは追加のトークンが必要になったときに、認可コード フロー ([OAuth セキュリティのベスト プラクティス ドラフト](https://tools.ietf.org/html/draft-ietf-oauth-security-topics-14)で推奨) が煩雑になります。 トークンが期限切れになるたび (Microsoft ID プラットフォームのトークンの場合、通常は 1 時間ごと) に、すべてのシングル トークンでフル ページ リダイレクトまたはポップアップが必要になります。

### ユーザーの種類固有の軽減策

すべてのユーザーとアプリケーションがサードパーティの Cookie による影響を一様に受けるわけではありません。 アーキテクチャまたはデバイスの管理により、サード パーティの Cookie なしでトークンを更新するためのサイレント呼び出しを実行できるシナリオがいくつかあります。

*マネージド エンタープライズ デバイス*のシナリオでは、特定のブラウザーとプラットフォームの組み合わせで、[デバイスの条件付きアクセス](https://learn.microsoft.com/ja-jp/azure/active-directory/conditional-access/concept-conditional-access-conditions#supported-browsers)がサポートされます。 認証状態はブラウザーではなくデバイスから取得できるため、デバイス ID を適用することで、サードパーティの Cookie の必要性を最小限に抑えることができます。

*Azure AD B2C アプリケーション*のシナリオの場合、お客様はアプリケーションのドメインに合わせて[カスタム ログイン ドメイン](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/custom-domain?pivots=b2c-user-flow)を設定できます。 このシナリオでは、Cookie が同じドメイン (`login.contoso.com` から `app.contoso.com` など) に残るため、ブラウザーはサードパーティの Cookie をブロックしません。

### サード パーティの Cookie のないフロント チャネル ログアウトに関する制限事項

SPA からユーザーをサインアウトする場合、MSAL.js では、[ポップアップ メソッドまたはリダイレクト ログアウト メソッド](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-sign-in?tabs=javascript2#sign-out-with-a-pop-up-window)を使用することをおすすめします。 これにより、サーバーとブラウザー ストレージの認証セッションがクリアされますが、サードパーティの Cookie にアクセスしないと、一部のフェデレーション アプリケーションでサインアウトが同時に表示されないリスクが生じます。 これは、[OpenID Front-Channel Logout 1.0 仕様](https://openid.net/specs/openid-connect-frontchannel-1_0.html#ThirdPartyContent)の既知の制限です。 これがユーザーにとって意味することは、同じユーザーに対して他のアプリケーションのアクセス トークンが既にある場合、有効期限が切れるまでは引き続き有効であるということです。 ユーザーがタブ A のアプリケーション A からログアウトしたとしても、アクセス トークンの残りの有効期間中は、タブ B のアプリケーション B には引き続きログイン済みと表示されます。 アプリケーション B のトークンの有効期限が切れ、新しいトークンを取得するためにサーバーへの呼び出しが行われると、アプリケーション B はサーバーからセッションの有効期限が切れたという応答を受け取り、ユーザーに認証を求めます。

Microsoft のサインアウト ページと[インターネット プライバシーのベスト プラクティス](https://support.microsoft.com/en-us/windows/protect-your-privacy-on-the-internet-ffe36513-e208-7532-6f95-a3b1c8760dfa)では、ユーザーがアプリケーションからログアウトした後にすべてのブラウザー ウィンドウを閉じることをおすすめしています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reference-v2-libraries"} -->
## Microsoft ID プラットフォームの認証ライブラリ - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries
- Summary: Microsoft ID プラットフォームと互換性のあるクライアント ライブラリとミドルウェアの一覧。 これらのライブラリを使用して、ユーザーのサインイン (認証) と保護された Web API アクセス (認可) のサポートをアプリケーションに追加します。

次の表は、いくつかのアプリケーションの種類に対する Microsoft 認証ライブラリのサポートを示しています。 これには、ライブラリ ソース コードへのリンク、アプリのプロジェクトのパッケージを取得する場所、ライブラリでユーザーのサインイン (認証)、保護された Web API へのアクセス (認可)、またはその両方がサポートされるかどうかが含まれます。

Microsoft ID プラットフォームは、[認定 OpenID プロバイダ](https://openid.net/certification/)として OpenID Foundation に認定されています。 Microsoft Authentication Library (MSAL) や Microsoft がサポートしている別のライブラリではないライブラリを使用する場合は、[認定 OpenID Connect 実装](https://openid.net/developers/certified/)のものを選択します。

[OAuth 2.0 または OpenID Connect 1.0](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols) の独自のプロトコルレベル実装を手作業でコーディングする場合は、各標準の仕様におけるセキュリティの考慮事項に細心の注意を払い、[Microsoft SDL](https://www.microsoft.com/securityengineering/sdl/) に見られるような安全なソフトウェア設計と開発の手法に従ってください。

### シングルページ アプリケーション (SPA)

シングルページ アプリケーションは、ブラウザー上で完全に実行され、ページ データ (HTML、CSS、JavaScript) を動的に、またはアプリケーションの読み込み時にフェッチします。 Web API を呼び出して、バックエンド データ ソースとやり取りできます。

SPA のコードは完全にブラウザーで実行されるため、シークレットを安全に格納できない*パブリック クライアント*と見なされます。

| 言語/フレームワーク | プロジェクトGitHub | パッケージ | 取得開始 | ユーザーのサインイン | Web API へのアクセス |
| --- | --- | --- | --- | --- | --- |
| 反応する | [MSAL React](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-react)^2^ | [msal-react](https://www.npmjs.com/package/@azure/msal-react) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] |
| JavaScript | [MSAL.js](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-browser)^2^ | [msal-browser](https://www.npmjs.com/package/@azure/msal-browser) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] |
| Angular（アンギュラー） | [MSAL Angular](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular)^2^ | [msal-angular](https://www.npmjs.com/package/@azure/msal-angular) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] |

### Web アプリケーション

Web アプリケーションでは、HTML、CSS、および JavaScript を生成し、ユーザーの Web ブラウザーに送信してレンダリングするサーバーでコードを実行します。 ユーザーの ID は、ユーザーのブラウザー (フロントエンド) と Web サーバー (バックエンド) の間のセッションとして保持されます。

Web アプリケーションのコードは Web サーバー上で実行されるため、シークレットを安全に格納できる*機密クライアント*と見なされます。

| 言語/フレームワーク | プロジェクトGitHub | パッケージ | 取得開始 | ユーザーのサインイン | Web API へのアクセス | 一般提供 (GA)*または*パブリック プレビュー^1^ |
| --- | --- | --- | --- | --- | --- | --- |
| .NET | [MSAL.NET](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet) | [Microsoft.Identity.クライアント](https://www.nuget.org/packages/Microsoft.Identity.Client) | — | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できません。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| .NET | [Microsoft.IdentityModel](https://github.com/AzureAD/azure-activedirectory-identitymodel-extensions-for-dotnet) | [Microsoft.IdentityModel](https://www.nuget.org/packages?q=Microsoft.IdentityModel) | — | [Image: ライブラリは、ユーザー サインインの ID トークンを要求できません。]^2^ | [Image: ライブラリは、保護された Web API のアクセス トークンを要求できません。]^2^ | GA |
| ASP.NET Core | [マイクロソフト.アイデンティティ.Web](https://github.com/AzureAD/microsoft-identity-web) | [マイクロソフト.アイデンティティ.Web](https://www.nuget.org/packages/Microsoft.Identity.Web) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-dotnet-core-sign-in) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| Java | [MSAL4J](https://github.com/AzureAD/microsoft-authentication-library-for-java) | [msal4j](https://central.sonatype.com/artifact/com.microsoft.azure/msal4j) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-java-sign-in) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| 春 | spring-cloud-azure-starter-active-directory を する | spring-cloud-azure-starter-active-directory を する | [チュートリアル](https://learn.microsoft.com/ja-jp/azure/developer/java/spring-framework/configure-spring-boot-starter-java-app-with-azure-active-directory) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| Node.js | [MSAL ノード](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) | [msal-node](https://www.npmjs.com/package/@azure/msal-node) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-nodejs-sign-in) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| Python | [MSAL Python](https://github.com/AzureAD/microsoft-authentication-library-for-python) | [msal](https://pypi.org/project/msal) | — | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| Python | [同一性](https://github.com/rayluo/identity) | [同一性](https://pypi.org/project/identity/) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-python-flask) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | -- |

^(1)^[オンライン サービスのユニバーサル ライセンス条項](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)は、"パブリック プレビュー" のライブラリに適用されます。

^(2)^[Microsoft.IdentityModel](https://github.com/AzureAD/azure-activedirectory-identitymodel-extensions-for-dotnet) ライブラリはトークンの "検証" のみを行います。ID やアクセス トークンを要求することはできません。

### デスクトップ アプリケーション

デスクトップ アプリケーションは通常は、ユーザー インターフェイスを表示するバイナリ (コンパイル済み) コードであり、ユーザーのデスクトップで実行されるように意図されています。

デスクトップ アプリケーションはユーザーのデスクトップで実行されるため、シークレットを安全に保存できない*パブリック クライアント*と見なされます。

| 言語/フレームワーク | プロジェクトGitHub | パッケージ | 取得開始 | ユーザーのサインイン | Web API へのアクセス | 一般提供 (GA)*または*パブリック プレビュー^1^ |
| --- | --- | --- | --- | --- | --- | --- |
| 電子 | [MSAL Node.js](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) | [msal-node](https://www.npmjs.com/package/@azure/msal-node) | — | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | パブリック プレビュー |
| Java | [MSAL4J](https://github.com/AzureAD/microsoft-authentication-library-for-java) | [msal4j](https://mvnrepository.com/artifact/com.microsoft.azure/msal4j) | — | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| macOS (Swift/Obj-C) | [iOS および macOS 用の MSAL](https://github.com/AzureAD/microsoft-authentication-library-for-objc) | [MSAL](https://cocoapods.org/pods/MSAL) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-ios) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| UWP | [MSAL.NET](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet) | [Microsoft.Identity.クライアント](https://www.nuget.org/packages/Microsoft.Identity.Client) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-windows-uwp) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| WPF | [MSAL.NET](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet) | [Microsoft.Identity.クライアント](https://www.nuget.org/packages/Microsoft.Identity.Client) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-windows-desktop) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |

^1^[オンライン サービスのユニバーサル ライセンス条項](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)は、"パブリック プレビュー" のライブラリに適用されます。

### モバイル アプリケーション

モバイル アプリケーションは通常、ユーザー インターフェイスを表示するバイナリ (コンパイル済み) コードであり、ユーザーのモバイル デバイスで実行されるように意図されています。

モバイル アプリケーションはユーザーのモバイル デバイスで実行されるため、シークレットを安全に保存できない*パブリック クライアント*と見なされます。

| プラットフォーム | プロジェクトGitHub | パッケージ | 取得開始 | ユーザーのサインイン | Web API へのアクセス | 一般提供 (GA)*または*パブリック プレビュー^1^ |
| --- | --- | --- | --- | --- | --- | --- |
| Android (Java) | [MSAL アンドロイド](https://github.com/AzureAD/microsoft-authentication-library-for-android) | [MSAL](https://mvnrepository.com/artifact/com.microsoft.identity.client/msal) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-mobile-app-android-sign-in) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| Android (Kotlin) | [MSAL アンドロイド](https://github.com/AzureAD/microsoft-authentication-library-for-android) | [MSAL](https://mvnrepository.com/artifact/com.microsoft.identity.client/msal) | — | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| iOS (Swift/Obj-C) | [iOS および macOS 用の MSAL](https://github.com/AzureAD/microsoft-authentication-library-for-objc) | [MSAL](https://cocoapods.org/pods/MSAL) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-ios) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できます。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |

^1^[オンライン サービスのユニバーサル ライセンス条項](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)は、"パブリック プレビュー" のライブラリに適用されます。

### サービス/デーモン

サービスとデーモンは、サーバー間およびその他の無人 (*ヘッドレス* とも呼ばれます) 通信でよく使用されます。 キーボードの前にユーザーがいて資格情報を入力したりリソースへのアクセスを同意したりすることがないため、これらのアプリケーションでは、Web API のリソースへの認可済みアクセスを要求するときに、ユーザーではなくそれ自身として認証されます。

サーバーで実行されるサービスまたはデーモンは、シークレットを安全に格納できる*機密クライアント*と見なされます。

| 言語/フレームワーク | プロジェクトGitHub | パッケージ | 取得開始 | ユーザーのサインイン | Web API へのアクセス | 一般提供 (GA)*または*パブリック プレビュー^1^ |
| --- | --- | --- | --- | --- | --- | --- |
| .NET | [MSAL.NET](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet) | [Microsoft.Identity.クライアント](https://www.nuget.org/packages/Microsoft.Identity.Client/) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-dotnet-acquire-token) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できません。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| Java | [MSAL4J](https://github.com/AzureAD/microsoft-authentication-library-for-java) | [msal4j](https://javadoc.io/doc/com.microsoft.azure/msal4j/latest/index.html) | — | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できません。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| Node | [MSAL ノード](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) | [msal-node](https://www.npmjs.com/package/@azure/msal-node) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-console-app-nodejs-acquire-token) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できません。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| Python | [MSAL Python](https://github.com/AzureAD/microsoft-authentication-library-for-python) | [msal-python](https://github.com/AzureAD/microsoft-authentication-library-for-python) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-app-python-acquire-token) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できません。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |

^1^[オンライン サービスのユニバーサル ライセンス条項](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)は、"パブリック プレビュー" のライブラリに適用されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/refresh-tokens"} -->
## Microsoft ID プラットフォームで更新トークンを使用する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/refresh-tokens
- Summary: Microsoft ID プラットフォームで使用される更新トークンについて説明します。

更新トークンを使用して、現在のアクセス トークンの有効期限が切れたときに、新しいアクセス トークンと更新トークンのペアを取得します。 クライアントは保護されたリソースにアクセスするためのアクセス トークンを取得するときに、更新トークンも受け取ります。

更新トークンは、他のリソースの追加のアクセス トークンを取得するのにも使用されます。 更新トークンは、ユーザーとクライアントの組み合わせにバインドされていますが、リソースまたはテナントには関連付けられていません。 クライアントは更新トークンを使用して、リソースとテナントの任意の組み合わせで、権限があればアクセス トークンを取得することができます。 更新トークンは暗号化され、Microsoft ID プラットフォームでのみ読み取ることができます。

### トークンの有効期間

更新トークンの有効期間は構成できません。 Microsoft Entra IDは、クライアント アプリケーションの種類、認証フロー、およびアップストリームの資格情報失効Microsoft Entra ID検証できるかどうかに基づいて有効期間を決定します。 次の表に、各シナリオの有効期間を示します。

更新トークンは、使用するたびに新しいトークンに置き換えられます。 Microsoft ID プラットフォームでは、古い更新トークンが、新しいアクセス トークンを取得するために使用されるときに失効になりません。 古い更新トークンは、新しい更新トークンを取得した後に安全に削除します。 更新トークンは、アクセス トークンやアプリケーション資格情報と同様に安全に保存されている必要があります。

注

`spa` として登録されたリダイレクト URI に送信される更新トークンは、24 時間後に期限切れになります。 初期更新トークンを使用して取得された追加の更新トークンは、その有効期限を引き継ぎます。そのため、24 時間ごとに新しい更新トークンを取得するために、対話型認証を使用して認可コード フローを再実行するようにアプリを準備する必要があります。 ユーザーは自分の資格情報を入力する必要はなく、通常は関連するユーザー エクスペリエンスも表示されず、アプリケーションを再度読み込むだけです。 ブラウザーは、ログイン セッションを表示するために、最上位フレームでサインイン ページにアクセスする必要があります。 これは、[サード パーティの Cookie をブロックするブラウザーのプライバシー機能](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-third-party-cookies-spas)のためです。

#### 公開クライアントと機密クライアント、フェデレーション ユーザー

[パブリック クライアントと機密クライアント](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications#public-client-and-confidential-client-authorization)の違いは、アプリケーションの資格情報を保護し、認証サーバーに対して安全に認証を行う能力の有無にあります。 機密クライアントはサーバー上で動作し、自身の ID を証明するために使用する資格情報を保護することができます。 パブリック クライアントはユーザー デバイスまたはブラウザーで実行され、アプリケーション シークレットを安全に保持することはできません。 リダイレクト URI のスキームやプラットフォームによって、クライアントが「公開」か「非公開」かを定義しません。

| ユーザーとフェデレーションの種類 | 機密クライアント | パブリック クライアント (非 SPA) | シングルページ アプリケーション (SPA) |
| --- | --- | --- | --- |
| **メンバー ユーザー** (メール OTP を除く) | 90 日間 | 90 日間 | 24 時間 |
| **Microsoft Entra から Microsoft Entra B2B ゲスト** | 90 日間 | 90 日 (Microsoft Entra IDはホーム テナントの失効を確認できます) | 24 時間 |
| **直接 SAML フェデレーション** | 90 日間 | **12 時間** (SAML では、資格情報の再検証用のアップストリーム更新トークンは提供されません) | 24 時間 |
| **直接 OIDC またはソーシャル フェデレーション** (Google や Apple など) | 90 日間 | アップストリームの IdP が更新トークンを返した場合: **90 日間**。アップストリームの IdP から更新トークンが返されない場合 (たとえば、IdP が初期の同意時にのみ更新トークンを発行する場合など): **12 時間** | 24 時間 |
| **電子メール ワンタイム パスコード認証** | 24 時間 | 24 時間 | 24 時間 |

**12 時間**の制限は、上流のフェデレーション アカウントが侵害されたり無効化されたりし、Microsoft Entra ID がユーザーの状態を再検証するための上流の更新トークンを保有していない場合に、パブリック クライアントのセッションを保護します。 アプリケーションで長いセッション継続性が必要な場合は、クライアント デバイスで有効期間の長い更新トークンを保持するのではなく、機密性の高いバックエンド Web アプリケーションを使用します。

### トークンの有効期限

更新トークンは、有効期間が経過すると自動的に期限切れになります。 また、有効期限が切れる前に、サインイン サービスによっていつでも取り消すことができます。 アプリでは、ユーザーを対話型サインイン プロンプトにリダイレクトして再認証し、新しいトークンを取得することで、このような失効を適切に処理する必要があります。

#### トークンの失効

資格情報の変更、ユーザーの操作、または管理者の操作が原因で、サーバーが更新トークンを取り消す場合があります。 更新トークンは、機密クライアント (右端の列) に発行されるトークンと、パブリック クライアント (他のすべての列) に発行されるトークンの 2 つのクラスに分類されます。

| 変更 | パスワードに基づくクッキー | パスワードに基づくトークン | パスワードに基づかないクッキー | パスワードに基づかないトークン | クライアント機密トークン |
| --- | --- | --- | --- | --- | --- |
| パスワードが期限切れ | 存続 | 存続 | 存続 | 存続 | 存続 |
| ユーザーによるパスワードの変更 | 取り消し | 取り消し | 存続 | 存続 | 存続 |
| ユーザーがSSPRである | 取り消し | 取り消し | 存続 | 存続 | 存続 |
| 管理者がパスワードをリセットする (Azure portal) | 取り消し | 取り消し | 存続 | 存続 | 存続 |
| 管理者がパスワードをリセットする (Microsoft Entra 管理センター) | 取り消し | 取り消し | 存続 | 取り消し | 存続 |
| 管理者がパスワードをリセットする (M365 管理センター) | 取り消し | 取り消し | 存続 | 取り消し | 取り消し |
| ユーザーが更新トークンを取り消す | 取り消し | 取り消し | 取り消し | 取り消し | 取り消し |
| 管理者がユーザーのすべての更新トークンを無効にする | 取り消し | 取り消し | 取り消し | 取り消し | 取り消し |
| シングル サインアウト | 取り消し | 存続 | 取り消し | 存続 | 存続 |

管理者パスワードのリセット後にユーザーの更新トークンを取り消すには、管理者は、Microsoft Entra 管理センターのユーザーの [**概要**] ページで [**セッションの取り消し**] を選択できます。 このアクションにより、パスワード以外の認証によって発行されたトークンを含め、すべての更新トークンが取り消されます。 詳細については、「 [ユーザー アクセスの取り消し](https://learn.microsoft.com/ja-jp/entra/identity/users/users-revoke-access)」を参照してください。

注

リソース テナント内の B2B ユーザーの更新トークンは取り消されません。 このトークンはホーム テナントで取り消す必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/reply-url"} -->
## リダイレクト URI (応答 URL) のベスト プラクティスと制限事項 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/reply-url
- Summary: Microsoft ID プラットフォーム でのリダイレクト URI に関するベスト プラクティスと制限についての説明。

Microsoft ID プラットフォームと統合するアプリケーションを構築する場合は、リダイレクト URI を構成する方法を理解することが不可欠です。 この記事では、リダイレクト URI のベスト プラクティス、サポートされる構成、制限事項に関する包括的なガイドを提供します。 Web、モバイル、デスクトップのどちらのアプリケーションを開発する場合でも、この記事は、セキュリティ要件を満たすようにリダイレクト URI を正しく構成するのに役立ちます。

### リダイレクト URI とは

リダイレクト URI (応答 URL) は、ユーザーが正常に承認され、アクセス トークンを付与された後で、Microsoft Entra 認証サーバーからユーザーに送信される場所です。 ユーザーをサインインさせるには、アプリケーションで、リダイレクト URI をパラメーターとして指定してログイン要求を送信する必要があります。これにより、ユーザーが正常にサインインした後、認証サーバーによってユーザーがリダイレクトされ、ログイン要求で指定されたリダイレクト URI にアクセス トークンが発行されます。

たとえば、運用 Web アプリケーションでは、多くの場合、リダイレクト URI は、アプリが実行されているパブリック エンドポイント (例: `https://contoso.com/auth-response`) です。 開発時には、アプリをローカルで実行するエンドポイント (例: `https://127.0.0.1/auth-response` または `http://localhost/auth-response`) も追加するのが一般的です。 不要な開発環境またはリダイレクト URI が運用環境のアプリで公開されていないことを確認します。 これを行うには、開発用と本番環境用に別々のアプリ登録を行います。

### リダイレクト URI をアプリ登録に追加する必要がある理由

セキュリティ上の理由から、認証サーバーは、アプリ登録に追加されていない URI にユーザーをリダイレクトしたり、トークンを送信したりしません。 Microsoft Entra ログイン サーバーは、アプリ登録に追加されたリダイレクト URI に対してのみ、ユーザーのリダイレクトおよびトークンの送信を行います。 ログイン要求で指定されたリダイレクト URI が、アプリケーションで追加したリダイレクト URI と一致しない場合、`AADSTS50011: The reply URL specified in the request does not match the reply URLs configured for the application` などのエラー メッセージが表示されます。

エラー コードについて詳しくは、「[Microsoft Entra 認証と承認のエラー コード](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes)」をご覧ください。

### アプリの登録にリダイレクト URI を追加する必要がありますか?

リダイレクト URI をアプリ登録に追加する必要があるかどうかは、アプリケーションで使用される認証プロトコルによって異なります。 アプリケーションで次の認証プロトコルが使用されている場合は、適切なリダイレクト URI をアプリ登録に追加する必要があります。

- [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)
- [OAuth 2.0 クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)
- [OAuth 2.0 の暗黙的な許可フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow)
- [OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc)
- [シングル サインオン SAML プロトコル](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-sign-on-saml-protocol)

アプリケーションで次の認証プロトコルまたは機能が使用されている場合は、リダイレクト URI をアプリ登録に追加する必要はありません。

- [ネイティブ認証](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-native-authentication)
- [OAuth 2.0 デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-device-code)
- [OAuth 2.0 On-Behalf-Of フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow)
- [OAuth 2.0 リソース所有者のパスワード資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc)
- [Windows 統合認証フロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/integrated-windows-authentication)
- [SAML 2.0 Identity Provider (IdP) for Single Sign On](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-saml-idp)

#### リダイレクト URI はどのプラットフォームに追加すればよいですか?

ビルドしているアプリケーションのアプリ登録に 1 つ以上のリダイレクト URI が含まれる場合は、[パブリック クライアント フロー構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications)を有効にする必要があります。 次の表は、アプリケーションを作成しているプラットフォームに基づいて、追加する必要がある、または追加してはならないリダイレクト URI の種類に関するガイダンスです。

##### Web アプリケーションのリダイレクト URI の構成

| アプリケーションの種類 | 一般的な言語/フレームワーク | アプリ登録でリダイレクト URI を追加する対象プラットフォーム |
| --- | --- | --- |
| ほとんどのアプリケーション ロジックがサーバー上で実行される従来の Web アプリケーション | Node.js、Web、ASP.NET、Python、Java、ASP.NET Core、PHP、Ruby、Blazor Server | Web |
| 主に Web API を使って Web サーバーと通信する、Web ブラウザーでほとんどのユーザー インターフェイス ロジックが実行されるシングルページ アプリケーション | JavaScript、Angular、React、Blazor WebAssembly、Vue.js | シングルページ アプリケーション (SPA) |

##### モバイルとデスクトップ アプリケーションのリダイレクト URI の構成

| アプリケーションの種類 | 一般的な言語/フレームワーク | アプリ登録でリダイレクト URI を追加するプラットフォーム |
| --- | --- | --- |
| この表の下で示すシナリオを除く iOS または macOS アプリ | Swift、Objective-C | iOS/macOS |
| Android アプリ | Java または Kotlin | Android |
| モバイル デバイスまたはデスクトップ マシンでネイティブに実行されるアプリ | Node.js electron, Windows デスクトップ, UWP, React Native, Android, iOS/macOS | モバイル アプリケーションとデスクトップ アプリケーション |

次のいずれかの方法を使用して iOS アプリをビルドしている場合は、**モバイルおよびデスクトップ アプリケーション**のプラットフォームを使用してリダイレクト URI を追加します。

- オープンソース SDK を使用する iOS アプリ (AppAuth)
- サポートされていないクロスプラットフォーム テクノロジを使用する iOS アプリ (Flutter)
- OAuth プロトコルを直接実装する iOS アプリ
- サポートされていないクロスプラットフォーム テクノロジを使用する macOS アプリ (Electron)

##### リダイレクト URI を必要としないアプリケーション

| アプリケーションの種類 | 例/メモ | 関連付けられた OAuth フロー |
| --- | --- | --- |
| キーボードがないデバイスで実行されているアプリケーション | スマート テレビ、IoT デバイス、またはプリンターで実行されているアプリケーション | デバイス コード フロー [詳細情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-device-code) |
| ユーザーを Entra でホストされているログイン Web サイトにリダイレクトし、Entra に安全な方法でユーザー パスワードを処理させる代わりに、ユーザーが直接入力するパスワードを処理するアプリケーション。 | このフローは、認可コード フローなどの他のより安全なフローほど安全でないため、それらを使用できない場合にのみ使う必要があります。 | リソース所有者のパスワード資格情報フロー ([詳細情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)) |
| Web アカウント マネージャーではなく Windows 統合認証フローを使用する、Windows 上、または Windows ドメイン (AD または Azure AD 参加済み) に接続されたマシン上で実行されるデスクトップまたはモバイル アプリケーション | ユーザーが Entra 資格情報を使って Windows PC システムにサインインした後で自動的にサインインする必要があるデスクトップまたはモバイル アプリケーション | Windows 統合認証フロー ([詳細情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)) |

### Microsoft Entra アプリケーションのリダイレクト URI の制限は何ですか？

テナント管理者は、スキーム、ドメイン、ワイルドカードの制限など、[アプリ管理ポリシーを通じて追加のリダイレクト URI 制限](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-app-management-redirect-uri-restrictions)を適用できます。 これらのポリシーはアプリ構成の変更を制御し、以下のプラットフォーム要件を置き換えることはありません。

Microsoft Entra アプリケーション モデルでは、リダイレクト URI に対して以下の制限が指定されています。

- リダイレクト URI はスキーム `https` で始まる必要があります。ただし、一部の localhost リダイレクト URI は例外です。
- リダイレクト URI では大文字と小文字が区別され、実行中のアプリケーションの URL パスと大文字と小文字まで一致する必要があります。

    *例*:

    - アプリケーションがそのパスの一部として `.../abc/response-oidc` を含む場合は、リダイレクト URI で `.../ABC/response-oidc` を指定しないでください。 Web ブラウザーでは大文字と小文字を区別を区別するものとしてパスが処理されるため、`.../abc/response-oidc` に関連付けられている cookie は、大文字と小文字が一致しない `.../ABC/response-oidc` URL にリダイレクトされた場合に除外される可能性があります。
- パス セグメントで構成 "*されていない*" リダイレクト URI は、応答に末尾のスラッシュ ('`/`') が付加されて返されます。 これは、応答モードが `query` または `fragment` の場合にのみ適用されます。

    *例*:

    - `https://contoso.com` は次のように返されます。 `https://contoso.com/`
    - `http://localhost:7071` は `http://localhost:7071/` として返されます
- パス セグメントを含むリダイレクト URI は、応答で末尾のスラッシュが*付加されません*。

    *例*:

    - `https://contoso.com/abc` は次のように返されます。 `https://contoso.com/abc`
    - `https://contoso.com/abc/response-oidc` は次のように返されます。 `https://contoso.com/abc/response-oidc`
- リダイレクト URI は特殊文字を *サポートしていません* - `! $ ' ( ) , ;`
- リダイレクト URI は、国際化ドメイン名を*サポートしません*

#### リダイレクト URI の最大数と URI の長さ

セキュリティ上の理由から、リダイレクト URI の最大数は増やせません。 シナリオ上、許可される最大制限を超えるリダイレクト URI が必要な場合は、解決方法として次の状態パラメーター アプローチを検討してください。 次の表では、Microsoft ID プラットフォームでアプリ登録に追加できるリダイレクト URI の最大数を示します。

| サインイン中のアカウント | リダイレクト URI の最大数 | 説明 |
| --- | --- | --- |
| いずれかの組織の Microsoft Entra テナント内の Microsoft の職場または学校向けアカウント | 256 | `signInAudience` フィールドがアプリケーション マニフェストで *AzureADMyOrg* または *AzureADMultipleOrgs* のいずれかに設定されている |
| Microsoft の個人用アカウント、職場用アカウント、学校用アカウント | 100 | `signInAudience` フィールドがアプリケーション マニフェストで *AzureADandPersonalMicrosoftAccount* に設定されている |

アプリの登録に追加するリダイレクト URI ごとに最大 256 文字を使用できます。

#### アプリケーション オブジェクトとサービス プリンシパル オブジェクトのリダイレクト URI の比較

- *常に* リダイレクト URI をアプリケーション オブジェクトにのみ追加します。
- サービス プリンシパル オブジェクトがアプリケーション オブジェクトと同期すると、これらの値が削除される可能性があるため、サービス プリンシパルにリダイレクト URI 値を追加*しないでください*。 これは、2 つのオブジェクトの間の同期をトリガーする更新操作のために発生する可能性があります。

#### リダイレクト URI におけるクエリ パラメーターのサポート

アプリケーションのリダイレクト URI にクエリ パラメーターが*許可*されるのは、サインインするユーザーが職場または学校アカウントを有するユーザー*のみ*の場合です。

Outlook.com (Hotmail)、Messenger、OneDrive、MSN、Xbox Live、Microsoft 365 など、個人用 Microsoft アカウントを使ってユーザーをサインインさせるように構成されたアプリ登録では、リダイレクト URI でクエリ パラメーター*を使用できません*。

| アプリ登録のサインイン対象ユーザー | リダイレクト URI でクエリ パラメーターをサポート |
| --- | --- |
| この組織ディレクトリのみに含まれるアカウント (Contoso のみ - シングル テナント) |  |
| 任意の組織ディレクトリ (任意の Microsoft Entra ディレクトリ - マルチテナント) 内のアカウント |  |
| 任意の組織のディレクトリ (Microsoft Entra ディレクトリ - マルチテナント) 内のアカウントと、個人用の Microsoft アカウント (Skype、Xbox など) |  |
| 個人用 Microsoft アカウントのみ |  |

### サポートされているスキーム

**HTTPS**: HTTPS スキーム (`https://`) は、すべての HTTP ベースのリダイレクト URI でサポートされています。

**HTTP**: HTTP スキーム (`http://`) は *localhost* URI *でのみ*サポートされており、アクティブなローカル アプリケーションの開発とテスト中にのみ使用する必要があります。

| リダイレクト URI の例 | 有効性 |
| --- | --- |
| `https://contoso.com` | 有効 |
| `https://contoso.com/abc/response-oidc` | 有効 |
| `https://localhost` | 有効 |
| `http://contoso.com/abc/response-oidc` | 無効 |
| `http://localhost` | 有効 |
| `http://localhost/abc` | 有効 |

#### Localhost の例外

[RFC 8252 のセクション 8.3](https://tools.ietf.org/html/rfc8252#section-8.3) と [7.3](https://tools.ietf.org/html/rfc8252#section-7.3) に従って、"loopback" または "localhost" リダイレクト URI には、次の 2 つの特別な考慮事項があります。

1. `http` リダイレクトがデバイスから離れることがないため、URI スキームは許容されます。 そのため、次の両方の URI を使用できます。

    - `http://localhost/myApp`
    - `https://localhost/myApp`
2. ネイティブ アプリケーションでは一時的なポート範囲が必要になることが多いため、localhost リダイレクト URI の照合のためにポート コンポーネント ( `:5001` や `:443`など) は無視されます。 その結果、これらの URI はすべて同等と見なされます。

    - `http://localhost/MyApp`
    - `http://localhost:1234/MyApp`
    - `http://localhost:5000/MyApp`
    - `http://localhost:8080/MyApp`

    これは、localhost リダイレクト URI *に対してのみ* 当てはまります。 それ以外の場合は、リダイレクト URI の照合時にポート コンポーネントは無視 *されません* 。

開発の観点から見ると、これはいくつかのことを意味します。

- ポートのみが異なる場合は、複数の localhost リダイレクト URI を登録しないでください。 ログイン サーバーは任意に 1 つを選択し、その登録されたリダイレクト URI に関連付けられている動作を使用します (たとえば、 `web`、 `native`、 `spa` 型のリダイレクトなど)。

    これは、同じアプリケーションの登録で異なる認証フロー (認可コードの付与と暗黙のフローなど) を使用する場合に特に重要です。 各リダイレクト URI に適切な応答動作を関連付けるには、ログイン サーバーでリダイレクト URI を区別できる必要があり、ポートのみが異なる場合はそれをできません。
- 複数のリダイレクト URI を localhost に登録して開発中にさまざまなフローをテストする場合は、URI の "*パス*" コンポーネントを使用してそれらを区別します。 たとえば、`http://localhost/MyWebApp` は `http://localhost/MyNativeApp` と一致しません。
- IPv6 ループバック アドレス (`[::1]`) は、現在サポートされていません。

##### localhost より 127.0.0.1 が推奨されています

ファイアウォールの正しくない構成や、ネットワーク インターフェイスの名前変更によって、アプリが動作不能になるのを防ぐには、リダイレクト URI で `127.0.0.1` ではなく IP リテラル ループバック アドレス `localhost` を使います。 たとえば、`https://127.0.0.1`。

ただし、Azure portal の **[リダイレクト URI]** テキスト ボックスを使って、`http` スキームを使うループバックベースのリダイレクト URI を追加することはできません。

[Image: 許可されていない http ベースのループバック リダイレクト URI を示すAzure ポータルのエラー ダイアログ]

`http` スキームを使用する `127.0.0.1` ループバック アドレスのリダイレクト URI を追加するには、現在のところアプリケーション マニフェストで [replyUrlsWithType 属性](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest#replyurlswithtype-attribute)を変更する必要があります。

### リダイレクト URI のワイルドカードに関する制限事項

`https://*.contoso.com` のようなワイルドカード URI は、便利に思えることもありますが、セキュリティへの影響のため、回避する必要があります。 OAuth 2.0 仕様 ([セクション 3.1.2 of RFC 6749](https://tools.ietf.org/html/rfc6749#section-3.1.2)) によると、リダイレクト エンドポイント URI は絶対 URI にする必要があります。 そのため、構成されたワイルドカード URI がリダイレクト URI と一致すると、リダイレクト URI 内のクエリ文字列とフラグメントが削除されます。

ワイルドカード URI は、現在、個人用 Microsoft アカウントと職場または学校のアカウントにサインインするように構成されているアプリの登録ではサポートされていません。 ただし、組織の Microsoft Entra テナントで、職場または学校のアカウントのみをサインインするように構成されているアプリの場合は、ワイルドカード URI が許可されています。

職場または学校のアカウントにサインインするアプリの登録に、ワイルドカードを含むリダイレクト URI を追加するには、Azure portal の **[アプリの登録]** で、アプリケーション マニフェスト エディターを使用します。 マニフェスト エディターを使用して、ワイルドカードを含むリダイレクト URI を設定することも可能ですが、RFC 6749 のセクション 3.1.2 に準拠することを*強く*お勧めします。 絶対 URI のみを使用するようにしてください。

シナリオ上、許可される最大制限を超えるリダイレクト URI が必要な場合は、ワイルドカードを含むリダイレクト URI を追加する代わりに、次の状態パラメーター アプローチを検討してください。

#### 状態パラメーターを使用する

いくつかのサブドメインがあり、シナリオ上それが必要である場合は、認証成功時にユーザーを開始時と同じページにリダイレクトしますが、状態パラメーターを使用すると便利な場合があります。

このアプローチでは、

1. 認証エンドポイントから受け取ったセキュリティ トークンを処理する "共有" リダイレクト URI を各アプリケーションに対して作成します。
2. アプリケーションでは、状態パラメーターで、アプリケーション固有のパラメーター (ユーザーの起点になったサブドメイン URL やブランド情報のような任意のもの) を送信できます。 状態パラメーターの使用時は、[RFC 6749 のセクション 10.12](https://tools.ietf.org/html/rfc6749#section-10.12) で規定されている CSRF 保護に備えてください。 セキュリティとプライバシーのために、状態パラメーターに URL やその他の機密データを直接配置しないでください。 代わりに、localStorage や sessionStorage などのブラウザー ストレージに格納されているデータに対応するキーまたは識別子を使用します。 この方法により、アプリは認証後に必要なデータを安全に参照できます。
3. アプリケーション固有のパラメーターには、アプリケーションでユーザーに適切なエクスペリエンスをレンダリングするため、つまりアプリケーションの適切な状態を構築するために必要な情報がすべて含まれます。 Microsoft Entra 承認エンドポイントにより状態パラメーターから HTML が取り除かれるため、このパラメーターで HTML の内容を渡さないでください。
4. Microsoft Entra ID は、"共有" リダイレクト URI に応答を送信するとき、状態パラメーターをアプリケーションに送り返します。
5. その後、アプリケーションでは、state パラメーターの値を使用して、ユーザーをさらにどの URL に誘導するかを判断できます。 CSRF 対策のために検証してください。

警告

この手法では、セキュリティを侵害されたクライアントが状態パラメーターで送信された追加パラメーターを変更し、ユーザーを別の URL にリダイレクトすることを許します。これは RFC 6819 に説明がある[オープン リダイレクターの脅威](https://tools.ietf.org/html/rfc6819#section-4.2.4)です。 そのため、クライアントは状態を暗号化するか、リダイレクト URI に含まれるドメイン名をトークンと比べて検証するなど、何か他の手段で状態を検証することによって、これらのパラメーターを保護する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/retire-service-principal-less-authentication"} -->
## サービス プリンシパルレス認証の廃止 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/retire-service-principal-less-authentication
- Summary: サービス プリンシパルレス認証の廃止に対してテナント管理者が実行する必要がある軽減手順について説明します。

2026 年 3 月から、Microsoft Entra ID はサービス プリンシパルなしでアプリ認証をサポートしなくなります。 この記事では、退職に備える方法について説明します。 テナント管理者は、影響を受けるアプリを特定し、サービス プリンシパルを作成し、加えた変更を確認します。

### 前提条件

- **アプリケーション管理者**または**クラウド アプリケーション管理者**ロールが割り当てられているアカウント。

### サービス プリンシパルなしでアプリ認証をブロックする

Microsoft Entra ID は、認証するテナントにサービス プリンシパルがない Microsoft 以外のすべてのマルチテナント アプリケーションの認証をブロックします。 このシナリオは、サービス プリンシパルレス認証とも呼ばれます。 この動作は、Microsoft 以外のほとんどのアプリケーションで既に無効になっています。 この変更は、残りのいくつかの例外に対処し、予防的なセキュリティ対策です。

サービス プリンシパルのないアプリ認証を使用すると、マルチテナント クライアント アプリケーションは、オブジェクト識別子 (オブジェクト ID) 要求なしでテナントからアプリ専用トークンを取得できます。 ほとんどの場合、サービス プリンシパルが存在しないことは、アプリにデータへのアクセス許可が付与されていないことを意味し、これは無害です。 ただし、ターゲット API が不適切な承認チェックを実装している場合はまれに、この機能によって不正アクセスが発生する可能性があります。 Microsoft は、Microsoft が公開した API がこの種の不正使用に対して脆弱でないことを既に確認しています。 この動作を無効にすると、承認チェックが不十分な Microsoft 以外の API も完全に保護されます。

さらに、すべてのアプリケーションが認証するすべてのテナントにサービス プリンシパルが必要であるという要件を適用することで、条件付きアクセス ポリシーを使用してこれらのアプリを個別にターゲットにする機能など、すべてのアクセスに対するテナント管理者のガバナンスを容易にします。

依存しているアプリケーションがテナントのサービス プリンシパルなしで認証されている場合は、中断を回避するために **2026 年 3 月 31 日より前** に動作する必要があります。

**廃止に関する最新の情報については、「[Microsoft Entra ID でサービス プリンシパルが必須に | Microsoft コミュニティ ハブ](https://techcommunity.microsoft.com/blog/microsoft-entra-blog/service-principal-required-for-microsoft-entra-id/4405796/)」を参照してください 。**

### サインイン ログを使用して、サービス プリンシパルなしで認証されているアプリケーションを見つける

注

アクションは、"サービス プリンシパル サインイン" (アプリ専用) サインイン ログにサービス プリンシパルが見つからないアプリの認証にのみ必要です。 *ユーザー* サインイン ログには、サービス プリンシパルなしで認証されている Microsoft アプリケーションとサービスが含まれます。 Microsoft アプリによるサービス プリンシパルを使用しないサインインと認証は想定されており、お客様によるアクションは必要ありません。

まず、一覧表示されているリソースへの名前付きアプリケーションによるアクセスが必要であることを確認する必要があります。 アプリケーションのサインイン アクティビティは、サインイン [ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-sign-ins)を使用してリソース テナントの管理者が確認できます。 サービス プリンシパルのない認証を行うアプリケーションのサービス プリンシパル ID は、リソース テナントのサインイン ログに `00000000-0000-0000-0000-000000000000` として表示されます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com/)に移動します。
2. 左側のナビゲーション パネルで、**Entra ID**&gt;**監視と健康**&gt;**サインインログに移動します**。
3. [ **サービス プリンシパルのサインイン** ] タブに移動します。
4. **サービス プリンシパル ID** でフィルター処理し、入力フィールドに`00000000-0000-0000-0000-000000000000`を入力します。
5. 日付範囲を **[過去 1 か月]** に設定します。
6. ログ エントリをクリックして詳細を表示し、アプリの **アプリケーション ID を識別します**。 これは次の手順で必要になります。

[Image: MICROSOFT Entra 管理センターのサインイン ログ ページを示すスクリーンショット。SP レス認証サインインで抽出するフィルターが適用されています。]

### サービス プリンシパルを作成する

サービス プリンシパルなしで認証するアプリケーションを特定したら、サインイン ログの詳細を使用して、想定されているかどうかを判断し、テナントでの認証を続行する必要があります。

アプリを認識せず、ブロックする場合は、アプリの [サービス プリンシパルを作成](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/create-service-principal-cross-tenant?pivots=msgraph-powershell) し、 [サービス プリンシパルを無効にします](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/disable-user-sign-in-portal?pivots=portal)。 アプリのサービス プリンシパルを無効にすると、テナント内のそのアプリによる今後のサインインと認証の試行がすべてブロックされます。

### 加えた変更を確認する

アプリケーションに対してアクションを実行すると、サインイン ログにアプリの新しいサービス プリンシパル ID が含まれるようになり、一意の英数字 GUID が `aaaaaaaa-bbbb-cccc-1111-222222222222`形式になります。 これにより、アプリがテナントにサービス プリンシパルを持ち、今後の変更の影響を受けないことが確認されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/saml-claims-customization"} -->
## SAML トークン クレームをカスタマイズする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization
- Summary: エンタープライズ アプリケーションの SAML トークンで Microsoft ID プラットフォームによって発行された要求をカスタマイズする方法について説明します。

Microsoft ID プラットフォームでは、アプリケーション ギャラリーとカスタム アプリケーションのほとんどの事前に統合されたアプリケーションで [シングル サインオン (SSO)](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/what-is-single-sign-on) がサポートされています。 ユーザーが SAML 2.0 プロトコルを使用して Microsoft ID プラットフォーム経由でアプリケーションに対する認証を行うと、アプリケーションにトークンが送信されます。 アプリケーションはトークンを検証し、ユーザー名とパスワードの入力を求める代わりに、そのトークンを使ってユーザーをサインインさせます。

これらの SAML トークンには、クレームと呼ばれるユーザーに関する情報が含 *まれています*。 要求とは、そのユーザーに発行するトークンの中にあるユーザーに関する ID プロバイダーが提示した情報を指します。 SAML トークンでは、通常、"クレーム" のデータは SAML 属性ステートメントに含まれています。 通常、ユーザーの一意の ID は、名前識別子 (`nameID`) とも呼ばれる SAML サブジェクトで表されます。

既定では、Microsoft ID プラットフォームにより、ユーザーを一意に識別できるユーザー名 (別名: ユーザー プリンシパル名) を値として持つクレームを含む SAML トークンがアプリケーションに対して発行されます。 また、SAML トークンには、ユーザーのメール アドレスや姓名を含む他のクレームも含まれています。

### クレームを表示または編集する

アプリケーションの SAML トークンで発行されたクレームを表示または編集するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. **[Entra ID]**&gt;**[エンタープライズ アプリ]**&gt;**[すべてのアプリケーション]** を参照します。
3. アプリケーションを選択し、左側のメニューで **[シングル サインオン**] を選択し、[**属性と要求**] セクションで **[編集]** を選択します。

次の理由から、SAML トークンで発行されたクレームを編集することが必要な場合があります。

- そのアプリケーションでは、`NameIdentifier` または `nameID` クレームが、ユーザー名 (ユーザー プリンシパル名) 以外のものである必要がある。
- アプリケーションが、別の要求 URI または要求値のセットを必要とするように記述されている。

### `nameID` を編集します

名前識別子の値クレームを編集するには、次の手順に従います。

1. **[名前識別子の値]** ページを開きます。
2. 属性または属性に適用する変換を選択します。 必要に応じて、`nameID` クレームの形式を指定できます。

#### NameID の形式

SAML 要求に特定の形式の `NameIDPolicy` 要素が含まれている場合、Microsoft ID プラットフォームではその要求の形式が優先されます。

SAML 要求に `NameIDPolicy` 要素が含まれていない場合は、Microsoft ID プラットフォームによって、ユーザーが指定した形式の `nameID` が発行されます。 形式を指定しないと、Microsoft ID プラットフォームでは、選択されたクレーム ソースに関連付けられている既定のソース形式が使われます。 構成されたソース属性が `null`されると、Microsoft 識別プラットフォームは `userprincipalName`を使用します。 変換の結果が null または無効な値である場合、Microsoft Entra ID によって、`nameID` 内の永続的なペアワイズ識別子が送信されます。

[ **名前識別子の形式の選択** ] ドロップダウンから、次の表のいずれかのオプションを選択します。

| `nameID`の形式 | 説明 |
| --- | --- |
| **デフォルト** | Microsoft ID プラットフォームでは既定のソース形式が使われます。 |
| **粘り強い** | Microsoft ID プラットフォームでは、`Persistent` の形式として `nameID` が使用されます。 |
| **アドレス** | Microsoft ID プラットフォームでは、`EmailAddress` の形式として `nameID` が使用されます。 |
| **未指定** | Microsoft ID プラットフォームでは、`Unspecified` の形式として `nameID` が使用されます。 |
| **Windows domain qualified name (Windows ドメイン修飾名)** | Microsoft ID プラットフォームでは、`WindowsDomainQualifiedName` の形式が使用されます。 |

一時的な `nameID` もサポートされていますが、ドロップダウンで選択できず、Azure 側では構成できません。 `NameIDPolicy`属性の詳細については、「[シングル サインオン SAML プロトコル](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-sign-on-saml-protocol)」を参照してください。

#### 属性

`NameIdentifier` (または `nameID`) クレームの目的のソースを選択します。 次の表のオプションから選択できます。

| 名前 | 説明 |
| --- | --- |
| `Email` | ユーザーのメール アドレス。 |
| `userprincipalName` | ユーザーのユーザー プリンシパル名 (UPN)。 |
| `onpremisessamaccountname` | オンプレミスの Microsoft Entra ID から同期された SAM アカウント名。 |
| `objectid` | Microsoft Entra ID のユーザーのオブジェクト ID。 |
| `employeeid` | ユーザーの従業員 ID。 |
| `Directory extensions` | [Microsoft Entra Connect Sync を使用してオンプレミスの Active Directory から同期された](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-directory-extensions)ディレクトリ拡張機能。 |
| `Extension Attributes 1-15` | Microsoft Entra スキーマを拡張するために使用されるオンプレミス拡張属性。 |
| `pairwiseid` | 永続的な形式のユーザー識別子。 |

識別子の値の詳細については、このページで後述するソースごとの有効な ID 値を示す表を参照してください。

任意の定数値 (静的な値) を任意のクレームに割り当てることができます。 定数値を割り当てるには、次の手順に従います。

1. [ **属性と要求** ] ブレードで、変更する必要な要求を選択します。
2. 組織に従って **ソース属性** に引用符なしで定数値を入力し、[ **保存]** を選択します。 定数値が表示されます。

#### ディレクトリ スキーマ拡張

ディレクトリ スキーマ拡張属性を非条件付き/条件付き属性として構成することもできます。 単一値または複数値のディレクトリ スキーマ拡張属性をクレームとして構成するには、次の手順に従います。

1. [ **属性と要求** ] ブレードで、[ **新しい要求の追加** ] を選択するか、既存の要求を編集します。
2. アプリケーション ピッカーから、拡張プロパティが定義されているソース アプリケーションを選択します。
3. [ **追加]** を選択して、選択内容を要求に追加します。
4. [ **保存]** をクリックして変更をコミットします。

### 特別なクレームの変換

特別なクレームの変換関数を使用できます。

| Function | 説明 |
| --- | --- |
| **ExtractMailPrefix()** | メール アドレスまたはユーザー プリンシパル名からドメイン サフィックスを除去します。 この関数は、渡されたユーザー名の最初の部分のみを抽出します (例: joe\_smith@contoso.com ではなく "joe\_smith")。 |
| **ToLower()** | 選択した属性の文字を小文字に変換します。 |
| **ToUpper()** | 選択した属性の文字を大文字に変換します。 |

### アプリケーション固有のクレームを追加する

アプリケーション固有の要求を追加するには:

1. [ **属性と要求** ] ブレードで、[ **新しい要求の追加** ] を選択して、[ **ユーザー要求の管理** ] ページを開きます。
2. 要求の **名前** を入力します。 値は、SAML 仕様に従って URI パターンに厳密に従う必要はありません。URI パターンが必要な場合は、[ **名前空間]** フィールドに配置できます。
3. 要求の値を取得する **ソース** を選択します。 ソース属性のドロップダウンからユーザー属性を選択するか、または要求として生成する前にユーザー属性に変換を適用することができます。

### グループ要求を追加する

グループ クレームは、アプリまたはサービス プロバイダーがリソースにアクセスする際の承認の決定に使用されます。 グループ クレームを追加するには、次の手順に従います。

1. **[アプリの登録]** に移動し、グループ要求を追加するアプリを選択します。
2. [ **グループ要求の追加] を選択します**。
3. トークンに含めるグループの種類を選択します。 セキュリティ グループ、ディレクトリ グループ、または特定のアプリケーションに割り当てられたグループを追加できます。
4. グループ要求に含める値を選択し、[ **追加**] を選択します。

#### 要求の変換

ユーザー属性に変換を適用するには、次の手順を行います。

1. [ **要求の管理**] で、要求ソースとして *[変換* ] を選択し、[ **変換の管理** ] ページを開きます。
2. 変換ドロップダウンから関数を選択します。 選択した関数に応じて、変換で評価するパラメーターと定数値を指定します。
3. 適切なラジオ ボタンをクリックして、属性のソースを選択します。
4. 属性名をドロップダウンから選択します。
5. **ソースを複数値として扱う** チェックボックスは、変換をすべての値に適用するか、最初の値のみに適用するかを示すチェック ボックスです。 既定では、変換は複数値クレームの最初の要素にのみ適用されます。このチェックボックスをオンにすると、すべてに適用されます。 このチェックボックスは、複数の値を持つ属性に対してのみ有効になります (例: `user.proxyaddresses`)。
6. 複数の変換を適用するには、[ **変換の追加]** を選択します。 要求には、最大 2 つの変換を適用できます。 たとえば、最初に `user.mail` のメール プレフィックスを抽出できます。 次に、文字列を大文字にします。

次の関数を使用して、要求を変換できます。

| Function | 説明 |
| --- | --- |
| **ExtractMailPrefix()** | メール アドレスまたはユーザー プリンシパル名からドメイン サフィックスを除去します。 この関数は、渡されるユーザー名の最初の部分のみを抽出します。 たとえば、`joe_smith` の代わりに `joe_smith@contoso.com` となります。 |
| **Join()** | 2 つの属性を結合することで、新しい値を作成します。 必要に応じて、2 つの属性の間に区切り記号を使用できます。 `nameID`要求変換の場合、変換入力にドメイン部分がある場合、**Join()** 関数には特定の動作があります。 入力からドメイン部分を削除した後、区切り記号および選択されたパラメーターを結合します。 たとえば、変換の入力が `joe_smith@contoso.com`、区切り記号が `@`、パラメーターが `fabrikam.com` の場合、この入力の組み合わせでは `joe_smith@fabrikam.com` という結果になります。 |
| **ToLowercase()** | 選択した属性の文字を小文字に変換します。 |
| **ToUppercase()** | 選択した属性の文字を大文字に変換します。 |
| **Contains()** | 入力が指定した値と一致する場合、属性または定数を出力します。 一致しない場合は、別の出力を指定できます。 たとえば、値がユーザーのメール アドレスで、そこに `@contoso.com` というドメインが含まれる場合、そのクレームは出力し、それ以外の場合はユーザーのプリンシパル名を出力したいとします。 この関数を実行するには、`Parameter 1(input): user.email`、`Value: "@contoso.com"`、`Parameter 2 (output): user.email`、`Parameter 3 (output if there's no match): user.userprincipalname` の各値を構成します。 |
| **EndWith()** | 入力が指定した値で終わっている場合、属性または定数を出力します。 一致しない場合は、別の出力を指定できます。たとえば、ユーザーの従業員 ID が `000` で終わっている場合は従業員 ID を値とするクレームを出力し、それ以外の場合は拡張属性を出力するとします。 この関数を実行するには、`Parameter 1(input): user.employeeid`、`Value: "000"`、`Parameter 2 (output): user.employeeid`、`Parameter 3 (output if there's no match): user.extensionattribute1` の各値を構成します。 |
| **StartWith()** | 入力が指定した値で始まっている場合、属性または定数を出力します。 一致しない場合は、別の出力を指定できます。 たとえば、国または地域が `US` で始まっている場合はユーザーの従業員 ID を値とするクレームを出力し、それ以外の場合は拡張属性を出力するとします。 この関数を実行するには、`Parameter 1(input): user.country`、`Value: "US"`、`Parameter 2 (output): user.employeeid`、`Parameter 3 (output if there's no match): user.extensionattribute1` の各値を構成します。 |
| **Extract() - 照合後** | 指定した値との一致より後の部分文字列を返します。 たとえば、入力の値が `Finance_BSimon` で、一致する値が `Finance_` の場合、クレームの出力は `BSimon` です。 |
| **Extract() - 照合する前** | 指定した値との一致より前の部分文字列を返します。 たとえば、入力の値が `BSimon_US` で、一致する値が `_US` の場合、クレームの出力は `BSimon` です。 |
| **Extract() - 一致の間** | 指定した値との一致より前の部分文字列を返します。 たとえば、入力の値が `Finance_BSimon_US`、1 番目の一致する値が `Finance_`、2 番目の一致する値が `_US` の場合、クレームの出力は `BSimon` です。 |
| **ExtractAlpha() - プレフィックス** | 文字列のプレフィックスのアルファベット部分を返します。 たとえば、入力の値が `BSimon_123` の場合、`BSimon` が返されます。 |
| **ExtractAlpha() - サフィックス** | 文字列のサフィックスのアルファベット部分を返します。 たとえば、入力の値が `123_Simon` の場合、`Simon` が返されます。 |
| **ExtractNumeric() - プレフィックス** | 文字列のプレフィックスの数字部分を返します。 たとえば、入力の値が `123_BSimon` の場合、`123` が返されます。 |
| **ExtractNumeric() - サフィックス** | 文字列のサフィックスの数字部分を返します。 たとえば、入力の値が `BSimon_123` の場合、`123` が返されます。 |
| **IfEmpty()** | 入力が null または空の場合、属性または定数を出力します。 たとえば、ユーザーの従業員 ID が空の場合に、拡張属性に格納されている属性を出力するとします。 この関数を実行するには、`Parameter 1(input): user.employeeid`、`Parameter 2 (output): user.extensionattribute1`、`Parameter 3 (output if there's no match): user.employeeid` の各値を構成します。 |
| **IfNotEmpty()** | 入力が null または空ではない場合、属性または定数を出力します。 たとえば、ユーザーの従業員 ID が空ではない場合に、拡張属性に格納されている属性を出力するとします。 この関数を実行するには、`Parameter 1(input): user.employeeid`、`Parameter 2 (output): user.extensionattribute1` の各値を構成します。 |
| **Substring() - 固定長** | 指定した位置にある文字から始まる文字列要求の種類の一部が抽出され、指定した文字数が返されます。 `sourceClaim` は、実行する必要がある変換のクレーム ソースです。 `StartIndex` は、このインスタンス内の substring の 0 から始まる開始文字位置です。 `Length` は、substring の文字の長さです。 たとえば、`sourceClaim - PleaseExtractThisNow`、`StartIndex - 6`、`Length - 11` の場合、`ExtractThis` という出力が生成されます。 |
| **Substring() - EndOfString** | 指定した位置にある文字から始まる文字列要求の種類の一部が抽出され、指定した開始インデックスから要求の残りが返されます。 `sourceClaim` は、実行する必要がある変換のクレーム ソースです。 `StartIndex` は、このインスタンス内の substring の 0 から始まる開始文字位置です。 たとえば、`sourceClaim - PleaseExtractThisNow`、`StartIndex - 6` の場合、`ExtractThisNow` という出力が生成されます。 |
| **RegexReplace()** | 正規表現ベースのクレーム変換の詳細については、次のセクションを参照してください。 |

### 正規表現ベースのクレーム変換

正規表現を使用して要求を変換できます。 正規表現ベースの要求変換を使用する場合、最大 20 個の正規表現置換を行うことができます。

次の画像は、変換の第 1 レベルの例を示したものです。

[Image: 変換の最初のレベルのスクリーンショット。]

次の表に示すアクションは、変換の第 1 レベルに関する情報を提供します。これらは前の画像のラベルに対応しています。 [ **編集] を** 選択して要求変換ブレードを開きます。

| アクション | フィールド | 説明 |
| --- | --- | --- |
| `1` | `Transformation` | **[変換**] オプションから **RegexReplace()** オプションを選択して、要求変換に正規表現ベースの要求変換メソッドを使用します。 |
| `2` | `Parameter 1` | 正規表現変換の入力。 たとえば、`admin@fabrikam.com` のようなユーザー メール アドレスを含む user.mail。 |
| `3` | `Treat source as multivalued` | 一部の入力ユーザー属性は、複数値のユーザー属性になれます。 選択したユーザー属性が複数の値をサポートしていて、変換に複数の値を使用する場合は、[ **ソースを複数値として扱う**] を選択する必要があります。 オンにした場合は、すべての値が正規表現の照合に使われ、オフにした場合は、最初の値のみが使われます。 |
| `4` | `Regex pattern` | "パラメーター 1" として選ばれたユーザー属性の値に対して評価される正規表現。 たとえば、ユーザーのメール アドレスからユーザー エイリアスを抽出する正規表現は、`(?'domain'^.*?)(?i)(\@fabrikam\.com)$` と表されます。 |
| `5` | `Add additional parameter` | 複数のユーザー属性を変換に使用できます。 その場合、属性の値は正規表現の変換出力とマージされます。 最大 5 つの追加パラメーターがサポートされています。 |
| `6` | `Replacement pattern` | 置換パターンは、正規表現の結果に対するプレースホルダーを含むテキスト テンプレートです。 `{group-name}` のように、すべてのグループ名を中かっこで囲む必要があります。 たとえば、管理者は他のドメイン名 (例: `xyz.com`) と共にユーザーの別名を使い、国名をそれとマージしたいとします。 このケースでは、置換パターンは `{country}.{domain}@xyz.com` になります。`{country}` は入力パラメーターの値であり、`{domain}` は正規表現の評価からのグループ出力です。 このようなケースでは、予想される結果は `US.swmal@xyz.com` になります。 |

次の画像は、変換の 2 番目のレベルの例を示したものです。

[Image: 要求変換の第 2 レベルのスクリーンショット。]

次の表では、変換の 2 番目のレベルに関する情報を示します。 表に示されているアクションは、前の画像のラベルに対応しています。

| アクション | フィールド | 説明 |
| --- | --- | --- |
| `1` | `Transformation` | 正規表現ベースのクレーム変換は、第 1 の変換に限定されず、第 2 レベルの変換としても使用できます。 その他のいかなる変換方法も、最初の変換として使用できます。 |
| `2` | `Parameter 1` | **RegexReplace()** が第 2 レベル変換として選択されている場合、第 1 レベル変換の出力が第 2 レベル変換の入力として使用されます。 変換を適用するには、第 2 レベルの正規表現式が、第 1 の変換の出力と一致する必要があります。 |
| `3` | `Regex pattern` | **正規表現パターン** は、第 2 レベル変換の正規表現です。 |
| `4` | `Parameter input` | 第 2 レベルの変換に対するユーザー属性の入力。 |
| `5` | `Parameter input` | パラメーターが不要になった場合、管理者は選んだ入力パラメーターを削除できます。 |
| `6` | `Replacement pattern` | 置換パターンは、正規表現の結果グループ名、入力パラメーター グループ名、静的テキスト値のプレースホルダーを含むテキスト テンプレートです。 `{group-name}` のように、すべてのグループ名を中かっこで囲む必要があります。 たとえば、管理者は他のドメイン名 (例: `xyz.com`) と共にユーザーの別名を使い、国名をそれとマージしたいとします。 このケースでは、置換パターンは `{country}.{domain}@xyz.com` になります。`{country}` は入力パラメーターの値であり、{domain} は正規表現の評価からのグループ出力です。 このようなケースでは、予想される結果は `US.swmal@xyz.com` になります。 |
| `7` | `Test transformation` | RegexReplace() 変換は、 *パラメーター 1* に対して選択されたユーザー属性の値が **、Regex パターン** テキスト ボックスに指定された正規表現と一致する場合にのみ評価されます。 一致しない場合は、既定のクレーム値がトークンに追加されます。 入力パラメーター値に対して正規表現を検証するには、変換ブレード内でテスト エクスペリエンスを使用できます。 このテスト エクスペリエンスはダミー値でのみ動作します。 追加の入力パラメーターを使うと、実際の値ではなく、パラメーターの名前がテスト結果に追加されます。 テスト セクションにアクセスするには、[ **テスト変換**] を選択します。 |

次の図は、変換のテストの例を示したものです。

[Image: 変換のテストのスクリーンショット。]

次の表では、変換のテストに関する情報を示します。 表に示されているアクションは、前の画像のラベルに対応しています。

| アクション | フィールド | 説明 |
| --- | --- | --- |
| `1` | `Test transformation` | [閉じる] または [(X)] ボタンを選択してテスト セクションを非表示にし、ブレードで [ **テスト変換** ] ボタンをもう一度レンダリングします。 |
| `2` | `Test regex input` | 正規表現テストの評価に使われる入力を受け入れます。 正規表現ベースのクレーム変換が第 2 レベルの変換として構成されている場合、第 1 の変換の予想される出力を値として指定します。 |
| `3` | `Run test` | テスト正規表現入力が指定され、 **Regex パターン**、 **置換パターン** 、 **および入力パラメーター** が構成されたら、[ **テストの実行**] を選択して式を評価できます。 |
| `4` | `Test transformation result` | 評価に成功すると、テスト変換の出力が **テスト変換の結果** ラベルに対してレンダリングされます。 |
| `5` | `Remove transformation` | 2 番目のレベルの変換は、[変換の **削除**] を選択して削除できます。 |
| `6` | `Specify output if no match` | *正規表現*と一致しない**パラメーター 1** に対して正規表現入力値が構成されている場合、変換はスキップされます。 このような場合は、代替ユーザー属性を構成できます。これは、 **一致しない場合に出力を指定**するチェック をオンにして、要求のトークンに追加されます。 |
| `7` | `Parameter 3` | 一致しない場合に**「一致がない場合の出力を指定」が選択されているときに、**代替ユーザー属性を返す必要がある場合は、ドロップダウンを使用して代替ユーザー属性を選択できます。 このドロップダウンは **、パラメーター 3 (一致しない場合の出力)** に対して使用できます。 |
| `8` | `Summary` | ブレードの下部には、簡単なテキストで変換の意味を説明するフォーマットの概要が表示されます。 |
| `9` | `Add` | 変換の構成設定が検証されたら、[ **追加**] を選択して要求ポリシーに保存できます。 [**要求の管理**] ブレードで **[保存]** を選択して変更を保存します。 |

RegexReplace() 変換は、グループ要求変換でも使用できます。

#### RegexReplace() 変換の検証

**[追加**] または [**テストの実行**] を選択した後に次の条件が発生すると、問題に関する詳細情報を示すメッセージが表示されます。

- 重複するユーザー属性を持つ入力パラメーターは許可されません。
- 使われていない入力パラメーターが見つかりました。 定義された入力パラメーターは、置換パターン テキストでそれぞれ使用される必要があります。
- 指定されたテスト正規表現入力が、指定された正規表現と一致しません。
- 置換パターンへのグループのソースが見つかりません。

### SAML トークンへの UPN 要求の追加

`http://schemas.xmlsoap.org/ws/2005/05/identity/claims/upn`要求は、[SAML 制限付き要求セット](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-claims-customization#saml-restricted-claim-set)の一部です。 カスタム署名キーが構成されている場合は、[ **属性] と [要求** ] セクションで追加できます。

カスタム署名キーが構成されていない場合は、 [SAML 制限付き要求セット](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-claims-customization#saml-restricted-claim-set)を参照してください。 Azure portal の[アプリ登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)を使用して、**オプションの要求**として追加できます。

**[アプリの登録**] でアプリケーションを開き、[**トークンの構成**] を選択し、[**省略可能な要求の追加]** を選択します。 **SAML** トークンの種類を選択し、一覧から **upn** を選択し、[**追加**] をクリックしてトークンに要求を追加します。

**[属性と要求**] セクションでカスタマイズを行うと、[**アプリの登録**] の省略可能な要求が上書きされる可能性があります。

### 条件に基づいてクレームを出力する

ユーザーの種類とユーザーが属するグループに基づいて、要求のソースを指定することができます。

ユーザーの種類は次のとおりです。

- **Any** - すべてのユーザーがアプリケーションにアクセスできます。
- **メンバー**: テナントのネイティブ メンバー
- **すべてのゲスト**: ユーザーは、Microsoft Entra ID の有無にかかわらず、外部組織から引き継がれる。
- **Microsoft Entra ゲスト**: ゲスト ユーザーは、Microsoft Entra ID を使用して別の組織に属しています。
- **外部ゲスト**: ゲスト ユーザーは、Microsoft Entra ID を持たない外部組織に属しています。

ユーザーの種類が役立つのは、クレームのソースが、ゲストとアプリケーションにアクセスする従業員とで異なる場合です。 ユーザーが従業員である場合は NameID を user.email から取得するように指定できます。 ユーザーがゲストの場合は、NameID は user.extensionattribute1 から取得されます。

要求条件を追加するには、次の手順を行います。

1. [ **要求の管理]** で、[要求の条件] を展開します。
2. ユーザーの種類を選択します。
3. ユーザーが属するグループを選択します。 特定のアプリケーションに対するすべての要求で、最大 50 個の一意のグループを選択できます。
4. 要求の値を取得する **ソース** を選択します。 ソース属性のドロップダウンからユーザー属性を選択することも、そのユーザー属性に変換を適用することもできます。 また、クレームとして出力する前に、ディレクトリ スキーマ拡張を選択することもできます。

条件を追加する順序は重要です。 Microsoft Entra では、まず、すべての条件をソース `Attribute` で評価し、次に、すべての条件をソース `Transformation` で評価して、クレームに出力する値を決定します。 ソースが同じ条件は、上から下に評価されます。 式と一致する最後の値がクレームに出力されます。 `IsNotEmpty` や `Contains` などの変換は、制限のように機能します。

たとえば、Britta Simon は Contoso テナントのゲスト ユーザーです。 Britta は、Microsoft Entra ID も使用する別の組織に属しています。 Fabrikam アプリケーションが次のように構成されている場合、Britta が Fabrikam にサインインしようとすると、Microsoft ID プラットフォームで条件が評価されます。

まず、Microsoft ID プラットフォームは、Britta のユーザーの種類が **[すべてのゲスト]** であるかどうかを確認します。 種類は **[すべてのゲスト]** であるため、Microsoft ID プラットフォームは要求のソースを `user.extensionattribute1`に割り当てます。 次に、Microsoft ID プラットフォームは、Britta のユーザーの種類が **Microsoft Entra ゲスト**であるかどうかを確認します。 種類は **[すべてのゲスト]** であるため、Microsoft ID プラットフォームは要求のソースを `user.mail`に割り当てます。 最終的に、クレームは Britta の `user.mail` の値を使って出力されます。

もう 1 つの例として、Britta Simon がサインインを試み、次の構成が使用される場合について考えてみます。 まず、すべての条件が `Attribute` のソースで評価されます。 Britta のユーザーの種類は **Microsoft Entra ゲスト**であるため、 `user.mail` は要求のソースとして割り当てられます。 次に、変換が評価されます。 Britta はゲストなので、`user.extensionattribute1` がクレームの新しいソースです。 Britta は **Microsoft Entra ゲスト**にあるため、 `user.othermail` がこの要求のソースになりました。 最終的に、クレームは Britta の `user.othermail` の値を使って出力されます。

最後の例として、Britta の `user.othermail` が構成されていない場合、または空の場合にどうなるかを考えます。 どちらの場合も、条件の入力は無視され、クレームは代わりに `user.extensionattribute1` にフォールバックします。

### SAML クレームの詳細オプション

SAML2.0 アプリケーションで OIDC トークンと同じクレームを公開するように、クレームの詳細オプションを構成できます。また、SAML2.0 と OIDC の両方の応答トークンで同じクレーム使用するアプリケーションの場合は、その逆に構成できます。

高度な要求オプションは、[要求の**管理**] ブレードの [**高度な SAML 要求オプション]** の下にあるチェック ボックスをオンにして構成できます。

次の表は、アプリケーション用に構成できる他の詳細オプションの一覧です。

| 回答内容 | 説明 |
| --- | --- |
| 発行者にアプリケーション ID を付加する | 発行者の要求にアプリケーション ID を自動的に追加します。 このオプションでは、同じアプリケーションのインスタンスが複数ある場合に、各インスタンスに対して一意の要求値が保証されます。 アプリケーションのカスタム署名キーが構成されていない場合、この設定は無視されます。 |
| 対象ユーザーのクレームをオーバーライドする | アプリケーションに送信された対象ユーザーのクレームのオーバーライドを許可します。 指定した値は有効な絶対 URI である必要があります。 アプリケーションのカスタム署名キーが構成されていない場合、この設定は無視されます。 |
| 属性名の形式を含める | 選択した場合、Microsoft Entra ID によって、アプリケーションの制限付き、コア、オプションの各クレームに、名前の形式を記述する `NameFormat` という属性が追加されます。 詳細については、「[要求マッピング ポリシーの種類](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-claims-customization#claim-sets)」を参照してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/saml-protocol-reference"} -->
## Microsoft ID プラットフォームでの SAML プロトコルの使用方法 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-protocol-reference
- Summary: この記事では、Microsoft Entra ID でのシングル サインオンとシングル Sign-Out SAML プロファイルの概要について説明します。

Microsoft ID プラットフォームでは、SAML 2.0 やその他のプロトコルを使用して、アプリケーションがユーザーにシングル サインオン (SSO) エクスペリエンスを提供できるようにします。 Microsoft Entra ID の [SSO](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-sign-on-saml-protocol) および [シングル サインアウト](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-sign-out-saml-protocol) SAML プロファイルでは、ID プロバイダー サービスで SAML アサーション、プロトコル、バインディングがどのように使用されるかが説明されています。

SAML プロトコルでは、ID プロバイダー (Microsoft ID プラットフォーム) とサービス プロバイダー (アプリケーション) が自身に関する情報を交換する必要があります。

アプリケーションが Microsoft Entra ID に登録されると、アプリ開発者はフェデレーション関連の情報を Microsoft Entra ID に登録します。 この情報には、アプリケーションの **リダイレクト URI** と **メタデータ URI** が含まれます。

Microsoft ID プラットフォームでは、クラウド サービスの **メタデータ URI を** 使用して、署名キーとログアウト URI を取得します。 これにより、Microsoft ID プラットフォームは正しい URL に応答を送信できます。 [Microsoft Entra 管理センター](https://entra.microsoft.com/)で。

- **Microsoft Entra ID** でアプリを開き、[**アプリの登録**] を選択します
- **[管理]** で、 **[認証]** を選択します。 そこからログアウト URL を更新できます。

Microsoft Entra ID は、テナント固有の共通 (テナントに依存しない) SSO とシングル サインアウト エンドポイントを公開します。 これらの URL はアドレス指定可能な場所を表し、識別子だけではありません。 その後、エンドポイントに移動してメタデータを読み取ることができます。

- テナント固有のエンドポイントは、 `https://login.microsoftonline.com/<TenantDomainName>/FederationMetadata/2007-06/FederationMetadata.xml`にあります。  *&lt;TenantDomainName&gt;* プレースホルダーは、Microsoft Entra テナントの登録済みのドメイン名または TenantID GUID を表します。 たとえば、 `contoso.com` テナントのフェデレーション メタデータは次のとおりです。 `https://login.microsoftonline.com/contoso.com/FederationMetadata/2007-06/FederationMetadata.xml`
- テナントに依存しないエンドポイントは、 `https://login.microsoftonline.com/common/FederationMetadata/2007-06/FederationMetadata.xml`にあります。 このエンドポイント アドレスでは、テナント ドメイン名または ID の代わりに *共通* が表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/sample-v2-code"} -->
## 認証と承認のコード サンプル - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code
- Summary: アプリの種類、言語、フレームワークごとにグループ化された ID プラットフォーム コード サンプルのインデックスは、これらのライブラリでアプリの認証と承認を有効にする方法を示しています。

これらのコード サンプルは、Microsoft ID プラットフォームでの認証ライブラリの使用方法を示すために、Microsoft によって構築および管理されています。 一般的な認証と認可のシナリオは、いくつかの[アプリケーションの種類](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-app-types)、開発言語、およびフレームワークで実装されています。

- Web アプリケーションにユーザーをサインインさせ、保護された Web API への承認されたアクセスを提供します。
- API 操作を実行するためのアクセストークンを要求することで、Web API を保護します。

各コードサンプルには、プロジェクトをビルドする方法 (該当する場合) とサンプル アプリケーションを実行する方法を説明する *README.md* ファイルが含まれています。 コード内のコメントにより、これらのライブラリをアプリケーション内でどのように使用して ID プラットフォームで認証と認可を行うかを理解することができます。

### サンプルとガイド

タブを使用して、アプリケーションの種類または優先の言語/フレームワークごとにサンプルを並べ替えます。

## [アプリの種類別](#tab/apptype)
#### シングルページアプリケーション

これらのサンプルでは、Microsoft ID プラットフォームを使用してセキュリティ保護されているシングルページ アプリケーションの作成方法を示します。 これらのサンプルでは、MSAL.js のいずれかの種類を使用します。

| 言語 /プラットフォーム | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| 反応する | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-javascript/tree/main/react-spa) | [MSAL React](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-react) | PKCE を使用した認可コード | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-react-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-react-prepare-app) |
| Angular（アンギュラー） | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-javascript/tree/main/angular-spa) | [MSAL アンギュラー](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-angular) | PKCE を使用した認可コード | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-angular-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-angular-auth-code) |
| JavaScript | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-javascript/tree/main/vanillajs-spa) • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-javascript-tutorial/tree/main/2-Authorization-I/1-call-graph/README.md)• [Node.js Web API の呼び出し](https://github.com/Azure-Samples/ms-identity-javascript-tutorial/tree/main/3-Authorization-II/1-call-api/README.md)• [Azure Storage および App Service へのデプロイ](https://github.com/Azure-Samples/ms-identity-javascript-tutorial/tree/main/4-Deployment/README.md) | [MSAL.js](https://learn.microsoft.com/ja-jp/javascript/api/overview/msal-overview) | PKCE を使用した認可コード | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-sign-in) |  |
| Blazor WebAssembly（ブレイザー ウェブアセンブリ） | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-dotnet/tree/main/spa-blazor-wasm)• [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-blazor-wasm/blob/main/WebApp-graph-user/Call-MSGraph/README.md)• [Azure App Service へのデプロイ](https://github.com/Azure-Samples/ms-identity-blazor-wasm/blob/main/Deploy-to-Azure/README.md) | [MSAL.js](https://learn.microsoft.com/ja-jp/javascript/api/overview/msal-overview) | PKCE を使用した認可コード | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-blazor-wasm-sign-in) |  |

#### Web アプリケーション

次のサンプルは、ユーザーがサインインする Web アプリケーションを示しています。 サンプルの中には、Microsoft Graph、またはユーザーの ID を使用してユーザー独自の Web API を呼び出すアプリケーションを示しているものもあります。

| 言語/プラットフォーム | GitHub 上のサンプル コード | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| ASP.NET | • [Microsoft Graph トレーニング サンプル](https://github.com/microsoftgraph/msgraph-training-aspnetmvcapp) • [ユーザーのサインインと、管理者が制限したスコープでの Microsoft Graph の呼び出し](https://github.com/azure-samples/active-directory-dotnet-admin-restricted-scopes-v2) | • [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet)• [マイクロソフト.Identity.Web](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft-authentication-library-dotnet/confidentialclient)• [高度なトークン キャッシュのシナリオ](https://github.com/Azure-Samples/ms-identity-dotnet-advanced-token-cache) | • OpenID 接続 • 承認コード • On-Behalf-Of (OBO) | [クイックスタート](https://github.com/AzureAdQuickstarts/AppModelv2-WebApp-OpenIDConnect-DotNet) |  |
| ASP.NET Core | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-dotnet/tree/main/web-app-aspnet)• [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/2-WebApp-graph-user/2-1-Call-MSGraph/README.md)• [トークン キャッシュのカスタマイズ](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/2-WebApp-graph-user/2-2-TokenCache/README.md)• [条件付きアクセス認証コンテキストを使用してステップアップ認証を実行](https://github.com/Azure-Samples/ms-identity-dotnetcore-ca-auth-context-app/blob/main/README.md)• [Call Graph（マルチテナント）](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/2-WebApp-graph-user/2-3-Multi-Tenant/README.md)• [Azure REST API の呼び出し](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/3-WebApp-multi-APIs/README.md)• [Web API の保護](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/4-WebApp-your-API/4-1-MyOrg/README.md)• [マルチテナント Web API の保護](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/4-WebApp-your-API/4-3-AnyOrg/Readme.md)• [アクセス制御にアプリのロールを使用する](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/5-WebApp-AuthZ/5-1-Roles/README.md)• [アクセス制御にセキュリティ グループを使用する](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/5-WebApp-AuthZ/5-2-Groups/README.md)• [Azure Storage および App Service へのデプロイ](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/6-Deploy-to-Azure/README.md)• [Active Directory フェデレーション サービス (AD FS) から Microsoft Entra への移行](https://github.com/Azure-Samples/ms-identity-dotnet-adfs-to-aad) | [マイクロソフト.アイデンティティ.Web](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft-authentication-library-dotnet/confidentialclient) | • OpenID 接続 • 承認コード • On-Behalf-Of フロー (OBO) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-dotnet-core-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-dotnet-prepare-app) |
| Blazor | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-dotnet/tree/main/spa-blazor-wasm)• [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-blazor-server/tree/main/WebApp-graph-user/Call-MSGraph)• [Web API の呼び出し](https://github.com/Azure-Samples/ms-identity-blazor-server/tree/main/WebApp-your-API/MyOrg) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | ハイブリッド フロー |  |  |
| Java Spring（ジャバ・スプリング） | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/1-Authentication/sign-in)• [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/2-Authorization-I/call-graph)• [アクセス制御にアプリのロールを使用する](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/3-Authorization-II/roles)• [アクセス制御にグループを使用する](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/3-Authorization-II/groups)• [Web API を保護する](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/3-Authorization-II/protect-web-api)• [Azure App Service へのデプロイ](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/4-Deployment/deploy-to-azure-app-service) | [MSAL Java](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j) | Authorization code (承認コード) |  | [チュートリアル](https://learn.microsoft.com/ja-jp/azure/developer/java/spring-framework/configure-spring-boot-starter-java-app-with-azure-active-directory) |
| Java サーブレット | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/3-java-servlet-web-app/1-Authentication/sign-in)• [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/3-java-servlet-web-app/2-Authorization-I/call-graph)• [アクセス制御にアプリのロールを使用する](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/3-java-servlet-web-app/3-Authorization-II/roles)• [アクセス制御にセキュリティ グループを使用する](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/3-java-servlet-web-app/3-Authorization-II/groups)• [Azure App Service へのデプロイ](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/3-java-servlet-web-app/4-Deployment/deploy-to-azure-app-service) | [MSAL Java](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j) | Authorization code (承認コード) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-java-sign-in) |  |
| Node.js エクスプレス | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-tutorial/blob/main/1-Authentication/1-sign-in/README.md)• [MSAL Node と Microsoft ID プラットフォームを使用して構築された Express Web アプリケーション](https://github.com/Azure-Samples/ms-identity-node/blob/main/README.md)• [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-tutorial/blob/main/2-Authorization/1-call-graph/README.md)• [アクセス制御にアプリのロールを使用する](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-tutorial/blob/main/4-AccessControl/1-app-roles/README.md)• [アクセス制御にセキュリティ グループを使用する](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-tutorial/blob/main/4-AccessControl/2-security-groups/README.md)• [Azure App Service へのデプロイ](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-tutorial/blob/main/3-Deployment/README.md) | [MSAL ノード](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node) | • 承認コード • Backend-for-Frontend (BFF) プロキシ | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-nodejs-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-nodejs-webapp-msal) |
| パイソンフラスコ | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-python/tree/main/flask-web-app)• [Template を使用して Microsoft Entra ID にサインインし、必要に応じてダウンストリーム API を呼び出します (Microsoft Graph)](https://github.com/Azure-Samples/ms-identity-python-webapp) | [MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python) | Authorization code (承認コード) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-python-flask) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-python-register-app) |
| Pythonジャンゴ | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-python/tree/main/django-web-app) | [MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python) | Authorization code (承認コード) |  |  |
| Ruby | • [ユーザーのサインインと Microsoft Graph の呼び出し](https://github.com/microsoftgraph/msgraph-training-rubyrailsapp) | OmniAuth OAuth2 | Authorization code (承認コード) |  |  |

#### Web API

次のサンプルは、Microsoft ID プラットフォームで Web API を保護する方法と、その Web API からダウンストリーム API を呼び出す方法を示しています。

| 言語 /プラットフォーム | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| ASP.NET | • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-aspnet-webapi-onbehalfof) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | On-Behalf-Of (OBO) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-api-aspnet-protect-api) |  |
| ASP.NET Core | • [Microsoft ID プラットフォームによるアクセス制御 (保護されたルート)](https://github.com/Azure-Samples/ms-identity-docs-code-dotnet/tree/main/web-api) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | On-Behalf-Of (OBO) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-api-aspnet-core-protect-api) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-api-dotnet-register-app) |
| Java | • [Microsoft ID プラットフォームを使用して Java Spring Boot Web API を保護する](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/3-Authorization-II/protect-web-api) | [MSAL Java](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j) | On-Behalf-Of (OBO) |  |  |
| Node.js | • [Node.js Web API の保護](https://github.com/Azure-Samples/ms-identity-javascript-tutorial/tree/main/3-Authorization-II/1-call-api) | [MSAL ノード](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node) | 認可ベアラー |  |  |

#### デスクトップ

次のサンプルは、ユーザーの名前で Microsoft Graph API またはお客様独自の Web API にアクセスするパブリック クライアント デスクトップ アプリケーションを示しています。 "*Web Authentication Manager (WAM) を使用するデスクトップ (コンソール)*" を除き、これらのすべてのクライアント アプリケーションでは Microsoft Authentication Library (MSAL) が使用されます。

| 言語 /プラットフォーム | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| .NET コア | • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-dotnet-desktop-tutorial/tree/master/1-Calling-MSGraph/1-1-AzureAD) • [トークン キャッシュを使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-dotnet-desktop-tutorial/tree/master/2-TokenCache) • [カスタム Web UI HTML を使用して Microsoft Graph を呼び出す](https://github.com/Azure-Samples/ms-identity-dotnet-desktop-tutorial/tree/master/3-CustomWebUI/3-1-CustomHTML) • [カスタム Web ブラウザーを使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-dotnet-desktop-tutorial/tree/master/3-CustomWebUI/3-2-CustomBrowser) • [デバイス コード フローを使用してユーザーをサインインさせる](https://github.com/Azure-Samples/ms-identity-dotnet-desktop-tutorial/tree/master/4-DeviceCodeFlow)• [ユーザー名/パスワードを使用したユーザーのサインインによる Microsoft Graph の呼び出し](https://github.com/azure-samples/active-directory-dotnetcore-console-up-v2) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | • PKCE を使用した認可コード  • デバイス コード • リソース所有者のパスワード資格情報 |  |  |
| Java | • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/2-client-side/Integrated-Windows-Auth-Flow) | [MSAL Java](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j) | 統合 Windows 認証 |  |  |
| Node.js | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-desktop) | [MSAL ノード](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node) | PKCE を使用した認可コード | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-desktop-app-nodejs-electron-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-nodejs-desktop) |
| Python | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-python-desktop) | [MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python) | リソース所有者のパスワード資格情報 |  |  |
| Windows プレゼンテーション ファンデーション (WPF) | • [ユーザーのサインインと Microsoft Graph の呼び出し](https://github.com/Azure-Samples/active-directory-dotnet-native-aspnetcore-v2/tree/master/2.%20Web%20API%20now%20calls%20Microsoft%20Graph)• [Windows Presentation Foundation (WPF) ユーザー サインイン、保護された Web API アクセス (Microsoft Graph)](https://github.com/Azure-Samples/ms-identity-docs-code-dotnet/tree/main/desktop-wpf)• [ユーザーのサインインと ASP.NET Core Web API の呼び出し](https://github.com/Azure-Samples/active-directory-dotnet-native-aspnetcore-v2/tree/master/1.%20Desktop%20app%20calls%20Web%20API) • [ユーザーのサインインと Microsoft Graph の呼び出し](https://github.com/azure-samples/active-directory-dotnet-desktop-msgraph-v2) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | PKCE を使用した認可コード | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-desktop-app-uwp-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-desktop-app-wpf-sign-in) |

#### モバイル

次のサンプルは、Microsoft Graph API にアクセスするパブリック クライアント モバイル アプリケーションを示しています。 これらのクライアント アプリケーションでは、Microsoft Authentication Library (MSAL) が使用されます。

| 言語 /プラットフォーム | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| .NET コア | • [MAUI を使用して Microsoft Graph を呼び出す](https://github.com/Azure-Samples/ms-identity-dotnetcore-maui/tree/main/MauiAppBasic) • [MAUI とブローカーを使用して Microsoft Graph を呼び出す](https://github.com/Azure-Samples/ms-identity-dotnetcore-maui/tree/main/MauiAppWithBroker) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | PKCE を使用した認可コード |  |  |
| iOS | • [Microsoft Graph ネイティブの呼び出し](https://github.com/Azure-Samples/ms-identity-mobile-apple-swift-objc) | [MSAL iOS](https://github.com/AzureAD/microsoft-authentication-library-for-objc) | PKCE を使用した認可コード | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-mobile-app-ios-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-ios) |
| Java | • [ユーザーのサインインと Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-android-java) | [MSAL アンドロイド](https://github.com/AzureAD/microsoft-authentication-library-for-android) | PKCE を使用した認可コード | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-mobile-app-android-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-android) |
| コトリン | • [ユーザーのサインインと Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-android-kotlin) | [MSAL アンドロイド](https://github.com/AzureAD/microsoft-authentication-library-for-android) | PKCE を使用した認可コード |  |  |

#### サービス/デーモン

以下に、アプリケーション独自の ID (ユーザーなしで) で Microsoft Graph API にアクセスするサンプル アプリケーションを示します。

| 言語 /プラットフォーム | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| .NET | • [保護された Web API にアクセスする .NET コンソール アプリ](https://github.com/Azure-Samples/ms-identity-docs-code-dotnet/tree/main/console-daemon) • [Microsoft ID プラットフォーム エンドポイントを使用するマルチテナント](https://github.com/Azure-Samples/ms-identity-aspnet-daemon-webapp) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | クライアント資格情報付与 | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-dotnet-acquire-token) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-aspnet-daemon-web-app) |
| .NET コア | • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/tree/master/1-Call-MSGraph) • [Web API の呼び出し](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/tree/master/2-Call-OwnApi) • [マネージド ID を使用して MSGraph を呼び出す](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/tree/master/5-Call-MSGraph-ManagedIdentity) • [マネージド ID を使用して API を呼び出す](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/tree/master/6-Call-OwnApi-ManagedIdentity) • [API を呼び出すワーカー ロール](https://github.com/AzureAD/microsoft-identity-web/tree/master/tests/DevApps/ContosoWorker) | マイクロソフト.アイデンティティ.Web | クライアント資格情報付与 |  |  |
| Java | • [シークレットを使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/1-server-side/msal-client-credential-secret) • [証明書を使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/1-server-side/msal-client-credential-certificate) | [MSAL Java](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j) | クライアント資格情報付与 | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-app-java-acquire-token) |  |
| Node.js | • [シークレットを使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-console) | [MSAL ノード](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node) | クライアント資格情報付与 | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-console-app-nodejs-acquire-token) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-nodejs-console) |
| Python | • [シークレットを使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-python-daemon/tree/master/1-Call-MsGraph-WithSecret) • [証明書を使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-python-daemon/tree/master/2-Call-MsGraph-WithCertificate) | [MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python) | クライアント資格情報付与 | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-app-python-acquire-token) |  |

#### ブラウザーレス (ヘッドレス)

次のサンプルは、Web ブラウザーがないデバイスで実行されるパブリック クライアント アプリケーションを示しています。 このアプリは、コマンド ライン ツール、Linux または Mac 上で実行されるアプリ、あるいは IoT アプリケーションにすることもできます。 このサンプルでは、Microsoft Graph API にアクセスするアプリを、別のデバイス (携帯電話など) で対話形式でサインインするユーザーの名前で示します。 このクライアント アプリケーションでは、Microsoft Authentication Library (MSAL) を使用します。

| 言語 /プラットフォーム | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| .NET コア | • [テキストのみのデバイスから保護された API を呼び出す](https://github.com/azure-samples/active-directory-dotnetcore-devicecodeflow-v2) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | デバイス コード |  |  |
| Java | • [ユーザーに署名し、テキストのみのデバイスから保護された API を呼び出す](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/2-client-side/Device-Code-Flow) | [MSAL Java](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j) | デバイス コード |  |  |
| Python | • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-python-devicecodeflow) | [MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python) | デバイス コード |  |  |

#### Web API としての Azure Functions

次のサンプルは、HttpTrigger を使用し、Microsoft ID プラットフォームで Web API を公開して Azure Function を保護する方法と、その Web API からダウンストリーム API を呼び出す方法を示しています。

| 言語 /プラットフォーム | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| Python | • [Microsoft Entra ID によってセキュリティ保護されたPython Azure 関数 Web API](https://github.com/Azure-Samples/ms-identity-python-webapi-azurefunctions) | [MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python) | Authorization code (承認コード) |  |  |

#### Microsoft Teams アプリケーション

次のサンプルは、ユーザーをサインインさせる Microsoft Teams Tab アプリケーションを示しています。 また、Microsoft Authentication Library (MSAL) を使用して、ユーザーの ID で Microsoft Graph API を呼び出す方法についても説明します。

| 言語 /プラットフォーム | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| Node.js | • [Teams タブ アプリ: シングル サインオン (SSO) と Microsoft Graph の呼び出し](https://github.com/OfficeDev/Microsoft-Teams-Samples/tree/main/samples/tab-sso/nodejs) | [MSAL ノード](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node) | On-Behalf-Of (OBO) |  |  |

#### マルチテナント SaaS

次のサンプルでは、任意の Microsoft Entra テナントからのサインインを受け入れるようにアプリケーションを構成する方法を示します。 アプリケーションを *マルチテナントに構成する* は、多くの組織に **Software as a Service** (SaaS) アプリケーションを提供し、ユーザーが同意した後にアプリケーションにサインインできることを意味します。

| 言語 /プラットフォーム | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| ASP.NET Core | • [ASP.NET Core MVC Web アプリケーションによる Microsoft Graph API の呼び出し](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/tree/master/2-WebApp-graph-user/2-3-Multi-Tenant) • [ASP.NET Core MVC Web アプリケーションで ASP.NET Core Web API を呼び出す](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/tree/master/4-WebApp-your-API/4-3-AnyOrg) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | • OpenID 接続  • 承認コード |  |  |

## [言語/フレームワーク別](#tab/framework)
#### C#

次のサンプルは、C# 言語とフレームワークを使用してアプリケーションをビルドする方法を示しています

##### .NET コア

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| デスクトップ | • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-dotnet-desktop-tutorial/tree/master/1-Calling-MSGraph/1-1-AzureAD) • [トークン キャッシュを使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-dotnet-desktop-tutorial/tree/master/2-TokenCache) • [カスタム Web UI HTML を使用して Microsoft Graph を呼び出す](https://github.com/Azure-Samples/ms-identity-dotnet-desktop-tutorial/tree/master/3-CustomWebUI/3-1-CustomHTML) • [カスタム Web ブラウザーを使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-dotnet-desktop-tutorial/tree/master/3-CustomWebUI/3-2-CustomBrowser) • [デバイス コード フローを使用してユーザーをサインインさせる](https://github.com/Azure-Samples/ms-identity-dotnet-desktop-tutorial/tree/master/4-DeviceCodeFlow)• [ユーザー名/パスワードを使用したユーザーのサインインによる Microsoft Graph の呼び出し](https://github.com/azure-samples/active-directory-dotnetcore-console-up-v2) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | • PKCE を使用した認可コード  • デバイス コード |  |  |
| モバイル | • [MAUI を使用して Microsoft Graph を呼び出す](https://github.com/Azure-Samples/ms-identity-dotnetcore-maui/tree/main/MauiAppBasic) • [MAUI とブローカーを使用して Microsoft Graph を呼び出す](https://github.com/Azure-Samples/ms-identity-dotnetcore-maui/tree/main/MauiAppWithBroker) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | PKCE を使用した認可コード |  |  |
| サービス/ |

デーモン • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/tree/master/1-Call-MSGraph) • [Web API の呼び出し](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/tree/master/2-Call-OwnApi) • [マネージド ID と Azure Key Vault の使用](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/tree/master/3-Using-KeyVault) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | クライアント資格情報付与 |  |  || ヘッドレス | • [テキストのみのデバイスから保護された API を呼び出す](https://github.com/azure-samples/active-directory-dotnetcore-devicecodeflow-v2) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | デバイス コード |  |  |

---

##### ASP.NET

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| Web アプリケーション | • [Microsoft Graph トレーニング サンプル](https://github.com/microsoftgraph/msgraph-training-aspnetmvcapp) • [ユーザーのサインインと、管理者が制限したスコープでの Microsoft Graph の呼び出し](https://github.com/azure-samples/active-directory-dotnet-admin-restricted-scopes-v2) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | • OpenID 接続  • 承認コード | [クイックスタート](https://github.com/AzureAdQuickstarts/AppModelv2-WebApp-OpenIDConnect-DotNet) |  |
| Web API | • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-aspnet-webapi-onbehalfof) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | On-Behalf-Of (OBO) |  |  |
| サービス/デーモン | • [Microsoft ID プラットフォーム エンドポイントを使用するマルチテナント](https://github.com/Azure-Samples/ms-identity-aspnet-daemon-webapp) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | クライアント資格情報付与 |  |  |

##### ASP.NET Core

| アプリの種類 | コード サンプルGitHub 上 | Authライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| Web アプリケーション | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-dotnet/tree/main/web-app-aspnet)• [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/2-WebApp-graph-user/2-1-Call-MSGraph/README.md)• [トークン キャッシュのカスタマイズ](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/2-WebApp-graph-user/2-2-TokenCache/README.md)• [条件付きアクセス認証コンテキストを使用してステップアップ認証を実行](https://github.com/Azure-Samples/ms-identity-dotnetcore-ca-auth-context-app/blob/main/README.md)• [コール グラフ (マルチテナント)](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/2-WebApp-graph-user/2-3-Multi-Tenant/README.md)• [Azure REST API の呼び出し](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/3-WebApp-multi-APIs/README.md)• [Web API の保護](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/4-WebApp-your-API/4-1-MyOrg/README.md)• [マルチテナント Web API の保護](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/4-WebApp-your-API/4-3-AnyOrg/Readme.md)• [アクセス制御にアプリのロールを使用する](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/5-WebApp-AuthZ/5-1-Roles/README.md)• [アクセス制御にセキュリティ グループを使用する](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/5-WebApp-AuthZ/5-2-Groups/README.md)• [Azure Storage および App Service へのデプロイ](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/6-Deploy-to-Azure/README.md)• [Active Directory フェデレーション サービス (AD FS) から Microsoft Entra への移行](https://github.com/Azure-Samples/ms-identity-dotnet-adfs-to-aad)• [Active Directory フェデレーション サービス (AD FS) から Microsoft Entra への移行](https://github.com/Azure-Samples/ms-identity-dotnet-adfs-to-aad)[条件付きアクセス認証コンテキストを使用して、ステップアップ認証を実行する](https://github.com/Azure-Samples/ms-identity-dotnetcore-ca-auth-context-app/blob/main/README.md)[高度なトークン キャッシュのシナリオ](https://github.com/Azure-Samples/ms-identity-dotnet-advanced-token-cache) | [マイクロソフト.アイデンティティ.Web](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft-authentication-library-dotnet/confidentialclient) | • OpenID 接続  • 承認コード • On-Behalf-Of | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-dotnet-core-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-dotnet-prepare-app) |
| Web API | • [ユーザーのサインインと Microsoft Graph の呼び出し](https://github.com/Azure-Samples/active-directory-dotnet-native-aspnetcore-v2/tree/master/2.%20Web%20API%20now%20calls%20Microsoft%20Graph) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | On-Behalf-Of (OBO) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-api-aspnet-core-protect-api) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-api-dotnet-register-app) |
| マルチテナント SaaS | • [ASP.NET Core MVC Web アプリケーションによる Microsoft Graph API の呼び出し](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/tree/master/2-WebApp-graph-user/2-3-Multi-Tenant)• [ASP.NET Core MVC Web アプリケーションで ASP.NET Core Web API を呼び出す](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/tree/master/4-WebApp-your-API/4-3-AnyOrg) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | OpenID Connect |  |  |

##### Blazor

| アプリの種類 | コード サンプルGitHub 上 | Authライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| シングルページ アプリケーション | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-dotnet/tree/main/spa-blazor-wasm)• [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-blazor-wasm/blob/main/WebApp-graph-user/Call-MSGraph/README.md)• [Azure App Service へのデプロイ](https://github.com/Azure-Samples/ms-identity-blazor-wasm/blob/main/Deploy-to-Azure/README.md) | [MSAL.js](https://learn.microsoft.com/ja-jp/javascript/api/overview/msal-overview) | 暗黙的なフロー | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-blazor-wasm-sign-in) |  |
| Web アプリケーション | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-blazor-server/tree/main/WebApp-OIDC/MyOrg) • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-blazor-server/tree/main/WebApp-graph-user/Call-MSGraph) • [Web API の呼び出し](https://github.com/Azure-Samples/ms-identity-blazor-server/tree/main/WebApp-your-API/MyOrg) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | インプリシット・フロー／ハイブリッド・フロー |  |  |

#### iOS

次のサンプルは、iOS プラットフォーム用のアプリケーションをビルドする方法を示しています。

| アプリの種類 | コード サンプルGitHub 上 | Authライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| モバイル | • [Microsoft Graph ネイティブの呼び出し](https://github.com/Azure-Samples/ms-identity-mobile-apple-swift-objc) | [MSAL iOS](https://github.com/AzureAD/microsoft-authentication-library-for-objc) | PKCE を使用した認可コード | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-mobile-app-ios-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-ios) |

#### JavaScript

##### Vanilla JavaScript

次のサンプルは、JavaScript 言語とプラットフォーム用のアプリケーションをビルドする方法を示しています。

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| シングルページアプリケーション | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-javascript/tree/main/vanillajs-spa) • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-javascript-tutorial/tree/main/2-Authorization-I/1-call-graph/README.md)• [Node.js Web API の呼び出し](https://github.com/Azure-Samples/ms-identity-javascript-tutorial/tree/main/3-Authorization-II/1-call-api/README.md)• [Azure Storage および App Service へのデプロイ](https://github.com/Azure-Samples/ms-identity-javascript-tutorial/tree/main/4-Deployment/README.md) | [MSAL.js](https://learn.microsoft.com/ja-jp/javascript/api/overview/msal-overview) | PKCE を使用した認可コード | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-sign-in) |  |

##### Angular（アンギュラー）

| アプリの種類 | コード サンプルGitHub 上 | Authライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| シングルページ アプリケーション | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-javascript/tree/main/angular-spa) | [MSAL アンギュラー](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-angular) | PKCE を使用した認可コード | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-angular-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-angular-auth-code) |

##### Node.js

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| Web API | • [Node.js Web API の保護](https://github.com/Azure-Samples/ms-identity-javascript-tutorial/tree/main/3-Authorization-II/1-call-api) | [MSAL ノード](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node) | 認可ベアラー |  |  |
| デスクトップ | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-desktop) | [MSAL ノード](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node) | PKCE を使用した認可コード |  | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-nodejs-desktop) |
| サービス、デーモン | • [シークレットを使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-console) | [MSAL ノード](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node) | クライアント資格情報付与 | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-console-app-nodejs-acquire-token) |  |
| Microsoft Teams アプリケーション | • [Teams タブ アプリ: シングル サインオン (SSO) と Microsoft Graph の呼び出し](https://github.com/OfficeDev/Microsoft-Teams-Samples/tree/main/samples/tab-sso/nodejs) | [MSAL ノード](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node) | On-Behalf-Of (OBO) |  |  |

##### Node.js(エクスプレス)

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| Web アプリケーション | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-tutorial/blob/main/1-Authentication/1-sign-in/README.md) • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-tutorial/blob/main/2-Authorization/1-call-graph/README.md) • [Azure App Service へのデプロイ](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-tutorial/blob/main/3-Deployment/README.md) • [アクセス制御にアプリのロールを使用する](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-tutorial/blob/main/4-AccessControl/1-app-roles/README.md) • [アクセス制御にセキュリティ グループを使用する](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-tutorial/blob/main/4-AccessControl/2-security-groups/README.md) • [MSAL Node と Microsoft ID プラットフォームを使用して構築された Express Web アプリケーション](https://github.com/Azure-Samples/ms-identity-node) | [MSAL ノード](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node) | Authorization code (承認コード) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-nodejs-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-nodejs-webapp-msal) |

##### 反応する

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| シングルページ アプリケーション | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-javascript/tree/main/react-spa) | [MSAL React](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-react) | • PKCE を使用した認可コード | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-react-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-react-prepare-app) |

#### Java

次のサンプルは、Java 言語とプラットフォーム用のアプリケーションをビルドする方法を示しています。

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| Web API | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/3-Authorization-II/protect-web-api) | [MSAL Java](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j) | On-Behalf-Of (OBO) |  |  |
| デスクトップ | • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/2-client-side/Integrated-Windows-Auth-Flow) | [MSAL Java](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j) | 統合 Windows 認証 |  |  |
| モバイル | • [ユーザーのサインインと Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-android-java) | [MSAL アンドロイド](https://github.com/AzureAD/microsoft-authentication-library-for-android) | PKCE を使用した認可コード |  |  |
| サービス/デーモン | • [シークレットを使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/1-server-side/msal-client-credential-secret) • [証明書を使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/1-server-side/msal-client-credential-certificate) | [MSAL Java](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j) | クライアント資格情報付与 | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-app-java-acquire-token) |  |

##### Java Spring（ジャバ・スプリング）

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| Web アプリケーション | Microsoft Entra Spring Boot Starter シリーズ  • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/1-Authentication/sign-in) • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/2-Authorization-I/call-graph) • [アクセス制御にアプリのロールを使用する](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/3-Authorization-II/roles) • [アクセス制御にグループを使用する](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/3-Authorization-II/groups) • [Azure App Service へのデプロイ](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/4-Deployment/deploy-to-azure-app-service) • [Web API を保護する](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/4-spring-web-app/3-Authorization-II/protect-web-api) | • [MSAL Java](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j) • Microsoft Entra ID Boot Starter（マイクロソフト エントラ ID ブートスターター） | Authorization code (承認コード) |  | [チュートリアル](https://learn.microsoft.com/ja-jp/azure/developer/java/spring-framework/configure-spring-boot-starter-java-app-with-azure-active-directory) |

##### Java サーブレット

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| Web アプリケーション | Spring-less サーブレット シリーズ  • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/3-java-servlet-web-app/1-Authentication/sign-in) • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/3-java-servlet-web-app/2-Authorization-I/call-graph) • [アクセス制御にアプリのロールを使用する](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/3-java-servlet-web-app/3-Authorization-II/roles) • [アクセス制御にセキュリティ グループを使用する](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/3-java-servlet-web-app/3-Authorization-II/groups) • [Azure App Service へのデプロイ](https://github.com/Azure-Samples/ms-identity-msal-java-samples/tree/main/3-java-servlet-web-app/4-Deployment/deploy-to-azure-app-service) | [MSAL Java](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j) | Authorization code (承認コード) |  |  |

#### Python

次のサンプルは、Python 言語とプラットフォーム向けのアプリケーションをビルドする方法を示しています。

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| Web API としての Azure Functions | • [Microsoft Entra ID によってセキュリティ保護されたPython Azure 関数 Web API](https://github.com/Azure-Samples/ms-identity-python-webapi-azurefunctions) | [MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python) | Authorization code (承認コード) |  |  |
| デスクトップ | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-python-desktop) | [MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python) | リソース所有者のパスワード資格情報 |  |  |
| ヘッドレス | • [Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-python-devicecodeflow) | [MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python) | デバイス コード |  |  |
| デーモン | • [シークレットを使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-python-daemon/tree/master/1-Call-MsGraph-WithSecret) • [証明書を使用した Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-python-daemon/tree/master/2-Call-MsGraph-WithCertificate) | [MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python) | クライアント資格情報付与 | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-app-python-acquire-token) |  |

##### Flask

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| Web アプリケーション | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-python/tree/main/flask-web-app)• [Microsoft Entra ID にサインインし、必要に応じてダウンストリーム API を呼び出すテンプレート (Microsoft Graph)](https://github.com/Azure-Samples/ms-identity-python-webapp) | [MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python) | Authorization code (承認コード) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-python-flask) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-python-register-app) |

##### Django

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| Web アプリケーション | • [ユーザーのサインイン](https://github.com/Azure-Samples/ms-identity-docs-code-python/tree/main/django-web-app) • [Django で記述された Python Web アプリケーションと Microsoft Entra ID の統合](https://github.com/Azure-Samples/ms-identity-python-webapp-django) | [MSAL Python](https://learn.microsoft.com/ja-jp/entra/msal/python/) | Authorization code (承認コード) |  |  |

#### コトリン

次のサンプルは、Kotlin を使用してアプリケーションをビルドする方法を示しています。

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| モバイル | • [ユーザーのサインインと Microsoft Graph の呼び出し](https://github.com/Azure-Samples/ms-identity-android-kotlin) | [MSAL アンドロイド](https://github.com/AzureAD/microsoft-authentication-library-for-android) | PKCE を使用した認可コードフロー |  |  |

#### Ruby

次のサンプルは、Ruby を使用してアプリケーションをビルドする方法を示しています。

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| Web アプリケーション | グラフのトレーニング  • [ユーザーのサインインと Microsoft Graph の呼び出し](https://github.com/microsoftgraph/msgraph-training-rubyrailsapp) | OmniAuth OAuth2 | Authorization code (承認コード) |  |  |

#### Windows プレゼンテーション ファンデーション (WPF)

次のサンプルは、Windows Presentation Foundation (WPF) を使用してアプリケーションをビルドする方法を示しています。

| アプリの種類 | コード サンプルGitHub 上 | 認証ライブラリ | 認証フロー | クイック スタート | チュートリアル |
| --- | --- | --- | --- | --- | --- |
| デスクトップ | • [ユーザーのサインインと Microsoft Graph の呼び出し](https://github.com/Azure-Samples/active-directory-dotnet-native-aspnetcore-v2/tree/master/2.%20Web%20API%20now%20calls%20Microsoft%20Graph) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet) | PKCE を使用した認可コード |  |  |
| デスクトップ | • [ユーザーのサインインと ASP.NET Core Web API の呼び出し](https://github.com/Azure-Samples/active-directory-dotnet-native-aspnetcore-v2/tree/master/1.%20Desktop%20app%20calls%20Web%20API) • [ユーザーのサインインと Microsoft Graph の呼び出し](https://github.com/azure-samples/active-directory-dotnet-desktop-msgraph-v2) | [MSAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/) | PKCE を使用した認可コード | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-desktop-app-uwp-sign-in) | [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-desktop-app-wpf-sign-in) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/scenario-daemon-acquire-token"} -->
## デーモン アプリケーションを使用して Web API を呼び出すためのトークンを取得する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-acquire-token
- Summary: Web API を呼び出すデーモン アプリ (トークンを取得する) をビルドする方法について学習します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

### 機密クライアント アプリケーションのトークンを取得する

ユーザーの操作なしで実行されるデーモン アプリケーションやその他の機密クライアント アプリは、OAuth 2.0 クライアント資格情報フローを使用してアプリ専用アクセス トークンを取得します。 この記事では、必要なスコープを構成し、 `AcquireTokenForClient` API (または同等のプラットフォーム) を呼び出してトークンを取得し、一般的なエラーのトラブルシューティングを行う方法について説明します。 先に進む前に、機密クライアント アプリケーションが既に作成されていることを確認します。

### 要求するスコープ

クライアントの資格情報フローのために要求するスコープは、後に `/.default` が続くリソースの名前です。 `/.default`表記は、アプリケーションの登録時に静的に宣言された*アプリケーション レベルのアクセス許可*を使用するようにMicrosoft Entra IDに指示します。 また、これらの API アクセス許可は、テナント管理者によって付与される必要があります。

## [.NET](#tab/idweb)
[*appsettings.json*](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/blob/master/2-Call-OwnApi/daemon-console/appsettings.json) ファイルの構成の一部として Web API のスコープを定義する例を次に示します。 この例は、GitHub の [.NET コンソール デーモン](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2)のコード サンプルから引用しています。

```json
{
    "AzureAd": {
        // Same AzureAd section as before.
    },

    "MyWebApi": {
        "BaseUrl": "https://localhost:44372/",
        "RelativePath": "api/TodoList",
        "RequestAppToken": true,
        "Scopes": [ "[Enter here the scopes for your web API]" ]
    }
}
```

## [ジャワ](#tab/java)
Javaで、既定のMicrosoft Graph スコープを定数として定義します。

```Java
final static String GRAPH_DEFAULT_SCOPE = "https://graph.microsoft.com/.default";
```

## [Node.js](#tab/nodejs)
Node.jsで、トークン要求オブジェクトのスコープを指定します。

```JavaScript
const tokenRequest = {
    scopes: [process.env.GRAPH_ENDPOINT + '.default'], // e.g. 'https://graph.microsoft.com/.default'
};
```

## [Python](#tab/python)
MSAL Python では、構成ファイルは次のコード スニペットのようになります。

```Json
{
    "scope": ["https://graph.microsoft.com/.default"],
}
```

## [.NET (低レベル)](#tab/dotnet)
低レベルの.NET コードで、リソース ID に`/.default`を追加してスコープを構築します。

```csharp
ResourceId = "someAppIDURI";
var scopes = new [] {  ResourceId+"/.default"};
```

---

#### Azure AD (v1.0) リソース

クライアント資格情報に使用するスコープは、常に、リソース ID の後に `/.default` が続くものにする必要があります。

重要

MSAL がバージョン 1.0 のアクセス トークンを受け入れるリソースのためのアクセス トークンを要求すると、Microsoft Entra ID では、最後のスラッシュの前のすべてを取得してそれをリソース ID として使って、要求されたスコープから目的の対象ユーザーの解析が行われます。 そのため、Azure SQL Database (`https://database.windows.net`) と同様に、リソースでスラッシュで終わる対象ユーザーが必要な場合 (Azure SQL Database の場合、 `https://database.windows.net/`)、 `https://database.windows.net//.default`のスコープを要求する必要があります。 (二重スラッシュに注意してください)。「MSAL.NET issue [#747: `Resource url's trailing slash is omitted, which caused sql auth failure`](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues/747)」も参照してください。

### AcquireTokenForClient API

アプリのトークンを取得するには、プラットフォームに応じて `AcquireTokenForClient` またはそれと同等のものを使用します。

## [.NET](#tab/idweb)
Microsoft.Identity.Web を使用すると、トークンを直接取得する必要はありません。 [デーモン アプリケーションからの Web API の呼び出し](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-call-api)に関するページに示されているように、上位の API を使用できます。 ただし、トークンを必要とする SDK を使用している場合は、次の例に示すように、 `ITokenAcquirer` 抽象化を使用してアプリ トークンを取得できます。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;

// In the Program.cs, acquire a token for your downstream API

var tokenAcquirerFactory = TokenAcquirerFactory.GetDefaultInstance();
ITokenAcquirer acquirer = tokenAcquirerFactory.GetTokenAcquirer();
AcquireTokenResult tokenResult = await acquirer.GetTokenForUserAsync(new[] { "https://graph.microsoft.com/.default" });
string accessToken = tokenResult.AccessToken;
```

## [ジャワ](#tab/java)
次のJavaトークン取得の例は、[MSAL Java開発サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-java/tree/dev/msal4j-sdk/src/samples/confidential-client/)から抽出されます。

```Java
private static IAuthenticationResult acquireToken() throws Exception {

     // Load token cache from file and initialize token cache aspect. The token cache will have
     // dummy data, so the acquireTokenSilently call will fail.
     TokenCacheAspect tokenCacheAspect = new TokenCacheAspect("sample_cache.json");

     IClientCredential credential = ClientCredentialFactory.createFromSecret(CLIENT_SECRET);
     ConfidentialClientApplication cca =
             ConfidentialClientApplication
                     .builder(CLIENT_ID, credential)
                     .authority(AUTHORITY)
                     .setTokenCacheAccessAspect(tokenCacheAspect)
                     .build();

     IAuthenticationResult result;
     try {
         SilentParameters silentParameters =
                 SilentParameters
                         .builder(SCOPE)
                         .build();

         // try to acquire token silently. This call will fail since the token cache does not
         // have a token for the application you are requesting an access token for
         result = cca.acquireTokenSilently(silentParameters).join();
     } catch (Exception ex) {
         if (ex.getCause() instanceof MsalException) {

             ClientCredentialParameters parameters =
                     ClientCredentialParameters
                             .builder(SCOPE)
                             .build();

             // Try to acquire a token. If successful, you should see
             // the token information printed out to console
             result = cca.acquireToken(parameters).join();
         } else {
             // Handle other exceptions accordingly
             throw ex;
         }
     }
     return result;
 }
```

## [Node.js](#tab/nodejs)
次のコード スニペットは、MSAL Node の機密クライアント アプリケーションでトークンを取得する方法を示しています。

```JavaScript
try {
    const authResponse = await cca.acquireTokenByClientCredential(tokenRequest);
    console.log(authResponse.accessToken) // display access token
} catch (error) {
    console.log(error);
}
```

## [Python](#tab/python)
次の例は、クライアント資格情報を使用してアプリ専用アクセス トークンを取得するための MSAL Python パターンを示しています。

```Python
result = None

# First, the code looks up a token from the cache.
# Because we're looking for a token for the current app, not for a user,
# use None for the account parameter.
result = app.acquire_token_silent(config["scope"], account=None)

if not result:
    logging.info("No suitable token exists in cache. Let's get a new one from Azure AD.")
    result = app.acquire_token_for_client(scopes=config["scope"])

if "access_token" in result:
    # Call a protected API with the access token.
    print(result["token_type"])
else:
    print(result.get("error"))
    print(result.get("error_description"))
    print(result.get("correlation_id"))  # You might need this when reporting a bug.
```

## [.NET (低レベル)](#tab/dotnet)
```csharp
using Microsoft.Identity.Client;

// With client credentials flows, the scope is always of the shape "resource/.default" because the
// application permissions need to be set statically (in the portal or by PowerShell), and then granted by
// a tenant administrator.
string[] scopes = new string[] { "https://graph.microsoft.com/.default" };

AuthenticationResult result = null;
try
{
 result = await app.AcquireTokenForClient(scopes)
                  .ExecuteAsync();
}
catch (MsalUiRequiredException ex)
{
    // The application doesn't have sufficient permissions.
    // - Did you declare enough app permissions during app creation?
    // - Did the tenant admin grant permissions to the application?
}
catch (MsalServiceException ex) when (ex.Message.Contains("AADSTS70011"))
{
    // Invalid scope. The scope has to be in the form "https://resourceurl/.default"
    // Mitigation: Change the scope to be as expected.
}
```

#### AcquireTokenForClient によるアプリケーション トークン キャッシュの使用

MSAL.NET では、`AcquireTokenForClient` によってアプリケーション トークン キャッシュが使用されます (他のすべての AcquireToken*XX* メソッドでは、ユーザー トークン キャッシュが使用されます)。`AcquireTokenSilent` は "`AcquireTokenForClient`" トークン キャッシュを使用するため、`AcquireTokenSilent` を呼び出す前に  を呼び出さないでください。 `AcquireTokenForClient` は*アプリケーション* トークン キャッシュそのものをチェックして、更新します。

---

#### プロトコル

選択した言語のライブラリがまだない場合は、プロトコルを直接使用することもできます。

##### 最初のケース:共有シークレットを使用してトークン要求にアクセスする

```HTTP
POST /{tenant}/oauth2/v2.0/token HTTP/1.1           //Line breaks for clarity.
Host: login.microsoftonline.com
Content-Type: application/x-www-form-urlencoded

client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&scope=https%3A%2F%2Fgraph.microsoft.com%2F.default
&client_secret=A1b-C2d_E3f.H4i,J5k?L6m!N7o-P8q_R9s.T0u
&grant_type=client_credentials
```

##### 2 番目のケース:証明書を使用してトークン要求にアクセスする

```HTTP
POST /{tenant}/oauth2/v2.0/token HTTP/1.1               // Line breaks for clarity.
Host: login.microsoftonline.com
Content-Type: application/x-www-form-urlencoded

scope=https%3A%2F%2Fgraph.microsoft.com%2F.default
&client_id=11112222-bbbb-3333-cccc-4444dddd5555
&client_assertion_type=urn%3Aietf%3Aparams%3Aoauth%3Aclient-assertion-type%3Ajwt-bearer
&client_assertion=aaaaaaaa-0b0b-...
&grant_type=client_credentials
```

詳細については、プロトコルのドキュメント:[Microsoft ID プラットフォームと OAuth 2.0 クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)。

### トラブルシューティング

#### リソース/.default スコープを使用しましたか?

無効なスコープを使用したことを示すエラー メッセージが表示された場合は、`resource/.default` スコープを使用しなかった可能性があります。

#### 管理者の同意を提供するのを忘れましたか? デーモン アプリにはそれが必要です。

API を呼び出すときに、**この操作を完了するのに十分な特権がありません**というエラーが表示された場合は、テナント管理者がアプリケーションにアクセス許可を付与する必要があります。

アプリケーションに管理者の同意を与えない場合、API は次の例のようなエラー応答を返します。

```json
Failed to call the web API: Forbidden
Content: {
  "error": {
    "code": "Authorization_RequestDenied",
    "message": "Insufficient privileges to complete the operation.",
    "innerError": {
      "request-id": "<guid>",
      "date": "<date>"
    }
  }
}
```

ロールに応じて、次のオプションのいずれかを選択します。

###### クラウド アプリケーション管理者

クラウド アプリケーション管理者の場合は、Microsoft Entra 管理センターで**エンタープライズ アプリケーション**にアクセスします。 アプリの登録を選択し、左ペインの **[セキュリティ]** セクションで **[アクセス許可]** を選択します。 次に、**[{テナント名} に管理者の同意を与えます]** というラベルの付いた大きいボタンを選択します (**{テナント名}** はディレクトリの名前です)。

###### 標準ユーザー

テナントの標準ユーザーの場合は、アプリケーションに管理者の同意を与えるようクラウド アプリケーション管理者に依頼してください。 同意を要求するには、管理者に次の管理者の同意エンドポイント URL を指示します。

```url
https://login.microsoftonline.com/Enter_the_Tenant_Id_Here/adminconsent?client_id=Enter_the_Application_Id_Here
```

URL 内:

- `Enter_the_Tenant_Id_Here` をテナント ID またはテナント名 (`contoso.microsoft.com` など) に置き換えます。
- `Enter_the_Application_Id_Here` は、登録済みアプリケーションのアプリケーション (クライアント) ID です。

上記の URL を使用してアプリに同意を与えると、エラー `AADSTS50011: No reply address is registered for the application` が表示されることがあります。 `AADSTS50011` エラーは、アプリケーションと URL にリダイレクト URI がないために発生します。 このエラーは無視しても問題ありません。

#### 独自の API を呼び出していますか？

デーモン アプリで独自の Web API を呼び出すとき、デーモンのアプリ登録にアプリのアクセス許可を追加できなかった場合、[Web API のアプリ登録にアプリ ロールを追加する](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/scenario-daemon-app-configuration"} -->
## Web API を呼び出すデーモン アプリを構成する方法 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-app-configuration
- Summary: シークレット、証明書、またはクライアント アサーションを使用して Web API を呼び出すデーモン アプリを構成する方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

Web API を呼び出すデーモン アプリケーションのコードを構成する方法について説明します。

### デーモン アプリをサポートしている Microsoft ライブラリ

次の Microsoft ライブラリはデーモン アプリをサポートしています。

| 言語/フレームワーク | ～に関するプロジェクトGitHub | パッケージ | 取得開始済み | ユーザーのサインイン | Web API へのアクセス | 一般公開 (GA)*または*パブリック プレビュー^1^ |
| --- | --- | --- | --- | --- | --- | --- |
| .NET | [MSAL.NET](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet) | [Microsoft.Identity.Client](https://www.nuget.org/packages/Microsoft.Identity.Client/) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-dotnet-acquire-token) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できません。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| Java | [MSAL4J](https://github.com/AzureAD/microsoft-authentication-library-for-java) | [msal4j](https://javadoc.io/doc/com.microsoft.azure/msal4j/latest/index.html) | — | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できません。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| Node | [MSAL ノード](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) | [msal-node](https://www.npmjs.com/package/@azure/msal-node) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-console-app-nodejs-acquire-token) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できません。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |
| Python | [MSAL Python](https://github.com/AzureAD/microsoft-authentication-library-for-python) | [msal-python](https://github.com/AzureAD/microsoft-authentication-library-for-python) | [クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-app-python-acquire-token) | [Image: ライブラリでは、ユーザー サインインの ID トークンを要求できません。] | [Image: ライブラリでは、保護された Web API のアクセス トークンを要求できます。] | GA |

^1^[オンライン サービスのユニバーサル ライセンス条項](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)は、"パブリック プレビュー" のライブラリに適用されます。

### 認証局を設定する

デーモン アプリケーションでは、委任されたアクセス許可ではなく、アプリケーションのアクセス許可が使用されます。 そのため、サポートされているアカウントの種類を、組織のディレクトリ内のアカウントまたは個人用 Microsoft アカウント (例: Skype、Xbox、Outlook.com) にすることはできません。 Microsoft の個人アカウントの場合、デーモン アプリケーションに同意を付与するテナント管理者はいません。 "自分の所属組織のアカウント" または "任意の組織のアカウント" を選択する必要があります。

アプリケーション構成で指定する機関には、テナント ID または組織に関連付けられているドメイン名を含める必要があります。

マルチテナント ツールを提供したい場合でも、このフローでは、サービスではどのテナントを使用すべきかを確実に推測できないため、**...**`common` や `organizations` ではなく、テナント ID またはドメイン名を使用する必要があります。

### アプリケーションを構成してインスタンス化する

Microsoft 認証ライブラリ (MSAL) では、クライアント資格情報 (シークレットまたは証明書) が機密クライアント アプリケーション構築のパラメーターとして渡されます。

重要

アプリケーションが、サービスとして実行されているコンソール アプリケーションであっても、それがデーモン アプリケーションの場合は、機密クライアント アプリケーションである必要があります。

#### 構成ファイル

構成ファイルでは、以下を定義します。

- *機関*を構成するクラウド インスタンスとテナント ID。
- アプリケーションの登録から返されたクライアント ID。
- クライアント シークレットまたは証明書のいずれか。

## [.NET](#tab/idweb)
[*appsettings.json* サンプル構成ファイルで構成](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/blob/master/1-Call-MSGraph/daemon-console/appsettings.json)を定義する例を次に示します。 この例は、GitHub の [.NET コンソール デーモン](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2)のコード サンプルから引用しています。

```json
{
    "AzureAd": {
        "Instance": "https://login.microsoftonline.com/",
        "TenantId": "[Enter here the tenantID or domain name for your Azure AD tenant]",
        "ClientId": "[Enter here the ClientId for your application]",
        "ClientCredentials": [
            {
                "SourceType": "ClientSecret",
                "ClientSecret": "[Enter here a client secret for your application]"
            }
        ]
    }
}

```

クライアント シークレットではなく証明書、または[ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)資格情報を指定します。

## [Java](#tab/java)
次の例は、デーモン アプリのJava構成定数を示しています。

```Java
 private final static String CLIENT_ID = "";
 private final static String AUTHORITY = "https://login.microsoftonline.com/<tenant>/";
 private final static String CLIENT_SECRET = "";
 private final static Set<String> SCOPE = Collections.singleton("https://graph.microsoft.com/.default");
```

## [Node.js](#tab/nodejs)
[Node.js デーモン サンプル](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-console/)の構成パラメーターは、 *.env* ファイルにあります。

```JavaScript
# Credentials
TENANT_ID=Enter_the_Tenant_Info_Here
CLIENT_ID=Enter_the_Application_Id_Here

// You provide either a ClientSecret or a CertificateConfiguration, or a ClientAssertion. These settings are exclusive
CLIENT_SECRET=Enter_the_Client_Secret_Here
CERTIFICATE_THUMBPRINT=Enter_the_certificate_thumbprint_Here
CERTIFICATE_PRIVATE_KEY=Enter_the_certificate_private_key_Here
CLIENT_ASSERTION=Enter_the_Assertion_String_Here

# Endpoints
// the Azure AD endpoint is the authority endpoint for token issuance
AAD_ENDPOINT=Enter_the_Cloud_Instance_Id_Here // https://login.microsoftonline.com/
// the graph endpoint is the application ID URI of Microsoft Graph
GRAPH_ENDPOINT=Enter_the_Graph_Endpoint_Here // https://graph.microsoft.com/
```

## [Python](#tab/python)
クライアント シークレットを使用して機密クライアントを構築する場合、[Python デーモン](https://github.com/Azure-Samples/ms-identity-python-daemon/blob/master/1-Call-MsGraph-WithSecret/parameters.json)[サンプルのクライアント シークレット フロー](https://github.com/Azure-Samples/ms-identity-python-daemon)構成ファイルのparameters.json サンプルは次のとおりです。

```Json
{
  "authority": "https://login.microsoftonline.com/<your_tenant_id>",
  "client_id": "your_client_id",
  "scope": [ "https://graph.microsoft.com/.default" ],
  "secret": "The secret generated by Azure AD during your confidential app registration",
  "endpoint": "https://graph.microsoft.com/v1.0/users"
}
```

証明書を使用して機密クライアントを構築する場合、[Python デーモン](https://github.com/Azure-Samples/ms-identity-python-daemon/blob/master/2-Call-MsGraph-WithCertificate/parameters.json)[サンプルの証明書フロー](https://github.com/Azure-Samples/ms-identity-python-daemon)構成ファイルのparameters.json サンプルは次のとおりです。

```Json
{
  "authority": "https://login.microsoftonline.com/<your_tenant_id>",
  "client_id": "your_client_id",
  "scope": [ "https://graph.microsoft.com/.default" ],
  "thumbprint": "790E... The thumbprint generated by Azure AD when you upload your public cert",
  "private_key_file": "server.pem",
  "endpoint": "https://graph.microsoft.com/v1.0/users"
}
```

## [.NET (低レベル)](#tab/dotnet)
[*appsettings.json* デーモン コンソール構成ファイル](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/blob/master/1-Call-MSGraph/daemon-console/appsettings.json)で構成を定義する例を次に示します。 この例は、GitHub の [.NET コンソール デーモン](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2)のコード サンプルから引用しています。

```json
{
  "Instance": "https://login.microsoftonline.com/{0}",
  "Tenant": "[Enter here the tenantID or domain name for your Azure AD tenant]",
  "ClientId": "[Enter here the ClientId for your application]",
  "ClientSecret": "[Enter here a client secret for your application]",
  "CertificateName": "[Or instead of client secret: Enter here the name of a certificate (from the user cert store) as registered with your application]"
}
```

`ClientSecret` または `CertificateName` のいずれかを指定します。 これらの設定は相互排他的です。

---

#### MSAL アプリケーションをインスタンス化する

MSAL アプリケーションをインスタンス化するには、(言語に応じて) MSAL パッケージを追加、参照、またはインポートします。

使用しているのがクライアント シークレットか証明書か (または高度なシナリオとして、署名付きアサーションか) によって、構築に違いがあります。

##### パッケージを参照

アプリケーション コードで MSAL パッケージを参照します。

## [.NET](#tab/idweb)
[Microsoft.Identity.Web.TokenAcquisition](https://www.nuget.org/packages/Microsoft.Identity.Web.TokenAcquisition) NuGet パッケージをアプリケーションに追加します。 または、Microsoft Graph を呼び出す場合は、[Microsoft.Identity.Web.GraphServiceClient](https://www.nuget.org/packages/Microsoft.Identity.Web.GraphServiceClient) パッケージを追加します。 プロジェクトは次のようになります。 *appsettings.json* ファイルを出力ディレクトリにコピーする必要があります。

```xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net7.0</TargetFramework>
    <RootNamespace>daemon_console</RootNamespace>
  </PropertyGroup>

  <ItemGroup>
    <PackageReference Include="Microsoft.Identity.Web.GraphServiceClient" Version="2.12.2" />
  </ItemGroup>

  <ItemGroup>
    <None Update="appsettings.json">
      <CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>
    </None>
  </ItemGroup>
</Project>
```

Program.cs ファイルで、Microsoft.Identity.Web を参照する `using` ディレクティブをコードに追加します。

```csharp
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;
```

## [Java](#tab/java)
```java
import com.microsoft.aad.msal4j.ClientCredentialFactory;
import com.microsoft.aad.msal4j.ClientCredentialParameters;
import com.microsoft.aad.msal4j.ConfidentialClientApplication;
import com.microsoft.aad.msal4j.IAuthenticationResult;
import com.microsoft.aad.msal4j.IClientCredential;
import com.microsoft.aad.msal4j.MsalException;
import com.microsoft.aad.msal4j.SilentParameters;
```

## [Node.js](#tab/nodejs)
`npm install` ファイルがあるフォルダーで `package.json` を実行して、パッケージをインストールします。 次に、`msal-node` パッケージをインポートします。

```JavaScript
const msal = require('@azure/msal-node');
```

## [Python](#tab/python)
必要な MSAL モジュールとヘルパー モジュールをPython アプリケーションにインポートします。

```python
import msal
import json
import sys
import logging
```

## [.NET (低レベル)](#tab/dotnet)
[Microsoft.Identity.Client](https://www.nuget.org/packages/Microsoft.Identity.Client) NuGet パッケージをアプリケーションに追加し、`using` ディレクティブをコードに追加してこのパッケージを参照します。

MSAL.NET では、機密クライアント アプリケーションは `IConfidentialClientApplication` インターフェイスによって表されます。

```csharp
using Microsoft.Identity.Client;
IConfidentialClientApplication app;
```

---

##### クライアント シークレットを使用して機密クライアント アプリケーションをインスタンス化する

クライアント シークレットを使用して機密クライアント アプリケーションをインスタンス化するコードを次に示します。

## [.NET](#tab/idweb)
次の例では、Microsoftのクライアント シークレットを使用して、機密クライアント アプリケーションを作成します。Identity.Web:

```csharp
   class Program
    {
        static async Task Main(string[] _)
        {
            // Get the Token acquirer factory instance. By default it reads an appsettings.json
            // file if it exists in the same folder as the app (make sure that the 
            // "Copy to Output Directory" property of the appsettings.json file is "Copy if newer").
            TokenAcquirerFactory tokenAcquirerFactory = TokenAcquirerFactory.GetDefaultInstance();

            // Configure the application options to be read from the configuration
            // and add the services you need (Graph, token cache)
            IServiceCollection services = tokenAcquirerFactory.Services;
            services.AddMicrosoftGraph();
            // By default, you get an in-memory token cache.
            // For more token cache serialization options, see https://aka.ms/msal-net-token-cache-serialization

            // Resolve the dependency injection.
            var serviceProvider = tokenAcquirerFactory.Build();

            // ...
        }
    }
```

構成は *appsettings.json* から読み取られます。

## [Java](#tab/java)
次のJavaコードを使用して、クライアント シークレットを含む機密クライアント アプリケーションを作成します。

```Java
IClientCredential credential = ClientCredentialFactory.createFromSecret(CLIENT_SECRET);

ConfidentialClientApplication cca =
        ConfidentialClientApplication
                .builder(CLIENT_ID, credential)
                .authority(AUTHORITY)
                .build();
```

## [Node.js](#tab/nodejs)
次の Node.js 構成を使用して、クライアント シークレットを使用して機密クライアント アプリケーションをインスタンス化します。

```JavaScript

const msalConfig = {
  auth: {
    clientId: process.env.CLIENT_ID,
    authority: process.env.AAD_ENDPOINT + process.env.TENANT_ID,
    clientSecret: process.env.CLIENT_SECRET,
  }
};

const apiConfig = {
  uri: process.env.GRAPH_ENDPOINT + 'v1.0/users',
};

const tokenRequest = {
  scopes: [process.env.GRAPH_ENDPOINT + '.default'],
};

const cca = new msal.ConfidentialClientApplication(msalConfig);
```

## [Python](#tab/python)
```Python
# Pass the parameters.json file as an argument to this Python script. E.g.: python your_py_file.py parameters.json
config = json.load(open(sys.argv[1]))

# Create a preferably long-lived app instance that maintains a token cache.
app = msal.ConfidentialClientApplication(
    config["client_id"], authority=config["authority"],
    client_credential=config["secret"],
    # token_cache=...  # Default cache is in memory only.
                       # You can learn how to use SerializableTokenCache from
                       # https://msal-python.rtfd.io/en/latest/#msal.SerializableTokenCache
    )
```

## [.NET (低レベル)](#tab/dotnet)
次の MSAL.NET 例では、構成されたクライアント シークレットを使用して機密クライアント アプリケーションを作成します。

```csharp
app = ConfidentialClientApplicationBuilder.Create(config.ClientId)
           .WithClientSecret(config.ClientSecret)
           .WithAuthority(new Uri(config.Authority))
           .Build();
```

`Authority` は、クラウド インスタンスとテナント ID (`https://login.microsoftonline.com/contoso.onmicrosoft.com`、`https://login.microsoftonline.com/aaaabbbb-0000-cccc-1111-dddd2222eeee` など) を連結したものです。 「*構成ファイル*」セクションに示した appsettings.json ファイルでは、インスタンスとテナントはそれぞれ `Instance` と `Tenant` の値で表されます。

前のスニペットを引用したコード サンプルでは、`Authority` は [AuthenticationConfig](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/blob/ffc4a9f5d9bdba5303e98a1af34232b434075ac7/1-Call-MSGraph/daemon-console/AuthenticationConfig.cs#L61-L70) クラスのプロパティであり、次のように定義されています。

```csharp
/// <summary>
/// URL of the authority
/// </summary>
public string Authority
{
    get
    {
        return String.Format(CultureInfo.InvariantCulture, Instance, Tenant);
    }
}
```

---

##### クライアント証明書を使用して機密クライアント アプリケーションをインスタンス化する

証明書を使用してアプリケーションをビルドするコードを次に示します。

## [.NET](#tab/idweb)
アプリケーション構築コードは、クライアント シークレットの例と同じです。 唯一の違いは、証明書がシークレットではなく構成で記述されていることです。 証明書を取得する方法はたくさんあります。 詳細については、「[Microsoft Identity Web で証明書を使用する」を](https://aka.ms/ms-id-web-certificates)参照してください。 次の構成例は、Azure Key Vaultから証明書を取得する方法を示しています。 Microsoft ID から Azure Identity の DefaultAzureCredential に委任し、KeyVault から証明書にアクセスできる場合はマネージド ID を使用します。 DefaultAzureCredential では開発者の資格情報が使用されるため、アプリケーションをローカルでデバッグできます。

```json
  "ClientCredentials": [
      {
        "SourceType": "KeyVault",
        "KeyVaultUrl": "https://yourKeyVaultUrl.vault.azure.net",
        "KeyVaultCertificateName": "NameOfYourCertificate"
      }
```

## [Java](#tab/java)
MSAL Java では、証明書を使用して機密クライアント アプリケーションをインスタンス化するには、次の 2 つのビルダーがあります。

```Java

InputStream pkcs12Certificate = ... ; /* Containing PCKS12-formatted certificate*/
string certificatePassword = ... ;    /* Contains the password to access the certificate */

IClientCredential credential = ClientCredentialFactory.createFromCertificate(pkcs12Certificate, certificatePassword);

ConfidentialClientApplication cca =
        ConfidentialClientApplication
                .builder(CLIENT_ID, credential)
                .authority(AUTHORITY)
                .build();
```

または

```Java
PrivateKey key = getPrivateKey(); /* RSA private key to sign the assertion */
X509Certificate publicCertificate = getPublicCertificate(); /* x509 public certificate used as a thumbprint */

IClientCredential credential = ClientCredentialFactory.createFromCertificate(key, publicCertificate);

ConfidentialClientApplication cca =
        ConfidentialClientApplication
                .builder(CLIENT_ID, credential)
                .authority(AUTHORITY)
                .build();
```

## [Node.js](#tab/nodejs)
次の Node.js 例では、証明書を使用するように機密クライアント アプリケーションを構成します。

```JavaScript

const config = {
    auth: {
        clientId: process.env.CLIENT_ID,
        authority: process.env.AAD_ENDPOINT + process.env.TENANT_ID,
        clientCertificate: {
            thumbprint:  process.env.CERTIFICATE_THUMBPRINT, // a 40-digit hexadecimal string
            privateKey:  process.env.CERTIFICATE_PRIVATE_KEY,
        }
    }
};

// Create an MSAL application object
const cca = new msal.ConfidentialClientApplication(config);
```

詳細については、[MSAL ノードでの証明書資格情報の使用](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/certificate-credentials.md)に関するページを参照してください。

## [Python](#tab/python)
```Python
# Pass the parameters.json file as an argument to this Python script. E.g.: python your_py_file.py parameters.json
config = json.load(open(sys.argv[1]))

# Create a preferably long-lived app instance that maintains a token cache.
app = msal.ConfidentialClientApplication(
    config["client_id"], authority=config["authority"],
    client_credential={"thumbprint": config["thumbprint"], "private_key": open(config['private_key_file']).read()},
    # token_cache=...  # Default cache is in memory only.
                       # You can learn how to use SerializableTokenCache from
                       # https://msal-python.rtfd.io/en/latest/#msal.SerializableTokenCache
    )
```

## [.NET](#tab/dotnet)
証明書を読み込み、機密クライアント アプリケーションをビルドするには、次の MSAL.NET コードを使用します。

```csharp
X509Certificate2 certificate = ReadCertificate(config.CertificateName);
app = ConfidentialClientApplicationBuilder.Create(config.ClientId)
    .WithCertificate(certificate)
    .WithAuthority(new Uri(config.Authority))
    .Build();
```

---

##### 高度なシナリオ: クライアント アサーションを使用して機密クライアント アプリケーションをインスタンス化する

## [.NET](#tab/idweb)
機密クライアント アプリケーションでは、クライアント シークレットや証明書に加えて、クライアント アサーションを使用して ID を証明することもできます。 詳細については、「[CredentialDescription](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.abstractions.credentialdescription?view=msal-model-dotnet-latest&preserve-view=true)」を参照してください。

## [Java](#tab/java)
次のJava例では、クライアント アサーションを使用して機密クライアント アプリケーションを作成します。

```Java
IClientCredential credential = ClientCredentialFactory.createFromClientAssertion(assertion);

ConfidentialClientApplication cca =
        ConfidentialClientApplication
                .builder(CLIENT_ID, credential)
                .authority(AUTHORITY)
                .build();
```

## [Node.js](#tab/nodejs)
次の Node.js 構成を使用して、クライアント アサーションを使用して機密クライアント アプリケーションを初期化します。

```JavaScript
const clientConfig = {
    auth: {
        clientId: process.env.CLIENT_ID,
        authority: process.env.AAD_ENDPOINT + process.env.TENANT_ID,
        clientAssertion:  process.env.CLIENT_ASSERTION
    }
};
const cca = new msal.ConfidentialClientApplication(clientConfig);
```

詳細については、[ConfidentialClientApplication オブジェクトの初期化](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/initialize-confidential-client-application.md)に関するページを参照してください。

## [Python](#tab/python)
MSAL Python では、この `ConfidentialClientApplication` の秘密キーによって署名される要求を使用して、クライアント要求を提供できます。

```Python
# Pass the parameters.json file as an argument to this Python script. E.g.: python your_py_file.py parameters.json
config = json.load(open(sys.argv[1]))

# Create a preferably long-lived app instance that maintains a token cache.
app = msal.ConfidentialClientApplication(
    config["client_id"], authority=config["authority"],
    client_credential={"thumbprint": config["thumbprint"], "private_key": open(config['private_key_file']).read()},
    client_claims = {"client_ip": "x.x.x.x"}
    # token_cache=...  # Default cache is in memory only.
                       # You can learn how to use SerializableTokenCache from
                       # https://msal-python.rtfd.io/en/latest/#msal.SerializableTokenCache
    )
```

詳細については、[ConfidentialClientApplication](https://msal-python.readthedocs.io/en/latest/#msal.ClientApplication.__init__) に関する MSAL Python のリファレンス ドキュメントを参照してください。

## [.NET (低レベル)](#tab/dotnet)
機密クライアント アプリケーションでは、クライアント シークレットまたは証明書ではなく、クライアント アサーションを使用してその ID を証明することもできます。

MSAL.NET には、機密クライアント アプリに署名付きアサーションを提供する方法が 2 つあります。

- `.WithClientAssertion()`
- `.WithClientClaims()`

`WithClientAssertion` を使用する場合は、署名付き JWT を提供します。 この高度なシナリオの詳細については、[クライアント アサーション](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/msal-net-client-assertions)に関する記事を参照してください。

```csharp
string signedClientAssertion = ComputeAssertion();
app = ConfidentialClientApplicationBuilder.Create(config.ClientId)
                                          .WithClientAssertion(signedClientAssertion)
                                          .Build();
```

`WithClientClaims` を使用する場合は、Microsoft Entra ID で想定される要求と、送信する追加のクライアント要求を含む署名付きアサーションが、MSAL.NET によって生成されます。 次のコードでは、それを行う方法を示します。

```csharp
string ipAddress = "192.168.1.2";
var claims = new Dictionary<string, string> { { "client_ip", ipAddress } };
X509Certificate2 certificate = ReadCertificate(config.CertificateName);
app = ConfidentialClientApplicationBuilder.Create(config.ClientId)
                                          .WithAuthority(new Uri(config.Authority))
                                          .WithClientClaims(certificate, claims)
                                          .Build();
```

詳細については、「 [クライアント アサーション」を](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/msal-net-client-assertions)参照してください。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/scenario-daemon-call-api"} -->
## デーモン アプリからダウンストリーム Web API を呼び出す方法 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-call-api
- Summary: Web API を呼び出すデーモン アプリをビルドする方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

.NET デーモン アプリでは、Web API を呼び出すことができます。 .NET デーモン アプリでは、事前承認されたいくつかの Web API を呼び出すこともできます。

### デーモン アプリケーションからの Web API の呼び出し

ここでは、トークンを使用して API を呼び出す方法を示します。

## [.NET](#tab/idweb)
Microsoft.Identity.Web では、MSAL.NET の複雑さを抽象化します。 条件付きアクセス エラーの処理、キャッシュなど、MSAL.NET の内部を自動的に処理する上位の API が提供されます。

ダウンストリーム API を呼び出すデーモン アプリの Program.cs を次に示します。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;

// In the Program.cs, acquire a token for your downstream API

var tokenAcquirerFactory = TokenAcquirerFactory.GetDefaultInstance();
tokenAcquirerFactory.Services.AddDownstreamApi("MyApi",
    tokenAcquirerFactory.Configuration.GetSection("MyWebApi"));
var sp = tokenAcquirerFactory.Build();

var api = sp.GetRequiredService<IDownstreamApi>();
var result = await api.GetForAppAsync<IEnumerable<TodoItem>>("MyApi");
Console.WriteLine($"result = {result?.Count()}");
```

Microsoft Graph を呼び出すデーモン アプリの Program.cs を次に示します。

```csharp
var tokenAcquirerFactory = TokenAcquirerFactory.GetDefaultInstance();
tokenAcquirerFactory.Services.AddMicrosoftGraph();
var serviceProvider = tokenAcquirerFactory.Build();
try
{
    GraphServiceClient graphServiceClient = serviceProvider.GetRequiredService<GraphServiceClient>();
    var users = await graphServiceClient.Users
        .GetAsync(r => r.Options.WithAppOnly());
    Console.WriteLine($"{users.Count} users");
    Console.ReadKey();
}
catch (Exception ex) { Console.WriteLine("We could not retrieve the user's list: " + $"{ex}"); }
```

## [ジャワ](#tab/java)
```Java
HttpURLConnection conn = (HttpURLConnection) url.openConnection();

// Set the appropriate header fields in the request header.
conn.setRequestProperty("Authorization", "Bearer " + accessToken);
conn.setRequestProperty("Accept", "application/json");

String response = HttpClientHelper.getResponseStringFromConn(conn);

int responseCode = conn.getResponseCode();
if(responseCode != HttpURLConnection.HTTP_OK) {
    throw new IOException(response);
}

JSONObject responseObject = HttpClientHelper.processResponse(responseCode, response);
```

## [Node.js](#tab/nodejs)
[Axios](https://www.npmjs.com/package/axios)などの HTTP クライアントを使用し、"*承認ベアラー*" としてアクセス トークンを使用して API エンドポイント URI を呼び出します。

```JavaScript
const axios = require('axios');

async function callApi(endpoint, accessToken) {

    const options = {
        headers: {
            Authorization: `Bearer ${accessToken}`
        }
    };

    console.log('request made to web API at: ' + new Date().toString());

    try {
        const response = await axios.default.get(endpoint, options);
        return response.data;
    } catch (error) {
        console.log(error)
        return error;
    }
};
```

## [Python](#tab/python)
```Python
endpoint = "url to the API"
http_headers = {'Authorization': 'Bearer ' + result['access_token'],
                'Accept': 'application/json',
                'Content-Type': 'application/json'}
data = requests.get(endpoint, headers=http_headers, stream=False).json()
```

## [.NET 低レベル](#tab/dotnet)
#### MSAL.NET の AuthenticationResult プロパティ

トークンを取得するメソッドでは、`AuthenticationResult` が返されます。 非同期メソッドでは、`Task<AuthenticationResult>` が返されます。

MSAL.NET では、`AuthenticationResult` は次を公開します。

- Web API がリソースにアクセスするための `AccessToken`。 このパラメーターは、通常は base 64 でエンコードされた JWT の文字列です。 クライアントがアクセス トークン内を見ることはありません。 この形式が変わらないことは保証されておらず、リソース用に暗号化できます。 クライアント上のアクセス トークンのコンテンツに応じてコードを記述することは、エラーとクライアント ロジックの中断を起こす最大の原因の 1 つです。 詳細については、「[アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)」を参照してください。
- ユーザー向け `IdToken`。 このパラメーターは、エンコードされた JWT です。 詳細については、[ID トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)に関するページを参照してください。
- トークンの有効期限の日時は、`ExpiresOn` から知ることができます。
- `TenantId` には、ユーザーが存在するテナントが含まれています。 ゲスト ユーザー (Microsoft Entra B2B のシナリオ) の場合、テナント ID は一意のテナントではなく、ゲスト テナントです。 ユーザーにトークンが配信されるときに、`AuthenticationResult` にはこのユーザーに関する情報も含まれます。 アプリケーションのユーザーなしでトークンが要求される機密のクライアント フローの場合、このユーザー情報は null です。
- トークンが発行された `Scopes`。
- ユーザーの一意の ID。

#### IAccount

MSAL.NET では、`IAccount` インターフェイスでアカウントの概念が定義されます。 この破壊的変更により、正しいセマンティクスが得られます。 同じユーザーは、異なる Microsoft Entra ディレクトリに複数のアカウントを持つことができます。 また、MSAL.NET では、ホーム アカウント情報が提供されるので、ゲスト シナリオについてはより詳細な情報が提供されます。 次の図は、`IAccount` インターフェイスの構造を示しています。

[Image: IAccount インターフェイスの構造]

`AccountId` クラスでは、次の表のプロパティで、特定のテナントのアカウントを識別します。

| プロパティ | 説明 |
| --- | --- |
| `TenantId` | GUID (アカウントが存在するテナントの ID) の文字列表現。 |
| `ObjectId` | GUID (テナント内でアカウントを所有するユーザーの ID) の文字列表現。 |
| `Identifier` | アカウントの一意識別子。 `Identifier` は `ObjectId` と `TenantId` をコンマで区切って連結したものです。 base 64 ではエンコードされていません。 |

`IAccount` インターフェイスは 1 つのアカウントに関する情報を表します。 同じユーザーが異なるテナントに存在することができます。つまり、1 人のユーザーが複数のアカウントを持つことができます。 そのメンバーは、次の表のとおりです。

| プロパティ | 説明 |
| --- | --- |
| `Username` | UserPrincipalName (UPN) 形式の表示可能な値の文字列 (例: john.doe@contoso.com)。 null にすることができない HomeAccountId と HomeAccountId.Identifier とは異なり、この文字列は null にできます。 このプロパティは、MSAL.NET の以前のバージョンの `DisplayableId` の `IUser` プロパティを置き換えます。 |
| `Environment` | このアカウントの ID プロバイダーを含む文字列 (例: `login.microsoftonline.com`)。 `IdentityProvider` には、クラウド環境に加えテナントに関する情報もありますが、それを除き、このプロパティは、`IUser` の `IdentityProvider` プロパティと置き換えることができます。 ここでは値はホストのみです。 |
| `HomeAccountId` | ユーザーのホーム アカウントのアカウント ID。 このプロパティは、Microsoft Entra テナント全体でユーザーを一意に識別します。 |

#### トークンを使用して保護された API を呼び出す

MSAL によって `AuthenticationResult` に `result` が返された後、保護された Web API にアクセスする呼び出しを行う前に、これを HTTP Authorization ヘッダーに追加します。

```csharp
httpClient = new HttpClient();
httpClient.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", result.AccessToken);

// Call the web API.
HttpResponseMessage response = await _httpClient.GetAsync(apiUri);
...

```

---

### 複数の API の呼び出し

デーモン アプリの場合、呼び出す Web API は事前に承認されている必要があります。 デーモン アプリに対する増分同意はありません。 (ユーザーによる操作はありません)。テナント管理者は、アプリケーションとすべての API アクセス許可に事前に同意する必要があります。 複数の API を呼び出す場合、`AcquireTokenForClient` を呼び出すたびに各リソースのトークンを取得します。 MSAL では、不要なサービス呼び出しを回避するために、アプリケーションのトークン キャッシュを使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/scenario-desktop-acquire-token"} -->
## Web API を呼び出すためのトークンを取得する (デスクトップ アプリ) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token
- Summary: Web API を呼び出すデスクトップ アプリを構築して、そのアプリのトークンを取得する方法について説明します

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

パブリック クライアント アプリケーションのインスタンスを構築したら、それを使用して、トークンを取得します。これは、Web API を呼び出すために後で使用します。

### 推奨パターン

Web API はその*スコープ*によって定義されます。 どのようなエクスペリエンスをアプリケーション内で提供する場合でも、使用するパターンは次のようになります。

- `AcquireTokenSilent` を呼び出すことで、トークン キャッシュからのトークンの取得を体系的に試行します。
- この呼び出しが失敗した場合は、使用したい `AcquireToken` フローを使用します (ここでは `AcquireTokenXX` で表されています)。

## [.NET](#tab/dotnet)
#### MSAL.NET の場合

```csharp
AuthenticationResult result;
var accounts = await app.GetAccountsAsync();
IAccount account = ChooseAccount(accounts); // for instance accounts.FirstOrDefault
                                            // if the app manages is at most one account
try
{
 result = await app.AcquireTokenSilent(scopes, account)
                   .ExecuteAsync();
}
catch(MsalUiRequiredException ex)
{
  result = await app.AcquireTokenXX(scopes, account)
                    .WithOptionalParameterXXX(parameter)
                    .ExecuteAsync();
}
```

## [Java](#tab/java)
```java
Set<IAccount> accountsInCache = pca.getAccounts().join();
// Take first account in the cache. In a production application, you would filter
// accountsInCache to get the right account for the user authenticating.
IAccount account = accountsInCache.iterator().next();

IAuthenticationResult result;
try {
    SilentParameters silentParameters =
            SilentParameters
                    .builder(SCOPE, account)
                    .build();

    // try to acquire token silently. This call will fail since the token cache
    // does not have any data for the user you are trying to acquire a token for
    result = pca.acquireTokenSilently(silentParameters).join();
} catch (Exception ex) {
    if (ex.getCause() instanceof MsalException) {

        InteractiveRequestParameters parameters = InteractiveRequestParameters
                .builder(new URI("http://localhost"))
                .scopes(SCOPE)
                .build();

        // Try to acquire a token interactively with system browser. If successful, you should see
        // the token and account information printed out to console
        result = pca.acquireToken(parameters).join();
    } else {
        // Handle other exceptions accordingly
        throw ex;
    }
}
return result;
```

## [macOS](#tab/macOS)
#### iOS および macOS 用の MSAL の場合

Objective-C:

```objc
MSALAccount *account = [application accountForIdentifier:accountIdentifier error:nil];

MSALSilentTokenParameters *silentParams = [[MSALSilentTokenParameters alloc] initWithScopes:scopes account:account];
[application acquireTokenSilentWithParameters:silentParams completionBlock:^(MSALResult *result, NSError *error) {

    // Check the error
    if (error && [error.domain isEqual:MSALErrorDomain] && error.code == MSALErrorInteractionRequired)
    {
        // Interactive auth will be required, call acquireTokenWithParameters:error:
    }
}];
```

Swift:

```swift
guard let account = try? application.account(forIdentifier: accountIdentifier) else { return }
let silentParameters = MSALSilentTokenParameters(scopes: scopes, account: account)
application.acquireTokenSilent(with: silentParameters) { (result, error) in

    guard let authResult = result, error == nil else {

    let nsError = error! as NSError

        if (nsError.domain == MSALErrorDomain &&
            nsError.code == MSALError.interactionRequired.rawValue) {

            // Interactive auth will be required, call acquireToken()
            return
        }
        return
    }
}
```

## [Node.js](#tab/nodejs)
MSAL ノードでは、コード交換のための証明鍵 (PKCE) を使用して認可コード フロー経由でトークンを取得します。 MSAL ノードでは、メモリ内のトークン キャッシュを使用して、キャッシュ内にユーザー アカウントがあるかどうかを確認します。 存在する場合は、アカウント オブジェクトを `acquireTokenSilent()` メソッドに渡してキャッシュされたアクセス トークンを取得できます。

```javascript

const msal = require("@azure/msal-node");

const msalConfig = {
    auth: {
        clientId: "your_client_id_here",
        authority: "your_authority_here",
    }
};

const pca = new msal.PublicClientApplication(msalConfig);
const msalTokenCache = pca.getTokenCache();

let accounts = await msalTokenCache.getAllAccounts();

    if (accounts.length > 0) {

        const silentRequest = {
            account: accounts[0], // Index must match the account that is trying to acquire token silently
            scopes: ["user.read"],
        };

        pca.acquireTokenSilent(silentRequest).then((response) => {
            console.log("\nSuccessful silent token acquisition");
            console.log("\nResponse: \n:", response);
            res.sendStatus(200);
        }).catch((error) => console.log(error));
    } else {
        const {verifier, challenge} = await msal.cryptoProvider.generatePkceCodes();

        const authCodeUrlParameters = {
            scopes: ["User.Read"],
            redirectUri: "your_redirect_uri",
            codeChallenge: challenge, // PKCE Code Challenge
            codeChallengeMethod: "S256" // PKCE Code Challenge Method 
        };

        // get url to sign user in and consent to scopes needed for application
        pca.getAuthCodeUrl(authCodeUrlParameters).then((response) => {
            console.log(response);

            const tokenRequest = {
                code: response["authorization_code"],
                codeVerifier: verifier, // PKCE Code Verifier 
                redirectUri: "your_redirect_uri",
                scopes: ["User.Read"],
            };

            // acquire a token by exchanging the code
            pca.acquireTokenByCode(tokenRequest).then((response) => {
                console.log("\nResponse: \n:", response);
            }).catch((error) => {
                console.log(error);
            });
        }).catch((error) => console.log(JSON.stringify(error)));
    }
```

## [Python](#tab/python)
```python
result = None

# Firstly, check the cache to see if this end user has signed in before
accounts = app.get_accounts(username=config["username"])
if accounts:
    result = app.acquire_token_silent(config["scope"], account=accounts[0])

if not result:
    result = app.acquire_token_by_xxx(scopes=config["scope"])
```

---

デスクトップ アプリケーション内でトークンを取得するさまざまな方法があります。

- [対話型](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-interactive)
- [統合 Windows 認証](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-integrated-windows-authentication)
- [WAM](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-wam)
- [ユーザー名とパスワード](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-username-password)
- [デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-device-code-flow)

重要

ユーザーが多要素認証 (MFA) を使用してアプリケーションにログインすると、ログインできずにブロックされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/scenario-desktop-acquire-token-device-code-flow"} -->
## Web API を呼び出し、デバイス コード フローでトークンを取得する (デスクトップ アプリ) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-device-code-flow
- Summary: Web API を呼び出し、デバイス コード フローでアプリのトークンを取得するデスクトップ アプリを構築する方法について説明します

**適用対象**: [Image: 白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: 灰色の X 記号が付いた白い円。] 外部テナント ([詳細はこちら](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

Web コントロールのないコマンドライン ツールを記述するときに前述のフローを使用できない (しない) 場合は、デバイス コード フローを使用します。

### デバイス コード フロー

Microsoft Entra ID を使用した対話型認証には、Web ブラウザーが必要です。 詳細については、[Web ブラウザーの使用](https://aka.ms/msal-net-uses-web-browser)に関する記事を参照してください。 Web ブラウザーを提供しないデバイスまたはオペレーティング システム上でユーザーを認証する場合、ユーザーはデバイス コード フローによって別のデバイス (コンピューターや携帯電話など) を使用して対話形式でサインインできます。 デバイス コード フローを使用すると、アプリケーションでは、これらのデバイスまたはオペレーティング システム用に設計された 2 ステップ プロセスを通じてトークンを取得します。 このようなアプリケーションには、IoT やコマンドライン ツール (CLI) で実行されるアプリケーションがあります。 考え方は次のとおりです。

1. ユーザー認証が必要になるたびに、アプリではユーザーに対してコードを提供します。 ユーザーは、インターネットに接続されたスマートフォンなどの別のデバイスを使用して URL (例: `https://microsoft.com/devicelogin`) にアクセスするように求められます。 次に、ユーザーはそのコードを入力するように要求されます。 完了すると、Web ページにおいて通常の認証エクスペリエンス (必要に応じて、同意のプロンプトと多要素認証が含まれます) が実行されます。
2. 認証が成功すると、コマンドライン アプリはバック チャネル経由で必要なトークンを受信し、それらを使用して必要な Web API の呼び出しを実行します。

### 使用方法

## [.NET](#tab/dotnet)
`IPublicClientApplication` には `AcquireTokenWithDeviceCode` というメソッドが含まれています。

```csharp
 AcquireTokenWithDeviceCode(IEnumerable<string> scopes,
                            Func<DeviceCodeResult, Task> deviceCodeResultCallback)
```

このメソッドは、パラメーターとして次のものを受け取ります。

- アクセス トークンを要求する対象の `scopes`。
- [`DeviceCodeResult`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.devicecoderesult) を受信するコールバック。

次のサンプル コードは、最新のケースの概要 (および取得可能な例外の種類の説明とその軽減策) を示しています。 完全に機能するコード サンプルについては、GitHub の「[active-directory-dotnetcore-devicecodeflow-v2](https://github.com/azure-samples/active-directory-dotnetcore-devicecodeflow-v2)」を参照してください。

```csharp
private const string ClientId = "<client_guid>";
private const string Authority = "https://login.microsoftonline.com/contoso.com";
private readonly string[] scopes = new string[] { "user.read" };

static async Task<AuthenticationResult> GetATokenForGraph()
{
    IPublicClientApplication pca = PublicClientApplicationBuilder
            .Create(ClientId)
            .WithAuthority(Authority)
            .WithDefaultRedirectUri()
            .Build();

    var accounts = await pca.GetAccountsAsync();

    // All AcquireToken* methods store the tokens in the cache, so check the cache first
    try
    {
        return await pca.AcquireTokenSilent(scopes, accounts.FirstOrDefault())
            .ExecuteAsync();
    }
    catch (MsalUiRequiredException ex)
    {
        // No token found in the cache or Azure AD insists that a form interactive auth is required (e.g. the tenant admin turned on MFA)
        // If you want to provide a more complex user experience, check out ex.Classification

        return await AcquireByDeviceCodeAsync(pca);
    }
}

private static async Task<AuthenticationResult> AcquireByDeviceCodeAsync(IPublicClientApplication pca)
{
    try
    {
        var result = await pca.AcquireTokenWithDeviceCode(scopes,
            deviceCodeResult =>
            {
                    // This will print the message on the console which tells the user where to go sign-in using
                    // a separate browser and the code to enter once they sign in.
                    // The AcquireTokenWithDeviceCode() method will poll the server after firing this
                    // device code callback to look for the successful login of the user via that browser.
                    // This background polling (whose interval and timeout data is also provided as fields in the
                    // deviceCodeCallback class) will occur until:
                    // * The user has successfully logged in via browser and entered the proper code
                    // * The timeout specified by the server for the lifetime of this code (typically ~15 minutes) has been reached
                    // * The developing application calls the Cancel() method on a CancellationToken sent into the method.
                    //   If this occurs, an OperationCanceledException will be thrown (see catch below for more details).
                    Console.WriteLine(deviceCodeResult.Message);
                return Task.FromResult(0);
            }).ExecuteAsync();

        Console.WriteLine(result.Account.Username);
        return result;
    }

    // TODO: handle or throw all these exceptions depending on your app
    catch (MsalServiceException ex)
    {
        // Kind of errors you could have (in ex.Message)

        // AADSTS50059: No tenant-identifying information found in either the request or implied by any provided credentials.
        // Mitigation: as explained in the message from Azure AD, the authority needs to be tenanted. you have probably created
        // your public client application with the following authorities:
        // https://login.microsoftonline.com/common or https://login.microsoftonline.com/organizations

        // AADSTS90133: Device Code flow is not supported under /common or /consumers endpoint.
        // Mitigation: as explained in the message from Azure AD, the authority needs to be tenanted

        // AADSTS90002: Tenant <tenantId or domain you used in the authority> not found. This may happen if there are
        // no active subscriptions for the tenant. Check with your subscription administrator.
        // Mitigation: if you have an active subscription for the tenant this might be that you have a typo in the
        // tenantId (GUID) or tenant domain name.
    }
    catch (OperationCanceledException ex)
    {
        // If you use a CancellationToken, and call the Cancel() method on it, then this *may* be triggered
        // to indicate that the operation was cancelled.
        // See https://learn.microsoft.com/dotnet/standard/threading/cancellation-in-managed-threads
        // for more detailed information on how C# supports cancellation in managed threads.
    }
    catch (MsalClientException ex)
    {
        // Possible cause - verification code expired before contacting the server
        // This exception will occur if the user does not manage to sign-in before a time out (15 mins) and the
        // call to `AcquireTokenWithDeviceCode` is not cancelled in between
    }
}
```

## [ジャワ](#tab/java)
この抜粋は、[MSAL Java コード サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-java/blob/dev/msal4j-sdk/src/samples/public-client/DeviceCodeFlow.java)から取得したものです。

```java
 private static IAuthenticationResult acquireTokenDeviceCode() throws Exception {

        // Load token cache from file and initialize token cache aspect. The token cache will have
        // dummy data, so the acquireTokenSilently call will fail.
        TokenCacheAspect tokenCacheAspect = new TokenCacheAspect("sample_cache.json");

        PublicClientApplication pca = PublicClientApplication.builder(CLIENT_ID)
                .authority(AUTHORITY)
                .setTokenCacheAccessAspect(tokenCacheAspect)
                .build();

        Set<IAccount> accountsInCache = pca.getAccounts().join();
        // Take first account in the cache. In a production application, you would filter
        // accountsInCache to get the right account for the user authenticating.
        IAccount account = accountsInCache.iterator().next();

        IAuthenticationResult result;
        try {
            SilentParameters silentParameters =
                    SilentParameters
                            .builder(SCOPE, account)
                            .build();

            // try to acquire token silently. This call will fail since the token cache
            // does not have any data for the user you are trying to acquire a token for
            result = pca.acquireTokenSilently(silentParameters).join();
        } catch (Exception ex) {
            if (ex.getCause() instanceof MsalException) {

                Consumer<DeviceCode> deviceCodeConsumer = (DeviceCode deviceCode) ->
                        System.out.println(deviceCode.message());

                DeviceCodeFlowParameters parameters =
                        DeviceCodeFlowParameters
                                .builder(SCOPE, deviceCodeConsumer)
                                .build();

                // Try to acquire a token via device code flow. If successful, you should see
                // the token and account information printed out to console, and the sample_cache.json
                // file should have been updated with the latest tokens.
                result = pca.acquireToken(parameters).join();
            } else {
                // Handle other exceptions accordingly
                throw ex;
            }
        }
        return result;
    }
```

## [macOS](#tab/macOS)
このフローは macOS には適用されません。

## [Node.js](#tab/nodejs)
この抜粋は、[MSAL ノード dev サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/device-code)から取得したものです。

```javascript
const msal = require('@azure/msal-node');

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
    timeout: 20,
};

pca.acquireTokenByDeviceCode(deviceCodeRequest).then((response) => {
    console.log(JSON.stringify(response));
}).catch((error) => {
    console.log(JSON.stringify(error));
});
```

## [Python](#tab/python)
この抜粋は、[MSAL Python dev サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-python/blob/dev/sample/)から取得したものです。

```python
# Create a preferably long-lived app instance which maintains a token cache.
app = msal.PublicClientApplication(
    config["client_id"], authority=config["authority"],
    # token_cache=...  # Default cache is in memory only.
                       # You can learn how to use SerializableTokenCache from
                       # https://msal-python.rtfd.io/en/latest/#msal.SerializableTokenCache
    )

# The pattern to acquire a token looks like this.
result = None

# Note: If your device-flow app does not have any interactive ability, you can
#   completely skip the following cache part. But here we demonstrate it anyway.
# We now check the cache to see if we have some end users signed in before.
accounts = app.get_accounts()
if accounts:
    logging.info("Account(s) exists in cache, probably with token too. Let's try.")
    print("Pick the account you want to use to proceed:")
    for a in accounts:
        print(a["username"])
    # Assuming the end user chose this one
    chosen = accounts[0]
    # Now let's try to find a token in cache for this account
    result = app.acquire_token_silent(config["scope"], account=chosen)

if not result:
    logging.info("No suitable token exists in cache. Let's get a new one from Azure AD.")

    flow = app.initiate_device_flow(scopes=config["scope"])
    if "user_code" not in flow:
        raise ValueError(
            "Fail to create device flow. Err: %s" % json.dumps(flow, indent=4))

    print(flow["message"])
    sys.stdout.flush()  # Some terminal needs this to ensure the message is shown

    # Ideally you should wait here, in order to save some unnecessary polling
    # input("Press Enter after signing in from another device to proceed, CTRL+C to abort.")

    result = app.acquire_token_by_device_flow(flow)  # By default it will block
        # You can follow this instruction to shorten the block time
        #    https://msal-python.readthedocs.io/en/latest/#msal.PublicClientApplication.acquire_token_by_device_flow
        # or you may even turn off the blocking behavior,
        # and then keep calling acquire_token_by_device_flow(flow) in your own customized loop
```

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/scenario-desktop-acquire-token-integrated-windows-authentication"} -->
## Web API を呼び出し、統合 Windows 認証でトークンを取得する (デスクトップ アプリ) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-integrated-windows-authentication
- Summary: Web API を呼び出し、統合 Windows 認証でアプリのトークンを取得するデスクトップ アプリを構築する方法について説明します

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

ドメインまたは Microsoft Entra 参加済みのマシンでドメイン ユーザーをサインインさせるには、統合 Windows 認証 (IWA) を使用します。

### 制約

- 統合 Windows 認証は、"*フェデレーション+*" ユーザー (Active Directory で作成され、Microsoft Entra ID によってサポートされているユーザー) に対してのみ使用できます。 Microsoft Entra ID で直接作成され、Active Directory のサポートのないユーザー ("*マネージド*" ユーザーと呼ばれます) はこの認証フローを使用できません。 この制限は、ユーザー名とパスワードのフローには影響しません。
- IWA では[多要素認証 (MFA)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks) はバイパスされません。 MFA が構成されている状況では、MFA チャレンジが必要な場合に IWA が失敗する可能性があります。これは、MFA でユーザーの操作が必要になるためです。

    IWA は非対話型ですが、MFA にはユーザーの操作が必要です。 ID プロバイダーが MFA の実行を要求するタイミングの制御は、ユーザーではなくテナント管理者が行います。 弊社の観測によると、MFA が必要なのは、他の国/地域からサインインする場合と VPN 経由で企業ネットワークに接続されていない場合です。ただし、VPN 経由で接続されている場合であっても MFA が必要になる可能性があります。 確定的なルール セットを想定しないでください。 Microsoft Entra ID では、AI を使用して、MFA が必要かどうかを継続的に学習します。 IWA が失敗した場合は、対話型認証やデバイス コード フローなどのユーザー プロンプトにフォールバックしてください。
- `PublicClientApplicationBuilder` で渡される機関の要件は次のとおりです。

    - `https://login.microsoftonline.com/{tenant}/` の形式でテナント化されている。ここで、`tenant` は、テナント ID を表す GUID またはテナントに関連付けられているドメインです。
    - 任意の職場および学校アカウント用である: `https://login.microsoftonline.com/organizations/`。
    - Microsoft 個人アカウントはサポートされていません。 /common および /consumers テナントを使用することはできません。
- 統合 Windows 認証はサイレント フローであるため、次の要件が適用されます。

    - アプリケーションのユーザーが、アプリケーションの使用に事前に同意しておく必要があります。
    - または、テナント管理者が、テナント内のすべてのユーザーによるアプリケーションの使用に事前に同意しておく必要があります。
    - つまり、以下の要件が適用されます。
        - 開発者が自分で Azure portal 上の **[許可]** ボタンを選択しておきます。
        - または、テナント管理者がアプリケーションの登録の **[API のアクセス許可]** タブにある **[{テナント ドメイン} の管理者の同意を付与/取り消す]** ボタンを選択しておきます。 詳細については、「[Web API にアクセスするためのアクセス許可を追加する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-access-web-apis#add-permissions-to-access-your-web-api)」を参照してください。
        - または、ユーザーがアプリケーションに同意する方法を指定しておきます。 詳細については、「[個々のユーザーの同意を要求する](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview#user-consent)」を参照してください。
        - または、テナント管理者がアプリケーションに同意する方法を指定しておきます。 詳細については、[管理者の同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview#administrator-consent)に関する記事を参照してください。
- このフローは、.NET デスクトップ、.NET、UWP の各アプリに対して有効です。

同意の詳細については、[Microsoft ID プラットフォームでのアクセス許可と同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)に関する記事を参照してください。

### 使用方法の確認

## [.NET](#tab/dotnet)
MSAL.NET では、次のように使用します。

```csharp
AcquireTokenByIntegratedWindowsAuth(IEnumerable<string> scopes)
```

通常、必要なパラメーターは 1 つだけです (`scopes`)。 Windows 管理者によるポリシーの設定方法に応じて、Windows マシン上のアプリケーションではサインインしているユーザーの検索が許可されない場合があります。 その場合は、2 番目のメソッドである `.WithUsername()` を使用して、サインインしているユーザーのユーザー名を UPN 形式で渡します (例: `joe@contoso.com`)。

次のサンプルは、最新のケース (および取得可能な例外の種類の説明とその軽減策) を示しています。

```csharp
static async Task GetATokenForGraph()
{
 string authority = "https://login.microsoftonline.com/contoso.com";
 string[] scopes = new string[] { "user.read" };
 IPublicClientApplication app = PublicClientApplicationBuilder
      .Create(clientId)
      .WithAuthority(authority)
      .Build();

 var accounts = await app.GetAccountsAsync();

 AuthenticationResult result = null;
 if (accounts.Any())
 {
  result = await app.AcquireTokenSilent(scopes, accounts.FirstOrDefault())
      .ExecuteAsync();
 }
 else
 {
  try
  {
   result = await app.AcquireTokenByIntegratedWindowsAuth(scopes)
      .ExecuteAsync(CancellationToken.None);
  }
  catch (MsalUiRequiredException ex)
  {
   // MsalUiRequiredException: AADSTS65001: The user or administrator has not consented to use the application
   // with ID '{appId}' named '{appName}'.Send an interactive authorization request for this user and resource.

   // you need to get user consent first. This can be done, if you are not using .NET (which does not have any Web UI)
   // by doing (once only) an AcquireToken interactive.

   // If you are using .NET or don't want to do an AcquireTokenInteractive, you might want to suggest the user to navigate
   // to a URL to consent: https://login.microsoftonline.com/common/oauth2/v2.0/authorize?client_id={clientId}&response_type=code&scope=user.read

   // AADSTS50079: The user is required to use multi-factor authentication.
   // There is no mitigation - if MFA is configured for your tenant and AAD decides to enforce it,
   // you need to fallback to an interactive flows such as AcquireTokenInteractive or AcquireTokenByDeviceCode
   }
   catch (MsalServiceException ex)
   {
    // Kind of errors you could have (in ex.Message)

    // MsalServiceException: AADSTS90010: The grant type is not supported over the /common or /consumers endpoints. Please use the /organizations or tenant-specific endpoint.
    // you used common.
    // Mitigation: as explained in the message from Azure AD, the authority needs to be tenanted or otherwise organizations

    // MsalServiceException: AADSTS70002: The request body must contain the following parameter: 'client_secret or client_assertion'.
    // Explanation: this can happen if your application was not registered as a public client application in Azure AD
    // Mitigation: in the Azure portal, edit the manifest for your application and set the `allowPublicClient` to `true`
   }
   catch (MsalClientException ex)
   {
      // Error Code: unknown_user Message: Could not identify logged in user
      // Explanation: the library was unable to query the current Windows logged-in user or this user is not AD or AAD
      // joined (work-place joined users are not supported).

      // Mitigation 1: on UWP, check that the application has the following capabilities: Enterprise Authentication,
      // Private Networks (Client and Server), User Account Information

      // Mitigation 2: Implement your own logic to fetch the username (e.g. john@contoso.com) and use the
      // AcquireTokenByIntegratedWindowsAuth form that takes in the username

      // Error Code: integrated_windows_auth_not_supported_managed_user
      // Explanation: This method relies on a protocol exposed by Active Directory (AD). If a user was created in Azure
      // Active Directory without AD backing ("managed" user), this method will fail. Users created in AD and backed by
      // AAD ("federated" users) can benefit from this non-interactive method of authentication.
      // Mitigation: Use interactive authentication
   }
 }

 Console.WriteLine(result.Account.Username);
}
```

AcquireTokenByIntegratedWindowsAuthentication で使用可能な修飾子の一覧については、[AcquireTokenByIntegratedWindowsAuthParameterBuilder](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokenbyintegratedwindowsauthparameterbuilder#methods) に関する記事を参照してください。

## [ジャワ](#tab/java)
この抜粋は、[MSAL Java コード サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-java/blob/dev/msal4j-sdk/src/samples/public-client/IntegratedWindowsAuthenticationFlow.java)から取得したものです。

```java
   PublicClientApplication pca = PublicClientApplication.builder(clientId)
                .authority(authority)
                .build();

        Set<IAccount> accountsInCache = pca.getAccounts().join();
        IAccount account = getAccountByUsername(accountsInCache, username);

        //Attempt to acquire token when user's account is not in the application's token cache
        IAuthenticationResult result = acquireTokenIntegratedWindowsAuth(pca, scope, account, username);
        System.out.println("Account username: " + result.account().username());
        System.out.println("Access token:     " + result.accessToken());
        System.out.println("Id token:         " + result.idToken());
        System.out.println();

        //Get list of accounts from the application's token cache, and search them for the configured username
        //getAccounts() will be empty on this first call, as accounts are added to the cache when acquiring a token
        accountsInCache = pca.getAccounts().join();
        account = getAccountByUsername(accountsInCache, username);

        //Attempt to acquire token again, now that the user's account and a token are in the application's token cache
        result = acquireTokenIntegratedWindowsAuth(pca, scope, account, username);
        System.out.println("Account username: " + result.account().username());
        System.out.println("Access token:     " + result.accessToken());
        System.out.println("Id token:         " + result.idToken());
    }

    private static IAuthenticationResult acquireTokenIntegratedWindowsAuth( PublicClientApplication pca,
                                                                            Set<String> scope,
                                                                            IAccount account,
                                                                            String username) throws Exception {

        IAuthenticationResult result;
        try {
            SilentParameters silentParameters =
                    SilentParameters
                            .builder(scope)
                            .account(account)
                            .build();
            // Try to acquire token silently. This will fail on the first acquireTokenIntegratedWindowsAuth() call
            // because the token cache does not have any data for the user you are trying to acquire a token for
            result = pca.acquireTokenSilently(silentParameters).join();
            System.out.println("==acquireTokenSilently call succeeded");
        } catch (Exception ex) {
            if (ex.getCause() instanceof MsalException) {
                System.out.println("==acquireTokenSilently call failed: " + ex.getCause());
                IntegratedWindowsAuthenticationParameters parameters =
                        IntegratedWindowsAuthenticationParameters
                                .builder(scope, username)
                                .build();

                // Try to acquire a token using Integrated Windows Authentication (IWA). You will need to generate a Kerberos ticket.
                // If successful, you should see the token and account information printed out to console
                result = pca.acquireToken(parameters).join();
                System.out.println("==Integrated Windows Authentication flow succeeded");
            } else {
                // Handle other exceptions accordingly
                throw ex;
            }
        }
        return result;
    }
```

## [macOS](#tab/macOS)
このフローは macOS には適用されません。

## [Node.js](#tab/nodejs)
このフローは、MSAL ノードではまだサポートされていません。

## [Python](#tab/python)
このフローは、MSAL Python ではまだサポートされていません。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/scenario-desktop-acquire-token-interactive"} -->
## Web API を呼び出し、対話式でトークンを取得する (デスクトップ アプリ) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-interactive
- Summary: Web API を呼び出し、対話式でアプリのトークンを取得するデスクトップ アプリを構築する方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

次の例は、Microsoft Graph を使用してユーザーのプロファイルを読み取るためにトークンを対話形式で取得する最小限のコードを示しています。

## [.NET](#tab/dotnet)
#### MSAL.NET のコード

```csharp
string[] scopes = new string[] { "user.read" };

var app = PublicClientApplicationBuilder.Create("YOUR_CLIENT_ID")
    .WithDefaultRedirectUri()
    .Build();

var accounts = await app.GetAccountsAsync();

AuthenticationResult result;
try
{
    result = await app.AcquireTokenSilent(scopes, accounts.FirstOrDefault())
      .ExecuteAsync();
}
catch (MsalUiRequiredException)
{
    result = await app.AcquireTokenInteractive(scopes).ExecuteAsync();
}
```

#### 必須のパラメーター

`AcquireTokenInteractive` の必須パラメーターは `scopes` の 1 つだけです。 これには、トークンを必要とするスコープを定義する文字列の列挙型が含まれています。 Microsoft Graph 用のトークンの場合、必要なスコープは各 Microsoft Graph API の API リファレンスの「アクセス許可」というセクションにあります。たとえば、[ユーザーの連絡先を一覧表示する](https://learn.microsoft.com/ja-jp/graph/api/user-list-contacts)には、`User.Read` および `Contacts.Read` の両方をスコープとして使用する必要があります。 詳細については、「[Microsoft Graph のアクセス許可のリファレンス](https://learn.microsoft.com/ja-jp/graph/permissions-reference)」を参照してください。

デスクトップ アプリケーションとモバイル アプリケーションの両方で、 `.WithParentActivityOrWindow`を使用して対話型サインイン UI の親ウィンドウまたはアクティビティを指定することが重要です。 多くの場合、これは要件であり、MSAL は例外を発生させます。

デスクトップ アプリケーションについては、「[親ウィンドウ ハンドル](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-wam#parent-window-handles)」を参照してください。

モバイル アプリケーションの場合は、`Activity` (Android) または `UIViewController` (iOS) を指定します。

#### MSAL.NET の特定の省略可能なパラメーター

次の省略可能なパラメーターを使用すると、対話型トークン取得エクスペリエンスをカスタマイズできます。

##### WithParentActivityOrWindow

サインイン エクスペリエンスは対話型であるため、親ウィンドウまたはアクティビティの指定は重要です。 `AcquireTokenInteractive` には、親ウィンドウまたはアクティビティを (それをサポートするプラットフォーム用に) 指定できる 1 つの特定の省略可能なパラメーターがあります。 デスクトップ アプリケーションで `.WithParentActivityOrWindow` を使用する場合、その型はプラットフォームによって異なります。

または、サインイン ダイアログが画面のどこに表示されるかを制御する必要がない場合は、省略可能な親ウィンドウ パラメーターを省略してウィンドウを作成することができます。 このオプションは、コマンド ラインに基づいたアプリケーション、他の任意のバックエンド サービスへの呼び出しを渡すために使用されるアプリケーション、ユーザーの操作のためのウィンドウを必要としないアプリケーションに適用されます。

```csharp
// net45
WithParentActivityOrWindow(IntPtr windowPtr)
WithParentActivityOrWindow(IWin32Window window)

// Mac
WithParentActivityOrWindow(NSWindow window)

// .NET Standard (this will be on all platforms at runtime, but only on .NET Standard platforms at build time)
WithParentActivityOrWindow(object parent).
```

解説:

- .NET Standard では、想定される `object` の値は `Activity` (Android の場合)、`UIViewController` (iOS の場合)、`NSWindow` (Mac の場合)、`IWin32Window` または `IntPr` (Windows の場合) です。
- Windows では、埋め込みブラウザーが適切な UI 同期コンテキストを取得するように、UI スレッドから `AcquireTokenInteractive` を呼び出す必要があります。 UI スレッドからの呼び出しでない場合は、メッセージが適切にポンプされなかったり、UI によるデッドロック シナリオの原因となったりする可能性があります。 UI スレッドでない場所で UI スレッドから Microsoft 認証ライブラリ (MSAL) を呼び出す方法の 1 つとしては、Windows Presentation Foundation (WPF) で `Dispatcher` を使用する方法があります。
- WPF を使用している場合に WPF コントロールからウィンドウを取得するには、`WindowInteropHelper.Handle` クラスを使用できます。 そして、呼び出しは WPF コントロール (`this`) から次のように行われます。

    ```csharp
    result = await app.AcquireTokenInteractive(scopes)
                      .WithParentActivityOrWindow(new WindowInteropHelper(this).Handle)
                      .ExecuteAsync();
    ```

##### WithPrompt

`WithPrompt()` を使用して、プロンプトを指定してユーザーとのインタラクティビティを制御します。 厳密な動作を [Microsoft.Identity.Client.Prompt](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.prompt) 構造体で制御できます。

この構造体では次の定数を定義します。

- `SelectAccount` により、ユーザーがセッションを確立しているアカウントを含む、アカウントの選択ダイアログがセキュリティ トークン サービス (STS) で強制的に表示されます。 これは既定のオプションです。 これは、さまざまな ID からの選択をユーザーにさせる場合に有用です。

    このオプションを使用すると、MSAL から ID プロバイダーに `prompt=select_account` が送信されます。 これにより、使用可能な情報 (アカウント、ユーザーのセッションの有無など) に基づいて最適なエクスペリエンスが提供されます。 正当な理由がない限り、変更しないでください。
- `Consent` により、アプリケーションで以前に同意が得られている場合であっても、ユーザーの同意を強制的に求めることができます。 この場合、MSAL から ID プロバイダーに `prompt=consent` が送信されます。 このオプションは、組織のガバナンスによって、アプリケーションを開くたびに同意のダイアログ ボックスをユーザーに対して表示することを求めるような、セキュリティを重視する一部のアプリケーションで使用できます。
- `ForceLogin` により、このユーザー プロンプトが不要な場合でも、アプリケーションでユーザーに資格情報の入力を求めるようにすることができます。 このオプションは、トークンの取得に失敗した場合に、ユーザーが再度サインインできるようにするのに役立ちます。 この場合、MSAL から ID プロバイダーに `prompt=login` が送信されます。 組織では、このオプションを、アプリケーションの特定の部分にアクセスするたびにユーザーが再度サインインすることがガバナンスとして求められる、セキュリティを重視するアプリケーションで使用することがあります。
- `Create` により、`prompt=create` を ID プロバイダーに送信することで、外部 ID のためのサインアップ エクスペリエンスがトリガーされます。 Azure Active Directory B2C (Azure AD B2C) アプリでは、このプロンプトを送信しないでください。 詳細については、「[セルフサービス サインアップのユーザー フローをアプリに追加する](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-user-flow)」を参照してください。
- `Never`（.NET 4.5 および Windows ランタイム のみ）では、ユーザーに確認を求めません。 代わりに、非表示の埋め込み Web ビューに格納された Cookie の使用を試みます。

    このオプションを使用すると、失敗する場合があります。 その場合、`AcquireTokenInteractive` は、UI 操作が必要であることを通知するために例外をスローします。 次に、別の `Prompt` パラメーターが使用されます。
- `NoPrompt` は、ID プロバイダーにプロンプトを送信しません。 ID プロバイダーは、ユーザーに最適なサインイン エクスペリエンスを決定します (シングル サインオンまたはアカウントの選択)。

    このオプションは、Azure AD B2C でプロファイル ポリシーを編集する場合には必須です。 詳細については、[Azure AD B2C での詳細](https://aka.ms/msal-net-b2c-specificities)に関するページを参照してください。

##### WithUseEmbeddedWebView

`WithUseEmbeddedWebView` では、埋め込み WebView とシステム WebView のどちらを強制的に使用するかを指定できます (使用可能な場合)。 詳細については、[Web ブラウザーの使用](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/using-web-browsers)に関する記事を参照してください。

```csharp
var result = await app.AcquireTokenInteractive(scopes)
                    .WithUseEmbeddedWebView(true)
                    .ExecuteAsync();
```

##### WithExtraScopeToConsent

`WithExtraScopeToConsent` は、ユーザーが前もって複数のリソースに同意し、増分同意を使用しない高度なシナリオ用です。 開発者は通常、MSAL.NET とMicrosoft ID プラットフォームでは追加の同意を使用します。

```csharp
var result = await app.AcquireTokenInteractive(scopesForCustomerApi)
                     .WithExtraScopeToConsent(scopesForVendorApi)
                     .ExecuteAsync();
```

##### WithCustomWebUi

Web UI は、ブラウザーを起動するメカニズムです。 このメカニズムは、専用の UI WebBrowser コントロール、またはブラウザーを開くことを委任する方法の場合があります。 MSAL によりほとんどのプラットフォームに Web UI の実装が提供されますが、これらの場合には、ブラウザーを自分でホストする必要があることがあります。

- デスクトップ上の Blazor、Unity、Mono など、MSAL が明示的にカバーしていないプラットフォームがあります。
- UI でアプリケーションのテストを行い、Selenium で使用できる自動化されたブラウザーを使用する必要がある場合。
- ブラウザーと MSAL を実行するアプリが別々のプロセスにある場合。

これを実現するには、MSAL に `start Url` を指定します。これは、ユーザーが自分のユーザー名などの項目を入力できるように、ブラウザーに表示される必要があります。 認証が完了したら、Microsoft Entra ID によって提供されるコードが含まれる MSAL `end Url` にアプリを返す必要があります。 `end Url` のホストは常に `redirectUri` です。 `end Url` をインターセプトするには、次のいずれかを行います。

- `redirect Url` に到達するまでブラウザーのリダイレクトを追跡します。
- ブラウザーを監視する URL にリダイレクトさせます。

`WithCustomWebUi` は、パブリック クライアント アプリケーションで独自の UI を提供するために使用できる拡張ポイントです。 また、ユーザーが ID プロバイダーの `/Authorize` エンドポイントを経由し、サインインして同意できるようにすることもできます。 MSAL.NET では、その後で認証コードを引き換えて、トークンを取得できます。

たとえば、Visual Studio で `WithCustomWebUi` を使用して、電子アプリケーション (Visual Studio フィードバックなど) に Web 操作を提供させて、ほとんどの処理を MSAL.NET に任せることができます。 また、`WithCustomWebUi` を使用して UI オートメーションを提供することもできます。

パブリック クライアント アプリケーションの場合、MSAL.NET では Proof Key for Code Exchange (PKCE) 標準を使用してセキュリティが確保されるようにします。 コードを引き換えることができるのは MSAL.NET のみです。 詳細については、「[RFC 7636 - Proof Key for Code Exchange by OAuth Public Clients](https://tools.ietf.org/html/rfc7636)」を参照してください。

```csharp
using Microsoft.Identity.Client.Extensions;
```

###### WithCustomWebUI を使用する

`WithCustomWebUI` を使用するには、次の手順に従います。

1. `ICustomWebUi` インターフェイスを実装します。 詳細については、[GitHubの ICustomWebUi インターフェイス ソースを](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/blob/053a98d16596be7e9ca1ab916924e5736e341fe8/src/Microsoft.Identity.Client/Extensibility/ICustomWebUI.cs#L32-L70)参照してください。
2. 1 つの `AcquireAuthorizationCodeAsync` メソッドを実装し、MSAL.NET が計算する認証コード URL を受け入れます。
3. ユーザーに ID プロバイダーとの対話を実行させ、ID プロバイダーが実装のコールバックに使用した URL (認証コードを含む) を返します。 問題がある場合は、MSAL と適切に連携するために、`MsalExtensionException` 例外が実装によってスローされます。
4. `AcquireTokenInteractive` の呼び出しで、カスタム Web UI のインスタンスを渡して `.WithCustomWebUi()` 修飾子を使用します。

    ```csharp
    result = await app.AcquireTokenInteractive(scopes)
                      .WithCustomWebUi(yourCustomWebUI)
                      .ExecuteAsync();
    ```

MSAL.NET チームでは、この拡張メカニズムを使用するように UI テストを書き換えました。 関心がある場合は、MSAL.NET のソース コードで [SeleniumWebUI](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/blob/053a98d16596be7e9ca1ab916924e5736e341fe8/tests/Microsoft.Identity.Test.Integration/Infrastructure/SeleniumWebUI.cs#L15-L160) クラスをご確認ください。

###### SystemWebViewOptions を使用して優れたエクスペリエンスを提供する

MSAL.NET 4.1 [`SystemWebViewOptions`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.systemwebviewoptions) から、以下を指定できます。

- システム Web ブラウザーでサインイン エラーまたは同意エラーが表示される場合に、(`BrowserRedirectError`) に移動する URI または (`HtmlMessageError`) を表示する HTML フラグメント。
- サインインあるいは同意が成功した場合に、(`BrowserRedirectSuccess`) に移動する URI または (`HtmlMessageSuccess`) を表示する HTML フラグメント。
- システム ブラウザーを起動するために実行するアクション。 `OpenBrowserAsync` デリゲートを設定して、独自の実装を提供できます。 このクラスでは、2 つのブラウザー (Microsoft Edge 用の `OpenWithEdgeBrowserAsync` と `OpenWithChromeEdgeBrowserAsync` 用 の ) の既定の実装も用意されています。

この構造体を使用するには、次の例のように記述します。

```csharp
IPublicClientApplication app;
...

options = new SystemWebViewOptions
{
 HtmlMessageError = "<b>Sign-in failed. You can close this tab ...</b>",
 BrowserRedirectSuccess = "https://contoso.com/help-for-my-awesome-commandline-tool.html"
};

var result = app.AcquireTokenInteractive(scopes)
                .WithEmbeddedWebView(false)       // The default in .NET
                .WithSystemWebViewOptions(options)
                .Build();
```

##### その他の省略可能なパラメーター

`AcquireTokenInteractive`の追加の省略可能なパラメーターについては、「[AcquireTokenInteractiveParameterBuilder](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokeninteractiveparameterbuilder#methods)」を参照してください。

## [ジャワ](#tab/java)
#### MSAL Javaのコード

```java
private static IAuthenticationResult acquireTokenInteractive() throws Exception {

    // Load the token cache from the file and initialize the token cache aspect. The token cache will have
    // dummy data, so the acquireTokenSilently call will fail.
    TokenCacheAspect tokenCacheAspect = new TokenCacheAspect("sample_cache.json");

    PublicClientApplication pca = PublicClientApplication.builder(CLIENT_ID)
            .authority(AUTHORITY)
            .setTokenCacheAccessAspect(tokenCacheAspect)
            .build();

    Set<IAccount> accountsInCache = pca.getAccounts().join();
    // Take the first account in the cache. In a production application, you would filter
    // accountsInCache to get the right account for the user who is authenticating.
    IAccount account = accountsInCache.iterator().next();

    IAuthenticationResult result;
    try {
        SilentParameters silentParameters =
                SilentParameters
                        .builder(SCOPE, account)
                        .build();

        // try to acquire the token silently. This call will fail because the token cache
        // does not have any data for the user you're trying to acquire a token for
        result = pca.acquireTokenSilently(silentParameters).join();
    } catch (Exception ex) {
        if (ex.getCause() instanceof MsalException) {

            InteractiveRequestParameters parameters = InteractiveRequestParameters
                    .builder(new URI("http://localhost"))
                    .scopes(SCOPE)
                    .build();

            // Try to acquire a token interactively with the system browser. If successful, you should see
            // the token and account information printed out to the console
            result = pca.acquireToken(parameters).join();
        } else {
            // Handle other exceptions accordingly
            throw ex;
        }
    }
    return result;
}
```

## [macOS](#tab/macOS)
#### iOS および macOS 用の MSAL のコード

次の例は、iOS および macOS 用 MSAL での対話型トークンの取得 (Objective-C と Swift) を示しています。

```objc
MSALInteractiveTokenParameters *interactiveParams = [[MSALInteractiveTokenParameters alloc] initWithScopes:scopes webviewParameters:[MSALWebviewParameters new]];
[application acquireTokenWithParameters:interactiveParams completionBlock:^(MSALResult *result, NSError *error) {
    if (!error)
    {
        // You'll want to get the account identifier to retrieve and reuse the account
        // for later acquireToken calls
        NSString *accountIdentifier = result.account.identifier;

        NSString *accessToken = result.accessToken;
    }
}];
```

```swift
let interactiveParameters = MSALInteractiveTokenParameters(scopes: scopes, webviewParameters: MSALWebviewParameters())
application.acquireToken(with: interactiveParameters, completionBlock: { (result, error) in

    guard let authResult = result, error == nil else {
        print(error!.localizedDescription)
        return
    }

    // Get the access token from the result
    let accessToken = authResult.accessToken
})
```

## [Node.js](#tab/nodejs)
MSAL ノードでは、コード交換のための証明鍵 (PKCE) を使用して認可コード フロー経由でトークンを取得します。 このプロセスは 2 つの手順で構成されます。

1. アプリケーションで、認可コードを生成するために使用できる URL が取得されます。 ユーザーはブラウザーで URL を開き、資格情報を入力できます。 その後、認可コードとともに、`redirectUri`（アプリ登録時に登録されたもの）にリダイレクトして戻されます。
2. アプリケーションでは受け取った認可コードを `acquireTokenByCode()` メソッドに渡し、そこでアクセス トークンに交換されます。

```javascript
const msal = require("@azure/msal-node");

const msalConfig = {
    auth: {
        clientId: "your_client_id_here",
        authority: "your_authority_here",
    }
};

const pca = new msal.PublicClientApplication(msalConfig);

const {verifier, challenge} = await msal.cryptoProvider.generatePkceCodes();

const authCodeUrlParameters = {
    scopes: ["User.Read"],
    redirectUri: "your_redirect_uri",
    codeChallenge: challenge, // PKCE code challenge
    codeChallengeMethod: "S256" // PKCE code challenge method 
};

// Get the URL to sign in the user and consent to scopes needed for the application
pca.getAuthCodeUrl(authCodeUrlParameters).then((response) => {
    console.log(response);

    const tokenRequest = {
        code: response["authorization_code"],
        codeVerifier: verifier // PKCE code verifier 
        redirectUri: "your_redirect_uri",
        scopes: ["User.Read"],
    };

    // Acquire a token by exchanging the code
    pca.acquireTokenByCode(tokenRequest).then((response) => {
        console.log("\nResponse: \n:", response);
    }).catch((error) => {
        console.log(error);
    });
}).catch((error) => console.log(JSON.stringify(error)));
```

## [Python](#tab/python)
#### MSAL Pythonのコード

Note

この機能には、MSAL Python バージョン 1.7 以降が必要です。

MSAL Pythonには、トークンを取得するための対話型メソッドが用意されています。

```python
result = None

# Check the cache to see if this user has signed in before
accounts = app.get_accounts(username=config["username"])
if accounts:
    result = app.acquire_token_silent(config["scope"], account=accounts[0])

if not result:
    result = app.acquire_token_interactive(  # It automatically provides PKCE protection
         scopes=config["scope"])
```

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/scenario-desktop-acquire-token-username-password"} -->
## ユーザー名とパスワードを使用して Web API を呼び出すためのトークンを取得する (デスクトップ アプリ) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-username-password
- Summary: デスクトップ アプリでのユーザー名とパスワード (ROPC) フローのしくみ、非推奨となる理由、より安全な認証フローに移行する方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

デスクトップ アプリケーションでは、リソース所有者 パスワード 認証情報と呼ばれるユーザー名とパスワードのフローを使ってサイレントにトークンを取得できます。

警告

ユーザー名とパスワードのフローは、セキュリティ 上のリスクにより非推奨になりました。 Microsoft では、より安全な認証フローを使用することをお勧めします。 [リソース所有者パスワード資格情報 (ROPC) フローから移行する](https://aka.ms/msal-ropc-migration)方法に関するガイダンスに従ってください。 ROPC フローによって発生するリスクと課題の詳細については、[「パスワードの増大する問題の解決策は何ですか?」](https://news.microsoft.com/features/whats-solution-growing-problem-passwords-says-microsoft/)を参照してください。

さらに、ユーザー名とパスワードを使用することで、開発者は次のような多くのことを放棄します。

- 現代のアイデンティティの基本原則 - パスワードはフィッシングされて再生される可能性があります。共有された秘密は傍受される可能性があるためです。
- 多要素認証（MFA）- 相互作用がないため、ユーザーはサインインできません。
- シングル サインオン (SSO) 機能。

ユーザー名とパスワードのフローには、次の制約もあります。

- ユーザー名とパスワードのフローは、条件付きアクセスおよび多要素認証との互換性がありません。 ほとんどの組織が行うように、テナント管理者が多要素認証を必要とする Microsoft Entra でアプリを実行する場合は、このフローを使用できません。
- 職場および学校アカウントにのみ有効です。個別のMicrosoft アカウントではありません。
- このフローは、.NET デスクトップと .NET で使用できますが、UWP では使用できません。

DevOps シナリオなど、場合によっては、ユーザー名とパスワードを使用すると便利です。 ただし、独自の UI を提供する対話型のシナリオでユーザー名とパスワードを使用する場合は、ユーザー名とパスワードのフローから移動することを検討してください。

Windows上のデスクトップ アプリの場合、サイレント トークンの取得に ROPC に代わる推奨される代替手段は[、Windows 認証 ブローカー](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-wam)です。 ROPC または Windows 認証 ブローカーの代わりに、開発者は、Web ブラウザーにアクセスせずにデバイスで[デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/device-code-flow)を使用できます。

リソース所有者パスワード資格情報 (ROPC) フローを使用してソーシャル ID を持つユーザーをサインインさせるデスクトップ アプリケーションを構築する場合は、[Azure AD B2C を使用してソーシャル ID を持つユーザーをサインインする方法を参照してください](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/social-identities)

### ROPC フローを使用する

## [.NET](#tab/dotnet)
`IPublicClientApplication` にはメソッド `AcquireTokenByUsernamePassword` が含まれています。

次のサンプルは、シンプルなケースを示しています。

```csharp
static async Task GetATokenForGraph()
{
 string authority = "https://login.microsoftonline.com/contoso.com";
 string[] scopes = new string[] { "user.read" };
 IPublicClientApplication app;
 app = PublicClientApplicationBuilder.Create(clientId)
       .WithAuthority(authority)
       .Build();
 var accounts = await app.GetAccountsAsync();

 AuthenticationResult result = null;
 if (accounts.Any())
 {
  result = await app.AcquireTokenSilent(scopes, accounts.FirstOrDefault())
                    .ExecuteAsync();
 }
 else
 {
  try
  {
   var securePassword = new SecureString();
   foreach (char c in "dummy")        // you should fetch the password
    securePassword.AppendChar(c);  // keystroke by keystroke

   result = await app.AcquireTokenByUsernamePassword(scopes,
                                                    "joe@contoso.com",
                                                     securePassword)
                      .ExecuteAsync();
  }
  catch(MsalException)
  {
   // See details below
  }
 }
 Console.WriteLine(result.Account.Username);
}
```

次のサンプルは、最新のケース (および取得可能な例外の種類の説明とその軽減策) を示しています。

```csharp
static async Task GetATokenForGraph()
{
 string authority = "https://login.microsoftonline.com/contoso.com";
 string[] scopes = new string[] { "user.read" };
 IPublicClientApplication app;
 app = PublicClientApplicationBuilder.Create(clientId)
                                   .WithAuthority(authority)
                                   .Build();
 var accounts = await app.GetAccountsAsync();

 AuthenticationResult result = null;
 if (accounts.Any())
 {
  result = await app.AcquireTokenSilent(scopes, accounts.FirstOrDefault())
                    .ExecuteAsync();
 }
 else
 {
  try
  {
   var securePassword = new SecureString();
   foreach (char c in "dummy")        // you should fetch the password keystroke
    securePassword.AppendChar(c);  // by keystroke

   result = await app.AcquireTokenByUsernamePassword(scopes,
                                                    "joe@contoso.com",
                                                    securePassword)
                    .ExecuteAsync();
  }
  catch (MsalUiRequiredException ex) when (ex.Message.Contains("AADSTS65001"))
  {
   // Here are the kind of error messages you could have, and possible mitigations

   // ------------------------------------------------------------------------
   // MsalUiRequiredException: AADSTS65001: The user or administrator has not consented to use the application
   // with ID '{appId}' named '{appName}'. Send an interactive authorization request for this user and resource.

   // Mitigation: you need to get user consent first. This can be done either statically (through the portal),
   /// or dynamically (but this requires an interaction with Azure AD, which is not possible with
   // the username/password flow)
   // Statically: in the portal by doing the following in the "API permissions" tab of the application registration:
   // 1. Click "Add a permission" and add all the delegated permissions corresponding to the scopes you want (for instance
   // User.Read and User.ReadBasic.All)
   // 2. Click "Grant/revoke admin consent for <tenant>") and click "yes".
   // Dynamically, if you are not using .NET (which does not have any Web UI) by
   // calling (once only) AcquireTokenInteractive.
   // remember that Username/password is for public client applications that is desktop/mobile applications.
   // If you are using .NET or don't want to call AcquireTokenInteractive, you might want to:
   // - use device code flow (See https://aka.ms/msal-net-device-code-flow)
   // - or suggest the user to navigate to a URL to consent: https://login.microsoftonline.com/common/oauth2/v2.0/authorize?client_id={clientId}&response_type=code&scope=user.read
   // ------------------------------------------------------------------------

   // ------------------------------------------------------------------------
   // ErrorCode: invalid_grant
   // SubError: basic_action
   // MsalUiRequiredException: AADSTS50079: The user is required to use multi-factor authentication.
   // The tenant admin for your organization has chosen to oblige users to perform multi-factor authentication.
   // Mitigation: none for this flow
   // Your application cannot use the Username/Password grant.
   // Like in the previous case, you might want to use an interactive flow (AcquireTokenInteractive()),
   // or Device Code Flow instead.
   // Note this is one of the reason why using username/password is not recommended;
   // ------------------------------------------------------------------------

   // ------------------------------------------------------------------------
   // ex.ErrorCode: invalid_grant
   // subError: null
   // Message = "AADSTS70002: Error validating credentials.
   // AADSTS50126: Invalid username or password
   // In the case of a managed user (user from an Azure AD tenant opposed to a
   // federated user, which would be owned
   // in another IdP through ADFS), the user has entered the wrong password
   // Mitigation: ask the user to re-enter the password
   // ------------------------------------------------------------------------

   // ------------------------------------------------------------------------
   // ex.ErrorCode: invalid_grant
   // subError: null
   // MsalServiceException: ADSTS50034: To sign into this application the account must be added to
   // the {domainName} directory.
   // or The user account does not exist in the {domainName} directory. To sign into this application,
   // the account must be added to the directory.
   // The user was not found in the directory
   // Explanation: wrong username
   // Mitigation: ask the user to re-enter the username.
   // ------------------------------------------------------------------------
  }
  catch (MsalServiceException ex) when (ex.ErrorCode == "invalid_request")
  {
   // ------------------------------------------------------------------------
   // AADSTS90010: The grant type is not supported over the /common or /consumers endpoints.
   // Please use the /organizations or tenant-specific endpoint.
   // you used common.
   // Mitigation: as explained in the message from Azure AD, the authority you use in the application needs
   // to be tenanted or otherwise "organizations". change the
   // "Tenant": property in the appsettings.json to be a GUID (tenant Id), or domain name (contoso.com)
   // if such a domain is registered with your tenant
   // or "organizations", if you want this application to sign-in users in any Work and School accounts.
   // ------------------------------------------------------------------------

  }
  catch (MsalServiceException ex) when (ex.ErrorCode == "unauthorized_client")
  {
   // ------------------------------------------------------------------------
   // AADSTS700016: Application with identifier '{clientId}' was not found in the directory '{domain}'.
   // This can happen if the application has not been installed by the administrator of the tenant or consented
   // to by any user in the tenant.
   // You may have sent your authentication request to the wrong tenant
   // Cause: The clientId in the appsettings.json might be wrong
   // Mitigation: check the clientId and the app registration
   // ------------------------------------------------------------------------
  }
  catch (MsalServiceException ex) when (ex.ErrorCode == "invalid_client")
  {
   // ------------------------------------------------------------------------
   // AADSTS70002: The request body must contain the following parameter: 'client_secret or client_assertion'.
   // Explanation: this can happen if your application was not registered as a public client application in Azure AD
   // Mitigation: in the Azure portal, edit the manifest for your application and set the `allowPublicClient` to `true`
   // ------------------------------------------------------------------------
  }
  catch (MsalServiceException)
  {
   throw;
  }

  catch (MsalClientException ex) when (ex.ErrorCode == "unknown_user_type")
  {
   // Message = "Unsupported User Type 'Unknown'. Please see https://aka.ms/msal-net-up"
   // The user is not recognized as a managed user, or a federated user. Azure AD was not
   // able to identify the IdP that needs to process the user
   throw new ArgumentException("U/P: Wrong username", ex);
  }
  catch (MsalClientException ex) when (ex.ErrorCode == "user_realm_discovery_failed")
  {
   // The user is not recognized as a managed user, or a federated user. Azure AD was not
   // able to identify the IdP that needs to process the user. That's for instance the case
   // if you use a phone number
   throw new ArgumentException("U/P: Wrong username", ex);
  }
  catch (MsalClientException ex) when (ex.ErrorCode == "unknown_user")
  {
   // the username was probably empty
   // ex.Message = "Could not identify the user logged into the OS. See https://aka.ms/msal-net-iwa for details."
   throw new ArgumentException("U/P: Wrong username", ex);
  }
  catch (MsalClientException ex) when (ex.ErrorCode == "parsing_wstrust_response_failed")
  {
   // ------------------------------------------------------------------------
   // In the case of a Federated user (that is owned by a federated IdP, as opposed to a managed user owned in an Azure AD tenant)
   // ID3242: The security token could not be authenticated or authorized.
   // The user does not exist or has entered the wrong password
   // ------------------------------------------------------------------------
  }
 }

 Console.WriteLine(result.Account.Username);
}
```

`AcquireTokenByUsernamePassword` に適用できるすべての修飾子の詳細については、[AcquireTokenByUsernamePasswordParameterBuilder](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokenbyusernamepasswordparameterbuilder#methods) に関する記事を参照してください。

## [ジャワ](#tab/java)
次の抜粋は、[MSAL Java コード サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-java/blob/dev/msal4j-sdk/src/samples/public-client/UsernamePasswordFlow.java)から取得したものです。

```java
 PublicClientApplication pca = PublicClientApplication.builder(clientId)
                .authority(authority)
                .build();

        //Get list of accounts from the application's token cache, and search them for the configured username
        //getAccounts() will be empty on this first call, as accounts are added to the cache when acquiring a token
        Set<IAccount> accountsInCache = pca.getAccounts().join();
        IAccount account = getAccountByUsername(accountsInCache, username);

        //Attempt to acquire token when user's account is not in the application's token cache
        IAuthenticationResult result = acquireTokenUsernamePassword(pca, scope, account, username, password);
        System.out.println("Account username: " + result.account().username());
        System.out.println("Access token:     " + result.accessToken());
        System.out.println("Id token:         " + result.idToken());
        System.out.println();

        accountsInCache = pca.getAccounts().join();
        account = getAccountByUsername(accountsInCache, username);

        //Attempt to acquire token again, now that the user's account and a token are in the application's token cache
        result = acquireTokenUsernamePassword(pca, scope, account, username, password);
        System.out.println("Account username: " + result.account().username());
        System.out.println("Access token:     " + result.accessToken());
        System.out.println("Id token:         " + result.idToken());
    }

    private static IAuthenticationResult acquireTokenUsernamePassword(PublicClientApplication pca,
                                                                      Set<String> scope,
                                                                      IAccount account,
                                                                      String username,
                                                                      String password) throws Exception {
        IAuthenticationResult result;
        try {
            SilentParameters silentParameters =
                    SilentParameters
                            .builder(scope)
                            .account(account)
                            .build();
            // Try to acquire token silently. This will fail on the first acquireTokenUsernamePassword() call
            // because the token cache does not have any data for the user you are trying to acquire a token for
            result = pca.acquireTokenSilently(silentParameters).join();
            System.out.println("==acquireTokenSilently call succeeded");
        } catch (Exception ex) {
            if (ex.getCause() instanceof MsalException) {
                System.out.println("==acquireTokenSilently call failed: " + ex.getCause());
                UserNamePasswordParameters parameters =
                        UserNamePasswordParameters
                                .builder(scope, username, password.toCharArray())
                                .build();
                // Try to acquire a token via username/password. If successful, you should see
                // the token and account information printed out to console
                result = pca.acquireToken(parameters).join();
                System.out.println("==username/password flow succeeded");
            } else {
                // Handle other exceptions accordingly
                throw ex;
            }
        }
        return result;
    }
```

## [macOS](#tab/macOS)
ROPC フローは、macOS 用の MSAL ではサポートされていません。

## [Node.js](#tab/nodejs)
次のコード例は、 [MSAL Node 開発サンプルのコード例](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-node-samples/username-password)です。 次のコード スニペットでは、ユーザー名とパスワードは、説明のためにのみハード コード化されています。 運用環境では避ける必要があります。 代わりに、ユーザーに自分のユーザー名とパスワードの入力を求める基本的な UI を使用することをお勧めします。

```javascript
const msal = require("@azure/msal-node");

const msalConfig = {
    auth: {
        clientId: "your_client_id_here",
        authority: "your_authority_here",
    }
};

const pca = new msal.PublicClientApplication(msalConfig);

// For testing, enter your username and password below.
// In production, replace this with a UI prompt instead.
const usernamePasswordRequest = {
    scopes: ["user.read"],
    username: "", // Add your username here
    password: "", // Add your password here
};

pca.acquireTokenByUsernamePassword(usernamePasswordRequest).then((response) => {
    console.log("acquired token by password grant");
}).catch((error) => {
    console.log(error);
});
```

## [Python](#tab/python)
次のコード例は、[MSAL Python開発サンプルのコード例です](https://github.com/AzureAD/microsoft-authentication-library-for-python/blob/dev/sample/)。

```python
# Create a preferably long-lived app instance which maintains a token cache.
app = msal.PublicClientApplication(
    config["client_id"], authority=config["authority"],
    # token_cache=...  # Default cache is in memory only.
                       # You can learn how to use SerializableTokenCache from
                       # https://msal-python.rtfd.io/en/latest/#msal.SerializableTokenCache
    )

# The pattern to acquire a token looks like this.
result = None

# Firstly, check the cache to see if this end user has signed in before
accounts = app.get_accounts(username=config["username"])
if accounts:
    logging.info("Account(s) exists in cache, probably with token too. Let's try.")
    result = app.acquire_token_silent(config["scope"], account=accounts[0])

if not result:
    logging.info("No suitable token exists in cache. Let's get a new one from AAD.")
    # See this page for constraints of Username Password Flow.
    # https://github.com/AzureAD/microsoft-authentication-library-for-python/wiki/Username-Password-Authentication
    result = app.acquire_token_by_username_password(
        config["username"], config["password"], scopes=config["scope"])
```

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/scenario-desktop-acquire-token-wam"} -->
## Web アカウント マネージャーを使用して Web API を呼び出すためのトークンを取得する (デスクトップ アプリ) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-wam
- Summary: Web API を呼び出し、Web アカウント マネージャーを使用してアプリのトークンを取得するデスクトップ アプリの構築方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

Microsoft Authentication Library (MSAL) は、認証ブローカーとして機能する Windows 10+ コンポーネントである Web アカウント マネージャー (WAM) を呼び出します。 ブローカーによって、アプリのユーザーは、Windows で認識されているアカウント (Windows セッションへとサインインしたアカウントなど) との統合による恩恵を受けられるようになります。

### WAM の価値提案

WAM などの認証ブローカーを使用することで、次のような多くの利点があります。

- セキュリティの強化。 「[トークン保護](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-token-protection)」を参照してください。
- Windows Hello、条件付きアクセス、FIDO キーのサポート。
- Windows の **[電子メール アカウント]** ビューとの統合。
- 高速のシングル サインオン。
- 現在の Windows アカウントを使用してサイレントにサインインする機能。
- バグ修正と機能強化が Windows に付属して提供される。

### WAM の制限事項

- WAM は Windows 10 以降と Windows Server 2019 以降で使用できます。 Mac、Linux、以前のバージョンの Windows では、MSAL はブラウザーに自動的にフォールバックします。
- Azure Active Directory B2C (Azure AD B2C) およびActive Directory フェデレーション サービス (AD FS) オーソリティはサポートされていません。 MSAL はブラウザーにフォールバックします。

### WAM 統合パッケージ

ほとんどのアプリでは、この統合を使用するには `Microsoft.Identity.Client.Broker` パッケージを参照する必要があります。 .NET MAUI アプリでは、これを行う必要はありません。ターゲットが `net6-windows` 以降である場合、この機能は MSAL の内部にあります。

### WAM 呼び出しパターン

WAM については、次のパターンを使用できます。

```csharp
    // 1. Configuration - read below about redirect URI
    var pca = PublicClientApplicationBuilder.Create("client_id")
                    .WithBroker(new BrokerOptions(BrokerOptions.OperatingSystems.Windows))
                    .Build();

    // Add a token cache; see https://learn.microsoft.com/azure/active-directory/develop/msal-net-token-cache-serialization?tabs=desktop

    // 2. Find an account for silent login

    // Is there an account in the cache?
    IAccount accountToLogin = (await pca.GetAccountsAsync()).FirstOrDefault();
    if (accountToLogin == null)
    {
        // 3. No account in the cache; try to log in with the OS account
        accountToLogin = PublicClientApplication.OperatingSystemAccount;
    }

    try
    {
        // 4. Silent authentication 
        var authResult = await pca.AcquireTokenSilent(new[] { "User.Read" }, accountToLogin)
                                    .ExecuteAsync();
    }
    // Cannot log in silently - most likely Azure AD would show a consent dialog or the user needs to re-enter credentials
    catch (MsalUiRequiredException) 
    {
        // 5. Interactive authentication
        var authResult = await pca.AcquireTokenInteractive(new[] { "User.Read" })
                                    .WithAccount(accountToLogin)
                                    // This is mandatory so that WAM is correctly parented to your app; read on for more guidance
                                    .WithParentActivityOrWindow(myWindowHandle) 
                                    .ExecuteAsync();
                                    
        // Consider allowing the user to re-authenticate with a different account, by calling AcquireTokenInteractive again                                  
    }
```

ブローカーが存在しない場合 (Win 8.1、Mac、Linux など)、MSAL はブラウザーにフォールバックされ、リダイレクト URI 規則が適用されます。

#### リダイレクト URI

MSAL で WAM リダイレクト URI を構成する必要はありませんが、アプリの登録でそれらを構成する必要があります。

```
ms-appx-web://Microsoft.AAD.BrokerPlugin/{client_id}

```

#### トークン キャッシュの永続性

MSAL のトークン キャッシュを永続化することが重要です。MSAL では、ID トークンとアカウント メタデータを引き続きそこに格納するためです。 詳細については、「[MSAL.NET でのトークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization?tabs=desktop)」を参照してください。

#### サイレント ログインのためのアカウント

サイレント ログインのアカウントを見つけるには、次のパターンをお勧めします。

- ユーザーが既にログインしている場合は、そのアカウントを使用します。 そうでない場合は、現在の Windows アカウントについては `PublicClientApplication.OperatingSystemAccount` を使用します。
- ユーザーが対話形式でログインすることで別のアカウントに変更できるようにします。

### 親ウィンドウ ハンドル

`WithParentActivityOrWindow` API を使用して、対話型エクスペリエンスを親にする必要のあるウィンドウで MSAL を構成する必要があります。

#### UI アプリケーション

Windows Forms (WinForms)、Windows Presentation Foundation (WPF)、Windows UI ライブラリ バージョン 3 (WinUI3) などの UI アプリについては、「[ウィンドウ ハンドルを取得する](https://learn.microsoft.com/ja-jp/windows/apps/develop/ui-input/retrieve-hwnd)」を参照してください。

#### コンソール アプリケーション

コンソール アプリケーションの場合は、ターミナル ウィンドウとそのタブのために、構成がもう少し複雑になります。 次のコードを使用します。

```csharp
enum GetAncestorFlags
{   
    GetParent = 1,
    GetRoot = 2,
    /// <summary>
    /// Retrieves the owned root window by walking the chain of parent and owner windows returned by GetParent.
    /// </summary>
    GetRootOwner = 3
}

/// <summary>
/// Retrieves the handle to the ancestor of the specified window.
/// </summary>
/// <param name="hwnd">A handle to the window whose ancestor will be retrieved.
/// If this parameter is the desktop window, the function returns NULL. </param>
/// <param name="flags">The ancestor to be retrieved.</param>
/// <returns>The return value is the handle to the ancestor window.</returns>
[DllImport("user32.dll", ExactSpelling = true)]
static extern IntPtr GetAncestor(IntPtr hwnd, GetAncestorFlags flags);

[DllImport("kernel32.dll")]
static extern IntPtr GetConsoleWindow();

// This is your window handle!
public IntPtr GetConsoleOrTerminalWindow()
{
   IntPtr consoleHandle = GetConsoleWindow();
   IntPtr handle = GetAncestor(consoleHandle, GetAncestorFlags.GetRootOwner );
  
   return handle;
}
```

### トラブルシューティング

#### "WAM アカウント ピッカーからアカウントが返されない" というエラー メッセージ

"WAM アカウント ピッカーからアカウントが返されない" というメッセージは、アカウントを表示するダイアログをアプリケーション ユーザーが閉じたこと、またはダイアログ自体がクラッシュしたことを示します。 Windows コントロールである `AccountsControl` が Windows に正しく登録されていない場合に、クラッシュが発生する可能性があります。 これを解決するには、次の手順に従います。

1. タスク バーで、**[スタート]** を右クリックして、**[Windows PowerShell (管理者)]** を選択します。
2. ユーザー アカウント制御ダイアログによって入力を求められた場合は、**[はい]** を選択して PowerShell を起動します。
3. 以下のスクリプトをコピーして実行します。

    ```powershell
    if (-not (Get-AppxPackage Microsoft.AccountsControl)) { Add-AppxPackage -Register "$env:windir\SystemApps\Microsoft.AccountsControl_cw5n1h2txyewy\AppxManifest.xml" -DisableDevelopmentMode -ForceApplicationShutdown } Get-AppxPackage Microsoft.AccountsControl
    ```

#### 単一ファイルのデプロイ中に "MsalClientException: エラー コード: wam\_runtime\_init\_failed" というエラー メッセージが表示される

アプリケーションを [1 つのファイル バンドル](https://learn.microsoft.com/ja-jp/dotnet/core/deploying/single-file/overview)にパッケージ化すると、次のエラーが表示されることがあります。

```
MsalClientException: wam_runtime_init_failed: The type initializer for 'Microsoft.Identity.Client.NativeInterop.API' threw an exception. See https://aka.ms/msal-net-wam#troubleshooting
```

このエラーは、[Microsoft.Identity.Client.NativeInterop](https://www.nuget.org/packages/Microsoft.Identity.Client.NativeInterop/) のネイティブ バイナリが 1 つのファイル バンドルにパッケージ化されなかったことを示します。 抽出用にそれらのファイルを埋め込み、1 つの出力ファイルを取得するには、`IncludeNativeLibrariesForSelfExtract` プロパティを `true` に設定します。 詳細については、[ネイティブ バイナリを 1 つのファイルにパッケージ化する方法](https://learn.microsoft.com/ja-jp/dotnet/core/deploying/single-file/overview?tabs=cli#native-libraries)を参照してください。

#### 接続の問題

"接続をチェックしてからやり直してください" のようなエラー メッセージがアプリケーション ユーザーに定期的に表示される場合は、「[Office のトラブルシューティング ガイド](https://learn.microsoft.com/ja-jp/microsoft-365/troubleshoot/authentication/connection-issue-when-sign-in-office-2016)」を参照してください。 このトラブルシューティング ガイドでは、ブローカーも使用します。

### サンプル

WAM を使用する WPF サンプルは、[GitHub](https://github.com/azure-samples/active-directory-dotnet-desktop-msgraph-v2) にあります。
<!-- /MSL-PAGE -->
